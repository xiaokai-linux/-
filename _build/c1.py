# -*- coding: utf-8 -*-
"""第 1 章 行列式。"""

HTML = r"""
<section class="section" id="ch1">
  <div class="sec-head">
    <div class="chapter-no">01</div>
    <div>
      <div class="chapter-tag">Chapter 01 · Determinant</div>
      <h2>行列式 <span class="en">Determinant</span></h2>
    </div>
  </div>
  <p class="sec-lead">
    行列式是方阵的“标量指纹”：它用一个数回答“这个方阵可不可逆”“线性变换把体积放大了多少倍”。
    本章的计算技巧很多，但期末真正高频的只有三件事：<strong>用性质化三角形</strong>、<strong>按行/列展开</strong>、<strong>用行列式判定可逆与唯一解</strong>。
  </p>

  <div class="callout link">
    <div class="co-title"><span class="ico">↔</span>本章在全局中的位置</div>
    <p>行列式是第 2 章“逆矩阵”的判定器（<span class="katex-inline">$|A|\neq0\iff A$</span> 可逆），是第 3 章“克拉默法则”的前提，也是第 4 章“特征值乘积”的终点（<span class="katex-inline">$|A|=\prod\lambda_i$</span>）。它本身不是目的，而是<strong>把“矩阵是否退化”压缩成一个数</strong>。</p>
  </div>

  <div class="prose">
    <h3 id="ch1-1">1.1 定义与几何意义 <span class="tag">从面积到逆序数</span></h3>
    <p>二阶行列式来自“平行四边形面积”：</p>
    <p>$$\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc.$$</p>
    <p>三阶行列式可以用对角线法则，但<strong>四阶及以上没有对角线法则</strong>。一般 <span class="katex-inline">$n$</span> 阶行列式用逆序数定义：</p>
    <div class="formula-card">
      <div class="fc-label">DEFINITION</div>
      <div class="fc-title"><span class="katex-inline">$n$</span> 阶行列式</div>
      <p>$$|A|=\sum_{p_1p_2\cdots p_n}(-1)^{\tau(p_1p_2\cdots p_n)}\,a_{1p_1}a_{2p_2}\cdots a_{np_n},$$</p>
      <p>其中 <span class="katex-inline">$p_1p_2\cdots p_n$</span> 取遍 <span class="katex-inline">$1,2,\dots,n$</span> 的所有排列，<span class="katex-inline">$\tau(\cdot)$</span> 是该排列的逆序数。每一项都从<strong>不同行、不同列</strong>各取一个元素相乘，符号由列下标排列的奇偶性决定。</p>
    </div>
    <p>几何上，<span class="katex-inline">$|A|$</span> 是以 <span class="katex-inline">$A$</span> 的列向量为棱的平行多面体的<strong>有向体积</strong>。因此：</p>
    <ul>
      <li><span class="katex-inline">$|A|\neq0$</span>：列向量张成整个 <span class="katex-inline">$\R^n$</span>，变换不降维，方阵可逆；</li>
      <li><span class="katex-inline">$|A|=0$</span>：列向量“压扁”到低维空间，存在非零向量被映成零，方阵不可逆；</li>
      <li><span class="katex-inline">$|A|<0$</span>：变换还改变了定向（镜面翻转）。</li>
    </ul>
    <div class="callout memo">
      <div class="co-title"><span class="ico">记</span>三个“一眼看出”的行列式</div>
      <ul class="tight">
        <li><strong>三角行列式</strong>（上三角、下三角、对角）等于主对角线元素之积。</li>
        <li><strong>有一行（列）全为零</strong>，行列式为 <span class="katex-inline">$0$</span>。</li>
        <li><strong>两行（列）相同或成比例</strong>，行列式为 <span class="katex-inline">$0$</span>。</li>
      </ul>
    </div>

    <h3 id="ch1-2">1.2 八条性质：计算的真正武器 <span class="tag">化三角形 + 展开</span></h3>
    <p>行列式的性质不需要死记，抓住一句话：<strong>它是“按行（列）的多重线性、交替函数”</strong>。具体到计算，最常用的是“倍加不变”和“按行展开”。</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:22%">性质</th><th>表达式</th><th>使用要点</th></tr></thead>
        <tbody>
          <tr><td>转置不变</td><td><span class="katex-inline">$|A^{\mathrm T}|=|A|$</span></td><td>行与列的地位完全对称，按行不会就按列。</td></tr>
          <tr><td>换行变号</td><td>交换两行，行列式乘以 <span class="katex-inline">$-1$</span></td><td>每次交换都要记账，最后统一乘符号。</td></tr>
          <tr><td>倍乘提出</td><td>某行乘 <span class="katex-inline">$k$</span>，行列式乘 <span class="katex-inline">$k$</span></td><td>整个矩阵乘 <span class="katex-inline">$k$</span> 时，<span class="katex-inline">$|kA|=k^n|A|$</span>，不是 <span class="katex-inline">$k|A|$</span>。</td></tr>
          <tr><td>倍加不变</td><td>某行加上另一行的 <span class="katex-inline">$k$</span> 倍，行列式不变</td><td>最常用的“造零”手段，把矩阵化成三角形。</td></tr>
          <tr><td>两行相同</td><td><span class="katex-inline">$|A|=0$</span></td><td>两行成比例、有一行为零，同样为 <span class="katex-inline">$0$</span>。</td></tr>
          <tr><td>行可拆分</td><td><span class="katex-inline">$\begin{vmatrix}\alpha+\beta\\\gamma\end{vmatrix}=\begin{vmatrix}\alpha\\\gamma\end{vmatrix}+\begin{vmatrix}\beta\\\gamma\end{vmatrix}$</span></td><td>只在<strong>同一行</strong>拆分，其余行保持不变。</td></tr>
          <tr><td>分块三角</td><td><span class="katex-inline">$\begin{vmatrix}A&B\\0&C\end{vmatrix}=|A||C|$</span></td><td>前提是 <span class="katex-inline">$A,C$</span> 为方阵；副对角块要加符号 <span class="katex-inline">$(-1)^{mn}$</span>。</td></tr>
          <tr><td>乘积法则</td><td><span class="katex-inline">$|AB|=|A||B|$</span></td><td>只对方阵成立；由此 <span class="katex-inline">$|A^{-1}|=1/|A|$</span>。</td></tr>
        </tbody>
      </table>
    </div>
    <div class="callout tip">
      <div class="co-title"><span class="ico">✓</span>计算 n 阶行列式的标准流程</div>
      <ol class="tight">
        <li><strong>观察结构</strong>：三角？箭型？三对角？范德蒙德？行和相等？</li>
        <li><strong>造零</strong>：用“倍加”把某行/列化出尽可能多的零，优先保留 <span class="katex-inline">$1$</span> 或 <span class="katex-inline">$-1$</span> 作为主元。</li>
        <li><strong>降阶</strong>：按含零最多的行/列展开，或直接化成三角形。</li>
        <li><strong>检查</strong>：回看交换次数、倍乘提出来的系数、展开符号。</li>
      </ol>
    </div>

    <h3 id="ch1-3">1.3 展开定理、代数余子式与伴随矩阵 <span class="tag">降阶的核心</span></h3>
    <p>划去 <span class="katex-inline">$a_{ij}$</span> 所在的第 <span class="katex-inline">$i$</span> 行和第 <span class="katex-inline">$j$</span> 列，余下的 <span class="katex-inline">$n-1$</span> 阶行列式叫<strong>余子式</strong> <span class="katex-inline">$M_{ij}$</span>；带上符号后叫<strong>代数余子式</strong>：</p>
    <div class="formula-card">
      <div class="fc-label">COFACTOR</div>
      <div class="fc-title">代数余子式与展开定理</div>
      <p>$$A_{ij}=(-1)^{i+j}M_{ij},\qquad |A|=\sum_{j=1}^{n}a_{ij}A_{ij}=\sum_{i=1}^{n}a_{ij}A_{ij}.$$</p>
      <p>即：任选一行（列），用“元素 × 自己的代数余子式”求和，结果都等于 <span class="katex-inline">$|A|$</span>。</p>
    </div>
    <p>还有一个常考的“异乘变零”结论：</p>
    <p>$$\sum_{j=1}^{n}a_{kj}A_{ij}=0\quad(k\neq i),$$</p>
    <p>因为把第 <span class="katex-inline">$i$</span> 行换成第 <span class="katex-inline">$k$</span> 行后，行列式有两行相同，值为 <span class="katex-inline">$0$</span>。由此得到伴随矩阵的核心恒等式：</p>
    <div class="formula-card">
      <div class="fc-label">ADJUGATE</div>
      <div class="fc-title">伴随矩阵 <span class="katex-inline">$A^*$</span></div>
      <p>$$A^*=\begin{pmatrix}A_{11}&A_{21}&\cdots&A_{n1}\\A_{12}&A_{22}&\cdots&A_{n2}\\\vdots&\vdots&&\vdots\\A_{1n}&A_{2n}&\cdots&A_{nn}\end{pmatrix},\qquad AA^*=A^*A=|A|E.$$</p>
      <p>注意 <span class="katex-inline">$A^*$</span> 的第 <span class="katex-inline">$i$</span> 行是<strong>第 <span class="katex-inline">$i$</span> 列元素的代数余子式</strong>（转置放置），这是最容易写错的地方。</p>
    </div>
    <div class="callout tip">
      <div class="co-title"><span class="ico">✓</span>伴随矩阵的三条高频结论</div>
      <ul class="tight">
        <li><span class="katex-inline">$|A|\neq0$</span> 时，<span class="katex-inline">$A^{-1}=\dfrac{1}{|A|}A^*$</span>；</li>
        <li><span class="katex-inline">$|A^*|=|A|^{n-1}$</span>（对 <span class="katex-inline">$n\ge2$</span>）；</li>
        <li><span class="katex-inline">$r(A^*)=\begin{cases}n,&r(A)=n\\1,&r(A)=n-1\\0,&r(A)\le n-2\end{cases}$</span>。证明思路：<span class="katex-inline">$r(A)=n-1$</span> 时存在非零的 <span class="katex-inline">$n-1$</span> 阶子式，故 <span class="katex-inline">$A^*\neq0$</span>；又 <span class="katex-inline">$AA^*=0$</span>，故 <span class="katex-inline">$r(A)+r(A^*)\le n$</span>。</li>
      </ul>
    </div>
    <div class="callout warn">
      <div class="co-title"><span class="ico">!</span>展开的两个符号陷阱</div>
      <p>第一，代数余子式的符号是 <span class="katex-inline">$(-1)^{i+j}$</span>，不是 <span class="katex-inline">$(-1)^{ij}$</span>；第二，展开时元素与余子式必须<strong>同行同列对齐</strong>，不能“跳着乘”。检查方法：先算一个 <span class="katex-inline">$2\times2$</span> 的情形验证符号。</p>
    </div>

    <h3 id="ch1-4">1.4 特殊行列式：认出结构，少算一半 <span class="tag">期末高频模型</span></h3>
    <div class="formula-card">
      <div class="fc-label">MODEL 01</div>
      <div class="fc-title">范德蒙德（Vandermonde）行列式</div>
      <p>$$\begin{vmatrix}1&1&\cdots&1\\x_1&x_2&\cdots&x_n\\\vdots&\vdots&&\vdots\\x_1^{n-1}&x_2^{n-1}&\cdots&x_n^{n-1}\end{vmatrix}=\prod_{1\le i<j\le n}(x_j-x_i).$$</p>
      <p>识别特征：每一列是同一个数的 <span class="katex-inline">$0,1,\dots,n-1$</span> 次幂。只要有两列底数相同，行列式为 <span class="katex-inline">$0$</span>。</p>
    </div>
    <div class="formula-card">
      <div class="fc-label">MODEL 02</div>
      <div class="fc-title">三对角行列式（递推法）</div>
      <p>$$D_n=\begin{vmatrix}2&1&&&\\1&2&1&&\\&1&2&\ddots&\\&&\ddots&\ddots&1\\&&&1&2\end{vmatrix}.$$</p>
      <p>按第一行展开得递推 <span class="katex-inline">$D_n=2D_{n-1}-D_{n-2}$</span>，配合 <span class="katex-inline">$D_1=2,\ D_2=3$</span>，解得 <span class="katex-inline">$D_n=n+1$</span>。</p>
    </div>
    <div class="formula-card">
      <div class="fc-label">MODEL 03</div>
      <div class="fc-title">“爪型 / 箭型”行列式</div>
      <p>形如“对角线上非零，第一行、第一列另有非零元，其余为零”。做法：用第一行（或第一列）的倍加，把第一列（或第一行）除一个元素外全部消成零，再按第一列展开。</p>
      <p>例如 <span class="katex-inline">$\begin{vmatrix}a_1&b_2&b_3\\c_2&a_2&0\\c_3&0&a_3\end{vmatrix}$</span>，可先消去 <span class="katex-inline">$c_2,c_3$</span>，把问题化为三角形。</p>
    </div>
    <div class="formula-card">
      <div class="fc-label">MODEL 04</div>
      <div class="fc-title">“对角 + 全 1”型（<span class="katex-inline">$ab$</span> 矩阵）</div>
      <p>若 <span class="katex-inline">$A=(a-b)E+bJ$</span>，其中 <span class="katex-inline">$J$</span> 为全 <span class="katex-inline">$1$</span> 矩阵，则</p>
      <p>$$|A|=(a-b)^{n-1}\bigl(a+(n-1)b\bigr).$$</p>
      <p>记忆法：<span class="katex-inline">$J$</span> 的特征值为 <span class="katex-inline">$n,0,\dots,0$</span>，所以 <span class="katex-inline">$A$</span> 的特征值为 <span class="katex-inline">$a+(n-1)b$</span> 与 <span class="katex-inline">$n-1$</span> 个 <span class="katex-inline">$a-b$</span>，乘积即上式。</p>
    </div>
    <div class="callout memo">
      <div class="co-title"><span class="ico">记</span>分块行列式，别乱套“对角线相乘”</div>
      <p><span class="katex-inline">$\begin{vmatrix}A&B\\0&C\end{vmatrix}=|A||C|$</span>、<span class="katex-inline">$\begin{vmatrix}A&0\\B&C\end{vmatrix}=|A||C|$</span> 成立；但 <span class="katex-inline">$\begin{vmatrix}A&B\\C&D\end{vmatrix}=|A||D|-|B||C|$</span> <strong>一般不对</strong>，除非 <span class="katex-inline">$A,B,C,D$</span> 满足可交换等额外条件。遇到一般分块，优先用初等变换消成三角块。</p>
    </div>

    <h3 id="ch1-5">1.5 克拉默法则：唯一解的显式公式 <span class="tag">只适用于 n 元 n 方程</span></h3>
    <div class="formula-card">
      <div class="fc-label">CRAMER'S RULE</div>
      <div class="fc-title">克拉默法则</div>
      <p>设 <span class="katex-inline">$A$</span> 为 <span class="katex-inline">$n$</span> 阶方阵，<span class="katex-inline">$Ax=b$</span>，且 <span class="katex-inline">$D=|A|\neq0$</span>，则方程组有唯一解</p>
      <p>$$x_j=\frac{D_j}{D}\quad(j=1,2,\dots,n),$$</p>
      <p>其中 <span class="katex-inline">$D_j$</span> 是把 <span class="katex-inline">$A$</span> 的第 <span class="katex-inline">$j$</span> 列换成 <span class="katex-inline">$b$</span> 后得到的行列式。</p>
    </div>
    <p>推论：齐次方程组 <span class="katex-inline">$Ax=0$</span> 有非零解 <span class="katex-inline">$\iff |A|=0$</span>。这条推论比公式本身更常用，它是第 3 章“线性相关”与第 4 章“特征值”的入口。</p>
    <div class="callout warn">
      <div class="co-title"><span class="ico">!</span>克拉默法则的三个限制</div>
      <ul class="tight">
        <li>必须<strong>方程个数 = 未知数个数</strong>，且系数行列式非零；</li>
        <li>只能判断“唯一解”，不能处理无解或无穷多解；</li>
        <li>计算量大，考试中通常只用于 <span class="katex-inline">$2\times2$</span>、<span class="katex-inline">$3\times3$</span> 或“证明唯一性”，实际求解优先用增广矩阵行变换。</li>
      </ul>
    </div>

    <h3 id="ch1-6">1.6 与后续章节的接口 <span class="tag">为什么第一章不能只学计算</span></h3>
    <div class="callout link">
      <div class="co-title"><span class="ico">↔</span>四条必须记住的“跨章翻译”</div>
      <ul class="tight">
        <li><strong>可逆性</strong>：<span class="katex-inline">$A$</span> 可逆 <span class="katex-inline">$\iff |A|\neq0$</span> <span class="katex-inline">$\iff r(A)=n$</span> <span class="katex-inline">$\iff$</span> 特征值全非零。</li>
        <li><strong>特征值</strong>：<span class="katex-inline">$|A|=\lambda_1\lambda_2\cdots\lambda_n$</span>，所以“行列式为 0”等价于“有零特征值”。</li>
        <li><strong>相似不变量</strong>：<span class="katex-inline">$|P^{-1}AP|=|A|$</span>，行列式在相似变换下不变。</li>
        <li><strong>正定性</strong>：实对称矩阵正定 <span class="katex-inline">$\iff$</span> 所有顺序主子式 <span class="katex-inline">$>0$</span>；这里用的是各阶子式，不只是 <span class="katex-inline">$|A|$</span>。</li>
      </ul>
    </div>

    <details class="example">
      <summary><span class="ex-label">例 1.1</span>用范德蒙德行列式计算</summary>
      <div class="ex-body">
        <p>计算 <span class="katex-inline">$D=\begin{vmatrix}1&1&1&1\\1&2&3&4\\1&4&9&16\\1&8&27&64\end{vmatrix}$。</p>
        <p><span class="sol-label">解</span>这是以 <span class="katex-inline">$1,2,3,4$</span> 为底的四阶范德蒙德行列式，故</p>
        <p>$$D=\prod_{1\le i<j\le4}(x_j-x_i)=(2-1)(3-1)(4-1)(3-2)(4-2)(4-3)=1\cdot2\cdot3\cdot1\cdot2\cdot1=12.$$</p>
      </div>
    </details>

    <details class="example">
      <summary><span class="ex-label">例 1.2</span>三对角行列式的递推</summary>
      <div class="ex-body">
        <p>计算 <span class="katex-inline">$D_4=\begin{vmatrix}2&1&0&0\\1&2&1&0\\0&1&2&1\\0&0&1&2\end{vmatrix}$。</p>
        <p><span class="sol-label">解</span>按第一行展开：<span class="katex-inline">$D_4=2D_3-D_2$</span>。由 <span class="katex-inline">$D_1=2,\ D_2=3$</span>，得 <span class="katex-inline">$D_3=2\cdot3-2=4$</span>，<span class="katex-inline">$D_4=2\cdot4-3=5$</span>。一般地 <span class="katex-inline">$D_n=n+1$</span>。</p>
      </div>
    </details>

    <details class="example">
      <summary><span class="ex-label">例 1.3</span>伴随矩阵的行列式链条</summary>
      <div class="ex-body">
        <p>设 <span class="katex-inline">$A$</span> 为三阶方阵，<span class="katex-inline">$|A|=2$</span>，求 <span class="katex-inline">$|A^*|$</span>、<span class="katex-inline">$|(A^*)^*|$</span>、<span class="katex-inline">$|2A^*|$</span>。</p>
        <p><span class="sol-label">解</span>由 <span class="katex-inline">$|A^*|=|A|^{n-1}$</span>，得 <span class="katex-inline">$|A^*|=2^2=4$</span>。又 <span class="katex-inline">$(A^*)^*=|A|^{n-2}A=2A$</span>，故 <span class="katex-inline">$|(A^*)^*|=|2A|=2^3|A|=16$</span>。最后 <span class="katex-inline">$|2A^*|=2^3|A^*|=8\cdot4=32$</span>。</p>
        <p><strong>点评：</strong>这里同时用了 <span class="katex-inline">$|kA|=k^n|A|$</span> 与 <span class="katex-inline">$|A^*|=|A|^{n-1}$</span>，两个 <span class="katex-inline">$n$</span> 不能混。</p>
      </div>
    </details>

    <details class="example">
      <summary><span class="ex-label">例 1.4</span>克拉默法则</summary>
      <div class="ex-body">
        <p>解方程组 <span class="katex-inline">$\begin{cases}x_1+x_2+x_3=6,\\2x_1-x_2+x_3=3,\\x_1+2x_2-x_3=2.\end{cases}$</span></p>
        <p><span class="sol-label">解</span>系数行列式 <span class="katex-inline">$D=\begin{vmatrix}1&1&1\\2&-1&1\\1&2&-1\end{vmatrix}=7\neq0$</span>。分别替换三列得 <span class="katex-inline">$D_1=7,\ D_2=14,\ D_3=21$</span>，所以</p>
        <p>$$x_1=\frac{D_1}{D}=1,\qquad x_2=\frac{D_2}{D}=2,\qquad x_3=\frac{D_3}{D}=3.$$</p>
        <p><strong>检查：</strong>代回第一式 <span class="katex-inline">$1+2+3=6$</span>，成立。考试中即使题目不要求，也建议代回一个方程验算。</p>
      </div>
    </details>

    <div class="callout warn">
      <div class="co-title"><span class="ico">!</span>本章易错清单</div>
      <ul class="tight">
        <li><span class="katex-inline">$|A+B|\neq|A|+|B|$</span>，<span class="katex-inline">$|kA|=k^n|A|$</span>；</li>
        <li>“某行乘 <span class="katex-inline">$k$</span>”才提出 <span class="katex-inline">$k$</span>，“某行加另一行”<strong>不</strong>提出任何系数；</li>
        <li>交换两行要变号，做三步初等变换就要乘三个符号因子；</li>
        <li>代数余子式的符号与转置放置（伴随矩阵）是两处独立的易错点；</li>
        <li>克拉默法则只处理“方程数 = 未知数且 <span class="katex-inline">$D\neq0$</span>”的情形。</li>
      </ul>
    </div>

    <div class="chapter-foot">
      <h4>本章小结 · 一句话带走</h4>
      <p>行列式 = 方阵的“可逆性探测器” + “体积缩放因子”；计算靠<strong>性质化三角</strong>与<strong>展开降阶</strong>，应用靠<strong>非零判定</strong>与<strong>克拉默法则</strong>。</p>
      <div class="links">
        <a href="#ch2-3">下一章：逆矩阵与初等变换</a>
        <a href="#ch3-5">跨章：克拉默与秩判定</a>
        <a href="#ch4-1">跨章：特征值乘积</a>
      </div>
    </div>
  </div>
</section>
"""