# -*- coding: utf-8 -*-
"""生成《线性代数知识总结与思维导图》单文件 HTML。"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import c0, c1, c2, c3, c4, c5, c6, c7, c8, mapdata
from common import OUT_SUMMARY, katex_css, katex_js, math_init, page, write

TOC = [
    ("mainline", "00", "导读", [
        ("guide", "怎么用这份材料"),
        ("mainline-questions", "五个核心问题"),
        ("mainline-hub", "一个枢纽：秩"),
        ("mainline-three", "三种“变简单”"),
    ]),
    ("ch1", "01", "行列式", [
        ("ch1-1", "1.1 定义与几何"),
        ("ch1-2", "1.2 八条性质"),
        ("ch1-3", "1.3 展开与伴随"),
        ("ch1-4", "1.4 特殊行列式"),
        ("ch1-5", "1.5 克拉默法则"),
        ("ch1-6", "1.6 跨章接口"),
    ]),
    ("ch2", "02", "矩阵", [
        ("ch2-1", "2.1 运算与结构"),
        ("ch2-2", "2.2 逆矩阵"),
        ("ch2-3", "2.3 初等变换"),
        ("ch2-4", "2.4 分块矩阵"),
        ("ch2-5", "2.5 矩阵的秩"),
        ("ch2-6", "2.6 矩阵方程"),
    ]),
    ("ch3", "03", "向量组与方程组", [
        ("ch3-1", "3.1 向量与表示"),
        ("ch3-2", "3.2 线性相关性"),
        ("ch3-3", "3.3 极大无关组"),
        ("ch3-4", "3.4 齐次方程组"),
        ("ch3-5", "3.5 非齐次方程组"),
        ("ch3-6", "3.6 向量空间"),
        ("ch3-7", "3.7 与特征值接口"),
    ]),
    ("ch4", "04", "特征值与对角化", [
        ("ch4-1", "4.1 定义与求法"),
        ("ch4-2", "4.2 特征值性质"),
        ("ch4-3", "4.3 相似与对角化"),
        ("ch4-4", "4.4 实对称矩阵"),
        ("ch4-5", "4.5 应用"),
    ]),
    ("ch5", "05", "二次型", [
        ("ch5-1", "5.1 定义与矩阵"),
        ("ch5-2", "5.2 化标准形"),
        ("ch5-3", "5.3 惯性定理"),
        ("ch5-4", "5.4 正定二次型"),
        ("ch5-5", "5.5 应用与几何"),
    ]),
    ("ch6", "06", "纵横贯通", [
        ("ch6-1", "6.1 一条主线"),
        ("ch6-2", "6.2 三种等价关系"),
        ("ch6-3", "6.3 五个数"),
        ("ch6-4", "6.4 可逆的 12 个刻画"),
        ("ch6-5", "6.5 秩的桥梁"),
        ("ch6-6", "6.6 公式网络"),
        ("ch6-7", "6.7 三种标准形"),
        ("ch6-8", "6.8 解题策略"),
    ]),
    ("ch7", "07", "题型与考前", [
        ("ch7-1", "7.1 计算题型"),
        ("ch7-2", "7.2 证明模板"),
        ("ch7-3", "7.3 易错 25 条"),
        ("ch7-4", "7.4 考场策略"),
        ("ch7-5", "7.5 7 天计划"),
    ]),
    ("appendix-formula", "08", "附录", [
        ("appendix-map", "两张图怎么用"),
        ("appendix-formula", "公式速查表"),
    ]),
]


def toc_html() -> str:
    parts = ['<div class="sidebar-title">Contents · 目录</div>', '<ul class="toc">']
    for sec_id, num, title, subs in TOC:
        parts.append(
            f'<li><a href="#{sec_id}" data-target="{sec_id}"><span class="num">{num}</span>{title}</a></li>'
        )
        if subs:
            parts.append('<li class="sub"><ul class="toc">')
            for sub_id, sub_title in subs:
                parts.append(
                    f'<li><a href="#{sub_id}" data-target="{sub_id}">{sub_title}</a></li>'
                )
            parts.append('</ul></li>')
        if sec_id in ("mainline", "ch3", "ch5"):
            parts.append('<li class="toc-gap"></li>')
    parts.append("</ul>")
    parts.append(
        '<div class="side-card"><b>复习建议</b>先读“知识主线”，再用两张图建立框架，最后做 56 道自测题。错题回到对应小节，不要只背公式。</div>'
    )
    return "\n".join(parts)


def overlays_html() -> str:
    return r"""
<div class="overlay" id="mapOverlay" aria-hidden="true">
  <div class="ov-head">
    <div class="ov-title"><span class="dot"></span>思维导图
      <span class="ov-sub">五章 · 188 节点 · 单击展开</span>
    </div>
    <div class="ov-tools">
      <div class="ov-search">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
        <input id="mapSearch" type="search" placeholder="搜索考点，如：秩、正定" autocomplete="off">
      </div>
      <button class="tbtn" id="mapExpand">展开全部</button>
      <button class="tbtn" id="mapCollapse">收起</button>
      <button class="tbtn" id="mapFit">适应</button>
      <button class="tbtn" id="mapZoomIn" title="放大">＋</button>
      <button class="tbtn" id="mapZoomOut" title="缩小">－</button>
      <button class="tbtn primary" onclick="closeOverlay('mapOverlay')">关闭</button>
    </div>
  </div>
  <div class="ov-body">
    <svg id="mapSvg" role="img" aria-label="线性代数思维导图">
      <defs>
        <filter id="mmShadow" x="-20%" y="-40%" width="140%" height="180%">
          <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#2a2118" flood-opacity="0.10"/>
        </filter>
      </defs>
      <g id="mapViewport"></g>
    </svg>
    <div class="ov-hint">单击节点看详情 · 单击 ＋ 展开 · 滚轮缩放 · 拖拽平移</div>
    <div class="ov-legend" id="mapLegend"></div>
    <aside class="map-panel" id="mapPanel" aria-live="polite"></aside>
  </div>
