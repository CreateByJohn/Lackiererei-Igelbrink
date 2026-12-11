# DESIGN.md – Lackiertechnik Igelbrink

Stand: Runde 32 und Cleanup/Launch-Check (10.12.2026). Alle Werte im Browser gemessen (375 px / 1440 px). **Diese Datei ist verbindlich:** Bei Text- oder Bildänderungen bleiben Schriftgrößen, Kacheltypen, Bildformate und Köpfe gleich, es werden keine neuen Größen erfunden.

## Schrift

- Variante 1 „Scharf geschnitten“: **Red Hat Display** für Überschriften, **Red Hat Text** für den Fließtext (`css/tokens.css`).
- Überschriften h1–h4: Gewicht 500. Die H1 ist größer, der Stil bleibt gleich.
- Vorlage für alle Überschriften: „Weitere Leistungen rund um Ihr Fahrzeug“ (Startseite) mit dem Untertitel darunter.
- Untertitel (`.sec-head__lead`, `.more__lead`, `.ab__lead`): Red Hat Text 400, Farbe `--muted`. So ist er dünner und heller als der Titel.
- Freie Fließtexte (außerhalb von Karten, `.prose`) stehen zentriert. Listen in Karten bleiben linksbündig.
- „und“ statt „&“ in neuen Texten (bestehende „&“ werden im Lektorat ersetzt).

### Schriftgrößen (verbindlich)

Die Größen kommen nur aus `css/base.css`/`components.css` und `--h-scale` (.94) in `tokens.css`. Kein Text bekommt eine eigene Größe im HTML.

| Element | Klasse | Schrift / Gewicht | mobil 375 px | Desktop 1440 px |
|---|---|---|---|---|
| H1 Startseite | `.hero h1` | Display 500 | 37,6 px | 69,2 px |
| H1 Unterseiten | `.page-hero h1` (auch Karriere-Kopf) | Display 500 | 30,1 px | 39,3 px |
| Abschnittstitel H2 | `.sec-head h2` | Display 500 | 31,6 px | 51,1 px |
| Augenbraue | `.eyebrow` | Text 600, Versalien, Sperrung .16em | 13,6 px | 13,6 px |
| Untertitel | `.sec-head__lead`, `.ab__lead` | Text 400, `--muted` | 16,8 px | 19,2 px |
| Kopf-Text Startseite | `.hero__lead` | Text 400 | 16,8 px | 20 px |
| Kopf-Text Unterseiten | `.page-hero__lead` | Text 400 | 16 px | 16 px |
| Erster Absatz freier Text | `.prose p:first-of-type` | Text 400 | 17,6 px | 20 px |
| Fließtext | `body`, `.prose p` | Text 400, Zeilenhöhe 1,6 | 17 px | 17 px |
| Titel weiße Infobox | `.fact strong` (Typ E) | Display 700 | 20,8 px | 20,8 px |
| Text weiße Infobox | `.fact > span` | Text 400 | 15,7 px | 15,7 px |
| Text weiße Infobox „Was ist …?“ | `.tiles-std .facts--intro .fact > span` | Text 400 | 17 px | 17 px |
| Titel Glaskachel Schwerpunkte / Weitere Leistungen | `.cards--5 .glass-tile h3`, `.cards--more .glass-tile h3` (Typ A) | Display **700** (seit Runde 31) | 17,9 px | 21,6 px |
| Titel Glaskachel Porträts | `.svc--link .glass-tile h3` (Typ A, Über uns) | Display 400 | 17,9 px | 21,6 px |
| Titel Prozess-Glaskachel | `.process--glass .process__body h3` (Typ C) | Display 400 | 17,9 px | 21,6 px |
| Text Glaskachel | `.glass-tile__txt` | Text 400, `--on-glass-muted` | 13,8 px | 13,8 px |
| Stichpunkte Prozess-Glaskachel | `.process__list li` | Text 400 | 14,1 px | 14,1 px |
| Titel Leistungskarte | `.lk__body h3` (Typ B, auch Unfall-Ablauf) | Display 700 | 18,4 px | 18,4 px |
| Text Leistungskarte | `.lk__rows p` (Typ B, auch Unfall-Ablauf) | Text 400, `--muted` | 14,4 px | 14,4 px |
| Nummer Unfall-Ablauf | `.lk__num` | Display 600, weiß auf `--accent-strong`, Kreis 32 px | 16 px | 16 px |
| Titel Ablaufkarte weiß | `.process .process__body h3` (Typ F) | Display 700 | 20,8 px | 20,8 px |
| Text Ablaufkarte weiß | `.process .process__body p` (Typ F) | Text 400 | 15,7 px | 15,7 px |
| Titel Fachwissen | `.know__body h3` (Typ G) | Display 500 | 21,6 px | 27,2 px |
| Schritt Fachwissen | `.steps-v b` / `span` (Typ G) | Text 700 / 400 | 17 px | 17 px |
| Bewertung Text | `.q blockquote p` | Text 400 | 17,6 px | 19,8 px |
| Bewertung Name | `.q figcaption b` | Text 700 | 15,2 px | 15,2 px |
| Gesamtnote | `.rvx__score b` | Display 700, weiß | 38,4 px | 38,4 px |
| Marko-Banner | `.mbanner__body h2` / `.mbanner__quote` | Display 500 / Text 400 | 27,2 / 17,3 px | 38,4 / 17,3 px |

