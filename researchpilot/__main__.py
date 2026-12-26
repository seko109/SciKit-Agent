import sys
import pymupdf
from pathlib import Path
from researchpilot.pdf_reader import read_pages

if len(sys.argv) != 2:
    print("用法: python -m researchpilot <PDF文件路径>", file=sys.stderr)
    sys.exit(1)

pdf_path = Path(sys.argv[1])
try:
    page_records = read_pages(pdf_path)
except pymupdf.FileNotFoundError:
    sys.exit(f"错误：文件不存在，请检查路径 {pdf_path}")
except pymupdf.FileDataError:
    sys.exit(f"错误：文件损坏或格式无效 {pdf_path}")
except PermissionError:
    sys.exit(f"错误：文件需要密码或无权访问 {pdf_path}")
for page_record in page_records:
    page_number = page_record["pdf_page"]
    display_text = page_record["raw_text"].strip()
    print(f"Page{page_number}: {display_text}")
