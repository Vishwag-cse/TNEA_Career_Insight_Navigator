import pdfplumber
import re

# ===========================================
# FILE PATH
# ===========================================

PDF_FILE = "../Information_About_Colleges.pdf"

# ===========================================
# READ COMPLETE PDF
# ===========================================

print("=" * 60)
print("READING PDF...")
print("=" * 60)

full_text = ""

with pdfplumber.open(PDF_FILE) as pdf:

    print("Total Pages :", len(pdf.pages))

    for page in pdf.pages:

        text = page.extract_text()

        if text:
            full_text += text + "\n"

print("PDF Loaded Successfully")

# ===========================================
# REMOVE INDEX PAGES
# ===========================================

start = full_text.find("Name of the Principal")

if start == -1:

    print("College Details Not Found")
    exit()

college_text = full_text[start:]

# ===========================================
# SPLIT INTO COLLEGE BLOCKS
# ===========================================

blocks = re.split(
    r"Name of the Principal",
    college_text
)

blocks = [
    block.strip()
    for block in blocks
    if block.strip()
]

print()

print("=" * 60)
print("TOTAL COLLEGE BLOCKS :", len(blocks))
print("=" * 60)

# ===========================================
# PREVIEW FIRST COLLEGE
# ===========================================

print()

print("=" * 60)
print("FIRST COLLEGE PREVIEW")
print("=" * 60)

print(blocks[0][:2000])