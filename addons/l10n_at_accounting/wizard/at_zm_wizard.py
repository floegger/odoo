# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import _, api, fields, models
from odoo.exceptions import UserError


class AtZmWizard(models.TransientModel):
    """
    ZM (Zusammenfassende Meldung) – Austrian EC Sales List Wizard.
    Prepares and validates data for the quarterly ZM filing per § 21 Abs. 3 UStG.
    """

    _name = "at.zm.wizard"
    _description = "AT ZM – Zusammenfassende Meldung Wizard"

    company_id = fields.Many2one(
        "res.company",
        string="Company",
        required=True,
        default=lambda self: self.env.company,
    )
    date_from = fields.Date(string="Period Start", required=True)
    date_to = fields.Date(string="Period End", required=True)
    currency_id = fields.Many2one(
        "res.currency",
        related="company_id.currency_id",
    )
    line_ids = fields.One2many(
        "at.zm.wizard.line",
        "wizard_id",
        string="ZM Lines",
        compute="_compute_zm_lines",
        store=False,
    )
    total_amount = fields.Monetary(
        string="Total ZM Amount",
        currency_field="currency_id",
        compute="_compute_zm_lines",
        store=False,
    )
    warning_ids = fields.One2many(
        "at.zm.wizard.warning",
        "wizard_id",
        string="Warnings",
        compute="_compute_zm_lines",
        store=False,
    )
    notes = fields.Text(string="Notes / Submission Reference")

    @api.depends("date_from", "date_to", "company_id")
    def _compute_zm_lines(self):
        for wizard in self:
            if not wizard.date_from or not wizard.date_to or not wizard.company_id:
                wizard.line_ids = [(5, 0, 0)]
                wizard.total_amount = 0.0
                wizard.warning_ids = [(5, 0, 0)]
                continue

            # Find all ZM-relevant invoices (intra-community supplies)
            moves = self.env["account.move"].search(
                [
                    ("date", ">=", wizard.date_from),
                    ("date", "<=", wizard.date_to),
                    ("state", "=", "posted"),
                    ("company_id", "=", wizard.company_id.id),
                    ("at_zm_relevant", "=", True),
                    ("move_type", "in", ["out_invoice", "out_refund"]),
                ]
            )

            # Group by partner VAT number
            by_vat = {}
            warnings = []
            for move in moves:
                vat = move.partner_id.vat or ""
                if not vat:
                    warnings.append(
                        {
                            "wizard_id": wizard.id,
                            "message": _(
                                "Invoice %s for %s has no UID-Nummer. "
                                "ZM entries without UID are invalid."
                            )
                            % (move.name, move.partner_id.name),
                            "move_id": move.id,
                        }
                    )
                    continue
                vat_clean = vat.upper().replace(" ", "")
                if vat_clean not in by_vat:
                    by_vat[vat_clean] = {
                        "partner": move.partner_id,
                        "vat": vat_clean,
                        "amount": 0.0,
                        "move_ids": [],
                    }
                by_vat[vat_clean]["amount"] += move.amount_untaxed_signed
                by_vat[vat_clean]["move_ids"].append(move.id)

            line_vals = []
            total = 0.0
            for vat_key, data in by_vat.items():
                line_vals.append(
                    (
                        0,
                        0,
                        {
                            "wizard_id": wizard.id,
                            "partner_id": data["partner"].id,
                            "partner_vat": data["vat"],
                            "partner_country_code": data["partner"].country_id.code
                            or "",
                            "amount": data["amount"],
                        },
                    )
                )
                total += data["amount"]

            wizard.line_ids = [(5, 0, 0)] + line_vals
            wizard.total_amount = total
            wizard.warning_ids = [(5, 0, 0)] + [(0, 0, w) for w in warnings]

    def action_export_zm(self):
        """Validate and return a summary action – in production this would
        generate the FinanzOnline XML export."""
        self.ensure_one()
        if not self.line_ids:
            raise UserError(_("No ZM-relevant invoices found for the selected period."))
        # In a full implementation this would generate the FinanzOnline XML
        return {
            "type": "ir.actions.act_window",
            "name": _("ZM Lines"),
            "res_model": "at.zm.wizard",
            "view_mode": "form",
            "res_id": self.id,
            "target": "new",
        }


class AtZmWizardLine(models.TransientModel):
    _name = "at.zm.wizard.line"
    _description = "AT ZM Wizard Line"

    wizard_id = fields.Many2one("at.zm.wizard", ondelete="cascade")
    partner_id = fields.Many2one("res.partner", string="Customer")
    partner_vat = fields.Char(string="Customer UID-Nummer")
    partner_country_code = fields.Char(string="Country Code")
    amount = fields.Monetary(string="Net Amount", currency_field="currency_id")
    currency_id = fields.Many2one("res.currency", related="wizard_id.currency_id")


class AtZmWizardWarning(models.TransientModel):
    _name = "at.zm.wizard.warning"
    _description = "AT ZM Wizard Warning"

    wizard_id = fields.Many2one("at.zm.wizard", ondelete="cascade")
    message = fields.Text(string="Warning")
    move_id = fields.Many2one("account.move", string="Invoice")
