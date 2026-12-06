# -*- coding: utf-8 -*-
"""生成《线性代数考前 60 分钟速览》——压缩解释，但不删考点。"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import ROOT, katex_css, katex_js, math_init, page, write

BODY = r"""
<header class="topbar">
  <div class="brand"><span class="seal">速</span>线性代数 · 考前速览 <small>60 MIN</small></div>
  <div class="top-actions">
    <a class="tbtn" href="01_线性代数知识总结与思维导图.html">← <span>详细版</span></a>
    <a class="tbtn" href="02_线性代数期末练习与自测.html">✎ <span>刷题</span></a>
    <button class="tbtn" id="themeBtn">☾ <span>深色</span></button>
    <button class="tbtn" onclick="window.print()">🖨 <span>打印</span></button>
  </div>
</header>

<main class="wrap">
  <section class="hero">
    <div class="eyebrow">LAST 60 MINUTES · 不删考点，只删解释</div>
    <h1>五章一张表，<em>考前 60 分钟</em></h1>
    <p class="sub">188 个知识节点 → 5 张速览表 + 3 张关系网 + 25 条易错</p>
    <p class="lead">先花 5 分钟看主线，再用 35 分钟逐章扫表（遮住右列自问），最后 20 分钟背“可逆 12 条、三种关系、易错清单”。适合已经学过一遍、考前快速回收记忆。</p>
    <div class="hero-actions">
      <a class="tbtn primary" href="#mainline">开始 60 分钟</a>
      <a class="tbtn" href="#errors">直接看易错</a>
      <a class="tbtn" href="#exam">考场清单</a>
    </div>
    <div class="steps">
      <div class="step"><span>STEP 01</span><b>看主线</b><p>五章如何串成一条线；三种“变简单”的关系。</p><i class="time">5 min</i></div>
      <div class="step"><span>STEP 02</span><b>扫五表</b><p>每章一张表，只看“必背结论”，用右列自测。</p><i class="time">35 min</i></div>
      <div class="step"><span>STEP 03</span><b>背清单</b><p>可逆 12 条 + 25 条易错 + 考场检查。</p><i class="time">20 min</i></div>
    </div>
  </section>

  <nav class="nav">
    <a href="#mainline">00 主线</a>
    <a href="#ch1">01 行列式</a>
    <a href="#ch2">02 矩阵</a>
    <a href="#ch3">03 方程组</a>
    <a href="#ch4">04 特征值</a>
    <a href="#ch5">05 二次型</a>
    <a href="#bridge">06 贯通</a>
    <a href="#errors">07 易错</a>
    <a href="#exam">08 考场</a>
  </nav>

  <section class="section" id="mainline">
    <div class="sec-head"><div class="no">00</div><h2>一条主线</h2><span class="tag">THE SPINE</span></div>
    <div class="two-col">
      <div class="card">
        <span class="label">逻辑链</span>
        <p><b>行列式</b>判可逆 → <b>矩阵</b>做变换 → <b>秩</b>定自由度 → <b>方程组</b>求通解 → <b>特征值</b>选好基 → <b>二次型</b>收口。</p>
        <p><b>一句话：</b>用矩阵表示线性关系，用秩度量自由度，用特征值/合同把矩阵化简到能看懂的形状。</p>
      </div>
      <div class="card">
        <span class="label">三个“翻译”</span>
        <p><b>线性表示</b> <span class="m">$\beta=x_1\alpha_1+\cdots+x_s\alpha_s$</span> ⇔ <span class="m">$Ax=\beta$</span> 有解。</p>
        <p><b>线性相关</b> ⇔ <span class="m">$Ax=0$</span> 有非零解 ⇔ <span class="m">$r(A)<s$</span>。</p>
        <p><b>特征向量</b> ⇔ <span class="m">$(A-\lambda E)x=0$</span> 的非零解。</p>
      </div>
    </div>
    <table class="mini-table" style="margin-top:10px">
      <thead><tr><th>关系</th><th>变换式 / 完全刻画</th><th>不变量与用途</th></tr></thead>
      <tbody>
        <tr><td>等价</td><td><span class="m">$PAQ=B$</span>；同型且同秩</td><td>只保秩；求秩、解方程、等价标准形</td></tr>
        <tr><td>相似</td><td><span class="m">$P^{-1}AP=B$</span>；同一 Jordan 形（可对角化时同一对角阵）</td><td>保特征值、迹、行列式、秩；算 <span class="m">$A^k$</span></td></tr>
        <tr><td>合同</td><td><span class="m">$C^{\mathrm T}AC=B$</span>；同秩且同惯性指数</td><td>保正负平方项个数；二次型化简、正定</td></tr>
      </tbody>
    </table>
    <div class="note"><b>包含关系：</b>正交相似 ⇒ 相似且合同；实对称矩阵范围内相似 ⇒ 合同；合同 ⇏ 相似；等价只看秩，最弱。</div>
  </section>

  <section class="section" id="ch1">
    <div class="sec-head"><div class="no">01</div><h2>行列式</h2><span class="tag">DETERMINANT</span></div>
    <p class="one-line"><b>一句话：</b>方阵的标量指纹——判可逆、量体积、给克拉默法则。</p>
    <table class="mini-table">
      <thead><tr><th>考点</th><th>必背结论</th><th>怎么考</th></tr></thead>
      <tbody>
        <tr><td>定义/几何</td><td>逆序数定义；<span class="m">$|A|$</span> 是列向量张成的有向体积；<span class="m">$|A|=0$</span> ⇔ 列向量线性相关</td><td>判断奇偶、符号、几何意义</td></tr>
        <tr><td>八条性质</td><td><span class="m">$|A^{\mathrm T}|=|A|$</span>；换行变号；某行乘 <span class="m">$k$</span> 提出 <span class="m">$k$</span>；倍加不变；两行成比例为 <span class="m">$0$</span></td><td>化三角形、造零</td></tr>
        <tr><td>展开/伴随</td><td><span class="m">$A_{ij}=(-1)^{i+j}M_{ij}$</span>；<span class="m">$|A|=\sum a_{ij}A_{ij}$</span>；<span class="m">$AA^*=|A|E$</span>；<span class="m">$A^{-1}=A^*/|A|$</span></td><td>降阶、求逆、代数余子式求和</td></tr>
        <tr><td>特殊模型</td><td>范德蒙德 <span class="m">$\prod_{i<j}(x_j-x_i)$</span>；三对角递推；爪型造零；<span class="m">$|(a-b)E+bJ|=(a-b)^{n-1}(a+(n-1)b)$</span></td><td>n 阶计算、结构识别</td></tr>
        <tr><td>克拉默</td><td><span class="m">$D\neq0$</span> 时 <span class="m">$x_j=D_j/D$</span>；<span class="m">$Ax=0$</span> 有非零解 ⇔ <span class="m">$D=0$</span></td><td>n 元 n 方程、唯一性</td></tr>
        <tr><td>跨章</td><td><span class="m">$|A|=\prod\lambda_i$</span>；<span class="m">$|A|\neq0$</span> ⇔ 可逆 ⇔ 无零特征值；<span class="m">$|A^*|=|A|^{n-1}$</span></td><td>特征值、可逆性、正定</td></tr>
      </tbody>
    </table>
    <div class="note"><b>最易错：</b><span class="m">$|kA|=k^n|A|$</span>；<span class="m">$|A+B|\neq|A|+|B|$</span>；交换两行要变号。</div>
  </section>

  <section class="section" id="ch2">
    <div class="sec-head"><div class="no">02</div><h2>矩阵</h2><span class="tag">MATRIX</span></div>
    <p class="one-line"><b>一句话：</b>线性关系的表格语言；初等变换是统一的化简刀。</p>
    <table class="mini-table">
      <thead><tr><th>考点</th><th>必背结论</th><th>怎么考</th></tr></thead>
      <tbody>
        <tr><td>运算</td><td>行乘列；一般 <span class="m">$AB\neq BA$</span>；<span class="m">$(AB)^{\mathrm T}=B^{\mathrm T}A^{\mathrm T}$</span>；<span class="m">$AB=0$</span> 推不出零因子</td><td>选择题、反例</td></tr>
        <tr><td>逆</td><td>可逆 ⇔ <span class="m">$|A|\neq0$</span> ⇔ <span class="m">$r(A)=n$</span>；<span class="m">$(AB)^{-1}=B^{-1}A^{-1}$</span>；二阶公式；分块对角分别求逆</td><td>求逆、矩阵方程</td></tr>
        <tr><td>初等变换</td><td>左行右列；<span class="m">$(A|E)\to(E|A^{-1})$</span>；等价标准形 <span class="m">$\begin{pmatrix}E_r&0\\0&0\end{pmatrix}$</span></td><td>求逆、求秩、等价</td></tr>
        <tr><td>秩</td><td>行秩=列秩；<span class="m">$r(A+B)\le r(A)+r(B)$</span>；<span class="m">$r(AB)\le\min$</span>；<span class="m">$r(AB)\ge r(A)+r(B)-n$</span>；<span class="m">$AB=0\Rightarrow r(A)+r(B)\le n$</span></td><td>秩不等式、证明</td></tr>
        <tr><td>分块</td><td>分块对角：逆、行列式、秩都“分而治之”；<span class="m">$\begin{vmatrix}A&C\\0&B\end{vmatrix}=|A||B|$</span></td><td>高维矩阵、抽象题</td></tr>
        <tr><td>矩阵方程</td><td><span class="m">$AX=B$</span> 有解 ⇔ <span class="m">$r(A)=r(A|B)$</span>；<span class="m">$A$</span> 可逆时 <span class="m">$X=A^{-1}B$</span>；<span class="m">$XA=B\Rightarrow X=BA^{-1}$</span></td><td>先移项，再求逆</td></tr>
        <tr><td>伴随秩</td><td><span class="m">$r(A^*)=n,1,0$</span> 对应 <span class="m">$r(A)=n,n-1,\le n-2$</span>；<span class="m">$|A^*|=|A|^{n-1}$</span></td><td>选择题高频</td></tr>
      </tbody>
    </table>
  </section>

  <section class="section" id="ch3">
    <div class="sec-head"><div class="no">03</div><h2>向量组与方程组</h2><span class="tag">VECTORS &amp; SYSTEMS</span></div>
    <p class="one-line"><b>一句话：</b>线性表示 = 方程有解；相关 = 有非零解；秩 = 独立信息条数。</p>
    <table class="mini-table">
      <thead><tr><th>考点</th><th>必背结论</th><th>怎么考</th></tr></thead>
      <tbody>
        <tr><td>表示/等价</td><td><span class="m">$\beta=k_1\alpha_1+\cdots+k_s\alpha_s$</span> ⇔ <span class="m">$Ax=\beta$</span> 有解；两组等价 ⇔ <span class="m">$r(A)=r(B)=r(A|B)$</span></td><td>表示、等价判断</td></tr>
        <tr><td>线性相关</td><td>存在不全零系数；⇔ <span class="m">$r(A)<s$</span>；含零向量必相关；部分相关⇒整体相关；整体无关⇒部分无关</td><td>证明无关、参数</td></tr>
        <tr><td>极大无关组</td><td>本身无关、再添就相关；个数唯一 = 向量组的秩；列摆行变换，主元列对应原向量</td><td>求极大无关组、表示系数</td></tr>
        <tr><td>齐次</td><td>解空间 <span class="m">$\dim N(A)=n-r$</span>；基础解系含 <span class="m">$n-r$</span> 个向量；通解为它们的线性组合</td><td>求基础解系</td></tr>
        <tr><td>非齐次</td><td>有解 ⇔ <span class="m">$r(A)=r(A|b)$</span>；唯一 ⇔ <span class="m">$r=n$</span>；通解 = 特解 + 齐次通解</td><td>含参讨论、通解</td></tr>
        <tr><td>向量空间</td><td>基/维数/坐标；过渡矩阵 <span class="m">$(\beta)=(\alpha)C$</span>，坐标 <span class="m">$x=Cy$</span>；<span class="m">$\dim\operatorname{Col}+\dim N=n$</span></td><td>选学、理解秩</td></tr>
      </tbody>
    </table>
    <div class="note"><b>最易错：</b>基础解系个数是 <span class="m">$n-r$</span>，不是 <span class="m">$r$</span>；非齐次解集不是向量空间。</div>
  </section>

  <section class="section" id="ch4">
    <div class="sec-head"><div class="no">04</div><h2>特征值与对角化</h2><span class="tag">EIGENVALUES</span></div>
    <p class="one-line"><b>一句话：</b>找一组不变方向，把矩阵乘法变成数乘。</p>
    <table class="mini-table">
      <thead><tr><th>考点</th><th>必背结论</th><th>怎么考</th></tr></thead>
      <tbody>
        <tr><td>定义/求法</td><td><span class="m">$Av=\lambda v$</span>（<span class="m">$v\neq0$</span>）；<span class="m">$|\lambda E-A|=0$</span>；解 <span class="m">$(A-\lambda E)x=0$</span> 得特征向量</td><td>求特征值/向量</td></tr>
        <tr><td>重数</td><td>几何重数 <span class="m">$=n-r(A-\lambda E)$</span>；<span class="m">$1\le$</span> 几何 ≤ 代数</td><td>判断可对角化</td></tr>
        <tr><td>性质</td><td><span class="m">$\sum\lambda=\operatorname{tr}(A)$</span>；<span class="m">$\prod\lambda=|A|$</span>；<span class="m">$f(A)\to f(\lambda)$</span>；<span class="m">$A^{-1}\to1/\lambda$</span>；<span class="m">$A^*\to|A|/\lambda$</span></td><td>行列式、迹、矩阵函数</td></tr>
        <tr><td>相似</td><td><span class="m">$P^{-1}AP=B$</span>；保特征值、迹、行列式、秩；同特征多项式不一定相似</td><td>不变量、反例</td></tr>
        <tr><td>对角化</td><td>⇔ 有 <span class="m">$n$</span> 个线性无关特征向量 ⇔ 各几何重数=代数重数；<span class="m">$n$</span> 个不同特征值是充分条件</td><td>求 <span class="m">$P,\Lambda$</span>、算 <span class="m">$A^k$</span></td></tr>
        <tr><td>实对称</td><td>特征值全实；不同特征值特征向量正交；存在正交 <span class="m">$Q$</span> 使 <span class="m">$Q^{\mathrm T}AQ=\Lambda$</span>；同特征值内用施密特</td><td>正交对角化、二次型</td></tr>
      </tbody>
    </table>
    <div class="note"><b>最易错：</b><span class="m">$P$</span> 的列顺序必须与 <span class="m">$\Lambda$</span> 对角元一致；有 <span class="m">$n$</span> 个特征值不等于可对角化。</div>
  </section>

  <section class="section" id="ch5">
    <div class="sec-head"><div class="no">05</div><h2>二次型</h2><span class="tag">QUADRATIC FORMS</span></div>
    <p class="one-line"><b>一句话：</b>对称矩阵的合同化简；惯性定理告诉你“正负平方项”是本质。</p>
    <table class="mini-table">
      <thead><tr><th>考点</th><th>必背结论</th><th>怎么考</th></tr></thead>
      <tbody>
        <tr><td>矩阵表示</td><td><span class="m">$f=x^{\mathrm T}Ax$</span>，<span class="m">$A$</span> 对称；交叉项系数 <span class="m">$2a_{ij}$</span>，写矩阵时除以 <span class="m">$2$</span>；秩 <span class="m">$=r(A)$</span></td><td>写二次型矩阵</td></tr>
        <tr><td>标准形</td><td>配方法（合同）；正交变换 <span class="m">$x=Qy$</span>，标准形系数为特征值；<span class="m">$B=C^{\mathrm T}AC$</span></td><td>化标准形、求 <span class="m">$C$</span></td></tr>
        <tr><td>惯性/合同</td><td>正负惯性指数 <span class="m">$(p,q)$</span> 唯一；<span class="m">$p+q=r$</span>；规范形 <span class="m">$\diag(E_p,-E_q,0)$</span>；合同 ⇔ 同秩同惯性</td><td>合同判断、规范形</td></tr>
        <tr><td>正定</td><td>对任意 <span class="m">$x\neq0$</span>，<span class="m">$x^{\mathrm T}Ax>0$</span>；⇔ 特征值全正 ⇔ 所有顺序主子式 <span class="m">$>0$</span> ⇔ 合同于 <span class="m">$E$</span> ⇔ <span class="m">$A=C^{\mathrm T}C$</span></td><td>参数范围、证明</td></tr>
        <tr><td>半正定/负定</td><td>半正定 ⇔ 特征值全非负 ⇔ 所有主子式 <span class="m">$\ge0$</span>；负定 ⇔ <span class="m">$-A$</span> 正定（奇数阶顺序主子式为负、偶数阶为正）</td><td>选择题、辨析</td></tr>
        <tr><td>应用</td><td>二次曲面分类（特征值符号）；Hessian 正定→极小；最小二乘中 <span class="m">$A^{\mathrm T}A$</span> 半正定</td><td>应用题</td></tr>
      </tbody>
    </table>
    <div class="note"><b>最易错：</b>只算 <span class="m">$|A|>0$</span> 不够，必须所有顺序主子式；合同不保特征值。</div>
  </section>

  <section class="section" id="bridge">
    <div class="sec-head"><div class="no">06</div><h2>贯通：五个数 + 可逆 12 条 + 秩的桥</h2><span class="tag">THE NETWORK</span></div>
    <table class="mini-table">
      <thead><tr><th>数</th><th>定义 / 关系</th><th>回答什么</th></tr></thead>
      <tbody>
        <tr><td>行列式</td><td><span class="m">$|A|=\prod\lambda_i$</span>；<span class="m">$|A|=0$</span> ⇔ 奇异</td><td>可逆？体积缩放？</td></tr>
        <tr><td>秩</td><td>独立行/列数；<span class="m">$\dim N=n-r$</span>；可对角化时 = 非零特征值个数</td><td>有多少独立信息？</td></tr>
        <tr><td>迹</td><td><span class="m">$\operatorname{tr}(A)=\sum\lambda_i$</span>；<span class="m">$\operatorname{tr}(AB)=\operatorname{tr}(BA)$</span></td><td>特征值和</td></tr>
        <tr><td>特征值</td><td>伸缩因子；决定 <span class="m">$|A|,\operatorname{tr}$</span>、可对角化、正定</td><td>哪些方向不变？</td></tr>
        <tr><td>惯性</td><td><span class="m">$(p,q)$</span>；<span class="m">$p+q=r$</span>；实对称下 <span class="m">$p$</span>=正特征值个数</td><td>二次型正负方向</td></tr>
      </tbody>
    </table>

    <div class="card" style="margin-top:10px">
      <span class="label">可逆的 12 个等价刻画（<span class="m">$A$</span> 为 <span class="m">$n$</span> 阶）</span>
      <div class="inv-grid">
        <div class="inv"><b>01</b><span class="m">$|A|\neq0$</span></div>
        <div class="inv"><b>02</b><span class="m">$r(A)=n$</span></div>
        <div class="inv"><b>03</b>列向量线性无关</div>
        <div class="inv"><b>04</b>行向量线性无关</div>
        <div class="inv"><b>05</b><span class="m">$Ax=0$</span> 只有零解</div>
        <div class="inv"><b>06</b>任意 <span class="m">$b$</span>，<span class="m">$Ax=b$</span> 唯一解</div>
        <div class="inv"><b>07</b>无零特征值</div>
        <div class="inv"><b>08</b>行等价于 <span class="m">$E$</span></div>
        <div class="inv"><b>09</b>可写成初等矩阵乘积</div>
        <div class="inv"><b>10</b><span class="m">$A^*$</span> 可逆</div>
        <div class="inv"><b>11</b><span class="m">$A^{\mathrm T}A$</span> 正定</div>
        <div class="inv"><b>12</b><span class="m">$\operatorname{Col}(A)=\mathbb R^n$</span></div>
      </div>
    </div>

    <table class="mini-table" style="margin-top:10px">
      <thead><tr><th>问题</th><th>秩的语言</th><th>结论</th></tr></thead>
      <tbody>
        <tr><td>相关？</td><td><span class="m">$r(\alpha_1,\dots,\alpha_s)$</span> vs <span class="m">$s$</span></td><td>相关 ⇔ <span class="m">$r<s$</span></td></tr>
        <tr><td>有解？</td><td><span class="m">$r(A)$</span> vs <span class="m">$r(A|b)$</span></td><td>有解 ⇔ 相等</td></tr>
        <tr><td>唯一？</td><td><span class="m">$r(A)$</span> vs <span class="m">$n$</span></td><td>唯一 ⇔ <span class="m">$r=n$</span></td></tr>
        <tr><td>自由度？</td><td><span class="m">$n-r$</span></td><td>解空间/特征子空间维数</td></tr>
        <tr><td>可对角化？</td><td><span class="m">$\sum n-r(A-\lambda E)=n$</span></td><td>几何重数之和为 <span class="m">$n$</span></td></tr>
        <tr><td>合同？</td><td><span class="m">$p,q$</span></td><td>同秩且同惯性</td></tr>
      </tbody>
    </table>

    <table class="mini-table" style="margin-top:10px">
      <thead><tr><th>标准形</th><th>形式</th><th>允许变换 / 不变量</th></tr></thead>
      <tbody>
        <tr><td>等价</td><td><span class="m">$\begin{pmatrix}E_r&0\\0&0\end{pmatrix}$</span></td><td><span class="m">$P,Q$</span> 可逆；只保秩</td></tr>
        <tr><td>相似</td><td><span class="m">$\Lambda$</span> 或 Jordan 形</td><td><span class="m">$P^{-1}AP$</span>；保特征值/Jordan 块</td></tr>
        <tr><td>合同</td><td><span class="m">$\diag(E_p,-E_q,0)$</span></td><td><span class="m">$C^{\mathrm T}AC$</span>；保秩/惯性</td></tr>
      </tbody>
    </table>

    <table class="mini-table" style="margin-top:10px">
      <thead><tr><th>看到</th><th>第一反应</th><th>工具</th></tr></thead>
      <tbody>
        <tr><td>参数</td><td>找临界值，分情况</td><td>行列式、秩、正定条件</td></tr>
        <tr><td><span class="m">$A^2=A$</span></td><td>幂等；特征值 <span class="m">$0/1$</span>；可对角化</td><td><span class="m">$x=Ax+(x-Ax)$</span>、秩恒等式</td></tr>
        <tr><td><span class="m">$A^{\mathrm T}A$</span></td><td>半正定；列满秩正定</td><td><span class="m">$\|Ax\|^2$</span>、最小二乘</td></tr>
        <tr><td>实对称</td><td>正交对角化</td><td>谱定理、施密特</td></tr>
        <tr><td>二次型</td><td>写对称矩阵；合同</td><td>配方、顺序主子式</td></tr>
        <tr><td>证明无关</td><td>设组合为零</td><td>定义法、秩、可逆矩阵</td></tr>
      </tbody>
    </table>
  </section>

  <section class="section" id="errors">
    <div class="sec-head"><div class="no">07</div><h2>25 条易错：考前逐条扫</h2><span class="tag">COMMON TRAPS</span></div>
    <div class="err-cols">
      <p class="err"><b>01</b><span class="m">$|kA|=k^n|A|$</span>，不是 <span class="m">$k|A|$</span>。</p>
      <p class="err"><b>02</b><span class="m">$|A+B|\neq|A|+|B|$</span>。</p>
      <p class="err"><b>03</b>一般 <span class="m">$AB\neq BA$</span>，不能随便交换。</p>
      <p class="err"><b>04</b><span class="m">$AB=0$</span> 推不出 <span class="m">$A=0$</span> 或 <span class="m">$B=0$</span>。</p>
      <p class="err"><b>05</b>不可逆时不能消去：<span class="m">$AB=AC\nRightarrow B=C$</span>。</p>
      <p class="err"><b>06</b><span class="m">$(AB)^{-1}=B^{-1}A^{-1}$</span>，顺序反转。</p>
      <p class="err"><b>07</b><span class="m">$(AB)^{\mathrm T}=B^{\mathrm T}A^{\mathrm T}$</span>，同样反转。</p>
      <p class="err"><b>08</b><span class="m">$(A+B)^2\neq A^2+2AB+B^2$</span>（除非可交换）。</p>
      <p class="err"><b>09</b><span class="m">$r(A+B)$</span> 只有 <span class="m">$\le$</span>，没有等号。</p>
      <p class="err"><b>10</b><span class="m">$r(AB)$</span> 只有上界 <span class="m">$\min$</span>，可能更小。</p>
      <p class="err"><b>11</b>基础解系含 <span class="m">$n-r$</span> 个向量，不是 <span class="m">$r$</span>。</p>
      <p class="err"><b>12</b>非齐次解集是仿射子空间，不是向量空间。</p>
      <p class="err"><b>13</b>特征向量必须非零；零向量不算。</p>
      <p class="err"><b>14</b>不同特征值特征向量正交，只对实对称矩阵保证。</p>
      <p class="err"><b>15</b>有 <span class="m">$n$</span> 个特征值 ≠ 可对角化，要看几何重数。</p>
      <p class="err"><b>16</b>特征多项式相同不代表相似。</p>
      <p class="err"><b>17</b><span class="m">$P^{-1}AP=\Lambda$</span> 中 <span class="m">$P$</span> 的列顺序必须与 <span class="m">$\Lambda$</span> 一致。</p>
      <p class="err"><b>18</b>合同只保惯性，不保特征值；合同 ⇏ 相似。</p>
      <p class="err"><b>19</b>实对称矩阵范围内相似 ⇒ 合同；非对称矩阵通常不谈合同。</p>
      <p class="err"><b>20</b>正定要所有顺序主子式 <span class="m">$>0$</span>，不只是 <span class="m">$|A|>0$</span>。</p>
      <p class="err"><b>21</b>半正定要看所有主子式，不只是顺序主子式。</p>
      <p class="err"><b>22</b>二次型交叉项 <span class="m">$6x_1x_2$</span> 对应矩阵元素 <span class="m">$3$</span>，不是 <span class="m">$6$</span>。</p>
      <p class="err"><b>23</b>正交变换的 <span class="m">$Q$</span> 必须单位正交，不能只正交。</p>
      <p class="err"><b>24</b>行变换保持列间关系，但不保持列空间本身。</p>
      <p class="err"><b>25</b>克拉默只用于 n 元 n 方程且 <span class="m">$D\neq0$</span>。</p>
    </div>
  </section>

  <section class="section" id="exam">
    <div class="sec-head"><div class="no">08</div><h2>考场 120 分钟</h2><span class="tag">EXAM PLAYBOOK</span></div>
    <div class="exam">
      <div class="box"><span>0–40 MIN</span><b>稳拿基础分</b><p>选择、填空、直接计算；卡壳 3 分钟先跳过。</p></div>
      <div class="box"><span>40–100 MIN</span><b>主攻大题</b><p>方程组、特征值、二次型；先写思路框再落笔。</p></div>
      <div class="box"><span>100–120 MIN</span><b>检查与补漏</b><p>代回验算、符号、参数讨论、证明条件。</p></div>
    </div>
    <div class="card" style="margin-top:10px">
      <span class="label">最后 10 分钟只看这些</span>
      <ul>
        <li>行列式：交换次数、倍乘系数、展开符号。</li>
        <li>矩阵：<span class="m">$AB$</span> 顺序、逆的顺序、伴随转置。</li>
        <li>方程组：<span class="m">$r(A)$</span> 与 <span class="m">$r(A|b)$</span>、自由变量个数 <span class="m">$n-r$</span>。</li>
        <li>特征值：<span class="m">$\sum\lambda=\operatorname{tr}$</span>、<span class="m">$\prod\lambda=|A|$</span> 快速验算。</li>
        <li>二次型：矩阵对称、交叉项除 2、顺序主子式取全。</li>
      </ul>
    </div>
    <div class="note"><b>二八原则：</b>期末 80% 的分来自 20% 的核心——<b>秩与解的结构、特征值与对角化、二次型正定</b>。先把这三块练到“合上书能写完整步骤”。</div>
  </section>

  <footer class="footer">
    <div>线性代数 · 考前 60 分钟速览 · 不删考点，只删解释</div>
    <div><a href="01_线性代数知识总结与思维导图.html">详细总结与两张图</a> · <a href="02_线性代数期末练习与自测.html">56 道自测</a></div>
  </footer>
</main>
"""

SCRIPT = r"""
(function(){
  const KEY='la-theme';
  let saved=null; try{saved=localStorage.getItem(KEY);}catch(e){}
  if(saved) document.documentElement.setAttribute('data-theme',saved);
  const btn=document.getElementById('themeBtn');
  function sync(){
    const dark=document.documentElement.getAttribute('data-theme')==='dark';
    btn.innerHTML = dark ? '☀ <span>浅色</span>' : '☾ <span>深色</span>';
  }
  sync();
  btn.addEventListener('click',()=>{
    const dark=document.documentElement.getAttribute('data-theme')==='dark';
    document.documentElement.setAttribute('data-theme',dark?'light':'dark');
    try{localStorage.setItem(KEY,dark?'light':'dark');}catch(e){}
    sync();
  });
})();
"""


def build() -> None:
    css = katex_css() + "\n" + (Path(__file__).with_name("quick.css")).read_text(encoding="utf-8")
    script = katex_js() + "\n" + math_init() + "\n" + SCRIPT
    html = page("线性代数 · 考前 60 分钟速览｜五章一张表", css, BODY, script, extra_class="quick-page")
    write(ROOT / "03_线性代数考前60分钟速览.html", html)


if __name__ == "__main__":
    build()