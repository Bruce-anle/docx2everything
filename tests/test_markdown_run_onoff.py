import xml.etree.ElementTree as ET

from docx2everything.converters.markdown_converter import parse_run_to_markdown


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def run_with_property(property_name, value_marker):
    value_attr = "" if value_marker is None else f' w:val="{value_marker}"'
    xml = f"""
    <w:r xmlns:w="{W_NS}">
      <w:rPr>
        <w:{property_name}{value_attr}/>
      </w:rPr>
      <w:t>Body text</w:t>
    </w:r>
    """
    return ET.fromstring(xml)


def test_disabled_bold_values_are_not_rendered_as_bold():
    for value in ("0", "false", "off"):
        run = run_with_property("b", value)

        markdown = parse_run_to_markdown(run)

        assert markdown == "Body text"


def test_enabled_bold_values_are_rendered_as_bold():
    for value in (None, "1", "true", "on"):
        run = run_with_property("b", value)

        markdown = parse_run_to_markdown(run)

        assert markdown == "**Body text**"


def test_disabled_italic_values_are_not_rendered_as_italic():
    for value in ("0", "false", "off"):
        run = run_with_property("i", value)

        markdown = parse_run_to_markdown(run)

        assert markdown == "Body text"


def test_enabled_italic_values_are_rendered_as_italic():
    for value in (None, "1", "true", "on"):
        run = run_with_property("i", value)

        markdown = parse_run_to_markdown(run)

        assert markdown == "*Body text*"


def test_disabled_strike_values_are_not_rendered_as_strikethrough():
    for value in ("0", "false", "off"):
        run = run_with_property("strike", value)

        markdown = parse_run_to_markdown(run)

        assert markdown == "Body text"


def test_enabled_strike_values_are_rendered_as_strikethrough():
    for value in (None, "1", "true", "on"):
        run = run_with_property("strike", value)

        markdown = parse_run_to_markdown(run)

        assert markdown == "~~Body text~~"
