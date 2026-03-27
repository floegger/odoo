# Österreichische Rechtskonformitäts-Referenz — l10n_at_accounting

> Eine strukturierte Referenz der österreichischen Gesetze, Verordnungen und
> Verwaltungsrichtlinien, die das im Modul implementierte Buchführungs-,
> Rechnungslegungs- und Umsatzsteuer-Meldeverhalten regeln. Bestimmt für
> Buchhalter, Steuerberater und Entwickler, die die rechtliche Grundlage
> jeder technischen Entscheidung nachvollziehen müssen.

---

## Inhaltsverzeichnis

1. [Anwendbarer Rechtsrahmen](#anwendbarer-rechtsrahmen)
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
6. [EU-Richtlinien und Verordnungen](#eu-richtlinien-und-verordnungen)
7. [Technische Anforderungen FinanzOnline](#technische-anforderungen-finanzoonline)
8. [USt-Sätze Kurzübersicht](#ust-sätze-kurzübersicht)
9. [Rechnungsinhalts-Checkliste (UStG § 11)](#rechnungsinhalts-checkliste-ustg--11)
10. [Compliance-Entscheidungsbäume](#compliance-entscheidungsbäume)
11. [Glossar österreichischer Steuerbegriffe](#glossar-österreichischer-steuerbegriffe)

---

## Anwendbarer Rechtsrahmen

Das österreichische Buchführungs- und Umsatzsteuerrecht ist ein mehrschichtiges
System aus nationalen Gesetzen, EU-Richtlinien und Verwaltungsrichtlinien. Das
Modul setzt Pflichten um, die sich aus folgenden primären Rechtsquellen ergeben:

| Quelle | Vollständiger Titel | Abkürzung | Letzte wesentliche Änderung |
|---|---|---|---|
| Bundesumsatzsteuergesetz | Umsatzsteuergesetz 1994 | UStG | BGBl. I Nr. 108/2022 |
| Unternehmensrecht | Unternehmensgesetzbuch | UGB | BGBl. I Nr. 179/2023 |
| Abgabenverfahrensrecht | Bundesabgabenordnung | BAO | BGBl. I Nr. 112/2012 |
| Körperschaftsteuergesetz | Körperschaftsteuergesetz 1988 | KStG | BGBl. I Nr. 62/2018 |
| Einkommensteuergesetz | Einkommensteuergesetz 1988 | EStG | BGBl. I Nr. 135/2022 |
| EU-Mehrwertsteuerrichtlinie | Council Directive 2006/112/EC | MwStSystRL | OJ L 347, 11.12.2006 |
| EU-Durchführungsverordnung | Council Reg. 282/2011 | — | OJ L 77, 23.3.2011 |

> **Währung:** Alle in diesem Dokument genannten Geldschwellen sind in **EUR**
> angegeben und spiegeln den Rechtsstand des Steuerjahres 2024 wider. Die
> jeweils aktuellen Schwellenwerte sind vor dem Einsatz in der Produktion beim
> *Bundesministerium für Finanzen* (BMF) oder einem zugelassenen
> *Steuerberater* zu verifizieren.

---

## Umsatzsteuergesetz (UStG) — VAT Act

### § 6 — Tax Exemptions (Steuerbefreiungen)

#### § 6 Abs. 1 Z 27 — Kleinunternehmerregelung (Small Business Exemption)

**Gesetzesinhalt:** Ein im Inland ansässiger Unternehmer, dessen jährlicher
Nettoumsatz **EUR 35.000** nicht übersteigt, ist von der Pflicht zur
Verrechnung von Umsatzsteuer auf seine Lieferungen und Leistungen befreit.

**Wesentliche Voraussetzungen:**

- Der Schwellenwert wird anhand des **Netto**-Umsatzes berechnet (d. h.
  ohne jene Umsatzsteuer, die andernfalls angefallen wäre).
- Eine einmalige Überschreitung um bis zu **15 %** des Schwellenwertes ist
  innerhalb eines Fünfjahreszeitraums toleriert, ohne dass die
  Befreiungsvoraussetzungen verloren gehen.
- Der Kleinunternehmer darf für eigene Einkäufe **keinen**
  Vorsteuerabzug geltend machen.
- Der Unternehmer kann freiwillig durch Abgabe einer Erklärung beim Finanzamt
  zur Regelbesteuerung **optieren**. Diese Option bindet für **fünf Jahre**.
- Die Befreiung gilt ausschließlich für **inländische** Leistungen.
  Grenzüberschreitende Umsätze (innergemeinschaftliche oder an Drittländer)
  können weiterhin Registrierungs- und Meldepflichten auslösen.

**Implementierung im Modul:**

```
res.company.at_kleinunternehmer = True
  → account.move.at_invoice_type = 'kleinunternehmer'  (für out_invoice)
  → at_legal_notice enthält: "Gemäß § 6 Abs. 1 Z 27 UStG wird keine
    Umsatzsteuer berechnet (Kleinunternehmerregelung)."
  → UStG § 11 UID-Validierung für den Aussteller wird übersprungen
```

**Pflichthinweis auf der Rechnung:**

> *Gemäß § 6 Abs. 1 Z 27 UStG wird keine Umsatzsteuer berechnet
> (Kleinunternehmerregelung).*

---

### § 7 — Export Supplies (Ausfuhrlieferungen)

**Gesetzesinhalt:** Lieferungen von Gegenständen in Gebiete außerhalb der
Europäischen Union sind von der österreichischen Umsatzsteuer mit einem
Satz von 0 % befreit, sofern der Exporteur den Nachweis erbringen kann,
dass die Waren das Zollgebiet der EU verlassen haben.

**Erforderliche Nachweisdokumente:**

- Ausfuhranmeldung der Zollbehörde, oder
- Empfangsbestätigung des Frachtführers, die den Export belegt, oder
- Handelsunterlagen, die den physischen Austritt aus der EU belegen.

**Implementierung im Modul:**

```
account.move.at_invoice_type = 'export'
  (wenn partner.country_id nicht in base.europe.country_ids)
→ at_legal_notice enthält:
  "Steuerfreie Ausfuhrlieferung gemäß § 7 UStG."
```

---

### § 10 — Tax Rates (Steuersätze)

Österreich wendet drei positive Umsatzsteuersätze zuzüglich eines Nullsatzes an:

| Satz | Rechtsgrundlage | Hauptanwendungsfälle |
|---|---|---|
| **20 %** | § 10 Abs. 1 | Normalsatz — alle nicht nachfolgend aufgeführten Leistungen |
| **13 %** | § 10 Abs. 3 | Kunstgegenstände, lebende Tiere, Pflanzen, Brennholz, Wein aus eigenem Weinbau, Kurzzeit-Beherbergung (ab 2016) |
| **10 %** | § 10 Abs. 2 | Lebensmittel, Bücher, Arzneimittel, öffentlicher Verkehr, Beherbergung (Langzeit), landwirtschaftliche Betriebsmittel |
| **0 %** | § 6, Art. 7 | Ausfuhren, innergemeinschaftliche Lieferungen, bestimmte Finanzdienstleistungen |

**Ermäßigter Satz (10 %) — ausgewählte Leistungen (§ 10 Abs. 2):**

- Lebensmittel (Lebensmittel), einschließlich alkoholfreier Getränke
- Bücher, Broschüren, Zeitungen, Zeitschriften (in gedruckter und
  elektronischer Form ab 2020)
- Arzneimittel und medizinische Hilfsmittel
- Inländische Personenbeförderung
- Eintritte zu Kulturveranstaltungen (Kino, Theater, Museen)
- Beherbergungsleistungen (ausgenommen kurzfristige Ferienvermietung)
- Landwirtschaftliche Güter (bestimmte Saatgüter, Düngemittel, lebende Tiere)

**Zwischensteuersatz (13 %) — ausgewählte Leistungen (§ 10 Abs. 3):**

- Kunstgegenstände und Sammlerstücke
- Lebende Tiere und Pflanzen, die nicht dem 10 %-Satz unterliegen
- Brennholz
- Wein, den der Lieferant in eigenem Weinbau erzeugt hat
- Kurzzeit-Beherbergung (bis zu 28 Tage)
- Eintritte zu Sportveranstaltungen
- Flughafenleistungen

**Modulkonstanten-Referenz:**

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

Dies ist die zentrale Bestimmung, die regelt, welche Angaben auf einer
österreichischen Rechnung enthalten sein müssen. Die Methode
`_at_validate_invoice_fields()` des Moduls erzwingt diese Anforderungen
beim Bestätigen einer Rechnung.

#### § 11 Abs. 1 — Pflichtinhalt der Rechnung

Eine Rechnung (*Rechnung*) muss **alle** nachstehenden Elemente enthalten:

| Z | Pflichtangabe | Schwellenwert | Modulfeld/-prüfung |
|---|---|---|---|
| **Z 1** | Name und Anschrift des **Lieferanten** | Immer | Prüfung `company_id.name` |
| **Z 2** | Name und Anschrift des **Empfängers** | Rechnungen **> EUR 400** | Prüfung `partner_id` + Adresse |
| **Z 3** | **UID-Nummer** des Lieferanten | Immer (außer Kleinunternehmer) | Prüfung `company_id.vat` |
| **Z 3a** | **UID-Nummer** des Empfängers | Rechnungen **> EUR 10.000** | Prüfung `partner_id.vat` |
| **Z 4** | **Rechnungsdatum** (Ausstellungsdatum) | Immer | Prüfung `invoice_date` |
| **Z 5** | **Fortlaufende Rechnungsnummer** | Immer | Prüfung `name != '/'` |
| **Z 6** | **Menge und Bezeichnung** der gelieferten Waren/erbrachten Leistungen | Immer | Prüfung Zeilen-`name` |
| **Z 7** | **Nettobetrag** je Steuersatz, anzuwendender **Steuersatz**, daraus resultierender **Steuerbetrag** und **Bruttobetrag** | Immer | Prüfung auf Zeilen ungleich null |
| **Z 8** | Datum der Lieferung/Leistungserbringung, sofern vom Rechnungsdatum abweichend | Soweit zutreffend | Felder `at_leistungszeitraum_*` |
| **Z 9** | Bei innergemeinschaftlichen Lieferungen: UID des Empfängers und Hinweis auf Steuerbefreiung gem. Art. 7 | ig. Lieferung | automatischer Rechtshinweis |

#### § 11 Abs. 6 — Kleinbetragsrechnung (Simplified Invoice)

Rechnungen mit einem **Bruttobetrag von höchstens EUR 400** unterliegen
vereinfachten Anforderungen und müssen nur Folgendes enthalten:

- Name und Anschrift des Lieferanten
- Rechnungsdatum
- Bezeichnung der gelieferten Waren bzw. erbrachten Leistungen
- Bruttobetrag
- Anzuwendender Steuersatz (ohne gesonderten Ausweis von Nettobetrag und Steuer)
- Gegebenenfalls: Hinweis, dass keine Umsatzsteuer verrechnet wird (Kleinunternehmer)

Das Modul klassifiziert diese Rechnungen als `at_invoice_type = 'kleinbetragsrechnung'`
und überspringt die Prüfungen auf Empfängeranschrift und Empfänger-UID.

#### § 11 Abs. 7 — Elektronische Rechnungen

Elektronische Rechnungen haben dieselbe Rechtswirkung wie Papierrechnungen,
sofern:

- Echtheit der Herkunft und Unversehrtheit des Inhalts gewährleistet sind.
- Das Odoo-Standard-E-Rechnungsmodul (`account_edi_ubl_cii`) erfüllt diese
  Anforderung durch digitale Signatur oder verlässliche Prüfpfade.

#### Leistungszeitraum — Service Period

Obwohl kein eigenständiger Absatz, ist die Pflicht zur Angabe des **Datums
oder Zeitraums der Lieferung bzw. Leistungserbringung**, sofern dieser vom
Rechnungsdatum abweicht, in § 11 Abs. 1 Z 8 verankert. Dies ist
insbesondere relevant bei:

- Monatlicher Leistungsverrechnung
- Zeiterfassungsbasierter Rechnungslegung (geleistete Stunden über einen Monat)
- Abonnement- und Pauschalhonorarvereinbarungen

Das Modul speichert diese Angaben als `at_leistungszeitraum_start` und
`at_leistungszeitraum_end` auf `account.move` und druckt sie auf der
PDF-Rechnung aus.

---

### § 12 — Input Tax Deduction (Vorsteuerabzug)

**Gesetzesinhalt:** Ein umsatzsteuerlich registrierter Unternehmer darf die
für unternehmerische Einkäufe bezahlte Vorsteuer von der auf seine
Ausgangsleistungen geschuldeten Umsatzsteuer abziehen, sofern:

1. Er eine gültige Rechnung besitzt, die alle Anforderungen des § 11 erfüllt.
2. Der Einkauf für steuerpflichtige unternehmerische Zwecke verwendet wird.
3. Der Lieferant für Umsatzsteuer registriert ist.

**Bedeutung für dieses Modul:**

- Der UVA-Assistent unterscheidet bei der Berechnung der Zahllast (netto
  geschuldete Umsatzsteuer) zwischen **Umsatzsteuer** (aus Ausgangsrechnungen)
  und **Vorsteuer** (aus Eingangsrechnungen).
- Eine Rechnung, die die Anforderungen des § 11 nicht erfüllt, **kann** nicht
  als Grundlage für den Vorsteuerabzug dienen. Dies ist der wesentliche Grund,
  warum das Modul eine strenge § 11-Validierung erzwingt — mangelhafte
  Rechnungen setzen den Kunden dem Risiko aus, dass sein Vorsteuerabzug
  im Rahmen einer Prüfung verweigert wird.

---

### § 16 — Changes to the Tax Base (Änderung der Bemessungsgrundlage)

#### § 16 Abs. 1 — Skonto (Cash Discount) Tax Correction

**Gesetzesinhalt:** Ändert sich die Bemessungsgrundlage einer Lieferung oder
Leistung nach Ausstellung der ursprünglichen Rechnung — etwa weil ein
Skonto in Anspruch genommen wird — sind **beide** Vertragsparteien
verpflichtet, eine entsprechende Berichtigung des Umsatzsteuerbetrags
vorzunehmen.

**Funktionsweise in der Praxis:**

Angenommen, eine Rechnung über EUR 1.200 brutto (EUR 1.000 netto + EUR 200
USt bei 20 %). Es wird ein Skonto von 2 % gewährt. Zahlt der Kunde innerhalb
der Skontofrist, leistet er EUR 1.176. Die Bemessungsgrundlage beträgt nun
EUR 980, die korrekte Umsatzsteuer EUR 196. Beide Parteien müssen ihre
Umsatzsteuerkonten um EUR 4 berichtigen.

**Die österreichische Rechtslage unterscheidet sich von Deutschland:** In
Österreich ist die Berichtigung **verpflichtend**, und zwar unabhängig davon,
ob der Skonto tatsächlich in Anspruch genommen wird. Manche Auslegungen
verlangen die Berichtigung bereits auf Basis des *möglichen* Skontos. Das
Modul folgt dem konservativen Ansatz: Die Berichtigung wird nur erstellt, wenn
der Skonto bei der Zahlung nachweislich in Anspruch genommen wurde.

**Implementierung im Modul:**

```
account.move.at_skonto_percent > 0
  → at_legal_notice enthält Skonto-Hinweistext
  → PDF-Rechnung zeigt: "Bei Zahlung innerhalb von N Tagen gewähren wir X%
    Skonto. Im Falle der Inanspruchnahme des Skontos wird die Umsatzsteuer
    gem. § 16 Abs. 1 UStG berichtigt."
  → _at_create_skonto_tax_correction() wird zum Zahlungszeitpunkt aufgerufen
```

**Struktur des Berichtigungsbuchungssatzes:**

```
Soll  Erlöskonto              (Netto-Skontobetrag)
Soll  USt-Verbindlichkeitskonto (USt-Anteil des Skontos)
Haben Forderungen aus L+L     (voller Brutto-Skontobetrag)
```

---

### § 19 — Tax Debtor / Reverse Charge (Steuerschuldner)

#### § 19 Abs. 1 — Übertragung der Steuerschuld (Reverse Charge)

**Gesetzesinhalt:** Bei bestimmten Umsätzen wird die Umsatzsteuerschuld vom
Lieferanten auf den Leistungsempfänger übertragen. Der Lieferant stellt eine
Rechnung ohne Umsatzsteuer aus; der Empfänger setzt die Steuer im Wege der
Selbstberechnung an (sowohl als Umsatzsteuer als auch — sofern berechtigt —
als Vorsteuer in derselben Voranmeldung).

**Fälle, in denen in Österreich Reverse Charge zur Anwendung kommt:**

| Sachverhalt | Rechtsgrundlage |
|---|---|
| Lieferung durch einen nicht im Inland ansässigen ausländischen Unternehmer an ein österreichisches umsatzsteuerregistriertes Unternehmen | § 19 Abs. 1 zweiter Satz |
| Bauleistungen zwischen umsatzsteuerregistrierten Unternehmen | § 19 Abs. 1a |
| Lieferung von Gas, Strom, Wärme, Kälte über Netze | § 19 Abs. 1b |
| Lieferung von Treibhausgasemissionszertifikaten | § 19 Abs. 1c |
| Lieferung von Mobiltelefonen, integrierten Schaltkreisen, Spielkonsolen über EUR 5.000 | § 19 Abs. 1d |
| Lieferung von Roh- und Halbfertigmetallen | § 19 Abs. 1e |

**Pflichthinweis auf der Rechnung:**

> *Steuerschuldnerschaft des Leistungsempfängers (Reverse Charge gem. § 19
> Abs. 1 UStG).*

**Implementierung im Modul:**

```
account.move._has_reverse_charge_taxes() == True
  → at_invoice_type = 'reverse_charge'
  → at_reverse_charge = True
  → Warnhinweis auf dem Rechnungsformular
  → at_legal_notice enthält Reverse-Charge-Text
```

Erkennungslogik: Ein Steuer-Code wird als Reverse Charge klassifiziert, wenn
sein Satz 0 % beträgt, er auf Verkaufs- oder Einkaufsumsätze anzuwenden ist
und er mindestens eine Steuerbemessungszeile vom Typ `'tax'` aufweist, die auf
ein Konto verweist (d. h. die USt wird trotz des 0 %-Satzes auf der Basis
gebucht).

#### UVA-Meldekennzahlen für Reverse Charge

| KZ | Beschreibung |
|---|---|
| KZ 021 | Steuerschuld auf den Empfänger übertragen (§ 19 Abs. 1 zweiter Satz) |
| KZ 022 | Reguläre Umsatzsteuer 20 % |
| KZ 057 | Vorsteuer aus innergemeinschaftlichen Erwerben |
| KZ 066 | Vorsteuer aus Reverse Charge (§ 19 Abs. 1) |

---

### § 21 — Assessment and Payment (Veranlagung und Vorauszahlung)

#### § 21 Abs. 1 — Monatliche UVA (Umsatzsteuervoranmeldung)

**Gesetzesinhalt:** Jeder umsatzsteuerregistrierte Unternehmer ist
verpflichtet:

1. Die Umsatzsteuerschuld für jeden **Kalendermonat** (Voranmeldungszeitraum)
   zu berechnen.
2. Eine UVA beim Finanzamt bis zum **15. Tag des zweitfolgenden Monats**
   nach dem Voranmeldungszeitraum einzureichen (d. h. die Jänner-UVA ist
   bis 15. März fällig).
3. Die Zahllast am selben Datum zu entrichten.
4. Wurde eine **Dauerfristverlängerung** gewährt, verschiebt sich die
   Frist auf den 15. des drittfolgenden Monats nach dem Voranmeldungszeitraum.

**Implementierung im Modul:**

```
at.uva.period
  → date_from / date_to definieren den monatlichen Zeitraum
  → submission_date protokolliert den Einreichungszeitpunkt
  → at_uva_submission_day auf account.journal = 15 (Standard, konfigurierbar)
```

#### § 21 Abs. 2 — Quartalsweise UVA

**Gesetzesinhalt:** Unternehmer, deren jährliche Umsatzsteuerschuld im
vorangegangenen Jahr **EUR 7.500 nicht überstiegen** hat, können die
Einreichung von UVAs auf Quartalsbasis beantragen.

**Implementierung im Modul:**

```
at.uva.wizard.period_type = 'quarterly'
  → date_from / date_to umfassen ein Kalenderquartal
```

#### § 21 Abs. 3 — Zusammenfassende Meldung (ZM)

**Gesetzesinhalt:** Unternehmer, die innergemeinschaftliche Warenlieferungen
oder grenzüberschreitende Dienstleistungen an andere umsatzsteuerregistrierte
EU-Unternehmen erbringen, müssen eine **Zusammenfassende Meldung** (ZM — EC
Sales List) beim Finanzamt einreichen.

**Meldefrequenz:**

| Jährlicher innergemeinschaftlicher Lieferungswert | Meldefrequenz |
|---|---|
| ≤ EUR 100.000 im laufenden und vorangegangenen Jahr | Quartalsweise |
| > EUR 100.000 in einem Quartal | Monatlich (ab diesem Monat unmittelbar) |

**Inhaltliche Anforderungen:**

Jede ZM-Zeile muss enthalten:
- Den Mitgliedstaaten-Code des Empfängers (zweistelliger ISO-Code)
- Die UID-Nummer des Empfängers
- Den gesamten Nettolieferungswert im Meldezeitraum
- Einen Umsatzartindikator (Warenlieferung, Dreiecksgeschäft, Dienstleistung)

**Einreichungsweg:** FinanzOnline (elektronische Einreichung verpflichtend für
buchführungspflichtige Unternehmen; für alle anderen optional, aber empfohlen).

**Frist:** Dieselbe wie für die UVA — 15. des zweitfolgenden Monats (bzw.
15. des Folgemonats bei elektronischer Einreichung über FinanzOnline).

**Implementierung im Modul:**

```
account.move.at_zm_relevant = True
  (berechnet, wenn at_invoice_type in ('ig_lieferung', 'ig_erwerb'))

at.zm.wizard
  → gruppiert Rechnungen nach Partner-UID
  → kennzeichnet fehlende UIDs als Warnungen
  → action_export_zm() ist der Integrationspunkt für den FinanzOnline-XML-Export
```

#### § 21 Abs. 6 — Annual VAT Return (Jahresumsatzsteuererklärung)

**Gesetzesinhalt:** Zusätzlich zu den monatlichen/quartalsweisen UVAs sind
Unternehmer verpflichtet, bis zum **30. April** des Folgejahres (bzw. bis
30. Juni bei elektronischer Einreichung über FinanzOnline) eine
**Jahresumsatzsteuererklärung** (Formular U1 oder U30) einzureichen.

Die Jahreserklärung gleicht die Summe aller UVA-Erklärungen mit den
tatsächlichen Jahreszahlen ab. Differenzen werden mit dem Finanzamt
abgerechnet.

> Die Jahreserklärung ist in dieser Modulversion nicht unmittelbar
> implementiert. Der in `at.uva.period` gespeicherte UVA-Zeitraumverlauf
> liefert die für deren Erstellung erforderlichen Daten.

---

### Art. 7 — Intra-Community Supplies (Innergemeinschaftliche Lieferungen)

**Gesetzesinhalt:** Eine Lieferung von Gegenständen an ein
umsatzsteuerregistriertes Unternehmen in einem anderen EU-Mitgliedstaat ist
von der österreichischen Umsatzsteuer befreit, wenn:

1. Die Gegenstände Österreich physisch verlassen und in einen anderen
   EU-Mitgliedstaat gelangen.
2. Der Empfänger in seinem Mitgliedstaat für Umsatzsteuer registriert ist.
3. Die UID des Empfängers im **MIAS** (VAT Information Exchange System)
   verifiziert wurde.
4. Der Lieferant Belege für die grenzüberschreitende Warenbewegung besitzt
   (CMR-Frachtbrief, Frachtrechnung usw.).

**Pflichthinweis auf der Rechnung (§ 11 Abs. 1 Z 9):**

> *Steuerfreie innergemeinschaftliche Lieferung gemäß Art. 7 UStG
> i.V.m. § 11 Abs. 1 Z 9 UStG.*

**UVA-Meldung:** Der Nettowert ist unter **KZ 000** (Gesamtumsatz) und dem
maßgeblichen ZM-Code zu melden (z. B. KZ 017 für ig. Warenlieferungen).

**Implementierung im Modul:**

```
account.move.at_invoice_type = 'ig_lieferung'
  (wenn move_type = 'out_invoice' AND Partner in EU, nicht AT)
→ at_zm_relevant = True
→ Rechtshinweis enthält Art.-7-Text
```

---

### Art. 12 — Intra-Community Acquisitions (Innergemeinschaftliche Erwerbe)

**Gesetzesinhalt:** Ein österreichisches umsatzsteuerregistriertes Unternehmen,
das Gegenstände von einem Lieferanten in einem anderen EU-Mitgliedstaat
erwirbt, muss österreichische Umsatzsteuer auf den Erwerb im Wege der
Selbstberechnung ansetzen (Erwerbsteuer) und diese gleichzeitig — sofern
berechtigt — als Vorsteuer geltend machen. Dies führt bei vollständig
steuerpflichtigen Unternehmen zu einem umsatzsteuerneutralen Ergebnis.

**UVA-Meldung:** Gemeldet unter KZ 070 (Bemessungsgrundlage für ig. Erwerbe)
und KZ 072 (USt auf ig. Erwerbe); Vorsteuer geltend gemacht unter KZ 065.

**Implementierung im Modul:**

```
account.move.at_invoice_type = 'ig_erwerb'
  (wenn move_type = 'in_invoice' AND Partner in EU, nicht AT)
→ at_zm_relevant = True
```

---

## Unternehmensgesetzbuch (UGB) — Commercial Code

### § 14 — Business Documents (Geschäftspapiere)

**Gesetzesinhalt:** Jedes Geschäftspapier, das von einer im österreichischen
Firmenbuch eingetragenen Gesellschaft ausgestellt wird, muss folgende Angaben
tragen:

1. Den vollständigen eingetragenen Firmennamen (Firma) in der Form, wie er im
   Firmenbuch erscheint.
2. Die **Firmenbuchnummer** (z. B. `FN 123456 f`).
3. Das **Firmenbuchgericht** (zuständiges Gericht, z. B. *Handelsgericht Wien*).
4. Den Sitz der Gesellschaft.

Diese Pflicht gilt für **alle** ausgehenden Geschäftsdokumente, einschließlich
Rechnungen, Auftragsbestätigungen, Lieferscheine, Briefe, E-Mails mit
geschäftlichem Inhalt und Webseiten.

**Einzelunternehmer und Personengesellschaften**, die im Firmenbuch eingetragen
sind, unterliegen denselben Pflichten. Nicht eingetragene Einzelunternehmer
(Einzelunternehmer unterhalb der Eintragungsschwelle) sind davon befreit.

**Implementierung im Modul:**

```
res.company.at_fnr               → wird in der PDF-Rechnungsfußzeile gedruckt
res.company.at_firmenbuchgericht → wird in der PDF-Rechnungsfußzeile gedruckt
```

**Beispiel für die PDF-Ausgabe:**

> FN 123456 f Handelsgericht Wien

### § 189–§ 216 — Annual Financial Statements

Das österreichische Unternehmensrecht verpflichtet Unternehmen, die die
Buchführungspflichtgrenze überschreiten (Jahresumsatz > EUR 700.000 oder
andere Kriterien nach § 189 UGB), Jahresabschlüsse nach den **Grundsätzen
ordnungsmäßiger Buchführung** (GoB) zu erstellen.

Der Jahresabschluss umfasst:

- **Bilanz**
- **Gewinn- und Verlustrechnung** (GuV)
- **Anhang**
- Bei großen Unternehmen: **Lagebericht**

Der von `l10n_at` verwendete österreichische Kontenrahmen
(*Einheitskontenrahmen 2010* — EKR 2010) ist so strukturiert, dass er die
Erstellung dieser Abschlüsse erleichtert. Die Bilanzkennzeichen (`Bilanz AAI1`,
`Bilanz ABI1` usw.) auf den Konten entsprechen unmittelbar den gesetzlichen
Bilanzpositionen nach UGB § 224.

---

## Bundesabgabenordnung (BAO) — Federal Fiscal Code

### § 131 — Bookkeeping Requirements (Bücher und Aufzeichnungen)

**Gesetzesinhalt:** Bücher und Aufzeichnungen müssen so geführt werden, dass
ein Dritter (Prüforgan) die Geschäftsvorfälle innerhalb angemessener Zeit
nachvollziehen kann. Die Aufzeichnungen müssen:

- **Vollständig** sein — jeder Geschäftsvorfall muss erfasst werden.
- **Richtig** sein — Buchungen müssen mit den zugrundeliegenden Belegen
  übereinstimmen.
- **Zeitgerecht** sein — ohne unnötigen Verzug erfasst werden.
- **Geordnet** sein — systematisch, mit klaren Verweisen zwischen Belegen
  und Buchungen.
- **Unveränderbar** sein — Buchungen dürfen nicht gelöscht werden; Korrekturen
  sind durch neue Buchungen (Stornobuchungen) vorzunehmen, nicht durch
  Überschreiben.

Das Unveränderbarkeitsgebot bildet die rechtliche Grundlage für die
**verkettete Hash-Integritätsfunktion** von Odoo (`restrict_mode_hash_table`).

### § 132 — Retention Obligations (Aufbewahrungspflicht)

**Gesetzesinhalt:** Alle Bücher, Aufzeichnungen, Belege und sonstigen für die
Besteuerung relevanten Unterlagen sind **sieben Jahre** ab Ende des
Kalenderjahres, in dem sie entstanden sind, aufzubewahren. Dazu zählen:

- Journal und Hauptbuch
- Urbelege (erhaltene und ausgestellte Rechnungen)
- Kontoauszüge
- Verträge
- Elektronische Aufzeichnungen samt zugehöriger Software- und
  Formatdokumentation

Für Unterlagen im Zusammenhang mit **Grundstücken** beträgt die
Aufbewahrungsfrist **22 Jahre**.

**Elektronische Aufzeichnungen** müssen während der gesamten
Aufbewahrungsfrist zugänglich und maschinell lesbar bleiben. Die alleinige
Aufbewahrung von PDF-Exporten ist nur dann ausreichend, wenn die
zugrundeliegenden Daten rekonstruiert werden können; idealerweise werden die
originalen Datenbankdatensätze aufbewahrt.

**Implementierung im Modul:**

Der unmittelbarste Ausdruck von BAO § 132 in diesem Modul ist der
**UVA-Perioden-Sperrmechanismus**:

```
at.uva.period.action_submit()
  (wenn company.at_uva_lock_posted = True)
  → account.move.restrict_mode_hash_table = True
     für alle in der Periode gebuchten Vorgänge
```

Sobald `restrict_mode_hash_table` gesetzt ist, verhindert Odoo jegliche
Bearbeitung des Buchungssatzes und bezieht ihn in die Hash-Kette ein, die
die Integrität des Prüfpfads gewährleistet. Der Versuch, einen solchen
Buchungssatz über die Benutzeroberfläche oder das ORM zu ändern, führt zu
einem Fehler.

**Praktische Konsequenz:** Nach Einreichung einer UVA kann ein
Buchungsfehler nicht durch einfaches Bearbeiten des ursprünglichen
Buchungssatzes korrigiert werden. Stattdessen muss entweder:
1. Ein **berichtigender Buchungssatz** (Stornobuchung + neue Buchung)
   erstellt werden, oder
2. Der UVA-Zeitraum berichtigt und eine neue Einreichung für den
   korrigierten Zeitraum erstellt werden.

---

## Einkommensteuergesetz (EStG) — Income Tax Act

Das Modul setzt EStG-Bestimmungen zwar nicht unmittelbar um, jedoch sind
zwei Bereiche für die Zeiterfassungs- und Rechnungslegungsworkflows relevant:

### § 4 Abs. 3 — Einnahmen-Ausgaben-Rechnung (Cash Basis Accounting)

Unternehmer unterhalb der Buchführungspflichtgrenze nach UGB § 189 dürfen
eine vereinfachte **Einnahmen-Ausgaben-Rechnung** (EAR) verwenden. Unter
der EAR gilt:

- Einnahmen werden bei Zufluss erfasst (nicht bei Rechnungsstellung).
- Ausgaben werden bei Abfluss erfasst (nicht bei Rechnungseingang).
- Eine Bilanz ist nicht erforderlich; eine einfache Einnahmen-Ausgaben-
  Übersicht genügt.

Der Kontenrahmen `l10n_at` sowie die Umsatzsteuerkonfiguration in diesem
Modul sind mit beiden Buchführungsmethoden — Bilanzierung und EAR —
kompatibel, da die Unterscheidung auf Ebene der Buchungssätze in Odoo
vorgenommen wird.

### § 20 Abs. 1 Z 2 — Nicht abzugsfähige Aufwendungen

Bestimmte Aufwandskategorien sind steuerlich nicht abzugsfähig, auch wenn
eine gültige Umsatzsteuerrechnung vorliegt, darunter:

- Repräsentationsaufwendungen oberhalb der gesetzlichen Grenze
- Strafen und Geldbußen
- Bestimmte Kosten für privat genutzte Kraftfahrzeuge

Diese Bereiche liegen außerhalb des Anwendungsbereichs dieses Moduls, sind
jedoch bei der Konfiguration von Produkt- und Kontenzuordnungen zu beachten.

---

## EU-Richtlinien und Verordnungen

### Council Directive 2006/112/EC (VAT Directive)

Das österreichische UStG ist die innerstaatliche Umsetzung dieser
EU-Richtlinie. Für dieses Modul maßgebliche Artikel:

| EU-Artikel | Österreichische Umsetzung | Gegenstand |
|---|---|---|
| Art. 226 | UStG § 11 | Pflichtinhalt der Rechnung |
| Art. 220a, 220 | UStG § 11 Abs. 7 | Vereinfachte Rechnungen |
| Art. 138 | UStG Art. 7 | Steuerbefreiung für innergemeinschaftliche Lieferungen |
| Art. 196 | UStG § 19 Abs. 1 | Reverse Charge — verpflichtend bei grenzüberschreitenden B2B-Dienstleistungen |
| Art. 90 | UStG § 16 | Minderung der Bemessungsgrundlage |
| Art. 287 | UStG § 6 Abs. 1 Z 27 | Kleinunternehmer-Schwellenwert (AT: EUR 35.000) |

### Council Regulation 282/2011 (Implementing Regulation)

Diese Verordnung enthält verbindliche Klarstellungen zur Anwendung der
Mehrwertsteuerrichtlinie, insbesondere zu:

- Den Leistungsortregeln für Dienstleistungen (Art. 18–24)
- Der Definition der festen Niederlassung für umsatzsteuerliche Zwecke (Art. 11)
- Der Bemessungsgrundlage für unternehmensinterne Lieferungen (Art. 75)

---

## Technische Anforderungen FinanzOnline

### Überblick

FinanzOnline ist das elektronische Portal der österreichischen
Finanzbehörde für die Einreichung von Steuererklärungen und den
behördlichen Schriftverkehr. Es wird vom
*Bundesministerium für Finanzen* (BMF) betrieben.

**Elektronische Einreichung ist verpflichtend, wenn:**
- Der Jahresumsatz EUR 30.000 überschreitet (seit 2012 betrifft dies
  praktisch alle Unternehmen)
- UVA, ZM und Jahresumsatzsteuererklärungen sind elektronisch einzureichen

### ZM XML Schema

Die ZM-Einreichung muss dem vom BMF veröffentlichten FinanzOnline-XSD-Schema
entsprechen. Wesentliche Strukturelemente:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ZMeldung
  xmlns="urn:schemas-microsoft-com:xml-diffgram-v1"
  Fassung="2019">
  <Info>
    <Zeitraum>
      <Jahr>2024</Jahr>
      <Monat>01</Monat>  <!-- oder <Quartal>1</Quartal> -->
    </Zeitraum>
    <TID>AT1234567890</TID>  <!-- Steuernummer oder UID -->
  </Info>
  <Positionen>
    <Position>
      <LKZ>DE</LKZ>         <!-- Ländercode des Partners -->
      <UID>DE123456789</UID> <!-- UID des Partners ohne Länderpräfix -->
      <Betrag>10000.00</Betrag>
      <Art>L</Art>           <!-- L=Lieferung, D=Dienstleistung, D3=Dreiecksgeschäft -->
    </Position>
    ...
  </Positionen>
</ZMeldung>
```

Die Methode `action_export_zm()` auf `at.zm.wizard` ist der vorgesehene
Integrationspunkt für die Erzeugung dieses XML. Eine Implementierungsanleitung
findet sich in der
[Technischen Referenz](technical_reference.md#implementing-finanzoonline-zm-xml-export).

### UVA U30 / U1 Form Structure

Die reguläre UVA wird auf Formular **U30** (monatlich/quartalsweise)
eingereicht. Die wichtigsten Kennzahlen (KZ — Feldnummern) sind:

| KZ | Beschreibung | Vorzeichenkonvention |
|---|---|---|
| 000 | Gesamtumsatz | Positiv |
| 011 | Ausfuhrlieferungen (§ 7) | Positiv |
| 017 | Ig. Lieferungen (Art. 7) | Positiv |
| 021 | RC-Lieferungen (§ 19 Abs. 1 zweiter Satz) | Positiv |
| 022 | Bemessungsgrundlage Umsatzsteuer 20 % | Positiv |
| 029 | Bemessungsgrundlage Umsatzsteuer 10 % | Positiv |
| 006 | Umsatzsteuer 20 % | Positiv |
| 007 | Umsatzsteuer 10 % | Positiv |
| 060 | Vorsteuer — inländische Einkäufe | Positiv |
| 065 | Vorsteuer — ig. Erwerbe | Positiv |
| 066 | Vorsteuer — RC (§ 19 Abs. 1) | Positiv |
| 083 | Zahllast (insgesamt zu zahlende USt) | Positiv bei Zahllast |
| 084 | Überschuss (insgesamt erstattungsfähige USt) | Positiv bei Überschuss |

Das Feld `at_tax_code` auf `account.move.line` speichert die aus den
`l10n_at`-Steuerkennzeichen extrahierte KZ und ermöglicht die Gruppierung
von Zeilen nach KZ für die U30-Aufgliederung.

---

## USt-Sätze Kurzübersicht

| Satz | Bezeichnung | Häufige Anwendungsfälle | UStG-Grundlage |
|---|---|---|---|
| **20 %** | Normalsteuersatz | Die meisten Waren und Dienstleistungen, B2B-Software, freiberufliche Leistungen, Reparaturen | § 10 Abs. 1 |
| **13 %** | Zwischensteuersatz | Kunstgegenstände, lebende Tiere, Kurzzeit-Beherbergung, Wein (Eigenproduktion), Sportveranstaltungen | § 10 Abs. 3 |
| **10 %** | Ermäßigter Steuersatz | Lebensmittel, Bücher, Zeitungen, Arzneimittel, inländischer Personenverkehr, Langzeit-Beherbergung | § 10 Abs. 2 |
| **0 %** | Steuerfrei mit Vorsteuerabzug | Ausfuhren (§ 7), ig. Lieferungen (Art. 7) | §§ 6–8, Art. 7 |
| **0 %** | Steuerfrei ohne Vorsteuerabzug | Versicherungen, Bankgeschäfte, ärztliche Leistungen, Bildung | § 6 Abs. 1 Z 1–26 |
| **0 %** | Reverse Charge | Grenzüberschreitende B2B-Dienstleistungen, Bauleistungs-RC | § 19 Abs. 1 |
| **0 %** | Kleinunternehmer | Alle Inlandsumsätze qualifizierter Kleinunternehmer | § 6 Abs. 1 Z 27 |

---

## Rechnungsinhalts-Checkliste (UStG § 11)

Anhand dieser Checkliste ist eine österreichische Rechnung vor dem Versand
oder der Verbuchung zu prüfen.

### Standard Invoice (> EUR 400)

- [ ] **Name des Lieferanten** (vollständiger Firmenname gemäß Firmenbuch oder Handelsname)
- [ ] **Anschrift des Lieferanten** (Straße, Postleitzahl, Ort)
- [ ] **UID des Lieferanten** (Format: `ATU` + 8 Stellen, z. B. `ATU12345678`)
  - *Entfällt für Kleinunternehmer*
- [ ] **Name des Empfängers** (vollständiger Firmenname)
- [ ] **Anschrift des Empfängers** (Straße, Postleitzahl, Ort)
- [ ] **UID des Empfängers** (erforderlich, wenn Rechnungsbetrag > EUR 10.000)
- [ ] **Rechnungsdatum** (Ausstellungsdatum)
- [ ] **Fortlaufende Rechnungsnummer** (eindeutig, niemals wiederverwendet)
- [ ] **Zeilenbeschreibungen** (jede Zeile muss die Waren/Leistungen beschreiben)
- [ ] **Mengenangaben** (Maßeinheiten soweit zutreffend, z. B. Stunden, kg, Stück)
- [ ] **Nettobetrag je Steuersatz** (Nettobetrag je Steuersatz)
- [ ] **Anzuwendender Steuersatz** (z. B. 20 %, 10 %)
- [ ] **Steuerbetrag je Satz** (Steuerbetrag)
- [ ] **Bruttobetrag** (Gesamtbetrag inkl. USt)
- [ ] **Leistungszeitraum** (sofern der Leistungszeitraum vom Rechnungsdatum abweicht)
- [ ] **Rechtshinweise** nach Bedarf:
  - Kleinunternehmer-Hinweis (sofern zutreffend)
  - Reverse-Charge-Hinweis (sofern zutreffend)
  - Ig.-Lieferungs-Hinweis (sofern zutreffend)
  - Ausfuhrhinweis (sofern zutreffend)
  - Skonto-Hinweis (sofern Skonto angeboten wird)
- [ ] **Firmenbuchnummer** (bei Eintragung im Firmenbuch — UGB § 14)
- [ ] **Firmenbuchgericht** (zuständiges Gericht — UGB § 14)

### Kleinbetragsrechnung (≤ EUR 400)

- [ ] Name und Anschrift des Lieferanten
- [ ] Rechnungsdatum
- [ ] Bezeichnung der Waren/Leistungen
- [ ] Bruttobetrag
- [ ] Steuersatz (nur Prozentsatz — kein gesonderter Ausweis von Netto/Steuer erforderlich)
- [ ] Rechtshinweise (Kleinunternehmer / RC / ig. Lieferung soweit zutreffend)

### Intra-Community Supply (ig. Lieferung)

Alle Pflichtangaben der Standardrechnung **zuzüglich:**
- [ ] UID des Empfängers (verpflichtend, nicht nur bei > EUR 10.000)
- [ ] Rechtshinweis: *„Steuerfreie innergemeinschaftliche Lieferung gemäß Art. 7 UStG"*
- [ ] Vor Ausstellung im MIAS geprüft

---

## Compliance-Entscheidungsbäume

### Entscheidungsbaum 1: Welche Umsatzsteuerbehandlung gilt für diese Rechnung?

```
Ist das Unternehmen ein Kleinunternehmer (§ 6 Abs. 1 Z 27)?
│
├── JA → Keine USt wird verrechnet. Rechtshinweis hinzufügen.
│         Modul: at_invoice_type = 'kleinunternehmer'
│
└── NEIN
    │
    Erfolgt die Lieferung/Leistung an einen Kunden außerhalb Österreichs?
    │
    ├── JA
    │   │
    │   Befindet sich der Kunde in einem EU-Mitgliedstaat?
    │   │
    │   ├── JA (EU, nicht AT)
    │   │   │
    │   │   Ist der Kunde in seinem Mitgliedstaat umsatzsteuerregistriert?
    │   │   │
    │   │   ├── JA → Ig. Lieferung (Art. 7). Nullsatz.
    │   │   │         Ig.-Rechtshinweis hinzufügen. In ZM melden.
    │   │   │         Modul: at_invoice_type = 'ig_lieferung'
    │   │   │
    │   │   └── NEIN → Normaler Inlandssteuersatz gilt (B2C-ig.-Lieferung
    │   │               kann unter OSS — One-Stop-Shop — fallen).
    │   │
    │   └── NEIN (außerhalb der EU) → Ausfuhrlieferung (§ 7). Nullsatz.
    │                                  Ausfuhrhinweis hinzufügen.
    │                                  Modul: at_invoice_type = 'export'
    │
    └── NEIN (Inlandsumsatz AT)
        │
        Kommt der Reverse-Charge-Mechanismus zur Anwendung (§ 19)?
        │
        ├── JA → Rechnung ohne USt ausstellen. RC-Hinweis hinzufügen.
        │         Modul: at_invoice_type = 'reverse_charge'
        │
        └── NEIN → Steuerpflichtiger Umsatz.
                   20 % / 13 % / 10 % je nach Leistungsart anwenden.
                   Modul: at_invoice_type = 'standard'
                            (oder 'kleinbetragsrechnung' bei ≤ EUR 400)
```

### Entscheidungsbaum 2: Ist die UVA monatlich oder quartalsweise einzureichen?

```
Betrug die gesamte Umsatzsteuerschuld im VORANGEGANGENEN Kalenderjahr
≤ EUR 7.500?
│
├── JA
│   │
│   Wurde eine Dauerfristverlängerung gewährt?
│   │
│   ├── JA → Quartals-UVA mit verlängerter Frist
│   │         Modul: at.uva.wizard.period_type = 'quarterly'
│   │
│   └── NEIN → Es kann die quartalsweise Einreichung beantragt werden.
│               Standard bleibt monatlich, bis das Finanzamt zustimmt.
│
└── NEIN → Monatliche UVA verpflichtend.
            Modul: at.uva.wizard.period_type = 'monthly'
            Frist: 15. des Monats M+2
            (oder M+3 mit Dauerfristverlängerung)
```

### Entscheidungsbaum 3: Ist eine ZM-Einreichung erforderlich?

```
Hat das Unternehmen Lieferungen/Leistungen an
umsatzsteuerregistrierte Unternehmen in anderen EU-Mitgliedstaaten erbracht?
│
├── NEIN  → Keine ZM erforderlich
│
└── JA
    │
    Handelt es sich um Waren- oder Dienstleistungsumsätze?
    │
    ├── WAREN → ZM erforderlich. Art = 'L' (Lieferung)
    │
    └── DIENSTLEISTUNGEN → Unterliegt die Dienstleistung der allgemeinen
                           B2B-Leistungsort-Regel?
                           │
                           ├── JA → ZM erforderlich. Art = 'D' (Dienstleistung)
                           │
                           └── NEIN → Keine ZM für diese Dienstleistung erforderlich
                                       (z. B. Leistungen im Zusammenhang mit
                                       unbeweglichem Vermögen im Staat des Empfängers)

    Handelt es sich um ein Dreiecksgeschäft?
    → Falls JA: ZM erforderlich. Art = 'D3'
```

---

## Glossar österreichischer Steuerbegriffe

| Deutschsprachiger Begriff | Englische Entsprechung | Beschreibung |
|---|---|---|
| **Abgabenbehörde** | Tax authority | Oberbegriff für eine steuererhebende Behörde (Finanzamt, Zollamt usw.) |
| **Aufbewahrungspflicht** | Retention obligation | Gesetzliche Pflicht zur Aufbewahrung von Unterlagen für 7 Jahre (BAO § 132) |
| **Ausfuhrlieferung** | Export supply | Steuerfreie Lieferung von Gegenständen in Drittländer außerhalb der EU (UStG § 7) |
| **Außenprüfung** | External audit | Steuerliche Außenprüfung durch das Finanzamt beim Steuerpflichtigen |
| **BAO** | Federal Fiscal Code | *Bundesabgabenordnung* — österreichisches Abgabenverfahrensrecht |
| **Bemessungsgrundlage** | Taxable base / Tax base | Der Nettobetrag, auf dessen Basis die Umsatzsteuer berechnet wird |
| **Betriebsprüfung** | Business audit | Synonym für Außenprüfung im unternehmerischen Kontext |
| **Bilanz** | Balance sheet | Jährliche Aufstellung von Vermögen, Verbindlichkeiten und Eigenkapital (UGB § 224) |
| **Dauerfristverlängerung** | Permanent filing extension | Behördliche Bewilligung, die die UVA-Frist um einen Monat verschiebt |
| **Dreiecksgeschäft** | Triangular transaction | Innergemeinschaftlicher Dreiecksvorgang mit vereinfachter Umsatzsteuerbehandlung |
| **DVR** | Data processing register | *Datenverarbeitungsregister* — historisches Datenschutzregister |
| **EAR** | Cash-basis accounting | *Einnahmen-Ausgaben-Rechnung* — vereinfachte Buchführung für Kleinunternehmen |
| **EKR** | Austrian chart of accounts | *Einheitskontenrahmen 2010* — standardisierte Kontonummernstruktur |
| **EStG** | Income Tax Act | *Einkommensteuergesetz 1988* |
| **FinanzOnline** | Tax e-filing portal | Österreichische BMF-Onlineplattform für die elektronische Einreichung von Steuererklärungen |
| **Firmenbuch** | Commercial register | Österreichisches Unternehmensregister, geführt von den Gerichten |
| **Firmenbuchgericht** | Commercial court | Für den Firmenbucheintrag eines Unternehmens zuständiges Gericht |
| **Firmenbuchnummer (FN)** | Commercial register number | Eindeutiger Identifikator im Firmenbuch (z. B. `FN 123456 f`) |
| **Finanzamt** | Tax office | Lokale Dienststelle der österreichischen Finanzbehörde |
| **GoB** | Principles of proper bookkeeping | *Grundsätze ordnungsmäßiger Buchführung* |
| **GuV** | Profit and loss account | *Gewinn- und Verlustrechnung* |
| **Innenumsatz** | Internal supply | Leistung zwischen Betriebsstätten desselben Unternehmens — nicht umsatzsteuerbar |
| **Jahresabschluss** | Annual financial statements | Bilanz + GuV + Anhang (+ Lagebericht bei großen Unternehmen) |
| **Kennzahl (KZ)** | Box number / Code | Nummeriertes Feld auf dem UVA/U30-Formular, das eine bestimmte Umsatzsteuerkategorie bezeichnet |
| **Kleinbetragsrechnung** | Simplified invoice | Rechnung bis EUR 400 mit vereinfachten Inhaltsanforderungen (UStG § 11 Abs. 6) |
| **Kleinunternehmer** | Small business / micro-enterprise | Unternehmen mit einem Jahresumsatz unter EUR 35.000, befreit von der Umsatzsteuerpflicht |
| **KStG** | Corporate Income Tax Act | *Körperschaftsteuergesetz 1988* |
| **Leistungszeitraum** | Service period | Der Zeitraum, in dem eine Dienstleistung erbracht oder Waren geliefert wurden |
| **MIAS** | VAT Information Exchange System | Unionsweites System zur Verifizierung von UID-Nummern über Mitgliedstaaten hinweg |
| **Normalsteuersatz** | Standard VAT rate | In Österreich 20 % (UStG § 10 Abs. 1) |
| **OSS** | One-Stop-Shop | EU-weit vereinfachtes USt-Verfahren für grenzüberschreitenden B2C-E-Commerce und digitale Dienstleistungen |
| **Rechnung** | Invoice | Dokument, mit dem Zahlung für eine Lieferung oder Leistung gefordert wird |
| **Reverse Charge** | Reverse charge / Steuerschuldwechsel | Übertragung der Umsatzsteuerschuld vom Lieferanten auf den Leistungsempfänger (UStG § 19) |
| **Rückstellung** | Provision | Verbindlichkeit mit ungewissem Fälligkeitszeitpunkt oder ungewisser Höhe, in der Bilanz ausgewiesen |
| **Skonto** | Cash discount | Ein prozentualer Nachlass, der bei frühzeitiger Zahlung gewährt wird |
| **Steuererklärung** | Tax return | Allgemeiner Begriff für eine periodische Steueranmeldung |
| **Steuernummer (StNr)** | Tax number | Österreichische innerstaatliche Steuerpflichtigennummer |
| **Steuerschuld** | Tax liability | Der geschuldete Steuerbetrag |
| **Steuerschuldwechsel** | Reverse charge (lit.) | Übertragung der Steuerschuld auf den Leistungsempfänger |
| **UGB** | Commercial Code | *Unternehmensgesetzbuch* — österreichisches Gesellschafts- und Unternehmensrecht |
| **UID-Nummer** | VAT identification number | *Umsatzsteuer-Identifikationsnummer* — EU-Umsatzsteuerregistrierungsnummer (AT-Format: ATU + 8 Stellen) |
| **UStG** | VAT Act | *Umsatzsteuergesetz 1994* |
| **UVA** | Advance VAT return | *Umsatzsteuervoranmeldung* — monatliche/quartalsweise Umsatzsteuervoranmeldung |
| **Überschuss** | VAT refund | Wenn die Vorsteuer die Umsatzsteuer übersteigt; vom Finanzamt erstattungsfähig |
| **Voranmeldungszeitraum** | Reporting period | Der von einer UVA erfasste Monat oder das erfasste Quartal |
| **Vorsteuer** | Input VAT | Auf Einkäufe bezahlte Umsatzsteuer, die von der Umsatzsteuerschuld abgezogen werden kann |
| **Vorsteuerabzug** | Input tax deduction | Das Recht, die Vorsteuer von der Umsatzsteuerschuld abzuziehen |
| **Zahllast** | VAT payable (net) | Umsatzsteuer minus Vorsteuer; der tatsächlich ans Finanzamt abzuführende Betrag |
| **ZM** | EC Sales List | *Zusammenfassende Meldung* — Meldung innergemeinschaftlicher Umsätze (UStG § 21 Abs. 3) |