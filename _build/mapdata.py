# -*- coding: utf-8 -*-
"""思维导图树与知识图谱数据。"""

# 每个节点：id, name, chapter, summary, anchor, children
TREE = {
    "id": "root",
    "name": "线性代数",
    "chapter": "root",
    "summary": "用矩阵表示线性关系，用秩度量自由度，用特征值与二次型把矩阵化简到能看懂的形状。",
    "anchor": "#mainline",
    "children": [
        {
            "id": "ch1", "name": "行列式", "chapter": "ch1",
            "summary": "方阵的标量指纹：判断可逆、度量体积缩放、给出克拉默法则。",
            "anchor": "#ch1",
            "children": [
                {"id": "ch1-1", "name": "定义与几何", "chapter": "ch1", "anchor": "#ch1-1",
                 "summary": "二阶、三阶行列式来自面积/体积；$n$ 阶用逆序数定义，几何上是列向量张成的有向体积。",
                 "children": [
                     {"id": "ch1-1-1", "name": "逆序数定义", "chapter": "ch1", "anchor": "#ch1-1",
                      "summary": "每项从不同行、不同列取元素相乘，符号由列下标排列的逆序数奇偶决定。"},
                     {"id": "ch1-1-2", "name": "有向体积", "chapter": "ch1", "anchor": "#ch1-1",
                      "summary": "$|A|\\neq0$ 表示变换不降维；$|A|=0$ 表示列向量线性相关，空间被压扁。"},
                     {"id": "ch1-1-3", "name": "三角行列式", "chapter": "ch1", "anchor": "#ch1-1",
                      "summary": "上三角、下三角、对角行列式都等于主对角线元素之积，是最快的计算入口。"}
                 ]},
                {"id": "ch1-2", "name": "八条性质", "chapter": "ch1", "anchor": "#ch1-2",
                 "summary": "核心是“倍加不变”与“按行展开”：用造零把矩阵化成三角形，是计算 n 阶行列式的主路径。",
                 "children": [
                     {"id": "ch1-2-1", "name": "转置/换行/倍乘", "chapter": "ch1", "anchor": "#ch1-2",
                      "summary": "$|A^{\\mathrm T}|=|A|$；交换两行变号；某行乘 $k$ 提出 $k$，故 $|kA|=k^n|A|$。"},
                     {"id": "ch1-2-2", "name": "倍加不变", "chapter": "ch1", "anchor": "#ch1-2",
                      "summary": "某行加另一行的倍数，行列式不变；这是“造零”的理论依据。"},
                     {"id": "ch1-2-3", "name": "拆分与乘积", "chapter": "ch1", "anchor": "#ch1-2",
                      "summary": "同一行可拆成两个行列式之和；$|AB|=|A||B|$ 只对同阶方阵成立。"}
                 ]},
                {"id": "ch1-3", "name": "展开与伴随", "chapter": "ch1", "anchor": "#ch1-3",
                 "summary": "代数余子式把 n 阶降为 n-1 阶；伴随矩阵满足 $AA^*=|A|E$，是求逆的公式来源。",
                 "children": [
                     {"id": "ch1-3-1", "name": "代数余子式", "chapter": "ch1", "anchor": "#ch1-3",
                      "summary": "$A_{ij}=(-1)^{i+j}M_{ij}$；符号是 $(-1)^{i+j}$，不是 $(-1)^{ij}$。"},
                     {"id": "ch1-3-2", "name": "按行列展开", "chapter": "ch1", "anchor": "#ch1-3",
                      "summary": "任选一行（列），元素乘自己的代数余子式求和都等于 $|A|$；异乘变零。"},
                     {"id": "ch1-3-3", "name": "伴随矩阵", "chapter": "ch1", "anchor": "#ch1-3",
                      "summary": "$A^*$ 的第 $i$ 行是第 $i$ 列元素的代数余子式；$A^{-1}=A^*/|A|$。"},
                     {"id": "ch1-3-4", "name": "A* 的秩", "chapter": "ch1", "anchor": "#ch1-3",
                      "summary": "$r(A^*)=n,1,0$ 分别对应 $r(A)=n,n-1,\\le n-2$，是选择题高频结论。"}
                 ]},
                {"id": "ch1-4", "name": "特殊行列式", "chapter": "ch1", "anchor": "#ch1-4",
                 "summary": "范德蒙德、三对角、爪型、$ab$ 矩阵、分块三角；认出结构比硬算快十倍。",
                 "children": [
                     {"id": "ch1-4-1", "name": "范德蒙德", "chapter": "ch1", "anchor": "#ch1-4",
                      "summary": "$\\prod_{i<j}(x_j-x_i)$；识别特征是每列同一个数的 $0,1,\\dots,n-1$ 次幂。"},
                     {"id": "ch1-4-2", "name": "三对角/爪型", "chapter": "ch1", "anchor": "#ch1-4",
                      "summary": "三对角用递推 $D_n=2D_{n-1}-D_{n-2}$；爪型用倍加消去第一行/列再展开。"},
                     {"id": "ch1-4-3", "name": "ab 矩阵", "chapter": "ch1", "anchor": "#ch1-4",
                      "summary": "$|(a-b)E+bJ|=(a-b)^{n-1}(a+(n-1)b)$；用 $J$ 的特征值 $n,0,\\dots,0$ 记忆。"},
                     {"id": "ch1-4-4", "name": "分块三角", "chapter": "ch1", "anchor": "#ch1-4",
                      "summary": "$\\begin{vmatrix}A&B\\\\0&C\\end{vmatrix}=|A||C|$；一般分块不能套 $|A||D|-|B||C|$。"}
                 ]},
                {"id": "ch1-5", "name": "克拉默法则", "chapter": "ch1", "anchor": "#ch1-5",
                 "summary": "只适用于 n 元 n 方程且系数行列式非零的情形；给出唯一解的显式公式。",
                 "children": [
                     {"id": "ch1-5-1", "name": "唯一解公式", "chapter": "ch1", "anchor": "#ch1-5",
                      "summary": "$x_j=D_j/D$，其中 $D_j$ 是把第 $j$ 列换成 $b$ 后的行列式。"},
                     {"id": "ch1-5-2", "name": "齐次非零解", "chapter": "ch1", "anchor": "#ch1-5",
                      "summary": "$Ax=0$ 有非零解 $\\iff|A|=0$；这是特征方程与相关性判定的共同源头。"}
                 ]}
            ]
        },
        {
            "id": "ch2", "name": "矩阵", "chapter": "ch2",
            "summary": "线性关系的表格语言：运算、逆、初等变换、分块与秩。",
            "anchor": "#ch2",
            "children": [
                {"id": "ch2-1", "name": "运算与结构", "chapter": "ch2", "anchor": "#ch2-1",
                 "summary": "乘法“行乘列”、不交换、不消去、有零因子；转置与逆都要反序。",
                 "children": [
                     {"id": "ch2-1-1", "name": "乘法不交换", "chapter": "ch2", "anchor": "#ch2-1",
                      "summary": "$AB\\neq BA$ 一般成立；$AB=0$ 推不出 $A=0$ 或 $B=0$。"},
                     {"id": "ch2-1-2", "name": "转置", "chapter": "ch2", "anchor": "#ch2-1",
                      "summary": "$(AB)^{\\mathrm T}=B^{\\mathrm T}A^{\\mathrm T}$，顺序反转。"},
                     {"id": "ch2-1-3", "name": "对称与正交", "chapter": "ch2", "anchor": "#ch2-1",
                      "summary": "$A^{\\mathrm T}=A$ 对称；$A^{\\mathrm T}A=E$ 正交，此时 $A^{-1}=A^{\\mathrm T}$。"}
                 ]},
                {"id": "ch2-2", "name": "逆矩阵", "chapter": "ch2", "anchor": "#ch2-2",
                 "summary": "可逆 $\\iff|A|\\neq0\\iff r(A)=n$；逆由伴随公式或初等变换求出。",
                 "children": [
                     {"id": "ch2-2-1", "name": "定义与判定", "chapter": "ch2", "anchor": "#ch2-2",
                      "summary": "$AB=BA=E$；逆唯一；$A$ 可逆 $\\iff Ax=0$ 只有零解。"},
                     {"id": "ch2-2-2", "name": "伴随公式", "chapter": "ch2", "anchor": "#ch2-2",
                      "summary": "$A^{-1}=A^*/|A|$；二阶公式“主对角互换、副对角变号”。"},
                     {"id": "ch2-2-3", "name": "运算性质", "chapter": "ch2", "anchor": "#ch2-2",
                      "summary": "$(AB)^{-1}=B^{-1}A^{-1}$；$(A^{\\mathrm T})^{-1}=(A^{-1})^{\\mathrm T}$。"},
                     {"id": "ch2-2-4", "name": "分块逆", "chapter": "ch2", "anchor": "#ch2-4",
                      "summary": "$\\diag(A,B)^{-1}=\\diag(A^{-1},B^{-1})$；副对角块交换位置再求逆。"}
                 ]},
                {"id": "ch2-3", "name": "初等变换", "chapter": "ch2", "anchor": "#ch2-3",
                 "summary": "三类行变换对应左乘初等矩阵；它统一了求逆、求秩、解方程、等价标准形。",
                 "children": [
                     {"id": "ch2-3-1", "name": "三类初等矩阵", "chapter": "ch2", "anchor": "#ch2-3",
                      "summary": "交换、倍乘、倍加；它们都可逆，逆仍是同类型初等矩阵。"},
                     {"id": "ch2-3-2", "name": "左行右列", "chapter": "ch2", "anchor": "#ch2-3",
                      "summary": "左乘做行变换，右乘做列变换；这是所有矩阵运算的“坐标纸”。"},
                     {"id": "ch2-3-3", "name": "求逆/求秩/解方程", "chapter": "ch2", "anchor": "#ch2-3",
                      "summary": "$(A|E)\\to(E|A^{-1})$；行阶梯非零行数即秩；增广矩阵行变换保持解集。"},
                     {"id": "ch2-3-4", "name": "等价标准形", "chapter": "ch2", "anchor": "#ch2-3",
                      "summary": "任意矩阵等价于 $\\begin{pmatrix}E_r&0\\\\0&0\\end{pmatrix}$；同型同秩即等价。"}
                 ]},
                {"id": "ch2-4", "name": "分块矩阵", "chapter": "ch2", "anchor": "#ch2-4",
                 "summary": "把大矩阵拆成小块；分块对角求逆/行列式/秩都可“分而治之”。",
                 "children": [
                     {"id": "ch2-4-1", "name": "分块乘法", "chapter": "ch2", "anchor": "#ch2-4",
                      "summary": "左矩阵列的分法与右矩阵行的分法必须一致。"},
                     {"id": "ch2-4-2", "name": "分块行列式", "chapter": "ch2", "anchor": "#ch2-4",
                      "summary": "三角块 $\\begin{vmatrix}A&C\\\\0&B\\end{vmatrix}=|A||B|$；一般分块不能硬拆。"},
                     {"id": "ch2-4-3", "name": "分块秩", "chapter": "ch2", "anchor": "#ch2-4",
                      "summary": "$r(\\diag(A,B))=r(A)+r(B)$；三角块 $r\\ge r(A)+r(B)$。"}
                 ]},
                {"id": "ch2-5", "name": "矩阵的秩", "chapter": "ch2", "anchor": "#ch2-5",
                 "summary": "最高阶非零子式的阶数、行阶梯非零行数、列向量极大无关组大小，三者相等。",
                 "children": [
                     {"id": "ch2-5-1", "name": "三种定义", "chapter": "ch2", "anchor": "#ch2-5",
                      "summary": "子式定义、行阶梯定义、向量定义；行秩 = 列秩。"},
                     {"id": "ch2-5-2", "name": "行秩=列秩", "chapter": "ch2", "anchor": "#ch2-5",
                      "summary": "$r(A^{\\mathrm T})=r(A)$；这是矩阵最核心的结构定理之一。"},
                     {"id": "ch2-5-3", "name": "秩不等式", "chapter": "ch2", "anchor": "#ch2-5",
                      "summary": "$r(A+B)\\le r(A)+r(B)$；$r(AB)\\le\\min$；Sylvester 下界；$AB=0\\Rightarrow r(A)+r(B)\\le n$。"},
                     {"id": "ch2-5-4", "name": "秩与可逆", "chapter": "ch2", "anchor": "#ch2-5",
                      "summary": "$n$ 阶方阵可逆 $\\iff r(A)=n$；秩是“独立信息条数”。"}
                 ]},
                {"id": "ch2-6", "name": "矩阵方程", "chapter": "ch2", "anchor": "#ch2-6",
                 "summary": "先移项、提取公因子，再判断可逆；不可逆时化为列方程组用秩处理。",
                 "children": [
                     {"id": "ch2-6-1", "name": "AX=B", "chapter": "ch2", "anchor": "#ch2-6",
                      "summary": "有解 $\\iff r(A)=r(A|B)$；$A$ 可逆时 $X=A^{-1}B$。"},
                     {"id": "ch2-6-2", "name": "XA=B", "chapter": "ch2", "anchor": "#ch2-6",
                      "summary": "转置为 $A^{\\mathrm T}X^{\\mathrm T}=B^{\\mathrm T}$，或右乘 $A^{-1}$ 得 $X=BA^{-1}$。"},
                     {"id": "ch2-6-3", "name": "可解性", "chapter": "ch2", "anchor": "#ch2-6",
                      "summary": "把 $B$ 按列拆开，逐列判断是否属于 $A$ 的列空间。"}
                 ]}
            ]
        },
        {
            "id": "ch3", "name": "向量组与方程组", "chapter": "ch3",
            "summary": "全书核心：线性表示、相关性、极大无关组、解空间与通解结构。",
            "anchor": "#ch3",
            "children": [
                {"id": "ch3-1", "name": "向量与表示", "chapter": "ch3", "anchor": "#ch3-1",
                 "summary": "线性表示就是非齐次方程有解；向量组等价要求能互相表示。",
                 "children": [
                     {"id": "ch3-1-1", "name": "线性组合", "chapter": "ch3", "anchor": "#ch3-1",
                      "summary": "$\\beta=k_1\\alpha_1+\\cdots+k_s\\alpha_s$；系数就是方程组的解。"},
                     {"id": "ch3-1-2", "name": "向量组等价", "chapter": "ch3", "anchor": "#ch3-1",
                      "summary": "两组能互相表示；等价 $\\iff r(A)=r(B)=r(A|B)$。"},
                     {"id": "ch3-1-3", "name": "表示=方程有解", "chapter": "ch3", "anchor": "#ch3-1",
                      "summary": "$\\beta$ 可由列向量组表示 $\\iff Ax=\\beta$ 有解。"}
                 ]},
                {"id": "ch3-2", "name": "线性相关性", "chapter": "ch3", "anchor": "#ch3-2",
                 "summary": "存在不全为零的系数使组合为零；等价于 $r(A)<s$。",
                 "children": [
                     {"id": "ch3-2-1", "name": "定义", "chapter": "ch3", "anchor": "#ch3-2",
                      "summary": "$k_1\\alpha_1+\\cdots+k_s\\alpha_s=0$ 有非零系数解。"},
                     {"id": "ch3-2-2", "name": "秩判定", "chapter": "ch3", "anchor": "#ch3-2",
                      "summary": "相关 $\\iff r(A)<s$；无关 $\\iff r(A)=s$。"},
                     {"id": "ch3-2-3", "name": "秒判与传递", "chapter": "ch3", "anchor": "#ch3-2",
                      "summary": "含零向量必相关；部分相关则整体相关；整体无关则部分无关。"},
                     {"id": "ch3-2-4", "name": "证明模板", "chapter": "ch3", "anchor": "#ch3-2",
                      "summary": "设组合为零，用条件推出所有系数为零；或构造可逆矩阵比较秩。"}
                 ]},
                {"id": "ch3-3", "name": "极大无关组", "chapter": "ch3", "anchor": "#ch3-3",
                 "summary": "向量组的“基”：本身无关，再添任何向量就相关；所含个数唯一，即秩。",
                 "children": [
                     {"id": "ch3-3-1", "name": "定义", "chapter": "ch3", "anchor": "#ch3-3",
                      "summary": "极大无关组不唯一，但向量个数唯一，等于向量组的秩。"},
                     {"id": "ch3-3-2", "name": "列摆行变换", "chapter": "ch3", "anchor": "#ch3-3",
                      "summary": "向量按列排，行变换化行最简形；主元列对应原向量构成极大无关组。"},
                     {"id": "ch3-3-3", "name": "表示系数", "chapter": "ch3", "anchor": "#ch3-3",
                      "summary": "行变换保持列间线性关系，其余列在行最简形中的坐标就是表示系数。"},
                     {"id": "ch3-3-4", "name": "向量组的秩", "chapter": "ch3", "anchor": "#ch3-3",
                      "summary": "$r(\\alpha_1,\\dots,\\alpha_s)=r(A)$，其中 $A$ 以它们为列。"}
                 ]},
                {"id": "ch3-4", "name": "齐次方程组", "chapter": "ch3", "anchor": "#ch3-4",
                 "summary": "解集是零空间，维数 $n-r$；基础解系是它的一组基。",
                 "children": [
                     {"id": "ch3-4-1", "name": "解空间", "chapter": "ch3", "anchor": "#ch3-4",
                      "summary": "$N(A)=\\{x\\mid Ax=0\\}$ 对加法与数乘封闭，是向量空间。"},
                     {"id": "ch3-4-2", "name": "基础解系", "chapter": "ch3", "anchor": "#ch3-4",
                      "summary": "$n-r$ 个线性无关的解；所有解是它们的线性组合。"},
                     {"id": "ch3-4-3", "name": "n-r", "chapter": "ch3", "anchor": "#ch3-4",
                      "summary": "基础解系向量个数是 $n-r(A)$，不是 $r(A)$，也不是 $m-r(A)$。"},
                     {"id": "ch3-4-4", "name": "通解", "chapter": "ch3", "anchor": "#ch3-4",
                      "summary": "自由变量取单位向量，回代主元变量，写出 $k_1\\xi_1+\\cdots$。"}
                 ]},
                {"id": "ch3-5", "name": "非齐次方程组", "chapter": "ch3", "anchor": "#ch3-5",
                 "summary": "有解 $\\iff r(A)=r(A|b)$；通解 = 特解 + 齐次通解。",
                 "children": [
                     {"id": "ch3-5-1", "name": "有解判定", "chapter": "ch3", "anchor": "#ch3-5",
                      "summary": "$r(A)=r(A|b)$；$r(A)<r(A|b)$ 无解。"},
                     {"id": "ch3-5-2", "name": "唯一/无穷", "chapter": "ch3", "anchor": "#ch3-5",
                      "summary": "$r=n$ 唯一；$r<n$ 无穷多，含 $n-r$ 个自由参数。"},
                     {"id": "ch3-5-3", "name": "特解+齐次", "chapter": "ch3", "anchor": "#ch3-5",
                      "summary": "$\\eta=\\eta^*+k_1\\xi_1+\\cdots+k_{n-r}\\xi_{n-r}$。"},
                     {"id": "ch3-5-4", "name": "解的性质", "chapter": "ch3", "anchor": "#ch3-5",
                      "summary": "两解之差是齐次解；齐次解加非齐次解仍是非齐次解。"}
                 ]},
                {"id": "ch3-6", "name": "向量空间", "chapter": "ch3", "anchor": "#ch3-6",
                 "summary": "基、维数、坐标、过渡矩阵；四个基本子空间与秩-零化度定理。",
                 "children": [
                     {"id": "ch3-6-1", "name": "基与维数", "chapter": "ch3", "anchor": "#ch3-6",
                      "summary": "线性无关且能表示空间中所有向量；基所含个数为维数。"},
                     {"id": "ch3-6-2", "name": "坐标与过渡矩阵", "chapter": "ch3", "anchor": "#ch3-6",
                      "summary": "$(\\beta)=(\\alpha)C$；坐标满足 $x=Cy$，$y=C^{-1}x$。"},
                     {"id": "ch3-6-3", "name": "四个子空间", "chapter": "ch3", "anchor": "#ch3-6",
                      "summary": "列空间、零空间、行空间、左零空间；维数分别为 $r,n-r,r,m-r$。"},
                     {"id": "ch3-6-4", "name": "秩-零化度", "chapter": "ch3", "anchor": "#ch3-6",
                      "summary": "$\\dim\\operatorname{Col}(A)+\\dim N(A)=n$。"}
                 ]},
                {"id": "ch3-7", "name": "与特征值接口", "chapter": "ch3", "anchor": "#ch3-7",
                 "summary": "特征向量是 $(A-\\lambda E)x=0$ 的非零解；特征子空间维数由秩决定。",
                 "children": [
                     {"id": "ch3-7-1", "name": "特征子空间", "chapter": "ch3", "anchor": "#ch3-7",
                      "summary": "几何重数 $=n-r(A-\\lambda E)$；它是零空间的特例。"},
                     {"id": "ch3-7-2", "name": "可对角化", "chapter": "ch3", "anchor": "#ch3-7",
                      "summary": "需要 $n$ 个线性无关特征向量；即各特征子空间维数之和为 $n$。"},
                     {"id": "ch3-7-3", "name": "正定", "chapter": "ch3", "anchor": "#ch3-7",
                      "summary": "二次型对一切非零向量为正；可由特征值或顺序主子式判定。"}
                 ]}
            ]
        },
        {
            "id": "ch4", "name": "特征值与对角化", "chapter": "ch4",
            "summary": "寻找不变方向；可对角化后矩阵幂与矩阵函数都变简单。",
            "anchor": "#ch4",
            "children": [
                {"id": "ch4-1", "name": "定义与求法", "chapter": "ch4", "anchor": "#ch4-1",
                 "summary": "$Av=\\lambda v$；解特征方程 $|\\lambda E-A|=0$，再解 $(A-\\lambda E)x=0$。",
                 "children": [
                     {"id": "ch4-1-1", "name": "Av=λv", "chapter": "ch4", "anchor": "#ch4-1",
                      "summary": "特征向量必须非零；特征值可以是任意实数或复数。"},
                     {"id": "ch4-1-2", "name": "特征多项式", "chapter": "ch4", "anchor": "#ch4-1",
                      "summary": "$|\\lambda E-A|$ 的根；$n$ 次多项式，按重数计有 $n$ 个根。"},
                     {"id": "ch4-1-3", "name": "几何重数", "chapter": "ch4", "anchor": "#ch4-1",
                      "summary": "特征子空间维数 $n-r(A-\\lambda E)$，总不超过代数重数。"}
                 ]},
                {"id": "ch4-2", "name": "特征值性质", "chapter": "ch4", "anchor": "#ch4-2",
                 "summary": "和等于迹，积等于行列式；幂、逆、伴随的特征值可同步变换。",
                 "children": [
                     {"id": "ch4-2-1", "name": "和与积", "chapter": "ch4", "anchor": "#ch4-2",
                      "summary": "$\\sum\\lambda_i=\\operatorname{tr}(A)$，$\\prod\\lambda_i=|A|$。"},
                     {"id": "ch4-2-2", "name": "幂/逆/伴随", "chapter": "ch4", "anchor": "#ch4-2",
                      "summary": "$A^k\\to\\lambda^k$，$A^{-1}\\to1/\\lambda$，$A^*\\to|A|/\\lambda$。"},
                     {"id": "ch4-2-3", "name": "不同特征值无关", "chapter": "ch4", "anchor": "#ch4-2",
                      "summary": "不同特征值的特征向量线性无关；正交性只对实对称矩阵成立。"},
                     {"id": "ch4-2-4", "name": "重数关系", "chapter": "ch4", "anchor": "#ch4-2",
                      "summary": "$1\\le$ 几何重数 $\\le$ 代数重数；几何重数不足则不可对角化。"}
                 ]},
                {"id": "ch4-3", "name": "相似与对角化", "chapter": "ch4", "anchor": "#ch4-3",
                 "summary": "$P^{-1}AP=B$；可对角化 $\\iff$ 有 $n$ 个线性无关特征向量。",
                 "children": [
                     {"id": "ch4-3-1", "name": "相似定义", "chapter": "ch4", "anchor": "#ch4-3",
                      "summary": "同一个线性变换在不同基下的矩阵；相似是等价关系。"},
                     {"id": "ch4-3-2", "name": "相似不变量", "chapter": "ch4", "anchor": "#ch4-3",
                      "summary": "特征多项式、特征值、迹、行列式、秩；但这些相同不保证相似。"},
                     {"id": "ch4-3-3", "name": "可对角化判定", "chapter": "ch4", "anchor": "#ch4-3",
                      "summary": "各特征值几何重数 = 代数重数；$n$ 个不同特征值是充分条件。"},
                     {"id": "ch4-3-4", "name": "对角化步骤", "chapter": "ch4", "anchor": "#ch4-3",
                      "summary": "求特征值/特征向量；按列排 $P$；$\\Lambda$ 顺序与 $P$ 列一致。"},
                     {"id": "ch4-3-5", "name": "A^k", "chapter": "ch4", "anchor": "#ch4-3",
                      "summary": "$A^k=P\\Lambda^kP^{-1}$；把矩阵乘法变成对角元乘方。"}
                 ]},
                {"id": "ch4-4", "name": "实对称矩阵", "chapter": "ch4", "anchor": "#ch4-4",
                 "summary": "特征值全实；不同特征值特征向量正交；一定可正交对角化。",
                 "children": [
                     {"id": "ch4-4-1", "name": "谱定理", "chapter": "ch4", "anchor": "#ch4-4",
                      "summary": "存在正交矩阵 $Q$ 使 $Q^{\\mathrm T}AQ=\\Lambda$。"},
                     {"id": "ch4-4-2", "name": "施密特正交化", "chapter": "ch4", "anchor": "#ch4-4",
                      "summary": "同一特征值的多个特征向量先正交化，再单位化。"},
                     {"id": "ch4-4-3", "name": "正交矩阵", "chapter": "ch4", "anchor": "#ch4-4",
                      "summary": "$Q^{\\mathrm T}Q=E$；列（行）为标准正交组；$Q^{-1}=Q^{\\mathrm T}$。"}
                 ]},
                {"id": "ch4-5", "name": "应用", "chapter": "ch4", "anchor": "#ch4-5",
                 "summary": "矩阵幂、递推数列、微分方程组；也是二次型正交变换的直接工具。",
                 "children": [
                     {"id": "ch4-5-1", "name": "矩阵幂", "chapter": "ch4", "anchor": "#ch4-5",
                      "summary": "先对角化再乘方；不可对角化时用 Jordan 或递推。"},
                     {"id": "ch4-5-2", "name": "递推/微分方程", "chapter": "ch4", "anchor": "#ch4-5",
                      "summary": "把递推写成矩阵迭代，特征值决定增长/衰减模式。"},
                     {"id": "ch4-5-3", "name": "二次型接口", "chapter": "ch4", "anchor": "#ch4-5",
                      "summary": "$x=Qy$ 把 $x^{\\mathrm T}Ax$ 化为 $\\lambda_1y_1^2+\\cdots$。"}
                 ]}
            ]
        },
        {
            "id": "ch5", "name": "二次型", "chapter": "ch5",
            "summary": "对称矩阵的合同化简：标准形、惯性定理、正定性。",
            "anchor": "#ch5",
            "children": [
                {"id": "ch5-1", "name": "定义与矩阵", "chapter": "ch5", "anchor": "#ch5-1",
                 "summary": "$f=x^{\\mathrm T}Ax$；二次型与实对称矩阵一一对应。",
                 "children": [
                     {"id": "ch5-1-1", "name": "二次型", "chapter": "ch5", "anchor": "#ch5-1",
                      "summary": "二次齐次多项式；矩阵的秩就是二次型的秩。"},
                     {"id": "ch5-1-2", "name": "对称矩阵", "chapter": "ch5", "anchor": "#ch5-1",
                      "summary": "交叉项系数平分到 $a_{ij}$ 与 $a_{ji}$，保证矩阵对称。"},
                     {"id": "ch5-1-3", "name": "交叉项除2", "chapter": "ch5", "anchor": "#ch5-1",
                      "summary": "$6x_1x_2$ 对应 $a_{12}=a_{21}=3$，不是 6。"}
                 ]},
                {"id": "ch5-2", "name": "化标准形", "chapter": "ch5", "anchor": "#ch5-2",
                 "summary": "配方法（合同）与正交变换法（实对称对角化）两条路线。",
                 "children": [
                     {"id": "ch5-2-1", "name": "配方法", "chapter": "ch5", "anchor": "#ch5-2",
                      "summary": "逐变量配方；替换矩阵可逆；得到的系数不一定是特征值。"},
                     {"id": "ch5-2-2", "name": "正交变换", "chapter": "ch5", "anchor": "#ch5-2",
                      "summary": "$x=Qy$，$Q^{\\mathrm T}AQ=\\Lambda$；标准形系数为特征值。"},
                     {"id": "ch5-2-3", "name": "合同", "chapter": "ch5", "anchor": "#ch5-2",
                      "summary": "$B=C^{\\mathrm T}AC$；合同保持对称性、秩、惯性指数。"}
                 ]},
                {"id": "ch5-3", "name": "惯性定理", "chapter": "ch5", "anchor": "#ch5-3",
                 "summary": "正负平方项个数唯一；合同 $\\iff$ 同秩且同惯性指数。",
                 "children": [
                     {"id": "ch5-3-1", "name": "惯性定理", "chapter": "ch5", "anchor": "#ch5-3",
                      "summary": "$p,q$ 与替换无关；$p+q=r(A)$。"},
                     {"id": "ch5-3-2", "name": "规范形", "chapter": "ch5", "anchor": "#ch5-3",
                      "summary": "$\\diag(E_p,-E_q,0)$；只保留正负号，不保留大小。"},
                     {"id": "ch5-3-3", "name": "合同判定", "chapter": "ch5", "anchor": "#ch5-3",
                      "summary": "实对称矩阵合同 $\\iff$ 同秩且同正负惯性指数。"}
                 ]},
                {"id": "ch5-4", "name": "正定二次型", "chapter": "ch5", "anchor": "#ch5-4",
                 "summary": "对一切非零向量取正值；特征值全正、顺序主子式全正、合同于 E 三者等价。",
                 "children": [
                     {"id": "ch5-4-1", "name": "定义", "chapter": "ch5", "anchor": "#ch5-4",
                      "summary": "对任意 $x\\neq0$，$x^{\\mathrm T}Ax>0$。"},
                     {"id": "ch5-4-2", "name": "特征值", "chapter": "ch5", "anchor": "#ch5-4",
                      "summary": "正定 $\\iff$ 所有特征值 $>0$。"},
                     {"id": "ch5-4-3", "name": "顺序主子式", "chapter": "ch5", "anchor": "#ch5-4",
                      "summary": "所有顺序主子式 $>0$；必须从左上角取全，不能只算 $|A|$。"},
                     {"id": "ch5-4-4", "name": "合同E / CᵀC", "chapter": "ch5", "anchor": "#ch5-4",
                      "summary": "正定 $\\iff$ 合同于 $E$ $\\iff$ 存在可逆 $C$ 使 $A=C^{\\mathrm T}C$。"},
                     {"id": "ch5-4-5", "name": "半正定", "chapter": "ch5", "anchor": "#ch5-4",
                      "summary": "特征值全非负；所有主子式非负，不只顺序主子式。"}
                 ]},
                {"id": "ch5-5", "name": "应用", "chapter": "ch5", "anchor": "#ch5-5",
                 "summary": "二次曲面分类、多元函数极值、最小二乘。",
                 "children": [
                     {"id": "ch5-5-1", "name": "二次曲面", "chapter": "ch5", "anchor": "#ch5-5",
                      "summary": "特征值符号决定椭球/双曲/抛物等形状。"},
                     {"id": "ch5-5-2", "name": "Hessian", "chapter": "ch5", "anchor": "#ch5-5",
                      "summary": "正定 $\\to$ 极小；负定 $\\to$ 极大；不定 $\\to$ 鞍点。"},
                     {"id": "ch5-5-3", "name": "最小二乘", "chapter": "ch5", "anchor": "#ch5-5",
                      "summary": "$A^{\\mathrm T}A$ 半正定；列满秩时正定。"}
                 ]}
            ]
        },
        {
            "id": "ch6", "name": "纵横贯通", "chapter": "ch6",
            "summary": "一条主线、三种关系、五个数、一张秩的表，把五章接起来。",
            "anchor": "#ch6",
            "children": [
                {"id": "ch6-1", "name": "一条主线", "chapter": "ch6", "anchor": "#ch6-1",
                 "summary": "行列式判可逆 → 矩阵做变换 → 秩定自由度 → 特征值找不变方向 → 二次型收口。",
                 "children": [
                     {"id": "ch6-1-1", "name": "Ax=b", "chapter": "ch6", "anchor": "#ch6-1",
                      "summary": "全书的核心问题：有没有解、有多少解、解的结构。"},
                     {"id": "ch6-1-2", "name": "秩", "chapter": "ch6", "anchor": "#ch6-1",
                      "summary": "独立信息条数；贯穿相关性、解空间、特征子空间、二次型。"},
                     {"id": "ch6-1-3", "name": "特征值", "chapter": "ch6", "anchor": "#ch6-1",
                      "summary": "把 $Ax=b$ 中的 $b$ 换成 $\\lambda x$，研究不变方向。"},
                     {"id": "ch6-1-4", "name": "二次型", "chapter": "ch6", "anchor": "#ch6-1",
                      "summary": "把 $x^{\\mathrm T}Ax$ 通过合同变成平方和。"}
                 ]},
                {"id": "ch6-2", "name": "三种关系", "chapter": "ch6", "anchor": "#ch6-2",
                 "summary": "等价看秩，相似看特征值，合同看惯性指数。",
                 "children": [
                     {"id": "ch6-2-1", "name": "等价", "chapter": "ch6", "anchor": "#ch6-2",
                      "summary": "$PAQ=B$；完全由秩决定。"},
                     {"id": "ch6-2-2", "name": "相似", "chapter": "ch6", "anchor": "#ch6-2",
                      "summary": "$P^{-1}AP=B$；保持特征值、迹、行列式、秩。"},
                     {"id": "ch6-2-3", "name": "合同", "chapter": "ch6", "anchor": "#ch6-2",
                      "summary": "$C^{\\mathrm T}AC=B$；保持秩与正负惯性指数。"},
                     {"id": "ch6-2-4", "name": "包含关系", "chapter": "ch6", "anchor": "#ch6-2",
                      "summary": "正交相似 $\\Rightarrow$ 相似且合同；实对称范围内相似 $\\Rightarrow$ 合同。"}
                 ]},
                {"id": "ch6-3", "name": "五个数", "chapter": "ch6", "anchor": "#ch6-3",
                 "summary": "行列式、秩、迹、特征值、惯性指数：互相换算，不要孤立记忆。",
                 "children": [
                     {"id": "ch6-3-1", "name": "det", "chapter": "ch6", "anchor": "#ch6-3",
                      "summary": "$|A|=\\prod\\lambda_i$；判可逆、体积缩放。"},
                     {"id": "ch6-3-2", "name": "rank", "chapter": "ch6", "anchor": "#ch6-3",
                      "summary": "独立方向数；$\\dim N=n-r$。"},
                     {"id": "ch6-3-3", "name": "trace", "chapter": "ch6", "anchor": "#ch6-3",
                      "summary": "$\\operatorname{tr}(A)=\\sum\\lambda_i$；$\\operatorname{tr}(AB)=\\operatorname{tr}(BA)$。"},
                     {"id": "ch6-3-4", "name": "eigenvalues", "chapter": "ch6", "anchor": "#ch6-3",
                      "summary": "伸缩因子；决定可对角化与正定性。"},
                     {"id": "ch6-3-5", "name": "inertia", "chapter": "ch6", "anchor": "#ch6-3",
                      "summary": "$(p,q)$；$p+q=r$；决定合同类。"}
                 ]},
                {"id": "ch6-4", "name": "可逆12条", "chapter": "ch6", "anchor": "#ch6-4",
                 "summary": "行列式、秩、无关、方程、特征值、初等矩阵、伴随、正定、满射等十二种说法等价。",
                 "children": [
                     {"id": "ch6-4-1", "name": "行列式/秩", "chapter": "ch6", "anchor": "#ch6-4",
                      "summary": "$|A|\\neq0\\iff r(A)=n$。"},
                     {"id": "ch6-4-2", "name": "方程/无关", "chapter": "ch6", "anchor": "#ch6-4",
                      "summary": "$Ax=0$ 只有零解；列（行）向量无关。"},
                     {"id": "ch6-4-3", "name": "特征值/伴随", "chapter": "ch6", "anchor": "#ch6-4",
                      "summary": "无零特征值；$A^*$ 可逆。"},
                     {"id": "ch6-4-4", "name": "初等/正定", "chapter": "ch6", "anchor": "#ch6-4",
                      "summary": "行等价于 $E$；$A^{\\mathrm T}A$ 正定。"}
                 ]},
                {"id": "ch6-5", "name": "秩的桥梁", "chapter": "ch6", "anchor": "#ch6-5",
                 "summary": "相关、有解、唯一、自由度、特征子空间、二次型秩，全部翻译成秩。",
                 "children": [
                     {"id": "ch6-5-1", "name": "相关与有解", "chapter": "ch6", "anchor": "#ch6-5",
                      "summary": "相关 $\\iff r<s$；有解 $\\iff r(A)=r(A|b)$。"},
                     {"id": "ch6-5-2", "name": "自由度", "chapter": "ch6", "anchor": "#ch6-5",
                      "summary": "$n-r$；特征子空间也是同一个公式。"},
                     {"id": "ch6-5-3", "name": "可对角化", "chapter": "ch6", "anchor": "#ch6-5",
                      "summary": "各特征子空间维数之和为 $n$。"}
                 ]},
                {"id": "ch6-6", "name": "公式网络", "chapter": "ch6", "anchor": "#ch6-6",
                 "summary": "带条件的公式表：行列式、逆、秩、特征值、解空间、二次型。",
                 "children": [
                     {"id": "ch6-6-1", "name": "行列式/逆", "chapter": "ch6", "anchor": "#ch6-6",
                      "summary": "$|AB|,|kA|,|A^*|,(AB)^{-1},AA^*$。"},
                     {"id": "ch6-6-2", "name": "秩/解", "chapter": "ch6", "anchor": "#ch6-6",
                      "summary": "秩不等式、$AB=0$、$\\dim N=n-r$。"},
                     {"id": "ch6-6-3", "name": "特征/二次", "chapter": "ch6", "anchor": "#ch6-6",
                      "summary": "和积、$A^k$、谱定理、$p+q=r$。"}
                 ]},
                {"id": "ch6-7", "name": "三种标准形", "chapter": "ch6", "anchor": "#ch6-7",
                 "summary": "等价标准形、相似标准形、合同标准形；三种变换、三种不变量。",
                 "children": [
                     {"id": "ch6-7-1", "name": "等价", "chapter": "ch6", "anchor": "#ch6-7",
                      "summary": "$\\diag(E_r,0)$；只保秩。"},
                     {"id": "ch6-7-2", "name": "相似", "chapter": "ch6", "anchor": "#ch6-7",
                      "summary": "$\\Lambda$ 或 Jordan；保特征值。"},
                     {"id": "ch6-7-3", "name": "合同", "chapter": "ch6", "anchor": "#ch6-7",
                      "summary": "$\\diag(E_p,-E_q,0)$；保惯性。"}
                 ]},
                {"id": "ch6-8", "name": "解题策略", "chapter": "ch6", "anchor": "#ch6-8",
                 "summary": "看到条件先翻译成不变量，再选工具；见 rank 想方程，见对称想正交。",
                 "children": [
                     {"id": "ch6-8-1", "name": "见什么想什么", "chapter": "ch6", "anchor": "#ch6-8",
                      "summary": "det、rank、Ax=0、Ax=b、实对称、二次型、参数、证明。"},
                     {"id": "ch6-8-2", "name": "综合题拆解", "chapter": "ch6", "anchor": "#ch6-8",
                      "summary": "读题 → 翻译 → 选工具 → 检查；先写思路框再落笔。"}
                 ]}
            ]
        },
        {
            "id": "ch7", "name": "题型与考前", "chapter": "ch7",
            "summary": "计算题标准动作、证明模板、25 条易错、三遍做题法与 7 天计划。",
            "anchor": "#ch7",
            "children": [
                {"id": "ch7-1", "name": "计算题型", "chapter": "ch7", "anchor": "#ch7-1",
                 "summary": "行列式、求逆、矩阵方程、含参方程组、基础解系、特征值、对角化、二次型、正定。",
                 "children": [
                     {"id": "ch7-1-1", "name": "标准动作", "chapter": "ch7", "anchor": "#ch7-1",
                      "summary": "先观察结构，再选工具；每类题都有固定流程与检查点。"},
                     {"id": "ch7-1-2", "name": "检查点", "chapter": "ch7", "anchor": "#ch7-1",
                      "summary": "交换次数、倍乘系数、展开符号、顺序、参数讨论。"}
                 ]},
                {"id": "ch7-2", "name": "证明模板", "chapter": "ch7", "anchor": "#ch7-2",
                 "summary": "无关、秩不等式、可对角化、正定四套模板。",
                 "children": [
                     {"id": "ch7-2-1", "name": "无关", "chapter": "ch7", "anchor": "#ch7-2",
                      "summary": "设组合为零，推出系数全零；或用可逆矩阵比较秩。"},
                     {"id": "ch7-2-2", "name": "秩不等式", "chapter": "ch7", "anchor": "#ch7-2",
                      "summary": "像空间给上界，零空间给上界，$E$ 给下界。"},
                     {"id": "ch7-2-3", "name": "可对角化", "chapter": "ch7", "anchor": "#ch7-2",
                      "summary": "数特征向量；验证几何重数之和为 $n$。"},
                     {"id": "ch7-2-4", "name": "正定", "chapter": "ch7", "anchor": "#ch7-2",
                      "summary": "定义、特征值、顺序主子式、合同 $E$ 四选一。"}
                 ]},
                {"id": "ch7-3", "name": "易错25条", "chapter": "ch7", "anchor": "#ch7-3",
                 "summary": "从 $|kA|$ 到半正定，逐条核对；每条都是阅卷常见失分点。",
                 "children": [
                     {"id": "ch7-3-1", "name": "行列式/矩阵", "chapter": "ch7", "anchor": "#ch7-3",
                      "summary": "$|kA|=k^n|A|$；$AB\\neq BA$；$(AB)^{-1}=B^{-1}A^{-1}$。"},
                     {"id": "ch7-3-2", "name": "方程/秩", "chapter": "ch7", "anchor": "#ch7-3",
                      "summary": "基础解系 $n-r$ 个；$r(A+B)$ 只有上界。"},
                     {"id": "ch7-3-3", "name": "特征/二次", "chapter": "ch7", "anchor": "#ch7-3",
                      "summary": "特征向量非零；正定要所有顺序主子式；交叉项除以 2。"}
                 ]},
                {"id": "ch7-4", "name": "考场策略", "chapter": "ch7", "anchor": "#ch7-4",
                 "summary": "三遍做题法：基础分 → 大题 → 检查；最后 10 分钟清单。",
                 "children": [
                     {"id": "ch7-4-1", "name": "三遍法", "chapter": "ch7", "anchor": "#ch7-4",
                      "summary": "40% 基础、40% 大题、20% 检查；卡壳 3 分钟先跳过。"},
                     {"id": "ch7-4-2", "name": "最后10分钟", "chapter": "ch7", "anchor": "#ch7-4",
                      "summary": "代回验算、符号、参数、顺序、条件。"}
                 ]},
                {"id": "ch7-5", "name": "7天计划", "chapter": "ch7", "anchor": "#ch7-5",
                 "summary": "每天 2–3 小时：五章各一天，第六天贯通，第七天模拟。",
                 "children": [
                     {"id": "ch7-5-1", "name": "Day1-5", "chapter": "ch7", "anchor": "#ch7-5",
                      "summary": "行列式、矩阵、方程组、特征值、二次型各一天。"},
                     {"id": "ch7-5-2", "name": "Day6-7", "chapter": "ch7", "anchor": "#ch7-5",
                      "summary": "贯通 + 错题；模拟 + 公式速查。"}
                 ]}
            ]
        }
    ]
}


