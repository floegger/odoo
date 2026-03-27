# User Guide — Austria Extended Accounting (l10n_at_accounting)

> **Who this guide is for:** Accountants, bookkeepers, and office managers who
> use Odoo to manage invoices, timesheets, and VAT reporting for an Austrian
> company. No programming knowledge is required.

---

## Table of Contents

1. [Getting Started](#getting-started)
2. [Company Setup](#company-setup)
3. [Creating and Sending Invoices](#creating-and-sending-invoices)
4. [Understanding Invoice Classifications](#understanding-invoice-classifications)
5. [Skonto — Cash Discounts](#skonto--cash-discounts)
6. [Timesheet Billing](#timesheet-billing)
   - [Preparing Timesheets for Billing](#preparing-timesheets-for-billing)
   - [Quick Invoice from Timesheet List](#quick-invoice-from-timesheet-list)
   - [Timesheet Invoice Wizard](#timesheet-invoice-wizard)
7. [UVA — Advance VAT Return](#uva--advance-vat-return)
8. [ZM — EC Sales List](#zm--ec-sales-list)
9. [Invoice PDF and Legal Notices](#invoice-pdf-and-legal-notices)
10. [Common Error Messages](#common-error-messages)
11. [Tips and Best Practices](#tips-and-best-practices)

---

## Getting Started

Once the module is installed, you will notice several additions to your Odoo:

- A new **Österreich / AT** tab on every invoice form
- A new **AT Reporting** section under the Accounting reports menu
- Extra columns in the timesheet list (Billable, Rate, Invoiced)
- A new menu entry: **Invoice Timesheets (AT)**

All Austrian features activate automatically when your company's fiscal
country is set to **Austria**. If you manage multiple companies, features
only appear for Austrian companies.

---

## Company Setup

Before issuing your first invoice, fill in the Austrian company details.
You only need to do this once.

### Step 1 — Open Company Settings

Go to **Settings → Companies** and click on your company name.
Switch to the **Österreich – Buchhaltung** tab.

### Step 2 — Enter Firmenbuch details

If your company is registered in the Austrian commercial register
(*Firmenbuch*), enter:

| Field | What to enter | Example |
|---|---|---|
| **Firmenbuchnummer (FN)** | Your registration number exactly as it appears in the Firmenbuch | `123456 f` |
| **Firmenbuchgericht** | The city of the competent court | `Wien` |
| **DVR-Nummer** | Your data processing register number (if you have one) | `0456789` |

These details are printed in the footer of every invoice you send, as
required by **UGB § 14**.

### Step 3 — VAT number (UID)

Your UID-Nummer is managed in the **General Information** tab of the company
under the **VAT** field. It should be in the format `ATU12345678`
(the letters AT + U + 8 digits). This is printed on all invoices per
**UStG § 11**.

### Step 4 — Kleinunternehmer (if applicable)

If your annual net turnover is **EUR 35,000 or less** and you are using the
small-business VAT exemption, tick the **Kleinunternehmer** checkbox.

> ⚠️ **Important:** Once ticked, Odoo will stop charging VAT on your outgoing
> invoices and will print the legally required exemption notice automatically.
> Do not enable this unless your tax advisor has confirmed you qualify.

### Step 5 — Reverse Charge accounts

If you receive invoices from foreign suppliers where you must self-assess VAT
(*Steuerschuldwechsel*), ask your accountant for the correct accounts and
enter them in the **Reverse Charge Konten** section.
Typical values in the Austrian chart of accounts are:
- **Reverse Charge Payable Account:** `3510`
- **Reverse Charge Deductible Account:** `2500`

### Step 6 — UVA and Skonto settings

Leave both **Lock Entries After UVA Submission** and **Automatic Skonto Tax
Correction** ticked. These defaults ensure compliance with **BAO § 132** and
**UStG § 16** without any extra effort on your part.

---

## Creating and Sending Invoices

### Creating a standard invoice

1. Go to **Accounting → Customers → Invoices → New**.
2. Select the **Customer**. Odoo will automatically classify the invoice
   based on the customer's country and VAT number.
3. Enter the **Invoice Date**.
4. Add invoice lines. Every line must have a **Description** — this is a
   legal requirement under **UStG § 11 Abs. 1 Z 6**.
5. Switch to the **Österreich / AT** tab to review or adjust:
   - **Leistungszeitraum** (service period) if the work was done in a
     different month than today
   - **Legal Notice** text (auto-populated; you can edit it if needed)
6. Click **Confirm** (or **Validate**).

### What happens when you confirm

When you click Confirm, Odoo checks your invoice against Austrian law
before posting it. If anything is missing, you will see a clear error
message explaining exactly what needs to be fixed. See
[Common Error Messages](#common-error-messages) for a full list.

### Leistungszeitraum — Service Period

If you are billing for work done in a specific period (for example, all
consulting hours in March), you should set:

- **Service Period Start** — the first day of the period, e.g. 01.03.2024
- **Service Period End** — the last day of the period, e.g. 31.03.2024

These dates are printed on the invoice PDF under the line items. Odoo sets
these automatically when you use the [Timesheet Invoice Wizard](#timesheet-invoice-wizard).

---

## Understanding Invoice Classifications

Odoo automatically classifies every invoice and displays a coloured badge
next to the invoice type. The classification controls which legal notice
text is printed and how the invoice is handled in VAT reports.

| Badge colour | Classification | What it means |
|---|---|---|
| Blue | **Standard** | Normal Austrian invoice at applicable VAT rate |
| Grey | **Kleinbetragsrechnung** | Gross total ≤ EUR 400; simplified rules apply |
| Orange | **Reverse Charge** | VAT liability is transferred to your customer |
| Orange | **ig. Lieferung** | Zero-rated supply to a VAT-registered EU customer |
| Orange | **ig. Erwerb** | You are buying from a VAT-registered EU supplier |
| Grey | **Export** | Zero-rated supply to a customer outside the EU |
| Green | **Kleinunternehmer** | Your company is exempt; no VAT charged |

### Reverse Charge warning banner

If an invoice is detected as Reverse Charge, an amber warning banner appears
at the top of the invoice form:

> **Steuerschuldwechsel (Reverse Charge)** — Die Steuerschuld geht gem.
> § 19 Abs. 1 UStG auf den Leistungsempfänger über.

This is a reminder for you — it does not block posting. The notice is also
printed on the invoice PDF.

### When is the classification set?

The classification is computed automatically as soon as you select a customer.
You can manually override it in the **Österreich / AT** tab if the automatic
detection is not correct for your specific situation.

---

## Skonto — Cash Discounts

A **Skonto** is a percentage discount you offer to a customer in exchange for
paying early (e.g. 2 % discount if paid within 14 days).

Under **Austrian tax law (UStG § 16)**, if a customer takes the Skonto, the
VAT amount must also be reduced proportionally. Odoo handles this automatically.

### Setting up Skonto on an invoice

1. Open an invoice and go to the **Österreich / AT** tab.
2. Enter the **Skonto (%)** — for example `2.00` for a 2 % discount.
3. Enter the **Skonto Days** — for example `14` for 14 days.

Odoo will immediately:
- Add the Skonto advisory text to the **Legal Notice** field.
- Print the following notice on the invoice PDF:

  > *Bei Zahlung innerhalb von 14 Tagen gewähren wir 2,00% Skonto.
  > Im Falle der Inanspruchnahme des Skontos wird die Umsatzsteuer
  > gem. § 16 Abs. 1 UStG berichtigt.*

### What happens when the customer pays with Skonto

When a payment is registered and the discount has been taken, a corrective
journal entry is created automatically. This entry reduces both the revenue
and the VAT payable by the correct proportional amounts. You will see it
in the journal with the reference `Skonto tax correction for INV/... (UStG § 16)`.

> 💡 You do not need to do anything manually — this is handled for you.

---

## Timesheet Billing

This section explains how to turn timesheet entries into invoices that comply
with Austrian invoicing law.

### Preparing Timesheets for Billing

Before generating an invoice, check the following for each timesheet entry:

1. Go to **Timesheets → All Timesheets** (or open a project's timesheets).
2. Make sure the **Billable (AT)** column is ticked for entries you want
   to invoice. Entries with this unticked are excluded from billing.
3. Check the **Rate (€/h)** column. This is pre-filled from the employee's
   hourly cost. You can override it per entry if needed.
4. The **Invoiced** column shows a tick once an entry has been billed.

> 💡 **Tip:** Set the hourly cost on each employee once under
> **Employees → [Name] → HR Settings → Hourly Cost**. Odoo will use this
> as the default billing rate on all their timesheet entries.

### Quick Invoice from Timesheet List

For a fast one-off invoice from specific timesheet entries:

1. Go to **Timesheets → All Timesheets**.
2. Tick the checkbox next to the entries you want to invoice.
3. Click **Action → Invoice Selected Timesheets (AT)**.

Odoo will:
- Group the selected entries by customer (from the project's customer field).
- Create one invoice per customer.
- Set the Leistungszeitraum to the min and max date of the selected entries.
- Open the created invoices for your review.

> ⚠️ **Note:** Each project must have a customer set. Go to
> **Project → [Project Name] → Edit** and set the **Customer** field.
> Entries without a customer-linked project are skipped.

### Timesheet Invoice Wizard

For more control — filtering by date range, setting Skonto, previewing
before generating — use the full wizard.

#### Opening the wizard

You can open it from two places:
- **Accounting → Invoice Timesheets (AT)**
- **Timesheets → Invoice Timesheets (AT)**

#### Step-by-step walkthrough

**Step 1 — Set the period**

| Field | What to enter |
|---|---|
| **Leistungszeitraum von** | First day of the period you are billing for, e.g. `01.03.2024` |
| **Leistungszeitraum bis** | Last day of the period, e.g. `31.03.2024` |
| **Rechnungsdatum** | The invoice date (defaults to today) |
| **Sales Journal** | Your sales journal (usually pre-selected correctly) |

**Step 2 — Filter (optional)**

- **Customers** — leave blank to bill all customers with unbilled hours.
  Or select specific customers to only invoice those.
- **Only Unbilled Entries** — keep this ticked (default) to avoid accidentally
  billing the same hours twice.

**Step 3 — Options**

- **Include Detailed Timesheet Description** — when ticked, each invoice line
  shows `Project – Task – DD.MM.YYYY – Employee Name – Note`. When unticked,
  only the task or project name is shown. Ticked is recommended for
  transparency with your customers.

**Step 4 — Skonto (optional)**

If you want to offer a cash discount, enter the percentage and number of days.
This is applied to all invoices generated in this batch.

**Step 5 — Review the preview table**

The lower section of the wizard shows every timesheet entry that will be
billed, with:
- Customer name
- Project and task
- Employee
- Date
- Hours
- Billing rate (€/h)
- Line amount (hours × rate)

At the bottom of the table you can see:
- **Total Hours** — sum of all hours being billed
- **Total Amount** — total before VAT

Review this carefully before proceeding.

**Step 6 — Create invoices**

Click **Rechnungen erstellen**. Odoo will:
1. Create one invoice per customer.
2. Stamp the Leistungszeitraum on each invoice.
3. Mark each timesheet entry as invoiced.
4. Open the created invoices.

Each invoice will have the **Österreich / AT** tab pre-filled with the service
period and Skonto settings. Review them, then confirm each invoice to post it.

---

## UVA — Advance VAT Return

The **Umsatzsteuervoranmeldung (UVA)** is the monthly or quarterly VAT
declaration you submit to the Austrian Finanzamt.

### When to use this

At the end of each reporting period (monthly by default, or quarterly if your
Finanzamt has approved quarterly filing), you submit a UVA via **FinanzOnline**.
Use the UVA wizard in Odoo to calculate the figures and lock the period.

### Opening the UVA Wizard

Go to **Accounting → AT Reporting → UVA (Umsatzsteuervoranmeldung)**.

### Filling in the wizard

| Field | What to enter |
|---|---|
| **Company** | Pre-filled with your company |
| **Tax Journal** | Select your main sales journal |
| **Period Type** | Monthly (default) or Quarterly |
| **Period Start** | First day of the period, e.g. `01.01.2024` |
| **Period End** | Last day of the period, e.g. `31.01.2024` |

As soon as you enter the dates, Odoo automatically calculates:

| Amount | What it represents |
|---|---|
| **Bemessungsgrundlage gesamt** | Total net taxable turnover |
| **Umsatzsteuer gesamt** | Total output VAT collected from customers |
| **Vorsteuer gesamt** | Total input VAT paid to suppliers |
| **Zahllast / Überschuss** | Net VAT you owe (positive) or are owed back (negative) |

### Submitting

1. Review the calculated amounts. Use these figures to fill in your
   **FinanzOnline** UVA declaration.
2. Add any notes in the **Notes** field (e.g. the FinanzOnline reference number).
3. Click **UVA einreichen und Periode sperren**.

Odoo will:
- Record the period as submitted.
- **Lock all posted journal entries** in that period so they cannot be
  changed (as required by **BAO § 132**).

> ⚠️ **Important:** Once you click Submit, the entries are locked.
> If you discover an error afterwards, see
> [What if I find an error after submitting?](#what-if-i-find-an-error-after-submitting)
> below.

### Viewing past UVA periods

Go to **Accounting → AT Reporting → UVA Periods** to see a list of all
submitted periods with their status, amounts, and submission dates.

### What if I find an error after submitting?

1. Open **Accounting → AT Reporting → UVA Periods**.
2. Find the affected period and click **Mark as Amended**.
3. Correct the underlying entries (you will need to post corrective journal
   entries, as the original entries are locked).
4. Open the UVA wizard again for the same period and submit a corrected
   declaration via FinanzOnline.
5. The wizard will allow a new submission because the previous one is in
   "Amended" state.

---

## ZM — EC Sales List

The **Zusammenfassende Meldung (ZM)** is a report of all goods and services
you have supplied to VAT-registered businesses in other EU countries. It must
be submitted monthly or quarterly via FinanzOnline.

### When do you need a ZM?

You need to file a ZM if in the reporting period you have:
- Sold goods to VAT-registered customers in other EU countries
  (intra-community supplies — *innergemeinschaftliche Lieferungen*)
- Provided cross-border services to VAT-registered customers in other EU
  countries where the customer accounts for the VAT (reverse charge on
  services)

### Opening the ZM Wizard

Go to **Accounting → AT Reporting → ZM (Zusammenfassende Meldung)**.

### Using the wizard

1. Select the **Company** and enter the **Period Start** and **Period End**.
2. Odoo automatically finds all relevant invoices and groups them by
   customer UID-Nummer.
3. Review the **ZM Lines** table — each row represents one customer with
   the total net amount of supplies to them in the period.

### Warnings — Missing UID numbers

If any invoices cannot be included because the customer does not have a
UID-Nummer on file, a warning will appear at the top of the wizard.

**To fix this:**
1. Note the customer name from the warning.
2. Go to **Accounting → Customers** and find the customer.
3. Enter their EU VAT number in the **VAT** field
   (e.g. `DE123456789` for a German customer).
4. Close and reopen the ZM wizard — the warning will be gone.

> ⚠️ **ZM entries without a UID are legally invalid.** You must have a valid
> UID for every EU customer before you can include their invoices in a ZM.
> Verify UIDs in the **MIAS** system (available at
> https://ec.europa.eu/taxation_customs/vies/) before issuing the invoice.

### Exporting

Click **ZM exportieren (FinanzOnline)** to proceed with the export. Then
enter the figures into FinanzOnline, or use the generated data as the basis
for your submission.

---

## Invoice PDF and Legal Notices

### What is printed on Austrian invoices

When you print or send an invoice as PDF, the module automatically adds an
Austrian legal information block at the bottom of the invoice. This block
only appears for Austrian companies and contains:

| Section | When shown | Content |
|---|---|---|
| **Leistungszeitraum** | When service period dates are set | `Leistungszeitraum: 01.03.2024 – 31.03.2024` |
| **Skonto notice** | When Skonto % is greater than 0 | Discount percentage, days, and § 16 reference |
| **Legal notice** | When the notice field is not empty | The text from the invoice's Legal Notice field |
| **Firmenbuchnummer** | When FN is set in company settings | `FN 123456 f Wien` |
| **DVR number** | When DVR is set in company settings | `DVR: 0456789` |
| **Issuer UID** | For non-Kleinunternehmer | `UID: ATU12345678` |
| **Timesheet summary** | When timesheets are linked | `Verrechnete Leistungen: 24,50 Stunden (Zeiterfassung)` |

### Editing the legal notice

The **Legal Notice** field on the **Österreich / AT** tab is automatically
filled in by Odoo based on the invoice classification. You can edit this
text manually if your situation requires a custom notice. The edited text
is saved with the invoice.

### Example of a complete legal block on a standard consulting invoice

```
Leistungszeitraum: 01.03.2024 – 31.03.2024

Bei Zahlung innerhalb von 14 Tagen gewähren wir 2,00% Skonto.
Im Falle der Inanspruchnahme des Skontos wird die Umsatzsteuer
gem. § 16 Abs. 1 UStG berichtigt.

FN 123456 f Wien
DVR: 0456789
UID: ATU12345678

Verrechnete Leistungen: 24,50 Stunden (Zeiterfassung)
```

---

## Common Error Messages

When you click **Confirm** on an invoice, Odoo checks it against Austrian law.
Here are the most common error messages and how to fix them.

---

### "Company UID-Nummer (VAT) is required on invoices (UStG § 11 Abs. 1 Z 3)"

**Cause:** Your company does not have a VAT number entered.

**Fix:** Go to **Settings → Companies → [Your Company] → General Information**
and enter your UID in the **VAT** field (format: `ATU12345678`).

---

### "Customer/Vendor is required for invoices > EUR 400 (UStG § 11 Abs. 1 Z 2)"

**Cause:** The invoice total is above EUR 400 but no customer is selected.

**Fix:** Select a customer in the **Customer** field at the top of the invoice.

---

### "Customer/Vendor address is required for invoices > EUR 400 (UStG § 11 Abs. 1 Z 2)"

**Cause:** A customer is selected but their address (street and/or city) is
missing in their contact record.

**Fix:** Go to **Accounting → Customers**, find the customer, and enter their
full address (street, postcode, city, country).

---

### "Customer UID-Nummer is required for invoices > EUR 10,000 (UStG § 11 Abs. 1 Z 3a)"

**Cause:** The invoice total exceeds EUR 10,000 but the customer does not
have a VAT number on file.

**Fix:** Go to **Accounting → Customers**, find the customer, and enter their
UID in the **VAT** field. For Austrian customers the format is `ATU12345678`;
for EU customers it is their country prefix followed by the local number
(e.g. `DE123456789`).

---

### "Invoice date is required (UStG § 11 Abs. 1 Z 4)"

**Cause:** The **Invoice Date** field is empty.

**Fix:** Enter a date in the **Invoice Date** field at the top of the invoice.

---

### "Each invoice line must have a description (UStG § 11 Abs. 1 Z 6). Line X is missing one."

**Cause:** One or more invoice lines have no text in the **Description** column.

**Fix:** Click on the invoice line and enter a clear description of the goods
or service. For example: `Consulting services – March 2024` or
`Software development – feature implementation`.

---

### "At least one invoice line with a price is required (UStG § 11 Abs. 1 Z 7)"

**Cause:** The invoice has no lines with a non-zero price, or all lines are
header/note lines.

**Fix:** Add at least one product or service line with a quantity and unit price.

---

### "No billable, uninvoiced timesheet entries selected"

**Cause:** You used the quick invoice action on timesheet entries, but the
selected entries are either already invoiced, marked as non-billable, or
have no project.

**Fix:**
- Check that the **Billable (AT)** column is ticked for the entries you selected.
- Check that the **Invoiced** column does not already show a tick.
- Make sure each timesheet entry belongs to a project.

---

### "No timesheet projects have a customer assigned"

**Cause:** You ran the Timesheet Invoice Wizard but none of the relevant
projects have a customer set.

**Fix:** Go to each project (**Project → Projects → [Project Name] → Edit**)
and set the **Customer** field.

---

### "A UVA period for [dates] already exists (state: submitted)"

**Cause:** You are trying to submit a UVA for a period that has already
been submitted.

**Fix:** If the existing submission is correct, no action is needed.
If you need to correct it, open **Accounting → AT Reporting → UVA Periods**,
find the period, and click **Mark as Amended**. Then re-run the wizard.

---

### "Cannot modify timesheet entry dated [date]: the UVA period [dates] has already been submitted"

**Cause:** You are trying to edit a timesheet entry that falls within a
submitted UVA period.

**Fix:** Once a UVA period is submitted, timesheet entries in that period
are frozen to maintain audit integrity. If a correction is genuinely needed,
contact your accountant to amend the UVA period first.

---

## Tips and Best Practices

### ✅ Do these at the start of each month

1. **Review timesheets:** Check that all billable hours in the previous month
   have the correct rate and are marked as billable.
2. **Run the Timesheet Invoice Wizard** for the previous month's hours.
3. **Confirm and send invoices** to customers.
4. **At month-end:** Run the UVA wizard for the closed month, submit via
   FinanzOnline, and lock the period.

---

### ✅ Set up customers properly before invoicing

A complete customer record prevents most invoice validation errors:

- **Full name** (legal business name for companies)
- **Full address** (street, postcode, city, country)
- **VAT number** (UID) — especially for EU customers and for high-value invoices
- **Customer set on project** — required for timesheet invoicing

---

### ✅ Use meaningful timesheet notes

The timesheet note field becomes the invoice line description. Good notes save
time and look more professional on invoices:

| Instead of... | Write... |
|---|---|
| `Meeting` | `Kick-off meeting – project planning and requirements` |
| `Work` | `Backend API development – user authentication module` |
| `Call` | `Technical support call – database migration assistance` |

---

### ✅ Verify EU customer UIDs before invoicing

Before issuing a zero-rated invoice to an EU customer, always check their
UID in the **MIAS** system:
👉 https://ec.europa.eu/taxation_customs/vies/

If the UID is invalid and the goods/services have already been delivered,
you may be liable for the full Austrian VAT rate.

---

### ✅ Submit the ZM before the UVA deadline

The ZM and the UVA share the same submission deadline (15th of the second
following month). It is good practice to:

1. Prepare the ZM first (it takes a few minutes).
2. Then prepare and submit the UVA.
3. Submit both in the same FinanzOnline session.

---

### ✅ Keep the UVA period lock enabled

The **Lock Entries After UVA Submission** setting is enabled by default and
should stay enabled. It protects you from accidental changes to posted entries
in closed periods and demonstrates to auditors that your records have not been
altered after the VAT return was filed.

---

### ⛔ Avoid these common mistakes

| Mistake | Consequence | How to avoid |
|---|---|---|
| Issuing an invoice without a UID to a foreign EU customer | Invoice is invalid for their input tax claim; potential dispute | Always enter the customer's UID before creating the invoice |
| Not setting the Leistungszeitraum on service invoices | Invoice may not satisfy § 11 requirements; ambiguity for the customer | Fill in both service period dates in the AT tab whenever services span a period |
| Forgetting to submit the ZM | Late submission penalty from the Finanzamt | Add a calendar reminder for the 10th of each month |
| Editing posted entries after UVA submission | Triggers an integrity error and may flag the record in an audit | Always use corrective journal entries (Stornobuchungen) instead of editing |
| Not marking timesheets as non-billable | Accidentally billing internal or overhead time to clients | Review the billable flag on all timesheet entries before running the invoice wizard |
| Using the same invoice number twice | Violates § 11 — invoice numbers must be consecutive and unique | Let Odoo assign numbers automatically; never override the sequence manually |