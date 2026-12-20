# Änderungen

Neueste zuerst, je Version ein Abschnitt (Regeln: `AGENTS.md` → „Versionierung“). Technische Details
stehen in `AGENTS.md` und `docs/entwicklung/`, die Bedienung in `README.md`.

## 0.88.4 – 20.12.2026

### Neu
- **Neues Logo:** eine detaillierte Spiralgalaxie statt der bisherigen Ellipse – in der Oberfläche, im Infobereich, auf Teilen-Karten und als Programmsymbol; für kleine Größen (Favicon, Infobereich) eine vereinfachte, gut erkennbare Fassung.

## 0.88.3 – 25.11.2026

### Neu
- **„Jetzt aktualisieren“:** Ist eine neue Version verfügbar, lädt AstroFlow das Update auf Knopfdruck selbst herunter, prüft die Prüfsumme und startet die Installation (Windows-Installer bzw. Linux-Paket). Nur am Rechner selbst, Fortschritt in der Aktivität, Abbrechen jederzeit bis zum Start des Installers; deine Daten bleiben erhalten. Portable Fassung, Quellcode und Docker behalten den Download-Link mit Anleitung.

## 0.88.2 – 22.11.2026

### Neu
- **AstroFlow unterstützen:** Nach dem dritten fertigen Bild erscheint einmalig ein freundlicher Hinweis mit Links zu GitHub Sponsors und Ko-fi. „Vielleicht später“ blendet ihn 30 Tage aus, „Nicht mehr zeigen“ für immer; nie während der Einrichtung, eines Imports oder laufender Aufträge. Dauerhaft erreichbar über die Hilfe-Seite und die Suche (Strg+K: „Unterstützen“, „Spenden“). AstroFlow bleibt kostenlos und sammelt keine Daten.

## 0.88.1 – 19.11.2026

### Behoben
- **Teleskop-Autopilot:** „Erneut versuchen“ nach einer Beschlag-Sperre nimmt das letzte bzw. einzige Ziel wieder auf, statt ohne offenes Ziel stehen zu bleiben.
- **Sensorglühen (Mono-Kameras):** Steht der Himmel in einer Nacht still, greift der Rückfall nur noch auf bewegungsgeprüfte Nächte zurück; alte Stacks werden wieder korrekt neu vorgemerkt.
- **Planer:** Ortsänderungen während „Neu berechnen“ bleiben als „Ort geändert“ markiert.
- **GraXpert:** Wird es während der allerersten Entwicklung eines Objekts fertig, wird auch dieses Bild mit KI-Bearbeitung neu entwickelt.
- **Lichtkurven:** erkennen ausgetauschte Aufnahmen im Stack; ältere Kurvenstände werden erst nach 10 Minuten aufgeräumt.

## 0.88.0 – 19.11.2026

### Neu
- **Lichtkurven veränderlicher Sterne** (Analyse → Lichtkurven): misst aus den eigenen Einzelbildern die Helligkeit bekannter Veränderlicher (AAVSO VSX) per Differenzfotometrie gegen Gaia-Vergleichssterne, erkennt mögliche neue Veränderliche, zeigt Kurve über die Zeit und phasengefaltet (Periode aus dem Katalog, sonst eigene Schätzung) und exportiert CSV bzw. AAVSO-Format (mit Prüfhinweis).
- **Planer: Ort und Horizont je Nacht** – unter der Zeitleiste lässt sich für jede Nacht der Standort wählen; angezeigt wird, ob dort ein Horizont gilt (gespeicherte Maske oder vom Teleskop gemessen). Nach einer Änderung berechnet „Neu berechnen“ den Plan mit den gespeicherten Wünschen.
- **Hilfe-Seite** (`#/hilfe`, Seitenleiste und Suche): erste Schritte, häufige Fragen, Doku-Links, „Fehler melden“.
- **Ersteinrichtung:** Standort direkt im Assistenten suchen (Höhe automatisch), „n von 5 erledigt“, Abschluss-Leiste bleibt sichtbar; die Einrichtung erscheint nicht mehr, sobald ein Bild fertig ist. Künstliche Demo-Aufnahmen werden nicht mehr angeboten.
- **Nach der GraXpert-Installation** werden frische Bilder automatisch mit KI-Bearbeitung neu entwickelt; ältere Bilder bieten „Mit KI neu entwickeln“ an.

### Behoben
- **Heute Nacht – kompakter Kopf:** Kennzahlen in einer schmalen Zeile, Regen bzw. Bewölkung nicht mehr doppelt; die Erklärung samt nächstem klarem Fenster klappt im Wetterfeld auf. Das Diagramm rückt nach oben.
- **Heute Nacht – Regen:** fällt im Diagramm in mehreren Ebenen, Stärke nach Wahrscheinlichkeit, ruhige Regensäulen und weich fallende Tropfen (bei reduzierter Bewegung still).
- **Beenden über das Infobereichssymbol** fragt nach, wenn noch Downloads oder Aufträge laufen; offene Tabs zeigen „AstroFlow ist beendet“ statt „Failed to fetch“ und verbinden sich nach dem Neustart selbst wieder (kein zweiter Tab).
- **Fortschritt der Komponenten:** verständliche Schritte mit Lebenszeichen statt minutenlang 82 %; Kopfleiste und Balken zeigen dieselbe Zahl.
- Export heißt `Objekt_Datum.jpg` statt `jpg.jpg`; Uhrzeit und Dauer getrennt („20:00 · 35 s“); ruhigere Hinweise beim ersten Standort; SkyTrace-Karte zeigt „Analyse-Engine wird installiert“; verständliche Meldung beim Entfernen hochgeladener Kopien.

## 0.87.0 – 18.11.2026

### Neu
- **Statistik neu gestaltet (Bilder und SkyTrace):** Kennzahlen mit Symbol, die beim Öffnen hochzählen, Balken, die wachsen, und der stärkste Monat, Wochentag und die stärkste Stunde leuchten. Die aktivsten Nächte bzw. Satelliten und ergiebigsten Beobachtungen stehen als Rangliste mit Plaketten. „So wird gezählt“ ist eingeklappt. Daten und Zählweise bleiben gleich; bei reduzierter Bewegung bleibt alles still.

## 0.86.0 – 17.11.2026

### Neu
- **Bilder – kleinere Sterne:** Sterne im fertigen Bild sind etwa halb so groß und weniger dominant, besonders in dichten Milchstraßenfeldern von Smart-Teleskopen (Seestar, Stellina, Vespera). Nebel und Galaxien treten dadurch stärker hervor. Ein weicher Halo bleibt, schwache Sterne bleiben erhalten, Sternhaufen sind unverändert. Die Stärke richtet sich nach der Sterndichte des Bildes.
- **Bilder – Schalter „Sterne verkleinern“:** Unter Einstellungen → Bilder → Sternentrennung (Standard an). Ausgeschaltet gilt die bisherige Sternverkleinerung; die Änderung wirkt beim nächsten Entwickeln.

## 0.85.0 – 17.11.2026

### Neu
- **Heute Nacht – neue Gestaltung:** Oben ein Nachthimmel mit großen Kennzahlen (Dunkle Zeit, Mond mit Phase, Wetter, Gerät), Hinweise als ruhige Meldungen mit Symbol statt Textbalken, das Wetter je Stunde als Säulen (Regen blau, dunkle Zeit hinterlegt) und Dämmerung und Mond als Zeitleiste mit der besten Zeit ohne Mond. „Bald gut sichtbar“ steht daneben. Beim ersten Öffnen zeichnen sich die Kurven, Zahlen zählen hoch und Abschnitte blenden ein – bei reduzierter Bewegung bleibt alles still.

### Behoben
- **Heute Nacht – Blättern schneller:** Ein Klick auf einen anderen Tag zeigt die Nacht sofort; die Nachbarnächte werden im Hintergrund vorgeladen, und statt der Einblend-Animationen wird nur kurz überblendet.

## 0.84.0 – 17.11.2026

### Neu
- **Bilder – Staubwächter für GraXpert:** Bei Emissionsnebeln mit Dunkelwolken (z. B. Nordamerikanebel, Elefantenrüssel, Herznebel) erkennt AstroFlow, wenn die KI-Hintergrundentfernung Nebel und Staub mit wegrechnen würde, und erhöht die Glättung automatisch auf 0,5 bzw. 1,0. Eine Gegenprobe stellt sicher, dass der nebelfreie Himmel dabei nicht unebener oder farbstichiger wird; sonst bleibt es bei 0,1. Begründung und Messwerte stehen unter „Details → GraXpert-KI“.

### Behoben
- **Bilder – Sensorglühen bei stillstehendem Himmel:** Wandert das Feld während einer Nacht kaum über den Sensor (z. B. EQ-Montierung ohne Dithering), lernt AstroFlow daraus kein Glühen mehr. Bisher wurden Milchstraße und Sternwolken am Rand als Glühen abgezogen, was Streifen und Farbflecken ergab. Die Details zeigen dann „keine – Himmel stand still“. Ergebnisse von Smart-Teleskopen bleiben unverändert.

## 0.83.0 – 17.11.2026

### Neu
- **Teleskop – „Erneut versuchen“:** Wartet der Autopilot wegen Wolken im Bild oder beschlagener Optik, lässt er sich im Statuskasten sofort wieder starten. Regen, Akku, Dämmerung und Wettervorhersage hebt der Knopf nicht auf.

### Behoben
- **Teleskop – Himmels-Scan an der Vespera:** Verdeckte Richtungen werden jetzt als verdeckt erkannt statt als „unklar“. Die Vespera bricht eine gescheiterte Lagebestimmung selbst ab und verwirft das Ziel; das wertet der Scan nun richtig, und ein Scan darf bis zu 40 Minuten dauern.
- **Teleskop – Wolken im Bild:** Nach Wolken oder Beschlag wartet der Autopilot nur noch die Sperre ab, nicht zusätzlich auf stabil gute Bedingungen.
- **Teleskop – Kopfzeile:** „Sofort einklappen“ sitzt bündig mit den Karten darunter statt am Rand.

## 0.82.2 – 16.11.2026

### Behoben
- **Teleskop – aufgeräumter Status:** „Nicht verbunden“ steht nur noch einmal (im Statuskasten) statt viermal, und die Hauptknöpfe haben dieselbe Größe wie die übrigen Knöpfe.

## 0.82.1 – 16.11.2026

### Behoben
- **Bilder – Plate-Solving-Hinweis:** Der Hinweis „Objekt per Plate-Solving bestimmt“ bei importierten Bildern lässt sich jetzt mit × schließen und bleibt für dieses Bild ausgeblendet.

## 0.82.0 – 16.11.2026

### Neu
- **Bilder – lineare TIFF/PNG entwickeln:** Ungestreckte 16/32-bit-Bilder (z. B. ein DeepSkyStacker-Stack oder ein Stellina-TIFF) erscheinen beim Import nicht mehr fast schwarz: AstroFlow erkennt sie als „Linear“, zeigt eine gestreckte Vorschau und entwickelt sie auf Knopfdruck wie einen eigenen Stack – mit GraXpert, Plate-Solving, Gaia-Farbkalibrierung, Stretch und Sternentrennung. Einzelbilder mit Bayer-Muster werden debayert. Das Original bleibt als eigene Version erhalten.

## 0.81.1 – 15.11.2026

### Behoben
- **Teleskop – Nacht zu Ende planen:** Ist der Plan früh erledigt und gehen neue Ziele erst später auf, wartet der Autopilot auf sie, statt einzuklappen. „Start“ bei offenem Nachtentwurf startet die ganze Nacht mit Vermessung und Neuplanung.
- **Teleskop – Himmelsscan genauer:** Überhänge (z. B. Dach) trennen Aufstellungen richtig, und auch die Gegenproben halten Abstand zum Mond.
- **Teleskop – Neustart und Live-Bilder:** Ein abgelehnter Neustart nach Stillstand beendet das Ziel nicht mehr vorzeitig; nach einem Neustart kommen die neuen Bilder automatisch. Wird die Aufnahme in der Vaonis-App gestartet, holt AstroFlow die Live-Bilder trotzdem ab.
- **Teleskop – Nachtwechsel:** Nach einer ganz bewölkten Nacht lädt der Autopilot ab Mittag den Plan der neuen Nacht. Einstellungen von als Paket installierten Teleskop-Plugins werden angezeigt.
- **Update-Hinweis:** Schaltet man „Nach Updates suchen“ wieder ein, erscheinen neue Versionen wieder.
- **SkyTrace – Geschwindigkeit von Punktbewegern:** wird aus den echten Aufnahmezeiten berechnet; fehlende Aufnahmen verfälschen sie nicht mehr.
- **Bilder – schnellerer Scan:** Neue Aufnahmen werden gebündelt eingetragen; große Uploads sind deutlich schneller eingelesen.

## 0.81.0 – 15.11.2026

### Neu
- **Teleskop – „Plane meine Nacht“:** Teleskop aufstellen, einmal klicken – der Autopilot wartet auf die Dunkelheit, vermisst den freien Himmel, wählt passende Ziele selbst (Gerät, offener Belichtungsbedarf, Mond, Wetter, laufende Projekte), zeigt den Zeitplan mit Begründung und arbeitet ihn ab. Fällt ein Ziel aus (verdeckt, Wolken, Beschlag), plant er den Rest neu; am Morgen klappt er ein und fasst die Nacht zusammen.
- **Teleskop – freien Himmel vermessen:** Der Knopf „Himmel vermessen“ fährt ein Raster von Peilpunkten ab und verfeinert an den Grenzen; frei gilt nur, wo das Plate-Solving gelingt. Gegenproben trennen Wolken von Hindernissen. Daraus entstehen gelernte Aufstellungen (z. B. „Balkon links“), die das Teleskop zu Beginn der Nacht an wenigen Punkten wiedererkennt. Autopilot, Heute Nacht und Planer nutzen die gemessene Grenze; als Horizontmaske übernommen wird sie nur nach Bestätigung. Gespeichert werden nur Richtungen, keine Ortskoordinaten.
- **Bilder – Einblicke in die Bearbeitung:** Während ein Projekt bearbeitet wird, zeigt die Live-Ansicht echte Zwischenergebnisse passgenau über dem Bild: gefundene Hotpixel und Sensorglühen, Stack-Reparatur, das abgezogene Hintergrundmodell (GraXpert bzw. Polynom), die Gaia-Sterne der Farbkalibrierung mit gemessener Ausgleichsgeraden, die angewandte Stretch-Kurve mit Histogramm, die Sternebene und die gemessene Rauschkurve beim Stacken. Schritte ohne Daten zeigen nur den Fortschritt; ohne geöffnete Seite entsteht kein Mehraufwand.

### Behoben
- **Teleskop – aufgeräumte Seite:** Die Teleskopseite ist neu gegliedert: oben Status mit Hauptknopf und Not-Aus, darunter Jetzt, Plan der Nacht, Freier Himmel und Bedingungen; Protokoll, Einstellungen und Gerätedetails sind eingeklappt. Keine Funktion fällt weg.
- **Teleskop – ohne Standort nie öffnen:** Fehlt der Beobachtungsort, öffnet der Autopilot das Teleskop nicht (sonst griffe die Sperre gegen Tageslicht nicht); ein offener Nachtentwurf behält beim Speichern der Einstellungen Ort und Dunkelheit. Nach einer Wetter- oder Regenpause bleiben die schon gesammelten Bilder eines Ziels in der Nachtbilanz.

## 0.80.0 – 15.11.2026

### Neu
- **Heute Nacht – Regen im Diagramm:** Regenstunden laut Vorhersage erscheinen im Nachtdiagramm als dezente, fallende Regenstriche (kräftiger bei höherer Regenwahrscheinlichkeit). Die Legende zeigt „Regen“ nur, wenn Regen vorkommt; bei reduzierter Bewegung stehen die Striche still.

### Behoben
- **Heute Nacht – Tooltip hängt nicht mehr:** Der Tooltip im Nachtdiagramm folgt der Maus und verschwindet beim Verlassen. Ein Klick heftet ihn an; ein zweiter Klick, ein Klick daneben oder Escape löst ihn. Am Handy zeigt Antippen ihn, Antippen daneben schließt ihn.

## 0.79.0 – 15.11.2026

### Neu
- **Bilder – beschlagene Optik erkennen:** Zeigen mehrere Aufnahmen eines Ziels denselben hellen, ortsfesten Schleier, werden sie mit „Optik beschlagen? (heller Schleier im Bild)“ verworfen. Wandernde Wolken fallen nicht darunter.
- **Teleskop – Beschlag-Wächter:** Der Autopilot misst jedes Live-Bild. Bleiben Sternzahl oder Schärfe bei klarer Vorhersage mindestens 5 Minuten deutlich schlechter als zu Beginn des Ziels oder zeigen die Bilder den Schleier, bricht er das Ziel mit „Optik beschlagen?“ ab, klappt ein und nennt im Protokoll den Abstand zum Taupunkt. Nach einer Stunde versucht er es erneut; „Weiter“ hebt die Pause sofort auf. Ohne bekannte Wettervorhersage bricht er nicht ab.

### Behoben
- **Bilder – Sensorglühen aus zu kurzer Stichprobe:** Das Glühmodell einer Nacht wird nur noch gemessen, wenn die Stichprobe mindestens 20 Minuten umfasst; unplausibel hohe Werte zählen nicht. Bisher konnte ein kurzes, beschlagenes Ziel das Modell der ganzen Nacht verfälschen und anderen Aufnahmen einen hellen Fleck mit Kante einrechnen. Betroffene Nächte werden beim nächsten Verarbeiten automatisch neu analysiert und neu gestapelt.

## 0.78.1 – 15.11.2026

### Behoben
- **SkyTrace – Karte beim Zoomen flüssig:** Mit eingeschalteter Straßenkarte war das Hineinzoomen auf schwächeren Grafikkarten kaum benutzbar (nur wenige Bilder pro Sekunde). Unter deckenden Kartenkacheln werden Erdbild und Nachtseite nicht mehr mitgezeichnet, und von den Ländergrenzen nur noch der sichtbare Teil; die Grafikkarte hat je Bild etwa ein Fünftel der Arbeit. Sichtbar ändert sich nichts.

## 0.78.0 – 15.11.2026

### Neu
- **Teleskop – Regenschutz:** Der Autopilot fragt die Regenvorhersage ab. Ist in den nächsten 30 Minuten Regen zu erwarten, beendet er die laufende Aufnahme und klappt das Teleskop vorsorglich ein; in der nächsten Stunde fährt er kein neues Ziel mehr an. Bleibt die Vorhersage danach trocken, macht er weiter. Bei den Bedingungen steht „Regen in ca. … min“.

### Behoben
- **Teleskop – Einzelbeobachtungen:** Aufnahmen, die der Autopilot als einzelne Beobachtung (ohne Plan) startet, fehlten im Import „Vom Teleskop“ und lieferten keine Live-Bilder. Sie werden jetzt gefunden, mit lesbarem Namen angezeigt und ohne leere Plan-Ebene importiert.

## 0.77.0 – 15.11.2026

### Neu
- **Teleskop – Live-Vorschau:** Die Teleskop-Seite zeigt eine kleine Kachel mit dem zuletzt geholten Bild der laufenden Aufnahme (Zeitpunkt und Bildzähler); ein Klick öffnet es groß. Ohne Aufnahme steht dort ein ruhiger Platzhalter.
- **Teleskop – Akku-Restzeit:** Bei Teleskopen mit Akku steht neben dem Akkuwert, wie lange er voraussichtlich noch hält (aus dem gemessenen Verbrauch, getrennt für offen und eingeklappt; beim Laden „lädt“). Reicht der Akku nicht bis zum Ende eines Ziels, kürzt der Autopilot es und sagt das im Protokoll; mit weniger als 10 Minuten Rest startet er kein neues Ziel.
- **SkyTrace – Flugzeuge ehrlicher einstufen:** Wandernde Spuren heißen nur noch „Satellit“, wenn eine Bahn eng passt. Sonst „Wahrscheinlich Flugzeug“ (Blinkmuster, zwei parallele Positionslichter oder keine passende Bahn bei schneller Spur) bzw. „Satellit oder Flugzeug“, wenn es offen bleibt. „Asteroid möglich“ nur noch bei punktförmigen, gemessen langsamen Bewegern. Vorhandene Läufe werden beim Öffnen neu eingestuft.
- **Heute Nacht – ehrlichere Wettervorhersage:** Hohe Schleierwolken zählen schwächer als tiefe und mittlere (durch sie sieht man oft noch Sterne) und sind als solche gekennzeichnet. Ein zweites Wettermodell (ECMWF) läuft als Gegenprobe mit; liegen die Modelle weit auseinander, steht „Vorhersage unsicher“ dabei. Stunden mit Regen gelten als unbrauchbar, werden deutlich gewarnt und ziehen die Nachtbewertung klar nach unten. Nimmt gerade ein Teleskop auf, zeigt die Wetteranzeige zusätzlich „laut Teleskop klar“ bzw. „bewölkt“.

### Behoben
- **SkyTrace – Blinkspuren:** Flugzeug-Blinklichter werden schon ab 4 statt 5 Blitzen erkannt (geeicht an 453 eingesetzten Spuren in echten Aufnahmen, ohne neue Fehlalarme).
- **SkyTrace – Vespera:** Die Belichtungszeit von Vespera-Aufnahmen wird gelesen; dadurch funktionieren Katalogabgleich und Verkettung über mehrere Aufnahmen.
- **Teleskop – Abbruch „verdeckt“:** Der Autopilot bricht ein Ziel nicht mehr schon bei rund einem Drittel verworfener Bilder als „verdeckt“ ab. Sofort nur noch ab 80 % Verwurf, sonst erst, wenn es 10 Minuten am Stück schlecht bleibt; dünne Wolken werden nicht mehr als Hindernis gedeutet.

## 0.76.0 – 14.11.2026

### Neu
- **Teleskop – Verbinden ohne Start:** Neuer Knopf „Verbinden“ bzw. „Trennen“. Verbinden liest nur den Status (Akku, Speicher, Lage) und bewegt das Gerät nicht. Die Kontrolle übernimmt AstroFlow nur, wenn sie frei ist – steuert gerade die Handy-App, bleibt sie dort. Die Knöpfe im Kopf der Teleskop-Seite sind ruhiger: eine Hauptaktion (Verbinden bzw. Start), Einklappen als gut erkennbarer Not-Aus.
- **Teleskop – „Richtet sich ein“ mit Restdauer:** Während das Teleskop sich öffnet und ausrichtet, zeigt die Seite die voraussichtliche Restdauer (aus Erfahrungswerten, danach aus gemessenen Dauern).

