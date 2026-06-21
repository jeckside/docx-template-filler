# docx-template-filler

Small script for filling Word `.docx` templates from a JSON file.

The practical problem is simple: there is an existing document template, and I
need to fill fields without redesigning the document or changing the original
file. The script copies the template, replaces placeholders and saves a separate
completed document.

## Example

```bash
python template_filler.py template.docx data.json completed.docx
```

`data.json`:

```json
{
  "{{student_name}}": "Ivan Ivanov",
  "{{practice_dates}}": "01.06.2026 - 30.06.2026",
  "{{result}}": "completed"
}
```

## Why this is in my portfolio

It is not a big framework. It is a practical automation task: keep the source
file safe, make the replacement rules explicit and leave the output easy to
check.
