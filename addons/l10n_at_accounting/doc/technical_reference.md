# Technical Reference — l10n_at_accounting

> Developer-facing documentation for extending, customising, and testing the module.

---

## Table of Contents

1. [Module Architecture](#module-architecture)
2. [File Structure](#file-structure)
3. [Model API Reference](#model-api-reference)
   - [res.company extensions](#rescompany-extensions)
   - [account.move extensions](#accountmove-extensions)
   - [account.move.line extensions](#accountmoveline-extensions)
   - [account.journal extensions](#accountjournal-extensions)
   - [account.analytic.line extensions](#accountanalyticline-extensions)
   - [at.uva.period](#atuvperiod)
   - [at.uva.wizard](#atuavawizard)
   - [at.zm.wizard](#atzmwizard)
   - [at.timesheet.invoice.wizard](#attimesheetinvoicewizard)
4. [Key Methods](#key-methods)
5. [Computed Field Dependency Graph](#computed-field-dependency-graph)
6. [Extension Points](#extension-points)
7. [Security Model](#security-model)
8. [XML ID Reference](#xml-id-reference)
9. [Writing Tests](#writing-tests)
10. [Coding Conventions](#coding-conventions)

---

## Module Architecture

The module follows the standard Odoo addon layout and relies entirely on model
inheritance (`_inherit`) — it does not define any new base models except for
`at.uva.period` and the five transient wizard models. This means every feature
can be overridden or extended by a third addon without touching this module's
source code.

```
l10n_at_accounting
│
├── Persistent models (new)
│   └── at.uva.period          ← UVA period lifecycle + BAO § 132 locking
│
├── Transient models (new)
│   ├── at.uva.wizard          ← UVA calculation + submission wizard
│   ├── at.uva.wizard.line     ← KZ-level breakdown lines (populated in future)
│   ├── at.zm.wizard           ← ZM data preparation wizard
│   ├── at.zm.wizard.line      ← Per-partner ZM lines
│   ├── at.zm.wizard.warning   ← Missing-UID warnings
│   ├── at.timesheet.invoice.wizard       ← Batch timesheet billing wizard
│   └── at.timesheet.invoice.wizard.line  ← Preview lines
│
└── Model extensions (_inherit)
    ├── res.company                  ← AT company fields
    ├── res.config.settings          ← Settings form proxy fields
    ├── account.move                 ← Invoice classification, validation, Skonto
    ├── account.move.line            ← KZ tax code extraction
    ├── account.journal              ← UVA period relation + submission day
    └── account.analytic.line        ← Billability, rates, invoice linkage
```

All Austrian-specific fields are prefixed with `at_` to avoid collisions with
core fields and other localization modules.

---

## File Structure

```
addons/l10n_at_accounting/
│
├── __init__.py
├── __manifest__.py
│
├── models/
│   ├── __init__.py
│   ├── account_journal.py         # AccountJournal + AtUvaPeriod
│   ├── account_move.py            # AccountMove — main invoice logic
│   ├── account_move_line.py       # AccountMoveLine — KZ code
│   ├── hr_timesheet.py            # AccountAnalyticLine — billing
│   ├── res_company.py             # ResCompany — AT settings
│   └── res_config_settings.py     # ResConfigSettings — proxy fields
│
├── wizard/
│   ├── __init__.py
│   ├── at_uva_wizard.py
│   ├── at_uva_wizard_views.xml
│   ├── at_zm_wizard.py
│   ├── at_zm_wizard_views.xml
│   ├── at_timesheet_invoice_wizard.py
│   └── at_timesheet_invoice_wizard_views.xml
│
├── views/
│   ├── account_journal_views.xml
│   ├── account_move_views.xml
│   ├── hr_timesheet_views.xml
│   ├── res_company_views.xml
│   └── res_config_settings_views.xml
│
├── report/
│   └── at_invoice_report_templates.xml
│
├── data/
│   └── at_accounting_data.xml     # Sequences, actions, menu items
│
├── security/
│   └── ir.model.access.csv
│
└── doc/
    ├── technical_reference.md     ← this file
    └── (see also README.md in module root)
```

---

## Model API Reference

### `res.company` extensions

**File:** `models/res_company.py`

#### Fields

| Field name | Type | Default | Description |
|---|---|---|---|
| `at_kleinunternehmer` | `Boolean` | `False` | Activates Kleinunternehmer regime (UStG § 6 Abs. 1 Z 27) |
| `at_kleinunternehmer_revenue_limit` | `Monetary` | `35000.0` | Annual net revenue ceiling; constrained to be positive |
| `at_uid_number` | `Char` (related → `vat`) | — | Read/write alias of `vat`; surfaced for context |
| `at_fnr` | `Char` | — | Firmenbuchnummer (UGB § 14) |
| `at_firmenbuchgericht` | `Char` | — | Competent commercial court |
| `at_dvr_number` | `Char` | — | Data processing register number |
| `at_uva_lock_posted` | `Boolean` | `True` | Lock entries on UVA submission (BAO § 132) |
| `at_skonto_tax_correction` | `Boolean` | `True` | Enable automatic § 16 corrective entry |
| `at_reverse_charge_account_id` | `Many2one → account.account` | — | RC payable account (typically 3510) |
| `at_reverse_charge_receivable_account_id` | `Many2one → account.account` | — | RC input-tax account (typically 2500) |

#### Constraints

| Method | Fields watched | Behaviour |
|---|---|---|
| `_check_kleinunternehmer_vat` | `at_kleinunternehmer`, `vat` | Advisory only — logs but does not raise; UID may still be needed for cross-border |
| `_check_revenue_limit` | `at_kleinunternehmer_revenue_limit` | Raises `ValidationError` if value ≤ 0 |

---

### `account.move` extensions

**File:** `models/account_move.py`

#### Module-level constants

```python
AT_VAT_RATES = {20: '...', 13: '...', 10: '...', 0: '...'}
CUSTOMER_INVOICE_TYPES = {'out_invoice', 'out_refund'}
VENDOR_INVOICE_TYPES   = {'in_invoice',  'in_refund'}
```

These constants are importable by other modules:

```python
from odoo.addons.l10n_at_accounting.models.account_move import (
    CUSTOMER_INVOICE_TYPES,
    VENDOR_INVOICE_TYPES,
    AT_VAT_RATES,
)
```

#### Fields

| Field | Type | Stored | Depends on |
|---|---|---|---|
| `at_invoice_type` | `Selection` | ✓ | `partner_id`, `fiscal_position_id`, `move_type`, `tax_ids`, `company_id.at_kleinunternehmer` |
| `at_legal_notice` | `Text` | ✓ (editable) | `at_invoice_type`, `at_skonto_percent`, `at_skonto_days`, `company_id.at_fnr`, `company_id.at_firmenbuchgericht` |
| `at_uid_partner` | `Char` (related) | ✗ | `partner_id.vat` |
| `at_skonto_percent` | `Float` | ✓ | — |
| `at_skonto_days` | `Integer` | ✓ | — |
| `at_leistungszeitraum_start` | `Date` | ✓ | — |
| `at_leistungszeitraum_end` | `Date` | ✓ | — |
| `at_reverse_charge` | `Boolean` | ✓ | `invoice_line_ids.tax_ids`, `fiscal_position_id` |
| `at_zm_relevant` | `Boolean` | ✓ | `at_invoice_type`, `partner_id` |
| `at_timesheet_ids` | `Many2many → account.analytic.line` | ✓ | — |
| `at_timesheet_hours` | `Float` | ✓ | `at_timesheet_ids.unit_amount` |

The Many2many relation table is named `at_invoice_timesheet_rel` with columns
`invoice_id` and `timesheet_id`.

#### `at_invoice_type` selection values

```python
[
    ('standard',             'Standard Invoice (Rechnung)'),
    ('kleinbetragsrechnung', 'Small-Amount Invoice (Kleinbetragsrechnung ≤ EUR 400)'),
    ('reverse_charge',       'Reverse Charge (Steuerschuldwechsel)'),
    ('ig_lieferung',         'Intra-Community Supply (ig. Lieferung)'),
    ('ig_erwerb',            'Intra-Community Acquisition (ig. Erwerb)'),
    ('export',               'Export (Ausfuhrlieferung)'),
    ('kleinunternehmer',     'Kleinunternehmer (§ 6 Abs. 1 Z 27 UStG)'),
]
```

---

### `account.move.line` extensions

**File:** `models/account_move_line.py`

#### Fields

| Field | Type | Stored | Depends on |
|---|---|---|---|
| `at_tax_code` | `Char` | ✓ | `tax_ids`, `tax_tag_ids` |

The field extracts Kennzahl codes from `account.account.tag` records whose
`.name` contains the substring `KZ` (case-insensitive). Tags are expected to
follow the naming convention used by `l10n_at`, e.g. `KZ 022`, `KZ 029`.

Multiple codes per line are joined with `, ` and sorted alphabetically:
`KZ 022, KZ 060`.

---

### `account.journal` extensions

**File:** `models/account_journal.py` (first class: `AccountJournal`)

#### Fields

| Field | Type | Description |
|---|---|---|
| `at_uva_period_ids` | `One2many → at.uva.period` | History of UVA submissions for this journal |
| `at_uva_submission_day` | `Integer` (default `15`) | Statutory submission deadline day of month |

#### Methods

```python
def action_open_at_uva_wizard(self) -> dict
```

Opens the UVA wizard in a new dialog, pre-filling `default_journal_id` and
`default_company_id` from `self`. Intended for the button in the journal form
**UVA (AT)** tab.

---

### `at.uva.period`

**File:** `models/account_journal.py` (second class: `AtUvaPeriod`)

```
_name    = 'at.uva.period'
_order   = 'date_from desc'
```

#### State machine

```
draft ──[action_submit()]──► submitted ──[action_amend()]──► amended
```

`action_submit()` raises `UserError` if `state != 'draft'`.
`action_amend()` raises nothing; it is a no-op on non-submitted records.

#### Locking behaviour

When `action_submit()` is called and `company_id.at_uva_lock_posted` is `True`,
the method searches for all `account.move` records satisfying:

```python
[
    ('date',       '>=', rec.date_from),
    ('date',       '<=', rec.date_to),
    ('state',      '=',  'posted'),
    ('company_id', '=',  rec.company_id.id),
]
```

and writes `restrict_mode_hash_table = True` on each. This is the same
mechanism Odoo uses for its fiscal-year lock; it prevents any further editing
of those entries.

#### Constraint

`_check_dates`: raises `ValidationError` if `date_from > date_to`.

---

### `account.analytic.line` extensions

**File:** `models/hr_timesheet.py`

#### Fields

| Field | Type | Stored | Editable | Description |
|---|---|---|---|---|
| `at_billable` | `Boolean` | ✓ | ✓ | Include in invoice generation |
| `at_billing_rate` | `Float (10,2)` | ✓ | ✓ | EUR/h rate |
| `at_invoice_id` | `Many2one → account.move` | ✓ | (readonly) | Linked invoice |
| `at_invoiced` | `Boolean` | ✓ | — | Computed from `at_invoice_id` |
| `at_invoice_line_description` | `Char` | ✓ | ✓ | Auto-generated invoice text |

#### Onchange

`_onchange_employee_at_billing_rate`: fires when `employee_id` changes and
copies `employee_id.hourly_cost` into `at_billing_rate` when that attribute
exists (i.e. when `hr_hourly_cost` is installed).

#### Constraint

`_check_invoice_period`: called on write/create. Raises `ValidationError` if:

1. `at_invoice_id` is set, **and**
2. `date` falls within a `submitted` `at.uva.period` for the same company.

This prevents retroactive alteration of timesheet amounts that have already
been declared in a UVA.

#### Action method

```python
def action_create_at_invoice(self) -> dict
```

Called from the server action bound to the timesheet list view. Filters
`self` to billable, uninvoiced entries with a project; groups by
`project_id.partner_id`; creates one `out_invoice` per partner; returns a
window action dict that opens the created invoices.

Raises `ValidationError` if:
- No eligible entries are found.
- No invoices can be created (all projects lack a partner).

---

### `at.uva.wizard`

**File:** `wizard/at_uva_wizard.py`

```
_name    = 'at.uva.wizard'
_transient = True   (TransientModel)
```

#### Key behaviour of `_compute_uva_totals`

The compute method is triggered by `date_from`, `date_to`, and `company_id`.
It is a `store=False` compute on a transient model, so it re-executes on every
read. It:

1. Searches `account.move` for posted invoices/refunds in the period.
2. Splits lines into tax lines (`tax_line_id` set) and base lines (`tax_ids`
   set, `tax_line_id` not set, not a display line).
3. Accumulates:
   - `total_taxable_base` — absolute balance of outgoing base lines.
   - `total_vat_collected` — absolute balance of outgoing tax lines.
   - `total_input_vat` — absolute balance of incoming tax lines.
   - `vat_payable` — `total_vat_collected − total_input_vat`.

#### `action_confirm_uva`

1. Validates `date_from <= date_to`.
2. Checks for a non-amended duplicate period; raises `UserError` if found.
3. Creates an `at.uva.period` in state `draft`.
4. Calls `period.action_submit()` immediately.
5. Returns a form view action for the new period.

---

### `at.zm.wizard`

**File:** `wizard/at_zm_wizard.py`

```
_name = 'at.zm.wizard'
_transient = True
```

#### `_compute_zm_lines`

Searches for `out_invoice` / `out_refund` moves where `at_zm_relevant = True`
in the selected period for the selected company.

Grouping key: `partner_id.vat.upper().replace(' ', '')`.

Partners with an empty VAT field produce a `at.zm.wizard.warning` record
instead of a line. These warnings render as an amber alert box in the wizard
form view.

#### `action_export_zm`

Validates that at least one line exists, then returns a form view action for the
wizard itself. This method is the designated hook point for implementing
FinanzOnline XML generation — override it in a downstream module:

```python
class AtZmWizard(models.TransientModel):
    _inherit = 'at.zm.wizard'

    def action_export_zm(self):
        self.ensure_one()
        xml_bytes = self._generate_finanzoonline_xml()
        # return file download action
        ...

    def _generate_finanzoonline_xml(self) -> bytes:
        ...
```

---

### `at.timesheet.invoice.wizard`

**File:** `wizard/at_timesheet_invoice_wizard.py`

```
_name = 'at.timesheet.invoice.wizard'
_transient = True
```

#### `_compute_preview_lines`

Triggered by `date_from`, `date_to`, `company_id`, `partner_ids`,
`only_unbilled`. Builds the preview by searching `account.analytic.line`
with:

```python
[
    ('date',       '>=', date_from),
    ('date',       '<=', date_to),
    ('project_id', '!=', False),
    ('at_billable', '=', True),
    # + optionally: ('at_invoice_id', '=', False)
    # + optionally: ('project_id.partner_id', 'in', partner_ids)
]
```

For each timesheet, the billing rate is resolved as:
`ts.at_billing_rate or ts.employee_id.hourly_cost or 0.0`.

#### `action_create_invoices`

Groups timesheets by `project_id.partner_id.id`. For each partner:

1. Builds `invoice_line_ids` command list — one line per timesheet entry.
2. Creates `account.move` with `move_type='out_invoice'`.
3. Stamps `at_leistungszeitraum_start = self.date_from`,
   `at_leistungszeitraum_end = self.date_to`.
4. Sets `at_skonto_percent` and `at_skonto_days` from wizard fields.
5. Writes `at_invoice_id` back on the timesheet records.
6. Sets `invoice.at_timesheet_ids` via command `(6, 0, ids)`.

Returns a window action. If exactly one invoice was created, opens it directly
in form view; otherwise opens the list view filtered to the created invoices.

---

## Key Methods

### `AccountMove._compute_at_invoice_type()`

Classification priority (first matching rule wins):

```
1. company.at_kleinunternehmer AND out_invoice/out_refund  → 'kleinunternehmer'
2. _has_reverse_charge_taxes()                             → 'reverse_charge'
3. out_invoice AND _is_intracom_partner()                  → 'ig_lieferung'
4. in_invoice  AND _is_intracom_partner()                  → 'ig_erwerb'
5. _is_export_partner()                                    → 'export'
6. |amount_total_signed| <= 400.0                          → 'kleinbetragsrechnung'
7. (default)                                               → 'standard'
```

### `AccountMove._has_reverse_charge_taxes() → bool`

Returns `True` if **any** `tax_ids` on any `invoice_line_ids` satisfies:
- `tax.amount == 0`
- `tax.type_tax_use in ('sale', 'purchase')`
- At least one `invoice_repartition_line_ids` of type `'tax'` has an
  `account_id` set.

This matches Austrian reverse-charge tax templates in `l10n_at` (e.g.
`account_tax_template_sales_rev_charge_0_code021`).

### `AccountMove._is_intracom_partner(partner) → bool`

```python
eu_group = env.ref('base.europe')
return (
    partner.country_id in eu_group.country_ids
    and partner.country_id.code != 'AT'
)
```

Returns `False` if `eu_group` is not found (safe multi-instance behaviour).

### `AccountMove._is_export_partner(partner) → bool`

```python
eu_group = env.ref('base.europe')
return partner.country_id not in eu_group.country_ids
```

### `AccountMove._at_validate_invoice_fields()`

Called from `action_post()` override. Collects all violations into a list and
raises a single `ValidationError` with all messages joined by newlines, so the
user sees every problem at once rather than fixing them one at a time.

Guard conditions — the method returns immediately (no validation) if:
- `move_type` is not an invoice type, **or**
- `company_id.account_fiscal_country_id.code != 'AT'`.

### `AccountMove._at_create_skonto_tax_correction(payment_amount)`

Currently uses a hardcoded 20 % VAT rate for the correction split. For
invoices with mixed tax rates, override this method and implement proportional
splitting:

```python
class AccountMove(models.Model):
    _inherit = 'account.move'

    def _at_create_skonto_tax_correction(self, payment_amount):
        # your mixed-rate logic here
        ...
        return super()._at_create_skonto_tax_correction(payment_amount)
```

---

## Computed Field Dependency Graph

```
company_id.at_kleinunternehmer ─────────────────────┐
partner_id                ───────────────────────────┤
fiscal_position_id        ──────────────────────────►│
move_type                 ──────────────────────────►├──► at_invoice_type
tax_ids (lines)           ──────────────────────────►│              │
                                                     │              │
                                                     └──────────────┤
                                                                    │
at_invoice_type ────────────────────────────────────────────────────┤
at_skonto_percent ──────────────────────────────────────────────────┤
at_skonto_days ─────────────────────────────────────────────────────┤──► at_legal_notice
company_id.at_fnr ──────────────────────────────────────────────────┤
company_id.at_firmenbuchgericht ────────────────────────────────────┘

invoice_line_ids.tax_ids ───────────────────────────────────────────► at_reverse_charge
fiscal_position_id ─────────────────────────────────────────────────►

at_invoice_type ────────────────────────────────────────────────────► at_zm_relevant
partner_id ─────────────────────────────────────────────────────────►

at_timesheet_ids.unit_amount ───────────────────────────────────────► at_timesheet_hours

at_invoice_id (analytic line) ──────────────────────────────────────► at_invoiced
project_id, task_id, date, employee_id, name (analytic line) ───────► at_invoice_line_description

tax_ids, tax_tag_ids (move line) ───────────────────────────────────► at_tax_code
```

---

## Extension Points

### Adding a new invoice classification

1. Add the new key to the `at_invoice_type` `Selection` field by inheriting
   `account.move` and using `selection_add`:

```python
class AccountMove(models.Model):
    _inherit = 'account.move'

    at_invoice_type = fields.Selection(
        selection_add=[('my_type', 'My Custom Type')],
    )
```

2. Override `_compute_at_invoice_type` and insert your detection logic
   **before** calling `super()`, or call `super()` first and then override
   the result:

```python
    @api.depends(...)
    def _compute_at_invoice_type(self):
        super()._compute_at_invoice_type()
        for move in self:
            if my_condition(move):
                move.at_invoice_type = 'my_type'
```

3. Override `_compute_at_legal_notice` to add the corresponding notice text.

---

### Adding a new UStG § 11 validation check

Override `_at_validate_invoice_fields` and append to the `errors` list before
the final `if errors: raise` block:

```python
class AccountMove(models.Model):
    _inherit = 'account.move'

    def _at_validate_invoice_fields(self):
        # collect errors in the parent list first
        # We call super() but intercept the raise — not straightforward.
        # Better: add checks in a separate method and call it from action_post.
        pass

    def action_post(self):
        for move in self.filtered(
            lambda m: m.move_type in ('out_invoice', 'out_refund',
                                       'in_invoice', 'in_refund')
        ):
            move._my_extra_at_validation()
        return super().action_post()

    def _my_extra_at_validation(self):
        self.ensure_one()
        if self.company_id.account_fiscal_country_id.code != 'AT':
            return
        if not self.ref:
            raise ValidationError('Purchase order reference is required.')
```

---

### Implementing FinanzOnline ZM XML export

```python
# In your downstream module:
from lxml import etree

class AtZmWizard(models.TransientModel):
    _inherit = 'at.zm.wizard'

    def action_export_zm(self):
        self.ensure_one()
        if not self.line_ids:
            raise UserError('No ZM lines to export.')
        xml_bytes = self._build_finanzoonline_xml()
        attachment = self.env['ir.attachment'].create({
            'name': f'ZM_{self.date_from}_{self.date_to}.xml',
            'datas': base64.b64encode(xml_bytes),
            'mimetype': 'application/xml',
        })
        return {
            'type': 'ir.actions.act_url',
            'url': f'/web/content/{attachment.id}?download=true',
            'target': 'self',
        }

    def _build_finanzoonline_xml(self) -> bytes:
        root = etree.Element('ZMeldung', xmlns='...')
        # ... populate according to FinanzOnline XSD
        return etree.tostring(root, xml_declaration=True, encoding='UTF-8')
```

---

### Hooking Skonto correction into payment posting

```python
class AccountPayment(models.Model):
    _inherit = 'account.payment'

    def action_post(self):
        result = super().action_post()
        for payment in self:
            invoice = payment.reconciled_invoice_ids[:1]
            if invoice and invoice.at_skonto_percent:
                invoice._at_create_skonto_tax_correction(payment.amount)
        return result
```

---

## Security Model

Access rights are defined in `security/ir.model.access.csv`.

| Model | `account_user` | `account_manager` |
|---|---|---|
| `at.uva.period` | read only | full CRUD |
| `at.uva.wizard` | full CRUD | full CRUD |
| `at.uva.wizard.line` | full CRUD | full CRUD |
| `at.zm.wizard` | full CRUD | full CRUD |
| `at.zm.wizard.line` | full CRUD | full CRUD |
| `at.zm.wizard.warning` | full CRUD | full CRUD |
| `at.timesheet.invoice.wizard` | full CRUD | full CRUD |
| `at.timesheet.invoice.wizard.line` | full CRUD | full CRUD |

All wizard models are transient (`TransientModel`), so records are
automatically garbage-collected by Odoo's `base.autovacuum` cron and pose no
long-term data exposure risk.

The `at.uva.period` model carries financial data that influences BAO § 132
locking. Only `account_manager`-group users can create, modify, or delete
period records. `account_user` can view them for reference.

No record rules (`ir.rule`) are currently defined beyond Odoo's built-in
multi-company isolation (records are scoped to `company_id` via the journal
relation). Add explicit record rules in a downstream module if your deployment
requires additional row-level security.

---

## XML ID Reference

### Actions

| XML ID | Model | Description |
|---|---|---|
| `l10n_at_accounting.action_at_uva_wizard` | `ir.actions.act_window` | Open UVA wizard |
| `l10n_at_accounting.action_at_zm_wizard` | `ir.actions.act_window` | Open ZM wizard |
| `l10n_at_accounting.action_at_timesheet_invoice_wizard` | `ir.actions.act_window` | Open timesheet invoice wizard |
| `l10n_at_accounting.action_at_uva_period` | `ir.actions.act_window` | List of UVA periods |
| `l10n_at_accounting.action_at_create_invoice_from_timesheet` | `ir.actions.server` | Server action bound to timesheet list |
| `l10n_at_accounting.action_at_timesheet_invoice_wizard_menu` | `ir.actions.act_window` | Timesheet menu entry action |

### Menus

| XML ID | Parent | Label |
|---|---|---|
| `l10n_at_accounting.menu_at_reporting` | `account.menu_finance_reports` | AT Reporting |
| `l10n_at_accounting.menu_at_uva` | `menu_at_reporting` | UVA (Umsatzsteuervoranmeldung) |
| `l10n_at_accounting.menu_at_zm` | `menu_at_reporting` | ZM (Zusammenfassende Meldung) |
| `l10n_at_accounting.menu_at_uva_periods` | `menu_at_reporting` | UVA Periods |
| `l10n_at_accounting.menu_at_timesheet_invoice` | `account.menu_finance_entries` | Invoice Timesheets (AT) |
| `l10n_at_accounting.menu_at_timesheet_invoice_ts` | `hr_timesheet.menu_timesheets_main` | Invoice Timesheets (AT) |

### Sequences

| XML ID | Code | Pattern |
|---|---|---|
| `l10n_at_accounting.seq_at_uva` | `at.uva.submission` | `UVA/{year}/{####}` |
| `l10n_at_accounting.seq_at_zm` | `at.zm.submission` | `ZM/{year}/{####}` |

### Views

| XML ID | Model | Inherits |
|---|---|---|
| `l10n_at_accounting.view_move_form_at_inherit` | `account.move` | `account.view_move_form` |
| `l10n_at_accounting.view_move_list_at_inherit` | `account.move` | `account.view_out_invoice_tree` |
| `l10n_at_accounting.view_account_journal_form_at_inherit` | `account.journal` | `account.view_account_journal_form` |
| `l10n_at_accounting.view_company_form_at_inherit` | `res.company` | `base.view_company_form` |
| `l10n_at_accounting.res_config_settings_view_form_at_inherit` | `res.config.settings` | `account.res_config_settings_view_form` |
| `l10n_at_accounting.hr_timesheet_line_form_at_inherit` | `account.analytic.line` | `hr_timesheet.hr_timesheet_line_form` |
| `l10n_at_accounting.hr_timesheet_line_tree_at_inherit` | `account.analytic.line` | `hr_timesheet.hr_timesheet_line_tree` |
| `l10n_at_accounting.view_at_uva_wizard_form` | `at.uva.wizard` | — |
| `l10n_at_accounting.view_at_uva_period_form` | `at.uva.period` | — |
| `l10n_at_accounting.view_at_uva_period_tree` | `at.uva.period` | — |
| `l10n_at_accounting.view_at_zm_wizard_form` | `at.zm.wizard` | — |
| `l10n_at_accounting.view_at_timesheet_invoice_wizard_form` | `at.timesheet.invoice.wizard` | — |

### Report templates

| XML ID | Inherits | Description |
|---|---|---|
| `l10n_at_accounting.report_invoice_at_legal_notice` | `account.report_invoice_document` | Injects AT legal block into invoice PDF |

---

## Writing Tests

Tests should be placed in `addons/l10n_at_accounting/tests/` and inherit from
`odoo.tests.common.TransactionCase` or `odoo.tests.common.SavepointCase`.

### Minimal test setup

```python
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError


class TestAtAccountingBase(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        # Activate the Austrian chart of accounts
        cls.company = cls.env['res.company'].create({
            'name': 'Test AT GmbH',
            'country_id': cls.env.ref('base.at').id,
            'vat': 'ATU12345678',
        })
        cls.env.user.company_ids |= cls.company
        cls.env.user.company_id = cls.company

        # Install the AT chart of accounts
        cls.env['account.chart.template'].try_loading('at', company=cls.company)

        cls.partner_at = cls.env['res.partner'].create({
            'name': 'Domestic Customer',
            'country_id': cls.env.ref('base.at').id,
            'vat': 'ATU87654321',
        })
        cls.partner_de = cls.env['res.partner'].create({
            'name': 'German Customer',
            'country_id': cls.env.ref('base.de').id,
            'vat': 'DE123456789',
        })

        cls.sales_journal = cls.env['account.journal'].search([
            ('type', '=', 'sale'),
            ('company_id', '=', cls.company.id),
        ], limit=1)

        cls.income_account = cls.env['account.account'].search([
            ('account_type', '=', 'income'),
            ('company_id', '=', cls.company.id),
        ], limit=1)
```

### Testing invoice validation

```python
def test_ustg_11_uid_required_above_10k(self):
    """UStG § 11 Abs. 1 Z 3a: recipient UID required for invoices > EUR 10,000."""
    partner_no_vat = self.env['res.partner'].create({
        'name': 'No UID Customer',
        'country_id': self.env.ref('base.at').id,
        # deliberately no vat
    })
    invoice = self.env['account.move'].create({
        'move_type': 'out_invoice',
        'partner_id': partner_no_vat.id,
        'journal_id': self.sales_journal.id,
        'invoice_line_ids': [(0, 0, {
            'name': 'Consulting services',
            'quantity': 1,
            'price_unit': 15000.0,
            'account_id': self.income_account.id,
        })],
    })
    with self.assertRaises(ValidationError, msg='Should require recipient UID'):
        invoice.action_post()

def test_ustg_11_passes_for_small_invoice(self):
    """Invoices ≤ EUR 400 (Kleinbetragsrechnung) do not require recipient UID."""
    invoice = self.env['account.move'].create({
        'move_type': 'out_invoice',
        'partner_id': self.partner_at.id,
        'journal_id': self.sales_journal.id,
        'invoice_line_ids': [(0, 0, {
            'name': 'Office supplies',
            'quantity': 1,
            'price_unit': 50.0,
            'account_id': self.income_account.id,
        })],
    })
    # Should not raise
    invoice.action_post()
    self.assertEqual(invoice.state, 'posted')
```

### Testing invoice classification

```python
def test_ig_lieferung_classification(self):
    """Outgoing invoice to EU partner (not AT) → 'ig_lieferung'."""
    invoice = self.env['account.move'].create({
        'move_type': 'out_invoice',
        'partner_id': self.partner_de.id,
        'journal_id': self.sales_journal.id,
        'invoice_line_ids': [(0, 0, {
            'name': 'Software licence',
            'quantity': 1,
            'price_unit': 1000.0,
            'account_id': self.income_account.id,
        })],
    })
    self.assertEqual(invoice.at_invoice_type, 'ig_lieferung')
    self.assertTrue(invoice.at_zm_relevant)

def test_kleinunternehmer_classification(self):
    self.company.at_kleinunternehmer = True
    invoice = self.env['account.move'].create({
        'move_type': 'out_invoice',
        'partner_id': self.partner_at.id,
        'journal_id': self.sales_journal.id,
        'invoice_line_ids': [(0, 0, {
            'name': 'Coaching',
            'quantity': 1,
            'price_unit': 200.0,
            'account_id': self.income_account.id,
        })],
    })
    self.assertEqual(invoice.at_invoice_type, 'kleinunternehmer')
    self.assertIn('§ 6 Abs. 1 Z 27', invoice.at_legal_notice)
```

### Testing UVA period locking

```python
def test_uva_submit_locks_entries(self):
    invoice = self.env['account.move'].create({...})
    invoice.action_post()
    self.assertFalse(invoice.restrict_mode_hash_table)

    period = self.env['at.uva.period'].create({
        'journal_id': self.sales_journal.id,
        'date_from': invoice.date,
        'date_to': invoice.date,
    })
    self.company.at_uva_lock_posted = True
    period.action_submit()

    self.assertEqual(period.state, 'submitted')
    self.assertTrue(invoice.restrict_mode_hash_table)

def test_uva_no_duplicate_submit(self):
    period = self.env['at.uva.period'].create({
        'journal_id': self.sales_journal.id,
        'date_from': '2024-01-01',
        'date_to': '2024-01-31',
    })
    period.action_submit()

    wizard = self.env['at.uva.wizard'].create({
        'company_id': self.company.id,
        'journal_id': self.sales_journal.id,
        'date_from': '2024-01-01',
        'date_to': '2024-01-31',
    })
    from odoo.exceptions import UserError
    with self.assertRaises(UserError):
        wizard.action_confirm_uva()
```

### Testing timesheet invoicing

```python
def test_timesheet_invoice_wizard_groups_by_partner(self):
    employee = self.env['hr.employee'].create({'name': 'Anna Musterfrau'})
    project = self.env['project.project'].create({
        'name': 'AT Project',
        'partner_id': self.partner_at.id,
        'allow_timesheets': True,
    })
    analytic = project.analytic_account_id

    ts1 = self.env['account.analytic.line'].create({
        'name': 'Day 1',
        'date': '2024-03-01',
        'unit_amount': 3.0,
        'at_billing_rate': 100.0,
        'project_id': project.id,
        'employee_id': employee.id,
        'account_id': analytic.id,
    })
    ts2 = self.env['account.analytic.line'].create({
        'name': 'Day 2',
        'date': '2024-03-05',
        'unit_amount': 5.0,
        'at_billing_rate': 100.0,
        'project_id': project.id,
        'employee_id': employee.id,
        'account_id': analytic.id,
    })

    wizard = self.env['at.timesheet.invoice.wizard'].create({
        'company_id': self.company.id,
        'journal_id': self.sales_journal.id,
        'date_from': '2024-03-01',
        'date_to': '2024-03-31',
        'invoice_date': '2024-03-31',
    })

    action = wizard.action_create_invoices()
    invoice = self.env['account.move'].browse(action['res_id'])

    self.assertEqual(invoice.partner_id, self.partner_at)
    self.assertEqual(invoice.at_leistungszeitraum_start.strftime('%Y-%m-%d'), '2024-03-01')
    self.assertEqual(invoice.at_leistungszeitraum_end.strftime('%Y-%m-%d'), '2024-03-31')
    self.assertEqual(len(invoice.invoice_line_ids), 2)
    self.assertTrue(ts1.at_invoiced)
    self.assertTrue(ts2.at_invoiced)
    self.assertEqual(ts1.at_invoice_id, invoice)
```

---

## Coding Conventions

This module follows all standard Odoo coding guidelines plus these
module-specific conventions:

### Field naming

All new fields added to existing Odoo models are prefixed with `at_`:

```python
# Good
at_fnr = fields.Char(...)
at_zm_relevant = fields.Boolean(...)

# Bad — collides with potential Odoo core or other localization fields
fnr = fields.Char(...)
zm_relevant = fields.Boolean(...)
```

### Model naming

New persistent models use the prefix `at.`:

```
at.uva.period
at.uva.wizard
at.zm.wizard
at.timesheet.invoice.wizard
```

### Legal references in docstrings and help text

Every field or method that implements a legal obligation must cite the
specific statute and paragraph in either the `help` string or the method
docstring:

```python
at_skonto_days = fields.Integer(
    help='Number of days within which the Skonto applies. '
         'Tax correction per UStG § 16 Abs. 1.',
)
```

### Avoiding hard-coded VAT rates

The 20 % rate used in `_at_create_skonto_tax_correction` is intentionally
noted in a comment as a simplification. Do not add new hard-coded tax rates
elsewhere — instead look up the applicable tax from the invoice lines or
from the company's default tax configuration.

### Translatable strings

All user-facing strings passed to `_()` must be string literals, not
f-strings or concatenations, so that the Odoo translation extraction tool
(`odoo-bin i18n-export`) can find them:

```python
# Good
raise UserError(_('Period start must be before period end.'))

# Bad — not extractable by the i18n tool
raise UserError(_(f'Start {date_from} must be before end.'))

# Correct way to interpolate
raise UserError(_('Start %s must be before end %s.') % (date_from, date_to))
```

### XML view inheritance

Use `<xpath>` expressions rather than attribute-based `position` shortcuts
wherever the target node is not uniquely identifiable by a `name` attribute
alone, to avoid accidental matches when core views change.

```xml
<!-- Preferred -->
<xpath expr="//page[@name='other_info']" position="before">
    ...
</xpath>

<!-- Acceptable only when the field name is unique in the view -->
<field name="invoice_date" position="after">
    ...
</field>
```
```

Now let me create the remaining documentation files: