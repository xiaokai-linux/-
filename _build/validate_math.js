const fs = require('fs');
const path = require('path');
const katex = require('./assets/katex/katex.min.js');

const macros = {
  '\\rank': '\\operatorname{rank}',
  '\\tr': '\\operatorname{tr}',
  '\\diag': '\\operatorname{diag}',
  '\\T': '^{\\mathrm{T}}',
  '\\R': '\\mathbb{R}',
  '\\C': '\\mathbb{C}',
  '\\N': '\\mathbb{N}',
  '\\dd': '\\mathrm{d}'
};

const files = process.argv.slice(2);
for (const f of files) {
  const raw = fs.readFileSync(f, 'utf8');
  const formulas = [];
  const extraErrors = [];

  // 02 的题目在 <script> 的 const QUIZ 中，单独解析
  const quizMatch = raw.match(/const QUIZ = (\[[\s\S]*?\]);\s*\n/);
  if (quizMatch) {
    let quiz;
    try {
      quiz = JSON.parse(quizMatch[1]);
    } catch (e) {
      console.log('\n' + path.basename(f));
      console.log('  QUIZ JSON parse error:', e.message);
      continue;
    }
    for (const q of quiz) {
      if (!q.id || !q.answer || !q.sol) extraErrors.push(`${q.id || '?'} 缺少 id/answer/sol`);
      if (q.type === '选择') {
        if (!Array.isArray(q.options) || q.options.length < 2) extraErrors.push(`${q.id} 选项不足`);
        else if (!'ABCDEF'.slice(0, q.options.length).includes(q.answer)) extraErrors.push(`${q.id} 答案字母越界`);
      }
      formulas.push({tex: q.q || '', display: false});
      formulas.push({tex: q.sol || '', display: false});
      (q.options || []).forEach(o => formulas.push({tex: o, display: false}));
    }
  } else {
    const html = raw.split('<script')[0];
    const re = /\$\$([\s\S]*?)\$\$|\$([^$\n]*?)\$/g;
    let m;
    while ((m = re.exec(html)) !== null) {
      const display = m[1] !== undefined;
      let tex = (display ? m[1] : m[2]).trim();
      if (!tex) continue;
      if (/<\/?(span|div|td|tr|table|p|strong|em|br)\b/.test(tex)) continue;
      formulas.push({tex, display});
    }
  }

  let total = 0, errors = [];
  const seen = new Set();
  for (const {tex, display} of formulas) {
    if (!tex) continue;
    // 一条字符串里可能混有多个 $...$，拆开逐条校验
    const parts = tex.match(/\$\$[\s\S]*?\$\$|\$[^$]*\$/g) || [];
    const list = parts.length ? parts : [tex];
    for (const p of list) {
      let body = p;
      let disp = display;
      if (p.startsWith('$$')) { body = p.slice(2, -2); disp = true; }
      else if (p.startsWith('$')) { body = p.slice(1, -1); }
      body = body.trim();
      if (!body || /<\/?(span|div|td|tr|table|p|strong|em|br)\b/.test(body)) continue;
      const key = (disp ? 'D:' : 'I:') + body;
      if (seen.has(key)) continue;
      seen.add(key);
      total++;
      try {
        katex.renderToString(body, {throwOnError: true, displayMode: disp, strict: 'ignore', macros});
      } catch (e) {
        errors.push({tex: body.slice(0, 120), msg: String(e.message).slice(0, 160)});
      }
    }
  }

  console.log('\n' + path.basename(f));
  console.log('  formulas:', total, ' errors:', errors.length, ' dataErrors:', extraErrors.length);
  errors.slice(0, 12).forEach(e => console.log('  -', JSON.stringify(e.tex), '=>', e.msg));
  extraErrors.slice(0, 12).forEach(e => console.log('  !', e));
}