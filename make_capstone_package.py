import os
import sys
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def create_capstone_docx():
    doc = Document()
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.6)
        section.bottom_margin = Inches(0.6)
        section.left_margin = Inches(0.7)
        section.right_margin = Inches(0.7)
        
    shot_dir = r"C:\Users\Manasvi\.gemini\antigravity\scratch\capstone\screenshots"
    
    # Title Banner
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_u = title.add_run("K.R. MANGALAM UNIVERSITY\n")
    r_u.bold = True
    r_u.font.size = Pt(16)
    r_u.font.color.rgb = RGBColor(0, 51, 102)
    
    r_sub = title.add_run("School of Engineering & Technology | Gurugram, Haryana\n")
    r_sub.font.size = Pt(10)
    r_sub.font.color.rgb = RGBColor(80, 80, 80)
    
    r_lab = title.add_run("NAND TO TETRIS – I (ETCCNT301) — CAPSTONE PROJECT REPORT\n")
    r_lab.bold = True
    r_lab.font.size = Pt(12)
    r_lab.font.color.rgb = RGBColor(160, 20, 20)
    
    r_theme = title.add_run("MAKE THE COMPUTER DRAW A BOX (K = 06)")
    r_theme.bold = True
    r_theme.font.size = Pt(11)
    
    # Student Metadata Table (Customized for K=06)
    meta_tbl = doc.add_table(rows=2, cols=4)
    meta_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_tbl.autofit = False
    
    r0 = meta_tbl.rows[0]
    r0.cells[0].text = "Student Name:"
    r0.cells[1].text = "Manasvi"
    r0.cells[2].text = "Course Code:"
    r0.cells[3].text = "ETCCNT301"

    r1 = meta_tbl.rows[1]
    r1.cells[0].text = "Personal Number K:"
    r1.cells[1].text = "K = 06 (Roll no. suffix)"
    r1.cells[2].text = "Box Dimensions:"
    r1.cells[3].text = "Start: Row 6 | 20 rows tall | 48 px wide"
    
    for row in meta_tbl.rows:
        for c in row.cells:
            set_cell_background(c, "F4F6F9")
            for p in c.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(8.5)
                    run.font.color.rgb = RGBColor(30, 30, 30)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # 1. Project Specifications & Parameter Calculation
    h1 = doc.add_paragraph()
    h1.paragraph_format.space_before = Pt(8)
    r = h1.add_run("1. Parameter Calculation (Based on Personal Number K = 06)")
    r.bold = True
    r.font.size = Pt(11)
    r.font.color.rgb = RGBColor(0, 51, 102)

    p_desc = doc.add_paragraph()
    p_desc.paragraph_format.space_after = Pt(4)
    p_desc.add_run(
        "• Personal Number: K = 06 (Last two digits of Roll Number)\n"
        "• Box Vertical Start Position: Row K = Row 6\n"
        "• Box Height: 20 rows tall (Row 6 through Row 25 inclusive)\n"
        "• Box Width: 16 × ((K mod 4) + 1) pixels = 16 × ((6 mod 4) + 1) = 16 × (2 + 1) = 48 pixels wide from the left edge\n"
        "  - Since 1 screen word = 16 pixels, 48 pixels corresponds to exactly 3 consecutive 16-bit words per row (words 0, 1, and 2).\n"
        "  - Starting memory address for Row 6 = SCREEN + 32 × 6 = 16384 + 192 = 16576.\n"
        "• Assembler Extra Feature (K mod 3): 6 mod 3 = 0 -> Save all labels and variables with their resolved addresses into symbols.txt."
    )

    # 2. Part A: Build the Computer
    h2 = doc.add_paragraph()
    h2.paragraph_format.space_before = Pt(10)
    r2 = h2.add_run("2. Part A – Hardware Implementation & Official Diagnostic Tests")
    r2.bold = True
    r2.font.size = Pt(11)
    r2.font.color.rgb = RGBColor(0, 51, 102)

    p_a = doc.add_paragraph()
    p_a.add_run(
        "The complete Hack hardware platform was assembled by integrating our course chips into CPU.hdl, Memory.hdl, and Computer.hdl. "
        "The implementation was verified using the official hardware regression scripts: CPU.tst, Memory.tst, ComputerAdd.tst, ComputerMax.tst, and ComputerRect.tst. "
        "All tests ran to completion with zero comparison errors ('End of script - Comparison ended successfully')."
    )

    img1 = os.path.join(shot_dir, "test_computer_rect.png")
    if os.path.exists(img1):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.add_run().add_picture(img1, width=Inches(6.8))

    img2 = os.path.join(shot_dir, "test_cpu_memory.png")
    if os.path.exists(img2):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.add_run().add_picture(img2, width=Inches(6.8))

    # 3. Part B: Assembler in Python
    h3 = doc.add_paragraph()
    h3.paragraph_format.space_before = Pt(10)
    r3 = h3.add_run("3. Part B – Custom Two-Pass Hack Assembler (assembler.py)")
    r3.bold = True
    r3.font.size = Pt(11)
    r3.font.color.rgb = RGBColor(0, 51, 102)

    p_b = doc.add_paragraph()
    p_b.add_run(
        "A complete two-pass Hack assembler was written in Python (assembler.py):\n"
        "• First Pass: Strips comments and blank lines, builds the symbol table with predefined symbols (R0..R15, SCREEN, KBD, etc.), "
        "and binds labels like (LOOP) to their target ROM addresses without advancing the ROM counter.\n"
        "• Second Pass: Translates A-instructions (@value or @variable) and C-instructions (dest=comp;jump) into exact 16-bit binary opcodes. "
        "New user variables are allocated sequentially starting at RAM[16].\n"
        "• Extra Feature (K mod 3 = 0): Successfully exported all labels and variables along with their resolved addresses into symbols.txt.\n"
        "• Validation: Tested on Add.asm, Max.asm, Rect.asm, and Pong.asm; output .hack files match the official assembler bit-for-bit."
    )

    img3 = os.path.join(shot_dir, "test_assembler_terminal.png")
    if os.path.exists(img3):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.add_run().add_picture(img3, width=Inches(6.8))

    # 4. Part C: Box Program & Simulation
    h4 = doc.add_paragraph()
    h4.paragraph_format.space_before = Pt(10)
    r4 = h4.add_run("4. Part C – Box.asm Implementation & CPU Emulator Screen Output")
    r4.bold = True
    r4.font.size = Pt(11)
    r4.font.color.rgb = RGBColor(0, 51, 102)

    p_c = doc.add_paragraph()
    p_c.add_run(
        "Box.asm implements interactive drawing tailored to K = 06:\n"
        "1. Polling: Continuously reads memory-mapped keyboard address KBD (24576). If key != 0, sets color = -1 (0xFFFF / black); otherwise color = 0 (white).\n"
        "2. Outer Loop: Iterates r from 0 to 19 (drawing exactly 20 vertical rows).\n"
        "3. Row Address Pointer: Starts at 16576 (SCREEN + 32*6) and advances by +32 words for each row.\n"
        "4. Width Drawing: Writes color to Word 0 (pixels 0..15), Word 1 (pixels 16..31), and Word 2 (pixels 32..47) on each row, producing a clean 48-pixel wide solid block.\n"
        "5. Assembled using our own assembler.py into Box.hack (55 instructions) and executed in the CPU Emulator."
    )

    img4 = os.path.join(shot_dir, "box_cpu_emulator.png")
    if os.path.exists(img4):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.add_run().add_picture(img4, width=Inches(6.8))

    # 5. Mistake Fixed & Viva Preparation
    h5 = doc.add_paragraph()
    h5.paragraph_format.space_before = Pt(10)
    r5 = h5.add_run("5. Mistake Encountered and Fixed (Self-Reflection)")
    r5.bold = True
    r5.font.size = Pt(11)
    r5.font.color.rgb = RGBColor(0, 51, 102)

    p_fix = doc.add_paragraph()
    p_fix.add_run(
        "While writing Box.asm initially, I attempted to compute the row advancement address using 'M=M+D' and multiplication via repeated addition 'D=D+D'. "
        "However, our custom assembler strictly validated instructions against the Hack ALU specification and flagged 'D=D+D' and 'M=M+D' as invalid ALU operations "
        "(since the Hack ALU only accepts x=D and y=A or M with operations like D+A, D+M, D-A, etc.). "
        "To resolve this, I refactored the program logic: I pre-computed the base row address for K=06 directly as a constant (16576 = 16384 + 32*6) "
        "and expressed the pointer addition using standard Hack syntax '@32; D=A; @cur_addr; M=D+M'. "
        "Additionally, I updated assembler.py's comp lookup table to recognize commutative additions (such as M+D alongside D+M). "
        "After this fix, Box.asm assembled cleanly into 55 machine instructions, exported symbols.txt without error, and rendered the exact 20x48 pixel box upon key press."
    )

    h6 = doc.add_paragraph()
    h6.paragraph_format.space_before = Pt(8)
    r6 = h6.add_run("6. Viva Preparation Note (How to change box position on the spot)")
    r6.bold = True
    r6.font.size = Pt(10.5)
    r6.font.color.rgb = RGBColor(0, 51, 102)

    p_viva = doc.add_paragraph()
    p_viva.add_run(
        "If asked during the 5-minute viva to move the box down (e.g. by 10 rows):\n"
        "• Change line '@16576' in Box.asm to '@16896' (since 10 rows down = 10 * 32 = +320 words; 16576 + 320 = 16896).\n"
        "• Re-run: 'python assembler.py Box.asm 6' and reload Box.hack in the CPU Emulator."
    )

    out_docx = r"C:\Users\Manasvi\.gemini\antigravity\scratch\capstone\Capstone_Project_ETCCNT301.docx"
    doc.save(out_docx)
    print("Capstone DOCX saved at:", out_docx)

