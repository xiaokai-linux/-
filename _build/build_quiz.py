# -*- coding: utf-8 -*-
"""生成《线性代数期末练习与自测》单文件 HTML。"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import OUT_QUIZ, katex_css, katex_js, math_init, page, write
from quizdata import QUIZ

BODY = r"""
<header class="topbar">
  <div class="brand"><span class="seal">测</span>线性代数 · 期末自测 <small>56 QUESTIONS</small></div>
  <div class="top-actions">
    <a class="tbtn ghost" href="01_线性代数知识总结与思维导图.html">← <span>知识总结</span></a>
    <a class="tbtn ghost" href="01_线性代数知识总结与思维导图.html#map">🧭 <span>导图</span></a>
    <a class="tbtn ghost" href="03_线性代数考前60分钟速览.html">⚡ <span>速览</span></a>
    <button class="tbtn" id="themeBtn">☾ <span>深色</span></button>
    <button class="tbtn" onclick="window.print()">🖨 <span>打印</span></button>
  </div>
</header>

<main class="wrap">
  <section class="hero">
    <div class="eyebrow">Final Self-Test · 大一上 · 期末复习</div>
    <h1>期末自测 <em>56</em> 题</h1>
    <p class="sub">从基础判定到综合证明，按章分层，做完就知道该补哪里。</p>
    <p class="lead">
      建议先合上笔记，限时 120 分钟完成；选择/填空控制在 40 分钟内，计算与证明留足时间。
      每道题都可以单独查看解析并标记“已掌握 / 待复习”，进度会自动保存在本机浏览器。
    </p>
    <div class="hero-meta">
      <span class="chip red">8 行列式</span>
      <span class="chip">10 矩阵</span>
      <span class="chip">12 方程组</span>
      <span class="chip">10 特征值</span>
      <span class="chip">8 二次型</span>
      <span class="chip">8 综合</span>
    </div>
    <div class="hero-actions">
      <button class="bigbtn red" id="startBtn">开始做题</button>
      <button class="bigbtn ghost" id="randomBtn">随机抽 10 题</button>
      <button class="bigbtn ghost" id="resetBtn">重置进度</button>
    </div>
  </section>

  <section class="dash" id="dash">
    <div class="ring-wrap">
      <div class="ring" id="ring"><div class="ring-inner"><b id="pct">0%</b><span>已掌握</span></div></div>
      <div class="dash-info">
        <h3>复习进度</h3>
        <p id="dashSub">已完成 0 / 56 题</p>
        <div class="counts">
          <span><i style="background:var(--green)"></i>已掌握 <b id="cMaster">0</b></span>
          <span><i style="background:var(--red)"></i>待复习 <b id="cReview">0</b></span>
          <span><i style="background:var(--line-2)"></i>未标记 <b id="cTodo">56</b></span>
        </div>
      </div>
    </div>
    <div class="timer">
      <div class="lbl">模拟考试 · 120 MIN</div>
      <span class="clock" id="clock">120:00</span>
      <button class="tbtn" id="timerToggle">开始</button>
      <button class="tbtn" id="timerReset">重置</button>
    </div>
  </section>

  <section class="filterbar" id="filterbar">
    <div class="frow">
      <span class="flabel">章节</span>
      <button class="fchip on" data-f="ch" data-v="all">全部</button>
      <button class="fchip" data-f="ch" data-v="1">第1章</button>
      <button class="fchip" data-f="ch" data-v="2">第2章</button>
      <button class="fchip" data-f="ch" data-v="3">第3章</button>
      <button class="fchip" data-f="ch" data-v="4">第4章</button>
      <button class="fchip" data-f="ch" data-v="5">第5章</button>
      <button class="fchip" data-f="ch" data-v="6">综合</button>
    </div>
    <div class="frow">
      <span class="flabel">难度</span>
      <button class="fchip on" data-f="level" data-v="all">全部</button>
      <button class="fchip" data-f="level" data-v="基础">基础</button>
      <button class="fchip" data-f="level" data-v="提高">提高</button>
      <button class="fchip" data-f="level" data-v="综合">综合</button>
      <span class="flabel" style="margin-left:10px">状态</span>
      <button class="fchip on" data-f="status" data-v="all">全部</button>
      <button class="fchip" data-f="status" data-v="todo">未掌握</button>
      <button class="fchip" data-f="status" data-v="review">待复习</button>
      <button class="fchip" data-f="status" data-v="mastered">已掌握</button>
      <div class="fsearch">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
        <input id="qSearch" type="search" placeholder="搜索题目 / 考点" autocomplete="off">
      </div>
      <span class="fcount" id="fcount"></span>
    </div>
    <div class="banner" id="randomBanner">
      <span id="randomText">随机抽题模式</span>
      <button class="tbtn" id="randomRestore">恢复全部题目</button>
    </div>
  </section>

  <div class="quiz-list" id="quizList"></div>

  <footer class="footer">
    <div>线性代数 · 期末自测 56 题 · 解析均为手写推导，建议先独立完成再对照</div>
    <div><a href="01_线性代数知识总结与思维导图.html">回到知识总结与思维导图 →</a></div>
  </footer>
