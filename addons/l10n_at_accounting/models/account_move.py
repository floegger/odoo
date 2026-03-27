# Part of Odoo. See LICENSE file for full copyright and licensing details.
import logging

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError

_logger = logging.getLogger(__name__)

# Austrian VAT rates as defined in UStG
AT_VAT_RATES = {
    20: "Standard rate (20% – UStG § 10 Abs. 1)",
    13: "Intermediate rate (13% – UStG § 10 Abs. 3)",
    10: "Reduced rate (10% – UStG § 10 Abs. 2)",
    0: "Zero rate / exempt",
}

# Invoice types that are customer-facing (Ausgangsrechnungen)
CUSTOMER_INVOICE_TYPES = {"out_invoice", "out_refund"}
# Invoice types that are vendor-facing (Eingangsrechnungen)
VENDOR_INVOICE_TYPES = {"in_invoice", "in_refund"}


class AccountMove(models.Model):
    _inherit = "account.move"

    # ─── Austrian-specific invoice fields ────────────────────────────────────

    at_invoice_type = fields.Selection(
        selection=[
            ("standard", "Standard Invoice (Rechnung)"),
            (
                "kleinbetragsrechnung",
                "Small-Amount Invoice (Kleinbetragsrechnung ≤ EUR 400)",
            ),
            ("reverse_charge", "Reverse Charge (Steuerschuldwechsel)"),
            ("ig_lieferung", "Intra-Community Supply (ig. Lieferung)"),
            ("ig_erwerb", "Intra-Community Acquisition (ig. Erwerb)"),
            ("export", "Export (Ausfuhrlieferung)"),
            ("kleinunternehmer", "Kleinunternehmer (§ 6 Abs. 1 Z 27 UStG)"),
        ],
        string="AT Invoice Classification",
        compute="_compute_at_invoice_type",
        store=True,
        readonly=False,
        help="Austrian classification of the invoice for tax reporting purposes.",
    )
    at_legal_notice = fields.Text(
        string="Legal Notice (Rechnungshinweis)",
        compute="_compute_at_legal_notice",
        store=True,
        readonly=False,
        help="Mandatory legal text printed on the invoice. "
        "Auto-populated based on invoice classification.",
    )
    at_uid_partner = fields.Char(
        string="Customer UID-Nummer",
        related="partner_id.vat",
        readonly=True,
        help="The VAT number of the invoice recipient (UID). "
        "Required on invoices > EUR 10,000 per UStG § 11 Abs. 1 Z 3a.",
    )
    at_skonto_percent = fields.Float(
        string="Skonto (%)",
        default=0.0,
        digits=(5, 2),
        help="Cash discount percentage (Skonto) offered. "
        "When > 0 a tax correction entry will be created on payment "
        "per UStG § 16 Abs. 1.",
    )
    at_skonto_days = fields.Integer(
        string="Skonto Days",
        default=0,
        help="Number of days within which the Skonto applies.",
    )
    at_leistungszeitraum_start = fields.Date(
        string="Service Period Start (Leistungszeitraum von)",
        help="Start date of the service/delivery period. "
        "Required on invoices when different from invoice date per UStG § 11.",
    )
    at_leistungszeitraum_end = fields.Date(
        string="Service Period End (Leistungszeitraum bis)",
        help="End date of the service/delivery period.",
    )
    at_reverse_charge = fields.Boolean(
        string="Reverse Charge (Steuerschuldwechsel)",
        compute="_compute_at_reverse_charge",
        store=True,
        help="True when the invoice involves a reverse charge mechanism, "
        "i.e. the tax liability is transferred to the recipient.",
    )
    at_zm_relevant = fields.Boolean(
        string="ZM Relevant (Zusammenfassende Meldung)",
        compute="_compute_at_zm_relevant",
        store=True,
        help="True when this invoice must be included in the monthly/quarterly "
        "Zusammenfassende Meldung (ZM) report.",
    )
    at_timesheet_ids = fields.Many2many(
        "account.analytic.line",
        "at_invoice_timesheet_rel",
        "invoice_id",
        "timesheet_id",
        string="Linked Timesheets",
        domain=[("project_id", "!=", False)],
        help="Timesheet entries that have been billed via this invoice.",
    )
    at_timesheet_hours = fields.Float(
        string="Total Billed Hours",
        compute="_compute_at_timesheet_hours",
        store=True,
        help="Sum of hours from linked timesheet entries.",
    )

    # ─── Compute methods ─────────────────────────────────────────────────────

    @api.depends(
        "partner_id",
        "fiscal_position_id",
        "move_type",
        "tax_ids",
        "company_id.at_kleinunternehmer",
    )
    def _compute_at_invoice_type(self):
        for move in self:
            if move.move_type not in (
                "out_invoice",
                "out_refund",
                "in_invoice",
                "in_refund",
            ):
                move.at_invoice_type = False
                continue

            company = move.company_id
            partner = move.partner_id

            # Kleinunternehmer
            if company.at_kleinunternehmer and move.move_type in CUSTOMER_INVOICE_TYPES:
                move.at_invoice_type = "kleinunternehmer"
                continue

            # Reverse charge detection (tax tags contain KZ 021 / KZ 057 / KZ 066)
            if move._has_reverse_charge_taxes():
                move.at_invoice_type = "reverse_charge"
                continue

            # Intra-Community supply (ig. Lieferung) – partner in EU, not AT
            if move.move_type in CUSTOMER_INVOICE_TYPES and move._is_intracom_partner(
                partner
            ):
                move.at_invoice_type = "ig_lieferung"
                continue

            # Intra-Community acquisition (ig. Erwerb)
            if move.move_type in VENDOR_INVOICE_TYPES and move._is_intracom_partner(
                partner
            ):
                move.at_invoice_type = "ig_erwerb"
                continue

            # Export outside EU
            if move._is_export_partner(partner):
                move.at_invoice_type = "export"
                continue

            # Kleinbetragsrechnung (small-amount invoice ≤ EUR 400)
            if move.amount_total_signed and abs(move.amount_total_signed) <= 400.0:
                move.at_invoice_type = "kleinbetragsrechnung"
                continue

            move.at_invoice_type = "standard"

    @api.depends(
        "at_invoice_type",
        "at_skonto_percent",
        "at_skonto_days",
        "company_id.at_fnr",
        "company_id.at_firmenbuchgericht",
    )
    def _compute_at_legal_notice(self):
        for move in self:
            notices = []

            if move.at_invoice_type == "kleinunternehmer":
                notices.append(
                    "Gemäß § 6 Abs. 1 Z 27 UStG wird keine Umsatzsteuer berechnet "
                    "(Kleinunternehmerregelung)."
                )
            elif move.at_invoice_type == "reverse_charge":
                notices.append(
                    "Steuerschuldnerschaft des Leistungsempfängers "
                    "(Reverse Charge gem. § 19 Abs. 1 UStG)."
                )
            elif move.at_invoice_type == "ig_lieferung":
                notices.append(
                    "Steuerfreie innergemeinschaftliche Lieferung "
                    "gemäß Art. 7 UStG i.V.m. § 11 Abs. 1 Z 9 UStG."
                )
            elif move.at_invoice_type == "export":
                notices.append("Steuerfreie Ausfuhrlieferung gemäß § 7 UStG.")

            if move.at_skonto_percent > 0 and move.at_skonto_days > 0:
                notices.append(
                    f"Bei Zahlung innerhalb von {move.at_skonto_days} Tagen "
                    f"gewähren wir {move.at_skonto_percent:.2f}% Skonto. "
                    f"Im Falle der Inanspruchnahme des Skontos wird die "
                    f"Umsatzsteuer gem. § 16 Abs. 1 UStG berichtigt."
                )

            fnr = move.company_id.at_fnr
            gericht = move.company_id.at_firmenbuchgericht
            if fnr and gericht:
                notices.append(f"FN {fnr} {gericht}")
            elif fnr:
                notices.append(f"FN {fnr}")

            move.at_legal_notice = "\n".join(notices) if notices else False

    @api.depends("invoice_line_ids.tax_ids", "fiscal_position_id")
    def _compute_at_reverse_charge(self):
        for move in self:
            move.at_reverse_charge = move._has_reverse_charge_taxes()

    @api.depends("at_invoice_type", "partner_id")
    def _compute_at_zm_relevant(self):
        for move in self:
            move.at_zm_relevant = move.at_invoice_type in ("ig_lieferung", "ig_erwerb")

    @api.depends("at_timesheet_ids.unit_amount")
    def _compute_at_timesheet_hours(self):
        for move in self:
            move.at_timesheet_hours = sum(move.at_timesheet_ids.mapped("unit_amount"))

    # ─── Helper methods ───────────────────────────────────────────────────────

    def _has_reverse_charge_taxes(self):
        """Return True if any invoice line uses a reverse-charge tax."""
        self.ensure_one()
        for line in self.invoice_line_ids:
            for tax in line.tax_ids:
                # Reverse-charge taxes have 0% amount but post to a liability account
                if (
                    tax.amount == 0
                    and tax.type_tax_use in ("sale", "purchase")
                    and any(
                        r.account_id
                        for r in tax.invoice_repartition_line_ids
                        if r.repartition_type == "tax"
                    )
                ):
                    return True
        return False

    def _is_intracom_partner(self, partner):
        """Return True if the partner is in an EU country other than Austria."""
        if not partner or not partner.country_id:
            return False
        eu_group = self.env.ref("base.europe", raise_if_not_found=False)
        if not eu_group:
            return False
        return (
            partner.country_id in eu_group.country_ids
            and partner.country_id.code != "AT"
        )

    def _is_export_partner(self, partner):
        """Return True if the partner is outside the EU."""
        if not partner or not partner.country_id:
            return False
        eu_group = self.env.ref("base.europe", raise_if_not_found=False)
        if not eu_group:
            return False
        return partner.country_id not in eu_group.country_ids

    # ─── Validation (UStG § 11 mandatory fields) ─────────────────────────────

    def _at_validate_invoice_fields(self):
        """
        Validate Austrian mandatory invoice fields per UStG § 11.
        Called on invoice confirmation (action_post).
        """
        self.ensure_one()
        if self.move_type not in (
            "out_invoice",
            "out_refund",
            "in_invoice",
            "in_refund",
        ):
            return
        if self.company_id.account_fiscal_country_id.code != "AT":
            return

        errors = []

        # § 11 Abs. 1 Z 1 – Issuer name and address
        if not self.company_id.name:
            errors.append(_("Company name is required (UStG § 11 Abs. 1 Z 1)."))

        # § 11 Abs. 1 Z 2 – Recipient name and address (invoices > EUR 400)
        if abs(self.amount_total_signed or 0) > 400:
            if not self.partner_id:
                errors.append(
                    _(
                        "Customer/Vendor is required for invoices > EUR 400 "
                        "(UStG § 11 Abs. 1 Z 2)."
                    )
                )
            elif not self.partner_id.street and not self.partner_id.city:
                errors.append(
                    _(
                        "Customer/Vendor address is required for invoices > EUR 400 "
                        "(UStG § 11 Abs. 1 Z 2)."
                    )
                )

        # § 11 Abs. 1 Z 3 – Issuer UID (for non-Kleinunternehmer)
        if not self.company_id.at_kleinunternehmer:
            if not self.company_id.vat:
                errors.append(
                    _(
                        "Company UID-Nummer (VAT) is required on invoices "
                        "(UStG § 11 Abs. 1 Z 3)."
                    )
                )

        # § 11 Abs. 1 Z 3a – Recipient UID required when invoice > EUR 10,000
        if (
            self.move_type in CUSTOMER_INVOICE_TYPES
            and abs(self.amount_total_signed or 0) > 10000
        ):
            if not self.partner_id.vat:
                errors.append(
                    _(
                        "Customer UID-Nummer is required for invoices > EUR 10,000 "
                        "(UStG § 11 Abs. 1 Z 3a)."
                    )
                )

        # § 11 Abs. 1 Z 4 – Invoice date
        if not self.invoice_date:
            errors.append(_("Invoice date is required (UStG § 11 Abs. 1 Z 4)."))

        # § 11 Abs. 1 Z 5 – Consecutive invoice number
        if not self.name or self.name == "/":
            errors.append(
                _("Invoice number (consecutive) is required (UStG § 11 Abs. 1 Z 5).")
            )

        # § 11 Abs. 1 Z 6 – Quantity and description of goods/services
        for line in self.invoice_line_ids.filtered(lambda l: not l.display_type):
            if not line.name:
                errors.append(
                    _(
                        "Each invoice line must have a description "
                        "(UStG § 11 Abs. 1 Z 6). Line %s is missing one."
                    )
                    % (line.sequence or "?")
                )

        # § 11 Abs. 1 Z 7 – Net amount, tax rate, tax amount, gross amount
        if not self.invoice_line_ids.filtered(
            lambda l: not l.display_type and l.price_unit != 0
        ):
            errors.append(
                _(
                    "At least one invoice line with a price is required "
                    "(UStG § 11 Abs. 1 Z 7)."
                )
            )

        if errors:
            raise ValidationError("\n".join(errors))

    def action_post(self):
        """Override to inject Austrian invoice validation before posting."""
        for move in self.filtered(
            lambda m: (
                m.move_type in ("out_invoice", "out_refund", "in_invoice", "in_refund")
            )
        ):
            move._at_validate_invoice_fields()
        return super().action_post()

    # ─── Skonto tax correction (UStG § 16) ───────────────────────────────────

    def _at_create_skonto_tax_correction(self, payment_amount):
        """
        Create a corrective journal entry for Skonto tax adjustment
        as required by UStG § 16 Abs. 1.

        :param payment_amount: The amount paid (after applying Skonto).
        """
        self.ensure_one()
        if not self.company_id.at_skonto_tax_correction:
            return
        if not self.at_skonto_percent or self.at_skonto_percent <= 0:
            return
        if self.move_type not in CUSTOMER_INVOICE_TYPES:
            return

        skonto_amount = self.amount_total * (self.at_skonto_percent / 100.0)
        tax_correction = skonto_amount * (20.0 / 120.0)  # Standard 20% VAT

        correction_vals = {
            "move_type": "entry",
            "date": fields.Date.context_today(self),
            "journal_id": self.journal_id.id,
            "ref": _("Skonto tax correction for %s (UStG § 16)") % self.name,
            "company_id": self.company_id.id,
            "line_ids": [
                (
                    0,
                    0,
                    {
                        "name": _("Skonto tax correction – revenue reduction"),
                        "account_id": self.company_id.income_account_id.id,
                        "debit": skonto_amount - tax_correction,
                        "credit": 0.0,
                    },
                ),
                (
                    0,
                    0,
                    {
                        "name": _("Skonto tax correction – VAT reduction (UStG § 16)"),
                        "account_id": self.company_id.account_sale_tax_id.mapped(
                            "invoice_repartition_line_ids.account_id"
                        )[:1].id
                        or self.company_id.income_account_id.id,
                        "debit": tax_correction,
                        "credit": 0.0,
                    },
                ),
                (
                    0,
                    0,
                    {
                        "name": _("Skonto tax correction – receivable"),
                        "account_id": self.partner_id.property_account_receivable_id.id,
                        "debit": 0.0,
                        "credit": skonto_amount,
                    },
                ),
            ],
        }
        correction_move = self.env["account.move"].create(correction_vals)
        correction_move.action_post()
        _logger.info(
            "Created Skonto tax correction move %s for invoice %s",
            correction_move.name,
            self.name,
        )
        return correction_move