## Köpfe (Hero-Sektionen, verbindlich)

Drei Varianten, alle bildschirmfüllend (`--page-hero-h` = `100svh + 1px`) und unter die Navigationspille geschoben (`margin-top: calc(var(--hdr) * -1)`):

| Kopf | Klasse | Wo | Inhalt (Reihenfolge) |
|---|---|---|---|
| Startseite | `.hero` / `.hero__frame` | index.html | Foto-Slider, Augenbraue, H1 „Karosserie. Lack. Perfektion.“, Unterzeile, `.hero__lead`, Buttons, Partner-Leiste `.hero-partners`, Stempel |
| Unterseite | `.page-hero` / `.page-hero__frame` | alle Leistungs- und Infoseiten | ein Foto (`.page-hero__img`), Augenbraue „Serviceleistungen in Dülmen“, H1 (Leistungsname), `.page-hero__lead` (2–3 Sätze), Button(s) |
| Karriere | `.career--head` | karriere.html | wie Unterseite, Werte identisch zu `.page-hero` |

- **Text-Lage:** linke Kante = Inhaltskante (`--hero-pad-l`), oben ausgerichtet (`--head-rows`), beginnt frühestens unter der Navigation (`--head-pad-t`) und endet über dem Scroll-Hinweis (`--head-pad-b`). Textspalte höchstens 62ch.
- **Verlauf:** Navy radial aus der Ecke links oben (`--grad-hero` Startseite, `--grad-page-hero` Unterseiten). Nicht pro Seite ändern.
- **Fotos:** Querformat, mind. 1600 px breit, als `-1000/-1600` (jpg + webp). Das Motiv liegt rechts, links bleibt Platz für den Text.
- **Kopf-Text:** 2–3 Sätze. Längere Texte gehören in den ersten Abschnitt, nicht in den Kopf (sonst rutscht der Button unter den Scroll-Hinweis).
- **Buttons:** höchstens zwei; Reihenfolge „Online-Termin“ (`.btn`) vor Zweitaktion (`.btn--glass`).

## Kacheln (verbindlich, damit keine abweichenden Größen mehr entstehen)

Stand nach Runde 21. Alle Werte sind im Browser bei 375 px und 1440 px nachgemessen. Neue Kacheln nehmen einen der Typen unten und **erfinden keine eigenen Größen**. Grenzen: mobil bis 760 px, Desktop ab 761 px, Raster-Wechsel bei 1100/1101 px.

### Übersicht