</div>

<div class="overlay" id="graphOverlay" aria-hidden="true">
  <div class="ov-head">
    <div class="ov-title"><span class="dot"></span>知识图谱
      <span class="ov-sub">悬停看关系 · 拖动节点 · 按章筛选</span>
    </div>
    <div class="ov-tools">
      <div class="graph-toolbar" id="graphFilters"></div>
      <div class="ov-search">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
        <input id="graphSearch" type="search" placeholder="搜索概念" autocomplete="off">
      </div>
      <button class="tbtn" id="graphFit">适应</button>
      <button class="tbtn" id="graphZoomIn" title="放大">＋</button>
      <button class="tbtn" id="graphZoomOut" title="缩小">－</button>
      <button class="tbtn primary" onclick="closeOverlay('graphOverlay')">关闭</button>
    </div>
  </div>
  <div class="ov-body">
    <svg id="graphSvg" role="img" aria-label="线性代数知识图谱">
      <defs>
        <filter id="gShadow" x="-40%" y="-40%" width="180%" height="180%">
          <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#2a2118" flood-opacity="0.14"/>
        </filter>
        <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
          <path d="M0,0 L10,5 L0,10 z" fill="context-stroke" opacity="0.55"/>
        </marker>
      </defs>
      <g id="graphViewport"></g>
    </svg>
    <div class="ov-hint">悬停节点高亮邻居与关系 · 拖动节点微调 · 点击查看详情</div>
    <div class="ov-legend" id="graphLegend">
      <span><i style="background:var(--red)"></i>判定</span>
      <span><i style="background:var(--blue)"></i>推出</span>
      <span><i style="background:var(--green)"></i>工具</span>
      <span><i style="background:var(--plum)"></i>等价</span>
      <span><i style="background:var(--gold)"></i>应用</span>
      <span><i style="background:var(--gold);border:1px dashed var(--gold)"></i>跨章</span>
    </div>
    <aside class="map-panel" id="graphPanel" aria-live="polite"></aside>
  </div>
</div>
"""


def map_script() -> str:
    tree_json = json.dumps(mapdata.TREE, ensure_ascii=False)
    graph_nodes = json.dumps(mapdata.GRAPH_NODES, ensure_ascii=False)
    graph_edges = json.dumps(mapdata.GRAPH_EDGES, ensure_ascii=False)
    return r"""
const TREE = __TREE__;
const GRAPH_NODES = __NODES__;
const GRAPH_EDGES = __EDGES__;

const CHAPTER_META = {
  root:  {name:'总览', color:'#b8863b'},
  ch1:   {name:'第1章 行列式', color:'#c0504d'},
  ch2:   {name:'第2章 矩阵', color:'#4f81bd'},
  ch3:   {name:'第3章 向量组与方程组', color:'#5b9b6d'},
  ch4:   {name:'第4章 特征值', color:'#8e6a9e'},
  ch5:   {name:'第5章 二次型', color:'#c9a24a'},
  ch6:   {name:'第6章 纵横贯通', color:'#6b7785'},
  ch7:   {name:'第7章 题型与考前', color:'#6b7785'},
  core:  {name:'核心枢纽', color:'#c0504d'},
  bridge:{name:'跨章桥梁', color:'#b8863b'}
};

/* ============ 通用：遮罩、Toast、主题 ============ */
function toast(msg){
  const t = document.getElementById('toast');
  if(!t) return;
  t.textContent = msg; t.classList.add('show');
  clearTimeout(window.__toastTimer);
  window.__toastTimer = setTimeout(()=>t.classList.remove('show'), 1800);
}
function openOverlay(id){
  document.querySelectorAll('.overlay.open').forEach(o=>{ if(o.id!==id) o.classList.remove('open'); });
  const ov = document.getElementById(id);
  if(!ov) return;
  ov.classList.add('open'); ov.setAttribute('aria-hidden','false');
  document.body.style.overflow = 'hidden';
  if(id==='mapOverlay'){ window.__map && window.__map.onOpen(); }
  if(id==='graphOverlay'){ window.__graph && window.__graph.onOpen(); }
}
function closeOverlay(id){
  const ov = document.getElementById(id);
  if(!ov) return;
  ov.classList.remove('open'); ov.setAttribute('aria-hidden','true');
  document.body.style.overflow = '';
}
document.addEventListener('keydown', e=>{
  if(e.key==='Escape'){ document.querySelectorAll('.overlay.open').forEach(o=>closeOverlay(o.id)); }
});

