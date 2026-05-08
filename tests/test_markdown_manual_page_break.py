import xml.etree.ElementTree as ET

from docx2everything.converters.markdown_converter import parse_run_to_markdown


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def run_with_break(break_type=None):
    type_attr = "" if break_type is None else f' w:type="{break_type}"'
    xml = f"""
    <w:r xmlns:w="{W_NS}">
      <w:t>Before</w:t>
      <w:br{type_attr}/>
      <w:t>After</w:t>
    </w:r>
    """
    return ET.fromstring(xml)


def test_page_break_run_outputs_page_break_marker():
    run = run_with_break("page")

    markdown = parse_run_to_markdown(run)

    assert markdown == "Before\n\n<!-- Page Break -->\n\nAfter"


def test_regular_break_run_outputs_newline():
    run = run_with_break()

    markdown = parse_run_to_markdown(run)

    assert markdown == "Before\nAfter"


def test_text_wrapping_break_run_outputs_newline():
    run = run_with_break("textWrapping")

    markdown = parse_run_to_markdown(run)

    assert markdown == "Before\nAfter"