| Typ | Klasse | Wo | Aussehen |
|---|---|---|---|
| A | `.svc` + `.glass-tile` | Startseite „Unsere Schwerpunkte“ (`.cards--5`), „Weitere Leistungen“ (`.cards--more`, auch auf glas-service und smart-repair als `.cards--trio`), Über uns Porträts (`.svc--link`) | Foto füllt die Kachel, dunkle Glaskachel unten mit oranger Symbol-Plakette oben |
| B | `.lk` | service.html (Serviceleistungen) | Foto links, weiße Textkarte rechts mit oranger Oberkante und IL-Symbol oben rechts |
| B-Ablauf | `.lk-list.lk-list--steps` | unfallinstandsetzung.html „Ablauf im Detail“ (in `.tiles-std`) | wie B, mit Nummer vor dem Titel, Fließtext, Foto so hoch wie die Textkarte |
| C | `.process--glass` | Startseite „Unfall gehabt? Wir kümmern uns um alles.“ | Navy-Karte mit Foto, Glaskachel mit Nummer oben mittig und hellem IL-Symbol unten rechts, je drei kurze Stichpunkte |
| F | `.process` (ohne `--glass`) | fahrzeuglackierung.html „So läuft Ihre Fahrzeuglackierung bei uns ab“ | weiße Karte, Foto oben (4 : 3), Nummer am Bildrand, Titel und ein Satz |
| G | `.know` (`.know--rev` = Bild rechts) | fahrzeuglackierung.html „So finden wir Ihren exakten Farbton“, „Glasurit Reihe 100“ | Text mit nummerierten Schritten (`.steps-v`) links, Foto rechts |
| H | `.rvx` + `.q` | Startseite „Das sagen unsere Kunden über uns“ | Navy-Leiste mit Gesamtnote, darunter 2 × 2 weiße Zitatkarten |
| I | `.reveal` | Über uns „Unser Betrieb in Bildern“ | Bildraster 3 × 2 (mobil 2 Spalten), Bilder drehen sich beim Hereinscrollen ein |
| E | `.facts` + `.fact` | Leistungslisten (`.facts--services`), „Gut zu wissen“/„Wann es sich eignet“ (`.faq4`), „Ihr Vorteil“ (`.facts--vorteil`), Unfall „Was ist …?“ (`.facts--intro`), Kundengruppen | weiße Infobox mit oranger Oberkante, Titel + Text, ohne Bild |
| D (nur mobil) | `::after` auf `.sec-head`, `.more`, `.ab2__text`, `.ab2__band` | Köpfe mit Untertitel, „Über uns“, „Weitere Leistungen“, Kennzahlen-Band | weiße Glas-Textkachel mit oranger Oberkante und IL-Symbol oben rechts |

### Gemeinsame Regeln

- **Glas (A, C):** `background: linear-gradient(var(--glass-row), var(--glass-row)), var(--glass-tile-tint)`, `backdrop-filter: blur(8px) saturate(1.3)`, `box-shadow: var(--sh-glass)` (heller Innenrand 1 px plus Schlagschatten), Ecken `--radius-tile` (16 px). Schrift weiß, Fließtext `--on-glass-muted`.
- **Weiße Karten (B):** Ecken `--radius` (20 px), Oberkante `--card-top` (3 px Orange), Schatten `--sh-2`.
- **IL-Symbol:** immer 30 px breit. Auf hellem Grund `assets/img/il-symbol.svg`, auf Glas oder Foto `il-symbol-hell.svg`.
- **Abstände innen:** Symbol bzw. Nummer → Titel → Text → Button sind **sichtbar gleich weit**: mobil ca. 14 px, Desktop 16 px (`--tile-gap`). Am Desktop schneidet `text-box: trim-both cap alphabetic` Titel und Text auf Buchstabenhöhe zu. So gilt der Abstand von Buchstabe zu Buchstabe. Firefox kann das nicht und behält etwas größere Abstände (Rückfall in Runde 15).
- **Mobil ist alles mittig**, außer Stichpunktlisten (`.fact__bullets`, `.process__list`), Formularen und Rechtstexten.
- **Rasterbreite:** Standard höchstens **1080 px** (`--tile-max`), zentriert. Ausnahmen: „Weitere Leistungen“ ab 1101 px bis **1240 px**, damit „Hohlraumkonservierung“ einzeilig bleibt; Leistungskarten (`.lk-list`, auch Unfall-Ablauf) nutzen die volle Inhaltsbreite. Neue Kachel-Sektionen bekommen `tiles-std`.
- **Lücke zwischen Kacheln:** `--card-gap` (14–18 px).

