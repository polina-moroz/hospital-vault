import zipfile, re, sys, shutil
src, dst = sys.argv[1:3]
z = zipfile.ZipFile(src); files = {n: z.read(n) for n in z.namelist()}
W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
RPR = '<w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:color w:val="6B7280"/><w:sz w:val="16"/></w:rPr>'
def run(t): return f'<w:r>{RPR}<w:t xml:space="preserve">{t}</w:t></w:r>'
def fld(code): return (f'<w:r>{RPR}<w:fldChar w:fldCharType="begin"/></w:r><w:r>{RPR}<w:instrText xml:space="preserve"> {code} </w:instrText></w:r>'
                       f'<w:r>{RPR}<w:fldChar w:fldCharType="separate"/></w:r>{run("1")}<w:r>{RPR}<w:fldChar w:fldCharType="end"/></w:r>')
tabs = '<w:tabs><w:tab w:val="right" w:pos="10080"/></w:tabs>'
header = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:hdr {W}><w:p><w:pPr>{tabs}<w:spacing w:after="0"/></w:pPr>{run("Hospital.com · Software Requirements Specification v3.1 (draft)")}<w:r>{RPR}<w:tab/></w:r>{run("Confidential")}</w:p></w:hdr>'
footer = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:ftr {W}><w:p><w:pPr><w:jc w:val="right"/><w:spacing w:after="0"/></w:pPr>{run("Page ")}{fld("PAGE")}{run(" of ")}{fld("NUMPAGES")}</w:p></w:ftr>'
files['word/header1.xml'] = header.encode(); files['word/footer1.xml'] = footer.encode()
rels = files['word/_rels/document.xml.rels'].decode()
rels = rels.replace('</Relationships>', '<Relationship Id="rIdHdr1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header1.xml"/><Relationship Id="rIdFtr1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/></Relationships>')
files['word/_rels/document.xml.rels'] = rels.encode()
ct = files['[Content_Types].xml'].decode()
ct = ct.replace('</Types>', '<Override PartName="/word/header1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/><Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/></Types>')
files['[Content_Types].xml'] = ct.encode()
doc = files['word/document.xml'].decode()
secs = re.findall(r'<w:sectPr[ >]', doc); print('sectPr count', len(secs))
refs = '<w:headerReference w:type="default" r:id="rIdHdr1"/><w:footerReference w:type="default" r:id="rIdFtr1"/>'
doc = re.sub(r'(<w:sectPr(?: [^>]*)?>)', r'\1' + refs, doc)
if 'xmlns:r=' not in doc[:2000]:
    doc = doc.replace('<w:document ', '<w:document xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" ', 1)
doc = re.sub(r'<w:pgMar[^>]*/>', '<w:pgMar w:top="1080" w:right="1080" w:bottom="1080" w:left="1080" w:header="500" w:footer="500" w:gutter="0"/>', doc)
files['word/document.xml'] = doc.encode()
with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as o:
    for n in ['[Content_Types].xml'] + [n for n in files if n != '[Content_Types].xml']:
        o.writestr(n, files[n])
print('ok')
