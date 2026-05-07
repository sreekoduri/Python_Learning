from reportlab.pdfgen import canvas
import os

# README content
content = """
Today's Python Practice

1. Learned PyWhatKit
2. Sent WhatsApp messages
3. Generated PNG image using Pillow
4. Created PDF using ReportLab
5. Learned Python automation
"""

# Create PDF
pdf = canvas.Canvas("README_Output.pdf")

# Text position
text = pdf.beginText(50, 800)

# Add lines into PDF
for line in content.split("\n"):
    text.textLine(line)

# Draw text
pdf.drawText(text)

# Save PDF
pdf.save()

print("PDF created successfully!")

# Open PDF automatically
os.startfile("README_Output.pdf")