### Typ A – Bildkachel mit Glas (`.svc` / `.glass-tile`)

```html
<article class="svc">
  <div class="svc__media"><span class="wm" aria-hidden="true"></span>
    <picture class="svc__img">…</picture>
    <div class="glass-tile">
      <span class="glass-tile__ico" aria-hidden="true"><svg viewBox="0 0 24 24">…</svg></span>
      <h3 id="svc-title-1">Unfallinstandsetzung</h3>
      <p class="glass-tile__txt">Kurzer Satz, höchstens zwei Zeilen.</p>
      <a class="btn btn--glass btn--small" href="…" aria-describedby="svc-title-1">Mehr erfahren</a>
    </div>
  </div>
</article>
```

| | mobil (375 px) | Desktop (1440 px) |
|---|---|---|
| Raster | 1 Spalte | `.cards--5`: 5 Spalten (ca. 253 px), `.cards--more`: 4 Spalten bis 1240 px, `.cards--trio`: 3 Spalten bis 1020 px, **`.cards--trio.cards--trio-wide`** (Leistungen Autoglas und Smart Repair): 3 Spalten bis 1240 px, Seitenverhältnis 1 : 1,12, Tablet 3 : 4; bis 1100 px je 2 Spalten (trio: 3) |
| Glaskachel | 14 px Rand zum Foto, Innenabstand 32 / 20 / 18 px | Innenabstand 28 / 12 / 14 px |
| Symbol | Kreis 48 px, Symbol 24 px, Orange `--accent`, ragt 24 px über die Oberkante | gleich |
| Titel h3 | Red Hat Display ca. 1,12 rem (17,9 px); **Gewicht 700** in Schwerpunkte und Weitere Leistungen, 400 bei Porträts | ca. 1,35 rem (21,6 px); **700** in Schwerpunkte und Weitere Leistungen, 400 bei Porträts |
| Abstände | Symbol → Titel 10 px, Titel → Text 9 px | Symbol → Titel 16 px, Titel → Text 16 px (gemessen 1180–1920 px, Runde 31) |
| Text | ca. 0,86 rem, `--on-glass-muted` | gleich |
| Button | `btn--glass btn--small`, mittig | gleich, sitzt unten |

- Das Schriftzug-Logo (`.wm`) steht unten im Foto. Die Glaskachel hält Abstand darüber und deckt es nie ab.
- Ohne Link (Porträts auf ueber-uns, Leistungskacheln Autoglas/Smart Repair) entfällt der Button, der Rest bleibt gleich.
- **Titel und Text auf gleicher Höhe:** In `.cards--trio-wide` ist die Titelzeile ab 821 px immer zwei Zeilen hoch, einzeilige Titel stehen darin senkrecht mittig. Titel daher höchstens zwei Zeilen lang (lange Wörter mit `&shy;` trennbar machen).
- **Video statt Foto** (nur eine Kachel pro Bereich, Startseite Schwerpunkt Fahrzeuglackierung): `<span class="svc__img svc__video" aria-hidden="true"><video muted loop playsinline preload="metadata" poster="…">`. Läuft nur, solange sichtbar (`js/main.js`). Video: H.264, ohne Ton, ohne Metadaten (GPS!), höchstens ca. 1 MB, Poster als WebP.
- Zusätze nur für mobil mit `<span class="only-mobile">`, z. B. „Classic Cars<span class="only-mobile"> / Oldtimer</span>“.

### Typ B – Leistungskarte (`.lk`, service.html)

```html
<article class="lk">
  <div class="lk__img"><span class="wm" aria-hidden="true"></span><picture>…</picture></div>
  <div class="lk__body"><img class="lk__mark" src="assets/img/il-symbol.svg" width="44" height="25" alt="" aria-hidden="true">
    <h3>Karosseriebau</h3>
    <div class="lk__rows"><p>…</p><p>…</p></div>
    <div class="lk__actions"><a class="lk__more" href="karosseriebau.html">Mehr erfahren</a></div>
  </div>
</article>
```

