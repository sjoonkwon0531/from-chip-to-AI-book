// ch 원고 소스(내부 마크업) -> docx. 사용: node build.js src.txt out.docx figdir eqdir
const fs = require('fs');
const path = require('path');
const { Document, Packer, Paragraph, TextRun, AlignmentType, BorderStyle, ShadingType, Footer,
        PageNumber, ImageRun, Table, TableRow, TableCell, WidthType, FootnoteReferenceRun,
        HeadingLevel } = require('docx');
const { imageSize } = (() => { try { return require('image-size'); } catch (e) { return {}; } })();

const [,, src, out, figdir, eqdir] = process.argv;
const FONT = 'KoPub돋움체 Medium';
const PX_PER_MM = 96 / 25.4;
const TEXT_W = 11906 - 2 * 1440;   // DXA, A4 1인치 여백

function pngSize(p) {
  const b = fs.readFileSync(p);
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
}

// 인라인: **굵게**, [^n] 각주
function runs(text, opt = {}) {
  const outR = [];
  const re = /(\*\*[^*]+\*\*|\[\^\d+\])/g;
  let last = 0, m;
  while ((m = re.exec(text)) !== null) {
    if (m.index > last) outR.push(...sub(text.slice(last, m.index), opt));
    const t = m[0];
    if (t.startsWith('**')) outR.push(new TextRun({ text: t.slice(2, -2), font: FONT, ...opt, bold: true }));
    else outR.push(new FootnoteReferenceRun(parseInt(t.match(/\d+/)[0])));
    last = re.lastIndex;
  }
  if (last < text.length) outR.push(...sub(text.slice(last), opt));
  // 아래첨자: z_i, d_k, C_inf, P_peak, B_mem, M_KV, n_layer ...
  const out2 = [];
  for (const r of outR) {
    const txt = r._sjText;
    out2.push(r);
  }
  return outR;
}
function sub(text, opt = {}) {
  const parts = [];
  const re = /([A-Za-zα-ωΑ-Ω])_([A-Za-z0-9]+)/g;
  let last = 0, m;
  while ((m = re.exec(text)) !== null) {
    if (m.index > last) parts.push(new TextRun({ text: text.slice(last, m.index), font: FONT, ...opt }));
    parts.push(new TextRun({ text: m[1], font: FONT, ...opt, italics: true }));
    parts.push(new TextRun({ text: m[2], font: FONT, ...opt, subScript: true }));
    last = re.lastIndex;
  }
  if (last < text.length) parts.push(new TextRun({ text: text.slice(last), font: FONT, ...opt }));
  return parts;
}

const BODY = { size: 22 };
const BODY_SP = { line: 276, before: 0, after: 120 };

function eqPara(id) {
  const p = path.join(eqdir, `eq${id}.png`);
  const { w, h } = pngSize(p);
  const wpx = 150 * PX_PER_MM;          // 그린 폭 150 mm
  return new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 60, after: 60 },
    children: [new ImageRun({ type: 'png', data: fs.readFileSync(p),
      transformation: { width: Math.round(wpx), height: Math.round(wpx * h / w) } })] });
}

let TEX = null;
function texPara(id) {
  if (TEX === null) { const p = path.join(eqdir, 'tex.json'); TEX = fs.existsSync(p) ? JSON.parse(fs.readFileSync(p, 'utf8')) : {}; }
  const t = TEX[id];
  if (!t) return null;
  return new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 0, after: 120 },
    children: [new TextRun({ text: `TeX (${id}): ${t}`, font: 'Consolas', size: 16, color: '595959' })] });
}

function figParas(file, num, caption) {
  const p = path.join(figdir, file);
  const { w, h } = pngSize(p);
  const wpx = 120 * PX_PER_MM;          // 최종 인쇄 폭 120 mm
  return [
    new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 200, after: 80 },
      children: [new ImageRun({ type: 'png', data: fs.readFileSync(p),
        transformation: { width: Math.round(wpx), height: Math.round(wpx * h / w) } })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { line: 252, after: 240 },
      children: [new TextRun({ text: `Figure ${num}. `, bold: true, font: FONT, size: 20 }),
                 ...runs(caption, { size: 20 })] }),
  ];
}

