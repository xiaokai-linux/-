# -*- coding: utf-8 -*-
"""第 5 章 二次型。"""

HTML = r"""
<section class="section" id="ch5">
  <div class="sec-head">
    <div class="chapter-no">05</div>
    <div>
      <div class="chapter-tag">Chapter 05 · Quadratic Forms</div>
      <h2>二次型 <span class="en">Quadratic Forms</span></h2>
    </div>
  </div>
  <p class="sec-lead">
    二次型就是“二次齐次多项式”。本章做的事只有一件：<strong>通过可逆线性替换，把交叉项消掉，化成一堆平方项之和</strong>。
    这条路上有两个工具——配方法（合同变换）和正交变换（实对称矩阵对角化）；最后用惯性定理与正定性收口。
  </p>

  <div class="callout link">
    <div class="co-title"><span class="ico">↔</span>本章在全局中的位置</div>
    <p>二次型 <span class="katex-inline">$f=x^{\mathrm T}Ax$</span> 的矩阵 <span class="katex-inline">$A$</span> 取成对称矩阵。化标准形就是找可逆 <span class="katex-inline">$C$</span> 使 <span class="katex-inline">$C^{\mathrm T}AC$</span> 为对角阵（<strong>合同</strong>）；若限制 <span class="katex-inline">$C$</span> 为正交矩阵，就是第 4 章的<strong>正交对角化</strong>。所以本章 = 第 2 章“矩阵合同” + 第 4 章“实对称矩阵”的应用。</p>
  </div>

  <div class="prose">
    <h3 id="ch5-1">5.1 二次型与对称矩阵 <span class="tag">一一对应</span></h3>
    <div class="formula-card">
      <div class="fc-label">DEFINITION</div>
      <div class="fc-title">二次型及其矩阵</div>
      <p>含 <span class="katex-inline">$n$</span> 个变量的二次齐次多项式</p>
      <p>$$f(x_1,\dots,x_n)=\sum_{i=1}^{n}a_{ii}x_i^2+2\sum_{1\le i<j\le n}a_{ij}x_ix_j$$</p>
      <p>称为<strong>二次型</strong>。令 <span class="katex-inline">$A=(a_{ij})$</span> 为对称矩阵，<span class="katex-inline">$x=(x_1,\dots,x_n)^{\mathrm T}$</span>，则</p>
      <p>$$f=x^{\mathrm T}Ax.$$</p>
      <p>二次型与<strong>实对称矩阵</strong>一一对应；<span class="katex-inline">$A$</span> 称为二次型的矩阵，<span class="katex-inline">$r(A)$</span> 称为二次型的秩。</p>
    </div>
    <div class="callout warn">
      <div class="co-title"><span class="ico">!</span>交叉项系数要“除以 2”</div>
      <p>若二次型中有 <span class="katex-inline">$6x_1x_2$</span>，则矩阵的 <span class="katex-inline">$a_{12}=a_{21}=3$</span>，不是 <span class="katex-inline">$6$</span>。写矩阵时先把交叉项系数劈成两半，分别放在对称位置，这是本章第一个易错点。</p>
    </div>
    <div class="formula-card">
      <div class="fc-label">SUBSTITUTION</div>
      <div class="fc-title">可逆线性替换与合同</div>
      <p>作可逆线性替换 <span class="katex-inline">$x=Cy$</span>（<span class="katex-inline">$C$</span> 可逆），则</p>
      <p>$$f=x^{\mathrm T}Ax=(Cy)^{\mathrm T}A(Cy)=y^{\mathrm T}(C^{\mathrm T}AC)y.$$</p>
      <p>新矩阵 <span class="katex-inline">$B=C^{\mathrm T}AC$</span> 与原矩阵 <span class="katex-inline">$A$</span> <strong>合同</strong>。合同保持对称性、秩与正负惯性指数。</p>
    </div>

    <h3 id="ch5-2">5.2 化标准形：配方法与正交变换法 <span class="tag">两条路线</span></h3>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:18%">方法</th><th>做法</th><th>得到的标准形</th><th>适用场景</th></tr></thead>
        <tbody>
          <tr><td><strong>配方法</strong></td><td>逐個变量配方，令新变量为“括号内的线性式”</td><td>系数不一定是特征值</td><td>只要求标准形/判断正定；计算快</td></tr>
          <tr><td><strong>正交变换法</strong></td><td>求 <span class="katex-inline">$A$</span> 的特征值与标准正交特征向量，令 <span class="katex-inline">$x=Qy$</span></td><td>系数恰为特征值</td><td>题目要求“正交变换”或需要保持几何形状</td></tr>
        </tbody>
      </table>
    </div>
    <div class="callout tip">
      <div class="co-title"><span class="ico">✓</span>配方法的三条规则</div>
      <ol class="tight">
        <li>先集中处理含 <span class="katex-inline">$x_1$</span> 的所有项，配成完全平方；</li>
        <li>若 <span class="katex-inline">$x_1^2$</span> 系数为 0，先找一个含平方项的变量（如 <span class="katex-inline">$x_2$</span>）处理，或先做变量交换；</li>
        <li>每次配方后，令新变量为括号内的线性式，必须保证替换矩阵<strong>可逆</strong>（三角矩阵，对角线为 1，天然可逆）。</li>
      </ol>
    </div>
    <div class="formula-card">
      <div class="fc-label">ORTHOGONAL</div>
      <div class="fc-title">正交变换法</div>
      <p>因 <span class="katex-inline">$A$</span> 实对称，存在正交矩阵 <span class="katex-inline">$Q$</span> 使 <span class="katex-inline">$Q^{\mathrm T}AQ=\Lambda=\diag(\lambda_1,\dots,\lambda_n)$</span>。令 <span class="katex-inline">$x=Qy$</span>，则</p>
      <p>$$f=\lambda_1y_1^2+\lambda_2y_2^2+\cdots+\lambda_ny_n^2.$$</p>
      <p>这里 <span class="katex-inline">$Q$</span> 的列必须是<strong>标准正交特征向量</strong>，且顺序与 <span class="katex-inline">$\lambda_i$</span> 一致。</p>
    </div>

    <h3 id="ch5-3">5.3 惯性定理与规范形 <span class="tag">标准形不唯一，但“正负个数”唯一</span></h3>
    <div class="formula-card">
      <div class="fc-label">SYLVESTER'S LAW</div>
      <div class="fc-title">惯性定理</div>
      <p>二次型的标准形中，正平方项个数 <span class="katex-inline">$p$</span> 与负平方项个数 <span class="katex-inline">$q$</span> 由二次型本身唯一确定，与所用的可逆线性替换无关。</p>
      <p><span class="katex-inline">$p$</span> 称为<strong>正惯性指数</strong>，<span class="katex-inline">$q$</span> 称为<strong>负惯性指数</strong>，<span class="katex-inline">$p-q$</span> 称为<strong>符号差</strong>，且</p>
      <p>$$p+q=r(A).$$</p>
      <p>进一步，可化为<strong>规范形</strong></p>
      <p>$$f=y_1^2+\cdots+y_p^2-y_{p+1}^2-\cdots-y_{p+q}^2.$$</p>
    </div>
    <div class="formula-card">
      <div class="fc-label">CONGRUENCE</div>
      <div class="fc-title">合同判定</div>
      <p>两个实对称矩阵 <span class="katex-inline">$A,B$</span> 合同 <span class="katex-inline">$\iff$</span> 它们有相同的秩和相同的正、负惯性指数。</p>
      <p>等价地，<span class="katex-inline">$A$</span> 与 <span class="katex-inline">$B$</span> 都合同于同一个规范形 <span class="katex-inline">$\diag(E_p,-E_q,0)$</span>。</p>
    </div>
    <div class="callout memo">
      <div class="co-title"><span class="ico">记</span>特征值符号 = 惯性指数</div>
      <p>对实对称矩阵，正特征值的个数就是 <span class="katex-inline">$p$</span>，负特征值的个数就是 <span class="katex-inline">$q$</span>。所以“用正交变换化标准形”后，数一数系数的正负，立刻得到惯性指数；反之，知道惯性指数也能判断两个矩阵是否合同。</p>
    </div>

    <h3 id="ch5-4">5.4 正定二次型 <span class="tag">最重要的判定</span></h3>
    <div class="formula-card">
      <div class="fc-label">POSITIVE DEFINITE</div>
      <div class="fc-title">正定的定义与等价条件</div>
      <p>若对任意 <span class="katex-inline">$x\neq0$</span>，都有 <span class="katex-inline">$f(x)=x^{\mathrm T}Ax>0$</span>，则称二次型<strong>正定</strong>，矩阵 <span class="katex-inline">$A$</span> 称为正定矩阵。</p>
      <p>以下条件等价：</p>
      <ul class="tight">
        <li><span class="katex-inline">$A$</span> 的特征值全为正；</li>
        <li><span class="katex-inline">$A$</span> 的<strong>所有顺序主子式</strong>全为正（Sylvester 判别法）；</li>
        <li><span class="katex-inline">$A$</span> 合同于单位矩阵 <span class="katex-inline">$E$</span>；</li>
        <li>存在可逆矩阵 <span class="katex-inline">$C$</span>，使 <span class="katex-inline">$A=C^{\mathrm T}C$</span>；</li>
        <li>正惯性指数 <span class="katex-inline">$p=n$</span>。</li>
      </ul>
    </div>
    <div class="formula-card">
      <div class="fc-label">OTHER DEFINITENESS</div>
      <div class="fc-title">负定、半正定</div>
      <p><strong>负定</strong>：对任意 <span class="katex-inline">$x\neq0$</span>，<span class="katex-inline">$x^{\mathrm T}Ax<0$</span>。等价于 <span class="katex-inline">$-A$</span> 正定，也等价于奇数阶顺序主子式为负、偶数阶为正。</p>
      <p><strong>半正定</strong>：对任意 <span class="katex-inline">$x$</span>，<span class="katex-inline">$x^{\mathrm T}Ax\ge0$</span>。等价于特征值全非负，也等价于<strong>所有主子式</strong>（不只是顺序主子式）全非负。</p>
      <p><strong>不定</strong>：既有正特征值又有负特征值，即 <span class="katex-inline">$p>0,q>0$</span>。</p>
    </div>
    <div class="callout warn">
      <div class="co-title"><span class="ico">!</span>正定判定的四个坑</div>
      <ul class="tight">
        <li>只算 <span class="katex-inline">$|A|>0$</span> <strong>不够</strong>，必须所有顺序主子式都 <span class="katex-inline">$>0$</span>；</li>
        <li>“顺序主子式”必须从左上角开始，取 <span class="katex-inline">$1,2,\dots,n$</span> 阶；不能跳着取；</li>
        <li>半正定要看<strong>所有</strong>主子式，不能只看顺序主子式；</li>
        <li>正定矩阵不要求每个元素都为正。例如 <span class="katex-inline">$\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$</span> 正定，但含负元素。</li>
      </ul>
    </div>

    <h3 id="ch5-5">5.5 应用与几何 <span class="tag">从二次型看形状</span></h3>
    <ul>
      <li><strong>二次曲面分类</strong>：<span class="katex-inline">$x^{\mathrm T}Ax=1$</span> 的形状由 <span class="katex-inline">$A$</span> 的特征值符号决定：全正为椭球面，有正有负为双曲面，出现零特征值为抛物/柱面。</li>
      <li><strong>多元函数极值</strong>：驻点处 Hessian 矩阵正定 <span class="katex-inline">$\Rightarrow$</span> 极小值；负定 <span class="katex-inline">$\Rightarrow$</span> 极大值；不定 <span class="katex-inline">$\Rightarrow$</span> 鞍点。</li>
      <li><strong>最小二乘</strong>：<span class="katex-inline">$A^{\mathrm T}A$</span> 半正定；当 <span class="katex-inline">$A$</span> 列满秩时正定。</li>
    </ul>
    <div class="callout link">
      <div class="co-title"><span class="ico">↔</span>与第 4 章的“同与不同”</div>
      <p><strong>相同</strong>：都用实对称矩阵，都通过换基把矩阵变对角。</p>
      <p><strong>不同</strong>：相似要求 <span class="katex-inline">$P^{-1}AP$</span>，保持特征值；合同要求 <span class="katex-inline">$C^{\mathrm T}AC$</span>，只保持惯性指数。正交相似是两者的交集：<span class="katex-inline">$Q^{\mathrm T}AQ=Q^{-1}AQ$</span>，既相似又合同，特征值不变。</p>
    </div>

    <details class="example">
      <summary><span class="ex-label">例 5.1</span>正交变换化标准形</summary>
      <div class="ex-body">
        <p>用正交变换化 <span class="katex-inline">$f=2x_1^2+2x_1x_2+2x_2^2$</span> 为标准形。</p>
        <p><span class="sol-label">解</span>二次型矩阵 <span class="katex-inline">$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$</span>，特征值 <span class="katex-inline">$3,1$</span>，标准正交特征向量为 <span class="katex-inline">$\frac1{\sqrt2}(1,1)^{\mathrm T}$</span> 与 <span class="katex-inline">$\frac1{\sqrt2}(-1,1)^{\mathrm T}$</span>。</p>
        <p>令 <span class="katex-inline">$x=Qy$</span>，其中 <span class="katex-inline">$Q=\frac1{\sqrt2}\begin{pmatrix}1&-1\\1&1\end{pmatrix}$</span>，则</p>
        <p>$$f=3y_1^2+y_2^2.$$</p>
        <p><strong>检查：</strong>特征值即标准形系数；<span class="katex-inline">$Q^{\mathrm T}Q=E$</span>。</p>
      </div>
    </details>

    <details class="example">
      <summary><span class="ex-label">例 5.2</span>配方法化标准形</summary>
      <div class="ex-body">
        <p>化 <span class="katex-inline">$f=x_1^2+2x_2^2+3x_3^2+2x_1x_2+2x_1x_3$</span> 为标准形，并判断正定性。</p>
        <p><span class="sol-label">解</span>先集中含 <span class="katex-inline">$x_1$</span> 的项：</p>
        <p>$$f=(x_1+x_2+x_3)^2+x_2^2+2x_3^2-2x_2x_3=(x_1+x_2+x_3)^2+(x_2-x_3)^2+x_3^2.$$</p>
        <p>令</p>
        <p>$$y_1=x_1+x_2+x_3,\quad y_2=x_2-x_3,\quad y_3=x_3,$$</p>
        <p>则 <span class="katex-inline">$f=y_1^2+y_2^2+y_3^2$</span>，正惯性指数 <span class="katex-inline">$p=3$</span>，故正定。</p>
        <p><strong>检查：</strong>由 <span class="katex-inline">$y_1=x_1+x_2+x_3,\ y_2=x_2-x_3,\ y_3=x_3$</span> 反解，得 <span class="katex-inline">$x_1=y_1-y_2-2y_3,\ x_2=y_2+y_3,\ x_3=y_3$</span>，故替换矩阵 <span class="katex-inline">$C=\begin{pmatrix}1&-1&-2\\0&1&1\\0&0&1\end{pmatrix}$</span>，其行列式为 <span class="katex-inline">$1$</span>，确实可逆。</p>
      </div>
    </details>

    <details class="example">
      <summary><span class="ex-label">例 5.3</span>含参数的正定判定</summary>
      <div class="ex-body">
        <p>设 <span class="katex-inline">$A=\begin{pmatrix}1&1&0\\1&t&1\\0&1&1\end{pmatrix}$</span>，问 <span class="katex-inline">$t$</span> 取何值时 <span class="katex-inline">$A$</span> 正定？</p>
        <p><span class="sol-label">解</span>顺序主子式：</p>
        <p>$$\Delta_1=1>0,\qquad \Delta_2=\begin{vmatrix}1&1\\1&t\end{vmatrix}=t-1,\qquad \Delta_3=|A|=t-2.$$</p>
        <p>正定要求 <span class="katex-inline">$\Delta_2>0$</span> 且 <span class="katex-inline">$\Delta_3>0$</span>，即 <span class="katex-inline">$t>1$</span> 且 <span class="katex-inline">$t>2$</span>，所以 <span class="katex-inline">$t>2$</span>。</p>
        <p><strong>点评：</strong>三个条件取交集，不要只解最后一个。</p>
      </div>
    </details>

    <details class="example">
      <summary><span class="ex-label">例 5.4</span>合同但不相似</summary>
      <div class="ex-body">
        <p>设 <span class="katex-inline">$A=\diag(1,1,-1)$</span>，<span class="katex-inline">$B=\diag(2,3,-5)$</span>，判断它们是否合同、是否相似。</p>
        <p><span class="sol-label">解</span>两者都是实对称矩阵，秩都为 <span class="katex-inline">$3$</span>，正惯性指数都为 <span class="katex-inline">$2$</span>，负惯性指数都为 <span class="katex-inline">$1$</span>，故<strong>合同</strong>（取 <span class="katex-inline">$C=\diag(\sqrt2,\sqrt3,\sqrt5)$</span> 即可）。</p>
        <p>但特征值不同（<span class="katex-inline">$1,1,-1$</span> 与 <span class="katex-inline">$2,3,-5$</span>），故<strong>不相似</strong>。</p>
        <p><strong>点评：</strong>“合同看惯性，相似看特征值”。这是综合题最爱设的陷阱。</p>
      </div>
    </details>

    <div class="callout warn">
      <div class="co-title"><span class="ico">!</span>本章易错清单</div>
      <ul class="tight">
        <li>交叉项系数写矩阵时要除以 <span class="katex-inline">$2$</span>；</li>
        <li>“正交变换”得到的标准形系数是特征值，“配方法”得到的不是；</li>
        <li>合同只保持秩与惯性指数，不保持特征值；相似保持特征值，但不一定合同；</li>
        <li>正定看顺序主子式，半正定看所有主子式；</li>
        <li>正定矩阵的主对角元必为正，但非对角元可以为负；</li>
        <li>用正交变换时，<span class="katex-inline">$Q$</span> 的列必须单位正交，且与 <span class="katex-inline">$\Lambda$</span> 的顺序一致。</li>
      </ul>
    </div>

    <div class="chapter-foot">
      <h4>本章小结 · 一句话带走</h4>
      <p>二次型 = 对称矩阵的“二次型版本”；化标准形 = 合同化简；惯性定理告诉你“正负平方项的个数”是本质；正定 = 所有方向都“向上弯”。</p>
      <div class="links">
        <a href="#ch6-2">跨章：三种等价关系</a>
        <a href="#ch6-7">跨章：三种标准形</a>
        <a href="#ch7">下一章：题型与易错</a>
      </div>
    </div>
  </div>
</section>
"""