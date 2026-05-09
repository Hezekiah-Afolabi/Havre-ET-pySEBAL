from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.pdfgen import canvas
import textwrap

# Read the text documentation
with open('Havre_ET_pySEBAL_Documentation_Clean.txt', 'r', encoding='utf-8') as f:
    content = f.read()

# Create PDF
pdf_filename = 'Havre_ET_pySEBAL_Documentation.pdf'
doc = SimpleDocTemplate(pdf_filename, pagesize=letter,
                       topMargin=0.75*inch, bottomMargin=0.75*inch,
                       leftMargin=1*inch, rightMargin=1*inch)

# Styles
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='CustomTitle', 
                         fontSize=16, 
                         leading=20,
                         alignment=TA_CENTER,
                         spaceAfter=12,
                         fontName='Helvetica-Bold'))

styles.add(ParagraphStyle(name='CustomHeading1',
                         fontSize=14,
                         leading=18,
                         alignment=TA_LEFT,
                         spaceAfter=10,
                         spaceBefore=10,
                         fontName='Helvetica-Bold'))

styles.add(ParagraphStyle(name='CustomHeading2',
                         fontSize=12,
                         leading=16,
                         alignment=TA_LEFT,
                         spaceAfter=8,
                         spaceBefore=8,
                         fontName='Helvetica-Bold'))

styles.add(ParagraphStyle(name='CustomBody',
                         fontSize=10,
                         leading=14,
                         alignment=TA_JUSTIFY,
                         spaceAfter=6,
                         fontName='Helvetica'))

# Build story
story = []

# Process content
lines = content.split('\n')

for line in lines:
    line = line.rstrip()
    
    # Skip separator lines
    if line.startswith('==='):
        continue
    
    # Main title (first occurrence)
    if 'EVAPOTRANSPIRATION ESTIMATION USING PYSEBAL' in line and len(story) == 0:
        story.append(Paragraph(line, styles['CustomTitle']))
        continue
    
    # Section headers (numbered)
    if line and line[0].isdigit() and '. ' in line[:4]:
        story.append(Spacer(1, 0.2*inch))
        story.append(Paragraph(line, styles['CustomHeading1']))
        continue
    
    # Subsection headers (with dashes underneath in original)
    if line and not line.startswith(' ') and len(line) < 80 and line.strip():
        # Check if next line might be dashes
        story.append(Paragraph(line, styles['CustomHeading2']))
        continue
    
    # Regular paragraphs
    if line.strip():
        story.append(Paragraph(line, styles['CustomBody']))
    else:
        story.append(Spacer(1, 0.1*inch))

# Build PDF
doc.build(story)

print("="*60)
print("PDF CREATED SUCCESSFULLY")
print("="*60)
print(f"Filename: {pdf_filename}")
print(f"Location: C:\\Users\\hezekiahafolabi\\Havre_ET_Project\\")
print("="*60)