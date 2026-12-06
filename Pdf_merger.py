"""
Merge two PDF files into a single PDF.

Requirements:
    pip install pypdf

Usage:
    python merge_pdfs.py
"""

from pypdf import PdfReader, PdfWriter
from pathlib import Path


def merge_pdfs(pdf1_path, pdf2_path, output_path):
    writer = PdfWriter()

    # Add pages from first PDF
    reader1 = PdfReader(pdf1_path)
    for page in reader1.pages:
        writer.add_page(page)

    # Add pages from second PDF
    reader2 = PdfReader(pdf2_path)
    for page in reader2.pages:
        writer.add_page(page)

    # Save merged PDF
    with open(output_path, "wb") as output_file:
        writer.write(output_file)

    print(f"Merged PDF saved as: {output_path}")


if __name__ == "__main__":
    pdf1 = "1.pdf"      # Replace with your first PDF
    pdf2 = "2.pdf"      # Replace with your second PDF
    output = "merged.pdf"

    # Check files exist
    if not Path(pdf1).exists():
        raise FileNotFoundError(f"File not found: {pdf1}")

    if not Path(pdf2).exists():
        raise FileNotFoundError(f"File not found: {pdf2}")

    merge_pdfs(pdf1, pdf2, output)