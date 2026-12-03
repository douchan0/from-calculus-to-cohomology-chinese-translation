# 第 5 章 迈耶–菲托里斯序列（The Mayer–Vietoris Sequence）

> **【导读】** 到第 4 章为止，你手里只有一件真正能**算出数**的工具：庞加莱引理（定理 3.15）——星形（更一般地，可缩）开集上 $H^{p>0}=0$、$H^0=\mathbb{R}$。可你真正关心的空间几乎都不是星形的：平面挖掉原点、球面、环面、能量面，全都带洞。本章要给你一件**拼装工具**：把空间 $U$ 写成两个开集之并 $U=U_1\cup U_2$，只要 $U_1$、$U_2$、$U_1\cap U_2$ 三块的上同调已知，就有一个**长正合序列**（定理 5.2）把 $H^*(U)$ 与它们串起来——这就是迈耶–菲托里斯序列（Mayer–Vietoris sequence，简称 MV 序列）。本章的四个技术核心是：一、定理 5.1 说**形式层面**的序列 $0\to\Omega^p(U)\to\Omega^p(U_1)\oplus\Omega^p(U_2)\to\Omega^p(U_1\cap U_2)\to 0$ 正合，证明满射性时用到单位分解（附录 A）；二、定理 5.2 把它经由第 4 章的长正合序列机器，升级成上同调的长正合序列，并给出连接同态 $\partial^*$ 的显式定义；三、例 5.4 用这套机器**逐行**算出 $H^*(\mathbb{R}^2\setminus\{0\})$，这是你第一次完整地「用已知的两块 + 交集求出整体」；四、定理 5.5 说明：只要 $U$ 能被**有限个凸开集**覆盖，每个 $H^p(U)$ 都有限生成——这才使「贝蒂数」「Euler 示性数」这些数字有意义。读完之后你应该能独立完成一件以前做不到的事：**给定一个由若干块拼起来的空间，把它的上同调算出来**（本章 5.8 节用 $S^2$ 做了一次完整演示，那是书外内容，但方法与书内完全一致）。
>
> 本译本的小节标题由译者添加，只为便于导航，与原文页码没有对应关系；原文正文是连续的，没有小节。
>
> **本章在全书中的位置**：第 3 章给了「局部」的答案（可缩 $\Rightarrow$ 无洞），第 4 章给了「代数机器」（链复形、长正合序列、链同伦），本章把两者对接，得到全书第一个**真正的计算技术**。此后它无处不在：第 6 章用 MV 证明「挖掉闭集的悬垂公式」（命题 6.11），从而算出 $H^*(\mathbb{R}^n\setminus\{0\})$（定理 6.13）；第 7 章用它证明若尔当–布劳威尔分离定理；第 13 章用它造庞加莱对偶；第 21 章的托姆同构也用到覆盖和长正合序列。**如果全书只允许你带走一件计算工具，那就是本章这一件。**

## 5.1 为什么要把空间「切成两块」

先把问题摆清楚。第 3 章的庞加莱引理告诉我们：若 $U$ 星形，则
$$
H^0(U)=\mathbb{R},\qquad H^p(U)=0\quad(p>0).
$$
这条结论可以直接用于星形开集。因为它要求 $U$ 星形：$U$ 里存在一点，从这个点「一眼看穿」整个 $U$。而现实中的空间，比如
$$
\mathbb{R}^2\setminus\{0\},\qquad S^1,\qquad S^2,\qquad \mathbb{T}^2=S^1\times S^1,\qquad \mathbb{R}^3\setminus S^1,
$$
没有一个是星形的——这些空间有非零的正次数上同调。另有一些空间虽然无法沿直线收缩，正次数上同调却全部为零。 于是局面变成：

- **局部易算**：欧氏开集内每一点附近都有一个小球，小球是凸的、星形的，上面的上同调由庞加莱引理给出，全是 $0$（除 $H^0$）。
- **整体难算**：把这些小球粘起来，洞就出现了，而洞正是我们想要的。

这正是微积分里早已熟悉的一个模式。定积分在小区间上几乎不算什么，难的是「把局部信息加起来而不重复计数」；而黎曼和的加细之所以能成功，靠的是一条**可加性**：区间拆成两段，积分相加。本章要的，是上同调的**可加性**。

> **【直观】把空间想成拼图。** 你手上有一张地图 $U$，它由两张局部地图 $U_1,U_2$ 拼成，两张地图的重叠区是 $U_1\cap U_2$。如果你知道三张地图各自有几个洞（$H^*$），能不能知道整张地图有几个洞？直觉上：$U_1$ 的洞加上 $U_2$ 的洞，再**减掉**重叠区里被重复计算的部分——就像容斥原理
> $$
> \#(A\cup B)=\#A+\#B-\#(A\cap B).
> $$
> 但上同调不是「数个数」，没法直接加减；能替代加减的是**正合序列**。MV 序列就是上同调世界的容斥原理：它不给你等式，给你一条长的、环环相扣的正合序列，让你把未知的一项夹在已知的两项之间。

> **【为什么】为什么非要「两块 + 交集」，而不是「两块」？** 只看 $H^*(U_1)$ 与 $H^*(U_2)$ 是不够的，这个问题有一个干净的反例（严格说它是本章结果的一个推论，但先讲直觉）。取 $U_1,U_2$ 都是**可缩**的开集，比较两种具体的覆盖。
> - 交集成一块（两个圆盘部分重叠）：$U=U_1\cup U_2$ 可缩，$H^1=0$；
> - 交集分成两块（例 5.4 的两个开集各挖掉一条相反的闭半轴）：$U$ 是穿孔平面，$H^1(U)\cong\mathbb{R}$。
>
> 两种情形下 $H^*(U_1)$ 与 $H^*(U_2)$ **完全一样**（都是 $\mathbb{R},0,0,\ldots$），可整体 $H^1$ 一个为 $0$、一个为 $\mathbb{R}$。所以**只看两块必然失败**，「怎么粘的」这条信息必须被记录下来，它体现在交集的上同调以及两边的限制映射中。这就是序列里为什么一定要出现交集这一项——**交集就是粘合的数据**。这个想法在第 5.8 节的球面算例和第 6 章命题 6.11 里会反复出现：切法选得好不好，就看交集是否容易算。

> **【与后文】本章只讲「两块」，但工具可以迭代。** 定理 5.5 的证明就是迭代：$r$ 块的情形化为「$r-1$ 块的并」与「第 $r$ 块」两块的情形，而它们的交集是 $r-1$ 个凸集之并。所以「切成两块」不是限制，而是归纳步。第 5.9 节简述多个交集同时参与计算的情形。

