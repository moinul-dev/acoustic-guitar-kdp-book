import os
import zipfile

CHORDS_DATA = [
    ("C Major", "Bright & Warm Foundation", [-1, 3, 2, 0, 1, 0], ["", "3", "2", "", "1", ""]),
    ("G Major", "Full Acoustic Resonance", [3, 2, 0, 0, 0, 3], ["2", "1", "", "", "", "3"]),
    ("D Major", "Crisp & Uplifting", [-1, -1, 0, 2, 3, 2], ["", "", "", "1", "3", "2"]),
    ("A Major", "Classic Rock & Folk", [-1, 0, 2, 2, 2, 0], ["", "", "1", "2", "3", ""]),
    ("E Major", "Deep & Powerful Open Chord", [0, 2, 2, 1, 0, 0], ["", "2", "3", "1", "", ""]),
    ("A Minor (Am)", "Emotional & Melodic", [-1, 0, 2, 2, 1, 0], ["", "", "2", "3", "1", ""]),
    ("E Minor (Em)", "Easiest & Most Expressive", [0, 2, 2, 0, 0, 0], ["", "2", "3", "", "", ""]),
    ("D Minor (Dm)", "Dramatic & Acoustic", [-1, -1, 0, 2, 3, 1], ["", "", "", "2", "3", "1"]),
    ("F Major (Easy)", "Essential Pop Progression", [-1, -1, 3, 2, 1, 1], ["", "", "3", "2", "1", "1"]),
    ("Cadd9", "Modern Acoustic Favorite", [-1, 3, 2, 0, 3, 3], ["", "2", "1", "", "3", "4"]),
    ("Dsus4", "Dynamic Transition Chord", [-1, -1, 0, 2, 3, 3], ["", "", "", "1", "3", "4"]),
    ("A7 (Dominant)", "Blues & Country Turnaround", [-1, 0, 2, 0, 2, 0], ["", "", "2", "", "3", ""]),
]

def generate_chord_svg(name, subtitle, frets, fingers):
    svg = [f'<div class="chord-card"><h3>{name}</h3><p class="sub">{subtitle}</p>']
    svg.append('<svg width="160" height="175" viewBox="0 0 160 175" xmlns="http://www.w3.org/2000/svg">')
    # Nut
    svg.append('<line x1="30" y1="28" x2="130" y2="28" stroke="#111827" stroke-width="4"/>')
    # Frets
    for f in range(1, 5):
        y = 28 + f * 28
        svg.append(f'<line x1="30" y1="{y}" x2="130" y2="{y}" stroke="#64748B" stroke-width="1.2"/>')
    # Strings
    for s in range(6):
        x = 30 + s * 20
        sw = 2.0 - s * 0.2
        svg.append(f'<line x1="{x}" y1="28" x2="{x}" y2="140" stroke="#334155" stroke-width="{sw:.1f}"/>')
    # Labels & Dots
    s_names = ["E", "A", "D", "G", "B", "e"]
    for s in range(6):
        x = 30 + s * 20
        fret = frets[s]
        finger = fingers[s]
        svg.append(f'<text x="{x}" y="158" font-size="11" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#334155">{s_names[s]}</text>')
        if fret == -1:
            svg.append(f'<text x="{x}" y="20" font-size="12" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#DC2626">X</text>')
        elif fret == 0:
            svg.append(f'<text x="{x}" y="20" font-size="12" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#16A34A">O</text>')
        elif 1 <= fret <= 4:
            cy = 28 + (fret - 1) * 28 + 14
            svg.append(f'<circle cx="{x}" cy="{cy}" r="9.5" fill="#D97706"/>')
            if finger:
                svg.append(f'<text x="{x}" y="{cy + 3.5}" font-size="10" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#FFFFFF">{finger}</text>')
    svg.append('</svg></div>')
    return "\n".join(svg)

