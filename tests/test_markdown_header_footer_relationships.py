import io
import zipfile

from docx2everything.converters.markdown_converter import convert_to_markdown


def make_docx(parts):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as zipf:
        for name, content in parts.items():
            zipf.writestr(name, content)
    buffer.seek(0)
    return zipfile.ZipFile(buffer)


def test_header_hyperlink_uses_header_relationships():
    docx = make_docx({
        "word/document.xml": """
            <w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
              <w:body/>
            </w:document>
        """,
        "word/header1.xml": """
            <w:hdr
              xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
              xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
              <w:p>
                <w:hyperlink r:id="rIdHeaderLink">
                  <w:r><w:t>Header link</w:t></w:r>
                </w:hyperlink>
              </w:p>
            </w:hdr>
        """,
        "word/_rels/header1.xml.rels": """
            <Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
              <Relationship Id="rIdHeaderLink"
                Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink"
                Target="https://example.com/header"/>
            </Relationships>
        """,
    })

    markdown = convert_to_markdown(docx, docx.namelist())

    assert markdown == "[Header link](https://example.com/header)"


def test_footer_image_uses_footer_relationships():
    docx = make_docx({
        "word/document.xml": """
            <w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
              <w:body/>
            </w:document>
        """,
        "word/footer1.xml": """
            <w:ftr
              xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
              xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
              xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">
              <w:p>
                <w:r>
                  <w:drawing>
                    <a:blip r:embed="rIdFooterImage"/>
                  </w:drawing>
                </w:r>
              </w:p>
            </w:ftr>
        """,
        "word/_rels/footer1.xml.rels": """
            <Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
              <Relationship Id="rIdFooterImage"
                Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"
                Target="media/footer-image.png"/>
            </Relationships>
        """,
    })

    markdown = convert_to_markdown(docx, docx.namelist())

    assert markdown == "![footer-image.png](media/footer-image.png)"
