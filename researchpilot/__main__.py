import sys
from pathlib import Path
from researchpilot.pdf_reader import read_pages

if len(sys.argv) != 2:
    print("用法: python -m researchpilot <PDF文件路径>")
    sys.exit(1)

pdf_path = Path(sys.argv[1])
page_records = read_pages(pdf_path)
for page_record in page_records:
    page_number = page_record["pdf_page"]
    display_text = page_record["raw_text"].strip()
    print(f"Page{page_number}: {display_text}")