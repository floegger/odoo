# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError


class AccountJournal(models.Model):
    _inherit = "account.journal"

    at_uva_period_ids = fields.One2many(
        "at.uva.period",
        "journal_id",
        string="UVA Periods",
        help="UVA (Umsatzsteuervoranmeldung) submission periods for this journal.",
    )
    at_uva_submission_day = fields.Integer(
        string="UVA Submission Day of Month",
        default=15,
        help="Day of the month by which the UVA for the previous period must be "
        "submitted (default: 15th per UStG § 21 Abs. 1).",
    )

    def action_open_at_uva_wizard(self):
        """Open the UVA submission wizard for this journal."""
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": "UVA – Umsatzsteuervoranmeldung",
            "res_model": "at.uva.wizard",
            "view_mode": "form",
            "target": "new",
            "context": {
                "default_journal_id": self.id,
                "default_company_id": self.company_id.id,
            },
        }


class AtUvaPeriod(models.Model):
    """Tracks submitted UVA periods to enforce BAO § 132 immutability."""

    _name = "at.uva.period"
    _description = "AT UVA Submission Period"
    _order = "date_from desc"

    journal_id = fields.Many2one(
        "account.journal",
        string="Journal",
        required=True,
        ondelete="cascade",
        index=True,
    )
    company_id = fields.Many2one(
        "res.company",
        string="Company",
        related="journal_id.company_id",
        store=True,
    )
    date_from = fields.Date(string="Period Start", required=True)
    date_to = fields.Date(string="Period End", required=True)
    submission_date = fields.Date(
        string="Submission Date",
        default=fields.Date.today,
    )
    state = fields.Selection(
        [("draft", "Draft"), ("submitted", "Submitted"), ("amended", "Amended")],
        string="State",
        default="draft",
        required=True,
    )
    notes = fields.Text(string="Notes")
    total_taxable_base = fields.Monetary(
        string="Total Taxable Base",
        currency_field="currency_id",
    )
    total_vat = fields.Monetary(
        string="Total VAT Amount",
        currency_field="currency_id",
    )
    currency_id = fields.Many2one(
        "res.currency",
        related="company_id.currency_id",
        string="Currency",
    )

    @api.constrains("date_from", "date_to")
    def _check_dates(self):
        for rec in self:
            if rec.date_from > rec.date_to:
                raise ValidationError(
                    "UVA period start date must be before the end date."
                )

    def action_submit(self):
        for rec in self:
            if rec.state != "draft":
                raise UserError("Only draft UVA periods can be submitted.")
            rec.state = "submitted"
            if rec.company_id.at_uva_lock_posted:
                # Lock all journal entries in this period
                moves = self.env["account.move"].search(
                    [
                        ("date", ">=", rec.date_from),
                        ("date", "<=", rec.date_to),
                        ("state", "=", "posted"),
                        ("company_id", "=", rec.company_id.id),
                    ]
                )
                moves.write({"restrict_mode_hash_table": True})

    def action_amend(self):
        for rec in self:
            if rec.state == "submitted":
                rec.state = "amended"
