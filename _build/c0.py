# -*- coding: utf-8 -*-
"""封面、使用指南、全书主线。"""

HERO = r"""
<header class="hero">
  <div class="eyebrow">大一上 · 线性代数 · 期末复习</div>
  <h1>从行列式到<em>二次型</em></h1>
  <p class="sub">一条主线 · 五章脉络 · 一张关系网</p>
  <p class="lead">
    这份讲义不是把课本抄一遍，而是回答三个问题：<strong>每个概念为什么出现</strong>、
    <strong>它和前后章节怎样咬合</strong>、<strong>期末会怎样考</strong>。
    先读懂“主线”，再按章补漏，最后用配套的 56 道分级练习自测。
  </p>
  <div class="hero-meta">
    <span class="chip red">5 大模块</span>
    <span class="chip">188 个知识节点</span>
    <span class="chip">41 条跨章联系</span>
    <span class="chip">56 道自测题</span>
    <span class="chip">适配同济版 / 主流教材</span>
  </div>
  <div class="hero-btns">
    <button class="bigbtn red" onclick="document.getElementById('mainline').scrollIntoView({behavior:'smooth'})">
      <svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 5h16M4 12h10M4 19h16"/></svg>
      先看知识主线
    </button>
    <button class="bigbtn ghost" onclick="openOverlay('mapOverlay')">
      <svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="6" cy="6" r="2.2"/><circle cx="18" cy="8" r="2.2"/><circle cx="12" cy="18" r="2.2"/><path d="M8 7l8 1M7.5 8.5l3.5 7M17 10l-4 6"/></svg>
      打开思维导图
    </button>
    <button class="bigbtn ghost" onclick="openOverlay('graphOverlay')">
      <svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="3"/><circle cx="4" cy="7" r="2"/><circle cx="20" cy="7" r="2"/><circle cx="6" cy="19" r="2"/><circle cx="18" cy="19" r="2"/><path d="M6 8.6l3.6 1.9M18 8.6l-3.6 1.9M7.6 17.6l2.7-3.4M16.4 17.6l-2.7-3.4"/></svg>
      打开知识图谱
    </button>
  </div>
</header>
"""

GUIDE = r"""
<section class="section" id="guide">
  <div class="sec-head">
    <div>
      <div class="sec-kicker">How to use</div>
      <h2>怎么用这份材料</h2>
    </div>
  </div>
  <p class="sec-lead">建议按“总—分—总”使用：先用半天读懂主线，再按章补齐细节，最后合上书做练习并回到关系网查漏。</p>
  <div class="prose">
    <div class="kp-grid">
      <div class="kp">
        <span class="k">STEP 01 · 总</span>
        <b>先建立骨架</b>
        <span>读“知识主线”和思维导图，只记每章解决什么问题、核心工具是什么，不急着背公式。</span>
      </div>
      <div class="kp">
        <span class="k">STEP 02 · 分</span>
        <b>按章补齐细节</b>
        <span>每章先看“本章位置”，再逐节读定义、定理、例题。遇到标有“联系”的方框，一定跳转对照。</span>
      </div>
      <div class="kp">
        <span class="k">STEP 03 · 总</span>
        <b>用图谱串起来</b>
        <span>打开知识图谱，沿着“秩”“可逆”“特征值”三个枢纽，自问每条连线为什么成立。</span>
      </div>
      <div class="kp">
        <span class="k">STEP 04 · 测</span>
        <b>用练习暴露问题</b>
        <span>做配套的 56 道题，先不看解析；错题回到对应小节，再做一遍并标记“待复习”。</span>
      </div>
    </div>

    <div class="callout memo">
      <div class="co-title"><span class="ico">图</span>本页四种提示框</div>
      <ul class="tight">
        <li><strong>蓝色“联系”</strong>：跨章节的内在联系，期末综合题的命题接口。</li>
        <li><strong>绿色“方法”</strong>：可照着执行的解题步骤与检查清单。</li>
        <li><strong>红色“易错”</strong>：阅卷中最常见的失分点。</li>
        <li><strong>紫色“记忆”</strong>：口诀、类比与结构化记忆法。</li>
      </ul>
    </div>

    <div class="callout tip">
      <div class="co-title"><span class="ico">✓</span>先记住一句话</div>
      <p>线性代数的主线不是“算行列式”，而是：<strong>用矩阵表示线性关系，用秩判断这种关系有多少自由度，再用特征值/二次型把矩阵化简到能看懂的形状。</strong></p>
    </div>
  </div>
</section>
"""