| | mobil | Desktop |
|---|---|---|
| Liste | 1 Spalte | `.lk-list` 2 Spalten, Lücke `--card-gap` |
| Aufbau | Foto oben (16:9), darunter die Textkarte, 12 px Lücke | Foto links (mind. 220 px hoch, Ecken 20 px, `--sh-2`), 12 px Lücke, Textkarte rechts |
| Textkarte | Innenabstand 46 / 22 / 20 px, alles mittig | Innenabstand 22 / 64 / 20 / 24 px (rechts Platz für das Symbol), linksbündig |
| IL-Symbol | oben rechts, 18 px vom Rand | oben rechts, 20 px vom Rand |
| Titel h3 | Red Hat Display 1,15 rem (18,4 px), **Gewicht 700**, Navy | gleich |
| Text | 0,9 rem, `--muted` | gleich |
| „Mehr erfahren“ | Textlink `.lk__more` (0,88 rem, 500, `--muted`, Pfeil →); darüber eine dezente orange Linie (Verlauf, max. 240 px, Deckkraft .65) | Textlink ohne Linie; Hover `--accent-strong`, Pfeil rückt 3 px |

- Vor den Titeln stehen keine Symbole. Es gibt keinen Button „Termin anfragen“.
- Foto und Schriftzug ergeben mit dem IL-Symbol oben rechts eine Diagonale.

### Typ C – Prozess-Glaskachel (`.process--glass`, Startseite)

```html
<ol class="process process--glass">
  <li class="process__step">
    <div class="process__media"><span class="wm" aria-hidden="true"></span><picture>…</picture></div>
    <div class="process__body"><img class="process__mark" src="assets/img/il-symbol-hell.svg" width="44" height="25" alt="" aria-hidden="true">
      <h3>Schadenaufnahme &amp; Beratung</h3>
      <ul class="process__list"><li>…</li><li>…</li><li>…</li></ul>
    </div>
  </li>
</ol>
```

| | mobil | Desktop |
|---|---|---|
| Raster | 1 Spalte (bis 640 px) | 5 Spalten, Lücke 18 px; bis 1100 px 2 Spalten |
| Karte | Navy (`--navy`), Ecken 20 px, `--sh-2`, Foto füllt die Karte mit Verlauf `--foot-grad` | gleich |
| Glaskachel | 10 px Rand, beginnt 170 px unter der Oberkante, Innenabstand 37 / 16 / 46 px | beginnt `clamp(170px, 14vw, 210px)` unter der Oberkante, Innenabstand 39 / 16 / 46 px |
| Nummer | Kreis 46 px (`--process-badge`), `--accent-strong`, mittig auf der Oberkante der Glaskachel, zählt per CSS-Counter | gleich |
| Titel h3 | Display ca. 1,12 rem, Gewicht 400, mittig | ca. 1,35 rem, mittig |
| Titel → Liste | 13 px | 15 px |
| Liste | 0,88 rem, `--on-glass-muted`, linksbündig, **je genau 3 kurze Punkte** (ca. 25–40 Zeichen), damit alle Karten gleich hoch sind (1440 px: alle 497 px) | gleich |
| IL-Symbol | hell, 30 px, unten rechts 14 px vom Rand (unten 46 px frei) | gleich |

### Typ B-Ablauf – Unfallinstandsetzung „Ablauf im Detail“ (`.lk-list--steps`)

Typ B mit Nummer, Fließtext und großem Foto. Die fünf Schritte entsprechen den fünf Karten auf der Startseite (Typ C); dort stehen nur Stichpunkte, hier der ausführliche Text.

```html
<div class="lk-list lk-list--steps">
  <article class="lk">
    <div class="lk__img"><span class="wm" aria-hidden="true"></span><picture>…</picture></div>
    <div class="lk__body"><img class="lk__mark" src="assets/img/il-symbol.svg" width="44" height="25" alt="" aria-hidden="true">
      <h3><span class="lk__num" aria-hidden="true">1</span>Schadenaufnahme &amp; Beratung</h3>
      <div class="lk__rows"><p>…</p><p>…</p></div>
      <div class="lk__actions"><a class="lk__more" href="…">Mehr zum …</a></div>   <!-- optional -->
    </div>
  </article>
</div>
```

