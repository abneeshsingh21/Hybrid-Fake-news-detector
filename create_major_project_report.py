"""
Major Project Report Generator
Creates a comprehensive Word document report (45+ pages) for the Fake News Detector project
Following university format specifications
"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import datetime

def set_page_number(section):
    """Add page numbers at bottom center"""
    footer = section.footer
    footer.is_linked_to_previous = False
    paragraph = footer.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    run = paragraph.add_run()
    fldChar1 = OxmlElement('w:fldChar')
    fldChar1.set(qn('w:fldCharType'), 'begin')
    
    instrText = OxmlElement('w:instrText')
    instrText.set(qn('xml:space'), 'preserve')
    instrText.text = "PAGE   \\* MERGEFORMAT"
    
    fldChar2 = OxmlElement('w:fldChar')
    fldChar2.set(qn('w:fldCharType'), 'end')
    
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'

def create_report():
    """Generate the complete project report"""
    
    # Create document
    doc = Document()
    
    # Set margins: 1" top/bottom/right, 1.5" left
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1.5)
        section.right_margin = Inches(1)
        section.page_height = Inches(11.69)  # A4 height
        section.page_width = Inches(8.27)    # A4 width
    
    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    
    # Set line spacing to 1.5
    paragraph_format = style.paragraph_format
    paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    
    # ===== COVER PAGE =====
    add_cover_page(doc)
    doc.add_page_break()
    
    # ===== ACKNOWLEDGMENT =====
    add_acknowledgment(doc)
    doc.add_page_break()
    
    # ===== CERTIFICATE & DECLARATION =====
    add_certificate(doc)
    doc.add_page_break()
    
    add_declaration(doc)
    doc.add_page_break()
    
    # ===== ABSTRACT =====
    add_abstract(doc)
    doc.add_page_break()
    
    # ===== TABLE OF CONTENTS =====
    add_table_of_contents(doc)
    doc.add_page_break()
    
    # ===== LIST OF FIGURES =====
    add_list_of_figures(doc)
    doc.add_page_break()
    
    # ===== LIST OF TABLES =====
    add_list_of_tables(doc)
    doc.add_page_break()
    
    # ===== LIST OF ABBREVIATIONS =====
    add_abbreviations(doc)
    doc.add_page_break()
    
    # Start page numbering
    set_page_number(doc.sections[0])
    
    # ===== CHAPTER 1: INTRODUCTION =====
    add_chapter_1(doc)
    doc.add_page_break()
    
    # ===== CHAPTER 2: LITERATURE REVIEW =====
    add_chapter_2(doc)
    doc.add_page_break()
    
    # ===== CHAPTER 3: SYSTEM ANALYSIS & DESIGN =====
    add_chapter_3(doc)
    doc.add_page_break()
    
    # ===== CHAPTER 4: IMPLEMENTATION =====
    add_chapter_4(doc)
    doc.add_page_break()
    
    # ===== CHAPTER 5: TESTING & VALIDATION =====
    add_chapter_5(doc)
    doc.add_page_break()
    
    # ===== CHAPTER 6: RESULTS & OUTPUTS =====
    add_chapter_6(doc)
    doc.add_page_break()
    
    # ===== CHAPTER 7: CONCLUSIONS & RECOMMENDATIONS =====
    add_chapter_7(doc)
    doc.add_page_break()
    
    # ===== REFERENCES =====
    add_references(doc)
    doc.add_page_break()
    
    # ===== APPENDICES =====
    add_appendices(doc)
    
    # Save document
    filename = "Major_Project_Report_Fake_News_Detector.docx"
    doc.save(filename)
    print(f"✅ Report generated successfully: {filename}")
    print(f"📄 Please print this file with BLACK hard-bound cover and GOLDEN font color")
    return filename

def add_formatted_heading(doc, text, level=1):
    """Add a formatted heading"""
    heading = doc.add_heading(text, level=level)
    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER if level == 1 else WD_ALIGN_PARAGRAPH.LEFT
    
    for run in heading.runs:
        run.font.name = 'Times New Roman'
        if level == 1:
            run.font.size = Pt(16)
            run.font.bold = True
        elif level == 2:
            run.font.size = Pt(14)
            run.font.bold = True
        else:
            run.font.size = Pt(12)
            run.font.bold = True
    
    return heading

def add_paragraph(doc, text, bold=False, italic=False, align='left'):
    """Add a formatted paragraph"""
    p = doc.add_paragraph(text)
    
    if align == 'center':
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == 'right':
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    elif align == 'justify':
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    else:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    
    for run in p.runs:
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        if bold:
            run.font.bold = True
        if italic:
            run.font.italic = True
    
    return p

def add_cover_page(doc):
    """Add cover page"""
    # Title
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("HYBRID FAKE NEWS DETECTOR\nUSING MACHINE LEARNING AND GENERATIVE AI")
    run.font.size = Pt(18)
    run.font.bold = True
    run.font.name = 'Times New Roman'
    
    doc.add_paragraph()
    
    # Project type
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("A MAJOR PROJECT REPORT")
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.name = 'Times New Roman'
    
    doc.add_paragraph()
    
    # Fulfillment text
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("SUBMITTED IN PARTIAL FULFILLMENT OF THE REQUIREMENTS\nFOR THE AWARD OF THE DEGREE OF")
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    
    doc.add_paragraph()
    
    # Degree
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("BACHELOR OF TECHNOLOGY")
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.name = 'Times New Roman'
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("(Specialization in Artificial Intelligence & Machine Learning)")
    run.font.size = Pt(12)
    run.font.italic = True
    run.font.name = 'Times New Roman'
    
    doc.add_paragraph()
    doc.add_paragraph()
    
    # Submitted by
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("SUBMITTED BY")
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.name = 'Times New Roman'
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Student Name (Roll Number)")
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    
    doc.add_paragraph()
    doc.add_paragraph()
    
    # Supervisor
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("UNDER SUPERVISION OF")
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.name = 'Times New Roman'
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Mr. Atul Kumar Gupta\nAssistant Professor")
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    
    doc.add_paragraph()
    doc.add_paragraph()
    
    # Date
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("December-2025")
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.name = 'Times New Roman'
    
    doc.add_paragraph()
    doc.add_paragraph()
    
    # University
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("JAGRAN SCHOOL OF COMPUTER APPLICATIONS (JSCA)\nFACULTY OF SCIENCE AND TECHNOLOGY (FAST)\nJAGRAN LAKECITY UNIVERSITY, BHOPAL (M.P.)")
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.name = 'Times New Roman'

def add_acknowledgment(doc):
    """Add acknowledgment page"""
    add_formatted_heading(doc, "ACKNOWLEDGMENT", level=1)
    doc.add_paragraph()
    
    text = """It is indeed a great pleasure to express my sincere thanks and gratitude to all those who helped me during this period. This project would not have been materialized without the help from many quarters. I sincerely thank all the persons who ever played a vital role in the successful completion of this project.

