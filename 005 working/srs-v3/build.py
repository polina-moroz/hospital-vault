import re, glob, os, sys
pages_dir, old_md, intro_md, out = sys.argv[1:5]
link = re.compile(r'\[([^\]]+)\]\((?!https?:)[^)]*\)')
def clean(s):
    s = link.sub(r'\1', s)
    return s.replace('`', '')

def filter_questions(text, dec_path, oq_path):
    ns = {}; exec(open(dec_path).read(), ns); dec = ns['D']
    oq = open(oq_path, encoding='utf-8').read().split('\n')
    order = []; inconf = False
    for i, l in enumerate(oq, 1):
        if l.startswith('==='): inconf = False
        elif l.startswith('**To confirm'): inconf = True
        elif l.startswith('- ') and not inconf: order.append((l, dec[i]))
    out = []; lines = text.split('\n'); i = 0; k = 0
    while i < len(lines):
        m = re.match(r'### (3\.\d+)\.(\d+) Open questions$', lines[i])
        if not m:
            out.append(lines[i]); i += 1; continue
        i += 1; blk = []
        while i < len(lines) and not lines[i].startswith('#'):
            blk.append(lines[i]); i += 1
        rules, keep, inconf, cur = [], [], False, None
        for l in blk:
            if l.startswith('**To confirm'): inconf = True; continue
            if inconf or not l.strip(): continue
            if l.startswith('- '):
                q, (act, st) = order[k]; k += 1
                assert q == l, (q, l)
                cur = act
                if act == 'R': rules.append('- ' + st)
                elif act == 'K': keep.append(l)
            elif cur == 'K':
                keep.append(l)
        n = int(m.group(2))
        if rules:
            out += [f'### {m.group(1)}.{n} Details', ''] + rules + ['']; n += 1
        if keep:
            out += [f'### {m.group(1)}.{n} Open questions', ''] + keep + ['']
    assert k == len(order), (k, len(order))
    return '\n'.join(out)

files = sorted(f for f in glob.glob(os.path.join(pages_dir, '[0-9][0-9]-*.md')))
defs, seen = [], set()
body = []
for f in files:
    lines = open(f, encoding='utf-8').read().split('\n')
    num = int(os.path.basename(f)[:2])
    sub = 0; sect = None
    i = 0
    while i < len(lines):
        l = lines[i]
        if l.startswith('# '):
            title = re.sub(r'^# \d+\s+', '', l)
            body.append(f'## 3.{num} {title}\n')
        elif l.startswith('**WBS:**'):
            pass
        elif l.startswith('**Design:**') or l.startswith('**Page:**'):
            body.append(clean(l) + '\n')
        elif l == '## Summary':
            sect = 'summary'
        elif l == '## Scope':
            sect = 'scope'
        elif l == '## Definitions':
            sect = 'defs'
        elif l == '## Open questions':
            sub += 1; sect = 'oq'
            body.append(f'### 3.{num}.{sub} Open questions\n')
        elif l.startswith('## '):
            sub += 1; sect = 'rules'
            body.append(f'### 3.{num}.{sub} {clean(l[3:])}\n')
        elif l.startswith('#### ') or l.strip() == '---' or l.startswith('`status:'):
            pass
        elif sect == 'defs':
            m = re.match(r'- \*\*([^:*]+):\*\*\s*(.*)', l)
            if m and not m.group(2).startswith('as in') and m.group(1).lower() not in seen:
                seen.add(m.group(1).lower())
                d = re.sub(r'\s*\(\[README\][^)]*\)\)', '', m.group(2))
                defs.append(f'- **{m.group(1)}:** {clean(d)}')
        elif l.strip() == '':
            body.append('')
        else:
            t = clean(l)
            if t.startswith('- [ ] '): t = '- ' + t[6:]
            if sect == 'scope' and t and not t.startswith('**'):
                pass
            body.append(t)
        i += 1
text = '\n'.join(body)
text = filter_questions(text, os.path.join(os.path.dirname(intro_md), 'decisions.py'), os.path.join(os.path.dirname(intro_md), 'oq.txt'))
text = text.replace('**PROV-PLAN-03.** ', '**PROV-PLAN-03.** [Phase 2] ', 1)
oq_ids = set(re.findall(r'^- ([A-Z]+-[A-Z]+-\d+)\b', text, re.M))
for rid in oq_ids:
    text = text.replace(f'**{rid}.** ', f'**{rid}.** [TBD] ', 1)
print(len(oq_ids), 'rules tagged TBD')
text = re.sub(r'\n{3,}', '\n\n', text)
old = open(old_md, encoding='utf-8').read()
start = old.index('# 4. Non-Functional Requirements')
s7 = old.index('# 7. User Stories and Acceptance Criteria'); s8 = old.index('# 8. Data Requirements')
tail = open(os.path.join(os.path.dirname(intro_md),'tail.md'),encoding='utf-8').read() + old[old.index('# Appendix A'):]
tail = tail.replace('### Version 2.4 (June 2026)', '### Version 3.0 (December 2026)\n\nSections 1 to 3 rebuilt from the agreed MVP requirements; user stories moved into section 3. Sections 4 to 9 rewritten to the MVP scope.\n\n### Version 2.4 (June 2026)', 1)
intro = open(intro_md, encoding='utf-8').read().replace('{{DEFINITIONS}}', '\n'.join(defs))
open(out, 'w', encoding='utf-8').write(intro + '\n# 3. Functional Requirements\n\n' + text.strip() + '\n\n' + tail)
print(len(defs), 'defs;', len(open(out).read()), 'chars')