### Behoben
- **Oberfläche während des Stackings:** Status, Aktivität und Objektliste antworten auch unter Last wieder in Sekundenbruchteilen statt nach bis zu einer Minute. Die Seite fragt erst wieder, wenn die vorige Antwort da ist, teure Listen werden zwischengespeichert und Datenbankzugriffe neben rechnenden Aufträgen bremsen sich nicht mehr gegenseitig aus.
- **Teleskop – abgelehnte Befehle:** Lehnt das Teleskop einen Befehl ab, schreibt der Autopilot einen Eintrag und versucht es mit wachsendem Abstand erneut statt alle zwei Sekunden einen roten Fehler. Erst nach einer klaren Zeitgrenze gilt es als Fehler, dann wird sicher eingeklappt.
- **Teleskop – abgebrochene Beobachtung:** Bricht das Teleskop eine Beobachtung selbst ab (z. B. weil es am Ziel keine Sterne findet), erkennt der Autopilot das, sperrt die Richtung und fährt das nächste freie Ziel an. Tut das Gerät bei einem aktiven Ziel länger nichts, startet er einmal neu oder überspringt das Ziel, statt endlos zu warten.
- **Einstellungen:** Ausgeschaltete Module (z. B. Teleskop) zeigen in der Modulliste wieder Namen, Beschreibung und Symbol statt nur ihrer Kennung.

## 0.75.0 – 14.11.2026

### Neu
- **Teleskop-Modul (zuschaltbar):** AstroFlow kann Smart-Teleskope selbst durch die Nacht führen – mit Simulator zum Ausprobieren, Live-Ansicht mit animiertem Teleskop, Zeitleiste und Ereignisprotokoll. Der Autopilot arbeitet den Beobachtungsplan aus dem Planer ab, prüft laufend Sichtbarkeit (Mindesthöhe, Horizontmaske), erkennt Hindernisse und Wolken und klappt bei Wetter, Tau, Dämmerung oder leerem Akku ein. Bewegungen am echten Gerät nur nach Bestätigung je Nacht; Einklappen und Not-Aus gehen immer. Echte Geräte werden über Treiber-Plugins angebunden; für Vaonis-Teleskope kann AstroFlow ohne Plugin den Status lesen und Aufnahmen vom Teleskop importieren. Standardmäßig aus – einschalten unter Einstellungen → Module & System.

### Behoben
- **Galaxienkerne:** Seit 0.74.0 nahm die Sterntrennung den sternförmigen Kern großer Galaxien (z. B. M31) als Stern heraus – es blieb ein grauer Fleck in einem flachen, aufgehellten Bulge. Der Kern bleibt jetzt aus dem Original erhalten, der Bulge fällt wieder zum Rand hin ab, Staubbänder reichen bis an den Kern und der Himmel ist dunkler. M81, M51 und M77 bekommen kompaktere Kerne.

## 0.74.0 – 14.11.2026

### Neu
- **Galaxien mit StarNet:** Im Galaxienprofil werden Sterne und Galaxie jetzt mit StarNet getrennt und die Sterne leicht verkleinert – die Galaxie tritt hervor, statt zwischen großen Sternen unterzugehen. Ohne StarNet bleibt es wie bisher. Wirkt beim nächsten Entwickeln.
- **Zuschnitt einzelner Felder:** Sitzungen mit Versatz (Dithering) und Bildfelddrehung, z. B. eine lange Vespera-Nacht, werden wie ein normaler Stack auf die gut belichtete Mitte zugeschnitten statt wie ein Mosaik; dünn belichtete Ränder, schwarze Ecken und Randglühen fallen weg. Echte Mosaike bleiben unverändert (Option `mosaic_crop`, Standard „auto“).

### Behoben
- Rund 60 Messier- und Caldwell-Objekte (z. B. M77, M32, M85, M108, M110) wurden mit dem allgemeinen statt dem passenden Profil entwickelt, weil die Profilwahl nur einen kleinen Katalog kannte. Jetzt gilt der vollständige Messier-/Caldwell-Katalog; betroffene Projekte werden beim nächsten Entwickeln korrigiert.
- Die erste Vaonis Vespera wurde als „Vespera II/Pro“ angezeigt, weil eine Ziffer in der Seriennummer als Modellhinweis galt. Jetzt zählen nur ganze Wörter, sonst das Bildformat (1920×1080 Vespera, 3840×2160 Vespera II, 3536×3536 Vespera Pro). Plate-Solving startet mit dem passenden Bildmaßstab je Modell.

## 0.73.2 – 14.11.2026

