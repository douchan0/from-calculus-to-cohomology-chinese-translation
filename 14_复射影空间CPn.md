# 第 14 章 复射影空间 $\mathbb{CP}^n$（The Complex Projective Space $\mathbb{CP}^n$）

> **【导读】** $\mathbb{CP}^n$ 的点是 $\mathbb C^{n+1}$ 中的复直线。本章先描述它的坐标和 Hopf 纤维，再逐层计算上同调群。接着用庞加莱对偶确定乘法，最后给出代表各个偶次上同调类的 Fubini–Study 形式。

## 14.1 复射影空间与它的图册

$\mathbb{C}^{n+1}$ 的一维复子空间之集记作 $\mathbb{CP}^n$，称为**复 $n$ 维射影空间**（complex projective $n$-dimensional space）。

对 $\mathbf{z}=(z_0,z_1,\ldots,z_n)\in\mathbb{C}^{n+1}\setminus\{0\}$，记 $\pi(\mathbf{z})=[z_0,z_1,\ldots,z_n]$ 为 $\mathbf{z}$ 张成的「点」$\mathbb{C}\mathbf{z}\in\mathbb{CP}^n$。我们给 $\mathbb{CP}^n$ 配上关于 $\pi$ 的**商拓扑**：$U\subseteq\mathbb{CP}^n$ 开，当且仅当 $\pi^{-1}(U)\subseteq\mathbb{C}^{n+1}\setminus\{0\}$ 开。特别地，$\mathbb{CP}^n$ 有开子集
$$
U_j=\{[z_0,\ldots,z_n]\in\mathbb{CP}^n\mid z_j\neq0\},
$$
以及同胚 $h_j:U_j\to\mathbb{C}^n$，
$$
h_j([z_0,\ldots,z_n])=\Bigl(\frac{z_0}{z_j},\ldots,\widehat{\frac{z_j}{z_j}},\ldots,\frac{z_n}{z_j}\Bigr) \qquad (1)
$$
（戴帽子的那一项表示略去），其逆为
$$
h_j^{-1}(w_1,\ldots,w_n)=[w_1,\ldots,1,\ldots,w_n]. \qquad (2)
$$
转移函数 $h_k\circ h_j^{-1}$ 的坐标函数形如 $w_l/w_m$ 或 $1/w_m$。图册 $\mathcal{H}=\{(U_j,h_j)\}$ 给 $\mathbb{CP}^n$ 配上**复（解析、全纯）流形**的结构，因为转移函数是全纯的。不过下文我们主要使用它底层的**光滑流形**结构，即把 $\mathcal{H}$ 解释成 $C^\infty$-图册（只需把 $\mathbb{C}^n$ 与 $\mathbb{R}^{2n}$ 等同）。

