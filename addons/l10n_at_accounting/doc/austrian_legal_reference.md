# Austrian Legal Compliance Reference — l10n_at_accounting

> A structured reference of the Austrian statutes, ordinances, and administrative
> guidelines that govern the accounting, invoicing, and VAT reporting behaviour
> implemented in this module. Intended for accountants, tax advisors, and
> developers who need to understand the legal basis for each technical decision.

---

## Table of Contents

1. [Applicable Legal Framework](#applicable-legal-framework)
2. [Umsatzsteuergesetz (UStG) — VAT Act](#umsatzsteuergesetz-ustg--vat-act)
   - [§ 6 — Tax Exemptions (Steuerbefreiungen)](#-6--tax-exemptions-steuerbefreiungen)
   - [§ 7 — Export Supplies (Ausfuhrlieferungen)](#-7--export-supplies-ausfuhrlieferungen)
   - [§ 10 — Tax Rates (Steuersätze)](#-10--tax-rates-steuersätze)
   - [§ 11 — Invoicing Requirements (Rechnungslegungspflicht)](#-11--invoicing-requirements-rechnungslegungspflicht)
   - [§ 12 — Input Tax Deduction (Vorsteuerabzug)](#-12--input-tax-deduction-vorsteuerabzug)
   - [§ 16 — Changes to the Tax Base (Änderung der Bemessungsgrundlage)](#-16--changes-to-the-tax-base-änderung-der-bemessungsgrundlage)
   - [§ 19 — Tax Debtor / Reverse Charge (Steuerschuldner)](#-19--tax-debtor--reverse-charge-steuerschuldner)
   - [§ 21 — Assessment and Payment (Veranlagung und Vorauszahlung)](#-21--assessment-and-payment-veranlagung-und-vorauszahlung)
   - [Art. 7 — Intra-Community Supplies (Innergemeinschaftliche Lieferungen)](#art-7--intra-community-supplies-innergemeinschaftliche-lieferungen)
   - [Art. 12 — Intra-Community Acquisitions (Innergemeinschaftliche Erwerbe)](#art-12--intra-community-acquisitions-innergemeinschaftliche-erwerbe)
3. [Unternehmensgesetzbuch (UGB) — Commercial Code](#unternehmensgesetzbuch-ugb--commercial-code)
   - [§ 14 — Business Documents (Geschäftspapiere)](#-14--business-documents-geschäftspapiere)
   - [§ 189–§ 216 — Annual Financial Statements](#-189216--annual-financial-statements)
4. [Bundesabgabenordnung (BAO) — Federal Fiscal Code](#bundesabgabenordnung-bao--federal-fiscal-code)
   - [§ 131 — Bookkeeping Requirements (Bücher und Aufzeichnungen)](#-131--bookkeeping-requirements-bücher-und-aufzeichnungen)
   - [§ 132 — Retention Obligations (Aufbewahrungspflicht)](#-132--retention-obligations-aufbewahrungspflicht)
5. [Einkommensteuergesetz (EStG) — Income Tax Act](#einkommensteuergesetz-estg--income-tax-act)
6. [EU Directives and Regulations](#eu-directives-and-regulations)
7. [FinanzOnline Technical Requirements](#finanzoonline-technical-requirements)
8. [VAT Rate Quick Reference](#vat-rate-quick-reference)
9. [Invoice Content Checklist (UStG § 11)](#invoice-content-checklist-ustg--11)
10. [Compliance Decision Trees](#compliance-decision-trees)
11. [Glossary of Austrian Tax Terms](#glossary-of-austrian-tax-terms)

---

## Applicable Legal Framework

Austrian accounting and VAT law is a layered system of national statutes,
EU directives, and administrative guidelines. The module implements obligations
drawn from the following primary sources:

| Source | Full title | Abbreviation | Last significant update |
|---|---|---|---|
| Federal VAT Act | Umsatzsteuergesetz 1994 | UStG | BGBl. I Nr. 108/2022 |
| Commercial Code | Unternehmensgesetzbuch | UGB | BGBl. I Nr. 179/2023 |
| Federal Fiscal Code | Bundesabgabenordnung | BAO | BGBl. I Nr. 112/2012 |
| Corporate Income Tax Act | Körperschaftsteuergesetz 1988 | KStG | BGBl. I Nr. 62/2018 |
| Income Tax Act | Einkommensteuergesetz 1988 | EStG | BGBl. I Nr. 135/2022 |
| EU VAT Directive | Council Directive 2006/112/EC | MwStSystRL | OJ L 347, 11.12.2006 |
| EU Implementing Regulation | Council Reg. 282/2011 | — | OJ L 77, 23.3.2011 |

> **Currency:** All monetary thresholds in this document are in **EUR** and
> reflect the legal position as of the 2024 fiscal year. Verify current
> thresholds with the *Bundesministerium für Finanzen* (BMF) or a licensed
> *Steuerberater* before relying on them in production.

---

## Umsatzsteuergesetz (UStG) — VAT Act

### § 6 — Tax Exemptions (Steuerbefreiungen)

#### § 6 Abs. 1 Z 27 — Kleinunternehmerregelung (Small Business Exemption)

**What it says:** A domestic entrepreneur whose annual net turnover does not
exceed **EUR 35,000** is exempt from charging VAT on their supplies.

**Key conditions:**

- The threshold is calculated on **net** revenue (i.e. excluding any VAT that
  would have been due).
- A one-time overrun of up to **15 %** of the threshold is tolerated in any
  five-year period without losing exemption status.
- The Kleinunternehmer **may not** claim input tax deduction (Vorsteuerabzug)
  for their own purchases.
- The entrepreneur may voluntarily **opt in** to the normal VAT regime by
  submitting a declaration to the Finanzamt. This option is binding for
  **five years**.
- The exemption applies only to **domestic** supplies. Cross-border supplies
  (intra-community or to third countries) may still trigger registration and
  reporting obligations.

**Module implementation:**

```
res.company.at_kleinunternehmer = True
  → account.move.at_invoice_type = 'kleinunternehmer'  (for out_invoice)
  → at_legal_notice includes: "Gemäß § 6 Abs. 1 Z 27 UStG wird keine
    Umsatzsteuer berechnet (Kleinunternehmerregelung)."
  → UStG § 11 UID validation skipped for issuer
```

**Printed invoice notice (mandatory):**

> *Gemäß § 6 Abs. 1 Z 27 UStG wird keine Umsatzsteuer berechnet
> (Kleinunternehmerregelung).*

---

### § 7 — Export Supplies (Ausfuhrlieferungen)

**What it says:** Supplies of goods to destinations outside the European Union
are exempt from Austrian VAT at a 0 % rate, provided the exporter can prove
the goods have left the EU customs territory.

**Required documentation:**

- Export declaration (Ausfuhranmeldung) from the customs authority, or
- Carrier's receipt confirming export, or
- Commercial documentation demonstrating physical departure from the EU.

**Module implementation:**

```
account.move.at_invoice_type = 'export'
  (when partner.country_id not in base.europe.country_ids)
→ at_legal_notice includes:
  "Steuerfreie Ausfuhrlieferung gemäß § 7 UStG."
```

---

### § 10 — Tax Rates (Steuersätze)

Austria applies three positive VAT rates plus a zero rate:

| Rate | Legal basis | Principal supplies |
|---|---|---|
| **20 %** | § 10 Abs. 1 | General rate — all supplies not listed below |
| **13 %** | § 10 Abs. 3 | Art, live animals, plants, firewood, wine from own production, short-term accommodation (from 2016) |
| **10 %** | § 10 Abs. 2 | Food, books, pharmaceuticals, public transport, accommodation (long-term), agricultural supplies |
| **0 %** | § 6, Art. 7 | Exports, intra-community supplies, certain financial services |

**Reduced rate (10 %) — selected supplies (§ 10 Abs. 2):**

- Foodstuffs (Lebensmittel), incl. non-alcoholic beverages
- Books, brochures, newspapers, magazines (printed and electronic from 2020)
- Medicinal products, medical aids
- Domestic passenger transport
- Admission to cultural events (cinema, theatre, museums)
- Accommodation services (except short-term holiday lets)
- Agricultural goods (certain seeds, fertilisers, live animals)

**Intermediate rate (13 %) — selected supplies (§ 10 Abs. 3):**

- Works of art (Kunstgegenstände) and collectors' items
- Live animals and plants not covered by the 10 % rate
- Wood for fuel (Brennholz)
- Wine produced by the supplier at their own vineyard
- Short-term accommodation (up to 28 days)
- Admission to sports events
- Airport services

**Module constant reference:**

```python
AT_VAT_RATES = {
    20: 'Standard rate (20% – UStG § 10 Abs. 1)',
    13: 'Intermediate rate (13% – UStG § 10 Abs. 3)',
    10: 'Reduced rate (10% – UStG § 10 Abs. 2)',
     0: 'Zero rate / exempt',
}
```

---

### § 11 — Invoicing Requirements (Rechnungslegungspflicht)

This is the central provision governing what information must appear on an
Austrian invoice. The module's `_at_validate_invoice_fields()` method
enforces these requirements at the moment an invoice is confirmed.

#### § 11 Abs. 1 — Mandatory invoice content

An invoice (*Rechnung*) must contain **all** of the following elements:

| Z | Required element | Threshold | Module field/check |
|---|---|---|---|
| **Z 1** | Name and address of the **supplier** | Always | `company_id.name` check |
| **Z 2** | Name and address of the **recipient** | Invoices **> EUR 400** | `partner_id` + address check |
| **Z 3** | Supplier's **UID-Nummer** (VAT ID) | Always (except Kleinunternehmer) | `company_id.vat` check |
| **Z 3a** | Recipient's **UID-Nummer** | Invoices **> EUR 10,000** | `partner_id.vat` check |
| **Z 4** | **Invoice date** (Ausstellungsdatum) | Always | `invoice_date` check |
| **Z 5** | **Consecutive invoice number** (fortlaufende Nummer) | Always | `name != '/'` check |
| **Z 6** | **Quantity and description** of goods/services | Always | line `name` check |
| **Z 7** | **Net amount** per tax rate, applicable **tax rate**, resulting **tax amount**, and **gross total** | Always | non-zero line check |
| **Z 8** | Date of supply/service delivery if different from invoice date | Where applicable | `at_leistungszeitraum_*` fields |
| **Z 9** | For intra-community supplies: recipient's UID and note re. Art. 7 exemption | ig. Lieferung | auto legal notice |

#### § 11 Abs. 6 — Kleinbetragsrechnung (Simplified Invoice)

Invoices with a **gross total not exceeding EUR 400** are subject to
simplified requirements and need only contain:

- Supplier name and address
- Invoice date
- Description of goods/services
- Gross amount
- Applicable VAT rate (but not necessarily separate net/tax amounts)
- If applicable: note that no VAT is charged (Kleinunternehmer)

The module classifies these as `at_invoice_type = 'kleinbetragsrechnung'`
and skips the recipient-address and recipient-UID checks.

#### § 11 Abs. 7 — Electronic invoices

Electronic invoices have the same legal standing as paper invoices provided:

- Authenticity of origin and integrity of content are guaranteed.
- Odoo's standard e-invoice module (`account_edi_ubl_cii`) satisfies this
  requirement through digital signature or reliable audit trails.

#### Leistungszeitraum — Service Period

While not a standalone paragraph, the obligation to state the **date or period
of supply** when it differs from the invoice date is embedded in § 11 Abs. 1 Z 8.
This is particularly relevant for:

- Monthly service billing
- Timesheet-based invoicing (hours worked across a month)
- Subscription and retainer agreements

The module stores this as `at_leistungszeitraum_start` and
`at_leistungszeitraum_end` on `account.move` and prints it on the PDF invoice.

---

### § 12 — Input Tax Deduction (Vorsteuerabzug)

**What it says:** A VAT-registered entrepreneur may deduct input VAT
(Vorsteuer) paid on business purchases from the VAT they owe on their outputs,
provided:

1. They hold a valid invoice meeting all § 11 requirements.
2. The purchase is used for taxable business purposes.
3. The supplier is registered for VAT.

**Relevance to this module:**

- The UVA wizard distinguishes between **output VAT** (Umsatzsteuer, from
  outgoing invoices) and **input VAT** (Vorsteuer, from incoming invoices)
  when computing the Zahllast (net VAT payable).
- An invoice that does not meet § 11 requirements **cannot** serve as the basis
  for input tax deduction. This is the primary reason the module enforces
  strict § 11 validation — deficient invoices expose the customer to the risk
  of having their input tax claim rejected in an audit.

---

### § 16 — Changes to the Tax Base (Änderung der Bemessungsgrundlage)

#### § 16 Abs. 1 — Skonto (Cash Discount) Tax Correction

**What it says:** If the taxable base for a supply changes after the original
invoice has been issued — for example because a cash discount (Skonto) is
taken — **both** the supplier and the customer are obliged to make a
corresponding correction to the VAT amount.

**How it works in practice:**

Assume an invoice for EUR 1,200 gross (EUR 1,000 net + EUR 200 VAT at 20 %).
A 2 % Skonto is offered. If the customer pays within the discount period,
they pay EUR 1,176. The taxable base is now EUR 980, and the correct VAT is
EUR 196. Both parties must correct their VAT accounts by EUR 4.

**The Austrian position differs from Germany:** In Austria the correction is
**mandatory regardless** of whether the Skonto is actually taken. Some
interpretations require the correction to be made on the basis of the
*potential* discount. The module follows the conservative approach: the
correction is created only when the discount is demonstrably taken at payment.

**Module implementation:**

```
account.move.at_skonto_percent > 0
  → at_legal_notice includes Skonto advisory text
  → PDF invoice shows: "Bei Zahlung innerhalb von N Tagen gewähren wir X%
    Skonto. Im Falle der Inanspruchnahme des Skontos wird die Umsatzsteuer
    gem. § 16 Abs. 1 UStG berichtigt."
  → _at_create_skonto_tax_correction() called at payment time
```

**Corrective entry structure:**

```
DR  Income account          (net Skonto amount)
DR  VAT output account      (VAT portion of Skonto)
CR  Accounts receivable     (full gross Skonto amount)
```

---

### § 19 — Tax Debtor / Reverse Charge (Steuerschuldner)

#### § 19 Abs. 1 — Übertragung der Steuerschuld (Reverse Charge)

**What it says:** In certain transactions the VAT liability is transferred from
the supplier to the recipient of the supply. The supplier issues an invoice
without VAT; the recipient self-assesses the VAT (both as output tax and, if
eligible, as input tax in the same return).

**When reverse charge applies in Austria:**

| Scenario | Legal basis |
|---|---|
| Supply by a non-established foreign entrepreneur to an Austrian VAT-registered business | § 19 Abs. 1 second sentence |
| Construction services between VAT-registered contractors | § 19 Abs. 1a |
| Supply of gas, electricity, heat, cooling via networks | § 19 Abs. 1b |
| Supply of greenhouse gas emission certificates | § 19 Abs. 1c |
| Supply of mobile phones, integrated circuits, game consoles above EUR 5,000 | § 19 Abs. 1d |
| Supply of raw/semi-finished metals | § 19 Abs. 1e |

**Required invoice notice:**

> *Steuerschuldnerschaft des Leistungsempfängers (Reverse Charge gem. § 19
> Abs. 1 UStG).*

**Module implementation:**

```
account.move._has_reverse_charge_taxes() == True
  → at_invoice_type = 'reverse_charge'
  → at_reverse_charge = True
  → Warning banner on invoice form
  → at_legal_notice includes Reverse Charge text
```

Detection logic: a tax is classified as reverse-charge if its rate is 0 %,
it applies to sale or purchase transactions, and it has at least one
repartition line of type `'tax'` pointing to an account (meaning VAT is
posted despite the 0 % rate on the base).

#### UVA Reporting Codes for Reverse Charge

| KZ | Description |
|---|---|
| KZ 021 | Tax liability transferred to recipient (§ 19 Abs. 1 second sentence) |
| KZ 022 | Standard 20 % output VAT |
| KZ 057 | Input tax from intra-community acquisitions |
| KZ 066 | Input tax from reverse charge (§ 19 Abs. 1) |

---

### § 21 — Assessment and Payment (Veranlagung und Vorauszahlung)

#### § 21 Abs. 1 — Monthly UVA (Umsatzsteuervoranmeldung)

**What it says:** Every VAT-registered entrepreneur must:

1. Calculate their VAT liability for each **calendar month** (Voranmeldungszeitraum).
2. Submit a UVA declaration to the Finanzamt by the **15th day of the second
   month** following the reporting period (i.e. the January UVA is due by
   15 March).
3. Pay any VAT due (Zahllast) on the same date.
4. If the Finanzamt has granted a **permanent extension** (Dauerfristverlängerung),
   the deadline shifts to the 15th of the third month after the period.

**Module implementation:**

```
at.uva.period
  → date_from / date_to define the monthly period
  → submission_date records when submitted
  → at_uva_submission_day on account.journal = 15 (default, configurable)
```

#### § 21 Abs. 2 — Quarterly UVA

**What it says:** Entrepreneurs whose annual VAT liability in the preceding
year did **not exceed EUR 7,500** may apply to submit quarterly UVA
declarations instead of monthly ones.

**Module implementation:**

```
at.uva.wizard.period_type = 'quarterly'
  → date_from / date_to span a calendar quarter
```

#### § 21 Abs. 3 — Zusammenfassende Meldung (ZM)

**What it says:** Entrepreneurs who make intra-community supplies of goods or
cross-border services to other VAT-registered EU businesses must submit a
**Zusammenfassende Meldung** (ZM — EC Sales List) to the Finanzamt.

**Filing frequency:**

| Annual intra-community supply value | Filing frequency |
|---|---|
| ≤ EUR 100,000 in current and preceding year | Quarterly |
| > EUR 100,000 in any quarter | Monthly (immediately from that month) |

**Content requirements:**

Each ZM line must contain:
- The recipient's Member State code (2-letter ISO code)
- The recipient's UID-Nummer
- The total net value of supplies/services in the reporting period
- A transaction type indicator (goods, triangular transaction, services)

**Submission channel:** FinanzOnline (electronic mandatory for businesses
above the bookkeeping threshold; optional but recommended for all others).

**Deadline:** Same as the UVA — 15th of the second following month
(or 15th of the following month if submitted electronically via FinanzOnline).

**Module implementation:**

```
account.move.at_zm_relevant = True
  (computed when at_invoice_type in ('ig_lieferung', 'ig_erwerb'))

at.zm.wizard
  → groups invoices by partner UID
  → flags missing UIDs as warnings
  → action_export_zm() is the hook for FinanzOnline XML
```

#### § 21 Abs. 6 — Annual VAT Return (Jahresumsatzsteuererklärung)

**What it says:** In addition to monthly/quarterly UVAs, entrepreneurs must
file an **annual VAT return** (U1 or U30 form) by **30 April** of the following
year (or 30 June if filing electronically via FinanzOnline).

The annual return reconciles the sum of all UVA declarations with the actual
annual figures. Any difference is settled with the Finanzamt.

> The annual return is not directly implemented in this module version.
> The UVA period history stored in `at.uva.period` provides the data needed
> to prepare it.

---

### Art. 7 — Intra-Community Supplies (Innergemeinschaftliche Lieferungen)

**What it says:** A supply of goods to a VAT-registered business in another
EU Member State is exempt from Austrian VAT when:

1. The goods physically leave Austria and enter another EU Member State.
2. The recipient is registered for VAT in their Member State.
3. The recipient's UID has been verified in the **MIAS** (VAT Information
   Exchange System) system.
4. The supplier holds documentation proving the cross-border movement
   (CMR consignment note, freight invoice, etc.).

**Required invoice notice (§ 11 Abs. 1 Z 9):**

> *Steuerfreie innergemeinschaftliche Lieferung gemäß Art. 7 UStG
> i.V.m. § 11 Abs. 1 Z 9 UStG.*

**UVA reporting:** The net value is reported under **KZ 000** (total turnover)
and the applicable ZM code (e.g. KZ 017 for IG supplies of goods).

**Module implementation:**

```
account.move.at_invoice_type = 'ig_lieferung'
  (when move_type = 'out_invoice' AND partner in EU but not AT)
→ at_zm_relevant = True
→ legal notice includes Art. 7 text
```

---

### Art. 12 — Intra-Community Acquisitions (Innergemeinschaftliche Erwerbe)

**What it says:** An Austrian VAT-registered business that acquires goods from
a supplier in another EU Member State must self-assess Austrian VAT on the
acquisition (Erwerbsteuer) and simultaneously claim it as input tax (if
eligible). This results in a net zero VAT effect for fully taxable businesses.

**UVA reporting:** Reported under KZ 070 (taxable base for IG acquisitions)
and KZ 072 (VAT on IG acquisitions); input tax claimed under KZ 065.

**Module implementation:**

```
account.move.at_invoice_type = 'ig_erwerb'
  (when move_type = 'in_invoice' AND partner in EU but not AT)
→ at_zm_relevant = True
```

---

## Unternehmensgesetzbuch (UGB) — Commercial Code

### § 14 — Business Documents (Geschäftspapiere)

**What it says:** Every business document (Geschäftspapier) issued by a company
registered in the Austrian commercial register (*Firmenbuch*) must bear:

1. The company's full registered name (Firma) as it appears in the Firmenbuch.
2. The company's **Firmenbuchnummer** (commercial register number, e.g. `FN 123456 f`).
3. The **Firmenbuchgericht** (competent commercial court, e.g. *Handelsgericht Wien*).
4. The company's registered office (Sitz).

This obligation applies to **all** outgoing business documents, including:
invoices, order confirmations, delivery notes, letters, emails with commercial
content, and websites.

**Sole traders and partnerships** registered in the Firmenbuch are subject to
the same obligation. Unregistered sole traders (Einzelunternehmer below the
registration threshold) are exempt.

**Module implementation:**

```
res.company.at_fnr               → printed on invoice PDF footer
res.company.at_firmenbuchgericht → printed on invoice PDF footer
```

**PDF output example:**

> FN 123456 f Handelsgericht Wien

### § 189–§ 216 — Annual Financial Statements

Austrian commercial law requires companies above the bookkeeping threshold
(annual turnover > EUR 700,000 or other criteria under § 189 UGB) to prepare
annual financial statements (*Jahresabschluss*) following the **Grundsätze
ordnungsmäßiger Buchführung** (GoB — principles of proper bookkeeping).

The financial statements comprise:

- **Bilanz** (balance sheet)
- **Gewinn- und Verlustrechnung** (profit and loss account / GuV)
- **Anhang** (notes to the financial statements)
- For large companies: **Lagebericht** (management report)

The Austrian chart of accounts used by `l10n_at`
(*Einheitskontenrahmen 2010* — EKR 2010) is structured to facilitate
the preparation of these statements. The balance sheet tags (`Bilanz AAI1`,
`Bilanz ABI1`, etc.) on accounts map directly to the statutory balance sheet
positions under UGB § 224.

---

## Bundesabgabenordnung (BAO) — Federal Fiscal Code

### § 131 — Bookkeeping Requirements (Bücher und Aufzeichnungen)

**What it says:** Accounting records must be maintained in a manner that allows
a third party (tax inspector) to understand the business transactions within a
reasonable time. Records must be:

- **Complete** — every business transaction must be recorded.
- **Accurate** — entries must match the underlying documents.
- **Timely** — recorded without undue delay.
- **Orderly** — systematic, with clear references between vouchers and entries.
- **Indelible** — entries may not be erased; corrections must be made via
  new entries (Stornobuchungen), not by overwriting.

The indelibility requirement is the legal foundation for Odoo's
**chained hash integrity** feature (`restrict_mode_hash_table`).

### § 132 — Retention Obligations (Aufbewahrungspflicht)

**What it says:** All books, records, receipts, and other documents relevant
for taxation must be retained for **seven years** from the end of the calendar
year in which they were created. This includes:

- Journal entries and ledgers
- Source documents (invoices received and issued)
- Bank statements
- Contracts
- Electronic records and their supporting software/format documentation

For documents related to **real property** (Grundstücke), the retention period
is **22 years**.

**Electronic records** must remain accessible and machine-readable throughout
the retention period. Simply retaining PDF exports is acceptable only if the
underlying data can be reconstructed; ideally, the original database records
are preserved.

**Module implementation:**

The most direct manifestation of BAO § 132 in this module is the
**UVA period locking** mechanism:

```
at.uva.period.action_submit()
  (when company.at_uva_lock_posted = True)
  → account.move.restrict_mode_hash_table = True
     for all posted entries in the period
```

Once `restrict_mode_hash_table` is set, Odoo prevents any editing of the
entry and includes it in the hash chain that guarantees audit-trail integrity.
Attempting to modify such an entry through the UI or ORM raises an error.

**Practical implication:** After submitting a UVA, you cannot correct
a posting error by simply editing the original entry. You must either:
1. Post a **corrective journal entry** (Stornobuchung + new entry), or
2. Amend the UVA period and create a new submission for the corrected period.

---

## Einkommensteuergesetz (EStG) — Income Tax Act

While the module does not directly implement EStG provisions, two areas are
relevant to the timesheet and invoicing workflows:

### § 4 Abs. 3 — Einnahmen-Ausgaben-Rechnung (Cash Basis Accounting)

Entrepreneurs below the bookkeeping threshold under UGB § 189 may use simple
**cash-basis accounting** (Einnahmen-Ausgaben-Rechnung, EAR). Under EAR:

- Income is recognised when received (not when invoiced).
- Expenses are recognised when paid (not when invoiced).
- No balance sheet is required; a simple income/expenditure statement suffices.

The `l10n_at` chart of accounts and the VAT configuration in this module are
compatible with both accrual (Bilanzierung) and cash-basis (EAR) accounting
methodologies, as the distinction is handled at the journal entry level in Odoo.

### § 20 Abs. 1 Z 2 — Non-Deductible Expenses

Certain categories of expenses are not deductible for income tax purposes even
if a valid VAT invoice exists, including:

- Representative expenses (Repräsentationsaufwendungen) above the statutory limit
- Penalties and fines
- Certain private vehicle costs

These are outside the scope of this module but should be considered when
configuring product and account mappings.

---

## EU Directives and Regulations

### Council Directive 2006/112/EC (VAT Directive)

The Austrian UStG is the domestic transposition of this EU Directive. Key
articles relevant to this module:

| EU Article | Austrian transposition | Subject |
|---|---|---|
| Art. 226 | UStG § 11 | Mandatory invoice content |
| Art. 220a, 220 | UStG § 11 Abs. 7 | Simplified invoices |
| Art. 138 | UStG Art. 7 | Intra-community supply exemption |
| Art. 196 | UStG § 19 Abs. 1 | Reverse charge — mandatory for B2B cross-border services |
| Art. 90 | UStG § 16 | Reduction of the taxable amount |
| Art. 287 | UStG § 6 Abs. 1 Z 27 | Small business threshold (AT: EUR 35,000) |

### Council Regulation 282/2011 (Implementing Regulation)

Provides binding clarifications on the application of the VAT Directive,
particularly on:

- The place-of-supply rules for services (Arts. 18–24)
- The definition of fixed establishment for VAT purposes (Art. 11)
- The taxable amount for self-supplies (Art. 75)

---

## FinanzOnline Technical Requirements

### Overview

FinanzOnline is the Austrian tax authority's electronic portal for submitting
tax declarations and correspondence. It is operated by the
*Bundesministerium für Finanzen* (BMF).

**Mandatory electronic filing applies when:**
- Annual turnover exceeds EUR 30,000 (since 2012, virtually all businesses)
- UVA, ZM, and annual VAT returns must be submitted electronically

### ZM XML Schema

The ZM submission must conform to the FinanzOnline XSD schema published by
the BMF. Key structural elements:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ZMeldung
  xmlns="urn:schemas-microsoft-com:xml-diffgram-v1"
  Fassung="2019">
  <Info>
    <Zeitraum>
      <Jahr>2024</Jahr>
      <Monat>01</Monat>  <!-- or <Quartal>1</Quartal> -->
    </Zeitraum>
    <TID>AT1234567890</TID>  <!-- Steuernummer or UID -->
  </Info>
  <Positionen>
    <Position>
      <LKZ>DE</LKZ>         <!-- Partner country code -->
      <UID>DE123456789</UID> <!-- Partner UID without country prefix -->
      <Betrag>10000.00</Betrag>
      <Art>L</Art>           <!-- L=Lieferung, D=Dienstleistung, D3=Dreiecksgeschäft -->
    </Position>
    ...
  </Positionen>
</ZMeldung>
```

The `action_export_zm()` method on `at.zm.wizard` is the designated
integration point for generating this XML. See the
[Technical Reference](technical_reference.md#implementing-finanzoonline-zm-xml-export)
for an implementation guide.

### UVA U30 / U1 Form Structure

The standard UVA is submitted on form **U30** (monthly/quarterly). The key
Kennzahlen (KZ — box numbers) are:

| KZ | Description | Sign convention |
|---|---|---|
| 000 | Total turnover (Gesamtumsatz) | Positive |
| 011 | Export supplies (§ 7) | Positive |
| 017 | IG supplies (Art. 7) | Positive |
| 021 | RC supplies (§ 19 Abs. 1 second sentence) | Positive |
| 022 | Output VAT base at 20 % | Positive |
| 029 | Output VAT base at 10 % | Positive |
| 006 | Output VAT at 20 % | Positive |
| 007 | Output VAT at 10 % | Positive |
| 060 | Input VAT — domestic purchases | Positive |
| 065 | Input VAT — IG acquisitions | Positive |
| 066 | Input VAT — RC (§ 19 Abs. 1) | Positive |
| 083 | Zahllast (total VAT payable) | Positive if payable |
| 084 | Überschuss (total VAT refundable) | Positive if refundable |

The `at_tax_code` field on `account.move.line` stores the KZ extracted
from the `l10n_at` tax tags, enabling grouping of lines by KZ for the
U30 breakdown.

---

## VAT Rate Quick Reference

| Rate | Description | Common supplies | UStG basis |
|---|---|---|---|
| **20 %** | Normalsteuersatz | Most goods and services, B2B software, professional services, repairs | § 10 Abs. 1 |
| **13 %** | Zwischensteuersatz | Art, live animals, short-term accommodation, wine (own production), sports events | § 10 Abs. 3 |
| **10 %** | Ermäßigter Steuersatz | Food, books, newspapers, medicines, domestic transport, long-term accommodation | § 10 Abs. 2 |
| **0 %** | Steuerfrei mit Vorsteuerabzug | Exports (§ 7), IG supplies (Art. 7) | §§ 6–8, Art. 7 |
| **0 %** | Steuerfrei ohne Vorsteuerabzug | Insurance, banking, medical services, education | § 6 Abs. 1 Z 1–26 |
| **0 %** | Reverse Charge | B2B cross-border services, construction RC | § 19 Abs. 1 |
| **0 %** | Kleinunternehmer | All domestic supplies by qualifying small businesses | § 6 Abs. 1 Z 27 |

---

## Invoice Content Checklist (UStG § 11)

Use this checklist to verify an Austrian invoice before sending or posting it.

### Standard Invoice (> EUR 400)

- [ ] **Supplier name** (full legal name as per Firmenbuch or trade name)
- [ ] **Supplier address** (street, postcode, city)
- [ ] **Supplier UID** (format: `ATU` + 8 digits, e.g. `ATU12345678`)
  - *Skip for Kleinunternehmer*
- [ ] **Recipient name** (full legal name)
- [ ] **Recipient address** (street, postcode, city)
- [ ] **Recipient UID** (required if invoice total > EUR 10,000)
- [ ] **Invoice date** (Ausstellungsdatum)
- [ ] **Consecutive invoice number** (unique, never reused)
- [ ] **Line descriptions** (each line must describe the goods/services)
- [ ] **Quantities** (units of measure where applicable, e.g. hours, kg, pieces)
- [ ] **Net amount per tax rate** (Nettobetrag je Steuersatz)
- [ ] **Applicable VAT rate** (e.g. 20 %, 10 %)
- [ ] **VAT amount per rate** (Steuerbetrag)
- [ ] **Gross total** (Gesamtbetrag inkl. USt)
- [ ] **Leistungszeitraum** (if service period differs from invoice date)
- [ ] **Legal notices** as required:
  - Kleinunternehmer notice (if applicable)
  - Reverse Charge notice (if applicable)
  - IG supply notice (if applicable)
  - Export notice (if applicable)
  - Skonto notice (if cash discount offered)
- [ ] **Firmenbuchnummer** (if registered in Firmenbuch — UGB § 14)
- [ ] **Firmenbuchgericht** (competent commercial court — UGB § 14)

### Kleinbetragsrechnung (≤ EUR 400)

- [ ] Supplier name and address
- [ ] Invoice date
- [ ] Description of goods/services
- [ ] Gross total
- [ ] VAT rate (percentage only — no separate net/tax split required)
- [ ] Legal notices (Kleinunternehmer / RC / IG as applicable)

### Intra-Community Supply (ig. Lieferung)

All standard invoice items **plus:**
- [ ] Recipient UID (mandatory, not just > EUR 10,000)
- [ ] Legal notice: *"Steuerfreie innergemeinschaftliche Lieferung gemäß Art. 7 UStG"*
- [ ] Verified in MIAS before issuing

---

## Compliance Decision Trees

### Decision Tree 1: What VAT treatment applies to this invoice?

```
Is the company a Kleinunternehmer (§ 6 Abs. 1 Z 27)?
│
├── YES → No VAT charged. Add legal notice.
│         Module: at_invoice_type = 'kleinunternehmer'
│
└── NO
    │
    Is the supply to a customer outside Austria?
    │
    ├── YES
    │   │
    │   Is the customer in an EU Member State?
    │   │
    │   ├── YES (EU, not AT)
    │   │   │
    │   │   Is the customer VAT-registered in their Member State?
    │   │   │
    │   │   ├── YES → IG supply (Art. 7). Zero-rated.
    │   │   │         Add IG legal notice. Report in ZM.
    │   │   │         Module: at_invoice_type = 'ig_lieferung'
    │   │   │
    │   │   └── NO  → Standard domestic rate applies (B2C IG supply
    │   │             may fall under OSS — One-Stop-Shop).
    │   │
    │   └── NO (outside EU) → Export supply (§ 7). Zero-rated.
    │                         Add export notice.
    │                         Module: at_invoice_type = 'export'
    │
    └── NO (domestic AT supply)
        │
        Does the reverse charge mechanism apply (§ 19)?
        │
        ├── YES → Issue without VAT. Add RC notice.
        │         Module: at_invoice_type = 'reverse_charge'
        │
        └── NO → Standard rated supply.
                 Apply 20% / 13% / 10% as appropriate.
                 Module: at_invoice_type = 'standard'
                          (or 'kleinbetragsrechnung' if ≤ EUR 400)
```

### Decision Tree 2: Does UVA require monthly or quarterly filing?

```
Was the total VAT liability in the PREVIOUS calendar year
≤ EUR 7,500?
│
├── YES
│   │
│   Has a Dauerfristverlängerung been granted?
│   │
│   ├── YES → Quarterly UVA, extended deadline
│   │         Module: at.uva.wizard.period_type = 'quarterly'
│   │
│   └── NO  → You MAY apply for quarterly filing.
│              Default remains monthly until Finanzamt grants it.
│
└── NO → Monthly UVA mandatory.
          Module: at.uva.wizard.period_type = 'monthly'
          Deadline: 15th of month M+2
          (or M+3 with Dauerfristverlängerung)
```

### Decision Tree 3: Is a ZM filing required?

```
Has the company made supplies to VAT-registered
businesses in other EU Member States?
│
├── NO  → No ZM required
│
└── YES
    │
    Were these goods OR services?
    │
    ├── GOODS → ZM required. Type = 'L' (Lieferung)
    │
    └── SERVICES → Is the service subject to the B2B
                   general place-of-supply rule?
                   │
                   ├── YES → ZM required. Type = 'D' (Dienstleistung)
                   │
                   └── NO  → ZM not required for this service
                              (e.g. services relating to immovable property
                              in the recipient's state)

    Was it a triangular transaction (Dreiecksgeschäft)?
    → If YES: ZM required. Type = 'D3'
```

---

## Glossary of Austrian Tax Terms

| German term | English translation | Description |
|---|---|---|
| **Abgabenbehörde** | Tax authority | Generic term for a tax-collecting body (Finanzamt, Zollamt, etc.) |
| **Aufbewahrungspflicht** | Retention obligation | Legal duty to keep records for 7 years (BAO § 132) |
| **Ausfuhrlieferung** | Export supply | Zero-rated supply of goods to outside the EU (UStG § 7) |
| **Außenprüfung** | External audit | Tax field audit conducted by the Finanzamt |
| **BAO** | Federal Fiscal Code | *Bundesabgabenordnung* — procedural tax law |
| **Bemessungsgrundlage** | Taxable base / Tax base | The net amount on which VAT is calculated |
| **Betriebsprüfung** | Business audit | Synonym for Außenprüfung in an enterprise context |
| **Bilanz** | Balance sheet | Annual statement of assets, liabilities, and equity (UGB § 224) |
| **Dauerfristverlängerung** | Permanent filing extension | Administrative grant moving UVA deadline by one month |
| **Dreiecksgeschäft** | Triangular transaction | Three-party IG transaction with simplified VAT treatment |
| **DVR** | Data processing register | *Datenverarbeitungsregister* — historical data protection registry |
| **EAR** | Cash-basis accounting | *Einnahmen-Ausgaben-Rechnung* — simplified bookkeeping for small businesses |
| **EKR** | Austrian chart of accounts | *Einheitskontenrahmen 2010* — standardised account numbering |
| **EStG** | Income Tax Act | *Einkommensteuergesetz 1988* |
| **FinanzOnline** | Tax e-filing portal | Austrian BMF online platform for electronic tax submissions |
| **Firmenbuch** | Commercial register | Austrian registry of companies, maintained by the courts |
| **Firmenbuchgericht** | Commercial court | Court responsible for a company's Firmenbuch entry |
| **Firmenbuchnummer (FN)** | Commercial register number | Unique identifier in the Firmenbuch (e.g. `FN 123456 f`) |
| **Finanzamt** | Tax office | Local office of the Austrian tax authority |
| **GoB** | Principles of proper bookkeeping | *Grundsätze ordnungsmäßiger Buchführung* |
| **GuV** | Profit and loss account | *Gewinn- und Verlustrechnung* |
| **Innenumsatz** | Internal supply | Supply between establishments of the same company — not subject to VAT |
| **Jahresabschluss** | Annual financial statements | Bilanz + GuV + Anhang (+ Lagebericht for large companies) |
| **Kennzahl (KZ)** | Box number / Code | Numbered box on the UVA/U30 form identifying a specific VAT category |
| **Kleinbetragsrechnung** | Simplified invoice | Invoice ≤ EUR 400 with reduced content requirements (UStG § 11 Abs. 6) |
| **Kleinunternehmer** | Small business / micro-enterprise | Business below EUR 35,000 annual turnover, exempt from charging VAT |
| **KStG** | Corporate Income Tax Act | *Körperschaftsteuergesetz 1988* |
| **Leistungszeitraum** | Service period | The period during which a service was rendered or goods were delivered |
| **MIAS** | VAT Information Exchange System | EU-wide system for verifying UID numbers across member states |
| **Normalsteuersatz** | Standard VAT rate | 20 % in Austria (UStG § 10 Abs. 1) |
| **OSS** | One-Stop-Shop | EU VAT simplification for B2C cross-border e-commerce and digital services |
| **Rechnung** | Invoice | A document demanding payment for a supply of goods or services |
| **Reverse Charge** | Reverse charge / Steuerschuldwechsel | Transfer of VAT liability from supplier to recipient (UStG § 19) |
| **Rückstellung** | Provision | Liability of uncertain timing or amount, recorded in the balance sheet |
| **Skonto** | Cash discount | A percentage reduction granted for early payment |
| **Steuererklärung** | Tax return | General term for a periodic tax filing |
| **Steuernummer (StNr)** | Tax number | Austrian domestic taxpayer identification number |
| **Steuerschuld** | Tax liability | The amount of tax owed |
| **Steuerschuldwechsel** | Reverse charge (lit.) | Transfer of tax debt to the recipient |
| **UGB** | Commercial Code | *Unternehmensgesetzbuch* — Austrian company and commercial law |
| **UID-Nummer** | VAT identification number | *Umsatzsteuer-Identifikationsnummer* — EU VAT registration number (AT format: ATU + 8 digits) |
| **UStG** | VAT Act | *Umsatzsteuergesetz 1994* |
| **UVA** | Advance VAT return | *Umsatzsteuervoranmeldung* — monthly/quarterly VAT declaration |
| **Überschuss** | VAT refund | When input VAT exceeds output VAT; refundable by the Finanzamt |
| **Voranmeldungszeitraum** | Reporting period | The month or quarter covered by a UVA |
| **Vorsteuer** | Input VAT | VAT paid on purchases, deductible from output VAT |
| **Vorsteuerabzug** | Input tax deduction | The right to deduct input VAT from the VAT liability |
| **Zahllast** | VAT payable (net) | Output VAT minus input VAT; the amount actually remitted to the Finanzamt |
| **ZM** | EC Sales List | *Zusammenfassende Meldung* — report of intra-community supplies (UStG § 21 Abs. 3) |