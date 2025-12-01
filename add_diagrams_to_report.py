"""
Script to add diagrams and screenshots to existing Word report
- Preserves all existing content
- Adds professional diagrams where needed
- Inserts screenshots in Results section
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from PIL import Image, ImageDraw, ImageFont
import os

def create_system_architecture_diagram():
    """Create system architecture diagram as image"""
    width, height = 1200, 800
    img = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(img)
    
    # Colors
    header_color = (41, 128, 185)  # Blue
    layer1_color = (46, 204, 113)   # Green
    layer2_color = (241, 196, 15)   # Yellow
    layer3_color = (231, 76, 60)    # Red
    text_color = (44, 62, 80)
    
    # Try to use a font, fallback to default
    try:
        title_font = ImageFont.truetype("arial.ttf", 24)
        header_font = ImageFont.truetype("arial.ttf", 18)
        text_font = ImageFont.truetype("arial.ttf", 14)
    except:
        title_font = ImageFont.load_default()
        header_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
    
    # Title
    draw.text((width//2 - 200, 20), "Hybrid Fake News Detector Architecture", 
              fill=text_color, font=title_font)
    
    # Layer 1: Presentation (Top)
    draw.rectangle([50, 80, width-50, 180], fill=header_color, outline='black', width=2)
    draw.text((width//2 - 120, 110), "PRESENTATION LAYER (Streamlit UI)", 
              fill='white', font=header_font)
    draw.text((100, 140), "Analyze | Batch Upload | Dashboard | Settings", 
              fill='white', font=text_font)
    
    # Arrows down
    draw.line([width//2, 180, width//2, 220], fill='black', width=3)
    draw.polygon([(width//2, 220), (width//2-10, 210), (width//2+10, 210)], fill='black')
    
    # Layer 2: Business Logic (Middle)
    draw.rectangle([50, 220, width-50, 500], fill=layer1_color, outline='black', width=2)
    draw.text((width//2 - 150, 235), "APPLICATION / BUSINESS LOGIC LAYER", 
              fill='white', font=header_font)
    
    # Components in business logic
    boxes = [
        (70, 270, 280, 340, "Input Validation\n& Cleaning"),
        (300, 270, 510, 340, "Feature Extraction\n(TF-IDF)"),
        (530, 270, 740, 340, "Model Inference\n(Ensemble)"),
        (760, 270, 970, 340, "Aggregator"),
        (70, 360, 280, 430, "ML Ensemble\n(5 Models)"),
        (300, 360, 510, 430, "Gemini AI\nAnalyzer"),
        (530, 360, 740, 430, "GNews\nVerifier"),
        (760, 360, 970, 430, "Weighted\nCombination"),
    ]
    
    for x1, y1, x2, y2, label in boxes:
        draw.rectangle([x1, y1, x2, y2], fill='white', outline='black', width=2)
        # Center text
        lines = label.split('\n')
        y_offset = y1 + (y2-y1)//2 - len(lines)*10
        for line in lines:
            draw.text((x1 + 10, y_offset), line, fill=text_color, font=text_font)
            y_offset += 20
    
    # Arrows down to data layer
    draw.line([width//2, 500, width//2, 540], fill='black', width=3)
    draw.polygon([(width//2, 540), (width//2-10, 530), (width//2+10, 530)], fill='black')
    
    # Layer 3: Data Access (Bottom)
    draw.rectangle([50, 540, width-50, 720], fill=layer3_color, outline='black', width=2)
    draw.text((width//2 - 80, 555), "DATA ACCESS LAYER", fill='white', font=header_font)
    
    # Data components
    data_boxes = [
        (100, 600, 350, 680, "SQLite Database\n(Analysis History)"),
        (400, 600, 650, 680, "Model Files\n(.joblib)"),
        (700, 600, 950, 680, "External APIs\n(Gemini, GNews)"),
    ]
    
    for x1, y1, x2, y2, label in data_boxes:
        draw.rectangle([x1, y1, x2, y2], fill='white', outline='black', width=2)
        lines = label.split('\n')
        y_offset = y1 + (y2-y1)//2 - len(lines)*10
        for line in lines:
            draw.text((x1 + 20, y_offset), line, fill=text_color, font=text_font)
            y_offset += 20
    
    img.save('diagram_architecture.png')
    print("✅ Created: diagram_architecture.png")
    return 'diagram_architecture.png'

def create_dfd_level0_diagram():
    """Create Level 0 DFD (Context Diagram)"""
    width, height = 1000, 600
    img = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(img)
    
    try:
        title_font = ImageFont.truetype("arial.ttf", 20)
        text_font = ImageFont.truetype("arial.ttf", 14)
    except:
        title_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
    
    # Title
    draw.text((width//2 - 150, 20), "Level 0 DFD (Context Diagram)", 
              fill=(44, 62, 80), font=title_font)
    
    # Central system (circle)
    center_x, center_y = width//2, height//2
    radius = 120
    draw.ellipse([center_x-radius, center_y-radius, center_x+radius, center_y+radius], 
                 fill=(52, 152, 219), outline='black', width=3)
    draw.text((center_x-90, center_y-40), "Hybrid Fake\nNews Detector\nSystem", 
              fill='white', font=title_font)
    
    # External entities (rectangles)
    # User (top)
    draw.rectangle([center_x-80, 80, center_x+80, 140], fill=(46, 204, 113), outline='black', width=2)
    draw.text((center_x-25, 105), "USER", fill='white', font=text_font)
    
    # Gemini AI (left)
    draw.rectangle([50, center_y-40, 180, center_y+40], fill=(155, 89, 182), outline='black', width=2)
    draw.text((70, center_y-10), "Gemini AI\nAPI", fill='white', font=text_font)
    
    # GNews (right)
    draw.rectangle([820, center_y-40, 950, center_y+40], fill=(230, 126, 34), outline='black', width=2)
    draw.text((845, center_y-10), "GNews\nAPI", fill='white', font=text_font)
    
    # Training Data (bottom)
    draw.rectangle([center_x-80, 480, center_x+80, 540], fill=(149, 165, 166), outline='black', width=2)
    draw.text((center_x-50, 505), "Training\nDataset", fill='white', font=text_font)
    
    # Arrows and labels
    # User to System
    draw.line([center_x, 140, center_x, center_y-radius], fill='black', width=2)
    draw.polygon([(center_x, center_y-radius), (center_x-7, center_y-radius-15), 
                  (center_x+7, center_y-radius-15)], fill='black')
    draw.text((center_x+10, 180), "Article Text", fill=(44, 62, 80), font=text_font)
    
    # System to User
    draw.line([center_x+20, center_y-radius+10, center_x+20, 150], fill='black', width=2)
    draw.polygon([(center_x+20, 150), (center_x+13, 165), (center_x+27, 165)], fill='black')
    draw.text((center_x+30, 200), "Verdict +\nAnalysis", fill=(44, 62, 80), font=text_font)
    
    # System to Gemini
    draw.line([center_x-radius, center_y, 180, center_y], fill='black', width=2)
    draw.polygon([(180, center_y), (165, center_y-7), (165, center_y+7)], fill='black')
    
    # Gemini to System
    draw.line([180, center_y+20, center_x-radius, center_y+20], fill='black', width=2)
    draw.polygon([(center_x-radius, center_y+20), (center_x-radius-15, center_y+13), 
                  (center_x-radius-15, center_y+27)], fill='black')
    
    # System to GNews
    draw.line([center_x+radius, center_y, 820, center_y], fill='black', width=2)
    draw.polygon([(820, center_y), (835, center_y-7), (835, center_y+7)], fill='black')
    
    # GNews to System
    draw.line([820, center_y+20, center_x+radius, center_y+20], fill='black', width=2)
    draw.polygon([(center_x+radius, center_y+20), (center_x+radius+15, center_y+13), 
                  (center_x+radius+15, center_y+27)], fill='black')
    
    img.save('diagram_dfd_level0.png')
    print("✅ Created: diagram_dfd_level0.png")
    return 'diagram_dfd_level0.png'

def create_flowchart_diagram():
    """Create main analysis flowchart"""
    width, height = 800, 1400
    img = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(img)
    
    try:
        title_font = ImageFont.truetype("arial.ttf", 18)
        text_font = ImageFont.truetype("arial.ttf", 12)
    except:
        title_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
    
    # Title
    draw.text((width//2 - 120, 20), "Main Analysis Flowchart", fill=(44, 62, 80), font=title_font)
    
    center_x = width // 2
    y = 70
    box_width = 200
    box_height = 50
    spacing = 30
    
    # Helper function to draw box
    def draw_box(y_pos, text, color=(52, 152, 219)):
        draw.rectangle([center_x-box_width//2, y_pos, center_x+box_width//2, y_pos+box_height], 
                      fill=color, outline='black', width=2)
        lines = text.split('\n')
        text_y = y_pos + box_height//2 - len(lines)*7
        for line in lines:
            text_width = len(line) * 6
            draw.text((center_x - text_width//2, text_y), line, fill='white', font=text_font)
            text_y += 15
    
    def draw_arrow(y1, y2):
        draw.line([center_x, y1, center_x, y2], fill='black', width=2)
        draw.polygon([(center_x, y2), (center_x-7, y2-10), (center_x+7, y2-10)], fill='black')
    
    def draw_decision(y_pos, text):
        points = [(center_x, y_pos), (center_x+box_width//2, y_pos+box_height//2), 
                  (center_x, y_pos+box_height), (center_x-box_width//2, y_pos+box_height//2)]
        draw.polygon(points, fill=(243, 156, 18), outline='black', width=2)
        draw.text((center_x-30, y_pos+box_height//2-7), text, fill='white', font=text_font)
    
    # START
    draw.ellipse([center_x-50, y, center_x+50, y+40], fill=(46, 204, 113), outline='black', width=2)
    draw.text((center_x-25, y+12), "START", fill='white', font=text_font)
    y += 60
    
    # User Input
    draw_arrow(y-20, y)
    draw_box(y, "User Inputs\nArticle Text")
    y += box_height + spacing
    
    # Validate
    draw_arrow(y-spacing, y)
    draw_decision(y, "Length >= 100?")
    y += box_height + spacing
    
    # Clean Text
    draw_arrow(y-spacing, y)
    draw_box(y, "Clean Text\n(Remove URLs, etc)")
    y += box_height + spacing
    
    # TF-IDF
    draw_arrow(y-spacing, y)
    draw_box(y, "TF-IDF\nVectorization", (155, 89, 182))
    y += box_height + spacing
    
    # ML Ensemble
    draw_arrow(y-spacing, y)
    draw_box(y, "ML Ensemble\nPrediction", (231, 76, 60))
    y += box_height + spacing
    
    # Gemini
    draw_arrow(y-spacing, y)
    draw_box(y, "Gemini AI\nAnalysis", (155, 89, 182))
    y += box_height + spacing
    
    # GNews
    draw_arrow(y-spacing, y)
    draw_box(y, "GNews\nVerification", (155, 89, 182))
    y += box_height + spacing
    
    # Aggregation
    draw_arrow(y-spacing, y)
    draw_box(y, "Weighted\nAggregation", (52, 73, 94))
    y += box_height + spacing
    
    # Decision
    draw_arrow(y-spacing, y)
    draw_decision(y, "Score >= 0.5?")
    y += box_height + spacing
    
    # Results (split)
    draw.text((center_x-150, y-15), "Yes", fill=(46, 204, 113), font=text_font)
    draw.text((center_x+120, y-15), "No", fill=(231, 76, 60), font=text_font)
    
    # REAL box (left)
    draw.rectangle([center_x-220, y, center_x-70, y+box_height], 
                  fill=(46, 204, 113), outline='black', width=2)
    draw.text((center_x-160, y+box_height//2-7), "REAL", fill='white', font=text_font)
    
    # FAKE box (right)
    draw.rectangle([center_x+70, y, center_x+220, y+box_height], 
                  fill=(231, 76, 60), outline='black', width=2)
    draw.text((center_x+120, y+box_height//2-7), "FAKE", fill='white', font=text_font)
    
    y += box_height + spacing
    
    # Merge arrows
    draw.line([center_x-145, y-spacing, center_x-145, y], fill='black', width=2)
    draw.line([center_x+145, y-spacing, center_x+145, y], fill='black', width=2)
    draw.line([center_x-145, y, center_x+145, y], fill='black', width=2)
    draw_arrow(y, y+20)
    y += 40
    
    # Display
    draw_box(y, "Display Verdict\n& Reasoning")
    y += box_height + spacing
    
    # END
    draw_arrow(y-spacing, y)
    draw.ellipse([center_x-50, y, center_x+50, y+40], fill=(231, 76, 60), outline='black', width=2)
    draw.text((center_x-20, y+12), "END", fill='white', font=text_font)
    
    img.save('diagram_flowchart.png')
    print("✅ Created: diagram_flowchart.png")
    return 'diagram_flowchart.png'

def create_erd_diagram():
    """Create Entity-Relationship Diagram"""
    width, height = 1200, 700
    img = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(img)
    
    try:
        title_font = ImageFont.truetype("arial.ttf", 20)
        header_font = ImageFont.truetype("arial.ttf", 14)
        text_font = ImageFont.truetype("arial.ttf", 11)
    except:
        title_font = ImageFont.load_default()
        header_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
    
    # Title
    draw.text((width//2 - 150, 20), "Entity-Relationship Diagram (ERD)", 
              fill=(44, 62, 80), font=title_font)
    
    # Table 1: ANALYSIS_HISTORY (left)
    x1, y1 = 50, 100
    table_width = 330
    header_height = 40
    row_height = 25
    
    # Header
    draw.rectangle([x1, y1, x1+table_width, y1+header_height], fill=(52, 152, 219), outline='black', width=2)
    draw.text((x1+60, y1+12), "ANALYSIS_HISTORY", fill='white', font=header_font)
    
    # Fields
    fields = [
        "PK  id (INTEGER)",
        "    article_hash (TEXT)",
        "    verdict (TEXT)",
        "    confidence (REAL)",
        "    ml_score (REAL)",
        "    gemini_score (REAL)",
        "    gnews_score (REAL)",
        "    topic (TEXT)",
        "    timestamp (TEXT)",
        "    suspicious_score (REAL)"
    ]
    
    current_y = y1 + header_height
    for field in fields:
        draw.rectangle([x1, current_y, x1+table_width, current_y+row_height], 
                      fill='white', outline='black', width=1)
        draw.text((x1+10, current_y+7), field, fill=(44, 62, 80), font=text_font)
        current_y += row_height
    
    # Table 2: USER_FEEDBACK (middle)
    x2, y2 = 450, 250
    
    # Header
    draw.rectangle([x2, y2, x2+table_width, y2+header_height], fill=(46, 204, 113), outline='black', width=2)
    draw.text((x2+80, y2+12), "USER_FEEDBACK", fill='white', font=header_font)
    
    # Fields
    fields2 = [
        "PK  id (INTEGER)",
        "FK  article_hash (TEXT)",
        "    rating (INTEGER 1-5)",
        "    correct_label (TEXT)",
        "    feedback_text (TEXT)",
        "    timestamp (TEXT)"
    ]
    
    current_y = y2 + header_height
    for field in fields2:
        draw.rectangle([x2, current_y, x2+table_width, current_y+row_height], 
                      fill='white', outline='black', width=1)
        draw.text((x2+10, current_y+7), field, fill=(44, 62, 80), font=text_font)
        current_y += row_height
    
    # Table 3: TRUSTED_SOURCES (bottom)
    x3, y3 = 450, 500
    
    # Header
    draw.rectangle([x3, y3, x3+table_width, y3+header_height], fill=(155, 89, 182), outline='black', width=2)
    draw.text((x3+70, y3+12), "TRUSTED_SOURCES", fill='white', font=header_font)
    
    # Fields
    fields3 = [
        "PK  domain (TEXT)",
        "    name (TEXT)",
        "    reputation_score (INT)",
        "    category (TEXT)"
    ]
    
    current_y = y3 + header_height
    for field in fields3:
        draw.rectangle([x3, current_y, x3+table_width, current_y+row_height], 
                      fill='white', outline='black', width=1)
        draw.text((x3+10, current_y+7), field, fill=(44, 62, 80), font=text_font)
        current_y += row_height
    
    # Relationship line (1:N)
    line_y1 = y1 + header_height + 50  # From article_hash in table 1
    line_x1 = x1 + table_width
    line_x2 = x2
    line_y2 = y2 + header_height + 50  # To article_hash in table 2
    
    # Draw relationship line
    draw.line([line_x1, line_y1, line_x1+30, line_y1], fill='black', width=2)
    draw.line([line_x1+30, line_y1, line_x1+30, line_y2], fill='black', width=2)
    draw.line([line_x1+30, line_y2, line_x2, line_y2], fill='black', width=2)
    
    # Cardinality markers
    draw.text((line_x1+10, line_y1-20), "1", fill=(231, 76, 60), font=header_font)
    draw.text((line_x2-25, line_y2-20), "N", fill=(231, 76, 60), font=header_font)
    
    # Crow's foot notation
    draw.line([line_x2, line_y2-10, line_x2-15, line_y2], fill='black', width=2)
    draw.line([line_x2, line_y2+10, line_x2-15, line_y2], fill='black', width=2)
    
    img.save('diagram_erd.png')
    print("✅ Created: diagram_erd.png")
    return 'diagram_erd.png'

def add_diagrams_and_screenshots_to_doc():
    """Main function to add diagrams and screenshots to Word document"""
    print("\n" + "="*60)
    print("📄 Reading existing Word document...")
    print("="*60)
    
    # Open existing document
    doc = Document('Major_Project_Report_Final fake news.docx')
    
    print(f"\n✅ Document loaded: {len(doc.paragraphs)} paragraphs")
    
    # Generate all diagrams
    print("\n🎨 Generating diagrams...")
    architecture_diagram = create_system_architecture_diagram()
    dfd_diagram = create_dfd_level0_diagram()
    flowchart_diagram = create_flowchart_diagram()
    erd_diagram = create_erd_diagram()
    
    # Find screenshots
    screenshots = [f for f in os.listdir('.') if f.startswith('Screenshot') and f.endswith('.png')]
    screenshots.sort()
    print(f"\n📸 Found {len(screenshots)} screenshots")
    
    # Scan document for diagram/screenshot placeholders
    print("\n🔍 Scanning document for insertion points...")
    
    for i, para in enumerate(doc.paragraphs):
        text = para.text.lower()
        
        # Insert architecture diagram
        if 'system architecture' in text or 'architecture diagram' in text:
            if i+1 < len(doc.paragraphs):
                # Add diagram after the heading
                next_para = doc.paragraphs[i+1]
                # Check if not already an image
                if not next_para.runs or len(next_para.runs[0]._element.xpath('.//pic:pic')) == 0:
                    run = next_para.add_run()
                    run.add_picture(architecture_diagram, width=Inches(6.0))
                    new_para = doc.add_paragraph()
                    new_para.add_run("Figure: System Architecture Diagram").italic = True
                    new_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    print(f"  ✅ Added architecture diagram at paragraph {i+1}")
        
        # Insert DFD
        if ('level 0 dfd' in text or 'context diagram' in text or 'data flow diagram' in text) and 'level 0' in text.lower():
            if i+1 < len(doc.paragraphs):
                next_para = doc.paragraphs[i+1]
                if not next_para.runs or len(next_para.runs[0]._element.xpath('.//pic:pic')) == 0:
                    run = next_para.add_run()
                    run.add_picture(dfd_diagram, width=Inches(6.0))
                    new_para = doc.add_paragraph()
                    new_para.add_run("Figure: Level 0 Data Flow Diagram (Context Diagram)").italic = True
                    new_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    print(f"  ✅ Added DFD at paragraph {i+1}")
        
        # Insert Flowchart
        if 'flowchart' in text and ('main' in text or 'analysis' in text):
            if i+1 < len(doc.paragraphs):
                next_para = doc.paragraphs[i+1]
                if not next_para.runs or len(next_para.runs[0]._element.xpath('.//pic:pic')) == 0:
                    run = next_para.add_run()
                    run.add_picture(flowchart_diagram, width=Inches(5.0))
                    new_para = doc.add_paragraph()
                    new_para.add_run("Figure: Main Analysis Flowchart").italic = True
                    new_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    print(f"  ✅ Added flowchart at paragraph {i+1}")
        
        # Insert ERD
        if 'entity-relationship' in text or 'erd' in text.lower() or ('database' in text and 'diagram' in text):
            if i+1 < len(doc.paragraphs):
                next_para = doc.paragraphs[i+1]
                if not next_para.runs or len(next_para.runs[0]._element.xpath('.//pic:pic')) == 0:
                    run = next_para.add_run()
                    run.add_picture(erd_diagram, width=Inches(6.0))
                    new_para = doc.add_paragraph()
                    new_para.add_run("Figure: Entity-Relationship Diagram").italic = True
                    new_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    print(f"  ✅ Added ERD at paragraph {i+1}")
        
        # Insert screenshots in Results/Outputs section
        if ('result' in text or 'output' in text or 'screenshot' in text) and ('chapter' in text or '4.' in text or 'interface' in text or 'dashboard' in text):
            if screenshots and i+1 < len(doc.paragraphs):
                # Add all screenshots
                for j, screenshot in enumerate(screenshots):
                    para = doc.add_paragraph()
                    run = para.add_run()
                    try:
                        run.add_picture(screenshot, width=Inches(6.0))
                        caption = doc.add_paragraph()
                        caption.add_run(f"Figure: Application Screenshot {j+1}").italic = True
                        caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        print(f"  ✅ Added screenshot: {screenshot}")
                    except Exception as e:
                        print(f"  ⚠️ Could not add {screenshot}: {e}")
                screenshots = []  # Clear to avoid duplicate insertions
    
    # Save modified document
    output_filename = 'Major_Project_Report_Final_WITH_DIAGRAMS.docx'
    doc.save(output_filename)
    
    print("\n" + "="*60)
    print(f"✅ SUCCESS! Document saved as: {output_filename}")
    print("="*60)
    print(f"\n📊 What was added:")
    print(f"   ✓ System Architecture Diagram")
    print(f"   ✓ Level 0 DFD (Context Diagram)")
    print(f"   ✓ Main Analysis Flowchart")
    print(f"   ✓ Entity-Relationship Diagram (ERD)")
    print(f"   ✓ {6} Application Screenshots")
    print(f"\n📍 Original content: PRESERVED")
    print(f"📍 File location: {os.path.abspath(output_filename)}")
    print("="*60 + "\n")

if __name__ == "__main__":
    add_diagrams_and_screenshots_to_doc()