const BLACK2 = { style: BorderStyle.SINGLE, size: 16, color: '000000' };   // 2 pt
function boxTable(kind, num, title, lines) {
  const kids = [new Paragraph({ spacing: { after: 100 }, keepNext: true,
    children: [new TextRun({ text: `Box ${num}  `, bold: true, font: FONT, size: 22 }),
               new TextRun({ text: `[${kind}] `, bold: true, font: FONT, size: 22 }),
               ...runs(title, { size: 22, bold: true })] })];
  for (const l of lines) {
    if (l.startsWith('@eq ')) { const id = l.slice(4).trim(); kids.push(eqPara(id)); const tp = texPara(id); if (tp) kids.push(tp); continue; }
    const bullet = l.startsWith('- ');
    const t = bullet ? l.slice(2) : l;
    kids.push(new Paragraph({ alignment: AlignmentType.JUSTIFIED,
      spacing: { line: 264, after: bullet ? 40 : 100 },
      indent: bullet ? { left: 280, hanging: 200 } : undefined,
      children: runs((bullet ? '• ' : '') + t, { size: 20 }) }));
  }
  return new Table({
    width: { size: TEXT_W, type: WidthType.DXA }, columnWidths: [TEXT_W],
    borders: { top: BLACK2, bottom: BLACK2, left: BLACK2, right: BLACK2,
               insideHorizontal: BLACK2, insideVertical: BLACK2 },
    rows: [new TableRow({ cantSplit: false, children: [new TableCell({
      width: { size: TEXT_W, type: WidthType.DXA },
      shading: { type: ShadingType.CLEAR, color: 'auto', fill: 'EDEDED' },
      margins: { top: 160, bottom: 120, left: 200, right: 200 },
      borders: { top: BLACK2, bottom: BLACK2, left: BLACK2, right: BLACK2 },
      children: kids })] })],
  });
}

