import pymupdf
from pathlib import Path
from researchpilot.pdf_reader import read_pages

def test_read_pages(tmp_path: Path):
    pdf_path = tmp_path / "demo.pdf"
    doc = pymupdf.open()
    page = doc.new_page()
    page.insert_text((72, 72), "ALPHA")
    page = doc.new_page()
    page.insert_text((72, 72), "BETA")
    doc.save(pdf_path)
    doc.close()
    assert pdf_path.exists()
    page_records = read_pages(pdf_path)
    assert len(page_records) == 2
    assert page_records[0]["pdf_page"] == 1
    assert page_records[1]["pdf_page"] == 2
    assert page_records[0]["raw_text"].strip() == "ALPHA"
    assert page_records[1]["raw_text"].strip() == "BETA"