# ---------------- 知识图谱 ----------------
# 节点：id, label, chapter, desc, anchor, size, x, y
# 布局采用“五章环绕 + 中心枢纽”的确定性坐标，避免每次打开位置漂移。
GRAPH_NODES = [
    # 中心枢纽
    {"id": "rank", "label": "秩 r(A)", "chapter": "core", "size": 22, "x": 700, "y": 430,
     "desc": "全书的枢纽：独立信息条数。决定相关性、解的自由度、特征子空间维数与二次型的秩。",
     "anchor": "#ch6-5"},
    {"id": "system", "label": "线性方程组", "chapter": "core", "size": 20, "x": 700, "y": 570,
     "desc": "核心问题：Ax=b 有没有解、有多少解、解的结构是什么。",
     "anchor": "#ch3-5"},

    # 第 1 章 行列式（左上）
    {"id": "det", "label": "行列式", "chapter": "ch1", "size": 17, "x": 250, "y": 220,
     "desc": "方阵的标量指纹：可逆性、体积缩放、特征值乘积。",
     "anchor": "#ch1"},
    {"id": "det-def", "label": "逆序数定义", "chapter": "ch1", "size": 10, "x": 120, "y": 120,
     "desc": "不同行不同列元素乘积的交替和；几何上是有向体积。",
     "anchor": "#ch1-1"},
    {"id": "det-prop", "label": "行列式性质", "chapter": "ch1", "size": 11, "x": 250, "y": 100,
     "desc": "转置不变、换行变号、倍乘提出、倍加不变；用于化三角形。",
     "anchor": "#ch1-2"},
    {"id": "cofactor", "label": "展开定理", "chapter": "ch1", "size": 11, "x": 390, "y": 135,
     "desc": "按行/列展开降阶；代数余子式 A_ij=(-1)^{i+j}M_ij。",
     "anchor": "#ch1-3"},
    {"id": "adjugate", "label": "伴随矩阵 A*", "chapter": "ch1", "size": 11, "x": 430, "y": 250,
     "desc": "AA*=|A|E；A^{-1}=A*/|A|；r(A*) 分三档。",
     "anchor": "#ch1-3"},
    {"id": "cramer", "label": "克拉默法则", "chapter": "ch1", "size": 10, "x": 120, "y": 310,
     "desc": "n 元 n 方程且 D≠0 时，x_j=D_j/D。",
     "anchor": "#ch1-5"},
    {"id": "vandermonde", "label": "范德蒙德", "chapter": "ch1", "size": 9, "x": 380, "y": 330,
     "desc": "∏(x_j-x_i)；特殊行列式的代表模型。",
     "anchor": "#ch1-4"},

    # 第 2 章 矩阵（右上）
    {"id": "matrix", "label": "矩阵", "chapter": "ch2", "size": 17, "x": 1150, "y": 190,
     "desc": "线性关系的表格语言；运算、逆、初等变换、分块。",
     "anchor": "#ch2"},
    {"id": "inverse", "label": "逆矩阵", "chapter": "ch2", "size": 12, "x": 1290, "y": 105,
     "desc": "A 可逆 ⇔ |A|≠0 ⇔ r(A)=n；A^{-1}=A*/|A|。",
     "anchor": "#ch2-2"},
    {"id": "elementary", "label": "初等变换", "chapter": "ch2", "size": 12, "x": 1070, "y": 80,
     "desc": "左行右列；统一求逆、求秩、解方程与等价标准形。",
     "anchor": "#ch2-3"},
    {"id": "matrix-rank", "label": "矩阵的秩", "chapter": "ch2", "size": 12, "x": 1310, "y": 250,
     "desc": "行秩=列秩；初等变换不变；秩不等式。",
     "anchor": "#ch2-5"},
    {"id": "block", "label": "分块矩阵", "chapter": "ch2", "size": 10, "x": 1180, "y": 325,
     "desc": "分块对角求逆/行列式/秩；秩可加。",
     "anchor": "#ch2-4"},
    {"id": "mat-equation", "label": "矩阵方程", "chapter": "ch2", "size": 9, "x": 1010, "y": 200,
     "desc": "AX=B 有解 ⇔ r(A)=r(A|B)；可逆时 X=A^{-1}B。",
     "anchor": "#ch2-6"},

    # 第 3 章 方程组（右下）
    {"id": "vectors", "label": "向量组", "chapter": "ch3", "size": 15, "x": 1150, "y": 760,
     "desc": "线性组合、等价、相关性、极大无关组。",
     "anchor": "#ch3"},
    {"id": "independence", "label": "线性相关", "chapter": "ch3", "size": 12, "x": 1290, "y": 650,
     "desc": "存在不全为零的系数使组合为零；等价于 r<s。",
     "anchor": "#ch3-2"},
    {"id": "max-independent", "label": "极大无关组", "chapter": "ch3", "size": 11, "x": 1010, "y": 640,
     "desc": "向量组的基；所含个数唯一，等于秩。",
     "anchor": "#ch3-3"},
    {"id": "homogeneous", "label": "齐次方程组", "chapter": "ch3", "size": 12, "x": 1330, "y": 790,
     "desc": "解空间维数 n-r；基础解系。",
     "anchor": "#ch3-4"},
    {"id": "nonhomogeneous", "label": "非齐次方程组", "chapter": "ch3", "size": 12, "x": 1090, "y": 900,
     "desc": "有解 ⇔ r(A)=r(A|b)；通解=特解+齐次通解。",
     "anchor": "#ch3-5"},
    {"id": "nullspace", "label": "解空间 N(A)", "chapter": "ch3", "size": 10, "x": 860, "y": 790,
     "desc": "Ax=0 的零空间；维数 n-r(A)；也是特征子空间的原型。",
     "anchor": "#ch3-6"},
    {"id": "vectorspace", "label": "向量空间", "chapter": "ch3", "size": 10, "x": 900, "y": 640,
     "desc": "基、维数、坐标、过渡矩阵；四个基本子空间。",
     "anchor": "#ch3-6"},

    # 第 4 章 特征值（左下）
    {"id": "eigen", "label": "特征值", "chapter": "ch4", "size": 17, "x": 250, "y": 720,
     "desc": "Av=λv；|λE-A|=0；和=迹，积=行列式。",
     "anchor": "#ch4"},
    {"id": "charpoly", "label": "特征多项式", "chapter": "ch4", "size": 11, "x": 110, "y": 620,
     "desc": "|λE-A|；根为特征值，重数为代数重数。",
     "anchor": "#ch4-1"},
    {"id": "geometric", "label": "几何重数", "chapter": "ch4", "size": 10, "x": 390, "y": 610,
     "desc": "n-r(A-λE)；总不超过代数重数。",
     "anchor": "#ch4-1"},
    {"id": "similar", "label": "相似矩阵", "chapter": "ch4", "size": 12, "x": 140, "y": 850,
     "desc": "P^{-1}AP；保持特征值、迹、行列式、秩。",
     "anchor": "#ch4-3"},
    {"id": "diagonalize", "label": "对角化", "chapter": "ch4", "size": 12, "x": 330, "y": 920,
     "desc": "n 个线性无关特征向量；各几何重数=代数重数。",
     "anchor": "#ch4-3"},
    {"id": "symmetric", "label": "实对称矩阵", "chapter": "ch4", "size": 13, "x": 470, "y": 760,
     "desc": "特征值实；不同特征值特征向量正交；可正交对角化。",
     "anchor": "#ch4-4"},
    {"id": "orthogonal", "label": "正交矩阵 Q", "chapter": "ch4", "size": 10, "x": 470, "y": 900,
     "desc": "Q^T Q=E；Q^{-1}=Q^T；列是标准正交组。",
     "anchor": "#ch4-4"},
    {"id": "gramschmidt", "label": "施密特正交化", "chapter": "ch4", "size": 9, "x": 150, "y": 980,
     "desc": "把同一特征值的特征向量正交化、单位化。",
     "anchor": "#ch4-4"},

    # 第 5 章 二次型（左下偏中）
    {"id": "quadratic", "label": "二次型", "chapter": "ch5", "size": 17, "x": 620, "y": 930,
     "desc": "f=x^T Ax；与实对称矩阵一一对应。",
     "anchor": "#ch5"},
    {"id": "qmatrix", "label": "对称矩阵", "chapter": "ch5", "size": 10, "x": 620, "y": 1070,
     "desc": "交叉项系数平分；二次型的矩阵必须对称。",
     "anchor": "#ch5-1"},
    {"id": "standard", "label": "标准形", "chapter": "ch5", "size": 11, "x": 780, "y": 960,
     "desc": "只含平方项；配方法或正交变换得到。",
     "anchor": "#ch5-2"},
    {"id": "congruence", "label": "合同", "chapter": "ch5", "size": 12, "x": 860, "y": 1060,
     "desc": "C^T AC；保持秩与正负惯性指数。",
     "anchor": "#ch5-2"},
    {"id": "inertia", "label": "惯性指数 (p,q)", "chapter": "ch5", "size": 11, "x": 760, "y": 1150,
     "desc": "正负平方项个数；p+q=r；合同分类的完全 invariant。",
     "anchor": "#ch5-3"},
    {"id": "positivedef", "label": "正定", "chapter": "ch5", "size": 13, "x": 980, "y": 1160,
     "desc": "对一切 x≠0，x^T Ax>0；特征值全正/顺序主子式全正。",
     "anchor": "#ch5-4"},
    {"id": "minors", "label": "顺序主子式", "chapter": "ch5", "size": 9, "x": 1120, "y": 1070,
     "desc": "从左上角取 1..n 阶；全正 ⇔ 正定。",
     "anchor": "#ch5-4"},
    {"id": "semidef", "label": "半正定", "chapter": "ch5", "size": 9, "x": 980, "y": 1010,
     "desc": "特征值全非负；所有主子式非负。",
     "anchor": "#ch5-4"},

    # 桥梁/关系节点
    {"id": "invertible", "label": "可逆性", "chapter": "bridge", "size": 14, "x": 520, "y": 430,
     "desc": "12 种等价刻画；连接行列式、秩、方程、特征值、伴随、正定。",
     "anchor": "#ch6-4"},
    {"id": "equivalence", "label": "矩阵等价", "chapter": "bridge", "size": 10, "x": 880, "y": 330,
     "desc": "PAQ=B；完全由秩决定。",
     "anchor": "#ch6-2"},
    {"id": "three-relations", "label": "等价/相似/合同", "chapter": "bridge", "size": 12, "x": 560, "y": 560,
     "desc": "三种变换、三种不变量；正交相似是交集。",
     "anchor": "#ch6-2"},
    {"id": "rank-nullity", "label": "秩-零化度", "chapter": "bridge", "size": 10, "x": 840, "y": 500,
     "desc": "dim Col + dim N = n；解空间维数的来源。",
     "anchor": "#ch3-6"},
    {"id": "spectral", "label": "谱定理", "chapter": "bridge", "size": 10, "x": 610, "y": 680,
     "desc": "实对称矩阵可正交对角化；二次型正交变换的理论基础。",
     "anchor": "#ch4-4"},
    {"id": "eigen-decomp", "label": "特征分解", "chapter": "bridge", "size": 10, "x": 420, "y": 1060,
     "desc": "A=PΛP^{-1}；把矩阵幂、矩阵函数变简单。",
     "anchor": "#ch4-3"},
]

