import xml.etree.ElementTree as ET

from docx2everything.converters.markdown_converter import parse_paragraph_to_markdown


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def paragraph_with_page_break_before(value_marker):
    value_attr = "" if value_marker is None else f' w:val="{value_marker}"'
    xml = f"""
    <w:p xmlns:w="{W_NS}">
      <w:pPr>
        <w:pageBreakBefore{value_attr}/>
      </w:pPr>
      <w:r><w:t>Body text</w:t></w:r>
    </w:p>
    """
    return ET.fromstring(xml)


def test_page_break_before_val_zero_is_disabled():
    paragraph = paragraph_with_page_break_before("0")

    markdown = parse_paragraph_to_markdown(paragraph)

    assert "<!-- Page Break -->" not in markdown
    assert markdown == "Body text"


def test_page_break_before_without_val_is_enabled():
    paragraph = paragraph_with_page_break_before(None)

    markdown = parse_paragraph_to_markdown(paragraph)

    assert markdown.startswith("<!-- Page Break -->")
    assert markdown.endswith("Body text")


def test_page_break_before_true_values_are_enabled():
    for value in ("1", "true", "on"):
        paragraph = paragraph_with_page_break_before(value)

        markdown = parse_paragraph_to_markdown(paragraph)

        assert markdown.startswith("<!-- Page Break -->")
        assert markdown.endswith("Body text")


def test_page_break_before_false_values_are_disabled():
    for value in ("false", "off"):
        paragraph = paragraph_with_page_break_before(value)

        markdown = parse_paragraph_to_markdown(paragraph)

        assert "<!-- Page Break -->" not in markdown
        assert markdown == "Body text"