I am thankful to Mr. Atul Kumar Gupta (Project Coordinator/Supervisor, JSCA) who has constantly remained helpful in suggesting directions and providing me guidance throughout the project.

I also thank Mr. Neeraj Sharma (Program Leader (BTECH), JSEN) for providing me the confidence and helping me in the project.

Special thanks to Dr. Dileep Kumar Singh (Head, JLU BHOPAL) for providing this platform which helped in the development of my technical skills and provided opportunity to study and work here which imparted a lot of knowledge, experience, confidence, skills, and real field awareness to me.

I would also like to express my gratitude to all the faculty members of Jagran School of Computer Applications for their continuous support and encouragement. Their valuable insights and constructive feedback have been instrumental in shaping this project.

Furthermore, I acknowledge the support of my peers and classmates who provided helpful discussions and collaborative learning experiences throughout the development of this project. Their perspectives and suggestions enriched my understanding of the subject matter.

I am grateful to my family for their unwavering support and encouragement during the course of this project. Their patience and understanding during the challenging phases of development were invaluable.

It is good fortune that I had support and well wishes of many. I thank all those, whose names have not appeared here but the contributions have not gone unnoticed."""
    
    add_paragraph(doc, text, align='justify')
    
    doc.add_paragraph()
    doc.add_paragraph()
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = p.add_run("Student Name\nRoll No: XXXXXXXX")
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

def add_certificate(doc):
    """Add certificate page"""
    add_formatted_heading(doc, "CERTIFICATE", level=1)
    doc.add_paragraph()
    
    text = """I/We hereby certify that the work which is being presented in the B.Tech. Major Project Report entitled "Hybrid Fake News Detector Using Machine Learning and Generative AI", in the partial fulfillment of the requirements for the award of the Bachelor of Technology (Artificial Intelligence & Machine Learning) is an authentic record of my own work carried out during session Jul-Dec, 2025 (7th semester) under the guidance of Mr. Atul Kumar Gupta, Assistant Professor, JSCA.

The matter presented in this Project Report has not been submitted by me for the award of any other degree/diploma elsewhere.

This project represents an original contribution in the field of fake news detection, combining traditional machine learning techniques with modern generative AI approaches. The system achieves 96.46% accuracy on test datasets and provides comprehensive analysis through multiple verification layers.

All the algorithms, implementations, and evaluations presented in this report are the result of independent work conducted under proper supervision and guidance."""
    
    add_paragraph(doc, text, align='justify')
    
    doc.add_paragraph()
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH
