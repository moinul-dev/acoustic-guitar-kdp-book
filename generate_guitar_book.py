import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors

# KDP 8.5 x 11 inch Paperback Specifications (120 Pages, White Paper)
PAGE_WIDTH, PAGE_HEIGHT = letter  # 612 x 792 points (8.5 x 11 inches)
MARGIN_INNER = 54  # 0.75 inch inside gutter margin
MARGIN_OUTER = 45  # 0.625 inch outer margin
MARGIN_TOP = 54
MARGIN_BOTTOM = 54

# Authentic Guitar Chords Data: (Name, Subtitle, Frets list for E A D G B E, Fingers list)
# -1 = X (Muted), 0 = O (Open), 1-4 = Fret number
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

STRUMMING_PATTERNS = [
    ("1. The Campfire Groove", "4/4 Time | Tempo: 85-100 BPM", "D   -   D   U   -   U   D   U",
     "Count: 1  (2)  &  (3)  &   4   &  | Keep your wrist loose on the missed beats (2 and 3)."),
    ("2. Acoustic Pop Ballad", "4/4 Time | Tempo: 70-85 BPM", "D   -   D   -   D   U   D   U",
     "Count: 1   2   3   &   4   &  | Emphasize beats 2 and 4 slightly for a natural snare-drum feel."),
    ("3. Upbeat Folk & Country", "4/4 Time | Tempo: 110-130 BPM", "D   -   D   U   D   -   D   U",
     "Count: 1   2   &   3   4   &  | Aim for only the bass strings on beat 1 and 3, full chord on 2 and 4."),
    ("4. Slow 6/8 Waltz", "6/8 Time | Tempo: 60-75 BPM", "D   -   -   D   U   D   -   -   D   U",
     "Count: 1   2   3   4   5   6  | Accent beat 1 and beat 4 heavily. Ideal for romantic ballads."),
    ("5. Muted Percussive Rhythm", "4/4 Time | Tempo: 95-110 BPM", "D   X   U   -   U   X   U",
     "Count: 1   2   &  (3)  &   4   &  | 'X' means lightly rest your palm on the strings while strumming for a 'chick' sound."),
    ("6. Driving Indie Rock", "4/4 Time | Tempo: 120-140 BPM", "D   D   U   U   D   U",
     "Count: 1   2   &  (3)  &   4   &  | Keep your strumming hand moving in a steady down-up pendulum motion without stopping."),
]

EXERCISES = [
    ("Drill 1: The 1-2-3-4 Spider Walk",
     "Place Index (1) on 6th string 1st fret, Middle (2) on 2nd fret, Ring (3) on 3rd fret, Pinky (4) on 4th fret. Move down string by string. Keep fingers close to the fretboard—never lift them high into the air."),
    ("Drill 2: The 60-Second Chord Switch",
     "Set a timer for 1 minute. Switch cleanly between G Major and C Major. Do not rush; only count switches where every single string rings clearly without buzzing. Record your score daily."),
    ("Drill 3: Anchor Finger Pivot (Am to C)",
     "Play A Minor. Notice your Index (1) and Middle (2) fingers stay in the exact same spot when moving to C Major! Only move your Ring (3) finger. Always look for 'anchor fingers' between chords."),
    ("Drill 4: Bass-Note Picking Accuracy",
     "Hold a G Major chord. Pluck only the 6th string (root note), then strum the bottom 4 strings. Switch to C Major, pluck the 5th string, then strum. This trains your right hand to find root notes without looking."),
]

def draw_footer(c, page_num, section_title):
    c.saveState()
    c.setStrokeColor(colors.HexColor("#CCCCCC"))
    c.setLineWidth(0.5)
    c.line(MARGIN_OUTER, MARGIN_BOTTOM - 15, PAGE_WIDTH - MARGIN_OUTER, MARGIN_BOTTOM - 15)
    c.setFont("Helvetica", 8.5)
    c.setFillColor(colors.HexColor("#555555"))
    if page_num % 2 == 0:
        c.drawString(MARGIN_OUTER, MARGIN_BOTTOM - 28, f"{page_num}   |   {section_title}")
    else:
        c.drawRightString(PAGE_WIDTH - MARGIN_OUTER, MARGIN_BOTTOM - 28, f"{section_title}   |   {page_num}")
    c.restoreState()