</main>
<div id="toast"></div>
"""

SCRIPT = r"""
const QUIZ = __QUIZ__;
const CH_META = {
  1:{name:'第1章 行列式', color:'#9e3630'},
  2:{name:'第2章 矩阵', color:'#2f5a7d'},
  3:{name:'第3章 方程组', color:'#3d684d'},
  4:{name:'第4章 特征值', color:'#6f4d7c'},
  5:{name:'第5章 二次型', color:'#a1762b'},
  6:{name:'综合', color:'#4b5563'}
};
const KEY = 'la-quiz-progress-v1';
const byId = Object.fromEntries(QUIZ.map(q=>[q.id,q]));
let store = loadStore();
let randomIds = null;
let filter = {ch:'all', level:'all', status:'all', text:''};
const list = document.getElementById('quizList');

function loadStore(){
  try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch(e){ return {}; }
}
function saveStore(){
  try { localStorage.setItem(KEY, JSON.stringify(store)); } catch(e){}
}
function toast(msg){
  const t=document.getElementById('toast');
  if(!t) return;
  t.textContent=msg; t.classList.add('show');
  clearTimeout(window.__toastT);
  window.__toastT=setTimeout(()=>t.classList.remove('show'),1800);
}
function esc(s){ return s; }

function stateOf(q){
  const st = store[q.id] || {};
  return {
    choice: st.choice || '',
    revealed: !!st.revealed,
    status: st.status || ''
  };
}
function statusLabel(s){
  if(s==='mastered') return '✓ 已掌握';
  if(s==='review') return '⚑ 待复习';
  return '○ 未标记';
}

function cardHTML(q, idx){
  const st=stateOf(q);
  const meta=CH_META[q.ch] || CH_META[6];
  const cls=['q-card'];
  if(st.status==='mastered') cls.push('mastered');
  if(st.status==='review') cls.push('review');
  const opts = q.options && q.options.length ? `<div class="q-options">${q.options.map((o,i)=>{
    const L=String.fromCharCode(65+i);
    const oc=['opt'];
    if(st.choice===L) oc.push('selected');
    if(st.revealed){
      if(q.answer===L) oc.push('correct');
      else if(st.choice===L) oc.push('wrong');
    }
    return `<button class="${oc.join(' ')}" data-opt="${L}"><span class="letter">${L}</span><span>${o}</span></button>`;
  }).join('')}</div>` : '';
  const sol = `<div class="q-sol ${st.revealed?'show':''}">
      <div class="sol-ans"><b>答案</b><span>${q.answer}</span></div>
      <div class="sol-body">${q.sol}</div>
    </div>`;
  return `<article class="${cls.join(' ')}" id="${q.id}" data-id="${q.id}" style="--qc:${meta.color}">
    <div class="q-head">
      <div class="q-no">${String(idx+1).padStart(2,'0')}</div>
      <div class="q-meta">
        <span class="badge ch">${meta.name}</span>
        <span class="badge">${q.type}</span>
        <span class="badge lv">${q.level}</span>
        <span class="badge topic">${q.topic}</span>
      </div>
      <div class="q-state ${st.status}">${statusLabel(st.status)}</div>
    </div>
    <div class="q-body">${q.q}</div>
    ${opts}
    <div class="q-actions">
      <button class="act reveal" data-act="reveal">${st.revealed?'收起解析':'查看答案与解析'}</button>
      <button class="act good ${st.status==='mastered'?'on':''}" data-act="mastered">✓ 已掌握</button>
      <button class="act bad ${st.status==='review'?'on':''}" data-act="review">⚑ 待复习</button>
    </div>
    ${sol}
  </article>`;
}

