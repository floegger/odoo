# l10n_at_accounting — Austria Extended Accounting

> **Odoo 17 · LGPL-3 · Localization: Austria (AT)**

Extends the standard Austrian localization (`l10n_at`) with comprehensive accounting compliance features required by Austrian law, including full invoice validation, VAT reporting workflows, and a deep integration between the timesheet and invoicing modules.

---

## Table of Contents

1. [Overview](#overview)
2. [Legal Basis](#legal-basis)
3. [Dependencies](#dependencies)
4. [Installation](#installation)
5. [Initial Configuration](#initial-configuration)
6. [Features](#features)
   - [Company Settings](#company-settings)
   - [Invoice Classification & Validation](#invoice-classification--validation)
   - [UVA – Umsatzsteuervoranmeldung](#uva--umsatzsteuervoranmeldung)
   - [ZM – Zusammenfassende Meldung](#zm--zusammenfassende-meldung)
   - [Timesheet Integration](#timesheet-integration)
   - [Skonto Tax Correction](#skonto-tax-correction)
   - [Invoice PDF Report](#invoice-pdf-report)
7. [Data Model Reference](#data-model-reference)
8. [Menu Structure](#menu-structure)
9. [Workflow Diagrams](#workflow-diagrams)
10. [Frequently Asked Questions](#frequently-asked-questions)
11. [Known Limitations](#known-limitations)
12. [Changelog](#changelog)

---

## Overview

Austrian businesses operating under the *Umsatzsteuergesetz* (UStG), *Unternehmensgesetzbuch* (UGB), and *Bundesabgabenordnung* (BAO) face a set of specific legal obligations that go beyond what the core Odoo `account` module provides out of the box. This module closes those gaps:

| Gap | This module's solution |
|---|---|
| Mandatory invoice fields (UStG § 11) | Field-level validation on `action_post()` |
| Kleinunternehmer exemption | Company toggle + legal-notice auto-text |
| Reverse charge automation | Auto-detection + warning banner + notice text |
| Intra-community supply tracking | Auto ZM-relevance flag on invoices |
| UVA period submission & locking | `at.uva.period` model + BAO § 132 lock |
| ZM data preparation | ZM wizard grouped by customer UID |
| Skonto tax correction | Corrective journal entry per UStG § 16 |
| Timesheet-to-invoice billing | Batch wizard with Leistungszeitraum |
| Firmenbuch on invoice footer | Company fields + QWeb report extension |

---

## Legal Basis

The following Austrian statutes govern the behaviour implemented in this module:

| Statute | Subject | Implemented feature |
|---|---|---|
| **UStG § 6 Abs. 1 Z 27** | Kleinunternehmer VAT exemption | Company toggle, invoice legal notice |
| **UStG § 10** | VAT rates (20 % / 13 % / 10 %) | Tax rate reference constants |
| **UStG § 11 Abs. 1** | Mandatory invoice content | `_at_validate_invoice_fields()` |
| **UStG § 11 Abs. 1 Z 3a** | Recipient UID for invoices > EUR 10,000 | UID validation at `action_post` |
| **UStG § 16 Abs. 1** | Tax base correction on Skonto | `_at_create_skonto_tax_correction()` |
| **UStG § 19 Abs. 1** | Reverse charge (Steuerschuldwechsel) | Auto-classification + legal notice |
| **UStG § 21 Abs. 1** | Monthly UVA submission deadline (15th) | `at_uva_submission_day` default |
| **UStG § 21 Abs. 2** | Quarterly UVA for small businesses | `period_type` selection |
| **UStG § 21 Abs. 3** | ZM filing obligation | ZM wizard |
| **BAO § 132** | Seven-year record retention / immutability | UVA period locking |
| **UGB § 14** | Firmenbuchnummer on business documents | Company fields + PDF footer |
| **Art. 7 UStG** | Intra-community supply exemption | `ig_lieferung` classification |

> **Disclaimer:** This module assists with compliance but does not replace qualified tax advice. Always consult a licensed Austrian tax advisor (*Steuerberater*) for your specific situation.

---

## Dependencies

```text
account               (Odoo core invoicing)
l10n_at               (Austrian chart of accounts + EKR 2010 + tax tags)
hr_timesheet          (Employee time tracking)
sale_timesheet        (Timesheet billing integration)
account_edi_ubl_cii   (UBL/CII e-invoicing — required for FinanzOnline readiness)
base_vat              (VAT number format validation)
```

All dependencies are standard Odoo community/enterprise modules. No third-party Python packages are required.

---

## Installation

1. Copy or symlink the `l10n_at_accounting` directory into your Odoo `addons` path.
2. Restart the Odoo server.
3. Navigate to **Settings → Activate developer mode**.
4. Navigate to **Apps**, search for `Austria Extended Accounting`, and click **Install**.

The module's `auto_install` flag is `False`, so it will not install automatically. You must install it manually after `l10n_at` is active.

---

## Initial Configuration

After installation, complete the following one-time setup steps:

### 1. Company Settings

Navigate to **Settings → Companies → [Your Company] → Österreich – Buchhaltung**.

| Field | Description | Example |
|---|---|---|
| **Firmenbuchnummer (FN)** | Commercial register number | `123456 f` |
| **Firmenbuchgericht** | Court of registration | `Wien` |
| **DVR-Nummer** | Data processing register number | `0123456` |
| **Kleinunternehmer** | Enable small-business VAT exemption | `☐` (off by default) |
| **Lock Entries After UVA Submission** | BAO § 132 immutability | `☑` (on by default) |
| **Automatic Skonto Tax Correction** | UStG § 16 correction entries | `☑` (on by default) |
| **Reverse Charge Payable Account** | Account 3510 (typical) | `3510` |
| **Reverse Charge Deductible Account** | Account 2500 (typical) | `2500` |

### 2. Settings Page (Quick Access)

The same fields are also accessible at **Accounting → Configuration → Settings → Österreich – Buchhaltungseinstellungen** without leaving the accounting application.

### 3. Journal UVA Submission Day

Open any sales journal (**Accounting → Configuration → Journals**), go to the **UVA (AT)** tab, and confirm the **UVA Submission Day of Month** (default: `15`, per UStG § 21 Abs. 1).

### 4. Employee Billing Rates

For timesheet invoicing, navigate to **Employees → [Employee]** and set the **Hourly Cost** field. This value is automatically pre-filled as the default billing rate on new timesheet entries.

---

## Features

### Company Settings

The module adds an **Österreich – Buchhaltung** page to the company form with the following field groups:

#### Firmenbuch / Registerangaben (UGB § 14)
- `at_fnr` — Firmenbuchnummer, printed on every invoice footer.
- `at_firmenbuchgericht` — The competent commercial court (e.g. *Handelsgericht Wien*).
- `at_dvr_number` — DVR number for data protection compliance.

#### Umsatzsteuer
- `at_uid_number` — Read-only mirror of the company VAT field; surfaced here for quick reference.
- `at_kleinunternehmer` — Enables the Kleinunternehmer regime. When active:
  - All outgoing invoices are classified as `kleinunternehmer`.
  - An information banner appears on every outgoing invoice form.
  - The legal notice `Gemäß § 6 Abs. 1 Z 27 UStG wird keine Umsatzsteuer berechnet` is auto-populated.
  - The UStG § 11 UID validation for the issuer is skipped.
- `at_kleinunternehmer_revenue_limit` — The annual net revenue threshold (default EUR 35,000). A `ValidationError` is raised if set to a non-positive value.

#### Buchhaltungsregeln
- `at_uva_lock_posted` — When enabled, all posted journal entries in a period are made immutable the moment the corresponding UVA period is submitted.
- `at_skonto_tax_correction` — Controls whether the automatic § 16 corrective entry is generated when a cash discount is taken.

---

### Invoice Classification & Validation

#### Automatic Classification (`at_invoice_type`)

Every customer and vendor invoice is automatically classified into one of the following categories. The value is recomputed whenever the partner, fiscal position, taxes, or company Kleinunternehmer setting changes.

| Classification | Trigger condition | Legal basis |
|---|---|---|
| `kleinunternehmer` | Company `at_kleinunternehmer` is enabled | UStG § 6 Abs. 1 Z 27 |
| `reverse_charge` | Any line tax has amount=0 % with a tax account | UStG § 19 Abs. 1 |
| `ig_lieferung` | Outgoing invoice, partner in EU but not AT | Art. 7 UStG |
| `ig_erwerb` | Incoming invoice, partner in EU but not AT | Art. 12 UStG |
| `export` | Partner country is outside the EU | UStG § 7 |
| `kleinbetragsrechnung` | Total ≤ EUR 400 | UStG § 11 Abs. 6 |
| `standard` | None of the above | UStG § 11 |

The classification badge is shown in both the form view (top area) and the invoice list view.

#### Warning Banners

Two inline alert banners appear on the invoice form when relevant:

- **Reverse Charge warning** (amber) — shown when `at_reverse_charge` is `True`.
- **Kleinunternehmer info** (blue) — shown when the invoice type is `kleinunternehmer`.

#### UStG § 11 Field Validation

The method `_at_validate_invoice_fields()` is called automatically inside `action_post()` for all invoice-type moves when the company's fiscal country is `AT`. It raises a `ValidationError` listing all violations before the invoice is posted.

| Validation | Threshold | Law reference |
|---|---|---|
| Company name present | Always | UStG § 11 Abs. 1 Z 1 |
| Recipient name + address | Invoices > EUR 400 | UStG § 11 Abs. 1 Z 2 |
| Issuer UID present (non-Kleinunternehmer) | Always | UStG § 11 Abs. 1 Z 3 |
| Recipient UID present | Invoices > EUR 10,000 | UStG § 11 Abs. 1 Z 3a |
| Invoice date set | Always | UStG § 11 Abs. 1 Z 4 |
| Sequential invoice number assigned | Always | UStG § 11 Abs. 1 Z 5 |
| Each line has a description | All non-display lines | UStG § 11 Abs. 1 Z 6 |
| At least one priced line exists | Always | UStG § 11 Abs. 1 Z 7 |

#### Austrian Invoice Tab

Every invoice form gains an **Österreich / AT** tab containing:

- **Leistungszeitraum** (service period): `at_leistungszeitraum_start` / `at_leistungszeitraum_end`
- **Customer UID-Nummer** (read-only, from partner record)
- **ZM Relevant** flag (read-only, computed)
- **Skonto** fields: percentage and number of days
- **Legal Notice** text area (auto-populated, editable)
- **Linked Timesheets** list: all timesheet entries billed through this invoice, with a total hours summary

---

### UVA – Umsatzsteuervoranmeldung

The UVA workflow manages the Austrian advance VAT return cycle from calculation to period locking.

#### The `at.uva.period` Model

Each submitted UVA period is stored as an `at.uva.period` record linked to a journal. The record tracks:

| Field | Description |
|---|---|
| `journal_id` | The sales or general journal |
| `date_from` / `date_to` | Period boundaries |
| `submission_date` | Date of submission to Finanzamt |
| `state` | `draft` → `submitted` → `amended` |
| `total_taxable_base` | Computed Bemessungsgrundlage |
| `total_vat` | Computed Umsatzsteuer amount |

#### State Transitions

```
draft ──[action_submit]──► submitted ──[action_amend]──► amended
```

- **`action_submit`**: Sets state to `submitted`. If the company has `at_uva_lock_posted = True`, all posted journal entries in the period are locked by setting `restrict_mode_hash_table = True` on each move (BAO § 132).
- **`action_amend`**: Sets state to `amended`, allowing the period to be resubmitted via a new UVA period record.

#### UVA Wizard (`at.uva.wizard`)

Accessed via **Accounting → AT Reporting → UVA (Umsatzsteuervoranmeldung)** or from the **UVA (AT)** tab of any journal.

The wizard computes the following totals live as you change the date range:

| Field | Calculation |
|---|---|
| **Bemessungsgrundlage** | Sum of absolute balances of invoice lines with taxes (outgoing) |
| **Umsatzsteuer** | Sum of absolute balances of tax lines on outgoing invoices |
| **Vorsteuer** | Sum of absolute balances of tax lines on incoming invoices |
| **Zahllast / Überschuss** | Umsatzsteuer − Vorsteuer |

Clicking **UVA einreichen und Periode sperren** creates the `at.uva.period` record and immediately calls `action_submit()`. Attempting to submit a period that already exists (and is not amended) raises a `UserError`.

**Period types:**
- **Monthly** — standard obligation per UStG § 21 Abs. 1 (default)
- **Quarterly** — available to smaller businesses per UStG § 21 Abs. 2

---

### ZM – Zusammenfassende Meldung

The ZM wizard prepares the EC Sales List required by UStG § 21 Abs. 3 for intra-community supplies and cross-border services.

Accessed via **Accounting → AT Reporting → ZM (Zusammenfassende Meldung)**.

#### How it works

1. Select the company and reporting period.
2. The wizard searches for all posted `out_invoice` / `out_refund` moves where `at_zm_relevant = True`.
3. Results are grouped by **customer UID-Nummer** (stripped of spaces, uppercased).
4. Invoices for partners without a UID generate a warning entry — these are invalid for ZM submission and must be corrected before filing.

#### ZM Lines

Each line in the summary contains:

| Field | Description |
|---|---|
| Customer | Partner name |
| UID-Nummer | Customer VAT number (e.g. `DE123456789`) |
| Country Code | ISO 3166-1 alpha-2 code (e.g. `DE`) |
| Net Amount | Sum of `amount_untaxed_signed` for all matching invoices |

#### Export

The **ZM exportieren (FinanzOnline)** button validates the data and is the integration point for FinanzOnline XML generation. The XML generation itself is to be implemented as a follow-on step (see [Known Limitations](#known-limitations)).

---

### Timesheet Integration

The module bridges the `hr_timesheet` and `account` modules with Austrian-specific billing logic.

#### Timesheet Fields Added to `account.analytic.line`

| Field | Type | Description |
|---|---|---|
| `at_billable` | Boolean | Whether this entry should be included in invoice generation (default: `True`) |
| `at_billing_rate` | Float (EUR/h) | Hourly billing rate; auto-filled from employee's `hourly_cost` on employee change |
| `at_invoice_id` | Many2one → `account.move` | The invoice this entry has been billed on (set automatically) |
| `at_invoiced` | Boolean (computed) | `True` when `at_invoice_id` is set |
| `at_invoice_line_description` | Char (computed, editable) | Auto-generated description combining project, task, date, employee, and note |

#### Auto-generated Invoice Line Description

The `at_invoice_line_description` field is computed as:

```
{Project Name} – {Task Name} – {DD.MM.YYYY} – {Employee Name} – {Timesheet Note}
```

Empty parts are omitted. The result is used verbatim as the invoice line description and can be manually overridden.

#### UVA Period Protection

A `@constrains` validator prevents modification of any timesheet entry that:
- is linked to an invoice (`at_invoice_id` is set), **and**
- falls within a UVA period that is in `submitted` state.

This ensures that the amounts reported in a submitted UVA cannot be silently altered by retroactive timesheet edits.

#### Quick Invoice from Timesheet List

In the timesheet list view, select one or more entries and use the **Action → Invoice Selected Timesheets (AT)** server action. This calls `action_create_at_invoice()` which:

1. Filters to billable, uninvoiced entries with a project.
2. Groups by project customer.
3. Creates one `out_invoice` per customer with:
   - Each timesheet as a separate invoice line (hours × billing rate).
   - `at_leistungszeitraum_start` / `_end` set to the min/max date of the entries.
4. Links the timesheets back to the invoice via `at_invoice_id` and `at_timesheet_ids`.

#### Timesheet Invoice Wizard

For batch billing with more control, use **Accounting → Invoice Timesheets (AT)** or **Timesheets → Invoice Timesheets (AT)**.

**Wizard fields:**

| Field | Description |
|---|---|
| Company | Defaults to current company |
| Sales Journal | Target journal for generated invoices |
| Leistungszeitraum von/bis | Timesheet date range filter; also stamped on every invoice |
| Rechnungsdatum | Invoice date (defaults to today) |
| Customers (Filter) | Optional: restrict to specific customers |
| Only Unbilled Entries | When enabled, skips already-invoiced timesheets |
| Include Detailed Description | When enabled, uses `at_invoice_line_description`; otherwise uses task/project name |
| Skonto (%) | Cash discount offered; written to `at_skonto_percent` on all generated invoices |
| Skonto Days | Written to `at_skonto_days` |

A live **preview table** updates as you change filters, showing each timesheet entry with its customer, project, task, employee, date, hours, rate, and amount. Total hours and total amount (excl. VAT) are shown as summary figures.

Clicking **Rechnungen erstellen** creates invoices grouped by customer, links the timesheets, and opens the resulting invoices.

---

### Skonto Tax Correction

Austrian VAT law (UStG § 16 Abs. 1) requires that when a cash discount (Skonto) is taken, the taxable base is reduced retroactively and the VAT amount must be corrected accordingly. This is unlike many other EU jurisdictions where VAT is calculated on the originally invoiced amount.

#### Configuration

Enable **Automatic Skonto Tax Correction** in company settings (on by default).

Set `at_skonto_percent` and `at_skonto_days` on an invoice — either manually in the **Österreich / AT** tab or via the Timesheet Invoice Wizard.

#### How the Correction Works

When `_at_create_skonto_tax_correction(payment_amount)` is called (triggered at payment registration), it creates a three-line corrective journal entry:

| Line | Account | Direction | Amount |
|---|---|---|---|
| Revenue reduction | Income account | Debit | Skonto net amount |
| VAT correction | VAT output account | Debit | VAT portion of Skonto |
| Receivable reduction | Partner receivable | Credit | Full Skonto amount |

The entry is immediately posted and references the original invoice number with the annotation `(UStG § 16)`.

> **Note:** The Skonto notice is also printed on the invoice PDF as a payment term advisory, as required by practice guidelines.

---

### Invoice PDF Report

The module extends the standard Odoo invoice QWeb template (`account.report_invoice_document`) with an Austrian-specific block that appears below the invoice information section. The block is only rendered when the company's fiscal country is `AT`.

#### Rendered Elements

| Element | Condition | Content |
|---|---|---|
| **Leistungszeitraum** | Either date field is set | `Leistungszeitraum: DD.MM.YYYY – DD.MM.YYYY` |
| **Skonto notice** | `at_skonto_percent > 0` | Full § 16 disclaimer with percentage and days |
| **Legal notice** | `at_legal_notice` is non-empty | Pre-formatted text block (white-space preserved) |
| **Firmenbuchnummer** | `at_fnr` is set | `FN {number} {court}` |
| **DVR number** | `at_dvr_number` is set | `DVR: {number}` |
| **Issuer UID** | UID present and not Kleinunternehmer | `UID: {vat}` |
| **Timesheet summary** | Timesheets are linked | `Verrechnete Leistungen: {hours} Stunden (Zeiterfassung)` |

---

## Data Model Reference

### New Models

#### `at.uva.period`

| Field | Type | Description |
|---|---|---|
| `journal_id` | Many2one `account.journal` | Parent journal (required) |
| `company_id` | Many2one `res.company` | Related via journal |
| `date_from` | Date | Period start |
| `date_to` | Date | Period end |
| `submission_date` | Date | Date of submission |
| `state` | Selection | `draft` / `submitted` / `amended` |
| `total_taxable_base` | Monetary | Bemessungsgrundlage |
| `total_vat` | Monetary | Umsatzsteuer |
| `notes` | Text | Free-text notes |

#### `at.uva.wizard` / `at.uva.wizard.line`

Transient models used by the UVA submission wizard. Not persisted beyond the wizard session.

#### `at.zm.wizard` / `at.zm.wizard.line` / `at.zm.wizard.warning`

Transient models used by the ZM wizard. Not persisted beyond the wizard session.

#### `at.timesheet.invoice.wizard` / `at.timesheet.invoice.wizard.line`

Transient models used by the timesheet invoice wizard. Not persisted beyond the wizard session.

### Model Extensions

#### `res.company`

New fields prefixed `at_*` — see [Company Settings](#company-settings).

#### `account.move` (Invoice / Journal Entry)

| Field | Type | Computed? | Description |
|---|---|---|---|
| `at_invoice_type` | Selection | ✓ (stored) | Austrian invoice classification |
| `at_legal_notice` | Text | ✓ (stored, editable) | Auto-generated legal notice |
| `at_uid_partner` | Char | ✓ (related) | Partner VAT number |
| `at_skonto_percent` | Float | — | Cash discount percentage |
| `at_skonto_days` | Integer | — | Cash discount payment window |
| `at_leistungszeitraum_start` | Date | — | Service period start |
| `at_leistungszeitraum_end` | Date | — | Service period end |
| `at_reverse_charge` | Boolean | ✓ (stored) | Reverse charge flag |
| `at_zm_relevant` | Boolean | ✓ (stored) | ZM filing flag |
| `at_timesheet_ids` | Many2many → `account.analytic.line` | — | Linked timesheets |
| `at_timesheet_hours` | Float | ✓ (stored) | Sum of linked timesheet hours |

#### `account.move.line` (Journal Entry Line)

| Field | Type | Computed? | Description |
|---|---|---|---|
| `at_tax_code` | Char | ✓ (stored) | KZ code extracted from tax tags |

#### `account.journal`

| Field | Type | Description |
|---|---|---|
| `at_uva_period_ids` | One2many → `at.uva.period` | UVA submission history |
| `at_uva_submission_day` | Integer | Day of month UVA is due (default 15) |

#### `account.analytic.line` (Timesheet)

| Field | Type | Computed? | Description |
|---|---|---|---|
| `at_billable` | Boolean | — | Include in billing |
| `at_billing_rate` | Float | — | EUR/h rate |
| `at_invoice_id` | Many2one → `account.move` | — | Linked invoice |
| `at_invoiced` | Boolean | ✓ (stored) | Billing status flag |
| `at_invoice_line_description` | Char | ✓ (stored, editable) | Invoice line text |

---

## Menu Structure

```
Accounting
├── AT Reporting
│   ├── UVA (Umsatzsteuervoranmeldung)    → opens at.uva.wizard
│   ├── ZM (Zusammenfassende Meldung)      → opens at.zm.wizard
│   └── UVA Periods                        → list of at.uva.period
└── Accounting Entries
    └── Invoice Timesheets (AT)            → opens at.timesheet.invoice.wizard

Timesheets
└── Invoice Timesheets (AT)                → opens at.timesheet.invoice.wizard
```

---

## Workflow Diagrams

### UVA Submission Workflow

```
      ┌─────────────────────────────┐
      │  Post invoices & entries    │
      │  throughout the month       │
      └──────────────┬──────────────┘
                     │
                     ▼
      ┌─────────────────────────────┐
      │  Open UVA Wizard            │
      │  Set period dates           │
      │  Review computed amounts    │
      └──────────────┬──────────────┘
                     │
                     ▼
      ┌─────────────────────────────┐
      │  Click "UVA einreichen"     │
      │  → at.uva.period created    │
      │  → state = draft            │
      └──────────────┬──────────────┘
                     │
                     ▼
      ┌─────────────────────────────┐
      │  action_submit()            │
      │  → state = submitted        │
      │  → entries LOCKED (BAO§132) │
      └──────────────┬──────────────┘
                     │
           ┌─────────┴─────────┐
           │  Correction needed?│
         No│                   │Yes
           ▼                   ▼
      ┌─────────┐        ┌──────────────┐
      │  Done   │        │ action_amend │
      └─────────┘        │ → amended    │
                         │ New UVA WZ   │
                         └──────────────┘
```

### Timesheet → Invoice Workflow

```
  Timesheets
  (account.analytic.line)
       │
       │  at_billable = True
       │  at_invoiced = False
       │  project_id.partner_id set
       │
       ▼
  ┌──────────────────────────────┐
  │  Timesheet Invoice Wizard    │
  │  Set date range              │
  │  Set invoice date            │
  │  Configure Skonto (optional) │
  │  Preview lines               │
  └──────────────┬───────────────┘
                 │
                 ▼
  ┌──────────────────────────────┐
  │  Group by project.partner_id │
  │  One invoice per customer    │
  └──────────────┬───────────────┘
                 │
                 ▼
  ┌──────────────────────────────┐
  │  account.move (out_invoice)  │
  │  ├─ Leistungszeitraum set    │
  │  ├─ at_skonto_* set          │
  │  ├─ at_legal_notice computed │
  │  └─ at_timesheet_ids linked  │
  └──────────────┬───────────────┘
                 │
                 ▼
  ┌──────────────────────────────┐
  │  Timesheets marked:          │
  │  at_invoice_id = invoice     │
  │  at_invoiced = True          │
  └──────────────────────────────┘
```

---

## Frequently Asked Questions

**Q: Does the module work for companies that are not in Austria?**

A: Most features are restricted to companies whose fiscal country is `AT`. The invoice validation in `_at_validate_invoice_fields()` explicitly checks `account_fiscal_country_id.code == 'AT'` before running. The report block also only renders for Austrian companies. You can safely install the module in a multi-company environment where some companies are not Austrian.

---

**Q: What happens if I install this module without `l10n_at`?**

A: `l10n_at` is listed as a dependency and will be installed automatically. Without it, the Austrian chart of accounts, tax templates, and KZ tax tags required for UVA computation are not available.

---

**Q: Can I use the Timesheet Invoice Wizard without `sale_timesheet`?**

A: No. `sale_timesheet` is a required dependency. If your Odoo instance does not use sales orders, you can still use the timesheet invoicing wizard — it does not require an existing sale order. The dependency is needed for the module to load correctly.

---

**Q: The ZM wizard shows a warning about missing UIDs. What do I do?**

A: Go to the customer record (**Accounting → Customers** or **Contacts**), open the partner, and enter their EU VAT number in the **VAT** field (e.g. `DE123456789`). Then re-open the ZM wizard. The warning will disappear once all ZM-relevant partners have UIDs.

---

**Q: I set Skonto on an invoice. When is the tax correction entry created?**

A: The method `_at_create_skonto_tax_correction()` is provided on `account.move` but must be called explicitly at payment time — for example, from a customised payment registration flow. The automated trigger at payment posting is a planned enhancement (see [Known Limitations](#known-limitations)).

---

**Q: Can I undo a submitted UVA period?**

A: Yes — click **Mark as Amended** on the `at.uva.period` record. This sets the state to `amended`, which removes the duplicate-submission guard. Note that it does **not** automatically unlock the journal entries (the hash-table lock remains as required by BAO § 132). To genuinely correct entries, you must work with the existing locked entries or use a subsequent period.

---

**Q: The Kleinunternehmer revenue limit shows EUR 35,000. Can I change it?**

A: Yes. The field `at_kleinunternehmer_revenue_limit` is configurable per company. In Austria the statutory limit is EUR 35,000 net per year (as of 2024, with a grace tolerance of 15 % in one out of five consecutive years). Adjust it if the limit changes or if you are managing companies in related jurisdictions with different thresholds.

---

## Known Limitations

| Area | Limitation | Planned resolution |
|---|---|---|
| **Skonto trigger** | `_at_create_skonto_tax_correction()` is not automatically called at payment registration; it must be invoked manually or from a custom payment flow | Wire into `account.payment` `action_post` override in a future release |
| **ZM XML export** | The FinanzOnline XML file is not yet generated; the button validates data and returns the wizard view | Implement `at.zm.wizard.action_export_zm()` with FinanzOnline XSD-compliant XML generation |
| **UVA e-filing** | Direct FinanzOnline web service submission is not implemented | Requires FinanzOnline API credentials and HTTPS integration |
| **KZ breakdown in UVA** | The `at.uva.wizard.line` model is defined but not currently populated; only totals are shown | Populate lines grouped by KZ code from `account.move.line.at_tax_code` |
| **Multi-currency UVA** | Non-EUR invoices are summed without conversion | Apply `res.currency._convert()` at computation time |
| **Kleinunternehmer check** | No automatic warning if annual revenue exceeds the configured limit | Add a scheduled action (`ir.cron`) that computes YTD revenue and sends an activity or email alert |
| **Reverse charge journal entry** | The auto-classification detects reverse-charge invoices but does not automatically create the double-sided RC journal entry | Implement as an `action_post` hook using `at_reverse_charge_account_id` and `at_reverse_charge_receivable_account_id` |

---

## Changelog

### 1.0.0 (initial release)

- Added `at.uva.period` model with `draft → submitted → amended` lifecycle and BAO § 132 entry locking.
- Added UVA Wizard (`at.uva.wizard`) with live computation of Bemessungsgrundlage, Umsatzsteuer, Vorsteuer, and Zahllast.
- Added ZM Wizard (`at.zm.wizard`) with UID-grouped lines and missing-UID warnings.
- Added Timesheet Invoice Wizard (`at.timesheet.invoice.wizard`) with live preview, Leistungszeitraum stamping, and Skonto fields.
- Added `at_*` fields to `account.move` for Austrian invoice classification, legal notice, service period, reverse charge, ZM relevance, and timesheet linkage.
- Added `at_tax_code` (KZ) computed field to `account.move.line`.
- Added `at_*` fields to `account.analytic.line` for billing rate, invoiced status, and invoice description.
- Added `at_*` fields to `res.company` and `res.config.settings` for Kleinunternehmer, Firmenbuch, DVR, and UVA settings.
- Extended `account.journal` with UVA period list and submission day.
- Extended invoice QWeb PDF report with Austrian legal block (Leistungszeitraum, Skonto, Firmenbuchnummer, UID, DVR, timesheet summary).
- UStG § 11 mandatory field validation on invoice posting.
- Skonto tax correction helper method per UStG § 16.
```

Now let me create the remaining documentation files in parallel: