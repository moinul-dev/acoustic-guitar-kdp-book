import os
import textwrap
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors

PAGE_WIDTH, PAGE_HEIGHT = letter  # 612 x 792 points (8.5 x 11 inches)
MARGIN_INNER = 54
MARGIN_OUTER = 45
MARGIN_TOP = 54
MARGIN_BOTTOM = 54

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
    ("01. THE CAMPFIRE GROOVE", "4/4 TIME  •  85–100 BPM  •  ALL-PURPOSE POP & ROCK",
     ["D", "-", "D", "U", "-", "U", "D", "U"],
     ["1", "(2)", "&", "(3)", "&", "4", "&", ""],
     "Keep your strumming wrist moving like a steady pendulum. On beats 2 and 3, let your pick pass over the strings without touching them."),
    ("02. ACOUSTIC POP BALLAD", "4/4 TIME  •  70–85 BPM  •  SLOW & EMOTIONAL",
     ["D", "-", "D", "-", "D", "U", "D", "U"],
     ["1", "2", "3", "&", "4", "&", "", ""],
     "Accent beats 2 and 4 slightly harder to mimic a drummer's snare hit. Ideal for romantic singer-songwriter tracks."),
    ("03. UPBEAT FOLK & COUNTRY", "4/4 TIME  •  110–130 BPM  •  ROOT-STRUM FEEL",
     ["D", "-", "D", "U", "D", "-", "D", "U"],
     ["1", "2", "&", "3", "4", "&", "", ""],
     "Pluck only the single lowest bass note of the chord on beats 1 and 3, then brush the full chord cleanly on beats 2 and 4."),
    ("04. SLOW 6/8 WALTZ", "6/8 TIME  •  60–75 BPM  •  SWAYING RHYTHM",
     ["D", "-", "-", "D", "U", "D", "-", "-", "D", "U"],
     ["1", "2", "3", "4", "5", "6", "", "", "", ""],
     "Count in groups of six. Give beat 1 a strong downstroke and beat 4 a medium downstroke for a classic swaying ballad feel."),
    ("05. PERCUSSIVE PALM MUTE", "4/4 TIME  •  95–110 BPM  •  MODERN R&B & POP",
     ["D", "X", "U", "-", "U", "X", "U", "-"],
     ["1", "2", "&", "(3)", "&", "4", "&", ""],
     "'X' = Chuck / Palm Mute: Rest the side of your strumming palm lightly against the strings while strumming to create a crisp percussive snap."),
    ("06. DRIVING INDIE ROCK", "4/4 TIME  •  120–140 BPM  •  HIGH ENERGY",
     ["D", "D", "U", "U", "D", "U", "-", "-"],
     ["1", "2", "&", "(3)", "&", "4", "&", ""],
     "Keep your grip on the pick relaxed so it glides smoothly across the steel strings during fast consecutive upstrokes."),
]

EXERCISES = [
    ("DRILL 01 // THE 1-2-3-4 SPIDER WALK",
     "Place Index (1) on 6th string 1st fret, Middle (2) on 2nd fret, Ring (3) on 3rd fret, Pinky (4) on 4th fret. Walk down string by string. Keep fingertips hovering just 5mm above the strings—never lift them high into the air."),
    ("DRILL 02 // THE 60-SECOND CHORD SWITCH",
     "Set a timer for 1 minute. Switch cleanly between G Major and C Major. Speed does not matter—only count switches where every string rings clearly without buzzing. Track your daily record in Part VI."),
    ("DRILL 03 // ANCHOR FINGER PIVOT (Am TO C)",
     "Form A Minor. Notice your Index (1) and Middle (2) fingers stay glued to the exact same frets when changing to C Major! Only move your Ring (3) finger. Always spot shared 'anchor fingers' before switching."),
    ("DRILL 04 // BLIND BASS-NOTE TARGETING",
     "Hold G Major, pluck only the 6th string (root), then strum the bottom 4 strings. Switch to C Major, pluck the 5th string, then strum. This trains your right hand to hit accurate bass notes without looking down."),
]

def draw_wrapped_text(c, text, x, y, max_chars, line_height=14, font_name="Helvetica", font_size=9.5, color="#334155"):
    c.setFont(font_name, font_size)
    c.setFillColor(colors.HexColor(color))
    wrapped = textwrap.wrap(text, width=max_chars)
    for line in wrapped:
        c.drawString(x, y, line)
        y -= line_height
    return y

def draw_modern_header(c, left_m, right_x, chapter_tag, title):
    c.saveState()
    c.setFillColor(colors.HexColor("#111827"))
    c.roundRect(left_m, PAGE_HEIGHT - 88, right_x - left_m, 44, 6, stroke=0, fill=1)
    c.setFillColor(colors.HexColor("#F59E0B"))
    c.setFont("Helvetica-Bold", 8.5)
    c.drawString(left_m + 14, PAGE_HEIGHT - 60, chapter_tag.upper())
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 15)
    c.drawString(left_m + 14, PAGE_HEIGHT - 78, title)
    c.restoreState()

def draw_pro_tip_box(c, left_m, right_x, y, tip_text):
    c.saveState()
    box_w = right_x - left_m
    c.setFillColor(colors.HexColor("#FEF3C7"))
    c.setStrokeColor(colors.HexColor("#F59E0B"))
    c.setLineWidth(1.2)
    c.roundRect(left_m, y - 42, box_w, 46, 5, stroke=1, fill=1)
    c.setFillColor(colors.HexColor("#B45309"))
    c.setFont("Helvetica-Bold", 9)
    c.drawString(left_m + 12, y - 13, "STUDIO PRO TIP:")
    draw_wrapped_text(c, tip_text, left_m + 12, y - 26, max_chars=88, line_height=12, font_size=9, color="#78350F")
    c.restoreState()

def draw_footer(c, page_num, section_title):
    c.saveState()
    c.setStrokeColor(colors.HexColor("#CBD5E1"))
    c.setLineWidth(0.6)
    c.line(MARGIN_OUTER, MARGIN_BOTTOM - 15, PAGE_WIDTH - MARGIN_OUTER, MARGIN_BOTTOM - 15)
    c.setFont("Helvetica-Bold", 8.5)
    c.setFillColor(colors.HexColor("#475569"))
    if page_num % 2 == 0:
        c.drawString(MARGIN_OUTER, MARGIN_BOTTOM - 28, f"{page_num:02d}   |   {section_title.upper()}")
    else:
        c.drawRightString(PAGE_WIDTH - MARGIN_OUTER, MARGIN_BOTTOM - 28, f"{section_title.upper()}   |   {page_num:02d}")
    c.restoreState()

def draw_chord_box(c, x, y, name, subtitle, frets, fingers):
    c.saveState()
    box_w = 158
    box_h = 186
    # Shadow effect
    c.setFillColor(colors.HexColor("#E2E8F0"))
    c.roundRect(x + 2, y - 2, box_w, box_h, 7, stroke=0, fill=1)
    # Main card
    c.setStrokeColor(colors.HexColor("#94A3B8"))
    c.setLineWidth(0.8)
    c.setFillColor(colors.white)
    c.roundRect(x, y, box_w, box_h, 7, stroke=1, fill=1)

    # Dark header strip on card
    c.setFillColor(colors.HexColor("#1E293B"))
    c.roundRect(x, y + box_h - 36, box_w, 36, 7, stroke=0, fill=1)
    c.rect(x, y + box_h - 36, box_w, 12, stroke=0, fill=1)

    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 11.5)
    c.drawCentredString(x + box_w / 2, y + box_h - 17, name)
    c.setFont("Helvetica", 7.2)
    c.setFillColor(colors.HexColor("#FBBF24"))
    c.drawCentredString(x + box_w / 2, y + box_h - 29, subtitle)

    grid_x = x + 34
    grid_y = y + 30
    grid_w = 90
    grid_h = 98
    string_spacing = grid_w / 5.0
    fret_spacing = grid_h / 4.0

    # Fret numbers on left
    c.setFont("Helvetica-Bold", 7)
    c.setFillColor(colors.HexColor("#64748B"))
    for f in range(1, 5):
        fy = grid_y + grid_h - (f * fret_spacing) + (fret_spacing / 2.0) - 2.5
        c.drawRightString(grid_x - 7, fy, f"{f}fr")

    # Nut
    c.setStrokeColor(colors.HexColor("#0F172A"))
    c.setLineWidth(3.2)
    c.line(grid_x, grid_y + grid_h, grid_x + grid_w, grid_y + grid_h)

    c.setLineWidth(0.9)
    for f in range(1, 5):
        fy = grid_y + grid_h - (f * fret_spacing)
        c.line(grid_x, fy, grid_x + grid_w, fy)

    for s in range(6):
        sx = grid_x + (s * string_spacing)
        c.setLineWidth(1.5 - (s * 0.15))
        c.line(sx, grid_y, sx, grid_y + grid_h)

    string_names = ["E", "A", "D", "G", "B", "e"]
    for s in range(6):
        sx = grid_x + (s * string_spacing)
        fret = frets[s]
        finger = fingers[s]

        c.setFont("Helvetica-Bold", 7.5)
        c.setFillColor(colors.HexColor("#334155"))
        c.drawCentredString(sx, grid_y - 13, string_names[s])

        if fret == -1:
            c.setFont("Helvetica-Bold", 9)
            c.setFillColor(colors.HexColor("#DC2626"))
            c.drawCentredString(sx, grid_y + grid_h + 6, "X")
        elif fret == 0:
            c.setFont("Helvetica-Bold", 9)
            c.setFillColor(colors.HexColor("#16A34A"))
            c.drawCentredString(sx, grid_y + grid_h + 6, "O")
        elif 1 <= fret <= 4:
            dot_y = grid_y + grid_h - (fret * fret_spacing) + (fret_spacing / 2.0)
            c.setFillColor(colors.HexColor("#D97706"))
            c.circle(sx, dot_y, 7.8, stroke=0, fill=1)
            if finger:
                c.setFillColor(colors.white)
                c.setFont("Helvetica-Bold", 8.5)
                c.drawCentredString(sx, dot_y - 3, finger)

    c.restoreState()