/* ============ 思维导图 ============ */
(function(){
  const NS = 'http://www.w3.org/2000/svg';
  const svg = document.getElementById('mapSvg');
  const vp = document.getElementById('mapViewport');
  const panel = document.getElementById('mapPanel');
  if(!svg || !vp) return;

  const byId = {}, parent = {};
  (function walk(n, p){
    byId[n.id] = n; parent[n.id] = p || null;
    (n.children||[]).forEach(c=>walk(c, n));
  })(TREE, null);

  const expanded = new Set(['root','ch1']);
  let selected = null, hits = new Set(), view = {x:0,y:0,w:1200,h:800};
  let nodeBox = {};

  function widthOf(n){
    if(n.id==='root') return 170;
    if(n.chapter==='root') return 190;
    if((n.children||[]).length) return 224;
    return 218;
  }
  function heightOf(n){
    if(n.id==='root') return 54;
    if(parent[n.id]===TREE) return 50;
    return 44;
  }
  function isOpen(n){ return expanded.has(n.id); }

  function layout(){
    let cursor = 0;
    nodeBox = {};
    function place(n, depth){
      const kids = (isOpen(n) && n.children && n.children.length) ? n.children : [];
      const w = widthOf(n), h = heightOf(n);
      if(!kids.length){
        n._x = depth * 300; n._y = cursor + h/2; cursor += h + 16;
      } else {
        kids.forEach(c=>place(c, depth+1));
        const first = nodeBox[kids[0].id], last = nodeBox[kids[kids.length-1].id];
        n._x = depth * 300; n._y = (first.y + last.y)/2;
      }
      n._w = w; n._h = h;
      nodeBox[n.id] = {x:n._x, y:n._y, w, h};
    }
    place(TREE, 0);
  }

  function edgePath(a, b){
    const x1 = a.x + a.w, y1 = a.y;
    const x2 = b.x, y2 = b.y;
    const dx = Math.max(36, (x2-x1)*0.48);
    return `M${x1},${y1} C${x1+dx},${y1} ${x2-dx},${y2} ${x2},${y2}`;
  }

  function render(){
    layout();
    let minX=1e9,minY=1e9,maxX=-1e9,maxY=-1e9;
    Object.values(nodeBox).forEach(b=>{
      minX=Math.min(minX,b.x); minY=Math.min(minY,b.y-b.h/2);
      maxX=Math.max(maxX,b.x+b.w); maxY=Math.max(maxY,b.y+b.h/2);
    });
    const pad = 40;
    const html = [];
    // 边
    html.push('<g class="mm-edges">');
    for(const id in nodeBox){
      const n = byId[id];
      if(!parent[id] || !nodeBox[parent[id].id]) continue;
      const p = nodeBox[parent[id].id], b = nodeBox[id];
      const color = CHAPTER_META[n.chapter]?.color || '#999';
      html.push(`<path class="mm-link" d="${edgePath(p,b)}" stroke="${color}" opacity="0.32"/>`);
    }
    html.push('</g><g class="mm-nodes">');
    for(const id in nodeBox){
      const n = byId[id], b = nodeBox[id];
      const meta = CHAPTER_META[n.chapter] || CHAPTER_META.root;
      const depth = parent[id] ? (parent[parent[id]] ? (parent[parent[id]] === TREE ? 2 : 3) : 1) : 0;
      let fill = 'var(--card)', text = 'var(--ink)', stroke = meta.color, sw = 1.2, bold = false, fs = 12.5;
      if(depth===0){ fill = meta.color; text = '#fff'; stroke = meta.color; bold = true; fs = 15; }
      else if(depth===1){ fill = meta.color; text = '#fff'; stroke = meta.color; bold = true; fs = 14; }
      else if(depth===2){ fill = meta.color + '14'; text = 'var(--ink)'; stroke = meta.color + '66'; bold = true; fs = 13; }
      else { fill = 'var(--card)'; text = 'var(--ink-2)'; stroke = meta.color + '44'; fs = 12.5; }
      const kids = n.children || [];
      const open = isOpen(n);
      const chev = kids.length ? `<g class="mm-chev" transform="translate(${b.w-15},0)">
          <circle r="9.5"></circle><text text-anchor="middle" dy="3.6">${open ? '−' : '+'}</text></g>` : '';
      const hit = hits.has(id) ? ' hit' : '';
      const sel = selected===id ? ' selected' : '';
      const sum = kids.length && !open ? `<div class="mm-count">${kids.length} 节</div>` : '';
      html.push(`<g class="mm-node${hit}${sel}" data-id="${id}" transform="translate(${b.x},${b.y})">
        <rect class="card" x="0" y="${-b.h/2}" width="${b.w}" height="${b.h}" rx="9" fill="${fill}" stroke="${stroke}" stroke-width="${sw}" filter="url(#mmShadow)"/>
        <foreignObject x="11" y="${-b.h/2}" width="${b.w-34}" height="${b.h}">
          <div xmlns="http://www.w3.org/1999/xhtml" class="mm-label" style="color:${text};font-weight:${bold?700:500};font-size:${fs}px">${n.name}${sum}</div>
        </foreignObject>${chev}
      </g>`);
    }
    html.push('</g>');
    vp.innerHTML = html.join('');

    // 绑定事件
    vp.querySelectorAll('.mm-node').forEach(g=>{
      const id = g.dataset.id;
      g.addEventListener('click', e=>{
        if(e.target.closest('.mm-chev')){
          toggle(id); e.stopPropagation(); return;
        }
        select(id);
      });
      g.addEventListener('dblclick', e=>{ e.preventDefault(); toggle(id); });
    });
    // 适应视图
    fitTo(minX-pad, minY-pad, maxX-minX+pad*2, maxY-minY+pad*2);
    updatePanel();
  }

  function toggle(id){
    const n = byId[id];
    if(!n.children || !n.children.length) return;
    if(expanded.has(id)) expanded.delete(id); else expanded.add(id);
    render();
  }
  function expandAll(){
    (function walk(n){ if(n.children && n.children.length){ expanded.add(n.id); n.children.forEach(walk); } })(TREE);
    render(); toast('已展开全部节点');
  }
  function collapseAll(){ expanded.clear(); expanded.add('root'); render(); toast('已收起到章节层'); }

  function select(id){
    selected = id;
    vp.querySelectorAll('.mm-node').forEach(g=>g.classList.toggle('selected', g.dataset.id===id));
    updatePanel();
  }

  function updatePanel(){
    if(!selected || !byId[selected]){ panel.classList.remove('open'); panel.innerHTML=''; return; }
    const n = byId[selected], meta = CHAPTER_META[n.chapter] || CHAPTER_META.root;
    const kids = n.children || [];
    const p = parent[selected];
    const rel = [];
    if(p) rel.push(`<a href="#" data-goto="${p.id}"><span>↑</span>${p.name}</a>`);
    kids.forEach(c=>rel.push(`<a href="#" data-goto="${c.id}"><span>↓</span>${c.name}</a>`));
    panel.innerHTML = `<button class="mp-close" aria-label="关闭" onclick="document.getElementById('mapPanel').classList.remove('open')">×</button>
      <div class="mp-chapter">${meta.name}</div>
      <h3 class="mp-title">${n.name}</h3>
      <div class="mp-summary">${n.summary || ''}</div>
      <div class="mp-actions">
        ${kids.length ? `<button class="tbtn" data-toggle="${n.id}">${isOpen(n)?'收起子节点':'展开子节点'}</button>` : ''}
        ${n.anchor ? `<button class="tbtn primary" data-jump="${n.anchor}">在总结中查看 →</button>` : ''}
      </div>
      ${rel.length ? `<div class="mp-rel"><h5>相邻节点</h5>${rel.join('')}</div>` : ''}`;
    panel.classList.add('open');
    if(window.__renderMath) window.__renderMath(panel);
    panel.querySelectorAll('[data-goto]').forEach(a=>a.addEventListener('click', e=>{
      e.preventDefault(); select(a.dataset.goto);
    }));
    panel.querySelectorAll('[data-toggle]').forEach(b=>b.addEventListener('click', ()=>toggle(b.dataset.toggle)));
    panel.querySelectorAll('[data-jump]').forEach(b=>b.addEventListener('click', ()=>{
      const anchor = b.dataset.jump;
      closeOverlay('mapOverlay');
      const el = document.querySelector(anchor);
      if(el) setTimeout(()=>el.scrollIntoView({behavior:'smooth', block:'start'}), 80);
    }));
  }

  function fitTo(x,y,w,h){
    if(!isFinite(x)||!isFinite(y)||!isFinite(w)||!isFinite(h)||w<=0||h<=0) return;
    const el = svg.getBoundingClientRect();
    const aspect = (el.width||1200)/(el.height||800);
    let vw = w, vh = h;
    if(vw/vh > aspect){ vh = vw/aspect; } else { vw = vh*aspect; }
    view = {x: x - (vw-w)/2, y: y - (vh-h)/2, w: vw, h: vh};
    applyView();
  }
  function applyView(){ svg.setAttribute('viewBox', `${view.x} ${view.y} ${view.w} ${view.h}`); }
  function fitAll(){
    let minX=1e9,minY=1e9,maxX=-1e9,maxY=-1e9;
    Object.values(nodeBox).forEach(b=>{
      minX=Math.min(minX,b.x); minY=Math.min(minY,b.y-b.h/2);
      maxX=Math.max(maxX,b.x+b.w); maxY=Math.max(maxY,b.y+b.h/2);
    });
    fitTo(minX-40,minY-40,maxX-minX+80,maxY-minY+80);
  }
  function zoom(factor, cx, cy){
    const rect = svg.getBoundingClientRect();
    const px = (cx===undefined? rect.width/2 : cx), py = (cy===undefined? rect.height/2 : cy);
    const wx = view.x + px/rect.width*view.w;
    const wy = view.y + py/rect.height*view.h;
    view.w *= factor; view.h *= factor;
    view.x = wx - px/rect.width*view.w;
    view.y = wy - py/rect.height*view.h;
    applyView();
  }

  // 拖拽 / 缩放
  let drag = null;
  svg.addEventListener('pointerdown', e=>{
    if(e.target.closest('.mm-node')) return;
    drag = {x:e.clientX, y:e.clientY, vx:view.x, vy:view.y};
    svg.classList.add('dragging'); svg.setPointerCapture(e.pointerId);
  });
  svg.addEventListener('pointermove', e=>{
    if(!drag) return;
    const rect = svg.getBoundingClientRect();
    view.x = drag.vx - (e.clientX-drag.x)/rect.width*view.w;
    view.y = drag.vy - (e.clientY-drag.y)/rect.height*view.h;
    applyView();
  });
  const endDrag = ()=>{ drag=null; svg.classList.remove('dragging'); };
  svg.addEventListener('pointerup', endDrag);
  svg.addEventListener('pointercancel', endDrag);
  svg.addEventListener('wheel', e=>{
    e.preventDefault();
    const rect = svg.getBoundingClientRect();
    zoom(e.deltaY>0?1.12:0.89, e.clientX-rect.left, e.clientY-rect.top);
  }, {passive:false});

  // 搜索
  const search = document.getElementById('mapSearch');
  let searchTimer;
  search && search.addEventListener('input', ()=>{
    clearTimeout(searchTimer);
    searchTimer = setTimeout(()=>{
      const q = search.value.trim().toLowerCase();
      hits.clear();
      if(q){
        for(const id in byId){
          const n = byId[id];
          if((n.name+' '+(n.summary||'')).toLowerCase().includes(q)){
            hits.add(id);
            let p = parent[id];
            while(p){ expanded.add(p.id); p = parent[p.id]; }
          }
        }
        render();
        if(hits.size){ select([...hits][0]); toast(`找到 ${hits.size} 个节点`); }
        else toast('没有找到匹配节点');
      } else { render(); }
    }, 180);
  });

  // 按钮
  document.getElementById('mapExpand')?.addEventListener('click', expandAll);
  document.getElementById('mapCollapse')?.addEventListener('click', collapseAll);
  document.getElementById('mapFit')?.addEventListener('click', fitAll);
  document.getElementById('mapZoomIn')?.addEventListener('click', ()=>zoom(0.82));
  document.getElementById('mapZoomOut')?.addEventListener('click', ()=>zoom(1.2));

  // 图例
  const legend = document.getElementById('mapLegend');
  if(legend){
    legend.innerHTML = ['ch1','ch2','ch3','ch4','ch5','ch6'].map(k=>{
      const m = CHAPTER_META[k];
      return `<span><i style="background:${m.color}"></i>${m.name.replace('第','').replace('章','')}</span>`;
    }).join('');
  }

  window.__map = {
    onOpen(){ render(); setTimeout(fitAll, 60); },
    select
  };
})();

