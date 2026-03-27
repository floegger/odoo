# Part of Odoo. See LICENSE file for full copyright and licensing details.
{
    "name": "Austria - Accounting (Extended)",
    "version": "1.0.0",
    "author": "Custom",
    "category": "Accounting/Localizations",
    "summary": "Austrian accounting laws, UVA, ZM, timesheet invoicing",
    "description": """
Austria Extended Accounting
============================
Extends the Austrian localization (l10n_at) with:

* Mandatory invoice fields per UGB § 11 and UStG § 11 validation
* Reverse charge (Reverse Charge / Steuerschuldwechsel) automation
* UVA (Umsatzsteuervoranmeldung) period locking & export helper
* ZM (Zusammenfassende Meldung) line validation
* Timesheet-to-invoice integration with Austrian legal notes
* Journal locking per Austrian fiscal year obligations (BAO § 132)
* Kleinunternehmer (small business) exemption toggle
* Company-level UID (Umsatzsteuer-Identifikationsnummer) enforcement
* Skonto (early payment discount) proper tax correction per UStG § 16
""",
    "website": "https://www.odoo.com",
    "depends": [
        "account",
        "l10n_at",
        "hr_timesheet",
        "sale_timesheet",
        "account_edi_ubl_cii",
        "base_vat",
    ],
    "data": [
        "security/ir.model.access.csv",
        "data/at_accounting_data.xml",
        "views/account_move_views.xml",
        "views/account_journal_views.xml",
        "views/res_company_views.xml",
        "views/res_config_settings_views.xml",
        "views/hr_timesheet_views.xml",
        "wizard/at_uva_wizard_views.xml",
        "wizard/at_zm_wizard_views.xml",
        "wizard/at_timesheet_invoice_wizard_views.xml",
        "report/at_invoice_report_templates.xml",
    ],
    "installable": True,
    "auto_install": False,
    "application": False,
    "license": "LGPL-3",
}
