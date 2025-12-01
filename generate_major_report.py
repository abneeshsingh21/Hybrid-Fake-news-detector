"""
Comprehensive Major Project Report Generator for Fake News Detector
Generates a 45+ page Word document following university specifications
"""

from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
import os

def setup_document():
    """Create document with proper formatting"""
    doc = Document()
    
    # Set margins
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1.5)
        section.right_margin = Inches(1)
        section.page_height = Inches(1169)  # A4
        section.page_width = Inches(8.27)
    
    # Set default font style
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    
    # Set line spacing
    paragraph_format = style.paragraph_format
    paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    
    return doc

def add_heading(doc, text, level=1, centered=False):
    """Add formatted heading"""
    h = doc.add_heading(text, level=level)
    
    for run in h.runs:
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
    
    if centered or level == 1:
        h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    return h

def add_text(doc, text, bold=False, align='justify'):
    """Add formatted paragraph"""
    p = doc.add_paragraph(text)
    
    for run in p.runs:
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        if bold:
            run.font.bold = True
    
    if align == 'center':
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == 'right':
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    elif align == 'justify':
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    
    return p

def add_cover_page(doc):
    """Generate cover page"""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("HYBRID FAKE NEWS DETECTOR\nUSING MACHINE LEARNING AND GENERATIVE AI")
    r.font.name = 'Times New Roman'
    r.font.size = Pt(18)
    r.font.bold = True
    
    for _ in range(3):
        doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("A MAJOR PROJECT REPORT")
    r.font.name = 'Times New Roman'
    r.font.size = Pt(14)
    r.font.bold = True
    
    doc.add_paragraph()
    
    add_text(doc, "SUBMITTED IN PARTIAL FULFILLMENT OF THE REQUIREMENTS\nFOR THE AWARD OF THE DEGREE OF", align='center')
    
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("BACHELOR OF TECHNOLOGY")
    r.font.name = 'Times New Roman'
    r.font.size = Pt(14)
    r.font.bold = True
    
    add_text(doc, "(Specialization in Artificial Intelligence & Machine Learning)", align='center')
    
    for _ in range(3):
        doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("SUBMITTED BY")
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)
    r.font.bold = True
    
    add_text(doc, "Student Name (Roll Number)", align='center')
    
    for _ in range(2):
        doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("UNDER SUPERVISION OF")
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)
    r.font.bold = True
    
    add_text(doc, "Mr. Atul Kumar Gupta\nAssistant Professor, JSCA", align='center')
    
    for _ in range(2):
        doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("December-2025")
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)
    r.font.bold = True
    
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("JAGRAN SCHOOL OF COMPUTER APPLICATIONS (JSCA)\nFACULTY OF SCIENCE AND TECHNOLOGY (FAST)\nJAGRAN LAKECITY UNIVERSITY, BHOPAL (M.P.)")
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)
    r.font.bold = True

def add_acknowledgment(doc):
    """Add acknowledgment section"""
    add_heading(doc, "ACKNOWLEDGMENT", level=1, centered=True)
    doc.add_paragraph()
    
    text = """It is indeed a great pleasure to express my sincere thanks and gratitude to all those who helped me during this period. This project would not have been materialized without the help from many quarters. I sincerely thank all the persons who ever played a vital role in the successful completion of this project.

I am thankful to Mr. Atul Kumar Gupta (Project Coordinator/Supervisor, JSCA) who has constantly remained helpful in suggesting directions and providing me guidance throughout the project.

I also thank Mr. Neeraj Sharma (Program Leader (BTECH), JSEN) for providing me the confidence and helping me in the project.

Special thanks to Dr. Dileep Kumar Singh (Head, JLU BHOPAL) for providing this platform which helped in the development of my technical skills and provided opportunity to study and work here which imparted a lot of knowledge, experience, confidence, skills, and real field awareness to me.

I would also like to express my gratitude to all the faculty members of Jagran School of Computer Applications for their continuous support and encouragement. Their valuable insights and constructive feedback have been instrumental in shaping this project.

I am grateful to my family for their unwavering support and encouragement during the course of this project. Their patience and understanding during the challenging phases of development were invaluable.

It is good fortune that I had support and well wishes of many. I thank all those, whose names have not appeared here but the contributions have not gone unnoticed."""
    
    add_text(doc, text)
    
    for _ in range(3):
        doc.add_paragraph()
    
    add_text(doc, "Student Name\nRoll No: XXXXXXXX", align='right')