function matches(q){
  if(filter.ch!=='all' && String(q.ch)!==filter.ch) return false;
  if(filter.level!=='all' && q.level!==filter.level) return false;
  const st=stateOf(q);
  if(filter.status==='mastered' && st.status!=='mastered') return false;
  if(filter.status==='review' && st.status!=='review') return false;
  if(filter.status==='todo' && st.status==='mastered') return false;
  if(randomIds && !randomIds.has(q.id)) return false;
  if(filter.text){
    const hay=(q.q+' '+q.topic+' '+q.sol).toLowerCase();
    if(!hay.includes(filter.text)) return false;
  }
  return true;
}

function render(){
  const shown=QUIZ.map((q,i)=>({q,i})).filter(x=>matches(x.q));
  document.getElementById('fcount').textContent = `当前显示 ${shown.length} / ${QUIZ.length} 题`;
  if(!shown.length){
    list.innerHTML = '<div class="empty">没有匹配的题目。试试清空筛选条件，或点击“恢复全部题目”。</div>';
  } else {
    list.innerHTML = shown.map(x=>cardHTML(x.q,x.i)).join('');
  }
  if(window.__renderMath) window.__renderMath(list);
  updateStats();
}

function updateStats(){
  const total=QUIZ.length;
  let mastered=0, review=0;
  QUIZ.forEach(q=>{
    const s=stateOf(q).status;
    if(s==='mastered') mastered++;
    else if(s==='review') review++;
  });
  const todo=total-mastered-review;
  const pct=Math.round(mastered/total*100);
  document.getElementById('pct').textContent=pct+'%';
  document.getElementById('dashSub').textContent=`已完成 ${mastered+review} / ${total} 题`;
  document.getElementById('cMaster').textContent=mastered;
  document.getElementById('cReview').textContent=review;
  document.getElementById('cTodo').textContent=todo;
  document.getElementById('ring').style.background =
    `conic-gradient(var(--green) 0 ${pct}%, var(--line) ${pct}% 100%)`;
}

list.addEventListener('click', e=>{
  const card=e.target.closest('.q-card');
  if(!card) return;
  const id=card.dataset.id, q=byId[id];
  if(!q) return;
  const opt=e.target.closest('.opt');
  if(opt){
    const st=store[id]||{};
    const L=opt.dataset.opt;
    st.choice = (st.choice===L) ? '' : L;
    store[id]=st; saveStore(); render();
    return;
  }
  const act=e.target.closest('[data-act]');
  if(!act) return;
  const st=store[id]||{};
  const a=act.dataset.act;
  if(a==='reveal'){ st.revealed=!st.revealed; }
  if(a==='mastered'){ st.status = st.status==='mastered' ? '' : 'mastered'; }
  if(a==='review'){ st.status = st.status==='review' ? '' : 'review'; }
  store[id]=st; saveStore(); render();
});

document.querySelectorAll('.fchip').forEach(b=>b.addEventListener('click', ()=>{
  const f=b.dataset.f, v=b.dataset.v;
  filter[f]=v;
  document.querySelectorAll(`.fchip[data-f="${f}"]`).forEach(x=>x.classList.toggle('on', x===b));
  render();
}));

let searchTimer;
document.getElementById('qSearch').addEventListener('input', e=>{
  clearTimeout(searchTimer);
  searchTimer=setTimeout(()=>{ filter.text=e.target.value.trim().toLowerCase(); render(); },160);
});

document.getElementById('startBtn').addEventListener('click', ()=>{
  document.getElementById('filterbar').scrollIntoView({behavior:'smooth', block:'start'});
});
document.getElementById('randomBtn').addEventListener('click', randomTen);
document.getElementById('randomRestore').addEventListener('click', ()=>{
  randomIds=null;
  document.getElementById('randomBanner').classList.remove('show');
  render();
});
document.getElementById('resetBtn').addEventListener('click', ()=>{
  if(!confirm('确定清空所有作答、解析展开状态和掌握标记吗？此操作不可撤销。')) return;
  store={}; saveStore(); randomIds=null;
  document.getElementById('randomBanner').classList.remove('show');
  render(); toast('进度已重置');
});

function randomTen(){
  const ids=QUIZ.map(q=>q.id);
  for(let i=ids.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [ids[i],ids[j]]=[ids[j],ids[i]]; }
  randomIds=new Set(ids.slice(0,10));
  filter={ch:'all',level:'all',status:'all',text:''};
  document.querySelectorAll('.fchip').forEach(b=>b.classList.toggle('on', b.dataset.v==='all'));
  document.getElementById('qSearch').value='';
  document.getElementById('randomText').textContent=`随机抽题：10 题（本次抽到 ${[...randomIds].length} 题，可重复抽取）`;
  document.getElementById('randomBanner').classList.add('show');
  render();
  document.getElementById('filterbar').scrollIntoView({behavior:'smooth', block:'start'});
}

