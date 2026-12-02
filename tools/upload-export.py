#!/usr/bin/env python3
"""Upload-Ordner für Netlify (Drag & Drop) bzw. FTP erzeugen – Launch-Check S2/S5.

Kopiert nur, was ausgeliefert werden soll, und entfernt dabei alle Kommentare aus HTML, CSS und JS
(Arbeitsnotizen, Namen, Aufgabennummern). Die Projektdateien bleiben unverändert.

Aufruf (im Projektordner):
    python3 tools/upload-export.py ../upload-igelbrink-JJJJ-MM-TT

Nicht kopiert: _archive/, bilder-originale/, Claude outputs/, tools/, .git/, *.md, .DS_Store,
bilder-uebersicht.html, LIESMICH.txt sowie Bilder/Fonts, die keine ausgelieferte Datei referenziert.
"""
import os, re, sys, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_HTML = {'bilder-uebersicht.html'}
ROOT_FILES = ['_headers', '_redirects', 'robots.txt', 'sitemap.xml']


# ---------- Kommentare entfernen ----------

def strip_html(s):
    # HTML-Kommentare außerhalb von <script>/<style> (es gibt keine Conditional Comments)
    out, i = [], 0
    for m in re.finditer(r'<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->', s, re.S | re.I):
        out.append(s[i:m.start()])
        if not m.group(0).startswith('<!--'):
            out.append(m.group(0))
        i = m.end()
    out.append(s[i:])
    s = ''.join(out)
    # durch entfernte Kommentare entstandene Leerzeilen zusammenziehen
    s = re.sub(r'\n[ \t]*\n(?:[ \t]*\n)+', '\n\n', s)
    s = re.sub(r'[ \t]+\n', '\n', s)
    return s


def strip_css(s):
    out, i, n = [], 0, len(s)
    while i < n:
        c = s[i]
        if c in '"\'':
            j = i + 1
            while j < n and s[j] != c:
                j += 2 if s[j] == '\\' else 1
            out.append(s[i:j + 1]); i = j + 1
        elif s.startswith('/*', i):
            j = s.find('*/', i + 2)
            j = n if j < 0 else j + 2
            if s.startswith('/*!', i):          # Lizenzkommentare behalten
                out.append(s[i:j])
            i = j
        else:
            out.append(c); i += 1
    s = ''.join(out)
    s = re.sub(r'\n[ \t]*\n(?:[ \t]*\n)+', '\n\n', s)
    s = re.sub(r'[ \t]+\n', '\n', s)
    return s


REGEX_PREV = set('(,=:[!&|?{};+-*%<>~^') | {''}
REGEX_KW = ('return', 'typeof', 'case', 'do', 'else', 'in', 'of', 'new', 'delete', 'void', 'throw')


def strip_js(s):
    """Kommentare entfernen, Strings, Template-Literale und Regex-Literale unangetastet lassen."""
    out, i, n = [], 0, len(s)

    def prev_token():
        k = len(out) - 1
        txt = ''.join(out[-40:]) if out else ''
        t = txt.rstrip()
        if not t:
            return ''
        m = re.search(r'([A-Za-z_$][\w$]*)$', t)
        if m:
            return m.group(1)
        return t[-1]

    while i < n:
        c = s[i]
        if c in '"\'':
            j = i + 1
            while j < n and s[j] != c and s[j] != '\n':
                j += 2 if s[j] == '\\' else 1
            out.append(s[i:j + 1]); i = j + 1
        elif c == '`':
            j, depth = i + 1, 0
            while j < n:
                if s[j] == '\\':
                    j += 2; continue
                if s[j] == '`' and depth == 0:
                    break
                if s.startswith('${', j):
                    depth += 1; j += 2; continue
                if s[j] == '}' and depth:
                    depth -= 1
                j += 1
            out.append(s[i:j + 1]); i = j + 1
        elif s.startswith('//', i):
            j = s.find('\n', i)
            i = n if j < 0 else j
        elif s.startswith('/*', i):
            j = s.find('*/', i + 2)
            j = n if j < 0 else j + 2
            if s.startswith('/*!', i):
                out.append(s[i:j])
            i = j
        elif c == '/':
            p = prev_token()
            if p in REGEX_PREV or p in REGEX_KW:
                j, in_class = i + 1, False
                while j < n and s[j] != '\n':
                    if s[j] == '\\':
                        j += 2; continue
                    if s[j] == '[':
                        in_class = True
                    elif s[j] == ']':
                        in_class = False
                    elif s[j] == '/' and not in_class:
                        break
                    j += 1
                j += 1
                while j < n and s[j].isalpha():
                    j += 1
                out.append(s[i:j]); i = j
            else:
                out.append(c); i += 1
        else:
            out.append(c); i += 1
    s = ''.join(out)
    s = re.sub(r'[ \t]+\n', '\n', s)
    s = re.sub(r'\n\s*\n(?:\s*\n)+', '\n\n', s)
    return s


