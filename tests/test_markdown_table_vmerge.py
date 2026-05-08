import xml.etree.ElementTree as ET

from docx2everything.converters.markdown_converter import parse_table_to_markdown


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def test_vertical_merge_continuation_repeats_restart_cell_text():
    table = ET.fromstring(f"""
    <w:tbl xmlns:w="{W_NS}">
      <w:tr>
        <w:tc>
          <w:tcPr><w:vMerge w:val="restart"/></w:tcPr>
          <w:p><w:r><w:t>Merged</w:t></w:r></w:p>
        </w:tc>
        <w:tc><w:p><w:r><w:t>Header</w:t></w:r></w:p></w:tc>
      </w:tr>
      <w:tr>
        <w:tc>
          <w:tcPr><w:vMerge/></w:tcPr>
          <w:p/>
        </w:tc>
        <w:tc><w:p><w:r><w:t>Value</w:t></w:r></w:p></w:tc>
      </w:tr>
    </w:tbl>
    """)

    markdown = parse_table_to_markdown(table)

    assert markdown == "\n".join([
        "| Merged | Header |",
        "| --- | --- |",
        "| Merged | Value |",
    ])


def test_vertical_merge_does_not_affect_later_normal_cells():
    table = ET.fromstring(f"""
    <w:tbl xmlns:w="{W_NS}">
      <w:tr>
        <w:tc>
          <w:tcPr><w:vMerge w:val="restart"/></w:tcPr>
          <w:p><w:r><w:t>Merged</w:t></w:r></w:p>
        </w:tc>
        <w:tc><w:p><w:r><w:t>Header</w:t></w:r></w:p></w:tc>
      </w:tr>
      <w:tr>
        <w:tc><w:p><w:r><w:t>Normal</w:t></w:r></w:p></w:tc>
        <w:tc><w:p><w:r><w:t>Value</w:t></w:r></w:p></w:tc>
      </w:tr>
    </w:tbl>
    """)

    markdown = parse_table_to_markdown(table)

    assert markdown == "\n".join([
        "| Merged | Header |",
        "| --- | --- |",
        "| Normal | Value |",
    ])
