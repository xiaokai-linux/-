# -*- coding: utf-8 -*-
"""56 道期末自测题及详解。"""

QUIZ = [
    # ---------------- 第 1 章 行列式 ----------------
    {
        "id": "q01", "ch": 1, "type": "选择", "level": "基础", "topic": "行列式倍乘",
        "q": r"设 <span class='m'>$A$</span> 为三阶方阵，且 <span class='m'>$|A|=2$</span>，则 <span class='m'>$|-2A|=$</span>（　　）",
        "options": [r"$-16$", r"$-8$", r"$16$", r"$8$"],
        "answer": "A",
        "sol": r"由 <span class='m'>$|kA|=k^n|A|$</span>，取 <span class='m'>$k=-2,n=3$</span>，得 <span class='m'>$|-2A|=(-2)^3|A|=-8\times2=-16$</span>。"
    },
    {
        "id": "q02", "ch": 1, "type": "选择", "level": "基础", "topic": "行列式性质",
        "q": r"下列命题中正确的是（　　）",
        "options": [
            r"若 <span class='m'>$|A|=0$</span>，则 <span class='m'>$A$</span> 必有两行成比例",
            r"若 <span class='m'>$A$</span> 有两行成比例，则 <span class='m'>$|A|=0$</span>",
            r"<span class='m'>$|A+B|=|A|+|B|$</span>",
            r"<span class='m'>$|kA|=k|A|$</span>"
        ],
        "answer": "B",
        "sol": r"两行成比例时，可用倍加把其中一行消成零行，故行列式为 <span class='m'>$0$</span>，B 正确。A 错：如 <span class='m'>$\begin{pmatrix}1&2&3\\4&5&6\\7&8&9\end{pmatrix}$</span> 行列式为 <span class='m'>$0$</span>，但没有两行成比例；C、D 都是常见错误公式。"
    },
    {
        "id": "q03", "ch": 1, "type": "填空", "level": "基础", "topic": "范德蒙德行列式",
        "q": r"计算 <span class='m'>$D=\begin{vmatrix}1&1&1&1\\1&2&3&4\\1&4&9&16\\1&8&27&64\end{vmatrix}=$</span> ______。",
        "answer": r"$12$",
        "sol": r"这是以 <span class='m'>$1,2,3,4$</span> 为底的四阶范德蒙德行列式，<span class='m'>$D=\prod_{i<j}(x_j-x_i)=1\cdot2\cdot3\cdot1\cdot2\cdot1=12$</span>。"
    },
    {
        "id": "q04", "ch": 1, "type": "填空", "level": "基础", "topic": "三对角行列式",
        "q": r"设 <span class='m'>$D_5=\begin{vmatrix}2&1&0&0&0\\1&2&1&0&0\\0&1&2&1&0\\0&0&1&2&1\\0&0&0&1&2\end{vmatrix}$</span>，则 <span class='m'>$D_5=$</span> ______。",
        "answer": r"$6$",
        "sol": r"按第一行展开得递推 <span class='m'>$D_n=2D_{n-1}-D_{n-2}$</span>，且 <span class='m'>$D_1=2,D_2=3$</span>，故 <span class='m'>$D_3=4,D_4=5,D_5=6$</span>。一般地 <span class='m'>$D_n=n+1$</span>。"
    },
    {
        "id": "q05", "ch": 1, "type": "计算", "level": "提高", "topic": "箭型行列式",
        "q": r"计算 <span class='m'>$D=\begin{vmatrix}1&1&1&1\\1&2&0&0\\1&0&3&0\\1&0&0&4\end{vmatrix}$</span>。",
        "answer": r"$-2$",
        "sol": r"用第一行消第一列：<span class='m'>$R_2-R_1,R_3-R_1,R_4-R_1$</span>，得 <span class='m'>$D=\begin{vmatrix}1&1&1&1\\0&1&-1&-1\\0&-1&2&-1\\0&-1&-1&3\end{vmatrix}$</span>。按第一列展开：<span class='m'>$D=\begin{vmatrix}1&-1&-1\\-1&2&-1\\-1&-1&3\end{vmatrix}=1(6-1)-(-1)(-3-1)+(-1)(1+2)=5-4-3=-2$</span>。"
    },
    {
        "id": "q06", "ch": 1, "type": "计算", "level": "提高", "topic": "代数余子式",
        "q": r"设 <span class='m'>$A=\begin{pmatrix}1&2&3\\4&5&6\\7&8&10\end{pmatrix}$</span>，求 <span class='m'>$A_{11}+A_{12}+A_{13}$</span>（第一行三个代数余子式之和）。",
        "answer": r"$1$",
        "sol": r"由展开定理，<span class='m'>$A_{11}+A_{12}+A_{13}$</span> 等于把第一行换成 <span class='m'>$(1,1,1)$</span> 后所得矩阵的行列式：<span class='m'>$\begin{vmatrix}1&1&1\\4&5&6\\7&8&10\end{vmatrix}=1(50-48)-1(40-42)+1(32-35)=2+2-3=1$</span>。"
    },
    {
        "id": "q07", "ch": 1, "type": "证明", "level": "提高", "topic": "行列式与相关",
        "q": r"设 <span class='m'>$A$</span> 为三阶方阵，且 <span class='m'>$A$</span> 的每一列元素之和都等于 <span class='m'>$0$</span>。证明 <span class='m'>$|A|=0$</span>。",
        "answer": r"见解析",
        "sol": r"设 <span class='m'>$A=(\alpha_1,\alpha_2,\alpha_3)$</span>，列和为零即 <span class='m'>$(1,1,1)\alpha_j=0$</span> 对 <span class='m'>$j=1,2,3$</span> 成立，也就是 <span class='m'>$(1,1,1)A=0$</span>。转置得 <span class='m'>$A^{\mathrm T}\begin{pmatrix}1\\1\\1\end{pmatrix}=0$</span>。因为 <span class='m'>$(1,1,1)^{\mathrm T}\neq0$</span>，齐次方程 <span class='m'>$A^{\mathrm T}x=0$</span> 有非零解，故 <span class='m'>$|A^{\mathrm T}|=0$</span>，从而 <span class='m'>$|A|=0$</span>。"
    },
    {
        "id": "q08", "ch": 1, "type": "计算", "level": "基础", "topic": "克拉默法则",
        "q": r"用克拉默法则解方程组 <span class='m'>$\begin{cases}x_1+x_2+x_3=6,\\2x_1-x_2+x_3=3,\\x_1+2x_2-x_3=2.\end{cases}$</span>",
        "answer": r"$x_1=1,\ x_2=2,\ x_3=3$",
        "sol": r"系数行列式 <span class='m'>$D=\begin{vmatrix}1&1&1\\2&-1&1\\1&2&-1\end{vmatrix}=7\neq0$</span>。分别替换三列得 <span class='m'>$D_1=7,D_2=14,D_3=21$</span>，故 <span class='m'>$x_1=D_1/D=1,\ x_2=2,\ x_3=3$</span>。代回第一式 <span class='m'>$1+2+3=6$</span>，成立。"
    },

    # ---------------- 第 2 章 矩阵 ----------------
    {
        "id": "q09", "ch": 2, "type": "选择", "level": "基础", "topic": "逆矩阵",
        "q": r"设 <span class='m'>$A,B$</span> 为同阶可逆矩阵，则 <span class='m'>$(AB)^{-1}=$</span>（　　）",
        "options": [r"$A^{-1}B^{-1}$", r"$B^{-1}A^{-1}$", r"$AB$", r"$A^{-1}+B^{-1}$"],
        "answer": "B",
        "sol": r"<span class='m'>$(AB)(B^{-1}A^{-1})=A(BB^{-1})A^{-1}=AA^{-1}=E$</span>，故 <span class='m'>$(AB)^{-1}=B^{-1}A^{-1}$</span>，顺序必须反转。"
    },
    {
        "id": "q10", "ch": 2, "type": "选择", "level": "基础", "topic": "秩不等式",
        "q": r"下列不等式恒成立的是（　　）",
        "options": [
            r"<span class='m'>$r(A+B)\le r(A)+r(B)$</span>",
            r"<span class='m'>$r(A+B)=r(A)+r(B)$</span>",
            r"<span class='m'>$r(AB)=\min\{r(A),r(B)\}$</span>",
            r"<span class='m'>$r(AB)=r(A)r(B)$</span>"
        ],
        "answer": "A",
        "sol": r"<span class='m'>$\operatorname{Im}(A+B)\subseteq\operatorname{Im}A+\operatorname{Im}B$</span>，取维数得 <span class='m'>$r(A+B)\le r(A)+r(B)$</span>。等号不一定成立；<span class='m'>$r(AB)$</span> 只有上界 <span class='m'>$\min\{r(A),r(B)\}$</span>，也可能更小。"
    },
    {
        "id": "q11", "ch": 2, "type": "填空", "level": "基础", "topic": "伴随矩阵",
        "q": r"设 <span class='m'>$A$</span> 为三阶方阵，<span class='m'>$|A|=3$</span>，则 <span class='m'>$|A^*|=$</span> ______。",
        "answer": r"$9$",
        "sol": r"<span class='m'>$|A^*|=|A|^{n-1}=3^2=9$</span>。"
    },
    {
        "id": "q12", "ch": 2, "type": "填空", "level": "基础", "topic": "伴随矩阵的秩",
        "q": r"设 <span class='m'>$A$</span> 为四阶方阵，且 <span class='m'>$r(A)=3$</span>，则 <span class='m'>$r(A^*)=$</span> ______。",
        "answer": r"$1$",
        "sol": r"<span class='m'>$r(A)=n-1=3$</span> 时，存在非零的 <span class='m'>$n-1$</span> 阶子式，故 <span class='m'>$A^*\neq0$</span>；又 <span class='m'>$AA^*=|A|E=0$</span>，所以 <span class='m'>$r(A)+r(A^*)\le n$</span>，即 <span class='m'>$r(A^*)\le1$</span>。故 <span class='m'>$r(A^*)=1$</span>。"
    },
    {
        "id": "q13", "ch": 2, "type": "计算", "level": "提高", "topic": "求逆矩阵",
        "q": r"求 <span class='m'>$A=\begin{pmatrix}1&2&3\\0&1&4\\5&6&0\end{pmatrix}$</span> 的逆矩阵。",
        "answer": r"$A^{-1}=\begin{pmatrix}-24&18&5\\20&-15&-4\\-5&4&1\end{pmatrix}$",
        "sol": r"先算 <span class='m'>$|A|=1(0-24)-2(0-20)+3(0-5)=-24+40-15=1\neq0$</span>，故可逆。对 <span class='m'>$(A\mid E)$</span> 做行变换化为 <span class='m'>$(E\mid A^{-1})$</span>，得 <span class='m'>$A^{-1}=\begin{pmatrix}-24&18&5\\20&-15&-4\\-5&4&1\end{pmatrix}$</span>。可用 <span class='m'>$AA^{-1}=E$</span> 抽查第一列验证。"
    },
    {
        "id": "q14", "ch": 2, "type": "计算", "level": "提高", "topic": "矩阵方程",
        "q": r"设 <span class='m'>$A=\begin{pmatrix}1&2\\1&3\end{pmatrix}$</span>，且 <span class='m'>$AX=A+E$</span>，求 <span class='m'>$X$</span>。",
        "answer": r"$X=\begin{pmatrix}4&-2\\-1&2\end{pmatrix}$",
        "sol": r"因为 <span class='m'>$|A|=1\neq0$</span>，所以 <span class='m'>$X=E+A^{-1}$</span>。由二阶公式 <span class='m'>$A^{-1}=\begin{pmatrix}3&-2\\-1&1\end{pmatrix}$</span>，故 <span class='m'>$X=\begin{pmatrix}1&0\\0&1\end{pmatrix}+\begin{pmatrix}3&-2\\-1&1\end{pmatrix}=\begin{pmatrix}4&-2\\-1&2\end{pmatrix}$</span>。"
    },
    {
        "id": "q15", "ch": 2, "type": "计算", "level": "提高", "topic": "含参数矩阵的秩",
        "q": r"讨论 <span class='m'>$A=\begin{pmatrix}1&1&1\\1&a&1\\1&1&a\end{pmatrix}$</span> 的秩。",
        "answer": r"$a\neq1$ 时 <span class='m'>$r(A)=3$</span>；<span class='m'>$a=1$</span> 时 <span class='m'>$r(A)=1$</span>",
        "sol": r"<span class='m'>$|A|=(a-1)^2$</span>。当 <span class='m'>$a\neq1$</span> 时 <span class='m'>$|A|\neq0$</span>，<span class='m'>$r(A)=3$</span>；当 <span class='m'>$a=1$</span> 时 <span class='m'>$A$</span> 为全 <span class='m'>$1$</span> 矩阵，<span class='m'>$r(A)=1$</span>。"
    },
    {
        "id": "q16", "ch": 2, "type": "证明", "level": "提高", "topic": "幂等矩阵的秩",
        "q": r"设 <span class='m'>$A$</span> 为 <span class='m'>$n$</span> 阶矩阵，且 <span class='m'>$A^2=A$</span>。证明 <span class='m'>$r(A)+r(A-E)=n$</span>。",
        "answer": r"见解析",
        "sol": r"由 <span class='m'>$A(A-E)=0$</span> 得 <span class='m'>$r(A)+r(A-E)\le n$</span>。又 <span class='m'>$A-(A-E)=E$</span>，故 <span class='m'>$n=r(E)\le r(A)+r(A-E)$</span>。两式夹逼，得 <span class='m'>$r(A)+r(A-E)=n$</span>。"
    },
    {
        "id": "q17", "ch": 2, "type": "证明", "level": "综合", "topic": "对合矩阵的秩",
        "q": r"设 <span class='m'>$A$</span> 为 <span class='m'>$n$</span> 阶矩阵，且 <span class='m'>$A^2=E$</span>。证明 <span class='m'>$r(A+E)+r(A-E)=n$</span>。",
        "answer": r"见解析",
        "sol": r"由 <span class='m'>$(A+E)(A-E)=A^2-E=0$</span>，得 <span class='m'>$r(A+E)+r(A-E)\le n$</span>。又 <span class='m'>$(A+E)-(A-E)=2E$</span>，故 <span class='m'>$n=r(2E)\le r(A+E)+r(A-E)$</span>。两式夹逼，得等号。"
    },
    {
        "id": "q18", "ch": 2, "type": "计算", "level": "基础", "topic": "分块矩阵求逆",
        "q": r"设 <span class='m'>$M=\begin{pmatrix}A&0\\0&B\end{pmatrix}$</span>，其中 <span class='m'>$A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$</span>，<span class='m'>$B=\begin{pmatrix}2&0\\0&3\end{pmatrix}$</span>，求 <span class='m'>$M^{-1}$</span>。",
        "answer": r"$M^{-1}=\begin{pmatrix}-2&1&0&0\\ \frac32&-\frac12&0&0\\0&0&\frac12&0\\0&0&0&\frac13\end{pmatrix}$",
        "sol": r"分块对角矩阵求逆，各块分别求逆：<span class='m'>$A^{-1}=\begin{pmatrix}-2&1\\ \frac32&-\frac12\end{pmatrix}$</span>，<span class='m'>$B^{-1}=\begin{pmatrix}\frac12&0\\0&\frac13\end{pmatrix}$</span>，故 <span class='m'>$M^{-1}=\begin{pmatrix}A^{-1}&0\\0&B^{-1}\end{pmatrix}$</span>。"
    },

    # ---------------- 第 3 章 向量组与方程组 ----------------
    {
        "id": "q19", "ch": 3, "type": "选择", "level": "基础", "topic": "线性相关性",
        "q": r"在 <span class='m'>$\mathbb R^n$</span> 中，任意 <span class='m'>$n+1$</span> 个向量必定（　　）",
        "options": [r"线性无关", r"线性相关", r"两两正交", r"构成一组基"],
        "answer": "B",
        "sol": r"<span class='m'>$n$</span> 维空间中任意 <span class='m'>$n+1$</span> 个向量构成的矩阵秩不超过 <span class='m'>$n$</span>，而向量个数为 <span class='m'>$n+1$</span>，故必线性相关。"
    },
    {
        "id": "q20", "ch": 3, "type": "选择", "level": "基础", "topic": "解的结构",
        "q": r"设 <span class='m'>$A$</span> 为 <span class='m'>$m\times n$</span> 矩阵，且 <span class='m'>$r(A)=r(A\mid b)=r<n$</span>，则 <span class='m'>$Ax=b$</span>（　　）",
        "options": [
            r"无解",
            r"有唯一解",
            r"有无穷多解，通解含 <span class='m'>$n-r$</span> 个自由参数",
            r"有无穷多解，通解含 <span class='m'>$m-r$</span> 个自由参数"
        ],
        "answer": "C",
        "sol": r"<span class='m'>$r(A)=r(A\mid b)$</span> 保证有解；<span class='m'>$r<n$</span> 说明有自由未知量，个数为 <span class='m'>$n-r$</span>，故有无穷多解。"
    },
    {
        "id": "q21", "ch": 3, "type": "填空", "level": "基础", "topic": "解空间维数",
        "q": r"设 <span class='m'>$A$</span> 为 <span class='m'>$3\times5$</span> 矩阵，且 <span class='m'>$r(A)=2$</span>，则齐次方程组 <span class='m'>$Ax=0$</span> 的解空间维数为 ______。",
        "answer": r"$3$",
        "sol": r"未知数个数 <span class='m'>$n=5$</span>，故 <span class='m'>$\dim N(A)=n-r(A)=5-2=3$</span>。注意不是 <span class='m'>$m-r=3-2=1$</span>。"
    },
    {
        "id": "q22", "ch": 3, "type": "填空", "level": "基础", "topic": "含参数方程组",
        "q": r"当 <span class='m'>$a=$</span> ______ 时，方程组 <span class='m'>$\begin{cases}x_1+x_2+x_3=1,\\2x_1+2x_2+2x_3=a\end{cases}$</span> 有无穷多解。",
        "answer": r"$2$",
        "sol": r"第二式是第一个方程的 <span class='m'>$2$</span> 倍时两方程相容：<span class='m'>$a=2$</span>。此时 <span class='m'>$r(A)=r(A\mid b)=1<3$</span>，解空间维数 <span class='m'>$3-1=2$</span>，有无穷多解；<span class='m'>$a\neq2$</span> 时无解。"
    },
    {
        "id": "q23", "ch": 3, "type": "计算", "level": "提高", "topic": "极大无关组",
        "q": r"设 <span class='m'>$\alpha_1=(1,1,0)^{\mathrm T},\alpha_2=(1,0,1)^{\mathrm T},\alpha_3=(0,1,1)^{\mathrm T},\alpha_4=(2,1,1)^{\mathrm T}$</span>。求一个极大无关组，并把其余向量用它表示。",
        "answer": r"<span class='m'>$\{\alpha_1,\alpha_2,\alpha_3\}$</span> 是极大无关组，<span class='m'>$\alpha_4=\alpha_1+\alpha_2$</span>",
        "sol": r"按列排成 <span class='m'>$A=(\alpha_1,\alpha_2,\alpha_3,\alpha_4)=\begin{pmatrix}1&1&0&2\\1&0&1&1\\0&1&1&1\end{pmatrix}$</span>，行变换得 <span class='m'>$R=\begin{pmatrix}1&0&0&1\\0&1&0&1\\0&0&1&0\end{pmatrix}$</span>。主元列为第 <span class='m'>$1,2,3$</span> 列，故 <span class='m'>$\{\alpha_1,\alpha_2,\alpha_3\}$</span> 是极大无关组；第 4 列为 <span class='m'>$(1,1,0)^{\mathrm T}$</span>，故 <span class='m'>$\alpha_4=\alpha_1+\alpha_2$</span>。"
    },
    {
        "id": "q24", "ch": 3, "type": "计算", "level": "提高", "topic": "齐次方程组",
        "q": r"求方程组 <span class='m'>$\begin{cases}x_1+x_2+x_3+x_4=0,\\x_1+2x_2+3x_3+4x_4=0,\\2x_1+3x_2+4x_3+5x_4=0\end{cases}$</span> 的基础解系与通解。",
        "answer": r"基础解系 <span class='m'>$\xi_1=(1,-2,1,0)^{\mathrm T},\ \xi_2=(2,-3,0,1)^{\mathrm T}$</span>；通解 <span class='m'>$x=k_1\xi_1+k_2\xi_2$</span>",
        "sol": r"系数矩阵行变换得 <span class='m'>$\begin{pmatrix}1&0&-1&-2\\0&1&2&3\\0&0&0&0\end{pmatrix}$</span>，故 <span class='m'>$r=2$</span>，自由变量 <span class='m'>$x_3,x_4$</span>。令 <span class='m'>$(x_3,x_4)=(1,0)$</span> 得 <span class='m'>$\xi_1=(1,-2,1,0)^{\mathrm T}$</span>；令 <span class='m'>$(0,1)$</span> 得 <span class='m'>$\xi_2=(2,-3,0,1)^{\mathrm T}$</span>。通解为 <span class='m'>$x=k_1\xi_1+k_2\xi_2$</span>。"
    },
    {
        "id": "q25", "ch": 3, "type": "计算", "level": "提高", "topic": "非齐次通解",
        "q": r"求方程组 <span class='m'>$\begin{cases}x_1+x_2+x_3+x_4=1,\\x_1+2x_2+3x_3+4x_4=1,\\2x_1+3x_2+4x_3+5x_4=2\end{cases}$</span> 的通解。",
        "answer": r"<span class='m'>$x=(1,0,0,0)^{\mathrm T}+k_1(1,-2,1,0)^{\mathrm T}+k_2(2,-3,0,1)^{\mathrm T}$</span>",
        "sol": r"系数矩阵与上题相同，故齐次通解为 <span class='m'>$k_1\xi_1+k_2\xi_2$</span>。观察得特解 <span class='m'>$\eta^*=(1,0,0,0)^{\mathrm T}$</span>（代入第一式 <span class='m'>$1=1$</span>，第二式 <span class='m'>$1=1$</span>，第三式 <span class='m'>$2=2$</span>）。故通解为 <span class='m'>$\eta^*+k_1\xi_1+k_2\xi_2$</span>。"
    },
    {
        "id": "q26", "ch": 3, "type": "计算", "level": "综合", "topic": "含参数方程组讨论",
        "q": r"讨论方程组 <span class='m'>$\begin{cases}x_1+x_2+x_3=1,\\x_1+ax_2+x_3=1,\\x_1+x_2+ax_3=1\end{cases}$</span> 的解。",
        "answer": r"<span class='m'>$a\neq1$</span> 时唯一解 <span class='m'>$(1,0,0)^{\mathrm T}$</span>；<span class='m'>$a=1$</span> 时无穷多解",
        "sol": r"系数行列式 <span class='m'>$|A|=(a-1)^2$</span>。当 <span class='m'>$a\neq1$</span> 时 <span class='m'>$|A|\neq0$</span>，唯一解；相减得 <span class='m'>$(a-1)x_2=0,(a-1)x_3=0$</span>，故 <span class='m'>$x_2=x_3=0,x_1=1$</span>。当 <span class='m'>$a=1$</span> 时三行相同，<span class='m'>$r(A)=r(A\mid b)=1<3$</span>，通解 <span class='m'>$(1,0,0)^{\mathrm T}+c_1(-1,1,0)^{\mathrm T}+c_2(-1,0,1)^{\mathrm T}$</span>。"
    },
    {
        "id": "q27", "ch": 3, "type": "证明", "level": "提高", "topic": "线性无关证明",
        "q": r"设 <span class='m'>$\alpha_1,\alpha_2,\alpha_3$</span> 线性无关，证明 <span class='m'>$\beta_1=\alpha_1+\alpha_2,\ \beta_2=\alpha_2+\alpha_3,\ \beta_3=\alpha_3+\alpha_1$</span> 线性无关。",
        "answer": r"见解析",
        "sol": r"设 <span class='m'>$k_1\beta_1+k_2\beta_2+k_3\beta_3=0$</span>，整理得 <span class='m'>$(k_1+k_3)\alpha_1+(k_1+k_2)\alpha_2+(k_2+k_3)\alpha_3=0$</span>。由 <span class='m'>$\alpha_i$</span> 无关，得 <span class='m'>$k_1+k_3=0,k_1+k_2=0,k_2+k_3=0$</span>。系数行列式 <span class='m'>$\begin{vmatrix}1&0&1\\1&1&0\\0&1&1\end{vmatrix}=2\neq0$</span>，故只有零解，<span class='m'>$\beta_1,\beta_2,\beta_3$</span> 线性无关。"
    },
    {
        "id": "q28", "ch": 3, "type": "证明", "level": "综合", "topic": "秩不等式",
        "q": r"设 <span class='m'>$A,B$</span> 为同型矩阵，证明 <span class='m'>$r(A+B)\le r(A)+r(B)$</span>。",
        "answer": r"见解析",
        "sol": r"把矩阵的列空间记为 <span class='m'>$\operatorname{Col}(\cdot)$</span>。对任意 <span class='m'>$x$</span>，<span class='m'>$(A+B)x=Ax+Bx\in\operatorname{Col}(A)+\operatorname{Col}(B)$</span>，故 <span class='m'>$\operatorname{Col}(A+B)\subseteq\operatorname{Col}(A)+\operatorname{Col}(B)$</span>。取维数：<span class='m'>$r(A+B)\le\dim(\operatorname{Col}A+\operatorname{Col}B)\le r(A)+r(B)$</span>。"
    },
    {
        "id": "q29", "ch": 3, "type": "证明", "level": "提高", "topic": "线性无关的扩充",
        "q": r"设 <span class='m'>$\alpha_1,\dots,\alpha_s$</span> 线性无关，且 <span class='m'>$\beta$</span> 不能由它们线性表示。证明 <span class='m'>$\alpha_1,\dots,\alpha_s,\beta$</span> 线性无关。",
        "answer": r"见解析",
        "sol": r"反证。若 <span class='m'>$\alpha_1,\dots,\alpha_s,\beta$</span> 线性相关，则存在不全为零的数 <span class='m'>$k_1,\dots,k_s,k$</span> 使 <span class='m'>$k_1\alpha_1+\cdots+k_s\alpha_s+k\beta=0$</span>。若 <span class='m'>$k=0$</span>，则 <span class='m'>$\alpha_i$</span> 线性相关，矛盾；故 <span class='m'>$k\neq0$</span>，于是 <span class='m'>$\beta=-\frac{k_1}{k}\alpha_1-\cdots-\frac{k_s}{k}\alpha_s$</span>，与 <span class='m'>$\beta$</span> 不能表示矛盾。"
    },
    {
        "id": "q30", "ch": 3, "type": "计算", "level": "提高", "topic": "向量组的秩",
        "q": r"求向量组 <span class='m'>$\alpha_1=(1,1,0,0)^{\mathrm T},\alpha_2=(0,1,1,0)^{\mathrm T},\alpha_3=(0,0,1,1)^{\mathrm T},\alpha_4=(1,0,0,1)^{\mathrm T}$</span> 的秩，并写出一个线性关系。",
        "answer": r"秩为 <span class='m'>$3$</span>，<span class='m'>$\alpha_4=\alpha_1-\alpha_2+\alpha_3$</span>",
        "sol": r"按列排成矩阵并行变换，得行最简形 <span class='m'>$\begin{pmatrix}1&0&0&1\\0&1&0&-1\\0&0&1&1\\0&0&0&0\end{pmatrix}$</span>，故秩为 <span class='m'>$3$</span>，且第 4 列为 <span class='m'>$(1,-1,1,0)^{\mathrm T}$</span>，即 <span class='m'>$\alpha_4=\alpha_1-\alpha_2+\alpha_3$</span>。"
    },

    # ---------------- 第 4 章 特征值 ----------------
    {
        "id": "q31", "ch": 4, "type": "选择", "level": "基础", "topic": "特征值性质",
        "q": r"设三阶矩阵 <span class='m'>$A$</span> 的特征值为 <span class='m'>$1,2,3$</span>，则 <span class='m'>$|A|$</span> 与 <span class='m'>$\operatorname{tr}(A)$</span> 分别为（　　）",
        "options": [r"$6,\ 6$", r"$6,\ 5$", r"$5,\ 6$", r"$0,\ 6$"],
        "answer": "A",
        "sol": r"<span class='m'>$|A|=\lambda_1\lambda_2\lambda_3=1\cdot2\cdot3=6$</span>，<span class='m'>$\operatorname{tr}(A)=\lambda_1+\lambda_2+\lambda_3=6$</span>。"
    },
    {
        "id": "q32", "ch": 4, "type": "选择", "level": "基础", "topic": "可对角化",
        "q": r"下列条件中，能保证 <span class='m'>$n$</span> 阶矩阵 <span class='m'>$A$</span> 可对角化的是（　　）",
        "options": [
            r"<span class='m'>$A$</span> 有 <span class='m'>$n$</span> 个互不相同的特征值",
            r"<span class='m'>$A$</span> 有 <span class='m'>$n$</span> 个特征值（按重数计）",
            r"<span class='m'>$|A|\neq0$</span>",
            r"<span class='m'>$A$</span> 的特征值全为正"
        ],
        "answer": "A",
        "sol": r"<span class='m'>$n$</span> 个互不相同的特征值对应的特征向量线性无关，故可对角化。B 只是特征多项式有 <span class='m'>$n$</span> 个根，重根时可能几何重数不足；C、D 与可对角化无直接关系。"
    },
    {
        "id": "q33", "ch": 4, "type": "填空", "level": "基础", "topic": "特征值幂",
        "q": r"设三阶矩阵 <span class='m'>$A$</span> 的特征值为 <span class='m'>$1,2,3$</span>，则 <span class='m'>$\operatorname{tr}(A^2)=$</span> ______。",
        "answer": r"$14$",
        "sol": r"<span class='m'>$A^2$</span> 的特征值为 <span class='m'>$1^2,2^2,3^2$</span>，故迹为 <span class='m'>$1+4+9=14$</span>。"
    },
    {
        "id": "q34", "ch": 4, "type": "填空", "level": "提高", "topic": "矩阵幂",
        "q": r"设 <span class='m'>$A=\begin{pmatrix}1&2\\2&1\end{pmatrix}$</span>，则 <span class='m'>$(A^{10})_{11}=$</span> ______。",
        "answer": r"$\dfrac{3^{10}+1}{2}$",
        "sol": r"<span class='m'>$A$</span> 的特征值为 <span class='m'>$3,-1$</span>，对应特征向量 <span class='m'>$(1,1)^{\mathrm T},(1,-1)^{\mathrm T}$</span>。于是 <span class='m'>$A^{10}=\frac12\begin{pmatrix}3^{10}+1&3^{10}-1\\3^{10}-1&3^{10}+1\end{pmatrix}$</span>，故左上角为 <span class='m'>$\frac{3^{10}+1}{2}$</span>。"
    },
    {
        "id": "q35", "ch": 4, "type": "计算", "level": "提高", "topic": "对角化",
        "q": r"将 <span class='m'>$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$</span> 对角化，即求可逆 <span class='m'>$P$</span> 使 <span class='m'>$P^{-1}AP$</span> 为对角阵。",
        "answer": r"$P=\begin{pmatrix}1&-1\\1&1\end{pmatrix},\ \Lambda=\begin{pmatrix}3&0\\0&1\end{pmatrix}$",
        "sol": r"<span class='m'>$|\lambda E-A|=(\lambda-3)(\lambda-1)$</span>，特征值 <span class='m'>$3,1$</span>。对 <span class='m'>$\lambda=3$</span> 取 <span class='m'>$(1,1)^{\mathrm T}$</span>，对 <span class='m'>$\lambda=1$</span> 取 <span class='m'>$(-1,1)^{\mathrm T}$</span>。令 <span class='m'>$P=\begin{pmatrix}1&-1\\1&1\end{pmatrix}$</span>，则 <span class='m'>$P^{-1}AP=\begin{pmatrix}3&0\\0&1\end{pmatrix}$</span>。"
    },
    {
        "id": "q36", "ch": 4, "type": "计算", "level": "综合", "topic": "用对角化求幂",
        "q": r"设 <span class='m'>$A=\begin{pmatrix}3&1\\1&3\end{pmatrix}$</span>，求 <span class='m'>$A^n$</span>。",
        "answer": r"$A^n=\frac12\begin{pmatrix}4^n+2^n&4^n-2^n\\4^n-2^n&4^n+2^n\end{pmatrix}$",
        "sol": r"特征值 <span class='m'>$4,2$</span>，特征向量 <span class='m'>$(1,1)^{\mathrm T},(1,-1)^{\mathrm T}$</span>。取 <span class='m'>$P=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$</span>，<span class='m'>$\Lambda=\diag(4,2)$</span>，<span class='m'>$P^{-1}=\frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}$</span>。故 <span class='m'>$A^n=P\Lambda^nP^{-1}=\frac12\begin{pmatrix}4^n+2^n&4^n-2^n\\4^n-2^n&4^n+2^n\end{pmatrix}$</span>。"
    },
    {
        "id": "q37", "ch": 4, "type": "计算", "level": "综合", "topic": "正交对角化",
        "q": r"求正交矩阵 <span class='m'>$Q$</span>，使 <span class='m'>$Q^{\mathrm T}AQ$</span> 为对角阵，其中 <span class='m'>$A=\begin{pmatrix}2&1&1\\1&2&1\\1&1&2\end{pmatrix}$</span>。",
        "answer": r"$Q=\begin{pmatrix}-\frac1{\sqrt2}&-\frac1{\sqrt6}&\frac1{\sqrt3}\\\frac1{\sqrt2}&-\frac1{\sqrt6}&\frac1{\sqrt3}\\0&\frac2{\sqrt6}&\frac1{\sqrt3}\end{pmatrix},\ Q^{\mathrm T}AQ=\diag(1,1,4)$",
        "sol": r"<span class='m'>$|\lambda E-A|=(\lambda-4)(\lambda-1)^2$</span>，特征值 <span class='m'>$4,1,1$</span>。对 <span class='m'>$\lambda=4$</span> 取 <span class='m'>$(1,1,1)^{\mathrm T}$</span>；对 <span class='m'>$\lambda=1$</span> 解 <span class='m'>$x_1+x_2+x_3=0$</span>，取 <span class='m'>$(-1,1,0)^{\mathrm T},(-1,0,1)^{\mathrm T}$</span>。对后者施密特正交化得 <span class='m'>$(-1,1,0)^{\mathrm T},(-1,-1,2)^{\mathrm T}$</span>，再单位化并排成 <span class='m'>$Q$</span>，即得 <span class='m'>$Q^{\mathrm T}AQ=\diag(1,1,4)$</span>。"
    },
    {
        "id": "q38", "ch": 4, "type": "证明", "level": "综合", "topic": "幂等矩阵可对角化",
        "q": r"设 <span class='m'>$A^2=A$</span>。证明 <span class='m'>$A$</span> 可对角化，且特征值只能是 <span class='m'>$0$</span> 或 <span class='m'>$1$</span>。",
        "answer": r"见解析",
        "sol": r"设 <span class='m'>$Av=\lambda v$</span>，则 <span class='m'>$\lambda^2v=A^2v=Av=\lambda v$</span>，故 <span class='m'>$\lambda(\lambda-1)=0$</span>。对任意 <span class='m'>$x$</span>，<span class='m'>$x=Ax+(x-Ax)$</span>；由 <span class='m'>$A(Ax)=Ax$</span> 知 <span class='m'>$Ax\in V_1$</span>，由 <span class='m'>$A(x-Ax)=0$</span> 知 <span class='m'>$x-Ax\in V_0$</span>。两子空间交为 <span class='m'>$\{0\}$</span>，故 <span class='m'>$\mathbb R^n=V_1\oplus V_0$</span>，取两组基合并即得 <span class='m'>$n$</span> 个线性无关特征向量。"
    },
    {
        "id": "q39", "ch": 4, "type": "证明", "level": "提高", "topic": "不同特征值",
        "q": r"设 <span class='m'>$\lambda_1\neq\lambda_2$</span>，<span class='m'>$v_1,v_2$</span> 分别是 <span class='m'>$A$</span> 属于 <span class='m'>$\lambda_1,\lambda_2$</span> 的特征向量。证明 <span class='m'>$v_1,v_2$</span> 线性无关。",
        "answer": r"见解析",
        "sol": r"设 <span class='m'>$c_1v_1+c_2v_2=0$</span>。两边左乘 <span class='m'>$A$</span>，得 <span class='m'>$c_1\lambda_1v_1+c_2\lambda_2v_2=0$</span>。用第二式减去第一式的 <span class='m'>$\lambda_2$</span> 倍，得 <span class='m'>$c_1(\lambda_1-\lambda_2)v_1=0$</span>。因为 <span class='m'>$v_1\neq0$</span> 且 <span class='m'>$\lambda_1\neq\lambda_2$</span>，故 <span class='m'>$c_1=0$</span>；代回得 <span class='m'>$c_2=0$</span>。"
    },
    {
        "id": "q40", "ch": 4, "type": "填空", "level": "综合", "topic": "特征值多项式",
        "q": r"设三阶矩阵 <span class='m'>$A$</span> 的特征值为 <span class='m'>$1,1,2$</span>，则 <span class='m'>$|A^*+E|=$</span> ______，<span class='m'>$|A^2-A+E|=$</span> ______。",
        "answer": r"$18$；$3$",
        "sol": r"<span class='m'>$|A|=2$</span>，<span class='m'>$A^*$</span> 的特征值为 <span class='m'>$2,2,1$</span>，故 <span class='m'>$A^*+E$</span> 的特征值为 <span class='m'>$3,3,2$</span>，行列式 <span class='m'>$18$</span>。<span class='m'>$A^2-A+E$</span> 的特征值为 <span class='m'>$f(1)=1,f(1)=1,f(2)=3$</span>，行列式 <span class='m'>$3$</span>。"
    },

    # ---------------- 第 5 章 二次型 ----------------
    {
        "id": "q41", "ch": 5, "type": "选择", "level": "基础", "topic": "正定判定",
        "q": r"实对称矩阵 <span class='m'>$A$</span> 正定的充要条件是（　　）",
        "options": [
            r"<span class='m'>$|A|>0$</span>",
            r"<span class='m'>$A$</span> 的所有顺序主子式全大于 <span class='m'>$0$</span>",
            r"<span class='m'>$A$</span> 的主对角元全大于 <span class='m'>$0$</span>",
            r"<span class='m'>$A$</span> 的所有元素全大于 <span class='m'>$0$</span>"
        ],
        "answer": "B",
        "sol": r"Sylvester 判别法：实对称矩阵正定 <span class='m'>$\iff$</span> 所有顺序主子式全大于 <span class='m'>$0$</span>。只验证 <span class='m'>$|A|>0$</span>、主对角元为正或元素全为正都不充分。"
    },
    {
        "id": "q42", "ch": 5, "type": "选择", "level": "基础", "topic": "合同与相似",
        "q": r"设 <span class='m'>$A=\diag(1,1,-1)$</span>，<span class='m'>$B=\diag(2,3,-5)$</span>，则（　　）",
        "options": [r"合同且相似", r"合同但不相似", r"相似但不合同", r"既不合同也不相似"],
        "answer": "B",
        "sol": r"两者秩都为 <span class='m'>$3$</span>，正惯性指数都为 <span class='m'>$2$</span>，负惯性指数都为 <span class='m'>$1$</span>，故合同；但特征值不同，故不相似。"
    },
    {
        "id": "q43", "ch": 5, "type": "填空", "level": "基础", "topic": "惯性指数",
        "q": r"二次型 <span class='m'>$f=2x_1^2+3x_2^2-4x_3^2$</span> 的正、负惯性指数分别为 ______、______，秩为 ______。",
        "answer": r"$2$；$1$；$3$",
        "sol": r"标准形已是对角形，正平方项 <span class='m'>$2$</span> 个，负平方项 <span class='m'>$1$</span> 个，故 <span class='m'>$(p,q)=(2,1)$</span>，秩 <span class='m'>$p+q=3$</span>。"
    },
    {
        "id": "q44", "ch": 5, "type": "填空", "level": "基础", "topic": "正定参数",
        "q": r"设 <span class='m'>$A=\begin{pmatrix}1&1&0\\1&t&1\\0&1&1\end{pmatrix}$</span>，当 <span class='m'>$t$</span> 满足 ______ 时，<span class='m'>$A$</span> 正定。",
        "answer": r"$t>2$",
        "sol": r"顺序主子式 <span class='m'>$\Delta_1=1>0$</span>，<span class='m'>$\Delta_2=t-1>0$</span>，<span class='m'>$\Delta_3=|A|=t-2>0$</span>。三者取交集得 <span class='m'>$t>2$</span>。"
    },
    {
        "id": "q45", "ch": 5, "type": "计算", "level": "提高", "topic": "配方法",
        "q": r"用配方法化二次型 <span class='m'>$f=x_1^2+2x_2^2+3x_3^2+2x_1x_2+2x_1x_3$</span> 为标准形，并写出所用的可逆线性替换。",
        "answer": r"$f=y_1^2+y_2^2+y_3^2$，其中 <span class='m'>$y_1=x_1+x_2+x_3,\ y_2=x_2-x_3,\ y_3=x_3$</span>",
        "sol": r"配方：<span class='m'>$f=(x_1+x_2+x_3)^2+(x_2-x_3)^2+x_3^2$</span>。令 <span class='m'>$y_1=x_1+x_2+x_3,\ y_2=x_2-x_3,\ y_3=x_3$</span>，则 <span class='m'>$f=y_1^2+y_2^2+y_3^2$</span>。替换矩阵 <span class='m'>$C=\begin{pmatrix}1&-1&-2\\0&1&1\\0&0&1\end{pmatrix}$</span>，<span class='m'>$|C|=1\neq0$</span>，故可逆。"
    },
    {
        "id": "q46", "ch": 5, "type": "计算", "level": "提高", "topic": "正交变换",
        "q": r"用正交变换化 <span class='m'>$f=2x_1^2+2x_1x_2+2x_2^2$</span> 为标准形。",
        "answer": r"$f=3y_1^2+y_2^2$，正交矩阵 <span class='m'>$Q=\frac1{\sqrt2}\begin{pmatrix}1&-1\\1&1\end{pmatrix}$</span>",
        "sol": r"二次型矩阵 <span class='m'>$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$</span>，特征值 <span class='m'>$3,1$</span>，单位特征向量 <span class='m'>$\frac1{\sqrt2}(1,1)^{\mathrm T},\frac1{\sqrt2}(-1,1)^{\mathrm T}$</span>。令 <span class='m'>$x=Qy$</span>，则 <span class='m'>$f=3y_1^2+y_2^2$</span>。"
    },
    {
        "id": "q47", "ch": 5, "type": "证明", "level": "综合", "topic": "AᵀA 正定",
        "q": r"设 <span class='m'>$A$</span> 为 <span class='m'>$n$</span> 阶实矩阵。证明 <span class='m'>$A^{\mathrm T}A$</span> 正定 <span class='m'>$\iff$</span> <span class='m'>$A$</span> 可逆。",
        "answer": r"见解析",
        "sol": r"对任意 <span class='m'>$x\neq0$</span>，<span class='m'>$x^{\mathrm T}A^{\mathrm T}Ax=(Ax)^{\mathrm T}(Ax)=\|Ax\|^2\ge0$</span>，故 <span class='m'>$A^{\mathrm T}A$</span> 半正定。它正定 <span class='m'>$\iff$</span> 对任意 <span class='m'>$x\neq0$</span> 有 <span class='m'>$\|Ax\|^2>0$</span> <span class='m'>$\iff$</span> <span class='m'>$Ax=0$</span> 只有零解 <span class='m'>$\iff$</span> <span class='m'>$A$</span> 可逆。"
    },
    {
        "id": "q48", "ch": 5, "type": "计算", "level": "综合", "topic": "正定参数范围",
        "q": r"设 <span class='m'>$A=\begin{pmatrix}2&a&0\\a&2&a\\0&a&2\end{pmatrix}$</span>，求 <span class='m'>$A$</span> 正定时 <span class='m'>$a$</span> 的取值范围。",
        "answer": r"$|a|<\sqrt2$",
        "sol": r"顺序主子式：<span class='m'>$\Delta_1=2>0$</span>，<span class='m'>$\Delta_2=4-a^2>0$</span>，<span class='m'>$\Delta_3=4(2-a^2)>0$</span>。第一、二式给 <span class='m'>$|a|<2$</span>，第三式给 <span class='m'>$|a|<\sqrt2$</span>，取交集得 <span class='m'>$|a|<\sqrt2$</span>。"
    },

    # ---------------- 综合 ----------------
    {
        "id": "q49", "ch": 6, "type": "选择", "level": "提高", "topic": "相似与合同",
        "q": r"设 <span class='m'>$A,B$</span> 都是实对称矩阵，且 <span class='m'>$A$</span> 与 <span class='m'>$B$</span> 相似，则 <span class='m'>$A$</span> 与 <span class='m'>$B$</span>（　　）",
        "options": [r"一定合同", r"一定相等", r"特征向量相同", r"不一定合同"],
        "answer": "A",
        "sol": r"相似保持全部特征值，故正、负特征值个数相同，即惯性指数相同；实对称矩阵合同 <span class='m'>$\iff$</span> 同秩且同惯性指数，故一定合同。"
    },
    {
        "id": "q50", "ch": 6, "type": "选择", "level": "基础", "topic": "可逆等价刻画",
        "q": r"下列条件中，<strong>不是</strong> <span class='m'>$n$</span> 阶矩阵 <span class='m'>$A$</span> 可逆的等价条件的是（　　）",
        "options": [
            r"<span class='m'>$r(A)=n$</span>",
            r"<span class='m'>$Ax=0$</span> 只有零解",
            r"<span class='m'>$|A|=0$</span>",
            r"<span class='m'>$A$</span> 没有零特征值"
        ],
        "answer": "C",
        "sol": r"<span class='m'>$|A|=0$</span> 是<strong>不可逆</strong>的条件；可逆应满足 <span class='m'>$|A|\neq0$</span>。其余三项都与可逆等价。"
    },
    {
        "id": "q51", "ch": 6, "type": "填空", "level": "提高", "topic": "四个子空间",
        "q": r"设 <span class='m'>$A$</span> 为 <span class='m'>$4\times5$</span> 矩阵，<span class='m'>$r(A)=3$</span>，则 <span class='m'>$\dim N(A)=$</span> ______，<span class='m'>$\dim N(A^{\mathrm T})=$</span> ______。",
        "answer": r"$2$；$1$",
        "sol": r"<span class='m'>$\dim N(A)=n-r=5-3=2$</span>；<span class='m'>$\dim N(A^{\mathrm T})=m-r=4-3=1$</span>。"
    },
    {
        "id": "q52", "ch": 6, "type": "填空", "level": "综合", "topic": "伴随特征值",
        "q": r"设三阶矩阵 <span class='m'>$A$</span> 的特征值为 <span class='m'>$1,2,3$</span>，则 <span class='m'>$|A^*+2E|=$</span> ______。",
        "answer": r"$160$",
        "sol": r"<span class='m'>$|A|=6$</span>，<span class='m'>$A^*$</span> 的特征值为 <span class='m'>$6/1,6/2,6/3=6,3,2$</span>，故 <span class='m'>$A^*+2E$</span> 的特征值为 <span class='m'>$8,5,4$</span>，行列式为 <span class='m'>$8\cdot5\cdot4=160$</span>。"
    },
    {
        "id": "q53", "ch": 6, "type": "计算", "level": "综合", "topic": "幂等矩阵综合",
        "q": r"设三阶矩阵 <span class='m'>$A$</span> 满足 <span class='m'>$A^2=A$</span>，且 <span class='m'>$r(A)=2$</span>，求 <span class='m'>$|A+E|$</span>。",
        "answer": r"$4$",
        "sol": r"由 <span class='m'>$A^2=A$</span> 知特征值只能是 <span class='m'>$0$</span> 或 <span class='m'>$1$</span>，且 <span class='m'>$A$</span> 可对角化。可对角化时秩等于非零特征值个数，故特征值为 <span class='m'>$1,1,0$</span>。于是 <span class='m'>$A+E$</span> 的特征值为 <span class='m'>$2,2,1$</span>，<span class='m'>$|A+E|=4$</span>。"
    },
    {
        "id": "q54", "ch": 6, "type": "证明", "level": "综合", "topic": "Sylvester 不等式",
        "q": r"设 <span class='m'>$A$</span> 为 <span class='m'>$m\times n$</span> 矩阵，<span class='m'>$B$</span> 为 <span class='m'>$n\times s$</span> 矩阵。证明 <span class='m'>$r(AB)\ge r(A)+r(B)-n$</span>。",
        "answer": r"见解析",
        "sol": r"把 <span class='m'>$B$</span> 看成映射 <span class='m'>$\mathbb R^s\to\mathbb R^n$</span>，<span class='m'>$A$</span> 限制在 <span class='m'>$\operatorname{Im}B$</span> 上。由秩—零化度定理，<span class='m'>$\dim\ker(A|_{\operatorname{Im}B})=\dim\operatorname{Im}B-\dim\operatorname{Im}(AB)=r(B)-r(AB)$</span>。又 <span class='m'>$\ker(A|_{\operatorname{Im}B})\subseteq\ker A$</span>，故 <span class='m'>$r(B)-r(AB)\le\dim\ker A=n-r(A)$</span>，移项即得 <span class='m'>$r(AB)\ge r(A)+r(B)-n$</span>。"
    },
    {
        "id": "q55", "ch": 6, "type": "计算", "level": "综合", "topic": "特征分解应用",
        "q": r"设 <span class='m'>$A=\begin{pmatrix}1&2\\2&1\end{pmatrix}$</span>。求正交矩阵 <span class='m'>$Q$</span> 使 <span class='m'>$Q^{\mathrm T}AQ$</span> 为对角阵，并求 <span class='m'>$A^5$</span>。",
        "answer": r"$Q=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\ Q^{\mathrm T}AQ=\diag(3,-1),\ A^5=\begin{pmatrix}121&122\\122&121\end{pmatrix}$",
        "sol": r"特征值 <span class='m'>$3,-1$</span>，单位特征向量 <span class='m'>$\frac1{\sqrt2}(1,1)^{\mathrm T},\frac1{\sqrt2}(1,-1)^{\mathrm T}$</span>，故 <span class='m'>$Q^{\mathrm T}AQ=\diag(3,-1)$</span>。于是 <span class='m'>$A^5=Q\diag(3^5,(-1)^5)Q^{\mathrm T}=\frac12\begin{pmatrix}243-1&243+1\\243+1&243-1\end{pmatrix}=\begin{pmatrix}121&122\\122&121\end{pmatrix}$</span>。"
    },
    {
        "id": "q56", "ch": 6, "type": "证明", "level": "综合", "topic": "正定性加法",
        "q": r"设 <span class='m'>$A,B$</span> 都是 <span class='m'>$n$</span> 阶正定矩阵。证明 <span class='m'>$A+B$</span> 也是正定矩阵。",
        "answer": r"见解析",
        "sol": r"<span class='m'>$A+B$</span> 显然对称。对任意 <span class='m'>$x\neq0$</span>，<span class='m'>$x^{\mathrm T}(A+B)x=x^{\mathrm T}Ax+x^{\mathrm T}Bx$</span>。由 <span class='m'>$A,B$</span> 正定，两项都大于 <span class='m'>$0$</span>，故和大于 <span class='m'>$0$</span>，所以 <span class='m'>$A+B$</span> 正定。"
    },
]