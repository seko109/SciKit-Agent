from pathlib import Path
import json
from researchpilot.jsonl_io import write_pages, load_pages


def test_pages_round_trip(tmp_path: Path):
    jsonl_path = tmp_path / "pages.jsonl"
    original_records = [
        {
            "paper_id": "demo",
            "pdf_page": 1,
            "printed_label": None,
            "raw_text": "激光波长 λ = 1550 nm\n",
            "parse_status": "ok",
        },
        {
            "paper_id": "demo",
            "pdf_page": 2,
            "printed_label": None,
            "raw_text": "ALPHA\nBETA\n",
            "parse_status": "ok",
        }
    ]
    write_pages(original_records, jsonl_path)
    assert jsonl_path.exists()
    lines = jsonl_path.read_text(encoding="utf-8").splitlines()
    assert len(lines) == len(original_records)
    for line in lines:
        record = json.loads(line)
        assert isinstance(record, dict)
    loaded_records = load_pages(jsonl_path)
    assert original_records == loaded_records
