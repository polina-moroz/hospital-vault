import json,re,sys
r=json.loads(open(sys.argv[1]).read())['result']; j=json.loads(r[r.index('{'):r.rindex('}')+1])
els=j['elements']; ops=[]
for e in els:
    tp=str(e.get('text_preview',''))
    if tp=='SOFTWARE REQUIREMENTS SPECIFICATION\n': ops+= [{"type":"update_paragraph_style","start_index":e['start_index'],"end_index":e['end_index'],"named_style_type":"TITLE"},{"type":"format_text","start_index":e['start_index'],"end_index":e['end_index']-1,"bold":False}]
    elif tp=='Hospital.com\n' and e['start_index']<100: ops+= [{"type":"update_paragraph_style","start_index":e['start_index'],"end_index":e['end_index'],"named_style_type":"SUBTITLE"},{"type":"format_text","start_index":e['start_index'],"end_index":e['end_index']-1,"bold":False}]
    elif re.match(r'^\d\. [A-Z]|^Appendix A',tp): ops.append({"type":"update_paragraph_style","start_index":e['start_index'],"end_index":e['end_index'],"page_break_before":True})
print(json.dumps(ops)); print(len(ops),file=sys.stderr)
