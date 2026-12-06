# -*- coding: utf-8 -*-
"""第 7 章 题型、易错与考前计划。"""

HTML = r"""
<section class="section" id="ch7">
  <div class="sec-head">
    <div class="chapter-no">07</div>
    <div>
      <div class="chapter-tag">Chapter 07 · Exam Skills</div>
      <h2>题型、易错与考前计划 <span class="en">Exam Playbook</span></h2>
    </div>
  </div>
  <p class="sec-lead">
    最后一章把知识变成“考场动作”。计算题要稳，证明题要写全条件，选择题要快。
    下面按题型给出标准流程、检查点和常见失分原因，最后附一份 7 天复习计划。
  </p>

  <div class="prose">
    <h3 id="ch7-1">7.1 计算题型：标准动作与检查点 <span class="tag">把会做的分拿满</span></h3>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:18%">题型</th><th>标准动作</th><th>检查点</th><th>建议用时</th></tr></thead>
        <tbody>
          <tr><td><strong>n 阶行列式</strong></td><td>观察结构 → 造零 → 化三角/展开 → 代公式</td><td>交换次数、倍乘系数、展开符号、特殊结构是否套错</td><td>8–12 分钟</td></tr>
          <tr><td><strong>求逆矩阵</strong></td><td>二阶公式 / 伴随 / <span class="katex-inline">$(A|E)\to(E|A^{-1})$</span></td><td><span class="katex-inline">$AA^{-1}=E$</span> 抽查一列；<span class="katex-inline">$|A^{-1}|=1/|A|$</span></td><td>8–10 分钟</td></tr>
          <tr><td><strong>解矩阵方程</strong></td><td>先移项、提取公因子，再判断可逆，最后代入</td><td>左乘/右乘顺序；<span class="katex-inline">$AX=B$</span> 与 <span class="katex-inline">$XA=B$</span> 别混</td><td>6–8 分钟</td></tr>
          <tr><td><strong>含参方程组</strong></td><td>写增广矩阵 → 行变换 → 按秩分类（唯一/无穷/无解）</td><td>临界值是否代回原方程；参数是否漏讨论</td><td>12–15 分钟</td></tr>
          <tr><td><strong>基础解系</strong></td><td>行最简形 → 定主元/自由变量 → 令自由变量取单位向量 → 回代</td><td>向量个数 <span class="katex-inline">$n-r$</span>；每个向量代回原方程</td><td>10–12 分钟</td></tr>
          <tr><td><strong>特征值/特征向量</strong></td><td>特征方程 → 每个 <span class="katex-inline">$\lambda$</span> 解 <span class="katex-inline">$(A-\lambda E)x=0$</span></td><td>特征向量非零；几何重数 ≤ 代数重数</td><td>10–12 分钟</td></tr>
          <tr><td><strong>对角化</strong></td><td>求特征值 → 求特征向量 → 凑够 <span class="katex-inline">$n$</span> 个 → 排 <span class="katex-inline">$P$</span> 与 <span class="katex-inline">$\Lambda$</span></td><td><span class="katex-inline">$P$</span> 列与 <span class="katex-inline">$\Lambda$</span> 顺序；<span class="katex-inline">$P$</span> 是否可逆</td><td>12–15 分钟</td></tr>
          <tr><td><strong>实对称正交对角化</strong></td><td>特征值 → 特征向量 → 施密特 → 单位化 → 排 <span class="katex-inline">$Q$</span></td><td><span class="katex-inline">$Q^{\mathrm T}Q=E$</span>；不同特征值向量是否已正交</td><td>15–18 分钟</td></tr>
          <tr><td><strong>二次型化标准形</strong></td><td>写对称矩阵 → 配方或正交变换 → 写标准形/规范形</td><td>交叉项系数除以 2；替换矩阵可逆</td><td>12–15 分钟</td></tr>
          <tr><td><strong>正定判定</strong></td><td>顺序主子式 / 特征值 / 合同 <span class="katex-inline">$E$</span></td><td>是否所有阶都 <span class="katex-inline">$>0$</span>；参数取交集</td><td>8–10 分钟</td></tr>
        </tbody>
      </table>
    </div>

    <h3 id="ch7-2">7.2 证明题型：四套模板 <span class="tag">证明题不是“想出来”，是“套出来”</span></h3>
    <div class="formula-card">
      <div class="fc-label">TEMPLATE 01</div>
      <div class="fc-title">证明线性无关</div>
      <ol class="tight">
        <li>设 <span class="katex-inline">$k_1\alpha_1+\cdots+k_s\alpha_s=0$</span>；</li>
        <li>用已知条件构造方程组，或左乘可逆矩阵，或比较分量；</li>
        <li>推出 <span class="katex-inline">$k_1=\cdots=k_s=0$</span>；</li>
        <li>下结论。</li>
      </ol>
      <p><strong>常用变体：</strong>若 <span class="katex-inline">$(\beta_1,\dots,\beta_s)=(\alpha_1,\dots,\alpha_s)C$</span> 且 <span class="katex-inline">$C$</span> 可逆，则 <span class="katex-inline">$\beta$</span> 组与 <span class="katex-inline">$\alpha$</span> 组同秩，故同无关。</p>
    </div>
    <div class="formula-card">
      <div class="fc-label">TEMPLATE 02</div>
      <div class="fc-title">证明秩不等式</div>
      <ol class="tight">
        <li>把矩阵看成线性映射，用“像空间包含”给上界（<span class="katex-inline">$r(A+B)\le r(A)+r(B)$</span>，<span class="katex-inline">$r(AB)\le r(A)$</span>）；</li>
        <li>用“零空间”或“<span class="katex-inline">$AB=0$</span>”给上界（<span class="katex-inline">$r(A)+r(B)\le n$</span>）；</li>
        <li>用 <span class="katex-inline">$E$</span>、已知等式给下界（如 <span class="katex-inline">$A-(A-E)=E$</span>）；</li>
        <li>夹逼得等号或不等式。</li>
      </ol>
    </div>
    <div class="formula-card">
      <div class="fc-label">TEMPLATE 03</div>
      <div class="fc-title">证明可对角化</div>
      <ol class="tight">
        <li>求出所有特征值；</li>
        <li>对每个特征值求 <span class="katex-inline">$n-r(A-\lambda E)$</span>；</li>
        <li>验证总和 <span class="katex-inline">$=n$</span>，或证明有 <span class="katex-inline">$n$</span> 个线性无关特征向量；</li>
        <li>写出 <span class="katex-inline">$P$</span> 与 <span class="katex-inline">$\Lambda$</span>。</li>
      </ol>
      <p><strong>常用充分条件：</strong><span class="katex-inline">$n$</span> 个不同特征值；<span class="katex-inline">$A^2=A$</span>；<span class="katex-inline">$A$</span> 实对称。</p>
    </div>
    <div class="formula-card">
      <div class="fc-label">TEMPLATE 04</div>
      <div class="fc-title">证明正定</div>
      <ol class="tight">
        <li>写二次型矩阵 <span class="katex-inline">$A$</span>，确认对称；</li>
        <li>选一条路：定义（对任意 <span class="katex-inline">$x\neq0$</span> 配方）、特征值全正、顺序主子式全正、合同于 <span class="katex-inline">$E$</span>、存在可逆 <span class="katex-inline">$C$</span> 使 <span class="katex-inline">$A=C^{\mathrm T}C$</span>；</li>
        <li>写清“对任意非零 <span class="katex-inline">$x$</span>”或“所有阶”的条件；</li>
        <li>下结论。</li>
      </ol>
    </div>

    <h3 id="ch7-3">7.3 高频易错点：考前逐条核对 <span class="tag">这些都是阅卷老师见过的错</span></h3>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:6%">#</th><th style="width:38%">易错点</th><th>正确做法</th></tr></thead>
        <tbody>
          <tr><td>1</td><td><span class="katex-inline">$|kA|=k|A|$</span></td><td><span class="katex-inline">$|kA|=k^n|A|$</span></td></tr>
          <tr><td>2</td><td><span class="katex-inline">$|A+B|=|A|+|B|$</span></td><td>一般不等，别拆</td></tr>
          <tr><td>3</td><td><span class="katex-inline">$AB=BA$</span></td><td>一般不可交换</td></tr>
          <tr><td>4</td><td><span class="katex-inline">$AB=0\Rightarrow A=0$</span> 或 <span class="katex-inline">$B=0$</span></td><td>可能有零因子</td></tr>
          <tr><td>5</td><td><span class="katex-inline">$AB=AC\Rightarrow B=C$</span></td><td>仅当 <span class="katex-inline">$A$</span> 可逆</td></tr>
          <tr><td>6</td><td><span class="katex-inline">$(AB)^{-1}=A^{-1}B^{-1}$</span></td><td><span class="katex-inline">$B^{-1}A^{-1}$</span></td></tr>
          <tr><td>7</td><td><span class="katex-inline">$(AB)^{\mathrm T}=A^{\mathrm T}B^{\mathrm T}$</span></td><td><span class="katex-inline">$B^{\mathrm T}A^{\mathrm T}$</span></td></tr>
          <tr><td>8</td><td><span class="katex-inline">$(A+B)^2=A^2+2AB+B^2$</span></td><td>仅当 <span class="katex-inline">$AB=BA$</span></td></tr>
          <tr><td>9</td><td><span class="katex-inline">$r(A+B)=r(A)+r(B)$</span></td><td>只有 <span class="katex-inline">$\le$</span></td></tr>
          <tr><td>10</td><td><span class="katex-inline">$r(AB)=\min\{r(A),r(B)\}$</span></td><td>只有 <span class="katex-inline">$\le$</span>，可能更小</td></tr>
          <tr><td>11</td><td>基础解系含 <span class="katex-inline">$r$</span> 个向量</td><td>含 <span class="katex-inline">$n-r$</span> 个</td></tr>
          <tr><td>12</td><td>非齐次解集是向量空间</td><td>是仿射子空间，除非 <span class="katex-inline">$b=0$</span></td></tr>
          <tr><td>13</td><td>特征向量可以是零向量</td><td>必须非零</td></tr>
          <tr><td>14</td><td>不同特征值的特征向量必正交</td><td>只有实对称矩阵才保证</td></tr>
          <tr><td>15</td><td>有 <span class="katex-inline">$n$</span> 个特征值就可对角化</td><td>要看几何重数是否够</td></tr>
          <tr><td>16</td><td>特征多项式相同 <span class="katex-inline">$\Rightarrow$</span> 相似</td><td>不一定，还要 Jordan 块相同</td></tr>
          <tr><td>17</td><td><span class="katex-inline">$P^{-1}AP=\Lambda$</span> 中 <span class="katex-inline">$P$</span> 的列顺序随意</td><td>必须与 <span class="katex-inline">$\Lambda$</span> 对角元对应</td></tr>
          <tr><td>18</td><td>合同 <span class="katex-inline">$\Rightarrow$</span> 相似</td><td>合同只看惯性，不保特征值</td></tr>
          <tr><td>19</td><td>相似 <span class="katex-inline">$\Rightarrow$</span> 合同（对非对称矩阵）</td><td>对称矩阵范围内成立；非对称不谈合同</td></tr>
          <tr><td>20</td><td>正定只看 <span class="katex-inline">$|A|>0$</span></td><td>所有顺序主子式 <span class="katex-inline">$>0$</span></td></tr>
          <tr><td>21</td><td>半正定只看顺序主子式</td><td>要看所有主子式</td></tr>
          <tr><td>22</td><td>二次型交叉项系数直接当矩阵元素</td><td>要除以 2</td></tr>
          <tr><td>23</td><td>正交变换的 <span class="katex-inline">$Q$</span> 不单位化</td><td>列必须标准正交</td></tr>
          <tr><td>24</td><td>行变换后拿新列当原列向量</td><td>极大无关组要回到原矩阵取列</td></tr>
          <tr><td>25</td><td>克拉默法则用于 <span class="katex-inline">$m\neq n$</span> 或 <span class="katex-inline">$D=0$</span></td><td>只用于 <span class="katex-inline">$n$</span> 元 <span class="katex-inline">$n$</span> 方程且 <span class="katex-inline">$D\neq0$</span></td></tr>
        </tbody>
      </table>
    </div>

    <h3 id="ch7-4">7.4 考场策略：三遍做题法 <span class="tag">先拿满会做的，再啃难题</span></h3>
    <div class="kp-grid">
      <div class="kp">
        <span class="k">第一遍 · 40% 时间</span>
        <b>稳拿基础分</b>
        <span>选择、填空、直接计算。遇到卡壳超过 3 分钟就跳过，标记后走。</span>
      </div>
      <div class="kp">
        <span class="k">第二遍 · 40% 时间</span>
        <b>主攻大题</b>
        <span>方程组、特征值、二次型。每道题先写“思路框”，再落笔，避免半途改路。</span>
      </div>
      <div class="kp">
        <span class="k">第三遍 · 20% 时间</span>
        <b>检查与补漏</b>
        <span>代回验算、检查符号/顺序/参数讨论；证明题补写“由…得…”的条件。</span>
      </div>
    </div>
    <div class="callout tip">
      <div class="co-title"><span class="ico">✓</span>最后 10 分钟检查清单</div>
      <ul class="tight">
        <li>行列式：交换次数、倍乘系数、展开符号；</li>
        <li>矩阵：<span class="katex-inline">$AB$</span> 顺序、逆的顺序、伴随转置；</li>
        <li>方程组：<span class="katex-inline">$r(A)$</span> 与 <span class="katex-inline">$r(A|b)$</span> 是否都写了，自由变量个数；</li>
        <li>特征值：<span class="katex-inline">$\sum\lambda=\operatorname{tr}$</span>、<span class="katex-inline">$\prod\lambda=|A|$</span> 快速验算；</li>
        <li>二次型：矩阵是否对称、交叉项是否除以 2、顺序主子式是否取全。</li>
      </ul>
    </div>

    <h3 id="ch7-5">7.5 考前 7 天计划 <span class="tag">每天 2–3 小时，按表执行</span></h3>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:12%">天数</th><th style="width:32%">主任务</th><th>配套练习</th><th style="width:12%">完成</th></tr></thead>
        <tbody>
          <tr><td><strong>Day 1</strong></td><td>行列式性质 + 展开 + 特殊行列式</td><td>练习第 1 章 8 题；重做错题</td><td>☐</td></tr>
          <tr><td><strong>Day 2</strong></td><td>矩阵运算 + 逆 + 初等变换 + 秩</td><td>练习第 2 章 10 题；整理秩不等式</td><td>☐</td></tr>
          <tr><td><strong>Day 3</strong></td><td>向量组相关性 + 极大无关组 + 方程组解结构</td><td>练习第 3 章 12 题；手写一遍基础解系流程</td><td>☐</td></tr>
          <tr><td><strong>Day 4</strong></td><td>特征值 + 相似对角化 + 实对称</td><td>练习第 4 章 10 题；默写谱定理</td><td>☐</td></tr>
          <tr><td><strong>Day 5</strong></td><td>二次型 + 惯性定理 + 正定</td><td>练习第 5 章 8 题；背正定五条件</td><td>☐</td></tr>
          <tr><td><strong>Day 6</strong></td><td>第 6 章贯通 + 错题回炉</td><td>综合题 8 题；画一遍三种关系图</td><td>☐</td></tr>
          <tr><td><strong>Day 7</strong></td><td>模拟卷 + 公式速查 + 易错清单</td><td>限时 2 小时做一套；只看错题与公式</td><td>☐</td></tr>
        </tbody>
      </table>
    </div>
    <div class="callout memo">
      <div class="co-title"><span class="ico">记</span>复习的“二八原则”</div>
      <p>期末 80% 的分来自 20% 的核心：<strong>秩与解的结构、特征值与对角化、二次型正定</strong>。先把这三块练到“不看笔记能完整写步骤”，再去抠冷门技巧。</p>
    </div>

    <div class="chapter-foot">
      <h4>全书小结 · 最后一句</h4>
      <p>线性代数不是“一堆计算”，而是<strong>用矩阵表示关系、用秩度量自由度、用特征值选择好基</strong>。当你能把一道题的条件翻译成这三句话，复习就到位了。</p>
      <div class="links">
        <a href="#appendix-formula">附录：公式速查</a>
        <a href="02_线性代数期末练习与自测.html">去做 56 道自测题 →</a>
      </div>
    </div>
  </div>
</section>
"""