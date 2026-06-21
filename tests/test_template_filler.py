from template_filler import replace_text


def test_replace_text_uses_explicit_placeholders():
    result = replace_text(
        "Student: {{name}}, group: {{group}}",
        {"{{name}}": "Ivan", "{{group}}": "A-01"},
    )

    assert result == "Student: Ivan, group: A-01"
