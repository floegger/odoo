# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import _, api, fields, models
from odoo.exceptions import UserError


class AtUvaWizard(models.TransientModel):
    """
    UVA (Umsatzsteuervoranmeldung) – Austrian Advance VAT Return Wizard.
    Calculates VAT amounts per period and creates an AT UVA period record.
    """

    _name = "at.uva.wizard"
    _description = "AT UVA – Umsatzsteuervoranmeldung Wizard"

    company_id = fields.Many2one(
        "res.company",
        string="Company",
        required=True,
        default=lambda self: self.env.company,
    )
    journal_id = fields.Many2one(
        "account.journal",
        string="Tax Journal",
        domain="[('type', 'in', ['sale', 'general']), ('company_id', '=', company_id)]",
        required=True,
    )
    period_type = fields.Selection(
        [("monthly", "Monthly"), ("quarterly", "Quarterly")],
        string="Period Type",
        default="monthly",
        required=True,
        help="Monthly reporting is standard (UStG § 21 Abs. 1). "
        "Quarterly is allowed for smaller businesses (UStG § 21 Abs. 2).",
    )
    date_from = fields.Date(string="Period Start", required=True)
    date_to = fields.Date(string="Period End", required=True)
    total_taxable_base = fields.Monetary(
        string="Total Taxable Base (Bemessungsgrundlage)",
        currency_field="currency_id",
        compute="_compute_uva_totals",
        store=False,
    )
    total_vat_collected = fields.Monetary(
        string="Total VAT Collected (Umsatzsteuer)",
        currency_field="currency_id",
        compute="_compute_uva_totals",
        store=False,
    )
    total_input_vat = fields.Monetary(
        string="Total Input VAT (Vorsteuer)",
        currency_field="currency_id",
        compute="_compute_uva_totals",
        store=False,
    )
    vat_payable = fields.Monetary(
        string="VAT Payable / (Refundable)",
        currency_field="currency_id",
        compute="_compute_uva_totals",
        store=False,
    )
    currency_id = fields.Many2one(
        "res.currency",
        related="company_id.currency_id",
    )
    line_ids = fields.One2many(
        "at.uva.wizard.line",
        "wizard_id",
        string="UVA Lines",
        compute="_compute_uva_totals",
        store=False,
    )
    notes = fields.Text(string="Notes")

    @api.depends("date_from", "date_to", "company_id")
    def _compute_uva_totals(self):
        for wizard in self:
            if not wizard.date_from or not wizard.date_to or not wizard.company_id:
                wizard.total_taxable_base = 0.0
                wizard.total_vat_collected = 0.0
                wizard.total_input_vat = 0.0
                wizard.vat_payable = 0.0
                wizard.line_ids = [(5, 0, 0)]
                continue

            # Gather posted moves in the period
            domain = [
                ("date", ">=", wizard.date_from),
                ("date", "<=", wizard.date_to),
                ("state", "=", "posted"),
                ("company_id", "=", wizard.company_id.id),
                (
                    "move_type",
                    "in",
                    ["out_invoice", "out_refund", "in_invoice", "in_refund"],
                ),
            ]
            moves = self.env["account.move"].search(domain)

            taxable_base = 0.0
            vat_collected = 0.0
            input_vat = 0.0

            for move in moves:
                for line in move.line_ids.filtered(lambda l: l.tax_line_id):
                    if move.move_type in ("out_invoice", "out_refund"):
                        vat_collected += abs(line.balance)
                    else:
                        input_vat += abs(line.balance)
                for line in move.line_ids.filtered(
                    lambda l: l.tax_ids and not l.tax_line_id and not l.display_type
                ):
                    if move.move_type in ("out_invoice", "out_refund"):
                        taxable_base += abs(line.balance)

            wizard.total_taxable_base = taxable_base
            wizard.total_vat_collected = vat_collected
            wizard.total_input_vat = input_vat
            wizard.vat_payable = vat_collected - input_vat
            wizard.line_ids = [(5, 0, 0)]  # clear computed one2many

    def action_confirm_uva(self):
        """Create and submit the UVA period record."""
        self.ensure_one()
        if not self.date_from or not self.date_to:
            raise UserError(_("Please set the period dates."))
        if self.date_from > self.date_to:
            raise UserError(_("Period start must be before period end."))

        existing = self.env["at.uva.period"].search(
            [
                ("company_id", "=", self.company_id.id),
                ("date_from", "=", self.date_from),
                ("date_to", "=", self.date_to),
                ("state", "!=", "amended"),
            ]
        )
        if existing:
            raise UserError(
                _("A UVA period for %s – %s already exists (state: %s).")
                % (self.date_from, self.date_to, existing.state)
            )

        period = self.env["at.uva.period"].create(
            {
                "journal_id": self.journal_id.id,
                "date_from": self.date_from,
                "date_to": self.date_to,
                "submission_date": fields.Date.today(),
                "state": "draft",
                "notes": self.notes,
                "total_taxable_base": self.total_taxable_base,
                "total_vat": self.total_vat_collected,
            }
        )
        period.action_submit()

        return {
            "type": "ir.actions.act_window",
            "name": _("UVA Period"),
            "res_model": "at.uva.period",
            "view_mode": "form",
            "res_id": period.id,
        }


class AtUvaWizardLine(models.TransientModel):
    _name = "at.uva.wizard.line"
    _description = "AT UVA Wizard Line"

    wizard_id = fields.Many2one("at.uva.wizard", string="Wizard", ondelete="cascade")
    kz_code = fields.Char(string="KZ Code")
    description = fields.Char(string="Description")
    taxable_base = fields.Monetary(string="Taxable Base", currency_field="currency_id")
    vat_amount = fields.Monetary(string="VAT Amount", currency_field="currency_id")
    currency_id = fields.Many2one("res.currency", related="wizard_id.currency_id")