def build_epub(filename):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    css = """
    body { font-family: Georgia, serif; line-height: 1.6; color: #1E293B; margin: 5%; }
    h1 { font-family: sans-serif; color: #0F172A; border-bottom: 3px solid #D97706; padding-bottom: 8px; }
    h2 { font-family: sans-serif; color: #B45309; margin-top: 1.4em; }
    h3 { font-family: sans-serif; color: #0F172A; margin-bottom: 4px; }
    .banner { background-color: #111827; color: #FFFFFF; padding: 18px; border-radius: 6px; text-align: center; margin-bottom: 20px; }
    .banner span { color: #FBBF24; font-family: sans-serif; font-weight: bold; font-size: 0.85em; letter-spacing: 1px; }
    .tip { background-color: #FEF3C7; border-left: 4px solid #D97706; padding: 12px; margin: 16px 0; font-size: 0.95em; }
    .chord-grid { text-align: center; }
    .chord-card { display: inline-block; border: 1px solid #CBD5E1; border-radius: 8px; padding: 10px; margin: 8px; background: #FAFAFA; text-align: center; }
    .chord-card .sub { font-size: 0.8em; color: #64748B; margin-top: 0; }
    table { width: 100%; border-collapse: collapse; margin: 16px 0; font-family: sans-serif; font-size: 0.85em; }
    th { background-color: #1E293B; color: #FBBF24; padding: 8px; border: 1px solid #CBD5E1; }
    td { padding: 7px; border: 1px solid #CBD5E1; text-align: center; }
    .strum-box { border: 1px solid #94A3B8; border-radius: 6px; padding: 12px; margin-bottom: 14px; background: #F8FAFC; }
    .pattern { font-family: monospace; font-size: 1.25em; font-weight: bold; color: #DC2626; letter-spacing: 2px; }
    """

    chords_html = "\n".join([generate_chord_svg(n, s, fr, fi) for n, s, fr, fi in CHORDS_DATA])

    chapters = [
        ("title.xhtml", "Title Page", f"""
        <div class="banner">
            <span>MODERN STUDIO &amp; PRACTICE EDITION</span>
            <h1 style="color:#FFFFFF; border:none;">THE ULTIMATE BEGINNER'S ACOUSTIC GUITAR CHORD &amp; PRACTICE GUIDE</h1>
            <p style="color:#E2E8F0;">Master Essential Open Chords, Fretboard Navigation, Strumming Grooves &amp; Finger Dexterity Drills</p>
            <p style="color:#FBBF24; font-family:sans-serif; font-weight:bold;">BY MD MOINUL ISLAM</p>
        </div>
        <p><strong>Copyright &copy; 2026 by Md Moinul Islam. All rights reserved.</strong></p>
        <p>Standard Concert Pitch Reference: A4 = 440 Hz (E2 - A2 - D3 - G3 - B3 - E4). Designed for Kindle e-readers, tablets, and desktop study.</p>
        """),
        ("ch1.xhtml", "Part I: Getting Started & Setup", """
        <h1>Part I: Getting Started Without Finger Pain</h1>
        <h2>1. Choose the Right String Gauge First</h2>
        <p>If your fingertips feel raw during your first two weeks, it is completely normal—and often made worse by heavy factory strings. Switch to <strong>Extra Light (.010–.047)</strong> or <strong>Custom Light (.011–.052)</strong> Phosphor Bronze acoustic strings. They require significantly less finger pressure while producing bright, balanced tone.</p>
        <h2>2. Thumb Anchor &amp; Wrist Arch</h2>
        <p>Never wrap your palm tightly against the back of the guitar neck like a baseball bat. Place the flat pad of your thumb behind the center of the neck. This naturally arches your fingers so your fingertips come straight down onto the strings without muting adjacent strings.</p>
        <h2>3. The Fret Wire Sweet Spot</h2>
        <p>Place your fingertip just behind the metal fret wire (closest to the guitar body). Pressing here requires the least amount of finger strength and eliminates string buzz.</p>
        <div class="tip"><strong>STUDIO PRO TIP:</strong> Practice 15 minutes every single day rather than 2 hours once a week. Your brain builds muscle memory and finger calluses during sleep between short daily sessions.</div>
        <h2>Standard Tuning Reference (Thickest to Thinnest)</h2>
        <p><strong>6th (E) &mdash; 5th (A) &mdash; 4th (D) &mdash; 3rd (G) &mdash; 2nd (B) &mdash; 1st (e)</strong><br/>
        <em>Memory Phrase: Eddie Ate Dynamite, Good Bye Eddie</em></p>
        """),
        ("ch2.xhtml", "Part II: Essential Open Chord Library", f"""
        <h1>Part II: Essential Open Chord Library (12 Core Chords)</h1>
        <p><strong>How to Read Diagrams:</strong> <strong>O</strong> = Play Open String &bull; <strong>X</strong> = Mute/Skip String &bull; <strong>1</strong> = Index &bull; <strong>2</strong> = Middle &bull; <strong>3</strong> = Ring &bull; <strong>4</strong> = Pinky.</p>
        <div class="chord-grid">{chords_html}</div>
        <div class="tip"><strong>ARPEGGIO TEST:</strong> After forming any chord above, pluck each string individually from top to bottom. If a string buzzes, curve your finger knuckle slightly more.</div>
        """),
        ("ch3.xhtml", "Part III: Songwriting Keys & Capo Chart", """
        <h1>Part III: Songwriting Keys &amp; Capo Transposition</h1>
        <h2>Chord Families That Sound Great Together</h2>
        <ul>
            <li><strong>Key of G Major:</strong> G Major, A Minor, B Minor, C Major, D Major, E Minor</li>
            <li><strong>Key of C Major:</strong> C Major, D Minor, E Minor, F Major, G Major, A Minor</li>
            <li><strong>Key of D Major:</strong> D Major, E Minor, F# Minor, G Major, A Major, B Minor</li>
            <li><strong>Key of A Major:</strong> A Major, B Minor, C# Minor, D Major, E Major, F# Minor</li>
        </ul>
        <h2>Capo Transposition Matrix (Frets 1–5)</h2>
        <table>
            <tr><th>Open Shape</th><th>Capo 1</th><th>Capo 2</th><th>Capo 3</th><th>Capo 4</th><th>Capo 5</th></tr>
            <tr><td><strong>C Shape</strong></td><td>C# / Db</td><td>D</td><td>Eb</td><td>E</td><td>F</td></tr>
            <tr><td><strong>A Shape</strong></td><td>Bb</td><td>B</td><td>C</td><td>C#</td><td>D</td></tr>
            <tr><td><strong>G Shape</strong></td><td>Ab</td><td>A</td><td>Bb</td><td>B</td><td>C</td></tr>
            <tr><td><strong>E Shape</strong></td><td>F</td><td>F#</td><td>G</td><td>Ab</td><td>A</td></tr>
            <tr><td><strong>D Shape</strong></td><td>Eb</td><td>E</td><td>F</td><td>F#</td><td>G</td></tr>
            <tr><td><strong>Am Shape</strong></td><td>Bbm</td><td>Bm</td><td>Cm</td><td>C#m</td><td>Dm</td></tr>
            <tr><td><strong>Em Shape</strong></td><td>Fm</td><td>F#m</td><td>Gm</td><td>G#m</td><td>Am</td></tr>
        </table>
        """),
        ("ch4.xhtml", "Part IV: Strumming Patterns & Drills", """
        <h1>Part IV: 6 Must-Know Strumming Patterns</h1>
        <p><strong>D</strong> = Downstroke &bull; <strong>U</strong> = Upstroke &bull; <strong>-</strong> = Ghost Strum (miss strings) &bull; <strong>X</strong> = Palm Mute Chuck</p>
        <div class="strum-box"><h3>01. The Campfire Groove (85–100 BPM)</h3><p class="pattern">D - D U - U D U</p><p>Keep your wrist moving in a steady pendulum motion on missed beats 2 and 3.</p></div>
        <div class="strum-box"><h3>02. Acoustic Pop Ballad (70–85 BPM)</h3><p class="pattern">D - D - D U D U</p><p>Accent beats 2 and 4 slightly to mimic a drummer's snare hit.</p></div>
        <div class="strum-box"><h3>03. Upbeat Folk &amp; Country (110–130 BPM)</h3><p class="pattern">D - D U D - D U</p><p>Pluck only the single bass note on beats 1 and 3, then brush full chords on 2 and 4.</p></div>
        <div class="strum-box"><h3>04. Slow 6/8 Waltz (60–75 BPM)</h3><p class="pattern">D - - D U D - - D U</p><p>Accent beat 1 and beat 4 heavily for romantic ballads.</p></div>
        <div class="strum-box"><h3>05. Percussive Palm Mute (95–110 BPM)</h3><p class="pattern">D X U - U X U -</p><p>Lightly rest the side of your strumming palm on the strings on 'X' for a crisp snap.</p></div>
        <div class="strum-box"><h3>06. Driving Indie Rock (120–140 BPM)</h3><p class="pattern">D D U U D U</p><p>Keep your pick grip relaxed so it glides smoothly across the strings.</p></div>
        <h1>Part V: Daily 10-Minute Finger Dexterity Drills</h1>
        <ul>
            <li><strong>Drill 01 (1-2-3-4 Spider Walk):</strong> Walk Index (1), Middle (2), Ring (3), and Pinky (4) across frets 1–4 on every string. Keep fingers hovering close to the fretboard.</li>
            <li><strong>Drill 02 (60-Second Chord Switch):</strong> Set a timer for 1 minute and switch cleanly between G Major and C Major. Only count buzz-free switches.</li>
            <li><strong>Drill 03 (Anchor Finger Pivot):</strong> Keep Index (1) and Middle (2) planted when switching between Am and C Major.</li>
        </ul>
        <h1>Part VI: 5 Hit Chord Progressions to Play Today</h1>
        <ol>
            <li><strong>The Pop Anthem:</strong> G &rarr; D &rarr; Em &rarr; C</li>
            <li><strong>The 50s Ballad:</strong> C &rarr; Am &rarr; F (or Dm) &rarr; G</li>
            <li><strong>Modern Acoustic Walkdown:</strong> G &rarr; Cadd9 &rarr; Em7 &rarr; D</li>
            <li><strong>Emotional Minor Loop:</strong> Am &rarr; F &rarr; C &rarr; G</li>
            <li><strong>Classic 3-Chord Rock:</strong> A &rarr; D &rarr; E &rarr; A</li>
        </ol>
        """)
    ]

    with zipfile.ZipFile(filename, "w", zipfile.ZIP_DEFLATED) as epub:
        epub.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        epub.writestr("META-INF/container.xml", """<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles>
</container>""")
        epub.writestr("OEBPS/style.css", css)

        manifest_items = ['<item id="css" href="style.css" media-type="text/css"/>',
                          '<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>',
                          '<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>']
        spine_items = []
        nav_links = []
        ncx_points = []

        for idx, (fname, title, body) in enumerate(chapters, start=1):
            xhtml = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml">
