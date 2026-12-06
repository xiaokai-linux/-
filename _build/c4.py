# -*- coding: utf-8 -*-
"""第 4 章 特征值与相似对角化。"""

HTML = r"""
<section class="section" id="ch4">
  <div class="sec-head">
    <div class="chapter-no">04</div>
    <div>
      <div class="chapter-tag">Chapter 04 · Eigenvalues</div>
      <h2>特征值与相似对角化 <span class="en">Eigenvalues &amp; Diagonalization</span></h2>
    </div>
  </div>
  <p class="sec-lead">
    特征值回答一个非常自然的问题：<strong>能不能找到一组方向，使线性变换 <span class="katex-inline">$x\mapsto Ax$</span> 在这些方向上只做“伸缩”，不做“旋转”？</strong>
    如果能找到足够多这样的方向，矩阵就可以对角化，<span class="katex-inline">$A^k$</span>、矩阵函数、二次型都会变得简单。
  </p>

  <div class="callout link">
    <div class="co-title"><span class="ico">↔</span>本章在全局中的位置</div>
    <p>特征向量是第 3 章齐次方程组 <span class="katex-inline">$(A-\lambda E)x=0$</span> 的非零解；特征值的乘积是第 1 章的行列式，和是迹。第 5 章的实对称矩阵正交对角化，就是本章“实对称矩阵”结论的直接应用。可以说：<strong>第 3 章造出了“解空间”，本章在这个空间里找“不变方向”。</strong></p>
  </div>

  <div class="prose">
    <h3 id="ch4-1">4.1 定义、求法与几何重数 <span class="tag">先解特征方程，再解齐次方程</span></h3>
    <div class="formula-card">
      <div class="fc-label">DEFINITION</div>
      <div class="fc-title">特征值与特征向量</div>
      <p>设 <span class="katex-inline">$A$</span> 为 <span class="katex-inline">$n$</span> 阶方阵。若存在数 <span class="katex-inline">$\lambda$</span> 和非零向量 <span class="katex-inline">$v$</span>，使</p>
      <p>$$Av=\lambda v,$$</p>
      <p>则称 <span class="katex-inline">$\lambda$</span> 为 <span class="katex-inline">$A$</span> 的<strong>特征值</strong>，<span class="katex-inline">$v$</span> 为属于 <span class="katex-inline">$\lambda$</span> 的<strong>特征向量</strong>。</p>
      <p>等价地，<span class="katex-inline">$(A-\lambda E)v=0$</span> 有非零解，即</p>
      <p>$$|\lambda E-A|=0.$$</p>
      <p>左端是 <span class="katex-inline">$\lambda$</span> 的 <span class="katex-inline">$n$</span> 次多项式，称为<strong>特征多项式</strong>；其根就是全部特征值（含重数）。</p>
    </div>
    <p>求特征值与特征向量的固定流程：</p>
    <ol>
      <li>解特征方程 <span class="katex-inline">$|\lambda E-A|=0$</span>，得到全部特征值；</li>
      <li>对每个 <span class="katex-inline">$\lambda_i$</span>，解齐次方程组 <span class="katex-inline">$(A-\lambda_iE)x=0$</span>；</li>
      <li>取基础解系，去掉零向量，得到属于 <span class="katex-inline">$\lambda_i$</span> 的线性无关特征向量；</li>
      <li>该基础解系的向量个数就是<strong>几何重数</strong> <span class="katex-inline">$n-r(A-\lambda_iE)$</span>。</li>
    </ol>
    <div class="formula-card">
      <div class="fc-label">MULTIPLICITY</div>
      <div class="fc-title">代数重数与几何重数</div>
      <p><strong>代数重数</strong>：<span class="katex-inline">$\lambda_i$</span> 作为特征多项式根的重数。</p>
      <p><strong>几何重数</strong>：特征子空间 <span class="katex-inline">$V_{\lambda_i}=N(A-\lambda_iE)$</span> 的维数，即 <span class="katex-inline">$n-r(A-\lambda_iE)$</span>。</p>
      <p>总有</p>
      <p><span class="katex-inline">$1\le$</span> 几何重数 <span class="katex-inline">$\le$</span> 代数重数。</p>
      <p>几何重数不足，是“不能对角化”的根本原因。</p>
    </div>

    <h3 id="ch4-2">4.2 特征值的性质 <span class="tag">和、积、幂、逆、伴随</span></h3>
    <div class="formula-card">
      <div class="fc-label">TRACE &amp; DETERMINANT</div>
      <div class="fc-title">两个最重要的恒等式</div>
      <p>设 <span class="katex-inline">$A$</span> 的 <span class="katex-inline">$n$</span> 个特征值为 <span class="katex-inline">$\lambda_1,\dots,\lambda_n$</span>（按重数计），则</p>
      <p>$$\sum_{i=1}^{n}\lambda_i=\operatorname{tr}(A)=\sum_{i=1}^{n}a_{ii},\qquad \prod_{i=1}^{n}\lambda_i=|A|.$$</p>
      <p>因此：<span class="katex-inline">$A$</span> 可逆 <span class="katex-inline">$\iff$</span> 没有零特征值；<span class="katex-inline">$|A|=0\iff$</span> 至少有一个零特征值。</p>
    </div>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:30%">矩阵</th><th>特征值</th><th>说明</th></tr></thead>
        <tbody>
          <tr><td><span class="katex-inline">$A^k$</span></td><td><span class="katex-inline">$\lambda_i^k$</span></td><td>特征向量不变</td></tr>
          <tr><td><span class="katex-inline">$f(A)$</span></td><td><span class="katex-inline">$f(\lambda_i)$</span></td><td><span class="katex-inline">$f$</span> 为多项式</td></tr>
          <tr><td><span class="katex-inline">$A^{-1}$</span></td><td><span class="katex-inline">$1/\lambda_i$</span></td><td>要求 <span class="katex-inline">$|A|\neq0$</span></td></tr>
          <tr><td><span class="katex-inline">$A^*$</span></td><td><span class="katex-inline">$|A|/\lambda_i$</span></td><td>要求 <span class="katex-inline">$|A|\neq0$</span>；也可由 <span class="katex-inline">$A^*=|A|A^{-1}$</span> 推出</td></tr>
          <tr><td><span class="katex-inline">$A^{\mathrm T}$</span></td><td><span class="katex-inline">$\lambda_i$</span></td><td>特征值相同，特征向量一般不同</td></tr>
          <tr><td><span class="katex-inline">$P^{-1}AP$</span></td><td><span class="katex-inline">$\lambda_i$</span></td><td>相似不变量</td></tr>
        </tbody>
      </table>
    </div>
    <div class="callout memo">
      <div class="co-title"><span class="ico">记</span>“不同特征值的特征向量线性无关”</div>
      <p>若 <span class="katex-inline">$\lambda_1,\dots,\lambda_m$</span> 两两不同，<span class="katex-inline">$v_i$</span> 是对应特征向量，则 <span class="katex-inline">$v_1,\dots,v_m$</span> 线性无关。证明用“逐个左乘 <span class="katex-inline">$(A-\lambda_jE)$</span>”消去，最后只剩一项。这条结论是“<span class="katex-inline">$n$</span> 个不同特征值 <span class="katex-inline">$\Rightarrow$</span> 可对角化”的依据。</p>
    </div>
    <div class="callout warn">
      <div class="co-title"><span class="ico">!</span>特征值不能推特征向量</div>
      <p>特征值相同，特征向量可能完全不同；不同特征值的特征向量一定线性无关，但<strong>只有实对称矩阵</strong>才保证不同特征值的特征向量互相<strong>正交</strong>。一般矩阵没有这条性质。</p>
    </div>

    <h3 id="ch4-3">4.3 相似矩阵与对角化 <span class="tag">换一组基看同一个变换</span></h3>
    <div class="formula-card">
      <div class="fc-label">SIMILARITY</div>
      <div class="fc-title">相似矩阵</div>
      <p>若存在可逆矩阵 <span class="katex-inline">$P$</span>，使</p>
      <p>$$P^{-1}AP=B,$$</p>
      <p>则称 <span class="katex-inline">$A$</span> 与 <span class="katex-inline">$B$</span> <strong>相似</strong>，记作 <span class="katex-inline">$A\sim B$</span>。相似是一种等价关系。</p>
      <p><strong>相似不变量</strong>：特征多项式、特征值、迹、行列式、秩。注意：这些量相同<strong>不一定</strong>相似（它们只是必要条件）。</p>
    </div>
    <div class="formula-card">
      <div class="fc-label">DIAGONALIZABLE</div>
      <div class="fc-title">可对角化的判定</div>
      <p><span class="katex-inline">$A$</span> 可对角化 <span class="katex-inline">$\iff$</span> <span class="katex-inline">$A$</span> 有 <span class="katex-inline">$n$</span> 个线性无关的特征向量。</p>
      <p>等价条件：</p>
      <ul class="tight">
        <li>每个特征值的几何重数 <span class="katex-inline">$=$</span> 代数重数；</li>
        <li><span class="katex-inline">$\sum_i n-r(A-\lambda_iE)=n$</span>；</li>
        <li>最小多项式无重根（进阶，可不用）。</li>
      </ul>
      <p>充分条件：<span class="katex-inline">$A$</span> 有 <span class="katex-inline">$n$</span> 个<strong>互不相同</strong>的特征值。</p>
    </div>
    <div class="callout memo">
      <div class="co-title"><span class="ico">记</span>“可对角化”要说明在哪个数域</div>
      <p>上面的“几何重数 = 代数重数”是在<strong>复数域</strong>上的判定。若要求<strong>实对角化</strong>，还必须保证所有特征值都是实数；否则只能复对角化。实对称矩阵没有这个问题，它一定可以实正交对角化。</p>
    </div>
    <div class="callout tip">
      <div class="co-title"><span class="ico">✓</span>对角化的标准步骤</div>
      <ol class="tight">
        <li>求全部特征值 <span class="katex-inline">$\lambda_1,\dots,\lambda_n$</span>（含重数）；</li>
        <li>对每个特征值求基础解系，得到线性无关特征向量；</li>
        <li>若总数不足 <span class="katex-inline">$n$</span>，则不能对角化，停止；</li>
        <li>把 <span class="katex-inline">$n$</span> 个特征向量按列排成 <span class="katex-inline">$P$</span>，对应特征值按同样顺序排成 <span class="katex-inline">$\Lambda$</span>，则 <span class="katex-inline">$P^{-1}AP=\Lambda$</span>。</li>
      </ol>
    </div>
    <div class="callout warn">
      <div class="co-title"><span class="ico">!</span>三个高频错误</div>
      <ul class="tight">
        <li><span class="katex-inline">$P$</span> 的列顺序必须与 <span class="katex-inline">$\Lambda$</span> 对角元顺序<strong>一一对应</strong>，否则 <span class="katex-inline">$P^{-1}AP$</span> 不是对角阵；</li>
        <li>“有 <span class="katex-inline">$n$</span> 个特征值”不等于“有 <span class="katex-inline">$n$</span> 个<strong>不同</strong>特征值”，重根也可能可对角化（如单位矩阵）；</li>
        <li>“特征多项式相同”推不出相似，例如 <span class="katex-inline">$\begin{pmatrix}1&1\\0&1\end{pmatrix}$</span> 与 <span class="katex-inline">$E$</span> 特征多项式相同，但不相似。</li>
      </ul>
    </div>

    <h3 id="ch4-4">4.4 实对称矩阵：一定能正交对角化 <span class="tag">本章最漂亮的结论</span></h3>
    <div class="formula-card">
      <div class="fc-label">SPECTRAL THEOREM</div>
      <div class="fc-title">实对称矩阵的谱定理</div>
      <p>设 <span class="katex-inline">$A$</span> 为 <span class="katex-inline">$n$</span> 阶实对称矩阵，则：</p>
      <ul class="tight">
        <li><span class="katex-inline">$A$</span> 的特征值全是实数；</li>
        <li>属于不同特征值的特征向量互相<strong>正交</strong>；</li>
        <li>存在<strong>正交矩阵</strong> <span class="katex-inline">$Q$</span>，使</li>
      </ul>
      <p>$$Q^{\mathrm T}AQ=Q^{-1}AQ=\Lambda=\diag(\lambda_1,\dots,\lambda_n).$$</p>
      <p>其中 <span class="katex-inline">$Q$</span> 的列是 <span class="katex-inline">$A$</span> 的一组<strong>标准正交特征向量</strong>。</p>
    </div>
    <p>求正交矩阵 <span class="katex-inline">$Q$</span> 的步骤：</p>
    <ol>
      <li>求特征值与特征向量；</li>
      <li>对每个特征值的特征向量组做<strong>施密特正交化</strong>；</li>
      <li>把所有特征向量<strong>单位化</strong>；</li>
      <li>按列排成 <span class="katex-inline">$Q$</span>，则 <span class="katex-inline">$Q^{\mathrm T}AQ=\Lambda$</span>。</li>
    </ol>
    <div class="formula-card">
      <div class="fc-label">GRAM–SCHMIDT</div>
      <div class="fc-title">施密特正交化</div>
      <p>设 <span class="katex-inline">$\alpha_1,\alpha_2,\alpha_3$</span> 线性无关，令</p>
      <p>$$\beta_1=\alpha_1,\qquad \beta_2=\alpha_2-\frac{(\alpha_2,\beta_1)}{(\beta_1,\beta_1)}\beta_1,$$</p>
      <p>$$\beta_3=\alpha_3-\frac{(\alpha_3,\beta_1)}{(\beta_1,\beta_1)}\beta_1-\frac{(\alpha_3,\beta_2)}{(\beta_2,\beta_2)}\beta_2.$$</p>
      <p>则 <span class="katex-inline">$\beta_1,\beta_2,\beta_3$</span> 两两正交且与 <span class="katex-inline">$\alpha_1,\alpha_2,\alpha_3$</span> 等价；再单位化即得标准正交组。</p>
    </div>
    <div class="callout memo">
      <div class="co-title"><span class="ico">记</span>“正交”与“线性无关”的区别</div>
      <p>正交 <span class="katex-inline">$\Rightarrow$</span> 线性无关（非零向量），但线性无关 <span class="katex-inline">$\nRightarrow$</span> 正交。实对称矩阵的<strong>不同特征值</strong>特征向量自动正交；<strong>同一特征值</strong>的多个特征向量只保证线性无关，需要自己做施密特正交化。</p>
    </div>

    <h3 id="ch4-5">4.5 应用：矩阵幂与递推 <span class="tag">对角化的回报</span></h3>
    <p>若 <span class="katex-inline">$A=P\Lambda P^{-1}$</span>，则</p>
    <p>$$A^k=P\Lambda^kP^{-1},\qquad f(A)=Pf(\Lambda)P^{-1}.$$</p>
    <p>这把“矩阵反复相乘”变成“对角元各自乘方/代入函数”。典型应用：求 <span class="katex-inline">$A^n$</span>、求递推数列的通项、解一阶线性微分方程组。</p>
    <div class="callout link">
      <div class="co-title"><span class="ico">↔</span>与第 5 章的直接接口</div>
      <p>二次型 <span class="katex-inline">$f=x^{\mathrm T}Ax$</span> 在正交变换 <span class="katex-inline">$x=Qy$</span> 下化为</p>
      <p>$$f=y^{\mathrm T}(Q^{\mathrm T}AQ)y=\lambda_1y_1^2+\cdots+\lambda_ny_n^2.$$</p>
      <p>所以“用正交变换化二次型为标准形”=“实对称矩阵正交对角化”，两章本质上是同一件事。</p>
    </div>

    <details class="example">
      <summary><span class="ex-label">例 4.1</span>实对称矩阵的正交对角化</summary>
      <div class="ex-body">
        <p>设 <span class="katex-inline">$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$</span>，求正交矩阵 <span class="katex-inline">$Q$</span> 使 <span class="katex-inline">$Q^{\mathrm T}AQ$</span> 为对角阵。</p>
        <p><span class="sol-label">解</span><span class="katex-inline">$|\lambda E-A|=\begin{vmatrix}\lambda-2&-1\\-1&\lambda-2\end{vmatrix}=(\lambda-3)(\lambda-1)$</span>，特征值 <span class="katex-inline">$3,1$</span>。</p>
        <p>对 <span class="katex-inline">$\lambda=3$</span>：<span class="katex-inline">$(A-3E)x=0$</span> 得 <span class="katex-inline">$x_1=x_2$</span>，取 <span class="katex-inline">$(1,1)^{\mathrm T}$</span>；对 <span class="katex-inline">$\lambda=1$</span>：得 <span class="katex-inline">$x_1=-x_2$</span>，取 <span class="katex-inline">$(-1,1)^{\mathrm T}$</span>。两者已正交，单位化得</p>
        <p>$$Q=\frac{1}{\sqrt2}\begin{pmatrix}1&-1\\1&1\end{pmatrix},\qquad Q^{\mathrm T}AQ=\begin{pmatrix}3&0\\0&1\end{pmatrix}.$$</p>
      </div>
    </details>

    <details class="example">
      <summary><span class="ex-label">例 4.2</span>用对角化求矩阵幂</summary>
      <div class="ex-body">
        <p>设 <span class="katex-inline">$A=\begin{pmatrix}3&1\\1&3\end{pmatrix}$</span>，求 <span class="katex-inline">$A^n$</span>。</p>
        <p><span class="sol-label">解</span>特征值 <span class="katex-inline">$4,2$</span>，对应特征向量 <span class="katex-inline">$(1,1)^{\mathrm T},(1,-1)^{\mathrm T}$</span>。取</p>
        <p>$$P=\begin{pmatrix}1&1\\1&-1\end{pmatrix},\quad \Lambda=\begin{pmatrix}4&0\\0&2\end{pmatrix},\quad P^{-1}=\frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}.$$</p>
        <p>于是</p>
        <p>$$A^n=P\Lambda^nP^{-1}=\frac12\begin{pmatrix}4^n+2^n&4^n-2^n\\4^n-2^n&4^n+2^n\end{pmatrix}.$$</p>
        <p><strong>检查：</strong>令 <span class="katex-inline">$n=1$</span>，得 <span class="katex-inline">$\frac12\begin{pmatrix}6&2\\2&6\end{pmatrix}=\begin{pmatrix}3&1\\1&3\end{pmatrix}$</span>，正确。</p>
      </div>
    </details>

    <details class="example">
      <summary><span class="ex-label">例 4.3</span>判断是否可对角化</summary>
      <div class="ex-body">
        <p>判断 <span class="katex-inline">$A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$</span> 是否可对角化。</p>
        <p><span class="sol-label">解</span>特征值 <span class="katex-inline">$\lambda=1$</span>（二重）。<span class="katex-inline">$A-E=\begin{pmatrix}0&1\\0&0\end{pmatrix}$</span>，<span class="katex-inline">$r(A-E)=1$</span>，几何重数 <span class="katex-inline">$=2-1=1<2$</span>，故不可对角化。</p>
        <p><strong>点评：</strong>“代数重数 2、几何重数 1”是典型的不可对角化信号。直观上，这个矩阵是“剪切”，只有一个特征方向，无法找到两组独立的不变方向。</p>
      </div>
    </details>

    <details class="example">
      <summary><span class="ex-label">例 4.4</span>幂等矩阵必可对角化</summary>
      <div class="ex-body">
        <p>设 <span class="katex-inline">$A^2=A$</span>，证明 <span class="katex-inline">$A$</span> 可对角化，且特征值只能是 <span class="katex-inline">$0$</span> 或 <span class="katex-inline">$1$</span>。</p>
        <p><span class="sol-label">证</span>设 <span class="katex-inline">$Av=\lambda v$</span>，则 <span class="katex-inline">$\lambda^2v=A^2v=Av=\lambda v$</span>，故 <span class="katex-inline">$\lambda(\lambda-1)=0$</span>，即 <span class="katex-inline">$\lambda=0$</span> 或 <span class="katex-inline">$1$</span>。</p>
        <p>对任意 <span class="katex-inline">$x$</span>，分解 <span class="katex-inline">$x=Ax+(x-Ax)$</span>。由 <span class="katex-inline">$A(Ax)=Ax$</span> 知 <span class="katex-inline">$Ax$</span> 属于特征值 <span class="katex-inline">$1$</span> 的特征子空间；由 <span class="katex-inline">$A(x-Ax)=Ax-A^2x=0$</span> 知 <span class="katex-inline">$x-Ax$</span> 属于特征值 <span class="katex-inline">$0$</span> 的特征子空间。两个子空间交为 <span class="katex-inline">$\{0\}$</span>，故 <span class="katex-inline">$\R^n=V_1\oplus V_0$</span>，取各自基合并即得 <span class="katex-inline">$n$</span> 个线性无关特征向量，所以可对角化。<span class="katex-inline">$\square$</span></p>
      </div>
    </details>

    <div class="callout warn">
      <div class="co-title"><span class="ico">!</span>本章易错清单</div>
      <ul class="tight">
        <li>特征向量必须<strong>非零</strong>；零向量对任何 <span class="katex-inline">$\lambda$</span> 都满足 <span class="katex-inline">$Av=\lambda v$</span>，但没有意义；</li>
        <li><span class="katex-inline">$|\lambda E-A|$</span> 与 <span class="katex-inline">$|A-\lambda E|$</span> 只差符号 <span class="katex-inline">$(-1)^n$</span>，求根时等价，但写“特征多项式”时要注意统一；</li>
        <li>“<span class="katex-inline">$A$</span> 有 <span class="katex-inline">$n$</span> 个特征值”不代表可对角化，要看几何重数；</li>
        <li>不同特征值的特征向量线性无关；正交性只对实对称矩阵成立；</li>
        <li><span class="katex-inline">$P^{-1}AP=\Lambda$</span> 中 <span class="katex-inline">$P$</span> 的列是特征向量，不是行；</li>
        <li>实对称矩阵的“正交对角化”要求 <span class="katex-inline">$Q$</span> 的列先正交、再单位化。</li>
      </ul>
    </div>

    <div class="chapter-foot">
      <h4>本章小结 · 一句话带走</h4>
      <p>特征值把矩阵乘法变成数乘；可对角化的本质是“有足够多的不变方向”；实对称矩阵天生具备一组正交的不变方向，因此一定能正交对角化。</p>
      <div class="links">
        <a href="#ch5-2">下一章：二次型与合同</a>
        <a href="#ch6-3">跨章：秩与特征子空间</a>
        <a href="#ch5-3">跨章：正定与特征值</a>
      </div>
    </div>
  </div>
</section>
"""