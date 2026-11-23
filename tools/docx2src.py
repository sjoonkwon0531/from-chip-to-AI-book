import docx, re, sys
from docx.oxml.ns import qn
d = docx.Document(sys.argv[1])
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
# footnotes
fn = {}
fpart = [r for r in d.part.rels.values() if 'footnotes' in r.reltype]
if fpart:
    from lxml import etree
    root = etree.fromstring(fpart[0].target_part.blob)
    for f in root.findall(W+'footnote'):
        i = int(f.get(W+'id'))
        if i <= 0: continue
        fn[i] = ''.join(t.text or '' for t in f.iter(W+'t')).strip()

def para_markup(p_el):
    out = []
    has_drawing = False
    sizes = []; bolds = []
    for r in p_el.iter(W+'r'):
        rpr = r.find(W+'rPr')
        b = rpr is not None and rpr.find(W+'b') is not None and rpr.find(W+'b').get(W+'val') not in ('0','false')
        sz = rpr.find(W+'sz').get(W+'val') if rpr is not None and rpr.find(W+'sz') is not None else None
        va = rpr.find(W+'vertAlign').get(W+'val') if rpr is not None and rpr.find(W+'vertAlign') is not None else None
        if r.find(W+'drawing') is not None or r.find('.//'+W+'drawing') is not None: has_drawing = True
        fr = r.find(W+'footnoteReference')
        if fr is not None:
            out.append(('fn', int(fr.get(W+'id')))); continue
        txt = ''.join(t.text or '' for t in r.findall(W+'t'))
        if not txt: continue
        sizes.append(sz); bolds.append(b)
        if va == 'subscript': txt = '_' + txt
        if va == 'superscript': txt = txt.translate(str.maketrans('0123456789-−', '⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁻'))
        out.append(('b' if b else 't', txt))
    # merge
    s = ''
    cur_b = False
    for k, v in out:
        if k == 'fn':
            if cur_b: s += '**'; cur_b = False
            s += f'[^{v}]'; continue
        if k == 'b' and not cur_b: s += '**'; cur_b = True
        if k == 't' and cur_b: s += '**'; cur_b = False
        s += v
    if cur_b: s += '**'
    s = s.replace('****', '')
    return s, has_drawing, sizes, bolds

lines = []
eq_i = 0
body = d.element.body
for el in body.iterchildren():
    tag = el.tag.split('}')[1]
    if tag == 'p':
        s, draw, sizes, bolds = para_markup(el)
        if draw and not s.strip():
            lines.append('@IMG'); continue
        if not s.strip(): continue
        allb = bolds and all(bolds)
        sz = sizes[0] if sizes else None
        plain = s.replace('**', '')
        if allb and sz == '28': lines.append('#T ' + plain)
        elif allb and sz == '24': lines.append('## ' + plain)
        elif allb and sz == '22' and len(plain) < 60: lines.append('### ' + plain)
        else: lines.append(s)
    elif tag == 'tbl':
        cell_lines = []
        for p in el.iter(W+'p'):
            s, draw, sizes, bolds = para_markup(p)
            if draw and not s.strip(): cell_lines.append('@EQ'); continue
            if s.strip(): cell_lines.append(s)
        lines.append('@box ' + cell_lines[0].replace('**', ''))
        lines += cell_lines[1:]
        lines.append('@endbox')
src = '\n\n'.join(lines)
src += '\n\n' + '\n'.join(f'@fn {k} {v}' for k, v in sorted(fn.items()))
open(sys.argv[2], 'w', encoding='utf8').write(src)
print(len(src), 'fn', len(fn))
