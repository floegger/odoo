# Technische Referenz — l10n_at_accounting

> Entwicklerseitige Dokumentation zur Erweiterung, Anpassung und zum Testen des Moduls.

---

## Inhaltsverzeichnis

1. [Modularchitektur](#modularchitektur)
2. [Dateistruktur](#dateistruktur)
3. [Modell-API-Referenz](#modell-api-referenz)
   - [res.company-Erweiterungen](#rescompany-erweiterungen)
   - [account.move-Erweiterungen](#accountmove-erweiterungen)
   - [account.move.line-Erweiterungen](#accountmoveline-erweiterungen)
   - [account.journal-Erweiterungen](#accountjournal-erweiterungen)
   - [account.analytic.line-Erweiterungen](#accountanalyticline-erweiterungen)
   - [at.uva.period](#atuvperiod)
   - [at.uva.wizard](#atuvawizard)
   - [at.zm.wizard](#atzmwizard)
   - [at.timesheet.invoice.wizard](#attimesheetinvoicewizard)
4. [Zentrale Methoden](#zentrale-methoden)
5. [Abhängigkeitsgraph berechneter Felder](#abhängigkeitsgraph-berechneter-felder)
6. [Erweiterungspunkte](#erweiterungspunkte)
7. [Sicherheitsmodell](#sicherheitsmodell)
8. [XML-ID-Referenz](#xml-id-referenz)
9. [Tests schreiben](#tests-schreiben)
10. [Coding-Konventionen](#coding-konventionen)

---

## Modularchitektur

Das Modul folgt dem Standard-Odoo-Addon-Layout und basiert ausschließlich auf
Modellvererbung (`_inherit`) — es werden keine neuen Basismodelle definiert,
mit Ausnahme von `at.uva.period` und den fünf transienten Wizard-Modellen.
Dadurch kann jedes Feature von einem Drittanbieter-Addon überschrieben oder
erweitert werden, ohne den Quellcode dieses Moduls zu berühren.

```
l10n_at_accounting
│
├── Persistente Modelle (neu)
│   └── at.uva.period          ← UVA-Periodenlebenszyklus + BAO § 132-Sperrung
│
├── Transiente Modelle (neu)
│   ├── at.uva.wizard          ← UVA-Berechnung + Einreichungs-Wizard
│   ├── at.uva.wizard.line     ← KZ-Aufschlüsselungszeilen (zukünftig befüllt)
│   ├── at.zm.wizard           ← ZM-Datenaufbereitungs-Wizard
│   ├── at.zm.wizard.line      ← ZM-Zeilen je Partner
│   ├── at.zm.wizard.warning   ← Warnungen bei fehlender UID
│   ├── at.timesheet.invoice.wizard       ← Sammelabrechnung Stundenzettel
│   └── at.timesheet.invoice.wizard.line  ← Vorschauzeilen
│
└── Modellerweiterungen (_inherit)
    ├── res.company                  ← Österreichische Unternehmensfelder
    ├── res.config.settings          ← Einstellungsformular-Proxyfelder
    ├── account.move                 ← Rechnungsklassifizierung, Validierung, Skonto
    ├── account.move.line            ← KZ-Steuercode-Extraktion
    ├── account.journal              ← UVA-Periodenrelation + Einreichungstag
    └── account.analytic.line        ← Verrechenbarkeit, Sätze, Rechnungsverknüpfung
```

Alle österreichspezifischen Felder tragen das Präfix `at_`, um Kollisionen mit
Kernfeldern und anderen Lokalisierungsmodulen zu vermeiden.

---

## Dateistruktur

```
addons/l10n_at_accounting/
│
├── __init__.py
├── __manifest__.py
│
├── models/
│   ├── __init__.py
│   ├── account_journal.py         # AccountJournal + AtUvaPeriod
│   ├── account_move.py            # AccountMove — zentrale Rechnungslogik
│   ├── account_move_line.py       # AccountMoveLine — KZ-Code
│   ├── hr_timesheet.py            # AccountAnalyticLine — Verrechnung
│   ├── res_company.py             # ResCompany — AT-Einstellungen
│   └── res_config_settings.py     # ResConfigSettings — Proxyfelder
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
│   └── at_accounting_data.xml     # Sequenzen, Aktionen, Menüeinträge
│
├── security/
│   └── ir.model.access.csv
│
└── doc/
    ├── technical_reference.md     ← englisches Original
    └── (siehe auch README.md im Modulverzeichnis)
```

---

## Modell-API-Referenz

### `res.company`-Erweiterungen

**Datei:** `models/res_company.py`

#### Felder

| Feldname | Typ | Standard | Beschreibung |
|---|---|---|---|
| `at_kleinunternehmer` | `Boolean` | `False` | Aktiviert die Kleinunternehmerregelung (UStG § 6 Abs. 1 Z 27) |
| `at_kleinunternehmer_revenue_limit` | `Monetary` | `35000.0` | Jährliche Nettoumsatzgrenze; muss positiv sein |
| `at_uid_number` | `Char` (related → `vat`) | — | Lese-/Schreib-Alias von `vat`; für den Kontext eingeblendet |
| `at_fnr` | `Char` | — | Firmenbuchnummer (UGB § 14) |
| `at_firmenbuchgericht` | `Char` | — | Zuständiges Firmenbuchgericht |
| `at_dvr_number` | `Char` | — | Datenverarbeitungsregisternummer |
| `at_uva_lock_posted` | `Boolean` | `True` | Buchungen bei UVA-Einreichung sperren (BAO § 132) |
| `at_skonto_tax_correction` | `Boolean` | `True` | Automatischen § 16-Korrekturbeleg aktivieren |
| `at_reverse_charge_account_id` | `Many2one → account.account` | — | RC-Verbindlichkeitskonto (typisch 3510) |
| `at_reverse_charge_receivable_account_id` | `Many2one → account.account` | — | RC-Vorsteuer-Konto (typisch 2500) |

#### Constraints

| Methode | Überwachte Felder | Verhalten |
|---|---|---|
| `_check_kleinunternehmer_vat` | `at_kleinunternehmer`, `vat` | Nur Hinweis — schreibt ins Log, löst keine Exception aus; UID kann für grenzüberschreitende Umsätze dennoch erforderlich sein |
| `_check_revenue_limit` | `at_kleinunternehmer_revenue_limit` | Löst `ValidationError` aus, wenn der Wert ≤ 0 ist |

---

### `account.move`-Erweiterungen

**Datei:** `models/account_move.py`

#### Konstanten auf Modulebene

```python
AT_VAT_RATES = {20: '...', 13: '...', 10: '...', 0: '...'}
CUSTOMER_INVOICE_TYPES = {'out_invoice', 'out_refund'}
VENDOR_INVOICE_TYPES   = {'in_invoice',  'in_refund'}
```

Diese Konstanten können von anderen Modulen importiert werden:

```python
from odoo.addons.l10n_at_accounting.models.account_move import (
    CUSTOMER_INVOICE_TYPES,
    VENDOR_INVOICE_TYPES,
    AT_VAT_RATES,
)
```

#### Felder

| Feld | Typ | Gespeichert | Abhängigkeiten |
|---|---|---|---|
| `at_invoice_type` | `Selection` | ✓ | `partner_id`, `fiscal_position_id`, `move_type`, `tax_ids`, `company_id.at_kleinunternehmer` |
| `at_legal_notice` | `Text` | ✓ (editierbar) | `at_invoice_type`, `at_skonto_percent`, `at_skonto_days`, `company_id.at_fnr`, `company_id.at_firmenbuchgericht` |
| `at_uid_partner` | `Char` (related) | ✗ | `partner_id.vat` |
| `at_skonto_percent` | `Float` | ✓ | — |
| `at_skonto_days` | `Integer` | ✓ | — |
| `at_leistungszeitraum_start` | `Date` | ✓ | — |
| `at_leistungszeitraum_end` | `Date` | ✓ | — |
| `at_reverse_charge` | `Boolean` | ✓ | `invoice_line_ids.tax_ids`, `fiscal_position_id` |
| `at_zm_relevant` | `Boolean` | ✓ | `at_invoice_type`, `partner_id` |
| `at_timesheet_ids` | `Many2many → account.analytic.line` | ✓ | — |
| `at_timesheet_hours` | `Float` | ✓ | `at_timesheet_ids.unit_amount` |

Die Many2many-Relationstabelle heißt `at_invoice_timesheet_rel` mit den Spalten
`invoice_id` und `timesheet_id`.

#### Auswahlwerte für `at_invoice_type`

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

### `account.move.line`-Erweiterungen

**Datei:** `models/account_move_line.py`

#### Felder

| Feld | Typ | Gespeichert | Abhängigkeiten |
|---|---|---|---|
| `at_tax_code` | `Char` | ✓ | `tax_ids`, `tax_tag_ids` |

Das Feld extrahiert Kennzahl-Codes aus `account.account.tag`-Datensätzen, deren
`.name` die Zeichenfolge `KZ` enthält (Groß-/Kleinschreibung wird ignoriert).
Tags sollen der Namenskonvention von `l10n_at` folgen, z. B. `KZ 022`, `KZ 029`.

Mehrere Codes je Zeile werden mit `, ` verbunden und alphabetisch sortiert:
`KZ 022, KZ 060`.

---

### `account.journal`-Erweiterungen

**Datei:** `models/account_journal.py` (erste Klasse: `AccountJournal`)

#### Felder

| Feld | Typ | Beschreibung |
|---|---|---|
| `at_uva_period_ids` | `One2many → at.uva.period` | Verlauf der UVA-Einreichungen für dieses Journal |
| `at_uva_submission_day` | `Integer` (Standard `15`) | Gesetzlicher Einreichungsstichtag (Tag des Monats) |

#### Methoden

```python
def action_open_at_uva_wizard(self) -> dict
```

Öffnet den UVA-Wizard in einem neuen Dialog und befüllt `default_journal_id`
sowie `default_company_id` aus `self`. Vorgesehen für den Knopf im Reiter
**UVA (AT)** des Journalformulars.

---

### `at.uva.period`

**Datei:** `models/account_journal.py` (zweite Klasse: `AtUvaPeriod`)

```
_name    = 'at.uva.period'
_order   = 'date_from desc'
```

#### Zustandsautomat

```
draft ──[action_submit()]──► submitted ──[action_amend()]──► amended
```

`action_submit()` löst `UserError` aus, wenn `state != 'draft'`.
`action_amend()` löst keine Exception aus; bei nicht eingereichten Datensätzen
ist die Methode ein No-op.

#### Sperrverhalten

Wenn `action_submit()` aufgerufen wird und `company_id.at_uva_lock_posted`
den Wert `True` hat, sucht die Methode alle `account.move`-Datensätze, die
folgendem Domain-Filter entsprechen:

```python
[
    ('date',       '>=', rec.date_from),
    ('date',       '<=', rec.date_to),
    ('state',      '=',  'posted'),
    ('company_id', '=',  rec.company_id.id),
]
```

und setzt auf jedem `restrict_mode_hash_table = True`. Dies entspricht
demselben Mechanismus, den Odoo für seine Geschäftsjahressperre verwendet;
er verhindert jede weitere Bearbeitung dieser Buchungen.

#### Constraint

`_check_dates`: löst `ValidationError` aus, wenn `date_from > date_to`.

---

### `account.analytic.line`-Erweiterungen

**Datei:** `models/hr_timesheet.py`

#### Felder

| Feld | Typ | Gespeichert | Editierbar | Beschreibung |
|---|---|---|---|---|
| `at_billable` | `Boolean` | ✓ | ✓ | In Rechnungserstellung einbeziehen |
| `at_billing_rate` | `Float (10,2)` | ✓ | ✓ | EUR/h-Satz |
| `at_invoice_id` | `Many2one → account.move` | ✓ | (schreibgeschützt) | Verknüpfte Rechnung |
| `at_invoiced` | `Boolean` | ✓ | — | Berechnet aus `at_invoice_id` |
| `at_invoice_line_description` | `Char` | ✓ | ✓ | Automatisch generierter Rechnungstext |

#### Onchange

`_onchange_employee_at_billing_rate`: wird ausgelöst, wenn sich `employee_id`
ändert, und kopiert `employee_id.hourly_cost` in `at_billing_rate`, sofern
dieses Attribut vorhanden ist (d. h. wenn `hr_hourly_cost` installiert ist).

#### Constraint

`_check_invoice_period`: wird bei Schreib- und Erstellvorgängen aufgerufen.
Löst `ValidationError` aus, wenn:

1. `at_invoice_id` gesetzt ist, **und**
2. `date` innerhalb einer `submitted`-`at.uva.period` derselben Gesellschaft liegt.

Dies verhindert die nachträgliche Änderung von Stundenzetteln, die bereits in
einer UVA gemeldet wurden.

#### Aktionsmethode

```python
def action_create_at_invoice(self) -> dict
```

Wird von der Serveraktion aufgerufen, die an die Stundenzettelliste gebunden
ist. Filtert `self` auf verrechenbare, noch nicht fakturierte Einträge mit
Projekt; gruppiert nach `project_id.partner_id`; erstellt je Partner eine
`out_invoice`; gibt ein Fensteraktions-Dict zurück, das die erstellten
Rechnungen öffnet.

Löst `ValidationError` aus, wenn:
- Keine geeigneten Einträge gefunden werden.
- Keine Rechnungen erstellt werden können (alle Projekte haben keinen Partner).

---

### `at.uva.wizard`

**Datei:** `wizard/at_uva_wizard.py`

```
_name    = 'at.uva.wizard'
_transient = True   (TransientModel)
```

#### Wesentliches Verhalten von `_compute_uva_totals`

Die Berechnungsmethode wird durch `date_from`, `date_to` und `company_id`
ausgelöst. Es handelt sich um ein `store=False`-Compute auf einem transienten
Modell, sodass die Methode bei jedem Lesevorgang erneut ausgeführt wird.
Sie geht wie folgt vor:

1. Sucht `account.move`-Einträge für gebuchte Rechnungen/Gutschriften im
   gewählten Zeitraum.
2. Teilt die Zeilen in Steuerzeilen (`tax_line_id` gesetzt) und Basiszeilen
   (`tax_ids` gesetzt, `tax_line_id` nicht gesetzt, keine Anzeigezeile) auf.
3. Kumuliert:
   - `total_taxable_base` — absoluter Saldo der ausgehenden Basiszeilen.
   - `total_vat_collected` — absoluter Saldo der ausgehenden Steuerzeilen.
   - `total_input_vat` — absoluter Saldo der eingehenden Steuerzeilen.
   - `vat_payable` — `total_vat_collected − total_input_vat`.

#### `action_confirm_uva`

1. Prüft `date_from <= date_to`.
2. Prüft auf eine nicht berichtigte doppelte Periode; löst `UserError` aus,
   wenn eine solche gefunden wird.
3. Erstellt eine `at.uva.period` im Status `draft`.
4. Ruft sofort `period.action_submit()` auf.
5. Gibt eine Formularansichts-Aktion für die neue Periode zurück.

---

### `at.zm.wizard`

**Datei:** `wizard/at_zm_wizard.py`

```
_name = 'at.zm.wizard'
_transient = True
```

#### `_compute_zm_lines`

Sucht `out_invoice`- / `out_refund`-Buchungen, bei denen `at_zm_relevant = True`
gilt, im gewählten Zeitraum für die gewählte Gesellschaft.

Gruppierungsschlüssel: `partner_id.vat.upper().replace(' ', '')`.

Partner ohne UID-Feld erzeugen einen `at.zm.wizard.warning`-Datensatz anstelle
einer Zeile. Diese Warnungen werden im Wizard-Formular als gelbes Hinweisfeld
dargestellt.

#### `action_export_zm`

Prüft, ob mindestens eine Zeile vorhanden ist, und gibt dann eine
Formularansichts-Aktion für den Wizard selbst zurück. Diese Methode ist der
vorgesehene Erweiterungspunkt für die Implementierung des FinanzOnline-XML-
Exports — in einem nachgelagerten Modul überschreiben:

```python
class AtZmWizard(models.TransientModel):
    _inherit = 'at.zm.wizard'

    def action_export_zm(self):
        self.ensure_one()
        xml_bytes = self._generate_finanzoonline_xml()
        # Datei-Download-Aktion zurückgeben
        ...

    def _generate_finanzoonline_xml(self) -> bytes:
        ...
```

---

### `at.timesheet.invoice.wizard`

**Datei:** `wizard/at_timesheet_invoice_wizard.py`

```
_name = 'at.timesheet.invoice.wizard'
_transient = True
```

#### `_compute_preview_lines`

Wird durch `date_from`, `date_to`, `company_id`, `partner_ids` und
`only_unbilled` ausgelöst. Erstellt die Vorschau durch eine Suche auf
`account.analytic.line` mit:

```python
[
    ('date',       '>=', date_from),
    ('date',       '<=', date_to),
    ('project_id', '!=', False),
    ('at_billable', '=', True),
    # + optional: ('at_invoice_id', '=', False)
    # + optional: ('project_id.partner_id', 'in', partner_ids)
]
```

Für jeden Stundenzettel wird der Verrechnungssatz wie folgt aufgelöst:
`ts.at_billing_rate or ts.employee_id.hourly_cost or 0.0`.

#### `action_create_invoices`

Gruppiert Stundenzettel nach `project_id.partner_id.id`. Für jeden Partner:

1. Erstellt die `invoice_line_ids`-Befehlsliste — eine Zeile je Stundenzetteleintrag.
2. Erstellt `account.move` mit `move_type='out_invoice'`.
3. Setzt `at_leistungszeitraum_start = self.date_from` und
   `at_leistungszeitraum_end = self.date_to`.
4. Überträgt `at_skonto_percent` und `at_skonto_days` aus den Wizard-Feldern.
5. Schreibt `at_invoice_id` auf den Stundenzetteldatensätzen zurück.
6. Setzt `invoice.at_timesheet_ids` per Befehl `(6, 0, ids)`.

Gibt eine Fensteraktion zurück. Wurde genau eine Rechnung erstellt, wird diese
direkt in der Formularansicht geöffnet; andernfalls wird die Listenansicht
gefiltert auf die erstellten Rechnungen geöffnet.

---

## Zentrale Methoden

### `AccountMove._compute_at_invoice_type()`

Klassifizierungsreihenfolge (erste zutreffende Regel gewinnt):

```
1. company.at_kleinunternehmer UND out_invoice/out_refund  → 'kleinunternehmer'
2. _has_reverse_charge_taxes()                             → 'reverse_charge'
3. out_invoice UND _is_intracom_partner()                  → 'ig_lieferung'
4. in_invoice  UND _is_intracom_partner()                  → 'ig_erwerb'
5. _is_export_partner()                                    → 'export'
6. |amount_total_signed| <= 400.0                          → 'kleinbetragsrechnung'
7. (Standard)                                              → 'standard'
```

### `AccountMove._has_reverse_charge_taxes() → bool`

Gibt `True` zurück, wenn **mindestens eine** `tax_ids`-Steuer in einer
`invoice_line_ids` folgende Bedingungen erfüllt:
- `tax.amount == 0`
- `tax.type_tax_use in ('sale', 'purchase')`
- Mindestens eine `invoice_repartition_line_ids` vom Typ `'tax'` hat eine
  `account_id` gesetzt.

Dies entspricht den österreichischen Reverse-Charge-Steuervorlagen aus `l10n_at`
(z. B. `account_tax_template_sales_rev_charge_0_code021`).

### `AccountMove._is_intracom_partner(partner) → bool`

```python
eu_group = env.ref('base.europe')
return (
    partner.country_id in eu_group.country_ids
    and partner.country_id.code != 'AT'
)
```

Gibt `False` zurück, wenn `eu_group` nicht gefunden wird (sicheres Verhalten
bei mehreren Instanzen).

### `AccountMove._is_export_partner(partner) → bool`

```python
eu_group = env.ref('base.europe')
return partner.country_id not in eu_group.country_ids
```

### `AccountMove._at_validate_invoice_fields()`

Wird vom `action_post()`-Override aufgerufen. Sammelt alle Verstöße in einer
Liste und löst am Ende einen einzigen `ValidationError` aus, bei dem alle
Meldungen durch Zeilenumbrüche getrennt sind — so sieht der Benutzer alle
Probleme auf einmal, statt sie einzeln beheben zu müssen.

Abbruchbedingungen — die Methode kehrt sofort zurück (keine Validierung), wenn:
- `move_type` kein Rechnungstyp ist, **oder**
- `company_id.account_fiscal_country_id.code != 'AT'`.

### `AccountMove._at_create_skonto_tax_correction(payment_amount)`

Verwendet aktuell einen fest kodierten Mehrwertsteuersatz von 20 % für die
Korrekturaufteilung. Bei Rechnungen mit gemischten Steuersätzen sollte diese
Methode überschrieben und eine proportionale Aufteilung implementiert werden:

```python
class AccountMove(models.Model):
    _inherit = 'account.move'

    def _at_create_skonto_tax_correction(self, payment_amount):
        # hier die eigene Logik für gemischte Steuersätze
        ...
        return super()._at_create_skonto_tax_correction(payment_amount)
```

---

## Abhängigkeitsgraph berechneter Felder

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

## Erweiterungspunkte

### Neue Rechnungsklassifizierung hinzufügen

1. Den neuen Schlüssel zum `Selection`-Feld `at_invoice_type` hinzufügen,
   indem `account.move` geerbt und `selection_add` verwendet wird:

```python
class AccountMove(models.Model):
    _inherit = 'account.move'

    at_invoice_type = fields.Selection(
        selection_add=[('my_type', 'My Custom Type')],
    )
```

2. `_compute_at_invoice_type` überschreiben und die eigene Erkennungslogik
   **vor** dem Aufruf von `super()` einfügen, oder zuerst `super()` aufrufen
   und das Ergebnis anschließend überschreiben:

```python
    @api.depends(...)
    def _compute_at_invoice_type(self):
        super()._compute_at_invoice_type()
        for move in self:
            if my_condition(move):
                move.at_invoice_type = 'my_type'
```

3. `_compute_at_legal_notice` überschreiben, um den entsprechenden Hinweistext
   hinzuzufügen.

---

### Neue UStG § 11-Validierungsprüfung hinzufügen

`_at_validate_invoice_fields` überschreiben und vor dem abschließenden
`if errors: raise`-Block Einträge zur `errors`-Liste hinzufügen:

```python
class AccountMove(models.Model):
    _inherit = 'account.move'

    def _at_validate_invoice_fields(self):
        # Fehler zunächst in der übergeordneten Liste sammeln.
        # super() aufzurufen und dabei den raise abzufangen ist nicht trivial.
        # Besser: Prüfungen in einer eigenen Methode definieren und aus action_post aufrufen.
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

### FinanzOnline-ZM-XML-Export implementieren

```python
# Im nachgelagerten Modul:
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
        # ... gemäß FinanzOnline-XSD befüllen
        return etree.tostring(root, xml_declaration=True, encoding='UTF-8')
```

---

### Skonto-Korrektur in die Zahlungsbuchung einhängen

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

## Sicherheitsmodell

Zugriffsrechte sind in `security/ir.model.access.csv` definiert.

| Modell | `account_user` | `account_manager` |
|---|---|---|
| `at.uva.period` | nur lesen | vollständiges CRUD |
| `at.uva.wizard` | vollständiges CRUD | vollständiges CRUD |
| `at.uva.wizard.line` | vollständiges CRUD | vollständiges CRUD |
| `at.zm.wizard` | vollständiges CRUD | vollständiges CRUD |
| `at.zm.wizard.line` | vollständiges CRUD | vollständiges CRUD |
| `at.zm.wizard.warning` | vollständiges CRUD | vollständiges CRUD |
| `at.timesheet.invoice.wizard` | vollständiges CRUD | vollständiges CRUD |
| `at.timesheet.invoice.wizard.line` | vollständiges CRUD | vollständiges CRUD |

Alle Wizard-Modelle sind transient (`TransientModel`), sodass Datensätze
automatisch durch Odoos `base.autovacuum`-Cron bereinigt werden und kein
langfristiges Datenschutzrisiko darstellen.

Das Modell `at.uva.period` enthält Finanzdaten, die die BAO § 132-Sperrung
beeinflussen. Nur Benutzer der Gruppe `account_manager` dürfen Perioden-
datensätze erstellen, ändern oder löschen. Benutzer der Gruppe `account_user`
können diese zur Information einsehen.

Es sind aktuell keine Datensatzregeln (`ir.rule`) über Odoos eingebaute
Mandantentrennung hinaus definiert (Datensätze sind über die Journal-Relation
auf `company_id` beschränkt). Fügen Sie explizite Datensatzregeln in einem
nachgelagerten Modul hinzu, wenn Ihre Implementierung zusätzliche
Zeilensicherheit erfordert.

---

## XML-ID-Referenz

### Aktionen

| XML-ID | Modell | Beschreibung |
|---|---|---|
| `l10n_at_accounting.action_at_uva_wizard` | `ir.actions.act_window` | UVA-Wizard öffnen |
| `l10n_at_accounting.action_at_zm_wizard` | `ir.actions.act_window` | ZM-Wizard öffnen |
| `l10n_at_accounting.action_at_timesheet_invoice_wizard` | `ir.actions.act_window` | Stundenzettel-Rechnungs-Wizard öffnen |
| `l10n_at_accounting.action_at_uva_period` | `ir.actions.act_window` | Liste der UVA-Perioden |
| `l10n_at_accounting.action_at_create_invoice_from_timesheet` | `ir.actions.server` | Serveraktion, an die Stundenzettelliste gebunden |
| `l10n_at_accounting.action_at_timesheet_invoice_wizard_menu` | `ir.actions.act_window` | Stundenzettel-Menüeintragsaktion |

### Menüs

| XML-ID | Übergeordnet | Bezeichnung |
|---|---|---|
| `l10n_at_accounting.menu_at_reporting` | `account.menu_finance_reports` | AT Reporting |
| `l10n_at_accounting.menu_at_uva` | `menu_at_reporting` | UVA (Umsatzsteuervoranmeldung) |
| `l10n_at_accounting.menu_at_zm` | `menu_at_reporting` | ZM (Zusammenfassende Meldung) |
| `l10n_at_accounting.menu_at_uva_periods` | `menu_at_reporting` | UVA Periods |
| `l10n_at_accounting.menu_at_timesheet_invoice` | `account.menu_finance_entries` | Invoice Timesheets (AT) |
| `l10n_at_accounting.menu_at_timesheet_invoice_ts` | `hr_timesheet.menu_timesheets_main` | Invoice Timesheets (AT) |

### Sequenzen

| XML-ID | Code | Muster |
|---|---|---|
| `l10n_at_accounting.seq_at_uva` | `at.uva.submission` | `UVA/{year}/{####}` |
| `l10n_at_accounting.seq_at_zm` | `at.zm.submission` | `ZM/{year}/{####}` |

### Ansichten

| XML-ID | Modell | Erbt von |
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

### Berichtsvorlagen

| XML-ID | Erbt von | Beschreibung |
|---|---|---|
| `l10n_at_accounting.report_invoice_at_legal_notice` | `account.report_invoice_document` | Fügt den österreichischen Rechtsblock in das Rechnungs-PDF ein |

---

## Tests schreiben

Tests sollten in `addons/l10n_at_accounting/tests/` abgelegt werden und von
`odoo.tests.common.TransactionCase` oder `odoo.tests.common.SavepointCase`
erben.

### Minimales Test-Setup

```python
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError


class TestAtAccountingBase(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        # Österreichischen Kontenrahmen aktivieren
        cls.company = cls.env['res.company'].create({
            'name': 'Test AT GmbH',
            'country_id': cls.env.ref('base.at').id,
            'vat': 'ATU12345678',
        })
        cls.env.user.company_ids |= cls.company
        cls.env.user.company_id = cls.company

        # AT-Kontenrahmen installieren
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

### Rechnungsvalidierung testen

```python
def test_ustg_11_uid_required_above_10k(self):
    """UStG § 11 Abs. 1 Z 3a: Empfänger-UID bei Rechnungen > EUR 10.000 erforderlich."""
    partner_no_vat = self.env['res.partner'].create({
        'name': 'No UID Customer',
        'country_id': self.env.ref('base.at').id,
        # absichtlich keine UID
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
    """Rechnungen ≤ EUR 400 (Kleinbetragsrechnung) erfordern keine Empfänger-UID."""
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
    # Darf keine Exception auslösen
    invoice.action_post()
    self.assertEqual(invoice.state, 'posted')
```

### Rechnungsklassifizierung testen

```python
def test_ig_lieferung_classification(self):
    """Ausgangsrechnung an EU-Partner (nicht AT) → 'ig_lieferung'."""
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

### UVA-Periodensperre testen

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

### Stundenzettel-Fakturierung testen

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

## Coding-Konventionen

Dieses Modul folgt allen Standard-Odoo-Coding-Richtlinien sowie den folgenden
modulspezifischen Konventionen:

### Feldbezeichnung

Alle neuen Felder, die bestehenden Odoo-Modellen hinzugefügt werden, tragen
das Präfix `at_`:

```python
# Korrekt
at_fnr = fields.Char(...)
at_zm_relevant = fields.Boolean(...)

# Falsch — Kollision mit potenziellen Odoo-Kern- oder anderen Lokalisierungsfeldern
fnr = fields.Char(...)
zm_relevant = fields.Boolean(...)
```

### Modellbezeichnung

Neue persistente Modelle verwenden das Präfix `at.`:

```
at.uva.period
at.uva.wizard
at.zm.wizard
at.timesheet.invoice.wizard
```

### Gesetzliche Verweise in Docstrings und Hilfetext

Jedes Feld und jede Methode, die eine gesetzliche Verpflichtung umsetzt, muss
die konkrete Rechtsgrundlage und den Paragraphen entweder im `help`-String
oder im Methoden-Docstring angeben:

```python
at_skonto_days = fields.Integer(
    help='Number of days within which the Skonto applies. '
         'Tax correction per UStG § 16 Abs. 1.',
)
```

### Vermeidung fest kodierter Mehrwertsteuersätze

Der in `_at_create_skonto_tax_correction` verwendete 20-%-Satz ist absichtlich
durch einen Kommentar als Vereinfachung gekennzeichnet. Fügen Sie anderswo
keine neuen fest kodierten Steuersätze hinzu — suchen Sie stattdessen die
zutreffende Steuer aus den Rechnungszeilen oder aus der Standard-Steuerkonfiguration
des Unternehmens heraus.

### Übersetzbare Zeichenketten

Alle benutzerseitigen Zeichenketten, die an `_()` übergeben werden, müssen
Stringliterale sein — keine f-Strings oder Verkettungen —, damit das
Odoo-Übersetzungs-Extraktionswerkzeug (`odoo-bin i18n-export`) sie erkennen
kann:

```python
# Korrekt
raise UserError(_('Period start must be before period end.'))

# Falsch — nicht durch das i18n-Werkzeug extrahierbar
raise UserError(_(f'Start {date_from} must be before end.'))

# Richtige Variante zur Interpolation
raise UserError(_('Start %s must be before end %s.') % (date_from, date_to))
```

### XML-Ansichtsvererbung

Verwenden Sie `<xpath>`-Ausdrücke statt positionsbasierter `position`-Kürzel
über Attribute, wenn der Zielknoten nicht eindeutig durch ein alleiniges
`name`-Attribut identifizierbar ist — um versehentliche Treffer bei
Kernansichtsänderungen zu vermeiden.

```xml
<!-- Bevorzugt -->
<xpath expr="//page[@name='other_info']" position="before">
    ...
</xpath>

<!-- Akzeptabel nur dann, wenn der Feldname in der Ansicht eindeutig ist -->
<field name="invoice_date" position="after">
    ...
</field>
```