def build_interior_pdf(filename):
    c = canvas.Canvas(filename, pagesize=letter)
    c.setTitle("The Ultimate Beginner's Acoustic Guitar Chord & Practice Guide")
    c.setAuthor("Md Moinul Islam")

    # --- PAGE 1: HALF TITLE ---
    c.setFillColor(colors.HexColor("#0F172A"))
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT * 0.62, "THE ULTIMATE BEGINNER'S")
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT * 0.57, "ACOUSTIC GUITAR")
    c.setFont("Helvetica-Bold", 16)
    c.setFillColor(colors.HexColor("#D97706"))
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT * 0.52, "CHORD & PRACTICE GUIDE")
    c.showPage()

    # --- PAGE 2: COPYRIGHT & EDITION ---
    c.setFont("Helvetica-Bold", 11)
    c.setFillColor(colors.HexColor("#0F172A"))
    c.drawString(MARGIN_OUTER, PAGE_HEIGHT - 120, "The Ultimate Beginner's Acoustic Guitar Chord & Practice Guide")
    c.setFont("Helvetica", 9.5)
    c.setFillColor(colors.HexColor("#334155"))
    lines = [
        "Copyright © 2026 by Md Moinul Islam. All rights reserved.",
        "",
        "No part of this publication may be reproduced, distributed, or transmitted in any form",
        "or by any means, including photocopying, recording, or other electronic or mechanical",
        "methods, without the prior written permission of the author, except in the case of",
        "brief quotations embodied in critical reviews and personal practice use.",
        "",
        "Studio & Practice Edition  •  First Printing 2026",
        "Standard Concert Pitch Reference: A4 = 440 Hz (E2 - A2 - D3 - G3 - B3 - E4)",
        "Printed on Archival-Grade Paper for Musicians, Songwriters & Students."
    ]
    y = PAGE_HEIGHT - 150
    for line in lines:
        c.drawString(MARGIN_OUTER, y, line)
        y -= 15
    c.showPage()

    # --- PAGE 3: MODERN TITLE PAGE ---
    c.setFillColor(colors.HexColor("#111827"))
    c.rect(MARGIN_INNER, PAGE_HEIGHT - 290, PAGE_WIDTH - MARGIN_INNER - MARGIN_OUTER, 210, stroke=0, fill=1)

    c.setFillColor(colors.HexColor("#F59E0B"))
    c.setFont("Helvetica-Bold", 11)
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - 120, "MODERN STUDIO & PRACTICE HANDBOOK")

    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 26)
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - 160, "THE ULTIMATE BEGINNER'S")
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - 194, "ACOUSTIC GUITAR")
    c.setFillColor(colors.HexColor("#FBBF24"))
    c.setFont("Helvetica-Bold", 21)
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - 228, "CHORD & PRACTICE GUIDE")

    c.setFont("Helvetica", 11.5)
    c.setFillColor(colors.HexColor("#334155"))
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - 340, "Master Essential Open Chords, Fretboard Navigation, Strumming Grooves,")
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - 358, "Finger Dexterity Drills, and 100 Songwriting Tablature Worksheets")

    c.setStrokeColor(colors.HexColor("#D97706"))
    c.setLineWidth(2)
    c.line(PAGE_WIDTH * 0.35, PAGE_HEIGHT - 410, PAGE_WIDTH * 0.65, PAGE_HEIGHT - 410)

    c.setFont("Helvetica-Bold", 14)
    c.setFillColor(colors.HexColor("#0F172A"))
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - 450, "WRITTEN & ARRANGED BY")
    c.setFont("Helvetica-Bold", 18)
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - 475, "MD MOINUL ISLAM")
    c.showPage()

    # --- PAGE 4: TABLE OF CONTENTS ---
    draw_modern_header(c, MARGIN_OUTER, PAGE_WIDTH - MARGIN_OUTER, "Navigation & Curriculum", "Table of Contents")
    toc = [
        ("PART I // GETTING STARTED & FRETBOARD MAP", "05"),
        ("   • String Gauge Selection, Posture & Fret Placement Sweet Spot", "05"),
        ("   • Standard Tuning & Complete 12-Fret Note Map", "06"),
        ("PART II // ESSENTIAL OPEN CHORD LIBRARY (12 CORE CHORDS)", "07"),
        ("   • Foundation Major & Minor Shapes (C, G, D, A, E, Am, Em, Dm)", "07"),
        ("   • Modern Acoustic & Transition Shapes (F, Cadd9, Dsus4, A7)", "08"),
        ("   • Songwriting Key Families & Capo Transposition Matrix", "09"),
        ("PART III // RHYTHM & 6 MUST-KNOW STRUMMING GROOVES", "11"),
        ("PART IV // DAILY 10-MINUTE FINGER DEXTERITY DRILLS", "13"),
        ("PART V // 5 HIT CHORD PROGRESSIONS TO PLAY TODAY", "14"),
        ("PART VI // 30-DAY GUIDED PRACTICE LOGBOOK", "15"),
        ("PART VII // BLANK TABLATURE & SONGWRITING SHEETS", "21"),
    ]
    y = PAGE_HEIGHT - 125
    for title, pg in toc:
        if title.startswith("PART"):
            c.setFont("Helvetica-Bold", 11)
            c.setFillColor(colors.HexColor("#0F172A"))
        else:
            c.setFont("Helvetica", 10)
            c.setFillColor(colors.HexColor("#475569"))
        c.drawString(MARGIN_OUTER, y, title)
        c.setFont("Helvetica-Bold", 10.5)
        c.drawRightString(PAGE_WIDTH - MARGIN_OUTER, y, pg)
        y -= 24
    draw_footer(c, 4, "Table of Contents")
    c.showPage()

    # --- PAGE 5: PART I - GETTING STARTED ---
    draw_modern_header(c, MARGIN_INNER, PAGE_WIDTH - MARGIN_OUTER, "Part I // Setup & Technique", "Getting Started Without Finger Pain")
    sections_p5 = [
        ("01. Choose the Right String Gauge First",
         "If your fingertips feel raw during your first two weeks, it is completely normal—and often made worse by heavy factory strings. Switch to Extra Light (.010-.047) or Custom Light (.011-.052) Phosphor Bronze acoustic strings. They require significantly less finger pressure while producing bright, balanced tone."),
        ("02. Thumb Anchor & Wrist Arch",
         "Never wrap your palm tightly against the back of the guitar neck like a baseball bat. Place the flat pad of your thumb behind the center of the neck. This naturally arches your fingers so your fingertips come straight down onto the strings without accidentally muting neighboring strings."),
        ("03. The Fret Wire Sweet Spot",
         "Do not press directly on top of the metal fret wire (which causes a dull thud), and do not press in the back half of the fret space (which causes metallic buzzing). Place your fingertip just behind the metal fret wire—closest to the guitar body."),
    ]
    y = PAGE_HEIGHT - 125
    for heading, body in sections_p5:
        c.setFont("Helvetica-Bold", 12)
        c.setFillColor(colors.HexColor("#B45309"))
        c.drawString(MARGIN_INNER, y, heading)
        y -= 18
        y = draw_wrapped_text(c, body, MARGIN_INNER, y, max_chars=88, line_height=15, font_size=10.2, color="#1E293B")
        y -= 20

    draw_pro_tip_box(c, MARGIN_INNER, PAGE_WIDTH - MARGIN_OUTER, 210,
                     "Practice 15 minutes every single day rather than 2 hours once a week. Your brain builds muscle memory and finger calluses during sleep between short daily sessions.")
    draw_footer(c, 5, "Setup & Technique")
    c.showPage()

    # --- PAGE 6: FRETBOARD NOTE MAP (1st to 12th Fret) ---
    draw_modern_header(c, MARGIN_OUTER, PAGE_WIDTH - MARGIN_OUTER, "Part I // Fretboard Navigation", "Standard Tuning & 12-Fret Note Map")
    c.setFont("Helvetica", 10)
    c.setFillColor(colors.HexColor("#334155"))
    c.drawString(MARGIN_OUTER, PAGE_HEIGHT - 112, "Memorize the notes on the 6th (E) and 5th (A) strings first—they serve as root notes for every chord shape:")

    fret_notes = [
        ("1st (e)", ["E", "F", "F#", "G", "G#", "A", "A#", "B", "C", "C#", "D", "D#", "E"]),
        ("2nd (B)", ["B", "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]),
        ("3rd (G)", ["G", "G#", "A", "A#", "B", "C", "C#", "D", "D#", "E", "F", "F#", "G"]),
        ("4th (D)", ["D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B", "C", "C#", "D"]),
        ("5th (A)", ["A", "A#", "B", "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A"]),
        ("6th (E)", ["E", "F", "F#", "G", "G#", "A", "A#", "B", "C", "C#", "D", "D#", "E"]),
    ]
    fb_x = MARGIN_OUTER + 45
    fb_y = PAGE_HEIGHT - 155
    col_w = (PAGE_WIDTH - MARGIN_INNER - MARGIN_OUTER - 45) / 13.0
    row_h = 28

    # Fret Header
    c.setFillColor(colors.HexColor("#1E293B"))
    c.rect(MARGIN_OUTER, fb_y, PAGE_WIDTH - MARGIN_INNER - MARGIN_OUTER, 24, stroke=0, fill=1)
    c.setFillColor(colors.HexColor("#FBBF24"))
    c.setFont("Helvetica-Bold", 8.5)
    c.drawString(MARGIN_OUTER + 6, fb_y + 8, "STRING")
    for f in range(13):
        label = "OPEN" if f == 0 else str(f)
        c.drawCentredString(fb_x + f * col_w + col_w / 2, fb_y + 8, label)

    for s_idx, (s_label, notes) in enumerate(fret_notes):
        ry = fb_y - ((s_idx + 1) * row_h)
        c.setFillColor(colors.HexColor("#F8FAFC") if s_idx % 2 == 0 else colors.white)
        c.setStrokeColor(colors.HexColor("#CBD5E1"))
        c.rect(MARGIN_OUTER, ry, PAGE_WIDTH - MARGIN_INNER - MARGIN_OUTER, row_h, stroke=1, fill=1)
        c.setFont("Helvetica-Bold", 9)
        c.setFillColor(colors.HexColor("#0F172A"))
        c.drawString(MARGIN_OUTER + 6, ry + 10, s_label)
        for f_idx, note in enumerate(notes):
            cx = fb_x + f_idx * col_w + col_w / 2
            if f_idx in [3, 5, 7, 9, 12]:
                c.setFillColor(colors.HexColor("#FEF3C7"))
                c.circle(cx, ry + 14, 9.5, stroke=0, fill=1)
            c.setFont("Helvetica-Bold" if "#" not in note else "Helvetica", 8.5)
            c.setFillColor(colors.HexColor("#0F172A") if "#" not in note else colors.HexColor("#64748B"))
            c.drawCentredString(cx, ry + 10, note)

    # Symbol Key
    y_sym = PAGE_HEIGHT - 385
    c.setFont("Helvetica-Bold", 12)
    c.setFillColor(colors.HexColor("#0F172A"))
    c.drawString(MARGIN_OUTER, y_sym, "How to Read Chord Diagrams in Part II:")
    legend = [
        ("O (Green Circle):", "Play OPEN string (let it ring without fretting)."),
        ("X (Red Cross):", "MUTE or skip string (do not strum)."),
        ("Fingers 1–4:", "1 = Index  •  2 = Middle  •  3 = Ring  •  4 = Pinky."),
    ]
    y_sym -= 22
    for k, v in legend:
        c.setFont("Helvetica-Bold", 10)
        c.setFillColor(colors.HexColor("#B45309"))
        c.drawString(MARGIN_OUTER, y_sym, k)
        c.setFont("Helvetica", 10)
        c.setFillColor(colors.HexColor("#334155"))
        c.drawString(MARGIN_OUTER + 115, y_sym, v)
        y_sym -= 20

    draw_footer(c, 6, "Fretboard Note Map")
    c.showPage()

    # --- PAGES 7 & 8: ESSENTIAL CHORD LIBRARY ---
    for page_idx in range(2):
        pg_num = 7 + page_idx
        left_m = MARGIN_INNER if pg_num % 2 == 1 else MARGIN_OUTER
        right_x = PAGE_WIDTH - MARGIN_OUTER
        title = "Foundation Major & Minor Chords" if page_idx == 0 else "Modern Acoustic & Transition Chords"
        draw_modern_header(c, left_m, right_x, f"Part II // Chord Library ({page_idx+1}/2)", title)

        subset = CHORDS_DATA[page_idx * 6 : (page_idx + 1) * 6]
        for idx, (cname, csub, frets, fingers) in enumerate(subset):
            col = idx % 3
            row = idx // 3
            bx = left_m + col * 172
            by = PAGE_HEIGHT - 305 - (row * 212)
            draw_chord_box(c, bx, by, cname, csub, frets, fingers)

        draw_pro_tip_box(c, left_m, right_x, 125,
                         "Arpeggio Test: After forming any chord above, pluck each string individually from top to bottom. If a string buzzes, curve your finger knuckle slightly more.")
        draw_footer(c, pg_num, "Essential Chord Library")
        c.showPage()

    # --- PAGE 9: SONGWRITING KEYS ---
    draw_modern_header(c, MARGIN_INNER, PAGE_WIDTH - MARGIN_OUTER, "Part II // Music Theory Made Simple", "Songwriting Key Families Cheat Sheet")
    keys_data = [
        ("KEY OF G MAJOR  —  The Acoustic Singer-Songwriter Standard", "G Major   •   A Minor   •   B Minor   •   C Major   •   D Major   •   E Minor",
         "Over 80% of acoustic pop, country, and folk hits use chords from this family. Mastering G, C, D, and Em unlocks hundreds of songs immediately."),
        ("KEY OF C MAJOR  —  Natural & Piano-Friendly", "C Major   •   D Minor   •   E Minor   •   F Major   •   G Major   •   A Minor",
         "Contains zero sharps or flats. Use the easy 4-string F Major shape until your index finger builds strength for full barre chords."),
        ("KEY OF D MAJOR  —  Bright & Uplifting Acoustic", "D Major   •   E Minor   •   F# Minor   •   G Major   •   A Major   •   B Minor",
         "Produces rich open-string resonance. D, G, and A form the classic 1-4-5 progression heard in timeless rock and blues songs."),
        ("KEY OF A MAJOR  —  Classic Rock & Country", "A Major   •   B Minor   •   C# Minor   •   D Major   •   E Major   •   F# Minor",
         "Uses the three bold open major chords (A, D, E). Keep your index finger hovering near the 2nd fret for effortless transitions."),
    ]
    y = PAGE_HEIGHT - 115
    for ktitle, kchords, kdesc in keys_data:
        c.setFillColor(colors.HexColor("#F8FAFC"))
        c.setStrokeColor(colors.HexColor("#CBD5E1"))
        c.roundRect(MARGIN_INNER, y - 98, PAGE_WIDTH - MARGIN_INNER - MARGIN_OUTER, 106, 6, stroke=1, fill=1)
        c.setFont("Helvetica-Bold", 11.5)
        c.setFillColor(colors.HexColor("#0F172A"))
        c.drawString(MARGIN_INNER + 14, y - 12, ktitle)
        c.setFont("Helvetica-Bold", 10.5)
        c.setFillColor(colors.HexColor("#D97706"))
        c.drawString(MARGIN_INNER + 14, y - 32, kchords)
        draw_wrapped_text(c, kdesc, MARGIN_INNER + 14, y - 54, max_chars=86, line_height=14, font_size=9.5, color="#334155")
        y -= 128
    draw_footer(c, 9, "Songwriting Key Families")
    c.showPage()

    # --- PAGE 10: CAPO TRANSPOSITION MATRIX ---
    draw_modern_header(c, MARGIN_OUTER, PAGE_WIDTH - MARGIN_OUTER, "Part II // Quick Reference", "Capo Transposition Matrix (Frets 1–7)")
    c.setFont("Helvetica", 10)
    c.setFillColor(colors.HexColor("#334155"))
    c.drawString(MARGIN_OUTER, PAGE_HEIGHT - 112, "Place your capo on the fret number below to play difficult flat/sharp keys using easy open chord shapes:")

    headers = ["Open Shape", "Capo 1", "Capo 2", "Capo 3", "Capo 4", "Capo 5", "Capo 6", "Capo 7"]
    rows = [
        ["C Shape", "C#", "D", "Eb", "E", "F", "F#", "G"],
        ["A Shape", "Bb", "B", "C", "C#", "D", "Eb", "E"],
        ["G Shape", "Ab", "A", "Bb", "B", "C", "C#", "D"],
        ["E Shape", "F", "F#", "G", "Ab", "A", "Bb", "B"],
        ["D Shape", "Eb", "E", "F", "F#", "G", "Ab", "A"],
        ["Am Shape", "Bbm", "Bm", "Cm", "C#m", "Dm", "Ebm", "Em"],
        ["Em Shape", "Fm", "F#m", "Gm", "G#m", "Am", "Bbm", "Bm"],
    ]
    table_x = MARGIN_OUTER
    table_y = PAGE_HEIGHT - 155
    col_w = (PAGE_WIDTH - MARGIN_INNER - MARGIN_OUTER) / 8.0
    row_h = 34

    c.setFillColor(colors.HexColor("#1E293B"))
    c.rect(table_x, table_y, col_w * 8, row_h, stroke=0, fill=1)
    c.setFillColor(colors.HexColor("#FBBF24"))
    c.setFont("Helvetica-Bold", 9.5)
    for i, h in enumerate(headers):
        c.drawCentredString(table_x + i * col_w + col_w / 2, table_y + 12, h)

    for r_idx, r_data in enumerate(rows):
        ry = table_y - ((r_idx + 1) * row_h)
        c.setFillColor(colors.HexColor("#F8FAFC") if r_idx % 2 == 0 else colors.white)
        c.setStrokeColor(colors.HexColor("#CBD5E1"))
        c.rect(table_x, ry, col_w * 8, row_h, stroke=1, fill=1)
        for c_idx, val in enumerate(r_data):
            c.setFont("Helvetica-Bold" if c_idx == 0 else "Helvetica", 10)
            c.setFillColor(colors.HexColor("#0F172A"))
            c.drawCentredString(table_x + c_idx * col_w + col_w / 2, ry + 12, val)

    draw_pro_tip_box(c, MARGIN_OUTER, PAGE_WIDTH - MARGIN_OUTER, 220,
                     "Singers' Secret: If a song feels too low for your voice, clamp your capo on Fret 2 or 3 and play the exact same chord shapes you already know!")
    draw_footer(c, 10, "Capo Transposition Matrix")
    c.showPage()

    # --- PAGES 11 & 12: VISUAL STRUMMING PATTERNS ---
    for p_idx in range(2):
        pg_num = 11 + p_idx
        left_m = MARGIN_INNER if pg_num % 2 == 1 else MARGIN_OUTER
        right_x = PAGE_WIDTH - MARGIN_OUTER
        draw_modern_header(c, left_m, right_x, f"Part III // Rhythm & Groove ({p_idx+1}/2)", "Must-Know Acoustic Strumming Patterns")

        y = PAGE_HEIGHT - 120
        for st_title, st_meta, arrows, counts, st_note in STRUMMING_PATTERNS[p_idx * 3 : (p_idx + 1) * 3]:
            box_w = right_x - left_m
            c.setFillColor(colors.white)
            c.setStrokeColor(colors.HexColor("#94A3B8"))
            c.roundRect(left_m, y - 155, box_w, 162, 6, stroke=1, fill=1)

            c.setFillColor(colors.HexColor("#F1F5F9"))
            c.rect(left_m + 1, y - 24, box_w - 2, 28, stroke=0, fill=1)

            c.setFont("Helvetica-Bold", 11.5)
            c.setFillColor(colors.HexColor("#0F172A"))
            c.drawString(left_m + 14, y - 14, st_title)

            c.setFont("Helvetica-Bold", 8.5)
            c.setFillColor(colors.HexColor("#B45309"))
            c.drawRightString(right_x - 14, y - 14, st_meta)

            # Visual Beat Grid
            step_w = (box_w - 40) / len(arrows)
            for b_i, (arr, cnt) in enumerate(zip(arrows, counts)):
                bx = left_m + 20 + b_i * step_w + step_w / 2
                # Count badge
                c.setFont("Helvetica-Bold", 9)
                c.setFillColor(colors.HexColor("#64748B"))
                c.drawCentredString(bx, y - 48, cnt)
                # Strum Symbol
                if arr == "D":
                    c.setFillColor(colors.HexColor("#DC2626"))
                    c.setFont("Helvetica-Bold", 16)
                    c.drawCentredString(bx, y - 75, "↓ D")
                elif arr == "U":
                    c.setFillColor(colors.HexColor("#2563EB"))
                    c.setFont("Helvetica-Bold", 16)
                    c.drawCentredString(bx, y - 75, "↑ U")
                elif arr == "X":
                    c.setFillColor(colors.HexColor("#0F172A"))
                    c.setFont("Helvetica-Bold", 16)
                    c.drawCentredString(bx, y - 75, "✕")
                else:
                    c.setFillColor(colors.HexColor("#CBD5E1"))
                    c.setFont("Helvetica-Bold", 16)
                    c.drawCentredString(bx, y - 75, "•")

            draw_wrapped_text(c, st_note, left_m + 14, y - 112, max_chars=86, line_height=13, font_size=9.2, color="#334155")
            y -= 185

        draw_footer(c, pg_num, "Strumming Patterns")
        c.showPage()

    # --- PAGE 13: FINGER EXERCISES ---
    draw_modern_header(c, MARGIN_INNER, PAGE_WIDTH - MARGIN_OUTER, "Part IV // Muscle Memory", "Daily 10-Minute Finger Dexterity Drills")
    y = PAGE_HEIGHT - 125
    for ex_title, ex_desc in EXERCISES:
        c.setFont("Helvetica-Bold", 11.5)
        c.setFillColor(colors.HexColor("#B45309"))
        c.drawString(MARGIN_INNER, y, ex_title)
        y -= 18
        y = draw_wrapped_text(c, ex_desc, MARGIN_INNER, y, max_chars=88, line_height=14, font_size=10, color="#1E293B")
        y -= 22
    draw_pro_tip_box(c, MARGIN_INNER, PAGE_WIDTH - MARGIN_OUTER, 145,
                     "Always practice Drill 01 and Drill 02 with a free metronome app set to 60 BPM. Only increase speed by 5 BPM once you play cleanly 4 times in a row.")
    draw_footer(c, 13, "Finger Dexterity Drills")
    c.showPage()

    # --- PAGE 14: CLASSIC PROGRESSIONS ---
    draw_modern_header(c, MARGIN_OUTER, PAGE_WIDTH - MARGIN_OUTER, "Part V // Real Song Application", "5 Hit Chord Progressions to Play Today")
    progs = [
        ("01. THE POP ANTHEM  (I – V – vi – IV)", "G    →    D    →    Em    →    C",
         "Heard in hundreds of chart-topping songs. Keep your Ring finger (3) anchored on the 2nd string 3rd fret when moving from G to D."),
        ("02. THE 50s BALLAD LOOP  (I – vi – IV – V)", "C    →    Am    →    F (or Dm)    →    G",
         "Warm, nostalgic, and timeless. Pair this progression with Strumming Pattern #04 (Slow 6/8 Waltz)."),
        ("03. MODERN ACOUSTIC WALKDOWN", "G    →    Cadd9    →    Em7    →    D",
         "Keep your Ring (3) and Pinky (4) fingers locked on the 3rd fret of the B and e strings across all four chords for a lush studio sound!"),
        ("04. EMOTIONAL MINOR PROGRESSION", "Am    →    F    →    C    →    G",
         "Dramatic and expressive. Sounds amazing with slow dynamics—strum softly on Am and F, then build volume on C and G."),
        ("05. CLASSIC 3-CHORD ROCK & COUNTRY", "A    →    D    →    E    →    A",
         "Focus on crisp, confident downstrokes and avoid hitting the thick 6th string when strumming the D Major chord."),
    ]
    y = PAGE_HEIGHT - 120
    for ptitle, pchords, pnote in progs:
        c.setFont("Helvetica-Bold", 11.5)
        c.setFillColor(colors.HexColor("#0F172A"))
        c.drawString(MARGIN_OUTER, y, ptitle)
        c.setFont("Courier-Bold", 13)
        c.setFillColor(colors.HexColor("#D97706"))
        c.drawString(MARGIN_OUTER + 14, y - 20, pchords)
        draw_wrapped_text(c, pnote, MARGIN_OUTER + 14, y - 38, max_chars=88, line_height=13, font_size=9.5, color="#475569")
        y -= 82
    draw_footer(c, 14, "Hit Chord Progressions")
    c.showPage()

    # --- PAGES 15 to 20: 30-DAY PRACTICE LOG ---
    for log_pg in range(6):
        pg_num = 15 + log_pg
        left_m = MARGIN_INNER if pg_num % 2 == 1 else MARGIN_OUTER
        right_x = PAGE_WIDTH - MARGIN_OUTER
        draw_modern_header(c, left_m, right_x, "Part VI // Consistency Tracker", f"30-Day Guitar Practice Log (Days {log_pg*5 + 1:02d}–{(log_pg+1)*5:02d})")

        y = PAGE_HEIGHT - 115
        for d in range(5):
            day_num = log_pg * 5 + d + 1
            c.setStrokeColor(colors.HexColor("#94A3B8"))
            c.setFillColor(colors.HexColor("#F8FAFC"))
            c.roundRect(left_m, y - 102, right_x - left_m, 108, 5, stroke=1, fill=1)

            c.setFont("Helvetica-Bold", 10.5)
            c.setFillColor(colors.HexColor("#0F172A"))
            c.drawString(left_m + 12, y - 12, f"DAY {day_num:02d}   |   Date: ____ / ____ / 20____")
            c.setFont("Helvetica-Bold", 9)
            c.setFillColor(colors.HexColor("#B45309"))
            c.drawRightString(right_x - 12, y - 12, "Duration: _____ mins   |   Metronome: _____ BPM")

            c.setFont("Helvetica", 9.5)
            c.setFillColor(colors.HexColor("#334155"))
            c.drawString(left_m + 12, y - 33, "☐ Tuned Guitar      ☐ 5-Min Spider Drill      ☐ Chord Transitions      ☐ Strumming Groove")
            c.drawString(left_m + 12, y - 55, "Chords / Song Practiced: _________________________________________________________________")
            c.drawString(left_m + 12, y - 77, "Breakthroughs & Focus Areas: ____________________________________________________________")
            y -= 122

        draw_footer(c, pg_num, "30-Day Practice Log")
        c.showPage()

    # --- PAGES 21 to 120: BLANK GUITAR TABLATURE & CHORD WORKSHEETS (100 Pages) ---
    for pg_num in range(21, 121):
        left_m = MARGIN_INNER if pg_num % 2 == 1 else MARGIN_OUTER
        right_x = PAGE_WIDTH - MARGIN_OUTER

        c.setFont("Helvetica-Bold", 10.5)
        c.setFillColor(colors.HexColor("#0F172A"))
        c.drawString(left_m, PAGE_HEIGHT - 65, "SONG TITLE: ____________________________________________")
        c.setFont("Helvetica-Bold", 9)
        c.setFillColor(colors.HexColor("#475569"))
        c.drawRightString(right_x, PAGE_HEIGHT - 65, "KEY: ______   CAPO: ____   BPM: _____")

        mini_y = PAGE_HEIGHT - 138
        for b in range(5):
            bx = left_m + b * 104
            c.setFont("Helvetica-Bold", 7.5)
            c.setFillColor(colors.HexColor("#64748B"))
            c.drawString(bx + 12, mini_y + 45, "CHORD: _______")
            c.setStrokeColor(colors.HexColor("#1E293B"))
            c.setLineWidth(1.8)
            c.line(bx + 12, mini_y + 40, bx + 72, mini_y + 40)
            c.setLineWidth(0.6)
            for f in range(1, 5):
                c.line(bx + 12, mini_y + 40 - f * 10, bx + 72, mini_y + 40 - f * 10)
            for s in range(6):
                c.line(bx + 12 + s * 12, mini_y, bx + 12 + s * 12, mini_y + 40)

        staff_y = PAGE_HEIGHT - 182
        for st in range(6):
            c.setFont("Helvetica-Bold", 8.5)
            c.setFillColor(colors.HexColor("#0F172A"))
            c.drawString(left_m, staff_y - 9, "T")
            c.drawString(left_m, staff_y - 21, "A")
            c.drawString(left_m, staff_y - 33, "B")

            c.setStrokeColor(colors.HexColor("#64748B"))
            c.setLineWidth(0.65)
            for line_i in range(6):
                ly = staff_y - (line_i * 7.5)
                c.line(left_m + 14, ly, right_x, ly)

            c.setLineWidth(1.0)
            c.line(left_m + 14, staff_y, left_m + 14, staff_y - 37.5)
            c.line(left_m + (right_x - left_m) / 2, staff_y, left_m + (right_x - left_m) / 2, staff_y - 37.5)
            c.line(right_x, staff_y, right_x, staff_y - 37.5)
            staff_y -= 86

        draw_footer(c, pg_num, "Guitar Tablature & Songwriting Worksheet")
        c.showPage()

    c.save()
    print(f"Generated Modern Interior PDF: {filename}")

def build_cover_pdf(filename):
    inch = 72.0
    spine_w = 120 * 0.002252 * inch
    bleed = 0.125 * inch
    trim_w = 8.5 * inch
    trim_h = 11.0 * inch

    total_w = bleed + trim_w + spine_w + trim_w + bleed
    total_h = bleed + trim_h + bleed

    c = canvas.Canvas(filename, pagesize=(total_w, total_h))
    c.setTitle("Acoustic Guitar Guide Bestseller Cover")

    # Deep Studio Espresso/Charcoal Base
    c.setFillColor(colors.HexColor("#0D0F12"))
    c.rect(0, 0, total_w, total_h, stroke=0, fill=1)

    front_x = bleed + trim_w + spine_w
    back_x = bleed

    # Draw High-Resolution Photorealistic Guitar Image on Front Cover if available
    if os.path.exists("guitar_hero.png"):
        c.drawImage("guitar_hero.png", front_x - 4, 0, width=trim_w + bleed + 4, height=total_h, preserveAspectRatio=False)

    # Top Dark Gradient Header Overlay for Ultra-Crisp Typography
    c.setFillColor(colors.HexColor("#0A0C0E"))
    c.rect(front_x - 2, total_h - 275, trim_w + bleed + 2, 275, stroke=0, fill=1)

    # Accent Gold Rule
    c.setFillColor(colors.HexColor("#F59E0B"))
    c.rect(front_x - 2, total_h - 278, trim_w + bleed + 2, 3, stroke=0, fill=1)

    center_fx = front_x + trim_w / 2

    # Bestseller-Style Top Pill Badge
    badge_w = 270
    badge_h = 24
    c.setFillColor(colors.HexColor("#D97706"))
    c.roundRect(center_fx - badge_w / 2, total_h - 68, badge_w, badge_h, 12, stroke=0, fill=1)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 9.5)
    c.drawCentredString(center_fx, total_h - 59, "COMPLETE STUDIO & PRACTICE EDITION  •  120 PAGES")

    # Main Front Cover Title
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 33)
    c.drawCentredString(center_fx, total_h - 115, "THE ULTIMATE BEGINNER'S")
    c.drawCentredString(center_fx, total_h - 154, "ACOUSTIC GUITAR")

    c.setFillColor(colors.HexColor("#FBBF24"))
    c.setFont("Helvetica-Bold", 25)
    c.drawCentredString(center_fx, total_h - 190, "CHORD & PRACTICE GUIDE")

    c.setFillColor(colors.HexColor("#E2E8F0"))
    c.setFont("Helvetica", 11.5)
    c.drawCentredString(center_fx, total_h - 222, "Master Essential Open Chords, Fretboard Maps, Strumming Grooves,")
    c.drawCentredString(center_fx, total_h - 238, "Finger Dexterity Drills & 100 Songwriting Tablature Sheets")

    # Bottom Dark Author Strip
    c.setFillColor(colors.HexColor("#0A0C0E"))
    c.rect(front_x - 2, 0, trim_w + bleed + 2, 68, stroke=0, fill=1)
    c.setFillColor(colors.HexColor("#F59E0B"))
    c.rect(front_x - 2, 68, trim_w + bleed + 2, 2.5, stroke=0, fill=1)

    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(center_fx, 34, "MD MOINUL ISLAM")

    # Spine (Clean, non-overlapping)
    c.setFillColor(colors.HexColor("#0A0C0E"))
    c.rect(bleed + trim_w, 0, spine_w, total_h, stroke=0, fill=1)
    c.saveState()
    spine_center_x = bleed + trim_w + spine_w / 2
    c.translate(spine_center_x, total_h / 2)
    c.rotate(-90)
    c.setFillColor(colors.HexColor("#FBBF24"))
    c.setFont("Helvetica-Bold", 6.5)
    c.drawCentredString(0, -2.2, "ACOUSTIC GUITAR CHORD & PRACTICE GUIDE  |  MD MOINUL ISLAM")
    c.restoreState()

    # Back Cover Design
    bx_margin = back_x + 54
    c.setFillColor(colors.HexColor("#FBBF24"))
    c.setFont("Helvetica-Bold", 19)
    c.drawString(bx_margin, total_h - 105, "Learn Faster. Strum Cleaner. Write Your Own Music.")

    c.setFillColor(colors.HexColor("#CBD5E1"))
    c.setFont("Helvetica", 11.5)
    back_text = [
        "Stop wasting hours on confusing online charts and start building real",
        "muscle memory. Designed specifically for acoustic and electric guitar",
        "beginners, this all-in-one studio handbook combines crystal-clear chord",
        "diagrams with structured daily practice tools.",
        "",
        "Inside This Complete Handbook:",
        "  ✓  12 Essential Open & Transition Chords with Finger Placements",
        "  ✓  Complete 12-Fret Note Map & Capo Transposition Matrix",
        "  ✓  6 Visual Strumming Grooves for Pop, Folk, Rock & Ballads",
        "  ✓  10-Minute Finger Dexterity Drills to Eliminate Fret Buzz",
        "  ✓  30-Day Guided Practice Logbook to Track Your Daily Progress",
        "  ✓  100 Blank Guitar Tablature & Chord Diagram Worksheets"
    ]
    by = total_h - 150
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

    # KDP Barcode Safe Box
    barcode_w = 2.0 * inch
    barcode_h = 1.2 * inch
    barcode_x = back_x + trim_w - barcode_w - 36
    barcode_y = bleed + 36
    c.setFillColor(colors.white)
    c.rect(barcode_x, barcode_y, barcode_w, barcode_h, stroke=0, fill=1)

    c.save()
    print(f"Generated Bestseller Cover PDF: {filename}")

if __name__ == "__main__":
    os.makedirs("output", exist_ok=True)
    build_interior_pdf("output/Acoustic_Guitar_Guide_Interior_120p.pdf")
    build_cover_pdf("output/Acoustic_Guitar_Guide_Cover_120p.pdf")