| | mobil (bis 640 px) | Tablet (641–1100 px) | Desktop (ab 1101 px) |
|---|---|---|---|
| Raster | 1 Spalte, Foto oben 4 : 5 | 1 Spalte, Foto links mind. 300 px hoch | 2 Spalten, volle Inhaltsbreite; ungerade letzte Kachel mittig mit halber Breite |
| Foto | volle Breite | so hoch wie die Textkarte | so hoch wie die Textkarte, **mind. `clamp(400px, 30vw, 500px)`** – Foto und Textkarte sind immer gleich hoch, nichts ragt über |
| Nummer | Kreis 32 px, `--accent-strong`, vor dem Titel | gleich | gleich |
| Text | wie Typ B (0,9 rem, `--muted`), Absätze `<p>` | gleich | gleich |

- **Texte einer Reihe etwa gleich lang halten** (Desktop ca. 300–450 Zeichen), sonst entsteht unter der kürzeren Karte Leerraum.
- Kein festes Seitenverhältnis am Desktop (`aspect-ratio` hatte in Runde 28 je nach Breite Überlappungen erzeugt). Das Foto wird per `object-fit: cover` zugeschnitten; Hochformat-Fotos (3 : 4) zeigen am meisten.

### Typ F – Ablaufkarte weiß (`.process`, Fahrzeuglackierung)

| | mobil (bis 640 px) | Desktop |
|---|---|---|
| Raster | 1 Spalte, Foto 112 px breit links | 5 Spalten (bis 1100 px 3) |
| Foto | Vorschau links | oben 4 : 3 (in `.tiles-std` 16 : 9) |
| Titel | Display 700, 1,3 rem | gleich |
| Text | ein Satz, 15,7 px | gleich |

### Typ G – Fachwissen (`.know`)

Text mit Titel und nummerierten Schritten (`ol.steps-v`), daneben ein Foto (`.know--rev` = Foto rechts). Foto am Desktop 4 : 5, mobil 4 : 3, mit leichtem Parallax. Schritte: Titel fett (`b`), Erklärung darunter (`span`), höchstens fünf Schritte.

### Typ H – Bewertungen (`.rvx` / `.q`)

- **Leiste** `.rvx__sum`: Sterne (gefüllt, `--star-on`), Gesamtnote „5,0 von 5“, Anzahl „NN Google-Bewertungen“, Stand-Datum, Button „Alle Bewertungen lesen“ (Google-Profil).
- **Karten** `.q` 2 × 2 (mobil 1 Spalte), über Subgrid gleich hoch: Sterne oben, Zitat, darunter Initiale, Name und „Google-Bewertung · Monat Jahr“.
- **Texte wörtlich** aus Google, auch mit Tippfehlern; Absätze als eigene `<p>` (Abstand 0,6 em). Keine erfundenen oder gekürzten Bewertungen. Höchstens vier Karten; zwei lange Bewertungen in dieselbe Reihe setzen.
- Neue Bewertung = Karte ersetzen, Stand-Datum in der Leiste mitpflegen.

### Typ I – Galerie „Unser Betrieb in Bildern“ (`.reveal`)

- Genau **6 Bilder** (Desktop 3 × 2, mobil 2 Spalten), Bildformat **4 : 5**, Dateien `-600/-1200`, jpg + webp.
- Alt-Text beschreibt das Motiv; keine Bildunterschriften.

### Typ E – weiße Infobox (`.facts` / `.fact`)

```html
<ul class="facts facts--3 facts--even facts--services">   <!-- oder: facts--even faq4 / facts--even facts--vorteil -->
  <li class="fact"><strong>Titel</strong><span>Ein bis drei Sätze.</span></li>
</ul>
```

