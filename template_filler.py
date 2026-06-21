from __future__ import annotations

import argparse
import json
from pathlib import Path


def load_mapping(path: Path) -> dict[str, str]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Mapping JSON must be an object.")
    return {str(key): str(value) for key, value in data.items()}


def replace_text(text: str, mapping: dict[str, str]) -> str:
    for placeholder, value in mapping.items():
        text = text.replace(placeholder, value)
    return text


def fill_docx(template_path: Path, mapping_path: Path, output_path: Path) -> None:
    try:
        from docx import Document
    except ImportError as exc:
        raise SystemExit("Install python-docx first: pip install python-docx") from exc

    mapping = load_mapping(mapping_path)
    document = Document(template_path)

    for paragraph in document.paragraphs:
        for run in paragraph.runs:
            run.text = replace_text(run.text, mapping)

    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    for run in paragraph.runs:
                        run.text = replace_text(run.text, mapping)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    document.save(output_path)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("template", type=Path)
    parser.add_argument("mapping", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    if args.template.resolve() == args.output.resolve():
        raise SystemExit("Output path must be different from the source template.")

    fill_docx(args.template, args.mapping, args.output)


if __name__ == "__main__":
    main()
