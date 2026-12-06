# -*- coding: utf-8 -*-
"""附录：公式速查与导图使用。"""

HTML = r"""
<section class="section" id="appendix-map">
  <div class="sec-head">
    <div>
      <div class="sec-kicker">Interactive Maps</div>
      <h2>两张图怎么用 <span class="en">Mind Map &amp; Graph</span></h2>
    </div>
  </div>
  <p class="sec-lead">文字适合逐节读，图适合考前快速扫描。两张图共用一套节点，但看法不同：思维导图看“层级”，知识图谱看“联系”。</p>
  <div class="prose">
    <div class="kp-grid">
      <div class="kp">
        <span class="k">思维导图 · TREE</span>
        <b>从章到节，逐层展开</b>
        <span>单击节点选中，单击右侧圆点展开/收起；滚轮缩放、拖拽平移；搜索会自动展开命中节点的路径。适合“从大框架回忆细节”。</span>
      </div>
      <div class="kp">
        <span class="k">知识图谱 · NETWORK</span>
        <b>跨章连线，找“命题接口”</b>
        <span>悬停节点高亮邻居与关系标签；拖动节点可微调；按章节筛选。适合“看到条件，想到另一个章节的工具”。</span>
      </div>
      <div class="kp">
        <span class="k">建议顺序</span>
        <b>先树后网</b>
        <span>第一遍用思维导图建立层级；第二遍用知识图谱沿着“秩—可逆—特征值”三条枢纽走一遍；考前只扫图谱。</span>
      </div>
    </div>
    <div class="hero-btns" style="margin-top:6px">
      <button class="bigbtn red" onclick="openOverlay('mapOverlay')">打开思维导图</button>
      <button class="bigbtn ghost" onclick="openOverlay('graphOverlay')">打开知识图谱</button>
      <a class="bigbtn ghost" href="02_线性代数期末练习与自测.html" style="border-bottom:1px solid var(--line-2)">去做自测题</a>
    </div>
  </div>
</section>

<section class="section" id="appendix-formula">
  <div class="sec-head">
    <div>
      <div class="sec-kicker">Formula Sheet</div>
      <h2>附录：公式速查表 <span class="en">Last-minute Review</span></h2>
    </div>
  </div>
  <p class="sec-lead">考前 30 分钟只看这一页。每条公式都标了条件，条件不成立时不要硬套。</p>
  <div class="prose">
    <h3 id="appendix-f1">A. 行列式与逆 <span class="tag">方阵</span></h3>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:42%">公式</th><th>条件/说明</th></tr></thead>
        <tbody>
          <tr><td><span class="katex-inline">$|A^{\mathrm T}|=|A|$</span></td><td>任意方阵</td></tr>
          <tr><td><span class="katex-inline">$|AB|=|A||B|$</span></td><td>同阶方阵</td></tr>
          <tr><td><span class="katex-inline">$|kA|=k^n|A|$</span></td><td><span class="katex-inline">$n$</span> 阶方阵</td></tr>
          <tr><td><span class="katex-inline">$|A^{-1}|=1/|A|$</span></td><td><span class="katex-inline">$|A|\neq0$</span></td></tr>
          <tr><td><span class="katex-inline">$|A^*|=|A|^{n-1}$</span></td><td><span class="katex-inline">$n\ge2$</span></td></tr>
          <tr><td><span class="katex-inline">$AA^*=A^*A=|A|E$</span></td><td>任意方阵</td></tr>
          <tr><td><span class="katex-inline">$A^{-1}=A^*/|A|$</span></td><td><span class="katex-inline">$|A|\neq0$</span></td></tr>
          <tr><td><span class="katex-inline">$(AB)^{-1}=B^{-1}A^{-1}$</span></td><td><span class="katex-inline">$A,B$</span> 可逆</td></tr>
          <tr><td><span class="katex-inline">$(A^{\mathrm T})^{-1}=(A^{-1})^{\mathrm T}$</span></td><td><span class="katex-inline">$A$</span> 可逆</td></tr>
          <tr><td><span class="katex-inline">$r(A^*)=n,1,0$</span></td><td>对应 <span class="katex-inline">$r(A)=n,n-1,\le n-2$</span></td></tr>
        </tbody>
      </table>
    </div>

    <h3 id="appendix-f2">B. 秩与方程组 <span class="tag">核心</span></h3>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:42%">公式</th><th>条件/说明</th></tr></thead>
        <tbody>
          <tr><td><span class="katex-inline">$r(A)=r(A^{\mathrm T})$</span></td><td>任意矩阵</td></tr>
          <tr><td><span class="katex-inline">$r(PAQ)=r(A)$</span></td><td><span class="katex-inline">$P,Q$</span> 可逆</td></tr>
          <tr><td><span class="katex-inline">$r(A+B)\le r(A)+r(B)$</span></td><td>同型矩阵</td></tr>
          <tr><td><span class="katex-inline">$r(AB)\le\min\{r(A),r(B)\}$</span></td><td>可乘</td></tr>
          <tr><td><span class="katex-inline">$r(AB)\ge r(A)+r(B)-n$</span></td><td><span class="katex-inline">$A$</span> 的列数 = <span class="katex-inline">$B$</span> 的行数 <span class="katex-inline">$=n$</span></td></tr>
          <tr><td><span class="katex-inline">$AB=0\Rightarrow r(A)+r(B)\le n$</span></td><td><span class="katex-inline">$A$</span> 的列数 = <span class="katex-inline">$B$</span> 的行数 <span class="katex-inline">$=n$</span></td></tr>
          <tr><td><span class="katex-inline">$r(A^{\mathrm T}A)=r(A)$</span></td><td>实矩阵</td></tr>
          <tr><td><span class="katex-inline">$\dim N(A)=n-r(A)$</span></td><td><span class="katex-inline">$A$</span> 为 <span class="katex-inline">$m\times n$</span></td></tr>
          <tr><td><span class="katex-inline">$Ax=b$</span> 有解</td><td><span class="katex-inline">$\iff r(A)=r(A|b)$</span></td></tr>
          <tr><td><span class="katex-inline">$Ax=b$</span> 唯一解</td><td><span class="katex-inline">$\iff r(A)=r(A|b)=n$</span></td></tr>
        </tbody>
      </table>
    </div>

    <h3 id="appendix-f3">C. 特征值与二次型 <span class="tag">结构</span></h3>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:42%">公式</th><th>条件/说明</th></tr></thead>
        <tbody>
          <tr><td><span class="katex-inline">$\sum\lambda_i=\operatorname{tr}(A)$</span></td><td>任意方阵</td></tr>
          <tr><td><span class="katex-inline">$\prod\lambda_i=|A|$</span></td><td>任意方阵</td></tr>
          <tr><td><span class="katex-inline">$A=P\Lambda P^{-1}\Rightarrow A^k=P\Lambda^kP^{-1}$</span></td><td><span class="katex-inline">$A$</span> 可对角化</td></tr>
          <tr><td><span class="katex-inline">$Q^{\mathrm T}AQ=\Lambda$</span></td><td><span class="katex-inline">$A$</span> 实对称，<span class="katex-inline">$Q$</span> 正交</td></tr>
          <tr><td><span class="katex-inline">$p+q=r(A)$</span></td><td><span class="katex-inline">$A$</span> 实对称</td></tr>
          <tr><td><span class="katex-inline">$A$</span> 正定</td><td><span class="katex-inline">$\iff$</span> 特征值全正 <span class="katex-inline">$\iff$</span> 顺序主子式全正</td></tr>
          <tr><td><span class="katex-inline">$A$</span> 半正定</td><td><span class="katex-inline">$\iff$</span> 特征值全非负 <span class="katex-inline">$\iff$</span> 所有主子式非负</td></tr>
          <tr><td><span class="katex-inline">$A\sim B$</span></td><td>特征值、迹、行列式、秩相同（必要不充分）</td></tr>
          <tr><td><span class="katex-inline">$A\simeq B$</span>（合同）</td><td>同秩且同惯性指数（充分必要）</td></tr>
        </tbody>
      </table>
    </div>

    <div class="callout memo">
      <div class="co-title"><span class="ico">记</span>三分钟口述全书</div>
      <p>“<strong>行列式</strong>判可逆，<strong>矩阵</strong>做变换，<strong>秩</strong>定自由度；<strong>方程组</strong>看增广秩，<strong>特征值</strong>找不变方向，<strong>二次型</strong>看惯性；相似保特征值，合同保正负号，等价只保秩。”</p>
    </div>

    <div class="callout tip">
      <div class="co-title"><span class="ico">✓</span>交卷前最后检查</div>
      <ul class="tight">
        <li>所有“<span class="katex-inline">$\iff$</span>”是否真的双向成立；</li>
        <li>参数题是否讨论了所有临界值；</li>
        <li>特征向量是否非零、是否与特征值对应；</li>
        <li>正定是否检查了<strong>所有</strong>顺序主子式；</li>
        <li>答案是否代回原题验算。</li>
      </ul>
    </div>
  </div>
</section>
"""