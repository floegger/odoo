# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class AccountAnalyticLine(models.Model):
    _inherit = "account.analytic.line"

    at_billable = fields.Boolean(
        string="Billable (AT)",
        default=True,
        help="Mark timesheet entry as billable for Austrian invoicing. "
        "Non-billable hours are excluded from invoice generation.",
    )
    at_billing_rate = fields.Float(
        string="Billing Rate (EUR/h)",
        digits=(10, 2),
        help="Hourly billing rate in EUR for this timesheet entry. "
        "Defaults to the employee's hourly cost.",
    )
    at_invoice_id = fields.Many2one(
        "account.move",
        string="Invoice",
        readonly=True,
        help="The invoice that has been generated for this timesheet entry.",
    )
    at_invoiced = fields.Boolean(
        string="Invoiced",
        compute="_compute_at_invoiced",
        store=True,
        help="True when this timesheet entry has been included in an invoice.",
    )
    at_invoice_line_description = fields.Char(
        string="Invoice Line Description",
        compute="_compute_at_invoice_line_description",
        store=True,
        readonly=False,
        help="Description used when generating an invoice line from this timesheet. "
        "Combines project, task, date and employee name.",
    )

    @api.depends("at_invoice_id")
    def _compute_at_invoiced(self):
        for line in self:
            line.at_invoiced = bool(line.at_invoice_id)

    @api.depends("project_id", "task_id", "date", "employee_id", "name")
    def _compute_at_invoice_line_description(self):
        for line in self:
            parts = []
            if line.project_id:
                parts.append(line.project_id.name)
            if line.task_id:
                parts.append(line.task_id.name)
            if line.date:
                parts.append(line.date.strftime("%d.%m.%Y"))
            if line.employee_id:
                parts.append(line.employee_id.name)
            if line.name:
                parts.append(line.name)
            line.at_invoice_line_description = " – ".join(parts) if parts else ""

    @api.onchange("employee_id")
    def _onchange_employee_at_billing_rate(self):
        """Pre-fill billing rate from employee hourly cost."""
        for line in self:
            if line.employee_id and hasattr(line.employee_id, "hourly_cost"):
                line.at_billing_rate = line.employee_id.hourly_cost

    @api.constrains("date", "at_invoice_id")
    def _check_invoice_period(self):
        """Prevent timesheet modifications if included in a submitted UVA period."""
        for line in self:
            if not line.at_invoice_id or not line.date:
                continue
            uva_period = self.env["at.uva.period"].search(
                [
                    ("date_from", "<=", line.date),
                    ("date_to", ">=", line.date),
                    ("state", "=", "submitted"),
                    ("company_id", "=", (line.company_id or self.env.company).id),
                ],
                limit=1,
            )
            if uva_period:
                raise ValidationError(
                    _(
                        "Cannot modify timesheet entry dated %s: "
                        "the UVA period %s – %s has already been submitted."
                    )
                    % (line.date, uva_period.date_from, uva_period.date_to)
                )

    def action_create_at_invoice(self):
        """
        Create an Austrian invoice from selected timesheet entries.
        Groups by partner (from project) and applies the billing rate.
        """
        billable_lines = self.filtered(
            lambda l: l.at_billable and not l.at_invoiced and l.project_id
        )
        if not billable_lines:
            raise ValidationError(
                _("No billable, uninvoiced timesheet entries selected.")
            )

        # Group by partner
        by_partner = {}
        for line in billable_lines:
            partner = line.project_id.partner_id
            if not partner:
                continue
            by_partner.setdefault(partner, []).append(line)

        invoices = self.env["account.move"]
        for partner, lines in by_partner.items():
            invoice_lines = []
            for line in lines:
                rate = line.at_billing_rate or (
                    line.employee_id.hourly_cost
                    if line.employee_id and hasattr(line.employee_id, "hourly_cost")
                    else 0.0
                )
                invoice_lines.append(
                    (
                        0,
                        0,
                        {
                            "name": line.at_invoice_line_description or line.name or "",
                            "quantity": line.unit_amount,
                            "price_unit": rate,
                            "product_uom_id": self.env.ref(
                                "uom.product_uom_hour", False
                            )
                            and self.env.ref("uom.product_uom_hour").id,
                            "analytic_distribution": {str(line.account_id.id): 100}
                            if line.account_id
                            else {},
                        },
                    )
                )

            company = self.env.company
            invoice = self.env["account.move"].create(
                {
                    "move_type": "out_invoice",
                    "partner_id": partner.id,
                    "invoice_date": fields.Date.context_today(self),
                    "company_id": company.id,
                    "invoice_line_ids": invoice_lines,
                    "at_leistungszeitraum_start": min(l.date for l in lines),
                    "at_leistungszeitraum_end": max(l.date for l in lines),
                }
            )
            lines_recordset = self.env["account.analytic.line"].browse(
                [l.id for l in lines]
            )
            lines_recordset.write({"at_invoice_id": invoice.id})
            invoice.at_timesheet_ids = [(6, 0, [l.id for l in lines])]
            invoices |= invoice

        if not invoices:
            raise ValidationError(
                _(
                    "No invoices could be created. "
                    "Make sure timesheet projects have a customer assigned."
                )
            )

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
