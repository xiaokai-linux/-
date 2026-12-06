# -*- coding: utf-8 -*-
"""第 3 章 向量组与线性方程组。"""

HTML = r"""
<section class="section" id="ch3">
  <div class="sec-head">
    <div class="chapter-no">03</div>
    <div>
      <div class="chapter-tag">Chapter 03 · Vectors &amp; Systems</div>
      <h2>向量组与线性方程组 <span class="en">Vectors &amp; Linear Systems</span></h2>
    </div>
  </div>
  <p class="sec-lead">
    本章是全书真正的核心：它把“方程组有没有解”翻译成“向量组有没有多余向量”，再用<strong>秩</strong>把两者统一。
    期末的大题——含参数方程组、基础解系、线性相关性证明、秩不等式——几乎都从这里出。
  </p>

  <div class="callout link">
    <div class="co-title"><span class="ico">↔</span>本章在全局中的位置</div>
    <p>第 2 章的“秩”在这里获得几何意义：它是向量组中<strong>独立方向的个数</strong>。第 4 章的“特征向量”不过是齐次方程组 <span class="katex-inline">$(A-\lambda E)x=0$</span> 的非零解；第 5 章的“正定”又等价于二次型对一切非零向量取正值。可以说，<strong>向量组 → 秩 → 解空间 → 特征子空间</strong> 是同一件事的四种说法。</p>
  </div>

  <div class="prose">
    <h3 id="ch3-1">3.1 向量、线性组合与等价向量组 <span class="tag">从“表示”开始</span></h3>
    <p><span class="katex-inline">$n$</span> 维向量写成列向量 <span class="katex-inline">$\alpha=(a_1,a_2,\dots,a_n)^{\mathrm T}$</span>。给定向量组 <span class="katex-inline">$\alpha_1,\dots,\alpha_s$</span> 与向量 <span class="katex-inline">$\beta$</span>，若存在数 <span class="katex-inline">$k_1,\dots,k_s$</span> 使</p>
    <p>$$\beta=k_1\alpha_1+k_2\alpha_2+\cdots+k_s\alpha_s,$$</p>
    <p>则称 <span class="katex-inline">$\beta$</span> 可由该向量组<strong>线性表示</strong>。把向量组按列排成矩阵 <span class="katex-inline">$A=(\alpha_1,\dots,\alpha_s)$</span>，则“<span class="katex-inline">$\beta$</span> 可由 <span class="katex-inline">$\alpha_1,\dots,\alpha_s$</span> 表示”等价于方程组</p>
    <p>$$Ax=\beta$$</p>
    <p>有解。这是本章最重要的翻译：<strong>线性表示 = 非齐次方程组有解</strong>。</p>
    <div class="formula-card">
      <div class="fc-label">EQUIVALENCE</div>
      <div class="fc-title">向量组等价</div>
      <p>若向量组 <span class="katex-inline">$A$</span> 中每个向量都可由向量组 <span class="katex-inline">$B$</span> 线性表示，且 <span class="katex-inline">$B$</span> 中每个向量都可由 <span class="katex-inline">$A$</span> 线性表示，则称两组<strong>等价</strong>。</p>
      <p>若 <span class="katex-inline">$A=(\alpha_1,\dots,\alpha_s)$</span>，<span class="katex-inline">$B=(\beta_1,\dots,\beta_t)$</span>，则</p>
      <p>$$A\simeq B\iff r(A)=r(B)=r(A\mid B).$$</p>
      <p>等价向量组张成同一个向量空间，因此秩相同；但秩相同且个数相同，不一定等价（还要能互相表示）。</p>
    </div>

    <h3 id="ch3-2">3.2 线性相关性 <span class="tag">“有没有多余向量”</span></h3>
    <div class="formula-card">
      <div class="fc-label">DEFINITION</div>
      <div class="fc-title">线性相关与线性无关</div>
      <p>若存在<strong>不全为零</strong>的数 <span class="katex-inline">$k_1,\dots,k_s$</span> 使</p>
      <p>$$k_1\alpha_1+\cdots+k_s\alpha_s=0,$$</p>
      <p>则称 <span class="katex-inline">$\alpha_1,\dots,\alpha_s$</span> <strong>线性相关</strong>；否则（只有全零系数才成立）称<strong>线性无关</strong>。</p>
      <p>写成矩阵：<span class="katex-inline">$A=(\alpha_1,\dots,\alpha_s)$</span>，则</p>
      <p>相关 <span class="katex-inline">$\iff Ax=0$</span> 有非零解 <span class="katex-inline">$\iff r(A)<s$</span>；无关 <span class="katex-inline">$\iff r(A)=s$</span>。</p>
    </div>
    <div class="callout memo">
      <div class="co-title"><span class="ico">记</span>四条“秒判”与两条“传递”</div>
      <ul class="tight">
        <li>含零向量的向量组必相关；</li>
        <li>两个向量相关 <span class="katex-inline">$\iff$</span> 对应分量成比例（共线）；三个向量相关 <span class="katex-inline">$\iff$</span> 共面；</li>
        <li><span class="katex-inline">$n$</span> 维空间中，任意 <span class="katex-inline">$n+1$</span> 个向量必相关（个数超过维数）；</li>
        <li>部分相关 <span class="katex-inline">$\Rightarrow$</span> 整体相关；整体无关 <span class="katex-inline">$\Rightarrow$</span> 部分无关；</li>
        <li>向量组无关，则每个向量<strong>增加分量</strong>后仍无关；向量组相关，则每个向量<strong>减少分量</strong>后仍相关；</li>
        <li>若 <span class="katex-inline">$\alpha_1,\dots,\alpha_s$</span> 无关，则 <span class="katex-inline">$\alpha_1,\dots,\alpha_s,\beta$</span> 相关 <span class="katex-inline">$\iff$</span> <span class="katex-inline">$\beta$</span> 可由它们线性表示，且表示法唯一。</li>
      </ul>
    </div>
    <div class="callout tip">
      <div class="co-title"><span class="ico">✓</span>证明线性无关的标准三步</div>
      <ol class="tight">
        <li>设 <span class="katex-inline">$k_1\alpha_1+\cdots+k_s\alpha_s=0$</span>；</li>
        <li>用已知条件（左乘矩阵、取分量、比较维数、用秩）推出 <span class="katex-inline">$k_1=\cdots=k_s=0$</span>；</li>
        <li>结论：无关。<strong>不要</strong>一上来就写“显然”。</li>
      </ol>
    </div>

    <h3 id="ch3-3">3.3 极大无关组与向量组的秩 <span class="tag">抓住“独立的核心”</span></h3>
    <div class="formula-card">
      <div class="fc-label">MAXIMAL INDEPENDENT SUBSET</div>
      <div class="fc-title">极大无关组</div>
      <p>向量组的一个部分组若满足：<strong>①</strong> 本身线性无关；<strong>②</strong> 再添入原组中任意一个向量就线性相关，则称为<strong>极大线性无关组</strong>。</p>
      <p>极大无关组不一定唯一，但<strong>所含向量个数唯一</strong>，这个数就是向量组的<strong>秩</strong>，记作 <span class="katex-inline">$r(\alpha_1,\dots,\alpha_s)$</span>。原组中每个向量都可由极大无关组唯一表示。</p>
    </div>
    <div class="callout tip">
      <div class="co-title"><span class="ico">✓</span>求极大无关组与表示系数：列摆行变换</div>
      <ol class="tight">
        <li>把向量<strong>按列</strong>排成矩阵 <span class="katex-inline">$A=(\alpha_1,\dots,\alpha_s)$</span>；</li>
        <li>只做<strong>行变换</strong>，化为行最简形 <span class="katex-inline">$R$</span>；</li>
        <li><span class="katex-inline">$R$</span> 的主元列号对应的<strong>原向量</strong>，就是一个极大无关组；</li>
        <li>其余列在 <span class="katex-inline">$R$</span> 中的坐标，就是它用主元列表示的系数（因为行变换保持列向量之间的线性关系）。</li>
      </ol>
    </div>
    <div class="callout warn">
      <div class="co-title"><span class="ico">!</span>最大的坑：拿变换后的列向量当原向量</div>
      <p>行变换保持“列与列之间的线性关系”，但<strong>改变列向量本身</strong>。所以极大无关组要回到<strong>原矩阵</strong>取对应的列，不能直接取 <span class="katex-inline">$R$</span> 的列；表示系数则可以直接从 <span class="katex-inline">$R$</span> 读。</p>
    </div>

    <h3 id="ch3-4">3.4 齐次线性方程组 <span class="tag">解空间 + 基础解系</span></h3>
    <p>齐次方程组 <span class="katex-inline">$Ax=0$</span> 永远有零解。它的解集 <span class="katex-inline">$N(A)=\{x\mid Ax=0\}$</span> 是一个<strong>向量空间</strong>（称为零空间或解空间）。</p>
    <div class="formula-card">
      <div class="fc-label">DIMENSION</div>
      <div class="fc-title">基础解系与通解</div>
      <p>设 <span class="katex-inline">$A$</span> 为 <span class="katex-inline">$m\times n$</span>，<span class="katex-inline">$r(A)=r$</span>，则</p>
      <p>$$\dim N(A)=n-r.$$</p>
      <p>取 <span class="katex-inline">$n-r$</span> 个线性无关的解 <span class="katex-inline">$\xi_1,\dots,\xi_{n-r}$</span> 作为<strong>基础解系</strong>，则全部解为</p>
      <p>$$x=k_1\xi_1+k_2\xi_2+\cdots+k_{n-r}\xi_{n-r}\quad(k_i\in\R).$$</p>
    </div>
    <p>求基础解系的固定流程：</p>
    <ol>
      <li>对系数矩阵 <span class="katex-inline">$A$</span> 做行变换，化为<strong>行最简形</strong>；</li>
      <li>确定主元变量与自由变量，自由变量个数 <span class="katex-inline">$=n-r$</span>；</li>
      <li>令自由变量依次取单位向量（如 <span class="katex-inline">$(1,0,\dots,0)$</span> 等），回代求主元变量；</li>
      <li>写出基础解系与通解。</li>
    </ol>
    <div class="callout memo">
      <div class="co-title"><span class="ico">记</span>“基础解系含几个向量？”</div>
      <p>答案永远是 <span class="katex-inline">$n-r(A)$</span>，<strong>不是</strong> <span class="katex-inline">$r(A)$</span>，也<strong>不是</strong> <span class="katex-inline">$m-r(A)$</span>。这里 <span class="katex-inline">$n$</span> 是未知数个数（系数矩阵的列数），不是方程个数。</p>
    </div>

    <h3 id="ch3-5">3.5 非齐次线性方程组 <span class="tag">有解判定 + 通解结构</span></h3>
    <div class="formula-card">
      <div class="fc-label">SOLVABILITY</div>
      <div class="fc-title">有解判定</div>
      <p>设 <span class="katex-inline">$A$</span> 为 <span class="katex-inline">$m\times n$</span>，<span class="katex-inline">$b$</span> 为 <span class="katex-inline">$m$</span> 维列向量，则</p>
      <p>$$Ax=b\ \text{is solvable}\iff r(A)=r(A\mid b).$$</p>
      <p>进一步：</p>
      <ul class="tight">
        <li><span class="katex-inline">$r(A)=r(A\mid b)=n$</span>：唯一解；</li>
        <li><span class="katex-inline">$r(A)=r(A\mid b)=r<n$</span>：无穷多解，通解含 <span class="katex-inline">$n-r$</span> 个自由参数；</li>
        <li><span class="katex-inline">$r(A)<r(A\mid b)$</span>：无解。</li>
      </ul>
    </div>
    <div class="formula-card">
      <div class="fc-label">STRUCTURE</div>
      <div class="fc-title">非齐次通解 = 特解 + 齐次通解</div>
      <p>若 <span class="katex-inline">$\eta^*$</span> 是 <span class="katex-inline">$Ax=b$</span> 的一个特解，<span class="katex-inline">$\xi_1,\dots,\xi_{n-r}$</span> 是对应齐次方程组的基础解系，则全部解为</p>
      <p>$$\eta=\eta^*+k_1\xi_1+\cdots+k_{n-r}\xi_{n-r}.$$</p>
      <p>几何上，解集是一个<strong>仿射子空间</strong>（不经过原点的“平移平面”），不是向量空间（除非 <span class="katex-inline">$b=0$</span>）。</p>
    </div>
    <div class="callout tip">
      <div class="co-title"><span class="ico">✓</span>解的三条运算性质</div>
      <ul class="tight">
        <li>非齐次的两个解之差 <span class="katex-inline">$\eta_1-\eta_2$</span> 是齐次解；</li>
        <li>齐次解 + 非齐次解 = 非齐次解；</li>
        <li>非齐次解乘 <span class="katex-inline">$k$</span>：只有当 <span class="katex-inline">$k=1$</span> 时仍是解（因为 <span class="katex-inline">$A(k\eta)=kb\neq b$</span>）。</li>
      </ul>
    </div>

    <h3 id="ch3-6">3.6 向量空间（选学，但很值得学） <span class="tag">把“解”看成空间</span></h3>
    <p>若集合 <span class="katex-inline">$V\subseteq\R^n$</span> 对加法与数乘封闭，且含零向量，则称 <span class="katex-inline">$V$</span> 为<strong>向量空间</strong>（线性空间）。<span class="katex-inline">$V$</span> 中一组线性无关、且能线性表示 <span class="katex-inline">$V$</span> 中所有向量的向量组称为<strong>基</strong>，基所含向量个数称为<strong>维数</strong>。</p>
    <div class="formula-card">
      <div class="fc-label">SUBSPACES</div>
      <div class="fc-title">四个基本子空间</div>
      <p>对 <span class="katex-inline">$m\times n$</span> 实矩阵 <span class="katex-inline">$A$</span>：</p>
      <ul class="tight">
        <li><strong>列空间</strong> <span class="katex-inline">$\operatorname{Col}(A)=\{Ax\mid x\in\R^n\}\subseteq\R^m$</span>，维数 <span class="katex-inline">$r(A)$</span>；</li>
        <li><strong>零空间</strong> <span class="katex-inline">$N(A)=\{x\mid Ax=0\}\subseteq\R^n$</span>，维数 <span class="katex-inline">$n-r(A)$</span>；</li>
        <li><strong>行空间</strong> <span class="katex-inline">$\operatorname{Row}(A)=\operatorname{Col}(A^{\mathrm T})\subseteq\R^n$</span>，维数 <span class="katex-inline">$r(A)$</span>；</li>
        <li><strong>左零空间</strong> <span class="katex-inline">$N(A^{\mathrm T})\subseteq\R^m$</span>，维数 <span class="katex-inline">$m-r(A)$</span>。</li>
      </ul>
      <p>核心恒等式（秩—零化度定理）：</p>
      <p>$$\dim\operatorname{Col}(A)+\dim N(A)=n.$$</p>
    </div>
    <div class="callout link">
      <div class="co-title"><span class="ico">↔</span>基变换与坐标变换</div>
      <p>若 <span class="katex-inline">$(\beta_1,\dots,\beta_n)=(\alpha_1,\dots,\alpha_n)C$</span>，则同一向量的旧坐标 <span class="katex-inline">$x$</span> 与新坐标 <span class="katex-inline">$y$</span> 满足 <span class="katex-inline">$x=Cy$</span>，即 <span class="katex-inline">$y=C^{-1}x$</span>。这里的 <span class="katex-inline">$C$</span> 就是<strong>过渡矩阵</strong>。第 4 章的相似变换 <span class="katex-inline">$P^{-1}AP$</span>，本质上就是换基后线性变换的矩阵表示。</p>
    </div>

    <h3 id="ch3-7">3.7 与特征值、二次型的接口 <span class="tag">本章是后面的发动机</span></h3>
    <div class="callout link">
      <div class="co-title"><span class="ico">↔</span>三条直达第 4、5 章的桥</div>
      <ul class="tight">
        <li><strong>特征向量</strong>：<span class="katex-inline">$Av=\lambda v\iff(A-\lambda E)v=0$</span>。所以求特征向量就是求齐次方程组的非零解，特征子空间维数 <span class="katex-inline">$=n-r(A-\lambda E)$</span>。</li>
        <li><strong>可对角化</strong>：需要 <span class="katex-inline">$n$</span> 个线性无关的特征向量；等价于每个特征值的几何重数等于代数重数。</li>
        <li><strong>正定</strong>：二次型 <span class="katex-inline">$x^{\mathrm T}Ax>0$</span> 对一切 <span class="katex-inline">$x\neq0$</span> 成立，等价于 <span class="katex-inline">$A$</span> 的特征值全正；其判定又回到“顺序主子式”这个行列式问题。</li>
      </ul>
    </div>

    <details class="example">
      <summary><span class="ex-label">例 3.1</span>含参数的线性相关性</summary>
      <div class="ex-body">
        <p>设 <span class="katex-inline">$\alpha_1=(1,1,1)^{\mathrm T}$</span>，<span class="katex-inline">$\alpha_2=(1,2,3)^{\mathrm T}$</span>，<span class="katex-inline">$\alpha_3=(1,4,a)^{\mathrm T}$</span>，问 <span class="katex-inline">$a$</span> 为何值时它们线性相关？</p>
        <p><span class="sol-label">解</span>以它们为列作矩阵 <span class="katex-inline">$A=\begin{pmatrix}1&1&1\\1&2&4\\1&3&a\end{pmatrix}$</span>，则 <span class="katex-inline">$|A|=a-7$</span>。三个三维向量线性相关 <span class="katex-inline">$\iff|A|=0\iff a=7$</span>。</p>
        <p>当 <span class="katex-inline">$a=7$</span> 时，行变换得 <span class="katex-inline">$2\alpha_1-3\alpha_2+\alpha_3=0$</span>，确实相关。</p>
      </div>
    </details>

    <details class="example">
      <summary><span class="ex-label">例 3.2</span>求极大无关组并表示其余向量</summary>
      <div class="ex-body">
        <p>设 <span class="katex-inline">$\alpha_1=(1,1,0)^{\mathrm T}$</span>，<span class="katex-inline">$\alpha_2=(1,0,1)^{\mathrm T}$</span>，<span class="katex-inline">$\alpha_3=(0,1,1)^{\mathrm T}$</span>，<span class="katex-inline">$\alpha_4=(2,1,1)^{\mathrm T}$</span>，求一个极大无关组，并把其余向量用它表示。</p>
        <p><span class="sol-label">解</span>按列排成 <span class="katex-inline">$A=(\alpha_1,\alpha_2,\alpha_3,\alpha_4)=\begin{pmatrix}1&1&0&2\\1&0&1&1\\0&1&1&1\end{pmatrix}$</span>，行变换得行最简形</p>
        <p>$$R=\begin{pmatrix}1&0&0&1\\0&1&0&1\\0&0&1&0\end{pmatrix}.$$</p>
        <p>主元列为第 <span class="katex-inline">$1,2,3$</span> 列，故 <span class="katex-inline">$\{\alpha_1,\alpha_2,\alpha_3\}$</span> 是极大无关组，<span class="katex-inline">$r=3$</span>。第 4 列为 <span class="katex-inline">$(1,1,0)^{\mathrm T}$</span>，故 <span class="katex-inline">$\alpha_4=\alpha_1+\alpha_2$</span>。</p>
      </div>
    </details>

    <details class="example">
      <summary><span class="ex-label">例 3.3</span>齐次方程组：基础解系</summary>
      <div class="ex-body">
        <p>求方程组 <span class="katex-inline">$\begin{cases}x_1+x_2+x_3+x_4=0,\\x_1+2x_2+3x_3+4x_4=0,\\2x_1+3x_2+4x_3+5x_4=0\end{cases}$</span> 的基础解系与通解。</p>
        <p><span class="sol-label">解</span>系数矩阵行变换得</p>
        <p>$$\begin{pmatrix}1&1&1&1\\1&2&3&4\\2&3&4&5\end{pmatrix}\longrightarrow\begin{pmatrix}1&0&-1&-2\\0&1&2&3\\0&0&0&0\end{pmatrix}.$$</p>
        <p>故 <span class="katex-inline">$r=2$</span>，自由变量 <span class="katex-inline">$x_3,x_4$</span>，基础解系含 <span class="katex-inline">$4-2=2$</span> 个向量。令 <span class="katex-inline">$(x_3,x_4)=(1,0)$</span> 得 <span class="katex-inline">$\xi_1=(1,-2,1,0)^{\mathrm T}$</span>；令 <span class="katex-inline">$(x_3,x_4)=(0,1)$</span> 得 <span class="katex-inline">$\xi_2=(2,-3,0,1)^{\mathrm T}$</span>。</p>
        <p>通解：<span class="katex-inline">$x=k_1\xi_1+k_2\xi_2$</span>（<span class="katex-inline">$k_1,k_2$</span> 任意）。</p>
      </div>
    </details>

    <details class="example">
      <summary><span class="ex-label">例 3.4</span>含参数非齐次方程组：唯一、无穷、无解</summary>
      <div class="ex-body">
        <p>讨论方程组 <span class="katex-inline">$\begin{cases}x_1+x_2+x_3=1,\\x_1+ax_2+x_3=1,\\x_1+x_2+ax_3=1\end{cases}$</span> 的解。</p>
        <p><span class="sol-label">解</span>系数行列式 <span class="katex-inline">$|A|=(a-1)^2$</span>。</p>
        <ul class="tight">
          <li>当 <span class="katex-inline">$a\neq1$</span> 时，<span class="katex-inline">$|A|\neq0$</span>，唯一解。相减得 <span class="katex-inline">$(a-1)x_2=0$</span>、<span class="katex-inline">$(a-1)x_3=0$</span>，故 <span class="katex-inline">$x_2=x_3=0$</span>，<span class="katex-inline">$x_1=1$</span>，即 <span class="katex-inline">$x=(1,0,0)^{\mathrm T}$</span>。</li>
          <li>当 <span class="katex-inline">$a=1$</span> 时，三行相同，<span class="katex-inline">$r(A)=r(A\mid b)=1<3$</span>，无穷多解。通解为 <span class="katex-inline">$x=(1,0,0)^{\mathrm T}+c_1(-1,1,0)^{\mathrm T}+c_2(-1,0,1)^{\mathrm T}$</span>。</li>
        </ul>
        <p><strong>点评：</strong>参数题先找“临界值”（这里是 <span class="katex-inline">$a=1$</span>），再分别讨论秩。不要只写“<span class="katex-inline">$a\neq1$</span> 唯一解”就结束。</p>
      </div>
    </details>

    <details class="example">
      <summary><span class="ex-label">例 3.5</span>证明：线性组合后仍线性无关</summary>
      <div class="ex-body">
        <p>设 <span class="katex-inline">$\alpha_1,\alpha_2,\alpha_3$</span> 线性无关，证明 <span class="katex-inline">$\beta_1=\alpha_1+\alpha_2$</span>，<span class="katex-inline">$\beta_2=\alpha_2+\alpha_3$</span>，<span class="katex-inline">$\beta_3=\alpha_3+\alpha_1$</span> 线性无关。</p>
        <p><span class="sol-label">证</span>设 <span class="katex-inline">$k_1\beta_1+k_2\beta_2+k_3\beta_3=0$</span>，整理得</p>
        <p>$$(k_1+k_3)\alpha_1+(k_1+k_2)\alpha_2+(k_2+k_3)\alpha_3=0.$$</p>
        <p>由 <span class="katex-inline">$\alpha_1,\alpha_2,\alpha_3$</span> 无关，得</p>
        <p>$$\begin{cases}k_1+k_3=0,\\k_1+k_2=0,\\k_2+k_3=0.\end{cases}$$</p>
        <p>系数行列式 <span class="katex-inline">$\begin{vmatrix}1&0&1\\1&1&0\\0&1&1\end{vmatrix}=2\neq0$</span>，故只有零解 <span class="katex-inline">$k_1=k_2=k_3=0$</span>，所以 <span class="katex-inline">$\beta_1,\beta_2,\beta_3$</span> 线性无关。<span class="katex-inline">$\square$</span></p>
        <p><strong>点评：</strong>这类题的本质是：若 <span class="katex-inline">$(\beta_1,\beta_2,\beta_3)=(\alpha_1,\alpha_2,\alpha_3)C$</span> 且 <span class="katex-inline">$C$</span> 可逆，则 <span class="katex-inline">$\beta$</span> 组与 <span class="katex-inline">$\alpha$</span> 组同秩，故同无关。</p>
      </div>
    </details>

    <div class="callout warn">
      <div class="co-title"><span class="ico">!</span>本章易错清单</div>
      <ul class="tight">
        <li>“<span class="katex-inline">$Ax=0$</span> 有非零解”对应 <span class="katex-inline">$r(A)<n$</span>，不是 <span class="katex-inline">$r(A)<m$</span>；</li>
        <li>基础解系向量个数是 <span class="katex-inline">$n-r$</span>，别拿方程个数 <span class="katex-inline">$m$</span> 去减；</li>
        <li>非齐次解集不是向量空间，不能直接说“基础解系”；</li>
        <li>“<span class="katex-inline">$r(A)=r(A\mid b)$</span>”是有解，不是“唯一解”；唯一解还要 <span class="katex-inline">$r=n$</span>；</li>
        <li>向量组等价不是“秩相等”这么简单，还要能互相表示；</li>
        <li>行变换后主元列对应的是<strong>原矩阵</strong>的列，不是变换后矩阵的列。</li>
      </ul>
    </div>

    <div class="chapter-foot">
      <h4>本章小结 · 一句话带走</h4>
      <p>线性方程组是“向量表示”的坐标写法；秩决定一切：相关 <span class="katex-inline">$\leftrightarrow r<s$</span>，有解 <span class="katex-inline">$\leftrightarrow r(A)=r(A|b)$</span>，自由度 <span class="katex-inline">$\leftrightarrow n-r$</span>。</p>
      <div class="links">
        <a href="#ch4-1">下一章：特征值与特征向量</a>
        <a href="#ch6-3">跨章：秩的桥梁</a>
        <a href="#ch5-3">跨章：正定与特征值</a>
      </div>
    </div>
  </div>
</section>
"""