<head><title>{title}</title><link rel="stylesheet" type="text/css" href="style.css"/></head>
<body>{body}</body></html>"""
            epub.writestr(f"OEBPS/{fname}", xhtml)
            manifest_items.append(f'<item id="ch{idx}" href="{fname}" media-type="application/xhtml+xml"/>')
            spine_items.append(f'<itemref idref="ch{idx}"/>')
            nav_links.append(f'<li><a href="{fname}">{title}</a></li>')
            ncx_points.append(f'<navPoint id="navPoint-{idx}" playOrder="{idx}"><navLabel><text>{title}</text></navLabel><content src="{fname}"/></navPoint>')

        nav_xhtml = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops">
<head><title>Table of Contents</title></head>
<body><nav epub:type="toc"><h1>Table of Contents</h1><ol>{"".join(nav_links)}</ol></nav></body></html>"""
        epub.writestr("OEBPS/nav.xhtml", nav_xhtml)

        toc_ncx = f"""<?xml version="1.0" encoding="UTF-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
  <head><meta name="dtb:uid" content="urn:uuid:acoustic-guitar-guide-2026"/></head>
  <docTitle><text>The Ultimate Beginner's Acoustic Guitar Chord &amp; Practice Guide</text></docTitle>
  <navMap>{"".join(ncx_points)}</navMap>
</ncx>"""
        epub.writestr("OEBPS/toc.ncx", toc_ncx)

        content_opf = f"""<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="BookId">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="BookId">urn:uuid:acoustic-guitar-guide-2026</dc:identifier>
    <dc:title>The Ultimate Beginner's Acoustic Guitar Chord &amp; Practice Guide</dc:title>
    <dc:creator>Md Moinul Islam</dc:creator>
    <dc:language>en</dc:language>
    <meta property="dcterms:modified">2026-12-12T00:00:00Z</meta>
  </metadata>
  <manifest>{"".join(manifest_items)}</manifest>
  <spine toc="ncx">{"".join(spine_items)}</spine>
</package>"""
        epub.writestr("OEBPS/content.opf", content_opf)
    print(f"Generated Kindle EPUB: {filename}")

if __name__ == "__main__":
    build_epub("output/Acoustic_Guitar_Guide_Kindle.epub")
