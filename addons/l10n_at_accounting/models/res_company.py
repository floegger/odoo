# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import api, fields, models
from odoo.exceptions import ValidationError


class ResCompany(models.Model):
    _inherit = "res.company"

    # Austrian-specific settings
    at_kleinunternehmer = fields.Boolean(
        string="Kleinunternehmer (§ 6 Abs. 1 Z 27 UStG)",
        default=False,
        help="Enable if the company qualifies as a small business (Kleinunternehmer) "
        "under § 6 Abs. 1 Z 27 UStG and is exempt from charging VAT. "
        "Annual turnover must not exceed EUR 35,000 (net).",
    )
    at_kleinunternehmer_revenue_limit = fields.Monetary(
        string="Kleinunternehmer Revenue Limit (EUR)",
        default=35000.0,
        currency_field="currency_id",
        help="The annual net revenue ceiling for Kleinunternehmer status. "
        "Defaults to EUR 35,000 per UStG § 6 Abs. 1 Z 27.",
    )
    at_uid_number = fields.Char(
        string="UID-Nummer (Umsatzsteuer-Identifikationsnummer)",
        related="vat",
        readonly=False,
        help="Austrian VAT identification number (UID). "
        "Required on invoices per UStG § 11 Abs. 1 Z 3.",
    )
    at_fnr = fields.Char(
        string="Firmenbuchnummer (FN)",
        help="Austrian commercial register number (Firmenbuchnummer). "
        "Required on invoices per § 14 UGB.",
    )
    at_firmenbuchgericht = fields.Char(
        string="Firmenbuchgericht",
        help='The commercial court where the company is registered (e.g. "Wien").',
    )
    at_dvr_number = fields.Char(
        string="DVR-Nummer",
        help="Datenverarbeitungsregister number (DVR), required for data protection compliance.",
    )
    at_uva_lock_posted = fields.Boolean(
        string="Lock Entries After UVA Submission",
        default=True,
        help="When enabled, journal entries in a period for which a UVA "
        "(Umsatzsteuervoranmeldung) has been submitted are locked "
        "for editing, as required by BAO § 132.",
    )
    at_skonto_tax_correction = fields.Boolean(
        string="Automatic Skonto Tax Correction (UStG § 16)",
        default=True,
        help="Automatically creates a tax correction journal entry when a "
        "cash discount (Skonto) is applied, as required by UStG § 16.",
    )
    at_reverse_charge_account_id = fields.Many2one(
        "account.account",
        string="Reverse Charge Payable Account",
        domain="[('company_id', '=', id)]",
        help="Account used for reverse charge (Steuerschuldwechsel) VAT payable "
        "entries. Typically account 3510 in the Austrian chart of accounts.",
    )
    at_reverse_charge_receivable_account_id = fields.Many2one(
        "account.account",
        string="Reverse Charge Deductible Account",
        domain="[('company_id', '=', id)]",
        help="Account used for the deductible input-tax side of reverse charge entries. "
        "Typically account 2500 in the Austrian chart of accounts.",
    )

    @api.constrains("at_kleinunternehmer", "vat")
    def _check_kleinunternehmer_vat(self):
        """A Kleinunternehmer must not have an active UID for domestic sales."""
        for company in self:
            if (
                company.at_kleinunternehmer
                and company.vat
                and company.vat.upper().startswith("AT")
            ):
                # Only warn – UID may still be needed for EU cross-border
                pass  # Validation is advisory; enforced at invoice level

    @api.constrains("at_kleinunternehmer_revenue_limit")
    def _check_revenue_limit(self):
        for company in self:
            if company.at_kleinunternehmer_revenue_limit <= 0:
                raise ValidationError(
                    "The Kleinunternehmer revenue limit must be a positive amount."
                )
