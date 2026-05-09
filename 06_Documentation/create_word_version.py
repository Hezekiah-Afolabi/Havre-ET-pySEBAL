from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Read the text documentation
with open('Havre_ET_pySEBAL_Documentation_Clean.txt', 'r', encoding='utf-8') as f:
    content = f.read()

# Create Word document
doc = Document()

# Set default font
style = doc.styles['Normal']
font = style.font
font.name = 'Calibri'
font.size = Pt(11)

# Process content
lines = content.split('\n')
first_title = True

for line in lines:
    line = line.rstrip()
    
    # Skip separator lines
    if line.startswith('==='):
        continue
    
    # Main title (first occurrence)
    if 'EVAPOTRANSPIRATION ESTIMATION USING PYSEBAL' in line and first_title:
        title = doc.add_heading(line, level=0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        first_title = False
        continue
    
    # Author and metadata lines
    if line.startswith('Author:') or line.startswith('Field Location:') or line.startswith('Project:') or line.startswith('Date:'):
        p = doc.add_paragraph(line)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        continue
    
    # Section headers (numbered like "1. INTRODUCTION")
    if line and line[0].isdigit() and '. ' in line[:4] and line[1:4].strip()[0].isupper():
        doc.add_heading(line, level=1)
        continue
    
    # Subsection headers (like "2.1 Geographic Location")
    if line and len(line) > 3 and line[0].isdigit() and '.' in line[:5]:
        doc.add_heading(line, level=2)
        continue
    
    # Regular section headers (with dashes underneath in original, like "PROBLEM:")
    if line and not line.startswith(' ') and len(line) < 80 and line.strip() and line.isupper() and ':' in line:
        doc.add_heading(line, level=3)
        continue
    
    # Regular paragraphs
    if line.strip():
        doc.add_paragraph(line)
    else:
        doc.add_paragraph()  # Empty line for spacing

# Save document
word_filename = 'Havre_ET_pySEBAL_Documentation.docx'
doc.save(word_filename)

print("="*60)
print("WORD DOCUMENT CREATED SUCCESSFULLY")
print("="*60)
print(f"Filename: {word_filename}")
print(f"Location: C:\\Users\\hezekiahafolabi\\Havre_ET_Project\\")
print("="*60)