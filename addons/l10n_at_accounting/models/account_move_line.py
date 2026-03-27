# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import api, fields, models


class AccountMoveLine(models.Model):
    _inherit = "account.move.line"

    at_tax_code = fields.Char(
        string="AT Tax Code (KZ)",
        compute="_compute_at_tax_code",
        store=True,
        help="The Austrian tax form Kennzahl (KZ) code derived from the tax tags "
        "on this line, used for UVA (U30/U1) reporting.",
    )

    @api.depends("tax_ids", "tax_tag_ids")
    def _compute_at_tax_code(self):
        """Extract the KZ code from the Austrian tax tags."""
        for line in self:
            codes = []
            for tag in line.tax_tag_ids:
                # Austrian tax tags are named like "KZ 022", "KZ 029", etc.
                name = tag.name or ""
                if "KZ" in name.upper():
                    # Extract the numeric part
                    parts = name.upper().split("KZ")
                    for part in parts[1:]:
                        code = part.strip().split()[0] if part.strip() else ""
                        if code.isdigit():
                            codes.append(f"KZ {code}")
            line.at_tax_code = ", ".join(sorted(set(codes))) if codes else False
