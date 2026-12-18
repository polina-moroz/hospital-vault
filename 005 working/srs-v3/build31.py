"""SRS v3.1 build: section 3 follows the MVP feature list; rules from hospital_ba pages.
Usage: build31.py <pages_dir> <out.html>
Reads features.csv, intro31.md, tail31.md from this folder.
"""
import csv, glob, html, os, re, sys
from collections import defaultdict, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
pages_dir, out = sys.argv[1:3]

# ---------- feature list ----------
feats = OrderedDict(); groups = OrderedDict()
PH = {'Phase 1': 'MVP', 'Phase 2': 'Phase 2', 'To decide': 'TBD'}
for r in csv.DictReader(open(os.path.join(HERE, 'features.csv'), encoding='utf-8')):
    n = r['#']
    if '.' not in n:
        groups[n] = r['Feature']
    else:
        feats[n] = dict(title=r['Feature'], logic=r['Key logic'], phase=PH[r['Phase']])

# ---------- section and rule mapping ----------
SEC = {
 'SH-HDR': '2.2', 'SH-FTR': '2.3', 'SH-SRV': '2.4', 'SH-GEO': '2.5',
 'HOME-HERO': '3.1', 'HOME-CAT': '3.3', 'HOME-INFO': '3.4',
 'FC-SRCH': '4.1', 'FC-LAND': '4.3', 'FC-INS': '4.3',
 'SR-LIST': '4.4', 'SR-CARD': '4.4', 'SR-SEO': '4.10',
 'PROV-LAND': '11.1', 'PROV-PLAN': '11.2', 'PROV-CLM': '9.3',
 'DOC-PAGE': '5.1', 'DOC-HERO': '5.1', 'DOC-INFO': '5.1', 'DOC-REV': '5.5', 'DOC-BOOK': '5.2', 'DOC-ACT': '5.4',
 'CLN-PAGE': '6.1', 'CLN-HERO': '6.1', 'CLN-INFO': '6.1', 'CLN-REV': '6.1', 'CLN-SIDE': '6.1', 'CLN-ACC': '6.2',
 'BOOK-ENT': '7.1', 'BOOK-SLOT': '7.1', 'BOOK-REQ': '7.2', 'BOOK-FORM': '7.1', 'BOOK-GST': '7.3',
 'BOOK-CNF': '7.5', 'BOOK-CNL': '7.7', 'BOOK-REL': '14.8',
 'CHAT-ENT': '7.4', 'CHAT-GST': '8.1', 'CHAT-LAY': '8.1', 'CHAT-ANS': '8.4', 'CHAT-SAFE': '8.4', 'CHAT-EMG': '8.4',
 'CHAT-PRV': '8.2', 'CHAT-BOOK': '8.3', 'CHAT-HIST': '8.5', 'CHAT-NFR': '8.6',
 'AUTH-LOGIN': '9.2', 'AUTH-REG': '9.1', 'AUTH-SOC': '9.2', 'AUTH-PWD': '9.2', 'AUTH-RST': '9.2',
 'AUTH-LOCK': '14.3', 'AUTH-SES': '14.3',
 'ACC-SET': '10.1', 'ACC-PER': '10.1', 'ACC-PHO': '10.1', 'ACC-SEC': '10.1', 'ACC-NTF': '10.1', 'ACC-PRV': '10.1',
 'ACC-BKM': '4.9', 'ACC-APT': '10.2', 'ACC-REV': '5.6', 'GC-PAGE': '12.1', 'GC-FORM': '12.1',
 'ANL-EVT': '15.2', 'ANL-CALL': '15.4', 'ANL-CHAT': '15.5', 'ANL-ADM': '15.6',
 'PCAB-TAB': '11.3', 'PCAB-ACC': '11.3', 'PCAB-LOC': '6.5', 'PCAB-SCH': '11.4', 'PCAB-APT': '11.4',
 'PCAB-CAL': '11.4', 'PCAB-OVR': '11.3', 'PCAB-HOME': '11.3', 'PCAB-REV': '5.6', 'PCAB-BIL': '11.2',
 'CCAB-TAB': '6.2', 'CCAB-ACC': '6.2', 'CCAB-TEAM': '6.3', 'CCAB-REQ': '6.2', 'CCAB-REV': '5.6', 'ADM-REV': '5.6', 'ANL-SRC': '15.2',
 'ADM-ROLE': '14.4', 'ADM-USR': '13.1', 'ADM-APP': '9.4', 'ADM-EDIT': '5.4', 'ADM-REM': '5.4', 'ADM-CLM': '9.4',
 'ADM-CLN': '13.1', 'ADM-LEAD': '13.1', 'ADM-PAY': '13.2', 'ADM-SET': '13.2', 'ADM-CHAT': '13.1',
 'NTF-GEN': '7.6', 'NTF-LIST': '7.6',
 'DATA-SRC': '1.1', 'DATA-MRG': '1.3', 'DATA-PRF': '1.6', 'DATA-UPD': '1.3',
}
RULE = {
 'HOME-HERO-06': '3.2', 'HOME-HERO-10': '3.2', 'HOME-HERO-09': '4.7',
 'FC-SRCH-11': '4.2',
 'SR-LIST-11': '4.6', 'SR-LIST-15': '4.6', 'SR-LIST-12': '4.5',
 'SR-LIST-16': '4.2', 'SR-LIST-17': '4.2', 'SR-LIST-18': '4.2', 'SR-LIST-19': '4.2',
 'PROV-PLAN-03': '11.5', 'PROV-CLM-01': '9.1', 'PROV-CLM-06': '9.1', 'PROV-CLM-09': '9.1',
 'DOC-HERO-07': '5.2', 'DOC-HERO-09': '5.2', 'DOC-BOOK-08': '5.1', 'DOC-ACT-01': '9.3',
 'CLN-INFO-04': '6.3', 'CLN-INFO-05': '6.3', 'CLN-INFO-06': '6.3', 'CLN-SIDE-05': '6.4', 'CLN-SIDE-06': '9.3',
 'CLN-ACC-03': '6.3', 'CLN-ACC-04': '6.4', 'CLN-ACC-05': '11.2',
 'BOOK-ENT-02': '7.2', 'BOOK-REQ-03': '5.3', 'BOOK-REQ-04': '5.3',
 'BOOK-CNL-08': '7.8', 'BOOK-CNL-09': '11.4', 'BOOK-CNL-10': '7.8', 'BOOK-CNL-11': '7.8', 'DOC-REV-06': '5.6', 'CLN-REV-06': '5.6',
 'CHAT-ENT-05': '8.5', 'CHAT-ENT-06': '8.5',
 'ANL-EVT-02': '15.3', 'ANL-EVT-04': '15.1',
 'DATA-SRC-02': '1.2', 'DATA-SRC-03': '1.3',
}
PHASE_OVERRIDE = {}  # rule id -> 'Phase 2' / 'TBD'