/* ============ 知识图谱 ============ */
(function(){
  const svg = document.getElementById('graphSvg');
  const vp = document.getElementById('graphViewport');
  const panel = document.getElementById('graphPanel');
  if(!svg || !vp) return;

  const nodes = GRAPH_NODES.map(n=>({...n}));
  // 下部三章整体上移，压缩纵向跨度，让全图在 16:9 屏幕上更易读
  nodes.forEach(n=>{ if(n.y>600) n.y -= 60; });
  const byId = Object.fromEntries(nodes.map(n=>[n.id,n]));
  const edges = GRAPH_EDGES.map((e,i)=>({id:'e'+i, source:e[0], target:e[1], type:e[2], label:e[3]}));
  const edgeById = Object.fromEntries(edges.map(e=>[e.id,e]));
  const adj = {};
  nodes.forEach(n=>adj[n.id]=[]);
  edges.forEach(e=>{ adj[e.source].push(e); adj[e.target].push(e); });
  const activeChapters = new Set(['ch1','ch2','ch3','ch4','ch5','core','bridge']);
  let selected = null, hovered = null, query = '';
  let view = {x:0,y:0,w:1400,h:1100};
  let dragNode = null, dragStart = null;

  function colorOf(ch){ return (CHAPTER_META[ch]||CHAPTER_META.bridge).color; }
  function isCross(e){
    const a=byId[e.source], b=byId[e.target];
    return a.chapter!==b.chapter;
  }
  function visible(n){ return activeChapters.has(n.chapter); }

  function draw(){
    const parts = [];
    parts.push('<g class="graph-edges">');
    edges.forEach(e=>{
      const a=byId[e.source], b=byId[e.target];
      if(!a||!b) return;
      const cls = ['graph-link'];
      if(isCross(e)) cls.push('cross');
      if(hovered && (e.source===hovered||e.target===hovered)) cls.push('hot');
      if(selected && (e.source===selected||e.target===selected)) cls.push('hot');
      if(query){
        const match = (a.label+' '+b.label).toLowerCase().includes(query);
        if(!match) cls.push('dim');
      }
      if(!visible(a)||!visible(b)) cls.push('dim');
      // 轻微弧线，避免重叠
      const mx=(a.x+b.x)/2, my=(a.y+b.y)/2 - Math.min(30, Math.hypot(b.x-a.x,b.y-a.y)*0.08);
      parts.push(`<path class="${cls.join(' ')}" data-edge="${e.id}" d="M${a.x},${a.y} Q${mx},${my} ${b.x},${b.y}" marker-end="url(#arrow)"/>`);
    });
    parts.push('</g><g class="graph-edge-labels"></g><g class="graph-nodes">');
    const hot = selected;
    const neighbor = new Set();
    if(hot){ adj[hot].forEach(e=>neighbor.add(e.source===hot?e.target:e.source)); }
    nodes.forEach(n=>{
      const cls = ['graph-node'];
      if(n.chapter==='core') cls.push('core');
      if(n.size>=13 || n.chapter==='core') cls.push('hub');
      if(hot && n.id!==hot && !neighbor.has(n.id)) cls.push('dim');
      if(query && !(n.label+' '+n.desc).toLowerCase().includes(query)) cls.push('dim');
      if(!visible(n)) cls.push('dim');
      if(n.id===selected) cls.push('hot');
      const labelY = n.y + n.size + 14;
      parts.push(`<g class="${cls.join(' ')}" data-id="${n.id}" transform="translate(${n.x},${n.y})">
        <circle class="halo" r="${n.size+10}"></circle>
        <circle class="dot" r="${n.size}" fill="${colorOf(n.chapter)}" filter="url(#gShadow)"></circle>
        <text text-anchor="middle" y="${n.size+14}">${n.label}</text>
      </g>`);
    });
    parts.push('</g>');
    vp.innerHTML = parts.join('');

    // 关系标签（悬停/选中时）
    if(hot){
      const labels = [];
      adj[hot].forEach(e=>{
        if(!visible(byId[e.source])||!visible(byId[e.target])) return;
        const a=byId[e.source], b=byId[e.target];
        const mx=(a.x+b.x)/2, my=(a.y+b.y)/2 - Math.min(30, Math.hypot(b.x-a.x,b.y-a.y)*0.08) - 5;
        labels.push(`<text class="edge-label" x="${mx}" y="${my}" text-anchor="middle">${e.label}</text>`);
      });
      vp.querySelector('.graph-edge-labels').innerHTML = labels.join('');
    }

    vp.querySelectorAll('.graph-node').forEach(g=>{
      const id = g.dataset.id;
      g.addEventListener('click', e=>{ e.stopPropagation(); select(id); });
      g.addEventListener('pointerenter', ()=>{ if(hovered!==id) highlight(id); });
      g.addEventListener('pointerleave', ()=>{ if(hovered===id) highlight(null); });
      g.addEventListener('pointerdown', e=>{
        e.stopPropagation();
        const n=byId[id];
        dragNode = n; dragStart = {x:e.clientX, y:e.clientY, nx:n.x, ny:n.y};
        svg.setPointerCapture(e.pointerId);
      });
    });
    if(hovered) highlight(hovered);
  }

  // 只切换 class 与关系标签，不重建节点，避免 hover 时 DOM 被替换导致状态卡住
  function highlight(id){
    hovered = id;
    const hot = id || selected;
    const neighbor = new Set();
    if(hot){ adj[hot].forEach(e=>neighbor.add(e.source===hot?e.target:e.source)); }
    vp.querySelectorAll('.graph-node').forEach(g=>{
      const nid = g.dataset.id;
      g.classList.toggle('dim', !!hot && nid!==hot && !neighbor.has(nid));
      g.classList.toggle('hot', nid===hot);
    });
    vp.querySelectorAll('.graph-link').forEach(path=>{
      const e = edgeById[path.dataset.edge];
      if(!e) return;
      const on = !!hot && (e.source===hot || e.target===hot);
      path.classList.toggle('hot', on);
      path.classList.toggle('dim', !!hot && !on);
    });
    const labels = [];
    if(hot){
      adj[hot].forEach(e=>{
        if(!visible(byId[e.source])||!visible(byId[e.target])) return;
        const a=byId[e.source], b=byId[e.target];
        const mx=(a.x+b.x)/2, my=(a.y+b.y)/2 - Math.min(30, Math.hypot(b.x-a.x,b.y-a.y)*0.08) - 5;
        labels.push(`<text class="edge-label" x="${mx}" y="${my}" text-anchor="middle">${e.label}</text>`);
      });
    }
    const layer = vp.querySelector('.graph-edge-labels');
    if(layer) layer.innerHTML = labels.join('');
  }

  function select(id){
    selected = id;
    draw();
    const n = byId[id];
    if(!n){ panel.classList.remove('open'); return; }
    const meta = CHAPTER_META[n.chapter] || CHAPTER_META.bridge;
    const rel = adj[id].map(e=>{
      const other = byId[e.source===id?e.target:e.source];
      const dir = e.source===id ? '→' : '←';
      return `<a href="#" data-goto="${other.id}"><span>${dir}</span>${other.label} <em style="font-style:normal;color:var(--faint)">· ${e.label}</em></a>`;
    }).join('');
    panel.innerHTML = `<button class="mp-close" aria-label="关闭" onclick="document.getElementById('graphPanel').classList.remove('open')">×</button>
      <div class="mp-chapter">${meta.name}</div>
      <h3 class="mp-title">${n.label}</h3>
      <div class="mp-summary">${n.desc||''}</div>
      <div class="mp-actions">
        ${n.anchor?`<button class="tbtn primary" data-jump="${n.anchor}">在总结中查看 →</button>`:''}
      </div>
      ${rel?`<div class="mp-rel"><h5>关系（${adj[id].length}）</h5>${rel}</div>`:''}`;
    panel.classList.add('open');
    if(window.__renderMath) window.__renderMath(panel);
    panel.querySelectorAll('[data-goto]').forEach(a=>a.addEventListener('click', ev=>{
      ev.preventDefault(); select(a.dataset.goto);
    }));
    panel.querySelectorAll('[data-jump]').forEach(b=>b.addEventListener('click', ()=>{
      const anchor = b.dataset.jump;
      closeOverlay('graphOverlay');
      const el = document.querySelector(anchor);
      if(el) setTimeout(()=>el.scrollIntoView({behavior:'smooth', block:'start'}), 80);
    }));
  }

  function fit(){
    let minX=1e9,minY=1e9,maxX=-1e9,maxY=-1e9;
    nodes.forEach(n=>{
      minX=Math.min(minX,n.x-n.size-80); minY=Math.min(minY,n.y-n.size-30);
      maxX=Math.max(maxX,n.x+n.size+80); maxY=Math.max(maxY,n.y+n.size+40);
    });
    const el=svg.getBoundingClientRect();
    const aspect=(el.width||1200)/(el.height||800);
    let w=maxX-minX, h=maxY-minY;
    if(w/h>aspect) h=w/aspect; else w=h*aspect;
    view={x:(minX+maxX)/2-w/2, y:(minY+maxY)/2-h/2, w, h};
    svg.setAttribute('viewBox',`${view.x} ${view.y} ${view.w} ${view.h}`);
  }
  function applyView(){ svg.setAttribute('viewBox',`${view.x} ${view.y} ${view.w} ${view.h}`); }
  function zoom(factor){
    const cx=view.x+view.w/2, cy=view.y+view.h/2;
    view.w*=factor; view.h*=factor;
    view.x=cx-view.w/2; view.y=cy-view.h/2;
    applyView();
  }

  // 拖拽平移 / 节点拖动
  let pan=null;
  svg.addEventListener('pointerdown', e=>{
    if(e.target.closest('.graph-node')) return;
    pan={x:e.clientX,y:e.clientY,vx:view.x,vy:view.y};
    svg.classList.add('dragging'); svg.setPointerCapture(e.pointerId);
  });
  svg.addEventListener('pointermove', e=>{
    if(dragNode && dragStart){
      const rect=svg.getBoundingClientRect();
      const dx=(e.clientX-dragStart.x)/rect.width*view.w;
      const dy=(e.clientY-dragStart.y)/rect.height*view.h;
      dragNode.x=dragStart.nx+dx; dragNode.y=dragStart.ny+dy;
      draw(); return;
    }
    if(!pan) return;
    const rect=svg.getBoundingClientRect();
    view.x=pan.vx-(e.clientX-pan.x)/rect.width*view.w;
    view.y=pan.vy-(e.clientY-pan.y)/rect.height*view.h;
    applyView();
  });
  function end(){ pan=null; dragNode=null; dragStart=null; svg.classList.remove('dragging'); }
  svg.addEventListener('pointerup', end);
  svg.addEventListener('pointercancel', end);
  svg.addEventListener('wheel', e=>{
    e.preventDefault();
    const rect=svg.getBoundingClientRect();
    const px=e.clientX-rect.left, py=e.clientY-rect.top;
    const wx=view.x+px/rect.width*view.w, wy=view.y+py/rect.height*view.h;
    const f=e.deltaY>0?1.12:0.89;
    view.w*=f; view.h*=f;
    view.x=wx-px/rect.width*view.w; view.y=wy-py/rect.height*view.h;
    applyView();
  },{passive:false});

  // 筛选
  const filters = document.getElementById('graphFilters');
  if(filters){
    const items = [['ch1','行列式'],['ch2','矩阵'],['ch3','方程组'],['ch4','特征值'],['ch5','二次型'],['core','核心'],['bridge','桥梁']];
    filters.innerHTML = items.map(([k,t])=>`<button class="fchip on" data-ch="${k}">${t}</button>`).join('');
    filters.querySelectorAll('.fchip').forEach(b=>b.addEventListener('click', ()=>{
      const ch=b.dataset.ch;
      if(activeChapters.has(ch)){ activeChapters.delete(ch); b.classList.remove('on'); }
      else { activeChapters.add(ch); b.classList.add('on'); }
      draw();
    }));
  }

  // 搜索
  const search=document.getElementById('graphSearch');
  let timer;
  search && search.addEventListener('input', ()=>{
    clearTimeout(timer);
    timer=setTimeout(()=>{
      query=search.value.trim().toLowerCase();
      draw();
      if(query){
        const hit=nodes.find(n=>visible(n)&&(n.label+' '+n.desc).toLowerCase().includes(query));
        if(hit){ select(hit.id); }
      }
    },180);
  });

  document.getElementById('graphFit')?.addEventListener('click', fit);
  document.getElementById('graphZoomIn')?.addEventListener('click', ()=>zoom(0.82));
  document.getElementById('graphZoomOut')?.addEventListener('click', ()=>zoom(1.2));

  window.__graph = {
    onOpen(){ draw(); setTimeout(fit, 60); }
  };
})();