> **【直观】** $\mathbb{CP}^n$ 的点就是 $\mathbb{C}^{n+1}$ 中**过原点的一条复直线**。$(z_0,\ldots,z_n)$ 是这条直线上一个非零向量，叫它的**齐次坐标**；两个非零向量给出同一个点，当且仅当它们相差一个非零复因子：$[z]=[z']$ 当且仅当存在 $\lambda\in\mathbb{C}^*$ 使 $z'=\lambda z$。
>
> 最熟悉的例子是 $\mathbb{CP}^1$：复直线之集 = 黎曼球面。$[z_0,z_1]$ 中若 $z_0\neq0$，可以把它写成 $[1,z_1/z_0]\in\mathbb{C}$；若 $z_0=0$，只剩 $[0,1]$ 一个点，就是「无穷远点」$\infty$。于是
> $$
> \mathbb{CP}^1=\mathbb{C}\cup\{\infty\},
> $$
> 这正是例 14.1 要严格化的东西。
>
> **【为什么】为什么要用商拓扑、而不干脆用「$\mathbb{C}^{n+1}\setminus\{0\}$ 的球面除以 $S^1$」？** 两种说法等价（$S^{2n+1}/S^1$ 与 $\mathbb{CP}^n$ 同胚），但**用途不同**：商拓扑的优点是它直接来自线性代数（子空间之集），可以立刻用来证明 $U_j$ 覆盖、$h_j$ 同胚；球面商的好处是它自带紧性与度量，可以立刻用来证明 $\mathbb{CP}^n$ 紧（$S^{2n+1}$ 紧，连续像紧）以及做积分（Hopf 纤维化）。
>
> 作者选择商拓扑作为定义、把球面商作为**恒等式**（$\mathbb{CP}^n=S^{2n+1}/S^1$，见 (6) 之后）留在手边，正是为了让两条路都通。
>
> **【推导】把 (1)(2) 的合法性一点点验完。**
>
> **第一步：$U_j$ 是开集。** 因为
> $$
> \pi^{-1}(U_j)=\{z\in\mathbb{C}^{n+1}\setminus\{0\}\mid z_j\neq0\}
> $$
> 是 $\mathbb{C}^{n+1}\setminus\{0\}$ 中的开集（$z\mapsto z_j$ 连续，$\{0\}$ 闭）✓。
>
> **第二步：$h_j$ 良定义。** 若 $z'=\lambda z$（$\lambda\neq0$），则 $z'_l/z'_j=(\lambda z_l)/(\lambda z_j)=z_l/z_j$ ✓，所以 $h_j([z])$ 只依赖点 $[z]$，不依赖代表元。
>
> **第三步：$h_j$ 连续。** 由商拓扑的泛性质：$h_j\circ\pi$ 在 $\pi^{-1}(U_j)$ 上由连续函数 $z\mapsto(z_l/z_j)_{l\neq j}$ 给出，故连续；商拓扑下「$h_j\circ\pi$ 连续」等价于「$h_j$ 连续」✓。
>
> **第四步：$h_j^{-1}$ 连续、且与 $h_j$ 互逆。** 对 $w=(w_1,\ldots,w_n)\in\mathbb{C}^n$，令 $\tilde w=(w_1,\ldots,1,\ldots,w_n)$（第 $j$ 个位置填 $1$，其余按顺序填 $w_l$）。则 $h_j([\tilde w])=w$ ✓；反之对 $[z]\in U_j$，$h_j^{-1}(h_j([z]))=[z_0/z_j,\ldots,1,\ldots,z_n/z_j]=[z]$（把 $(z_0,\ldots,z_n)$ 除以 $z_j$）✓。$h_j^{-1}$ 连续：$w\mapsto\tilde w\mapsto[\tilde w]$，而后者是连续映射 $q:\mathbb{C}^{n+1}\setminus\{0\}\to\mathbb{CP}^n$ 与连续映射 $w\mapsto\tilde w$ 的复合（$q$ 连续是商拓扑的定义）✓。
>
> **第五步：转移函数。** 设 $[z]\in U_j\cap U_k$（即 $z_jz_k\neq0$）。记 $w=h_j([z])\in\mathbb{C}^n$，其第 $l$ 个坐标（$l\neq j$）为 $w_l=z_l/z_j$。则 $h_k([z])$ 的第 $l$ 个坐标（$l\neq k$）为
> $$
> \frac{z_l}{z_k}=
> \begin{cases}
> \dfrac{z_l/z_j}{z_k/z_j}=\dfrac{w_l}{w_k}, & l\neq j,\\[8pt]
> \dfrac{z_j/z_j}{z_k/z_j}=\dfrac{1}{w_k}, & l=j .
> \end{cases}
> $$
> 这正是原文所说的「形如 $w_l/w_m$ 或 $1/w_m$」✓。特别地，$w_k$ 是 $w$ 的坐标，故转移函数在 $U_j\cap U_k$ 的像上是全纯的（分母 $w_k\neq0$）✓。
>
> **第六步：为什么这给出复流形。** 复流形的定义要求转移函数全纯。上面算出 $h_k\circ h_j^{-1}$ 的每个分量都是 $w$ 的有理函数且分母非零，故全纯 ✓。至于「$2n$ 维实流形」，只需把每个 $\mathbb{C}^n$ 通过 $z\mapsto(\operatorname{Re}z,\operatorname{Im}z)$ 换成 $\mathbb{R}^{2n}$，全纯转移函数当然光滑 ✓。

> **【推导】三个「显然」的拓扑事实，其实都要证。**
>
> **（a）$\pi$ 是开映射。** 设 $W\subseteq\mathbb{C}^{n+1}\setminus\{0\}$ 开。要证 $\pi(W)$ 开，即 $\pi^{-1}(\pi(W))$ 开。而
> $$
> \pi^{-1}\bigl(\pi(W)\bigr)=\bigcup_{\lambda\in\mathbb{C}^*}\lambda W
> $$
> 是开集之并（每个 $\lambda W$ 是 $W$ 的伸缩，开）✓。这条性质说明商拓扑不太「病态」：$\mathbb{CP}^n$ 的开集正是「$\mathbb{C}^{n+1}\setminus\{0\}$ 中饱和开集」的像。
>
> **（b）$\mathbb{CP}^n$ 紧。** $\pi$ 限制在单位球面 $S^{2n+1}$ 上仍为满射（每个点都可单位化），而 $S^{2n+1}$ 紧、连续像紧，故 $\mathbb{CP}^n$ 紧 ✓。于是 $\mathbb{CP}^n$ 是紧致 $2n$ 维流形——这解释了为什么第 13 章的 Poincaré 对偶可以直接用（紧致可定向）。
>
> **（c）$\pi|_{S^{2n+1}}$ 是商映射。** 射影空间是 Hausdorff 的：映射 $[z]\mapsto zz^*/\|z\|^2$ 连续并以投影矩阵唯一标记每条复直线，可取矩阵空间中的不交开邻域分离不同的点。紧空间到 Hausdorff 空间的连续满射是商映射（它把闭集送到紧集、紧集在 Hausdorff 中闭）✓。于是「$S^{2n+1}$ 上的连续函数下降为 $\mathbb{CP}^n$ 上的连续函数」当且仅当它在 $S^1$-作用下不变——这条判据在 14.5 节与第 15 章都会反复用到。

> **【易错点】** 这套标准图册的 $n+1$ 张卡缺一不可。去掉 $U_j$，齐次坐标只有第 $j$ 个分量非零的点就不会被覆盖。
>
> 还有一个常见的误解：**别把 $U_j$ 想成「$\mathbb{CP}^n$ 的 $n+1$ 个互不相交的片」**。它们大量重叠（$U_j\cap U_k\cong\mathbb{C}^n\setminus\{z_k=0\}$ 是「$\mathbb{C}^n$ 挖掉一个超平面」），重叠处的粘合数据正是转移函数，也正是「丛」的概念（第 15 章）的来源。
> **【例子】** 三个具体计算，建议动手写一遍。
> 1. **$\mathbb{CP}^1$ 的两个坐标卡**：$U_0=\{z_0\neq0\}$、$U_1=\{z_1\neq0\}$，$h_0([z_0,z_1])=z_1/z_0$、$h_1([z_0,z_1])=z_0/z_1$。转移函数为 $h_1\circ h_0^{-1}(w)=1/w$（$w\neq0$）。这正是例 14.1 中「$\overline{\psi_+}$ 与 $\psi_-$ 之间的反演」。
> 2. **$\mathbb{CP}^2$ 的坐标**：$[z_0,z_1,z_2]$，在 $U_0$ 中写成 $[1,w_1,w_2]$，$w_1=z_1/z_0$、$w_2=z_2/z_0$。$z_0=0$ 的点集 $\{[0,z_1,z_2]\}$ 同胚于 $\mathbb{CP}^1$，称为**无穷远超平面**（hyperplane at infinity）。一般地 $\mathbb{CP}^n\setminus U_j\cong\mathbb{CP}^{n-1}$——这就是定理 14.2 归纳证明的几何基础。
> 3. **$n=0$ 的退化情形**：$\mathbb{CP}^0$ 是单点（$\mathbb{C}^1$ 只有一条复直线），$H^*(\mathbb{CP}^0)=\mathbb{R}$。归纳证明的起点也可以从这里看。

> **【常见困惑】$\mathbb{CP}^n$ 到底是「复 $n$ 维」还是「实 $2n$ 维」？** 两者都对，取决于你在哪个范畴里说话。作为复流形，它是 $n$ 维的（坐标卡取值在 $\mathbb{C}^n$，转移函数全纯）；作为实光滑流形，它是 $2n$ 维的（把 $\mathbb{C}^n$ 看成 $\mathbb{R}^{2n}$）。本章的定理 14.2 算的是**实** de Rham 上同调，上同调的次数按实维数计算。
>
> 复维数 $n$ 意味着实维数 $2n$。本例的上同调集中在偶数次，来自定理 14.2 的计算。对复向量丛，复秩 $k$ 对应实秩 $2k$。
> **【补充】**（超出原书范围）**胞腔分解：把 $\mathbb{CP}^n$ 看成「一层层贴上去」的空间。** 由 $U_n=\mathbb{CP}^n\setminus\mathbb{CP}^{n-1}\cong\mathbb{C}^n\cong\mathbb{R}^{2n}$，可以把 $\mathbb{CP}^n$ 写成
> $$
> \mathbb{CP}^n=\mathbb{CP}^{n-1}\cup e^{2n},
> $$
> 其中 $e^{2n}$ 是一个开的 $2n$ 胞腔（就是 $U_n$），贴附映射是 Hopf 映射 $S^{2n-1}\to\mathbb{CP}^{n-1}$：显式特征映射是 $u\mapsto[u_1:\cdots:u_n:\sqrt{1-\|u\|^2}]$，其中 $\|u\|\le1$。归纳下去：
> $$
> \mathbb{CP}^n=e^0\cup e^2\cup e^4\cup\cdots\cup e^{2n},
> $$
> **每个偶数维恰好一个胞腔，奇数维一个也没有。** 这是 $\mathbb{CP}^n$ 最经济的描述，它立刻给出三件事：
> - 胞腔链复形只在偶数维有 $\mathbb{Z}$，边界映射必为零（相邻维数差 $1$ 的胞腔不存在），故
>   $$
>   H_k(\mathbb{CP}^n;\mathbb{Z})=\begin{cases}\mathbb{Z}, & k=0,2,\ldots,2n,\\ 0, & \text{else},\end{cases}
>   $$
>   与定理 14.2 完全一致（取实系数并对偶后，与 de Rham 上同调一致）；
> - Euler 示性数 = 胞腔数 = $n+1$ ✓；
> - $\mathbb{CP}^n/\mathbb{CP}^{n-1}\cong S^{2n}$，这正是定理 14.2 证明中「补集是 $\mathbb{R}^{2n}$」的球面版本。
>
> 这条分解在第 20 章会升级为「格拉斯曼流形的 Schubert 胞腔分解」：$\mathbb{G}(k,n)$ 的胞腔由「坐标序号」编号，而 $\mathbb{CP}^n$ 只是 $k=1$ 的特例（胞腔由 $0,2,\ldots,2n$ 编号）。
> **【易错点】** 三点：
> 1. **$[z]$ 的「长度」没有意义，只有「方向」有意义。** 齐次坐标可以任意乘 $\lambda\in\mathbb{C}^*$；写 $[z]$ 时绝不能假定 $\|z\|=1$，除非明确说明（例 14.1 与引理 14.4 会临时这样做）。
> 2. **$h_j$ 的分量个数是 $n$，不是 $n+1$。** 第 $j$ 个分量被「归一化」成 $1$ 而略去，所以 $h_j$ 的像在 $\mathbb{C}^n$ 里，编号需要小心（通常按 $0,\ldots,\hat j,\ldots,n$ 排列）。
> 3. **$z_j=0$ 的点不属于 $U_j$**，但每个点至少属于一个 $U_j$（因为 $z\neq0$）。$U_j$ 覆盖 $\mathbb{CP}^n$ 这件事是「齐次坐标至少有一个非零分量」的直接翻译。

> **【推导】齐性空间：把「作用传递」证出来。** 设 $[v],[w]\in\mathbb{CP}^n$ 是两个点，取单位代表元 $v,w\in S^{2n+1}$。把它们分别补成 $\mathbb{C}^{n+1}$ 的标准正交基 $\{v,v_2,\ldots,v_{n+1}\}$ 与 $\{w,w_2,\ldots,w_{n+1}\}$，则存在唯一的酉变换 $U$ 使 $Uv=w$、$Uv_j=w_j$。于是 $U$ 把复直线 $\mathbb{C}v$ 送到 $\mathbb{C}w$，即 $U\cdot[v]=[w]$，作用传递 ✓。稳定子
> $$
> \mathrm{Stab}([e_0])=\{U\in U(n+1)\mid Ue_0=\lambda e_0,\ |\lambda|=1\}\cong U(n)\times U(1),
> $$
> 维数为 $n^2+1$；而 $\dim U(n+1)=(n+1)^2$，故轨道维数
> $$
> (n+1)^2-(n^2+1)=2n=\dim_{\mathbb{R}}\mathbb{CP}^n
> $$
> ✓。这一步「数维数」的论证非常有用：它同时验证了「传递性」「稳定子」与「维数」三者相容，是第 20 章计算格拉斯曼流形维数的模板（那里把 $U(n)\times U(1)$ 换成 $U(k)\times U(n-k)$，得 $\dim_{\mathbb{R}}\mathbb{G}(k,n)=2k(n-k)$）。
因此 $\mathbb{CP}^n\cong U(n+1)/(U(1)\times U(n))$，稳定子中的两个因子分别作用于一条复直线及其正交补。

## 14.2 黎曼球面与 Hopf 纤维化

**例 14.1**（黎曼球面与 Hopf 纤维化）　由于 $\mathbb{C}\times\mathbb{R}$ 可与 $\mathbb{R}^3$ 等同，单位球面 $S^2$ 可写成
$$
S^2=\{(z,t)\in\mathbb{C}\times\mathbb{R}\mid |z|^2+t^2=1\},
$$
其北极 $p_+=(0,1)$、南极 $p_-=(0,-1)$。赤道平面 $\mathbb{C}\times\{0\}$ 与 $\mathbb{C}$ 等同。**球极投影**（stereographic projection）$\psi_\pm:S^2\setminus\{p_\pm\}\to\mathbb{C}$ 把 $p$ 映到「过 $p_\pm$ 与 $p$ 的直线」与赤道平面的交点。直接计算给出，对 $(z,t)\in S^2\setminus\{p_\pm\}$，
$$
\psi_+(z,t)=\frac{z}{1-t},\qquad \psi_-(z,t)=\frac{z}{1+t}.
$$
$\psi_\pm$ 是微分同胚，其逆为
$$
\psi_\pm^{-1}(w)=\Bigl(\frac{2w}{1+|w|^2},\ \pm\frac{|w|^2-1}{|w|^2+1}\Bigr).
$$
转移函数 $\psi_-\circ\psi_+^{-1}:\mathbb{C}\setminus\{0\}\to\mathbb{C}\setminus\{0\}$ 容易算出为
$$
\psi_-\circ\psi_+^{-1}(w)=(\overline{w})^{-1}.
$$
若按通常方式给 $\mathbb{C}$ 定向、并把 $S^2$ 看作 $D^3$ 的边界（带 $\mathbb{R}^3$ 的标准定向），则 $\psi_-$ 保定向、$\psi_+$ 反定向（在极点处检查！）。这启发我们把 $\psi_+$ 换成它的共轭 $\overline{\psi_+}:S^2\setminus\{p_+\}\to\mathbb{C}$。于是 $\overline{\psi_+}$ 与 $\psi_-$ 之间的转移函数是 $\mathbb{C}$ 的乘法群中的反演，故由 $\overline{\psi_+}$ 与 $\psi_-$ 组成的 $S^2$ 上的图册给 $S^2$ 配上**一维复流形**（黎曼曲面）的结构。

经典的 **Hopf 映射** $\eta:S^3\to S^2$ 由
$$
\eta(z_0,z_1)=(2\overline{z_0}z_1,\ |z_0|^2-|z_1|^2) \qquad (3)
$$
给出。Hopf 发现（1931 年）$\eta$ 不同伦于常值映射。

例 14.1 的黎曼曲面与 $\mathbb{CP}^1$ 全纯等价。事实上，由 (2)，复合
$$
S^2\setminus\{p_-\}\xrightarrow{\ \psi_-\ }\mathbb{C}\to\mathbb{CP}^1,\qquad
S^2\setminus\{p_+\}\xrightarrow{\ \overline{\psi_+}\ }\mathbb{C}\to\mathbb{CP}^1
$$
给出
$$
h_0^{-1}\circ\psi_-(z,t)=[1,z/(1+t)],\qquad h_1^{-1}\circ\overline{\psi_+}(z,t)=[\overline{z}/(1-t),1].
$$
当 $t\in(-1,1)$ 时这两个表达式一致，于是我们可以定义同胚
$$
\Psi:S^2\to\mathbb{CP}^1;\qquad
\Psi(z,t)=\begin{cases}[1+t,\,z], & (z,t)\neq(0,-1),\\[2pt] [\overline{z},\,1-t], & (z,t)\neq(0,1).\end{cases} \qquad (4)
$$
事实上 $\Psi$ 全纯且逆全纯。复射影直线 $\mathbb{CP}^1$ 常通过「$[z_0,z_1]\leftrightarrow z_0^{-1}z_1$，并把 $\infty$ 配给 $z_0=0$」与 $\mathbb{C}\cup\{\infty\}$ 等同。在这个等同下，$\Psi:S^2\to\mathbb{C}\cup\{\infty\}$ 就是从南极 $p_-$ 出发的球极投影 $\psi_-$，并把 $p_-$ 映为 $\infty$。

可以把 Hopf 纤维化推广为映射
$$
\pi:S^{2n+1}\to\mathbb{CP}^n;\qquad \pi(z_0,\ldots,z_n)=[z_0,\ldots,z_n]. \qquad (5)
$$
它的纤维 $\pi^{-1}(p)$ 是复直线 $p\in\mathbb{CP}^n$ 中的单位圆。$n=1$ 时它就是例 14.1 的 Hopf 纤维化。事实上，用 (3)、(4) 的记号，
$$
\Psi^{-1}([z_0,z_1])
=\left(\frac{2\overline{z_0}z_1}{|z_0|^2+|z_1|^2},\frac{|z_0|^2-|z_1|^2}{|z_0|^2+|z_1|^2}\right)
$$
当 $z_0\ne0$ 时把 $z_1/z_0$ 代入 $\psi_-^{-1}$ 即得该式；$z_0=0$ 时得到南极。在单位球面上，分母等于 $1$，所以 $\Psi\circ\eta=\pi$。

单位圆 $S^1\subseteq\mathbb{C}$ 通过逐坐标乘法作用在球面 $S^{2n+1}\subseteq\mathbb{C}^{n+1}$ 上：
$$
S^1\times S^{2n+1}\to S^{2n+1};\qquad (\lambda,\mathbf{z})\mapsto\lambda\mathbf{z}. \qquad (6)
$$
这个作用是**自由**的，且其轨道之集正是 $\mathbb{CP}^n$，即轨道空间 $S^{2n+1}/S^1$ 同胚于 $\mathbb{CP}^n$。

> **【直观】** $\eta$ 的纤维是同一条复直线上所有单位向量。将 $z_0,z_1$ 同乘 $\lambda\in S^1$，$\overline{z_0}z_1$ 和两个模平方都不变，所以 $\eta$ 在每根纤维上为常数。又有
> $$
> |2\overline{z_0}z_1|^2+\bigl(|z_0|^2-|z_1|^2\bigr)^2=(|z_0|^2+|z_1|^2)^2,
> $$
> 因此单位球面被映到 $S^2$。

> **【推导】把例 14.1 的每个公式算出来。**
>
> **第一步：球极投影。** 从北极 $p_+=(0,1)$ 出发、过 $p=(z,t)$ 的直线参数化为 $p_+ + s(p-p_+)=(sz,\ 1+s(t-1))$。令最后一个坐标为 $0$：$1+s(t-1)=0\Rightarrow s=1/(1-t)$。于是交点（即 $\psi_+(z,t)$）为
> $$
> \frac{z}{1-t}.
> $$
> 同理，从南极 $p_-=(0,-1)$ 出发：$p_-+s(p-p_-)=(sz,-1+s(t+1))$，令最后一坐标为 $0$ 得 $s=1/(1+t)$，故 $\psi_-(z,t)=z/(1+t)$ ✓。
>
> **第二步：逆映射。** 给定 $w\in\mathbb{C}$，要求 $(z,t)\in S^2$ 使 $z/(1-t)=w$，即 $z=w(1-t)$。代入 $|z|^2+t^2=1$：
> $$
> |w|^2(1-t)^2+t^2=1 .
> $$
> 这是关于 $t$ 的二次方程，整理得 $(1+|w|^2)t^2-2|w|^2t+(|w|^2-1)=0$，其根为
> $$
> t=\frac{|w|^2\pm1}{|w|^2+1}.
> $$
> 取「$-$」号得 $t=(|w|^2-1)/(|w|^2+1)$，此时 $1-t=2/(|w|^2+1)$，故 $z=2w/(1+|w|^2)$，即 $\psi_+^{-1}(w)=\bigl(2w/(1+|w|^2),\ (|w|^2-1)/(|w|^2+1)\bigr)$ ✓（对应 (4) 中「$+$」号那一支）。对 $\psi_-$ 同理，得 $\psi_-^{-1}(w)=\bigl(2w/(1+|w|^2),\ (1-|w|^2)/(|w|^2+1)\bigr)$，与原文的 $\pm$ 号写法一致 ✓。
>
> **第三步：转移函数。** 在 $\mathbb{C}\setminus\{0\}$ 上，$\psi_-\circ\psi_+^{-1}(w)$：由 $\psi_+^{-1}(w)$ 算出 $z=2w/(1+|w|^2)$，$t=(|w|^2-1)/(|w|^2+1)$，则
> $$
> 1+t=\frac{2|w|^2}{|w|^2+1},
> $$
> 故
> $$
> \psi_-\bigl(\psi_+^{-1}(w)\bigr)=\frac{z}{1+t}=\frac{2w/(1+|w|^2)}{2|w|^2/(1+|w|^2)}=\frac{w}{|w|^2}=\frac{1}{\overline{w}} .
> $$
> ✓ 这就是「$(\overline w)^{-1}$」。
>
> **第四步：为什么 $\psi_-$ 保定向、$\psi_+$ 反定向。** 只需在 $w=0$ 附近比较。由逆映射公式，
> $$
> \psi_+^{-1}(w)=\Bigl(\frac{2w}{1+|w|^2},\ \frac{|w|^2-1}{|w|^2+1}\Bigr),\qquad
> \psi_-^{-1}(w)=\Bigl(\frac{2w}{1+|w|^2},\ \frac{1-|w|^2}{|w|^2+1}\Bigr),
> $$
> 写 $w=u+\mathrm{i}v$。在 $w=0$ 处，$\psi_+^{-1}(0)=(0,-1)=p_-$ 是南极，$\psi_-^{-1}(0)=(0,1)=p_+$ 是北极；两处的切向量 $\partial_u,\partial_v$ 都是 $(2,0,0)$ 与 $(0,2,0)$，其叉积为 $(0,0,4)$。南极处的外法向是 $(0,0,-1)$，北极处是 $(0,0,1)$。于是 $\psi_+^{-1}$ 把标准定向送到**反**定向，$\psi_-^{-1}$ 送到**正**定向——即 $\psi_+$ 反定向、$\psi_-$ 保定向 ✓。
>
> 这条「一个保、一个反」正是复流形图册所需要的。取图册为 $\{\psi_-,\ \overline{\psi_+}\}$（第二张卡是「球极投影再取共轭」）。两张卡之间的转移函数是
> $$
> \psi_-\circ(\overline{\psi_+})^{-1}(w)=\psi_-\circ\psi_+^{-1}(\overline w)=\overline{(\overline w)}^{-1}=\frac1w,
> $$
> 其中第一个等号用了「$\overline{\psi_+}$ 的逆先对 $w$ 取共轭，再应用 $\psi_+^{-1}$」这一事实，第二个等号用了第三步算出的 $\psi_-\circ\psi_+^{-1}(\zeta)=(\overline\zeta)^{-1}$。**$w\mapsto1/w$ 在 $\mathbb{C}^*$ 上全纯**，故这组卡给出 $S^2$ 的复结构 ✓。（若用 $\psi_+$ 而不是 $\overline{\psi_+}$，转移函数就是 $(\overline w)^{-1}$，关于 $w$ 不解析，不成其为复图册——这正是原文要「换掉 $\psi_+$」的原因。）
>
> **第五步：验证 (4) 良定义。** 在 $t\in(-1,1)$（两个公式都适用）时，$[1+t,z]=[\overline z,1-t]$ 当且仅当 $(1+t)(1-t)=z\overline z$，即 $1-t^2=|z|^2$ ✓（这是 $S^2$ 的方程）。而在 $t=-1$ 时只能用第二式（$[0,2]=[0,1]=\infty$），在 $t=1$ 时只能用第一式（$[2,0]=[1,0]$）✓。连续性在 $t\to\pm1$ 处由 $z\to0$ 保证。
>
> **【常见困惑】$\mathbb{CP}^1=S^2$，那 $\mathbb{CP}^2$ 是不是 $S^4$？** 不是，而且差得很远。$\mathbb{CP}^1$ 与 $S^2$ 同胚已由式 (4) 给出。但 $\mathbb{CP}^2$ 与 $S^4$ 连**同伦等价**都不是：
> $\mathbb{CP}^2$ 在 $0,2,4$ 次各有一个 $\mathbb{R}$，而 $S^4$ 只在 $0,4$ 次各有一个 $\mathbb{R}$。
> 二者 Betti 数不同（$b_2=1$ vs $b_2=0$），故不同伦等价。
>

> **第六步：$\Psi\circ\eta=\pi$。** 由 (3) 与 $\Psi^{-1}$ 的公式（原文已算）：
> $$
> \Psi^{-1}([z_0,z_1])=(2\overline{z_0}z_1,\ |z_0|^2-|z_1|^2)=\eta(z_0,z_1),
> $$
> 即 $\Psi\circ\eta=\pi$ ✓（在 $\|z\|=1$ 时）。
>
> **第七步：纤维是圆。** $\pi^{-1}([z])=\{w\in S^{2n+1}\mid[w]=[z]\}=\{\lambda z\mid\lambda\in\mathbb{C},|\lambda|=1\}$ ✓——一个圆。$S^1$ 作用自由：$\lambda z=z$ 且 $z\neq0$ ⇒ $\lambda=1$ ✓。轨道空间 = $\mathbb{CP}^n$：两个单位向量给出同一点当且仅当相差一个单位复数 ✓。

> **【例子】** 两个值得记住的具体现象：
> 1. **Hopf 链环**。取 $\mathbb{CP}^1=S^2$ 上两个不同的点，例如 $[1,0]$ 与 $[0,1]$，则 $\pi^{-1}([1,0])=\{(z_0,0):|z_0|=1\}$ 与 $\pi^{-1}([0,1])=\{(0,z_1):|z_1|=1\}$ 是 $S^3\subseteq\mathbb{C}^2$ 中的两个圆。它们是**互补**的：第一个圆在 $z_1=0$ 的平面里，第二个在 $z_0=0$ 的平面里，并且互相链接（环绕数 $1$）。这是「Hopf 纤维化非平凡」最直观的证据。
> 2. **$\mathbb{CP}^1$ 上的圆**。在 $S^2$ 上取一个纬圆（即 $-1<t<1$ 为常数），它在 $\pi$ 下的原像是一个环面 $S^1\times S^1$。$S^3$ 恰是「两个实心环面沿边界粘起来」，而 Hopf 纤维化把这个粘合显示成一个环面族。
>
> **【推导】球极投影与圆。** 球极投影的逆式中，三个球面坐标的公分母为 $1+u^2+v^2$。将逆式代入圆所在平面的线性方程，再乘这个公分母，得到 $a(u^2+v^2)+bu+cv+d=0$。若平面含投影极点，则 $a=0$，球面圆去掉极点后成为直线。其余情形配方得到圆。
>
> 对我们更有用的是它的**度量**含义：球极投影的逆映射把球面的圆度量拉回成
> $$
> \frac{4}{(1+|w|^2)^2}\,(\mathrm{d}u^2+\mathrm{d}v^2),
> $$
> 即 Fubini–Study 度量的 $4$ 倍（对照 14.5 节的 (12) 式：$\omega=\mathrm{d}u\wedge\mathrm{d}v/(1+|w|^2)^2$）。**这个「$4$」正是例 14.10 中 $\Psi^*\omega=\tfrac14\mathrm{vol}$ 的来源**——同一个常数，从两个方向算出来。
> **【易错点】** 四点：
> 1. **$\pi$ 的定义域是 $S^{2n+1}$，不是 $\mathbb{C}^{n+1}\setminus\{0\}$。** 若写成 $\mathbb{C}^{n+1}\setminus\{0\}\to\mathbb{CP}^n$，纤维是 $\mathbb{C}^*$（不是圆），得到的丛是「$\mathbb{C}^*$-主丛」；单位化之后纤维才是 $S^1$，才有 Hopf 纤维化。
> 2. **$\eta$ 的像确实在 $S^2$ 里**，但 $\eta$ 的定义域是 $S^3$（不是 $\mathbb{C}^2$）。若把 $\eta$ 看作 $\mathbb{C}^2\to\mathbb{R}^3$，则它把 $\|z\|\neq1$ 的点送到半径 $\|z\|^2$ 的球面上，并不是 $S^2$。
> 3. **$\Psi$ 的分段定义中，$t=1$ 与 $t=-1$ 处要分别用不同的公式**，不要以为一个公式能覆盖整个 $S^2$。
> 4. 不同伦于常值与无截面是两个结论。下文用映射锥解释前者，用上同调中的拉回复合排除截面。

> **【常见困惑】上同调看不出 Hopf 映射不平凡，那什么能看出来？** 这个问题很关键，因为它划出了「上同调」的能力边界。任何映射 $f:S^3\to S^2$ 诱导的 $f^*:H^2(S^2)\to H^2(S^3)$ 都是零映射（靶空间为零），$H^3$ 上也没有信息（$H^3(S^2)=0$）。所以**仅看上同调群与诱导映射，$\eta$ 与常值映射完全无法区分**。
>
> 能区分它们的是**上同调环**：把 $\eta$ 的映射锥（mapping cone）$C_\eta=S^2\cup_\eta D^4$ 算出来，有
> $$
> H^2(C_\eta)=\mathbb{R}\langle x\rangle,\qquad H^4(C_\eta)=\mathbb{R}\langle y\rangle,
> $$
> 而杯积满足
> $$
> x^2=H(\eta)\,y,\qquad H(\eta)=\pm1\neq0 .
> $$
> 这个整数 $H(\eta)$ 叫 **Hopf 不变量**。**「$x^2\neq0$」是一条环结构的信息，不是群的信息**——这与本章的主题（$\mathbb{CP}^n$ 的环结构）完全同源。换句话说：Hopf 映射的不平凡性，恰恰需要「乘法」才能看见。这也是为什么第 20 章之后我们要花大力气算上同调**环**，而不只是 Betti 数。
> 本章的胞腔构造表明，$C_\eta$ 是 $\mathbb{CP}^2$。由定理 14.3，$c^2\ne0$。若 $\eta$ 同伦于常值映射，映射锥应与 $S^2\vee S^4$ 同伦等价，而后者的 $2$ 次类平方为零。这就解释了为什么 $\eta$ 不同伦于常值。

> **【译注】** 原文 (4) 之后的复合式中，第二式印作 $h_1^{-1}\circ\overline{\psi_+}(z,t)=[z/(1-t),1]$，漏了 $z$ 上的共轭横线；按 $\overline{\psi_+}(z,t)=\overline z/(1-t)$ 与 $h_1^{-1}(w)=[w,1]$，正确结果应为 $[\overline z/(1-t),1]$（否则 $t\in(-1,1)$ 时两式不可能一致）。另，原文 (6) 印作 $S^2\times S^{2n+1}\to S^{2n+1}$，应为 $S^1\times S^{2n+1}\to S^{2n+1}$——作用群是单位圆周，不是球面（下文「轨道空间 $S^{2n+1}/S^1$」可证）。

> **【补充】** 给每根纤维取相位 $\lambda=e^{it}$ 的正向。两条不同纤维的环绕数为 $+1$。可先取坐标轴上的两个纤维 $(e^{it},0)$、$(0,e^{it})$。第一个圆在 $S^3$ 中界定一个圆盘 $\operatorname{Im}z_1=0,\ \operatorname{Re}z_1\ge0$，它与第二个圆只在 $(0,1)$ 横截相交，按复坐标给 $S^3$ 的边界定向计为 $+1$。一般两条不同复直线可由可逆复线性变换送到两坐标轴。把变换的像逐点归一化，就得到一个保持环境和纤维定向的球面微分同胚。

## 14.3 $\mathbb{CP}^n$ 的上同调

**定理 14.2**　$\mathbb{CP}^n$ 的上同调为
$$
\begin{aligned}
H^{2j}(\mathbb{CP}^n)&=\mathbb{R}, && 0\le j\le n,\\
H^k(\mathbb{CP}^n)&=0, && \text{otherwise}.
\end{aligned}
$$

*证明.* 嵌入 $\mathbb{C}^n\subseteq\mathbb{C}^{n+1}$ 诱导出嵌入 $\mathbb{CP}^{n-1}\subseteq\mathbb{CP}^n$，我们可以对配对 $(\mathbb{CP}^n,\mathbb{CP}^{n-1})$ 使用命题 13.11。我们可以假定 $\mathbb{CP}^{n-1}$ 的结果已证，并设 $n\ge2$，因为 $\mathbb{CP}^1=S^2$ 的上同调已在例 9.29 中给出。补集
$$
\mathbb{CP}^n\setminus\mathbb{CP}^{n-1}=U_n
$$
由 (1)、(2) 微分同胚于 $\mathbb{R}^{2n}$。正合上同调序列形如
$$
\cdots\to H^q_c(\mathbb{R}^{2n})\xrightarrow{\ i_*\ }H^q(\mathbb{CP}^n)\xrightarrow{\ j^*\ }H^q(\mathbb{CP}^{n-1})\xrightarrow{\ \delta\ }H^{q+1}_c(\mathbb{R}^{2n})\to\cdots
$$
当 $n=0$ 时，$\mathbb{CP}^0$ 为单点。由引理 13.2 知 $H^q_c(\mathbb{R}^{2n})$ 仅在 $q=2n$ 时非零，此时它是 $\mathbb{R}$ 的一份拷贝；结论随即得到。$\square$

> **【为什么】** 把最后一个齐次坐标置零，得到闭子流形 $\mathbb{CP}^{n-1}$，其开补集 $U_n$ 是欧氏空间。这正是命题 13.11 的适用场合：归纳项是子流形的普通上同调，新的一项是补集的紧支集上同调。

> **【推导】把长正合序列逐段解开。** 记 $U=U_n\cong\mathbb{R}^{2n}$。命题 13.11（取 $M=\mathbb{CP}^{n-1}$、$N=\mathbb{CP}^n$）给出
> $$
> \cdots\to H^{q-1}(\mathbb{CP}^{n-1})\xrightarrow{\ \delta\ }H^q_c(U)\xrightarrow{\ i_*\ }H^q(\mathbb{CP}^n)\xrightarrow{\ j^*\ }H^q(\mathbb{CP}^{n-1})\xrightarrow{\ \delta\ }H^{q+1}_c(U)\to\cdots
> $$
> 而引理 13.2 说
> $$
> H^q_c(\mathbb{R}^{2n})=\begin{cases}\mathbb{R}, & q=2n,\\ 0, & q\neq2n.\end{cases}
> $$
> 于是按 $q$ 的取值范围分四段：
>
> **（a）$q\le 2n-2$。** 此时 $H^q_c=H^{q+1}_c=0$，序列成为
> $$
> 0\to H^q(\mathbb{CP}^n)\xrightarrow{\ j^*\ }H^q(\mathbb{CP}^{n-1})\to0,
> $$
> 故 $j^*$ 是同构。由归纳假设（$\mathbb{CP}^{n-1}$ 的结果），$H^q(\mathbb{CP}^n)=\mathbb{R}$ 当 $q$ 为偶数且 $0\le q\le2n-2$，否则为 $0$。
>
> **（b）$q=2n-1$。** $H^{2n-1}_c=0$，$H^{2n}_c=\mathbb{R}$，序列的两段是
> $$
> 0\to H^{2n-1}(\mathbb{CP}^n)\to H^{2n-1}(\mathbb{CP}^{n-1})=0,
> $$
> $$
> H^{2n-1}(\mathbb{CP}^{n-1})=0\xrightarrow{\ \delta\ }\mathbb{R}\xrightarrow{\ i_*\ }H^{2n}(\mathbb{CP}^n)\xrightarrow{\ j^*\ }H^{2n}(\mathbb{CP}^{n-1})=0 .
> $$
> 第一式给出 $H^{2n-1}(\mathbb{CP}^n)=0$；第二式给出 $H^{2n}(\mathbb{CP}^n)\cong\mathbb{R}$ ✓。
>
> **（c）$q=2n$。** 此时 $H^{2n}_c=\mathbb{R}$、$H^{2n+1}_c=0$，序列给出
> $$
> \mathbb{R}\xrightarrow{\ i_*\ }H^{2n}(\mathbb{CP}^n)\to H^{2n}(\mathbb{CP}^{n-1})=0,
> $$
> 即 $i_*$ 满射，与 (b) 的单射合起来仍是同构 ✓。
>
> **（d）$q\ge 2n+1$。** $H^q_c=H^{q+1}_c=0$ 且 $H^q(\mathbb{CP}^{n-1})=0$，故 $H^q(\mathbb{CP}^n)=0$ ✓。
>
> 最后交代归纳的**起点**：$n=1$ 时 $\mathbb{CP}^1=S^2$，由例 9.29，$H^0=H^2=\mathbb{R}$、其余为零 ✓。（也可以从 $n=0$、$\mathbb{CP}^0=\{$点$\}$ 出发，把 $n=1$ 也用一次序列算出来。）归纳完成。$\square$

> **【推导】把 $n=2$ 的每一段序列写出来。** 这是最值得手写一遍的练习：$\mathbb{CP}^1=S^2$ 已知（$H^0=H^2=\mathbb{R}$），$U=\mathbb{CP}^2\setminus\mathbb{CP}^1=U_2\cong\mathbb{R}^4$，故 $H^q_c(\mathbb{R}^4)=\mathbb{R}$ 只在 $q=4$。
>
> | $q$ | $H^q(\mathbb{CP}^2)$ | 依据（序列的那一段） |
> |---|---|---|
> | $0$ | $\mathbb{R}$ | $0\to H^0\to H^0(\mathbb{CP}^1)=\mathbb{R}\to H^1_c=0$ |
> | $1$ | $0$ | $0\to H^1\to H^1(\mathbb{CP}^1)=0$ |
> | $2$ | $\mathbb{R}$ | $0\to H^2\to H^2(\mathbb{CP}^1)=\mathbb{R}\to H^3_c=0$ |
> | $3$ | $0$ | $H^3_c=0\to H^3\to H^3(\mathbb{CP}^1)=0$ |
> | $4$ | $\mathbb{R}$ | $0=H^3(\mathbb{CP}^1)\to\mathbb{R}=H^4_c\xrightarrow{\ \cong\ }H^4\to H^4(\mathbb{CP}^1)=0$ |
> | $\ge5$ | $0$ | $H^q_c=H^{q+1}_c=0$ 且 $H^q(\mathbb{CP}^1)=0$ |
>
> 逐行读法：第 $4$ 行里 $H^4_c(\mathbb{R}^4)=\mathbb{R}\to H^4(\mathbb{CP}^2)$ 是满射（因序列右端 $H^4(\mathbb{CP}^1)=0$），而上一行已说明 $H^3(\mathbb{CP}^1)=0$ 故左端为零，两边夹出同构 ✓。$\mathbb{CP}^3$ 同理，只是把 $\mathbb{CP}^1$ 换成 $\mathbb{CP}^2$、把 $\mathbb{R}^4$ 换成 $\mathbb{R}^6$，得到 $H^0=H^2=H^4=H^6=\mathbb{R}$、其余为零。
> **【例子】** 三张「上同调表」，建议自己按上面的四段重新推一遍：
>
> | 空间 | 非零上同调 | 维数 |
> |---|---|---|
> | $\mathbb{CP}^1=S^2$ | $H^0,H^2$ | $1,1$ |
> | $\mathbb{CP}^2$ | $H^0,H^2,H^4$ | $1,1,1$ |
> | $\mathbb{CP}^3$ | $H^0,H^2,H^4,H^6$ | $1,1,1,1$ |
>
> 一般地，$H^k(\mathbb{CP}^n)\neq0$ 当且仅当 $k$ 是偶数且 $0\le k\le 2n$，且每个非零群都**恰是一维**。于是 Betti 数 $b_{2j}=1$（$0\le j\le n$）、而奇数阶 Betti 数全为 $0$，Euler 示性数
> $$
> \chi(\mathbb{CP}^n)=\sum_{k}(-1)^kb_k=n+1 .
> $$
> 这个「$n+1$」在后面会反复出现：它是 $\mathbb{CP}^n$ 上向量场的零点指标之和（第 12、19 章），也是 $T\mathbb{CP}^n$ 的 Euler 类积分（第 21 章）。

由定理 14.2 可得：$n\ge1$ 时，Hopf 映射 $\pi:S^{2n+1}\to\mathbb{CP}^n$ **不能有连续截面** $s:\mathbb{CP}^n\to S^{2n+1}$。若这样的 $s$ 存在且 $\pi\circ s=\mathrm{id}$，则在实系数奇异上同调中（由 de Rham 同构，下列群的维数相同）
$$
H^2(\mathbb{CP}^n)\xrightarrow{\ \pi^*\ }H^2(S^{2n+1})\xrightarrow{\ s^*\ }H^2(\mathbb{CP}^n)
$$
将是恒等映射；但这是不可能的，因为 $H^2(\mathbb{CP}^n)\neq0$ 而 $H^2(S^{2n+1})=0$。由于 $H^{2n}(\mathbb{CP}^n)=\mathbb{R}$，由习题 10.4 知 $\mathbb{CP}^n$ 是可定向流形，于是由定理 13.5，双线性映射
$$
H^q(\mathbb{CP}^n)\times H^{2n-q}(\mathbb{CP}^n)\to\mathbb{R}
$$
（由外积再复合以积分同构给出）是一个对偶（非退化）配对。特别地，$H^{2p}(\mathbb{CP}^n)$ 的生成元与 $H^{2n-2p}(\mathbb{CP}^n)$ 的生成元之积非平凡。

> **【为什么】「Hopf 映射没有截面」为什么值得单独说一句？** 因为它把「纤维化非平凡」翻译成了一条**上同调障碍**，而这个障碍恰好是本章的主角 $H^2$。请把论证的逻辑看清楚：
> - 若 $s$ 存在，则 $\mathrm{id}_{H^2(\mathbb{CP}^n)}=s^*\circ\pi^*$ 分解过 $H^2(S^{2n+1})=0$，于是 $\mathrm{id}$ 是零映射；
> - 但 $\mathrm{id}$ 在 $H^2(\mathbb{CP}^n)=\mathbb{R}$ 上不是零映射；
> - 矛盾。
>
> 这和引理 7.2 的论证是**同一个套路**（直和项/满射-单射），只是这里用的是 $H^2$ 而不是 $H^{n-1}$。注意 $n\ge1$ 时才有 $H^2(\mathbb{CP}^n)\ne0$，$n=0$ 时 $\mathbb{CP}^0$ 是点、$\pi:S^1\to$ 点是常值映射、显然有截面——所以定理的陈述里隐含 $n\ge1$。
>
> **【推导】把「没有截面」的等式链写全。**
> $$
> \mathrm{id}_{H^2(\mathbb{CP}^n)}=(\pi\circ s)^*=s^*\circ\pi^*,
> $$
> 而 $\pi^*:H^2(\mathbb{CP}^n)\to H^2(S^{2n+1})=0$ 是零映射，故 $s^*\circ\pi^*=0$，与 $\mathrm{id}\neq0$（因为 $H^2(\mathbb{CP}^n)=\mathbb{R}$）矛盾 ✓。
>
> 顺便记住这个推论的形式：**「存在截面」是比「存在连续映射」强得多的要求**，而上同调正是检验它的第一道关卡。第 15 章的典范线丛 $H_n$ 之所以非平凡，本质上就是这条推论的丛论版本（见 15.1 节）。
>
> **【直观】** 在 $H^0$ 中，球面和射影空间的拉回都保留常数。$H^1$ 两边都为零，而 $H^2$ 是第一个可以分辨这两个空间的次数。
> **【易错点】** 三点：
> 1. **$H^{2n}(\mathbb{CP}^n)=\mathbb{R}$ 是「最高非零群」，不是「最高次群」**。$\mathbb{CP}^n$ 是 $2n$ 维实流形，故 $k>2n$ 时上同调为零；不要把它与 $H^{2n+1}$ 混淆。
> 2. **$\mathbb{CP}^n$ 紧，故 $H^*=H^*_c$；但 $U_n\cong\mathbb{R}^{2n}$ 不紧，必须用 $H^*_c$。** 这就是为什么证明里同时出现两种上同调：配对的两边一个是闭子流形、一个是开补集。
> 3. **「$H^2\neq0$ 故无截面」只对 $2n+1\ge3$ 成立**（即 $n\ge1$）。$n=0$ 时不要套用。
>
> **【补充】** Poincaré 多项式为 $P(t)=1+t^2+\cdots+t^{2n}$。代入 $t=-1$ 得 $\chi(\mathbb{CP}^n)=n+1$。以后也可用 Gysin 序列计算各阶群，见第 21 章。

> **【常见困惑】既然 $H^{2j}$ 都是一维，为什么不能直接说「$H^*=\bigoplus_{j=0}^n\mathbb{R}$」了事？** 因为**直和丢掉了乘法**。上同调群作为向量空间只是「有几个洞」，而上同调**环**记录了「洞与洞怎么相交」。举个极端的例子：$S^2\vee S^4$ 与 $\mathbb{CP}^2$ 的 Betti 数完全一样（$1,0,1,0,1$），但前者的 $H^2$ 类自乘为零、后者的自乘非零。**如果没有环结构，你就无法区分「一个二维洞与一个四维洞独立并存」与「一个四维洞由二维洞自乘而来」。**
>

## 14.4 上同调环：截断多项式环

**定理 14.3**　上同调代数 $H^*(\mathbb{CP}^n)$ 是**截断多项式代数**
$$
H^*(\mathbb{CP}^n)=\mathbb{R}[c]/(c^{n+1}),
$$
其中 $n\ge1$ 时 $c$ 是任意非零 $2$ 次类；$n=0$ 时只剩常数，$(c^{n+1})$ 表示由 $c^{n+1}$ 生成的理想。

*证明.* 当 $n=1$ 时，任何 $2$ 次类的平方都为零，结论由定理 14.2 得到。对 $n\ge2$ 作归纳，设定理对 $\mathbb{CP}^{n-1}$ 已证。包含
$$
j:\mathbb{CP}^{n-1}\to\mathbb{CP}^n
$$
诱导映射
$$
j^*:H^*(\mathbb{CP}^n)\to H^*(\mathbb{CP}^{n-1}).
$$
定理 14.2 的证明表明 $j^*$ 对 $i\le 2n-2$ 是同构。因此 $c^{n-1}\neq0$ 于 $H^{2n-2}(\mathbb{CP}^n)$，而配对
$$
H^2(\mathbb{CP}^n)\times H^{2n-2}(\mathbb{CP}^n)\to H^{2n}(\mathbb{CP}^n)
$$
蕴含 $c^n\neq0$。$\square$

> **【为什么】为什么是「截断多项式」而不是「外代数」？** 这是本章最值得停下来想的问题。两个空间的上同调都是「一个生成元、乘到某次就死」，但死法不同：
> - $S^{2n}$：$H^*=\mathbb{R}[c]/(c^2)$，$c$ 是 $2n$ 次，$c^2=0$（次数超出）；
> - $\mathbb{CP}^n$：$H^*=\mathbb{R}[c]/(c^{n+1})$，$c$ 是 $2$ 次，$c^n\neq0$ 但 $c^{n+1}=0$。
>
> 差别来自**生成元的次数是 $2$**。在 $S^{2n}$ 里，生成元次数等于空间维数，乘一次就超出维数；在 $\mathbb{CP}^n$ 里，生成元次数是 $2$，可以乘 $n$ 次才到顶。**换句话说：$\mathbb{CP}^n$ 的「上同调维数 $n+1$」不是靠 $n+1$ 个独立的生成元，而是靠一个生成元的 $n+1$ 次幂。** 这就是「上同调环」比「上同调群的直和」多出来的信息：它告诉你这些 $\mathbb{R}$ 之间是怎么乘的。
>
> 偶数次的生成元可以自乘。对 $\mathbb{CP}^n$ 来说，各幂在到达最高次以前确实非零，这是上面的归纳和对偶配对要证明的内容。
>
> **【推导】把证明的两步补全，并修正一处笔误。**
>
> **第一步：$j^*$ 在同构范围内到底是哪一段？** 定理 14.2 的证明（(a) 段）说的是：当 $q\le2n-2$ 时 $j^*:H^q(\mathbb{CP}^n)\to H^q(\mathbb{CP}^{n-1})$ 是同构。原文写作「对 $i<2n-2$ 是同构」，比实际弱一档；我们需要用的恰是 $q=2n-2$，所以原文的写法不够用（见【译注】）。正确的陈述是
> 即：$j^*$ 在 $q\le 2n-2$ 时是同构。
> 而 $q=2n-1$ 时 $H^{2n-1}=0$、$q=2n$ 时 $j^*$ 是零映射（靶空间为 $0$）。
>
> **第二步：$c^{n-1}\neq0$。** 归纳假设：$H^*(\mathbb{CP}^{n-1})=\mathbb{R}[c']/(c'^n)$，其中 $c'$ 是 $H^2(\mathbb{CP}^{n-1})$ 的生成元。取 $c\in H^2(\mathbb{CP}^n)$ 使 $j^*(c)=c'$（可能需乘一个非零常数，无妨）。则
> $$
> j^*(c^{n-1})=\bigl(j^*(c)\bigr)^{n-1}=c'^{n-1}\neq0
> $$
> （因 $c'^{n-1}$ 是 $H^{2n-2}(\mathbb{CP}^{n-1})=\mathbb{R}$ 的生成元）。由第一步 $j^*$ 在 $q=2n-2$ 处**单射**，故 $c^{n-1}\neq0$ ✓。
>
> **第三步：$c^n\neq0$。** 由 Poincaré 对偶（定理 13.5），配对
> $$
> H^2(\mathbb{CP}^n)\times H^{2n-2}(\mathbb{CP}^n)\longrightarrow\mathbb{R},\qquad (\alpha,\beta)\mapsto\int_{\mathbb{CP}^n}\alpha\wedge\beta
> $$
> 非退化。$c$ 与 $c^{n-1}$ 分别是这两个一维空间的**非零**元素，故其积
> $$
> \int_{\mathbb{CP}^n}c^n=\int_{\mathbb{CP}^n}c\wedge c^{n-1}\neq0
> $$
> ✓（严格说：非退化只保证存在 $\beta$ 使 $\int c\wedge\beta\neq0$，而 $H^{2n-2}$ 是一维的、由 $c^{n-1}$ 张成，故这个 $\beta$ 必是 $c^{n-1}$ 的非零倍数，于是 $c^n\neq0$）。
>
> **第四步：为什么这就给出 $\mathbb{R}[c]/(c^{n+1})$。** $c^0=1,c,c^2,\ldots,c^n$ 分别住在 $H^0,H^2,\ldots,H^{2n}$，每个都是一维空间，且都非零，故它们构成 $H^*(\mathbb{CP}^n)$ 的一组基（不同次数的元素自动线性无关，而同次数的只有一维）。于是任何上同调类都可以唯一地写成 $\sum_{j=0}^n a_jc^j$，即 $H^*\cong\mathbb{R}[c]/(c^{n+1})$ ✓（$c^{n+1}\in H^{2n+2}=0$）。
>
> **第五步：$n=1$ 的起点。** $H^*(\mathbb{CP}^1)=H^*(S^2)=\mathbb{R}[c]/(c^2)$，$c$ 是 $H^2$ 的生成元 ✓，与归纳相容。

> **【例子】** 两个能立刻算的乘法：
> 1. **$\mathbb{CP}^1$**：$H^*=\mathbb{R}[c]/(c^2)$，$c\in H^2$。于是 $c\cdot c=0$——这与 $S^2$ 上「两个 2 形式的外积是 4 形式、而 $S^2$ 上没有 4 形式」一致。
> 2. 对 $\mathbb{CP}^2$，$1,c,c^2$ 分别生成 $H^0,H^2,H^4$，且 $c^3=0$。若将 $c$ 取为射影直线的对偶类，则 $\int_{\mathbb{CP}^2}c^2=1$。
>
> **【直观】** 形式的外积有分次交换符号。奇次类的平方自动为零；偶次类的平方需要实际计算。
>
> 当 $n\ge2$ 时 $c^2\ne0$，所以这个 $2$ 次生成元的行为与一个平方必为零的外代数生成元不同。$n=1$ 时 $c^2=0$。

> **【补充】** 当 $c$ 专门取复超平面的庞加莱对偶类时，$c^k$ 是复余维 $k$（实余维 $2k$）线性子空间的对偶类。取 $k$ 个由线性无关方程定义的超平面，得到这样的横截交。特别地，$n$ 个超平面的交点有正符号，故 $\int_{\mathbb{CP}^n}c^n=1$。

> **【常见困惑】$\mathbb{CP}^2$ 与 $S^2\vee S^4$ 的 Betti 数一模一样，怎么区分它们？** 用上同调环即可区分。两者都有 $b_0=b_2=b_4=1$、其余为零。但
> $$
> H^*(\mathbb{CP}^2)=\mathbb{R}[c]/(c^3),\qquad H^*(S^2\vee S^4;\mathbb R)=\mathbb R[x,y]/(x^2,xy,y^2),
> $$
> 其中 $\deg x=2$、$\deg y=4$。关键差别：在 $\mathbb{CP}^2$ 里 $c^2\neq0$；在 $S^2\vee S^4$ 里 $x^2=0$（因为楔和把杯积「掐断」了：$S^2$ 上的类无法在 $S^4$ 上相乘）。**这就是「上同调环比上同调群强」的最简单证据**，也是本章值得花力气算环结构的理由。同样的现象在相空间里随处可见：两个 Betti 数相同的流形可以有完全不同的「相交几何」。
> **【易错点】** 三点：
> 1. **$c$ 是 2 次类，不是 1 次。** $\mathbb{CP}^n$ 上所有奇数阶上同调为零，没有 1 次类；这一点与 $S^1$ 或环面完全不同。
> 2. **$c^{n+1}=0$ 不代表环「平凡」。** 恰好相反：$c^n\neq0$ 才是关键信息。把 $\mathbb{R}[c]/(c^{n+1})$ 误读成「只有常数」是最常见的错误。
> 3. **$H^*(\mathbb{CP}^n)$ 作为**环**同构于 $\mathbb{R}[c]/(c^{n+1})$，但 $c$ 的选取不唯一**（任何非零实数倍都行）。写「$c$ 是生成元」时要记住这一点；涉及符号的结论（如 $c_1$ 的正负）必须固定约定。

对 $n\ge1$，由上定理可得：$\mathbb{CP}^n$ 只在 $n$ 为奇数时才容许**反定向微分同胚**。事实上，映射 $f:\mathbb{CP}^n\to\mathbb{CP}^n$ 诱导同态
$$
f^*:H^*(\mathbb{CP}^n)\to H^*(\mathbb{CP}^n).
$$
若 $f^*(c)=ac$，则
$$
f^*(c^j)=a^jc^j\qquad(0\le j\le n).
$$
取 $j=n$ 得 $\deg(f)=a^n$。若 $n$ 为偶数，则 $\deg(f)\ge0$，此时 $\mathbb{CP}^n$ 没有反定向微分同胚。反之若 $n$ 为奇数，则**复共轭**
$$
f([z_0,z_1,\ldots,z_n])=[\overline{z_0},\overline{z_1},\ldots,\overline{z_n}]
$$
是 $\mathbb{CP}^n$ 的反定向微分同胚：把 $f$ 限制到 $S^2=\mathbb{CP}^1$ 上可以看出 $a=-1$。

> **【推导】** 微分同胚的任意正则值恰有一个原像，所以第 11 章的计数公式说明，它的度就是定向符号。
>
> **【推导】** 在 $\mathbb{CP}^1$ 的仿射坐标中，复共轭是 $w\mapsto\overline w$，反转复直线的实定向。逐层限制 $H^2(\mathbb{CP}^n)\to H^2(\mathbb{CP}^1)$ 是同构，因此 $f^*c=-c$，顶次乘数为 $(-1)^n$。
>
> **【易错点】** 两点：
> 1. **$\deg(f)=a^n$，不是 $a$。** 因为 $f^*$ 在 $H^{2n}$ 上是 $a^n$ 倍。若只记「$f^*(c)=ac$ 所以 $\deg=a$」，$n=2$ 时就会得出 $\deg=a$ 而与 $a^2$ 混淆。
> 2. 复共轭在任意复维数下都反全纯；它在奇数复维数时反定向，在偶数复维数时保定向。
>
> **【补充】**（超出原书范围）这条结论有一个漂亮的复几何解释：$\mathbb{CP}^n$ 的**复共轭** $f$ 是一个**反全纯**映射，它把复结构 $J$ 变为 $-J$。实的定向由复定向决定：复流形的自然定向是「$(b_1,\mathrm{i}b_1,\ldots,b_m,\mathrm{i}b_m)$ 正定向」（推论 14.6）。把 $J$ 换成 $-J$ 相当于把每个 $\mathrm{i}b_j$ 换成 $-\mathrm{i}b_j$，于是定向被乘以 $(-1)^m$。对 $\mathbb{CP}^n$（$m=n$）得 $(-1)^n$：$n$ 奇时反定向、$n$ 偶时保定向。**这条「$(-1)^n$」与定理中 $\deg(f)=(-1)^n$ 是同一个符号**，只是两种算法（一个是实的 $\deg$，一个是复的定向）。它也是「$\mathbb{CP}^n$ 的共轭复结构」这一概念的原型：同一光滑流形上可以有两个互为共轭的复结构，它们给出的定向相反（$n$ 奇）或相同（$n$ 偶）。
>
> **【补充】**（超出原书范围）**乘积空间：Künneth 公式。** 若把两个射影空间乘起来，上同调环是张量积（de Rham 版本）：
> $$
> H^*(\mathbb{CP}^m\times\mathbb{CP}^n)\cong H^*(\mathbb{CP}^m)\otimes H^*(\mathbb{CP}^n)
> =\mathbb{R}[x,y]/(x^{m+1},y^{n+1}),
> $$
> 其中 $\deg x=\deg y=2$。于是 $\mathbb{CP}^m\times\mathbb{CP}^n$ 的上同调环有两个截断变量，Betti 数也不再全是 $1$：例如 $\mathbb{CP}^1\times\mathbb{CP}^1$ 有 $b_0=b_4=1$、$b_2=2$。这正好解释了为什么 $\mathbb{CP}^1\times\mathbb{CP}^1$（一个复曲面，代数几何里叫「二次曲面」）与 $\mathbb{CP}^2$ 的环不同：前者有两个独立的 2 次类 $x,y$（分别对偶于两条不同的「直线族」），后者只有一个。
>

> **【例子】** $\mathbb{CP}^2$ 中两条不同的射影直线恰好横截交于一点。两条直线的对偶类相同，可通过复线性坐标变换之间的同伦比较。由于复定向给交点正号，对它们的共同对偶类 $c$ 有 $\int c^2=1$。

## 14.5 切空间、复结构与 Fubini–Study 形式

本节要造出闭形式 $\omega$，使 $\omega^j$ 代表 $H^{2j}(\mathbb{CP}^n)$ 的生成元。为此先做准备：把 $\mathbb{CP}^n$ 的切空间与 $\mathbb{C}^{n+1}$ 的复结构联系起来。

考虑单位向量 $v\in S^{2n+1}\subseteq\mathbb{C}^{n+1}$，其像为 $p=\pi(v)$。此时 $\mathrm{i}v$ 是一个与 $v$ 的 $S^1$-轨道相切的单位向量（该轨道正是复直线 $\mathbb{C}v$ 中的单位圆）。正交补 $(\mathbb{C}v)^\perp$（关于 $\mathbb{C}^{n+1}$ 上通常的 Hermite 内积）是 $T_vS^{2n+1}$ 的一个实 $2n$ 维子空间，且关于 $T_vS^{2n+1}$ 上由 $\mathbb{C}^{n+1}\cong\mathbb{R}^{2n+2}$ 诱导的实内积与 $\mathrm{i}v$ 正交。

**引理 14.4**　（i）设 $p\in\mathbb{CP}^n$、$v\in\pi^{-1}(p)\subseteq S^{2n+1}$。则存在 $p$ 在 $\mathbb{CP}^n$ 中的开邻域 $U$ 与光滑映射 $s:U\to S^{2n+1}$，使 $s(p)=v$ 且 $\pi\circ s=\mathrm{id}_U$。

（ii）设 $v\in S^{2n+1}$、$p=\pi(v)$。微分 $D_v\pi$ 在 $(\mathbb{C}v)^\perp$ 上诱导出到 $T_p\mathbb{CP}^n$ 的 $\mathbb{R}$-线性同构。

（iii）在 $T_p\mathbb{CP}^n$ 上存在一个良定义的 $n$ 维复向量空间结构（带 Hermite 内积），使（ii）中的同构成为 $\mathbb{C}$-线性等距。

*证明.* 取 $U=U_j$ 使 $p\in U$（参看 (1)）。考虑映射 $s_j:U_j\to S^{2n+1}$，
$$
s_j([z_0,\ldots,z_j,\ldots,z_n])=\Bigl(\sum_{k=0}^{n}|z_k|^2\Bigr)^{-1/2}(z_0,\ldots,z_j,\ldots,z_n), \qquad (7)
$$
其中 $z_j=1$。令 $s$ 为该映射再复合以「乘以唯一的 $\lambda\in S^1$ 使 $\lambda s_j(p)=v$」。链式法则说明
$$
D_v\pi:T_vS^{2n+1}\to T_p\mathbb{CP}^n
$$
是满射。其核是实一维的，且因包含 $\mathrm{i}v$，断言（ii）成立。

设 $\phi:S^{2n+1}\to S^{2n+1}$ 为「乘以 $\lambda\in S^1$」给出的微分同胚。链式法则给出交换图
$$
\begin{aligned}
T_vS^{2n+1}&\xrightarrow{\ D_v\phi\ }T_{\lambda v}S^{2n+1}\\
&\ \searrow{\scriptstyle D_v\pi}\quad\swarrow{\scriptstyle D_{\lambda v}\pi}\\
&\quad T_p\mathbb{CP}^n
\end{aligned}
$$
乘以 $\lambda$ 可以看作 $\mathbb{R}$-线性映射 $\mathbb{C}^{n+1}\to\mathbb{C}^{n+1}$，而 $D_v\phi$ 是它在 $T_vS^{2n+1}$ 上的限制。由此可知 $D_v\phi$ 在 $(\mathbb{C}v)^\perp$ 上的作用是乘以 $\lambda$。由于这是 $\mathbb{C}$-线性等距，断言（iii）成立。 在仿射坐标中，$h_j\circ\pi$ 是复坐标之比，其导数在水平空间上复线性，因此搬运过来的复结构与仿射图册的复结构相同。$\square$

> **【直观】** 引理 14.4 讲的是「如何把 $\mathbb{C}^{n+1}$ 的复结构搬到 $\mathbb{CP}^n$ 上」。$\mathbb{C}^{n+1}$ 上的复结构就是「乘以 $\mathrm{i}$」；在单位球面 $S^{2n+1}$ 上，$\mathrm{i}v$ 指向**纤维方向**（沿 $S^1$ 轨道），而 $(\mathbb{C}v)^\perp$ 是**水平方向**（与纤维正交）。于是对每个 $p$，水平空间 $(\mathbb{C}v)^\perp$ 通过 $D_v\pi$ 同构于 $T_p\mathbb{CP}^n$——这就是微分几何里著名的**Hopf 联络**（Hopf fibration 的「水平分布」）。$\mathbb{CP}^n$ 上的复结构 $J$ 就是「在水平空间上乘以 $\mathrm{i}$」，它良定义（不依赖 $v$ 的选取）正是因为 $v\mapsto\lambda v$ 时 $\mathrm{i}$ 的作用与 $\lambda$ 的作用交换。
>
> **【为什么】为什么要引入局部截面 $s$？** 因为 $\omega$ 要**局部地**定义为 $\mathbb{C}^{n+1}$ 上某个形式的拉回：$s^*(\omega_{\mathbb{C}^{n+1}})$。没有 $s$，我们只有一个「纤维方向不明」的投影 $\pi$，无法直接拉回形式。引理 14.4 (i) 提供了局部截面（它一定存在，因为 $\pi$ 是纤维丛——第 15 章会正式定义），(ii) 保证 $D_v\pi$ 在水平方向上可逆，从而 $s^*$ 与 $\omega_p$ 的比较有意义。
>
> $s_j$ 同时是典范复线丛上的局部单位标架。用它乘以 $\lambda\in S^1$，即可给出 Hopf 丛的局部平凡化。
>
> **【推导】把引理的每一步验完。**
>
> **第一步：$s_j$ 良定义且光滑。** $U_j$ 中的点可以唯一写成 $[z]$ 且 $z_j=1$（即 $h_j^{-1}$ 的像）。此时 $\sum|z_k|^2\ge1>0$，故公式有意义；归一化后范数为 $1$，落在 $S^{2n+1}$ ✓。它是 $z_l$（$l\neq j$）的光滑函数，故光滑 ✓。
>
> **第二步：$\pi\circ s_j=\mathrm{id}$。** $s_j([z])$ 是 $z$ 的正数倍（归一化因子为正实数），故与 $z$ 张成同一条复直线，即 $\pi(s_j([z]))=[z]$ ✓。
>
> **第三步：$D_v\pi$ 满射。** 因为 $\pi\circ s=\mathrm{id}_U$，链式法则给出 $D_{s(p)}\pi\circ D_ps=\mathrm{id}_{T_p\mathbb{CP}^n}$，特别地 $D_v\pi$（$v=s(p)$）有右逆，故满射 ✓。
>
> **第四步：核是一维且含 $\mathrm{i}v$。** $\dim T_vS^{2n+1}=2n+1$，$\dim T_p\mathbb{CP}^n=2n$，满射 ⇒ 核的实维数为 $1$ ✓。纤维 $\pi^{-1}(p)$ 是单位圆，其切空间在 $v$ 处正是 $\mathbb{R}\mathrm{i}v$，而 $D_v\pi$ 在纤维方向上为零 ⇒ $\mathrm{i}v\in\ker$ ✓。于是 $\ker=\mathbb{R}\mathrm{i}v$，从而 $D_v\pi$ 在 $(\mathbb{C}v)^\perp$ 上单射，配合维数 $2n$ 得同构 ✓。
>
> **第五步：（iii）的良定义性。** 若换用另一个单位向量 $v'=\lambda v$（$|\lambda|=1$），则 $(\mathbb{C}v')^\perp=(\mathbb{C}v)^\perp$，且由交换图
> $$
> D_{v'}\pi=D_v\pi\circ D_{v'}(\phi^{-1}),
> $$
> 而 $D_v\phi$ 在 $(\mathbb{C}v)^\perp$ 上是乘以 $\lambda$。于是「用 $v'$ 定义的同构」= 「用 $v$ 定义的同构」再乘以 $\lambda^{-1}$，而乘以 $\lambda^{-1}$ 是 $\mathbb{C}$-线性的（$\lambda^{-1}\in\mathbb{C}$）。故「$J=$ 在水平空间乘以 $\mathrm{i}$」在两种选取下一致：$J_{v'}(u)=D_{v'}\pi(\mathrm{i}u)=D_v\pi\bigl(\lambda^{-1}\mathrm{i}u\bigr)=D_v\pi\bigl(\mathrm{i}\lambda^{-1}u\bigr)=J_v(\lambda^{-1}u)$，与坐标选取无关 ✓。

**引理 14.5**　若 $V$ 是有限维 $\mathbb{C}$-向量空间、$F:V\to V$ 是 $\mathbb{C}$-线性映射，则
$$
\det(rF)=|\det F|^2 .
$$

*证明.* 对 $m=\dim_{\mathbb{C}}V$ 作归纳。$m=1$ 时 $F$ 是乘以某个 $z\in\mathbb{C}$。关于 $rV$ 的基 $b,\mathrm{i}b$，$rF$ 的矩阵是
$$
\begin{pmatrix}x&-y\\ y&x\end{pmatrix},
$$
其中 $x=\operatorname{Re}z$、$y=\operatorname{Im}z$。因 $\det(rF)=x^2+y^2=|z|^2$，公式在此情形成立。

若 $m\ge2$，可取复直线 $V_0\subseteq V$ 使 $F(V_0)\subseteq V_0$（由 $F$ 的一个特征向量生成）。$F$ 诱导 $\mathbb{C}$-线性映射
$$
F_0:V_0\to V_0,\qquad F_1:V/V_0\to V/V_0,
$$
并且可以假定公式对 $F_0$、$F_1$ 都已成立。由于
$$
\det F=(\det F_0)(\det F_1),\qquad \det rF=(\det rF_0)(\det rF_1),
$$
即得结论。$\square$

> **【为什么】这条引理为什么必须证，而不能「显然」？** 因为「复线性映射的行列式」与「其实化映射的行列式」是两个不同的量：前者是复数、后者是实数。引理说后者恰是前者的**模平方**——这个 $|\cdot|^2$ 正是「复定向」与「实定向」之间的桥梁。有了它，才能断言「复基 $b_1,\ldots,b_m$ 诱导的实基 $b_1,\mathrm{i}b_1,\ldots$ 在所有复基下给出**同一个**定向」（推论 14.6）——否则换一组复基可能翻转实定向，$\mathbb{CP}^n$ 的「自然定向」就不存在了。
>
> **【推导】把 $m=1$ 的矩阵算出来。** 设 $F(b)=zb=xb+y\,\mathrm{i}b$。则
> $$
> rF(b)=xb+y\,\mathrm{i}b,\qquad rF(\mathrm{i}b)=\mathrm{i}\cdot zb=\mathrm{i}(xb+y\mathrm{i}b)=-yb+x\,\mathrm{i}b .
> $$
> 于是关于基 $(b,\mathrm{i}b)$ 的矩阵，第一列是 $(x,y)^T$、第二列是 $(-y,x)^T$，即
> $$
> \begin{pmatrix}x&-y\\ y&x\end{pmatrix},\qquad \det=x^2+y^2=|z|^2 .
> $$
> ✓（注意这个矩阵正是「乘以复数 $z$」在实二维上的标准矩阵。）
>
> 归纳步只需两件事：$F$ 在复一维不变子空间上的限制、以及商映射，都有行列式乘积公式。前者显然；后者用「取 $V_0$ 的一组基再补成 $V$ 的基」即可（行列式按分块上三角展开）。**注意 $F$ 必有特征向量（$\mathbb{C}$ 代数闭），这就是为什么归纳能起步。**

> **【推导】补全归纳步的分块行列式。** 设 $V_0=\mathbb{C}b_1$ 是 $F$-不变直线。取 $V_0$ 的基 $b_1$ 并补成 $V$ 的基 $b_1,b_2,\ldots,b_m$，则 $F$ 的矩阵是分块上三角
> $$
> \begin{pmatrix}z&*\\ 0&F_1\end{pmatrix},
> $$
> 其中 $z$ 是 $F$ 在 $V_0$ 上的特征值、$F_1$ 是商映射 $V/V_0\to V/V_0$ 的矩阵（关于 $\bar b_2,\ldots,\bar b_m$）。于是 $\det F=z\det F_1$ ✓。对实化映射 $rF$，关于实基
> $$
> b_1,\mathrm{i}b_1,\ b_2,\mathrm{i}b_2,\ldots,b_m,\mathrm{i}b_m
> $$
> 的矩阵也呈分块上三角（前两块与后 $2m-2$ 块），故 $\det rF=\det(rF|_{V_0})\cdot\det(rF_1)$ ✓。对 $rF|_{V_0}$ 用 $m=1$ 的结果：$\det=z\bar z=|z|^2$；对 $rF_1$ 用归纳假设：$\det=|\det F_1|^2$。相乘得
> $$
> \det(rF)=|z|^2|\det F_1|^2=|z\det F_1|^2=|\det F|^2
> $$
> ✓。**注意这里用到「$\mathbb{C}$ 代数闭保证特征向量存在」**，这是归纳能起步的唯一非代数理由。
**推论 14.6**　若 $V$ 是 $m$ 维 $\mathbb{C}$-向量空间，则 $rV$ 有一个自然定向，使得任何 $\mathbb{C}$-基 $b_1,\ldots,b_m$ 都给出 $rV$ 的正定向基 $\{b_1,\mathrm{i}b_1,b_2,\mathrm{i}b_2,\ldots,b_m,\mathrm{i}b_m\}$。

*证明.* 设 $b_1',\ldots,b_m'$ 是 $V$ 的另一组基。对由 $F(b_j)=b_j'$（$1\le j\le m$）确定的 $\mathbb{C}$-线性映射 $F$ 应用引理 14.5。因 $\det(rF)>0$，结论成立。$\square$

> **【推导】把「两组基给出同一定向」说清。** $F$ 把基 $b$ 送到基 $b'$，于是 $rF$ 把实基 $(b_1,\mathrm{i}b_1,\ldots)$ 送到 $(b_1',\mathrm{i}b_1',\ldots)$。两组实基之间的过渡矩阵行列式就是 $\det(rF)=|\det F|^2>0$，故它们定义**同一个**定向 ✓。这就是「自然定向」的含义：它不依赖任何额外选择（除了「$\mathrm{i}$ 的方向」，而那是复结构自带的）。

**命题 14.7**　设 $V$ 是 $m$ 维 $\mathbb{C}$-向量空间，带 Hermite 内积 $\langle\,,\rangle$，约定对第一个变量复线性、对第二个变量共轭线性。则

（i）$g(v_1,v_2)=\operatorname{Re}\langle v_1,v_2\rangle$ 定义了 $rV$ 上的一个内积，且
$$
\omega(v_1,v_2)=g(\mathrm{i}v_1,v_2)=-\operatorname{Im}\langle v_1,v_2\rangle
$$
定义了 $\mathrm{Alt}^2(rV)$ 的一个元素。

（ii）若 $\mathrm{vol}\in\mathrm{Alt}^{2m}(rV)$ 表示由 $g$ 与推论 14.6 的定向确定的体积元，则 $\omega^m=m!\,\mathrm{vol}$，其中 $\omega^m=\omega\wedge\omega\wedge\cdots\wedge\omega$（$m$ 个因子）。

*证明.* （i）Hermite 对称性使实部对称、虚部反对称，正定性给出实内积。根据对第一个变量的复线性，$\operatorname{Re}\langle\mathrm i v_1,v_2\rangle=-\operatorname{Im}\langle v_1,v_2\rangle$。关于（ii）：取 $V$ 的一组关于 $\langle\,,\rangle$ 的标准正交基 $b_1,\ldots,b_m$，它给出 $rV$ 的关于 $g$ 的正定向标准正交基
$$
b_1,\mathrm{i}b_1,b_2,\mathrm{i}b_2,\ldots,b_m,\mathrm{i}b_m .
$$
记 $\epsilon_1,\tau_1,\epsilon_2,\tau_2,\ldots,\epsilon_m,\tau_m$ 为 $\mathrm{Alt}^1(rV)$ 的对偶基。由于 $\omega(b_j,\mathrm{i}b_j)=-\omega(\mathrm{i}b_j,b_j)=1$，且 $\omega$ 在其余所有向量对上为零，引理 2.13 表明
$$
\omega=\sum_{j=1}^{m}\epsilon_j\wedge\tau_j . \qquad (8)
$$
此外 $\mathrm{vol}=\epsilon_1\wedge\tau_1\wedge\cdots\wedge\epsilon_m\wedge\tau_m$，因为两边在上述基上取值都是 $1$。直接计算给出 $\omega^m=m!\,\mathrm{vol}$（见附录 B）。$\square$

> **【直观】** 命题 14.7 是「复内积 = 实内积 + 2 形式」这一分解的抽象版本。给定 Hermite 内积 $\langle\,,\rangle$，它的实部给出**黎曼度量** $g$（长度、角度），虚部给出 **2 形式** $\omega$（面积、辛结构），两者的关系是
> $$
> \langle v_1,v_2\rangle=g(v_1,v_2)-\mathrm{i}\,\omega(v_1,v_2),
> $$
> 因为 $\omega(v_1,v_2)=-\operatorname{Im}\langle v_1,v_2\rangle$。于是「复内积」被拆成「对称部分 $g$」与「反对称部分 $\omega$」，而 $\omega(v_1,v_2)=g(\mathrm{i}v_1,v_2)$ 说明 $\omega$ 由「先转 $90^\circ$ 再量内积」得到。**这就是 Kähler 流形的三件套 $(g,\omega,J)$**：度量、辛形式、复结构，$\mathbb{CP}^n$ 是最重要的例子。

注意若 $V=\mathbb{C}^{n+1}$ 带通常的 Hermite 数量积与标准基 $e_0,\ldots,e_n$，则 (8) 取形式
$$
\omega_{\mathbb{C}^{n+1}}=\sum_{j=0}^{n}\mathrm{d}x_j\wedge\mathrm{d}y_j\in\Omega^2(r\mathbb{C}^{n+1}), \qquad (9)
$$
其中 $x_j,y_j$ 是坐标 $z_j$ 的实部与虚部。

> **【推导】验证 (9)。** 在标准基下 $b_j=e_j$、$\mathrm{i}b_j=\mathrm{i}e_j$，其坐标是 $(x_j,y_j)$。对偶基为 $\mathrm{d}x_j$ 与 $\mathrm{d}y_j$。由 (8)，
> $$
> \omega_{\mathbb{C}^{n+1}}=\sum_{j=0}^{n}\mathrm{d}x_j\wedge\mathrm{d}y_j .
> $$
> ✓ 这是 $\mathbb{R}^{2n+2}$ 上的「标准辛形式」的限制；注意它的符号约定：$\omega(\partial_{x_j},\partial_{y_j})=1$。

现在把命题 14.7 用到 $T_p\mathbb{CP}^n$ 上（用引理 14.4 (iii) 给的复结构）。这就对每个 $p\in\mathbb{CP}^n$ 给出 $T_p\mathbb{CP}^n$ 上的实数量积 $g_p$ 与 $\omega_p\in\mathrm{Alt}^2T_p\mathbb{CP}^n$。

**定理 14.8**　$\omega=\{\omega_p\}_{p\in\mathbb{CP}^n}$ 定义了 $\mathbb{CP}^n$ 上的一个闭 2 形式，$g=\{g_p\}_{p\in\mathbb{CP}^n}$ 是 $\mathbb{CP}^n$ 上的黎曼度量（即 **Fubini–Study 度量**）。并且
$$
\omega^n=n!\,\mathrm{vol}_{\mathbb{CP}^n},
$$
其中 $\mathrm{vol}_{\mathbb{CP}^n}$ 是由 $g$ 与推论 14.6 的自然定向确定的体积形式。

*证明.* 设 $p\in\mathbb{CP}^n$、$v\in S^{2n+1}$ 且 $\pi(v)=p$。取 $s:U\to S^{2n+1}$ 使 $\pi\circ s=\mathrm{id}_U$、$s(p)=v$（引理 14.4）。我们将证明
$$
\omega|_U=s^*(\omega_{\mathbb{C}^{n+1}}). \qquad (10)
$$
由 (9) 有 $\mathrm{d}\omega_{\mathbb{C}^{n+1}}=0$，故 (10) 将说明 $\omega$ 是 $\mathbb{CP}^n$ 上的闭 2 形式。设 $w_\nu\in T_p\mathbb{CP}^n$（$\nu=1,2$），且 $D_ps(w_\nu)=t_\nu+u_\nu$，其中 $t_\nu$ 是 $S^{2n+1}$ 中纤维的切向量、$u_\nu\in(\mathbb{C}v)^\perp$，则
$$
w_\nu=D_v\pi\circ D_ps(w_\nu)=D_v\pi(t_\nu+u_\nu)=D_v\pi(u_\nu).
$$
由于 $\mathrm{Alt}^2(D_v\pi)(\omega_p)$ 是 $\omega_{\mathbb{C}^{n+1}}$ 在 $r(\mathbb{C}v)^\perp$ 上的限制，我们有
$$
\omega_p(w_1,w_2)=\omega_{\mathbb{C}^{n+1}}(u_1,u_2),
$$
而 (10) 来自
$$
\begin{aligned}
s^*(\omega_{\mathbb{C}^{n+1}})(w_1,w_2)&=\omega_{\mathbb{C}^{n+1}}(D_ps(w_1),D_ps(w_2))\\
&=\omega_{\mathbb{C}^{n+1}}(t_1+u_1,\,t_2+u_2)=\omega_{\mathbb{C}^{n+1}}(u_1,u_2).
\end{aligned}
$$
最后一个等号用了：$t_1$ 与 $u_2$ 正交、$t_2$ 与 $u_1$ 正交（在 $\mathbb{C}^{n+1}$ 中），以及 $t_1,t_2$ 在 $\mathbb{R}$ 上线性相关。

可把 $D_ps(X)$ 正交投影到 $(\mathbb C s(p))^\perp$，得到 $X$ 的水平提升。投影和 $s$ 都光滑，故 $g$ 是这些提升的实内积，随 $p$ 光滑。定理的最后一部分直接由命题 14.7 得到。$\square$

> **【为什么】为什么 (10) 一成立，$\omega$ 就闭？** 因为局部上 $\omega$ 是**闭形式的拉回**，而拉回与外微分交换：$\mathrm{d}(s^*\omega_{\mathbb{C}^{n+1}})=s^*(\mathrm{d}\omega_{\mathbb{C}^{n+1}})=0$。「局部闭 ⇒ 整体闭」是外微分的局部性（第 3 章）：$\mathrm{d}\omega$ 在每点的一个邻域内为零，故处处为零。
>
> 但 (10) 本身需要证明，因为 $\omega_p$ 是用**切空间上的抽象复结构**定义的，而 $s^*\omega_{\mathbb{C}^{n+1}}$ 是用**球面上的形式**拉回的。两者相等的内容正是：$D_ps(w_\nu)$ 的「垂直分量」$t_\nu$ 对 $\omega_{\mathbb{C}^{n+1}}$ 没有贡献。为什么没有？因为 $t_1,t_2$ 都与纤维（即 $\mathrm{i}v$ 方向）平行，即 $t_\nu=c_\nu\mathrm{i}v$；于是
> $$
> \omega_{\mathbb{C}^{n+1}}(t_1,t_2)=\omega_{\mathbb{C}^{n+1}}(c_1\mathrm{i}v,c_2\mathrm{i}v)=c_1c_2\,\omega_{\mathbb{C}^{n+1}}(\mathrm{i}v,\mathrm{i}v)=0
> $$
> （2 形式在相同向量上为零）；而
> $$
> \omega_{\mathbb{C}^{n+1}}(t_1,u_2)=c_1\,\omega_{\mathbb{C}^{n+1}}(\mathrm{i}v,u_2)=c_1\,g(\mathrm{i}\cdot\mathrm{i}v,u_2)=c_1\,g(-v,u_2)=0
> $$
> 因 $u_2\in(\mathbb{C}v)^\perp$ 与 $v$ 正交 ✓。这正是原文那句「$t_1$ 与 $u_2$ 正交、$t_2$ 与 $u_1$ 正交、$t_1$ 与 $t_2$ 实线性相关」的完整内容。
>
> **【推导】** 也可以用复结构说明光滑性。对水平提升乘以 $\mathrm i$，再用 $D\pi$ 推回，便得到 $JX$。投影、乘以 $\mathrm i$ 和 $D\pi$ 都光滑，故 $JX$ 光滑。
>
> **【易错点】** 三点：
> 1. 全局上 $\pi^*\omega=\omega_{\mathbb C^{n+1}}|_{S^{2n+1}}$，因为标准形式与竖直向量配对时在球面切空间上为零。局部式 (10) 可由此对截面 $s$ 拉回得到。
> 2. **$\omega^n=n!\,\mathrm{vol}$ 中的 $n!$ 不能漏。** 它来自 $n$ 个 $\epsilon_j\wedge\tau_j$ 的排列数；漏掉会让体积差 $n!$ 倍，进而让 Chern 数错。
> 3. $\mathrm{Alt}^2(D_v\pi)(\omega_p)$ 是把陪域 $T_p\mathbb{CP}^n$ 上的 $\omega_p$ 沿 $D_v\pi$ 拉回到 $T_vS^{2n+1}$。限制在水平子空间上后，它等于环境空间标准形式的限制。

> **【推导】把 Fubini–Study 形式在仿射卡里写出来。** 定理 14.8 的证明是「抽象」的（用局部截面与复结构）；在坐标卡中它可以写成显式公式，建议记住，因为它是最常用的计算入口。在 $U_0$ 上取仿射坐标 $w=(w_1,\ldots,w_n)=h_0([z])$，则
> $$
> \omega=\frac{\mathrm{i}}{2}\,\partial\overline\partial\,\log\bigl(1+|w|^2\bigr),\qquad |w|^2=\sum_{j=1}^{n}|w_j|^2 . \qquad (11)
> $$
> 在该卡中，单位截面为 $s(w)=(1,w)/\sqrt{1+|w|^2}$。若 $\alpha=\tfrac12\sum_j(x_j\,\mathrm dy_j-y_j\,\mathrm dx_j)$，则 $\mathrm d\alpha=\omega_{\mathbb C^{n+1}}$。代入 $s$ 得
> $$
> s^*\alpha=\frac{\sum_{j=1}^n(u_j\,\mathrm dv_j-v_j\,\mathrm du_j)}{2(1+|w|^2)},
> \qquad w_j=u_j+\mathrm i v_j .
> $$
> 求外微分即得到 (11) 的展开式：
> $$
> \omega=\frac{\mathrm{i}}{2}\left[\frac{\sum_{j}\mathrm{d}w_j\wedge\mathrm{d}\overline w_j}{1+|w|^2}-\frac{\bigl(\sum_{j}\overline w_j\,\mathrm{d}w_j\bigr)\wedge\bigl(\sum_{k}w_k\,\mathrm{d}\overline w_k\bigr)}{(1+|w|^2)^2}\right].
> $$
> 当 $n=1$（$w=u+\mathrm{i}v$）时，括号中第二项与第一项相消一部分，得
> $$
> \omega=\frac{\mathrm{d}u\wedge\mathrm{d}v}{(1+u^2+v^2)^2}. \qquad (12)
> $$
> 于是
> $$
> \int_{\mathbb{C}}\omega=\int_0^{2\pi}\!\!\int_0^{\infty}\frac{r\,\mathrm{d}r\,\mathrm{d}\theta}{(1+r^2)^2}
> =2\pi\cdot\Bigl[-\frac{1}{2(1+r^2)}\Bigr]_{0}^{\infty}=2\pi\cdot\frac12=\pi,
> $$
> 与例 14.10 的 $\mathrm{Vol}(\mathbb{CP}^1)=\pi$ 完全一致 ✓。对一般的 $n\ge1$，令 $\varphi=1+|w|^2$。展开式对应的 Hermite 矩阵在径向复直线上的特征值为 $\varphi^{-2}$，其余 $n-1$ 个为 $\varphi^{-1}$，故 $\omega^n/n!$ 的密度为 $\varphi^{-n-1}$。补去的射影超平面体积为零，径向积分给出
> $$
> \int_{\mathbb C^n}\frac{\omega^n}{n!}=\frac{2\pi^n}{(n-1)!}\int_0^\infty\frac{r^{2n-1}}{(1+r^2)^{n+1}}\,\mathrm dr=\frac{\pi^n}{n!},
> $$
> 最后一步用 $u=r^2/(1+r^2)$ 将径向积分化为 $\tfrac12\int_0^1u^{n-1}\,\mathrm du=1/(2n)$。
>
> **【为什么】为什么 (11) 一定是闭的？** 因为 $\omega=\frac{\mathrm{i}}{2}\partial\overline\partial\log\varphi$ 形式的 $(1,1)$ 形式自动闭：
> $$
> \mathrm{d}\omega=\frac{\mathrm{i}}{2}(\partial+\overline\partial)\partial\overline\partial\log\varphi
> =\frac{\mathrm{i}}{2}\bigl(\partial\partial\overline\partial+\overline\partial\partial\overline\partial\bigr)\log\varphi=0,
> $$
> 由 $\mathrm d^2=0$ 的不同双次数分量可知 $\partial^2=\overline\partial^2=0$ 且 $\overline\partial\partial=-\partial\overline\partial$。这条「$\partial\overline\partial$ 闭」的性质是 Kähler 几何的起点：**只要 $\varphi$ 是实值光滑函数，$\frac{\mathrm{i}}{2}\partial\overline\partial\varphi$ 就闭；而它是否正定（成为 Kähler 形式）则是另一回事。** Fubini–Study 的特殊之处在于 $\varphi=\log(1+|w|^2)$ 恰好给出正定形式。
>
> **【补充】**（超出原书范围）**Kähler 三件套。** 定理 14.8 的 $\omega$ 与 $g$ 满足
> $$
> \omega(X,Y)=g(JX,Y),\qquad g(JX,JY)=g(X,Y),\qquad \mathrm{d}\omega=0,
> $$
> 其中 $J$ 是引理 14.4 的复结构。满足这三条的三元组 $(g,\omega,J)$ 就叫 **Kähler 结构**，$\mathbb{CP}^n$ 带 Fubini–Study 度量是标准的紧 Kähler 流形。这里的 $J$ 来自复图册，故已可积。
**推论 14.9**　设 $\omega$ 是定理 14.8 构造的 $\mathbb{CP}^n$ 上的闭 2 形式。则当 $1\le j\le n$ 时，$\omega$ 的 $j$ 次外幂 $\omega^j$ 代表 $H^{2j}(\mathbb{CP}^n)$ 的一个基元素。

*证明.* 由 $\mathrm{vol}_{\mathbb{CP}^n}$ 确定的 $H^{2n}(\mathbb{CP}^n)\cong\mathbb{R}$ 中的类非平凡。由于 $[\omega]\in H^2(\mathbb{CP}^n)$，我们有
$$
[\omega]^n=n!\,[\mathrm{vol}_{\mathbb{CP}^n}]\in H^{2n}(\mathbb{CP}^n).
$$
因此 $[\omega]^n\neq0$，从而对 $j\le n$ 有 $[\omega]^j\neq0$（若 $[\omega]^j=0$，则 $[\omega]^n=[\omega]^j[\omega]^{n-j}=0$）。由定理 14.2，每个 $H^{2j}$ 都是一维的，故 $[\omega]^j$ 是它的基元素。$\square$

> **【推导】为什么 $[\mathrm{vol}]\neq0$？** 因为 $\int_{\mathbb{CP}^n}\mathrm{vol}_{\mathbb{CP}^n}=\mathrm{Vol}(\mathbb{CP}^n)>0$（体积是正的），而积分同构 $H^{2n}(\mathbb{CP}^n)\to\mathbb{R}$ 把 $[\mathrm{vol}]$ 送到这个正数，故 $[\mathrm{vol}]\neq0$ ✓。这正是「$\mathbb{CP}^n$ 可定向且紧」的定量表达：最高次上同调由积分识别。
>
> **【例子】** $j=1$ 时 $\omega$ 本身就是 $H^2$ 的生成元；于是我们在**形式层面**找到了定理 14.3 中那个抽象的 $c$：$c=[\omega]$。按第 18 章的约定，$[\omega]/\pi=c_1(H_n^*)$，而 $c_1(H_n)=-[\omega]/\pi$。因为限制到 $\mathbb{CP}^1$ 后两类的积分一致，而 $H^2$ 上的限制映射是同构。

**例 14.10**（再看 Hopf 纤维化）　令 $z_\nu=x_\nu+\mathrm{i}y_\nu$（$\nu=0,1$）。(3) 中的 Hopf 纤维化 $\eta$ 是映射 $h:\mathbb{R}^4\to\mathbb{R}^3$
$$
h(x_0,y_0,x_1,y_1)=\begin{pmatrix}2(x_0x_1+y_0y_1)\\ 2(x_0y_1-y_0x_1)\\ x_0^2+y_0^2-x_1^2-y_1^2\end{pmatrix}
$$
在 $S^3\subseteq\mathbb{R}^4$ 上的限制，其 Jacobi 矩阵为
$$
2\begin{pmatrix}x_1&y_1&x_0&y_0\\ y_1&-x_1&-y_0&x_0\\ x_0&y_0&-x_1&-y_1\end{pmatrix}.
$$
若 $v\in S^3$ 的实坐标为 $(x_0,y_0,x_1,y_1)$，则 $\mathrm{i}v$ 的坐标为 $(-y_0,x_0,-y_1,x_1)$。在 $(\mathbb{C}v)^\perp$ 中有正定向的实标准正交基
$$
\mathbf{b}=(-x_1,y_1,x_0,-y_0),\qquad \mathrm{i}\mathbf{b}=(-y_1,-x_1,y_0,x_0).
$$
它们在 $D_v\eta:T_vS^3\to T_{\eta v}S^2$ 下的像可用上面的 Jacobi 矩阵相乘得到：
$$
\frac12D_v\eta(\mathbf{b})=\begin{pmatrix}x_0^2-y_0^2-x_1^2+y_1^2\\ -2x_0y_0-2x_1y_1\\ -2x_0x_1+2y_0y_1\end{pmatrix},\qquad
\frac12D_v\eta(\mathrm{i}\mathbf{b})=\begin{pmatrix}2x_0y_0-2x_1y_1\\ x_0^2-y_0^2+x_1^2-y_1^2\\ -2x_0y_1-2y_0x_1\end{pmatrix}.
$$
直接计算（用 $x_0^2+y_0^2+x_1^2+y_1^2=1$）表明：$\tfrac12D_v\eta(\mathbf{b})$ 与 $\tfrac12D_v\eta(\mathrm{i}\mathbf{b})$ 构成 $T_{\eta(v)}S^2$ 的关于 $\mathbb{R}^3$ 诱导度量的标准正交基。由于 $\Psi\circ\eta=\pi:S^3\to\mathbb{CP}^1$，其中 $\Psi:S^2\to\mathbb{CP}^1$ 是 (4) 的全纯等价，链式法则给出：$D_{\eta(v)}\Psi:T_{\eta(v)}S^2\to T_p\mathbb{CP}^1$（$p=\pi(v)$）关于所列标准正交基的矩阵是 $\operatorname{diag}(1/2,1/2)$。于是
$$
\Psi^*(\omega)=\tfrac14\mathrm{vol}_{S^2},
$$
其中 $\omega=\mathrm{vol}_{\mathbb{CP}^1}$（定理 14.8）。特别地
$$
\mathrm{Vol}(\mathbb{CP}^1)=\tfrac14\mathrm{Vol}(S^2)=\pi .
$$
进一步，带黎曼度量 $g$ 的 $\mathbb{CP}^1$ 与 $\mathbb{R}^3$ 中半径为 $\tfrac12$ 的球面等距。

> **【直观】** 半径 $1/2$ 的圆球的高斯曲率为 $4$，面积为 $\pi$，所以 $\int_{\mathbb{CP}^1}K\,\mathrm dA/(2\pi)=2$。这是切丛 $T\mathbb{CP}^1$ 的 Euler 数。对典范线丛 $H_1$，第 18 章给出 $\int_{\mathbb{CP}^1}c_1(H_1)=-1$，其对偶线丛的第一陈数为 $+1$。在本章的归一化下，$[\omega_{\mathrm{FS}}]/\pi=c_1(H_1^*)$。
>
> **【推导】** 检验长度可以少算一些。对于单位向量 $v$，矩阵 $\tfrac12 D_vh$ 的三行范数都等于 $1$，行间内积为零。又因为 $D_vh(\mathrm iv)=0$，$D_vh(v)=2\eta(v)$，所以 $\tfrac12D_vh$ 将垂直于 $\{v,\mathrm iv\}$ 的平面等距送到垂直于 $\eta(v)$ 的平面。另一方面 $D_v\pi$ 在该水平平面上等距。由 $D\Psi\circ D\eta=D\pi$，$\Psi$ 把长度缩为一半、定向面积缩为四分之一。

## 14.6 应用举例（译者补充）

### 量子纯态

有限维复 Hilbert 空间中的纯态对应一条复直线。选取单位代表元后，两个代表元相差单位复相位，故 $n+1$ 维纯态空间为 $\mathbb{CP}^n$。二能级情形的 Bloch 球面可取单位半径，例 14.10 的度量对应半径 $1/2$，即度量张量是单位球面度量的四分之一。

### 射影空间作为参数空间

$\mathbb C^{n+1}$ 中每个复超平面是一个非零线性泛函的核，泛函相差非零比例时给出同一个核。所以超平面的参数空间是对偶向量空间的射影化。固定一个向量，要求超平面包含它，相当于给泛函增加一个线性条件。

### 圆周作用的辛约化

令 $\omega_0=\sum_j\mathrm dx_j\wedge\mathrm dy_j$，$X(z)=\mathrm iz$ 是圆周作用生成元。直接计算得 $\iota_X\omega_0=-\mathrm d(\|z\|^2/2)$。按 $\iota_X\omega_0=-\mathrm d\mu$ 的约定，矩映射是 $\mu=\|z\|^2/2$。在等值面 $\mu=1/2$ 上取商，得到 $\mathbb{CP}^n$，而 $\omega_0$ 在等值面上的限制就是 $\pi^*\omega$。

若环境 Hamilton 函数在圆周作用下不变，它的流保持该等值面并下降到商空间；商空间的 Hamilton 流保持 $\omega$ 和体积形式 $\omega^n/n!$。这个结论来自对称性与拉回等式。

## 14.7 计算回顾

- 定理 14.2 用闭超平面与欧氏补集的长正合序列求各阶群。
- 定理 14.3 用限制与庞加莱对偶证明同一个 $2$ 次类生成整个环。
- 定理 14.8 构造 Fubini–Study 形式，推论 14.9 用它的幂给出显式代表元，例 14.10 核对黎曼球面的度量归一化。

## 本章小结

| 结果 | 内容 | 用途 |
|---|---|---|
| 定理 14.2 | $H^{2j}(\mathbb{CP}^n)=\mathbb{R}$（$0\le j\le n$），其余为零 | 一切计算的基础 |
| 定理 14.3 | $H^*(\mathbb{CP}^n)=\mathbb{R}[c]/(c^{n+1})$ | 给出各次幂的乘法 |
| 定理 14.8、推论 14.9 | Fubini–Study $\omega$ 闭，$[\omega]^j$ 是 $H^{2j}$ 的基，$\omega^n=n!\mathrm{vol}$ | 代表元与积分 |

- **概念链条**：
  - 定义 $\mathbb{CP}^n$（复直线之集、商拓扑）$\to$ 图册 $\{(U_j,h_j)\}$（式 (1)(2)）$\to$ 转移函数全纯 ⇒ 复流形。
  - 例 14.1：球极投影 $\psi_\pm$ $\to$ 转移函数 $(\overline w)^{-1}$ $\to$ 复图册 $\{\psi_-,\overline{\psi_+}\}$ $\to$ 黎曼球面 $=\mathbb{CP}^1$；Hopf 映射 $\eta$（式 (3)）$\to$ $\Psi\circ\eta=\pi$（式 (4)）$\to$ 一般 Hopf 纤维化 $\pi:S^{2n+1}\to\mathbb{CP}^n$（式 (5)(6)）。
  - 定理 14.2：长正合序列 + 引理 13.2 ⇒ $H^{2j}(\mathbb{CP}^n)=\mathbb{R}$；推论：Hopf 映射无截面。
  - 定理 14.3：$j^*$ 单射 + Poincaré 对偶 ⇒ $c^{n-1}\neq0$、$c^n\neq0$ ⇒ $H^*=\mathbb{R}[c]/(c^{n+1})$；推论：$n$ 偶时无反定向微分同胚。
  - 引理 14.4：局部截面与水平空间 $\to$ 切空间复结构；引理 14.5：$\det(rF)=|\det F|^2$ $\to$ 推论 14.6：自然定向。
  - 命题 14.7：$(g,\omega)$ 与 $\omega^m=m!\mathrm{vol}$ $\to$ 定理 14.8：Fubini–Study 形式闭、$\omega^n=n!\mathrm{vol}$ $\to$ 推论 14.9：$[\omega]^j$ 是基 $\to$ 例 14.10：$\mathrm{Vol}(\mathbb{CP}^1)=\pi$。

- **必记结论**：
  1. $\mathbb{CP}^n=S^{2n+1}/S^1$，$\dim_{\mathbb{R}}=2n$，紧、连通、可定向；$\chi(\mathbb{CP}^n)=n+1$。
  2. $H^{2j}(\mathbb{CP}^n)=\mathbb{R}$（$0\le j\le n$），其余为 $0$。
  3. $H^*(\mathbb{CP}^n)=\mathbb{R}[c]/(c^{n+1})$，$\deg c=2$。
  4. Hopf 映射 $\pi:S^{2n+1}\to\mathbb{CP}^n$ 没有截面（$n\ge1$）。
  5. $n$ 偶时 $\mathbb{CP}^n$ 无反定向微分同胚；$n$ 奇时复共轭即是（$\deg=-1$）。
  6. Fubini–Study 形式 $\omega$ 闭，$[\omega]$ 生成 $H^2$，$\omega^n=n!\mathrm{vol}$；$\mathrm{Vol}(\mathbb{CP}^1)=\pi$，$\mathbb{CP}^1$ 等距于半径 $\tfrac12$ 的球面。
  7. $\det(rF)=|\det F|^2$；$m$ 维复向量空间有自然定向，复基给出正定向实基 $(b_1,\mathrm{i}b_1,\ldots)$。

- **本章五个常见坑（自检清单）**：
  1. **把 $[z]$ 当成向量。** 齐次坐标只在相差非零复倍数下有意义；不要在 $[z]$ 上谈长度与加法。
  2. **在定理 14.2 的证明里混用 $H^*$ 与 $H^*_c$。** $\mathbb{CP}^n$ 紧故二者相同，但开补集 $\mathbb{R}^{2n}$ 必须用紧支上同调。
  3. **把 $j^*$ 的同构范围记成 $i<2n-2$。** 实际是 $i\le2n-2$（原文笔误）；少了 $i=2n-2$ 这一档，$c^{n-1}\neq0$ 就推不出来。
  4. **忘记 $[\omega]^j\neq0$ 的论证要用体积非零。** 没有 $\int\mathrm{vol}>0$，就不知道 $H^{2n}$ 的生成元是谁。
  5. **在例 14.10 里漏掉 $1/2$ 因子。** $\Psi$ 的微分矩阵是 $\operatorname{diag}(1/2,1/2)$，故拉回形式乘 $1/4$、面积是 $\pi$ 而非 $4\pi$。

- **与下一章的接口**：第 15 章把本章的两个对象推广成**丛**：
  - $\pi:S^{2n+1}\to\mathbb{CP}^n$ 成为主 $S^1$-丛，其关联线丛 $H_n=S^{2n+1}\times_{S^1}\mathbb{C}$ 是典范线丛（例 15.2）；
  - $T_p\mathbb{CP}^n$ 的复结构（引理 14.4）成为切丛 $T\mathbb{CP}^n$ 上的复结构，其 Fubini–Study 度量（定理 14.8）成为 Hermite 度量；
  - 「Hopf 映射无截面」成为「$H_n$ 非平凡」的证明（15.1 节）；
  - 闭形式 $\omega$ 与 $\omega^j$（推论 14.9）经归一化后代表 $c_1(H_n^*)$ 及其幂。
>
