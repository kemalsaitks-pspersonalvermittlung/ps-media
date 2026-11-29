# Fahrerjobs direkt – fahrerjobs-direkt.de

Fahrer-Portal von PS Personalvermittlung, gebaut als Webador-Bausteine nach demselben Muster wie `webador/`.
Für Bewerber kostenlos. Direktvermittlung, keine Zeitarbeit.

## Einrichtung in Webador (einmalig)

1. **Domain:** In Webador `fahrerjobs-direkt.de` als Domain der neuen Website auswählen.
2. **Kopfbereich:** Einstellungen → eigener Code → **Kopfbereich**. Den Inhalt von `00_KOPFBEREICH_LADER.html`
   einfügen. Das ist nur nötig, solange der Code dort fehlt oder ersetzt werden muss.
   Der Lader holt `00_KOPFBEREICH.html` automatisch aus GitHub (WhatsApp-Button, Favicon, Google-Daten).
3. **Seiten anlegen:** Für jede Zeile der Tabelle eine Seite anlegen, Seitenname und URL wie angegeben.
   Auf jede Seite **ein HTML-Element** ziehen und den **kompletten Inhalt** der Datei einfügen
   (Webador-eigene Kopf- und Fußzeile blendet der Baustein selbst aus).
4. **SEO:** In den Seiteneinstellungen Titel und Beschreibung aus der Tabelle eintragen
   (stehen auch als Kommentar oben in jeder Datei).
5. **Menü:** Alle Seiten dürfen im Webador-Menü fehlen – die Navigation ist im Baustein enthalten.
   Die Seite „Danke“ auf jeden Fall im Menü ausblenden.
6. **Test:** Eine Test-Bewerbung über `/bewerben` senden. Sie kommt mit dem Betreff
   „Neue Bewerbung (Fahrerjobs direkt): …“ an info@ps-personalvermittlung.de und wird vom stündlichen
   Kandidaten-Import erfasst (der Import sucht nach „Neue Bewerbung“).

| Datei | Seite / URL | Seitentitel (SEO) | Beschreibung (SEO) |
|---|---|---|---|
| 01_Start.html | Startseite `/` | Fahrerjobs direkt – LKW- und Busfahrer-Jobs in Deutschland, ohne Zeitarbeit | Festanstellung direkt beim Arbeitgeber: LKW-Fahrer CE, Busfahrer D und Zustellfahrer für Deutschland. Für Bewerber kostenlos. Bewerbung in 2 Minuten – auch auf Englisch, Polnisch, Rumänisch, Serbisch, Albanisch. |
| 02_Stellen.html | Stellen `/stellen` | Stellen für LKW-Fahrer CE, Busfahrer D und Zustellfahrer \| Fahrerjobs direkt | Aktuelle Fahrerstellen in Deutschland – Festanstellung direkt beim Arbeitgeber, keine Zeitarbeit. Für Bewerber kostenlos. Jetzt Profil anlegen. |
| 03_Bewerben.html | Bewerben `/bewerben` | Jetzt als Fahrer bewerben – kostenlos \| Fahrerjobs direkt | Bewerbung als LKW-Fahrer CE, Busfahrer D/DE oder Zustellfahrer für eine Festanstellung in Deutschland. Kostenlos, in 2 Minuten, mit oder ohne Lebenslauf. |
| 04_Arbeitgeber.html | Für Arbeitgeber `/arbeitgeber` | Fahrer finden ohne Zeitarbeit – Stellenanzeige ab 299 € \| Fahrerjobs direkt | Stellenanzeigen für LKW-Fahrer CE, Busfahrer D und Zustellfahrer – mehrsprachig, vorab gesichtet. Oder Direktvermittlung auf Erfolgsbasis. Keine Zeitarbeit. |
| 05_Ueber-uns.html | Über uns `/ueber-uns` | Über uns – ein Service von PS Personalvermittlung \| Fahrerjobs direkt | Fahrerjobs direkt ist das Fahrer-Portal von PS Personalvermittlung, Sulzfeld. Direktvermittlung in Festanstellung, keine Zeitarbeit, für Bewerber kostenlos. |
| 06_Kontakt.html | Kontakt `/kontakt` | Kontakt \| Fahrerjobs direkt | Kontakt zu Fahrerjobs direkt (PS Personalvermittlung, Sulzfeld): Telefon, WhatsApp, E-Mail. |
| 07_Impressum.html | Impressum `/impressum` | Impressum \| Fahrerjobs direkt | Impressum von fahrerjobs-direkt.de – ein Angebot von PS-Personalvermittlung, Inhaber Kemalj Sait, Sulzfeld. |
| 08_Datenschutz.html | Datenschutz `/datenschutz` | Datenschutzerklärung \| Fahrerjobs direkt | Datenschutzerklärung von fahrerjobs-direkt.de (PS-Personalvermittlung, Sulzfeld). |
| 09_Danke.html | Danke `/danke` (im Menü ausblenden) | Danke \| Fahrerjobs direkt | Danke für Ihre Nachricht an Fahrerjobs direkt. |