# ---------- Dateiliste ----------

def referenced_assets(texts):
    refs = set()
    for t in texts:
        for m in re.findall(r'(?:\.\./|/)?(assets/(?:img|fonts)/[^"\'\s\),?#]+)', t):
            refs.add(m)
    return refs


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    dest = os.path.abspath(sys.argv[1])
    if dest.startswith(ROOT + os.sep) or dest == ROOT:
        sys.exit('Upload-Ordner muss außerhalb des Projektordners liegen.')
    if os.path.exists(dest) and os.listdir(dest):
        sys.exit(f'{dest} existiert und ist nicht leer – bitte einen neuen Ordnernamen wählen.')
    os.makedirs(dest, exist_ok=True)

    html = sorted(f for f in os.listdir(ROOT) if f.endswith('.html') and f not in SKIP_HTML)
    css = sorted('css/' + f for f in os.listdir(os.path.join(ROOT, 'css')) if f.endswith('.css'))
    js = sorted('js/' + f for f in os.listdir(os.path.join(ROOT, 'js')) if f.endswith('.js'))
    texts = {}
    for f in html + css + js + ROOT_FILES:
        p = os.path.join(ROOT, f)
        if os.path.exists(p):
            texts[f] = open(p, encoding='utf-8').read()

    # nur CSS/JS, die eine ausgelieferte HTML-Seite einbindet
    used = ' '.join(texts[f] for f in html)
    css = [f for f in css if f in used]
    js = [f for f in js if f in used]

    written, stripped = [], {}
    for f in html + css + js + [x for x in ROOT_FILES if x in texts]:
        t = texts[f]
        if f.endswith('.html'):
            t = strip_html(t)
        elif f.endswith('.css'):
            t = strip_css(t)
        elif f.endswith('.js'):
            t = strip_js(t)
        out = os.path.join(dest, f)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'w', encoding='utf-8').write(t)
        written.append(f)
        stripped[f] = t

    # Referenzen erst nach dem Entfernen der Kommentare suchen (Kommentare nennen teils Dateien)
    assets = referenced_assets(stripped[f] for f in html + css + js)
    # SIL-OFL-Lizenztext zu jeder ausgelieferten Schrift mitgeben
    fonts = [a for a in assets if a.startswith('assets/fonts/')]
    for lic in os.listdir(os.path.join(ROOT, 'assets/fonts')):
        if lic.startswith('OFL-') and lic.endswith('.txt'):
            fam = lic[4:-4]
            if any(os.path.basename(a).startswith(fam + '-latin') for a in fonts):
                assets.add('assets/fonts/' + lic)
    missing = []
    for a in sorted(assets):
        src = os.path.join(ROOT, a)
        if not os.path.isfile(src):
            missing.append(a); continue
        out = os.path.join(dest, a)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        shutil.copy2(src, out)
        written.append(a)

    size = sum(os.path.getsize(os.path.join(dest, f)) for f in written)
    print(f'{len(written)} Dateien, {size / 1024 / 1024:.1f} MB -> {dest}')
    if missing:
        print('FEHLT (referenziert, aber nicht vorhanden):', *missing, sep='\n  ')
        sys.exit(1)


if __name__ == '__main__':
    main()
