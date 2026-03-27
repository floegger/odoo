# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError


class AtTimesheetInvoiceWizard(models.TransientModel):
    """
    Wizard to generate Austrian-compliant invoices from timesheet entries.
    Groups timesheets by project/customer, applies billing rates, and
    includes mandatory Leistungszeitraum (service period) information per UStG § 11.
    """

    _name = "at.timesheet.invoice.wizard"
    _description = "AT Timesheet to Invoice Wizard"

    company_id = fields.Many2one(
        "res.company",
        string="Company",
        required=True,
        default=lambda self: self.env.company,
    )
    date_from = fields.Date(
        string="Timesheet Period Start",
        required=True,
        help="Include timesheet entries from this date (Leistungszeitraum Beginn).",
    )
    date_to = fields.Date(
        string="Timesheet Period End",
        required=True,
        help="Include timesheet entries until this date (Leistungszeitraum Ende).",
    )
    invoice_date = fields.Date(
        string="Invoice Date (Rechnungsdatum)",
        required=True,
        default=fields.Date.today,
    )
    journal_id = fields.Many2one(
        "account.journal",
        string="Sales Journal",
        required=True,
        domain="[('type', '=', 'sale'), ('company_id', '=', company_id)]",
        default=lambda self: self.env["account.journal"].search(
            [("type", "=", "sale"), ("company_id", "=", self.env.company.id)], limit=1
        ),
    )
    partner_ids = fields.Many2many(
        "res.partner",
        string="Customers (Filter)",
        help="Leave empty to include all customers with unbilled timesheets.",
    )
    only_unbilled = fields.Boolean(
        string="Only Unbilled Entries",
        default=True,
    )
    include_description = fields.Boolean(
        string="Include Detailed Timesheet Description",
        default=True,
        help="Add employee name, task name, and date to each invoice line description.",
    )
    skonto_percent = fields.Float(
        string="Skonto (%)",
        default=0.0,
        digits=(5, 2),
    )
    skonto_days = fields.Integer(
        string="Skonto Days",
        default=14,
    )
    preview_line_ids = fields.One2many(
        "at.timesheet.invoice.wizard.line",
        "wizard_id",
        string="Preview",
        compute="_compute_preview_lines",
        store=False,
    )
    total_hours = fields.Float(
        string="Total Hours",
        compute="_compute_preview_lines",
        store=False,
    )
    total_amount = fields.Monetary(
        string="Total Amount (excl. VAT)",
        currency_field="currency_id",
        compute="_compute_preview_lines",
        store=False,
    )
    currency_id = fields.Many2one(
        "res.currency",
        related="company_id.currency_id",
    )

    @api.depends("date_from", "date_to", "company_id", "partner_ids", "only_unbilled")
    def _compute_preview_lines(self):
        for wizard in self:
            if not wizard.date_from or not wizard.date_to:
                wizard.preview_line_ids = [(5, 0, 0)]
                wizard.total_hours = 0.0
                wizard.total_amount = 0.0
                continue

            domain = [
                ("date", ">=", wizard.date_from),
                ("date", "<=", wizard.date_to),
                ("project_id", "!=", False),
                ("at_billable", "=", True),
            ]
            if wizard.only_unbilled:
                domain.append(("at_invoice_id", "=", False))
            if wizard.partner_ids:
                domain.append(("project_id.partner_id", "in", wizard.partner_ids.ids))

            timesheets = self.env["account.analytic.line"].search(domain)

            line_vals = []
            total_h = 0.0
            total_amt = 0.0
            for ts in timesheets:
                rate = ts.at_billing_rate or (
                    ts.employee_id.hourly_cost
                    if ts.employee_id and hasattr(ts.employee_id, "hourly_cost")
                    else 0.0
                )
                amount = ts.unit_amount * rate
                line_vals.append(
                    (
                        0,
                        0,
                        {
                            "wizard_id": wizard.id,
                            "timesheet_id": ts.id,
                            "employee_id": ts.employee_id.id,
                            "project_id": ts.project_id.id,
                            "task_id": ts.task_id.id if ts.task_id else False,
                            "partner_id": ts.project_id.partner_id.id
                            if ts.project_id.partner_id
                            else False,
                            "date": ts.date,
                            "hours": ts.unit_amount,
                            "rate": rate,
                            "amount": amount,
                            "description": ts.at_invoice_line_description
                            or ts.name
                            or "",
                        },
                    )
                )
                total_h += ts.unit_amount
                total_amt += amount

            wizard.preview_line_ids = [(5, 0, 0)] + line_vals
            wizard.total_hours = total_h
            wizard.total_amount = total_amt

    def action_create_invoices(self):
        """
        Generate invoices grouped by customer, with Leistungszeitraum and
        Skonto information, compliant with UStG § 11.
        """
        self.ensure_one()
        if not self.date_from or not self.date_to:
            raise UserError(_("Please set the timesheet period dates."))
        if self.date_from > self.date_to:
            raise UserError(_("Period start must be before period end."))

        domain = [
            ("date", ">=", self.date_from),
            ("date", "<=", self.date_to),
            ("project_id", "!=", False),
            ("at_billable", "=", True),
        ]
        if self.only_unbilled:
            domain.append(("at_invoice_id", "=", False))
        if self.partner_ids:
            domain.append(("project_id.partner_id", "in", self.partner_ids.ids))

        timesheets = self.env["account.analytic.line"].search(domain)
        if not timesheets:
            raise UserError(
                _("No billable timesheet entries found for the selected period.")
            )

        # Group by partner
        by_partner = {}
        for ts in timesheets:
            partner = ts.project_id.partner_id
            if not partner:
                continue
            by_partner.setdefault(
                partner.id,
                {
                    "partner": partner,
                    "lines": [],
                },
            )
            by_partner[partner.id]["lines"].append(ts)

        if not by_partner:
            raise ValidationError(
                _(
                    "No timesheet projects have a customer assigned. "
                    "Please set a customer on each project."
                )
            )

        invoices = self.env["account.move"]
        uom_hour = self.env.ref("uom.product_uom_hour", raise_if_not_found=False)

        for partner_id, data in by_partner.items():
            partner = data["partner"]
            lines = data["lines"]

            invoice_line_vals = []
            for ts in lines:
                rate = ts.at_billing_rate or (
                    ts.employee_id.hourly_cost
                    if ts.employee_id and hasattr(ts.employee_id, "hourly_cost")
                    else 0.0
                )
                desc = (
                    ts.at_invoice_line_description
                    if self.include_description
                    else (
                        ts.name or ts.task_id.name if ts.task_id else ts.project_id.name
                    )
                )
                invoice_line_vals.append(
                    (
                        0,
                        0,
                        {
                            "name": desc,
                            "quantity": ts.unit_amount,
                            "price_unit": rate,
                            "product_uom_id": uom_hour.id if uom_hour else False,
                            "analytic_distribution": {str(ts.account_id.id): 100}
                            if ts.account_id
                            else {},
                        },
                    )
                )

            invoice = self.env["account.move"].create(
                {
                    "move_type": "out_invoice",
                    "partner_id": partner.id,
                    "invoice_date": self.invoice_date,
                    "journal_id": self.journal_id.id,
                    "company_id": self.company_id.id,
                    "invoice_line_ids": invoice_line_vals,
                    "at_leistungszeitraum_start": self.date_from,
                    "at_leistungszeitraum_end": self.date_to,
                    "at_skonto_percent": self.skonto_percent,
                    "at_skonto_days": self.skonto_days,
                }
            )

            ts_records = self.env["account.analytic.line"].browse(
                [ts.id for ts in lines]
            )
            ts_records.write({"at_invoice_id": invoice.id})
            invoice.at_timesheet_ids = [(6, 0, ts_records.ids)]
            invoices |= invoice

        action = {
            "type": "ir.actions.act_window",
            "name": _("Generated Invoices"),
            "res_model": "account.move",
            "view_mode": "list,form",
            "domain": [("id", "in", invoices.ids)],
        }
        if len(invoices) == 1:
            action["view_mode"] = "form"
            action["res_id"] = invoices.id
        return action


class AtTimesheetInvoiceWizardLine(models.TransientModel):
    _name = "at.timesheet.invoice.wizard.line"
    _description = "AT Timesheet Invoice Wizard Line"

    wizard_id = fields.Many2one("at.timesheet.invoice.wizard", ondelete="cascade")
    timesheet_id = fields.Many2one("account.analytic.line", string="Timesheet")
    employee_id = fields.Many2one("hr.employee", string="Employee")
    project_id = fields.Many2one("project.project", string="Project")
    task_id = fields.Many2one("project.task", string="Task")
    partner_id = fields.Many2one("res.partner", string="Customer")
    date = fields.Date(string="Date")
    hours = fields.Float(string="Hours", digits=(10, 2))
    rate = fields.Float(string="Rate (EUR/h)", digits=(10, 2))
    amount = fields.Monetary(string="Amount", currency_field="currency_id")
    description = fields.Char(string="Description")
    currency_id = fields.Many2one("res.currency", related="wizard_id.currency_id")