/* 计时器 */
const TOTAL=120*60;
let remain=TOTAL, timer=null;
function fmt(s){ const m=Math.floor(s/60), sec=s%60; return `${String(m).padStart(2,'0')}:${String(sec).padStart(2,'0')}`; }
function paintClock(){
  const c=document.getElementById('clock');
  c.textContent=fmt(Math.max(0,remain));
  c.classList.toggle('low', remain<=10*60);
}
function tick(){
  remain--;
  paintClock();
  if(remain<=0){
    clearInterval(timer); timer=null;
    document.getElementById('timerToggle').textContent='重新计时';
    toast('时间到：请停笔并检查答题卡');
  }
}
document.getElementById('timerToggle').addEventListener('click', ()=>{
  if(timer){ clearInterval(timer); timer=null; document.getElementById('timerToggle').textContent='继续'; return; }
  if(remain<=0) remain=TOTAL;
  timer=setInterval(tick,1000);
  document.getElementById('timerToggle').textContent='暂停';
  toast('计时开始：120 分钟');
});
document.getElementById('timerReset').addEventListener('click', ()=>{
  if(timer){ clearInterval(timer); timer=null; }
  remain=TOTAL; paintClock();
  document.getElementById('timerToggle').textContent='开始';
});
paintClock();

/* 主题 */
const THEME_KEY='la-theme';
let savedTheme=null;
try { savedTheme=localStorage.getItem(THEME_KEY); } catch(e) {}
if(savedTheme) document.documentElement.setAttribute('data-theme',savedTheme);
const themeBtn=document.getElementById('themeBtn');
function syncTheme(){
  const dark=document.documentElement.getAttribute('data-theme')==='dark';
  themeBtn.innerHTML = dark ? '☀ <span>浅色</span>' : '☾ <span>深色</span>';
}
syncTheme();
themeBtn.addEventListener('click',()=>{
  const dark=document.documentElement.getAttribute('data-theme')==='dark';
  document.documentElement.setAttribute('data-theme', dark?'light':'dark');
  try { localStorage.setItem(THEME_KEY, dark?'light':'dark'); } catch(e) {}
  syncTheme();
});

render();

if(location.search.includes('debug')){
  setTimeout(()=>{
    const r=el=>{ const b=el.getBoundingClientRect(); return {x:Math.round(b.x),y:Math.round(b.y),w:Math.round(b.width),h:Math.round(b.height)}; };
    const wide=[...document.querySelectorAll('body *')].filter(el=>{
      const b=el.getBoundingClientRect(), cs=getComputedStyle(el);
      return cs.position!=='fixed' && b.right>innerWidth+2 && b.width>0;
    }).slice(0,15).map(el=>({tag:el.tagName, cls:el.className||'', right:Math.round(el.getBoundingClientRect().right), w:Math.round(el.getBoundingClientRect().width)}));
    const info={
      viewport:[innerWidth,innerHeight],
      doc:[document.documentElement.scrollWidth, document.documentElement.scrollHeight],
      cards:document.querySelectorAll('.q-card').length,
      math:document.querySelectorAll('.katex').length,
      mathError:document.querySelectorAll('.katex-error').length,
      first:r(document.querySelector('.q-card')),
      body:r(document.querySelector('.q-body')),
      options:document.querySelectorAll('.opt').length,
      optCols:getComputedStyle(document.querySelector('.q-options')).gridTemplateColumns,
      font:getComputedStyle(document.body).fontFamily,
      storeKeys:Object.keys(store).length,
      wide
    };
    const pre=document.createElement('pre'); pre.id='__debug'; pre.textContent=JSON.stringify(info); document.body.appendChild(pre);
  }, 1600);
}
"""


def build() -> None:
    css = katex_css() + "\n" + (Path(__file__).with_name("quiz.css")).read_text(encoding="utf-8")
    script = katex_js() + "\n" + math_init() + "\n" + SCRIPT.replace("__QUIZ__", json.dumps(QUIZ, ensure_ascii=False))
    html = page("线性代数 · 期末自测 56 题｜分级练习与详解", css, BODY, script, extra_class="quiz-page")
    write(OUT_QUIZ, html)


if __name__ == "__main__":
    build()