Die URLs müssen genau so heißen – Links, Formular-Weiterleitung (`/danke`) und Stellen-Buttons (`/bewerben?stelle=…`) verwenden diese Pfade.

## Sprachen

Start, Stellen, Bewerben und Danke sind auf Deutsch, Englisch, Polnisch, Rumänisch, Serbisch/Bosnisch und Albanisch
(Umschalter oben rechts; Auswahl wird im Browser gespeichert, `?lang=pl` erzwingt eine Sprache – nützlich für Werbelinks).
Arbeitgeber, Über uns, Kontakt, Impressum und Datenschutz sind deutsch. Texte: `src/i18n.py`.

## Stellen pflegen – `stellen.json`

Die Seite `/stellen` lädt `fahrerjobs/stellen.json` live aus GitHub (raw, Ersatz: jsDelivr). Änderung in GitHub = Änderung auf der Seite,
ohne Webador zu öffnen. Abgelaufene Stellen (`gueltig_bis` in der Vergangenheit) werden automatisch ausgeblendet; Premium-Stellen stehen oben.
Für jede Stelle wird automatisch ein Google-JobPosting erzeugt. **Nur echte, vom Arbeitgeber freigegebene Stellen eintragen.**

```json
[
  {
    "id": "FJ-2027-001",
    "titel": "LKW-Fahrer CE (m/w/d)",
    "bereich": "lkw",
    "region": "Raum Heilbronn (BW)",
    "ort": "Heilbronn",
    "plz": "74072",
    "bundesland": "BW",
    "art": "Nahverkehr · Vollzeit",
    "fuehrerschein": "CE, Code 95, Fahrerkarte",
    "deutsch": "A2",
    "punkte": ["Festanstellung", "Tagestouren, abends zu Hause"],
    "beschreibung": "Kurzer Text für Google (optional)",
    "veroeffentlicht": "2027-01-05",
    "gueltig_bis": "2027-02-04",
    "premium": false,
    "arbeitgeber": ""
  }
]
```

`bereich`: `lkw`, `bus` oder `zustell` (steuert Filter und Vorauswahl im Formular).
`arbeitgeber` leer lassen = anonym (Google sieht dann PS Personalvermittlung als Anbieter).

## Formulare

- Bewerbungen → FormSubmit → info@ps-personalvermittlung.de, Betreff „Neue Bewerbung (Fahrerjobs direkt): Name – Bereich (Land)“,
  Felder wie auf der PS-Seite (inkl. Staatsangehoerigkeit, Aufenthaltsstatus) plus Führerscheinklassen, Deutsch, Erfahrung, Verfügbarkeit,
  Quelle = fahrerjobs-direkt.de. Danach Weiterleitung auf `/danke`.
- Arbeitgeber-Anfragen → Betreff „Arbeitgeber-Anfrage (Fahrerjobs direkt): Firma – Interesse“, danach `/danke?ag=1`.
- FormSubmit ist für info@ps-personalvermittlung.de bereits aktiviert. Kommt von der neuen Domain trotzdem eine
  Aktivierungs-Mail, den Link darin einmal bestätigen.

## Ändern und neu bauen

Nicht die HTML-Dateien von Hand ändern, sondern `src/build.py` bzw. `src/i18n.py` und dann:

```
python3 fahrerjobs/src/build.py
```

Danach die geänderten Seiten-Bausteine in Webador neu einfügen (der Kopfbereich aktualisiert sich selbst).

## Vor dem Start mit Kemalj klären

- Preise auf `/arbeitgeber` (299 € / 499 € / ab 4.500 € netto, gültig ab 01.01.2027) sind öffentlich sichtbar – bitte freigeben.
- Premium-Leistung „Vorstellung in unseren Social-Media-Kanälen“ muss auch tatsächlich geliefert werden.
- Impressum nennt „Betrieb des Stellenportals“ – Gewerbe-Ummeldung erledigen; falls ab 2027 eine USt-IdNr. vorliegt, im Impressum ergänzen.
- Impressum und Datenschutz sind aus der PS-Seite übernommen und angepasst; rechtliche Prüfung empfohlen.
