import xml.etree.ElementTree as ET

from docx2everything.converters.markdown_converter import parse_paragraph_to_markdown


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def paragraph_with_nested_section_break():
    xml = f"""
    <w:p xmlns:w="{W_NS}">
      <w:pPr>
        <w:sectPr/>
      </w:pPr>
      <w:r><w:t>Body text</w:t></w:r>
    </w:p>
    """
    return ET.fromstring(xml)


def paragraph_with_direct_section_break():
    xml = f"""
    <w:p xmlns:w="{W_NS}">
      <w:sectPr/>
      <w:r><w:t>Body text</w:t></w:r>
    </w:p>
    """
    return ET.fromstring(xml)


def test_nested_section_break_outputs_section_break_marker():
    paragraph = paragraph_with_nested_section_break()

    markdown = parse_paragraph_to_markdown(paragraph)

    assert markdown.startswith("<!-- Section Break -->")
    assert markdown.endswith("Body text")


def test_direct_section_break_still_outputs_section_break_marker():
    paragraph = paragraph_with_direct_section_break()

    markdown = parse_paragraph_to_markdown(paragraph)

    assert markdown.startswith("<!-- Section Break -->")
    assert markdown.endswith("Body text")
