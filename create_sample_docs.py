import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from PIL import Image, ImageDraw, ImageFont

def generate_sample_documents(output_dir="tests/sample_docs"):
    """Generate sample test PDF documents and images for college evaluation and automated testing."""
    os.makedirs(output_dir, exist_ok=True)

    # 1. Standard Multi-page Clean PDF (3 Pages)
    clean_pdf_path = os.path.join(output_dir, "sample_multipage_clean.pdf")
    c = canvas.Canvas(clean_pdf_path, pagesize=A4)
    width, height = A4

    for page_num in range(1, 4):
        c.setFont("Helvetica-Bold", 20)
        c.drawString(60, height - 80, f"AI-Based Automatic Printing Machine - Page {page_num}")
        c.setFont("Helvetica", 12)
        c.drawString(60, height - 120, "This is a clean, multi-page test document for kiosk verification.")
        c.drawString(60, height - 145, "Features tested: Page count, orientation, dimension calculation, and pricing.")
        c.drawString(60, height - 170, f"Timestamp generated: Page {page_num} of 3.")
        c.line(60, height - 190, width - 60, height - 190)
        c.setFont("Helvetica-Oblique", 10)
        c.drawString(60, 50, f"Document Reference: TEST-DOC-CLEAN-P{page_num}")
        c.showPage()
    c.save()
    print(f"Generated: {clean_pdf_path}")

    # 2. PDF with Sensitive Personal Information (Emails, Phones, Aadhaar pattern)
    sensitive_pdf_path = os.path.join(output_dir, "sample_sensitive_data.pdf")
    c = canvas.Canvas(sensitive_pdf_path, pagesize=A4)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(60, height - 80, "Confidential Candidate Profile (Sensitive Data Test)")
    c.setFont("Helvetica", 11)
    c.drawString(60, height - 120, "Candidate Name: Rahul Sharma")
    c.drawString(60, height - 140, "Email: rahul.sharma@example.edu")
    c.drawString(60, height - 160, "Contact Number: +91 9876543210")
    c.drawString(60, height - 180, "Aadhaar Reference: 1234 5678 9012")
    c.drawString(60, height - 200, "PAN Identifier: ABCDE1234F")
    c.drawString(60, height - 230, "The AI document analysis module should detect these patterns and display warnings.")
    c.showPage()
    c.save()
    print(f"Generated: {sensitive_pdf_path}")

    # 3. PDF with Potential Blank Pages (Page 1 has content, Page 2 is empty)
    blank_pdf_path = os.path.join(output_dir, "sample_blank_pages.pdf")
    c = canvas.Canvas(blank_pdf_path, pagesize=A4)
    # Page 1: normal text
    c.setFont("Helvetica-Bold", 16)
    c.drawString(60, height - 80, "Cover Page with Title")
    c.setFont("Helvetica", 12)
    c.drawString(60, height - 120, "The next page is intentionally blank to test empty page detection.")
    c.showPage()
    # Page 2: completely blank (no drawings, no text)
    c.showPage()
    # Page 3: normal text
    c.setFont("Helvetica", 12)
    c.drawString(60, height - 80, "Final Page 3 after blank sheet.")
    c.showPage()
    c.save()
    print(f"Generated: {blank_pdf_path}")

    # 4. Scanned Document Image (PNG)
    img_path = os.path.join(output_dir, "sample_image_scanned.png")
    img = Image.new('RGB', (600, 800), color='#FAFAFA')
    draw = ImageDraw.Draw(img)
    draw.rectangle([(20, 20), (580, 780)], outline='#333333', width=2)
    draw.text((50, 60), "SCANNED CERTIFICATE OF ENROLLMENT", fill='#000000')
    draw.text((50, 100), "Department of Computer Science & Engineering", fill='#444444')
    draw.text((50, 140), "Student ID: CS-2026-8941", fill='#222222')
    draw.text((50, 180), "Contact: student.support@college.edu", fill='#222222')
    draw.text((50, 220), "Phone: +91 9123456789", fill='#222222')
    draw.line([(50, 260), (550, 260)], fill='#888888', width=1)
    img.save(img_path)
    print(f"Generated: {img_path}")

if __name__ == '__main__':
    generate_sample_documents()
