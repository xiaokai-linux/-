# -*- coding: utf-8 -*-
"""第 2 章 矩阵。"""

HTML = r"""
<section class="section" id="ch2">
  <div class="sec-head">
    <div class="chapter-no">02</div>
    <div>
      <div class="chapter-tag">Chapter 02 · Matrix</div>
      <h2>矩阵 <span class="en">Matrix</span></h2>
    </div>
  </div>
  <p class="sec-lead">
    矩阵是线性代数的“语言”：它把线性方程组、线性变换、向量组之间的关系压缩成一张表。
    本章的核心不是背运算规则，而是理解<strong>三种“化简”</strong>——初等变换、求逆、分块——以及贯穿全书的<strong>秩</strong>。
  </p>

  <div class="callout link">
    <div class="co-title"><span class="ico">↔</span>本章在全局中的位置</div>
    <p>第 1 章用行列式判断“方阵是否可逆”，本章给出<strong>可逆的构造</strong>（<span class="katex-inline">$A^{-1}=A^*/|A|$</span>）与<strong>可逆的算法</strong>（初等变换）。第 3 章把矩阵的列看成向量，用秩研究方程组；第 4 章研究“换基”下的矩阵（相似）；第 5 章研究“合同”下的矩阵。矩阵是所有这些问题的共同载体。</p>
  </div>

  <div class="prose">
    <h3 id="ch2-1">2.1 运算与代数结构 <span class="tag">先接受“不交换”</span></h3>
    <p>矩阵的加法、数乘、乘法都按“线性”的方式定义。真正需要适应的是乘法：</p>
    <div class="formula-card">
      <div class="fc-label">MULTIPLICATION</div>
      <div class="fc-title">矩阵乘法：行乘列</div>
      <p>设 <span class="katex-inline">$A=(a_{ij})_{m\times s}$</span>，<span class="katex-inline">$B=(b_{ij})_{s\times n}$</span>，则 <span class="katex-inline">$C=AB=(c_{ij})_{m\times n}$</span>，其中</p>
      <p>$$c_{ij}=\sum_{k=1}^{s}a_{ik}b_{kj}.$$</p>
      <p>左矩阵的<strong>列数</strong>必须等于右矩阵的<strong>行数</strong>；结果的第 <span class="katex-inline">$i$</span> 行第 <span class="katex-inline">$j$</span> 列 = 左第 <span class="katex-inline">$i$</span> 行与右第 <span class="katex-inline">$j$</span> 列的内积。</p>
    </div>
    <div class="callout warn">
      <div class="co-title"><span class="ico">!</span>矩阵乘法“四不”</div>
      <ul class="tight">
        <li><strong>不交换</strong>：一般 <span class="katex-inline">$AB\neq BA$</span>；</li>
        <li><strong>不消去</strong>：<span class="katex-inline">$AB=AC$</span> 且 <span class="katex-inline">$A\neq0$</span>，推不出 <span class="katex-inline">$B=C$</span>（除非 <span class="katex-inline">$A$</span> 可逆）；</li>
        <li><strong>零因子</strong>：<span class="katex-inline">$AB=0$</span> 推不出 <span class="katex-inline">$A=0$</span> 或 <span class="katex-inline">$B=0$</span>；</li>
        <li><strong>幂不展开</strong>：一般 <span class="katex-inline">$(AB)^2\neq A^2B^2$</span>，<span class="katex-inline">$(A+B)^2\neq A^2+2AB+B^2$</span>。</li>
      </ul>
    </div>
    <p>常用运算律：</p>
    <div class="formula-card grid2">
      <div class="fc-label">ALGEBRA</div>
      <div class="fc-title">转置与乘积</div>
      <p><span class="katex-inline">$(A+B)^{\mathrm T}=A^{\mathrm T}+B^{\mathrm T}$</span></p>
      <p><span class="katex-inline">$(AB)^{\mathrm T}=B^{\mathrm T}A^{\mathrm T}$</span></p>
      <p><span class="katex-inline">$(kA)^{\mathrm T}=kA^{\mathrm T}$</span></p>
      <p><span class="katex-inline">$(A^{\mathrm T})^{\mathrm T}=A$</span></p>
    </div>
    <p>若 <span class="katex-inline">$A^{\mathrm T}=A$</span>，称 <span class="katex-inline">$A$</span> 为<strong>对称矩阵</strong>；若 <span class="katex-inline">$A^{\mathrm T}=-A$</span>，称为<strong>反对称矩阵</strong>。若 <span class="katex-inline">$A^{\mathrm T}A=AA^{\mathrm T}=E$</span>，称 <span class="katex-inline">$A$</span> 为<strong>正交矩阵</strong>，此时 <span class="katex-inline">$A^{-1}=A^{\mathrm T}$</span>，且列（行）向量构成标准正交组。正交矩阵会在第 4、5 章反复出现。</p>
    <div class="callout memo">
      <div class="co-title"><span class="ico">记</span>方阵幂的化简</div>
      <p>若 <span class="katex-inline">$A=P\Lambda P^{-1}$</span>，则 <span class="katex-inline">$A^k=P\Lambda^kP^{-1}$</span>。这是第 4 章“对角化”的直接动机：把“反复相乘”变成“对角元各自乘方”。若 <span class="katex-inline">$A$</span> 不可对角化，则要借助 Jordan 标准形或递推规律。</p>
    </div>

    <h3 id="ch2-2">2.2 逆矩阵 <span class="tag">存在性、公式、性质</span></h3>
    <div class="formula-card">
      <div class="fc-label">INVERSE</div>
      <div class="fc-title">逆矩阵的定义与判定</div>
      <p>若存在同阶方阵 <span class="katex-inline">$B$</span> 使 <span class="katex-inline">$AB=BA=E$</span>，则称 <span class="katex-inline">$A$</span> 可逆，<span class="katex-inline">$B=A^{-1}$</span>。逆矩阵若存在则唯一。</p>
      <p>$$A\ \text{invertible}\iff |A|\neq0\iff r(A)=n\iff Ax=0\ \text{only zero solution}.$$</p>
      <p>当 <span class="katex-inline">$|A|\neq0$</span> 时，<span class="katex-inline">$A^{-1}=\dfrac{1}{|A|}A^*$</span>。</p>
    </div>
    <div class="formula-card">
      <div class="fc-label">PROPERTIES</div>
      <div class="fc-title">逆矩阵的运算性质</div>
      <p><span class="katex-inline">$(A^{-1})^{-1}=A$</span>，<span class="katex-inline">$(kA)^{-1}=\dfrac1kA^{-1}\ (k\neq0)$</span>，</p>
      <p><span class="katex-inline">$(AB)^{-1}=B^{-1}A^{-1}$</span>，<span class="katex-inline">$(A^{\mathrm T})^{-1}=(A^{-1})^{\mathrm T}$</span>，</p>
      <p><span class="katex-inline">$|A^{-1}|=\dfrac{1}{|A|}$</span>，<span class="katex-inline">$(A^*)^{-1}=(A^{-1})^*=\dfrac{1}{|A|}A$</span>。</p>
      <p><strong>顺序反转</strong>是重点：穿脱原则——“先穿的后脱”，<span class="katex-inline">$(ABC)^{-1}=C^{-1}B^{-1}A^{-1}$</span>。</p>
    </div>
    <p>求逆的三条路：</p>
    <ol>
      <li><strong>二阶公式</strong>：<span class="katex-inline">$\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\dfrac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$</span>（主对角互换、副对角变号）。</li>
      <li><strong>伴随矩阵</strong>：<span class="katex-inline">$A^{-1}=A^*/|A|$</span>，适合 <span class="katex-inline">$2\times2$</span>、<span class="katex-inline">$3\times3$</span> 或理论推导。</li>
      <li><strong>初等变换</strong>：<span class="katex-inline">$(A\mid E)\xrightarrow{\text{row ops}}(E\mid A^{-1})$</span>，适合阶数较高或数值计算。</li>
    </ol>
    <div class="callout warn">
      <div class="co-title"><span class="ico">!</span>伴随矩阵的秩，别只会算不会用</div>
      <p><span class="katex-inline">$r(A^*)=\begin{cases}n,&r(A)=n,\\1,&r(A)=n-1,\\0,&r(A)\le n-2.\end{cases}$</span></p>
      <p>用途：题目给出 <span class="katex-inline">$r(A)=n-1$</span> 时，立刻知道 <span class="katex-inline">$A^*\neq0$</span> 但 <span class="katex-inline">$A^*$</span> 的列都是 <span class="katex-inline">$Ax=0$</span> 的解，于是 <span class="katex-inline">$A^*$</span> 的列空间就是 <span class="katex-inline">$A$</span> 的零空间。</p>
    </div>

    <h3 id="ch2-3">2.3 初等变换与初等矩阵 <span class="tag">统一所有算法的“刀”</span></h3>
    <p>三类初等行变换：交换两行、某行乘非零数、某行加另一行的倍数。对单位矩阵做一次同样的变换，得到<strong>初等矩阵</strong> <span class="katex-inline">$E_{ij},E_i(k),E_{ij}(k)$</span>。</p>
    <div class="formula-card">
      <div class="fc-label">KEY IDEA</div>
      <div class="fc-title">左行右列</div>
      <p>对 <span class="katex-inline">$A$</span> 做一次初等<strong>行</strong>变换，等价于左乘相应的初等矩阵；做一次初等<strong>列</strong>变换，等价于右乘相应的初等矩阵。</p>
      <p>初等矩阵都可逆，且逆仍是同类型初等矩阵：<span class="katex-inline">$E_{ij}^{-1}=E_{ij}$</span>，<span class="katex-inline">$E_i(k)^{-1}=E_i(1/k)$</span>，<span class="katex-inline">$E_{ij}(k)^{-1}=E_{ij}(-k)$</span>。</p>
    </div>
    <p>由此得到四个“统一”：</p>
    <div class="kp-grid">
      <div class="kp"><b>求逆</b><span><span class="katex-inline">$(A\mid E)\to(E\mid A^{-1})$</span>；因为一串行变换等价于左乘 <span class="katex-inline">$P$</span>，<span class="katex-inline">$PA=E$</span> 即 <span class="katex-inline">$P=A^{-1}$</span>。</span></div>
      <div class="kp"><b>求秩</b><span>行变换不改变秩，把矩阵化成行阶梯形，非零行数即秩。</span></div>
      <div class="kp"><b>解方程</b><span>对增广矩阵 <span class="katex-inline">$(A\mid b)$</span> 行变换，不改变解集。</span></div>
      <div class="kp"><b>矩阵等价</b><span>若 <span class="katex-inline">$A$</span> 经行、列变换化为 <span class="katex-inline">$B$</span>，则存在可逆 <span class="katex-inline">$P,Q$</span> 使 <span class="katex-inline">$PAQ=B$</span>。</span></div>
    </div>
    <div class="callout tip">
      <div class="co-title"><span class="ico">✓</span>行变换到底改变了什么？</div>
      <p>行变换保持<strong>行空间</strong>与<strong>秩</strong>，也保持<strong>列向量之间的线性关系</strong>（因为 <span class="katex-inline">$Ax=0\iff PAx=0$</span>），但<strong>不保持列空间本身</strong>。所以：求秩、解方程、找列向量的极大无关组都可以用行变换；但“列空间的具体向量”不能直接由行变换后的矩阵读出。这一点在第 3 章“求极大无关组”时非常关键。</p>
    </div>
    <div class="formula-card">
      <div class="fc-label">CANONICAL FORM</div>
      <div class="fc-title">等价标准形</div>
      <p>任意 <span class="katex-inline">$m\times n$</span> 矩阵 <span class="katex-inline">$A$</span> 都等价于</p>
      <p>$$\begin{pmatrix}E_r&0\\0&0\end{pmatrix}_{m\times n},\qquad r=r(A).$$</p>
      <p>两个同型矩阵等价 <span class="katex-inline">$\iff$</span> 它们有相同的秩。</p>
    </div>

    <h3 id="ch2-4">2.4 分块矩阵 <span class="tag">把大问题拆成小块</span></h3>
    <p>分块矩阵的加法、数乘、乘法与普通矩阵形式相同，只要<strong>分块尺寸匹配</strong>。乘法时，左矩阵列的分法与右矩阵行的分法必须一致。</p>
    <div class="formula-card">
      <div class="fc-label">BLOCK FORMULAS</div>
      <div class="fc-title">常用分块结论</div>
      <p>$$\begin{pmatrix}A&0\\0&B\end{pmatrix}^{-1}=\begin{pmatrix}A^{-1}&0\\0&B^{-1}\end{pmatrix},\qquad \begin{pmatrix}0&A\\B&0\end{pmatrix}^{-1}=\begin{pmatrix}0&B^{-1}\\A^{-1}&0\end{pmatrix}.$$</p>
      <p>$$\begin{vmatrix}A&0\\0&B\end{vmatrix}=|A||B|,\qquad \begin{vmatrix}A&C\\0&B\end{vmatrix}=|A||B|.$$</p>
      <p>$$r\begin{pmatrix}A&0\\0&B\end{pmatrix}=r(A)+r(B),\qquad r\begin{pmatrix}A&C\\0&B\end{pmatrix}\ge r(A)+r(B).$$</p>
    </div>
    <p>分块矩阵的转置：先转置每个子块，再把子块的位置转置，即 <span class="katex-inline">$\begin{pmatrix}A&B\\C&D\end{pmatrix}^{\mathrm T}=\begin{pmatrix}A^{\mathrm T}&C^{\mathrm T}\\B^{\mathrm T}&D^{\mathrm T}\end{pmatrix}$</span>。</p>
    <div class="callout memo">
      <div class="co-title"><span class="ico">记</span>分块矩阵的“秩可加性”</div>
      <p>分块对角矩阵的秩等于各块秩之和。这一条在证明秩不等式、讨论解空间直和时非常好用：把大空间拆成互不干扰的小空间，维数直接相加。</p>
    </div>

    <h3 id="ch2-5">2.5 矩阵的秩 <span class="tag">全书最重要的数</span></h3>
    <div class="formula-card">
      <div class="fc-label">RANK</div>
      <div class="fc-title">三种等价定义</div>
      <ul class="tight">
        <li><strong>子式定义</strong>：最高阶非零子式的阶数；</li>
        <li><strong>行阶梯定义</strong>：行阶梯形矩阵中非零行的行数；</li>
        <li><strong>向量定义</strong>：列向量组的极大无关组所含向量个数（也等于行向量组的秩）。</li>
      </ul>
      <p>核心事实：<strong>行秩 = 列秩</strong>，所以统称矩阵的秩 <span class="katex-inline">$r(A)$</span>。</p>
    </div>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:37%">秩的结论</th><th>内容</th><th>使用场景</th></tr></thead>
        <tbody>
          <tr><td>初等变换不变</td><td><span class="katex-inline">$r(PAQ)=r(A)$</span>（<span class="katex-inline">$P,Q$</span> 可逆）</td><td>化行阶梯、求秩、等价标准形</td></tr>
          <tr><td>转置不变</td><td><span class="katex-inline">$r(A^{\mathrm T})=r(A)$</span></td><td>行秩 = 列秩</td></tr>
          <tr><td>加法上界</td><td><span class="katex-inline">$r(A+B)\le r(A)+r(B)$</span></td><td>证明秩不等式</td></tr>
          <tr><td>乘法上界</td><td><span class="katex-inline">$r(AB)\le\min\{r(A),r(B)\}$</span></td><td>判断乘积是否可能满秩</td></tr>
          <tr><td>Sylvester 下界</td><td><span class="katex-inline">$r(AB)\ge r(A)+r(B)-n$</span>（<span class="katex-inline">$A$</span> 为 <span class="katex-inline">$m\times n$</span>，<span class="katex-inline">$B$</span> 为 <span class="katex-inline">$n\times s$</span>）</td><td>已知两个秩，估计乘积秩</td></tr>
          <tr><td>零积</td><td><span class="katex-inline">$AB=0\Rightarrow r(A)+r(B)\le n$</span></td><td>伴随矩阵、解空间、幂等矩阵</td></tr>
          <tr><td>Gram 矩阵</td><td><span class="katex-inline">$r(A^{\mathrm T}A)=r(A)$</span>（实矩阵）</td><td>最小二乘、正定性</td></tr>
          <tr><td>分块对角</td><td><span class="katex-inline">$r(\diag(A,B))=r(A)+r(B)$</span></td><td>直和、解空间分解</td></tr>
        </tbody>
      </table>
    </div>
    <div class="callout tip">
      <div class="co-title"><span class="ico">✓</span>秩不等式的“空间解释”</div>
      <p>把 <span class="katex-inline">$A$</span> 看成线性映射 <span class="katex-inline">$x\mapsto Ax$</span>，<span class="katex-inline">$r(A)$</span> 就是像空间 <span class="katex-inline">$\operatorname{Im}A$</span> 的维数。于是：</p>
      <ul class="tight">
        <li><span class="katex-inline">$\operatorname{Im}(A+B)\subseteq\operatorname{Im}A+\operatorname{Im}B$</span>，取维数得 <span class="katex-inline">$r(A+B)\le r(A)+r(B)$</span>；</li>
        <li><span class="katex-inline">$\operatorname{Im}(AB)\subseteq\operatorname{Im}A$</span>，得 <span class="katex-inline">$r(AB)\le r(A)$</span>；</li>
        <li><span class="katex-inline">$AB=0$</span> 表示 <span class="katex-inline">$\operatorname{Im}B\subseteq\ker A$</span>，取维数得 <span class="katex-inline">$r(B)\le n-r(A)$</span>。</li>
      </ul>
      <p>记住这三句话，比死背公式更稳。</p>
    </div>
    <div class="callout warn">
      <div class="co-title"><span class="ico">!</span>秩的常见误判</div>
      <ul class="tight">
        <li><span class="katex-inline">$r(A+B)$</span> 不一定等于 <span class="katex-inline">$r(A)+r(B)$</span>，可能更小；</li>
        <li><span class="katex-inline">$r(AB)$</span> 可能远小于 <span class="katex-inline">$\min\{r(A),r(B)\}$</span>，不能由“两个都满秩”直接推出乘积满秩（除非其中一个可逆）；</li>
        <li><span class="katex-inline">$r(A)=r$</span> 只说明有 <span class="katex-inline">$r$</span> 个独立方向，不说明具体是哪些行/列；</li>
        <li>行变换不改变秩，但会改变列空间，不要拿变换后的列向量当原列向量。</li>
      </ul>
    </div>

    <h3 id="ch2-6">2.6 矩阵方程与可解性 <span class="tag">把方程组推广到“未知矩阵”</span></h3>
    <p>形如 <span class="katex-inline">$AX=B$</span>、<span class="katex-inline">$XA=B$</span>、<span class="katex-inline">$AXB=C$</span> 的方程，处理原则是<strong>先判断可逆，再解出未知矩阵</strong>；若不可逆，则转化为列向量方程组，用秩判断。</p>
    <div class="formula-card">
      <div class="fc-label">SOLVABILITY</div>
      <div class="fc-title"><span class="katex-inline">$AX=B$</span> 有解的条件</div>
      <p>设 <span class="katex-inline">$A$</span> 为 <span class="katex-inline">$m\times n$</span>，<span class="katex-inline">$B$</span> 为 <span class="katex-inline">$m\times s$</span>。则</p>
      <p>$$AX=B\ \text{is solvable}\iff r(A)=r(A\mid B)\iff \operatorname{Im}B\subseteq\operatorname{Im}A.$$</p>
      <p>当 <span class="katex-inline">$A$</span> 可逆（必为方阵）时，<span class="katex-inline">$X=A^{-1}B$</span>，且解唯一。</p>
      <p>若 <span class="katex-inline">$A$</span> 不可逆但 <span class="katex-inline">$r(A)=r(A\mid B)=r<n$</span>，则有无穷多解，通解可写成“一个特解矩阵 + 齐次解矩阵”。</p>
    </div>
    <p>对于 <span class="katex-inline">$XA=B$</span>，两边转置得 <span class="katex-inline">$A^{\mathrm T}X^{\mathrm T}=B^{\mathrm T}$</span>，转化为前一种情形；若 <span class="katex-inline">$A$</span> 可逆，也可直接右乘 <span class="katex-inline">$A^{-1}$</span> 得 <span class="katex-inline">$X=BA^{-1}$</span>。<strong>注意左右乘的顺序不能反。</strong></p>

    <details class="example">
      <summary><span class="ex-label">例 2.1</span>二阶矩阵求逆与伴随矩阵</summary>
      <div class="ex-body">
        <p>设 <span class="katex-inline">$A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$</span>，求 <span class="katex-inline">$A^*$</span> 与 <span class="katex-inline">$A^{-1}$</span>。</p>
        <p><span class="sol-label">解</span><span class="katex-inline">$|A|=1\cdot4-2\cdot3=-2$</span>。由二阶公式，<span class="katex-inline">$A^*=\begin{pmatrix}4&-2\\-3&1\end{pmatrix}$</span>，故</p>
        <p>$$A^{-1}=\frac{1}{-2}\begin{pmatrix}4&-2\\-3&1\end{pmatrix}=\begin{pmatrix}-2&1\\[1pt]\frac32&-\frac12\end{pmatrix}.$$</p>
        <p><strong>检查：</strong><span class="katex-inline">$AA^{-1}=E$</span>，且 <span class="katex-inline">$|A^{-1}|=-1/2=1/|A|$</span>。</p>
      </div>
    </details>

    <details class="example">
      <summary><span class="ex-label">例 2.2</span>矩阵方程：先移项，再求逆</summary>
      <div class="ex-body">
        <p>设 <span class="katex-inline">$A=\begin{pmatrix}1&2\\1&3\end{pmatrix}$</span>，<span class="katex-inline">$AX=A+E$</span>，求 <span class="katex-inline">$X$</span>。</p>
        <p><span class="sol-label">解</span>因为 <span class="katex-inline">$|A|=1\neq0$</span>，所以 <span class="katex-inline">$X=E+A^{-1}$</span>。由二阶公式 <span class="katex-inline">$A^{-1}=\begin{pmatrix}3&-2\\-1&1\end{pmatrix}$</span>，故</p>
        <p>$$X=\begin{pmatrix}1&0\\0&1\end{pmatrix}+\begin{pmatrix}3&-2\\-1&1\end{pmatrix}=\begin{pmatrix}4&-2\\-1&2\end{pmatrix}.$$</p>
        <p><strong>点评：</strong>先做<strong>矩阵代数</strong>（移项、提取公因子），再代入数值；不要一上来就硬乘。</p>
      </div>
    </details>

    <details class="example">
      <summary><span class="ex-label">例 2.3</span>含参数矩阵的秩</summary>
      <div class="ex-body">
        <p>讨论 <span class="katex-inline">$A=\begin{pmatrix}1&1&1\\1&a&1\\1&1&a\end{pmatrix}$</span> 的秩。</p>
        <p><span class="sol-label">解</span><span class="katex-inline">$|A|=(a-1)^2$</span>。</p>
        <ul class="tight">
          <li>当 <span class="katex-inline">$a\neq1$</span> 时，<span class="katex-inline">$|A|\neq0$</span>，<span class="katex-inline">$r(A)=3$</span>；</li>
          <li>当 <span class="katex-inline">$a=1$</span> 时，<span class="katex-inline">$A$</span> 为全 <span class="katex-inline">$1$</span> 矩阵，<span class="katex-inline">$r(A)=1$</span>。</li>
        </ul>
        <p><strong>点评：</strong>含参数矩阵的秩，先看行列式（若为方阵）分出“满秩/不满秩”，再对临界参数单独做行变换。这个矩阵在第 3 章还会作为方程组系数矩阵出现。</p>
      </div>
    </details>

    <details class="example">
      <summary><span class="ex-label">例 2.4</span>幂等矩阵的秩恒等式</summary>
      <div class="ex-body">
        <p>设 <span class="katex-inline">$A^2=A$</span>，证明 <span class="katex-inline">$r(A)+r(A-E)=n$</span>。</p>
        <p><span class="sol-label">证</span>由 <span class="katex-inline">$A(A-E)=0$</span>，得 <span class="katex-inline">$r(A)+r(A-E)\le n$</span>。另一方面，</p>
        <p>$$A-(A-E)=E\implies n=r(E)\le r(A)+r(A-E).$$</p>
        <p>两式夹逼，得 <span class="katex-inline">$r(A)+r(A-E)=n$</span>。<span class="katex-inline">$\square$</span></p>
        <p><strong>点评：</strong>“和的形式”用 <span class="katex-inline">$r(X+Y)\le r(X)+r(Y)$</span> 给上界，“积为零”用 <span class="katex-inline">$r(X)+r(Y)\le n$</span> 给另一个上界；再用 <span class="katex-inline">$E$</span> 的秩给下界。这是秩不等式证明的经典套路。</p>
      </div>
    </details>

    <div class="callout warn">
      <div class="co-title"><span class="ico">!</span>本章易错清单</div>
      <ul class="tight">
        <li><span class="katex-inline">$(AB)^{-1}=B^{-1}A^{-1}$</span>，顺序不能反；<span class="katex-inline">$(AB)^{\mathrm T}=B^{\mathrm T}A^{\mathrm T}$</span> 同理；</li>
        <li><span class="katex-inline">$A^*$</span> 是“代数余子式矩阵的转置”，不是原矩阵的转置；</li>
        <li><span class="katex-inline">$A$</span> 可逆时 <span class="katex-inline">$AB=AC\Rightarrow B=C$</span>，不可逆时不能消去；</li>
        <li>求逆时 <span class="katex-inline">$(A\mid E)\to(E\mid A^{-1})$</span> 只能做<strong>行</strong>变换；做列变换会破坏右边；</li>
        <li><span class="katex-inline">$r(AB)\le\min\{r(A),r(B)\}$</span> 是上界，不是等号；</li>
        <li>行变换保持列向量的线性关系，但不保持列空间本身。</li>
      </ul>
    </div>

    <div class="chapter-foot">
      <h4>本章小结 · 一句话带走</h4>
      <p>矩阵是“线性关系的表格”；可逆性由行列式判定，逆由伴随或初等变换求出；秩是矩阵的“信息条数”，它把矩阵、向量组、方程组三章锁在一起。</p>
      <div class="links">
        <a href="#ch3-3">下一章：向量组的秩</a>
        <a href="#ch3-5">跨章：秩与解的结构</a>
        <a href="#ch6-4">跨章：可逆的等价刻画</a>
      </div>
    </div>
  </div>
</section>
"""