let srcText = fs.readFileSync(src, 'utf8');
// 각주를 본문 등장 순서대로 1, 2, 3 ... 으로 다시 번호 매김
{
  const mainPart = srcText.split(/\n@fn /)[0];
  const order = [];
  for (const m of mainPart.matchAll(/\[\^(\d+)\]/g)) if (!order.includes(m[1])) order.push(m[1]);
  const map = {}; order.forEach((o, i) => { map[o] = String(i + 1); });
  srcText = srcText.replace(/\[\^(\d+)\]/g, (m, n) => `[^§${map[n] || n}]`)
                   .replace(/^@fn (\d+) /gm, (m, n) => `@fn §${map[n] || n} `)
                   .replace(/§/g, '');
}
const lines = srcText.split(/\r?\n/);
const body = [], footnotes = {}, refs = [];
let boxNo = 0, chap = '1';
for (let i = 0; i < lines.length; i++) {
  const line = lines[i].trimEnd();
  if (!line.trim()) continue;
  let m;
  if ((m = line.match(/^#T (.*)/))) {
    chap = (m[1].match(/(\d+)장/) || m[1].match(/Chapter (\d+)/) || [, '1'])[1];
    body.push(new Paragraph({ heading: HeadingLevel.HEADING_1, spacing: { after: 160 },
      children: [new TextRun({ text: m[1], bold: true, font: FONT, size: 28 })] }));
  } else if ((m = line.match(/^#Q (.*)/))) {
    body.push(new Paragraph({ spacing: { after: 320 }, alignment: AlignmentType.JUSTIFIED,
      children: runs(m[1], { size: 22, italics: false, color: '404040' }) }));
  } else if ((m = line.match(/^## (.*)/))) {
    body.push(new Paragraph({ heading: HeadingLevel.HEADING_2, keepNext: true, spacing: { before: 360, after: 160 },
      children: [new TextRun({ text: m[1], bold: true, font: FONT, size: 24 })] }));
  } else if ((m = line.match(/^### (.*)/))) {
    body.push(new Paragraph({ heading: HeadingLevel.HEADING_3, keepNext: true, spacing: { before: 240, after: 100 },
      children: [new TextRun({ text: m[1], bold: true, font: FONT, size: 22 })] }));
  } else if ((m = line.match(/^@box ([^|]+)\|(.*)/))) {
    const buf = [];
    while (!lines[++i].startsWith('@endbox')) if (lines[i].trim()) buf.push(lines[i].trimEnd());
    boxNo++;
    body.push(new Paragraph({ spacing: { after: 0 }, children: [] }));
    body.push(boxTable(m[1], `${chap}.${boxNo}`, m[2], buf));
    body.push(new Paragraph({ spacing: { after: 120 }, children: [] }));
  } else if ((m = line.match(/^@table ([^|]+)\|(.*)/))) {
    const rows = [];
    while (!lines[++i].startsWith('@endtable')) if (lines[i].trim()) rows.push(lines[i].split('|').map(s => s.trim()));
    body.push(new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 200, after: 80, line: 252 },
      children: [new TextRun({ text: `Table ${m[1]}. `, bold: true, font: FONT, size: 20 }), ...runs(m[2], { size: 20 })] }));
    const ncol = rows[0].length;
    const cw = Math.floor(TEXT_W / ncol);
    const THIN = { style: BorderStyle.SINGLE, size: 4, color: '000000' };
    body.push(new Table({ width: { size: cw * ncol, type: WidthType.DXA }, columnWidths: Array(ncol).fill(cw),
      borders: { top: THIN, bottom: THIN, left: THIN, right: THIN, insideHorizontal: THIN, insideVertical: THIN },
      rows: rows.map((r, ri) => new TableRow({ tableHeader: ri === 0, cantSplit: true, children: r.map(c => new TableCell({
        width: { size: cw, type: WidthType.DXA },
        shading: ri === 0 ? { type: ShadingType.CLEAR, color: 'auto', fill: 'D9D9D9' } : undefined,
        margins: { top: 40, bottom: 40, left: 80, right: 80 },
        children: [new Paragraph({ alignment: AlignmentType.CENTER, spacing: { line: 240, after: 0 },
          children: runs(c, { size: 19, bold: ri === 0 }) })] })) })) }));
    body.push(new Paragraph({ spacing: { after: 160 }, children: [] }));
  } else if ((m = line.match(/^@fig ([^|]+)\|([^|]+)\|(.*)/))) {
    body.push(...figParas(m[1], m[2], m[3]));
  } else if ((m = line.match(/^@eq (.*)/))) {
    body.push(eqPara(m[1].trim())); { const tp = texPara(m[1].trim()); if (tp) body.push(tp); }
  } else if ((m = line.match(/^@red (.*)/))) {
    body.push(new Paragraph({ spacing: BODY_SP, children: [new TextRun({ text: m[1], font: FONT, size: 20, color: 'C00000' })] }));
  } else if ((m = line.match(/^@fn (\d+) (.*)/))) {
    footnotes[m[1]] = { children: [new Paragraph({ alignment: AlignmentType.JUSTIFIED,
      children: [new TextRun({ text: m[2], font: FONT, size: 18 })] })] };
  } else if ((m = line.match(/^@ref (\d+) (.*)/))) {
    refs.push([m[1], m[2]]);
  } else {
    body.push(new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: BODY_SP, children: runs(line, BODY) }));
  }
}
if (refs.length) {
  body.push(new Paragraph({ heading: HeadingLevel.HEADING_2, keepNext: true, spacing: { before: 480, after: 160 },
    children: [new TextRun({ text: 'References', bold: true, font: FONT, size: 24 })] }));
  for (const [n, t] of refs)
    body.push(new Paragraph({ alignment: AlignmentType.LEFT, spacing: { line: 252, after: 80 },
      indent: { left: 440, hanging: 440 },
      children: [new TextRun({ text: `[${n}]\t`, font: FONT, size: 20 }), new TextRun({ text: t, font: FONT, size: 20 })],
      tabStops: [{ type: 'left', position: 440 }] }));
}

const hd = (size) => ({ run: { font: FONT, size, bold: true, color: '000000' },
  paragraph: { spacing: { before: 240, after: 120 }, keepNext: true } });
const doc = new Document({
  styles: {
    default: { document: { run: { font: FONT, size: 22 } },
               heading1: hd(28), heading2: hd(24), heading3: hd(22) },
  },
  footnotes,
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER,
      children: [new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 18 })] })] }) },
    children: body,
  }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(out, b); console.log('wrote', out, 'boxes', boxNo); });