def add_certificate(doc):
    """Add certificate page"""
    add_heading(doc, "CERTIFICATE", level=1, centered=True)
    doc.add_paragraph()
    
    text = """I/We hereby certify that the work which is being presented in the B.Tech. Major Project Report entitled "Hybrid Fake News Detector Using Machine Learning and Generative AI", in the partial fulfillment of the requirements for the award of the Bachelor of Technology (Artificial Intelligence & Machine Learning) is an authentic record of my own work carried out during session Jul-Dec, 2025 (7th semester) under the guidance of Mr. Atul Kumar Gupta, Assistant Professor, JSCA.

The matter presented in this Project Report has not been submitted by me for the award of any other degree/diploma elsewhere.

This project represents an original contribution in the field of fake news detection, combining traditional machine learning techniques with modern generative AI approaches. The system achieves 96.46% accuracy on test datasets and provides comprehensive analysis through multiple verification layers.

All the algorithms, implementations, and evaluations presented in this report are the result of independent work conducted under proper supervision and guidance."""
    
    add_text(doc, text)
    
    for _ in range(3):
        doc.add_paragraph()
    
    add_text(doc, "Student Name\nRoll No: XXXXXXXX", align='right')
    
    for _ in range(2):
        doc.add_paragraph()
    
    add_text(doc, "This is to certify that the above statement made by the student is correct to the best of my knowledge.", align='justify')
    doc.add_paragraph()
    add_text(doc, "Date: ______________", align='right')
    doc.add_paragraph()
    add_text(doc, "Signature of Supervisor\n(Mr. Atul Kumar Gupta)\nAssistant Professor, JSCA", align='right')

def add_declaration(doc):
    """Add declaration page"""
    add_heading(doc, "DECLARATION", level=1, centered=True)
    doc.add_paragraph()
    
    text = """I hereby declare that the Major Project Report entitled "Hybrid Fake News Detector Using Machine Learning and Generative AI" submitted in partial fulfillment of the requirements for the award of the degree of Bachelor of Technology (Artificial Intelligence & Machine Learning) to Jagran Lakecity University, is the result of my own work carried out under the guidance of Mr. Atul Kumar Gupta, Assistant Professor, JSCA.

I further declare that this project report has not been previously submitted by me or any other person for the award of any degree or diploma of this or any other university or institution, and that all the sources of information used in the project have been duly acknowledged."""
    
    add_text(doc, text)
    
    for _ in range(4):
        doc.add_paragraph()
    
    add_text(doc, "Place: BHOPAL", align='left')
    add_text(doc, "Date: December 2025", align='left')
    
    for _ in range(2):
        doc.add_paragraph()
    
    add_text(doc, "Signature of the Student\n(Student Name)\nRoll No.: XXXXXXXX", align='right')

def add_abstract(doc):
    """Add abstract page"""
    add_heading(doc, "ABSTRACT", level=1, centered=True)
    doc.add_paragraph()
        text = """The proliferation of misinformation in the digital age has created an urgent need for automated fake news detection systems. This project presents a Hybrid Fake News Detector that combines machine learning, generative AI, and web verification to achieve 96.46% accuracy in distinguishing between real and fake news articles.

The system employs a tri-layer verification approach: (1) an ensemble machine learning model utilizing five classifiers (Logistic Regression, SGD, LinearSVC, Random Forest, and Gradient Boosting) trained on 157,783 articles from multiple datasets, (2) Google Gemini AI for explainable credibility assessment and logical fallacy detection, and (3) GNews API integration for real-time cross-referencing with trusted news sources.

Key features include advanced TF-IDF vectorization with 8,000 features, suspicious phrase detection, source credibility scoring, topic classification, and a comprehensive SQLite database for historical tracking. The system is deployed as a web application using Streamlit and provides both single article analysis and batch processing capabilities.

Testing results demonstrate 95.84% precision, 97.14% recall, and 96.48% F1-score on unseen data. The system successfully identifies red flags such as medical misinformation, clickbait, and conspiracy theories while providing detailed explanations for each verdict. This research contributes to the ongoing fight against misinformation by providing an accessible, accurate, and explainable tool for news verification.
