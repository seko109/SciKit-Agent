import json
from pathlib import Path


def write_pages(page_records: list[dict], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as file:
        for record in page_records:
            json_text = json.dumps(record, ensure_ascii=False)
            file.write(json_text + "\n")


def load_pages(input_path: Path) -> list[dict]:
    page_records = []
    with input_path.open("r", encoding="utf-8") as file:
        for line in file:
            record = json.loads(line)
            page_records.append(record)
    return page_records