/* ============ 页面 UI ============ */
(function(){
  // 主题
  const KEY='la-theme';
  const saved=localStorage.getItem(KEY);
  if(saved) document.documentElement.setAttribute('data-theme', saved);
  const themeBtn=document.getElementById('themeBtn');
  function syncThemeIcon(){
    if(!themeBtn) return;
    const dark=document.documentElement.getAttribute('data-theme')==='dark';
    themeBtn.innerHTML = dark ? '☀ <span>浅色</span>' : '☾ <span>深色</span>';
  }
  syncThemeIcon();
  themeBtn?.addEventListener('click', ()=>{
    const dark=document.documentElement.getAttribute('data-theme')==='dark';
    document.documentElement.setAttribute('data-theme', dark?'light':'dark');
    localStorage.setItem(KEY, dark?'light':'dark');
    syncThemeIcon();
  });

  // 侧栏 / 进度 / 当前章节
  const sidebar=document.getElementById('sidebar');
  document.getElementById('menuBtn')?.addEventListener('click', ()=>sidebar.classList.toggle('open'));
  document.querySelectorAll('.toc a').forEach(a=>a.addEventListener('click', ()=>{
    if(window.innerWidth<=1080) sidebar.classList.remove('open');
  }));

  const links=[...document.querySelectorAll('.toc a[data-target]')];
  const map=new Map(links.map(a=>[a.dataset.target,a]));
  const targets=[...map.keys()].map(id=>document.getElementById(id)).filter(Boolean);
  let ticking=false;
  function onScroll(){
    const bar=document.getElementById('readingBar');
    const h=document.documentElement.scrollHeight-window.innerHeight;
    if(bar) bar.style.width=(h>0?Math.min(100,window.scrollY/h*100):0)+'%';
    const y=window.scrollY+120;
    let current=targets[0];
    for(const el of targets){ if(el.offsetTop<=y) current=el; else break; }
    if(current){
      links.forEach(a=>a.classList.toggle('active', a.dataset.target===current.id));
      const sub=map.get(current.id);
      if(sub && sub.closest('.sub')){
        const top=sub.closest('li').parentElement?.closest('li')?.querySelector(':scope > a');
        if(top) top.classList.add('active');
      }
    }
    ticking=false;
  }
  window.addEventListener('scroll', ()=>{ if(!ticking){ requestAnimationFrame(onScroll); ticking=true; } }, {passive:true});
  onScroll();

  // 返回顶部
  const top=document.getElementById('toTop');
  top?.addEventListener('click', ()=>window.scrollTo({top:0,behavior:'smooth'}));

  // 打印：展开例题
  window.addEventListener('beforeprint', ()=>{
    document.querySelectorAll('details.example').forEach(d=>{ d.dataset.wasOpen=d.open?'1':'0'; d.open=true; });
  });
  window.addEventListener('afterprint', ()=>{
    document.querySelectorAll('details.example').forEach(d=>{ if(d.dataset.wasOpen==='0') d.open=false; });
  });

  // 支持 #map / #graph 直接打开对应视图，便于分享与截图
  if(location.hash==='#map') setTimeout(()=>openOverlay('mapOverlay'), 260);
  if(location.hash==='#graph') setTimeout(()=>openOverlay('graphOverlay'), 260);

  // 仅用于构建期自检：?debug=1 时把布局指标写入 DOM
  if(location.search.includes('debug')){
    setTimeout(()=>{
      const r = el => { const b=el.getBoundingClientRect(); return {x:Math.round(b.x),y:Math.round(b.y),w:Math.round(b.width),h:Math.round(b.height)}; };
      const all = [...document.querySelectorAll('body *')];
      const overflow = all.filter(el=>{
        const cs=getComputedStyle(el);
        return cs.display!=='inline' && cs.overflowX==='visible' && el.scrollWidth>el.clientWidth+4
          && !el.closest('.table-wrap') && !el.closest('.katex-display') && !el.closest('svg');
      }).slice(0,12).map(el=>({tag:el.tagName, cls:(el.className&&el.className.baseVal!==undefined?el.className.baseVal:el.className)||'', sw:el.scrollWidth, cw:el.clientWidth}));
      const labels=[...document.querySelectorAll('.graph-node text')].map(t=>t.getBoundingClientRect());
      let overlaps=0;
      for(let i=0;i<labels.length;i++) for(let j=i+1;j<labels.length;j++){
        const a=labels[i],b=labels[j];
        const ix=Math.max(0,Math.min(a.right,b.right)-Math.max(a.left,b.left));
        const iy=Math.max(0,Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top));
        if(ix*iy>18) overlaps++;
      }
      const wide=all.filter(el=>{
        const b=el.getBoundingClientRect(), cs=getComputedStyle(el);
        return cs.position!=='fixed' && b.right>innerWidth+2 && b.width>0
          && !el.closest('svg') && !el.closest('.katex') && !el.closest('.table-wrap');
      }).sort((a,b)=>b.getBoundingClientRect().right-a.getBoundingClientRect().right).slice(0,15).map(el=>({tag:el.tagName, cls:(el.className&&el.className.baseVal!==undefined?el.className.baseVal:el.className)||'', right:Math.round(el.getBoundingClientRect().right), w:Math.round(el.getBoundingClientRect().width), parent:(el.parentElement&&el.parentElement.className)||''}));
      const tableInfo=[...document.querySelectorAll('.table-wrap')].slice(0,6).map(w=>({cw:w.clientWidth, sw:w.scrollWidth, right:Math.round(w.getBoundingClientRect().right), ox:getComputedStyle(w).overflowX}));
      const mathWide=[...document.querySelectorAll('.katex')].filter(k=>k.getBoundingClientRect().right>innerWidth+2).slice(0,8).map(k=>({text:k.textContent.slice(0,60), w:Math.round(k.getBoundingClientRect().width), right:Math.round(k.getBoundingClientRect().right), parent:(k.parentElement&&k.parentElement.className)||''}));
      const info={
        url: location.href,
        viewport:[innerWidth,innerHeight],
        doc:[document.documentElement.scrollWidth, document.documentElement.scrollHeight],
        sidebar: r(document.getElementById('sidebar')),
        main: r(document.querySelector('.main')),
        heroH1: getComputedStyle(document.querySelector('.hero h1')).fontSize,
        fonts: document.fonts.status,
        math: document.querySelectorAll('.katex').length,
        mathError: document.querySelectorAll('.katex-error').length,
        mapOpen: document.getElementById('mapOverlay').classList.contains('open'),
        mapNodes: document.querySelectorAll('.mm-node').length,
        mapViewBox: document.getElementById('mapSvg').getAttribute('viewBox'),
        graphOpen: document.getElementById('graphOverlay').classList.contains('open'),
        graphNodes: document.querySelectorAll('.graph-node').length,
        graphEdges: document.querySelectorAll('.graph-link').length,
        graphViewBox: document.getElementById('graphSvg').getAttribute('viewBox'),
        labelOverlaps: overlaps,
        wide,
        tableInfo,
        mathWide,
        overflow
      };
      const pre=document.createElement('pre'); pre.id='__debug'; pre.textContent=JSON.stringify(info); document.body.appendChild(pre);
    }, 1400);
  }
})();
""".replace("__TREE__", tree_json).replace("__NODES__", graph_nodes).replace("__EDGES__", graph_edges)


def build() -> None:
    body = f"""