link = re.compile(r'\[([^\]]+)\]\((?!https?:)[^)]*\)')
def clean(s):
    return link.sub(r'\1', s).replace('`', '')

def sec_of(rid):
    return re.match(r'([A-Z]+-[A-Z]+)', rid).group(1)

def feat_of(rid):
    f = RULE.get(rid) or SEC.get(sec_of(rid))
    if not f: raise SystemExit('no feature for ' + rid)
    return f

# ---------- parse pages ----------
rules = defaultdict(list)      # feature -> [(id, body_lines)]
questions = defaultdict(list)  # feature -> [(key, text)]
defs, seen = [], set()
rid_re = re.compile(r'^\*\*([A-Z]+-[A-Z]+-\d+)\.\*\*\s*(.*)')
for f in sorted(glob.glob(os.path.join(pages_dir, '[0-9][0-9]-*.md'))):
    lines = open(f, encoding='utf-8').read().split('\n')
    mode = None; cur = None; i = 0
    while i < len(lines):
        l = lines[i]
        if l.startswith('## '):
            mode = {'## Definitions': 'defs', '## Open questions': 'oq'}.get(l.strip(), 'body')
            cur = None
        elif mode == 'defs':
            m = re.match(r'- \*\*([^:*]+):\*\*\s*(.*)', l)
            if m and not m.group(2).startswith('as in') and m.group(1).lower() not in seen:
                seen.add(m.group(1).lower())
                d = re.sub(r'\s*\(\[README\][^)]*\)\)', '', m.group(2))
                defs.append(f'- **{m.group(1)}:** {clean(d)}')
        elif mode == 'oq':
            if l.startswith('**To confirm'):
                mode = 'skip'
            elif l.startswith('- '):
                m = re.match(r'- ([A-Z]+-[A-Z]+(?:-\d+)?|NFR|[A-Z]+)(?:[^:]*)?:\s*(.*)', l)
                has_default = i + 1 < len(lines) and lines[i + 1].strip().startswith('Until answered')
                if m and not has_default:
                    key = m.group(1)
                    if re.match(r'[A-Z]+-[A-Z]+-\d+$', key):
                        fe = feat_of(key)
                    elif key in SEC:
                        fe = SEC[key]
                    else:
                        fe = 'general'
                    q = clean(l[2:])
                    questions[fe].append(q)
        elif mode == 'body':
            m = rid_re.match(l)
            if m:
                cur = (m.group(1), [clean(m.group(2))])
                rules[feat_of(m.group(1))].append(cur)
            elif l.startswith('`status:') or l.startswith('#### ') or l.startswith('**User story') \
                    or l.startswith('**Acceptance') or l.startswith('- [ ]') or l.startswith('Retired:') or l.strip() == '---':
                if not l.startswith('#### '):
                    cur = None
            elif cur and l.strip():
                cur[1].append(clean(l))
        i += 1

