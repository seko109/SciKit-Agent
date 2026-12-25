import pymupdf
from pathlib import Path

def generate_demo_pdf(output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    page_texts = ["ALPHA", "BETA", "GAMMA"]
    with pymupdf.open() as doc:
        for text in page_texts:
            page = doc.new_page()
            page.insert_text((72, 72), text)
        doc.save(output_path)


if __name__ == "__main__":
    generate_demo_pdf(Path("data/demo.pdf"))