### Behoben
- **Große Ordner hochladen:** Ordner mit mehr als 1000 Dateien (z. B. 1800 Aufnahmen einer langen Nacht) schlugen nach vollständiger Übertragung mit „Fehler“ fehl. Der Upload läuft jetzt in Teilen mit einem gemeinsamen Fortschrittsbalken; ein abgebrochener Teil wird einmal wiederholt, und bei Problemen steht da, wie viele Dateien angekommen sind (#114).

## 0.73.1 – 13.11.2026

### Behoben
- **Staub- und Reflexionsnebel ohne roten Schleier:** Bei Objekten wie NGC 7023 lag nach dem Entwickeln ein fleckiger, rötlicher Schleier über dem Himmel. Ursache war rotes Sensor- bzw. Infrarot-Glühen, das die schonende Hintergrundentfernung des Staubprofils stehen ließ. Großflächige Farben werden im Staubprofil jetzt auf echte Staubfarben begrenzt – brauner Staub und blauer Reflexionsnebel bleiben, Emissionsnebel sind nicht betroffen.
- Vorschaubilder zeigten im Browser (z. B. Brave) manchmal ein altes Bild, wenn Ergebnisnummern neu vergeben wurden – sie werden jetzt beim Laden auf Aktualität geprüft.
- Update-Details in Einstellungen → Module & System öffnen sich auch bei abgeschalteter automatischer Prüfung; „Jetzt prüfen“ bleibt sichtbar.
- Einrichtung: Eine vorgemerkte ASTAP-Datenbank D50 wird nicht mehr übersprungen, wenn gerade D05 installiert wird.
- EQ-Modus-Erkennung merkt sich den Zustand je Modell (z. B. Seestar S50 und S30 getrennt).
- Mosaike: Maskierte Satellitenspuren am weichen Rand zählen nur noch mit Randgewicht zur Abdeckung.
- Ort aus SkyTrace: Beobachtungen ohne Datum im Ordnernamen bekommen ihre Nacht aus den Aufnahmezeiten; zwei schnell aufeinanderfolgende Abgleiche setzen keinen alten Ort mehr zurück.

## 0.73.0 – 13.11.2026

### Neu
- **Belichtungsbedarf je Ziel und Gerät:** Beobachtungsplaner und „Heute Nacht“ schätzen, wie lange ein Objekt mit deinem Teleskop belichtet werden sollte – aus Flächenhelligkeit und Objektart, Öffnung und Brennweite des Geräts und der Himmelsqualität am Standort, vorsichtig nachgeeicht an deinen eigenen Stacks. Sternhaufen sind nach ~30 min fertig, schwache Galaxien bekommen mehrere Stunden über mehrere Nächte; schon gesammelte Belichtung zählt mit. Im Assistenten heißt die Einstellung jetzt „Wie gründlich?“ (kurz / normal / gründlich).
- **Update-Hinweis in der Kopfleiste:** Gibt es eine neue Version, steht ein kleiner Chip neben den Statussymbolen, bis du ihn für diese Version ausblendest oder aktualisierst. Ein Klick zeigt „Was ist neu“ und den passenden Download (Windows-Installer, Linux-Paket oder Anleitung für Quellcode/Docker). In Einstellungen → Module & System gibt es „Jetzt prüfen“. Installiert wird nichts automatisch.

### Behoben
- Kleine, helle Objekte (z. B. Krebsnebel M1, Ringnebel M57) brannten im fertigen Bild zu einer weißen Fläche aus. Ein Lichterschutz nach der Endbearbeitung erhält jetzt Struktur und Farbe im Kern, der Himmel bleibt unverändert; die Qualitätskontrolle erkennt ausgebrannte Objekte und regelt nach. Bestehende Bilder werden bei der nächsten Entwicklung neu bewertet.

## 0.72.0 – 13.11.2026

### Neu
- **Fehler melden:** Knopf im Kopfbereich (abschaltbar) öffnet einen Dialog für Fehlerberichte – Beschreibung, was erwartet war, automatisch nur unkritische Angaben (Version, System, Module, letzte Fehlermeldungen). Vor dem Absenden siehst du genau, was übertragen wird; danach öffnet sich das vorausgefüllte GitHub-Formular. Ein Screenshot (mit Abdecken von Ortsnamen/Pfaden und Schwärzen) wird nur als Datei gespeichert, ein bereinigter Auszug aus dem Protokoll lässt sich freiwillig anhängen. Ort, Pfade, Schlüssel und Anmeldedaten werden nie übernommen.
- **Observatorium im Vollbild:** Knopf unten rechts oder Taste F (Esc beendet); Werkzeugleiste, Suche und Zeitregler bleiben nutzbar.
- **„Von hier“ mit Boden:** unter dem Horizont ein dunkler Boden mit Himmelsrichtungen, der Himmel wirkt wie eine Kuppel; was die Horizontmaske verdeckt, bleibt sichtbar schraffiert. Der Zeitregler läuft auch auf Handys flüssig.
- **Gerät als Kennzeichen:** Im Objektkopf steht das Gerät (z. B. „Vaonis Vespera“); gibt es das Objekt auch mit einem anderen Gerät, führt ein Hinweis dorthin.

### Behoben
- GraXpert brach bei Mosaiken mit großen, kaum belichteten Rändern (z. B. stark gewanderte Vespera-Nächte) mit „GraXpert lieferte ungültige Werte“ ab. Jetzt bekommt GraXpert nur den belichteten Ausschnitt, Lücken werden mit Himmel und passendem Rauschen gefüllt; bei ungültigen Werten wird einmal ohne Grafikkarte wiederholt und der Grund angezeigt.

## 0.71.0 – 13.11.2026

### Neu
- **Teilen-Karte für Foren und Social Media:** Aus jedem fertigen Bild entsteht eine Bilddatei zum Herunterladen – das Foto groß, dazu Objekt (Typ, Sternbild, Entfernung), Aufnahmedaten (Gerät, Belichtung, gestackte/aussortierte Aufnahmen, Datum), bis zu vier Highlights aus der AstroFlow-Analyse (z. B. wie lange das Licht der fernsten Galaxie unterwegs war, Grenzgröße, entfernte Satellitenspuren), optional beschriftete Objekte und eine kleine Himmelskarte. Formate: Forum quer (1600 px, < 1 MB), Hochformat 4:5, Groß (2048 px). „Text kopieren“ liefert dieselben Angaben als BBCode oder Markdown. Nie auf der Karte: Ort, Uhrzeit, Pfade, Dateinamen, Seriennummern; keine Metadaten in der Datei. Bei importierten Bildern erst nach Bestätigung bzw. mit Fotograf. Zu finden im Export-Menü, in den Bild-Details und in der Galerie.
- **Nachführung je Gerät:** Eine Geräte-Tabelle (Montierung, Derotator, EQ-Modus, Zenit-Grenze – je Wert mit Quelle, unsichere Werte als „Vorschlag“) ersetzt den festen 80°-Zenit-Abschlag. Heute Nacht und der Beobachtungsplaner rechnen mit der Bildfelddrehung des jeweiligen Geräts (Stellina mit Derotator kaum, Vespera voll, EQ-Modus gar nicht).
- **EQ-Modus automatisch erkannt** (Seestar, Dwarf, Origin, Astrokameras) aus der Bilddrehung der Aufnahmen; der Planer übernimmt ihn als Voreinstellung je Gerät.
- **Gerätediagnose „Höhe & Bildfelddrehung“:** Höhe, Richtung und Drehrate je Aufnahme (lokal berechnet) und eine vorsichtige Einschätzung, ob verworfene Aufnahmen eher an Zenitnähe/Bildfelddrehung oder an Drift/Wind liegen. Vorhandene Diagnosen erscheinen als „veraltet“, bis sie neu berechnet sind.

## 0.70.0 – 12.11.2026

### Neu
- **Linux-Paket:** `AstroFlow-<Version>-Linux-x86_64.tar.gz` mit eigenem Python – entpacken und `./AstroFlow` starten (portabel) oder per `./install.sh` ohne root installieren: Befehl `astroflow`, Eintrag im Anwendungsmenü (mit „AstroFlow beenden“), optional Autostart; Update = neues Paket, `install.sh` erneut; `astroflow-deinstallieren` entfernt das Programm, Daten bleiben. Läuft auf Ubuntu ab 20.04, Debian ab 11, Fedora, Mint, openSUSE.
- **Linux:** GraXpert lässt sich wie unter Windows per Klick installieren (offizielles Linux-Paket, geprüfte Prüfsumme); Autostart beim Anmelden über Einstellungen; Heimnetz-Freigabe für ufw bzw. firewalld per Klick (nur am Rechner selbst, das System fragt nach dem Passwort; sonst wird der Befehl zum Kopieren angezeigt); eingehängte Datenträger unter `/media`, `/run/media` und `/mnt` stehen im Einrichtungsassistenten zur Wahl; Fehlermeldungen erscheinen auch ohne Terminal als Desktop-Hinweis.

### Behoben
- SkyTrace-Plate-Solving brach unter Linux und macOS mit einem Fehler ab.
- Docker-Image: ASTAP und Sterndatenbank werden nur noch in geprüfter Fassung (Prüfsumme) geladen.

## 0.69.0 – 12.11.2026

### Neu
- **Observatorium „Von hier“ – Bahnen:** neue Ebene zeigt, wie deine Ziele durch die Nacht wandern und wann sie im freien Ausschnitt über deinem Horizont stehen (Grenze 30° bzw. Horizontmaske), dazu der Mond. „Ganzer Himmel“ zeigt alles von oben, darunter Listen „Jetzt frei“, „Später frei“ und „Nie frei“ mit Grund.
- **Ablauf der Teleskope:** Mit einem Plan zeigt „Von hier“ ein Fadenkreuz am gerade angepeilten Ziel, Schwenkpfeile mit Uhrzeit zum nächsten Ziel und eine Ablauf-Liste je Gerät.
- **Observatorium:** sanfte Übergänge beim Wechsel zwischen Atlas und Planung, zwischen Himmel und „Von hier“, bei Sprüngen im Atlas (Kamerafahrt), im Planer und im Horizont-Dialog (ohne Animation bei „Bewegung reduzieren“).

### Behoben
- Observatorium: Bahnen nutzen den Standort der gewählten Nacht; eine offene Ansicht folgt dem Datumswechsel nach Mitternacht; „Jetzt“ stellt auch den Zeitregler zurück; Ziele gelten am Ende des freien Fensters nicht mehr 10 Minuten zu lange als frei.

## 0.68.0 – 12.11.2026

### Neu
- **Beobachtungsplaner** (Observatorium → Planung): plant für 1–14 Nächte und ein oder zwei Geräte gleichzeitig, welches Objekt wann aufgenommen wird – nach Dunkelheit, Höhe, Mond und (mit Wetter-Einstellung) Wolken; Wunsch „Neues“, „Mischung“ oder „Vertiefen“, Mindestbelichtung je Objekt, Merkliste. Zeitleiste je Nacht und Gerät, geplante Ziele als Ringe im Atlas, „Dein Plan für diese Nacht“ in Heute Nacht, Export als Kalender (`.ics`).
- **Horizontmaske je Standort** (Einstellungen → Standorte): Bäume, Hauswände oder Balkon als Panorama einzeichnen (mit Vorlagen); Heute Nacht und der Planer rechnen nur mit Zeiten, in denen das Ziel frei steht. Vorschlag aus den eigenen Aufnahmen: Punkte zeigen, wohin du schon fotografiert hast, „An Aufnahmen anpassen“ senkt die Maske dort.
- **Observatorium „Von hier“:** der Himmel vom eigenen Standort aus mit Zeitregler bis +16 h, Boden unter der Horizontmaske, Himmelsrichtungen und Dämmerung – alles lokal gerechnet.

### Behoben
- Observatorium: Ein ausgewähltes oder überfahrenes Foto liegt jetzt vorne, wenn sich eigene Fotos überlappen; nach einem Zwei-Finger-Zoom springt die Karte nicht mehr.
- Analyse fertiger Bilder: Objektkreise und -namen erscheinen nur noch bei eingeschaltetem „Objekte im Bild einblenden“ (vorher auch beim Überfahren und auf Touch-Geräten); die Einstellung bleibt gemerkt.

## 0.67.0 – 11.11.2026

### Neu
- **Observatorium** (neuer Hauptpunkt neben „Heute Nacht“): zoombarer Himmelsatlas mit deinen eigenen Fotos an ihrer echten Position, Größe und Drehung, dazu Katalogobjekte, helle Sterne und Sternbilder mit deutschen Namen. Klick auf ein Foto führt zum Projekt bzw. zu Sage. Horizont und Planung über mehrere Nächte folgen.
- Sage-Objektseiten: „Im Observatorium zeigen“ ersetzt die kleine Karte „Position am Himmel“.
- Sterndaten: Yale Bright Star Catalogue (gemeinfrei), Sternbildlinien aus d3-celestial (BSD-3-Clause), siehe `NOTICE`.

## 0.66.1 – 11.11.2026

### Behoben
- „Heute Nacht“: Nach schnellem Hin- und Herwechseln der Seiten blieb manchmal eine zuvor gewählte Nacht stehen statt „Heute Nacht“.
- Sage: Während einer Hintergrund-Recherche konnten Katalogverknüpfungen eines Objekts kurz fehlen.

## 0.66.0 – 11.11.2026

### Neu
- Importierte fertige Bilder haben jetzt einen Reiter „Analyse“: Objekte im Bild (auch als Überlagerung), Bildfeld, Maßstab und Ausrichtung, eine grobe Einordnung der Bildqualität (Sternschärfe, Sternform, Rauschen, Farbstich) und eigene Aufnahmen desselben Objekts. Messungen, die lineare Rohdaten brauchen (Grenzgröße, HR-Diagramm, Farbkalibrierung), gibt es für fertige Bilder bewusst nicht.

## 0.65.0 – 11.11.2026

### Neu
- Sage-Wissensnetz neu gestaltet: Der Überblick gruppiert deine Objekte nach Objektart oder Sternbild (wichtige innen, Größe nach Belichtungsstunden), der Fokus auf ein Objekt zeigt Nachbarn in Ringen. Beschriftungen bleiben lesbar, Zoomen und Ziehen auch per Touch, eine Infokarte zeigt Verbindungen, KI-Vorschläge lassen sich dort bestätigen oder verwerfen.
- Importierte fertige Bilder haben jetzt einen Reiter „Analyse“: Objekte im Bild (auch als Überlagerung), Bildfeld, Maßstab und Ausrichtung, eine grobe Einordnung der Bildqualität (Sternschärfe, Sternform, Rauschen, Farbstich) und eigene Aufnahmen desselben Objekts. Messungen, die lineare Rohdaten brauchen (Grenzgröße, HR-Diagramm, Farbkalibrierung), gibt es für fertige Bilder bewusst nicht.

### Behoben
- Das Wissensnetz erscheint sofort statt nach mehreren Sekunden; das Aufnahmeprotokoll für Sage wird deutlich schneller gelesen.

## 0.64.0 – 11.11.2026

### Neu
- Importierte fertige Bilder ohne erkennbares Objekt werden im Hintergrund per Plate-Solving (ASTAP, lokal) bestimmt: Objekt, Koordinaten und Bildfeld werden eingetragen, Sage kennt das Objekt danach. Klappt bei normalen Smart-Teleskop-Bildern ab etwa 800 px; stark verkleinerte Webbilder können scheitern.
- In der Ansicht eines importierten Bildes: „Objekt bestimmen“ bzw. „Erneut versuchen“ und „Namen setzen“ (ein Katalogname wie „M42“ setzt zugleich das Objekt).

## 0.63.0 – 11.11.2026

### Neu
- Aufnahmen mit rundem Sternkern und schwachem, gleichgerichtetem Schweif (Ruck der Montierung während der Belichtung) werden erkannt: Bilder verwirft sie mit dem Grund „Sternschweif (Ruck der Montierung)“, SkyTrace lässt sie als verwackelt aus. Gilt für neu analysierte Aufnahmen; bestehende Projekte bleiben unverändert.

## 0.62.0 – 11.11.2026

### Neu
- Einrichtung: Mehrere Teleskope lassen sich gleichzeitig auswählen; die Empfehlung für die Sterndatenbank richtet sich nach allen gewählten Geräten.
- Im Installer gewählte Extras zeigen im Assistenten „wartet – wird automatisch installiert“ mit ihrem Platz in der Warteschlange statt „fehlt“; der laufende Download zeigt Fortschritt, Fehlgeschlagenes lässt sich erneut versuchen.
- Beim Abschließen der Einrichtung während laufender Downloads erscheint der Hinweis, dass sie im Hintergrund weiterlaufen (Fortschritt unter Aufträge).

## 0.61.1 – 11.11.2026

### Behoben
- Windows-Installer: Die Lizenzseite zeigt oben eine deutsche Kurzfassung (was erlaubt ist, was nicht) und darunter den englischen Originaltext sauber lesbar statt mit rohen Formatierungszeichen.

## 0.61.0 – 11.11.2026

### Neu
- Mosaik-Unterstützung: Verschiebt das Teleskop das Bildfeld während der Aufnahme (z. B. Stellina-Mosaik oder Nachführsprünge), erkennt AstroFlow das automatisch und setzt alle Felder auf einer größeren Fläche zusammen, statt das Bild auf den gemeinsamen Kern zuzuschneiden. Hintergründe werden angeglichen, Übergänge weich geblendet.
- Neue Projektoptionen: Mosaik automatisch/ein/aus und Zuschnitt groß (alles mit Daten) oder kompakt (nur gut abgedeckte Fläche).

## 0.60.0 – 11.11.2026

### Neu
- Bessere Bilder ohne GraXpert und ohne GPU: neues Mehrskalen-Entrauschen auf der CPU (weniger Farbrauschen, Sterne bleiben erhalten), gemessen an elf eigenen Stacks mindestens auf dem Niveau der Stellina-eigenen Bilder.
- GraXpert bleibt bevorzugt: Mit Grafikkarte entfernt es wie bisher Hintergrund und Rauschen. Ohne Grafikkarte nutzt AstroFlow nur den GraXpert-Hintergrund und entrauscht mit dem neuen CPU-Verfahren (Sekunden statt Minuten). Ohne GraXpert greift der komplette CPU-Weg.
- Wer ältere Bilder ohne Grafikkarte entwickelt, sieht mehr Tiefe und weniger Farbrauschen; die Bildqualität im Tutor schlägt bei zu kurzer Gesamtbelichtung eine Zielzeit vor.
- Als „Himmel“ gelten jetzt die dunkelsten Bildteile statt der dunklen Bildhälfte – Staub und Nebel werden nicht mehr grau gezogen (Bewertungsstand 3; ältere Ergebnisse werden einmal neu bewertet, die Bilder bleiben unverändert).
- GraXpert glättet beim Profil „Reflexionsnebel“ stärker und trägt so den Staub nicht mehr ab; das Profil betont großflächige Strukturen.
- Neue Option Hintergrund „Himmel“ (DBE-artig) für Bilder mit schwierigem Verlauf.
### Geändert
- `_linear.fits` ist jetzt der unbearbeitete Stack für Siril/PixInsight; das GraXpert-Ergebnis liegt zusätzlich als `_linear_graxpert.fits` bei.

## 0.59.1 – 10.11.2026

### Behoben
- Geht beim Stacken der Arbeitsspeicher aus, scheitert der Auftrag nicht mehr mit „Unerwarteter Fehler“: Er wartet zwei Minuten und setzt am letzten Zwischenstand fort (höchstens dreimal), danach erscheint eine klare Meldung.

## 0.59.0 – 10.11.2026

### Neu
- „Heute Nacht“: Mit ‹ › bzw. den Pfeiltasten durch die nächsten 14 Nächte blättern – Empfehlungen und Bewertung gelten für die gewählte Nacht, jede Nacht am eingetragenen Ort; ab dem dritten Tag Hinweis „Vorhersage unsicher“, danach nur Astronomie.
- Das Diagramm zeigt Bewölkung als Wolkenband, Mondbahn und Dämmerung als weichen Verlauf; Zielkurven sind farblich klar unterscheidbar, Tooltip mit Höhe, Uhrzeit und Wetter, Legende als Symbole.

## 0.58.0 – 10.11.2026

### Neu
- Aufnahmen-Diagramm verständlicher: zwei getrennte Spuren (Himmelshintergrund und Schärfe, jeweils oben = besser), Nächte als hinterlegte Bänder mit Datum, dezenter Dämmerungsverlauf je Nacht zeigt den Stand der Nacht nach Sonnenhöhe (genaue Uhrzeit im Tooltip), verworfene Aufnahmen als rote Striche unter der Grundlinie.
- Reiter „Bild“: Solange die Aufnahmen vermessen werden, zeigt die Bildfläche die schematische Animation (statt im Reiter „Aufnahmen“).
- Die Kachel „Bildqualität“ ist farbig nach Note und zeigt Rauschen, Schärfe und Sternform als kleine Balken; darunter ein kurzer Tutor-Hinweis, bei zu kurzer Belichtung mit Zielzeit. Im Kasten führt nur noch „Mehr in der Analyse“ zur Analyse.
### Behoben
- Reiter „Aufnahmen“ öffnet bei großen Projekten deutlich schneller: die Liste zeigt erst 150 Zeilen und lädt beim Scrollen nach. Der Hinweis „ausschließen“ erscheint nur noch, wenn es den Knopf gibt.

## 0.57.0 – 10.11.2026

### Neu
- Aufnahmen: Jede Einzelaufnahme bekommt ein kleines Vorschaubild in der Liste; ein Klick öffnet es groß mit der Begründung, warum sie gestackt oder verworfen wurde. Die Vorschauen werden bei der Analyse platzsparend gespeichert und lassen sich unter Einstellungen → Speicher löschen.

## 0.56.1 – 10.11.2026

### Behoben
- Aufnahmen-Diagramm: Die obere Linie reicht wieder bis zum rechten Rand; statt der bei 150 gedeckelten (und damit flachen) Sternzahl zeigt sie den Himmelshintergrund. Datumsbeschriftungen eng beieinanderliegender Nächte überlappen nicht mehr.

## 0.56.0 – 10.11.2026

### Neu
- Ein in SkyTrace zugewiesener Standort einer Beobachtung gilt jetzt auch für diese Nacht in Bilder: Er landet als Einzelnacht in der gemeinsamen Ortsliste (Einstellungen → Standorte), sodass Himmelsqualität, Gerätediagnose und Tutor mit dem richtigen Ort rechnen. Selbst eingetragene Zeiträume und Nächte bleiben unangetastet.

## 0.55.0 – 09.11.2026

### Neu
- Grafiken für Grenzgröße, Himmelsqualität und HR-Diagramm bekommen dieselben dezenten Bildhintergründe und Legenden (gemeinsame Bausteine), damit man ohne viel Text versteht, was oben und unten bedeutet.

## 0.54.1 – 09.11.2026

### Behoben
- Analyse-Dashboard: „Himmel über die Zeit“ ist jetzt auf einen Blick verständlich – kurzer Text, Legende für gefüllte (ungestörte) und hohle (gestörte) Messungen, dezenter Hintergrund von dunklem Sternenhimmel bis Dämmerung, Dunst und Mond sowie Orientierungsmarken. Die Schärfe-Grafik zeigt die Sterngröße (FWHM) – kleiner = schärfer.

## 0.54.0 – 09.11.2026

### Geändert
- Die Beobachtungsnacht wird jetzt nach **Ortszeit** bestimmt (Nachtgrenze Mittag), automatisch und ohne Netz: aus dem Standort der Aufnahme, sonst aus der Zeitzone des Rechners. Bisher galt überall UTC − 12 h, was nur in Europa stimmte – in Amerika zerfiel eine Nacht in zwei, in Ostasien landete der Abend am Vortag. Stacking, SkyTrace und Statistiken nutzen dieselbe Regel. Für Aufnahmen in Europa ändert sich kein Datum; bestehende Nachtzuordnungen werden beim Start einmalig angepasst.

## 0.53.0 – 09.11.2026

### Neu
- Analyse-Dashboard: Die Bildqualität ist jetzt eine echte Note aus Tiefe, Rauschen, Schärfe und Sternform – mit Erklärung je Bild, woraus sie sich zusammensetzt. Die bisherige Bewertung heißt ehrlich „Bearbeitung ohne Restfehler“ (sie stand fast immer bei 10/10, weil die Bearbeitung so lange nachregelt, bis keine Fehler übrig sind).

## 0.52.1 – 09.11.2026

### Behoben
- Asteroiden-Abgleich: Antwortet der JPL-Kleinkörperdienst zu langsam, gilt das nicht mehr als Fehler, sondern als „später erneut versuchen“; die Abfrage ist schlanker und wird beim nächsten Analyse-Lauf automatisch wiederholt. Bisherige Zeitlimit-Fehler werden dabei nachgeholt.

## 0.52.0 – 09.11.2026

### Geändert
- **Lizenz geändert:** AstroFlow steht ab dieser Version unter der PolyForm Noncommercial License 1.0.0 – der Quellcode bleibt offen, private und nicht-kommerzielle Nutzung ist frei. Die SkyTrace-Engine steht unter AGPL-3.0-or-later. Stände bis einschließlich 0.51.x wurden unter MIT veröffentlicht und bleiben für diese Stände MIT. Details: `LICENSE`, `NOTICE`, README.

## 0.51.6 – 09.11.2026

### Behoben
- SkyTrace: Eine automatische Analyse nach dem Stacken geht nicht mehr verloren, wenn die Engine fehlt, abstürzt oder der Server neu startet – sie wird nachgeholt.
- SkyTrace: „Anhalten“ beendet hängende Analysen notfalls hart; beim Beenden von AstroFlow bleiben keine Analyseprozesse zurück.
- SkyTrace: Kleinere Abstürze behoben (Adresssuche, Laufliste beim gleichzeitigen Löschen, leere Ergebnisordner, Statistik-Zwischenspeicher, Karte).

## 0.51.5 – 09.11.2026

### Behoben
- Sage-Chat: Als Beleg zählen nur Quellen, die tatsächlich abgerufen wurden; erfundene Quellenverweise werden entfernt.
- Sage: Die Statusabfrage kann nicht mehr sporadisch mit einem Serverfehler scheitern; Hintergrundrecherchen laufen nicht mehr doppelt.
- Sage-KI-Agent: Werkzeugaufrufe je Antwort sind begrenzt; Inhalte aus Katalogen und Fachartikeln gelten als Daten, nicht als Anweisungen.
- Kleinere Korrekturen (Chatverlauf bei Fehlern, Auftragsstatus, robustere Antwortverarbeitung).

## 0.51.4 – 09.11.2026

### Behoben
- Hochladen großer Rohbild-Mengen blockiert den Server nicht mehr; abgebrochene Uploads hinterlassen keine halben Dateien.
- Volle Platte oder zu wenig Arbeitsspeicher während der Analyse markiert gesunde Aufnahmen nicht mehr als „Lesefehler“ – der Auftrag pausiert stattdessen.
- Löschen eines Objekts kommt dem automatischen Neustart der Verarbeitung nicht mehr in die Quere.
- Zwischenstände des Stackings werden unter Windows bei kurz gesperrten Dateien erneut gespeichert statt mit Fehler abzubrechen.

## 0.51.3 – 09.11.2026

### Behoben
- „Heute Nacht“: Die eingebauten Messier- und Caldwell-Daten (Position, Helligkeit, Größe) stammen jetzt aus belegten Quellen statt aus einer ungeprüften Handtabelle – Positionen und Kennungen aus OpenNGC, Helligkeit und sichtbare Größe aus Wikipedia (Listen und Objektartikel). Mehrere falsche Werte sind dadurch korrigiert (z. B. lag C36 rund 4,5° neben der richtigen Position, einige Helligkeiten und Größen waren deutlich daneben). Empfehlungen und Rangfolge können sich deshalb leicht ändern.
- Die Katalogdaten liegen als eigene Datei unter CC-BY-SA 4.0 bei (Quellen und Versionen in `NOTICE`).

## 0.51.2 – 09.11.2026

### Behoben
- Fehlermeldungen in Bilder, SkyTrace und Sage zeigen nur noch verständliche deutsche Texte; technische Details landen im Server-Protokoll.
- Gespeicherte API-Schlüssel (Sage-Erzähl-KI, Vorlesen, KI-Prüfer/Tutor) gelten nur für die Anbieteradresse, für die sie eingegeben wurden. Wird die Adresse geändert, ist der Schlüssel neu einzugeben – die Oberfläche weist darauf hin.
- Sage-Enzyklopädie: Quellenlinks und Beschriftungen werden strenger geprüft.
- SkyTrace liefert aus Ergebnisordnern nur noch Bilder, Videos und Berichte aus.

## 0.51.1 – 09.11.2026

### Behoben
- Lizenzhinweise vervollständigt: `NOTICE` nennt jetzt auch Natural Earth (Weltumrisse), pystray (LGPL-3.0), die zur Laufzeit geladenen Kartenkacheln und Adresssuche sowie Erkennungsmodell und `ultralytics` (AGPL-3.0) samt Quellen.
- Das Windows-Paket enthält eine gesammelte `THIRD-PARTY-LICENSES.txt` mit den Lizenztexten aller mitgelieferten Python-Pakete; Installer und LIESMICH verweisen darauf.
- README und Komponentenliste sagen klar: Die SkyTrace-Erkennung steht unter AGPL-3.0, AstroFlow selbst bleibt MIT.

## 0.51.0 – 09.11.2026

### Behoben
- **Hauptordner durchsuchen:** Leere, abgebrochene oder kopflose FITS-Dateien (z. B. von unterbrochenen Stellina-Schreibvorgängen)
  werden nicht mehr bei jedem Suchlauf als „neu“ gemeldet. Sie erscheinen als Chip „n unlesbar“ (Tooltip mit den Dateinamen),
  werden nicht importiert und halten die Gruppe nicht mehr auf „teilweise“. Der Zustand heißt jetzt „teilweise importiert“,
  der Link zum Objekt „Objekt: …“.

## 0.50.1 – 09.11.2026

### Behoben
- **Sicherheit (Befunde der Codeanalyse):** Zwei ungenutzte Schnittstellen, die beliebige Ordner auf dem Rechner prüfen bzw.
  auflisten konnten, sind entfernt. Fehlermeldungen beim Bild-Import, bei der KI-Einschätzung des Bild-Tutors und bei den
  Objektnamen im Bild verraten keine internen Details (Pfade, Adressen, Programmmeldungen) mehr – stattdessen eine kurze deutsche
  Meldung, die Einzelheiten stehen im Server-Protokoll.
- Sage: Das Entfernen von Markdown (Vorschau, Vorlesen) und der Vergleich von Objektkennungen konnten bei bösartig gebauten
  Texten sehr langsam werden; beides arbeitet jetzt in linearer Zeit.
- Oberfläche: Objektkennungen in „Heute Nacht“ und Variantenangaben in der SkyTrace-Erde werden sauber maskiert; bei Sage-
  Vertonungen werden alle Trennzeichen der Stimmenangabe ersetzt, nicht nur das erste.

## 0.50.0 – 09.11.2026

### Neu
- **„Hauptordner durchsuchen“ zeigt das Zielobjekt neuer Beobachtungen:** Gehört eine noch ganz neue Gruppe zu einem Objekt,
  das es in AstroFlow schon gibt (z. B. eine zweite Nacht desselben Nebels), steht dort der Chip „ergänzt: <Objekt>“ mit Link.
  Vorhergesagt wird nach Objektname und Kamera wie beim Einlesen – ohne Plate-Solving, Kometen und Gruppen ohne Namen bekommen keins.

## 0.49.1 – 09.11.2026

### Behoben
- **Docker-Image mit SkyTrace-Engine** (`--build-arg SKYTRACE=1`): installiert jetzt wie die Komponente „SkyTrace-Engine“ erst PyTorch aus dem CPU-Index und
  dann `requirements-engine.txt`, statt des Windows-Lockfiles (`pywin32-ctypes`, festes `torch` …), das unter Linux nicht installierbar war. Das Lockfile ist entfernt.
- Interne Aufräumarbeit an der Oberfläche: alte Farbnamen (`--panel`, `--line`, `--grad` …) sind durch die Tokens des Designsystems ersetzt. Aussehen unverändert.

## 0.49.0 – 08.11.2026

### Neu
- **Satellitenspuren werden beim Stacken gezielt ausgeblendet** statt nur weggeclippt. AstroFlow sucht in jeder Aufnahme
  gerade Lichtspuren (Satelliten, Flugzeuge, Meteore) und lässt beim Stacken genau diese Pixel mit einem kleinen Saum weg; an
  diesen Stellen zählen die übrigen Aufnahmen. Bisher blieb eine Spur in kleinen Stapeln und bei wenigen Aufnahmen sichtbar
  (Demo mit 8 Aufnahmen: +42 ADU entlang der Spur, jetzt ±0,2). Ein gerader Nebelfaden, der in jeder Aufnahme steht, wird nicht
  ausgeblendet. Im Ergebnis steht, wie viele Aufnahmen und Pixel betroffen waren (`stats.trails`).

### Behoben
- Aufnahmen mit einer Satellitenspur wurden oft ganz verworfen („unscharf (Seeing/Fokus)“) oder bekamen das kleinste Gewicht:
  Punkte auf der Spur zählten als Sterne und verfälschten die Sterngröße. Die Spur wird jetzt vor der Sternerkennung ausgeblendet,
  solche Aufnahmen gehen normal in den Stack ein. Bereits analysierte Aufnahmen bleiben, wie sie sind (kein automatisches
  Neu-Analysieren); beim Stacken werden ihre Spuren trotzdem gesucht und ausgeblendet.

## 0.48.0 – 08.11.2026

### Neu
- **Verzerrungskorrektur beim Stacken** (standardmäßig an; Einstellungen → Bilder → „Verzerrungskorrektur beim Stacken“,
  je Objekt unter Optionen abweichend „An“/„Aus“, sonst „Wie global“): Wandert das Bildfeld
  zwischen den Aufnahmen über die Optik (z. B. Nachzentrieren bei Smart-Teleskopen), richtet AstroFlow jede Aufnahme zusätzlich
  mit einem Polynom 2. Ordnung aus allen erkannten Sternen aus. Das geschieht nur, wenn die Sterne das Bild bis in die Ecken
  abdecken und der Restfehler deutlich sinkt – sonst bleibt es beim bisherigen Verschieben und Drehen. Sterne am Bildrand werden
  dadurch runder. Wirkt auf neu gestackte Aufnahmen; bestehende Objekte werden nicht automatisch neu gestackt – passt ein Stack
  nicht zur aktuellen Einstellung, weisen die Optionen des Objekts auf „Komplett neu stacken“ hin. Die Bilddetails zeigen, wie viele
  Aufnahmen korrigiert wurden und wie stark der Restfehler sank. Auf der Grafikkarte und der CPU.

## 0.47.1 – 08.11.2026

### Behoben
- **Sage:** Schlug eine Bildbestimmung fehl und ließ sich die Upload- oder Vorschaudatei nicht löschen (z. B. gesperrt), blieb der Auftrag
  unter Umständen auf „läuft“ stehen. Aufgeräumt wird jetzt vor der Fehlermeldung, Löschfehler werden nur protokolliert.
- **Sage:** Beim gleichzeitigen Recherchieren eines Objekts (Hintergrund-Verknüpfung und eigener Auftrag) konnten Entfernungsmessungen
  kurzzeitig unvollständig erscheinen.

## 0.47.0 – 08.11.2026

### Neu
- **Das Bild entsteht aus dem Rauschen:** Während des Stackens zeigt die Live-Ansicht echte Zwischenstände des Stacks – am Anfang
  nach fast jeder Aufnahme (1, 2, 3, 4, 5, 6, 8 …), später seltener – und blendet sie nacheinander weich über. Weil die Helligkeitskurve
  über den ganzen Lauf gleich bleibt, sieht man das Rauschen tatsächlich sinken, Sterne und Nebel treten hervor. Unter dem Bild steht,
  aus wie vielen Aufnahmen der Stand besteht und wie viel vom Rauschen der ersten Aufnahme noch übrig ist (z. B. „Rauschen 28 %“). Nichts davon wird
  erfunden; das Stacken wird dadurch nicht spürbar langsamer.

## 0.46.2 – 08.11.2026

### Behoben
- **Versteckte Dateien und Ordner** (Name beginnt mit „.“, unter Windows Attribut „versteckt“) werden nicht mehr angezeigt
  oder eingelesen: „Hauptordner durchsuchen“, Ordnerdialog samt Suche, Eingangsordner und Upload. Auf Stellina-Platten
  erschienen sonst `.thumbnail`, `.webaxs_*` und `.webview` als vorgewählte „Fertige Bilder · neu“. Schon importierte
  Bilder bleiben unverändert.
- **Weniger Ladekreise:** Auf der Objektseite drehen sich während eines Auftrags nur noch die Auftragsanzeige oben und
  die Statuszeile unter dem Bild. Die Mitte zeigt einen ruhigen Platzhalter, „Läuft …“ ist statisch. Alle Kreisel
  drehen app-weit im selben Tempo.

## 0.46.1 – 08.11.2026

### Neu
- Einstellungen → Module & System: unauffällige Zeile „AstroFlow unterstützen“ mit Links zu GitHub Sponsors und Ko-fi; `.github/FUNDING.yml` und README-Abschnitt.

## 0.46.0 – 07.11.2026

### Neu
- **Heimnetz: Geräte koppeln per QR-Code.** Handy, Tablet oder ein anderer PC öffnen AstroFlow im Heimnetz nur noch, wenn sie
  einmal gekoppelt wurden: am Rechner unter **Einstellungen → Heimnetz** den QR-Code mit dem Gerät scannen (oder den Link dort
  eingeben). Das Gerät bleibt danach gekoppelt. Unter Einstellungen → Heimnetz stehen auch die gekoppelten Geräte (zum Entfernen),
  „Neuen Kopplungscode erzeugen“ und der Schalter „Im Heimnetz erreichbar“. Ein Kopplungscode gilt 15 Minuten und für ein Gerät.
  Ein noch nicht gekoppeltes Gerät sieht eine Seite mit genau diesem Hinweis.
- `python -m astroflow serve --lan` bzw. `ASTROFLOW_LAN=1` für `Start.bat`: auch im Heimnetz erreichbar (mit Kopplung).
- Einstellungen, die Programme starten oder den Rechner betreffen (Komponenten installieren/entfernen, Programmpfade für StarNet,
  GraXpert, ASTAP und SkyTrace, StarNet-ZIP, Heimnetz, Firewall, Datenordner, Beenden/Neustart), gehen nur noch am Rechner selbst;
  auf gekoppelten Geräten sind die Knöpfe ausgegraut („Nur am Rechner selbst möglich“).

### Behoben
- **`serve`, `Start.bat` und Docker sind standardmäßig nur vom eigenen Rechner erreichbar** (`127.0.0.1`, Docker
  `127.0.0.1:8080:8080`). Das Heimnetz ist eine bewusste Einstellung.
- Strengere Prüfung eingehender Anfragen: unbekannte Hostnamen werden abgewiesen, schreibende Anfragen brauchen immer die
  eigene Herkunft.
- Modelllisten der KI-Anbieter (KI-Prüfer, Sage) senden gespeicherte API-Schlüssel nur noch an die gespeicherte bzw. die feste
  Adresse des Anbieters; die Abfrage läuft jetzt per POST.
- ASTAP (Kommandozeile, Objektkatalog, Sterndatenbanken D05/D50) wird nur noch in der geprüften Fassung (SHA-256) und nur über
  https geladen. Hat ASTAP inzwischen eine neue Version veröffentlicht, bricht die Installation mit einem klaren Hinweis ab –
  dann AstroFlow aktualisieren oder ASTAP selbst installieren. Der Paketbau prüft das mitgelieferte Python ebenso.
- StarNet-ZIP: genauere Prüfung der Pfade beim Entpacken.
- Paket-Workflow (CI): nur Lesezugriff, Schreibrecht nur für den Release-Entwurf bei Versions-Tags.

**Wer AstroFlow bisher vom Handy aus genutzt hat (z. B. mit `Start.bat`):** Nach dem Update bleibt das Heimnetz eingeschaltet –
eine bestehende Installation übernimmt das bisherige Verhalten. Neu ist nur: am Handy erscheint einmal „Gerät koppeln“. Dann am PC
**Einstellungen → Heimnetz** öffnen, den QR-Code mit dem Handy scannen – fertig, das Handy bleibt gekoppelt. Wer das Heimnetz
nicht braucht, schaltet es dort aus (wirkt nach Stop.bat/Start.bat). Der installierte Starter behält seine Einstellung ohnehin.

## 0.45.6 – 07.11.2026

### Behoben
- Einstellungen: Eine beschädigte `settings.json` (z. B. von Hand bearbeitet, Komma vergessen) wird nie mehr überschrieben. Vorher ging beim nächsten Speichern alles außer dem geänderten Abschnitt verloren (Orte, Schlüssel, Modulauswahl …). Jetzt entsteht eine Kopie `settings.json.defekt-<Zeit>`, die App zeigt einen Hinweis, und Speichern meldet den Fehler, bis die Datei repariert ist. Kurz gesperrte Dateien (Windows) werden erneut gelesen; vor jedem Schreiben bleibt der letzte gute Stand als `settings.json.bak`.
- Upload: Einzeln hochgeladene Rohbilder mit gleichem Namen (z. B. Stellina `img-0001r.fits` aus zwei Beobachtungen am selben Tag) überschreiben sich nicht mehr. Jeder Upload bekommt einen eigenen Ordner, und eine vorhandene Datei wird nie ersetzt.
- Sage: Der Verlauf wird unter Windows nicht mehr sporadisch mit einem Fehler beendet, wenn die Oberfläche ihn gleichzeitig abfragt (Lesen und Schreiben unter derselben Sperre, kurze Wiederholung). Ein Lesefehler erscheint nicht mehr als leerer Verlauf.
- Speicher aufräumen: „Sicherungen“ zählt nur noch tatsächlich entfernte Einträge.

## 0.45.5 – 07.11.2026

### Behoben
- Einstellungen: Die Seite nutzt jetzt die normale Seitenbreite statt der schmalsten, und die Abschnitte stehen ab genug Platz in zwei gleich breiten Spalten (vorher lagen sie in einer ~21 rem schmalen Spalte, Texte brachen nach wenigen Wörtern um).
- Einstellungen: Alle Ein/Aus-Optionen (Bilder, Bild-Tutor, GraXpert, Speicher, Gaia, „Was dein Bild zeigt“, GPU) sind jetzt echte Schalter mit klarer Ein/Aus-Farbe, größerer Fläche und Fokusring statt eines winzigen Kästchens; die ganze Zeile ist klickbar. Der Schalter selbst ist größer und hebt sich im ausgeschalteten Zustand deutlicher ab.
- Gaia-Farbkalibrierung: Der Hilfetext nennt die tatsächlich abgefragten Dienste (GAVO, ARI Heidelberg, zuletzt ESA).

## 0.45.4 – 07.11.2026

### Behoben
- Sage: Mit `ASTROFLOW_SAGE_OFFLINE=1` (abgeschottete Installationen) fragt auch eine bereits laufende Recherche im Hintergrund
  keine Fachdienste (SIMBAD, arXiv …) mehr ab; die Einstellung galt bisher nur für neu gestartete Abfragen.

## 0.45.3 – 07.11.2026

### Entfernt
- **SkyTrace: OpenSky-Flugarchiv (Trino) entfernt.** Der Archivzugang wird praktisch nur Forschung und Institutionen freigegeben, für
  normale Nutzer war die Funktion wirkungslos. Weg sind das Formular „OpenSky verbinden“, die Option „Historische Flugpositionen
  abrufen“ und das Paket `trino`. Eigene Flugdaten (CSV oder URL unter „Eigene Archivdateien“) funktionieren weiter; das
  Erkennungsmodell (OpenSkyCam) und die Flugzeug-Erkennung über Bewegung sind nicht betroffen. Alte Einstellungen werden still ignoriert.

## 0.45.2 – 07.11.2026

### Behoben
- **Downloads überstehen Verbindungsabbrüche.** Bricht die Übertragung von ASTAP, Sterndatenbank oder GraXpert mitten
  drin ab (SourceForge-Spiegel trennen gelegentlich), versucht AstroFlow es bis zu sechsmal und setzt dort fort, wo es
  aufgehört hat. Bisher scheiterte die ASTAP-Installation in diesem Fall sofort, die Sterndatenbank setzte erst beim
  nächsten Klick fort.
- Ordnerdialog unter Linux und macOS: Im obersten Ordner „/“ fehlte die anklickbare Pfadleiste.
- Handy: Der Knopf „… für diese Nacht übernehmen“ (SkyTrace → Standorte) und die Budgetfelder in den Sage-Einstellungen
  ragten bei breiterer Schrift über den Rand; sie brechen jetzt um.

## 0.45.1 – 07.11.2026

### Behoben
- **3D-Erde, flache Karte:** Ein Satellit, dessen Bahn nahe der Datumsgrenze bzw. weit von der Kartenmitte entfernt lag, konnte samt
  Bodenspur an der falschen Stelle erscheinen (um eine ganze Erdbreite versetzt) und ließ sich dort nicht richtig anklicken. Er steht
  jetzt immer dort, wo auch die übrigen Marken der Karte liegen.

## 0.45.0 – 07.11.2026

### Neu
- **3D-Erde: Satelliten anklicken.** Bahnen und Treffer auf dem Globus und in der flachen Karte lassen sich anklicken bzw. antippen
  (große Trefferfläche, mit dem Finger noch größer). Beim Überfahren mit der Maus wird die Bahn hervorgehoben und ihr Name erscheint.
  Liegen mehrere Objekte an derselben Stelle (z. B. ein Starlink-Zug), erscheint eine kleine Auswahl – auch per Tastatur bedienbar.
- **Infokarte zum Satelliten:** Name, NORAD-Nummer, internationale Kennung, Art (Starlink, Raketenstufe, Trümmerteil …), Start und
  Herkunft (aus der lokalen SATCAT-Kopie), Bahn (Höhe beim Durchgang, Umlauf, Neigung), Zeitpunkt des Durchgangs, Winkelgeschwindigkeit,
  gemessene Helligkeit und wie sicher die Zuordnung ist (eindeutig, wahrscheinlich, mehrdeutig, unsicher, Alternative – mit Begründung).
  Dazu Verweise auf CelesTrak und N2YO (nur Links, es wird nichts abgefragt). Fehlt ein Wert, fehlt die Zeile – nichts wird geschätzt.
- **Ausschnitt deiner Aufnahme:** Die Karte zeigt die Spur im Trefferbild (gestreckt, Spur in der Mitte, zwischen zwei Linien markiert).
  Ein Klick darauf öffnet den Kandidaten im SkyTrace-Lauf. Ist kein Ausschnitt gespeichert, steht dort ein klarer Hinweis.
- **Flache Karte:** Satelliten erscheinen dort als Punkt unter dem Satelliten beim Durchgang mit gestrichelter Bodenspur (± 5 min).
- Fürs Handy bleibt die 3D-Antwort klein: Details und Ausschnitt (~50 KB) werden erst beim Anklicken geladen.

## 0.44.0 – 07.11.2026

### Neu
- **Vollständiger Windows-Installer mit Komponenten.** Eine Komponentenseite im Installer bietet mit Größenangabe und
  vorausgewählt an:
  - ASTAP + Sterndatenbank, D05 für Smart-Teleskope bzw. D50 für klassische Teleskope
  - **GraXpert 3.0.2**
  - GPU-Beschleunigung
  - SkyTrace-Analyse-Engine (OpenCV, PyTorch für den Prozessor)
  - Demo-Aufnahmen

  Nach der Installation lädt AstroFlow das Gewählte selbst im Hintergrund:
  - Der Fortschritt erscheint unter „Aufträge“.
  - Abgebrochene Downloads setzen fort.
  - Fehlt das Netz, startet AstroFlow trotzdem und bietet die Komponente später erneut an.
  - Die Demo kommt zuletzt, damit das erste Bild schon mit GraXpert entsteht.
- **Herkunft und Lizenzen:**
  - **GraXpert** (GPL-3) kommt als offizielles Release von GitHub, mit geprüfter Prüfsumme. Es wird ohne Administratorrechte und
    ohne eigene Windows-Installation in einen eigenen Ordner ausgepackt; AstroFlow findet es dort von selbst.
  - **ASTAP** und die Sterndatenbanken lädt AstroFlow wie bisher nur von der Originalquelle.
  - **StarNet** wird aus Lizenzgründen nie geladen (Link + ZIP-Import).
- **Einstellungen → Module & System → Komponenten:** zeigt je Werkzeug den Zustand (installiert/fehlt/Version), die erkannte
  Grafikkarte und Lizenz/Quelle, mit „Installieren“, „Reparieren“ und „Entfernen“. Dieselbe Liste steht im
  Einrichtungsassistenten unter „Extras“.
- **Deinstallation** fragt, ob auch GraXpert und ASTAP mit entfernt werden sollen. Nur von AstroFlow selbst Installiertes wird
  gelöscht, ein vorhandenes ASTAP bleibt. Bilder, Stacks und Einstellungen bleiben immer erhalten.
- **Update:** Das mitgelieferte Python wird vollständig ersetzt. GPU-Paket und SkyTrace-Engine liegen in einem eigenen Paketordner und
  bleiben erhalten; nach dem Update prüft AstroFlow sie nur und lädt nichts neu, solange die Python-Version gleich bleibt. Ein
  vorhandenes, normal installiertes GraXpert hat Vorrang und wird nie verändert.
- Fehlt die Microsoft-C++-Laufzeit, die PyTorch braucht, meldet AstroFlow das klar mit dem Weg zur Reparatur, statt die
  Spurenanalyse still abbrechen zu lassen. AstroFlow lädt sie zusammen mit der Engine; sie bleibt neben dem eigenen Python
  von AstroFlow, ohne Administratorrechte.
- **Symbol im Infobereich** (Taskleiste unten rechts):
  - **Menü:** „AstroFlow öffnen“ (auch per Doppelklick), „Aufträge“, „Aufträge anhalten/fortsetzen“, „Benachrichtigung, wenn ein
    Bild fertig ist“, „Beim Anmelden starten“, „Beenden“.
  - **Anzeige:** Ein oranger Punkt zeigt, dass gerechnet wird; der Tooltip nennt den laufenden Auftrag.
  - **Beenden** fragt bei laufendem Auftrag nach; der Auftrag wird später fortgesetzt. Mit AstroFlow endet auch das Symbol.
  - Abschaltbar mit `ASTROFLOW_NO_TRAY=1`.
- Befehl `astroflow components status | install NAME | remove NAME` für Skripte.

## 0.43.5 – 07.11.2026

### Behoben
- **3D-Erde: Die Heatmap der Standortsuche verdeckte die Karte und ließ sich nicht bequem abschalten.** Sie ist jetzt
  deutlich durchsichtiger (heißester Bereich standardmäßig 40 % Deckkraft, schwache Zellen fast durchsichtig), sodass
  Straßen, Ortsnamen und Marken darunter lesbar bleiben – auf dem Globus und auf der flachen Karte gleich.
- **Heatmap ein-/ausblenden direkt dort, wo sie erscheint:** Knopf „Ausblenden“ an der Legende unten links und
  „Heatmap ausblenden/einblenden“ in der Karte der Nacht (neben „Heatmap neu berechnen“); ausgeblendet verschwindet auch
  die Legende. Unter „Ebenen“ gibt es zusätzlich einen Regler für die Deckkraft. Ein/Aus und Deckkraft werden gemerkt.
- **3D-Erde, flache Karte: Die Leiste „Erdbild / Straßenkarte / Gelände“ sitzt jetzt auf derselben Höhe wie die Knöpfe oben rechts**
  (vorher etwas tiefer). Der Hinweis „Nachtsicht“ rückt in der flachen Karte darunter. Auf dem Handy bleibt die Leiste unter den
  Knöpfen; Legende und Maßstab überlappen dort nicht mehr.

## 0.43.4 – 07.11.2026

### Behoben
- **Vergleich meldete einen hellen, bekannten Stern als „neu“, wenn er auf der Referenz im Licht eines sehr hellen
  Nachbarn lag.** Beispiel Flammennebel (NGC 2024): ζ Ori C (≈ 9 mag) liegt knapp eine Bogenminute neben Alnitak. Auf der
  Fotoplatte der Durchmusterung (DSS2 rot, 1988) ist Alnitak eine riesige gesättigte Scheibe mit Spikes – die Platte konnte
  dort gar keinen weiteren Stern zeigen. AstroFlow erkennt solche gesättigten bzw. überstrahlten Flächen jetzt in beiden
  Bildern und meldet darin weder „neu“ noch „verschwunden“ („im Licht heller Sterne verworfen“).
- Die Grenzgröße der Referenz gilt jetzt **örtlich**: Im Halo eines hellen Sterns oder in hellem Nebel ist sie schlechter
  als im Mittel des Bilds, und das wird bei „neu“/„verschwunden“ berücksichtigt.
- Liegt an einer „neuen“ Stelle ein bekannter Gaia-Stern, den die Referenz nach ihrer Grenzgröße hätte zeigen müssen, gilt er
  als „von der Referenz nicht erfasst“ statt neu – außer SIMBAD kennt ihn als veränderlich. Echte neue Quellen (Nova,
  Supernova) ohne Katalogstern werden weiter gemeldet. Bestehende Vergleiche bitte mit „Erneut vergleichen“ auffrischen.

## 0.43.3 – 07.11.2026

### Behoben
- **Umschaltknöpfe zeigen jetzt, ob sie an sind.** „Im Bild markieren“ (Tiefe) und „Details“ sahen eingeschaltet genauso aus
  wie ausgeschaltet – der Glas-Stil überdeckte die Markierung. Eingeschaltet tragen sie jetzt einen Akzentrahmen, eine
  getönte Fläche und ein farbiges Symbol, in allen Darstellungsstilen.
- **Asteroiden-Marken verdecken das Bild nicht mehr.** Bei Feldern mit vielen Kleinkörpern (M16: rund 50) lagen die
  Namen übereinander auf dem Foto. Statt des Knopfs gibt es eine Auswahl „Aus / Nachgewiesen / Alle“: Standard sind nur
  die in deinen Einzelbildern nachgewiesenen Asteroiden mit Kreis, Bahn und Namen; „Alle“ zeigt die übrigen laut JPL im
  Feld liegenden Körper als kleine, gedämpfte Punkte ohne Namen (die stehen in der Tabelle). Namen überlappen sich nie –
  passt einer weder rechts noch links, bleibt nur der Kreis.

## 0.43.2 – 07.11.2026

### Behoben
- **Asteroiden-Suche scheiterte an „Dienst antwortet gerade zu langsam“.** Die Asteroiden-Abfrage bei JPL lief mit dem
  genauen zweiten Durchgang, und der brauchte für ein Feld von 1° gut zwei Minuten – länger als das Zeitlimit von 60–90 s.
  Die Abfrage scheiterte also fast immer, nicht nur „gerade“. Asteroiden werden jetzt im schnellen ersten Durchgang
  abgefragt (rund 20 s); die Kandidaten, die in deinen Einzelbildern gesucht werden, rechnet AstroFlow danach einzeln bei
  JPL Horizons genau nach (wie im Kometenmodus, nur Name und Zeit werden gesendet). Ist Horizons nicht erreichbar, wird mit
  größerem Suchkreis gesucht und die Bahn als „genähert“ gekennzeichnet. Kometen bleiben bei der genauen Abfrage (wenige Sekunden).
  Das gilt auch für den Kleinplaneten-Abgleich im Vergleich.
- Ist der JPL-Dienst sehr langsam oder nicht erreichbar, sagt die Meldung das jetzt genau so, und AstroFlow fragt eine halbe
  Stunde lang nicht erneut – „Alles analysieren“ wartet damit nicht bei jedem Bild wieder auf das Zeitlimit.

## 0.43.1 – 07.11.2026

### Behoben
- **Vergleich: keine falschen „verschwunden“-Meldungen mehr bei kurzen Aufnahmen.** Ein Bild mit nur wenigen Sekunden
  Gesamtbelichtung meldete gegen eine tiefere Referenz (eigene Aufnahme oder Himmelsdurchmusterung) viele Sterne als
  „verschwunden“, die es mit seiner kurzen Belichtung gar nicht zeigen konnte (Beispiel M104, 4 × 10 s gegen DSS: 25 Fehlalarme).
  Ursache: Die Helligkeitsangleichung stützte sich bei so kurzen Stacks auf wenige Sterne und lag gegen die Fotoplatte um ein
  Vielfaches daneben. Jetzt bestimmt der Vergleich für **beide Bilder die Grenzgröße** – aus den Gaia-Sternen im Bild, sonst aus
  der gespeicherten Tiefenmessung oder anderen Bildern derselben Kamera – und meldet „verschwunden“ bzw. „neu“ nur, wenn die
  Quelle mindestens 1 mag (gegen die Durchmusterung 1,5 mag) heller ist als die Grenze des Bilds, in dem sie fehlt. Der Abschnitt
  „Veränderungen“ zeigt die Grenzgröße und Belichtung beider Bilder und wie viele Stellen unter der Grenze verworfen wurden.
  Bisherige Vergleiche gelten als veraltet und werden beim nächsten Vergleich neu berechnet.

## 0.43.0 – 07.11.2026

### Neu
- **Gerätediagnose: Nachführung, Fokus und Bildfeld** (Wunsch 17). Neuer Abschnitt **„Dein Gerät“** im Reiter Analyse jedes Objekts –
  berechnet nur aus gespeicherten Daten, Rohbilder sind nicht nötig, kein Netz:
  - **Nachführung:** Aus der Lage jeder Aufnahme zum Referenzbild misst AstroFlow, wie schnell das Bild zwischen zwei Nachzentrierungen
    driftet, wie stark es während einer Belichtung verschmiert (im Verhältnis zur Sterngröße), wie unruhig es läuft und ob sich das
    Bildfeld dreht. Bei langen, ungestörten Abschnitten (klassische Montierungen) wird ein periodischer Nachführfehler erkannt.
    Gruppen schlagartig unscharfer oder verzogener Aufnahmen bei sichtbaren Sternen erscheinen als „Stöße oder Böen“ mit Uhrzeit.
  - **Fokus:** Sterngröße über die Nacht, der Einfluss der Luftmasse wird herausgerechnet (mit Standort). Eine Fokusdrift wird nur
    gemeldet, wenn sie mit und ohne diese Korrektur gleich ausfällt. Die Sensortemperatur (Stellina: `TEMP` im FITS-Kopf, ältere
    Aufnahmen werden – wo erreichbar – nachgelesen) und das automatische Nachfokussieren der Stellina (Ordner `02-images-adjust-focus`)
    erscheinen im Diagramm.
  - **Bildfeld:** Schärfekarte aus dem Master-Stack – einseitiger Schärfeabfall (Verkippung des Sensors) und größere Sterne am Rand
    (Bildfeldwölbung), mit Messunsicherheit; neu analysierte Aufnahmen tragen zusätzlich eine eigene 3×3-Karte zur Bestätigung.
  - **Über alle Nächte:** Verlauf je Gerät (Sterngröße, Verschmieren, Schärfeabfall, Drift) mit Hinweis, ob es schlechter wird.
- Der **Tutor** nennt die Ergebnisse als Befunde mit vorsichtigen, gerätebezogenen Tipps (z. B. Drift während der Belichtung,
  Fokus wanderte, Schärfe fällt zu einer Seite ab).
- **Analyse-Dashboard:** neue Auswertung „Gerät“ in „Alles analysieren“ (lokal), eigene Zeile in „Was schon berechnet ist“,
  Status-Punkt je Objekt und Abschnitt „Gerätediagnose“ (je Gerät eine Kennzahlenleiste und drei Verläufe in einer Reihe). Die Diagnose läuft nach jedem Entwickeln automatisch und beim ersten Öffnen nach.

## 0.42.0 – 07.11.2026

### Neu
- **Asteroiden in deinen Bildern.** Im Reiter **Analyse** jedes Objekts zeigt der neue Abschnitt „Asteroiden“, welche bekannten
  Kleinplaneten (und Kometen) laut JPL während deiner Aufnahmen im Bildfeld lagen – und welche du wirklich erwischt hast:
  „Du hast 9 Asteroiden fotografiert, der schwächste mit 16,2 mag“. Nachgewiesen wird in den Einzelbildern: AstroFlow mittelt
  alle Aufnahmen entlang der vorhergesagten Bahn (der Stack zeigt Asteroiden meist gar nicht – sie werden als Ausreißer
  weggerechnet). Gezählt wird nur, was dabei als Punkt erscheint, mit gemessener Helligkeit (Gaia-Nullpunkt). Je Asteroid:
  Name, gemessene und vorhergesagte Helligkeit, Bewegung in ″/h und der gemittelte Ausschnitt; im Bild markiert mit
  Bahnstrich (abschaltbar). Sind die Rohbilder schon gelöscht, steht dort „im Feld, nicht nachgewiesen“.
  An JPL gehen nur Himmelskoordinaten und Zeit – nie dein Standort (geozentrische Abfrage).
- **Analyse-Dashboard:** neue Kennzahl „Asteroiden“ in der Leiste, Rekord „Schwächster Asteroid“, Spalte in „Was schon berechnet ist“
  und eine kompakte Liste aller nachgewiesenen Asteroiden (erst 8 Zeilen, „Alle anzeigen“); „Alles analysieren“ kann die Suche für alle gelösten Objekte nacheinander ausführen.
- **Sage:** neue Erfolge „Kleinplanetenjäger“ (erster Asteroid) und „Asteroidengürtel“ (10 verschiedene).

## 0.41.1 – 07.11.2026

### Behoben
- SkyTrace-Statistik: Beim schnellen Wechsel zwischen Ansichten trat ein Skriptfehler im Abschnitt „Satelliten am Himmel“ auf.

## 0.41.0 – 07.11.2026

### Neu
- **HR-Diagramm von Sternhaufen.** Im Reiter **Analyse** von Sternhaufen (offen und kugelförmig, auch M45) steht jetzt das
  Farben-Helligkeits-Diagramm des Haufens – aus deinem eigenen Bild: Farbe und Helligkeit jedes Sterns werden im linearen Stack
  gemessen und an Gaia geeicht, Gaias eigene Werte liegen grau dahinter. Welche Sterne zum Haufen gehören, verraten Gaias
  Parallaxen und Eigenbewegungen (die Mitglieder ziehen gemeinsam über den Himmel). Markiert sind die Hauptreihe und der
  Abknickpunkt; daraus folgen die Entfernung (aus der Parallaxe), die Rötung durch Staub und grob das Alter – mit Spanne und
  Gegenprobe gegen Gaias Werte, bei Kugelsternhaufen ohne eigene Altersschätzung. Ein Klick auf einen Stern zeigt ihn im Bild,
  „Was zeigt das Diagramm?“ erklärt es für Einsteiger. Gemessen wird nach dem Entwickeln automatisch (wie die Tiefe) oder per
  „Jetzt messen“; in **Bilder → Analyse** ist das HR-Diagramm eine weitere Zeile der Status-Matrix (nur bei Sternhaufen; andere Objekte „entfallen“).
- Die Gaia-Abfrage für Tiefe und HR-Diagramm enthält jetzt Parallaxenfehler und Eigenbewegung. Vorhandene Zwischenspeicher
  bleiben für die Tiefe gültig; das HR-Diagramm fragt das Feld einmal neu ab.

## 0.40.0 – 07.11.2026

### Neu
- **SkyTrace-Statistik: „Satelliten am Himmel“.** Unter der Statistik steht jetzt, wie viele Satelliten pro Stunde Belichtung durchs Bild laufen –
  je Standort, nach Jahren oder Monaten, getrennt nach Starlink, OneWeb und übrigen („wie füllt sich der Himmel“). Gezählt wird nur Nachtzeit
  (Sonne unter −12°) und nur nutzbare Belichtung; Dämmerungsaufnahmen zählen weder als Zeit noch als Spur.
- **Helligkeit der Satellitenspuren in mag.** Aus den gespeicherten Spurprofilen und der Durchgangszeit der zugeordneten Bahn rechnet SkyTrace den
  Fluss und eicht ihn mit dem Nullpunkt der Nacht aus den Gaia-geeichten Stacks des Bilder-Moduls (sonst Gerätewert, sonst ein Richtwert für
  Stellina – dann als Schätzung gekennzeichnet). Die Statistik zeigt die Verteilung (Median, Histogramm) und die hellste Spur. Alte Läufe
  werden ohne Neuanalyse ausgewertet; Starlink liegt an den eigenen Läufen im Median bei etwa 7 mag.

## 0.39.0 – 07.11.2026

### Neu
- **Saubere Nächte** (Himmelsqualität, `#/himmel`): wo und wann der Himmel am dunkelsten, ruhigsten und klarsten war. Ranglisten
  „Gesamt“, „Dunkelster Himmel“, „Schärfstes Seeing“ und „Beste Durchsicht“ mit Datum, Wochentag, Ort, Bortle, bestem Abschnitt der Nacht
  (Uhrzeit) und verlinkten Objekten; dazu bester Ort, dunkelste Nacht, bester Monat und eine Monats-Heatmap je Ort. Dunkelheit ist die
  Hauptwertung (Gesamtwertung 60 % Dunkelheit, 20 % Seeing, 20 % Durchsicht); Nächte mit unsicherem Wert (ab ±0,35 mag) stehen getrennt.
  Ausgewertet aus den vorhandenen Messungen, nichts wird neu berechnet.

## 0.38.3 – 07.11.2026

### Behoben
- **Analyse-Dashboard dichter.** **Bilder → Analyse** zeigt dieselben Inhalte auf rund 40 % weniger Höhe (1440 px: 4 090 → 2 500 px):
  Kennzahlen als eine Leiste statt sieben Kacheln (die Rekordwerte stehen nur noch unter „Rekorde“, dafür erfasste Sterne und
  Galaxien), „Was schon berechnet ist“ als Tabelle mit Balken je Art statt großer Ringe, Rekorde dreispaltig, Verläufe, Rangliste,
  Beste Nächte, Bildqualität und Tutor-Befunde in Dreierreihen mit gleich hohen Kästen, Rangliste und Nächte einzeilig,
  Veränderungen neben den Katalogen (erst 8 Zeilen, „Alle anzeigen“ klappt den Rest auf), kleinere Katalogfelder und engere
  Tabellenzeilen. Filter, „Alles analysieren“, 3D-Wolke, Sprung zur Bildstelle und Animationen bleiben unverändert.

## 0.38.2 – 07.11.2026

### Behoben
- **Veränderungsanalyse meldet keine Hotpixel mehr.** In älteren Stacks (vor 0.31.2, nicht neu entwickelt) stehen Gruppen
  roter bzw. grüner Hotpixel-Punkte. Der Vergleich arbeitet auf dem linearen Stack, mittelt die Farben und gleicht die Schärfe an –
  dadurch sahen diese Punkte wie Sterne aus und erschienen als „neu“, „schwächer“ oder „verschwunden“. Jetzt erkennt der Vergleich
  sie wie das Neu-Entwickeln (nur ein Farbkanal, schärfer als ein Stern) in beiden Bildern, entfernt sie vorher und verwirft
  einzelne Stellen dort. In der Arbeitsinstanz waren 3 der 5 bisherigen Meldungen solche Punkte, die echten Veränderlichen bleiben.
  Kein Neu-Stacken und kein Neu-Entwickeln nötig: Bisherige Vergleiche gelten als veraltet und lassen sich unter
  **Bilder → Analyse** („Vergleich“, Umfang „Fehlende und veraltete“) oder auf der Objektseite neu rechnen.
- Die Tiefenmessung zählt einen Hotpixel-Punkt an einer Katalogposition nicht mehr als erfassten Stern bzw. sichtbare Galaxie.
  Bisherige Messungen waren davon nicht betroffen und bleiben gültig.

## 0.38.1 – 06.11.2026
### Behoben
- 3D-Erde: Das Mausrad scrollt über der Seitenleiste (Nachtliste, Ebenen) wieder die Leiste, statt die Karte zu zoomen.
- 3D-Erde: Scrollleiste der Nachtliste und die Knöpfe Erdbild/Straßenkarte/Gelände sind über der hellen Karte gut sichtbar.

## 0.38.0 – 07.11.2026

### Neu
- **SkyTrace: Alternative aus der Ortsliste zum zurückgerechneten Ort.** Liegt ein neu zurückgerechneter Punkt nahe an einem Ort der Liste
  (bis 2 km bzw. 5-fache Unsicherheit) und passt dieser Ort streng fast genauso gut (gleich viele eindeutige Spuren oder eine weniger, Querablage
  passend zum Abstand), zeigen „Standorte aller Nächte“ und die Detailkarte der 3D-Erde ihn als **Alternative**, etwa „Alternative: Ferienhaus –
  372 m entfernt · 3/3 · quer 113″“. Dazu zwei Knöpfe:
  - **… für diese Nacht übernehmen**: ordnet die Nacht dem bestehenden Ort zu.
  - **… hierher verschieben**: korrigiert die Koordinaten des Orts auf den zurückgerechneten Punkt. Vorher nennt ein Dialog, wo der Ort sonst gilt
    (Standard-Ort, Zeiträume, weitere Nächte der Suche). Danach werden alle Analysen mit geändertem Ort neu abgeglichen.
- Auf den Karten verbindet eine gelbe, gestrichelte Linie Vorschlag und Alternative, mit Abstand beschriftet.
- Der Grund steht jetzt dabei: „Der zurückgerechnete Punkt liegt 372 m neben „…“ (Grenze für automatische Zuordnung 300 m).“
- Funktioniert auch für schon vorhandene Suchergebnisse, ohne neue Suche.

## 0.37.1 – 06.11.2026

### Behoben
- **Bilder: rote und grüne Hotpixel-Punkte auch in bestehenden Bildern entfernen – ohne Neu-Stacken.** Bei vielen Objekten
  (z. B. M16) sind die Rohbilder nach dem Stacken gelöscht, „Komplett neu stacken“ ist dort gesperrt. „Neu entwickeln“ (bzw.
  Galerie „Alle neu entwickeln“) sucht die Punktgruppen jetzt direkt im gespeicherten Stack und ersetzt sie durch die Umgebung:
  nur scharfe Punkte in einem einzigen Farbkanal, schärfer als die Sterne, in Gruppen – Sterne, auch rote, Nebel und helle
  Sternhöfe bleiben unberührt. Der Stack selbst wird nicht verändert. Im Menü „Mehr“ steht bei betroffenen Stellina-Objekten
  „Neu entwickeln – entfernt Hotpixel-Punkte“. Nichts wird automatisch neu entwickelt.

## 0.37.0 – 06.11.2026

### Neu
- **SkyTrace 3D-Erde: flache Karte beim Hineinzoomen** – wie bei Google Maps wird der Globus nah heran (unter etwa 450 km Höhe) zur ebenen
  Karte und beim Herauszoomen wieder zur Kugel, ohne Sprung: der Ort unter dem Mauszeiger bleibt stehen. Knopf **Karte/Globus** wechselt auch direkt.
- In der Karte verschiebt man 1:1 mit Maus oder Finger, Mausrad und zwei Finger zoomen um den Zeiger – ohne Nachlauf. Heatmap (fein im 1-km-Raster,
  scharf mit Legende), Orte, Ort je Nacht, Vorschläge mit Ellipse, Grenzen und Tag/Nacht samt Nachtsicht sind dort ebenso zu sehen; Antippen
  öffnet die Karte der Nacht. Unten stehen Maßstab und die Koordinaten unter dem Zeiger (0,01°). **Straßenkarte**/**Gelände** laden
  Kartenkacheln nur auf Knopfdruck – jetzt scharf in der zur Bildschirmauflösung passenden Zoomstufe (auch auf hochauflösenden Displays),
  beim Zoomen und Verschieben nachgeladen; bis die feinen da sind, steht die gröbere Stufe als Platzhalter.
- Satellitenbahnen zeigt die flache Karte nicht (Bahnen im Raum ergäben dort nur verzerrte Linien), wohl aber, wo das Teleskop stand.
- Nächte, Analysen, Ebenen und Nachtsicht liegen jetzt als einklappbares Panel in der Karte, die damit die ganze Breite nutzt
  (auf dem Handy weiter unter der Karte). Der Erklärtext über der Karte ist einem **?**-Knopf neben der Überschrift gewichen, der
  kurz erklärt, was die 3D-Erde zeigt und wie man sie bedient.

### Behoben
- Auf dem Globus dreht Ziehen jetzt genau: der angefasste Punkt bleibt unter dem Zeiger, ohne Nachlauf, und das Mausrad zoomt zum Zeiger hin –
  vorher drehte die Erde nah heran zu schnell und ungenau. Mausrad über einem Ortsschild zoomt jetzt ebenfalls.
- Kartenkacheln waren stark vergrößert und verwaschen (eine grobe Zoomstufe wurde über die ganze Fläche gestreckt).

## 0.36.0 – 06.11.2026

### Neu
- **Analyse über alle Objekte** (Bilder → Analyse, `#/analyse`): ein Dashboard für die ganze Bibliothek mit hochzählenden Kennzahlen
  (Objekte, Nächte, Belichtung, tiefste Grenzgröße, fernstes Objekt, dunkelster Himmel, Veränderungen), Rekorden, „Dein Universum“
  (logarithmische Entfernungsskala der fernsten Sterne, Hauptobjekte und Galaxien je Bild; auf Knopfdruck als 3D-Wolke aller gemessenen
  Punkte in ihren echten Himmelsrichtungen), Grenzgröße und Himmelshelligkeit über die Zeit, besten Nächten, Verteilung der Bildqualität,
  häufigsten Tutor-Befunden, Veränderungen und Entdeckungen (Veränderliche, Kleinplaneten), Messier-/Caldwell-Fortschritt, einer Rangliste
  „Was am meisten gebracht hat“ (Grenzgröße auf 1 h Belichtung umgerechnet) und einer sortierbaren Tabelle mit dem Stand jeder Auswertung.
  Filter nach Objekt, Gerät, Jahr und Nacht. Nur gespeicherte Messwerte – Fehlendes steht als „noch nicht berechnet“ da.
- **Alles analysieren:** Tiefe, Vergleich, Himmelsqualität und Tutor für alle (oder die gefilterten) Objekte nachrechnen – nur fehlende
  und veraltete, auch fehlgeschlagene oder alles neu. Läuft im Hintergrund nacheinander (Online-Abfragen nie gleichzeitig, kurze Pause
  dazwischen), Fortschritt je Art auf der Seite und unter Aktivität, anhalten, fortsetzen und abbrechen jederzeit.
- Fehlende Voraussetzungen werden je Objekt genannt und lassen sich beheben: „Neu entwickeln – löst den Stack“ für nicht gelöste Bilder,
  „Gaia-Abgleich einschalten“.
- Klick auf eine Kennzahl, einen Rekord, einen Punkt oder eine Veränderung öffnet den Reiter Analyse des Objekts und fährt die Stelle im Bild an.
## 0.35.0 – 06.11.2026

### Neu
- **SkyTrace: 3D-Erde** – eine zentrale Ansicht statt zwei (Navigation „3D-Erde“). Oben in der Seitenleiste wechselt man zwischen
  **Nächte & Standorte** (`#/skytrace/erde`) und **Analysen** (`#/skytrace/3d`, die bisherige 3D-Ansicht: Laufliste, Teleskopweg, Treffer,
  Zeitleiste, Kameraansichten Erde/Teleskop/Durchgang/Folgen) – auf demselben Globus, mit Kamerafahrt und zurückdrehender Erde.
  Heatmap, Orte, Grenzen, Tag/Nacht und Nachtsicht gibt es auch bei einer Analyse (für die Nacht des Laufs).
  Der Lauf-Reiter „3D“ zeigt dieselbe Ansicht für seinen Lauf. Alte Links bleiben gültig.
- Der Globus zeigt Orte der Liste,
  den Ort je Nacht, die **Heatmap der Standortsuche**, Vorschläge mit Unsicherheitsellipse, Satellitenbahnen und Teleskop-Blickrichtung
  der Nacht, Grenzen/Küsten und die Tag/Nacht-Grenze zur Aufnahmezeit. Jede Ebene lässt sich einzeln weich ein- und ausblenden.
- Nächte als Liste und Regler (auch „Alle Nächte“, Pfeiltasten): Der Globus dreht sich zur gewählten Nacht und zoomt auf die Region,
  die Heatmap baut sich von den hellsten Stellen her auf. Beim Heranzoomen erscheint das feine 1-km-Raster.
- **Nachtsicht:** Liegt, was gezeigt wird, auf der Nachtseite, hellt sich die Nachtseite in ein gedämpftes Blaugrün mit hellen Umrissen auf
  (Auto/An/Aus).
- Antippen einer Nacht oder eines Vorschlags öffnet eine Karte mit **Übernehmen**, „Heatmap berechnen“ und Links zum Lauf und zur 3D-Ansicht.
  In „Standorte aller Nächte“ führt **Auf der Erde zeigen** je Nacht dorthin.
- Kartenkacheln (OpenStreetMap) nur auf Knopfdruck und erst bei starkem Zoom („Karte laden“), sonst ohne Netz.

## 0.34.0 – 06.11.2026

### Neu
- **SkyTrace: Karte und Heatmap je Nacht** unter „Standorte aller Nächte“. Jede Nacht hat jetzt den Knopf **Karte** – auch bei
  Vorschlägen aus der Ortsliste, bei Rückrechnungen und bei „Kein Ort passt“. Die Karte zeigt die Orte der Liste, den bisherigen
  Ort und den Vorschlag mit seiner Unsicherheit. Lief die Suche ohne Vorwissen, kommt eine **Heatmap** dazu: hell sind die Stellen,
  an denen sich viele verschiedene Satellitenspuren der Nacht treffen. „Übersicht“ zeigt das ganze Suchgebiet (20-km-Zellen),
  „Nah“ die Umgebung des gefundenen Orts (± 30 km, 1-km-Raster). Passte ein Listenort und die Suche lief deshalb nicht, holt
  **Heatmap berechnen** sie für diese eine Nacht nach (lokal, etwa 10–60 s, ändert keinen Vorschlag).
- Die Karte entsteht ohne Netz (Umrisse); „Straßenkarte“ bzw. „Gelände“ lädt auf Knopfdruck Kacheln von OpenStreetMap/OpenTopoMap.
- Oben in der Ansicht steht jetzt, wie viele Vorschläge noch nicht übernommen sind, mit **Alle übernehmen**.

## 0.33.0 – 06.11.2026

### Neu
- **Einfache Installation unter Windows.** Ein Installer (`AstroFlow-Setup-<Version>.exe`) und ein portables ZIP bringen ein eigenes
  Python samt allen Paketen mit – es muss nichts weiter installiert werden, keine Kommandozeile, keine Administratorrechte.
  Startmenü „AstroFlow“ startet den Server im Hintergrund und öffnet den Browser, „AstroFlow beenden“ hält ihn an; optional
  Desktop-Verknüpfung und Start beim Anmelden. Deinstallation über Windows → Apps, die Daten bleiben erhalten. Gebaut werden
  beide Pakete per GitHub Actions bei jedem Versions-Tag (Release-Entwurf), geprüft in sauberer Umgebung ohne Python.
- **Einrichtungsassistent beim ersten Start** (auch später unter Einstellungen → Module & System): Datenordner (Standard
  `%USERPROFILE%\AstroFlow` bzw. `~/AstroFlow`, mit freiem Speicher je Laufwerk und Warnung bei OneDrive/Dropbox), Teleskop,
  Standort, **ASTAP + Sterndatenbank auf Knopfdruck** (D05 für Smart-Teleskope ~100 MB, D50 ~900 MB, direkt von der
  Originalquelle; vorhandenes ASTAP wird erkannt), **Demo fürs erste Bild** (künstliche Aufnahmeserie, nach rund einer halben
  Minute fertig), GPU-Beschleunigung per Knopf, Hinweise zu GraXpert und StarNet, Heimnetz-Freigabe.
- **Hinweis auf neue Versionen:** höchstens einmal am Tag eine anonyme Anfrage an GitHub, abschaltbar; einmaliger Hinweis je Version.
- Einstellungen → Module & System: **AstroFlow beenden** und (bei Start über den Starter) **Neu starten**.
- `astroflow` als Befehl: `pip install .` bzw. `uv tool install` aus dem Repo, danach startet `astroflow` den Server und öffnet den
  Browser, `astroflow stop` beendet ihn. Bisherige Wege (`Start.bat`, `python -m astroflow serve --data …`) bleiben unverändert.

### Behoben
- Ohne installierte SkyTrace-Analyse-Engine meldete die automatische Spurenanalyse nach jedem Stack je Nacht einen Fehler.
  Sie überspringt diese Nächte jetzt still.

## 0.32.0 – 06.11.2026

### Neu
- **SkyTrace: Standort ohne Vorwissen zurückrechnen.** Stand das Teleskop in einer Nacht weit weg von jedem Ort der Ortsliste (etwa im
  Urlaub), fand der Satellitenabgleich bisher nichts – auch die Suche mit Spielraum reichte nur ≤ 20 km um die bekannten Orte.
  Unter SkyTrace → **Standorte aller Nächte** gibt es jetzt die Auswahl **Ohne Vorwissen** (aus / ± 500 / ± 1500 / ± 3000 km um die
  Listenorte, Standard ± 1500 km). Passt kein Listenort, rechnet SkyTrace aus jeder Spur und jeder Satellitenbahn des lokalen Archivs
  zurück, von welchen Bodenpunkten aus der Satellit genau dort am Himmel stand, sucht den Ort, an dem sich Spuren verschiedener
  Satelliten treffen (Uhrversatz bis ± 20 min gleich mit), und prüft ihn danach streng nach. Vorschlag „Unbekannter Ort
  zurückgerechnet“ mit gerundeten Koordinaten, Unsicherheit, Zahl der Spuren und Umrisskarte (Küsten, Ländergrenzen – ohne Netz);
  **Karte laden** zeigt auf Knopfdruck eine genaue Straßen- oder Geländekarte (OpenStreetMap/OpenTopoMap); nur deutlich über
  dem Zufall. Liegt der Ort ≤ 2 km neben einem Listenort, wird dieser vorgeschlagen. „Übernehmen“ legt Ort und Zuordnung der Nacht an
  und gleicht neu ab – nie automatisch. Ergibt der neue Ort, dass die Uhr richtig ging, entfällt ein am falschen Ort gefundener Uhrversatz.
- Geprüft an einer echten Urlaubswoche (Ort rund 250 km neben jedem Listenort): Ort in 3 von 4 Nächten auf 0,1–0,7 km gefunden,
  8–26 Spuren je Nacht eindeutig zugeordnet (vorher 0–1); in Kontrollnächten zu Hause kein Vorschlag, die Suche läuft dort gar nicht; die Kamera-Uhr ging dort richtig (−8…+1 s) – der früher vorgeschlagene Versatz von −639 s
  für den 01.08.2022 kam vom falschen Ort.

## 0.31.4 – 05.11.2026

### Behoben
- **Standorte: Orte ohne Zeitraum fallen auf.** Ein Ort, der weder Standard ist noch einen Zeitraum oder eine Einzelnacht hat, wurde nie verwendet –
  ohne dass man es sah (Folge: eine erneute SkyTrace-Analyse nutzte weiter den alten Ort). Solche Orte zeigen jetzt „Wird noch nicht
  verwendet – Zeitraum oder Nacht zuweisen“ mit Knopf „Zeitraum zuweisen“; nach dem Anlegen eines neuen Orts fragt die Seite gleich
  nach von/bis. Zeiträume, die ein kürzerer ganz überdeckt, tragen den Hinweis „Gilt in keiner Nacht“.
- **SkyTrace: Ort der Nacht im Analyse-Menü.** Unter „Erneut analysieren“ / „Satelliten neu abgleichen“ steht, welcher Ort laut Ortsliste für die Nacht des Laufs gilt.

## 0.31.3 – 05.11.2026

### Behoben
- **SkyTrace: „Erneut analysieren“ mit dem Stellina-Originalordner.** Die Unterordner `01-images-initial`, `02-images-adjust-focus` …
  nummerieren beide ab `img-0001r.fits`; bei automatisch nach dem Stacken angelegten Läufen scheiterte die Zuordnung deshalb
  („Dateiname nicht eindeutig“ bzw. „gehört nicht zur ursprünglichen Aufnahme“). Bei gleichnamigen Dateien wählt SkyTrace jetzt
  die mit passender Aufnahmezeit (`DATE-OBS`) – auch wenn du den ganzen Beobachtungsordner oder die ganze Stellina-Platte wählst
  (rund 7 s für 549 Aufnahmen, ganze Platte ~14 s). Passt keine, nennt die Meldung, wie viele gleichnamige Dateien es gab und
  welche Aufnahmezeit gesucht wurde. Zugeordnet wird weiterhin nie allein nach dem Namen.

## 0.31.2 – 05.11.2026

### Behoben
- **Bilder: Gruppen roter Einzelpixel im fertigen Bild** (z. B. NGC 7293, ~12 scharfe rote Punkte auf ~50 px): Ursache war ein
  Paar übereinanderliegender heißer Sensorpixel, das die Hotpixel-Korrektur für einen Stern hielt. Weil die Stellina zwischen ihren
  Versätzen einige Aufnahmen auf derselben Stelle bleibt, traf das Paar mehrmals dieselbe Himmelsstelle und blieb im Stack stehen.
  AstroFlow misst jetzt je Kamera und Nacht eine Karte ortsfester Sensorfehler aus den eigenen Aufnahmen (Paare, kleine Grüppchen,
  warme Pixel knapp unter der bisherigen Schwelle) und ersetzt sie vor dem Stacken; Sterne bleiben unberührt.
- Bestehende Bilder: Die roten Punkte verschwinden nach „Mehr → Komplett neu stacken“ (nur mit erreichbaren Rohbildern).
  Nichts wird automatisch neu gestackt; neue Aufnahmen werden wie gewohnt mit Fehlerkarte nachgestackt. Bei betroffenen
  Stellina-Objekten steht im Menü „Mehr“ unter „Komplett neu stacken“ der Hinweis „entfernt Hotpixel-Punkte“.

## 0.31.1 – 05.11.2026

### Behoben
- SkyTrace auf dem Handy: Aufnahmen, Kandidaten und Videos eines Laufs luden im Heimnetz endlos. Die Laufdaten enthielten
  die Satellitenprognosen für jedes Videobild einzeln (bei einem Lauf 25 MB). Jetzt kommt jede Bahn nur einmal, und der
  Browser rechnet sie selbst je Bild um (1,4 MB). Der eigenständige Bericht wird dadurch ebenfalls kleiner.
- Größere Antworten der Oberfläche (JSON, Text) werden komprimiert übertragen. Bilder, Videos, FITS/TIFF und Teilantworten
  für das Spulen in Videos bleiben unverändert.
- Bildbetrachter: Lädt ein Bild länger als 20 s oder schlägt es fehl, steht dort jetzt „Lädt noch … (langsames Netz?)“
  bzw. „Bild konnte nicht geladen werden.“ mit „Erneut versuchen“, statt endlos den Kreisel zu zeigen.

## 0.31.0 – 05.11.2026

### Neu
- **Ordner suchen im Ordnerdialog** („Hauptordner wählen“, SkyTrace „Ordner wählen“): Das Suchfeld filtert sofort die Unterordner des
  aktuellen Ordners und sucht zusätzlich bis zu 4 Ebenen tief (höchstens 200 Treffer). Groß-/Kleinschreibung, Leerzeichen, „_“ und „-“
  spielen keine Rolle – „NGC 4395“ findet also auch `…_observation_NGC4395` und `NGC_4395`. Tiefere Treffer stehen mit ihrem Pfad
  unter „In Unterordnern“; ein Klick öffnet den Ordner, gewählt wird wie bisher der aktuelle Ordner. Esc leert die Suche, Enter öffnet
  den ersten Treffer, die Pfeiltasten führen durch die Liste.

## 0.30.0 – 05.11.2026

### Neu
- **SkyTrace: Uhrversatz je Nacht suchen** (Ansicht „Standorte aller Nächte“, Häkchen „Uhrversatz suchen“): Ging die Kamera-Uhr
  einer Nacht falsch (z. B. rund 10 min in einer Augustwoche 2022), fand der Satellitenabgleich kaum Treffer. Bei Nächten mit weniger als
  der Hälfte zugeordneter Spuren verschiebt SkyTrace den Abgleich jetzt um bis zu ± 20 min und sucht den Versatz, bei dem die meisten
  verschiedenen Spuren eine Satellitenbahn treffen. Vorschlag nur ab 3 Spuren bei demselben Versatz und deutlich über dem Zufallsniveau
  (zufällig erwartete Treffer und Sicherheit werden angezeigt), Feinwert aus den Durchgangszeiten bzw. der Rückrechnung.
- Übernehmen nur auf Knopfdruck (einzeln oder mit „Alle übernehmen“), danach werden die Analysen der Nacht neu abgeglichen. Der Versatz
  wirkt nur beim Abgleich – Rohbilder und gespeicherte Aufnahmezeiten bleiben unverändert, Kandidaten zeigen die Kamerazeit mit dem
  Hinweis „Uhr korrigiert um …“. Ist ein Versatz vorgeschlagen, wird auch der Ort der Nacht gleich mit korrigierter Uhr geprüft.
- Die 3D-Ansicht nutzt den übernommenen Uhrversatz: Teleskopweg, Zeitleiste und Treffer liegen in wahrer UTC, ein Hinweis nennt die
  Korrektur. Stammen die Treffer noch aus einem Abgleich mit anderer Uhr, empfiehlt sie „Satelliten neu abgleichen“.

## 0.29.0 – 05.11.2026

### Neu
- **SkyTrace: Standorte für alle Nächte suchen** (SkyTrace-Statistik und Einstellungen → Standorte, Ansicht „Standorte aller Nächte“):
  Für jede Aufnahmenacht werden die Satellitenspuren aller Beobachtungen dieser Nacht gemeinsam geprüft – gegen jeden Ort der
  Ortsliste. Der Ort mit den meisten eindeutigen Treffern gewinnt (bei Gleichstand die kleinere Abweichung). Passt keiner gut,
  sucht SkyTrace mit einstellbarem Spielraum (± 5/10/20 km) um den besten und rechnet den wahrscheinlichsten Ort samt Uhrversatz
  aus allen Spuren der Nacht zurück. So reichen auch Beobachtungen mit nur einer Spur, wenn die Nacht zusammen genug hat.
- Vorschlagsliste je Nacht: bisheriger Ort, Vorschlag (bestehender Ort oder neu zurückgerechnet mit Genauigkeit), Treffer vorher und
  nachher, Abweichung quer, Uhrversatz. Ehrliche Grenzen: unter 3 eindeutigen Spuren nur Auswahl aus der Liste, ohne passende Spur
  „Kein Ort passt“. Übernehmen einzeln oder alle auf einmal, jeweils nach Bestätigung; danach werden nur die betroffenen
  Analysen neu abgeglichen. Die Liste bleibt nach dem Neuladen erhalten, die Suche ist abbrechbar (fertige Nächte bleiben).

## 0.28.0 – 05.11.2026

### Neu
- **SkyTrace: Analysen nach Standortänderungen neu prüfen.** „Analyse → Satelliten neu abgleichen“ bestimmt für jede Spur den Ort
  neu aus der Ortsliste (Ausnahme der Beobachtung → FITS → Nacht/Zeitraum → Standard-Ort, auch wenn die Rohbilder schon gelöscht sind)
  und gleicht die Satelliten mit den lokal gespeicherten Bahndaten neu ab. Kandidaten, Bahn-Einblendungen und Bericht werden
  aktualisiert. Läuft im Hintergrund mit Fortschritt unter Aktivität, ohne neue Archiv- oder Namensabfragen.
- **Alle SkyTrace-Analysen neu abgleichen** (SkyTrace-Statistik und Einstellungen → Standorte): prüft nur Spuren, deren Ort sich
  geändert hat. Ändern sich Orte oder Zeiträume, fragt ein Hinweis einmal nach, ob neu abgeglichen werden soll – Orte werden nie
  automatisch übernommen.
- **Standortsuche für Nächte ohne Treffer:** Unter Beobachtungen → „Standort der Nacht prüfen“ gibt es jetzt auch für Nächte mit
  weniger als drei zugeordneten Spuren „Standort suchen“: Abgleich mit ± 10 km Spielraum, Rückrechnung aus den eindeutigen
  Zuordnungen (Starlink-Züge und Ausreißer bleiben außen vor), danach strenger Abgleich am Vorschlag. Übernommen wird erst nach
  Bestätigung, danach lässt sich die Analyse direkt mit dem neuen Ort neu abgleichen.

## 0.27.1 – 05.11.2026

### Behoben
- **Analyse: 3D-Entfernungsansicht im Bild statt in einem zweiten Betrachter.** Der Knopf „3D“ in der Werkzeugleiste des Bildes
  (oder „Im Bild in 3D zeigen“ unter „Wie tief schaust du?“) lässt die Sterne direkt aus dem Foto heraus nach ihrer Entfernung in die
  Tiefe ziehen, während die Kamera schräg hinausfährt. Der erste Moment sieht genau aus wie das Bild oben (gleicher Ausschnitt, volle
  Auflösung und Helligkeit); auch in der Schrägansicht bleibt das Foto gut sichtbar. „3D“ erneut drücken fährt zurück zum flachen Bild.
  Mit „Bewegung reduzieren“ bleibt das Bild stehen, die Tiefe zeigt sich beim eigenen Drehen.
- Analyse: Knöpfe im leeren Zustand („Jetzt messen“, „Plate-Solver einrichten“ …) waren über die ganze Breite gezogen.
- 3D-Ansicht: Sterne und Galaxien als runde Punkte statt Quadrate.

## 0.27.0 – 05.11.2026

### Neu
- **Reiter „Analyse“ auf der Objektseite** (Taste 2): Die Auswertungen stehen nicht mehr gequetscht in der Detailspalte, sondern
  breit unter dem Bild. Oben das Bild mit denselben Einblendungen, darunter:
  - **Wie tief schaust du?** – Kennzahlen zählen beim Öffnen hoch, der 3D-Tunnel steht in voller Breite und startet mit einem
    kurzen Kameraflug vom Beobachter bis in die Tiefe (unter 3 s, „Überspringen“ oder Klick bricht ab, „Flug“ wiederholt).
    Klick auf nächsten/fernsten/schwächsten Stern oder das fernste Objekt zoomt im Bild darauf.
  - **Veränderungen** – Blink-Vergleich groß, die auffälligen Stellen daneben.
  - **Der Himmel in dieser Nacht** – Bortle-Skala 1–9 mit Zeiger (fährt an seinen Platz, die Spanne zeigt die Unsicherheit),
    Himmelshelligkeit und Bildschärfe als Verlauf über die Nacht, Windrose der Lichtrichtung des Ortes.
  - **Tutor** – Bildprüfung und Aufnahmebedingungen.
  Fehlen Daten, steht dort, warum, mit Knopf („Jetzt messen“, „Jetzt berechnen“, „Plate-Solver einrichten“).
- Die Detailspalte im Reiter Bild ist wieder kurz: Bildqualität, Grenzgröße, Bortle und Seeing – Klick führt in die Analyse.
- Animationen kurz und funktional (Hochzählen, Zeiger, Einblenden, Kurven zeichnen sich); „Bewegung reduzieren“ schaltet sie ab.

## 0.26.0 – 05.11.2026

### Neu
- **Himmelsqualität** (Übersicht → Himmelsqualität, `#/himmel`): AstroFlow misst aus deinen eigenen Aufnahmen, wie dunkel der
  Himmel war – ein „Sky Quality Meter ohne Gerät“. Die Hintergrundhelligkeit jeder Einzelaufnahme wird an Sternen mit bekannter
  Helligkeit (Gaia-Katalog) geeicht und in **mag/″²** (auf den Zenit umgerechnet) angegeben, dazu eine **Bortle-Schätzung** mit
  Spanne statt Scheingenauigkeit. Als Wert des Ortes zählen nur dunkle, mondlose, dunstfreie Aufnahmen über 30° Höhe;
  andere Nächte zeigen ihren Verlauf mit Kennzeichnung (Mond, Dämmerung, Dunst, tiefes Objekt).
- **Je Standort** (aus der Ortsliste, automatisch je Nacht): Mittelwert, dunkelste Nacht, Verlauf über die Nächte,
  Bildschärfe – „Garten 19,6 · Ferienhaus 21,1“. Die Werte stehen auch in Einstellungen → Standorte und in „Heute Nacht“
  („Himmel hier“).
- **Richtung der Lichtverschmutzung:** aus dem Helligkeitsgefälle vieler Bilder, Blickrichtung und Feldrotation – als Windrose
  mit Unsicherheit; erst mit Zielen in verschiedenen Himmelsrichtungen und mehreren Nächten belastbar.
- **Seeing in Bogensekunden:** Sternschärfe (FWHM) jeder Aufnahme × Bildmaßstab, als „effektive Bildschärfe“ gekennzeichnet –
  bei Smart-Teleskopen stecken Optik, Fokus und Nachführung mit drin.
- **Objektseite:** Kasten „Himmel in der Aufnahmenacht“ mit Himmelshelligkeit, Bortle, Bildschärfe, Durchsicht, Verlauf über die
  Nacht und einer kurzen Erklärung für Einsteiger.
- **Für alle Nächte berechnen:** wertet auch ältere Objekte aus – ohne Rohbilder, aus den gespeicherten Messwerten, dem Stack und
  seiner Plate-Solving-Lösung; Fortschritt unter Aktivität. Neue Objekte werden nach dem Entwickeln automatisch ausgewertet.

## 0.25.0 – 05.11.2026

### Neu
- **„Wie tief schaust du?“** (Objektseite → Bild, Detailspalte): für jedes plate-gesolvte Ergebnis die **Grenzgröße**
  (5σ-Grenze aus gemessenem Himmelsrauschen, dazu „Hälfte der Gaia-Sterne erfasst bis G …“), erfasste Sterne je
  Helligkeitsklasse, der schwächste sicher erfasste Stern, **nächster und fernster Stern** mit verlässlicher Gaia-Parallaxe
  samt Entfernungsverteilung, die Entfernung des Hauptobjekts (aus Sage) und **Galaxien und Quasare mit Rotverschiebung**
  (SIMBAD), die im Bild wirklich zu sehen sind – mit Lichtlaufzeit und heutiger Entfernung: „das fernste Objekt in deinem Bild“.
  Regionen im Hauptobjekt selbst (z. B. HII-Gebiete in M101) zählen nicht als Hintergrundgalaxien. Wird nach jeder
  Entwicklung im Hintergrund gemessen, für ältere Bilder per „Jetzt messen“.
- **Im Bild markieren:** nächster/fernster/schwächster Stern und die erkannten Galaxien mit Entfernung direkt im Betrachter.
- **3D-Tunnel:** die Sterne und Galaxien des Bildfelds räumlich nach Entfernung (logarithmisch) – von vorn wie das Foto,
  schräg oder seitlich als Trichter in die Tiefe; Klick zeigt Name, Entfernung und Lichtlaufzeit.
- **Veränderungen** (Objektseite → Bild): Vergleich mit einer früheren eigenen Aufnahme desselben Himmelsausschnitts oder
  – online, abschaltbar – mit der Himmelsdurchmusterung DSS2. Schärfe und Helligkeit werden angeglichen, auffällige Stellen
  (neu, verschwunden, heller, schwächer) mit Formprüfung gegen Rand, Einzelpixel, Spuren und Reste heller Sterne gefiltert und
  mit SIMBAD (bekannte Veränderliche) sowie JPL-Kleinkörpern zur Aufnahmezeit abgeglichen. Ausdrücklich als **Hinweis**,
  nie als Entdeckung. Dazu ein **Blink-Vergleich** (Trennlinie ziehen oder automatisch wechseln) und Ausschnitte
  Referenz · aktuell · Differenz je Stelle.
- **Einstellungen → Bilder → „Was dein Bild zeigt“:** automatisch messen, SIMBAD, Durchmusterung und Kleinkörper-Abgleich
  einzeln abschaltbar. Gesendet werden nur Himmelskoordinaten und Aufnahmezeiten – nie Bilder oder der Standort
  (Kleinkörper geozentrisch).

### Geändert
- three.js liegt jetzt in der Shell (`astroflow/static/vendor/`) und wird von SkyTrace-3D und dem Tiefen-Tunnel gemeinsam genutzt.

## 0.24.1 – 05.11.2026

### Behoben
- **Kometen ohne „Objekt unbekannt“:** Am Namen erkannte Kometen (z. B. „C/2022 E3“ aus dem Stellina-Ordner) zeigten oben den
  Hinweis „Objekt unbekannt“ mit „Jetzt bestimmen“, weil die Aufnahmen keine Koordinaten haben. Der Hinweis und der Menüpunkt
  „Objekt per Plate-Solving bestimmen“ entfallen bei Kometen. Stattdessen erscheint nur dann ein kurzer Hinweis, wenn die Bahn mangels
  Plate-Solver allein aus dem Bild gemessen wurde – mit eingerichtetem Solver kommt sie zusätzlich aus der JPL-Ephemeride.
- Kometenmodus nutzt für die Parallaxe jetzt den Ort der Nacht aus der gemeinsamen Ortsliste (vorher nur die alte Tutor-Einstellung).

## 0.24.0 – 05.11.2026

### Neu
- **Stil mit Atmosphäre:** Unter Einstellungen → Module & System → Darstellung gibt es drei Stile. „Dezent“ (Standard) und
  „Nebula“ bringen einen ruhigen Navy-Violett-Verlauf im Hintergrund, halbtransparente Glasflächen mit feinem hellem Rand,
  Primärknöpfe und aktive Navigation mit Violett-Blau-Verlauf. „Nebula“ ist kräftiger und hat ein kaum sichtbares Sternenfeld.
  „Schlicht“ ist das neutrale Anthrazit von 0.21. Aufbau, Abstände und Lesbarkeit bleiben gleich.
- **Sternschnuppen nach dem echten Himmel:** Selten fliegt hinter den Inhalten eine Sternschnuppe durch – so oft, wie es draußen gerade
  passt: Die 13 großen Meteorströme (Aktivität nach Sonnenlänge, Höhe des Radianten über deinem Standort), sporadische Meteore (morgens
  mehr als abends), Dämmerung und Mondlicht; tagsüber keine. Angezeigt wird etwa jede fünfte – in einer normalen Nacht ein, zwei pro
  Stunde, im Maximum der Geminiden oder Perseiden alle paar Minuten. Strom-Meteore fliegen vom Radianten weg, schnelle (Leoniden,
  Perseiden) sind kurz und grünlich, langsame (Geminiden, Tauriden) länger und gelblich. Unter Darstellung steht, was der Himmel
  gerade hergibt; abschaltbar, aus bei „Bewegung reduzieren“ und im Stil „Schlicht“.
- **Direktere Rückmeldung:** Knöpfe, Reiter, Schalter, Navigation und Karten geben beim Drücken leicht nach; Primärknöpfe heben sich beim
  Überfahren an, Fokus zeigt einen weichen Leuchtrand. Löst ein Knopf eine Aktion beim Server aus, ist er sofort gesperrt und zeigt nach
  0,15 s einen Kreisel, bis die Antwort da ist – kein doppeltes Klicken mehr, kein Rätseln, ob der Klick angekommen ist.

### Behoben
- **Doppelter Import-Knopf:** „Bilder“ und „Galerie“ hatten neben „Importieren“ in der Werkzeugleiste einen zweiten Import-Knopf im Seitenkopf.
  Jetzt gibt es nur noch den oben (in leeren Ansichten bleibt der Hinweis zum Importieren).

## 0.23.0 – 04.11.2026

### Neu
- **Standorte für ganz AstroFlow** (Einstellungen → Standorte): eine gemeinsame Ortsliste für Heute Nacht, Bild-Tutor
  und SkyTrace mit Name, Koordinaten, Höhe, **Genauigkeit** und Notiz, Adresssuche, Gerätestandort und Geländehöhe auf
  Knopfdruck. Ein Standard-Ort, dazu **Zeiträume** („von–bis war das Teleskop hier“) als Zeitleiste und eine **Nachtliste**,
  in der sich der Ort jeder Aufnahmenacht umstellen lässt. Je Nacht wird der passende Ort automatisch gewählt
  (Ausnahme der Beobachtung → Ort aus den FITS-Daten → Nacht/Zeitraum → Standard-Ort).
- **Heute Nacht:** „Heute bin ich in …“ wählt den Ort für die heutige Planung direkt in der Ansicht.
- **Bild-Tutor** nimmt den Ort der jeweiligen Aufnahmenacht aus der Ortsliste und nennt ihn.
- **SkyTrace:** Kandidaten und Laufbericht speichern, welcher Ort mit welcher Genauigkeit genutzt wurde. Ist der Ort
  ungenau, weitet der Satellitenabgleich die Toleranz quer zur Bahn passend aus (höchstens 30′) und meldet
  „Standort ungenau – Zuordnung unsicher“ statt „kein Treffer“. Bei genauem Ort bleibt alles wie bisher.
- **SkyTrace → Beobachtungen → „Standort der Nacht prüfen“:** rechnet aus mehreren zugeordneten Satellitenspuren
  Standort und Uhrversatz der Kamera zurück (mit Fehlerellipse) und schlägt einen besseren Ort vor – übernommen wird
  nur auf Knopfdruck, als neuer Ort für diese Nacht.

### Geändert
- Bisherige Standorte (Bild-Tutor, SkyTrace) werden beim ersten Start einmalig übernommen; Orte näher als 200 m werden
  zusammengefasst. Die alten Einstellungen bleiben erhalten. Das Standortfeld im Bild-Tutor verweist jetzt auf die Ortsliste,
  in SkyTrace bleiben nur Ausnahmen für einzelne Beobachtungen.

## 0.22.0 – 04.11.2026

### Neu
- **Kometenmodus:** Kometen werden am Namen erkannt (OBJECT-Header oder Ordner wie `…_observation_C_2022_E3`,
  `12P`, „Komet“) und je Nacht als eigenes Objekt geführt. Neben dem gewohnten Stack auf die Sterne entsteht ein
  zweiter, auf den Kometenkern ausgerichteter Stack (Sterne werden dort ausgeblendet). Das Ergebnis setzt scharfe
  Sterne und einen scharfen Kometen zusammen; auf der Objektseite lässt sich zwischen **Ergebnis**, **Sterne-Stack**
  und **Kometen-Stack** umschalten (beide Einzelstacks auch als Datei).
- **Kometenbahn:** mit auflösbarer Bezeichnung und Plate-Solving aus der JPL-Horizons-Ephemeride (Parallaxe lokal am
  Standort gerechnet – der Standort wird nicht übertragen), im Bild nachgemessen; ohne Netz wird der Kern in den
  Einzelbildern gesucht und seine Bewegung gefittet.
- Eigenes Entwicklungsprofil **Komet**: Koma und Schweif sanft gestreckt, Grünton der Koma bleibt (kein SCNR),
  GraXpert nur zum Entrauschen (die KI-Hintergrundentfernung könnte den Schweif abtragen).
- Objekt → Optionen: Kometenmodus automatisch/ein/aus und Kometen-Bezeichnung für die Bahn.
- Bild-Tutor: Hinweis, wenn der Komet schon während einer Einzelaufnahme merklich wandert, mit passender Belichtungszeit.
- `python -m astroflow demo --comet` erzeugt eine synthetische Kometenserie.

## 0.21.1 – 04.11.2026

### Behoben
- **Übersicht ohne Ladeanimation:** Die Übersicht wartete, bis alle Abschnitte geladen waren (auch „Heute Nacht“), und erschien dann
  auf einmal. Jetzt steht das Gerüst sofort; jeder Abschnitt hat einen Platzhalter in fester Höhe und blendet ein, sobald seine Daten
  da sind – schnelle Kacheln sofort, langsame (Heute Nacht, Sage, SkyTrace) danach. Schlägt ein Abschnitt fehl, steht der Hinweis nur dort.
- **Rückmeldung beim Seitenwechsel:** Dauert ein Wechsel länger als 0,15 s, läuft unter der Werkzeugleiste ein schmaler Ladebalken.
  Galerie und Bilder zeigen beim Laden Platzhalter-Kacheln statt einer leeren Fläche.

## 0.21.0 – 04.11.2026

### Neu
- **Neue Oberfläche:** einheitliches, ruhiges Designsystem (neutrales Anthrazit, ein blauer Akzent, keine Verläufe,
  kein Sternenhintergrund) – die Astrofotos stehen im Vordergrund. Alle Farben, Abstände und Schriftgrößen kommen aus
  zentralen Tokens in `style.css`; die Module übernehmen sie automatisch.
- **Neuer Rahmen:** Werkzeugleiste oben (Suche/Befehle mit Strg+K, Importieren, Auftragsanzeige, Systemstatus),
  einklappbare Seitenleiste mit **Arbeitsbereichen** (Übersicht, Bilder, SkyTrace, Sage), **Bibliothek** (Galerie,
  Sammlung) und **System** (Aufträge, Einstellungen). Unterseiten eines Bereichs klappen unter ihm auf; auf dem Handy
  stehen sie als Leiste über der Ansicht, die Hauptbereiche unten.
- **Kontextpanel rechts:** Details und Aktionen zur aktuellen Auswahl (z. B. Bild-Details mit Bild-Tutor, Kanälen,
  Himmelsposition und „Geschichte erzählen“). Ein- und ausklappbar; auf kleineren Fenstern und dem Handy als Schublade.
- **Übersicht neu:** Modulkarten mit Live-Zahlen, aktive Aufträge, zuletzt bearbeitete Bilder, neueste Entdeckungen
  (SkyTrace-Kandidaten, Sage-Geschichten und -Entdeckungen) und daneben „Heute Nacht“. Die Aufteilung bleibt wählbar.
- **Auftragsanzeige** in der Werkzeugleiste: Zahl laufender Aufträge, Klick öffnet die Liste mit Fortschritt.
  Die Seite **Aufträge** (vorher „Aktivität“) zeigt zusätzlich Start und Dauer.
- **Bilder als Werkbank:** alle Sessions als Karten oder kompakte Tabelle mit Status. Die Objektseite zeigt die
  **Verarbeitungs-Pipeline** (Import → Analyse → Auswahl → Stacking → Entwicklung → Ausgabe) mit echtem Status je Schritt,
  einen großen Bildbetrachter und die Details im Kontextpanel. „Aktualisieren“ heißt jetzt **Nachstacken**.
- **Galerie** (neu, unter Bibliothek): nur fertige Bilder, rahmenlos im großen oder kleinen Raster oder als Liste,
  mit Suche, Filter nach Objekttyp und Sortierung.
- **Prozessvisualisierung:** Während ein Auftrag läuft, zeigt eine kleine schematische Animation, was gerade passiert
  (Aufnahmen vermessen, aussortieren, an Sternen ausrichten und mitteln – mit echter Aufnahmezahl und Rauschen ≈ 1/√N –,
  Helligkeitskurve strecken; bei SkyTrace die Spurensuche mit echtem Fortschritt). Als „Schema“ gekennzeichnet,
  pausierbar, bei „Bewegung reduzieren“ ein Standbild. Echte Zwischenbilder zeigt weiterhin die Live-Vorschau.
- **SkyTrace:** Analysen als Tabelle oder Karten, sachlicher Seitenkopf.
- **Oberflächengröße:** Auf großen Monitoren (WQHD, 4K) werden Schrift und Bedienelemente automatisch größer;
  unter Einstellungen → Module & System → Darstellung fest wählbar (90–140 %, je Browser).
- **Hauptordner durchsuchen – Filter:** eine Werkzeugleiste direkt über der Liste. Reiter nach Zustand (Offen, Neu, Teilweise,
  Fertig, Alle – Standard „Offen“) mit Anzahl, dazu Menüs „Art“ (Aufnahmen, fertige Bilder, Kalibrierung) und „Format“
  (FITS, JPG, PNG, TIFF …) mit Mehrfachauswahl. „Alle neuen“ und „Importieren“ wirken nur auf die angezeigten Gruppen;
  die Filterwahl bleibt gemerkt.
- **Ruhigeres, offeneres Layout:** Übersichten, Listen, Wissensseiten und Import stehen zentriert mit begrenzter Breite;
  auf großen Monitoren wachsen nur die Außenränder. Lesetexte haben eine angenehme Zeilenlänge, Arbeitsflächen (Bild bearbeiten,
  SkyTrace-Lauf, 3D) nutzen weiter die volle Breite. Größere Schrift, deutlichere Überschriften, weniger Rahmen und keine Karten in Karten.
- **Übersicht:** zuletzt bearbeitete Bilder und Entdeckungen zuerst, Module kompakt darunter; ohne laufende Aufträge nur eine Zeile.
  „Heute Nacht“ zeigt kompakt Dunkelheit, Mond, Wetter und bis zu drei Ziele – die volle Grafik gibt es in der Aufteilung „Nachtplanung“.
- **Bilddetails:** Der Tutor trennt **Bildqualität**
  (Bewertung der Messwerte am fertigen Bild) und **Aufnahmebedingungen** (Hinweise zur Nacht, senken die Bewertung nicht); die
  Aufnahmenächte sind aufklappbar.
- **Import:** zwei Einstiege mit kurzer Erklärung – „Dateien nach AstroFlow kopieren“ oder „Vorhandenen Ordner einbinden“;
  technische Erläuterungen aufklappbar.
- **Objektnamen im Bild:** Fährt man mit der Maus über ein Bild (Bilder und Galerie-Betrachter), erscheinen Kreise und Namen
  der Katalogobjekte dort, wo das Plate-Solving sie gefunden hat; sie wandern mit Zoom und Verschieben (auf Touch-Geräten immer sichtbar).
- **Ruhigere Seitenwechsel:** Die bisherige Seite bleibt stehen, bis die neue fertig ist – kein kurz aufblitzendes Standard-Skelett
  und kein leerer Moment mehr; ein Platzhalter erscheint nur, wenn das Laden länger dauert. Im Betrachter werden Nachbarbilder und
  ihr Objektwissen vorab geladen, sodass ← → ohne Wartezeit und ohne springende Spalte wechseln. Die Werkzeugleiste oben verschiebt
  sich nicht mehr, je nachdem ob eine Seite ein Panel hat. Beim Verlassen der 3D-Ansicht blitzt die Bühne nicht mehr weiß auf.
- **Galerie mit eigenem Betrachter:** Ein Klick auf ein Bild öffnet es groß (nicht mehr die Bearbeitungsseite). Daneben steht
  **„Über das Objekt“** aus Sage – Kurztext, Kernwerte, deine bisherigen Aufnahmen und der Link zum Artikel – sowie die Daten deiner
  Aufnahme. ← → blättert durch die Galerie, F für Vollbild, „Bearbeiten“ führt zur Verarbeitung unter „Bilder“.
- **Bilder** dient der Verarbeitung: Die Objektseite steht wie die Übersicht zentriert, die Bild-Details (Kennzahlen,
  Bildqualität, Kanäle, Details, danach „Über das Objekt“ und Himmelsposition) stehen als Spalte neben dem Bild – „Details“
  blendet sie aus und ein. Keine eigene Schrittleiste mehr: Läuft eine Verarbeitung, zeigt die Bildfläche selbst die
  Live-Vorschau mit Fortschritt und Schritten.
- **SkyTrace:** Analysen standardmäßig als große Bildkarten (wie unter „Bilder“), Tabelle weiter umschaltbar.
  In der **3D-Ansicht** stehen alle Analysen rechts in einer Liste (Suche, Filter „Mit Kandidaten“) – ein Klick lädt Teleskopweg
  und Bahnen direkt, ohne die Seite zu verlassen.
- **SkyTrace:** gleichnamige Analysen heißen in der Liste „Variante n von m“ (die neueste „aktuell“); die Vorschau ist nie höher als
  das Fenster, Wiedergabe und Kandidatenwahl bleiben darunter sichtbar.
- **Sage:** kompakter Objektkopf (Foto, Kurztext, Kernwerte), darunter eine Hauptspalte (Beschreibung, Schnellfakten, Forschung) und
  rechts Himmelsposition, eigene Aufnahmen, Verwandtes und Notizen – ohne doppeltes Bild, doppelte Beschreibung oder doppelte Fakten.
  Das Foto mit Objektmarken steht unter „Bilder & Aufnahmen“. Die Himmelskarte beschriftet nicht mehr überlappend.
- **SkyTrace 3D-Ansicht als eigene Ansicht statt Fenster:** im Lauf als Reiter „3D“ mit großer Bühne, Zeitleiste und Objektliste
  daneben (Handy: darunter), dazu der Menüpunkt **SkyTrace → 3D-Ansicht** mit Auswahl der Analyse und ein Einstieg auf der
  SkyTrace-Startseite. Kamera (Erde, Teleskop, Durchgang, Folgen), Vollbild (Taste F), im neuen Design. „3D-Ansicht“ beim
  Kandidaten öffnet den Reiter mit diesem Objekt im Fokus. Läufe ohne Treffer zeigen weiter Teleskopweg und Blickfeld.

## 0.20.1 – 04.11.2026

### Behoben
- **Heute Nacht bei Bewölkung:** Ist die Nacht laut Vorhersage bedeckt, bleibt die Übersicht nicht mehr leer mit dem irreführenden
  „keine Empfehlungen über 30°“. Stattdessen steht „Heute Nacht bedeckt (x % Bewölkung laut Vorhersage)“, mit dem nächsten
  klaren Fenster (auch in der folgenden Nacht) bzw. dem Hinweis, dass die Vorhersage keines zeigt. Die Ziele erscheinen trotzdem,
  gestrichelt und als „bei klarem Himmel“ gekennzeichnet; bei teils bewölktem Himmel stehen Ziele in klaren Stunden vorn.
- Der Kopf der Übersicht passt sich an („Heute Nacht bedeckt“ / „Teils bewölkt“ / „Klarer Himmel heute Nacht“, ohne Wetter
  „Was lohnt sich heute Nacht?“). Meldungen unterscheiden bedeckt, zu niedrig (Höhe), Nacht schon vorbei und keine Dunkelheit.

## 0.20.0 – 04.11.2026

### Neu
- **Bessere Empfehlungen für heute Nacht:** Neue Ziele kommen jetzt aus der **vollständigen Messier-Liste (110) und dem
  Caldwell-Katalog (109)** – fest eingebaut, auch ohne ASTAP –, dazu auffällige Objekte aus ASTAPs `deep_sky.csv`.
  Gefiltert wird nach Helligkeit (je Gerät: Stellina bis 11,5 mag, Vespera/Seestar 10,5, Dwarf 9,5, sonst 11) und nach
  Größe zum Bildfeld (3–90 % der kurzen Seite). Doppelte Bezeichnungen (M31 = NGC 224) und Begleiter im selben Feld
  (M32/M110 bei M31) werden zusammengeführt bzw. nicht vorgeschlagen.
- **Neue Rangfolge:** zählt die nutzbaren Stunden in der dunklen Zeit, gewichtet mit Mondphase und -abstand, Wolken
  (wenn die Vorhersage im Bild-Tutor an ist) und bei Alt-Az-Geräten der Zenitnähe (> 80°, Feldrotation); dazu Kulmination
  im Dunkeln. Die Auswahl mischt Objektarten (höchstens zwei je Art) – „Neu“ und „Mehr Zeit“ stehen gleichwertig nebeneinander.
- **„Mehr Zeit“ konkret:** „Bisher 37 min, heute bis zu 5 h möglich → Rauschen etwa −67 %“ (1/√Zeit-Regel). Ziele,
  bei denen heute nur wenige Prozent zu holen wären, werden nicht mehr vorgeschlagen.
- **Saison:** „Letzte Gelegenheit bis zum Frühjahr“ für Objekte, die in den nächsten Wochen aus dem dunklen Fenster
  wandern, und eine Liste „Bald gut sichtbar“ auf der Seite „Heute Nacht“.
- **Wetter:** Mit eingeschalteter Vorhersage zeigt die Grafik die Bewölkung als Streifen; bewölkte Stunden zählen weniger
  (ab 80 % gar nicht), der Nachtplan legt die Ziele ins klare Fenster.
- **Nachtplan:** Ein Smart-Teleskop nimmt nur ein Ziel gleichzeitig auf – die Seite „Heute Nacht“ teilt die Nacht in
  1–4 Abschnitte („20:15–23:00 A, danach B“).
- **„Nicht interessiert“** blendet ein Ziel aus (nur lokal im Browser gemerkt, wieder einblendbar).
- **Sammlung:** Ist Sage aktiv, steht bei Messier-Zielen „Wäre dein 31. Messier-Objekt“ (neuer Dienst `collection_progress`).

## 0.19.1 – 04.11.2026

### Behoben
- **SkyTrace 3D-Lauf-Ansicht:** Bei Läufen ohne Kandidaten stimmten Blickrichtung, Bildlage und Teleskopweg nicht, wenn
  das Analysebild verkleinert war; die Registrierung wird jetzt in Analysepixeln angewendet und erst danach umgerechnet.
- Läuft `sgp4` nur im SkyTrace-Interpreter, öffnet die Lauf-Ansicht mit Satellitentreffern wieder (vorher Fehler 500);
  scheitert die Bahnrechnung, erscheint ein Hinweis.
- Ein in den Einstellungen nachgetragener Standort wirkt sofort, statt dass die Ansicht weiter „Standort fehlt“ meldet.

## 0.19.0 – 03.11.2026

### Neu
- **Empfohlene Ziele für heute Nacht:** Auf der Übersicht zeigt eine responsive Höhenkurve bis zu sechs Ziele,
  Dämmerung, dunkle Zeit, Mond und die Mindesthöhe von 30°. Empfehlungen ergänzen die Bibliothek um bekannte helle
  Katalogziele oder schlagen mehr Belichtung bei kurzer Integrationszeit, Rauschen und schwachem Signal vor.
  Das zuletzt verwendete Gerät und sein bekanntes Bildfeld grenzen neue Ziele ein; unbekannte Bildfelder werden ausgewiesen.
- **Heute Nacht:** Detailplanung mit Dämmerungszeiten, mondlosen Zeitfenstern und optionaler Wettervorhersage.
  Standort und Wetterfreigabe kommen aus dem Bild-Tutor. Berechnung offline; Wetter nur bei aktivierter Freigabe.
  Verlinkung zu eigenen Objekten und bei aktivem Sage zum Enzyklopädie-Eintrag; sonst zur lokalen Katalogkarte.
- **Interaktive Nachtgrafik:** Größere Höhenkurven mit Zeitzeiger per Maus, Touch oder Tastaturregler, Höhenwerten
  zur gewählten Zeit, Zielauswahl und einzeln ausblendbaren Kurven. Begründungen sind kompakt aufklappbar.
  Auf Desktopbreite stehen die Modulkarten mit größeren, beschrifteten Vorschaubildern direkt neben der Planung.
  Große Bildschirme nutzen eine breitere Übersicht; Statusänderungen erhalten die Diagrammauswahl.

- **Dashboard-Aufteilung:** „Ausgewogen“, „Nachtplanung“ oder „Bilder & Module“ wählen; die Auswahl bleibt lokal
  gespeichert. Auf großen Bildschirmen stehen SkyTrace und Sage nebeneinander unter der größeren Bilderkarte.
  Die Nachtplanung zeigt Dunkelzeit, Mond und Gerät als kompakte Kennzahlen; Bildfeld und Berechnungsgrundlagen
  sind aufklappbar. Der Kopfbereich konzentriert sich auf Datum, Import und Ansicht.

## 0.18.0 – 03.11.2026

### Neu
- **SkyTrace-Erfolge** (SkyTrace → Erfolge): 60 gestufte Erfolge mit Fortschritt („37 / 100“), Freischaltdatum und kleiner Animation für neue.
  Ernste Meilensteine (erster Satellit, 10/100/1 000 Zuordnungen, verschiedene Bahnen und Satellitenfamilien, ISS, Raketenstufen und
  Trümmerteile, Flugzeuge, Meteorkandidaten, Beobachtungen, Nächte, 10 000 Aufnahmen) und augenzwinkernde wie „Die Konstellation grüßt“
  (100 Starlinks), „Zug verpasst? Nein, mittendrin“, „Kosmischer Verkehrsstau“, „Sternschnuppe? Nein, Flugzeug“ oder „Saubere Nacht“.
  Gezählt wird nur, was SkyTrace gespeichert hat (Kataloghinweise, keine bestätigte Identität). Bestehende Analysen werden beim ersten Öffnen
  rückwirkend nach dem Lauf datiert, der den Erfolg ausgelöst hat; endet später eine Analyse mit neuem Erfolg, meldet ihn ein Hinweis.

## 0.17.0 – 03.11.2026

### Neu
- **SkyTrace 3D-Ansicht für jeden Lauf:** Knopf „3D-Ansicht“ im Lauf-Kopf, auch ohne erkanntes Objekt. Der Zeitregler
  reicht von der ersten bis zur letzten Aufnahme (Abspielen bis 1200×), eine Leiste zeigt genutzte und ausgelassene
  Aufnahmen, Pausen und Treffer. Über dem Standort zeigt eine Himmelskuppel den Weg der Blickrichtung durch die Nacht
  (Höhe/Azimut aus dem Plate-Solving je Aufnahme). Die Teleskopkarte nennt Bildlage, Feldrotation einer
  Alt-Az-Montierung, Bildfeld und Pausen. Ohne Plate-Solving dient die Katalogkoordinate des Ziels als Schätzung.
  Fehlt der Standort, verweist ein Hinweis auf die Einstellungen.
- **Blickfeld bis zum Objekt:** Strahl vom Kegel ins Unendliche bis zum Zielobjekt auf der Sternkugel, beschriftet mit Name,
  Typ und Entfernung, soweit Katalog und Sage-Wissensbasis sie kennen. Kennzeichnung „nicht maßstäblich“; Ansicht „Ziel“
  blickt vom Standort entlang des Strahls.
- **Alle Treffer eines Laufs zusammen:** Satelliten, Meteore und Flugzeuge aller Kandidaten in eigener Farbe, Durchgang
  durchs Blickfeld markiert, Legende mit Uhrzeit zum Ein-/Ausblenden. Ein Eintrag springt zum Durchgang, „Kandidat
  öffnen“ zum Kandidaten. Der Knopf im Kandidaten öffnet dieselbe Ansicht mit diesem Objekt im Fokus.

## 0.16.1 – 03.11.2026

### Behoben
- **SkyTrace schneller:** Der Liniendetektor prüft mögliche Spurabschnitte gemeinsam vor und verwendet Sternmasken
  mehrfach. Gewinner werden mit der bisherigen Rechnung exakt nachgeprüft; Schwellen, Messwerte und Erkennungsregeln
  bleiben unverändert. Im synthetischen A/B-Test rund 22 % weniger Zeit für die Liniensuche; keine Aussage über die
  Dauer eines gesamten Laufs mit Modell, Videos und Katalogabfragen.

## 0.16.0 – 03.11.2026

### Neu
- **SkyTrace 3D-Ansicht:** Kandidaten mit zugeordnetem Satelliten (bzw. Meteorbahn oder Flugzeugspur) zeigen
  „3D-Ansicht“: drehbare Erde mit Tag-Nacht-Grenze zur Aufnahmezeit, Standort, Teleskop-Blickfeld als Kegel bis in
  Satellitenhöhe und die per SGP4 berechnete Bahn – ganzer Umlauf, Stück im Blickfeld hervorgehoben. Zeitregler
  ±10 min mit Abspielen, Ansichten Erde/Blickfeld/Folgen, Infokarte mit Höhe, Geschwindigkeit, Entfernung,
  NORAD-Nummer und Alter der Bahnelemente. Läuft offline (three.js und Erdtextur liegen bei).
- Neue Katalogabgleiche speichern die Bahnelemente (TLE), Meteor-Flugbahnen und Flugzeugspuren mit. Ältere Läufe
  holen die Bahn aus dem lokalen Bahnarchiv, sonst erklärt ein Hinweis, dass „Zeitreihen aktualisieren“ sie ergänzt.
- Python-Paket `sgp4` in `requirements.txt` (Bahnrechnung im Server; fehlt es, rechnet der SkyTrace-Interpreter).

## 0.15.0 – 03.11.2026

### Neu
- **Sage · Sammlung & Erfolge verständlicher:** Das Kachelraster unter dem Meilenstein-Balken ist jetzt ein eigener Abschnitt
  „Messier-Katalog · x von 110“ mit Erklärung, Nummer auf jeder Kachel, deinem eigenen Bild auf gefüllten Kacheln und dem Filter
  „Fehlende“. Klick öffnet den Enzyklopädie-Eintrag, leere Kacheln ohne Eintrag melden „noch nicht fotografiert“.
- **Messier-Zuordnung robuster:** Objekte zählen auch unter NGC/IC-Namen (NGC 224 = M31) oder über die Kennungen der Wissensbasis.
- **26 neue Erfolge** in Gruppen (Sammlung, Kataloge, Objektarten, Himmel, Aktivität, Beobachtung): Messier 10/50/alle 110, Caldwell,
  erste Galaxie/Planetarischer Nebel/Kugelsternhaufen/offener Haufen/Supernova-Überrest, Sternbilder, Entfernung über 10 bzw. 100 Mio.
  Lichtjahre, Beobachtungsnächte, Nachteule, alle Jahreszeiten, Belichtung 1 h/10 h je Objekt und 100 h insgesamt u. a.
  Gesperrte Erfolge zeigen ihren Fortschritt („17 / 25“). Für den Bestand werden neue Erfolge beim nächsten Laden rückwirkend
  mit plausiblem Datum freigeschaltet und einmal gesammelt gefeiert.
- **Meilensteine** gehen über 100 hinaus (150, 250, 500, 1000); „Alle erreicht“ erscheint erst nach dem letzten.

## 0.14.0 – 03.11.2026

### Neu
- **SkyTrace erneut analysieren:** Dropdown „Analyse“ mit vollständiger neuer Erkennung oder schneller Aktualisierung
  der Zeitreihen. Neuer Lauf aus den bisherigen Originalaufnahmen einschließlich ausgeschlossener Bilder; fehlen
  Originale, lässt sich ihr Ordner wählen. Mehrdeutige oder fehlende Dateien verhindern einen unvollständigen Neustart;
  Wiederholungen zählen in der Statistik auch nach einem Ordnerwechsel nur einmal.
- **SkyTrace-Vollbild-Zeitreihe:** Kandidaten zeigen wahlweise die ganze Aufnahme in Analyseauflösung oder den
  Ausschnitt. Miniaturen, Treffer-Sprung und „Im Video öffnen“ führen direkt zur gewählten Aufnahme; ausgelassene
  Bilder werden anhand der gespeicherten Videozeiten berücksichtigt. Neue Berichte speichern gemeinsame Vollbilder,
  ältere Läufe nutzen vorhandene Vergleichsbilder oder das unbeschriftete Video.

### Behoben
- **SkyTrace-Teleskopbewegung:** Zusätzliche Prüfung des gemeinsamen Profils heller Sterne erkennt auch lange,
  schwache und unterbrochene Schweife bei noch runden Sternkernen. Verlangt ein asymmetrisches Muster im Medianprofil
  und unabhängige Belege an mindestens fünf Sternen in drei Quadranten; betroffene Bilder werden als verwackelt
  ausgeschlossen. Echte Einzelspuren und symmetrische Beugungsmuster bleiben geschützt.
- **Originalordner aus falscher Nacht:** Bei Ersatzdateien genügt ein gleicher FITS-Dateiname nicht mehr.
  Das tatsächliche Aufnahmedatum muss zur gespeicherten Originalaufnahme passen, sonst startet keine Wiederholung.
- **SkyTrace-Video mit Overlay:** Die transparente Overlay-Fläche blockiert die Videosteuerung nicht mehr;
  Beschriftungen bleiben interaktiv. Wiedergabe und Position bleiben beim Umschalten erhalten.
- **Kurze helle Spuren:** Zusätzliche Prüfung in nativer Analyseauflösung für schmale transiente Grate unterhalb
  der bisherigen Hough-Mindestlänge. Verlangt übereinstimmende Form-/Kontrastbelege im Original und im registrierten
  Differenzbild sowie ruhigen Hintergrund. Als unbestätigte Spur, ohne automatische Objektidentifikation.
- **NGC-1499-Spur übersehen:** Für den Differenzvergleich bleibt die direkte Registrierung benachbarter Aufnahmen
  erhalten. Sie wird nicht mehr durch die Differenz zweier unabhängig bestimmter Referenzlösungen ersetzt; ein
  Sprung dieser Lösungen hatte im bestätigten Fall die Sterne um rund 22 Pixel versetzt und die schwache Spur verdeckt.

## 0.13.0 – 03.11.2026

### Neu
- **Live-Bildaufbau:** Im Bild-Tab erscheinen echte, verkleinerte Zwischenbilder während des Stackens und der
  Entwicklung. Neue Vorschauen werden weich eingeblendet. Eine schmale Statuszeile zeigt den tatsächlichen Schritt
  (auch GraXpert, Gaia, StarNet, Stretch und Qualitätskontrolle); der Verlauf steht unter „Details“.
- **Schnellerer Stacking-Verlauf:** Kleine Live-Vorschauen werden direkt für den späteren Regler gespeichert.
  Die zusätzliche vollständige Entwicklung jeder Zwischenstufe entfällt. Das fertige Bild erhält weiterhin die volle
  Bearbeitung; die Vorschauen zeigen den tatsächlichen Bildaufbau und können in Farbe, Helligkeit und Ausschnitt abweichen.

### Behoben
- **Verlaufsregler:** Beim Wechsel zwischen kleinen Live-Vorschauen und dem hochauflösenden Endbild bleiben
  die sichtbare Bildgröße, der relative Zoom und der gewählte Bildausschnitt erhalten.
- **SkyTrace-Ladeanzeige:** Eine kompakte animierte Bildfolge mit Spur und Bahnvergleich ersetzt den Ladekreis
  im laufenden Auftrag und den Punkt bei „Analysen“. Die Schleife zeigt den Ablauf symbolisch; der echte Fortschritt
  bleibt separat sichtbar. Bei reduzierter Bewegung erscheint ein ruhiges Symbol.

## 0.12.0 – 02.11.2026

### Neu
- **„Hauptordner durchsuchen“ kopiert keine Rohdaten mehr.** Liegen die Aufnahmen auf einer anderen Platte als der
  Datenordner (z. B. Stellina-Platte E: und AstroFlow auf C:), bindet der Import sie **am Ort** ein: AstroFlow liest die
  FITS-Dateien direkt von dort, es wird kein Speicher auf dem Datenlaufwerk belegt. Auf derselben Platte bleibt es beim
  Hardlink (kostet ebenfalls keinen Platz). Die Originale werden nie verändert oder gelöscht – auch nicht nach dem Stacken
  oder beim Löschen eines Objekts.
- Import-Ansicht: Hinweis, dass Hochladen über den Browser eine Kopie anlegt und für große Datenmengen auf demselben PC
  „Hauptordner durchsuchen“ besser ist.

### Behoben
- Platte mit eingebundenen Aufnahmen abgesteckt: Bearbeiten und Nachstacken aus dem vorhandenen Stack laufen weiter,
  nicht erreichbare Aufnahmen werden weder als gelöscht noch als fehlerhaft markiert und kommen dran, sobald die Platte
  wieder da ist – auch wenn die Platte schon vor der ersten Verarbeitung abgesteckt wurde (der Auftrag wartet und läuft
  danach automatisch weiter). Bereits berechnete Master-Darks/-Flats bleiben nutzbar, wenn die Kalibrierbilder auf der
  abgesteckten Platte liegen. Komplett neu stacken meldet klar, welcher Ordner fehlt. In der Aufnahmeliste steht
  „nicht erreichbar“.
- Der Import verlangte für Aufnahmen von einer anderen Platte bisher 20 GB Reserve zusätzlich zur vollen Datenmenge –
  das entfällt.

## 0.11.0 – 01.11.2026

### Neu
- **SkyTrace-Statistik** (SkyTrace → Statistik, auch über „Statistik“ in der Analysen-Übersicht): Kandidaten nach Objektart,
  häufigste zugeordnete Satelliten, Katalogabgleich je Quelle (Treffer / kein Treffer / nicht prüfbar mit Grund),
  Uhrzeit der Kandidaten, Kandidaten je Monat und die ergiebigsten Beobachtungen – filterbar nach Jahr. Mehrfach
  analysierte Beobachtungen zählen nur einmal (neueste vollständige Analyse).

## 0.10.1 – 01.11.2026

### Behoben
- **SkyTrace: Satellitennamen fehlten** („Satellit NORAD 51779“ statt Name): CelesTrak hatte die Namensabfrage für den
  Internetanschluss gesperrt (HTTP 403), weil jede Katalognummer einzeln abgefragt wurde und nach der Sperre jeder weitere
  Kandidat erneut anfragte. Die Zuordnung zur Bahn war davon nicht betroffen – nur der Name.
- Namen kommen jetzt aus einer **lokalen Kopie des ganzen CelesTrak-Satellitenkatalogs**. Sie wird nur bei Bedarf
  geladen und höchstens einmal am Tag erneuert; einzeln nachgefragt werden nur Nummern, die jünger sind als die Kopie.
  CelesTrak erfährt so auch nicht mehr, welche Satelliten in deinen Aufnahmen vorkamen. Stand der Kopie:
  Einstellungen → SkyTrace (Archivzeile).
- Gemäß den CelesTrak-Nutzungsregeln hält SkyTrace die Abfrage bei **jeder** Fehlerantwort (z. B. 301, 403, 404, 5xx)
  sofort an und zeigt den Grund im Satellitenabgleich des Kandidaten, im Laufstatus und unter Einstellungen → SkyTrace.
  Dort lässt sie sich nach Prüfung wieder freigeben. Ohne Verbindung oder bei unbrauchbarer Antwort wird nach
  15 Minuten erneut versucht; eine unbrauchbare Liste ersetzt nie die vorhandene Kopie.

## 0.10.0 – 01.11.2026

### Neu
- **Bildversionen einzeln löschen:** Im Tab „Versionen“ eines Objekts hat jede Version einen Papierkorb. Gelöscht werden
  Eintrag und Bilddateien dieser Version; Master-Stack und Rohdaten bleiben. Die einzige Version eines Objekts lässt sich
  so nicht löschen (dafür „Objekt löschen“).
- **Hauptordner durchsuchen zeigt nur noch Importierbares:** Gruppen, die schon vollständig in AstroFlow sind, werden
  ausgeblendet statt ausgegraut; ein Link unter der Liste blendet sie bei Bedarf wieder ein.

## 0.9.0 – 01.11.2026

### Neu
- **SkyTrace erkennt Satelliten jetzt zuverlässig:** Spuren werden über ihre Bahn einem Satelliten zugeordnet und mit
  Namen angezeigt, z. B. „Satellit STARLINK-1277“, „Raketenstufe SL-3 R/B“ oder „Trümmerteil“ (Namen aus dem
  CelesTrak-Katalog, nur die Katalognummer wird abgefragt). Kandidatenliste und Detailansicht zeigen die Objektart
  statt „K0001“ als Titel; neuer Filter „Satelliten“; die Bahntabelle nennt, ob die Bahn während der Belichtung passt.
- **Alte Läufe neu abgleichen:** „Zeitreihen aktualisieren“ oder offline für viele Läufe
  `engine/refresh_satellites.py <Lauf> …` (nur lokale Bahnarchive, keine Originalbilder nötig).

### Behoben
- **Satellitenabgleich fand fast nie etwas** (11 Treffer bei 173 Prüfungen in allen bisherigen Läufen): Stellina schreibt in `DATE-OBS`
  das *Ende* der Belichtung, der Abgleich suchte die 10 s danach. Außerdem gehen die Kamerauhren um einige Sekunden
  falsch. Jetzt wird die Belichtung richtig gelegt und ±20 s Uhrtoleranz zugelassen; bewertet werden Abstand quer zur
  Bahn, Richtung an der Durchgangsstelle und die nötige Zeit. Beispiel M31 (11.06.2022): 12 von 13 Spuren zugeordnet,
  vorher keine.

## 0.8.2 – 01.11.2026

### Behoben
- **Keine privaten Angaben mehr im Repository:** SkyTrace schlägt als Quellordner das Benutzerverzeichnis vor statt eines festen
  Laufwerkspfads (gespeicherte Auswahl bleibt), Prüfskripte lesen echte Beispieldaten aus `SKYTRACE_SAMPLES`, Dokumentation ohne
  Heimnetz-Adressen, Tests mit neutralen Koordinaten. Lokale Notizen für Agenten gehören in `AGENTS.local.md` (nicht im Repo).

## 0.8.1 – 01.11.2026

### Neu
- **README mit Rundgang:** 16 Screenshots aller Module (Galerie, Objektseite mit Bild-Tutor, Vorher/Nachher, SkyTrace,
  Sage-Enzyklopädie, Entdeckungen, Sammlung, Befehlspalette, Einstellungen) mit kurzen Beschreibungen; Sage-Abschnitt
  auf die Enzyklopädie aktualisiert.
- **Lizenzdatei** `LICENSE` (MIT; Detektormodell von SkyTrace weiter AGPL-3.0).

## 0.8.0 – 01.11.2026

### Neu
- **Bild-Tutor** (Einstellungen → Bilder → „Bild-Tutor“, Darstellung *Einsteiger* oder *Erfahren*): erklärt jede
  Auffälligkeit des Bildes mit Ursache und Tipps fürs nächste Mal und bewertet die Aufnahmenacht.
  - **Gerät** wird automatisch erkannt (Stellina, Vespera, Seestar, Dwarf, eVscope, Astrokamera); Tipps passen
    dazu (Filter, Wind, Tau, Bildfeldrotation azimutaler Montierungen). Stellina: kein Tau-Hinweis (eingebaute Heizung).
  - **Nacht**: Dämmerung (Sonnenstand), Mondphase/-höhe/-abstand und Objekthöhe – offline berechnet, Standort aus
    den Aufnahmen oder den Einstellungen. Dazu der Verlauf der Einzelaufnahmen (Himmel wird heller, Sterne
    verschwinden = Wolken, Sterne werden unschärfer, verzogene Sterne = Wind).
  - **Wetter** (optional): Wolken, Luftfeuchte/Taupunkt, Frost und Wind der Aufnahmenacht aus dem
    Open-Meteo-Archiv; gesendet werden nur der auf ~10 km gerundete Ort und das Datum.
  - **KI-Einschätzung** auf Knopfdruck: ein Vision-Modell (LM Studio oder OpenRouter) sieht das Bild mit allen
    Messwerten und ergänzt, was es sieht.
- **Farbverläufe im Himmel** werden erkannt (z. B. „rötlich nach rechts“) und beim Entwickeln automatisch
  ausgeglichen, ohne die Helligkeit zu ändern. In der Milchstraße, wo farbiger Himmel echter Nebel sein kann,
  gilt eine höhere Schwelle.

### Behoben
- Die Bildprüfung gab Bildern mit deutlichem Farbstich an einer Seite 10 von 10 Punkten (NGC 891: rötlicher
  rechter Rand durch Morgendämmerung im Juni). Ältere Bewertungen werden beim Öffnen am gespeicherten Bild
  nachgeprüft; „Mehr → Neu entwickeln“ gleicht den Verlauf aus.

## 0.7.0 – 01.11.2026

Fasst alles seit 0.6.0 zusammen (dazu auch die Kurzfassungen vom 29. bis 31.10. weiter unten).

### Schutz vor vollem Laufwerk

#### Behoben
- **Volles Datenlaufwerk legte alles lahm**: Der Import der ganzen Stellina-Platte (E:) hat die Aufnahmen
  nach C: kopiert – Verknüpfungen statt Kopien gehen nur auf demselben Laufwerk. C: lief voll, danach
  scheiterte jeder Auftrag, und die Fehler ließen sich nicht stoppen.
- Der Import rechnet jetzt vorher aus, wie viel kopiert werden muss, und lehnt ab, wenn danach weniger als
  20 GB frei blieben (mit Hinweis, weniger Gruppen zu wählen). Während des Kopierens hält er bei unter 5 GB an.
- Aufträge starten erst ab 5 GB freiem Speicher. Sinkt der freie Platz während eines Auftrags unter 2 GB
  oder ist die Platte voll, hält die Warteschlange an. Der Auftrag wartet dann und setzt nach dem Fortsetzen
  am letzten Zwischenstand fort. Ein Hinweis erscheint in der Seitenleiste und unter „Aktivität“.

#### Neu
- **Stacken und Endbearbeitung laufen parallel**: Sobald ein Objekt gestackt ist, wird es im Hintergrund
  entwickelt, und das nächste Objekt in der Warteschlange wird sofort gestackt. Höchstens ein fertiger
  Stack wartet auf die Endbearbeitung.
- **„Aufträge anhalten“ / „Aufträge fortsetzen“** unter „Aktivität“: bricht die laufende Bildverarbeitung ab
  (nichts geht verloren, das Stacking macht am letzten Zwischenstand weiter) und hält die Warteschlange an.

### Stacking-Verlauf

#### Neu
- **Regler „Stacking-Verlauf“ unter dem Bild**: zeigt dasselbe Objekt nach 1, 3, 10, 30, 100, 300 …
  Aufnahmen – mit denselben Einstellungen und genau demselben Ausschnitt wie das fertige Bild. Man sieht
  direkt, wie das Rauschen mit jeder weiteren Aufnahme sinkt. Standardmäßig steht der Regler auf dem
  fertigen Bild; Zoom und Ausschnitt bleiben beim Verschieben erhalten.
- Die Zwischenstände entstehen beim Stacken. Bei Objekten, deren Einzelbilder schon gelöscht sind, gibt es
  sie erst für künftige Stufen (z. B. „300“, sobald neue Nächte die Zahl überschreiten).
- Hinweise: Je Stufe dauert das Entwickeln etwas (Stellina-Format rund 11 s), die Zwischenstände belegen
  im Arbeitsordner etwa 40 MB je Stufe. Wurde das fertige Bild mit GraXpert oder StarNet bearbeitet,
  werden die Stufen mit den eigenen Verfahren entwickelt (steht dann unter dem Regler).

### Ordner wählen statt Pfad eintippen

#### Neu
- **Stacking auf der Grafikkarte**: Ausrichten und Ausreißer-Erkennung laufen jetzt auf der GPU, wenn
  `pyopencl` installiert ist. Das funktioniert mit AMD-, NVIDIA- und Intel-Karten. Gemessen mit
  219 Stellina-Aufnahmen auf einer Radeon RX 9070 XT: Stacking 22 statt 67 Sekunden, der ganze Durchlauf
  49 statt 96 Sekunden. Das Ergebnis weicht im Mittel um weniger als ein Tausendstel des Bildrauschens ab.
  Ein- und ausschalten unter Einstellungen → Bilder → System. Ohne geeignete Karte oder bei einem
  Fehler rechnet wie bisher der Prozessor.
- **Hauptordner-Suche viel schneller**: Bereits bekannte Aufnahmen erkennt AstroFlow am
  Beobachtungsordner und Dateinamen (Stellina: Datum, Uhrzeit und Objekt im Namen), ohne die Datei zu
  lesen. Neue Beobachtungsordner werden nur stichprobenartig angelesen, einmal Geprüftes wird gemerkt.
  Gemessen auf der Stellina-Platte (31 718 FITS): früher rund 19 Minuten, jetzt 56 Sekunden beim ersten
  und gut 1 Sekunde bei jedem weiteren Suchlauf.
- **„Hauptordner durchsuchen“ mit Ordnerauswahl**: Statt einen Pfad einzutippen, öffnet
  „Ordner wählen …“ einen Dialog mit Laufwerken, anklickbarem Pfad und Unterordnern. Er zeigt
  auch, wie viele FITS-Dateien und Bilder im Ordner liegen. Die Auswahl startet die Suche sofort,
  „Erneut durchsuchen“ wiederholt sie. Das funktioniert auch vom Handy oder einem anderen PC im
  Heimnetz, denn angezeigt werden die Ordner des Rechners, auf dem AstroFlow läuft.
- SkyTrace nutzt denselben Dialog für den Beobachtungsordner (jetzt auch mit Laufwerkswechsel).
- **Schnellere Seitenwechsel**: Die Objektliste (Galerie, Übersicht, Statistik) lädt in rund 0,1 statt
  1,8 Sekunden, die Statusabfrage im Hintergrund in wenigen Millisekunden statt 0,4 Sekunden.

#### Behoben
- **Stacken schneller**: Das Aussortieren von Ausreißern rechnet schneller, und die Hotpixel-Korrektur
  wird je Aufnahme nur noch einmal statt zweimal berechnet. Ein Durchlauf mit 219 Stellina-Aufnahmen
  ist dadurch etwa 13 % schneller, das Ergebnis bleibt bitgenau gleich.
- **Farbkalibrierung schneller**: Die Gaia-Sternfarben kommen jetzt zuerst von Spiegelservern in
  Heidelberg (GAVO, ARI) statt vom ESA-Archiv. Der Schritt „Gaia-Sternfarben abfragen“ dauert dadurch
  etwa 1 Sekunde statt rund 2 Minuten. Ist ein Spiegel nicht erreichbar, wird wie bisher die ESA gefragt.
- **Fertige Bilder anderer Programme nicht mehr als Rohbilder stacken**: Bei M17 lagen im
  Stellina-Beobachtungsordner neben den Rohbildern vier fertige Bilder aus Astro Pixel Processor. Sie
  wurden als eigene Aufnahmen eingelesen und ergaben zwei zusätzliche Objekte „M17 Omeganebel“, die auch
  an Sage und SkyTrace gingen. Fertige Stacks (`NUMFRAME`/`STACKCNT`/`NCOMBINE` > 1, `INTEGRAT`) und
  Farbbilder mit drei Ebenen erkennt AstroFlow jetzt am Header und lässt sie beim Stacken aus.
- SkyTrace-Einstellungen: Beim schnellen Wechseln der Einstellungsseiten trat gelegentlich ein
  Skriptfehler auf (Archivstatus wurde in eine nicht mehr angezeigte Seite geschrieben).

### Bildqualität wie im Astrobiscuit-Workflow

Anlass: Astrobiscuit erreicht mit Smart-Teleskopen sehr saubere Bilder über
Astro Pixel Processor → GraXpert → StarNet2 → Affinity. AstroFlow übernimmt die
wirksamen Schritte automatisch.

#### Neu
- **GraXpert (KI) eingebunden** – optional, kostenlos, Open Source.
  - **KI-Hintergrund** entfernt Lichtverschmutzungsverläufe, ohne großflächige Nebel
    abzutragen. Bisher erledigte das ein Polynom, das bei höherem Grad Nebel mit abtrug.
  - **KI-Entrauschen** arbeitet auf dem linearen Stack, vor dem Strecken.
  - Läuft einmal je Entwicklung, das Ergebnis wird je Objekt zwischengespeichert.
    Schlägt GraXpert fehl, nutzt AstroFlow die eigenen Verfahren und zeigt den Grund an.
  - Einstellungen → Bilder → „GraXpert (KI)“: Modus (Hintergrund + Entrauschen / nur
    Hintergrund / nur Entrauschen / aus), Grafikkarte, Programmpfad. AstroFlow findet
    eine normale Installation automatisch.
  - Je Objekt unter „Optionen“ abweichend einstellbar. Die Bilddetails zeigen, was
    angewendet wurde.
  - Ergebnis M64: Restgradient −90 %, Farbrauschen −37 %, dunkler Himmel; die
    diagonalen Rauschschlieren aus dem Stack sind fast verschwunden. M3: Restgradient
    halbiert, Farbrauschen −35 %.
- **Nebel mit StarNet getrennt bearbeitet** (Emissions-, Reflexionsnebel,
  Supernova-Überreste). Der Nebel wird ohne Sterne gestreckt, die Sterne kommen
  verkleinert zurück. Dadurch tritt der Nebel deutlich hervor und geht nicht mehr im
  Sternfeld unter (NGC 7000). Die Trennung läuft nur mit installiertem StarNet. Fehlt
  es, bleibt sie aus; die eigene Trennung wird nicht mehr automatisch genutzt.
  Galaxien und Sternhaufen bleiben ohne Trennung, weil sie bei Haufen den Kern ausbrennt.
- **Endbearbeitung für Nebel** (wie der letzte Schliff in Affinity):
  - hebt Strukturen von 4–64 px an (Filamente, Wände, Dunkelwolken), nur im Objekt,
    nicht im Himmel und nicht an Sternen;
  - „Vibrance“ sättigt blasse Farben stärker als bereits kräftige;
  - die Qualitätskontrolle begrenzt die Sättigung weiterhin.
- **„Alle neu entwickeln“** in der Galerie: Alle Objekte werden aus ihrem
  gespeicherten Master-Stack neu bearbeitet, ohne Stacking und ohne Rohdaten. Die
  bisherigen Bilder bleiben als ältere Versionen erhalten.
- Objektoptionen „Sterne getrennt bearbeiten“: wie Profil / nur mit StarNet /
  StarNet oder eigene Trennung / eigene Trennung / nein.

#### Behoben
- **StarNet-Installation** schlug fehl („exit status 4294967295“ bzw. „requires the
  'imagecodecs' package“):
  - StarNet 2.6 speichert LZW-komprimierte TIFFs; dafür ist jetzt `imagecodecs` in
    `requirements.txt` eingetragen.
  - Das Probebild ist größer.
  - Fehlermeldungen zeigen StarNets eigene Ausgabe.

#### Hinweis zum Aktualisieren
- `.venv\Scripts\pip install -r requirements.txt` ausführen (neu: `imagecodecs`).
- GraXpert von https://github.com/Steffenhir/GraXpert/releases/latest installieren.
  Beim ersten Lauf lädt es seine KI-Modelle selbst herunter.
- Danach in der Galerie „Alle neu entwickeln“ wählen.

## Frühere Versionen (Kurzfassung)

- **31.10.2026** – Import: Hauptordner (z. B. ganze Stellina-Platte) durchsuchen und
  gezielt importieren; bei mehr als 10 FITS nur FITS übernehmen; vorhandene Rohdaten
  melden. Speicherbelegung anzeigen und aufräumen. Sage-Startseite als Portal.
  Layout-Test im Browser.
- **30.10.2026** – Sensorglühen als 2D-Karte, Kernschutz gegen ausgebrannte Zentren,
  Objekttyp aus dem ASTAP-Katalog. Stellina-Verlaufsbilder zusammengefasst und
  Rohdaten zugeordnet. Verzogene Sterne absolut aussortieren; schonendere Entwicklung
  bei schwachem Signal, weniger Glätten. Darstellung auf dem Handy verbessert.
- **29.10.2026** – Gemeinsamer Import für Rohaufnahmen und fertige Bilder. Sage 2.0
  (Enzyklopädie, Recherche, Beobachtungsgedächtnis). Beobachtungsstatistik.
  SkyTrace: blinkende Flugzeuge erkennen, Analysen löschbar. Späte Uploads automatisch
  nachstacken.
- **28.10.2026** – **AstroFlow 0.6**: SkyTrace und Sage als Module unter einer
  Oberfläche; nach dem Stacken automatisch SkyTrace und Entdeckungen mit Erfolgen.
  Modellauswahl per Dropdown, Zugriff im Heimnetz.
- **AstroFlow 0.5** – Automatische Pipeline von FITS-Rohbildern zum fertigen
  Astrofoto mit Web-Oberfläche.