def draw_chord_box(c, x, y, name, subtitle, frets, fingers):
    c.saveState()
    box_w = 155
    box_h = 185
    c.setStrokeColor(colors.HexColor("#D0D7DE"))
    c.setFillColor(colors.HexColor("#FAFAFA"))
    c.roundRect(x, y, box_w, box_h, 6, stroke=1, fill=1)

    c.setFillColor(colors.HexColor("#111111"))
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(x + box_w / 2, y + box_h - 20, name)
    c.setFont("Helvetica-Oblique", 7.5)
    c.setFillColor(colors.HexColor("#555555"))
    c.drawCentredString(x + box_w / 2, y + box_h - 31, subtitle)

    grid_x = x + 32
    grid_y = y + 32
    grid_w = 90
    grid_h = 100
    string_spacing = grid_w / 5.0
    fret_spacing = grid_h / 4.0

    c.setStrokeColor(colors.black)
    c.setLineWidth(3.0)
    c.line(grid_x, grid_y + grid_h, grid_x + grid_w, grid_y + grid_h)

    c.setLineWidth(1.0)
    for f in range(1, 5):
        fy = grid_y + grid_h - (f * fret_spacing)
        c.line(grid_x, fy, grid_x + grid_w, fy)

    for s in range(6):
        sx = grid_x + (s * string_spacing)
        c.setLineWidth(1.4 - (s * 0.14))
        c.line(sx, grid_y, sx, grid_y + grid_h)

    string_names = ["E", "A", "D", "G", "B", "e"]
    for s in range(6):
        sx = grid_x + (s * string_spacing)
        fret = frets[s]
        finger = fingers[s]

        c.setFont("Helvetica", 7.5)
        c.setFillColor(colors.HexColor("#444444"))
        c.drawCentredString(sx, grid_y - 12, string_names[s])

        if fret == -1:
            c.setFont("Helvetica-Bold", 9)
            c.setFillColor(colors.HexColor("#B91C1C"))
            c.drawCentredString(sx, grid_y + grid_h + 6, "X")
        elif fret == 0:
            c.setFont("Helvetica-Bold", 9)
            c.setFillColor(colors.HexColor("#15803D"))
            c.drawCentredString(sx, grid_y + grid_h + 6, "O")
        elif 1 <= fret <= 4:
            dot_y = grid_y + grid_h - (fret * fret_spacing) + (fret_spacing / 2.0)
            c.setFillColor(colors.HexColor("#111827"))
            c.circle(sx, dot_y, 7.5, stroke=0, fill=1)
            if finger:
                c.setFillColor(colors.white)
                c.setFont("Helvetica-Bold", 8)
                c.drawCentredString(sx, dot_y - 2.8, finger)

    c.restoreState()

