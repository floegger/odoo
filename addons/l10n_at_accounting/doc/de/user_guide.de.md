# Benutzerhandbuch — Österreich Erweiterte Buchhaltung (l10n_at_accounting)

> **Für wen ist dieses Handbuch gedacht:** Buchhalter/innen, Bilanzbuchhalter/innen
> und Büroleiter/innen, die Odoo zur Verwaltung von Rechnungen, Zeiterfassung und
> Umsatzsteuer-Voranmeldungen für ein österreichisches Unternehmen nutzen.
> Programmierkenntnisse sind nicht erforderlich.

---

## Inhaltsverzeichnis

1. [Erste Schritte](#erste-schritte)
2. [Unternehmenseinrichtung](#unternehmenseinrichtung)
3. [Rechnungen erstellen und versenden](#rechnungen-erstellen-und-versenden)
4. [Rechnungsklassifizierungen verstehen](#rechnungsklassifizierungen-verstehen)
5. [Skonto — Skontoabzüge](#skonto--skontoabzüge)
6. [Zeiterfassung verrechnen](#zeiterfassung-verrechnen)
   - [Zeiterfassung zur Verrechnung vorbereiten](#zeiterfassung-zur-verrechnung-vorbereiten)
   - [Schnellrechnung aus der Zeiterfassungsliste](#schnellrechnung-aus-der-zeiterfassungsliste)
   - [Zeiterfassungs-Rechnungsassistent](#zeiterfassungs-rechnungsassistent)
7. [UVA — Umsatzsteuervoranmeldung](#uva--umsatzsteuervoranmeldung)
8. [ZM — Zusammenfassende Meldung](#zm--zusammenfassende-meldung)
9. [Rechnungs-PDF und Pflichtangaben](#rechnungs-pdf-und-pflichtangaben)
10. [Häufige Fehlermeldungen](#häufige-fehlermeldungen)
11. [Tipps und Best Practices](#tipps-und-best-practices)

---

## Erste Schritte

Nach der Installation des Moduls fallen Ihnen mehrere Ergänzungen in Odoo auf:

- Ein neuer Reiter **Österreich / AT** auf jedem Rechnungsformular
- Ein neuer Bereich **AT Reporting** im Menü der Buchhaltungsberichte
- Zusätzliche Spalten in der Zeiterfassungsliste (Verrechenbar, Stundensatz, Verrechnet)
- Ein neuer Menüeintrag: **Zeiterfassung verrechnen (AT)**

Alle österreichischen Funktionen werden automatisch aktiviert, sobald das
Steuerlandland Ihres Unternehmens auf **Österreich** gesetzt ist. Bei der
Verwaltung mehrerer Unternehmen erscheinen die Funktionen nur für österreichische
Unternehmen.

---

## Unternehmenseinrichtung

Bevor Sie Ihre erste Rechnung ausstellen, tragen Sie bitte die österreichischen
Unternehmensdaten ein. Dieser Schritt ist nur einmalig erforderlich.

### Schritt 1 — Unternehmenseinstellungen öffnen

Gehen Sie zu **Einstellungen → Unternehmen** und klicken Sie auf Ihren Unternehmensnamen.
Wechseln Sie zum Reiter **Österreich – Buchhaltung**.

### Schritt 2 — Firmenbuchdaten eingeben

Falls Ihr Unternehmen im österreichischen Firmenbuch eingetragen ist, geben Sie
Folgendes ein:

| Feld | Was einzutragen ist | Beispiel |
|---|---|---|
| **Firmenbuchnummer (FN)** | Ihre Registrierungsnummer genau so, wie sie im Firmenbuch aufscheint | `123456 f` |
| **Firmenbuchgericht** | Der Sitz des zuständigen Gerichts | `Wien` |
| **DVR-Nummer** | Ihre Datenverarbeitungsregisternummer (sofern vorhanden) | `0456789` |

Diese Angaben werden gemäß **UGB § 14** in der Fußzeile jeder ausgestellten
Rechnung gedruckt.

### Schritt 3 — UID-Nummer (Umsatzsteuer-Identifikationsnummer)

Ihre UID-Nummer wird im Reiter **Allgemeine Informationen** des Unternehmens
im Feld **UID** verwaltet. Das Format lautet `ATU12345678`
(die Buchstaben AT + U + 8 Ziffern). Sie wird gemäß **UStG § 11** auf allen
Rechnungen gedruckt.

### Schritt 4 — Kleinunternehmer (falls zutreffend)

Wenn Ihr jährlicher Nettoumsatz **EUR 35.000 oder weniger** beträgt und Sie die
umsatzsteuerliche Kleinunternehmerregelung in Anspruch nehmen, aktivieren Sie
das Kontrollkästchen **Kleinunternehmer**.

> ⚠️ **Wichtig:** Nach dem Aktivieren stellt Odoo keine Umsatzsteuer mehr auf
> Ihren ausgehenden Rechnungen aus und druckt automatisch den gesetzlich
> vorgeschriebenen Befreiungshinweis. Aktivieren Sie diese Option nur, wenn
> Ihre Steuerberatung die Berechtigung dazu bestätigt hat.

### Schritt 5 — Reverse-Charge-Konten

Wenn Sie Rechnungen von ausländischen Lieferanten erhalten, bei denen Sie die
Umsatzsteuer im Wege des Steuerschuldwechsels selbst abführen müssen,
fragen Sie Ihre Buchhaltung nach den korrekten Konten und tragen Sie diese
im Bereich **Reverse Charge Konten** ein.
Typische Werte im österreichischen Kontenrahmen sind:
- **Reverse Charge Payable Account:** `3510`
- **Reverse Charge Deductible Account:** `2500`

### Schritt 6 — UVA- und Skonto-Einstellungen

Lassen Sie sowohl **Buchungen nach UVA-Einreichung sperren** als auch
**Automatische Skonto-Steuerkorrektur** aktiviert. Diese Standardeinstellungen
gewährleisten die Konformität mit **BAO § 132** und **UStG § 16**, ohne
zusätzlichen Aufwand Ihrerseits.

---

## Rechnungen erstellen und versenden

### Eine Standardrechnung erstellen

1. Gehen Sie zu **Buchhaltung → Kunden → Rechnungen → Neu**.
2. Wählen Sie den **Kunden** aus. Odoo klassifiziert die Rechnung automatisch
   anhand des Lands und der UID-Nummer des Kunden.
3. Geben Sie das **Rechnungsdatum** ein.
4. Fügen Sie Rechnungszeilen hinzu. Jede Zeile muss eine **Beschreibung** enthalten —
   dies ist eine gesetzliche Anforderung gemäß **UStG § 11 Abs. 1 Z 6**.
5. Wechseln Sie zum Reiter **Österreich / AT**, um folgende Angaben zu
   prüfen oder anzupassen:
   - **Leistungszeitraum**, falls die Leistung in einem anderen Monat erbracht
     wurde als dem heutigen
   - Text des **Pflichthinweises** (automatisch befüllt; bei Bedarf bearbeitbar)
6. Klicken Sie auf **Bestätigen** (bzw. **Validieren**).

### Was beim Bestätigen passiert

Wenn Sie auf „Bestätigen" klicken, prüft Odoo Ihre Rechnung vor der Buchung
auf Konformität mit dem österreichischen Recht. Fehlt etwas, erhalten Sie eine
klare Fehlermeldung mit genauen Angaben, was zu ergänzen ist. Eine vollständige
Übersicht finden Sie unter [Häufige Fehlermeldungen](#häufige-fehlermeldungen).

### Leistungszeitraum — Abrechnungszeitraum

Wenn Sie Leistungen für einen bestimmten Zeitraum verrechnen (z. B. alle
Beratungsstunden im März), sollten Sie Folgendes angeben:

- **Leistungszeitraum von** — erster Tag des Zeitraums, z. B. 01.03.2024
- **Leistungszeitraum bis** — letzter Tag des Zeitraums, z. B. 31.03.2024

Diese Datumsangaben werden im Rechnungs-PDF unterhalb der Rechnungszeilen
gedruckt. Odoo setzt diese Angaben automatisch, wenn Sie den
[Zeiterfassungs-Rechnungsassistenten](#zeiterfassungs-rechnungsassistent) verwenden.

---

## Rechnungsklassifizierungen verstehen

Odoo klassifiziert jede Rechnung automatisch und zeigt ein farbiges Kennzeichen
neben dem Rechnungstyp an. Die Klassifizierung bestimmt, welcher Pflichthinweistext
gedruckt wird und wie die Rechnung in den Umsatzsteuerberichten verarbeitet wird.

| Farbe | Klassifizierung | Bedeutung |
|---|---|---|
| Blau | **Standard** | Normale österreichische Rechnung zum gültigen Umsatzsteuersatz |
| Grau | **Kleinbetragsrechnung** | Bruttobetrag ≤ EUR 400; vereinfachte Regelungen anwendbar |
| Orange | **Reverse Charge** | Die Steuerschuld geht auf den Leistungsempfänger über |
| Orange | **ig. Lieferung** | Steuerfreie Lieferung an einen umsatzsteuerlich registrierten EU-Kunden |
| Orange | **ig. Erwerb** | Sie kaufen von einem umsatzsteuerlich registrierten EU-Lieferanten |
| Grau | **Export** | Steuerfreie Lieferung an einen Kunden außerhalb der EU |
| Grün | **Kleinunternehmer** | Ihr Unternehmen ist befreit; keine Umsatzsteuer wird verrechnet |

### Hinweisbanner bei Reverse Charge

Wird eine Rechnung als Reverse Charge erkannt, erscheint oben im Rechnungsformular
ein gelber Warnhinweis:

> **Steuerschuldwechsel (Reverse Charge)** — Die Steuerschuld geht gem.
> § 19 Abs. 1 UStG auf den Leistungsempfänger über.

Dieser Hinweis dient Ihrer Information — er verhindert die Buchung nicht.
Der Hinweis wird auch im Rechnungs-PDF gedruckt.

### Wann wird die Klassifizierung festgelegt?

Die Klassifizierung wird automatisch berechnet, sobald Sie einen Kunden auswählen.
Sie können sie im Reiter **Österreich / AT** manuell überschreiben, falls die
automatische Erkennung für Ihre konkrete Situation nicht zutrifft.

---

## Skonto — Skontoabzüge

**Skonto** ist ein prozentueller Nachlass, den Sie einem Kunden bei frühzeitiger
Zahlung gewähren (z. B. 2 % Nachlass bei Zahlung innerhalb von 14 Tagen).

Nach **österreichischem Steuerrecht (UStG § 16)** muss bei Inanspruchnahme des
Skontos auch der Umsatzsteuerbetrag anteilig berichtigt werden. Odoo erledigt
dies automatisch.

### Skonto auf einer Rechnung einrichten

1. Öffnen Sie eine Rechnung und wechseln Sie zum Reiter **Österreich / AT**.
2. Geben Sie den **Skonto (%)** ein — z. B. `2.00` für 2 % Nachlass.
3. Geben Sie die **Skonto Tage** ein — z. B. `14` für 14 Tage.

Odoo wird sofort:
- Den Skonto-Hinweistext in das Feld **Pflichthinweis** eintragen.
- Folgenden Hinweis im Rechnungs-PDF drucken:

  > *Bei Zahlung innerhalb von 14 Tagen gewähren wir 2,00% Skonto.
  > Im Falle der Inanspruchnahme des Skontos wird die Umsatzsteuer
  > gem. § 16 Abs. 1 UStG berichtigt.*

### Was passiert, wenn der Kunde Skonto in Anspruch nimmt

Wenn eine Zahlung erfasst wird und der Rabatt abgezogen wurde, wird automatisch
eine Korrekturbuchung erstellt. Diese Buchung reduziert sowohl den Erlös als auch
die geschuldete Umsatzsteuer um die korrekte anteilige Summe. Sie finden sie im
Journal mit der Bezeichnung `Skonto tax correction for INV/... (UStG § 16)`.

> 💡 Sie müssen nichts manuell erledigen — das wird automatisch für Sie durchgeführt.

---

## Zeiterfassung verrechnen

In diesem Abschnitt wird erklärt, wie Sie Zeiterfassungseinträge in Rechnungen
umwandeln, die den österreichischen Rechnungslegungsvorschriften entsprechen.

### Zeiterfassung zur Verrechnung vorbereiten

Prüfen Sie vor der Rechnungserstellung Folgendes für jeden Zeiterfassungseintrag:

1. Gehen Sie zu **Zeiterfassung → Alle Zeiterfassungen** (oder öffnen Sie die
   Zeiterfassung eines Projekts).
2. Stellen Sie sicher, dass die Spalte **Verrechenbar (AT)** für die zu
   verrechnenden Einträge angehakt ist. Nicht angehakte Einträge werden bei
   der Abrechnung ausgeschlossen.
3. Prüfen Sie die Spalte **Stundensatz (€/h)**. Dieser wird aus den
   Mitarbeiterkosten vorausgefüllt und kann bei Bedarf je Eintrag überschrieben werden.
4. Die Spalte **Verrechnet** zeigt einen Haken, sobald ein Eintrag abgerechnet wurde.

> 💡 **Tipp:** Tragen Sie den Stundensatz einmalig für jeden Mitarbeiter unter
> **Mitarbeiter → [Name] → Personaleinstellungen → Stundensatz** ein. Odoo
> verwendet diesen Wert als Standard-Verrechnungssatz für alle Zeiterfassungseinträge
> des Mitarbeiters.

### Schnellrechnung aus der Zeiterfassungsliste

Für eine schnelle Einzelrechnung aus bestimmten Zeiterfassungseinträgen:

1. Gehen Sie zu **Zeiterfassung → Alle Zeiterfassungen**.
2. Haken Sie die gewünschten Einträge an.
3. Klicken Sie auf **Aktion → Ausgewählte Zeiterfassungen verrechnen (AT)**.

Odoo wird:
- Die ausgewählten Einträge nach Kunden (aus dem Kundensfeld des Projekts) gruppieren.
- Eine Rechnung pro Kunde erstellen.
- Den Leistungszeitraum auf das früheste und späteste Datum der ausgewählten
  Einträge setzen.
- Die erstellten Rechnungen zur Prüfung öffnen.

> ⚠️ **Hinweis:** Jedem Projekt muss ein Kunde zugeordnet sein. Gehen Sie zu
> **Projekt → [Projektname] → Bearbeiten** und legen Sie das Feld **Kunde** fest.
> Einträge ohne kundenbezogenes Projekt werden übersprungen.

### Zeiterfassungs-Rechnungsassistent

Für mehr Kontrolle — Filterung nach Zeitraum, Skonto-Einstellung und Vorschau
vor der Erstellung — verwenden Sie den vollständigen Assistenten.

#### Assistenten öffnen

Der Assistent ist an zwei Stellen aufrufbar:
- **Buchhaltung → Zeiterfassung verrechnen (AT)**
- **Zeiterfassung → Zeiterfassung verrechnen (AT)**

#### Schritt-für-Schritt-Anleitung

**Schritt 1 — Zeitraum festlegen**

| Feld | Was einzutragen ist |
|---|---|
| **Leistungszeitraum von** | Erster Tag des zu verrechnenden Zeitraums, z. B. `01.03.2024` |
| **Leistungszeitraum bis** | Letzter Tag des Zeitraums, z. B. `31.03.2024` |
| **Rechnungsdatum** | Das Rechnungsdatum (standardmäßig das heutige Datum) |
| **Sales Journal** | Ihr Ausgangsrechnungsjournal (in der Regel bereits korrekt vorausgewählt) |

**Schritt 2 — Filtern (optional)**

- **Kunden** — leer lassen, um alle Kunden mit nicht verrechneten Stunden
  abzurechnen. Oder bestimmte Kunden auswählen, um nur diese zu verrechnen.
- **Nur noch nicht verrechnete Einträge** — aktiviert lassen (Standard), um
  ein versehentliches doppeltes Verrechnen derselben Stunden zu vermeiden.

**Schritt 3 — Optionen**

- **Detaillierte Zeiterfassungsbeschreibung einbeziehen** — wenn aktiviert, zeigt
  jede Rechnungszeile `Projekt – Aufgabe – TT.MM.JJJJ – Mitarbeitername – Notiz`.
  Wenn deaktiviert, wird nur der Aufgaben- oder Projektname angezeigt. Die
  aktivierte Option wird für eine transparente Darstellung gegenüber Ihren Kunden
  empfohlen.

**Schritt 4 — Skonto (optional)**

Wenn Sie einen Skontoabzug anbieten möchten, geben Sie den Prozentsatz und die
Anzahl der Tage ein. Dies wird auf alle in diesem Durchlauf erstellten Rechnungen
angewendet.

**Schritt 5 — Vorschautabelle prüfen**

Der untere Teil des Assistenten zeigt jeden Zeiterfassungseintrag, der verrechnet
wird, mit folgenden Angaben:
- Kundenname
- Projekt und Aufgabe
- Mitarbeiter
- Datum
- Stunden
- Verrechnungssatz (€/h)
- Zeilenbetrag (Stunden × Satz)

Am unteren Ende der Tabelle sehen Sie:
- **Stunden gesamt** — Summe aller zu verrechnenden Stunden
- **Betrag gesamt** — Gesamtbetrag vor Umsatzsteuer

Prüfen Sie diese Angaben sorgfältig, bevor Sie fortfahren.

**Schritt 6 — Rechnungen erstellen**

Klicken Sie auf **Rechnungen erstellen**. Odoo wird:
1. Eine Rechnung pro Kunde erstellen.
2. Den Leistungszeitraum auf jeder Rechnung eintragen.
3. Jeden Zeiterfassungseintrag als verrechnet markieren.
4. Die erstellten Rechnungen öffnen.

Jede Rechnung enthält im Reiter **Österreich / AT** den vorausgefüllten
Leistungszeitraum und die Skonto-Einstellungen. Prüfen Sie die Angaben und
bestätigen Sie jede Rechnung, um sie zu buchen.

---

## UVA — Umsatzsteuervoranmeldung

Die **Umsatzsteuervoranmeldung (UVA)** ist die monatliche oder vierteljährliche
Umsatzsteuererklärung, die Sie beim österreichischen Finanzamt einreichen.

### Wann ist dies anzuwenden

Am Ende jedes Meldezeitraums (standardmäßig monatlich, oder vierteljährlich,
wenn das Finanzamt die Quartalsveranlagung genehmigt hat) reichen Sie eine UVA
über **FinanzOnline** ein. Verwenden Sie den UVA-Assistenten in Odoo zur
Berechnung der Beträge und zur Sperrung des Zeitraums.

### UVA-Assistenten öffnen

Gehen Sie zu **Buchhaltung → AT Reporting → UVA (Umsatzsteuervoranmeldung)**.

### Assistenten ausfüllen

| Feld | Was einzutragen ist |
|---|---|
| **Unternehmen** | Wird mit Ihrem Unternehmen vorausgefüllt |
| **Steuerjournal** | Wählen Sie Ihr Hauptausgangsrechnungsjournal |
| **Zeitraumtyp** | Monatlich (Standard) oder Vierteljährlich |
| **Zeitraum von** | Erster Tag des Zeitraums, z. B. `01.01.2024` |
| **Zeitraum bis** | Letzter Tag des Zeitraums, z. B. `31.01.2024` |

Sobald Sie die Daten eingegeben haben, berechnet Odoo automatisch:

| Betrag | Was er darstellt |
|---|---|
| **Bemessungsgrundlage gesamt** | Gesamter nettosteuerpflichtiger Umsatz |
| **Umsatzsteuer gesamt** | Gesamte verrechnete Ausgangssteuer (von Kunden eingehobene USt) |
| **Vorsteuer gesamt** | Gesamte bezahlte Vorsteuer (an Lieferanten entrichtete USt) |
| **Zahllast / Überschuss** | Netto-USt-Schuld (positiv) oder Guthaben (negativ) |

### Einreichen

1. Prüfen Sie die berechneten Beträge. Verwenden Sie diese Zahlen zum Ausfüllen
   Ihrer UVA-Erklärung in **FinanzOnline**.
2. Fügen Sie im Feld **Notizen** allfällige Anmerkungen hinzu
   (z. B. die FinanzOnline-Referenznummer).
3. Klicken Sie auf **UVA einreichen und Periode sperren**.

Odoo wird:
- Den Zeitraum als eingereicht erfassen.
- **Alle gebuchten Journaleinträge** in diesem Zeitraum sperren, sodass sie
  nicht mehr verändert werden können (gemäß **BAO § 132**).

> ⚠️ **Wichtig:** Nach dem Klicken auf „Einreichen" werden die Einträge gesperrt.
> Falls Sie im Nachhinein einen Fehler entdecken, lesen Sie bitte den Abschnitt
> [Was tun, wenn ich nach der Einreichung einen Fehler finde?](#was-tun-wenn-ich-nach-der-einreichung-einen-fehler-finde)

### Vergangene UVA-Zeiträume anzeigen

Gehen Sie zu **Buchhaltung → AT Reporting → UVA-Zeiträume**, um eine Liste aller
eingereichten Zeiträume mit Status, Beträgen und Einreichungsdaten einzusehen.

### Was tun, wenn ich nach der Einreichung einen Fehler finde?

1. Öffnen Sie **Buchhaltung → AT Reporting → UVA-Zeiträume**.
2. Suchen Sie den betroffenen Zeitraum und klicken Sie auf **Als berichtigt markieren**.
3. Korrigieren Sie die zugrunde liegenden Buchungen (da die ursprünglichen Einträge
   gesperrt sind, müssen Korrekturbuchungen gebucht werden).
4. Öffnen Sie den UVA-Assistenten erneut für denselben Zeitraum und reichen Sie
   eine berichtigte Erklärung über FinanzOnline ein.
5. Der Assistent erlaubt eine neue Einreichung, da der vorherige Eintrag den
   Status „Berichtigt" hat.

---

## ZM — Zusammenfassende Meldung

Die **Zusammenfassende Meldung (ZM)** ist eine Aufstellung aller Lieferungen und
sonstigen Leistungen, die Sie an umsatzsteuerlich registrierte Unternehmen in
anderen EU-Mitgliedstaaten erbracht haben. Sie ist monatlich oder vierteljährlich
über FinanzOnline einzureichen.

### Wann ist eine ZM erforderlich?

Eine ZM ist einzureichen, wenn Sie im Meldezeitraum:
- Waren an umsatzsteuerlich registrierte Kunden in anderen EU-Mitgliedstaaten
  geliefert haben (innergemeinschaftliche Lieferungen)
- Grenzüberschreitende Dienstleistungen an umsatzsteuerlich registrierte Kunden
  in anderen EU-Mitgliedstaaten erbracht haben, bei denen der Leistungsempfänger
  die Steuer schuldet (Reverse Charge bei Dienstleistungen)

### ZM-Assistenten öffnen

Gehen Sie zu **Buchhaltung → AT Reporting → ZM (Zusammenfassende Meldung)**.

### Assistenten verwenden

1. Wählen Sie das **Unternehmen** aus und geben Sie **Zeitraum von** und
   **Zeitraum bis** ein.
2. Odoo findet automatisch alle relevanten Rechnungen und gruppiert sie nach
   der UID-Nummer des Kunden.
3. Prüfen Sie die Tabelle **ZM-Zeilen** — jede Zeile entspricht einem Kunden
   mit dem Gesamtnettobetrag der an ihn erbrachten Leistungen im Zeitraum.

### Warnhinweise — Fehlende UID-Nummern

Wenn Rechnungen nicht berücksichtigt werden können, weil für den Kunden keine
UID-Nummer hinterlegt ist, erscheint oben im Assistenten ein Warnhinweis.

**So beheben Sie das Problem:**
1. Notieren Sie den Kundennamen aus der Warnung.
2. Gehen Sie zu **Buchhaltung → Kunden** und suchen Sie den Kunden.
3. Geben Sie die EU-UID-Nummer des Kunden im Feld **UID** ein
   (z. B. `DE123456789` für einen deutschen Kunden).
4. Schließen Sie den ZM-Assistenten und öffnen Sie ihn erneut — der
   Warnhinweis sollte verschwunden sein.

> ⚠️ **ZM-Einträge ohne UID sind rechtlich ungültig.** Sie müssen für jeden
> EU-Kunden eine gültige UID hinterlegt haben, bevor Sie seine Rechnungen in
> eine ZM aufnehmen können. Überprüfen Sie UIDs im **MIAS**-System (verfügbar
> unter https://ec.europa.eu/taxation_customs/vies/), bevor Sie die Rechnung
> ausstellen.

### Exportieren

Klicken Sie auf **ZM exportieren (FinanzOnline)**, um mit dem Export
fortzufahren. Tragen Sie die Werte anschließend in FinanzOnline ein oder
verwenden Sie die generierten Daten als Grundlage für Ihre Meldung.

---

## Rechnungs-PDF und Pflichtangaben

### Was auf österreichischen Rechnungen gedruckt wird

Beim Drucken oder Versenden einer Rechnung als PDF fügt das Modul automatisch
einen österreichischen Pflichtangabenblock am Ende der Rechnung hinzu. Dieser
Block erscheint ausschließlich bei österreichischen Unternehmen und enthält:

| Abschnitt | Wann angezeigt | Inhalt |
|---|---|---|
| **Leistungszeitraum** | Wenn Leistungszeitraumdaten gesetzt sind | `Leistungszeitraum: 01.03.2024 – 31.03.2024` |
| **Skonto-Hinweis** | Wenn Skonto % größer als 0 ist | Rabattprozentsatz, Tage und § 16-Verweis |
| **Pflichthinweis** | Wenn das Notizfeld nicht leer ist | Der Text aus dem Pflichthinweisfeld der Rechnung |
| **Firmenbuchnummer** | Wenn FN in den Unternehmenseinstellungen gesetzt ist | `FN 123456 f Wien` |
| **DVR-Nummer** | Wenn DVR in den Unternehmenseinstellungen gesetzt ist | `DVR: 0456789` |
| **UID des Ausstellers** | Für Nicht-Kleinunternehmer | `UID: ATU12345678` |
| **Zeiterfassungsübersicht** | Wenn Zeiterfassungen verknüpft sind | `Verrechnete Leistungen: 24,50 Stunden (Zeiterfassung)` |

### Pflichthinweis bearbeiten

Das Feld **Pflichthinweis** im Reiter **Österreich / AT** wird von Odoo
automatisch anhand der Rechnungsklassifizierung befüllt. Sie können diesen
Text manuell anpassen, wenn Ihre Situation einen individuellen Hinweis
erfordert. Der geänderte Text wird mit der Rechnung gespeichert.

### Beispiel eines vollständigen Pflichtangabenblocks auf einer Standard-Beratungsrechnung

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

## Häufige Fehlermeldungen

Wenn Sie auf einer Rechnung auf **Bestätigen** klicken, prüft Odoo diese auf
Konformität mit dem österreichischen Recht. Nachfolgend finden Sie die häufigsten
Fehlermeldungen und deren Behebung.

---

### „Company UID-Nummer (VAT) is required on invoices (UStG § 11 Abs. 1 Z 3)"

**Ursache:** Für Ihr Unternehmen ist keine UID-Nummer eingetragen.

**Behebung:** Gehen Sie zu **Einstellungen → Unternehmen → [Ihr Unternehmen] →
Allgemeine Informationen** und tragen Sie Ihre UID im Feld **UID** ein
(Format: `ATU12345678`).

---

### „Customer/Vendor is required for invoices > EUR 400 (UStG § 11 Abs. 1 Z 2)"

**Ursache:** Der Rechnungsbetrag übersteigt EUR 400, jedoch ist kein Kunde ausgewählt.

**Behebung:** Wählen Sie im Feld **Kunde** oben in der Rechnung einen Kunden aus.

---

### „Customer/Vendor address is required for invoices > EUR 400 (UStG § 11 Abs. 1 Z 2)"

**Ursache:** Ein Kunde ist ausgewählt, aber in seinem Kontaktdatensatz fehlen
die Adressangaben (Straße und/oder Ort).

**Behebung:** Gehen Sie zu **Buchhaltung → Kunden**, suchen Sie den Kunden
und tragen Sie die vollständige Adresse ein (Straße, Postleitzahl, Ort, Land).

---

### „Customer UID-Nummer is required for invoices > EUR 10,000 (UStG § 11 Abs. 1 Z 3a)"

**Ursache:** Der Rechnungsbetrag übersteigt EUR 10.000, aber für den Kunden
ist keine UID-Nummer hinterlegt.

**Behebung:** Gehen Sie zu **Buchhaltung → Kunden**, suchen Sie den Kunden
und tragen Sie seine UID im Feld **UID** ein. Für österreichische Kunden lautet
das Format `ATU12345678`; für EU-Kunden gilt das jeweilige Länderpräfix
gefolgt von der lokalen Nummer (z. B. `DE123456789`).

---

### „Invoice date is required (UStG § 11 Abs. 1 Z 4)"

**Ursache:** Das Feld **Rechnungsdatum** ist leer.

**Behebung:** Tragen Sie ein Datum im Feld **Rechnungsdatum** oben in der
Rechnung ein.

---

### „Each invoice line must have a description (UStG § 11 Abs. 1 Z 6). Line X is missing one."

**Ursache:** Eine oder mehrere Rechnungszeilen haben keinen Text in der
Spalte **Beschreibung**.

**Behebung:** Klicken Sie auf die Rechnungszeile und geben Sie eine klare
Beschreibung der Ware oder Leistung ein. Zum Beispiel:
`Beratungsleistungen – März 2024` oder
`Softwareentwicklung – Implementierung Benutzerauthentifizierung`.

---

### „At least one invoice line with a price is required (UStG § 11 Abs. 1 Z 7)"

**Ursache:** Die Rechnung enthält keine Zeilen mit einem Preis ungleich null,
oder alle Zeilen sind Überschriften bzw. Hinweiszeilen.

**Behebung:** Fügen Sie mindestens eine Produkt- oder Leistungszeile mit
Menge und Einzelpreis hinzu.

---

### „No billable, uninvoiced timesheet entries selected"

**Ursache:** Sie haben die Schnellabrechnungsfunktion für Zeiterfassungseinträge
verwendet, aber die ausgewählten Einträge sind entweder bereits verrechnet,
als nicht verrechenbar markiert oder keinem Projekt zugeordnet.

**Behebung:**
- Prüfen Sie, ob die Spalte **Verrechenbar (AT)** für die ausgewählten
  Einträge angehakt ist.
- Prüfen Sie, ob in der Spalte **Verrechnet** nicht bereits ein Haken gesetzt ist.
- Stellen Sie sicher, dass jeder Zeiterfassungseintrag einem Projekt zugeordnet ist.

---

### „No timesheet projects have a customer assigned"

**Ursache:** Sie haben den Zeiterfassungs-Rechnungsassistenten gestartet, aber
keinem der betroffenen Projekte ist ein Kunde zugeordnet.

**Behebung:** Gehen Sie zu jedem Projekt (**Projekt → Projekte →
[Projektname] → Bearbeiten**) und legen Sie das Feld **Kunde** fest.

---

### „A UVA period for [dates] already exists (state: submitted)"

**Ursache:** Sie versuchen, eine UVA für einen Zeitraum einzureichen, der
bereits eingereicht wurde.

**Behebung:** Wenn die bestehende Einreichung korrekt ist, ist keine weitere
Maßnahme erforderlich. Falls eine Korrektur nötig ist, öffnen Sie
**Buchhaltung → AT Reporting → UVA-Zeiträume**, suchen Sie den Zeitraum
und klicken Sie auf **Als berichtigt markieren**. Führen Sie dann den
Assistenten erneut aus.

---

### „Cannot modify timesheet entry dated [date]: the UVA period [dates] has already been submitted"

**Ursache:** Sie versuchen, einen Zeiterfassungseintrag zu bearbeiten, der
in einen bereits eingereichten UVA-Zeitraum fällt.

**Behebung:** Nach der Einreichung einer UVA-Periode sind die Zeiterfassungseinträge
in diesem Zeitraum gesperrt, um die Prüfungssicherheit zu gewährleisten. Falls
eine Korrektur tatsächlich erforderlich ist, wenden Sie sich an Ihre Buchhaltung,
um den UVA-Zeitraum zuerst als berichtigt zu markieren.

---

## Tipps und Best Practices

### ✅ Diese Schritte am Beginn jedes Monats durchführen

1. **Zeiterfassungen prüfen:** Stellen Sie sicher, dass alle verrechenbaren
   Stunden des Vormonats den korrekten Satz haben und als verrechenbar
   markiert sind.
2. **Den Zeiterfassungs-Rechnungsassistenten** für die Stunden des Vormonats
   ausführen.
3. **Rechnungen bestätigen und an Kunden versenden.**
4. **Am Monatsende:** Den UVA-Assistenten für den abgeschlossenen Monat
   ausführen, über FinanzOnline einreichen und den Zeitraum sperren.

---

### ✅ Kunden vor der Rechnungsstellung vollständig anlegen

Ein vollständiger Kundendatensatz verhindert die meisten Rechnungsvalidierungsfehler:

- **Vollständiger Name** (rechtlicher Firmenname bei Unternehmen)
- **Vollständige Adresse** (Straße, Postleitzahl, Ort, Land)
- **UID-Nummer** — insbesondere für EU-Kunden und bei Rechnungen mit hohem Betrag
- **Kunde im Projekt hinterlegt** — erforderlich für die Zeiterfassungsabrechnung

---

### ✅ Aussagekräftige Zeiterfassungsnotizen verwenden

Das Notizfeld der Zeiterfassung wird zur Rechnungszeilenbeschreibung. Gute
Notizen sparen Zeit und wirken auf Rechnungen professioneller:

| Statt... | Besser schreiben... |
|---|---|
| `Meeting` | `Kick-off-Meeting – Projektplanung und Anforderungserhebung` |
| `Arbeit` | `Backend-API-Entwicklung – Modul Benutzerauthentifizierung` |
| `Anruf` | `Technisches Support-Gespräch – Unterstützung bei der Datenbankmigration` |

---

### ✅ UIDs von EU-Kunden vor der Rechnungsstellung prüfen

Bevor Sie eine steuerbefreite Rechnung an einen EU-Kunden ausstellen, überprüfen
Sie deren UID stets im **MIAS**-System:
👉 https://ec.europa.eu/taxation_customs/vies/

Wenn die UID ungültig ist und die Leistung bereits erbracht wurde, können Sie
für den vollen österreichischen Umsatzsteuersatz haftbar gemacht werden.

---

### ✅ Die ZM vor der UVA-Frist einreichen

Die ZM und die UVA haben dieselbe Einreichungsfrist (15. des zweitfolgenden
Monats). Empfohlen wird folgende Vorgehensweise:

1. Zuerst die ZM vorbereiten (dauert wenige Minuten).
2. Danach die UVA vorbereiten und einreichen.
3. Beide Meldungen in derselben FinanzOnline-Sitzung einreichen.

---

### ✅ Die UVA-Zeitraumsperre aktiviert lassen

Die Einstellung **Buchungen nach UVA-Einreichung sperren** ist standardmäßig
aktiviert und sollte aktiviert bleiben. Sie schützt vor versehentlichen
Änderungen an gebuchten Einträgen in abgeschlossenen Perioden und zeigt
Prüfern, dass die Aufzeichnungen nach Einreichung der UVA nicht verändert
wurden.

---

### ⛔ Diese häufigen Fehler vermeiden

| Fehler | Folge | Wie vermeiden |
|---|---|---|
| Rechnung ohne UID an ausländischen EU-Kunden ausstellen | Rechnung ist für den Vorsteuerabzug des Kunden ungültig; mögliche Streitigkeiten | UID des Kunden immer vor der Rechnungserstellung eintragen |
| Leistungszeitraum auf Leistungsrechnungen nicht angeben | Rechnung erfüllt möglicherweise nicht die Anforderungen des § 11; Unklarheiten für den Kunden | Beide Leistungszeitraumdaten im AT-Reiter ausfüllen, wenn Leistungen einen Zeitraum umfassen |
| ZM nicht einreichen | Verspätungszuschlag durch das Finanzamt | Kalenderhinweis für den 10. jedes Monats einrichten |
| Gebuchte Einträge nach UVA-Einreichung bearbeiten | Löst einen Integritätsfehler aus und kann den Datensatz bei einer Prüfung auffällig machen | Immer Korrekturbuchungen (Stornobuchungen) verwenden, anstatt Einträge zu bearbeiten |
| Zeiterfassungen nicht als nicht-verrechenbar markieren | Versehentliche Verrechnung interner oder allgemeiner Zeiten an Kunden | Verrechenbar-Kennzeichen aller Zeiterfassungseinträge vor dem Ausführen des Rechnungsassistenten prüfen |
| Dieselbe Rechnungsnummer zweimal verwenden | Verstößt gegen § 11 — Rechnungsnummern müssen fortlaufend und eindeutig sein | Nummern automatisch von Odoo vergeben lassen; die Nummernserie niemals manuell überschreiben |