| | mobil | Desktop |
|---|---|---|
| Raster | 1 Spalte | `.facts--services` 3 Spalten (bis 1100 px 2), `.faq4` 2 × 2, `.facts--vorteil` 1 Box, so breit wie `.cards--trio` (1020 px) |
| Box | weiß (`--surface`), Ecken `--radius`, Oberkante `--card-top`, Schatten `--sh-2`, Innenabstand `--card-pad` | gleich |
| Titel → Text | `--card-title-gap` (8 px) | gleich |
| Ausrichtung | mittig in `.faq4` und `.tiles-std`, sonst linksbündig | gleich |
| Text in `.faq4` | Fließtext (`<span>`), keine Stichpunkte, 3–4 Sätze, ca. 250–320 Zeichen je Box (Unterbodenschutz, Runde 30) | gleich |

- Die Boxen einer Reihe sind über Subgrid gleich hoch. **Gleiche Abstände Text → Unterkante** gibt es nur, wenn die Texte einer Reihe gleich viele Zeilen haben: Texte einer Reihe daher etwa gleich lang halten (Desktop 3 Zeilen, ca. 180–200 Zeichen in `.faq4`).
- Keine Symbole vor den Titeln (Ausnahme: `.facts--intro` und Kundengruppen mit `.fact__ico`).

## Bilder in Kacheln (damit ein Bildtausch das Design nicht ändert)

Alle Kachel-Bilder füllen ihren Rahmen mit `object-fit: cover`. Die Größe der Kachel hängt **nie** vom Bild ab, nur vom Kacheltyp. Ein neues Bild braucht daher nur das passende Format und das Motiv in der Mitte.

| Kacheltyp | Rahmen | Bild liefern als | Dateien |
|---|---|---|---|
| Kopf Unterseite (`.page-hero__img`) | bildschirmfüllend, Parallax | Querformat, Motiv rechts | `-1000/-1600` |
| A Schwerpunkte / Weitere Leistungen | 3 : 4 bzw. 4 : 5 (Desktop), 4 : 3 (Tablet) | Hochformat 3 : 4, Motiv mittig, unten Platz für die Glaskachel | `-600/-1200/-1600` |
| B Leistungskarte / B-Ablauf | Höhe der Textkarte | Hochformat 3 : 4 | `-600/-1200` |
| C Prozess-Glaskachel | ganze Karte, oberes Drittel sichtbar | Hochformat, Motiv **oben** | `-600/-1200` |
| F Ablaufkarte weiß | 4 : 3 | Querformat 4 : 3 | `-600/-1200` |
| G Fachwissen | 4 : 5 (Desktop) / 4 : 3 (mobil) | Hochformat 4 : 5, Motiv mittig | `-600/-1200/-1600` |
| I Galerie | 4 : 5 | Hochformat 4 : 5 | `-600/-1200` |

- **Bildausschnitt:** Liegt das Motiv nicht mittig, wird der Ausschnitt in `components.css` über eine Regel mit dem Dateinamen gesetzt, z. B. `.svc__img img[src*="177-hub-marko-karosserie"]{object-position:62% 50%}`. **Wird das Bild unter neuer Nummer ersetzt, diese Regel mit anpassen oder entfernen.** Aktuell: 177 (Schwerpunkt Karosseriearbeiten), 179 (Team am Firmenwagen, Typ C und B-Ablauf).
- Austausch unter **gleichem Dateinamen** ändert nichts am Code (siehe `bilder-uebersicht.html`). Nur bei neuer Nummer müssen HTML (`src`, `srcset`, `alt`) und ggf. die Ausschnitt-Regel angepasst werden.
- Fotos ohne EXIF/GPS ausliefern; Originale in `bilder-originale/`.

## Zertifikate und Partner

- **Zertifikate:** Karussell `.marquee` mit Kacheln `.mq-item` (Button, öffnet die Lightbox). Bild als `-600` (Kachel) und `-1200` (Lightbox, `data-full`), jpg + webp. Neues Zertifikat = neue Datei mit neuer Nummer, nicht die alte überschreiben (Browser-Cache).
- **Partner, Startseite:** Textzeile im Kopf (`.hero-partners`), Logos weiß (Datei `…-frei.webp` bzw. `…-weiss`), Deckkraft .72, beim Hover 1 plus Hinweis aus `data-tip`. Höhen: breite Logos 18–23 px, quadratische/runde Logos (Glasurit, `.hero-partners__round` z. B. SCHOLL) 38 px Desktop / 22 px mobil.
- **Partner, Über uns:** eigene Reihe `.partners` unter dem Zertifikate-Karussell (nicht ins Karussell mischen), Kacheln `.mq-item--logo` mit farbigem Logo (200 px, png + webp), in Ruhe grau, beim Hover farbig.

