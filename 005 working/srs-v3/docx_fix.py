import zipfile, re, sys
src, dst = sys.argv[1:3]
z = zipfile.ZipFile(src); files = {n: z.read(n) for n in z.namelist()}
TOP = 10080
BORD = '<w:tblBorders>' + ''.join(f'<w:{s} w:val="single" w:sz="4" w:space="0" w:color="C7CFDD"/>' for s in ('top','left','bottom','right','insideH','insideV')) + '</w:tblBorders>'
MAR = '<w:tblCellMar><w:top w:w="20" w:type="dxa"/><w:left w:w="70" w:type="dxa"/><w:bottom w:w="20" w:type="dxa"/><w:right w:w="70" w:type="dxa"/></w:tblCellMar>'

def find_tables(s):
    out = []; i = 0
    while True:
        a = s.find('<w:tbl>', i)
        if a < 0: return out
        depth = 0; j = a
        while True:
            n_open = s.find('<w:tbl>', j + 1); n_close = s.find('</w:tbl>', j + 1)
            if n_open != -1 and n_open < n_close:
                depth += 1; j = n_open
            else:
                if depth == 0:
                    out.append((a, n_close + len('</w:tbl>'))); i = n_close + 1; break
                depth -= 1; j = n_close

def proc(t, target):
    inner = find_tables(t[7:-8])
    holders = []
    body = t[7:-8]
    for k, (a, b) in enumerate(reversed(inner)):
        holders.append(body[a:b]); body = body[:a] + f'@@T{len(holders)-1}@@' + body[b:]
    grid = [int(x) for x in re.findall(r'<w:gridCol w:w="(\d+)"/>', body)]
    S = sum(grid) or 1
    if len(grid) == 3 and grid[0] > 5000:  # change log table
        newg = [int(target * .64), int(target * .18), target - int(target * .64) - int(target * .18)]
        f = None
    else:
        f = target / S; newg = [int(g * f) for g in grid]
    it = iter(newg)
    body = re.sub(r'<w:gridCol w:w="\d+"/>', lambda m: f'<w:gridCol w:w="{next(it)}"/>', body)
    # cell widths: map by column order in each row
    def fix_row(m):
        row = m.group(0); c = [0]
        def tcw(mm):
            idx = c[0]; c[0] += 1
            w = newg[idx] if idx < len(newg) else int(int(mm.group(1)) * (f or 1))
            return f'<w:tcW w:w="{w}" w:type="dxa"/>'
        return re.sub(r'<w:tcW w:w="(\d+)" w:type="dxa"/>', tcw, row)
    body = re.sub(r'<w:tr>.*?</w:tr>', fix_row, body, flags=re.S)
    body = re.sub(r'<w:tblW w:w="\d+" w:type="dxa"/>', f'<w:tblW w:w="{target}" w:type="dxa"/>', body, count=1)
    body = re.sub(r'<w:tblInd [^>]*/>', '<w:tblInd w:w="0" w:type="dxa"/>', body, count=1)
    body = re.sub(r'<w:tblCellMar>.*?</w:tblCellMar>', BORD + MAR, body, count=1, flags=re.S)
    for k in range(len(holders) - 1, -1, -1):
        # nested target: width of the cell it sits in, roughly the requirement column
        nt = int(newg[1] - 160) if len(newg) > 1 else target - 160
        body = body.replace(f'@@T{k}@@', proc(holders[k], nt))
    return '<w:tbl>' + body + '</w:tbl>'

d = files['word/document.xml'].decode()
tops = find_tables(d)
for a, b in reversed(tops):
    d = d[:a] + proc(d[a:b], TOP) + d[b:]
d = d.replace('<w:tcBorders></w:tcBorders>', '').replace('<w:vAlign w:val="center"/>', '<w:vAlign w:val="top"/>')
# header row shading
d = re.sub(r'(<w:tcPr>(?:(?!</w:tcPr>).)*?)(</w:tcPr><w:p><w:pPr><w:pStyle w:val="TableHeading"/>)',
           r'\1<w:shd w:val="clear" w:color="auto" w:fill="E8EEF7"/>\2', d, flags=re.S)
d = re.sub(r'(</w:tblGrid>)<w:tr><w:trPr></w:trPr>', r'\1<w:tr><w:trPr><w:tblHeader/></w:trPr>', d)
d = d.replace('<w:trPr></w:trPr>', '<w:trPr><w:cantSplit/></w:trPr>').replace('<w:trPr><w:tblHeader/></w:trPr>', '<w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>')
files['word/document.xml'] = d.encode()
st = files['word/styles.xml'].decode()
st = re.sub(r'w:(ascii|hAnsi|eastAsia|cs)="[^"]*"', r'w:\1="Arial"', st)
st = re.sub(r'<w:ind w:left="\d+" w:right="\d+"/>', '', st)
files['word/styles.xml'] = st.encode()
d2 = files['word/document.xml'].decode()
d2 = re.sub(r'w:(ascii|hAnsi|eastAsia|cs)="(Arial;sans-serif|Liberation Serif|Liberation Sans)"', r'w:\1="Arial"', d2)
files['word/document.xml'] = d2.encode()
with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as o:
    for n in ['[Content_Types].xml'] + [n for n in files if n != '[Content_Types].xml']:
        o.writestr(n, files[n])
print('tables', len(tops))