MAINLINE = r"""
<section class="section" id="mainline">
  <div class="sec-head">
    <div>
      <div class="sec-kicker">The Big Picture</div>
      <h2>一条主线看懂全书</h2>
    </div>
  </div>
  <p class="sec-lead">
    五章内容看似各自成篇，其实围绕同一个问题层层递进：<strong>线性方程组 <span class="katex-inline">$Ax=b$</span> 有没有解、有多少解、解的结构是什么</strong>。
    行列式回答“方阵是否可逆”，矩阵提供“批量运算的语言”，秩回答“有多少独立信息”，特征值回答“换一组基能否变简单”，二次型则是这套语言在“平方和”问题上的收口。
  </p>
  <div class="prose">
    <div class="flow">
      <div class="flow-step"><span class="n">01 · 判定</span><b>行列式</b><span>方阵可逆吗？<br>方程个数 = 未知数时，唯一解存在吗？</span></div>
      <div class="flow-step"><span class="n">02 · 语言</span><b>矩阵</b><span>把线性关系写成表格；<br>初等变换是统一的化简工具。</span></div>
      <div class="flow-step"><span class="n">03 · 枢纽</span><b>秩</b><span>独立信息的条数；<br>决定相关性与解的自由度。</span></div>
      <div class="flow-step"><span class="n">04 · 核心</span><b>方程组</b><span>有解？唯一？无穷？<br>通解 = 特解 + 齐次通解。</span></div>
      <div class="flow-step"><span class="n">05 · 结构</span><b>特征值</b><span>换基看矩阵；<br>能否对角化、怎样算幂。</span></div>
      <div class="flow-step"><span class="n">06 · 收口</span><b>二次型</b><span>对称矩阵的合同化简；<br>正定性判定。</span></div>
    </div>

    <h3 id="mainline-questions">把书读薄：五个核心问题 <span class="tag">整本书都在回答</span></h3>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:34%">核心问题</th><th>主要工具</th><th>最终落点</th></tr></thead>
        <tbody>
          <tr><td><strong>1. 方阵 <span class="katex-inline">$A$</span> 可逆吗？</strong></td><td>行列式 <span class="katex-inline">$|A|\neq 0$</span>；秩 <span class="katex-inline">$r(A)=n$</span>；特征值全非零</td><td>逆矩阵、克拉默法则、矩阵方程</td></tr>
          <tr><td><strong>2. 方程组 <span class="katex-inline">$Ax=b$</span> 有解吗？有多少解？</strong></td><td>增广矩阵的秩 <span class="katex-inline">$r(A)=r(A|b)$</span>；自由未知量个数 <span class="katex-inline">$n-r(A)$</span></td><td>解的结构、基础解系、通解</td></tr>
          <tr><td><strong>3. 向量组有“多余”向量吗？</strong></td><td>线性相关性、极大无关组、向量组的秩</td><td>基与维数、坐标、等价向量组</td></tr>
          <tr><td><strong>4. 矩阵能否化简到“最简形态”？</strong></td><td>相似变换 <span class="katex-inline">$P^{-1}AP$</span>；实对称矩阵的正交对角化</td><td>对角化、矩阵幂、特征分解</td></tr>
          <tr><td><strong>5. 二次型能否化为平方和？</strong></td><td>合同变换 <span class="katex-inline">$C^{\mathrm T}AC$</span>；惯性定理；顺序主子式</td><td>标准形、规范形、正定性</td></tr>
        </tbody>
      </table>
    </div>

    <h3 id="mainline-hub">一个枢纽：秩 <span class="tag">贯穿五章</span></h3>
    <p>
      如果只能带走一个概念，带走<strong>秩</strong>。它同时是“矩阵中独立行/列的条数”“向量组中极大无关组的大小”“方程组中有效方程的个数”“解空间缺失的维数”“二次型中平方项的个数”。把秩想成<strong>信息的条数</strong>，很多结论会变得自然：
    </p>
    <div class="formula-card">
      <div class="fc-label">CORE IDENTITY</div>
      <div class="fc-title">秩—零化度定理（解空间维数）</div>
      <p>设 <span class="katex-inline">$A$</span> 是 <span class="katex-inline">$m\times n$</span> 矩阵，则齐次方程组 <span class="katex-inline">$Ax=0$</span> 的解空间维数为</p>
      <p>$$\dim N(A)=n-r(A).$$</p>
      <p>直观理解：<span class="katex-inline">$n$</span> 个未知数，被 <span class="katex-inline">$r$</span> 条独立方程“钉住”了 <span class="katex-inline">$r$</span> 个方向，剩下 <span class="katex-inline">$n-r$</span> 个方向可以自由变动。</p>
    </div>

    <div class="callout link">
      <div class="co-title"><span class="ico">↔</span>三条暗线，把五章缝在一起</div>
      <ul class="tight">
        <li><strong>初等变换</strong>：求秩、求逆、解方程组、求特征向量、化二次型，全都靠它把矩阵变简单。它是“运算层面的同一把刀”。</li>
        <li><strong>秩</strong>：判断相关性（<span class="katex-inline">$r<n$</span> 必相关）、判断解的存在性（<span class="katex-inline">$r(A)=r(A|b)$</span>）、决定解的自由度（<span class="katex-inline">$n-r$</span>）、决定特征子空间维数（<span class="katex-inline">$n-r(A-\lambda E)$</span>）。</li>
        <li><strong>特征值</strong>：把“矩阵乘法”转化成“数乘”，从而把 <span class="katex-inline">$A^k$</span>、矩阵函数、二次型标准形都变成对角矩阵上的简单运算。</li>
      </ul>
    </div>

    <h3 id="mainline-three">三种“把矩阵变简单”的方式 <span class="tag">先分清，再做题</span></h3>
    <div class="table-wrap">
      <table>
        <thead><tr><th>关系</th><th>变换式</th><th>允许的变换</th><th>不变量</th><th>典型用途</th></tr></thead>
        <tbody>
          <tr><td><strong>等价</strong></td><td><span class="katex-inline">$PAQ=B$</span></td><td>左、右乘可逆矩阵（行、列初等变换）</td><td>秩</td><td>求秩、解方程组、等价标准形</td></tr>
          <tr><td><strong>相似</strong></td><td><span class="katex-inline">$P^{-1}AP=B$</span></td><td>同一个可逆矩阵 <span class="katex-inline">$P$</span> 左右夹</td><td>特征多项式、特征值、迹、行列式、秩</td><td>对角化、算 <span class="katex-inline">$A^k$</span></td></tr>
          <tr><td><strong>合同</strong></td><td><span class="katex-inline">$C^{\mathrm T}AC=B$</span></td><td>转置与逆相同的 <span class="katex-inline">$C$</span></td><td>秩、正负惯性指数</td><td>二次型化标准形、正定性</td></tr>
        </tbody>
      </table>
    </div>
    <div class="callout warn">
      <div class="co-title"><span class="ico">!</span>先分清“不变量”，再选变换</div>
      <p>题目说“相似”，就去找特征值；说“合同”，就去找惯性指数；说“等价”，只看秩。三者混用是综合题最常见的逻辑错误。详见 <a href="#ch6-three">6.2 三种等价关系</a>。</p>
    </div>

    <div class="callout tip">
      <div class="co-title"><span class="ico">✓</span>推荐阅读顺序</div>
      <p>第 1 章 → 第 2 章 → 第 3 章 → 第 6 章（先读 6.1–6.2）→ 第 4 章 → 第 5 章 → 第 6 章（回读 6.3–6.7）→ 第 7 章。若时间紧，至少把第 3 章的“秩—解的结构”和第 6 章的“可逆等价刻画”吃透，这两处是综合题的发动机。</p>
    </div>
  </div>
</section>
"""