<div id="readingBar"></div>
<header class="topbar">
  <div class="brand"><span class="seal">线</span>线性代数 · 期末复习 <small>2026</small></div>
  <div class="top-actions">
    <button class="tbtn" onclick="openOverlay('mapOverlay')">🧭 <span>导图</span></button>
    <button class="tbtn" onclick="openOverlay('graphOverlay')">🕸 <span>图谱</span></button>
    <a class="tbtn" href="02_线性代数期末练习与自测.html">✎ <span>刷题</span></a>
    <a class="tbtn" href="03_线性代数考前60分钟速览.html">⚡ <span>速览</span></a>
    <button class="tbtn" id="themeBtn">☾ <span>深色</span></button>
    <button class="tbtn" onclick="window.print()">🖨 <span>打印</span></button>
    <button class="tbtn menu-btn" id="menuBtn" aria-label="目录">☰</button>
  </div>
</header>
<div class="layout">
  <aside class="sidebar" id="sidebar">{toc_html()}</aside>
  <main class="main">
    {c0.HERO}
    {c0.GUIDE}
    {c0.MAINLINE}
    {c1.HTML}
    {c2.HTML}
    {c3.HTML}
    {c4.HTML}
    {c5.HTML}
    {c6.HTML}
    {c7.HTML}
    {c8.HTML}
    <footer class="footer">
      <div><b>线性代数 · 期末复习讲义</b> · 覆盖行列式、矩阵、向量组与方程组、特征值、二次型 · 适配同济版及主流教材</div>
      <div>配套练习：<a href="02_线性代数期末练习与自测.html">56 道分级自测题</a> · 建议先读主线，再做自测</div>
    </footer>
  </main>
</div>
<button id="toTop" title="回到顶部" aria-label="回到顶部">↑</button>
<div id="toast"></div>
{overlays_html()}
"""
    css = katex_css() + "\n" + (Path(__file__).with_name("summary.css")).read_text(encoding="utf-8")
    script = katex_js() + "\n" + map_script() + "\n" + math_init()
    html = page(
        "线性代数 · 期末复习讲义｜知识总结 × 思维导图 × 知识图谱",
        css, body, script, extra_class="summary-page",
    )
    write(OUT_SUMMARY, html)


if __name__ == "__main__":
    build()