# ---------- markdown -> html (small subset) ----------
def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?!\w)', r'<i>\1</i>', s)
    s = re.sub(r'\[([^\]]+)\]\((https?:[^)]+)\)', r'<a href="\2">\1</a>', s)
    return s

def table(rows, cls='t'):
    head, body = rows[0], rows[1:]
    h = ''.join(f'<th>{inline(c)}</th>' for c in head)
    b = ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in body)
    return f'<table class="{cls}"><tr>{h}</tr>{b}</table>'

def md_block(lines):
    out, buf_list, buf_tab = [], [], []
    def flush():
        if buf_list:
            out.append('<ul>' + ''.join(f'<li>{inline(x)}</li>' for x in buf_list) + '</ul>'); buf_list.clear()
        if buf_tab:
            rows = [[c.strip() for c in r.strip().strip('|').split('|')] for r in buf_tab if not re.match(r'^\|[\s:|-]+\|$', r.strip())]
            out.append(table(rows)); buf_tab.clear()
    for l in lines:
        if l.startswith('|'):
            if buf_list: flush()
            buf_tab.append(l); continue
        if buf_tab: flush()
        if re.match(r'^\s*- ', l):
            buf_list.append(re.sub(r'^\s*- ', '', l)); continue
        flush()
        m = re.match(r'^(#{1,4}) (.*)', l)
        if m:
            lv = len(m.group(1)); out.append(f'<h{lv}>{inline(m.group(2))}</h{lv}>')
        elif l.strip():
            out.append(f'<p>{inline(l)}</p>')
    flush()
    return '\n'.join(out)

def md_file(path, **subs):
    t = open(path, encoding='utf-8').read()
    for k, v in subs.items():
        t = t.replace('{{%s}}' % k, v)
    return md_block(t.split('\n'))

def cell(lines):
    if all(not l.startswith('|') and not re.match(r'^\s*- ', l) for l in lines):
        return '<br>'.join(inline(l) for l in lines)
    h = md_block(lines)
    return re.sub(r'<p>(.*?)</p>', r'\1<br>', h)

PHC = {'MVP': 'mvp', 'Phase 2': 'p2', 'TBD': 'tbd'}
def tag(p):
    return f'<span class="{PHC[p]}">{p}</span>'

# ---------- scope summary ----------
def scope_list(phase):
    by = OrderedDict()
    for n, f in feats.items():
        if f['phase'] == phase:
            by.setdefault(n.split('.')[0], []).append(f'{f["title"]} ({n})')
    return '\n'.join(f'- **{groups[g]}:** ' + '; '.join(v) + '.' for g, v in by.items())

