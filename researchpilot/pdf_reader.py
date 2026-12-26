import pymupdf
from pathlib import Path

def read_pages(path: Path) -> list[dict]:
    page_records = []
    with pymupdf.open(path) as doc:
        if doc.needs_pass:
            raise PermissionError("PDF 文件需要密码")
        for page_number, page in enumerate(doc, start=1):
            record = {
                "paper_id": "demo",
                "pdf_page": page_number,
                "printed_label": None,
                "raw_text": page.get_text(),
                "parse_status": "ok",
            }
            page_records.append(record)
    return page_records
