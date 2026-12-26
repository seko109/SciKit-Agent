import pymupdf
import pytest
from pathlib import Path
from scripts.generate_demo import generate_demo_pdf
from researchpilot.pdf_reader import read_pages

def test_read_pages(tmp_path: Path):
    pdf_path = tmp_path / "demo.pdf"
    generate_demo_pdf(pdf_path, page_texts=["ALPHA", "BETA"])
    assert pdf_path.exists()
    page_records = read_pages(pdf_path)
    assert len(page_records) == 2
    assert page_records[0]["pdf_page"] == 1
    assert page_records[1]["pdf_page"] == 2
    assert page_records[0]["raw_text"].strip() == "ALPHA"
    assert page_records[1]["raw_text"].strip() == "BETA"

def test_read_missing_pdf(tmp_path: Path):
    pdf_path = tmp_path / "missing_pdf"
    with pytest.raises(pymupdf.FileNotFoundError):
        read_pages(pdf_path)

def test_read_corrupted_pdf(tmp_path: Path):
    pdf_path = tmp_path / "corrupted.pdf"
    pdf_path.write_bytes(b"This is not a PDF")
    with pytest.raises(pymupdf.FileDataError):
        read_pages(pdf_path)

def test_read_encrypted_pdf(tmp_path: Path):
    pdf_path = tmp_path / "encrypted.pdf"
    generate_demo_pdf(pdf_path,
                      user_pw="demo_reader",
                      owner_pw="demo_owner",)
    with pytest.raises(PermissionError):
        read_pages(pdf_path)

def test_read_blank_page(tmp_path: Path):
    pdf_path = tmp_path / "blank_page.pdf"
    page_texts = ["ALPHA", "", "GAMMA"]
    generate_demo_pdf(pdf_path,page_texts=page_texts)
    pdf_records = read_pages(pdf_path)
    assert len(pdf_records) == 3
    for number, record in enumerate(pdf_records, start=1):
        assert record["pdf_page"] == number
        assert record["raw_text"].strip() == page_texts[number - 1]

def test_generate_empty_pdf(tmp_path: Path):
    pdf_path = tmp_path / "generate_empty_pdf.pdf"
    with pytest.raises(ValueError, match="PDF 至少需要包含一个页面"):
        generate_demo_pdf(pdf_path, page_texts=[])
