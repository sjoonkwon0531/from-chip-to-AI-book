"""키로 쓴 인용([@key])과 각주([^key])를 첫 등장 순서로 번호 매겨 빌드용 원고로 바꾼다."""
import re, sys
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
body, fn, rf = [], {}, {}
for line in s.split('\n'):
    if line.startswith('@fn '): k, t = line[4:].split(' ', 1); fn[k] = t
    elif line.startswith('@ref '): k, t = line[5:].split(' ', 1); rf[k] = t
    else: body.append(line)
txt = '\n'.join(body)
ro, fo = [], []
for m in re.finditer(r'\[@(\w+)\]|\[\^(\w+)\]', txt):
    if m.group(1) and m.group(1) not in ro: ro.append(m.group(1))
    if m.group(2) and m.group(2) not in fo: fo.append(m.group(2))
miss = [k for k in ro if k not in rf] + [k for k in fo if k not in fn]
unused = [k for k in rf if k not in ro] + [k for k in fn if k not in fo]
txt = re.sub(r'\[@(\w+)\]', lambda m: f'[{ro.index(m.group(1)) + 1}]', txt)
txt = re.sub(r'\[(\d+)\]\[(\d+)\]', r'[\1, \2]', txt)
txt = re.sub(r'\[\^(\w+)\]', lambda m: f'[^{fo.index(m.group(1)) + 1}]', txt)
open(out, 'w', encoding='utf-8').write(txt + '\n' + '\n'.join(f'@fn {i+1} {fn[k]}' for i, k in enumerate(fo)) + '\n'
    + '\n'.join(f'@ref {i+1} {rf[k]}' for i, k in enumerate(ro)) + '\n')
print('refs', len(ro), 'footnotes', len(fo), 'missing', miss, 'unused', unused, 'emdash', txt.count('—'), 'middot', txt.count('·'))