def build_interior_pdf(filename):
    c = canvas.Canvas(filename, pagesize=letter)
    c.setTitle("The Ultimate Beginner's Acoustic Guitar Chord & Practice Guide")
    c.setAuthor("Md Moinul Islam")

    # --- PAGE 1: HALF TITLE ---
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT * 0.62, "THE ULTIMATE BEGINNER'S")
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT * 0.57, "ACOUSTIC GUITAR")
    c.setFont("Helvetica", 18)
    c.setFillColor(colors.HexColor("#444444"))
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT * 0.52, "CHORD & PRACTICE GUIDE")
    c.showPage()

    # --- PAGE 2: COPYRIGHT & EDITION ---
    c.setFont("Helvetica-Bold", 11)
    c.setFillColor(colors.black)
    c.drawString(MARGIN_OUTER, PAGE_HEIGHT - 120, "The Ultimate Beginner's Acoustic Guitar Chord & Practice Guide")
    c.setFont("Helvetica", 9.5)
    c.setFillColor(colors.HexColor("#333333"))
    lines = [
        "Copyright © 2026 by Md Moinul Islam. All rights reserved.",
        "",
        "No part of this publication may be reproduced, distributed, or transmitted in any form",
        "or by any means, including photocopying, recording, or other electronic or mechanical",
        "methods, without the prior written permission of the author, except in the case of",
        "brief quotations embodied in critical reviews and personal practice use.",
        "",
        "First Edition: 2026",
        "Standard Tuning Reference: E2 - A2 - D3 - G3 - B3 - E4 (A = 440 Hz)",
        "Printed on Acid-Free Paper for Musicians & Students."
    ]
    y = PAGE_HEIGHT - 150
    for line in lines:
        c.drawString(MARGIN_OUTER, y, line)
        y -= 15
    c.showPage()

    # --- PAGE 3: FULL TITLE PAGE ---
    c.setLineWidth(2)
    c.setStrokeColor(colors.HexColor("#111827"))
    c.rect(MARGIN_INNER, MARGIN_BOTTOM, PAGE_WIDTH - MARGIN_INNER - MARGIN_OUTER, PAGE_HEIGHT - MARGIN_TOP - MARGIN_BOTTOM)
    c.setFont("Helvetica-Bold", 28)
    c.setFillColor(colors.HexColor("#111827"))
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT * 0.68, "THE ULTIMATE BEGINNER'S")
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT * 0.63, "ACOUSTIC GUITAR")
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT * 0.58, "CHORD & PRACTICE GUIDE")

    c.setLineWidth(1)
    c.line(PAGE_WIDTH * 0.25, PAGE_HEIGHT * 0.54, PAGE_WIDTH * 0.75, PAGE_HEIGHT * 0.54)

    c.setFont("Helvetica", 12)
    c.setFillColor(colors.HexColor("#374151"))
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT * 0.49, "Master Essential Open Chords, Strumming Patterns,")
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT * 0.46, "Finger Exercises, and Daily Songwriting Tabs")

    c.setFont("Helvetica-Bold", 14)
    c.setFillColor(colors.HexColor("#111827"))
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT * 0.22, "MD MOINUL ISLAM")
    c.showPage()

    # --- PAGE 4: TABLE OF CONTENTS ---
    c.setFont("Helvetica-Bold", 20)
    c.drawString(MARGIN_OUTER, PAGE_HEIGHT - 80, "Table of Contents")
    c.setLineWidth(1.5)
    c.line(MARGIN_OUTER, PAGE_HEIGHT - 90, PAGE_WIDTH - MARGIN_OUTER, PAGE_HEIGHT - 90)

    toc = [
        ("Part I: Getting Started & Guitar Setup", "5"),
        ("   - Anatomy of the Acoustic Guitar & String Gauge Guide", "5"),
        ("   - Standard Tuning & How to Read Chord Diagrams", "6"),
        ("Part II: The Essential Open Chord Library (12 Core Chords)", "7"),
        ("   - Major & Minor Foundation Chords (C, G, D, A, E, Am, Em, Dm)", "7"),
        ("   - Modern Acoustic & Transition Chords (F, Cadd9, Dsus4, A7)", "9"),
        ("Part III: Rhythm & Must-Know Strumming Patterns", "11"),
        ("Part IV: Daily Finger Strength & Transition Drills", "13"),
        ("Part V: 5 Classic Chord Progressions to Play Instantly", "15"),
        ("Part VI: 30-Day Practice Tracker & Progress Log", "16"),
        ("Part VII: Blank Tablature & Songwriting Worksheets", "21"),
    ]
    y = PAGE_HEIGHT - 130
    for title, pg in toc:
        if title.startswith("Part"):
            c.setFont("Helvetica-Bold", 11.5)
            c.setFillColor(colors.HexColor("#111827"))
        else:
            c.setFont("Helvetica", 10.5)
            c.setFillColor(colors.HexColor("#4B5563"))
        c.drawString(MARGIN_OUTER, y, title)
        c.drawRightString(PAGE_WIDTH - MARGIN_OUTER, y, pg)
        y -= 24
    draw_footer(c, 4, "Table of Contents")
    c.showPage()

    # --- PAGE 5: PART I - GETTING STARTED ---
    c.setFont("Helvetica-Bold", 18)
    c.setFillColor(colors.HexColor("#111827"))
    c.drawString(MARGIN_INNER, PAGE_HEIGHT - 80, "Part I: Getting Started & Guitar Setup")

    sections_p5 = [
        ("1. Choosing the Right Strings for Your Fingers",
         "If your fingertips hurt terribly during your first two weeks, it is completely normal—and often caused by heavy-gauge strings. If you are a beginner on a steel-string acoustic guitar, start with Extra Light (.010-.047) or Custom Light (.011-.052) Phosphor Bronze strings. They require less finger pressure and help you build calluses without unnecessary pain."),
        ("2. Posture & Thumb Placement",
         "Rest the waist of the guitar on your right thigh (for right-handed players) and pull the body close to your torso. Avoid resting your fretting-hand palm against the back of the neck. Instead, place the pad of your thumb behind the middle of the neck—this gives your fingers the arch needed to press strings cleanly without muting adjacent strings."),
        ("3. Fret Placement Rule (The Sweet Spot)",
         "Never press your finger directly on top of the metal fret wire, and avoid pressing in the far back of the fret box. Place your fingertip just behind the metal fret wire (closer to the guitar body). This requires the least amount of strength and eliminates string buzz."),
    ]
    y = PAGE_HEIGHT - 125
    for heading, body in sections_p5:
        c.setFont("Helvetica-Bold", 12)
        c.setFillColor(colors.HexColor("#1F2937"))
        c.drawString(MARGIN_INNER, y, heading)
        y -= 18
        c.setFont("Helvetica", 10.5)
        c.setFillColor(colors.HexColor("#374151"))
        words = body.split()
        line = ""
        for w in words:
            if c.stringWidth(line + w, "Helvetica", 10.5) < (PAGE_WIDTH - MARGIN_INNER - MARGIN_OUTER):
                line += w + " "
            else:
                c.drawString(MARGIN_INNER, y, line)
                y -= 15
                line = w + " "
        c.drawString(MARGIN_INNER, y, line)
        y -= 30

    draw_footer(c, 5, "Part I: Getting Started")
    c.showPage()

    # --- PAGE 6: STANDARD TUNING & READING DIAGRAMS ---
    c.setFont("Helvetica-Bold", 18)
    c.setFillColor(colors.HexColor("#111827"))
    c.drawString(MARGIN_OUTER, PAGE_HEIGHT - 80, "Standard Tuning & Reading Chord Charts")

    c.setFont("Helvetica", 10.5)
    c.setFillColor(colors.HexColor("#374151"))
    c.drawString(MARGIN_OUTER, PAGE_HEIGHT - 110, "From thickest string (closest to your chin) to thinnest string (closest to the floor):")

    c.setFillColor(colors.HexColor("#F3F4F6"))
    c.roundRect(MARGIN_OUTER, PAGE_HEIGHT - 210, PAGE_WIDTH - MARGIN_INNER - MARGIN_OUTER, 80, 6, stroke=1, fill=1)
    c.setFillColor(colors.HexColor("#111827"))
    c.setFont("Helvetica-Bold", 13)
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - 155, "6th (E)   —   5th (A)   —   4th (D)   —   3rd (G)   —   2nd (B)   —   1st (e)")
    c.setFont("Helvetica-Oblique", 10.5)
    c.setFillColor(colors.HexColor("#4B5563"))
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - 182, "Memory Phrase:  Eddie  Ate  Dynamite,  Good  Bye  Eddie")

    legend = [
        ("O (Green Circle above Nut):", "Play this string OPEN (do not press any fret, let it ring freely)."),
        ("X (Red Cross above Nut):", "MUTE or skip this string. Do not strum it."),
        ("1 = Index Finger", "Your pointer finger."),
        ("2 = Middle Finger", "Your longest finger."),
        ("3 = Ring Finger", "Your fourth finger."),
        ("4 = Pinky Finger", "Your little finger (crucial for Cadd9 and G variations)."),
    ]
    y = PAGE_HEIGHT - 250
    for k, v in legend:
        c.setFont("Helvetica-Bold", 11)
        c.setFillColor(colors.HexColor("#111827"))
        c.drawString(MARGIN_OUTER, y, k)
        c.setFont("Helvetica", 10.5)
        c.setFillColor(colors.HexColor("#374151"))
        c.drawString(MARGIN_OUTER + 175, y, v)
        y -= 24

    draw_footer(c, 6, "Tuning & Chord Symbols")
    c.showPage()

    # --- PAGES 7 & 8: ESSENTIAL CHORD LIBRARY ---
    for page_idx in range(2):
        pg_num = 7 + page_idx
        left_m = MARGIN_INNER if pg_num % 2 == 1 else MARGIN_OUTER
        c.setFont("Helvetica-Bold", 18)
        c.setFillColor(colors.HexColor("#111827"))
        title = "Part II: Essential Open Chord Library (1/2)" if page_idx == 0 else "Part II: Essential Open Chord Library (2/2)"
        c.drawString(left_m, PAGE_HEIGHT - 75, title)

        subset = CHORDS_DATA[page_idx * 6 : (page_idx + 1) * 6]
        for idx, (cname, csub, frets, fingers) in enumerate(subset):
            col = idx % 3
            row = idx // 3
            bx = left_m + col * 172
            by = PAGE_HEIGHT - 295 - (row * 215)
            draw_chord_box(c, bx, by, cname, csub, frets, fingers)

        c.setFont("Helvetica-Oblique", 9.5)
        c.setFillColor(colors.HexColor("#4B5563"))
        c.drawString(left_m, MARGIN_BOTTOM + 20, "Practice Tip: Pluck each string one by one after forming the chord to check for muted or buzzing notes.")
        draw_footer(c, pg_num, "Essential Chord Library")
        c.showPage()

    # --- PAGE 9: CHORD FAMILIES & KEYS CHEAT SHEET ---
    keys_data = [
        ("Key of G Major (The Acoustic Singer-Songwriter Key)", "G Major  •  A Minor  •  B Minor  •  C Major  •  D Major  •  E Minor",
         "90% of acoustic pop and country songs are written in the Key of G. Mastering G, C, D, and Em unlocks thousands of songs immediately."),
        ("Key of C Major (The Piano-Friendly Key)", "C Major  •  D Minor  •  E Minor  •  F Major  •  G Major  •  A Minor",
         "Contains zero sharps or flats. Use the easy 4-string F Major shape until your index finger builds strength for full barre chords."),
        ("Key of D Major (Bright & Resonant)", "D Major  •  E Minor  •  F# Minor  •  G Major  •  A Major  •  B Minor",
         "Great for upbeat strumming. Notice how D, G, and A form the classic 1-4-5 rock and blues progression."),
        ("Key of A Major (Classic Rock & Country)", "A Major  •  B Minor  •  C# Minor  •  D Major  •  E Major  •  F# Minor",
         "Uses the three big open major chords (A, D, E). Keep your index finger near the 2nd fret for fast transitions."),
    ]
    c.setFont("Helvetica-Bold", 18)
    c.setFillColor(colors.HexColor("#111827"))
    c.drawString(MARGIN_INNER, PAGE_HEIGHT - 75, "Songwriting Cheat Sheet: Chords That Sound Great Together")
    y = PAGE_HEIGHT - 120
    for ktitle, kchords, kdesc in keys_data:
        c.setFillColor(colors.HexColor("#F8FAFC"))
        c.setStrokeColor(colors.HexColor("#CBD5E1"))
        c.roundRect(MARGIN_INNER, y - 95, PAGE_WIDTH - MARGIN_INNER - MARGIN_OUTER, 105, 6, stroke=1, fill=1)
        c.setFont("Helvetica-Bold", 12)
        c.setFillColor(colors.HexColor("#0F172A"))
        c.drawString(MARGIN_INNER + 14, y - 12, ktitle)
        c.setFont("Helvetica-Bold", 10.5)
        c.setFillColor(colors.HexColor("#1D4ED8"))
        c.drawString(MARGIN_INNER + 14, y - 32, kchords)
        c.setFont("Helvetica", 9.5)
        c.setFillColor(colors.HexColor("#334155"))
        c.drawString(MARGIN_INNER + 14, y - 54, kdesc[:92])
        if len(kdesc) > 92:
            c.drawString(MARGIN_INNER + 14, y - 68, kdesc[92:])
        y -= 130
    draw_footer(c, 9, "Chord Families & Keys")
    c.showPage()

    # --- PAGE 10: CAPO TRANSPOSITION CHART ---
    c.setFont("Helvetica-Bold", 18)
    c.setFillColor(colors.HexColor("#111827"))
    c.drawString(MARGIN_OUTER, PAGE_HEIGHT - 75, "Capo Transposition Reference Chart")
    c.setFont("Helvetica", 10)
    c.setFillColor(colors.HexColor("#374151"))
    c.drawString(MARGIN_OUTER, PAGE_HEIGHT - 98, "Use a capo to play songs in any key using simple open chord shapes:")

    headers = ["Chord Shape", "Capo 1", "Capo 2", "Capo 3", "Capo 4", "Capo 5"]
    rows = [
        ["C Shape", "C# / Db", "D", "D# / Eb", "E", "F"],
        ["A Shape", "A# / Bb", "B", "C", "C# / Db", "D"],
        ["G Shape", "G# / Ab", "A", "A# / Bb", "B", "C"],
        ["E Shape", "F", "F# / Gb", "G", "G# / Ab", "A"],
        ["D Shape", "D# / Eb", "E", "F", "F# / Gb", "G"],
        ["Am Shape", "A#m / Bbm", "Bm", "Cm", "C#m / Dbm", "Dm"],
        ["Em Shape", "Fm", "F#m / Gbm", "Gm", "G#m / Abm", "Am"],
    ]
    table_x = MARGIN_OUTER
    table_y = PAGE_HEIGHT - 140
    col_w = (PAGE_WIDTH - MARGIN_INNER - MARGIN_OUTER) / 6.0
    row_h = 34

    c.setFillColor(colors.HexColor("#1E293B"))
    c.rect(table_x, table_y, col_w * 6, row_h, stroke=1, fill=1)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 10)
    for i, h in enumerate(headers):
        c.drawCentredString(table_x + i * col_w + col_w / 2, table_y + 12, h)

    for r_idx, r_data in enumerate(rows):
        ry = table_y - ((r_idx + 1) * row_h)
        c.setFillColor(colors.HexColor("#F8FAFC") if r_idx % 2 == 0 else colors.white)
        c.setStrokeColor(colors.HexColor("#CBD5E1"))
        c.rect(table_x, ry, col_w * 6, row_h, stroke=1, fill=1)
        for c_idx, val in enumerate(r_data):
            c.setFont("Helvetica-Bold" if c_idx == 0 else "Helvetica", 10)
            c.setFillColor(colors.HexColor("#111827"))
            c.drawCentredString(table_x + c_idx * col_w + col_w / 2, ry + 12, val)

    draw_footer(c, 10, "Capo Reference Chart")
    c.showPage()

    # --- PAGES 11 & 12: STRUMMING PATTERNS ---
    for p_idx in range(2):
        pg_num = 11 + p_idx
        left_m = MARGIN_INNER if pg_num % 2 == 1 else MARGIN_OUTER
        c.setFont("Helvetica-Bold", 18)
        c.setFillColor(colors.HexColor("#111827"))
        c.drawString(left_m, PAGE_HEIGHT - 75, f"Part III: Must-Know Strumming Patterns ({p_idx+1}/2)")
        c.setFont("Helvetica", 9.5)
        c.setFillColor(colors.HexColor("#4B5563"))
        c.drawString(left_m, PAGE_HEIGHT - 95, "D = Downstroke (toward floor)   |   U = Upstroke (toward ceiling)   |   - = Ghost strum (miss strings)")

        y = PAGE_HEIGHT - 135
        for st_title, st_meta, st_pat, st_note in STRUMMING_PATTERNS[p_idx * 3 : (p_idx + 1) * 3]:
            c.setFillColor(colors.HexColor("#FAFAFA"))
            c.setStrokeColor(colors.HexColor("#D1D5DB"))
            c.roundRect(left_m, y - 135, PAGE_WIDTH - MARGIN_INNER - MARGIN_OUTER, 145, 6, stroke=1, fill=1)

            c.setFont("Helvetica-Bold", 13)
            c.setFillColor(colors.HexColor("#111827"))
            c.drawString(left_m + 15, y - 15, st_title)

            c.setFont("Helvetica-Oblique", 9.5)
            c.setFillColor(colors.HexColor("#6B7280"))
            c.drawRightString(PAGE_WIDTH - MARGIN_OUTER - 15, y - 15, st_meta)

            c.setFont("Courier-Bold", 16)
            c.setFillColor(colors.HexColor("#B91C1C"))
            c.drawCentredString(PAGE_WIDTH / 2, y - 58, st_pat)

            c.setFont("Helvetica", 9.5)
            c.setFillColor(colors.HexColor("#374151"))
            c.drawString(left_m + 15, y - 102, st_note[:95])
            if len(st_note) > 95:
                c.drawString(left_m + 15, y - 116, st_note[95:])
            y -= 175

        draw_footer(c, pg_num, "Strumming & Rhythm")
        c.showPage()

    # --- PAGE 13: FINGER EXERCISES ---
    c.setFont("Helvetica-Bold", 18)
    c.setFillColor(colors.HexColor("#111827"))
    c.drawString(MARGIN_INNER, PAGE_HEIGHT - 75, "Part IV: Daily 10-Minute Finger Strength Drills")
    y = PAGE_HEIGHT - 120
    for ex_title, ex_desc in EXERCISES:
        c.setFont("Helvetica-Bold", 12)
        c.setFillColor(colors.HexColor("#1E3A8A"))
        c.drawString(MARGIN_INNER, y, ex_title)
        y -= 18
        c.setFont("Helvetica", 10)
        c.setFillColor(colors.HexColor("#374151"))
        words = ex_desc.split()
        line = ""
        for w in words:
            if c.stringWidth(line + w, "Helvetica", 10) < (PAGE_WIDTH - MARGIN_INNER - MARGIN_OUTER):
                line += w + " "
            else:
                c.drawString(MARGIN_INNER, y, line)
                y -= 14
                line = w + " "
        c.drawString(MARGIN_INNER, y, line)
        y -= 32
    draw_footer(c, 13, "Finger Strength Drills")
    c.showPage()

    # --- PAGE 14: CLASSIC PROGRESSIONS ---
    c.setFont("Helvetica-Bold", 18)
    c.setFillColor(colors.HexColor("#111827"))
    c.drawString(MARGIN_OUTER, PAGE_HEIGHT - 75, "Part V: 5 Famous Progressions to Practice Today")
    progs = [
        ("1. The Pop Anthem (I - V - vi - IV)", "G   →   D   →   Em   →   C", "Used in hundreds of hit songs. Practice keeping your ring finger anchored when moving from G to D."),
        ("2. The 50s Ballad Progression (I - vi - IV - V)", "C   →   Am   →   F (or Dm)   →   G", "Smooth, nostalgic, and ideal for slow 6/8 waltz strumming."),
        ("3. The Acoustic Folk Walkdown", "G   →   Cadd9   →   Em7   →   D", "Keep your Ring (3) and Pinky (4) fingers planted on the 3rd fret of the B and e strings for all four chords!"),
        ("4. The Emotional Minor Loop", "Am   →   F   →   C   →   G", "Dramatic and expressive. Great for fingerpicking or slow dynamic strumming."),
        ("5. Classic 3-Chord Rock & Country", "A   →   D   →   E   →   A", "Focus on clean, punchy downstrokes and muting unwanted bass strings on the D chord."),
    ]
    y = PAGE_HEIGHT - 120
    for ptitle, pchords, pnote in progs:
        c.setFont("Helvetica-Bold", 12)
        c.setFillColor(colors.HexColor("#111827"))
        c.drawString(MARGIN_OUTER, y, ptitle)
        c.setFont("Courier-Bold", 13)
        c.setFillColor(colors.HexColor("#047857"))
        c.drawString(MARGIN_OUTER + 15, y - 20, pchords)
        c.setFont("Helvetica", 9.5)
        c.setFillColor(colors.HexColor("#4B5563"))
        c.drawString(MARGIN_OUTER + 15, y - 38, pnote)
        y -= 75
    draw_footer(c, 14, "Classic Chord Progressions")
    c.showPage()

    # --- PAGES 15 to 20: 30-DAY PRACTICE LOG ---
    for log_pg in range(6):
        pg_num = 15 + log_pg
        left_m = MARGIN_INNER if pg_num % 2 == 1 else MARGIN_OUTER
        c.setFont("Helvetica-Bold", 17)
        c.setFillColor(colors.HexColor("#111827"))
        c.drawString(left_m, PAGE_HEIGHT - 72, f"Part VI: 30-Day Guitar Practice Log (Days {log_pg*5 + 1}–{(log_pg+1)*5})")

        y = PAGE_HEIGHT - 105
        for d in range(5):
            day_num = log_pg * 5 + d + 1
            c.setStrokeColor(colors.HexColor("#94A3B8"))
            c.setFillColor(colors.HexColor("#F8FAFC"))
            c.roundRect(left_m, y - 105, PAGE_WIDTH - MARGIN_INNER - MARGIN_OUTER, 112, 5, stroke=1, fill=1)

            c.setFont("Helvetica-Bold", 11)
            c.setFillColor(colors.HexColor("#0F172A"))
            c.drawString(left_m + 12, y - 12, f"DAY {day_num}   |   Date: ____ / ____ / 20____")
            c.setFont("Helvetica", 9.5)
            c.drawRightString(PAGE_WIDTH - MARGIN_OUTER - 12, y - 12, "Practice Time: _____ mins   |   Metronome BPM: _____")

            c.setFont("Helvetica", 9.5)
            c.setFillColor(colors.HexColor("#334155"))
            c.drawString(left_m + 12, y - 34, "[  ] Tuned Guitar     [  ] 5-Min Spider Warmup     [  ] Chord Transitions     [  ] Strumming Rhythm")
            c.drawString(left_m + 12, y - 56, "Chords / Song Practiced: _________________________________________________________________")
            c.drawString(left_m + 12, y - 78, "Notes / Breakthroughs: ___________________________________________________________________")
            y -= 126

        draw_footer(c, pg_num, "30-Day Practice Log")
        c.showPage()

    # --- PAGES 21 to 120: BLANK GUITAR TABLATURE & CHORD WORKSHEETS (100 Pages) ---
    for pg_num in range(21, 121):
        left_m = MARGIN_INNER if pg_num % 2 == 1 else MARGIN_OUTER
        right_x = PAGE_WIDTH - MARGIN_OUTER

        c.setFont("Helvetica-Bold", 11)
        c.setFillColor(colors.HexColor("#111827"))
        c.drawString(left_m, PAGE_HEIGHT - 65, "Song Title: _____________________________________________")
        c.setFont("Helvetica", 9.5)
        c.drawRightString(right_x, PAGE_HEIGHT - 65, "Key: _______   Capo: _____   BPM: _____")

        mini_y = PAGE_HEIGHT - 140
        for b in range(5):
            bx = left_m + b * 104
            c.setFont("Helvetica", 8)
            c.setFillColor(colors.HexColor("#64748B"))
            c.drawString(bx + 12, mini_y + 46, "Chord: ________")
            c.setStrokeColor(colors.HexColor("#475569"))
            c.setLineWidth(1.5)
            c.line(bx + 12, mini_y + 40, bx + 72, mini_y + 40)
            c.setLineWidth(0.6)
            for f in range(1, 5):
                c.line(bx + 12, mini_y + 40 - f * 10, bx + 72, mini_y + 40 - f * 10)
            for s in range(6):
                c.line(bx + 12 + s * 12, mini_y, bx + 12 + s * 12, mini_y + 40)

        staff_y = PAGE_HEIGHT - 185
        for st in range(6):
            c.setFont("Helvetica-Bold", 9)
            c.setFillColor(colors.HexColor("#1E293B"))
            c.drawString(left_m, staff_y - 9, "T")
            c.drawString(left_m, staff_y - 21, "A")
            c.drawString(left_m, staff_y - 33, "B")

            c.setStrokeColor(colors.HexColor("#64748B"))
            c.setLineWidth(0.65)
            for line_i in range(6):
                ly = staff_y - (line_i * 7.5)
                c.line(left_m + 14, ly, right_x, ly)

            c.setLineWidth(0.9)
            c.line(left_m + 14, staff_y, left_m + 14, staff_y - 37.5)
            c.line(left_m + (right_x - left_m) / 2, staff_y, left_m + (right_x - left_m) / 2, staff_y - 37.5)
            c.line(right_x, staff_y, right_x, staff_y - 37.5)
            staff_y -= 86

        draw_footer(c, pg_num, "Guitar Tablature & Songwriting Sheet")
        c.showPage()

    c.save()
    print(f"Generated Interior PDF: {filename}")