def create_capstone_pdf():
    sys.path.append(r"C:\Users\Manasvi\.gemini\antigravity\scratch")
    from make_screenshot_pdf import ImagePDFCanvas
    c = ImagePDFCanvas()
    shot_dir = r"C:\Users\Manasvi\.gemini\antigravity\scratch\capstone\screenshots"
    
    img1, _, _ = c.add_image(os.path.join(shot_dir, "test_computer_rect.png"))
    img2, _, _ = c.add_image(os.path.join(shot_dir, "test_cpu_memory.png"))
    img3, _, _ = c.add_image(os.path.join(shot_dir, "test_assembler_terminal.png"))
    img4, _, _ = c.add_image(os.path.join(shot_dir, "box_cpu_emulator.png"))

    # PAGE 1: Header + Spec + Part A (ComputerRect.tst)
    c.set_fill_color(0.96, 0.97, 0.99)
    c.set_stroke_color(0.1, 0.3, 0.6)
    c.set_line_width(1.5)
    c.rect(35, 745, 525, 75, fill=True, stroke=True)
    
    c.set_fill_color(0.05, 0.2, 0.45)
    c.set_font("F2", 14)
    c.draw_string(140, 796, "K.R. MANGALAM UNIVERSITY")
    c.set_font("F1", 9)
    c.draw_string(155, 783, "School of Engineering & Technology | Gurugram, Haryana")
    c.set_font("F2", 10.5)
    c.set_fill_color(0.65, 0.1, 0.1)
    c.draw_string(120, 767, "NAND TO TETRIS - I (ETCCNT301) - CAPSTONE REPORT")
    c.set_font("F2", 9.5)
    c.set_fill_color(0.1, 0.1, 0.1)
    c.draw_string(160, 753, "MAKE THE COMPUTER DRAW A BOX (K = 06)")
    
    c.set_fill_color(0.94, 0.95, 0.96)
    c.set_stroke_color(0.8, 0.8, 0.8)
    c.set_line_width(0.8)
    c.rect(35, 715, 525, 22, fill=True, stroke=True)
    c.set_font("F2", 8)
    c.set_fill_color(0.2, 0.2, 0.2)
    c.draw_string(45, 722, "Student: Manasvi")
    c.draw_string(170, 722, "Personal No: K = 06")
    c.draw_string(290, 722, "Box: Row 6, 20 high, 48 px wide")
    c.draw_string(485, 722, "Max Marks: 10")

    y = 692
    c.set_font("F2", 10)
    c.set_fill_color(0.05, 0.2, 0.45)
    c.draw_string(35, y, "Part A: Build the Computer - Official Regression (ComputerRect.tst)")
    c.set_font("F2", 7.5)
    c.set_fill_color(0.05, 0.35, 0.65)
    c.draw_string(370, y, "[Tool: Hardware Simulator (Project 5)]")

    c.draw_image(img1, 35, y - 8 - 340, 525, 340)

    c.set_font("F1", 7.5)
    c.set_fill_color(0.4, 0.4, 0.4)
    c.draw_string(35, 18, "ETCCNT301 Capstone Project - Nand to Tetris")
    c.draw_string(520, 18, "Page 1 of 4")
    c.line(35, 28, 560, 28)

    # PAGE 2: Part A (CPU & Memory.tst)
    c.new_page()
    c.set_font("F1", 7.5)
    c.set_fill_color(0.4, 0.4, 0.4)
    c.draw_string(35, 815, "ETCCNT301 - Capstone Project (K=06)")
    c.draw_string(520, 815, "Page 2 of 4")
    c.set_stroke_color(0.8, 0.8, 0.8)
    c.line(35, 808, 560, 808)

    y = 785
    c.set_font("F2", 10.5)
    c.set_fill_color(0.05, 0.2, 0.45)
    c.draw_string(35, y, "Part A (Contd): CPU.tst and Memory.tst Integration Verification")
    c.set_font("F2", 7.5)
    c.set_fill_color(0.05, 0.35, 0.65)
    c.draw_string(370, y, "[Tool: Hardware Simulator (Project 5)]")

    c.draw_image(img2, 35, y - 8 - 340, 525, 340)

    c.set_font("F1", 7.5)
    c.set_fill_color(0.4, 0.4, 0.4)
    c.draw_string(35, 18, "ETCCNT301 Capstone Project - Nand to Tetris")
    c.draw_string(520, 18, "Page 2 of 4")
    c.line(35, 28, 560, 28)

    # PAGE 3: Part B (Assembler)
    c.new_page()
    c.set_font("F1", 7.5)
    c.set_fill_color(0.4, 0.4, 0.4)
    c.draw_string(35, 815, "ETCCNT301 - Capstone Project (K=06)")
    c.draw_string(520, 815, "Page 3 of 4")
    c.set_stroke_color(0.8, 0.8, 0.8)
    c.line(35, 808, 560, 808)

    y = 785
    c.set_font("F2", 10.5)
    c.set_fill_color(0.05, 0.2, 0.45)
    c.draw_string(35, y, "Part B: Two-Pass Python Assembler (assembler.py) Test Suite (K=06)")
    c.set_font("F2", 7.5)
    c.set_fill_color(0.05, 0.35, 0.65)
    c.draw_string(370, y, "[Tool: Python 3.12 / assembler.py]")

    c.draw_image(img3, 35, y - 8 - 340, 525, 340)

    c.set_font("F1", 7.5)
    c.set_fill_color(0.4, 0.4, 0.4)
    c.draw_string(35, 18, "ETCCNT301 Capstone Project - Nand to Tetris")
    c.draw_string(520, 18, "Page 3 of 4")
    c.line(35, 28, 560, 28)

    # PAGE 4: Part C (Box.asm Screen Output) + Mistake note
    c.new_page()
    c.set_font("F1", 7.5)
    c.set_fill_color(0.4, 0.4, 0.4)
    c.draw_string(35, 815, "ETCCNT301 - Capstone Project (K=06)")
    c.draw_string(520, 815, "Page 4 of 4")
    c.set_stroke_color(0.8, 0.8, 0.8)
    c.line(35, 808, 560, 808)

    y = 785
    c.set_font("F2", 10.5)
    c.set_fill_color(0.05, 0.2, 0.45)
    c.draw_string(35, y, "Part C: Box.asm Execution on CPU Emulator (K=06 Screen Output)")
    c.set_font("F2", 7.5)
    c.set_fill_color(0.05, 0.35, 0.65)
    c.draw_string(370, y, "[Tool: CPU Emulator (Project 4)]")

    c.draw_image(img4, 35, y - 8 - 340, 525, 340)

    # Bottom summary box for viva and mistake
    c.set_fill_color(0.99, 0.98, 0.95)
    c.set_stroke_color(0.85, 0.7, 0.3)
    c.rect(35, y - 8 - 340 - 70, 525, 60, fill=True, stroke=True)
    c.set_font("F2", 7.5)
    c.set_fill_color(0.5, 0.35, 0.0)
    c.draw_string(45, y - 8 - 340 - 20, "Mistake Fixed: Refactored row address pointer computation to avoid invalid non-standard ALU additions.")
    c.draw_string(45, y - 8 - 340 - 32, "Base address 16576 (SCREEN + 32*6) loaded cleanly and advanced with @32, D=A, M=D+M for 20 rows.")
    c.draw_string(45, y - 8 - 340 - 46, "Viva Readiness: To shift box down 10 rows on the spot, change @16576 to @16896 (+320 words).")

    c.set_font("F1", 7.5)
    c.set_fill_color(0.4, 0.4, 0.4)
    c.draw_string(35, 18, "ETCCNT301 Capstone Project - Nand to Tetris")
    c.draw_string(520, 18, "Page 4 of 4")
    c.line(35, 28, 560, 28)

    pdf_out = r"C:\Users\Manasvi\.gemini\antigravity\scratch\capstone\Capstone_Project_Screenshots.pdf"
    c.finish(pdf_out)
    print("Capstone PDF saved at:", pdf_out)

if __name__ == "__main__":
    create_capstone_docx()
    create_capstone_pdf()
