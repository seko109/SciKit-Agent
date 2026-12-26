import pymupdf
from pathlib import Path

def generate_demo_pdf(
    output_path: Path,
    page_texts: list[str] | None = None,
    user_pw: str | None = None,
    owner_pw: str | None = None,
) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if page_texts is None:
        page_texts = ["ALPHA", "BETA", "GAMMA"]
    if not page_texts:
        raise ValueError("PDF 至少需要包含一个页面")
    with pymupdf.open() as doc:
        for text in page_texts:
            page = doc.new_page()
            page.insert_text((72, 72), text)
        if user_pw is None and owner_pw is None:
            doc.save(output_path)
        elif user_pw == "" or owner_pw == "":
            raise ValueError("密码不能为空字符串")
        else:
            doc.save(output_path,
                     encryption=pymupdf.PDF_ENCRYPT_AES_256,
                     user_pw=user_pw,
                     owner_pw=owner_pw)



if __name__ == "__main__":
    generate_demo_pdf(Path("data/demo.pdf"))