def build_cover_pdf(filename):
    inch = 72.0
    spine_w = 120 * 0.002252 * inch
    bleed = 0.125 * inch
    trim_w = 8.5 * inch
    trim_h = 11.0 * inch

    total_w = bleed + trim_w + spine_w + trim_w + bleed
    total_h = bleed + trim_h + bleed

    c = canvas.Canvas(filename, pagesize=(total_w, total_h))
    c.setTitle("Acoustic Guitar Guide Cover")

    c.setFillColor(colors.HexColor("#14181F"))
    c.rect(0, 0, total_w, total_h, stroke=0, fill=1)

    front_x = bleed + trim_w + spine_w
    back_x = bleed

    center_fx = front_x + trim_w / 2
    center_fy = total_h * 0.44
    c.setStrokeColor(colors.HexColor("#D97706"))
    c.setLineWidth(3)
    c.circle(center_fx, center_fy, 135, stroke=1, fill=0)
    c.setStrokeColor(colors.HexColor("#F59E0B"))
    c.setLineWidth(1)
    c.circle(center_fx, center_fy, 125, stroke=1, fill=0)
    c.setFillColor(colors.HexColor("#0B0D11"))
    c.circle(center_fx, center_fy, 118, stroke=0, fill=1)

    string_offsets = [-30, -18, -6, 6, 18, 30]
    for idx, off in enumerate(string_offsets):
        c.setStrokeColor(colors.HexColor("#EAB308") if idx < 3 else colors.HexColor("#E2E8F0"))
        c.setLineWidth(2.2 - idx * 0.22)
        c.line(center_fx + off, bleed, center_fx + off, total_h - bleed)

    c.setFillColor(colors.HexColor("#14181F"))
    c.rect(front_x + 36, total_h - 260, trim_w - 72, 185, stroke=0, fill=1)

    c.setFillColor(colors.HexColor("#F59E0B"))
    c.setFont("Helvetica-Bold", 13)
    c.drawCentredString(center_fx, total_h - 95, "COMPLETE STUDIO & PRACTICE EDITION")

    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 34)
    c.drawCentredString(center_fx, total_h - 140, "THE ULTIMATE BEGINNER'S")
    c.drawCentredString(center_fx, total_h - 180, "ACOUSTIC GUITAR")
    c.setFillColor(colors.HexColor("#FBBF24"))
    c.setFont("Helvetica-Bold", 26)
    c.drawCentredString(center_fx, total_h - 218, "CHORD & PRACTICE GUIDE")

    c.setFillColor(colors.HexColor("#CBD5E1"))
    c.setFont("Helvetica", 12)
    c.drawCentredString(center_fx, total_h - 246, "Essential Open Chords  •  Strumming Patterns  •  Finger Drills  •  100 Tab Pages")

    c.setFillColor(colors.HexColor("#14181F"))
    c.rect(front_x + 120, bleed + 35, trim_w - 240, 48, stroke=0, fill=1)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(center_fx, bleed + 54, "MD MOINUL ISLAM")

    c.saveState()
    spine_center_x = bleed + trim_w + spine_w / 2
    c.translate(spine_center_x, total_h / 2)
    c.rotate(-90)
    c.setFillColor(colors.HexColor("#FBBF24"))
    c.setFont("Helvetica-Bold", 9.5)
    c.drawCentredString(0, -3, "THE ULTIMATE BEGINNER'S ACOUSTIC GUITAR CHORD & PRACTICE GUIDE   |   MD MOINUL ISLAM")
    c.restoreState()

    bx_margin = back_x + 54
    c.setFillColor(colors.HexColor("#FBBF24"))
    c.setFont("Helvetica-Bold", 20)
    c.drawString(bx_margin, total_h - 110, "Learn Faster. Strum Cleaner. Write Your Own Music.")

    c.setFillColor(colors.HexColor("#E2E8F0"))
    c.setFont("Helvetica", 11.5)
    back_text = [
        "Stop scrolling through confusing online charts and start building real",
        "muscle memory. Designed specifically for acoustic and electric guitar",
        "beginners, this all-in-one handbook combines clear visual chord diagrams",
        "with structured daily practice tools.",
        "",
        "Inside This Complete Handbook:",
        "  ✓  12 Essential Open & Transition Chords with Finger Placements",
        "  ✓  Songwriting Key Cheat Sheets & Full Capo Transposition Chart",
        "  ✓  6 Versatile Strumming Patterns for Pop, Folk, Rock & Ballads",
        "  ✓  10-Minute Finger Dexterity Drills to Eliminate Fret Buzz",
        "  ✓  30-Day Guided Practice Logbook to Track Your Daily Progress",
        "  ✓  100 Blank Guitar Tablature & Chord Diagram Worksheets"
    ]
    by = total_h - 155
    for line in back_text:
        if line.startswith("Inside"):
            c.setFont("Helvetica-Bold", 12.5)
            c.setFillColor(colors.HexColor("#F59E0B"))
        elif line.startswith("  ✓"):
            c.setFont("Helvetica", 11)
            c.setFillColor(colors.white)
        else:
            c.setFont("Helvetica", 11)
            c.setFillColor(colors.HexColor("#CBD5E1"))
        c.drawString(bx_margin, by, line)
        by -= 22

    barcode_w = 2.0 * inch
    barcode_h = 1.2 * inch
    barcode_x = back_x + trim_w - barcode_w - 36
    barcode_y = bleed + 36
    c.setFillColor(colors.white)
    c.rect(barcode_x, barcode_y, barcode_w, barcode_h, stroke=0, fill=1)

    c.save()
    print(f"Generated Cover PDF: {filename}")

if __name__ == "__main__":
    os.makedirs("output", exist_ok=True)
    build_interior_pdf("output/Acoustic_Guitar_Guide_Interior_120p.pdf")
    build_cover_pdf("output/Acoustic_Guitar_Guide_Cover_120p.pdf")