> **【补充】** 这条序列的名称来自 Mayer 与 Vietoris 关于两个复形的并的研究。Mayer 于 1929 年处理了贝蒂数，Vietoris 于 1930 年论述了同调群。这里研究的是微分形式的上同调，单位分解给出了所需的延拓。见 [Mayer 的原文](https://doi.org/10.1007/BF02307601) 和 [Vietoris 的原文](https://doi.org/10.1007/BF01696765)。

## 5.2 定理 5.1：形式层面的短正合序列

先把「切」这件事在**形式**层面写清楚。设 $U_1,U_2\subseteq\mathbb{R}^n$ 是开集，
$$
U=U_1\cup U_2,
$$
并记四个包含映射
$$
i_\nu:U_\nu\hookrightarrow U,\qquad j_\nu:U_1\cap U_2\hookrightarrow U_\nu\qquad(\nu=1,2).
$$
每个包含都诱导拉回（第 3 章定义 3.10）：$i_\nu^*:\Omega^p(U)\to\Omega^p(U_\nu)$、$j_\nu^*:\Omega^p(U_\nu)\to\Omega^p(U_1\cap U_2)$。直观上，$i_\nu^*$ 就是「把 $U$ 上的形式限制到 $U_\nu$ 上」，$j_\nu^*$ 就是「再限制到重叠区」。

**定理 5.1**　设 $U_1,U_2\subseteq\mathbb{R}^n$ 是开集，$U=U_1\cup U_2$。对 $\nu=1,2$，令 $i_\nu:U_\nu\to U$ 与 $j_\nu:U_1\cap U_2\to U_\nu$ 为相应的包含映射。则序列
$$
0\longrightarrow\Omega^p(U)\xrightarrow{\ I^p\ }\Omega^p(U_1)\oplus\Omega^p(U_2)\xrightarrow{\ J^p\ }\Omega^p(U_1\cap U_2)\longrightarrow 0
$$
正合，其中
$$
I^p(\omega)=\bigl(i_1^*(\omega),\,i_2^*(\omega)\bigr),\qquad J^p(\omega_1,\omega_2)=j_1^*(\omega_1)-j_2^*(\omega_2).
$$

*证明.*　先记下一个将在全章反复使用的公式。设 $\phi:V\to W$ 是光滑映射，$\omega=\sum_I f_I\,\mathrm{d}x_I\in\Omega^p(W)$，则由第 3 章定理 3.12，
$$
\Omega^p(\phi)(\omega)=\phi^*(\omega)=\sum_I (f_I\circ\phi)\,\mathrm{d}\phi_{i_1}\wedge\cdots\wedge \mathrm{d}\phi_{i_p}.
$$
特别地，若 $\phi$ 是 $\mathbb{R}^n$ 中开集的包含映射，即 $\phi_i(x)=x_i$，则 $\mathrm{d}\phi_{i_1}\wedge\cdots\wedge \mathrm{d}\phi_{i_p}=\mathrm{d}x_{i_1}\wedge\cdots\wedge \mathrm{d}x_{i_p}$。于是
$$
\phi^*(\omega)=\sum_I (f_I\circ\phi)\,\mathrm{d}x_I. \qquad (1)
$$
下面把 (1) 用于 $\phi=i_\nu,j_\nu$（$\nu=1,2$）。

**第一步：$I^p$ 是单射。** 由 (1)，$I^p(\omega)=0$ 意味着 $i_1^*(\omega)=0$ 且 $i_2^*(\omega)=0$，而
$$
i_\nu^*(\omega)=\sum_I (f_I\circ i_\nu)\,\mathrm{d}x_I
$$
为零当且仅当对每个多重指标 $I$ 都有 $f_I\circ i_\nu=0$。然而 $f_I\circ i_1=0$ 与 $f_I\circ i_2=0$ 合起来推出 $f_I$ 在整个 $U$ 上为零，因为 $U_1$ 与 $U_2$ 覆盖 $U$。故 $\omega=0$。

**第二步：$\operatorname{Ker}J^p=\operatorname{Im}I^p$。** 先验证 $\operatorname{Im}I^p\subseteq\operatorname{Ker}J^p$。对 $\omega\in\Omega^p(U)$，
$$
J^p\circ I^p(\omega)=j_1^*i_1^*(\omega)-j_2^*i_2^*(\omega)=j^*(\omega)-j^*(\omega)=0,
$$
其中 $j:U_1\cap U_2\to U$ 是包含映射。这里用到的是恒等式 $i_\nu\circ j_\nu=j$，以及拉回的函子性 $(i_\nu\circ j_\nu)^*=j_\nu^*\circ i_\nu^*$（第 3 章定理 3.12）。

为证反向包含，取两个 $p$ 形式 $\omega_\nu\in\Omega^p(U_\nu)$，写成
$$
\omega_1=\sum_I f_I\,\mathrm{d}x_I,\qquad \omega_2=\sum_I g_I\,\mathrm{d}x_I .
$$
设 $J^p(\omega_1,\omega_2)=0$，即 $j_1^*(\omega_1)=j_2^*(\omega_2)$。由 (1)，这等价于
$$
f_I\circ j_1=g_I\circ j_2,
$$
也就是
$$
f_I(x)=g_I(x),\qquad x\in U_1\cap U_2 .
$$
于是可以定义函数 $h_I:U\to\mathbb{R}$ 为
$$
h_I(x)=
\begin{cases}
f_I(x), & x\in U_1,\\
g_I(x), & x\in U_2 .
\end{cases}
$$
它**良定义**（在重叠区两个定义一致），并且**光滑**——因为 $U_1,U_2$ 是 $U$ 的开覆盖，而光滑性是局部性质：在 $U_1$ 内 $h_I$ 等于光滑函数 $f_I$，在 $U_2$ 内等于光滑函数 $g_I$。令 $\omega=\sum_I h_I\,\mathrm{d}x_I\in\Omega^p(U)$，则 $I^p(\omega)=(\omega_1,\omega_2)$。故 $\operatorname{Ker}J^p\subseteq\operatorname{Im}I^p$。

**第三步：$J^p$ 是满射。** 这一步是全部困难所在，也是单位分解出场的地方。取从属于覆盖 $\{U_1,U_2\}$ 的单位分解（附录 A，定理 A.1）$\{p_1,p_2\}$，即光滑函数
$$
p_\nu:U\to[0,1],\qquad \nu=1,2,
$$
满足 $\operatorname{supp}_U(p_\nu)\subseteq U_\nu$，且对一切 $x\in U$ 有 $p_1(x)+p_2(x)=1$。

设 $f:U_1\cap U_2\to\mathbb{R}$ 光滑。用 $\{p_1,p_2\}$ 把 $f$ 分别「推」到 $U_1$ 与 $U_2$ 上去。因为 $\operatorname{supp}_U(p_1)\cap U_2\subseteq U_1\cap U_2$，可以定义
$$
f_2(x)=
\begin{cases}
-f(x)p_1(x), & x\in U_1\cap U_2,\\
0, & x\in U_2\setminus\operatorname{supp}_U(p_1);
\end{cases}
$$
类似地定义
$$
f_1(x)=
\begin{cases}
f(x)p_2(x), & x\in U_1\cap U_2,\\
0, & x\in U_1\setminus\operatorname{supp}_U(p_2).
\end{cases}
$$
注意当 $x\in U_1\cap U_2$ 时 $f_1(x)-f_2(x)=f(x)\bigl(p_2(x)+p_1(x)\bigr)=f(x)$。

对微分形式 $\omega\in\Omega^p(U_1\cap U_2)$，$\omega=\sum_I f_I\,\mathrm{d}x_I$，把上述构造逐分量地用于每个函数 $f_I:U_1\cap U_2\to\mathbb{R}$，得到函数 $f_{I,\nu}:U_\nu\to\mathbb{R}$，从而得到微分形式
$$
\omega_\nu=\sum_I f_{I,\nu}\,\mathrm{d}x_I\in\Omega^p(U_\nu).
$$
按此选取，$J^p(\omega_1,\omega_2)=\omega$。$\square$

> **【为什么】** 同一个整体形式限制到两块后，在交集上得到相同的形式。用差值 $j_1^*\omega_1-j_2^*\omega_2$ 判断两者是否一致，恰好使 $J^pI^p=0$。证明满射时，$fp_2$ 在 $U_1$ 内补零，$-fp_1$ 在 $U_2$ 内补零，差值为 $f(p_2+p_1)=f$。

> **【推导】第三步里那些「显然光滑」的地方，到底用了什么？** 原文只写「我们定义一个光滑函数」，省略了三件事：
>
> 1. **良定义。** 定义 $f_2$ 的两块区域是 $U_1\cap U_2$ 与 $U_2\setminus\operatorname{supp}_U(p_1)$。要检查它们覆盖 $U_2$：设 $x\in U_2$。若 $x\notin U_2\setminus\operatorname{supp}_U(p_1)$，即 $x\in\operatorname{supp}_U(p_1)\cap U_2\subseteq U_1\cap U_2$，则 $x$ 落在第一块里。故两块之并是 $U_2$。要检查两个定义在交叠处一致：在 $\bigl(U_1\cap U_2\bigr)\cap\bigl(U_2\setminus\operatorname{supp}_U(p_1)\bigr)$ 上，$x\notin\operatorname{supp}_U(p_1)$，而 $p_1$ 在 $U\setminus\operatorname{supp}_U(p_1)$ 这个开集上恒为零，故 $f_2(x)=-f(x)\cdot 0=0$，与第二个定义一致。
> 2. **光滑。** $U_2$ 被两个**开**集 $U_1\cap U_2$ 与 $U_2\setminus\operatorname{supp}_U(p_1)$ 覆盖（后者是开集，因为支集按定义是闭集），在每个开集上 $f_2$ 分别是两个光滑函数的限制。光滑性是局部性质，故 $f_2$ 在 $U_2$ 上光滑。**这里「开覆盖」是本质的**：沿闭集拼接时，边界处仅有函数值一致还不足以保证导数一致（见下面的【易错点】）。
> 3. **支集条件为什么保证「推过去」合法。** $f$ 只在 $U_1\cap U_2$ 上有定义，而 $-f p_1$ 要在 $U_2$ 上成为一个函数，就必须在 $U_2\setminus(U_1\cap U_2)$ 上「接上 $0$」。每个这类点都有开邻域与 $p_1$ 的支集不交，故 $-fp_1$ 在交集上靠近该点的部分恒为零，可以光滑补零。**换个说法：$p_1$ 是「把 $U_1$ 边界的痕迹擦掉」的权重。** 这就是单位分解在几何上真正起的作用——它不是「平均分配」，而是**支集控制**（partition of unity 的支集保证光滑补零，权重之和为一保证能够恢复 $f$）。

> **【译注】** 原书第 33–34 页的证明有几处容易妨碍阅读的排印错误。
> - 第 33 页的 $i^*(\nu)$ 应为 $i_\nu^*(\omega)$，$J^p I^p$ 中限制相减的顺序也应服从 $J^p$ 的定义。
> - 第 34 页开头要求 $J^p(\omega_1,\omega_2)=0$。局部系数因此一致，可以先定义整体形式 $\sum_I h_I\,\mathrm{d}x_I$，再验证 $I^p(\sum_I h_I\,\mathrm{d}x_I)=(\omega_1,\omega_2)$。原书首句把整体形式送入 $J^p$，并在定义 $h_I$ 之前就用了它。每个 $h_I$ 的靶为 $\mathbb{R}$。
> - 单位分解写作 $\{p_1,p_2\}$，每个系数的值域是 $[0,1]$。若只取 $0,1$，则在每个连通分支上恒定，便无法处理连通且两块都是真子集的覆盖。

> **【易错点】** 两个坑。
> - **「正合」不是「每项都同构」。** 定理 5.1 说的是「核 = 前一项的像」，四段各有内容：左端 $0\to$ 表示 $I^p$ 单射；中间表示 $\operatorname{Ker}J^p=\operatorname{Im}I^p$；右端 $\to 0$ 表示 $J^p$ 满射。初学者常把「短正合」误读成某一支箭头是同构。推论 5.3 中 $I^p$ 是同构，因为交集为空，最后一个向量空间为零。
> - **两个方向用的工具完全不同。** 单射性与 $\operatorname{Ker}=\operatorname{Im}$ 用到两块覆盖整体，以及光滑性可以在开集上检查；**满射性只用到单位分解**。这个分工在后面证明正合性时会被反复借用：哪一步用覆盖、哪一步用单位分解，要分得清。第 5.3 节专门讲这件事。

## 5.3 单位分解：把重叠区的数据「分给」两边（附录 A）

上一节的第三步是全章唯一非平凡的地方，值得单独停下来看清楚。它背后的技术叫**单位分解**（partition of unity），本书在附录 A 里系统处理。这里把那几条结论抄下来，并说清它们在定理 5.1 里各自承担什么。

**定理 A.1**（光滑单位分解）　设 $U\subseteq\mathbb{R}^n$ 开，$\mathcal{V}=(V_i)_{i\in I}$ 是 $U$ 的一个开覆盖。则存在光滑函数 $\varphi_i:U\to[0,1]$（$i\in I$）满足：

(i) $\operatorname{supp}_U(\varphi_i)\subseteq V_i$ 对一切 $i\in I$；

(ii) 每个 $x\in U$ 都有一个邻域 $W$，使得只有有限多个 $\varphi_i$ 在 $W$ 上不取零值；

(iii) 对每个 $x\in U$ 有 $\sum_{i\in I}\varphi_i(x)=1$。

满足 (ii) 的函数族称为**局部有限的**（locally finite）；条件 (ii) 保证了 (iii) 中的和是良定义的光滑函数。这里的**支集**（support）定义为
$$
\operatorname{supp}_U(f)=\overline{\{x\in U\mid f(x)\neq 0\}},
$$
其中横线表示在 $U$ 的诱导拓扑中取闭包。若 $U$ 是 $\mathbb{R}^n$ 中的开集，则 $U\setminus\operatorname{supp}_U(f)$ 是 $U$ 中使 $f$ 消失的最大开子集。

> **【为什么】为什么定理 5.1 的满射性离不开它？** 设想不用单位分解，直接「硬粘」：$f$ 定义在 $U_1\cap U_2$ 上，要把它变成 $U_1$ 上的形式，最自然的想法是「在 $U_1\cap U_2$ 上取 $f$，在 $U_1\setminus(U_1\cap U_2)$ 上取 $0$」。问题是这**不是** $U_1$ 上的光滑函数：在重叠区的边界（即 $\partial(U_1\cap U_2)\cap U_1$，一般非空）上，$f$ 通常不趋于零，于是拼接处会跳断。
>
> 更糟的是，即使 $f$ 在边界附近已经为零（比如 $f$ 有紧支集），可以把它补零到 $U_1$，并取 $U_2$ 上的形式为零。对一般形式，单位分解把它切成可以分别补零的两部分。切开的工具就是乘一个权重函数 $p_\nu$：$p_2\omega$ 可在 $U_1$ 内补零，$-p_1\omega$ 可在 $U_2$ 内补零，而 $p_1+p_2=1$ 保证两片之差还原出 $\omega$。
>
> 所以单位分解在定理 5.1 里承担的是**两件不同的事**，缺一不可：
> 1. **支集控制**（条件 (i)）：保证 $p_\nu$ 在「不属于 $V_\nu$ 的地方」为零，从而使 $f p_\nu$ 可以无矛盾地补零，成为另一块开集上的整体函数。
> 2. **求和为一**（条件 (iii)）：保证切开之后能原样拼回，即 $f_1-f_2=f$。
>
> 顺带一提，(ii) 在只有两块时自动成立（只有 $p_1,p_2$ 两个函数），但一般覆盖时它是必需的，否则 $\sum\varphi_i$ 根本不是函数。

> **【例子】一个真的能写出来的单位分解。** 定理 A.1 只说「存在」，读者常问「到底长什么样」。对例 5.4 的覆盖 $\{U_1,U_2\}$ 可以显式写出一对，而且这对函数恰好就是 5.6 节积分计算里需要的那一对。令
> $$
> g(x)=\frac{x_1}{\sqrt{x_1^2+x_2^2}}\qquad(x\neq 0),
> $$
> 即 $g=\cos\theta$（$\theta$ 是极角）。$g$ 在 $\mathbb{R}^2\setminus\{0\}$ 上光滑（分母恒正），取值在 $[-1,1]$。取附录 A 推论 A.3 的光滑阶跃函数 $\psi:\mathbb{R}\to[0,1]$：$t\le-\tfrac12$ 时 $\psi(t)=0$，$t\ge\tfrac12$ 时 $\psi(t)=1$。定义
> $$
> p_2(x)=\psi\bigl(g(x)\bigr),\qquad p_1(x)=1-p_2(x).
> $$
> 于是 $p_1+p_2=1$ 自动成立。检查支集：$p_2\neq0$ 蕴含 $g>-\tfrac12$，即 $\cos\theta>-\tfrac12$。其闭包包含在 $\{g\ge-\tfrac12\}$ 中，仍避开负半轴，故 $\operatorname{supp}(p_2)\subseteq U_2$。同理 $p_1\neq0$ 蕴含 $g<\tfrac12$，即 $\theta\in(\pi/3,5\pi/3)$，不含正半轴，故 $\operatorname{supp}(p_1)\subseteq U_1$。
>
> 更有用的是它在两个「端点」处的值：$\theta\to0$ 时 $g\to1$，故 $p_2=1$、$p_1=0$；$\theta\to\pi$ 时 $g\to-1$，故 $p_2=0$、$p_1=1$。这正是 5.6 节算 $\int_\gamma\tau$ 时用到的两条：**$p_2$ 在正半轴附近为 $1$、在负半轴附近为 $0$**，且这不是碰巧，而是支集条件的必然（$p_1$ 在正半轴附近必须为零，$p_2$ 在负半轴附近必须为零）。所以那个积分值 $1$ 是**拓扑给死的**，不随单位分解的选择而变。这个例子值得抄在笔记上：它是「单位分解」从一个抽象存在性定理变成你手里一件工具的最短路径。

> **【补充】** 在两块覆盖上，每个次数 $p$ 的形式可借助单位分解写成两块上形式的限制之差，这正是定理 5.1 的满射性。多个开集时，可把各重交集的限制映射排成 Čech 复形，单位分解给出类似的收缩。计算空间的上同调还需要把这组限制映射与外微分一起使用，见 5.9 节。

> **【易错点】** 三处。
> - 「$\operatorname{supp}\subseteq V_i$」比「在 $V_i$ 外为零」**强**：支集是闭包，所以 $V_i$ 的边界附近也必须有「缓冲区」。这正是附录 A 的证明要用「球覆盖 + 加细」的原因（命题 A.6）。
> - 单位分解**依赖覆盖**：换一个覆盖就换一套 $\{p_\nu\}$。所以定理 5.1 里由 $J^p$ 的满射性得到的 $\omega_\nu$ **不是典范的**，会随 $\{p_1,p_2\}$ 的选择而变。好在上同调层面 $\partial^*$ 与选择无关（见 5.4 节的良定义性证明）——这是「链层面不典范、上同调层面典范」的典型例子。
> - 单位分解的存在性要求**开覆盖**与**流形（仿紧性）**。$\mathbb{R}^n$ 的开集自动满足（附录 A 的证明只用到了 $\mathbb{R}^n$ 的第二可数性与 $\sigma$-紧性）。到了第 8 章的流形，由 Hausdorff 和第二可数等假设推出仿紧性，可以继续使用光滑单位分解，第 9 章起你会反复用到它。

> **【与后文】** 附录 A 里还有三条结论在本书后面被反复引用，这里一并记住位置：**推论 A.3**（对 $a<b$ 存在光滑 $\psi:\mathbb{R}\to[0,1]$ 使 $t\le a$ 时 $\psi=0$、$t\ge b$ 时 $\psi=1$，即「平滑阶跃函数」）会在第 6 章引理 6.6 与第 9 章构造「bump 形式」时使用；**引理 A.7**（欧氏空间中的闭集 $A\subseteq U$ 时存在光滑 $\psi$ 在 $A$ 上为 $1$、支集含于 $U$）用于把局部定义的构造延拓成整体；**引理 A.9**（光滑逼近的逐点误差可由连续正函数控制。若连续映射在指定闭集的一个邻域内已经光滑，可在闭集上保持原值）用于第 6 章引理 6.6，把连续同伦磨光。

## 5.4 定理 5.2：长正合序列与连接同态 $\partial^*$

定理 5.1 是**形式层面**的短正合序列。要把它变成上同调的信息，需要第 4 章的机器。原书的推导只有四行，我们把它拆开。

首先，$I$ 与 $J$ 是**链映射**（第 4 章定义 4.2）：把它们按次数 $p$ 拼起来，得
$$
I:\Omega^*(U)\to\Omega^*(U_1)\oplus\Omega^*(U_2),\qquad
J:\Omega^*(U_1)\oplus\Omega^*(U_2)\to\Omega^*(U_1\cap U_2),
$$
而第 3 章定理 3.12(iii) 说拉回与外微分交换，即 $\mathrm{d}\phi^*=\phi^*\mathrm{d}$。于是
$$
I^{p+1}\circ\mathrm{d}=\mathrm{d}\circ I^p,\qquad J^{p+1}\circ\mathrm{d}=\mathrm{d}\circ J^p,
$$
因为 $I,J$ 都是「逐分量拉回」。故 $I,J$ 确实是链映射；又由定理 5.1，逐次 $p$ 都正合，于是
$$
0\longrightarrow\Omega^*(U)\xrightarrow{\ I\ }\Omega^*(U_1)\oplus\Omega^*(U_2)\xrightarrow{\ J\ }\Omega^*(U_1\cap U_2)\longrightarrow 0
$$
是**链复形的短正合序列**。第 4 章定理 4.9（长正合序列定理）立刻给出上同调的长正合序列。最后，直和复形的核和像分别按两分量取直和，因此
$$
H^p\bigl(\Omega^*(U_1)\oplus\Omega^*(U_2)\bigr)=H^p(U_1)\oplus H^p(U_2).
$$
于是我们证明了：

**定理 5.2**（迈耶–菲托里斯）　设 $U_1,U_2\subseteq\mathbb{R}^n$ 是开集，$U=U_1\cup U_2$。则存在上同调向量空间的正合序列
$$
\cdots\longrightarrow H^p(U)\xrightarrow{\ I^*\ }H^p(U_1)\oplus H^p(U_2)\xrightarrow{\ J^*\ }H^p(U_1\cap U_2)\xrightarrow{\ \partial^*\ }H^{p+1}(U)\longrightarrow\cdots
$$
其中
$$
I^*([\omega])=\bigl(i_1^*([\omega]),\,i_2^*([\omega])\bigr),\qquad
J^*([\omega_1],[\omega_2])=\bigl[j_1^*(\omega_1)-j_2^*(\omega_2)\bigr],
$$
记号同定理 5.1。

> **【直观】这条序列在说什么？** 把它读成一句「流量守恒」的话。设想上同调类是某种「守恒量」，那么：
> - $I^*$：整体 $U$ 上的守恒量，限制到 $U_1$ 与 $U_2$ 上，得到一对局部的守恒量。正合性说：**一对局部量来自整体，当且仅当它们不产生矛盾**（核 = 像）。
> - $J^*$：一对局部量送到重叠区，取「差」。正合性说：**差的像恰好是被连接同态送到零的重叠区上同调类**。
> - $\partial^*$：一个重叠区的类在整体空间中给出高一阶的类。它给出零类，当且仅当它已经是两块上闭形式的限制之差。
>
> 于是「整体有几个洞」被拆成三个可分别考察的问题：两块各自有几个洞、重叠区有几个洞、以及重叠区的洞如何「升次」成整体的洞。$\partial^*$ 就是那个升次的机器。

> **【为什么】$\partial^*$ 只能升次，不能降次？** 因为它是把重叠区上的闭形式拆成两块上闭形式之差的障碍。具体看下面的构造：给定重叠区上闭的 $p$ 形式 $\omega$，我们把它拆成两块 $\omega_1,\omega_2$；它们各自未必闭，但**差**是闭的（因为差等于 $\omega$）。于是 $\mathrm{d}\omega_1$ 与 $\mathrm{d}\omega_2$ 在重叠区上相等，可以粘成整体上的一个 $(p+1)$ 形式 $\tau$。$\tau$ 的次数比 $\omega$ 高一次，是因为它把「$\omega_\nu$ 不闭的程度」记录了下来，而 $\mathrm{d}$ 升一次。**这不是技巧，而是 $\mathrm{d}$ 的次数的直接后果**：这里的连接同态升次，是因为定义中要对提升的形式作一次外微分。第 4 章的长正合序列里 $\partial^*$ 一律升次，也是同一个道理。

> **【推导】$\partial^*$ 的显式定义与验证。** 原文只引用定理 4.9 与「定义 4.5」，把 $\partial^*$ 的具体公式留给读者。这里完整写出。
>
> **定义。** 设 $[\omega]\in H^p(U_1\cap U_2)$，$\omega$ 是闭的 $p$ 形式。由定理 5.1 的满射性，取 $\omega_\nu\in\Omega^p(U_\nu)$ 使
> $$
> j_1^*(\omega_1)-j_2^*(\omega_2)=\omega . \qquad (4)
> $$
> 对 (4) 取 $\mathrm{d}$，并用 $j_\nu^*\mathrm{d}=\mathrm{d}j_\nu^*$：
> $$
> j_1^*(\mathrm{d}\omega_1)-j_2^*(\mathrm{d}\omega_2)=\mathrm{d}\omega=0,
> $$
> 即 $j_1^*(\mathrm{d}\omega_1)=j_2^*(\mathrm{d}\omega_2)$，故 $(\mathrm{d}\omega_1,\mathrm{d}\omega_2)\in\operatorname{Ker}J^{p+1}$。由定理 5.1 的正合性，存在**唯一**的 $\tau\in\Omega^{p+1}(U)$ 使
> $$
> i_1^*(\tau)=\mathrm{d}\omega_1,\qquad i_2^*(\tau)=\mathrm{d}\omega_2 . \qquad (5)
> $$
> （唯一性来自 $I^{p+1}$ 的单射性。）定义
> $$
> \partial^*[\omega]=[\tau]\in H^{p+1}(U).
> $$
>
> **验证 1：$\tau$ 闭。** 拉回与外微分交换，故
> $$
> i_1^*(\mathrm{d}\tau)=\mathrm{d}(i_1^*\tau)=\mathrm{d}\mathrm{d}\omega_1=0,
> $$
> 同理 $i_2^*(\mathrm{d}\tau)=0$。由 $I^{p+2}$ 的单射性与 $U=U_1\cup U_2$，得 $\mathrm{d}\tau=0$。故 $[\tau]$ 有意义。
>
> **验证 2：与 $\omega$ 的代表元无关。** 若把 $\omega$ 换成 $\omega+\mathrm{d}\eta$（$\eta\in\Omega^{p-1}(U_1\cap U_2)$），取 $\eta_\nu\in\Omega^{p-1}(U_\nu)$ 使 $j_1^*\eta_1-j_2^*\eta_2=\eta$（定理 5.1 的满射性），则
> $$
> j_1^*(\omega_1+\mathrm{d}\eta_1)-j_2^*(\omega_2+\mathrm{d}\eta_2)=\omega+\mathrm{d}\eta,
> $$
> 即 $(\omega_1+\mathrm{d}\eta_1,\omega_2+\mathrm{d}\eta_2)$ 是新代表元的一个分解。但 $\mathrm{d}(\omega_\nu+\mathrm{d}\eta_\nu)=\mathrm{d}\omega_\nu$，故 (5) 给出的 $\tau$ 一字不变：$\partial^*[\omega+\mathrm{d}\eta]=\partial^*[\omega]$。
>
> **验证 3：与分解 (4) 的选择无关。** 设 $(\omega_1',\omega_2')$ 是另一个分解。则
> $$
> j_1^*(\omega_1'-\omega_1)-j_2^*(\omega_2'-\omega_2)=0,
> $$
> 即 $(\omega_1'-\omega_1,\omega_2'-\omega_2)\in\operatorname{Ker}J^p=\operatorname{Im}I^p$。于是存在 $\beta\in\Omega^p(U)$ 使 $i_\nu^*\beta=\omega_\nu'-\omega_\nu$（$\nu=1,2$）。对相应的 $\tau'$：
> $$
> i_\nu^*(\tau'-\tau)=\mathrm{d}\omega_\nu'-\mathrm{d}\omega_\nu=\mathrm{d}i_\nu^*\beta=i_\nu^*(\mathrm{d}\beta),
> $$
> 再次由 $I^{p+1}$ 的单射性得 $\tau'-\tau=\mathrm{d}\beta$，故 $[\tau']=[\tau]$。$\square$
>
> 注意验证 3 用到的是**同一个** $\beta$ 限制到两块上，这里恰好是定理 5.1 的中间正合性在起作用——四个箭头的信息被用了三次，这就是「一条正合序列顶四个论证」的意思。
>
> **验证 4：三处正合性。** 设 $[\omega]\in H^p(U_1\cap U_2)$，$[\omega_\nu]\in H^p(U_\nu)$，$[\tau]\in H^{p+1}(U)$。
> - $\operatorname{Im}I^*=\operatorname{Ker}J^*$：$J^*I^*=0$ 显然（链层面 $J^pI^p=0$）。反之设 $J^*[\omega_1,\omega_2]=0$，即 $j_1^*\omega_1-j_2^*\omega_2=\mathrm{d}\eta$，$\eta\in\Omega^{p-1}(U_1\cap U_2)$。取 $\eta_\nu$ 使 $j_1^*\eta_1-j_2^*\eta_2=\eta$，则 $\tilde\omega_\nu=\omega_\nu-\mathrm{d}\eta_\nu$ 满足 $j_1^*\tilde\omega_1=j_2^*\tilde\omega_2$，从而（$\operatorname{Ker}J^p=\operatorname{Im}I^p$）存在 $\beta\in\Omega^p(U)$ 使 $i_\nu^*\beta=\tilde\omega_\nu$。由两块上的限制都闭可知 $\beta$ 闭，于是 $I^*[\beta]=[\tilde\omega_1,\tilde\omega_2]=[\omega_1,\omega_2]$。
> - $\operatorname{Ker}\partial^*=\operatorname{Im}J^*$：若 $[\omega]=J^*[\omega_1,\omega_2]$，则取分解 (4) 后 $\mathrm{d}\omega_\nu=0$，故 $\tau=0$，$\partial^*[\omega]=0$。反之设 $\partial^*[\omega]=0$，即 (5) 中的 $\tau=\mathrm{d}\beta$，$\beta\in\Omega^p(U)$。令 $\tilde\omega_\nu=\omega_\nu-i_\nu^*\beta$。则 $\mathrm{d}\tilde\omega_\nu=\mathrm{d}\omega_\nu-i_\nu^*\mathrm{d}\beta=i_\nu^*\tau-i_\nu^*\tau=0$，且
> $$
> j_1^*\tilde\omega_1-j_2^*\tilde\omega_2=\omega-\bigl(j_1^*i_1^*\beta-j_2^*i_2^*\beta\bigr)=\omega,
> $$
> 因为 $j_\nu^*i_\nu^*=j^*$ 对 $\nu=1,2$ 都成立（两项相同，相减为零）。故 $[\omega]=J^*[\tilde\omega_1,\tilde\omega_2]$。
> - $\operatorname{Im}\partial^*=\operatorname{Ker}I^*$：$I^*\partial^*[\omega]=[i_\nu^*\tau]=[\mathrm{d}\omega_\nu]=0$。反之设 $I^*[\tau]=0$，即 $i_\nu^*\tau=\mathrm{d}\omega_\nu$ 对某 $\omega_\nu\in\Omega^p(U_\nu)$。令 $\omega=j_1^*\omega_1-j_2^*\omega_2$。则 $\mathrm{d}\omega=j_1^*i_1^*\tau-j_2^*i_2^*\tau=0$，故 $[\omega]\in H^p(U_1\cap U_2)$，而按定义 $\partial^*[\omega]=[\tau]$。

> **【常见困惑】三个读者一定会问的问题。**
>
> **问：满射性的证明为什么要做补零？** 给定交集上的形式，直接在交集外赋值为零可能不连续。先用权重使它在需要补零的边界附近消失，两个延拓便能保持光滑。
>
> **问：MV 序列里为什么没有 $\mathrm{d}$？$\partial^*$ 与 $\mathrm{d}$ 是什么关系？** 答：$\mathrm{d}$ 已经被「用掉」了两次。第一次是在**链层面**：短正合序列 $0\to\Omega^*(U)\to\Omega^*(U_1)\oplus\Omega^*(U_2)\to\Omega^*(U_1\cap U_2)\to 0$ 的三项都是**复形**，$\mathrm{d}$ 在每一项里都作用，而 $I,J$ 与 $\mathrm{d}$ 交换（这就是「链映射」）。第二次是在**取上同调**时：$\mathrm{d}$ 被商掉了（$H^p=\operatorname{Ker}\mathrm{d}/\operatorname{Im}\mathrm{d}$），所以上同调层面的序列里不再出现 $\mathrm{d}$。$\partial^*$ 则是「$\mathrm{d}$ 的残余」：它记录的是「$\mathrm{d}$ 在局部可解、但整体的解拼不起来」的障碍。用一句话概括：**$\partial^*$ 是「从 $\mathrm{d}\omega_\nu$ 粘出的整体形式」这个操作在上同调上的名字**（见 (5) 式）。构造中使用 $\mathrm{d}^2=0$，由此可知 $\tau$ 闭。
>
> **问：既然 $H^p(U)$ 与 $H^p(U_1)\oplus H^p(U_2)$ 之间有那么自然的映射 $I^*$，为什么不干脆说整体上同调是两块的直和（或至少是子空间）？** 答：因为**「粘合」会创造新的类，也会消灭旧的类**。创造：例 5.4 的 $H^1(\mathbb{R}^2\setminus\{0\})=\mathbb{R}$，而两块 $U_1,U_2$ 的 $H^1$ 都是 $0$——整体比两块之和**多**出一个洞。消灭：$\mathbb{R}^2$ 被两个挖点平面 $V_1,V_2$ 覆盖时，两块各有一个洞，但整体 $\mathbb{R}^2$ 没有洞——两块的类经 $J^*$ 单射到交集的 $H^1$（见 5.6 节末的反用算例）。所以既不是直和也不是子空间，而是被一条长正合序列**精确地控制着**。**「正合」就是「差多少」的严格说法。**

> **【易错点】四个。**
> - **$\partial^*$ 不是微分。** $\mathrm{d}$ 在同一空间的不同次数之间作用（$\Omega^p\to\Omega^{p+1}$），而 $\partial^*$ 在交集与并集的上同调之间作用（$H^p(U_1\cap U_2)\to H^{p+1}(U)$）。写成 $\partial^*$ 而不是 $\mathrm{d}^*$，正是为了提醒你这点。
> - **符号依赖两块的次序。** 若交换 $U_1,U_2$，则 $J^p$ 变号（差号反了），于是 $\partial^*$ 也变号。所以「MV 序列」严格说是「MV 序列 + 两块的一个排序」。这个看似琐碎的观察在第 6 章补遗 6.12 里变成主角：反射 $R$ 交换两块，于是 $\partial^*$ 与 $R^*$ 的交换关系里出现一个 $(-1)$，最终给出 $H^{n-1}(\mathbb{R}^n\setminus\{0\})$ 上「反射作用为 $-1$」这条结论。
> - **正合序列 ≠ 同构，这就是「扩张问题」。** 由正合性你只能得到
> $$
> 0\to\operatorname{Coker}\bigl(H^p(U_1)\oplus H^p(U_2)\to H^p(U_1\cap U_2)\bigr)\to H^{p+1}(U)\to\ker\bigl(H^{p+1}(U_1)\oplus H^{p+1}(U_2)\to H^{p+1}(U_1\cap U_2)\bigr)\to 0
> $$
> 短正合，即 $H^{p+1}(U)$ 是「余核」被「核」**扩张**出来的：这里的短正合序列在实向量空间中总能分裂。两端的核与余核一旦算定，中间项就同构于它们的直和。通常要选补空间才能得到这个同构。选定次数后，仅有三块空间的维数还不能确定限制之差的秩。
> - **$p<0$ 的约定。** 本书约定 $H^p(U)=0$（$p<0$），于是 MV 序列在 $p=-1$ 处自然终止，成为 $0\to H^0(U)\to\cdots$。例 5.4 里会用到这一点。

### MV 序列的自然性（一个常用但常被忽略的性质）

上面把 MV 序列当成「一个空间的三块之间的等式」。实际使用时，你常常要比较**两个不同空间**的 MV 序列——例如把 $U$ 上的计算「搬」到微分同胚的 $V$ 上，或者在证明里对覆盖做形变。这时需要的是**自然性**。

**命题（书外，MV 的自然性）**　设 $U=U_1\cup U_2$、$U'=U_1'\cup U_2'$。若光滑映射 $f:U\to U'$ 满足 $f(U_\nu)\subseteq U_\nu'$，则各个限制映射的拉回组成从 $U'$ 的 MV 序列到 $U$ 的交换图。记 $f_\nu=f|_{U_\nu}$、$g=f|_{U_1\cap U_2}$，三处交换关系为
$$
\begin{aligned}
I^* f^* &= (f_1^*\oplus f_2^*) I'^*,\\
J^*(f_1^*\oplus f_2^*) &= g^* J'^*,\\
\partial^* g^* &= f^* \partial'^*.
\end{aligned}
$$

*证明.* 左边的两方块来自 $f\circ i_\nu=i_\nu'\circ f_\nu$ 与 $f_\nu\circ j_\nu=j_\nu'\circ g$。为核对最后一式，给交集 $U_1'\cap U_2'$ 上的闭形式选一对提升 $\omega_\nu'$。拉回后 $f_\nu^*\omega_\nu'$ 是 $g^*\omega'$ 的提升。外微分与拉回交换，故提升的外微分粘合所得正是 $f^*\tau'$。这就证明连接同态也交换。$\square$

> **【为什么】这条性质有什么用？** 三件事。
> 1. **搬运计算**：若 $f$ 是微分同胚且把切法搬过去（$f(U_\nu)=U_\nu'$），则梯形图里所有垂直箭头都是同构，于是「$U$ 的 MV 序列」与「$U'$ 的 MV 序列」完全同构，$\partial^*$ 也对应。**你可以只算一次，然后沿微分同胚搬到所有需要的地方。** 例 5.4 里我们「不妨只算挖掉原点」，严格依据就是这条。
> 2. **复核符号**：第 6 章补遗 6.12 里那个 $(-1)$，本质上就是「$R$ 把切法 $U_1,U_2$ 换成了 $U_2,U_1$」造成的自然性符号（5.4 节【易错点】已提醒「交换两块 $\Rightarrow\partial^*$ 变号」）。有了自然性，这个符号不再是巧合，而是**必然**。
> 3. **构造同构**：第 13 章庞加莱对偶的证明以相容的 MV 序列和五引理连接局部计算与整体结果。**这条性质是那些证明的骨架。**

> **【易错点】** 两点。
> - **条件 $f(U_\nu)\subseteq U_\nu'$ 不能省**：否则 $f_\nu$ 根本没有定义。若 $f$ 只把 $U_1$ 映到 $U_1'\cup U_2'$，则梯形图不存在，需要更精细的「覆盖加细」论证。
> - **垂直箭头方向**：全部由 $f^*$ 诱导，方向是「从靶回到源」，所以左边是 $f^*:H^p(U')\to H^p(U)$。若照抄成 $H^p(U)\to H^p(U')$ 就全错了。**这和第 5.2 节 $I^p$ 的方向是两件事，不要混。**

> **【与后文】** 第 6 章注 6.16 会把这条自然性用在「反射 $R$」上，得到 $R^*=-\mathrm{id}$；第 13 章将对偶配对与普通、紧支集两种 MV 序列比较。**所以这条看似技术性的命题，是后面五章的公共基础设施。**

## 5.5 推论 5.3：不交并的上同调是直和

**推论 5.3**　若 $U_1,U_2\subseteq\mathbb{R}^n$ 是不相交的开集，则
$$
I^*:H^p(U_1\cup U_2)\longrightarrow H^p(U_1)\oplus H^p(U_2)
$$
是同构。

*证明.*　由定理 5.1，当 $U_1\cap U_2=\varnothing$ 时
$$
I^p:\Omega^p(U_1\cup U_2)\longrightarrow\Omega^p(U_1)\oplus\Omega^p(U_2)
$$
是同构（因为 $\Omega^p(\varnothing)=0$，故 $\operatorname{Ker}J^p$ 是整个中间项，正合性给出 $I^p$ 满，而它已经是单射）。这些 $I^p$ 组成复形的同构，故诱导的上同调映射也是同构。$\square$

> **【为什么】这一条为什么值得单独列出来？** 因为它是本章唯一**无条件**给出同构的情形，而它恰好覆盖了一大类几何对象：**不交并**。物理学与动力系统里最常见的空间操作就是「取不交并」（多个连通分支、多个能量面、多个平衡点邻域），而推论 5.3 说：有限个开集的不交并，上同调由各块的上同调取直和得到。 这正是「局部易算」这句话第一次变成严格的加法。
>
> 对任意族开集的不交并，限制给出形式复形的逐次直积。闭性逐分量检查，每个恰当分量可独立选原形式，所以 $H^p(\bigsqcup_\alpha U_\alpha)\cong\prod_\alpha H^p(U_\alpha)$。有限族中直积与直和一致。
>
> 它也解释了 $H^0$ 为什么是「连通分支计数器」（第 3 章引理 3.9）：若 $U=\bigsqcup_\alpha U_\alpha$ 是连通分支的分解，则
> $$
> H^0(U)\cong\prod_\alpha H^0(U_\alpha)=\prod_\alpha\mathbb{R},
> $$
> 若分支数有限，直积等于直和，维数就是分支数。注意这个论证需要一个技术前提：开集的连通分支**是开集**，因此分解成**开**的不交并（$\mathbb{R}^n$ 中开集的连通分支确实开，因为连通分支都是道路连通分支，见第 3 章 3.4 节）。

> **【例子】** 三个马上要用的实例。
> - $U=\mathbb{R}\setminus\{0\}=(-\infty,0)\sqcup(0,\infty)$。两块都凸、可缩，故 $H^0(U)=\mathbb{R}\oplus\mathbb{R}$，$H^p(U)=0$（$p>0$）。这个计算在第 6 章命题 6.15 里会用（它是「$\mathbb{R}$ 与 $\mathbb{R}^m$ 不同胚」的证据之一）。
> - 取 $U_1=\{x_2>0\}$、$U_2=\{x_2<0\}$，两者不交，故 $H^p(\mathbb{R}^2\setminus\mathbb{R})=\mathbb{R}\oplus\mathbb{R}$（$p=0$），$H^{p>0}=0$。这正是例 5.4 里的 (2) 式。
> - 若 $U_1,U_2$ 不交但都同伦等价于 $S^1$（例如两个分离的圆环），则 $H^1(U_1\cup U_2)=\mathbb{R}\oplus\mathbb{R}$：**两个洞，两个独立的一维类**。这说明「洞的个数」在不交并下是**相加**的，有重叠时，各次数的关系由限制映射和连接同态给出。



## 5.6 例 5.4：逐行算出 $H^*(\mathbb{R}^2\setminus\{0\})$

这是本章的主菜。原书用了两页，把每一步都写了，但仍然省略了几处「为什么可以这样取」「为什么这一步给出同构」。我们逐行重算一遍，并在最后用一个显式的形式把连接同态 $\partial^*$ **算出来**——那是理解「洞」如何被上同调记录的最好方式。

**例 5.4**　用定理 5.2 计算穿孔平面 $\mathbb{R}^2\setminus\{0\}$ 的 de Rham 上同调向量空间。令
$$
U_1=\mathbb{R}^2\setminus\{(x_1,x_2)\mid x_1\ge 0,\ x_2=0\},
\qquad
U_2=\mathbb{R}^2\setminus\{(x_1,x_2)\mid x_1\le 0,\ x_2=0\}.
$$
这两个开集是星形的，故 $H^p(U_1)=H^p(U_2)=0$（$p>0$），$H^0(U_1)=H^0(U_2)=\mathbb{R}$。它们的交集
$$
U_1\cap U_2=\mathbb{R}^2\setminus\mathbb{R}=\mathbb{R}^2_+\cup\mathbb{R}^2_-
$$
是开半平面 $x_2>0$ 与 $x_2<0$ 的不交并。于是由庞加莱引理与推论 5.3，
$$
H^p(U_1\cap U_2)=
\begin{cases}
0, & p>0,\\
\mathbb{R}\oplus\mathbb{R}, & p=0.
\end{cases} \qquad (2)
$$
由迈耶–菲托里斯序列有
$$
\cdots\longrightarrow H^p(U_1)\oplus H^p(U_2)\xrightarrow{\ J^*\ }H^p(U_1\cap U_2)\xrightarrow{\ \partial^*\ }H^{p+1}(\mathbb{R}^2\setminus\{0\})\xrightarrow{\ I^*\ }H^{p+1}(U_1)\oplus H^{p+1}(U_2)\longrightarrow\cdots
$$
当 $p>0$ 时，
$$
0\longrightarrow H^p(U_1\cap U_2)\xrightarrow{\ \partial^*\ }H^{p+1}(\mathbb{R}^2\setminus\{0\})\longrightarrow 0
$$
正合，即 $\partial^*$ 是同构；再由 (2) 得 $H^q(\mathbb{R}^2\setminus\{0\})=0$（$q\ge 2$）。

当 $p=0$ 时，得到正合序列
$$
\begin{aligned}
&H^{-1}(U_1\cap U_2)\longrightarrow H^0(\mathbb{R}^2\setminus\{0\})\xrightarrow{\ I^0\ }H^0(U_1)\oplus H^0(U_2)\xrightarrow{\ J^0\ }\\
&\qquad\qquad H^0(U_1\cap U_2)\xrightarrow{\ \partial^*\ }H^1(\mathbb{R}^2\setminus\{0\})\xrightarrow{\ I^1\ }H^1(U_1)\oplus H^1(U_2)
\end{aligned} \qquad (3)
$$
由于对一切开集 $U$ 有 $H^{-1}(U)=0$，$I^0$ 是单射。由于 $H^1(U_\nu)=0$（庞加莱引理），$\partial^*$ 是满射，而序列 (3) 化归为如下正合序列
$$
0\longrightarrow H^0(\mathbb{R}^2\setminus\{0\})\xrightarrow{\ I^0\ }H^0(U_1)\oplus H^0(U_2)\xrightarrow{\ J^0\ }H^0(U_1\cap U_2)\xrightarrow{\ \partial^*\ }H^1(\mathbb{R}^2\setminus\{0\})\longrightarrow 0,
$$
其中 $H^0(U_1)\oplus H^0(U_2)\cong\mathbb{R}\oplus\mathbb{R}$、$H^0(U_1\cap U_2)\cong\mathbb{R}\oplus\mathbb{R}$。

然而 $\mathbb{R}^2\setminus\{0\}$ 连通，故 $H^0(\mathbb{R}^2\setminus\{0\})\cong\mathbb{R}$；又 $I^0$ 是单射，故必有 $\operatorname{Im}J^0\cong\mathbb{R}$。正合性给出 $\operatorname{Ker}J^0\cong\mathbb{R}$，所以 $J^0$ 的秩为 $1$。因此 $\operatorname{Im}J^0\cong\mathbb{R}$，再一次由正合性，
$$
\partial^*:H^0(U_1\cap U_2)/\operatorname{Im}J^0\longrightarrow H^1(\mathbb{R}^2\setminus\{0\})
$$
是同构。由于 $H^0(U_1\cap U_2)/\operatorname{Im}J^0\cong\mathbb{R}$，我们已证明
$$
H^p(\mathbb{R}^2\setminus\{0\})=
\begin{cases}
0, & p\ge 2,\\
\mathbb{R}, & p=1,\\
\mathbb{R}, & p=0 .
\end{cases}
$$
在上面的证明中，我们也可以借助引理 3.9 直接算出
$$
J^0:H^0(U_1)\oplus H^0(U_2)\longrightarrow H^0(U_1\cap U_2)
$$
的具体形状：$H^0(U)$ 由局部常值函数组成。若 $f_i$ 是 $U_i$ 上的常值函数，则
$$
J^0(f_1,f_2)=f_1|_{U_1\cap U_2}-f_2|_{U_1\cap U_2}.
$$
常值函数 $f_1=a$、$f_2=b$ 在交集的两个分支上都给出 $a-b$，即 $J^0(a,b)=(a-b,a-b)$。

> **【直观】这两块是怎么切的？** 把平面想成一张纸。$U_1$ 是把纸**沿正 $x$ 轴剪开**（剪掉的那条射线本身就是「缝」）；$U_2$ 是沿负 $x$ 轴剪开。两张纸都「没有洞」——你可以把 $U_1$ 连续收缩到一点（它星形），所以它的高阶上同调全为 $0$。但两张纸**合起来**时，缝的两侧被重新粘上，只留下原点这一个「针眼」：$U_1\cup U_2=\mathbb{R}^2\setminus\{0\}$。
>
> 关键在重叠区：$U_1\cap U_2$ 是「既不在正半轴、也不在负半轴」的点，也就是上下两个开半平面。**它有两块。** 两块意味着 $H^0=\mathbb{R}^2$——有一个「两块之间的落差」可以被测量。这个落差就是洞的来源：$\partial^*$ 把「上下两块的落差」升次成 $H^1$ 里的一个类，也就是绕原点一圈的积分。
>
> 所以「$\mathbb{R}^2\setminus\{0\}$ 有一个洞」这句话，精确版本是：**重叠区不连通，且这个不连通性（用 $H^0$ 度量）在 $\partial^*$ 下没有消失。** 这是本书对「洞」这个词给出的最可操作的刻画。

> **【推导】为什么 $U_1,U_2$ 是星形的？** 原文只说「These are star-shaped open sets」，一句话带过。$U_1$ 是「平面减去闭的正半轴」，它确实星形，但星心**不能**取原点（原点是缝的端点，不在 $U_1$ 里）。取 $c_1=(-1,0)\in U_1$。任取 $p=(p_1,p_2)\in U_1$，考虑线段 $\{(1-s)c_1+sp\mid 0\le s\le 1\}$。分两种情形：
> - $p$ 在负半轴上，即 $p=(p_1,0)$，$p_1<0$。则整条线段都在负半轴上（两端都在），而负半轴（除原点外）属于 $U_1$。
> - $p$ 不在 $x_1$ 轴上，即 $p_2\neq 0$。线段的第二坐标是 $sp_2$，它只在 $s=0$ 时为零，而 $s=0$ 给出端点 $c_1=(-1,0)$，其第一坐标 $-1<0$。所以线段与 $x_1$ 轴的交点只有 $c_1$，其余点的 $p_2$ 分量非零，自然不在正半轴上。故整条线段含于 $U_1$。
>
> 于是 $U_1$ 关于 $c_1$ 星形，由庞加莱引理 $H^{p>0}(U_1)=0$；又 $U_1$ 道路连通（开集且星形），故 $H^0(U_1)=\mathbb{R}$。$U_2$ 完全对称，星心取 $c_2=(1,0)$。
>
> 顺带说明 $U_1$ **不凸**：取 $p=(0,1)$ 与 $q=(0,-1)$ 都在 $U_1$ 中，但中点 $(0,0)\notin U_1$。所以这里用到的确实是「星形」而不是更强的「凸」。这也是第 3 章把定理 3.15 陈述成「星形」而不是「凸」的价值所在。

> **【推导】$\partial^*$ 到底把什么送到什么？一个可以手算的显式。** 上面的证明是「数维数」，没有告诉你 $H^1$ 的生成元长什么样。我们把它造出来。
>
> 取重叠区上那个「台阶函数」
> $$
> f(x)=\begin{cases}0, & x_2>0,\\ 1, & x_2<0,\end{cases}\qquad x\in U_1\cap U_2 .
> $$
> 它是局部常值的，所以光滑、闭（$0$ 形式闭等价于局部常值），代表 $H^0(U_1\cap U_2)\cong\mathbb{R}^2$ 中的元素 $(0,1)$——注意它不是 $(a,a)$ 的形状，所以**不在** $\operatorname{Im}J^0$ 里（因为 $J^0(a,b)=(a-b,a-b)$ 的两个分量永远相等）。于是它的类在 $H^0(U_1\cap U_2)/\operatorname{Im}J^0$ 中非零，$\partial^*$ 把它送到 $H^1(\mathbb{R}^2\setminus\{0\})$ 的一个**非零**类。
>
> 按定义算这个类。取从属于 $\{U_1,U_2\}$ 的单位分解 $\{p_1,p_2\}$，按 5.4 节的构造：
> $$
> f_1=f p_2\in\Omega^0(U_1),\qquad f_2=-f p_1\in\Omega^0(U_2),
> $$
> 它们在重叠区满足 $f_1-f_2=f(p_2+p_1)=f$。粘合 $\mathrm{d}f_1$ 与 $\mathrm{d}f_2$ 得到 $\tau\in\Omega^1(\mathbb{R}^2\setminus\{0\})$，即
> $$
> i_1^*\tau=\mathrm{d}f_1,\qquad i_2^*\tau=\mathrm{d}f_2,
> $$
> 而 $\partial^*[(0,1)]=[\tau]$。
>
> 现在沿单位圆 $\gamma(\theta)=(\cos\theta,\sin\theta)$（$\theta:0\to 2\pi$，逆时针）积分。在**上**半圆弧上（$\theta\in(0,\pi)$），$f=0$，故 $f_1=fp_2=0$，于是 $\tau=\mathrm{d}f_1=0$。在**下**半圆弧上（$\theta\in(\pi,2\pi)$），$f=1$，故
> $$
> \tau=\mathrm{d}f_2=-\mathrm{d}(fp_1)=-\mathrm{d}p_1=\mathrm{d}p_2,
> $$
> 最后一步用了 $p_1+p_2=1$。因此
> $$
> \int_\gamma\tau=\int_{\gamma_-}\mathrm{d}p_2=p_2\bigl(\theta=2\pi^-\bigr)-p_2\bigl(\theta=\pi^+\bigr),
> $$
> 其中 $\gamma_-$ 表示下半圆弧（$\theta$ 从 $\pi$ 走到 $2\pi$）。而 $p_2$ 的支集含于 $U_2$（平面挖掉负半轴），所以 $p_2$ 在负半轴附近恒为零，特别地 $p_2(\theta=\pi^+)=0$；同理 $p_1$ 的支集含于 $U_1$，故 $p_1$ 在正半轴附近恒为零，于是 $p_2=1-p_1$ 在正半轴附近恒为 $1$，即 $p_2(\theta=2\pi^-)=1$。所以
> $$
> \int_\gamma\tau=1-0=1 .
> $$
> 这个值**与单位分解的选择无关**（因为 $p_2$ 在两个端点处的值被支集条件强制）。于是 $[\tau]\neq0$（闭形式若有非零周期，绝不可能是恰当形式：恰当形式沿闭曲线的积分为零），且 $\tau$ 的上同调类与经典的**角形式**
> $$
> \omega_{\mathrm{ang}}=\frac{-x_2\,\mathrm{d}x_1+x_1\,\mathrm{d}x_2}{x_1^2+x_2^2}
> $$
> 的类成比例：$\int_\gamma\omega_{\mathrm{ang}}=2\pi$，故 $[\tau]=\dfrac{1}{2\pi}[\omega_{\mathrm{ang}}]$。**$\partial^*$ 把「上下两块之间的落差 $1$」变成了「绕原点一圈的积分 $1$」。** 这就是例 5.4 的几何内容，也是第 11 章「映射的度」与「环绕数」的种子。

> **【补充】与复分析的对照。** 在穿孔复平面上写 $z=x_1+\mathrm{i}x_2$，则 $\operatorname{Im}(\mathrm{d}z/z)=\omega_{\mathrm{ang}}$。沿正向单位圆，$\int \mathrm{d}z/z=2\pi\mathrm{i}$，虚部就是角形式的周期。一般的留数需另有复解析条件。这里的实系数上同调计算只用了光滑性、闭性和覆盖。

> **【易错点】四个。**
> - **角形式的两个原函数。** 在 $U_1$ 上取 $0<\theta_1<2\pi$，在 $U_2$ 上取 $-\pi<\theta_2<\pi$。两者的外微分都是角形式。按上、下半平面记，交集上的差为 $(0,2\pi)$。改变其中一个角函数的整体加法常数，会给这个向量加上对角线元素，无法使两个分量同时为零。
> - **$U_1$ 星形但不凸**（见上）；**$U_1\cap U_2$ 不连通**，这正是 (2) 中 $\mathbb{R}\oplus\mathbb{R}$ 的来源。若误以为交集连通，就会得到 $H^1=0$ 的错误结论。
> - **「两个连通分支」不是「两个洞」。** $U_1\cap U_2$ 有两个分支，但 $\mathbb{R}^2\setminus\{0\}$ 只有一个洞（$\dim H^1=1$）。分支数记录在 $H^0$ 里，洞的个数记录在 $H^1$ 里，两者通过 $\partial^*$ 联系，但**不能混为一谈**。本例中 $H^0(U_1\cap U_2)$ 的维数是 $2$，而 $H^1$ 的维数是 $1$——差的那一维，正是被 $\operatorname{Im}J^0$ 吃掉的那一维。
> - **$p>0$ 那一段的「同构」是怎么来的。** $0\to H^p(U_1\cap U_2)\to H^{p+1}(U)\to 0$ 之所以正合，是因为左右两端**都**为零：左端 $H^p(U_1)\oplus H^p(U_2)=0$（$p>0$，两块星形），右端 $H^{p+1}(U_1)\oplus H^{p+1}(U_2)=0$。少了任何一个零，都只能得到「正合」而不是「同构」。这就是 5.4 节【易错点】里说的「扩张问题」：本例之所以能算出**确切的**答案，全靠两个端点的消失。

> **【译注】** 本例原文有四处需要更正：
> - 原文说「the punctured plane $\mathbb{R}^n\setminus\{0\}$」，但 $U_1,U_2$ 都定义在 $\mathbb{R}^2$ 里，结论也是平面的结论，应为 $\mathbb{R}^2\setminus\{0\}$。
> - 原文在 (3) 之后说「Since $H^{-1}(U_\nu)=0$, $\partial^*$ is surjective」，理由给错了：$\partial^*$ 的满射性来自**下一项** $H^1(U_1)\oplus H^1(U_2)=0$（两块星形，庞加莱引理），而与 $H^{-1}$ 无关。$H^{-1}=0$ 只用来说明 $I^0$ 单射。
> - 原文最后的表格写「$0$ if $p>2$」，漏掉了 $p=2$。由上一段的论证，$p\ge1$ 时 $\partial^*:H^p(U_1\cap U_2)\to H^{p+1}$ 是同构，而 $H^p(U_1\cap U_2)=0$（$p\ge1$），故 $H^{p+1}=0$（$p\ge1$），即 $H^q=0$ 对**一切** $q\ge2$。故应为「$0$ if $p\ge2$」（等价地「$p>1$」）。
> - 原文表格左端写 $H^p(\mathbb{R}-\{0\})$，漏了上标 $2$；同一段里「for $q>0$ according to (2)」也应为「for $q>1$」（否则与紧接着算出的 $H^1=\mathbb{R}$ 自相矛盾）。
>
> 另：原文在 $H^0(U_1)\oplus H^0(U_2)$ 与 $H^0(U_1\cap U_2)$ 下方标注的符号应读为 $\mathbb{R}\oplus\mathbb{R}$。两项分别记录两块开集以及交集两个分支上的常值。

> **【与后文】** 本例是全书被引用次数最多的计算之一。三个方向：
> - **升维**：第 6 章定理 6.13 把本例推广到 $n\ge2$，得 $H^p(\mathbb{R}^n\setminus\{0\})=\mathbb{R}$（$p=0,n-1$）、其余为 $0$，证明靠命题 6.11 的归纳——而命题 6.11 的证明用的正是本章的 MV 序列。
> - **积分**：第 11 章的度公式给出 $\int_\gamma\omega_{\mathrm{ang}}=2\pi\,\deg(\gamma/\|\gamma\|)$，右边的度就是闭曲线绕原点的有向圈数。
> - **几何**：本例的 $U_1\cap U_2$ 有两个分支，这个「两块」结构是第 6 章命题 6.11 里 $U_1\cap U_2=(D_1\cap D_2)\times(-1,1)$ 的二维原型；第 6 章补遗 6.12 里那个符号 $(-1)$，根源就是本例里「$J^0$ 是差」这件事。

### 反用序列：从 $\mathbb{R}^2$ 反推 $\mathbb{R}^2\setminus\{p,q\}$

若两侧的适当项为零，MV 序列也能用来求交集的上同调。上面我们总是「已知两块 + 交集，求整体」；其实也可以「已知整体 + 两块，求交集」。这个方向常被忽略，但威力不小。

**命题（书外，作为练习）**　设 $p\neq q$ 是 $\mathbb{R}^2$ 中两点，则
$$
H^0(\mathbb{R}^2\setminus\{p,q\})=\mathbb{R},\qquad H^1(\mathbb{R}^2\setminus\{p,q\})=\mathbb{R}\oplus\mathbb{R},\qquad H^{p\ge2}=0 .
$$

*证明.*　令 $V_1=\mathbb{R}^2\setminus\{p\}$，$V_2=\mathbb{R}^2\setminus\{q\}$。则
$$
V_1\cup V_2=\mathbb{R}^2,\qquad V_1\cap V_2=\mathbb{R}^2\setminus\{p,q\}=:U .
$$
把 MV 序列用在「$\mathbb{R}^2$ 被 $V_1,V_2$ 覆盖」上：
$$
\cdots\to H^p(\mathbb{R}^2)\to H^p(V_1)\oplus H^p(V_2)\to H^p(U)\xrightarrow{\ \partial^*\ }H^{p+1}(\mathbb{R}^2)\to\cdots
$$
当 $p\ge1$ 时 $H^p(\mathbb{R}^2)=H^{p+1}(\mathbb{R}^2)=0$，故
$$
H^p(U)\cong H^p(V_1)\oplus H^p(V_2)\qquad(p\ge1).
$$
由例 5.4（平移不改变上同调，见第 6 章推论 6.9；此处也可直接对 $\{p\}$、$\{q\}$ 重做例 5.4 的论证），$H^1(V_\nu)=\mathbb{R}$、$H^{p\ge2}(V_\nu)=0$。故 $H^1(U)=\mathbb{R}\oplus\mathbb{R}$，$H^{p\ge2}(U)=0$。当 $p=0$ 时，
$$
0\to H^0(\mathbb{R}^2)=\mathbb{R}\xrightarrow{\ I^0\ }H^0(V_1)\oplus H^0(V_2)=\mathbb{R}^2\xrightarrow{\ J^0\ }H^0(U)\xrightarrow{\ \partial^*\ }H^1(\mathbb{R}^2)=0
$$
正合，故 $H^0(U)\cong\mathbb{R}^2/\mathbb{R}=\mathbb{R}$。$\square$

> **【为什么】这个方向为什么好用？** 因为**「整体」常常是已知的标准空间**。$\mathbb{R}^2$ 的上同调你完全知道（庞加莱引理），$V_1,V_2$ 与 $\mathbb{R}^2\setminus\{0\}$ 只差一个平移（上同调当然一样），于是交集——那个你原本不认识的「两个洞的平面」——就被读出来了。这个思路可以迭代：$\mathbb{R}^2$ 挖掉 $k$ 个点，取 $V_1=\mathbb{R}^2\setminus\{p_1,\ldots,p_{k-1}\}$、$V_2=\mathbb{R}^2\setminus\{p_k\}$，并集仍是 $\mathbb{R}^2$，交集是目标，于是
> $$
> b_1\bigl(\mathbb{R}^2\setminus\{p_1,\ldots,p_k\}\bigr)=k,\qquad \chi=1-k .
> $$
> 这正是「$k$ 个洞」的精确含义，也与定理 5.5 相容（有限个凸块就能覆盖，故有限生成）。
>
> **但要注意一个陷阱**：反用序列的前提是「并集已知」，而并集是 $\mathbb{R}^2$ 这件事，靠的是 $V_1\cup V_2=\mathbb{R}^2$——这需要 $p\neq q$（否则两块相同，并集仍是挖掉一个点的平面）。若 $p=q$，上述论证整体失效，结论也当然不同。**用 MV 时，三块空间的形状必须真的算清楚，不能想当然。**

> **【与后文】** 第 6 章命题 6.11 改从交集计算并集：那里的整体是 $\mathbb{R}^{n+1}\setminus A$（未知），两块 $U_1,U_2$ 可缩（正次数上同调为零），而交集是 $(D_1\cap D_2)\times(-1,1)$（由同伦不变性等价于 $D_1\cap D_2$，即 $\mathbb{R}^n\setminus A$）。于是 $\partial^*$ 把「交集的上同调」与「整体的高一阶上同调」等同起来——这就是悬垂公式。

## 5.7 定理 5.5：有限生成性

例 5.4 算出的 $H^p$ 都是有限维的。这不是巧合，也不是 $\mathbb{R}^2\setminus\{0\}$ 特别简单，而是一条一般定理——只要空间能被**有限个凸开集**覆盖。

**定理 5.5**　设开集 $U$ 被凸开集 $U_1,\ldots,U_r$ 覆盖。则 $H^p(U)$ 是有限生成的。

*证明.*　对开集的个数 $r$ 作归纳。$r=1$ 时由庞加莱引理，$H^p(U)$ 是 $0$ 或 $\mathbb{R}$，当然有限生成。设断言对 $r-1$ 已证，令
$$
V=U_1\cup\cdots\cup U_{r-1},\qquad U=V\cup U_r .
$$
由定理 5.2 有正合序列
$$
H^{p-1}(V\cap U_r)\xrightarrow{\ \partial^*\ }H^p(U)\xrightarrow{\ I^*\ }H^p(V)\oplus H^p(U_r),
$$
由第 4 章引理 4.1 得
$$
H^p(U)\cong\operatorname{Im}\partial^*\oplus\operatorname{Im}I^* .
$$
现在 $V$ 与 $V\cap U_r=(U_1\cap U_r)\cup\cdots\cup(U_{r-1}\cap U_r)$ 都是 $r-1$ 个凸开集之并（凸集的交仍凸，故每一项 $U_i\cap U_r$ 凸），所以定理 5.5 对 $H^*(V\cap U_r)$、$H^*(V)$、$H^*(U_r)$ 都成立，从而对 $H^*(U)$ 也成立。$\square$

> **【推导】把证明里跳过的三步补全。**
>
> **第一步：那条正合序列为什么长这样。** MV 序列在 $H^p(U)$ 附近是
> $$
> \cdots\to H^p(V)\oplus H^p(U_r)\xrightarrow{\ J^*\ }H^p(V\cap U_r)\xrightarrow{\ \partial^*\ }H^{p+1}(U)\xrightarrow{\ I^*\ }H^{p+1}(V)\oplus H^{p+1}(U_r)\to\cdots
> $$
> 把指标整体减 $1$，就得到原文写的那一段（注意原文那里写成 $H^{p-1}(V\cup U_r)$ 是笔误，应为 $V\cap U_r$；见【译注】）。
>
> **第二步。** $\operatorname{Im}\partial^*$ 是有限维的 $H^{p-1}(V\cap U_r)$ 的线性像。$\operatorname{Im}I^*$ 是有限维的 $H^p(V)\oplus H^p(U_r)$ 的子空间。这里分别使用了交集、前 $r-1$ 块的并、单独一块的有限性。
>
> **第三步。** 取 $\operatorname{Im}I^*$ 的一组基，在 $H^p(U)$ 中为每个基向量选一个原像。这些原像张成的子空间经 $I^*$ 同构到 $\operatorname{Im}I^*$。对任一 $H^p(U)$ 中的向量，从中减去相应的基原像线性组合，就得到 $\operatorname{Ker}I^*$ 中的向量。由正合性 $\operatorname{Ker}I^*=\operatorname{Im}\partial^*$，所以 $H^p(U)$ 同构于两个有限维像空间的直和。这个同构依赖所选原像。

> **【为什么】「有限生成」值得单独立一条定理吗？** 值得，理由有三。
> 1. **它让「数洞」成为可能。** 只有当 $H^p(U)$ 有限维时，贝蒂数（Betti number）
> $$
> b_p(U)=\dim_{\mathbb{R}}H^p(U)
> $$
> 这个**整数**才可谈，Euler 示性数
> $$
> \chi(U)=\sum_p(-1)^p b_p(U)
> $$
> 才可谈。第 12 章用这一交错和定义 Euler 示性数。若某一阶无限维，相应的贝蒂数就不是有限整数，不能直接用这里的有限维交错和。
> 2. **它使维数记账可行。** 在欧氏开集上，次数超过 $n$ 的形式为零。若各阶亦为有限维，则维数数据是一张有限的整数表。
> 3. **它把几何条件翻译成代数结论。** 「能被有限个凸开集覆盖」是纯几何条件，而结论是纯代数的（有限生成）。这类翻译是本书反复使用的模式。
>
> 反例也要知道：$\mathbb{R}^2$ 挖掉无穷多个点（例如 $\mathbb{Z}^2$）时，$H^1$ 是无限维的，定理 5.5 的前提不成立。对每个格点 $a$，把例 1.2 的角形式平移到以 $a$ 为奇点。沿围绕某一格点且避开其他格点的小圆积分，只有对应于该点的角形式给出 $2\pi$，其余积分为零。这证明了这些类线性无关。

> **【例子】** 用四个凸开集覆盖 $\mathbb{R}^2\setminus\{0\}$：
> $$
> U_1=\{x_1>0\},\quad U_2=\{x_1<0\},\quad U_3=\{x_2>0\},\quad U_4=\{x_2<0\}.
> $$
> 每个都是开半平面，凸；任一点 $(x_1,x_2)\neq(0,0)$ 至少有一个坐标非零，故落在某一个 $U_i$ 里；于是它们覆盖 $\mathbb{R}^2\setminus\{0\}$。任意非空交是开象限或半平面，皆为凸集。故定理 5.5 适用，$H^p(\mathbb{R}^2\setminus\{0\})$ 有限生成——这与例 5.4 算出的 $\mathbb{R},\mathbb{R},0,\ldots$ 相符。
>
> 开圆环 $\{1<\|x\|<3\}$ 可径向收缩到半径为 $2$ 的圆周（第 6 章）。有限凸覆盖的判据无法直接用于这个开圆环。因为包含在圆环中的每个凸集，其闭包至多与内圆相切于一点。若含两个不同的内圆点，闭包就会包含穿过内圆盘的弦。有限个这样的闭包盖不住整个内圆。

> **【补充】** 对光滑流形，可把有限凸覆盖的归纳推广到有限好覆盖，即所有非空有限交都可缩的开覆盖。紧致无边界的光滑流形存在有限好覆盖，可先用充分小且强凸的测地球覆盖，再取有限子覆盖。流形版的 MV 序列给出各阶 de Rham 上同调有限维。具体维数还需计算覆盖的交和有关映射。见 [Bott–Tu《Differential Forms in Algebraic Topology》§§5、8](https://www.math.auckland.ac.nz/~hekmati/Books/BottTu.pdf)。

> **【译注】** 定理 5.5 的证明里，原文写「From Theorem 5.2 we have the exact sequence $H^{p-1}(V\cup U_r)\xrightarrow{\partial^*}H^p(U)\xrightarrow{I^*}H^p(V)\oplus H^p(U_r)$」，其中第一项应为 $H^{p-1}(V\cap U_r)$。理由有两条：一、MV 序列中 $\partial^*$ 的来源是**交集**的上同调，不是并的；二、若写成 $V\cup U_r=U$，则 $\operatorname{Im}\partial^*$ 会是 $H^{p-1}(U)$ 的商，而 $H^{p-1}(U)$ 正是我们要证明有限生成的对象——论证会变成循环。原文下一句「both $V$ and $V\cap U_r$ are unions by $r-1$ convex open sets」也印证了正确的项是交集。

## 5.8 【补充】用 MV 算 $S^2$：$\mathbb{R}^3\setminus\{0\}$ 的完整演算

> **本节超出原书范围。** 原书在本章只算了 $\mathbb{R}^2\setminus\{0\}$，把球面的计算留到第 6 章（定理 6.13）用归纳法处理。但按你的目标（计算相空间的上同调），你需要看到 MV 作为「主力工具」独立工作一次：**给定一个二维的洞（球面），怎样用几块可算的开集把它算出来。** 前三步只用到本章的定理 5.2、推论 5.3、庞加莱引理与第 3 章引理 3.9；最后一步用第 9 章的流形版同伦不变性。

**目标。** 先算 $H^*(\mathbb{R}^3\setminus\{0\})$，再用径向收缩与球面 $S^2$ 比较。

**第一步：先算「平面挖掉一条直线」的三维版本。** 记 $Z=\{(0,0,x_3)\mid x_3\in\mathbb{R}\}$ 为 $x_3$ 轴。取
$$
V_1=\mathbb{R}^3\setminus\{(x_1,x_2,x_3)\mid x_1\ge 0,\ x_2=0\},\qquad
V_2=\mathbb{R}^3\setminus\{(x_1,x_2,x_3)\mid x_1\le 0,\ x_2=0\},
$$
即 $V_1$ 是挖掉「闭的半张平面」$x_1\ge0,x_2=0$，$V_2$ 挖掉另一半。则
$$
V_1\cup V_2=\mathbb{R}^3\setminus Z,\qquad
V_1\cap V_2=\mathbb{R}^3\setminus\{x_2=0\}=\{x_2>0\}\sqcup\{x_2<0\}.
$$
$V_1$ 关于 $(-1,0,0)$ 星形、$V_2$ 关于 $(1,0,0)$ 星形：与例 5.4 的二维论证逐字相同，只需注意第三个坐标自由变化不影响「线段只与半平面相交于端点」。故
$$
H^p(V_\nu)=0\ (p>0),\qquad H^0(V_\nu)=\mathbb{R}.
$$
交集是两个不交的开半空间，各凸，故由推论 5.3
$$
H^0(V_1\cap V_2)=\mathbb{R}\oplus\mathbb{R},\qquad H^{p>0}(V_1\cap V_2)=0 .
$$
代入 MV 序列：$p\ge1$ 时两端为零，故
$$
H^{p+1}(\mathbb{R}^3\setminus Z)\cong H^p(V_1\cap V_2)=0\qquad(p\ge1),
$$
而 $p=0$ 时
$$
0\to H^0(\mathbb{R}^3\setminus Z)\xrightarrow{\ I^0\ }\mathbb{R}\oplus\mathbb{R}\xrightarrow{\ J^0\ }\mathbb{R}\oplus\mathbb{R}\xrightarrow{\ \partial^*\ }H^1(\mathbb{R}^3\setminus Z)\to 0 ,
$$
其中 $J^0(a,b)=(a-b,a-b)$（与例 5.4 同一个计算）。$H^0=\mathbb{R}$（空间连通），$\operatorname{Im}J^0$ 是对角线 $\cong\mathbb{R}$，故
$$
H^1(\mathbb{R}^3\setminus Z)\cong(\mathbb{R}\oplus\mathbb{R})/\mathbb{R}\cong\mathbb{R}.
$$
于是
$$
H^p(\mathbb{R}^3\setminus Z)=
\begin{cases}
\mathbb{R}, & p=0,1,\\
0, & p\ge2 .
\end{cases}
$$
**这正是圆 $S^1$ 的上同调。** 直观上 $\mathbb{R}^3\setminus Z\simeq S^1\times\mathbb{R}^2\simeq S^1$：绕着直线转一圈，是一个一维的洞。

**第二步：用两块星形开集夹住原点。** 取
$$
U_1=\mathbb{R}^3\setminus\{(0,0,x_3)\mid x_3\ge 0\},\qquad
U_2=\mathbb{R}^3\setminus\{(0,0,x_3)\mid x_3\le 0\},
$$
即挖掉闭的正半轴与闭的负半轴。则
$$
U_1\cup U_2=\mathbb{R}^3\setminus\{0\},\qquad U_1\cap U_2=\mathbb{R}^3\setminus Z .
$$
$U_1$ 关于 $c=(0,0,-1)$ 星形。任取 $p=(p_1,p_2,p_3)\in U_1$，线段上的点是
$$
c_s=(1-s)c+sp=\bigl(sp_1,\ sp_2,\ (1-s)(-1)+sp_3\bigr).
$$
若 $(p_1,p_2)\neq(0,0)$（即 $p$ 不在 $z$ 轴上），则 $c_s\in Z$ 要求 $sp_1=sp_2=0$，故只能 $s=0$，而此时 $c_0=(0,0,-1)$ 的第三坐标是 $-1<0$，不属于被挖掉的闭正半轴，故 $c_s\in U_1$。若 $(p_1,p_2)=(0,0)$（$p$ 在 $z$ 轴上），则由 $p\in U_1$ 知 $p_3<0$，整条线段落在负半轴上，也在 $U_1$ 中。故线段条件成立，$U_1$ 关于 $c$ 星形。$U_2$ 同理（关于 $(0,0,1)$ 星形）。于是
$$
H^p(U_\nu)=0\ (p>0),\qquad H^0(U_\nu)=\mathbb{R}.
$$
**第三步：代入 MV 序列。** 记 $U=\mathbb{R}^3\setminus\{0\}$。$p=0$ 的片段是
$$
0\to H^0(U)\xrightarrow{\ I^0\ }H^0(U_1)\oplus H^0(U_2)=\mathbb{R}^2\xrightarrow{\ J^0\ }H^0(U_1\cap U_2)=\mathbb{R}\xrightarrow{\ \partial^*\ }H^1(U)\xrightarrow{\ I^1\ }H^1(U_1)\oplus H^1(U_2)=0 .
$$
这里 $H^0(U_1\cap U_2)=\mathbb{R}$（第一步算出交集连通）。$J^0(a,b)=a-b$ 是满射，故 $\operatorname{Im}J^0=\mathbb{R}$，于是 $\operatorname{Ker}J^0\cong\mathbb{R}$，从而 $H^0(U)\cong\mathbb{R}$（与连通性相符），并且 $H^1(U)\cong\mathbb{R}/\mathbb{R}=0$。

$p=1$ 的片段是
$$
0=H^1(U_1)\oplus H^1(U_2)\xrightarrow{\ J^1\ }H^1(U_1\cap U_2)=\mathbb{R}\xrightarrow{\ \partial^*\ }H^2(U)\xrightarrow{\ I^2\ }H^2(U_1)\oplus H^2(U_2)=0,
$$
故 $\partial^*:H^1(U_1\cap U_2)\to H^2(U)$ 是同构：
$$
H^2(U)\cong\mathbb{R}.
$$
$p\ge2$ 时，$H^p(U_1\cap U_2)=0$ 且两端为零，故 $H^{p+1}(U)=0$。最终
$$
H^p(\mathbb{R}^3\setminus\{0\})=\begin{cases}\mathbb{R}, & p\in\{0,2\},\\ 0, & p\notin\{0,2\}.\end{cases}
$$

**第四步。** 径向映射 $r(x)=x/\|x\|$ 与包含 $i:S^2\hookrightarrow\mathbb{R}^3\setminus\{0\}$ 满足 $r\circ i=\mathrm{id}_{S^2}$，而 $H(x,t)=(1-t)x+t r(x)$ 给出恒等映射到 $i\circ r$ 的光滑同伦。沿同伦 $x$ 只乘上正数，始终避开原点。由命题 9.26，$r^*$ 与 $i^*$ 互逆，故
$$
H^p(S^2)=\begin{cases}\mathbb{R}, & p=0,2,\\ 0, & p\notin\{0,2\}.\end{cases}
$$
这个结果说明球面有一个独立的二阶类，一阶上同调为零。 顺带验证 Euler 示性数（第 12 章会用）：$\chi(S^2)=1-0+1=2$，正是「球面上任何切向量场必有零点」（毛球定理）里的那个 $2$。

> **【为什么】这个算例的「切法」是怎么想出来的？** 回头看你就会发现，全部技巧就是一句话：**把 $n$ 维的洞，切成两个互补的「半个空间」，使交集变成降一维的洞再乘一个区间。** 具体地：
> - $\mathbb{R}^3\setminus\{0\}$ 不好算（原点是二维球面的「内部」）；但把正、负半轴分别挖掉，两块都变成星形（可算），而交集 $\mathbb{R}^3\setminus Z$ 虽然带一维的洞，却比原来**降了一维**（$Z$ 是一维的）。
> - $\mathbb{R}^3\setminus Z$ 又不好算，但同样切成两块互补的半空间，交集变成两个不交的凸块（可算）。
>
> 这就是「降维归纳」的几何本质，也正是第 6 章命题 6.11 的一般形式（那里 $A$ 可以是任意闭集，切法完全相同，只是把「半轴」换成 $A$）。**所以你在 5.8 节手算的这两步，就是命题 6.11 证明的二维、三维样本。**

> **【易错点】** 三点。
> - 严格说，定理 6.8 只对**欧氏空间的开集**陈述，而 $S^2$ 不是开集。两种合法读法：要么把 $H^p(S^2)$ 理解为「$S^2$ 的任一开管状邻域的上同调」（所有管状邻域都同伦等价，故与选择无关），要么等第 9 章把上同调与同伦不变性一并搬到流形上。**这不影响数值结论**，但写证明时不能含糊。
> - 这个算例里**没有**用到「$S^2$ 是流形」，只用到 $\mathbb{R}^3$ 的开集。这是本章框架的优点（MV 只对欧氏开集陈述），也是缺点（要算真正的流形上同调，得等第 8–9 章把 MV 搬到流形上；搬运本身不难，因为定理 5.1 的证明只用到「开覆盖 $+$ 单位分解 $+$ 拉回」，三样在流形上都有）。
> - 两个互为南北的开半球都漏掉赤道。若在球面上直接用流形版 MV，可以取两个开集，各去掉一个极点。


## 5.9 【补充】MV 与相空间：为什么它是「主力工具」

> **本节超出原书范围**，目的是把你手上的工具与全书目标（计算相空间的上同调）接上。所引用的事实都在后续章节会正式证明，这里只作定位。

你的目标是：给定一个自治系统 $\dot x=X(x)$ 的相空间 $M$（光滑流形），算它的上同调。第 5 章给你的能力是**拼装**：把 $M$ 切成可算的块，用长正合序列把整体算出来。配合第 6 章的同伦不变性（先把 $M$ 换成同伦等价的标准形状），这两种工具可结合使用。

**有限维情形下的可加性：Euler 示性数。** 即使尚未确定限制映射的秩，也能利用交错和。设 $U=U_1\cup U_2$，四个空间的各阶上同调都有限维（定理 5.5 的典型情形），则由 MV 长正合序列，
$$
\chi(U)=\chi(U_1)+\chi(U_2)-\chi(U_1\cap U_2). \qquad (6)
$$

> **【推导】为什么 (6) 成立？** 对一条有限维向量空间的长正合序列
> $$
> \cdots\to V^{p}\xrightarrow{\ \alpha_p\ }V^{p+1}\xrightarrow{\ \alpha_{p+1}\ }V^{p+2}\to\cdots
> $$
> 有 $\dim V^p=\dim\operatorname{Ker}\alpha_p+\dim\operatorname{Im}\alpha_p$，而正合性给 $\operatorname{Im}\alpha_{p-1}=\operatorname{Ker}\alpha_p$。于是
> $$
> \sum_p(-1)^p\dim V^p=\sum_p(-1)^p\bigl(\dim\operatorname{Im}\alpha_{p-1}+\dim\operatorname{Im}\alpha_p\bigr)=0,
> $$
> 因为右端每一项 $\dim\operatorname{Im}\alpha_p$ 在 $p$ 与 $p+1$ 两处出现，符号相反。把这条用于 MV 序列
> $$
> \cdots\to H^p(U)\to H^p(U_1)\oplus H^p(U_2)\to H^p(U_1\cap U_2)\xrightarrow{\partial^*}H^{p+1}(U)\to\cdots
> $$
> 注意 $H^p(U_1)\oplus H^p(U_2)$ 的维数是 $b_p(U_1)+b_p(U_2)$。MV 序列中每个次数占连续三项，因此各组符号依次为 $(-1)^p,-(-1)^p,(-1)^p$。整理即得 (6)。
>
> 公式 (6) 适用于上述各阶有限维的情形，其中各项都可以非零。所以在实践中，即使你不能确定 $H^p(U)$ 的每个维数，你也能立刻得到 $\chi(U)$——而 $\chi$ 已经是庞加莱–霍普夫定理（第 12 章）要的全部信息：**紧致无边界流形上，孤立零点的指标之和等于 $\chi(M)$。**

> **【例子】用 (6) 复核前面的三个计算。**
> - 例 5.4：$\chi(\mathbb{R}^2\setminus\{0\})=1+1-2=0$，而算出的 $b_0=1,b_1=1$ 给出 $\chi=1-1=0$。✓ 注意 $\chi(S^1)=0$ 也成立，与「$\mathbb{R}^2\setminus\{0\}\simeq S^1$」一致。
> - 5.8 节：$\chi(\mathbb{R}^3\setminus Z)=1+1-2=0$（两块星形：$1+1$；交集两个凸块：$2$），算出的 $b_0=1,b_1=1$ 给 $\chi=0$。✓
> - 5.8 节：$\chi(\mathbb{R}^3\setminus\{0\})=\chi(U_1)+\chi(U_2)-\chi(\mathbb{R}^3\setminus Z)=1+1-0=2$，而算出的 $b_0=1,b_2=1$ 给 $\chi=2$。✓ **这 $2$ 就是球面的 $2$**。
>
> 这三行说明：你可以先用 (6) 快速得到 $\chi$，再用 MV 序列把维数逐个确定；两条路线互为校验。

> **【补充】超出原书范围：MV 序列是向量空间的序列，不记得上同调环。** 本章的 MV 序列只涉及**向量空间**与线性映射，仅凭这一列向量空间和线性映射，一般无法恢复完整的杯积（cup product）：$H^*(U)$ 作为**环**的结构不能由 $H^*(U_1),H^*(U_2),H^*(U_1\cap U_2)$ 的环结构经长正合序列复原。要复原环结构，需要**乘法形式的 MV 序列**（例如在 Čech–de Rham 双复形中保留乘积），见 Bott–Tu 的《Differential Forms in Algebraic Topology》。为什么这很重要？因为环结构区分了很多同调群相同的空间：$\mathbb{CP}^2$ 与 $S^2\vee S^4$ 的各阶贝蒂数完全一样（$1,0,1,0,1$），但前者 $H^2$ 的平方非零、后者为零，故不同伦等价。**所以「算完 MV」只完成了任务的一半**：第 14 章算 $H^*(\mathbb{CP}^n)$、第 18 章用陈类区分复丛，都要回到环结构。

> **【补充】** 对有限开覆盖，可以把各重交集的 de Rham 复形排成双复形。若覆盖是好覆盖，即每个非空有限交可缩，则正次数的交集上同调都为零，只剩常值数据。这样可以用覆盖的 Čech 复形计算实系数上同调。实际构造见 Bott–Tu《Differential Forms in Algebraic Topology》§8。

> **【与后文】一条可执行的计算流程（与 00 导读的四步流程对应）。**
> 1. **化简**：用第 6 章的同伦不变性，把相空间换成同伦等价的标准形状（球面、环面、楔和、图）。这一步是「扔掉无关几何」。
> 2. **切块**：选一个覆盖，使每块与所有非空交都落在第 1 步的标准形状里（或直接是凸集，用庞加莱引理）。切法好坏决定计算量：例 5.4、5.8 节的全部技巧都在这一步。
> 3. **拼装**：写 MV 长正合序列，数维数或解同构。**先算 $\chi$（用 (6)）再去定维数**，是很有效的策略。
> 4. **加结构**：需要环结构或示性类时，进第 13、14、18 章；需要零点计数时，进第 11、12 章。
>
> 第 6 章会补上第 1 步的理论基础。**没有第 6 章，第 2 步的「标准形状」只能靠手写同伦；有了第 6 章，你可以直接说「同伦等价，故上同调相同」。** 这就是下一章的全部动机。

> **【补充】五条实战技巧（把本章变成手册）。** 计算时按这个顺序试：
> 1. **能反用就反用**：若目标是两个开集的交，而这两个开集及其并的上同调已知，如 5.6 节末的 $\mathbb{R}^2\setminus\{p,q\}$，就从并集已知的方向读序列。
> 2. **优先让交集简单**：切法选择的第一原则不是「两块简单」，而是「**交集**简单」。例 5.4 之所以选两条射线，是为了让交集变成两个凸块（$H^0=\mathbb{R}^2$、其余为 $0$），从而所有高阶项都消失。
> 3. **先算 $\chi$ 再定维数**：用 (6) 得到 $\chi$，再用正合性定各维数，两边互相印证（5.9 节的三个例子）。
> 4. **用两种切法校验**：例如直接对 $S^2$ 用两个各去掉一个极点的开集，可与 5.8 节在穿孔空间中的计算互相核对；两种切法给出的维数必须一致。不一致就说明某一步的 $H^*$ 算错了。
> 5. **留意边界情形**：$H^{-1}=0$、$H^p(\varnothing)=0$、交集是否连通、覆盖是否真的覆盖——例 5.4 的错误几乎都出在这几处，而不是出在 $\partial^*$ 的构造上。

---

## 练习与提示（译者补充）

原书把习题集中在附录 D，本章的习题在第 5 章名下。这里给四道「自测题」，都只用本章工具，答案与提示紧随其后。**做不出来说明还没通，不要跳过。**

**练习 1.** 设 $U_1,U_2\subseteq\mathbb{R}^n$ 开，$U_1\cap U_2$ 可缩、$U_1,U_2$ 都同伦等价于单点（例如都是可缩的）。证明 $H^1(U_1\cup U_2)=0$ 且 $H^2(U_1\cup U_2)=0$。

**练习 2.** 用 MV 计算 $H^*(\mathbb{R}^2\setminus\{p_1,\ldots,p_k\})$（$k$ 个不同点），并验证 $\chi=1-k$。

**练习 3.** 设 $U=\mathbb{R}^2\setminus\{0\}$，$\{p_1,p_2\}$ 与 $\{\tilde p_1,\tilde p_2\}$ 是两组从属于 $\{U_1,U_2\}$（例 5.4 的切法）的单位分解。证明：用它们分别构造的 $\tau,\tilde\tau$（台阶函数 $(0,1)$ 的像）满足 $\int_{S^1}\tau=\int_{S^1}\tilde\tau$。

**练习 4.** 举例说明：$H^*(U)$ 的维数**不能**由 $H^*(U_1),H^*(U_2),H^*(U_1\cap U_2)$ 的维数表唯一决定。提示：比较限制之差的秩，可以从三个两两不交的开区域构造遮盖。

> **提示与答案要点。**
>
> **1.** 若两块及它们的交都可缩，$J^0(a,b)=a-b$ 满射。正合性使 $\partial^*:H^0(U_1\cap U_2)\to H^1(U)$ 为零。又因两块的 $H^1$ 都为零，$\partial^*$ 满射，所以 $H^1(U)=0$。当 $p\ge2$ 时，$H^{p-1}(U_1\cap U_2)$ 和 $H^p(U_1)\oplus H^p(U_2)$ 都为零，故 $H^p(U)=0$。
>
> **2.** 由 5.6 节末的反用算例，$b_0=1$、$b_1=k$、$b_{\ge2}=0$，故 $\chi=1-k$。另一种算法：反复用 (6)，每挖一个点 $\chi$ 减 $1$（因为 $\mathbb{R}^2\setminus\{p_1,\ldots,p_k\}$ 由挖掉 $k-1$ 个点的平面与挖掉一个点的平面在 $\mathbb{R}^2$ 上「反用」得到）。两种算法必须一致，这就是检验。
>
> **3.** 由 5.6 节的显式计算，$\int_{S^1}\tau=p_2(2\pi^-)-p_2(\pi^+)$。支集条件强制 $p_1$ 在正半轴附近为零（故 $p_2=1$）、$p_2$ 在负半轴附近为零（故 $p_2(\pi^+)=0$）。所以积分恒为 $1$，与 $\{p_\nu\}$ 的选择无关。**这解释了为什么 $\partial^*$ 在链层面不典范、在上同调层面却典范**：不同的 $\tau$ 相差一个恰当形式，而恰当形式沿闭曲线的积分为零。
>
> **4.** 设 $A$ 是开圆环乘开区间，在 $\mathbb{R}^3$ 中另取两个开球 $B,C$，三者两两不交。取 $U_1=A\sqcup B$、$U_2=A\sqcup C$，交集是 $A$。两块各有两个连通分支、一维的 $H^1$，交集连通且 $H^1\cong\mathbb{R}$。并集的 $H^1$ 一维，$H^2=0$。
>
> 另取 5.8 节中覆盖穿孔三维空间的两块。把这对开集经微分同胚放进同一个开球内，在球外给两块各添一个开圆环与开区间的乘积，两个附加区域彼此不交。两块与交集各阶上同调的维数与前例相同。然而并集由一块穿孔开球与两个附加区域组成，$H^1$ 二维，$H^2$ 一维。前例中 $J^*:H^1(U_1)\oplus H^1(U_2)\to H^1(U_1\cap U_2)$ 满射。后例的一阶类全部来自球外的分支，限制到交集时为零。

---

## 本章小结

**概念链条。** 庞加莱引理只覆盖可缩（星形）空间 $\to$ 一般空间需要「切块」$\to$ 形式层面的短正合序列 $0\to\Omega^p(U)\to\Omega^p(U_1)\oplus\Omega^p(U_2)\to\Omega^p(U_1\cap U_2)\to 0$（定理 5.1，满射性靠单位分解）$\to$ 链复形短正合序列 $\to$ 上同调长正合序列（定理 5.2，连接同态 $\partial^*$ 升次）$\to$ 特殊情形：不交并（推论 5.3）$\to$ 第一个完整计算：$H^*(\mathbb{R}^2\setminus\{0\})$（例 5.4）$\to$ 有限生成性（定理 5.5）$\to$ 二维洞的算例 $S^2$（5.8 节）$\to$ 与相空间目标的接口（5.9 节）。

**必记结论。**

- **MV 序列的形状**（三层空间、四个箭头）：
$$
\cdots\to H^p(U)\xrightarrow{I^*}H^p(U_1)\oplus H^p(U_2)\xrightarrow{J^*}H^p(U_1\cap U_2)\xrightarrow{\partial^*}H^{p+1}(U)\to\cdots
$$
每一项对应哪个空间要能脱口而出：$U$ 是整体，$U_1,U_2$ 是两块，$U_1\cap U_2$ 是**粘合数据**。
- **$I^*,J^*$ 的定义**：$I^*([\omega])=(i_1^*[\omega],i_2^*[\omega])$，$J^*([\omega_1],[\omega_2])=[j_1^*\omega_1-j_2^*\omega_2]$。用差值测试两块上的限制是否一致。
- **$\partial^*$ 的定义**：分解 $\omega=j_1^*\omega_1-j_2^*\omega_2$，粘合 $\mathrm{d}\omega_\nu$ 得 $\tau$，$\partial^*[\omega]=[\tau]$。验证良定义用了定理 5.1 的三处正合性。
- **单位分解的作用**：支集控制（能补零）+ 求和为一（能还原）。它给出了定理 5.1 中满射性的构造，也是「形式层是细层」的初等体现。
- **$\mathbb{R}^2\setminus\{0\}$ 的答案**：$H^0=\mathbb{R}$、$H^1=\mathbb{R}$、$H^{p\ge2}=0$；生成元可由台阶函数经 $\partial^*$ 得到，周期为 $1$（与 $\omega_{\mathrm{ang}}/(2\pi)$ 同类）。
- **$S^2$ 的答案**（5.8 节）：$H^0=H^2=\mathbb{R}$，$H^1=0$，$\chi=2$。
- **有限生成**：有限个凸开集覆盖 $\Rightarrow$ 各阶 $H^p$ 有限生成 $\Rightarrow$ 贝蒂数与 $\chi$ 有意义。
- **Euler 示性数可加**：$\chi(U)=\chi(U_1)+\chi(U_2)-\chi(U_1\cap U_2)$，各项都有限维时可用。

**与下一章的接口。** 本章有一个明显的「不完整」：我们一直在**手写**两块空间的形状（「$U_1$ 星形」「$U_1\cap U_2$ 是两个半平面」），每次都靠肉眼判断。第 6 章把这种肉眼判断变成定理：
1. **同伦不变性**（定理 6.8）：若两块空间同伦等价，则上同调同构。于是「$U_1$ 星形」可以弱化成「$U_1$ 可缩」，甚至「$U_1$ 同伦等价于某个已知空间」。这直接扩大了 MV 的适用范围。
2. **可缩 $\Rightarrow H^{p>0}=0$**（推论 6.10）：把庞加莱引理从「星形」推广到「可缩」，你能用的局部模型一下子多了。
3. **命题 6.11 的悬垂公式**：$H^p(\mathbb{R}^n\setminus A)\cong H^{p+1}(\mathbb{R}^{n+1}\setminus A)$（$p\ge1$）。这本质上是把 5.8 节的「切法」一般化，并用**同一个** MV 序列完成归纳——它是定理 6.13（$H^*(\mathbb{R}^n\setminus\{0\})$ 的完整答案）的引擎。
4. **同伦的代数化**（定理 6.7）：几何的「形变」对应代数的「链同伦」，其算子正是第 3 章庞加莱引理里的 $\hat S_p$。于是第 3 章、第 6 章、本章三处的「同伦」概念合为一体。

**给读者的建议。** 本章只有一件东西必须亲手算过：**例 5.4 的 $p=0$ 那一段**。因为那里同时出现了本章的所有现象——交集不连通、$J^0$ 是差、$\partial^*$ 升次、$\operatorname{Im}J^0$ 吃掉一维、剩下的那一维变成洞。你若能不看书写出那五行的正合性与维数，并且能解释「台阶函数经 $\partial^*$ 变成绕原点的积分」，本章就通了。5.8 节的球面算例是最好的第二次练习：它让你看到同一套机器如何「降维归纳」，从而为第 6 章的命题 6.11 做好全部铺垫。
