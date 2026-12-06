# -*- coding: utf-8 -*-
"""第 6 章 纵横贯通：把五章串成一张网。"""

HTML = r"""
<section class="section" id="ch6">
  <div class="sec-head">
    <div class="chapter-no">06</div>
    <div>
      <div class="chapter-tag">Chapter 06 · Connections</div>
      <h2>纵横贯通 <span class="en">The Whole Picture</span></h2>
    </div>
  </div>
  <p class="sec-lead">
    这一章不引入新知识，只做一件事：<strong>把前五章的概念、公式、判定条件接起来</strong>。
    期末综合题难，往往不是因为某个知识点没学，而是因为“看到条件想不到工具”。下面用一条主线、三种关系、五个数、一张秩的表，把整本书压成可调用的结构。
  </p>

  <div class="prose">
    <h3 id="ch6-1">6.1 一条主线：从 <span class="katex-inline">$Ax=b$</span> 到二次型 <span class="tag">每一步都在回答“有多少自由度”</span></h3>
    <div class="formula-card">
      <div class="fc-label">THE SPINE</div>
      <div class="fc-title">五章的逻辑链</div>
      <p><strong>① 行列式</strong>：方阵可逆吗？<span class="katex-inline">$|A|\neq0$</span>。当方程个数 = 未知数时，这决定唯一解是否存在。</p>
      <p><strong>② 矩阵</strong>：把方程组写成 <span class="katex-inline">$Ax=b$</span>；用初等变换把增广矩阵化成行最简形。</p>
      <p><strong>③ 秩</strong>：<span class="katex-inline">$r(A)$</span> 是独立方程的条数；<span class="katex-inline">$r(A)=r(A|b)$</span> 决定有解，<span class="katex-inline">$n-r(A)$</span> 决定自由度的个数。</p>
      <p><strong>④ 特征值</strong>：把 <span class="katex-inline">$Ax=b$</span> 中的 <span class="katex-inline">$b$</span> 换成 <span class="katex-inline">$\lambda x$</span>，研究“不变方向”；<span class="katex-inline">$(A-\lambda E)x=0$</span> 又是一个齐次方程组。</p>
      <p><strong>⑤ 二次型</strong>：把 <span class="katex-inline">$x^{\mathrm T}Ax$</span> 通过合同变换化成平方和；正交变换时，系数就是特征值。</p>
    </div>
    <div class="callout link">
      <div class="co-title"><span class="ico">↔</span>把“解方程”翻译成“找基”</div>
      <p>齐次方程 <span class="katex-inline">$Ax=0$</span> 的基础解系，是零空间 <span class="katex-inline">$N(A)$</span> 的一组基；非齐次通解是这个空间的一个“平移”。特征子空间 <span class="katex-inline">$N(A-\lambda E)$</span> 也是同样的东西。于是：<strong>解方程 = 找零空间的基；对角化 = 找一组由特征向量组成的基；化二次型 = 找一组使矩阵对角的基。</strong>三者是同一件事的不同包装。</p>
    </div>

    <h3 id="ch6-2">6.2 三种等价关系：等价、相似、合同 <span class="tag">先看“允许什么变换”</span></h3>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:15%">关系</th><th>定义</th><th>完全刻画</th><th>保持什么</th><th>典型问题</th></tr></thead>
        <tbody>
          <tr><td><strong>等价</strong></td><td><span class="katex-inline">$PAQ=B$</span>，<span class="katex-inline">$P,Q$</span> 可逆</td><td>同型且同秩</td><td>秩</td><td>求秩、等价标准形、解方程组</td></tr>
          <tr><td><strong>相似</strong></td><td><span class="katex-inline">$P^{-1}AP=B$</span></td><td>同一 Jordan 标准形（复数域；可对角化时同一对角阵）</td><td>特征值、迹、行列式、秩、Jordan 块</td><td>对角化、算 <span class="katex-inline">$A^k$</span></td></tr>
          <tr><td><strong>合同</strong></td><td><span class="katex-inline">$C^{\mathrm T}AC=B$</span>，<span class="katex-inline">$C$</span> 可逆</td><td>同秩且同正、负惯性指数</td><td>秩、惯性指数、对称性</td><td>二次型化标准形、正定性</td></tr>
        </tbody>
      </table>
    </div>
    <div class="callout memo">
      <div class="co-title"><span class="ico">记</span>包含关系，别记反</div>
      <ul class="tight">
        <li><strong>相似 <span class="katex-inline">$\Rightarrow$</span> 等价</strong>：相似矩阵秩相同。</li>
        <li><strong>正交相似 <span class="katex-inline">$\Rightarrow$</span> 相似且合同</strong>：<span class="katex-inline">$Q^{\mathrm T}AQ=Q^{-1}AQ$</span>，同一个变换既是相似又是合同。</li>
        <li><strong>对实对称矩阵，相似 <span class="katex-inline">$\Rightarrow$</span> 合同</strong>：相似保持全部特征值，因此正负惯性指数相同；但反过来不成立（<span class="katex-inline">$\diag(1,1,-1)$</span> 与 <span class="katex-inline">$\diag(2,3,-5)$</span> 合同但不相似）。</li>
        <li><strong>合同 <span class="katex-inline">$\nRightarrow$</span> 相似</strong>：合同只记“正负个数”，不记具体大小。</li>
        <li><strong>等价 <span class="katex-inline">$\nRightarrow$</span> 相似/合同</strong>：等价只看秩，信息最少。</li>
      </ul>
    </div>
    <div class="callout warn">
      <div class="co-title"><span class="ico">!</span>一个容易说错的结论</div>
      <p>很多资料写“相似不一定合同”。严格说：<strong>对实对称矩阵，相似一定合同</strong>；对非对称矩阵，合同一般不保持对称性，通常不放在同一语境比较。考试若要求判断“相似与合同”，先看矩阵是否实对称，再下结论。</p>
    </div>

    <h3 id="ch6-3">6.3 五个数：行列式、秩、迹、特征值、惯性指数 <span class="tag">它们不是并列的</span></h3>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:14%">数</th><th>定义/来源</th><th>回答什么问题</th><th>与其他数的关系</th></tr></thead>
        <tbody>
          <tr><td><strong>行列式</strong> <span class="katex-inline">$|A|$</span></td><td>方阵的标量指纹</td><td>可逆吗？体积缩放多少？</td><td><span class="katex-inline">$|A|=\prod\lambda_i$</span>；<span class="katex-inline">$|A|=0\iff$</span> 有零特征值</td></tr>
          <tr><td><strong>秩</strong> <span class="katex-inline">$r(A)$</span></td><td>独立行/列的最大个数</td><td>有多少独立信息？解有多少自由度？</td><td><span class="katex-inline">$\dim N(A)=n-r$</span>；可对角化时 <span class="katex-inline">$r=$</span> 非零特征值个数</td></tr>
          <tr><td><strong>迹</strong> <span class="katex-inline">$\operatorname{tr}(A)$</span></td><td>主对角元之和</td><td>特征值之和是多少？</td><td><span class="katex-inline">$\operatorname{tr}(A)=\sum\lambda_i$</span>；<span class="katex-inline">$\operatorname{tr}(AB)=\operatorname{tr}(BA)$</span></td></tr>
          <tr><td><strong>特征值</strong> <span class="katex-inline">$\lambda_i$</span></td><td><span class="katex-inline">$|\lambda E-A|=0$</span> 的根</td><td>在哪些方向只伸缩？伸缩多少？</td><td>决定 <span class="katex-inline">$|A|,\operatorname{tr}(A)$</span>、可对角化、正定性</td></tr>
          <tr><td><strong>惯性指数</strong> <span class="katex-inline">$(p,q)$</span></td><td>标准形中正、负平方项个数</td><td>二次型在哪些方向“向上/向下”？</td><td><span class="katex-inline">$p+q=r(A)$</span>；<span class="katex-inline">$p=$</span> 正特征值个数（实对称）</td></tr>
        </tbody>
      </table>
    </div>
    <div class="callout warn">
      <div class="co-title"><span class="ico">!</span>“秩 = 非零特征值个数”有条件</div>
      <p>只有<strong>可对角化</strong>时才成立。反例：<span class="katex-inline">$A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$</span> 的特征值全是 <span class="katex-inline">$0$</span>，但 <span class="katex-inline">$r(A)=1$</span>。所以不能拿“非零特征值个数”当秩的通用定义。</p>
    </div>

    <h3 id="ch6-4">6.4 可逆的等价刻画 <span class="tag">期末选择题的“万能清单”</span></h3>
    <p>设 <span class="katex-inline">$A$</span> 为 <span class="katex-inline">$n$</span> 阶方阵，以下命题<strong>两两等价</strong>：</p>
    <div class="checklist">
      <li><b>01</b><span><span class="katex-inline">$|A|\neq0$</span>。</span></li>
      <li><b>02</b><span><span class="katex-inline">$r(A)=n$</span>。</span></li>
      <li><b>03</b><span><span class="katex-inline">$A$</span> 的列向量线性无关。</span></li>
      <li><b>04</b><span><span class="katex-inline">$A$</span> 的行向量线性无关。</span></li>
      <li><b>05</b><span>齐次方程 <span class="katex-inline">$Ax=0$</span> 只有零解。</span></li>
      <li><b>06</b><span>对任意 <span class="katex-inline">$b$</span>，<span class="katex-inline">$Ax=b$</span> 有唯一解。</span></li>
      <li><b>07</b><span><span class="katex-inline">$A$</span> 没有零特征值。</span></li>
      <li><b>08</b><span><span class="katex-inline">$A$</span> 行等价于单位矩阵 <span class="katex-inline">$E$</span>。</span></li>
      <li><b>09</b><span><span class="katex-inline">$A$</span> 可写成若干初等矩阵的乘积。</span></li>
      <li><b>10</b><span><span class="katex-inline">$A^*$</span> 可逆（等价于 <span class="katex-inline">$|A|\neq0$</span>）。</span></li>
      <li><b>11</b><span><span class="katex-inline">$A^{\mathrm T}A$</span> 正定（实矩阵）。</span></li>
      <li><b>12</b><span><span class="katex-inline">$\operatorname{Col}(A)=\R^n$</span>，即 <span class="katex-inline">$A$</span> 定义的线性变换是满射（从而是双射）。</span></li>
    </div>
    <div class="callout tip">
      <div class="co-title"><span class="ico">✓</span>怎么用这张表</div>
      <p>选择题里出现“可逆”“满秩”“唯一解”“无关”“非零特征值”中的任意一个，立刻把其余五个在脑子里过一遍。证明题里要证可逆，优先选<strong>构造逆</strong>（<span class="katex-inline">$AB=E$</span>）、<strong>证行列式非零</strong>、<strong>证齐次方程只有零解</strong>三条路。</p>
    </div>

    <h3 id="ch6-5">6.5 秩的桥梁：一张表看懂“为什么都问秩” <span class="tag">把问题翻译成秩</span></h3>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:30%">问题</th><th>秩的语言</th><th>结论/公式</th></tr></thead>
        <tbody>
          <tr><td>向量组是否线性相关？</td><td><span class="katex-inline">$r(\alpha_1,\dots,\alpha_s)$</span> 与 <span class="katex-inline">$s$</span> 比较</td><td>相关 <span class="katex-inline">$\iff r<s$</span>；无关 <span class="katex-inline">$\iff r=s$</span></td></tr>
          <tr><td><span class="katex-inline">$Ax=b$</span> 是否有解？</td><td><span class="katex-inline">$r(A)$</span> 与 <span class="katex-inline">$r(A|b)$</span> 比较</td><td>有解 <span class="katex-inline">$\iff r(A)=r(A|b)$</span></td></tr>
          <tr><td>解是否唯一？</td><td><span class="katex-inline">$r(A)$</span> 与 <span class="katex-inline">$n$</span> 比较</td><td>唯一 <span class="katex-inline">$\iff r(A)=n$</span></td></tr>
          <tr><td>齐次解空间多大？</td><td><span class="katex-inline">$n-r(A)$</span></td><td><span class="katex-inline">$\dim N(A)=n-r(A)$</span></td></tr>
          <tr><td>特征子空间多大？</td><td><span class="katex-inline">$n-r(A-\lambda E)$</span></td><td>几何重数 <span class="katex-inline">$=n-r(A-\lambda E)$</span></td></tr>
          <tr><td>能否对角化？</td><td>各特征子空间维数之和</td><td><span class="katex-inline">$\sum_i n-r(A-\lambda_iE)=n$</span></td></tr>
          <tr><td>二次型的秩？</td><td><span class="katex-inline">$r(A)$</span></td><td><span class="katex-inline">$p+q=r(A)$</span></td></tr>
          <tr><td><span class="katex-inline">$AX=B$</span> 是否有解？</td><td><span class="katex-inline">$r(A)$</span> 与 <span class="katex-inline">$r(A|B)$</span> 比较</td><td>有解 <span class="katex-inline">$\iff r(A)=r(A|B)$</span></td></tr>
          <tr><td>伴随矩阵的秩？</td><td><span class="katex-inline">$r(A)$</span> 与 <span class="katex-inline">$n-1$</span> 比较</td><td>满秩/<span class="katex-inline">$1$</span>/<span class="katex-inline">$0$</span> 三档</td></tr>
          <tr><td>乘积的秩？</td><td>秩不等式</td><td><span class="katex-inline">$r(AB)\le\min$</span>，<span class="katex-inline">$r(AB)\ge r(A)+r(B)-n$</span></td></tr>
        </tbody>
      </table>
    </div>

    <h3 id="ch6-6">6.6 公式网络：带条件的公式才安全 <span class="tag">考试写错条件，等于没写</span></h3>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:30%">公式</th><th>成立条件</th><th>常见用途</th></tr></thead>
        <tbody>
          <tr><td><span class="katex-inline">$|AB|=|A||B|$</span></td><td><span class="katex-inline">$A,B$</span> 同阶方阵</td><td>行列式计算、可逆性</td></tr>
          <tr><td><span class="katex-inline">$|kA|=k^n|A|$</span></td><td><span class="katex-inline">$A$</span> 为 <span class="katex-inline">$n$</span> 阶</td><td>选择题高频陷阱</td></tr>
          <tr><td><span class="katex-inline">$|A^*|=|A|^{n-1}$</span></td><td><span class="katex-inline">$A$</span> 为 <span class="katex-inline">$n\ge2$</span> 阶</td><td>伴随矩阵计算</td></tr>
          <tr><td><span class="katex-inline">$(AB)^{-1}=B^{-1}A^{-1}$</span></td><td><span class="katex-inline">$A,B$</span> 可逆且同阶</td><td>矩阵方程、穿脱原则</td></tr>
          <tr><td><span class="katex-inline">$AA^*=A^*A=|A|E$</span></td><td>任意方阵</td><td>逆矩阵、伴随恒等式</td></tr>
          <tr><td><span class="katex-inline">$r(AB)\ge r(A)+r(B)-n$</span></td><td><span class="katex-inline">$A$</span> 为 <span class="katex-inline">$m\times n$</span>，<span class="katex-inline">$B$</span> 为 <span class="katex-inline">$n\times s$</span></td><td>秩不等式证明</td></tr>
          <tr><td><span class="katex-inline">$AB=0\Rightarrow r(A)+r(B)\le n$</span></td><td><span class="katex-inline">$A$</span> 的列数 = <span class="katex-inline">$B$</span> 的行数 <span class="katex-inline">$n$</span></td><td>零积、伴随、幂等</td></tr>
          <tr><td><span class="katex-inline">$r(A^{\mathrm T}A)=r(A)$</span></td><td><span class="katex-inline">$A$</span> 为实矩阵</td><td>最小二乘、正定</td></tr>
          <tr><td><span class="katex-inline">$\sum\lambda_i=\operatorname{tr}(A)$</span></td><td>任意方阵（含复特征值）</td><td>求参数、验算</td></tr>
          <tr><td><span class="katex-inline">$\prod\lambda_i=|A|$</span></td><td>任意方阵</td><td>求参数、判断可逆</td></tr>
          <tr><td><span class="katex-inline">$\dim N(A)=n-r(A)$</span></td><td><span class="katex-inline">$A$</span> 为 <span class="katex-inline">$m\times n$</span></td><td>基础解系、特征子空间</td></tr>
          <tr><td><span class="katex-inline">$p+q=r(A)$</span></td><td><span class="katex-inline">$A$</span> 为实对称</td><td>惯性定理、合同判定</td></tr>
        </tbody>
      </table>
    </div>

    <h3 id="ch6-7">6.7 三种标准形：同一个矩阵，三种视角 <span class="tag">最后一张总表</span></h3>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:16%">标准形</th><th>形式</th><th>允许变换</th><th>不变量</th><th>存在范围</th></tr></thead>
        <tbody>
          <tr><td><strong>等价标准形</strong></td><td><span class="katex-inline">$\begin{pmatrix}E_r&0\\0&0\end{pmatrix}$</span></td><td><span class="katex-inline">$P,Q$</span> 可逆（行、列变换）</td><td>秩 <span class="katex-inline">$r$</span></td><td>任意 <span class="katex-inline">$m\times n$</span> 矩阵</td></tr>
          <tr><td><strong>相似标准形</strong></td><td><span class="katex-inline">$\Lambda$</span> 或 Jordan 形</td><td><span class="katex-inline">$P^{-1}AP$</span></td><td>特征值、Jordan 块</td><td>方阵（可对角化时取对角）</td></tr>
          <tr><td><strong>合同标准形</strong></td><td><span class="katex-inline">$\diag(E_p,-E_q,0)$</span></td><td><span class="katex-inline">$C^{\mathrm T}AC$</span></td><td>秩、惯性指数 <span class="katex-inline">$(p,q)$</span></td><td>实对称矩阵</td></tr>
        </tbody>
      </table>
    </div>
    <div class="callout memo">
      <div class="co-title"><span class="ico">记</span>一张图记住三者关系</div>
      <p><span class="katex-inline">$\text{orthogonal similar}\;\Longrightarrow\;\text{similar}\;\Longrightarrow\;\text{equivalent}$</span>；</p>
      <p><span class="katex-inline">$\text{orthogonal similar}\;\Longrightarrow\;\text{congruent}\;\Longrightarrow\;\text{equivalent}$</span>。</p>
      <p>正交相似是“最苛刻”的：既要求特征值相同，又要求特征向量正交；合同只看正负惯性；等价只看秩。</p>
    </div>

    <h3 id="ch6-8">6.8 解题策略：看到条件，第一反应该做什么 <span class="tag">把知识变成动作</span></h3>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:27%">题面信号</th><th>第一反应</th><th>首选工具</th></tr></thead>
        <tbody>
          <tr><td>出现 <span class="katex-inline">$|A|$</span>、<span class="katex-inline">$|A+B|$</span></td><td>能不能化三角？能不能用特征值？</td><td>性质化三角、展开、<span class="katex-inline">$|A|=\prod\lambda$</span></td></tr>
          <tr><td>出现 <span class="katex-inline">$r(A)$</span></td><td>行阶梯；极大无关组；解空间维数</td><td>初等变换、秩不等式</td></tr>
          <tr><td>出现 <span class="katex-inline">$Ax=0$</span></td><td>基础解系；线性相关；零空间</td><td><span class="katex-inline">$n-r$</span>、行最简形</td></tr>
          <tr><td>出现 <span class="katex-inline">$Ax=b$</span></td><td>增广秩；特解 + 齐次通解</td><td><span class="katex-inline">$r(A)=r(A|b)$</span></td></tr>
          <tr><td>出现 <span class="katex-inline">$A^2=A$</span></td><td>幂等；特征值 <span class="katex-inline">$0,1$</span>；可对角化</td><td>分解 <span class="katex-inline">$x=Ax+(x-Ax)$</span>、秩恒等式</td></tr>
          <tr><td>出现 <span class="katex-inline">$A^{\mathrm T}A$</span></td><td>半正定；列满秩时正定；<span class="katex-inline">$r$</span> 不变</td><td>正定判定、最小二乘</td></tr>
          <tr><td>出现“实对称”</td><td>正交对角化；特征值实；不同特征向量正交</td><td>谱定理、施密特</td></tr>
          <tr><td>出现“二次型”</td><td>写对称矩阵；合同；惯性指数</td><td>配方、正交变换、顺序主子式</td></tr>
          <tr><td>出现参数</td><td>找临界值；分情况讨论</td><td>行列式、秩、正定条件</td></tr>
          <tr><td>要求“证明线性无关”</td><td>设组合为零；用秩；用特征值</td><td>定义法、矩阵可逆</td></tr>
          <tr><td>要求“证明可对角化”</td><td>数特征向量；几何=代数</td><td><span class="katex-inline">$\sum n-r(A-\lambda E)=n$</span></td></tr>
          <tr><td>要求“证明正定”</td><td>定义；特征值；顺序主子式；合同 <span class="katex-inline">$E$</span></td><td>四选一，看题给条件</td></tr>
        </tbody>
      </table>
    </div>

    <details class="example">
      <summary><span class="ex-label">例 6.1</span>特征值链条：一个条件，连问三题</summary>
      <div class="ex-body">
        <p>设三阶矩阵 <span class="katex-inline">$A$</span> 的特征值为 <span class="katex-inline">$1,1,2$</span>，求 <span class="katex-inline">$|A|$</span>、<span class="katex-inline">$\operatorname{tr}(A)$</span>、<span class="katex-inline">$|A^*+E|$</span>、<span class="katex-inline">$|A^2-A+E|$</span>。</p>
        <p><span class="sol-label">解</span><span class="katex-inline">$|A|=1\cdot1\cdot2=2$</span>，<span class="katex-inline">$\operatorname{tr}(A)=1+1+2=4$</span>。</p>
        <p><span class="katex-inline">$A^*$</span> 的特征值为 <span class="katex-inline">$|A|/\lambda_i=2,2,1$</span>，故 <span class="katex-inline">$A^*+E$</span> 的特征值为 <span class="katex-inline">$3,3,2$</span>，</p>
        <p>$$|A^*+E|=3\cdot3\cdot2=18.$$</p>
        <p><span class="katex-inline">$A^2-A+E$</span> 的特征值为 <span class="katex-inline">$f(1)=1,\ f(1)=1,\ f(2)=3$</span>，故行列式为 <span class="katex-inline">$3$</span>。</p>
        <p><strong>点评：</strong>只要矩阵可对角化（这里特征值有重根，但未给可对角化条件；若不可对角化，<span class="katex-inline">$f(A)$</span> 的特征值仍按 <span class="katex-inline">$f(\lambda)$</span> 计，重数按代数重数），就可以用“特征值代入”。本题关键是把 <span class="katex-inline">$A^*$</span> 写成 <span class="katex-inline">$|A|A^{-1}$</span>。</p>
      </div>
    </details>

    <details class="example">
      <summary><span class="ex-label">例 6.2</span>一题串起相似、合同、正定</summary>
      <div class="ex-body">
        <p>设 <span class="katex-inline">$A=\begin{pmatrix}1&2\\2&1\end{pmatrix}$</span>。求 <span class="katex-inline">$A$</span> 的特征值、正交对角化，并判断二次型 <span class="katex-inline">$f=x^{\mathrm T}Ax$</span> 是否正定。</p>
        <p><span class="sol-label">解</span><span class="katex-inline">$|\lambda E-A|=(\lambda-3)(\lambda+1)$</span>，特征值 <span class="katex-inline">$3,-1$</span>。</p>
        <p>对应单位特征向量 <span class="katex-inline">$\frac1{\sqrt2}(1,1)^{\mathrm T}$</span>、<span class="katex-inline">$\frac1{\sqrt2}(1,-1)^{\mathrm T}$</span>，令</p>
        <p>$$Q=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad Q^{\mathrm T}AQ=\begin{pmatrix}3&0\\0&-1\end{pmatrix}.$$</p>
        <p>故 <span class="katex-inline">$f=3y_1^2-y_2^2$</span>，有正有负，<strong>不正定</strong>（且不定）。</p>
        <p><strong>点评：</strong>正交变换下 <span class="katex-inline">$A$</span> 既相似又合同于 <span class="katex-inline">$\diag(3,-1)$</span>；惯性指数 <span class="katex-inline">$(1,1)$</span>，秩 <span class="katex-inline">$2$</span>，<span class="katex-inline">$|A|=-3$</span>，<span class="katex-inline">$\operatorname{tr}(A)=2$</span>。</p>
      </div>
    </details>

    <details class="example">
      <summary><span class="ex-label">例 6.3</span>幂等 + 秩 + 行列式</summary>
      <div class="ex-body">
        <p>设 <span class="katex-inline">$A$</span> 为三阶矩阵，<span class="katex-inline">$A^2=A$</span>，且 <span class="katex-inline">$r(A)=2$</span>，求 <span class="katex-inline">$|A+E|$</span>。</p>
        <p><span class="sol-label">解</span>由 <span class="katex-inline">$A^2=A$</span> 知特征值只能是 <span class="katex-inline">$0$</span> 或 <span class="katex-inline">$1$</span>；且 <span class="katex-inline">$A$</span> 可对角化（见例 4.4）。</p>
        <p>可对角化时，秩等于非零特征值个数，故 <span class="katex-inline">$A$</span> 的特征值为 <span class="katex-inline">$1,1,0$</span>。于是 <span class="katex-inline">$A+E$</span> 的特征值为 <span class="katex-inline">$2,2,1$</span>，</p>
        <p>$$|A+E|=2\cdot2\cdot1=4.$$</p>
        <p><strong>点评：</strong>“幂等 <span class="katex-inline">$\to$</span> 特征值 <span class="katex-inline">$0/1$</span> <span class="katex-inline">$\to$</span> 可对角化 <span class="katex-inline">$\to$</span> 秩 = 非零特征值个数”是完整的推理链，缺一不可。</p>
      </div>
    </details>

    <div class="chapter-foot">
      <h4>本章小结 · 一句话带走</h4>
      <p>把“可逆、相关、有解、可对角化、正定”全部翻译成<strong>秩、特征值、惯性指数</strong>三种语言；看到条件，先问“它在说哪个不变量”，再选变换。</p>
      <div class="links">
        <a href="#ch7">下一章：题型与易错</a>
        <a href="#ch6-4">回看：可逆的 12 个刻画</a>
        <a href="#ch6-7">回看：三种标准形</a>
      </div>
    </div>
  </div>
</section>
"""