# 边：source, target, type, label
# type: judge=判定, derive=推出, tool=工具, equiv=等价, apply=应用
GRAPH_EDGES = [
    # 第 1 章内部
    ("det", "det-def", "tool", "定义"),
    ("det", "det-prop", "tool", "计算"),
    ("det-prop", "cofactor", "derive", "降阶"),
    ("cofactor", "adjugate", "derive", "构造"),
    ("det", "adjugate", "derive", "|A|"),
    ("det", "cramer", "apply", "D≠0"),
    ("det-prop", "vandermonde", "tool", "模型"),
    ("det-def", "vandermonde", "tool", "特例"),
    # 第 2 章内部
    ("matrix", "inverse", "derive", "定义"),
    ("matrix", "elementary", "tool", "化简"),
    ("matrix", "matrix-rank", "tool", "度量"),
    ("matrix", "block", "tool", "拆分"),
    ("matrix", "mat-equation", "apply", "方程"),
    ("elementary", "inverse", "tool", "求逆"),
    ("elementary", "matrix-rank", "tool", "求秩"),
    ("inverse", "mat-equation", "tool", "A^{-1}"),
    # 第 3 章内部
    ("vectors", "independence", "derive", "判定"),
    ("vectors", "max-independent", "derive", "选基"),
    ("max-independent", "rank", "derive", "大小"),
    ("independence", "rank", "equiv", "r<s"),
    ("vectors", "homogeneous", "apply", "表示"),
    ("homogeneous", "nonhomogeneous", "derive", "通解"),
    ("homogeneous", "nullspace", "equiv", "解集"),
    ("vectors", "vectorspace", "derive", "抽象"),
    ("vectorspace", "nullspace", "apply", "子空间"),
    # 第 4 章内部
    ("eigen", "charpoly", "tool", "求值"),
    ("eigen", "geometric", "derive", "重数"),
    ("eigen", "similar", "apply", "不变量"),
    ("similar", "diagonalize", "apply", "特例"),
    ("geometric", "diagonalize", "judge", "重数"),
    ("eigen", "symmetric", "apply", "实对称"),
    ("symmetric", "orthogonal", "derive", "Q"),
    ("symmetric", "spectral", "equiv", "谱定理"),
    ("orthogonal", "gramschmidt", "tool", "正交化"),
    ("diagonalize", "eigen-decomp", "derive", "分解"),
    # 第 5 章内部
    ("quadratic", "qmatrix", "equiv", "矩阵"),
    ("quadratic", "standard", "tool", "化简"),
    ("standard", "congruence", "equiv", "C^TAC"),
    ("congruence", "inertia", "derive", "不变量"),
    ("quadratic", "positivedef", "apply", "判定"),
    ("positivedef", "minors", "judge", "Sylvester"),
    ("positivedef", "semidef", "derive", "放宽"),
    ("standard", "spectral", "tool", "正交"),
    # 跨章：核心
    ("det", "invertible", "judge", "|A|≠0"),
    ("matrix-rank", "rank", "equiv", "同一个数"),
    ("rank", "invertible", "judge", "r=n"),
    ("rank", "system", "tool", "自由度"),
    ("rank", "independence", "tool", "r<s"),
    ("rank", "nullspace", "derive", "n-r"),
    ("rank", "matrix-rank", "equiv", "行=列"),
    ("rank", "geometric", "derive", "n-r"),
    ("rank", "quadratic", "derive", "二次型秩"),
    ("system", "nonhomogeneous", "apply", "Ax=b"),
    ("system", "homogeneous", "apply", "Ax=0"),
    ("system", "cramer", "apply", "n×n"),
    ("inverse", "invertible", "equiv", "存在逆"),
    ("adjugate", "inverse", "tool", "A*/|A|"),
    ("adjugate", "rank", "derive", "三档秩"),
    ("eigen", "rank", "derive", "非零个数"),
    ("eigen", "det", "derive", "乘积"),
    ("eigen", "invertible", "judge", "无零特征值"),
    ("symmetric", "quadratic", "apply", "矩阵"),
    ("spectral", "standard", "tool", "正交化"),
    ("inertia", "positivedef", "judge", "p=n"),
    ("inertia", "congruence", "equiv", "分类"),
    ("congruence", "three-relations", "apply", "合同"),
    ("similar", "three-relations", "apply", "相似"),
    ("equivalence", "three-relations", "apply", "等价"),
    ("elementary", "equivalence", "tool", "行/列变换"),
    ("rank", "equivalence", "derive", "完全不变量"),
    ("three-relations", "invertible", "apply", "特例"),
    ("rank-nullity", "nullspace", "derive", "维数"),
    ("rank-nullity", "system", "apply", "解结构"),
    ("spectral", "orthogonal", "tool", "Q"),
    ("eigen-decomp", "diagonalize", "equiv", "可对角化"),
    ("diagonalize", "quadratic", "apply", "标准形"),
    ("gramschmidt", "spectral", "tool", "正交基"),
    ("matrix", "vectors", "apply", "列向量"),
    ("matrix", "rank", "equiv", "秩"),
    ("matrix", "eigen", "apply", "方阵"),
    ("det", "matrix", "apply", "方阵"),
    ("quadratic", "system", "apply", "正定"),
    ("positivedef", "invertible", "derive", "|A|>0"),
    ("semidef", "rank", "derive", "p+q=r"),
]