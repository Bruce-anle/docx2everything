import xml.etree.ElementTree as ET

from docx2everything.converters.markdown_converter import parse_paragraph_to_markdown


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
V_NS = "urn:schemas-microsoft-com:vml"


def test_vml_pict_image_is_converted_to_markdown_image():
    paragraph = ET.fromstring(f"""
    <w:p xmlns:w="{W_NS}" xmlns:r="{R_NS}" xmlns:v="{V_NS}">
      <w:r>
        <w:pict>
          <v:shape>
            <v:imagedata r:id="rIdImage1"/>
          </v:shape>
        </w:pict>
      </w:r>
    </w:p>
    """)

    markdown = parse_paragraph_to_markdown(
        paragraph,
        images={"rIdImage1": "media/image1.png"},
    )

    assert markdown == "![image1.png](media/image1.png)"