# ---------- section 3 ----------
s3 = ['<h1>3. Functional Requirements</h1>',
      '<p>Section 3 follows the MVP feature list: one subsection per feature, with the same numbers. '
      'Each requirement has an ID and a phase: <b>MVP</b> (in the launch scope), <b>Phase 2</b> (after launch), '
      '<b>TBD</b> (scope not decided). Acceptance criteria and user stories are kept in the detailed requirement set, by the same IDs. '
      'Open questions are listed in section 9.</p>']
nrules = 0; counts = defaultdict(int)
for g, gt in groups.items():
    s3.append(f'<h2>3.{g} {html.escape(gt)}</h2>')
    for n, f in feats.items():
        if n.split('.')[0] != g: continue
        counts[f['phase']] += 1
        s3.append(f'<h3>3.{n} {html.escape(f["title"])} {tag(f["phase"])}</h3>')
        rs = rules.get(n, [])
        if not rs:
            s3.append(f'<p>{inline(f["logic"])}</p>')
            continue
        body = ''
        for rid, bl in rs:
            ph = PHASE_OVERRIDE.get(rid, f['phase'])
            body += f'<tr><td width="82" style="width:82pt"><b>{rid}</b></td><td width="336" style="width:336pt">{cell(bl)}</td><td width="50" style="width:50pt">{tag(ph)}</td></tr>'
            nrules += 1
        s3.append(f'<table class="req"><colgroup><col width="82"><col width="336"><col width="50"></colgroup><tr><th width="82" style="width:82pt">ID</th><th width="336" style="width:336pt">Requirement</th><th width="50" style="width:50pt">Phase</th></tr>{body}</table>')
unplaced = [k for k in rules if k not in feats]
assert not unplaced, unplaced

# ---------- open issues ----------
oi = ['<h1>9. Open Issues</h1>',
      '<p>Questions without an agreed answer, by feature. A requirement keeps its phase while a question about its details is open.</p>']
nq = 0
for n, f in feats.items():
    qs = questions.get(n)
    if not qs: continue
    nq += len(qs)
    oi.append(f'<h3>3.{n} {html.escape(f["title"])}</h3><ul>' + ''.join(f'<li>{inline(q)}</li>' for q in qs) + '</ul>')
if questions.get('general'):
    nq += len(questions['general'])
    oi.append('<h3>General</h3><ul>' + ''.join(f'<li>{inline(q)}</li>' for q in questions['general']) + '</ul>')

CSS = """
body{font-family:Arial,sans-serif;font-size:10pt;line-height:1.15;color:#1f2937}
p{margin:0 0 4pt 0}
ul{margin:0 0 4pt 0;padding-left:16pt} li{margin:0}
h1{font-size:16pt;color:#0b1f4b;margin:14pt 0 6pt 0}
h2{font-size:13pt;color:#0b1f4b;margin:12pt 0 4pt 0}
h3{font-size:11pt;color:#1f3a7a;margin:8pt 0 3pt 0}
table{border-collapse:collapse;width:100%;margin:2pt 0 6pt 0}
th{background:#e8eef7;font-weight:bold;text-align:left}
td,th{border:1px solid #c7cfdd;padding:1pt 3pt;vertical-align:top;font-size:9pt}
td p{margin:0 0 2pt 0}
td.id{white-space:nowrap;font-weight:bold;width:16%}
.mvp{color:#166534;font-weight:bold}.p2{color:#6b21a8;font-weight:bold}.tbd{color:#b45309;font-weight:bold}
"""
intro = md_file(os.path.join(HERE, 'intro31.md'), DEFINITIONS='\n'.join(defs),
                SCOPE_MVP=scope_list('MVP'), SCOPE_P2=scope_list('Phase 2'), SCOPE_TBD=scope_list('TBD'))
tail = md_file(os.path.join(HERE, 'tail31.md'))
doc = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{intro}\n' + '\n'.join(s3) + f'\n{tail}\n' + '\n'.join(oi) + '</body></html>'
# appendix A (change log) goes after open issues
appx = md_file(os.path.join(HERE, 'appendix31.md'))
doc = doc.replace('</body></html>', appx + '</body></html>')
open(out, 'w', encoding='utf-8').write(doc)
print(f'features {len(feats)} ({dict(counts)}); rules {nrules}; open issues {nq}; defs {len(defs)}; chars {len(doc)}')