### Typ D – weiße Glas-Textkachel (nur mobil, bis 760 px)

Wird nicht als eigenes Element gebaut, sondern als `::after` hinter vorhandenen Text gelegt. Nur dort, wo sie keine andere Schrift überdeckt.

- **Fläche:** `linear-gradient(rgba(255,255,255,.42), rgba(255,255,255,.42)), rgba(255,255,255,.2)`, `backdrop-filter: blur(10px) saturate(1.3)`, Innenrand `inset 0 0 0 1px var(--glass-white-line)`, Schatten `0 10px 24px -14px rgba(22,30,49,.28)`, Ecken `--radius-tile`.
- **Breite:** so breit wie die Karten (`100vw - 2 × --gutter`), Text darin 12 px Innenabstand seitlich.
- **Oberkante** `--card-top` (Orange) und **IL-Symbol** (`il-symbol.svg`, 30 px) oben rechts, 14 px vom Rand. Der Inhalt rückt dafür 26 px tiefer.
- **Wo:**
  - Köpfe mit Untertitel (`.sec-head` mit `.sec-head__lead`): Die Kachel beginnt über der Augenbraue, das Symbol über dem Kopf bleibt draußen. Nicht bei Köpfen auf dunklem Grund (`.eyebrow--on-dark`).
  - „Über uns“: Kopf und Text sind **eine** Kachel. `js/main.js` misst die Kopfhöhe (`--ab-head-h`, Klasse `has-ab-head`). Ohne JS sind es zwei Teile ohne Fuge.
  - „Weitere Leistungen“ (`.more`): Titel und Untertitel in der Kachel.
  - Kennzahlen-Band (`.ab2__band`): Glas nur innerhalb der Linien oben und unten, ohne Oberkante und Symbol.
- „Mehr über uns“ ist darin ein dezenter Textlink wie `.lk__more`, mit oranger Linie darüber.

### Neue Kachel – kurze Checkliste

1. Passenden Typ wählen (A Bild mit Kurztext, B Leistung mit Absätzen, B-Ablauf Schritte mit Fließtext, C Ablauf mit Nummern und Stichpunkten, E weiße Infobox, F Ablauf weiß, G Fachwissen, D freier Text mobil). Markup von oben übernehmen.
2. Raster nicht selbst setzen: vorhandene Klasse (`cards--5`, `cards--more`, `cards--trio`, `cards--trio-wide`, `lk-list`, `lk-list--steps`, `facts--services`, `faq4`) oder `tiles-std`.
3. Keine festen Pixelwerte im HTML, keine `style=`-Attribute (die CSP verbietet sie). Werte nur über die Variablen aus `css/tokens.css`.
4. Mobil und Desktop prüfen (375, 760, 761, 1100, 1101, 1440 px): gleiche Abstände Symbol → Titel → Text → Button, nichts ragt über den Rand.
5. Texte an die Kachel anpassen, nicht die Kachel an den Text: Titel höchstens zwei Zeilen, Texte einer Reihe etwa gleich lang.
6. Bilder: neue Nummer (`NNN-thema-600/-1200`), jpg + webp, ohne EXIF/GPS; ersetzte Bilder nach `_archive/` (siehe Cleanup-Bericht).

## Marko-Kommentar

Auf jeder Leistungsseite steht am Ende ein `.mbanner` mit einem Kommentar von Marko zum Thema der Seite. Augenbraue „Kommentar vom Global Trainer Marko“, Titelzeile „Fahrzeuglackierermeister · Anwendungstechniker / Global Trainer · Inhaber seit 2022“. Aufbau wie auf `fahrzeuglackierung.html`, Vorlage für den Ton: „Der Lack entscheidet, ob man den Unfall noch sieht.“
