# l10n_at_accounting — Austria Extended Accounting

> **Odoo 17 · LGPL-3 · Lokalisierung: Österreich (AT)**

Erweitert die Standard-Österreich-Lokalisierung (`l10n_at`) um umfassende Funktionen zur Erfüllung buchhalterischer Compliance-Anforderungen nach österreichischem Recht, einschließlich vollständiger Rechnungsvalidierung, USt-Meldeworkflows und einer tiefen Integration zwischen den Modulen Zeiterfassung und Fakturierung.

---

## Inhaltsverzeichnis

1. [Überblick](#überblick)
2. [Rechtliche Grundlage](#rechtliche-grundlage)
3. [Abhängigkeiten](#abhängigkeiten)
4. [Installation](#installation)
5. [Erstkonfiguration](#erstkonfiguration)
6. [Funktionen](#funktionen)
   - [Unternehmenseinstellungen](#unternehmenseinstellungen)
   - [Rechnungsklassifizierung & Validierung](#rechnungsklassifizierung--validierung)
   - [UVA – Umsatzsteuervoranmeldung](#uva--umsatzsteuervoranmeldung)
   - [ZM – Zusammenfassende Meldung](#zm--zusammenfassende-meldung)
   - [Zeiterfassungsintegration](#zeiterfassungsintegration)
   - [Skonto-Steuerkorrektur](#skonto-steuerkorrektur)
   - [Rechnungs-PDF-Bericht](#rechnungs-pdf-bericht)
7. [Datenmodell-Referenz](#datenmodell-referenz)
8. [Menüstruktur](#menüstruktur)
9. [Workflow-Diagramme](#workflow-diagramme)
10. [Häufig gestellte Fragen](#häufig-gestellte-fragen)
11. [Bekannte Einschränkungen](#bekannte-einschränkungen)
12. [Changelog](#changelog)

---

## Überblick

Österreichische Unternehmen, die dem *Umsatzsteuergesetz* (UStG), dem *Unternehmensgesetzbuch* (UGB) und der *Bundesabgabenordnung* (BAO) unterliegen, haben spezifische gesetzliche Verpflichtungen zu erfüllen, die über den Funktionsumfang des Odoo-Kernmoduls `account` hinausgehen. Dieses Modul schließt diese Lücken:

| Lücke | Lösung dieses Moduls |
|---|---|
| Pflichtangaben auf Rechnungen (UStG § 11) | Feldvalidierung in `action_post()` |
| Kleinunternehmer-Befreiung | Unternehmensschalter + automatischer Rechtshinweis-Text |
| Automatisierung des Steuerschuldwechsels | Automatische Erkennung + Warnhinweis-Banner + Hinweistext |
| Erfassung innergemeinschaftlicher Lieferungen | Automatisches ZM-Relevanz-Flag auf Rechnungen |
| UVA-Periodeneinreichung & Sperrung | Modell `at.uva.period` + BAO § 132-Sperre |
| ZM-Datenvorbereitung | ZM-Assistent gruppiert nach Kunden-UID |
| Skonto-Steuerkorrektur | Korrekturbuchung gem. UStG § 16 |
| Zeiterfassung-zu-Rechnung-Abrechnung | Sammelassistent mit Leistungszeitraum |
| Firmenbuch im Rechnungsfußbereich | Unternehmensfelder + QWeb-Berichtserweiterung |

---

## Rechtliche Grundlage

Die folgenden österreichischen Rechtsvorschriften regeln das in diesem Modul implementierte Verhalten:

| Rechtsvorschrift | Gegenstand | Implementierte Funktion |
|---|---|---|
| **UStG § 6 Abs. 1 Z 27** | Kleinunternehmer-USt-Befreiung | Unternehmensschalter, gesetzlicher Hinweis auf Rechnungen |
| **UStG § 10** | USt-Sätze (20 % / 13 % / 10 %) | Referenzkonstanten für Steuersätze |
| **UStG § 11 Abs. 1** | Pflichtangaben auf Rechnungen | `_at_validate_invoice_fields()` |
| **UStG § 11 Abs. 1 Z 3a** | Empfänger-UID bei Rechnungen > EUR 10.000 | UID-Validierung bei `action_post` |
| **UStG § 16 Abs. 1** | Berichtigung der Bemessungsgrundlage bei Skonto | `_at_create_skonto_tax_correction()` |
| **UStG § 19 Abs. 1** | Steuerschuldwechsel (Reverse Charge) | Automatische Klassifizierung + gesetzlicher Hinweis |
| **UStG § 21 Abs. 1** | Monatliche UVA-Einreichungsfrist (15.) | Standard für `at_uva_submission_day` |
| **UStG § 21 Abs. 2** | Vierteljährliche UVA für Kleinunternehmen | Auswahl `period_type` |
| **UStG § 21 Abs. 3** | ZM-Meldepflicht | ZM-Assistent |
| **BAO § 132** | Siebenjährige Aufbewahrungspflicht / Unveränderlichkeit | UVA-Periodensperre |
| **UGB § 14** | Firmenbuchnummer auf Geschäftsdokumenten | Unternehmensfelder + PDF-Fußbereich |
| **Art. 7 UStG** | Steuerbefreiung bei innergemeinschaftlicher Lieferung | Klassifizierung `ig_lieferung` |

> **Haftungsausschluss:** Dieses Modul unterstützt bei der Erfüllung gesetzlicher Anforderungen, ersetzt jedoch keine qualifizierte Steuerberatung. Wenden Sie sich für Ihre konkrete Situation stets an einen zugelassenen österreichischen Steuerberater.

---

## Abhängigkeiten

```text
account               (Odoo-Kern-Fakturierung)
l10n_at               (Österreichischer Kontenrahmen + EKR 2010 + Steuerkennzahlen)
hr_timesheet          (Arbeitszeiterfassung für Mitarbeiter)
sale_timesheet        (Integration der Zeiterfassungsabrechnung)
account_edi_ubl_cii   (UBL/CII-E-Rechnung — erforderlich für FinanzOnline-Bereitschaft)
base_vat              (Formatvalidierung der UID-Nummer)
```

Alle Abhängigkeiten sind Standard-Odoo-Community-/Enterprise-Module. Es werden keine Python-Pakete von Drittanbietern benötigt.

---

## Installation

1. Kopieren Sie das Verzeichnis `l10n_at_accounting` in Ihren Odoo-`addons`-Pfad oder legen Sie dort einen Symlink an.
2. Starten Sie den Odoo-Server neu.
3. Navigieren Sie zu **Einstellungen → Entwicklermodus aktivieren**.
4. Navigieren Sie zu **Apps**, suchen Sie nach `Austria Extended Accounting` und klicken Sie auf **Installieren**.

Das Flag `auto_install` des Moduls ist auf `False` gesetzt, sodass es nicht automatisch installiert wird. Sie müssen es nach der Aktivierung von `l10n_at` manuell installieren.

---

## Erstkonfiguration

Führen Sie nach der Installation die folgenden einmaligen Einrichtungsschritte durch:

### 1. Unternehmenseinstellungen

Navigieren Sie zu **Einstellungen → Unternehmen → [Ihr Unternehmen] → Österreich – Buchhaltung**.

| Feld | Beschreibung | Beispiel |
|---|---|---|
| **Firmenbuchnummer (FN)** | Nummer im Firmenbuch | `123456 f` |
| **Firmenbuchgericht** | Zuständiges Registergericht | `Wien` |
| **DVR-Nummer** | Datenverarbeitungsregisternummer | `0123456` |
| **Kleinunternehmer** | Kleinunternehmer-USt-Befreiung aktivieren | `☐` (standardmäßig deaktiviert) |
| **Buchungen nach UVA-Einreichung sperren** | Unveränderlichkeit gem. BAO § 132 | `☑` (standardmäßig aktiviert) |
| **Automatische Skonto-Steuerkorrektur** | Korrekturbuchungen gem. UStG § 16 | `☑` (standardmäßig aktiviert) |
| **Steuerschuldwechsel-Konto (Verbindlichkeit)** | Konto 3510 (typisch) | `3510` |
| **Steuerschuldwechsel-Konto (Vorsteuer)** | Konto 2500 (typisch) | `2500` |

### 2. Einstellungsseite (Schnellzugriff)

Dieselben Felder sind auch über **Buchhaltung → Konfiguration → Einstellungen → Österreich – Buchhaltungseinstellungen** zugänglich, ohne die Buchhaltungsanwendung verlassen zu müssen.

### 3. UVA-Einreichungstag im Journal

Öffnen Sie ein beliebiges Verkaufsjournal (**Buchhaltung → Konfiguration → Journale**), wechseln Sie zum Reiter **UVA (AT)** und überprüfen Sie den **UVA-Einreichungstag im Monat** (Standard: `15`, gem. UStG § 21 Abs. 1).

### 4. Verrechnungssätze für Mitarbeiter

Navigieren Sie für die Zeiterfassungsfakturierung zu **Mitarbeiter → [Mitarbeiter]** und legen Sie das Feld **Stundenkosten** fest. Dieser Wert wird bei neuen Zeiterfassungseinträgen automatisch als Standard-Verrechnungssatz vorausgefüllt.

---

## Funktionen

### Unternehmenseinstellungen

Das Modul fügt dem Unternehmensformular eine Seite **Österreich – Buchhaltung** mit folgenden Feldgruppen hinzu:

#### Firmenbuch / Registerangaben (UGB § 14)
- `at_fnr` — Firmenbuchnummer, wird auf jedem Rechnungsfußbereich gedruckt.
- `at_firmenbuchgericht` — Das zuständige Handelsgericht (z. B. *Handelsgericht Wien*).
- `at_dvr_number` — DVR-Nummer zur Erfüllung der datenschutzrechtlichen Vorgaben.

#### Umsatzsteuer
- `at_uid_number` — Schreibgeschützte Spiegelung des Unternehmens-USt-Feldes; hier zur schnellen Einsicht verfügbar.
- `at_kleinunternehmer` — Aktiviert das Kleinunternehmer-Regime. Bei Aktivierung gilt:
  - Alle ausgehenden Rechnungen werden als `kleinunternehmer` klassifiziert.
  - Auf jedem ausgehenden Rechnungsformular erscheint ein Informations-Banner.
  - Der Rechtshinweis `Gemäß § 6 Abs. 1 Z 27 UStG wird keine Umsatzsteuer berechnet` wird automatisch befüllt.
  - Die UID-Validierung gem. UStG § 11 für den Aussteller wird übersprungen.
- `at_kleinunternehmer_revenue_limit` — Die jährliche Nettoumsatzgrenze (Standard EUR 35.000). Bei Eingabe eines nicht-positiven Wertes wird ein `ValidationError` ausgelöst.

#### Buchhaltungsregeln
- `at_uva_lock_posted` — Wenn aktiviert, werden alle gebuchten Journalbuchungen einer Periode in dem Moment unveränderlich, in dem die zugehörige UVA-Periode eingereicht wird.
- `at_skonto_tax_correction` — Steuert, ob bei Inanspruchnahme eines Skontos automatisch eine Korrekturbuchung gem. § 16 erzeugt wird.

---

### Rechnungsklassifizierung & Validierung

#### Automatische Klassifizierung (`at_invoice_type`)

Jede Kunden- und Lieferantenrechnung wird automatisch in eine der folgenden Kategorien eingestuft. Der Wert wird neu berechnet, sobald sich der Partner, die Fiskalposition, die Steuern oder die Kleinunternehmer-Einstellung des Unternehmens ändert.

| Klassifizierung | Auslösebedingung | Rechtsgrundlage |
|---|---|---|
| `kleinunternehmer` | `at_kleinunternehmer` des Unternehmens ist aktiviert | UStG § 6 Abs. 1 Z 27 |
| `reverse_charge` | Eine Positionssteuer hat Betrag = 0 % mit einem Steuerkonto | UStG § 19 Abs. 1 |
| `ig_lieferung` | Ausgehende Rechnung, Partner in EU, aber nicht AT | Art. 7 UStG |
| `ig_erwerb` | Eingehende Rechnung, Partner in EU, aber nicht AT | Art. 12 UStG |
| `export` | Partnerland liegt außerhalb der EU | UStG § 7 |
| `kleinbetragsrechnung` | Gesamtbetrag ≤ EUR 400 | UStG § 11 Abs. 6 |
| `standard` | Keine der oben genannten Bedingungen | UStG § 11 |

Das Klassifizierungs-Badge wird sowohl in der Formularansicht (oberer Bereich) als auch in der Rechnungslistenansicht angezeigt.

#### Warnhinweis-Banner

Im Rechnungsformular werden bei Relevanz zwei eingebettete Warnhinweis-Banner angezeigt:

- **Steuerschuldwechsel-Warnung** (bernsteinfarben) — wird angezeigt, wenn `at_reverse_charge` den Wert `True` hat.
- **Kleinunternehmer-Information** (blau) — wird angezeigt, wenn der Rechnungstyp `kleinunternehmer` ist.

#### UStG § 11-Feldvalidierung

Die Methode `_at_validate_invoice_fields()` wird automatisch innerhalb von `action_post()` für alle buchungsartige Vorgänge aufgerufen, wenn das Fiskalland des Unternehmens `AT` ist. Sie löst vor der Rechnungsbuchung einen `ValidationError` aus, der alle Verstöße auflistet.

| Validierung | Schwellenwert | Gesetzliche Grundlage |
|---|---|---|
| Unternehmensname vorhanden | Immer | UStG § 11 Abs. 1 Z 1 |
| Name und Adresse des Empfängers | Rechnungen > EUR 400 | UStG § 11 Abs. 1 Z 2 |
| UID des Ausstellers vorhanden (kein Kleinunternehmer) | Immer | UStG § 11 Abs. 1 Z 3 |
| UID des Empfängers vorhanden | Rechnungen > EUR 10.000 | UStG § 11 Abs. 1 Z 3a |
| Rechnungsdatum gesetzt | Immer | UStG § 11 Abs. 1 Z 4 |
| Fortlaufende Rechnungsnummer vergeben | Immer | UStG § 11 Abs. 1 Z 5 |
| Jede Position hat eine Beschreibung | Alle Nicht-Anzeigezeilen | UStG § 11 Abs. 1 Z 6 |
| Mindestens eine bepreiste Position vorhanden | Immer | UStG § 11 Abs. 1 Z 7 |

#### Österreich-Reiter auf der Rechnung

Jedes Rechnungsformular erhält einen Reiter **Österreich / AT** mit folgenden Elementen:

- **Leistungszeitraum**: `at_leistungszeitraum_start` / `at_leistungszeitraum_end`
- **Kunden-UID-Nummer** (schreibgeschützt, aus dem Partnerdatensatz)
- **ZM-Relevant**-Flag (schreibgeschützt, berechnet)
- **Skonto**-Felder: Prozentsatz und Anzahl der Tage
- **Rechtshinweis**-Textfeld (automatisch befüllt, bearbeitbar)
- **Verknüpfte Zeiterfassungseinträge**: Alle über diese Rechnung abgerechneten Zeiterfassungseinträge mit einer Gesamtstundenzusammenfassung

---

### UVA – Umsatzsteuervoranmeldung

Der UVA-Workflow verwaltet den österreichischen Voranmeldungszyklus von der Berechnung bis zur Periodensperre.

#### Das Modell `at.uva.period`

Jede eingereichte UVA-Periode wird als `at.uva.period`-Datensatz gespeichert und einem Journal zugeordnet. Der Datensatz erfasst folgende Informationen:

| Feld | Beschreibung |
|---|---|
| `journal_id` | Das Verkaufs- oder allgemeine Journal |
| `date_from` / `date_to` | Periodengrenzen |
| `submission_date` | Datum der Einreichung beim Finanzamt |
| `state` | `draft` → `submitted` → `amended` |
| `total_taxable_base` | Berechnete Bemessungsgrundlage |
| `total_vat` | Berechneter Umsatzsteuerbetrag |

#### Statusübergänge

```
draft ──[action_submit]──► submitted ──[action_amend]──► amended
```

- **`action_submit`**: Setzt den Status auf `submitted`. Wenn das Unternehmen `at_uva_lock_posted = True` hat, werden alle gebuchten Journalbuchungen der Periode durch Setzen von `restrict_mode_hash_table = True` auf jedem Beleg gesperrt (BAO § 132).
- **`action_amend`**: Setzt den Status auf `amended` und ermöglicht die erneute Einreichung über einen neuen UVA-Periodendatensatz.

#### UVA-Assistent (`at.uva.wizard`)

Erreichbar über **Buchhaltung → AT-Meldungen → UVA (Umsatzsteuervoranmeldung)** oder über den Reiter **UVA (AT)** eines beliebigen Journals.

Der Assistent berechnet folgende Summen in Echtzeit, während Sie den Datumsbereich ändern:

| Feld | Berechnung |
|---|---|
| **Bemessungsgrundlage** | Summe der absoluten Salden der Rechnungspositionen mit Steuern (ausgehend) |
| **Umsatzsteuer** | Summe der absoluten Salden der Steuerpositionen auf ausgehenden Rechnungen |
| **Vorsteuer** | Summe der absoluten Salden der Steuerpositionen auf eingehenden Rechnungen |
| **Zahllast / Überschuss** | Umsatzsteuer − Vorsteuer |

Ein Klick auf **UVA einreichen und Periode sperren** erstellt den `at.uva.period`-Datensatz und ruft sofort `action_submit()` auf. Der Versuch, eine bereits vorhandene (und nicht berichtigte) Periode einzureichen, löst einen `UserError` aus.

**Periodentypen:**
- **Monatlich** — Standardverpflichtung gem. UStG § 21 Abs. 1 (Standard)
- **Vierteljährlich** — für kleinere Unternehmen gem. UStG § 21 Abs. 2 verfügbar

---

### ZM – Zusammenfassende Meldung

Der ZM-Assistent bereitet die gem. UStG § 21 Abs. 3 erforderliche Zusammenfassende Meldung für innergemeinschaftliche Lieferungen und grenzüberschreitende Dienstleistungen vor.

Erreichbar über **Buchhaltung → AT-Meldungen → ZM (Zusammenfassende Meldung)**.

#### Funktionsweise

1. Wählen Sie das Unternehmen und den Meldezeitraum aus.
2. Der Assistent sucht nach allen gebuchten `out_invoice`- / `out_refund`-Belegen, bei denen `at_zm_relevant = True` gesetzt ist.
3. Die Ergebnisse werden nach **Kunden-UID-Nummer** gruppiert (Leerzeichen entfernt, Großschreibung).
4. Rechnungen für Partner ohne UID erzeugen einen Warnhinweis-Eintrag — diese sind für die ZM-Einreichung ungültig und müssen vor der Meldung korrigiert werden.

#### ZM-Zeilen

Jede Zeile der Zusammenfassung enthält:

| Feld | Beschreibung |
|---|---|
| Kunde | Name des Partners |
| UID-Nummer | USt-Identifikationsnummer des Kunden (z. B. `DE123456789`) |
| Ländercode | ISO-3166-1-Alpha-2-Code (z. B. `DE`) |
| Nettobetrag | Summe von `amount_untaxed_signed` aller übereinstimmenden Rechnungen |

#### Export

Die Schaltfläche **ZM exportieren (FinanzOnline)** validiert die Daten und ist der Integrationspunkt für die FinanzOnline-XML-Generierung. Die XML-Generierung selbst ist als Folgeschritt zu implementieren (siehe [Bekannte Einschränkungen](#bekannte-einschränkungen)).

---

### Zeiterfassungsintegration

Das Modul verbindet die Module `hr_timesheet` und `account` mit österreichisch-spezifischer Abrechnungslogik.

#### Zur `account.analytic.line` hinzugefügte Zeiterfassungsfelder

| Feld | Typ | Beschreibung |
|---|---|---|
| `at_billable` | Boolean | Gibt an, ob dieser Eintrag bei der Rechnungserstellung berücksichtigt werden soll (Standard: `True`) |
| `at_billing_rate` | Float (EUR/Std.) | Stündlicher Verrechnungssatz; wird bei Mitarbeiterwechsel automatisch aus den `hourly_cost`-Daten des Mitarbeiters befüllt |
| `at_invoice_id` | Many2one → `account.move` | Die Rechnung, auf der dieser Eintrag abgerechnet wurde (wird automatisch gesetzt) |
| `at_invoiced` | Boolean (berechnet) | `True`, wenn `at_invoice_id` gesetzt ist |
| `at_invoice_line_description` | Char (berechnet, bearbeitbar) | Automatisch generierte Beschreibung, die Projekt, Aufgabe, Datum, Mitarbeiter und Notiz kombiniert |

#### Automatisch generierte Rechnungspositionsbeschreibung

Das Feld `at_invoice_line_description` wird folgendermaßen berechnet:

```
{Projektname} – {Aufgabenname} – {TT.MM.JJJJ} – {Mitarbeitername} – {Zeiterfassungsnotiz}
```

Leere Teile werden weggelassen. Das Ergebnis wird wortgetreu als Rechnungspositionsbeschreibung verwendet und kann manuell überschrieben werden.

#### UVA-Periodenschutz

Ein `@constrains`-Validator verhindert die Änderung eines Zeiterfassungseintrags, der:
- mit einer Rechnung verknüpft ist (`at_invoice_id` ist gesetzt), **und**
- in eine UVA-Periode fällt, die den Status `submitted` hat.

Dies stellt sicher, dass die in einer eingereichten UVA gemeldeten Beträge nicht durch rückwirkende Zeiterfassungsänderungen unbemerkt verändert werden können.

#### Schnellrechnung aus der Zeiterfassungsliste

Wählen Sie in der Zeiterfassungslistenansicht einen oder mehrere Einträge aus und verwenden Sie die Serveraktion **Aktion → Ausgewählte Zeiterfassungen fakturieren (AT)**. Diese ruft `action_create_at_invoice()` auf, das folgende Schritte durchführt:

1. Filterung auf abrechenbare, noch nicht fakturierte Einträge mit einem Projekt.
2. Gruppierung nach Projektkunden.
3. Erstellung einer `out_invoice` pro Kunde mit:
   - Jedem Zeiterfassungseintrag als eigener Rechnungsposition (Stunden × Verrechnungssatz).
   - `at_leistungszeitraum_start` / `_end` gesetzt auf das Mindest- bzw. Höchstdatum der Einträge.
4. Rückverlinkung der Zeiterfassungseinträge zur Rechnung über `at_invoice_id` und `at_timesheet_ids`.

#### Zeiterfassungs-Rechnungsassistent

Für die Sammelabrechnung mit mehr Steuerungsmöglichkeiten verwenden Sie **Buchhaltung → Zeiterfassungen fakturieren (AT)** oder **Zeiterfassung → Zeiterfassungen fakturieren (AT)**.

**Felder des Assistenten:**

| Feld | Beschreibung |
|---|---|
| Unternehmen | Standardmäßig das aktuelle Unternehmen |
| Verkaufsjournal | Zieljournal für die erstellten Rechnungen |
| Leistungszeitraum von/bis | Datumsbereichsfilter für die Zeiterfassung; wird auch auf jede Rechnung übertragen |
| Rechnungsdatum | Rechnungsdatum (Standard: heute) |
| Kunden (Filter) | Optional: Einschränkung auf bestimmte Kunden |
| Nur nicht fakturierte Einträge | Wenn aktiviert, werden bereits fakturierte Zeiterfassungseinträge übersprungen |
| Detaillierte Beschreibung einbeziehen | Wenn aktiviert, wird `at_invoice_line_description` verwendet; andernfalls wird der Aufgaben-/Projektname verwendet |
| Skonto (%) | Angebotener Barzahlungsrabatt; wird als `at_skonto_percent` auf alle erstellten Rechnungen geschrieben |
| Skonto-Tage | Wird in `at_skonto_days` geschrieben |

Eine **Vorschautabelle** wird in Echtzeit aktualisiert, wenn Sie Filter ändern. Sie zeigt jeden Zeiterfassungseintrag mit Kunde, Projekt, Aufgabe, Mitarbeiter, Datum, Stunden, Satz und Betrag. Gesamtstunden und Gesamtbetrag (excl. USt) werden als Zusammenfassungswerte angezeigt.

Ein Klick auf **Rechnungen erstellen** erstellt die nach Kunden gruppierten Rechnungen, verknüpft die Zeiterfassungseinträge und öffnet die erstellten Rechnungen.

---

### Skonto-Steuerkorrektur

Das österreichische Umsatzsteuerrecht (UStG § 16 Abs. 1) schreibt vor, dass bei Inanspruchnahme eines Skontos die Bemessungsgrundlage rückwirkend zu vermindern und der Umsatzsteuerbetrag entsprechend zu berichtigen ist. Dies unterscheidet sich von vielen anderen EU-Rechtsordnungen, in denen die USt auf den ursprünglich in Rechnung gestellten Betrag berechnet wird.

#### Konfiguration

Aktivieren Sie **Automatische Skonto-Steuerkorrektur** in den Unternehmenseinstellungen (standardmäßig aktiviert).

Setzen Sie `at_skonto_percent` und `at_skonto_days` auf einer Rechnung — entweder manuell im Reiter **Österreich / AT** oder über den Zeiterfassungs-Rechnungsassistenten.

#### Funktionsweise der Korrektur

Wenn `_at_create_skonto_tax_correction(payment_amount)` aufgerufen wird (ausgelöst bei der Zahlungserfassung), erstellt die Methode eine dreipolige Korrekturbuchung:

| Zeile | Konto | Richtung | Betrag |
|---|---|---|---|
| Erlösminderung | Erlöskonto | Soll | Skonto-Nettobetrag |
| USt-Korrektur | USt-Ausgangskonto | Soll | USt-Anteil des Skontos |
| Forderungsminderung | Partnerforderungskonto | Haben | Gesamter Skontobetrag |

Der Buchungssatz wird sofort gebucht und referenziert die ursprüngliche Rechnungsnummer mit dem Vermerk `(UStG § 16)`.

> **Hinweis:** Der Skonto-Hinweis wird gemäß den Richtlinien der Praxis auch als Zahlungsbedingungshinweis auf der Rechnungs-PDF gedruckt.

---

### Rechnungs-PDF-Bericht

Das Modul erweitert die Standard-Odoo-Rechnungs-QWeb-Vorlage (`account.report_invoice_document`) um einen österreichspezifischen Block, der unterhalb des Rechnungsinformationsbereichs erscheint. Der Block wird nur gerendert, wenn das Fiskalland des Unternehmens `AT` ist.

#### Gerenderte Elemente

| Element | Bedingung | Inhalt |
|---|---|---|
| **Leistungszeitraum** | Wenn eines der Datumsfelder gesetzt ist | `Leistungszeitraum: TT.MM.JJJJ – TT.MM.JJJJ` |
| **Skonto-Hinweis** | `at_skonto_percent > 0` | Vollständiger § 16-Hinweis mit Prozentsatz und Tagen |
| **Rechtshinweis** | `at_legal_notice` ist nicht leer | Vorformatierter Textblock (Whitespace wird beibehalten) |
| **Firmenbuchnummer** | `at_fnr` ist gesetzt | `FN {Nummer} {Gericht}` |
| **DVR-Nummer** | `at_dvr_number` ist gesetzt | `DVR: {Nummer}` |
| **UID des Ausstellers** | UID vorhanden und kein Kleinunternehmer | `UID: {vat}` |
| **Zeiterfassungszusammenfassung** | Zeiterfassungseinträge sind verknüpft | `Verrechnete Leistungen: {Stunden} Stunden (Zeiterfassung)` |

---

## Datenmodell-Referenz

### Neue Modelle

#### `at.uva.period`

| Feld | Typ | Beschreibung |
|---|---|---|
| `journal_id` | Many2one `account.journal` | Übergeordnetes Journal (erforderlich) |
| `company_id` | Many2one `res.company` | Bezug über das Journal |
| `date_from` | Datum | Periodenbeginn |
| `date_to` | Datum | Periodenende |
| `submission_date` | Datum | Einreichungsdatum |
| `state` | Auswahl | `draft` / `submitted` / `amended` |
| `total_taxable_base` | Währungsbetrag | Bemessungsgrundlage |
| `total_vat` | Währungsbetrag | Umsatzsteuer |
| `notes` | Text | Freitextnotizen |

#### `at.uva.wizard` / `at.uva.wizard.line`

Transiente Modelle, die vom UVA-Einreichungsassistenten verwendet werden. Werden nach der Assistentensitzung nicht gespeichert.

#### `at.zm.wizard` / `at.zm.wizard.line` / `at.zm.wizard.warning`

Transiente Modelle, die vom ZM-Assistenten verwendet werden. Werden nach der Assistentensitzung nicht gespeichert.

#### `at.timesheet.invoice.wizard` / `at.timesheet.invoice.wizard.line`

Transiente Modelle, die vom Zeiterfassungs-Rechnungsassistenten verwendet werden. Werden nach der Assistentensitzung nicht gespeichert.

### Modellerweiterungen

#### `res.company`

Neue Felder mit dem Präfix `at_*` — siehe [Unternehmenseinstellungen](#unternehmenseinstellungen).

#### `account.move` (Rechnung / Journalbuchung)

| Feld | Typ | Berechnet? | Beschreibung |
|---|---|---|---|
| `at_invoice_type` | Auswahl | ✓ (gespeichert) | Österreichische Rechnungsklassifizierung |
| `at_legal_notice` | Text | ✓ (gespeichert, bearbeitbar) | Automatisch generierter Rechtshinweis |
| `at_uid_partner` | Char | ✓ (related) | USt-Nummer des Partners |
| `at_skonto_percent` | Float | — | Skonto-Prozentsatz |
| `at_skonto_days` | Integer | — | Skonto-Zahlungsfenster in Tagen |
| `at_leistungszeitraum_start` | Datum | — | Beginn des Leistungszeitraums |
| `at_leistungszeitraum_end` | Datum | — | Ende des Leistungszeitraums |
| `at_reverse_charge` | Boolean | ✓ (gespeichert) | Steuerschuldwechsel-Flag |
| `at_zm_relevant` | Boolean | ✓ (gespeichert) | ZM-Melde-Flag |
| `at_timesheet_ids` | Many2many → `account.analytic.line` | — | Verknüpfte Zeiterfassungseinträge |
| `at_timesheet_hours` | Float | ✓ (gespeichert) | Summe der verknüpften Zeiterfassungsstunden |

#### `account.move.line` (Journalbuchungszeile)

| Feld | Typ | Berechnet? | Beschreibung |
|---|---|---|---|
| `at_tax_code` | Char | ✓ (gespeichert) | KZ-Code, extrahiert aus Steuer-Tags |

#### `account.journal`

| Feld | Typ | Beschreibung |
|---|---|---|
| `at_uva_period_ids` | One2many → `at.uva.period` | UVA-Einreichungsverlauf |
| `at_uva_submission_day` | Integer | Fälligkeitstag der UVA im Monat (Standard: 15) |

#### `account.analytic.line` (Zeiterfassung)

| Feld | Typ | Berechnet? | Beschreibung |
|---|---|---|---|
| `at_billable` | Boolean | — | In die Abrechnung einbeziehen |
| `at_billing_rate` | Float | — | Verrechnungssatz in EUR/Std. |
| `at_invoice_id` | Many2one → `account.move` | — | Verknüpfte Rechnung |
| `at_invoiced` | Boolean | ✓ (gespeichert) | Status-Flag für Fakturierung |
| `at_invoice_line_description` | Char | ✓ (gespeichert, bearbeitbar) | Text der Rechnungsposition |

---

## Menüstruktur

```
Buchhaltung
├── AT-Meldungen
│   ├── UVA (Umsatzsteuervoranmeldung)    → öffnet at.uva.wizard
│   ├── ZM (Zusammenfassende Meldung)      → öffnet at.zm.wizard
│   └── UVA-Perioden                       → Liste der at.uva.period
└── Buchungseinträge
    └── Zeiterfassungen fakturieren (AT)   → öffnet at.timesheet.invoice.wizard

Zeiterfassung
└── Zeiterfassungen fakturieren (AT)       → öffnet at.timesheet.invoice.wizard
```

---

## Workflow-Diagramme

### UVA-Einreichungs-Workflow

```
      ┌─────────────────────────────┐
      │  Rechnungen & Buchungen     │
      │  im Laufe des Monats buchen │
      └──────────────┬──────────────┘
                     │
                     ▼
      ┌─────────────────────────────┐
      │  UVA-Assistenten öffnen     │
      │  Periodendaten setzen       │
      │  Berechnete Beträge prüfen  │
      └──────────────┬──────────────┘
                     │
                     ▼
      ┌─────────────────────────────┐
      │  "UVA einreichen" klicken   │
      │  → at.uva.period erstellt   │
      │  → state = draft            │
      └──────────────┬──────────────┘
                     │
                     ▼
      ┌─────────────────────────────┐
      │  action_submit()            │
      │  → state = submitted        │
      │  → Buchungen GESPERRT       │
      │    (BAO § 132)              │
      └──────────────┬──────────────┘
                     │
           ┌─────────┴─────────┐
           │  Korrektur nötig?  │
         Nein                  │Ja
           ▼                   ▼
      ┌─────────┐        ┌──────────────┐
      │  Fertig │        │ action_amend │
      └─────────┘        │ → amended    │
                         │ Neuer UVA-WZ │
                         └──────────────┘
```

### Zeiterfassung → Rechnungs-Workflow

```
  Zeiterfassungseinträge
  (account.analytic.line)
       │
       │  at_billable = True
       │  at_invoiced = False
       │  project_id.partner_id gesetzt
       │
       ▼
  ┌──────────────────────────────┐
  │  Zeiterfassungs-Rechnungs-   │
  │  assistent                   │
  │  Datumsbereich festlegen     │
  │  Rechnungsdatum festlegen    │
  │  Skonto konfigurieren (opt.) │
  │  Positionen in Vorschau prüfen│
  └──────────────┬───────────────┘
                 │
                 ▼
  ┌──────────────────────────────┐
  │  Gruppierung nach            │
  │  project.partner_id          │
  │  Eine Rechnung pro Kunde     │
  └──────────────┬───────────────┘
                 │
                 ▼
  ┌──────────────────────────────┐
  │  account.move (out_invoice)  │
  │  ├─ Leistungszeitraum gesetzt│
  │  ├─ at_skonto_* gesetzt      │
  │  ├─ at_legal_notice berechn. │
  │  └─ at_timesheet_ids verk.   │
  └──────────────┬───────────────┘
                 │
                 ▼
  ┌──────────────────────────────┐
  │  Zeiterfassungseinträge      │
  │  markiert:                   │
  │  at_invoice_id = Rechnung    │
  │  at_invoiced = True          │
  └──────────────────────────────┘
```

---

## Häufig gestellte Fragen

**F: Funktioniert das Modul auch für Unternehmen, die nicht in Österreich ansässig sind?**

A: Die meisten Funktionen sind auf Unternehmen beschränkt, deren Fiskalland `AT` ist. Die Rechnungsvalidierung in `_at_validate_invoice_fields()` prüft vor der Ausführung explizit, ob `account_fiscal_country_id.code == 'AT'` gilt. Der Berichtsblock wird ebenfalls nur für österreichische Unternehmen gerendert. Sie können das Modul problemlos in einer Mehrinstanzen-Umgebung installieren, in der einzelne Unternehmen nicht österreichisch sind.

---

**F: Was passiert, wenn ich dieses Modul ohne `l10n_at` installiere?**

A: `l10n_at` ist als Abhängigkeit eingetragen und wird automatisch mitinstalliert. Ohne dieses Modul stehen der österreichische Kontenrahmen, die Steuervorlagen und die KZ-Steuer-Tags, die für die UVA-Berechnung erforderlich sind, nicht zur Verfügung.

---

**F: Kann ich den Zeiterfassungs-Rechnungsassistenten ohne `sale_timesheet` verwenden?**

A: Nein. `sale_timesheet` ist eine Pflichtabhängigkeit. Wenn Ihre Odoo-Instanz keine Verkaufsaufträge verwendet, können Sie den Zeiterfassungs-Rechnungsassistenten trotzdem nutzen — er setzt keinen bestehenden Verkaufsauftrag voraus. Die Abhängigkeit wird benötigt, damit das Modul korrekt geladen werden kann.

---

**F: Der ZM-Assistent zeigt eine Warnung wegen fehlender UIDs. Was ist zu tun?**

A: Öffnen Sie den Kundendatensatz (**Buchhaltung → Kunden** oder **Kontakte**), rufen Sie den Partner auf und geben Sie dessen EU-UID-Nummer im Feld **UID** ein (z. B. `DE123456789`). Öffnen Sie anschließend den ZM-Assistenten erneut. Die Warnung verschwindet, sobald alle ZM-relevanten Partner eine UID eingetragen haben.

---

**F: Ich habe Skonto auf einer Rechnung gesetzt. Wann wird die Steuerkorrektur gebucht?**

A: Die Methode `_at_create_skonto_tax_correction()` ist auf `account.move` vorhanden, muss jedoch zum Zahlungszeitpunkt explizit aufgerufen werden — beispielsweise aus einem angepassten Zahlungsregistrierungsablauf. Die automatische Auslösung bei der Zahlungsbuchung ist als geplante Erweiterung vorgesehen (siehe [Bekannte Einschränkungen](#bekannte-einschränkungen)).

---

**F: Kann ich eine eingereichte UVA-Periode rückgängig machen?**

A: Ja — klicken Sie auf **Als berichtigt markieren** im `at.uva.period`-Datensatz. Dadurch wird der Status auf `amended` gesetzt, was die Dopplungseinreichungs-Sperre aufhebt. Beachten Sie, dass dadurch die Journalbuchungen **nicht** automatisch entsperrt werden (die Hash-Tabellen-Sperre bleibt gem. BAO § 132 bestehen). Um Buchungen tatsächlich zu korrigieren, müssen Sie mit den vorhandenen gesperrten Buchungen arbeiten oder eine Folgeperiode verwenden.

---

**F: Die Kleinunternehmer-Umsatzgrenze zeigt EUR 35.000 an. Kann ich diesen Wert ändern?**

A: Ja. Das Feld `at_kleinunternehmer_revenue_limit` ist pro Unternehmen konfigurierbar. In Österreich beträgt die gesetzliche Grenze EUR 35.000 Nettoumsatz pro Jahr (Stand 2024, mit einer Toleranz von 15 % in einem von fünf aufeinanderfolgenden Jahren). Passen Sie den Wert an, wenn sich die Grenze ändert oder wenn Sie Unternehmen in verwandten Rechtsordnungen mit abweichenden Schwellenwerten verwalten.

---

## Bekannte Einschränkungen

| Bereich | Einschränkung | Geplante Lösung |
|---|---|---|
| **Skonto-Auslöser** | `_at_create_skonto_tax_correction()` wird bei der Zahlungserfassung nicht automatisch aufgerufen; der Aufruf muss manuell oder aus einem benutzerdefinierten Zahlungsablauf heraus erfolgen | Integration in die `action_post`-Überschreibung von `account.payment` in einem zukünftigen Release |
| **ZM-XML-Export** | Die FinanzOnline-XML-Datei wird noch nicht erzeugt; die Schaltfläche validiert die Daten und gibt die Assistentenansicht zurück | Implementierung von `at.zm.wizard.action_export_zm()` mit XSD-konformer FinanzOnline-XML-Generierung |
| **UVA-E-Einreichung** | Die direkte Einreichung über den FinanzOnline-Webservice ist nicht implementiert | Erfordert FinanzOnline-API-Zugangsdaten und HTTPS-Integration |
| **KZ-Aufschlüsselung in der UVA** | Das Modell `at.uva.wizard.line` ist definiert, wird aber derzeit nicht befüllt; es werden nur Summen angezeigt | Befüllung der Zeilen gruppiert nach KZ-Code aus `account.move.line.at_tax_code` |
| **Mehrwährungs-UVA** | Rechnungen in Fremdwährungen werden ohne Umrechnung summiert | Anwendung von `res.currency._convert()` zum Berechnungszeitpunkt |
| **Kleinunternehmer-Prüfung** | Es erscheint keine automatische Warnung, wenn der Jahresumsatz die konfigurierte Grenze überschreitet | Hinzufügen einer geplanten Aktion (`ir.cron`), die den laufenden Jahresumsatz berechnet und eine Aktivität oder E-Mail-Benachrichtigung auslöst |
| **Steuerschuldwechsel-Buchung** | Die automatische Klassifizierung erkennt Rechnungen mit Steuerschuldwechsel, erstellt aber nicht automatisch die zweiseitige RC-Journalbuchung | Implementierung als `action_post`-Hook unter Verwendung von `at_reverse_charge_account_id` und `at_reverse_charge_receivable_account_id` |

---

## Changelog

### 1.0.0 (Erstveröffentlichung)

- Modell `at.uva.period` mit Lebenszyklus `draft → submitted → amended` und BAO-§-132-Buchungssperre hinzugefügt.
- UVA-Assistent (`at.uva.wizard`) mit Echtzeitberechnung von Bemessungsgrundlage, Umsatzsteuer, Vorsteuer und Zahllast hinzugefügt.
- ZM-Assistent (`at.zm.wizard`) mit UID-gruppierten Zeilen und Warnhinweisen bei fehlenden UIDs hinzugefügt.
- Zeiterfassungs-Rechnungsassistent (`at.timesheet.invoice.wizard`) mit Echtzeit-Vorschau, Leistungszeitraum-Stempelung und Skonto-Feldern hinzugefügt.
- `at_*`-Felder zu `account.move` für österreichische Rechnungsklassifizierung, Rechtshinweis, Leistungszeitraum, Steuerschuldwechsel, ZM-Relevanz und Zeiterfassungsverknüpfung hinzugefügt.
- Berechnetes Feld `at_tax_code` (KZ) zu `account.move.line` hinzugefügt.
- `at_*`-Felder zu `account.analytic.line` für Verrechnungssatz, Fakturierungsstatus und Rechnungsbeschreibung hinzugefügt.
- `at_*`-Felder zu `res.company` und `res.config.settings` für Kleinunternehmer, Firmenbuch, DVR und UVA-Einstellungen hinzugefügt.
- `account.journal` um UVA-Periodenliste und Einreichungstag erweitert.
- Rechnungs-QWeb-PDF-Bericht um österreichischen Rechtsblock erweitert (Leistungszeitraum, Skonto, Firmenbuchnummer, UID, DVR, Zeiterfassungszusammenfassung).
- Validierung der USt-§-11-Pflichtangaben bei der Rechnungsbuchung.
- Hilfsmethod für Skonto-Steuerkorrektur gem. UStG § 16.