# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    at_kleinunternehmer = fields.Boolean(
        related="company_id.at_kleinunternehmer",
        readonly=False,
        string="Kleinunternehmer (§ 6 Abs. 1 Z 27 UStG)",
    )
    at_kleinunternehmer_revenue_limit = fields.Monetary(
        related="company_id.at_kleinunternehmer_revenue_limit",
        readonly=False,
        currency_field="currency_id",
        string="Kleinunternehmer Revenue Limit",
    )
    at_fnr = fields.Char(
        related="company_id.at_fnr",
        readonly=False,
        string="Firmenbuchnummer (FN)",
    )
    at_firmenbuchgericht = fields.Char(
        related="company_id.at_firmenbuchgericht",
        readonly=False,
        string="Firmenbuchgericht",
    )
    at_dvr_number = fields.Char(
        related="company_id.at_dvr_number",
        readonly=False,
        string="DVR-Nummer",
    )
    at_uva_lock_posted = fields.Boolean(
        related="company_id.at_uva_lock_posted",
        readonly=False,
        string="Lock Entries After UVA Submission",
    )
    at_skonto_tax_correction = fields.Boolean(
        related="company_id.at_skonto_tax_correction",
        readonly=False,
        string="Automatic Skonto Tax Correction (UStG § 16)",
    )
    at_reverse_charge_account_id = fields.Many2one(
        related="company_id.at_reverse_charge_account_id",
        readonly=False,
        string="Reverse Charge Payable Account",
    )
    at_reverse_charge_receivable_account_id = fields.Many2one(
        related="company_id.at_reverse_charge_receivable_account_id",
        readonly=False,
        string="Reverse Charge Deductible Account",
    )
