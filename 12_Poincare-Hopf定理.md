# 第 12 章 庞加莱–霍普夫定理（The Poincaré–Hopf Theorem）

> **【导读】** 本章要证明全书最著名的等式之一：在紧致流形 $M$ 上，任何一个只有孤立零点的光滑向量场，其**全部零点的指标之和**等于流形的 **Euler 示性数**：
> $$
> \sum_{p:\ X(p)=0}\iota(X;p)=\operatorname{Index}(X)=\chi(M).
> $$
> 左边是微分方程的量（第 11 章用映射的度定义），右边是纯拓扑量（贝蒂数的交错和）。两者相等，说明「平衡点怎么分布」这件事被相空间的拓扑锁死了。
>
> 为什么这对你重要：你的相空间就是流形，相空间的平衡点就是向量场的零点。定理告诉你三件事：一、零点的**指标**（源、汇、鞍等局部模式）不能随便安排，它们的带符号计数是一个拓扑不变量；二、$\chi(M)\neq0$ 的紧致相空间上，任何向量场都**必有**零点——换言之，这样的相空间里必有平衡点，不存在「处处流动」的动力学；三、反过来，$\chi(M)=0$（比如环面）时，理论上可以做到处处无零点，平衡点是可以「设计掉」的。
>
> 证明的结构是三层，请先记住这个骨架，再读细节：**(1) 指标和与向量场无关**（第 11 章定理 11.27），所以只需对一个精心挑选的向量场验证；**(2) 取一个莫尔斯函数 $f$，用它的梯度型向量场**：零点恰是 $f$ 的临界点，而临界点的局部指标恰是 $(-1)^{\lambda}$，$\lambda$ 是负特征值个数（引理 12.9）；**(3) 用莫尔斯理论证明** $\sum_\lambda(-1)^\lambda c_\lambda=\chi(M)$（定理 12.16）：把 $M$ 按 $f$ 的水平集 $M(a)=\{f<a\}$ 一层层切开，每经过一个指标为 $\lambda$ 的临界点，就相当于「粘上一个 $\lambda$ 维手柄」，而 Euler 示性数的增量恰为 $(-1)^\lambda$。
>
> 预备知识：第 11 章（局部指标 $\iota$、映射的度、定理 11.27）、第 5–6 章（Mayer–Vietoris 序列、同伦不变性）、第 9 章（$S^n$ 与 $\mathbb{RP}^n$ 的上同调）、第 4 章（正合序列）。**莫尔斯理论在 12.3–12.7 现讲**，不假设你学过；引理 12.12、12.13 的证明在附录 C，本章只说清它们在整个证明链里的位置。
>
> 本章末尾三个例子（$S^2\subset\mathbb{R}^3$ 的 Gauss–Bonnet、环面、$\mathbb{RP}^n$）演示这套机器怎么用；12.18 节与 12.19 节是译者加的【补充】，专为「想拿它算相空间」的读者准备：$\chi$ 的几种算法、紧致流形必有平衡点、$S^2$ 上两个可手算的向量场、指标与稳定性/分岔的关系、一个五步工作流程，以及与第 21 章 $\chi(M)=\int_M e(TM)$ 的接口。
>
> 本译本的小节标题（12.1、12.2……）由译者添加，便于导航，与原文页码无对应；原书编号（定理 12.1、引理 12.9、式 (3) 等）一律保留。公式以页面图片核对，凡原文有笔误，译文按正确内容给出并加【译注】。

## 12.1 贝蒂数与 Euler 示性数

以下固定一个光滑子流形 $M^n\subseteq\mathbb{R}^{n+k}$。若 $M^n$ 的上同调是有限维的（例如 $M^n$ 紧致时），**第 $i$ 个贝蒂数**（Betti number）定义为

$$
b_i(M)=\dim H^i(M^n). \qquad (1)
$$

$M^n$ 的 **Euler 示性数**（Euler characteristic）定义为

$$
\chi(M)=\sum_{i=0}^{n}(-1)^i b_i(M). \qquad (2)
$$

本章的主要结果是：

**定理 12.1**（庞加莱–霍普夫，Poincaré–Hopf）　设 $X$ 是紧致流形 $M$ 上的光滑向量场。若 $X$ 只有孤立的零点，则

$$
\operatorname{Index}(X)=\chi(M).
$$

> **【直观】** $\operatorname{Index}(X)$ 是把 $X$ 的每个零点 $p$ 的局部指标 $\iota(X;p)$ 加起来：$\iota(X;p)$ 是「$X$ 在 $p$ 附近绕一圈时方向绕了几圈」的整数（第 11 章的定义），例如二维里源、汇、中心都是 $+1$，鞍是 $-1$。$\chi(M)$ 是「流形的形状」的整数（球面 $2$、环面 $0$、射影平面 $1$、亏格 $g$ 曲面 $2-2g$）。定理说：**这两个来自完全不同世界的整数必须相等**。你随便画一个向量场，算出来的指标和都不会变，永远等于 $\chi(M)$。

> **【为什么】为什么这个等式配得上「本章主要结果」？** 因为它把一个**微分方程**的问题（零点怎么分布、局部稳定性如何）化成了一个**代数拓扑**的量（Betti 数的交错和）。具体有三层意义。
> 一、**约束**：它给出零点指标的「守恒律」。你可以在 $S^2$ 上把两个 $+1$ 的零点合并成一个 $+2$ 的零点（它们都在时指标和是 $2$，合并后仍是 $2$），也可以让一个 $+1$ 的零点裂成两个零点，只要这两个零点的指标之和仍为 $+1$（例如一个 $+2$ 配一个 $-1$）。但无论怎么变形，**总和永远是 $2$**。
> 二、**存在性**：若 $\chi(M)\neq0$，则 $M$ 上**不存在**处处非零的光滑向量场（否则 $\operatorname{Index}(X)=0\neq\chi(M)$）。球面 $S^2$（$\chi=2$）正是「毛球定理」的原型：你无法把毛球上的毛全部梳平而不留一个「旋」。
> 三、**可计算性**：反过来，$\chi(M)$ 可以用任何一种方便的办法算（上同调、胞腔、三角剖分、曲面亏格），再用定理得到关于**所有**向量场零点个数的信息——这就是相空间分析的实用价值。

> **【推导】先把「有限维」与「$i$ 只加到 $n$」交代清楚。** 其一，$H^i(M^n)=0$ 当 $i>n$（$n$ 维流形上没有 $i$ 次上同调），所以 (2) 的和写到 $n$ 为止是完备的，不是截断。其二，若 $M$ 紧致，则每个 $H^i(M)$ 都有限维（下面【推导】给出「有限好覆盖 + Mayer–Vietoris」的论证；本书第 5、9 章的具体计算也都是这个模式），于是 (1) 中的 $\dim$ 有限、(2) 是有限和。其三，$b_i(M)$ 与 $\chi(M)$ 是**拓扑不变量**：光滑同胚（甚至同伦等价）诱导上同调的同构，故 $b_i$ 不变。这最后一点是全章的立足点——否则「$\operatorname{Index}(X)=\chi(M)$」右边就不是纯粹由 $M$ 决定的了。

> **【例子】几个必须背下来的 $\chi$。**
> - $S^n$：$b_0=b_n=1$，其余为零，故 $\chi(S^n)=1+(-1)^n$。即 $S^2$ 的 $\chi=2$，$S^{1}$ 与 $S^{3}$ 的 $\chi=0$。
> - 环面 $T^2=S^1\times S^1$：$b_0=b_2=1$，$b_1=2$，故 $\chi=1-2+1=0$。
> - 亏格 $g$ 的可定向闭曲面 $\Sigma_g$：$\chi=2-2g$（$g=0$ 是球面，$g=1$ 是环面）。
> - 实射影平面 $\mathbb{RP}^2$：$\chi=1$；一般地 $\mathbb{RP}^n$ 的 $\chi$ 为 $n$ 偶时 $1$、$n$ 奇时 $0$（例 12.20 会重新算出这个结果）。
> - 单点：$\chi=1$。空集：$\chi=0$。这两个约定在 12.12 节的递推里天天要用。

> **【补充】**（超出原书范围）**$\chi$ 的三条运算律**——算相空间的 $\chi$ 时天天要用，值得单独记住。
> 一、**无交并**：$\chi(M\sqcup N)=\chi(M)+\chi(N)$。理由：$H^i(M\sqcup N)=H^i(M)\oplus H^i(N)$，维数相加。
> 二、**乘积**：$\chi(M\times N)=\chi(M)\chi(N)$。两条证明：(i) Künneth 公式给出 $b_k(M\times N)=\sum_{i+j=k}b_i(M)b_j(N)$，交错和相乘；(ii) 用本章的工具——取莫尔斯函数 $f$（在 $M$ 上）与 $g$（在 $N$ 上），则 $h(p,q)=f(p)+g(q)$ 是 $M\times N$ 上的莫尔斯函数，临界点是乘积点、指标相加（$\lambda=\lambda_f+\lambda_g$），于是 $c_\lambda(M\times N)=\sum_{i+j=\lambda}c_i(M)c_j(N)$，交错和相乘 ✓。举例：$\chi(T^2)=\chi(S^1)^2=0$，$\chi(S^2\times S^2)=4$，$\chi(S^1\times S^2)=0\cdot2=0$。
> 三、**同伦不变**：同伦等价的流形 $\chi$ 相同（上同调同构），故 $\chi$ 只依赖同伦型。例如环带同伦等价于 $S^1$，$\chi=0$。
> **注意**：$\chi$ 对**并集**不是简单相加——那要用容斥公式（引理 12.15）；对**覆盖**要用 Mayer–Vietoris。这三条律加上定理 12.1，几乎覆盖了所有「不直接算上同调就能得到 $\chi$」的场合。

> **【推导】为什么紧致流形的上同调有限维？** 这是 (1) 中「例如 $M^n$ 紧致时」那句话的依据，值得给出思路。紧致流形有**有限的好覆盖**：存在有限个开集 $U_1,\ldots,U_N$，每个 $U_i$ 以及任意多个 $U_i$ 的交都可缩（例如用有限个凸坐标片构造）。对 $N$ 归纳：$N=1$ 时可缩块的上同调由推论 6.10 有限维（$H^0=\mathbb{R}$，其余为零）。归纳步用 Mayer–Vietoris：若 $U=U_1\cup\ldots\cup U_{N-1}$、$V=U_N$ 及 $U\cap V$ 的上同调都有限维，则 $U\cup V$ 的也有限维——这正是引理 12.15 证明中用到的「由长正合序列，中间的项被两端的有限维项夹住」。$\square$
>
> **这条论证说明：本章反复假设的「有限维」不是空话，紧致性正是它的来源。** 非紧流形（如 $\mathbb{R}^n$ 去掉无穷多点）可能出现无限维上同调，那时 $\chi$ 作为交错和可能发散，定理也就无从陈述。

> **【与后文】** 第 21 章会证明 $\chi(M)=\int_M e(TM)$，即「Euler 示性数是 Euler 类的积分」。那是本章定理的**微分形式版本**：本章用向量场零点计数，第 21 章用曲率形式积分，两者由同一个整数连接。届时你会发现，本章的 $\operatorname{Index}(X)$ 就是 $e(TM)$ 在 $[M]$ 上的配对。

## 12.2 定理 12.1 的陈述与证明策略

定理 12.1 已在上面陈述。原文紧接着给出全章的战略：

> 由第 11 章的最后一个结果，只需对 $M$ 上**一个**这样的向量场 $X$ 验证该公式即可。我们将借助 $M^n$ 上的一个莫尔斯函数来完成这件事。

> **【推导】「只需一个向量场」凭什么？** 第 11 章的定理 11.27 断言：设 $M^n\subseteq\mathbb{R}^N$ 紧致，$N_\epsilon$ 是 $M$ 的管状邻域，$g:\partial N_\epsilon\to S^{N-1}$ 是外向 Gauss 映射；则对 $M^n$ 上**任意**只有孤立零点的光滑向量场 $X$，都有
> $$
> \operatorname{Index}(X)=\deg(g).
> $$
> 右边只依赖 $M$（管状邻域与 Gauss 映射都是 $M$ 的几何构造，与 $X$ 无关），故左边对所有这样的 $X$ 都相同。于是「找一个好算的 $X$ 算出 $\operatorname{Index}(X)$」就等于「算出了所有 $X$ 的指标和」。
>
> 这个「独立性」还可以用第 11 章的推论 11.26 来理解：任何有孤立零点的场都可以在零点附近小幅扰动成只有**非退化**零点的场而不改变总指标；而非退化零点附近，向量场是线性的，指标就是 $\operatorname{sign}\det$（引理 11.20）。所以整章可以只与「线性化的零点」打交道。
>
> 换句话说，定理 12.1 的证明被换成了下面这个等价的问题：**构造一个「容易读出零点与指标」的向量场，并算出它的指标和。** 莫尔斯函数正好提供了这样一台机器：$X=\operatorname{grad}f$，零点 $=$ 临界点，指标 $=(-1)^{\lambda}$（$\lambda$ 为负特征值个数）。

> **【推导】定理 11.27 的思路（补全「为什么指标和只依赖 $M$」）。** 设 $N_\epsilon$ 是 $M$ 的管状邻域，$\pi:N_\epsilon\to M$ 是投影。在 $N_\epsilon$ 上定义
> $$
> F(q)=X\bigl(\pi(q)\bigr)+\bigl(q-\pi(q)\bigr).
> $$
> 第一部分把向量场「沿法向平行搬运」到管状邻域上，第二部分是「向外」的法向分量；两项互相正交。于是 $F(q)=0$ 当且仅当 $q-\pi(q)=0$ 且 $X(\pi(q))=0$，即 $q\in M$ 且 $X(q)=0$。换句话说，$F$ 的零点恰好是 $X$ 的零点（看作 $N_\epsilon$ 中的点），且每个零点的局部指标不变。在边界 $\partial N_\epsilon$ 上，$q-\pi(q)$ 是外法向向量，故 $F(q)$ 指向外侧。由第 11 章的定理 11.22（$\operatorname{Index}(F;R)=\deg(F/\|F\|)$）与推论 11.24（外向场时这个度就是管状邻域边界的外向 Gauss 映射的度），得
> $$
> \operatorname{Index}(X)=\operatorname{Index}(F;N_\epsilon)=\deg(g),
> $$
> 其中 $g$ 是外向 Gauss 映射。**要点**：$g$ 只由 $M$ 在 $\mathbb{R}^N$ 中的嵌入决定，与 $X$ 无关；所以 $\operatorname{Index}(X)$ 只依赖 $M$。这就是「只需对一个向量场验证」的全部依据。

> **【易错点】定理的条件一个都不能少。**
> - **紧致**：$\mathbb{R}^2$ 上 $X(x)=(x_1,-x_2)$ 只有一个零点（鞍，指标 $-1$），而 $\chi(\mathbb{R}^2)=1$；非空开集不是紧流形，定理不适用（$\mathbb{R}^2$ 的「$\chi$」甚至没有按 (2) 定义，因为 $H^0=\mathbb{R}$、$H^i=0$ 给出 $\chi=1$，与 $-1$ 不等——所以紧致性是必需的）。
> - **孤立零点**：零点不能是一条曲线或一个区域。若零点非孤立，$\iota(X;p)$ 无从定义（第 11 章只对孤立零点定义），定理失效。
> - **切向量场**：$X$ 必须是 $M$ 的切向量场（$X(p)\in T_pM$），不能是 $\mathbb{R}^{n+k}$ 中随便一个场。
> - **「$\operatorname{Index}(X)$」是总和**：$\operatorname{Index}(X)=\sum_{p}\iota(X;p)$，不是某个单点的指标。单点指标 $\iota(X;p)$ 可以取任意整数（在二维可以造出指标为 $k$ 的零点），只有总和被锁定。

> **【译注】关于「可定向」这个假设。** 定理 12.1 的原文陈述是「紧致流形 $M$ 上的光滑向量场」（compact manifold），**没有**要求 $M$ 可定向；而 $\chi(M)$ 由贝蒂数定义，也不需要定向。事实上定理对不可定向的紧流形同样成立：例如 $\mathbb{RP}^2$ 的 $\chi=1$，故其上任何向量场的指标和都是 $1$（这与 $\mathbb{RP}^2$ 上必有零点相容）。
>
> 需要定向的是**另一条路**：例 12.18 的 Gauss–Bonnet 公式 $\frac{1}{2\pi}\int_S K\\,\mathrm{vol}_S=\chi(S)$ 里，体积形式 $\mathrm{vol}_S$ 与 Gauss 映射的度都要求 $S$ 可定向（不可定向曲面上没有整体体积形式）。所以：**零点计数版本（定理 12.1）不需要可定向；曲率积分版本（(16)）需要。** 本译本按原文陈述，不额外加「可定向」这一条。

> **【例子】二维相空间的指标速查表（$n=2$，线性化非退化时）。** 设 $X$ 在零点 $p$ 处的线性化为 $A=D_pX$（$2\times2$ 实矩阵），且 $\det A\ne0$。则由第 11 章引理 11.20，$\iota(X;p)=\operatorname{sign}(\det A)$：
>
> | 线性化的特征值 | 相图类型 | $\det A$（其符号即 $\iota$） |
> |---|---|---|
> | 同号实根 | 结点（源或汇） | $>0$，故 $\iota=+1$ |
> | 共轭复根（实部 $\ne0$） | 焦点（螺旋源/汇） | $>0$，故 $\iota=+1$ |
> | 纯虚根 | 中心 | $>0$，故 $\iota=+1$ |
> | 异号实根 | 鞍点 | $<0$，故 $\iota=-1$ |
>
> 也就是说：**结点、焦点、中心的指标都是 $+1$，只有鞍点的指标是 $-1$。** 这条表是实操中最常用的：拿到一个平衡点，算 Jacobi 矩阵的行列式符号即可。
>
> 若 $\det A=0$（退化零点），则不能这样算，必须回到定义：在零点周围取一个小圆 $\gamma(\theta)$，看归一化向量 $X(\gamma(\theta))/\|X(\gamma(\theta))\|$ 绕原点转了几圈，圈数（带方向）就是指标。例如 $X(z)=z^2$（把 $z=x+\mathrm{i}y$ 看作复变量，$X=(x^2-y^2,2xy)$）在原点：$z=re^{\mathrm{i}\theta}$ 时 $X=z^2=r^2e^{2\mathrm{i}\theta}$，绕两圈，故 $\iota=2$。**这说明指标可以是任意整数，且零点不必非退化；定理 12.1 对退化零点同样适用（只要零点孤立）。**

> **【为什么】为什么「孤立零点」自动只有有限多个？** 因为 $M$ 紧致、零点集是闭集（$X$ 连续，零点集 $=X^{-1}(0)$ 闭），而闭的离散子集在紧空间中必有限。严格说：若零点无限，则由紧性取一列收敛的零点 $p_j\to p$；由连续性 $X(p)=0$，即 $p$ 是零点的聚点，与「孤立」矛盾。$\square$ 于是 (2) 与 $\operatorname{Index}(X)$ 都是有限和，没有收敛性问题。

## 12.3 临界点与 Hessian：命题 12.2

给定 $f\in C^\infty(M,\mathbb{R})$，点 $p\in M$ 称为 $f$ 的**临界点**（critical point），如果 $d_pf=0$。（这里 $d_pf:T_pM\to\mathbb{R}$ 是 $f$ 在 $p$ 的微分；$d_pf=0$ 是不依赖坐标的条件：在所有方向的方向导数都为零。）

**命题 12.2**　设 $p\in M$ 是 $f\in C^\infty(M,\mathbb{R})$ 的临界点。

(i) 存在 $T_pM$ 上的二次型 $d_p^2f$，由下述方程刻画：

$$
d_p^2f\bigl(\alpha'(0)\bigr)=(f\circ\alpha)''(0),
$$

其中 $\alpha:(-\delta,\delta)\to M$ 是任意满足 $\alpha(0)=p$ 的光滑曲线。

(ii) 设 $h:U\to\mathbb{R}^n$ 是 $p$ 附近的坐标卡，$q=h(p)$。则复合映射

$$
\mathbb{R}^n\xrightarrow{\ D_qh^{-1}\ }T_pM\xrightarrow{\ d_p^2f\ }\mathbb{R}
$$

就是与对称矩阵

$$
\left(\frac{\partial^2(f\circ h^{-1})}{\partial x_i\partial x_j}(q)\right)
$$

相伴的二次型。

*证明.* 令 $h\circ\alpha(t)=\gamma(t)=(\gamma_1(t),\ldots,\gamma_n(t))$，$\phi=f\circ h^{-1}$。直接计算得

$$
(f\circ\alpha)'(t)=(\phi\circ\gamma)'(t)=\sum_{i=1}^{n}\frac{\partial\phi}{\partial x_i}\bigl(\gamma(t)\bigr)\,\gamma_i'(t).
$$

由于 $p$ 是临界点，$\dfrac{\partial\phi}{\partial x_i}(\gamma(0))=0$。再求导一次并代入 $t=0$，得

$$
(f\circ\alpha)''(0)=\sum_{i=1}^{n}\sum_{j=1}^{n}\frac{\partial^2\phi}{\partial x_i\partial x_j}(q)\,\gamma_i'(0)\,\gamma_j'(0).
$$

这正是 (ii) 中那个二次型在 $\gamma'(0)=D_ph(\alpha'(0))\in\mathbb{R}^n$ 处的值。(i) 与 (ii) 同时得证。$\square$

> **【推导】把「良定义」这件事说透。** 命题 12.2 里最容易被忽略的是 (i) 的**良定义性**：右端 $(f\circ\alpha)''(0)$ 看似依赖于曲线 $\alpha$ 的选取，为什么它只依赖 $\alpha'(0)$？
>
> 上面的计算已经回答了：取定坐标卡后，$(f\circ\alpha)''(0)$ 只通过 $\gamma'(0)=D_ph(\alpha'(0))$ 依赖 $\alpha$，而 $D_ph:T_pM\to\mathbb{R}^n$ 是线性同构。更具体地说，
> $$
> (f\circ\alpha)''(0)=\sum_{i,j}\frac{\partial^2\phi}{\partial x_i\partial x_j}(q)\,\gamma_i'(0)\gamma_j'(0)
> $$
> 是向量 $\gamma'(0)$ 的一个**二次型**，系数矩阵是 $\bigl(\partial^2\phi/\partial x_i\partial x_j(q)\bigr)$。所以：
> - 若两条曲线 $\alpha_1,\alpha_2$ 满足 $\alpha_1(0)=\alpha_2(0)=p$ 且 $\alpha_1'(0)=\alpha_2'(0)$，则右端相同，即 $(f\circ\alpha_1)''(0)=(f\circ\alpha_2)''(0)$；
> - 于是 $d_p^2f$ 作为 $T_pM$ 上的函数是良定义的，而且由上式它是**二次型**（齐二次，且对应的双线性型对称）。
>
> 还有一点必须说清：右端出现在**二阶导数**的位置，所以只用到了 $f$ 的二阶 jet；而 $\alpha$ 的高阶项被 $t=0$ 处的二阶导「洗掉」。这就是为什么 $d_p^2f$ 只依赖 $f$ 在 $p$ 处的二阶 Taylor 展开。

> **【推导】为什么 $d_p^2f$ 是对称的二次型？** 由上式计算，$(f\circ\alpha)''(0)=\gamma'(0)^{\mathsf{T}}H(q)\gamma'(0)$，其中 $H(q)=\bigl(\partial^2\phi/\partial x_i\partial x_j(q)\bigr)$。由于混合偏导相等（$f$ 光滑，Clairaut 定理），$H(q)$ 对称；对称矩阵给出的二次型 $v\mapsto v^{\mathsf{T}}Hv$ 自然对应一个对称双线性型（极化公式）
> $$
> B(u,v)=\tfrac12\bigl(Q(u+v)-Q(u)-Q(v)\bigr),
> $$
> 其中 $Q(v)=v^{\mathsf{T}}Hv$。所以「二次型」与「对称双线性型（Hessian）」是一回事，本书用二次型的语言陈述，只为强调「$(f\circ\alpha)''(0)$ 是 $\alpha'(0)$ 的二次函数」。

> **【为什么】为什么二阶导（Hessian）才是「决定局部形状」的正确对象？** 因为一阶导在临界点处为零，Taylor 展开中第一个非平凡的项就是二次项：
> $$
> f(p+v)=f(p)+\tfrac12\,d_p^2f(v)+o(\|v\|^2),\qquad v\in T_pM .
> $$
> 在坐标卡里就是 $\phi(q+u)=\phi(q)+\tfrac12u^{\mathsf{T}}H(q)u+o(\|u\|^2)$。于是：
> - $d_p^2f$ 正定 $\Rightarrow$ $p$ 是局部极小；
> - $d_p^2f$ 负定 $\Rightarrow$ $p$ 是局部极大；
> - $d_p^2f$ 不定 $\Rightarrow$ $p$ 是鞍点（既有上升方向也有下降方向）。
>
> **「非退化」这个假设的作用**：它保证二次项真的「支配」局部形状——因为二次型非退化时，$o(\|v\|^2)$ 项在足够小的邻域内压不过它。若退化（例如 $f(x)=x^4$ 在 $0$ 处），二次项为零，局部形状由更高阶项决定，$x^4$ 的极小与 $-x^4$ 的极大在二阶信息上完全一样，无法用 Hessian 区分。莫尔斯引理（定理 12.6）正是把「只要非退化，$o$ 项就可以被坐标变换吸收掉」这句话证成了定理。

> **【例子】在 $S^2$ 上算一个具体的 Hessian。** 取 $f:S^2\to\mathbb{R}$，$f(x)=x_3$（高度），在北极 $N=(0,0,1)$ 附近用图坐标 $h_+^{-1}(u_1,u_2)=(\sqrt{1-u_1^2-u_2^2},u_1,u_2)$。则
> $$
> \phi(u)=f\circ h_+^{-1}(u)=\sqrt{1-u_1^2-u_2^2},\qquad \phi(0)=1,\qquad \nabla\phi(0)=0 .
> $$
> 直接求二阶导：$\partial_i\phi=-u_i/\sqrt{1-\|u\|^2}$，
> $$
> \partial_i\partial_j\phi=\frac{-\delta_{ij}}{\sqrt{1-\|u\|^2}}-\frac{u_iu_j}{(1-\|u\|^2)^{3/2}},\qquad \partial_i\partial_j\phi(0)=-\delta_{ij}.
> $$
> 于是 Hessian 在 $N$ 处是 $-\mathrm{id}$：两个特征值都是 $-1$，负特征值个数 $\lambda=2$，指标为 $2$（北极是 $f$ 的极大点 ✓）。局部指标 $\iota=(−1)^2=+1$，与「汇」的直觉一致。
>
> 顺带验证命题 12.2 的良定义性：若换一个坐标卡（比如在南极用 $h_-$，或把 $u_1,u_2$ 旋转），Hessian 矩阵按 $J^{\mathsf{T}}HJ$ 变化；旋转时 $J$ 正交，$J^{\mathsf{T}}(-\mathrm{id})J=-\mathrm{id}$ 不变；而在同一点换卡时 $J$ 可逆，$-\mathrm{id}$ 的惯性指数（两个负特征值）不变。所以「指标 $=2$」与坐标卡无关 ✓。

> **【译注】** 原文此处有拼写错误：Proposition 12.2 的 (i) 写作「There exsits a quadratic form」，应为 exists；(ii) 写作「quadratic fonn」，应为 form。另有两处排版瑕疵（公式下标错位），中译按页面图核对后给出正确式子。

现在把同一件事换一个坐标卡来看。取 $p$ 附近的另一个坐标卡 $\tilde h:\tilde U\to\mathbb{R}^n$，$\tilde q=\tilde h(p)$，令 $F=\tilde h\circ h^{-1}$（定义在 $q$ 的邻域上）。把上面证明中的最后一个公式与

$$
(f\circ\alpha)''(0)=\sum_{i=1}^{n}\sum_{j=1}^{n}\frac{\partial^2\tilde\phi}{\partial x_i\partial x_j}(\tilde q)\,\tilde\gamma_i'(0)\,\tilde\gamma_j'(0)
$$

比较，其中 $\tilde\phi=f\circ\tilde h^{-1}$，$\tilde\gamma=\tilde h\circ\alpha$。设 $J$ 是 $F$ 在 $q$ 处的 Jacobi 矩阵。则对列向量有 $\tilde\gamma'(0)=J\gamma'(0)$。代入并比较，就得到矩阵恒等式

$$
\left(\frac{\partial^2\phi}{\partial x_i\partial x_j}(q)\right)=J^{\mathsf{T}}\left(\frac{\partial^2\tilde\phi}{\partial x_i\partial x_j}(\tilde q)\right)J. \qquad (3)
$$

> **【推导】把 (3) 代出来。** 由链式法则，$\tilde\phi=\phi\circ F^{-1}$，而 $F=h\circ\ldots$（注意 $F=\tilde h\circ h^{-1}$，故 $\phi=f\circ h^{-1}=f\circ\tilde h^{-1}\circ\tilde h\circ h^{-1}=\tilde\phi\circ F$）。于是对 $\phi=\tilde\phi\circ F$ 求两次偏导：
> $$
> \frac{\partial^2\phi}{\partial x_i\partial x_j}=\sum_{r,s}\frac{\partial^2\tilde\phi}{\partial y_r\partial y_s}\frac{\partial F_r}{\partial x_i}\frac{\partial F_s}{\partial x_j}+\sum_{r}\frac{\partial\tilde\phi}{\partial y_r}\frac{\partial^2F_r}{\partial x_i\partial x_j}.
> $$
> 在**临界点**处第二项为零（$\partial\tilde\phi/\partial y_r(\tilde q)=0$，因为 $d_pf=0$ 在两个坐标卡下都成立）。而 $J=\bigl(\partial F_r/\partial x_i\bigr)$，故第一项正是 $J^{\mathsf{T}}\tilde H J$，即 (3)。$\square$
>
> **这条式子的意义**：Hessian 作为**矩阵**依赖坐标卡（它按 $J^{\mathsf{T}}(\cdot)J$ 变换），但它的**秩**与**惯性指数**（正、负特征值个数）在合同变换下不变（Sylvester 惯性定律）。所以「非退化」「负特征值个数」这两个概念是流形上的、不依赖坐标卡的概念——这正是下一节定义 12.3 的合法性所在。

## 12.4 非退化临界点、莫尔斯函数与指标：定义 12.3

**定义 12.3**　$f\in C^\infty(M,\mathbb{R})$ 的临界点 $p\in M$ 称为**非退化的**（non-degenerate），如果命题 12.2(ii) 中的矩阵可逆。若 $f$ 的所有临界点都非退化，则称 $f$ 为**莫尔斯函数**（Morse function）。

非退化临界点 $p$ 的**指标**（index）是这样一个子空间 $V\subseteq T_pM$ 的**最大维数**：$d_p^2f$ 在 $V$ 上的限制是负定的。

> **【为什么】为什么用「负定子空间的最大维数」来定义指标，而不用「负特征值个数」？** 因为前者是**坐标无关**的几何说法：它只用到二次型 $d_p^2f$ 与子空间 $V$ 这两个对象，不需要先选基、求矩阵、算特征值。但两者其实是同一个数——这就是 Sylvester 惯性定律的内容，下面给出证明。用几何定义的好处是：你可以在任何方便的坐标卡里算它（算出来一样），也可以在几何上直接看出它（例如 $S^2$ 上高度函数在北极的指标是 $2$：$T_pS^2$ 的两个方向都让高度下降）。

> **【推导】指标 $=$ 负特征值个数（Sylvester 惯性定律的初等证明）。** 设 $Q=d_p^2f$ 是 $T_pM$ 上的对称二次型（$\dim=n$）。取一组基把 $Q$ 对角化（对称矩阵可正交对角化），设其正特征值个数为 $n_+$、负特征值个数为 $n_-$、零特征值个数为 $n_0$，且 $n_++n_-+n_0=n$。记 $W$ 为「正特征向量与零特征向量共同张成的子空间」，则 $\dim W=n-n_+$，且在 $W$ 上 $Q$ 是**半正定**的（$Q(w)\ge0$ 对一切 $w\in W$）。
> 若 $V\subseteq T_pM$ 使 $Q|_V$ **负定**，则 $V\cap W=\{0\}$：否则取 $0\neq v\in V\cap W$，由 $V$ 得 $Q(v)<0$、由 $W$ 得 $Q(v)\ge0$，矛盾。于是
> $$
> \dim V+\dim W\le n\ \Longrightarrow\ \dim V\le n-(n-n_+)=n_+ .
> $$
> 另一方面，负特征向量张成的子空间维数为 $n_-$，且 $Q$ 在其上负定，故最大维数恰为 $n_-$。两者合起来：**「最大维数」$=n_-$**。$\square$
>
> 特别地，$p$ 非退化 $\iff n_0=0\iff Q$ 的矩阵可逆。

> **【易错点】三个「指标」不要混。** 本书里 **index** 这个词被用在三个地方，读者极易混淆，务必分清：
> 1. **莫尔斯指标** $\lambda$（定义 12.3）：非退化临界点处**负特征值个数**，取值 $0,\ldots,n$。它描述「临界点附近 $f$ 下降的方向有几个」。
> 2. **局部指标** $\iota(X;p)$（第 11 章定义 11.19）：向量场孤立零点处的一个**整数**，由零点附近方向映射的度定义，可正可负。它描述「零点附近的绕数」。
> 3. **总指标** $\operatorname{Index}(X)$：全体零点局部指标之和，$\operatorname{Index}(X)=\sum_p\iota(X;p)$。
>
> 引理 12.9 将是三者之间的桥：**对梯度型向量场，$\iota(X;p)=(-1)^\lambda$。** 请把这句话先记住。

> **【例子】二维的三种基本模式（$\lambda=0,1,2$）。** 设 $n=2$，$p$ 非退化。
> - $\lambda=0$：Hessian 正定，$p$ 是局部极小 → 向量场 $\operatorname{grad}f$ 在 $p$ 附近「向外流出」，是**源**。$\iota=(-1)^0=+1$。
> - $\lambda=1$：Hessian 有一个正、一个负特征值，$p$ 是**鞍点**。$\iota=(-1)^1=-1$。
> - $\lambda=2$：Hessian 负定，$p$ 是局部极大 → 流「向内汇聚」，是**汇**。$\iota=(-1)^2=+1$。
>
> 这与第 11 章的图像一致（源、汇指标 $+1$，鞍指标 $-1$），也解释了为什么 $\chi(S^2)=2$ 与「球面上至少有一个源和一个汇」在计数上相容：$+1+1=2$。

## 12.5 例 12.5：二次型的标准模型

**例 12.5**　设 $f:\mathbb{R}^n\to\mathbb{R}$ 为

$$
f(x)=c-x_1^2-x_2^2-\cdots-x_\lambda^2+x_{\lambda+1}^2+\cdots+x_n^2,
$$

其中 $x\in\mathbb{R}^n$，$\lambda\in\mathbb{Z}$，$0\le\lambda\le n$。由于

$$
\operatorname{grad}_x(f)=2(-x_1,-x_2,\ldots,-x_\lambda,x_{\lambda+1},\ldots,x_n),
$$

$0$ 是 $f$ 的唯一临界点。并且

$$
\left(\frac{\partial^2f}{\partial x_i\partial x_j}(0)\right)=\operatorname{diag}(-2,-2,\ldots,-2,2,\ldots,2),
$$

其中恰有 $\lambda$ 个对角元等于 $-2$。因此原点是**非退化的、指标为 $\lambda$** 的临界点。我们注意：向量场 $\operatorname{grad}(f)$ 以原点为唯一零点，且该零点是**非退化的、指标为 $(-1)^\lambda$**。

> **【译注】** 原文此例的设定印作「where $x\in\mathbb{R}$, $\lambda\in\mathbb{Z}$ and $0\le\lambda\le n$」，第一句的 $x\in\mathbb{R}$ 应为 $x\in\mathbb{R}^n$（页面图亦如此，属笔误）。另外末句的「index $(-1)^\lambda$」指的是**向量场零点的局部指标** $\iota(\operatorname{grad}f;0)$，不是莫尔斯指标 $\lambda$——原文同样用了 index 一词，请注意区分（见上一节【易错点】）。

> **【推导】为什么 $\iota(\operatorname{grad}f;0)=(-1)^\lambda$？两种算法。**
> **算法一（直接算度）。** 归一化方向映射
> $$
> F(x)=\frac{\operatorname{grad}f(x)}{\|\operatorname{grad}f(x)\|}
> $$
> 在原点附近就是 $\mathbb{R}^n-\{0\}\to S^{n-1}$ 的映射 $x\mapsto \frac{(-x_1,\ldots,-x_\lambda,x_{\lambda+1},\ldots,x_n)}{\|x\|}$（正因子 $2$ 与 $\|x\|$ 约掉）。它由 $\lambda$ 个坐标反射（在每个负方向把 $x_i$ 换成 $-x_i$）再复合恒等映射得到，而每个反射作为 $S^{n-1}\to S^{n-1}$ 的映射度都是 $-1$（它是超平面反射在球面上的限制，行列式为 $-1$ 的线性映射）。度是乘性的，故 $\iota=\deg F=(-1)^\lambda$。
> **算法二（线性化行列式）。** 由第 11 章引理 11.20，非退化零点的局部指标等于其线性化映射行列式的符号：
> $$
> \iota(X;p)=\operatorname{sign}\det\bigl(D_0F\bigr).
> $$
> 这里 $D_0(\operatorname{grad}f)=\operatorname{Hess}f(0)=\operatorname{diag}(-2,\ldots,-2,2,\ldots,2)$，其行列式为 $(-2)^\lambda 2^{n-\lambda}$，符号为 $(-1)^\lambda$。故 $\iota=(-1)^\lambda$。$\square$
>
> 两种算法给出同一答案，这也验证了「负特征值个数决定符号」这一直觉：每多一个负方向就多一个反射，符号翻一次。

> **【与后文】** 例 12.5 是本章的「局部标准模型」：定理 12.6（莫尔斯引理）说任何非退化临界点都可以通过坐标变换化成本例的形状，而定义 12.7(ii) 正是要求向量场在该坐标下**恰好等于**本例的梯度场。于是「局部指标 = $(-1)^\lambda$」这件事，本质上只需要在这一个模型里算一次。这也是数学里常见的套路：**先证局部标准形，再在标准形上做计算。**

> **【例子】三维的四种「标准形」。** 取 $n=3$，$c=0$。
> - $\lambda=0$：$f=-x_1^2-x_2^2-x_3^2$，$0$ 是极大点（$f\le0$），$\operatorname{grad}f=-2x$，线性化行列式 $(-2)^3<0$，$\iota=+1$（汇）。
> - $\lambda=1$：$f=-x_1^2+x_2^2+x_3^2$，$0$ 是「$1$ 维稳定、$2$ 维不稳定」的鞍，行列式 $(-2)(2)(2)<0$，$\iota=-1$。
> - $\lambda=2$：$f=-x_1^2-x_2^2+x_3^2$，行列式 $(-2)^2(2)>0$，$\iota=+1$。
> - $\lambda=3$：$f=x_1^2+x_2^2+x_3^2$，极小（源），行列式 $2^3>0$，$\iota=+1$。
>
> 注意 $\lambda$ 与 $\iota$ 的关系只是**奇偶性**：$\lambda$ 偶则 $\iota=+1$，$\lambda$ 奇则 $\iota=-1$。所以「指标」这个名字在莫尔斯理论里数的是**维数**，在向量场理论里数的是**符号**，两者由 $(-1)^\lambda$ 相连。**在三维里，指标为 $+1$ 的零点既有「源」「汇」，也有「二维鞍」；只看 $\iota$ 分不清它们。**

## 12.6 定理 12.4：几乎所有的「距离平方」都是莫尔斯函数

定理 12.1 的证明需要一个**莫尔斯函数**。第一个问题就是：紧致流形上到底有没有莫尔斯函数？答案是「多得是」，下面的定理给出一个极其方便的造法。

**定理 12.4**　对几乎所有的 $p_0\in\mathbb{R}^{n+k}$，由

$$
f(p)=\tfrac12\|p-p_0\|^2
$$

定义的函数 $f:M\to\mathbb{R}$ 是莫尔斯函数。

> **【直观】** 把 $M$ 嵌在 $\mathbb{R}^{n+k}$ 里，从点 $p_0$ 向 $M$ 上各点「打个灯」：$f(p)$ 就是 $p$ 到 $p_0$ 距离平方的一半。它的临界点是那些「$p-p_0$ 垂直于 $M$」的点（从 $p_0$ 看过去，$p$ 正好是 $M$ 的「轮廓点」）。定理说：只要 $p_0$ 取得不巧得离谱（避开一个测度为零的坏集合），这些轮廓点就全是非退化的。这与「高度函数」是同一件事——当 $p_0$ 远在无穷远、且方向取 $v$ 时，$f(p)\approx \tfrac12\|p_0\|^2-\langle p_0,p\rangle+\tfrac12\|p\|^2$，主项就是「沿 $v$ 方向的高度」。

> **【为什么】为什么需要「几乎所有」这个限定？** 因为对特殊的 $p_0$，轮廓点可能退化。最简单的例子：$M=S^2\subset\mathbb{R}^3$，$p_0=0$（球心），则 $f\equiv\tfrac12$ 是常数，**每个**点都是临界点，全都退化。另一个例子：$M$ 是圆柱面，$p_0$ 在轴线上时，$f$ 沿母线方向是常数，临界点成一条线。定理说的是：这些坏 $p_0$ 构成一个「小」集合（Lebesgue 测度为零），随便挑一个 $p_0$ 几乎必然是好点。证明用的是 **Sard 定理**——这正是「几乎所有」三个字的出处。

*证明.* 设 $g:\mathbb{R}^n\to M$ 是局部参数化，并设 $Y_j:\mathbb{R}^n\to\mathbb{R}^{n+k}$（$j=1,\ldots,k$）是光滑映射，使得对一切 $x\in\mathbb{R}^n$，$Y_1(x),\ldots,Y_k(x)$ 构成 $T_{g(x)}M^{\perp}$ 的一组基。由引理 9.21 我们知道 $M$ 可以被至多可数个这种类型的坐标片 $g(U)$ 覆盖。因此只需对 $g(U)$（而不是整个 $M$）证明断言。

定义 $\Phi:\mathbb{R}^{n+k}\to\mathbb{R}^{n+k}$ 为

$$
\Phi(x,t)=g(x)+\sum_{j=1}^{k}t_jY_j(x)\qquad(x\in\mathbb{R}^n,\ t\in\mathbb{R}^k). \qquad (4)
$$

由 Sard 定理，只需证明：若 $p_0$ 是 $\Phi$ 的**正则值**，则 $f$ 在 $g(U)$ 上是莫尔斯函数。令 $k=f\circ g:\mathbb{R}^n\to\mathbb{R}$（原文此处把 $k$ 印成了 $f\circ g:\mathbb{R}^n\to\mathbb{R}^n$，应为 $\to\mathbb{R}$），我们改为证明 $k$ 在 $\mathbb{R}^n$ 上是莫尔斯函数。我们有

$$
k(x)=\tfrac12\langle g(x)-p_0,\ g(x)-p_0\rangle, \qquad (5)
$$

其中 $\langle\cdot,\cdot\rangle$ 表示 $\mathbb{R}^{n+k}$ 中的标准内积。

由于 $\langle\partial g/\partial x_i(x),Y_\nu(x)\rangle=0$，对 $x_j$ 求导可得

$$
\left\langle\frac{\partial^2g}{\partial x_i\partial x_j},\ Y_\nu\right\rangle=-\left\langle\frac{\partial g}{\partial x_i},\ \frac{\partial Y_\nu}{\partial x_j}\right\rangle. \qquad (6)
$$

由 (5) 得

$$
\frac{\partial k}{\partial x_i}=\left\langle g(x)-p_0,\ \frac{\partial g}{\partial x_i}\right\rangle, \qquad (7)
$$

从而

$$
\frac{\partial^2k}{\partial x_i\partial x_j}=\left\langle\frac{\partial g}{\partial x_j},\ \frac{\partial g}{\partial x_i}\right\rangle+\left\langle g(x)-p_0,\ \frac{\partial^2g}{\partial x_i\partial x_j}\right\rangle. \qquad (8)
$$

再由 (4)，

$$
\frac{\partial\Phi}{\partial x_j}=\frac{\partial g}{\partial x_j}+\sum_{\nu=1}^{k}t_\nu\frac{\partial Y_\nu}{\partial x_j},\qquad \frac{\partial\Phi}{\partial t_\nu}=Y_\nu. \qquad (9)
$$

设 $p_0$ 是 $\Phi$ 的正则值，$x$ 是 $k$ 的临界点。由 (7) 得 $g(x)-p_0\in T_{g(x)}M^{\perp}$。于是存在唯一的 $t\in\mathbb{R}^k$ 使

$$
g(x)-p_0=-\sum_{\nu=1}^{k}t_\nu Y_\nu(x), \qquad (10)
$$

且 $(x,t)\in\Phi^{-1}(p_0)$。(9) 中的 $n+k$ 个向量在点 $(x,t)$ 处线性无关。在该点，(8)、(10)、(6) 与 (9) 给出

$$
\begin{aligned}
\frac{\partial^2k}{\partial x_i\partial x_j}
&=\left\langle\frac{\partial g}{\partial x_j},\frac{\partial g}{\partial x_i}\right\rangle-\left\langle\sum_{\nu=1}^{k}t_\nu Y_\nu,\ \frac{\partial^2g}{\partial x_i\partial x_j}\right\rangle\\
&=\left\langle\frac{\partial g}{\partial x_j},\frac{\partial g}{\partial x_i}\right\rangle+\left\langle\sum_{\nu=1}^{k}\frac{\partial Y_\nu}{\partial x_j},\ \frac{\partial g}{\partial x_i}\right\rangle
=\left\langle\frac{\partial\Phi}{\partial x_j},\ \frac{\partial g}{\partial x_i}\right\rangle.
\end{aligned}
$$

设 $A$ 是由 (9) 中那些向量为**行**构成的可逆 $(n+k)\times(n+k)$ 矩阵。则 $AD_xg$ 具有如下形式：

$$
AD_xg=\begin{pmatrix}
\dfrac{\partial^2k}{\partial x_1\partial x_1}&\cdots&\dfrac{\partial^2k}{\partial x_1\partial x_n}\\
\vdots&&\vdots\\
\dfrac{\partial^2k}{\partial x_n\partial x_1}&\cdots&\dfrac{\partial^2k}{\partial x_n\partial x_n}\\
0&\cdots&0\\
\vdots&&\vdots\\
0&\cdots&0
\end{pmatrix}.
$$

由于 $D_xg$ 的秩为 $n$，$AD_xg$ 的秩也是 $n$。于是 $n\times n$ 矩阵 $\bigl(\partial^2k/\partial x_i\partial x_j(x)\bigr)$ 可逆。这说明 $x$ 是非退化临界点。$\square$

> **【推导】逐条补全证明里跳过的步骤。**
>
> **一、为什么 $k$ 是莫尔斯函数就推出 $f$ 是莫尔斯函数？** $f\circ g=k$，而 $g$ 是参数化（局部微分同胚到 $M$）。$k$ 的临界点 $x$ 对应 $f$ 的临界点 $g(x)$：$d_x(f\circ g)=d_{g(x)}f\circ D_xg$，其中 $D_xg$ 是单射（秩 $n$），故 $d_xk=0\iff d_{g(x)}f=0$（注意 $d_{g(x)}f$ 定义在 $T_{g(x)}M$ 上，而 $D_xg$ 满射到 $T_{g(x)}M$）。非退化性等价地由 (3) 的合同变换保持（$D_xg$ 扮演 $J$ 的角色，$J^{\mathsf{T}}HJ$ 可逆 $\iff H$ 可逆）。所以只需在参数域里证。
>
> **二、(6) 怎么来的。** 由 $\langle\partial g/\partial x_i,Y_\nu\rangle\equiv0$ 对 $x_j$ 求偏导：
> $$
> 0=\frac{\partial}{\partial x_j}\left\langle\frac{\partial g}{\partial x_i},Y_\nu\right\rangle=\left\langle\frac{\partial^2g}{\partial x_j\partial x_i},Y_\nu\right\rangle+\left\langle\frac{\partial g}{\partial x_i},\frac{\partial Y_\nu}{\partial x_j}\right\rangle,
> $$
> 移项即得 (6)（混合偏导可交换，$\partial^2g/\partial x_j\partial x_i=\partial^2g/\partial x_i\partial x_j$）。
>
> **三、(7) 与 (8) 怎么来的。** 把 (5) 展开：$k=\tfrac12\langle g,g\rangle-\langle g,p_0\rangle+\tfrac12\langle p_0,p_0\rangle$。于是
> $$
> \frac{\partial k}{\partial x_i}=\left\langle\frac{\partial g}{\partial x_i},g\right\rangle-\left\langle\frac{\partial g}{\partial x_i},p_0\right\rangle=\left\langle\frac{\partial g}{\partial x_i},g-p_0\right\rangle,
> $$
> 即 (7)（内积对称）。再对 $x_j$ 求导：
> $$
> \frac{\partial^2k}{\partial x_j\partial x_i}=\left\langle\frac{\partial^2g}{\partial x_j\partial x_i},g-p_0\right\rangle+\left\langle\frac{\partial g}{\partial x_i},\frac{\partial g}{\partial x_j}\right\rangle,
> $$
> 即 (8)（注意 (8) 的书写顺序：第一项 $\langle\partial g/\partial x_j,\partial g/\partial x_i\rangle$，内积对称故与上式相同）。
>
> **四、为什么 $x$ 是临界点就给出 (10)。** 由 (7)，$d_xk=0$ 意味着 $\langle g(x)-p_0,\partial g/\partial x_i(x)\rangle=0$ 对一切 $i$ 成立。而 $\{\partial g/\partial x_i\}$ 张成 $T_{g(x)}M$，故 $g(x)-p_0\perp T_{g(x)}M$，即 $g(x)-p_0\in T_{g(x)}M^{\perp}$。由假设 $Y_\nu(x)$ 是该正交补的一组基，故有唯一的系数 $t_\nu$ 使 (10) 成立。并且 $\Phi(x,t)=g(x)+\sum t_\nu Y_\nu(x)=g(x)-(g(x)-p_0)=p_0$，即 $(x,t)\in\Phi^{-1}(p_0)$。
>
> **五、为什么 (9) 的 $n+k$ 个向量线性无关。** 它们恰是 $\partial\Phi/\partial x_1,\ldots,\partial\Phi/\partial x_n,\partial\Phi/\partial t_1,\ldots,\partial\Phi/\partial t_k$，即 $\Phi$ 在 $(x,t)$ 处的 Jacobi 矩阵的列。$p_0$ 是正则值意味着 $D_{(x,t)}\Phi$ 满射；而它是 $(n+k)\times(n+k)$ 方阵，满射即可逆，故列线性无关。这同时说明 $A$（以这些向量为行）可逆。
>
> **六、为什么 $AD_xg$ 的秩是 $n$。** $A$ 可逆，$D_xg$ 的秩为 $n$（参数化），故秩不变。而 $AD_xg$ 的前 $n$ 行是 Hessian、后 $k$ 行全零，其秩为 $n$ 当且仅当 Hessian 可逆。$\square$

> **【常见困惑】「$p_0$ 是 $\Phi$ 的正则值」这个条件在几何上是什么意思？** $\Phi$ 把「$M$ 上的点 + 法向偏移 $t$」送到 $\mathbb{R}^{n+k}$，它是管状邻域的坐标化。$p_0$ 是 $\Phi$ 的正则值，意思是：$p_0$ 的每个原像 $(x,t)$ 处，$\Phi$ 都是局部微分同胚。等价地，$p_0$ 不在「焦散面」（focal set）上——从 $M$ 出发的法向射线只要**不聚焦**到 $p_0$，$p_0$ 就是正则值。球面 $S^2$ 的焦散面正是球心（所有法向射线汇聚处），所以 $p_0=0$ 是唯一的坏点，这与上面的例子吻合。Sard 定理保证焦散面测度为零。

> **【推导】Sard 定理在这里怎么用。** Sard 定理说：光滑映射 $\Phi:\mathbb{R}^{n+k}\to\mathbb{R}^{n+k}$ 的临界值集在 $\mathbb{R}^{n+k}$ 中的 Lebesgue 测度为零。所谓临界值是「不是正则值」的点，即某个原像处 $D\Phi$ 退化的那些值。于是「$\Phi$ 的正则值」构成一个**满测度**的集合，特别地在每个非空开集中都有正则值。
>
> 本定理的用法是：**先证明「若 $p_0$ 是 $\Phi$ 的正则值，则 $f$ 在 $g(U)$ 上是莫尔斯函数」，再用 Sard 排除坏点。** 因为 $M$ 被至多可数个坐标片 $g(U)$ 覆盖，而每个坐标片对应的坏点集是零测集，可数个零测集之并仍是零测集。所以「几乎所有的 $p_0$」都能使 $f$ 在**整个** $M$ 上是莫尔斯函数。这就是为什么定理说的是「几乎所有」而不是「存在」——它给出的是一个满测度的好集合，比存在性强得多。

> **【例子】环面上的距离平方函数。** 设 $M=T^2\subset\mathbb{R}^3$ 是标准环面（大半径 $R>r>0$）。若 $p_0$ 在环面的轴线上（$p_0=(0,0,z)$），则 $f(p)=\tfrac12\|p-p_0\|^2$ 在环面的两个「纬圆」上是常数（因为环面对称），临界点成整条圆——退化，$f$ 不是莫尔斯函数。若 $p_0$ 偏离轴线，对称性破坏，临界点变成有限个（通常 $4$ 个：内、外、上、下的轮廓点），且都是非退化的。**这就是「$p_0$ 落在焦散面上时退化、离开时非退化」的最直观例子。** 在 $\mathbb{R}^3$ 中，环面的焦散面由轴线和另外几张曲面组成，测度为零。
>
> 这个例子对相空间分析有直接启发：若你的系统有连续对称性（例如旋转对称），沿对称方向取「高度」或「距离」这类函数，临界点容易退化成子流形；此时应当**扰动**对称性（或改用对称不变的函数并单独处理），才能得到莫尔斯函数。定理 12.4 的「几乎所有 $p_0$」正是这种「一般位置」思想。

> **【易错点】「几乎所有 $p_0$ 是正则值」并不等于「每个 $p_0$ 都给出莫尔斯函数」，也不等于「莫尔斯函数很少」。** 事实上莫尔斯函数在 $C^\infty(M,\mathbb{R})$ 中是**开稠密**的（这是莫尔斯理论的另一条基础定理，本书未证）；定理 12.4 只是提供了一个具体的、可写的稠密族。

## 12.7 定理 12.6：莫尔斯引理

**定理 12.6**　设 $p\in M^n$ 是 $f\in C^\infty(M,\mathbb{R})$ 的非退化临界点。则存在 $C^\infty$ 坐标卡 $h:U\to h(U)\subseteq\mathbb{R}^n$，$p\in U$，$h(p)=0$，使得

$$
f\circ h^{-1}(x)=f(p)+\sum_{i=1}^{n}\delta_i x_i^2,\qquad x\in h(U),
$$

其中 $\delta_i=\pm1$（$1\le i\le n$）。（再作一次坐标置换，就可以把 $f$ 化成例 12.5 给出的标准形。）

> **【为什么】这条引理是整章的「局部化引擎」。** 它说的是一件很强的事：**在非退化临界点附近，任何光滑函数都可以通过换坐标变成纯二次型**——没有三次项、四次项，也没有交叉项。于是：
> - 局部指标 $\lambda$ 可以数出来：$\lambda=\#\{i:\delta_i=-1\}$；
> - 局部形状只由 $\lambda$ 决定，与 $f$ 的其他细节无关（这正是「莫尔斯理论只依赖离散数据」的根源）；
> - 定义 12.7(ii) 的「标准形要求」不是人为限制，而是**总能做到**的（对合适的坐标卡）。
>
> 与「线性代数里任何非退化二次型都能配成平方和」相比，这条引理是它的**非线性版本**：不仅二次项可以配平方，连高阶项都能被坐标变换吸收掉。

*证明.* 把 $f$ 换成 $f-f(p)$，可设 $f(p)=0$。由于问题是局部的且微分同胚不变的，我们还可以设 $f\in C^\infty(W,\mathbb{R})$，其中 $W$ 是 $\mathbb{R}^n$ 中 $0$ 的一个开凸邻域，且所考虑的非退化临界点是 $0$，$f(0)=0$。

把 $f$ 写成

$$
f(x)=\sum_{i=1}^{n}x_ig_i(x),\qquad g_i(x)=\int_0^1\frac{\partial f(tx)}{\partial x_i}\,\mathrm{d}t .
$$

由于 $g_i(0)=\dfrac{\partial f}{\partial x_i}(0)=0$，可以重复一次，得

$$
g_i(x)=\sum_{j=1}^{n}x_jg_{ij}(x),\qquad g_{ij}(x)=\int_0^1\frac{\partial g_i(sx)}{\partial x_j}\,\mathrm{d}s .
$$

于是在 $W$ 上

$$
f(x)=\sum_{i=1}^{n}\sum_{j=1}^{n}x_ix_jg_{ij}(x),
$$

其中 $g_{ij}\in C^\infty(W,\mathbb{R})$。若引入 $h_{ij}=\tfrac12(g_{ij}+g_{ji})$，则 $(h_{ij})$ 成为 $W$ 上的对称 $n\times n$ 光滑函数矩阵，并且

$$
f(x)=\sum_{i=1}^{n}\sum_{j=1}^{n}x_ix_jh_{ij}(x). \qquad (11)
$$

对 (11) 求两次导并代入 $0$，得

$$
\frac{\partial^2f}{\partial x_i\partial x_j}(0)=2h_{ij}(0).
$$

特别地，矩阵 $(h_{ij}(0))$ 可逆。

回到原来的 $f\in C^\infty(M,\mathbb{R})$。我们对 $k$ 作归纳，试图说明定理中的 $C^\infty$ 坐标卡 $h$ 可以选得使 $f\circ h^{-1}$ 由 (11) 给出，其中

$$
(h_{ij})=\begin{pmatrix}D&0\\0&E\end{pmatrix},
$$

$D$ 是形如 $\operatorname{diag}(\pm1,\ldots,\pm1)$ 的 $(k-1)\times(k-1)$ 矩阵，$E$ 是某个 $(n-k+1)\times(n-k+1)$ 的光滑函数对称矩阵。于是归纳地假设

$$
f(x)=\sum_{i=1}^{k-1}\delta_ix_i^2+\sum_{i=k}^{n}\sum_{j=k}^{n}x_ix_jh_{ij}(x),\qquad \delta_i=\pm1, \qquad (12)
$$

对原点邻域 $W$ 中的 $x$ 成立。我们知道子块 $E$ 在 $0$ 处可逆。首先作 $x_k,\ldots,x_n$ 的一个线性变换，使新的变量仍满足 (12) 且 $h_{kk}(0)\neq0$。由连续性可以假设 $h_{kk}(x)$ 在整个 $W$ 上有恒定符号 $\delta_k=\pm1$。令

$$
q=\sqrt{|h_{kk}|}\in C^\infty(W,\mathbb{R}),
$$

并引入新变量：

$$
y_k=q(x)\left(x_k+\sum_{i=k+1}^{n}x_i\frac{h_{ik}(x)}{h_{kk}(x)}\right),\qquad y_j=x_j\quad(j\neq k,\ 1\le j\le n).
$$

$y$ 作为 $x$ 的函数的 Jacobi 行列式容易看出满足 $\partial y_k/\partial x_k(0)=q(0)\neq0$。因此这个变量替换定义了围绕 $0$ 的一个局部微分同胚。在 $0$ 的邻域内，对 $y=\Psi(x)$ 有

$$
\begin{aligned}
f\circ\Psi^{-1}(y)=f(x)
&=\sum_{i=1}^{k-1}\delta_ix_i^2+x_k^2h_{kk}(x)+2x_k\sum_{j=k+1}^{n}x_jh_{jk}(x)+\sum_{i=k+1}^{n}\sum_{j=k+1}^{n}x_ix_jh_{ij}(x)\\
&=\sum_{i=1}^{k-1}\delta_ix_i^2+h_{kk}(x)\left(x_k+\sum_{j=k+1}^{n}x_j\frac{h_{jk}(x)}{h_{kk}(x)}\right)^2\\
&\qquad-h_{kk}(x)\left(\sum_{j=k+1}^{n}x_j\frac{h_{jk}(x)}{h_{kk}(x)}\right)^2+\sum_{i=k+1}^{n}\sum_{j=k+1}^{n}x_ix_jh_{ij}(x)\\
&=\sum_{i=1}^{k}\delta_iy_i^2+\sum_{i=k+1}^{n}\sum_{j=k+1}^{n}y_iy_j\tilde h_{ij}(x)\\
&=\sum_{i=1}^{k}\delta_iy_i^2+\sum_{i=k+1}^{n}\sum_{j=k+1}^{n}y_iy_j\tilde h_{ij}\circ\Psi^{-1}(y),
\end{aligned}
$$

其中 $\tilde h_{ij}\in C^\infty(W,\mathbb{R})$。这就完成了归纳步。$\square$

> **【推导】证明的第一段：那个「积分余项」是怎么想出来的。** 核心是微积分基本定理的「带参数」形式。对 $t\mapsto f(tx)$ 求导并用链式法则：
> $$
> f(x)-f(0)=\int_0^1\frac{\mathrm{d}}{\mathrm{d}t}f(tx)\,\mathrm{d}t=\int_0^1\sum_{i=1}^{n}\frac{\partial f}{\partial x_i}(tx)\,x_i\,\mathrm{d}t=\sum_{i=1}^{n}x_i\underbrace{\int_0^1\frac{\partial f}{\partial x_i}(tx)\,\mathrm{d}t}_{=:g_i(x)} .
> $$
> 这一步是恒等式，没有任何假设（$W$ 取凸的、含线段 $[0,x]$，保证 $tx\in W$）。第二次重复：$g_i(0)=\partial_if(0)=0$（临界点！），所以对 $g_i$ 再用同样的技巧：
> $$
> g_i(x)-g_i(0)=\int_0^1\frac{\mathrm{d}}{\mathrm{d}s}g_i(sx)\,\mathrm{d}s=\sum_{j}x_j\int_0^1\frac{\partial g_i}{\partial x_j}(sx)\,\mathrm{d}s=\sum_j x_jg_{ij}(x).
> $$
> 于是 $f=\sum_{i,j}x_ix_jg_{ij}$。注意 $g_{ij}$ 一般**不对称**，所以最后一步要对称化：因为 $x_ix_j$ 对称，$\sum x_ix_jg_{ij}=\sum x_ix_jg_{ji}$，取平均即得对称的 $h_{ij}$。**这就是 (11) 的全部内容：两次「抽掉一个 $x$」+ 一次对称化。**
>
> 还有 $\partial^2f/\partial x_i\partial x_j(0)=2h_{ij}(0)$：对 (11) 直接求导，$\partial_i\partial_j(x_ix_jh_{ij})$ 在 $0$ 处只留下 $2h_{ij}(0)$（其余项含 $x$ 因子，在 $0$ 处消失）。故「$0$ 非退化」$\iff(h_{ij}(0))$ 可逆。

> **【推导】归纳步的实质：配方法 $=$ Schur 补（分块高斯消元）。** 这是全证明最值得看穿的地方。设当前矩阵分块为
> $$
> H=\begin{pmatrix}D&0\\0&E\end{pmatrix},\qquad D=\operatorname{diag}(\delta_1,\ldots,\delta_{k-1}),\quad E=(h_{ij})_{i,j\ge k}.
> $$
> 第一步「线性变换使 $h_{kk}(0)\neq0$」只是在 $E$ 上换基，使新的第 $(k,k)$ 元非零（$E$ 可逆保证可以做到）。第二步是**配方**：把涉及 $x_k$ 的项写成
> $$
> x_k^2h_{kk}+2x_k\sum_{j>k}x_jh_{jk}=h_{kk}\Bigl(x_k+\sum_{j>k}x_j\frac{h_{jk}}{h_{kk}}\Bigr)^2-h_{kk}\Bigl(\sum_{j>k}x_j\frac{h_{jk}}{h_{kk}}\Bigr)^2 .
> $$
> 用 $y_k=q\bigl(x_k+\sum_{j>k}x_jh_{jk}/h_{kk}\bigr)$（$q=\sqrt{|h_{kk}|}$）把第一项变成 $\delta_ky_k^2$（因为 $h_{kk}(x_k+\cdots)^2=\operatorname{sign}(h_{kk})y_k^2=\delta_ky_k^2$），第二项则并入尾块的二次型：
> $$
> \tilde h_{ij}=h_{ij}-\frac{h_{ik}h_{jk}}{h_{kk}},\qquad i,j\ge k+1 .
> $$
> 这正是矩阵 $E$ 关于其第 $(k,k)$ 元的 **Schur 补**！也就是说，归纳步就是「对对称矩阵做一次带变量替换的高斯消元」，而 $y_k$ 里的那个平移项正是消元时用来消去交叉项的「乘数」。$\square$

> **【推导】归纳过程中「尾块始终可逆」这件事为什么保持？** 归纳假设是：在坐标 $x$ 下，矩阵分块为 $\begin{pmatrix}D&0\\0&E\end{pmatrix}$ 且 $E(0)$ 可逆。做完第 $k$ 步（配平方）后，新的尾块是 $E$ 的 Schur 补
> $$
> \tilde E=E-\frac{1}{h_{kk}}\begin{pmatrix}h_{k+1,k}\\ \vdots\\ h_{n,k}\end{pmatrix}\bigl(h_{k+1,k},\ldots,h_{n,k}\bigr).
> $$
> 它在 $0$ 处可逆吗？答案是肯定的，而且这正是**分块矩阵的行列式公式**：
> $$
> \det\begin{pmatrix}h_{kk}&\ast\\ \ast&E\end{pmatrix}=h_{kk}\det\tilde E .
> $$
> 左边那个分块矩阵就是 $H$ 在 $0$ 处的矩阵（相差一个行、列置换），而 $H(0)$ 可逆、$h_{kk}(0)\ne0$，故 $\tilde E(0)$ 可逆 ✓。所以归纳可以继续，直到 $k=n$ 时尾块为空（$0\times0$ 矩阵，约定行列式为 $1$），全部对角元都变成 $\pm1$。**这就是「高斯消元不会在中途丢掉可逆性」的矩阵解释**，也是 Morse 引理证明能走到底的原因。

> **【为什么】为什么定理 12.6 只能给出 $\delta_i=\pm1$，不能把系数调成别的数？** 因为非退化只保证 Hessian 可逆（特征值非零），而「配平方」这个操作只能把系数变成 $\pm1$（或 $\pm$ 任意正数，若允许缩放）。若要进一步把所有正系数归一为 $+1$，只需再作一次对角缩放 $x_i\mapsto x_i/\sqrt{|\lambda_i|}$（线性变换，仍是坐标卡）。所以标准形里的 $\pm1$ 是「归一化」的结果，不是本质限制。
>
> 还要检验 $\Psi$ 是局部微分同胚：$\partial y_k/\partial x_k(0)=q(0)=\sqrt{|h_{kk}(0)|}\ne0$，而 $y_j=x_j$（$j\neq k$），故 Jacobi 矩阵在 $0$ 处是上三角且对角元为 $q(0),1,\ldots,1$，行列式非零。由反函数定理，$\Psi$ 在 $0$ 附近是微分同胚。

> **【例子】把定理 12.6 用在例 12.5 上。** 例 12.5 的 $f$ 本身已经是标准形（$h_{ij}=\delta_{ij}\delta_i$ 常数），所以定理给出的是「$h=\mathrm{id}$」。若取 $f(x)=x_1^2+3x_1x_2+2x_2^2$（二维），其 Hessian 在 $0$ 处为 $\begin{pmatrix}2&3\\3&4\end{pmatrix}$，行列式 $-1$，故 $0$ 非退化、指标 $1$。定理说存在坐标变换把它变成 $y_1^2-y_2^2$（差一个常数）——你可以亲手配一次平方验证：$x_1^2+3x_1x_2+2x_2^2=(x_1+\tfrac32x_2)^2-\tfrac14x_2^2$，令 $y_1=x_1+\tfrac32x_2$、$y_2=\tfrac12x_2$ 即得 $y_1^2-y_2^2$ ✓。**注意这次变换是线性的**（因为 $f$ 本身是二次型）；定理的威力在于对任意光滑 $f$ 也只需**一个**坐标变换（虽然一般是非线性的）。

> **【推导】定理 12.6 之后的三个小结论。**
> 一、**$p$ 是 $U$ 中唯一的临界点。** 因为标准形 $f(p)+\sum\delta_ix_i^2$ 的梯度是 $2(\delta_1x_1,\ldots,\delta_nx_n)$，只在 $x=0$ 处为零。
> 二、**紧致 $M$ 上的莫尔斯函数只有有限多个临界点。** 每个临界点非退化 $\Rightarrow$ Hessian 可逆 $\Rightarrow$ $df$ 在该点附近是局部微分同胚（反函数定理）$\Rightarrow$ $df=0$ 的解在临界点附近孤立。再用 $M$ 紧致：临界点集是闭的离散集，必有限（同 12.2 节【为什么】的论证）。
> 三、**临界点中必有局部极小（$\lambda=0$）与局部极大（$\lambda=n$）。** 连续函数 $f$ 在紧流形上取到最小值与最大值，设分别在 $p_{\min},p_{\max}$。它们是临界点（极值点处微分为零）。在 $p_{\min}$ 处，$f$ 沿任何方向的二阶导数 $\ge0$，即 $d^2_{p_{\min}}f$ 半正定；而 $p_{\min}$ 非退化（$f$ 是莫尔斯函数）$\Rightarrow$ 半正定且矩阵可逆 $\Rightarrow$ 正定 $\Rightarrow$ 指标 $0$。同理 $p_{\max}$ 的指标为 $n$。$\square$ 这条结论在推论 12.17 里会用。

> **【与后文】** 附录 C 的引理 C.1 正是以定理 12.6 为出发点：先把 $f$ 化成标准形，再在标准形上「动手术」（构造截断函数 $\mu$，把临界值推到 $a-\epsilon$ 之下）。所以定理 12.6 不只是一条局部化定理，它还是**证明引理 12.13 的技术前提**。

## 12.8 梯度型向量场：定义 12.7 与引理 12.8

**定义 12.7**　设 $f\in C^\infty(M,\mathbb{R})$ 是莫尔斯函数。$M$ 上的光滑切向量场 $X$ 称为**关于 $f$ 梯度型的**（gradient-like for $f$），如果满足：

(i) 对每一点 $p\in M$，$d_pf(X(p))>0$。

(ii) 若 $p\in M^n$ 是 $f$ 的临界点，则存在 $C^\infty$ 坐标卡 $h:U\to h(U)\subseteq\mathbb{R}^n$，$p\in U$，$h(p)=0$，使得

$$
f\circ h^{-1}(x)=f(p)-x_1^2-\cdots-x_\lambda^2+x_{\lambda+1}^2+\cdots+x_n^2,\qquad x\in h(U),
$$

并且 $h_*X|_U=\operatorname{grad}(f\circ h^{-1})$。

一条光滑参数化曲线 $\alpha:I\to M$ 称为 $X$ 的**积分曲线**（integral curve），如果

$$
\alpha'(t)=X(\alpha(t)),\qquad t\in I .
$$

于是有

$$
(f\circ\alpha)'(t)=d_{\alpha(t)}f\bigl(X(\alpha(t))\bigr).
$$

若 $\alpha(I)$ 不含任何临界点，则由条件 (i)，$f\circ\alpha:I\to\mathbb{R}$ 是单调递增函数。

> **【直观】** 梯度型向量场就是「$f$ 严格递增的流」：沿积分曲线走，$f$ 一直在增大（条件 (i)），而且走到临界点附近时，流的样子**恰好**是例 12.5 那个线性模型（条件 (ii)）——源、汇、鞍，没有别的花样。你可以把它想成「把 $\operatorname{grad}f$ 的局部形状强行规定为线性」。

> **【为什么】(ii) 这个苛刻的条件为什么值得加？** 因为条件 (i) 只控制「$f$ 在增大」，对临界点附近的行为几乎没有约束：一个满足 (i) 的场在零点附近可以是任意非线性的，其局部指标可能是任何整数。而 (ii) 直接规定「临界点附近就是线性标准形」，于是**局部指标被锁定为 $(-1)^\lambda$**（例 12.5 + 引理 11.20 关于微分同胚不变性的结论）。可以说：条件 (i) 负责「全局单调」，条件 (ii) 负责「局部可算」，缺一不可。
>
> 顺带说明：$X$ 的零点恰是 $f$ 的临界点。一方面，临界点处 $d_pf=0$，条件 (i) 无法推出 $X(p)=0$，但 (ii) 说 $X$ 在该点等于标准二次型的梯度场，而后者在 $x=0$ 处为零，故 $X(p)=0$；另一方面，若 $X(p)=0$ 则 $d_pf(X(p))=0$，与 (i) 的严格不等式矛盾，故 $p$ 必是临界点。**所以「梯度型场的零点集 $=$ 莫尔斯函数的临界点集」，这就是整章的关键对接。**

**引理 12.8**　$M$ 上的每个莫尔斯函数都容许一个梯度型向量场。

*证明.* 我们可以找到 $M$ 的一个 $C^\infty$ 图册 $(U_\alpha,h_\alpha)_{\alpha\in A}$，满足下面两个条件：

(i) $f$ 的每个临界点只属于其中一个坐标片 $U_\alpha$；

(ii) 对任意 $\alpha\in A$，或者 $f$ 在 $U_\alpha$ 中没有临界点，或者 $f$ 在 $U_\alpha$ 中恰有一个临界点 $p$，$h_\alpha(p)=0$，且 $f\circ h_\alpha^{-1}$ 具有例 12.5 中列出的形式。

对每个 $\alpha$ 令 $X_\alpha$ 是 $U_\alpha$ 上由 $X_\alpha=(h_\alpha^{-1})_*\bigl(\operatorname{grad}(f\circ h_\alpha^{-1})\bigr)$ 确定的切向量场。取从属于 $(U_\alpha)$ 的光滑单位分解 $(\rho_\alpha)_{\alpha\in A}$，并定义 $M$ 上的光滑切向量场

$$
X=\sum_{\alpha\in A}\rho_\alpha X_\alpha,
$$

其中 $\rho_\alpha X_\alpha$ 在 $U_\alpha$ 之外取为 $0$。若 $p\in M$ 不是 $f$ 的临界点，则对每个满足 $p\in U_\alpha$ 的 $\alpha$，令 $q=h_\alpha(p)$，有

$$
d_pf\bigl(X_\alpha(p)\bigr)=d_q(f\circ h_\alpha^{-1})\bigl((h_\alpha)_*X_\alpha(p)\bigr)=d_q(f\circ h_\alpha^{-1})\bigl(\operatorname{grad}(f\circ h_\alpha^{-1})(q)\bigr)>0 .
$$

事实上，至少有一个 $\alpha$ 使 $\rho_\alpha(p)>0$，并且

$$
d_pf\bigl(X(p)\bigr)=\sum_{\alpha\in A}\rho_\alpha(p)\,d_pf\bigl(X_\alpha(p)\bigr).
$$

由此看出 $X$ 满足定义 12.7 的条件 (i)。

若 $p$ 是 $f$ 的临界点，则存在唯一的 $\alpha\in A$ 使 $p\in U_\alpha$。由 (i) 可知 $X$ 在 $p$ 的某个邻域内与 $X_\alpha$ 重合，而上面的条件 (ii) 表明定义 12.7 的断言 (ii) 成立。$\square$

> **【推导】把那段被印坏的式子改正。** 原文写作
> $$
> d_pf(X_\alpha(p))=d_q(f\circ h_\alpha^{-1})(X_\alpha(p))(\operatorname{grad}(f\circ h_\alpha^{-1}))>0,
> $$
> 其中 $X_\alpha(p)$ 被同时当成了两样东西，是错误的。正确的一步是「把 $X_\alpha(p)$ 用坐标卡推过去再求值」：
> $$
> d_pf\bigl(X_\alpha(p)\bigr)=d_q(f\circ h_\alpha^{-1})\Bigl((h_\alpha)_*X_\alpha(p)\Bigr),
> $$
> 而由 $X_\alpha$ 的定义 $(h_\alpha)_*X_\alpha=\operatorname{grad}(f\circ h_\alpha^{-1})$，故
> $$
> d_pf\bigl(X_\alpha(p)\bigr)=d_q(f\circ h_\alpha^{-1})\bigl(\operatorname{grad}(f\circ h_\alpha^{-1})(q)\bigr)=\bigl\|\operatorname{grad}(f\circ h_\alpha^{-1})(q)\bigr\|^2>0 .
> $$
> 最后一步用了「梯度与微分的配对」：$d_q\phi(\operatorname{grad}\phi(q))=\langle\operatorname{grad}\phi(q),\operatorname{grad}\phi(q)\rangle=\|\operatorname{grad}\phi\|^2$（标准欧氏内积下）。**所以严格不等式来自「非临界点处梯度非零」。** 这也说明为什么 $X$ 在临界点处必须为零：那里梯度为零，(i) 的严格不等式不可能成立。

> **【推导】为什么这个图册存在。** 对每个临界点，取定理 12.6 给的坐标卡（把标准形再作置换就得到例 12.5 的形式）；不同的临界点互相隔离（非退化 ⇒ 孤立），故可把它们分到互不相交的小坐标片里，满足 (i)。其余的点（非临界点）用普通的坐标片覆盖，这些片上没有临界点，满足 (ii) 的后半句。由于 $M$ 紧致而临界点有限，这个图册可以取成**有限或可数**的，单位分解存在（附录 A）。

> **【易错点】三个技术细节。**
> 一、$X=\sum_\alpha\rho_\alpha X_\alpha$ 是**局部有限**的和，故光滑；每一项 $\rho_\alpha X_\alpha$ 在 $U_\alpha$ 外延拓为零，仍是 $M$ 上的光滑场。
> 二、在非临界点 $p$，和式中可能有多项非零，但每一项的 $d_pf(X_\alpha(p))$ 都 $>0$、系数 $\rho_\alpha(p)\ge0$ 且至少一个 $>0$，故加权平均 $>0$。**这就是单位分解的作用：把「局部都对」拼成「全局都对」。**
> 三、在临界点 $p$，只有**一个** $\alpha$ 使 $p\in U_\alpha$（条件 (i)），所以在 $p$ 附近 $X$ 等于 $\rho_\alpha X_\alpha$ 加上其余各项；但其余各项的支集不含 $p$ 的某个邻域——更准确地说，$p$ 只有唯一一个 $\alpha_0$ 含它，而 $X$ 在该点的值由所有含 $p$ 的 $U_\alpha$ 决定，故 $X=X_{\alpha_0}$ 在 $p$ 附近。于是定义 12.7(ii) 成立。

> **【补充】**（超出原书范围）**积分曲线为什么存在、能延拓多远？** 由常微分方程的基本定理（Picard–Lindelöf），光滑向量场过每一点的积分曲线局部存在且唯一。由于 $M$ 紧致，极大存在区间不会在有限时间「跑出流形」（否则极限点给出可延拓的初值），故每条极大积分曲线定义在整条 $\mathbb{R}$ 上。于是 $X$ 生成一个**全局流** $\Phi_t:M\to M$（$t\in\mathbb{R}$），满足 $\Phi_{s+t}=\Phi_s\circ\Phi_t$。
>
> 有了全局流，「沿流 $f$ 递增」这句话就是整体成立的：对非临界点 $p$，$t\mapsto f(\Phi_t(p))$ 严格递增。这正是定义 12.7(i) 的几何内容，也是直觉「梯度型场把 $M$ 沿 $f$ 的方向『推上去』」的严格版本。附录 C 的证明（引理 C.5、C.6）反复使用「积分曲线存在唯一 + 紧性保证延拓」这两条性质：先在一个水平集上局部造积结构，再用紧性拼成整体（定理 C.2）。

## 12.9 引理 12.9：局部指标 $=(-1)^\lambda$

下一个引理把莫尔斯函数的指标与第 11 章定义的向量场局部指标联系起来。

**引理 12.9**　设 $f$ 是 $M$ 上的莫尔斯函数，$X$ 是光滑切向量场，且对每个**非**临界点 $p\in M$ 都有 $d_pf(X(p))>0$。设 $p_0\in M$ 是 $f$ 的指标为 $\lambda$ 的临界点。若 $X(p_0)=0$，则

$$
\iota(X;p_0)=(-1)^\lambda .
$$

*证明.* 我们取一个梯度型向量场 $\tilde X$。由定义 12.7(ii) 与例 12.5，

$$
\iota(\tilde X;p_0)=(-1)^\lambda .
$$

设 $U$ 是 $p_0$ 的一个开邻域，微分同胚于 $\mathbb{R}^n$，且取得足够小，使 $p_0$ 是 $U$ 中唯一的临界点。不等式

$$
d_pf\bigl(X(p)\bigr)>0,\qquad d_pf\bigl(\tilde X(p)\bigr)>0
$$

对 $p\in U-\{p_0\}$ 成立，这说明 $X(p)$ 与 $\tilde X(p)$ 落在 $T_pM$ 的**同一个开半空间**中。于是

$$
(1-t)X(p)+t\tilde X(p)\qquad(0\le t\le1)
$$

给出 $X$ 与 $\tilde X$ 之间的一个同伦（把两者看作 $U-\{p_0\}$ 到 $\mathbb{R}^n-\{0\}$ 的映射），从而 $\iota(X;p_0)=\iota(\tilde X;p_0)$。$\square$

> **【推导】为什么「同一个开半空间」就给出同伦且不经过零？** 固定 $p\in U-\{p_0\}$，令 $H_p=\{v\in T_pM:\ d_pf(v)>0\}$。这是 $T_pM$ 中的一个**开半空间**（非空、凸、不含 $0$：$d_pf(0)=0\not>0$）。$X(p),\tilde X(p)\in H_p$，而 $H_p$ 凸，故整条线段 $(1-t)X(p)+t\tilde X(p)$ 仍在 $H_p$ 中，特别地不为零。所以这个同伦在 $U-\{p_0\}$ 上处处非零。
>
> 再把它翻译成第 11 章的定义：取坐标卡 $h:U\to\mathbb{R}^n$，$h(p_0)=0$。则 $h_*X$ 与 $h_*\tilde X$ 是 $h(U)-\{0\}\to\mathbb{R}^n-\{0\}$ 的两个映射，上面的同伦推过去就是它们之间的一个处处非零的同伦。同伦的映射有相同的度（第 11 章定义 11.16 或推论 11.2），而局部指标正是这个度，故 $\iota(X;p_0)=\iota(\tilde X;p_0)$。$\square$

> **【常见困惑】读者必问：为什么「负特征值个数 $\lambda$」决定了局部指标 $(-1)^\lambda$？** 这是全章最核心的直觉，给三种解释，从浅到深。
>
> **解释一（线性化的行列式符号，最快）。** 第 11 章引理 11.20 说：非退化零点的局部指标等于线性化映射行列式的符号。在标准形里 $X=\operatorname{grad}f$ 在原点附近就是线性映射 $x\mapsto2(-x_1,\ldots,-x_\lambda,x_{\lambda+1},\ldots,x_n)$，其矩阵为 $2\operatorname{diag}(-1,\ldots,-1,1,\ldots,1)$，行列式 $=2^n(-1)^\lambda$，符号 $(-1)^\lambda$。**所以「负特征值个数」决定符号，是因为每出现一个负特征值，行列式就多一个负因子。**
>
> **解释二（球面上的反射，几何最清楚）。** 局部指标是「$X$ 在 $p_0$ 附近绕一圈时方向绕了几圈」。在标准形下，方向映射就是
> $$
> x\mapsto\frac{(-x_1,\ldots,-x_\lambda,x_{\lambda+1},\ldots,x_n)}{\|x\|},
> $$
> 即 $S^{n-1}$ 上的恒等映射复合 $\lambda$ 个**坐标反射**。每个坐标反射 $x_i\mapsto-x_i$ 是行列式为 $-1$ 的正交变换，作用在 $S^{n-1}$ 上时度也是 $-1$（它把球面「翻面」）。度是乘性的，故总度 $=(-1)^\lambda$。**几何上：每个负方向都把球面翻转一次，奇数次翻转就反定向。**
>
> **解释三（二维字典，最贴近相空间）。** $n=2$ 时只有三种：$\lambda=0$（极小，源）$+1$；$\lambda=1$（鞍）$-1$；$\lambda=2$（极大，汇）$+1$。你可以直接画图数绕数验证：源与汇的方向映射是恒等（或旋转），绕数为 $+1$；鞍的方向映射在一圈里「正转半圈再反转半圈」，净绕数 $-1$。**在二维相空间里，指标就是「源/汇计 $+1$、鞍计 $-1$」。**
>
> 三种解释都在说同一件事：**指标是「$f$ 下降方向的个数」的奇偶性**。这也是为什么莫尔斯理论能用离散数据（$\lambda$）算出连续的度。

> **【例子】一个「不是梯度场但满足引理 12.9 假设」的场。** 在 $S^2$ 上取 $f=x_3$（高度），$X_0=\operatorname{grad}_{S^2}f$。现在把 $X_0$ 沿水平圆（等 $f$ 线）方向扰动一下：
> 取 $X=X_0+Y$，其中 $Y$ 切于水平集（即 $d_pf(Y)=0$），且在非临界点处满足 $\|Y\|<\|X_0\|$。
> 则对非临界点 $p$，$d_pf(X)=d_pf(X_0)+0=\|X_0\|^2>0$ ✓，满足引理 12.9 的假设。在临界点附近取 $Y=0$，则 $X=X_0$ 满足定义 12.7(ii)。于是 $X$ 其实是梯度型的。
>
> 若允许 $Y$ 在临界点附近不为零呢？那就要小心了：定义 12.7(ii) 要求**恰好**等于标准形的梯度，所以「梯度型」这个类是相当窄的。但引理 12.9 的假设（只在非临界点要求 $d_pf(X)>0$）比「梯度型」宽得多，而结论一样。**这说明：局部指标 $(-1)^\lambda$ 的适用范围比「梯度型」广——只要场「大致指向 $f$ 增大的方向」即可。** 定理 12.11 之所以先把 $X$ 换成梯度型场，只是为了证明方便，不是因为结论只对梯度型场成立。

> **【补充】**（超出原书范围）若 $X$ 只满足 $d_pf(X(p))>0$（未必梯度型），引理 12.9 依然成立——证明就是上面的同伦论证。反过来说，引理 12.9 的实质是：**任何「指向 $f$ 增大方向」的场，在非退化临界点处的局部指标都只依赖 $\lambda$**，与场的其余细节无关。这个「鲁棒性」是 Poincaré–Hopf 定理能成立的根本原因：指标和对场的形变不敏感。

**注 12.10**　给定 $M$ 上的一个黎曼度量与 $f\in C^\infty(M,\mathbb{R})$，可以用方程

$$
\langle\operatorname{grad}_pf,\ X_p\rangle=d_pf(X_p)
$$

对一切 $X_p\in T_pM$ 定义**梯度向量场** $\operatorname{grad}f$。则引理 12.9 对 $\operatorname{grad}(f)$ 成立。

> **【推导】为什么注 12.10 成立。** 由定义，$\operatorname{grad}_pf$ 是 $T_pM$ 中唯一满足「与任何 $X_p$ 的内积等于 $d_pf(X_p)$」的向量（黎曼度量给出 $T_pM\cong T_pM^*$）。于是
> - 若 $p$ 非临界，取 $X_p=\operatorname{grad}_pf$ 得 $d_pf(\operatorname{grad}_pf)=\|\operatorname{grad}_pf\|^2>0$（非临界 $\Rightarrow$ 梯度非零），满足引理 12.9 的假设；
> - 在非退化临界点 $p_0$，定理 12.6 的标准坐标卡里（此时度量不必是欧氏的！），但 $\operatorname{grad}f$ 与 $\operatorname{grad}(f\circ h^{-1})$ 只差一个由度量决定的线性同构，且该同构在 $p_0$ 处是**正定**的（度量正定），故行列式符号不变，局部指标仍为 $(-1)^\lambda$。
>
> 换句话说，引理 12.9 的结论对「任何合理的梯度」都成立；书中先证梯度型场、再用注 12.10 覆盖黎曼梯度，是为了让定理 12.11 的证明只依赖定义 12.7。

## 12.10 定理 12.11：指标和 $=$ 交错临界点计数

现在把 12.7–12.9 的三件工具（莫尔斯函数、梯度型向量场、局部指标公式）组装起来，得到定理 12.1 的「分析的一半」。

**定理 12.11**　设 $M^n$ 是紧致可微流形，$X$ 是 $M^n$ 上只有孤立奇点的光滑切向量场。设 $f\in C^\infty(M,\mathbb{R})$ 是莫尔斯函数，$c_\lambda$ 是 $f$ 的指标为 $\lambda$ 的临界点个数。则

$$
\operatorname{Index}(X)=\sum_{\lambda=0}^{n}(-1)^\lambda c_\lambda .
$$

*证明.* 由定理 11.27 可知，任意两个只有孤立奇点的切向量场有相同的指标。因此我们可以假设 $X$ 关于 $f$ 是梯度型的。此时 $X$ 的零点恰是 $f$ 的临界点，而所求公式由引理 12.9 推出。$\square$

> **【推导】把三句话展开成完整推理。**
> **第一句：为什么「可以假设 $X$ 梯度型」。** 定理 11.27 说 $\operatorname{Index}(X)=\deg(g)$，右边只依赖 $M$。引理 12.8 说莫尔斯函数 $f$ 总有梯度型场 $\tilde X$。于是
> $$
> \operatorname{Index}(X)=\deg(g)=\operatorname{Index}(\tilde X),
> $$
> 即我们可以在等式左边把 $X$ 换成 $\tilde X$。这就是「只需对一个向量场验证」的具体操作。
>
> **第二句：为什么梯度型场的零点恰是临界点。** 12.8 节已证：若 $X(p)=0$ 而 $p$ 非临界，则 $d_pf(X(p))=0$ 与定义 12.7(i) 矛盾；若 $p$ 是临界点，定义 12.7(ii) 说 $h_*X=\operatorname{grad}(f\circ h^{-1})$，而标准形的梯度在 $x=0$ 处为零，故 $X(p)=0$。于是零点集 $=$ 临界点集，而后者有限（12.7 节末）。
>
> **第三句：求和。** 设临界点按指标分组，指标为 $\lambda$ 的共 $c_\lambda$ 个。由引理 12.9，每个这样的临界点贡献 $\iota=(−1)^\lambda$，于是
> $$
> \operatorname{Index}(X)=\sum_{X(p)=0}\iota(X;p)=\sum_{\lambda=0}^{n}\sum_{\lambda(p)=\lambda}(-1)^\lambda=\sum_{\lambda=0}^{n}(-1)^\lambda c_\lambda .
> $$
> $\square$

> **【为什么】这条定理已经「几乎」就是 Poincaré–Hopf 了。** 它把 $\operatorname{Index}(X)$ 这个**依赖向量场**的量，换成了 $\sum_\lambda(-1)^\lambda c_\lambda$ 这个**只依赖莫尔斯函数**的量。剩下的问题是：后者等于 $\chi(M)$ 吗？定理 12.16 会回答「是」。
>
> 请注意这一步的「哲学」：我们把「随便一个向量场」换成了「一个由函数 $f$ 决定的特殊向量场」。这是数学里极常见的策略——**在等价的类里挑一个最容易计算的代表元**。在这里，好代表元就是梯度型场，因为它的零点是函数的临界点，而临界点可以被函数的水平集「数出来」。

由上述定理可知，和

$$
\sum_{\lambda=0}^{n}(-1)^\lambda c_\lambda \qquad (13)
$$

与莫尔斯函数 $f\in C^\infty(M,\mathbb{R})$ 的选择**无关**。给定定理 12.11，庞加莱–霍普夫定理就等价于「和 (13) 等于 Euler 示性数」这一断言（对照 (2)）。

> **【推导】为什么 (13) 与 $f$ 无关？** 设 $f_1,f_2$ 是两个莫尔斯函数，$c_\lambda^{(1)},c_\lambda^{(2)}$ 是各自按指标的临界点个数。由定理 12.11 与定理 11.27：
> $$
> \sum_\lambda(-1)^\lambda c_\lambda^{(1)}=\operatorname{Index}(X)=\sum_\lambda(-1)^\lambda c_\lambda^{(2)},
> $$
> 因为右边都是同一个 $\operatorname{Index}(X)$（任取一个有孤立零点的场，例如 $f_1$ 的梯度型场）。所以交错和与 $f$ 无关。$\square$
>
> **注意**：**单个** $c_\lambda$ 是依赖 $f$ 的。例如 $S^2$ 上的高度函数只有 $c_0=c_2=1$；而例 12.5 之后的例 12.18–12.20 会看到有 $c_0=c_1=c_2=2$ 的莫尔斯函数（12.18 节【补充】里 $f=x_1^2+2x_2^2$ 就是）。但两个交错和都是 $2$。**交错和是「莫尔斯函数的拓扑不变量」，而分布不是。** 这个区别是莫尔斯理论的全部内容。

> **【例子】$S^2$ 上的两种数法。** 取标准嵌入 $S^2\subset\mathbb{R}^3$。
> - 高度函数 $f=x_3$：临界点只有北极 $N$（$x_3=1$，极大，$\lambda=2$）与南极 $S$（$x_3=-1$，极小，$\lambda=0$）。$c_0=c_2=1$，$c_1=0$，故 $\sum(-1)^\lambda c_\lambda=1+1=2=\chi(S^2)$ ✓。
> - 函数 $f=x_1^2+2x_2^2$：临界点是 $\pm e_3$（$\lambda=0$）、$\pm e_1$（$\lambda=1$）、$\pm e_2$（$\lambda=2$），$c_0=c_1=c_2=2$，交错和 $=2-2+2=2$ ✓。
>
> 两种函数的 $c_\lambda$ 完全不同，交错和相同。而由定理 12.11，任何 $S^2$ 上的向量场（只有孤立零点）的指标和都等于 $2$。

> **【例子】$\mathbb{RP}^2$ 上的计数。** 由例 12.20（取 $n=2$），$\mathbb{RP}^2$ 上有莫尔斯函数，其三个临界点的指标为 $0,1,2$，故 $c_0=c_1=c_2=1$，交错和 $=1-1+1=1=\chi(\mathbb{RP}^2)$ ✓。于是**任何** $\mathbb{RP}^2$ 上的向量场（只有孤立零点）的指标和都是 $1$。例如取「绕某点旋转」型的场（在射影平面上有两个零点，一个指标 $+2$、一个指标 $-1$，和仍为 $1$）——你可以用 12.2 节的绕数法验证：$\mathbb{RP}^2$ 的「旋转场」零点指标可以是 $+2$ 与 $-1$，它们的和不受各自大小的影响，只被 $\chi$ 锁定。

> **【补充】**（超出原书范围）**为什么 $c_\lambda$ 不是不变量，但交错和是？** 因为 Morse 理论有比定理 12.16 更强的一组不等式——**莫尔斯不等式**：
> $$
> c_\lambda\ \ge\ b_\lambda(M)\qquad(\lambda=0,1,\ldots,n),
> $$
> 且 $\sum_\lambda(-1)^\lambda c_\lambda=\sum_\lambda(-1)^\lambda b_\lambda$。也就是说，莫尔斯函数可以「多出」成对的临界点（一个 $\lambda$、一个 $\lambda-1$），它们对交错和没有贡献，但会抬高 $c_\lambda$。上面 $S^2$ 的第二个例子正是如此：$c_1=2>b_1=0$，多出的两个指标 $1$ 的临界点与两个额外的指标 $0,2$ 临界点配成「对」，交错和不变。
>
> 莫尔斯不等式的证明需要比本章更多的同调代数（考察水平集的同调如何逐个胞腔地改变，或用第 21 章的示性类方法），本书没有给出，此处只作定位。与你的目标相关的一句话是：**$c_\lambda$ 可以读作「$M$ 的一个胞腔分解中 $\lambda$ 维胞腔的个数」，而 $\chi$ 只依赖交错和。** 这正是定理 12.16 的「胞腔计数」解释（见 12.16 节的【为什么】）。

## 12.11 莫尔斯理论的两块砖：引理 12.12、12.13

下面给出「和 (13) $=\chi(M)$」的证明。证明基于两个引理，而这两个引理的证明用到动力系统与常微分方程的方法，被推迟到附录 C。先把舞台搭好。

固定紧致流形 $M^n$ 与 $M$ 上的莫尔斯函数 $f$。对 $a\in\mathbb{R}$，令

$$
M(a)=\{p\in M\mid f(p)<a\}.
$$

回忆：数 $a\in\mathbb{R}$ 称为**临界值**（critical value），如果 $f^{-1}(a)$ 至少含一个临界点。

**引理 12.12**　若区间 $[a_1,a_2]$ 中没有临界值，则 $M(a_1)$ 与 $M(a_2)$ 微分同胚。

**引理 12.13**　设 $a$ 是临界值，$p_1,\ldots,p_r$ 是 $f^{-1}(a)$ 中的临界点，$p_i$ 的指标为 $\lambda_i$。则存在 $\epsilon>0$ 以及 $p_i$ 的互不相交开邻域 $U_i$，使得

(i) $p_1,\ldots,p_r$ 是 $f^{-1}([a-\epsilon,a+\epsilon])$ 中仅有的临界点；

(ii) $U_i$ 微分同胚于 $\mathbb{R}^n$ 的一个开可缩子集；

(iii) $U_i\cap M(a-\epsilon)$ 微分同胚于 $S^{\lambda_i-1}\times V_i$，其中 $V_i$ 是 $\mathbb{R}^{n-\lambda_i+1}$ 的开可缩子集（特别地，若 $\lambda_i=0$ 则 $U_i\cap M(a-\epsilon)=\varnothing$）；

(iv) $M(a+\epsilon)$ 微分同胚于 $U_1\cup\ldots\cup U_r\cup M(a-\epsilon)$。

> **【直观】把水平集想成「水位」。** $M(a)$ 是「$f$ 的值低于 $a$ 的那部分 $M$」，即注水到高度 $a$ 时被淹没的区域。
> - 引理 12.12 说：只要水位从 $a_1$ 升到 $a_2$ 的过程中**没有经过临界点**，被淹区域只是「换个形状」，拓扑不变（微分同胚）。
> - 引理 12.13 说：当水位经过一个临界点 $p_i$ 时，拓扑会变，但变化是**局部的、可控的**：只在 $p_i$ 附近的小片 $U_i$ 里发生，而且 $U_i$ 与旧水位区域的交是 $S^{\lambda_i-1}\times V_i$——一个「$\lambda_i-1$ 维球面乘上可缩块」。
>
> 用制造工艺的话说：水位经过指标 $\lambda$ 的临界点时，相当于在旧区域上**粘一个 $\lambda$ 维手柄**（handle）。$\lambda=0$ 时粘的是「$0$ 维手柄」= 一个点（一个全新的连通块，所以 $U_i\cap M(a-\epsilon)=\varnothing$）；$\lambda=1$ 时粘的是 $S^0\times V$ = 两根「管子」；$\lambda=2$ 时粘的是 $S^1\times V$ = 一个「环柄」；$\lambda=n$ 时粘的是一个 $n$ 维球（补上一个「盖子」）。

> **【推导】条件 (iii) 里的 $S^{\lambda-1}\times V$ 是什么意思？** 在标准局部坐标（定理 12.6）里
> $$
> f=a-\sum_{i=1}^{\lambda}x_i^2+\sum_{i=\lambda+1}^{n}x_i^2 ,
> $$
> 于是「$f<a-\epsilon$」在这个局部等于
> $$
> -\sum_{i\le\lambda}x_i^2+\sum_{i>\lambda}x_i^2<-\epsilon
> \iff \sum_{i\le\lambda}x_i^2-\sum_{i>\lambda}x_i^2>\epsilon .
> $$
> 把前 $\lambda$ 个坐标写成极坐标 $x_{1..\lambda}=r\,y$（$y\in S^{\lambda-1}$，$r>0$），后 $n-\lambda$ 个坐标记作 $u$。条件成为
> $$
> r^2-\|u\|^2>\epsilon\iff r>\sqrt{\epsilon+\|u\|^2}.
> $$
> 所以这个区域同胚于 $S^{\lambda-1}\times V$，其中
> $$
> V=\{(r,u):\ r>\sqrt{\epsilon+\|u\|^2}\},
> $$
> 它可缩（沿 $r$ 方向把 $r$ 压到 $\sqrt{\epsilon+\|u\|^2}$ 的稍大值，再沿 $u$ 收缩到 $0$）。这正是 (iii)。**注意 $S^{\lambda-1}$ 正是「手柄的腰部」**：$\lambda$ 维手柄与旧区域的交界是一个 $(\lambda-1)$ 维球面。

> **【与后文】附录 C 里到底证了什么？** 两个引理都用「流」来证，思路值得先知道，这样你在附录 C 里不会迷路。
>
> **引理 12.12 的思路（附录 C 的定理 C.2）。** 若 $J\supseteq f(M)$ 是一个不含临界值的开区间，则存在紧致 $(n-1)$ 维流形 $Q$ 与微分同胚 $\Phi:Q\times J\to f^{-1}(J)$，使 $f\circ\Phi$ 是到 $J$ 的投影。证明的办法是：取一个满足 $d_pf(X(p))=1$ 的向量场 $X$（引理 C.4；存在性用引理 12.8 的梯度型场除以 $d_pf$），沿 $X$ 的积分曲线「竖直地」把水平集搬运成积结构（引理 C.5、C.6 用常微分方程的存在唯一性与紧性）。有了 $Q\times J$ 这个「柱状」结构，再用 $J$ 上的一个保向微分同胚 $\rho$（恒等于恒等映射于 $J$ 的紧子区间之外，由截断函数构造，见 (7) 与图 C.3）把 $a_1$ 推到 $a_2$，就得到 $M(a_1)\cong M(a_2)$。附录 C 的注 C.3 还指出：这个微分同胚可以取成 $M$ 到自身的微分同胚，而且可以通过 $\rho_s$ 连到恒等——即一个**等压同痕**（isotopy）。
>
> **引理 12.13 的思路（附录 C 的引理 C.1）。** 在标准形的局部，直接造一个「手术」：令 $\xi=\sum_{i\le\lambda}x_i^2$、$\eta=\sum_{i>\lambda}x_i^2$，则 $f=a-\xi+\eta$。取一个截断函数 $\mu$（满足 $-1\le\mu'\le0$、$\mu$ 在 $0$ 附近为常数且 $\mu(0)>\epsilon$、在 $2\epsilon$ 之外为 $0$），定义
> $$
> F=a-\xi+\eta-\mu(\xi+2\eta).
> $$
> 它的效果是：在原点附近 $F$ 被压低到 $a-\mu(0)<a-\epsilon$ 以下（于是原临界点不再是新函数在 $[a-\epsilon,a+\epsilon]$ 中的临界点），而在 $E=\{\xi+2\eta\le2\epsilon\}$ 之外 $F=f$。再对 $F$ 用引理 12.12，就得到 (iv)。**换句话说：引理 12.13 的证明是「用截断函数把临界点『推低』，让水位不再经过它」**——这是莫尔斯理论证明里最典型的手术。
>
> 这两条引理之所以「推迟到附录 C」，是因为它们的技术核心是**积分曲线的存在唯一性与紧性**（ODE），而不是本章主线的代数拓扑。读主证明时，把它们当作「黑箱」用即可；但你要知道黑箱里装的是「沿流搬运水平集」这件几何上非常自然的事。

> **【与后文】把附录 C 的引理 C.1 拆开看（它是引理 12.13 的全部技术内容）。** 在标准形 $f=a-\xi+\eta$（$\xi=\sum_{i\le\lambda}x_i^2$、$\eta=\sum_{i>\lambda}x_i^2$）下，引理 C.1 要造一个「只在小球 $E=\{\xi+2\eta\le2\epsilon\}$ 内改动 $f$」的新莫尔斯函数 $F$：
> $$
> F=a-\xi+\eta-\mu(\xi+2\eta),
> $$
> 其中 $\mu$ 满足 $-1\le\mu'\le0$、$\mu(0)>\epsilon$、$\mu$ 在 $2\epsilon$ 之外为零。逐条看它的作用：
> - **在 $E$ 之外**，$\xi+2\eta>2\epsilon$，故 $\mu=0$，$F=f$——这保证手术是局部的（引理 12.13(i)）；
> - **在原点附近**，$F=f-\mu(0)$，把临界值从 $a$ 压到 $a-\mu(0)<a-\epsilon$，于是新函数在 $[a-\epsilon,a+\epsilon]$ 里**没有**临界值——这正是引理 12.12 可以使用的条件；
> - **$F$ 仍是莫尔斯函数**：算梯度
>   $$
>   \frac{\partial F}{\partial x_i}=\begin{cases}2x_i\bigl(-1-\mu'(\xi+2\eta)\bigr),&i\le\lambda,\\[1mm] 2x_i\bigl(1-2\mu'(\xi+2\eta)\bigr),&i>\lambda .\end{cases}
>   $$
>   由 $-1\le\mu'\le0$ 得 $-1-\mu'<0$ 与 $1-2\mu'>0$，故梯度只在原点为零，且 Hessian 对角元非零（非退化）；
> - **水平集的变化**：$F^{-1}((-\infty,a-\epsilon))=f^{-1}((-\infty,a-\epsilon))\cup U$，其中 $U=\{\xi+2\eta<2\epsilon,\ F<a-\epsilon\}$；并证明 $U$ 可缩、$f^{-1}((-\infty,a-\epsilon))\cap U\cong S^{\lambda-1}\times V$。可缩性的证明是两段直线同伦（先沿 $\lambda$ 方向缩到「$\eta=0$ 的平面」，再沿 $\eta$ 方向缩到原点），正是附录 C 中 $\phi_1,\phi_2$ 两个单调性论证。
>
> 看懂这五条，你就看懂了引理 12.13 的证明：**「用截断函数把临界点推低，让水位跳过去；跳过去时水位面上多出来的部分恰是一个手柄的腰部」。**

> **【与后文】证明链地图：每个引理到底被谁用。** 为了防止在附录 C 与主证明之间迷路，把依赖关系列成一张表（读第二遍时对照着看）：
> - **引理 12.12**（无临界值时水平集不变）用在两处：① 定理 12.16 中「$b_j$ 在区间 $(a_j,a_{j+1})$ 内怎么取都不影响 $\chi(M(b_j))$」；② 引理 12.13 证明的收尾（对「被推低后的新函数 $F$」用 12.12，得到 $M(a+\epsilon)\cong U_1\cup\ldots\cup U_r\cup M(a-\epsilon)$）。
> - **引理 12.13**（局部手柄结构）用在命题 12.14：它同时提供「$U_i$ 可缩」「$U_i\cap M(a-\epsilon)\simeq S^{\lambda_i-1}$」「$M(a+\epsilon)=U\cup M(a-\epsilon)$」这三件事实，缺一不可。
> - **命题 12.14**（$\chi$ 的增量）用在定理 12.16 的归纳步：水位每越过一层临界值，$\chi$ 就增加 $\sum(-1)^{\lambda_i}$。
> - **引理 12.15**（容斥公式）用在命题 12.14 的最后一步：把 $\chi(M(a+\epsilon))$ 拆成 $\chi(U)$、$\chi(M(a-\epsilon))$、$\chi(U\cap M(a-\epsilon))$ 三块。
> - **定理 12.11**（指标和 $=$ 交错临界计数）与**定理 12.16**（$\chi=$ 交错临界计数）一合，就是定理 12.1。
>
> 换句话说：**12.12 与 12.13 是「几何输入」，12.14 与 12.15 是「代数换算」，12.16 是「汇总」，12.11 是另一条独立的路，两者在 $\sum(-1)^\lambda c_\lambda$ 处会师。**

## 12.12 命题 12.14 与引理 12.15：$\chi$ 的递推

**命题 12.14**　在引理 12.13 的情形下，假设 $M(a-\epsilon)$ 的上同调有限维。则 $M(a+\epsilon)$ 的上同调也有限维，并且

$$
\chi\bigl(M(a+\epsilon)\bigr)=\chi\bigl(M(a-\epsilon)\bigr)+\sum_{i=1}^{r}(-1)^{\lambda_i}.
$$

*证明.* 令 $U=U_1\cup\ldots\cup U_r$。由引理 12.13 与推论 6.10 可得

$$
H^p(U)\cong\begin{cases}0,&p\neq0,\\ \mathbb{R}^r,&p=0.\end{cases}
$$

于是 $\chi(U)=r$。引理 12.13 的条件 (iii) 说明 $U_i\cap M(a-\epsilon)$ 同伦等价于 $S^{\lambda_i-1}$，而例 9.29 给出

$$
\chi\bigl(U_i\cap M(a-\epsilon)\bigr)=1+(-1)^{\lambda_i-1}.
$$

由于 $U\cap M(a-\epsilon)$ 是各个 $U_i\cap M(a-\epsilon)$ 的**无交并**，它的 de Rham 上同调有限维，并且

$$
\chi\bigl(U\cap M(a-\epsilon)\bigr)=\sum_{i=1}^{r}\bigl(1+(-1)^{\lambda_i-1}\bigr)=r-\sum_{i=1}^{r}(-1)^{\lambda_i}=\chi(U)-\sum_{i=1}^{r}(-1)^{\lambda_i}.
$$

所求公式现在由引理 12.13 的 (iv) 与下面的引理（取 $U$ 与 $V=M(a-\epsilon)$）推出。$\square$

> **【推导】逐项核对命题 12.14。**
>
> **一、$H^p(U)\cong\mathbb{R}^r$（$p=0$）、其余为零。** 每个 $U_i$ 可缩（12.13(ii)），故由推论 6.10：$H^0(U_i)=\mathbb{R}$，$H^p(U_i)=0$（$p>0$）。而 $U$ 是 $r$ 个**互不相交**可缩开集的无交并，$H^0$ 数连通分支（$=\mathbb{R}^r$），高次上同调由各分支直和给出 $0$。于是 $\chi(U)=r$。
>
> **二、$\chi(S^{\lambda-1})=1+(-1)^{\lambda-1}$。** 由例 9.29，$\dim H^0(S^m)=\dim H^m(S^m)=1$（$m\ge1$），其余为零，故 $\chi(S^m)=1+(-1)^m$。取 $m=\lambda-1$：$\lambda\ge1$ 时得 $1+(-1)^{\lambda-1}$。$\lambda=0$ 时 $S^{-1}$ 应理解为空集，$U_i\cap M(a-\epsilon)=\varnothing$（12.13(iii) 的括号说明），而 $\chi(\varnothing)=0$；若把 $(-1)^{-1}$ 形式地读作 $-1$，公式 $1+(-1)^{-1}=0$ 也吻合。所以公式对 $\lambda=0$ 同样成立。
>
> **三、$r-\sum_i(-1)^{\lambda_i}$ 这一步。** 用 $(-1)^{\lambda_i-1}=-(-1)^{\lambda_i}$：
> $$
> \sum_{i=1}^{r}\bigl(1+(-1)^{\lambda_i-1}\bigr)=r+\sum_i(-1)^{\lambda_i-1}=r-\sum_i(-1)^{\lambda_i}.
> $$
> 例如 $r=1$、$\lambda_1=0$：$1+(-1)^{-1}=1-1=0$ ✓（没有旧区域的部分，因为粘的是 $0$ 维手柄）。
>
> **四、各分支的对应。** 为什么 $U\cap M(a-\epsilon)$ 的各分支就是 $U_i\cap M(a-\epsilon)$？因为 $U_i$ 两两不交，故 $U\cap M(a-\epsilon)=\bigsqcup_i\bigl(U_i\cap M(a-\epsilon)\bigr)$。无交并的 $H^0$ 相加、高次为直和，故 $\chi$ 可加。这正是「$r$ 个手柄互不干扰」的意思。

> **【补充】**（对书中素材的整理，超出原书表述）**为什么「可缩开集」的 $\chi$ 一定等于 $1$。** 推论 6.10 说：若 $U\subseteq\mathbb{R}^n$ 是开可缩集，则 $H^0(U)=\mathbb{R}$、$H^p(U)=0$（$p>0$）。于是
> $$
> \chi(U)=1-0+0-\cdots=1 .
> $$
> 直观上：可缩 = 「没有洞」，所以只有 $0$ 维上同调（常函数），一个连通分支。这也解释了命题 12.14 里 $\chi(U)=r$：$r$ 个互不相交的可缩块，每块贡献 $1$。**注意这里必须是「开」集且可缩；闭区间 $[0,1]$ 虽然可缩，但它不是开集，本书的 de Rham 理论只对开集（或流形）陈述。** 在流形语境下，$U_i$ 是 $M$ 的开子集且微分同胚于 $\mathbb{R}^n$ 的开子集，故推论 6.10 适用。

**引理 12.15**　设 $U,V$ 是光滑流形的开子集。若 $U$、$V$、$U\cap V$ 的 de Rham 上同调都有限维，则 $U\cup V$ 的也是，且

$$
\chi(U\cup V)=\chi(U)+\chi(V)-\chi(U\cap V).
$$

*证明.* 我们使用长正合 Mayer–Vietoris 序列

$$
\cdots\to H^{p-1}(U\cap V)\to H^p(U\cup V)\to H^p(U)\oplus H^p(V)\to H^p(U\cap V)\to\cdots
$$

首先由此推出 $\dim H^p(U\cup V)<\infty$。其次，一个正合序列中各向量空间的维数的**交错和**等于零；见习题 4.4。$\square$

> **【推导】把「交错和为零」证出来（习题 4.4 的内容）。** 设
> $$
> 0\to V_0\xrightarrow{f_0}V_1\xrightarrow{f_1}V_2\to\cdots\to V_m\xrightarrow{f_m}0
> $$
> 是有限维向量空间的正合序列。由秩–零化度定理，$\dim V_i=\dim\ker f_i+\dim\operatorname{Im}f_i$。正合性给出 $\ker f_i=\operatorname{Im}f_{i-1}$，于是
> $$
> \dim V_i=\dim\operatorname{Im}f_{i-1}+\dim\operatorname{Im}f_i .
> $$
> 乘以 $(-1)^i$ 并对 $i=0,\ldots,m$ 求和，右端每一项 $\dim\operatorname{Im}f_i$ 出现在 $(-1)^i$ 与 $(-1)^{i+1}$ 两个系数里，互相抵消；两端项 $\operatorname{Im}f_{-1}=\operatorname{Im}f_m=0$，故
> $$
> \sum_{i=0}^{m}(-1)^i\dim V_i=0 . \qquad \square
> $$
>
> **把这个结论用到 Mayer–Vietoris 上。** 序列是双向无限的，但在有限维情形下「尾巴为零」（$H^p=0$ 当 $p$ 超出维数），所以可以截成有限段，交错和仍为零。取交错和，每一项按四次一循环：
> $$
> 0=\sum_p(-1)^p\Bigl[\dim H^p(U\cup V)-\dim H^p(U)-\dim H^p(V)+\dim H^p(U\cap V)\Bigr],
> $$
> 移项即得 $\chi(U\cup V)=\chi(U)+\chi(V)-\chi(U\cap V)$。$\square$
>
> **顺带说明 $\dim H^p(U\cup V)<\infty$。** 由正合性，$H^p(U\cup V)$ 模掉（某个）子空间后同构于 $\operatorname{Im}\bigl(H^p(U\cup V)\to H^p(U)\oplus H^p(V)\bigr)\subseteq H^p(U)\oplus H^p(V)$，而它的核是 $H^{p-1}(U\cap V)$ 的商。两边都有限维，故中间也有限维。

> **【易错点】Mayer–Vietoris 的符号。** 公式是
> $$
> \chi(U\cup V)=\chi(U)+\chi(V)-\chi(U\cap V),
> $$
> 中间是**减号**，对应「两个集合重叠部分被算了两次」。这与容斥原理同形，但要注意：容斥原理对**有限集**的基数恒成立，而这里对**上同调维数**成立需要有限维假设（否则 $\dim$ 与交错和都可能发散）。本书从头到尾都在有限维的情形下使用它（紧流形、可缩开集、球面），所以没有技术麻烦。

> **【例子】在 $S^2$ 上验证一次递推。** 设 $f=x_3$ 是高度函数，临界值 $a_1=-1$（南极，$\lambda=0$）、$a_2=1$（北极，$\lambda=2$）。取 $b_0<-1$、$b_1\in(-1,1)$（例如 $b_1=0$）、$b_2>1$。
> - $j=1$：$a=a_1=-1$，$\epsilon$ 小，$M(a_1-\epsilon)=\varnothing$，$p_1=$ 南极，$\lambda_1=0$。命题 12.14 给出
>   $$
>   \chi(M(b_1))=\chi(\varnothing)+(-1)^0=1 .
>   $$
>   几何上：$M(b_1)$ 是「南半球偏下的一块」，微分同胚于圆盘（可缩），$\chi=1$ ✓。
> - $j=2$：$a=a_2=1$，$p_2=$ 北极，$\lambda_2=2$，$M(b_1)\cong D^2$，故
>   $$
>   \chi(M(b_2))=\chi(D^2)+(-1)^2=1+1=2=\chi(S^2) ✓ .
>   $$
>   几何上：越过北极时，水位面「封口」，$M(b_2)$ 是整个球面。手柄是 $2$ 维的（$S^{1}\times V$ 的腰部是一个圆），封口后 $\chi$ 增加 $+1$。
>
> 这个例子把命题 12.14 的两个关键点都演示了：**指标 $0$ 的临界点使 $\chi$ 增加 $+1$（新增一个连通块/圆盘），指标 $n$ 的临界点也使 $\chi$ 增加 $+1$（封口）**；而指标 $1$ 的临界点（鞍）会使 $\chi$ 减少 $1$。环面上四个临界点的交错和 $1-1-1+1=0$，正是「两次 $+1$、两次 $-1$」的配平。

## 12.13 定理 12.16 与定理 12.1 的完成

**定理 12.16**　若 $f$ 是紧致流形 $M^n$ 上的莫尔斯函数，则

$$
\chi(M^n)=\sum_{\lambda=0}^{n}(-1)^\lambda c_\lambda,
$$

其中 $c_\lambda$ 表示 $f$ 的指标为 $\lambda$ 的临界点个数。

*证明.* 设 $a_1<a_2<\cdots<a_{k-1}<a_k$ 是全部临界值。选取实数 $b_0<a_1$，$b_j\in(a_j,a_{j+1})$（$1\le j\le k-1$），以及 $b_k>a_k$。引理 12.12 说明 $H^d(M(b_j))$ 的维数与「从相应区间中选取 $b_j$ 的方式」无关。若 $M(b_{j-1})$ 的 de Rham 上同调有限维，则由命题 12.14，$M(b_j)$ 的也是，并且

$$
\chi\bigl(M(b_j)\bigr)-\chi\bigl(M(b_{j-1})\bigr)=\sum_{p\in f^{-1}(a_j)}(-1)^{\lambda(p)}. \qquad (14)
$$

这里求和跑遍 $f^{-1}(a_j)$ 中的临界点，$\lambda(p)$ 表示 $p$ 的指标。我们可以从 $M(b_0)=\varnothing$ 出发。归纳论证给出：对一切 $j$ 与 $d$，$\dim H^d(M(b_j))<\infty$。

把 (14) 的公式对 $1\le j\le k$ 求和，得

$$
\chi(M)=\chi\bigl(M(b_k)\bigr)=\sum_{p}(-1)^{\lambda(p)},
$$

其中 $p$ 跑遍全部临界点。$\square$

> **【推导】把归纳与求和逐行落实。**
> **一、为什么 $M(b_0)=\varnothing$。** $b_0<a_1\le\min f$（$a_1$ 是最小临界值，而 $f$ 的最小值必在临界点取得），故 $\{f<b_0\}=\varnothing$，$\chi=0$。
>
> **二、为什么 $M(b_k)=M$。** $b_k>a_k=\max$ 临界值；若 $b_k<\max f$ 则 $\max f$ 在某点 $q$ 取得，$q$ 是临界点，其值 $\max f$ 是临界值 $>b_k$，矛盾。故 $b_k\ge\max f$，于是 $\{f<b_k\}=M$（若 $b_k=\max f$ 则等号处需小心；取 $b_k>\max f$ 即可）。
>
> **三、归纳。** $j=0$：$M(b_0)=\varnothing$ 上同调有限维（全为零）。设 $M(b_{j-1})$ 有限维，则由命题 12.14（取 $a=a_j$、$\epsilon$ 使 $[a_j-\epsilon,a_j+\epsilon]$ 内只有这一层临界值，且 $b_{j-1}=a_j-\epsilon$、$b_j=a_j+\epsilon$——注意引理 12.12 保证 $M(b_{j-1})$ 与 $M(a_j-\epsilon)$ 微分同胚，故 $\chi$ 相同），$M(b_j)$ 有限维且
> $$
> \chi(M(b_j))-\chi(M(b_{j-1}))=\sum_{p\in f^{-1}(a_j)}(-1)^{\lambda(p)} .
> $$
> 这正是 (14)。
>
> **四、望远镜求和。**
> $$
> \chi(M(b_k))-\chi(M(b_0))=\sum_{j=1}^{k}\Bigl[\chi(M(b_j))-\chi(M(b_{j-1}))\Bigr]=\sum_{j=1}^{k}\sum_{p\in f^{-1}(a_j)}(-1)^{\lambda(p)} .
> $$
> 右端按临界值分组求和，等于「跑遍所有临界点」的和；左端 $\chi(M(b_k))=\chi(M)$、$\chi(b_0)=0$。$\square$

> **【推导】为什么 (14) 里要**按临界值分组**？** 因为命题 12.14 处理的是「水位恰好经过**一个**临界值 $a$」的情形，而同一个临界值上可能同时有多个临界点（例如例 12.19 的环面在「赤道高度」上有两个临界点吗？——不，环面的四个临界值互不相同；但一般情形可能同层）。引理 12.13 的陈述已经允许 $f^{-1}(a)$ 上有 $r$ 个临界点，命题 12.14 的增量是 $\sum_{i=1}^{r}(-1)^{\lambda_i}$，所以 (14) 的右端是对**同一层**的全部临界点求和。若你把不同层的临界点混在一起，就不能保证「每次只经过一层」，递推会断。

> **【为什么】定理 12.16 就是「胞腔计数」的连续版本。** 把定理 12.16 的证明翻译成拓扑语言：$M$ 可以一步步搭起来，每经过一个指标 $\lambda$ 的临界点就粘一个 $\lambda$ 维胞腔（手柄）。于是 $M$ 同伦等价于一个 CW 复形，其中 $\lambda$ 维胞腔的个数恰为 $c_\lambda$。而 CW 复形的 Euler 示性数按定义就是
> $$
> \chi=\#\{0\text{-cells}\}-\#\{1\text{-cells}\}+\#\{2\text{-cells}\}-\cdots=\sum_\lambda(-1)^\lambda c_\lambda .
> $$
> 这就是定理 12.16 的内容。**换句话说：莫尔斯函数把流形「切成胞腔」，而 $\chi$ 只依赖各维胞腔个数的交错和。** 这也解释了为什么 $\chi$ 与莫尔斯函数无关：不同的莫尔斯函数给出不同的胞腔分解，但交错和不变。
>
> 严格地说，「$M$ 同伦等价于这样的 CW 复形」还需要一点额外的论证（手柄的粘接映射），本书没有展开；但定理 12.16 已经用上同调把这件事实证完了。你只需记住图像：**临界点 = 胞腔，指标 = 维数，$\chi$ = 交错计数。**

> **【例子】用定理 12.16 反推上同调维数（三种曲面）。**
> - **$S^2$**：高度函数 $c_0=c_2=1$、$c_1=0$，故 $\chi=2$。若只知道 $b_0=b_2=1$，由此得 $b_1=0$ ✓（$S^2$ 单连通，确实 $H^1=0$）。
> - **$T^2$**：高度函数 $c_0=c_2=1$、$c_1=2$，故 $\chi=1-2+1=0$（例 12.19）。由 $b_0=b_2=1$ 得 $b_1=2$ ✓。
> - **$\mathbb{RP}^2$**：由例 12.20 的方法（或直接用 $\mathbb{RP}^2$ 上的莫尔斯函数），$c_0=c_1=c_2=1$，故 $\chi=1$。由 $b_0=1$、$b_2=0$（不可定向）得 $1-b_1+0=1$，故 $b_1=0$；但 $\mathbb{RP}^2$ 的 $H^1$ 其实为 $0$（它的基本群是 $\mathbb{Z}/2$，$H_1=\mathbb{Z}/2$ 是挠部分，de Rham 上同调看不见）✓。**这个例子提醒你：de Rham 上同调只看到「自由部分」，挠信息丢失，但 $\chi$ 仍然是完整的。**
>
> 三个例子的共同点：**你不需要知道上同调怎么算，只要会数临界点。** 这是莫尔斯理论最实用的一面。

**定理 12.1（庞加莱–霍普夫）的证明**　把定理 12.11 与定理 12.16 合起来：设 $X$ 是紧致 $M$ 上只有孤立零点的光滑向量场，取任一莫尔斯函数 $f$（定理 12.4 保证存在），则

$$
\operatorname{Index}(X)=\sum_{\lambda=0}^{n}(-1)^\lambda c_\lambda=\chi(M). \qquad\square
$$

> **【为什么】证明的「两半」为什么可以独立？** 这是本章结构上最美的地方，值得停下来看：
> - **分析的一半**（定理 12.11）：$\operatorname{Index}(X)=\sum_\lambda(-1)^\lambda c_\lambda$。它只用到**局部**信息——零点附近的线性化、Hessian 的符号、球面上的度。没有任何全局拓扑输入。
> - **拓扑的一半**（定理 12.16）：$\chi(M)=\sum_\lambda(-1)^\lambda c_\lambda$。它只用到**全局**信息——水平集如何随水位变化、Mayer–Vietoris、$\chi$ 的容斥公式。没有任何向量场输入。
>
> 两半在「同一个交错和」处焊接。这种「把一个问题拆成局部可算与全局可算两块，再用一个共同的代数对象对接」的模式，在几何拓扑里反复出现（例如第 21 章的 $\chi=\int e(TM)$：左边拓扑、右边微分形式，中间是 Euler 类）。**读本章时，建议你把两半各自的输入输出写在纸上，会清楚很多。**

> **【易错点】三个容易混的点。**
> 一、定理中的 $c_\lambda$ 是**莫尔斯函数** $f$ 的临界点计数，不是向量场 $X$ 的零点计数；$X$ 的零点计数是 $\operatorname{Index}(X)$ 那个和。定理说两个和相等。
> 二、$\chi(M)$ 用 (2) 定义（贝蒂数交错和），而定理 12.16 给出另一个算法（临界点交错计数）。不要把两者当成同一个定义；定理 12.16 是**定理**，它把两个定义连起来。
> 三、$M(a)=\{f<a\}$ 是**开集**（严格不等式），可能有边界（一般不是流形带边，因为 $f^{-1}(a)$ 可能不光滑）；但引理 12.12、12.13 只关心微分同胚与同伦型，不要求它是带边流形。

## 12.14 推论 12.17：奇数维紧致流形 $\chi=0$

**推论 12.17**　若 $M^n$ 紧致且维数 $n$ 为奇数，则 $\chi(M^n)=0$。

*证明.* 取 $M$ 上的一个莫尔斯函数 $f$。则 $-f$ 也是莫尔斯函数，且 $-f$ 与 $f$ 有相同的临界点。若临界点 $p$ 关于 $f$ 的指标为 $\lambda$，则 $p$ 关于 $-f$ 的指标为 $n-\lambda$。对 $f$ 与 $-f$ 分别用定理 12.16：

$$
\chi(M)=\sum_{\lambda=0}^{n}(-1)^\lambda c_\lambda=\sum_{\lambda=0}^{n}(-1)^{n-\lambda}c_\lambda .
$$

两个和相差因子 $(-1)^n$，而 $n$ 为奇数时 $(-1)^n=-1$，故 $\chi(M)=-\chi(M)$，即 $\chi(M)=0$。$\square$

> **【推导】为什么「指标变成 $n-\lambda$」？** 因为 $d_p^2(-f)=-d_p^2f$。若 $Q=d_p^2f$ 在某个基下为 $\operatorname{diag}(-1,\ldots,-1,+1,\ldots,+1)$（$\lambda$ 个负），则 $-Q$ 为 $\operatorname{diag}(+1,\ldots,+1,-1,\ldots,-1)$（$n-\lambda$ 个负）。所以负特征值个数由 $\lambda$ 变成 $n-\lambda$。这也说明 $c_\lambda$ 关于 $f$ 与关于 $-f$ 的关系是 $c_\lambda(-f)=c_{n-\lambda}(f)$。
>
> **另一个视角**：定理 12.16 的两个和逐项比较，系数 $(-1)^\lambda$ 与 $(-1)^{n-\lambda}$ 相差 $(-1)^n$，而 $c_\lambda$ 两边相同，故整个和相差 $(-1)^n$。于是 $n$ 奇时只能为零。

> **【例子】哪些流形被这条推论「判零」。** $S^1$、$S^3$、$S^5$、$\mathbb{RP}^3$、$\mathbb{RP}^{2k+1}$、一切奇数维环面 $T^{2k+1}$、奇数维 Lie 群（如 $SO(3)$、$U(2)$）都满足 $\chi=0$。这与「这些流形上存在处处非零的向量场」相符：$S^1$ 上有旋转场，$S^3$ 上有左不变场，$SO(3)$ 上有旋转场——它们都「能被梳平」。
>
> 反过来，偶数维球面 $S^{2k}$ 的 $\chi=2\ne0$，故其上**任何**向量场必有零点。$S^2$ 就是「毛球定理」；$S^4$ 同样。

> **【推导】第二种证法：直接用定理 12.1 本身。** 设 $n$ 为奇数，$X$ 是只有孤立零点的向量场。考虑 $-X$。在零点 $p$ 附近，方向映射 $F_{-X}$ 与 $F_X$ 的关系是「再复合一次对径映射」：
> $$
> F_{-X}(x)=-F_X(x)=a\bigl(F_X(x)\bigr),
> $$
> 其中 $a:S^{n-1}\to S^{n-1}$ 是对径映射，$\deg a=(-1)^n$（它是 $n$ 个坐标反射的复合）。由度的乘性，
> $$
> \iota(-X;p)=\deg F_{-X}=\deg a\cdot\deg F_X=(-1)^n\iota(X;p)=-\iota(X;p),
> $$
> 故 $\operatorname{Index}(-X)=-\operatorname{Index}(X)$。另一方面定理 12.1 对 $X$ 与 $-X$ 都成立：
> $$
> \operatorname{Index}(X)=\chi(M)=\operatorname{Index}(-X)=-\operatorname{Index}(X),
> $$
> 故 $\chi(M)=0$。$\square$
>
> 这条证法说明：推论 12.17 其实是定理 12.1 的**对称性推论**——维数奇时，「把向量场反向」这个对称操作把指标和变成相反数，而定理说它不变，故只能为零。书中的证法（用 $f$ 与 $-f$）本质上是同一件事，只是把「反向」换成了「函数取负」。

> **【补充】**（超出原书范围）**逆命题也成立**：紧致连通流形 $M$ 上存在处处非零的光滑向量场，当且仅当 $\chi(M)=0$。这是**霍普夫定理**（Hopf, 1926），本章只证明了「$\chi\ne0$ ⇒ 必有零点」这一半（即定理 12.1 的推论），另一半（$\chi=0$ ⇒ 存在处处非零的场）需要构造性的障碍理论，本书没有给出。对你的目标而言，重要的是**必要方向**：只要算出相空间的 $\chi\ne0$，就可以断定「这个相空间里不可能没有平衡点」。这是纯拓扑的、不依赖具体方程的结论。

## 12.15 例 12.18：$\mathbb{R}^3$ 中的 Gauss–Bonnet 公式

**例 12.18**（$\mathbb{R}^3$ 中的 Gauss–Bonnet）　考虑紧致正则曲面 $S\subseteq\mathbb{R}^3$，用 Gauss 映射 $N:S\to S^2$ 给它定向。$S$ 在点 $p$ 处的**高斯曲率**为

$$
K(p)=\det\bigl(d_pN\bigr);\qquad T_pS=\{p\}^{\perp}=T_pS^2 .
$$

由 Sard 定理，可以在 $S^2$ 中找到一对对径点，它们都是 $N$ 的正则值。对整个情形作适当的旋转后，可以假设 $p_\pm=(0,0,\pm1)$ 是 $N$ 的正则值。

设 $f\in C^\infty(S,\mathbb{R})$ 是 $\mathbb{R}^3$ 第三坐标轴的投影。$f$ 的临界点 $p\in S$ 恰是那些使 $T_pS$ 平行于 $x_1x_2$ 平面的点，即 $N(p)=p_\pm$。在这样的点 $p$ 处，Gauss 映射的微分 $d_pN$ 是同构，故 $K(p)\neq0$。$S$ 在 $p$ 附近的邻域可以参数化为 $(u,v,f(u,v))$，在这些局部坐标下高斯曲率有如下表达式：

$$
K=\left(1+\left(\frac{\partial f}{\partial u}\right)^2+\left(\frac{\partial f}{\partial v}\right)^2\right)^{-2}\det\begin{pmatrix}\dfrac{\partial^2f}{\partial u^2}&\dfrac{\partial^2f}{\partial u\partial v}\\[2mm]\dfrac{\partial^2f}{\partial v\partial u}&\dfrac{\partial^2f}{\partial v^2}\end{pmatrix}
$$

（参见例如 [do Carmo] 第 163 页）。由于 $K(p)\neq0$，上述表达式中的行列式在 $p$ 处不为零，故 $p$ 是 $f$ 的非退化临界点。若 $K(p)>0$，则行列式为正，$p$ 的指标为 $0$ 或 $2$；若 $K(p)<0$，则行列式为负，$p$ 的指标为 $1$。应用定理 12.16 得

$$
\chi(S)=\#\{p\in S\mid N(p)=p_\pm,\ K(p)>0\}-\#\{p\in S\mid N(p)=p_\pm,\ K(p)<0\}.
$$

由于 $p_+$ 是 $N$ 的正则值，由定理 11.9 有

$$
\deg N=\#\{p\in N^{-1}(p_+)\mid K(p)>0\}-\#\{p\in N^{-1}(p_+)\mid K(p)<0\},
$$

对 $p_-$ 代替 $p_+$ 有类似的式子。由此推出

$$
\chi(S)=2\deg(N). \qquad (15)
$$

映射

$$
\mathrm{Alt}^2(dN_p):\mathrm{Alt}^2\bigl(T_{N(p)}S^2\bigr)=\mathrm{Alt}^2(T_pS)\to\mathrm{Alt}^2(T_pS)
$$

是乘以 $\det(d_pN)=K(p)$ 的映射，故 $N^*(\mathrm{vol}_{S^2})=K(p)\,\mathrm{vol}_S$。于是

$$
\int_S K\,\mathrm{vol}_S=\int_{S^2}N^*(\mathrm{vol}_{S^2})=(\deg N)\int_{S^2}\mathrm{vol}_{S^2}=4\pi\deg N .
$$

结合 (15) 即得 **Gauss–Bonnet 公式**

$$
\frac{1}{2\pi}\int_S K\,\mathrm{vol}_S=\chi(S). \qquad (16)
$$

> **【译注】** 原文此处有两处需要说明。
> 一、**$K$ 的公式指数**：页面图印作 $\bigl(1+f_u^2+f_v^2\bigr)^{-1}\det(\cdot)$，而正确的公式是 $(\cdots)^{-2}$（do Carmo 第 163 页即为平方）。验证：单位球面在点 $(0.5,0,\sqrt{0.75})$ 附近写成图 $f=\sqrt{1-u^2-v^2}$，直接算得 $1+|\nabla f|^2=4/3$、Hessian 行列式 $=16/9$，只有取 $(\cdot)^{-2}$ 才得 $K=1$；取 $(\cdot)^{-1}$ 会得 $4/3$，与「单位球面 $K\equiv1$」矛盾。**注意：本证明只用到行列式的符号**，所以这个笔误不影响结论。
> 二、**$T_pS=\{p\}^\perp=T_pS^2$**：严格说这里 $T_pS$ 与 $T_{N(p)}S^2$ 恒等（都等于单位法向量 $N(p)$ 的正交补），而 $p\in S$、$N(p)\in S^2$ 是两个不同的点。原文用 $p$ 同时指代二者，读者按「$T_pS=\{N(p)\}^\perp=T_{N(p)}S^2$」理解即可。

> **【推导】先把 $K$ 的定义读通。** Gauss 映射把 $p\in S$ 送到单位法向量 $N(p)\in S^2$。它的微分
> $$
> d_pN:T_pS\longrightarrow T_{N(p)}S^2
> $$
> 是切空间之间的线性映射。由于 $T_pS=\{N(p)\}^{\perp}=T_{N(p)}S^2$（两者都是 $\mathbb{R}^3$ 中与 $N(p)$ 正交的二维平面），可以把 $d_pN$ 看成 $T_pS$ 上的**自同态**，于是「行列式」有意义，$K(p)=\det(d_pN)$ 是一个数。这是**外在**的定义（用了 $\mathbb{R}^3$ 中的法向量）；Gauss 的绝妙定理（Theorema Egregium）说它其实是**内在**的（只依赖 $S$ 上的度量）——本书不需要这条定理，只用定义。
>
> **为什么 $d_pN$ 是自伴的（从而可正交对角化）？** 对 $v,w\in T_pS$，由 $\langle N,N\rangle=1$ 得 $\langle d_pN(v),N(p)\rangle=0$；再由 $d_pN$ 的对称性（Weingarten 方程，可由 $\langle N,\partial_i\rangle=0$ 求导得到），$d_pN$ 是自伴的。于是它在某组正交基下为 $\operatorname{diag}(-\kappa_1,-\kappa_2)$，$\kappa_1,\kappa_2$ 是主曲率，$K=\kappa_1\kappa_2$。**这一句解释了为什么 $K$ 的正负号等价于「两个主曲率同号还是异号」**，下面要用。

> **【推导】为什么 $f$ 的临界点恰是 $N(p)=p_\pm$？** $f$ 是 $x_3$ 在 $S$ 上的限制，故 $d_pf(v)=dx_3(v)=\langle e_3,v\rangle$（$v\in T_pS$）。于是
> $d_pf=0$ 当且仅当 $\langle e_3,v\rangle=0$ 对一切 $v\in T_pS$ 成立，即 $e_3\perp T_pS$，即 $e_3\parallel N(p)$，
> 即 $N(p)=\pm e_3=p_\pm$ ✓。几何上：$f$ 的临界点就是「切平面水平」的点，也就是曲面的「最高/最低轮廓点」。
>
> **为什么那里 $d_pN$ 是同构？** 若 $N(p)=p_+$，则 $T_pS=\{p_+\}^{\perp}=T_{p_+}S^2$；「$p_+$ 是 $N$ 的正则值」意味着对每个 $p\in N^{-1}(p_+)$，$d_pN:T_pS\to T_{p_+}S^2$ 满射，而两边同维，故为同构。于是 $\det(d_pN)=K(p)\neq0$ ✓。

> **【推导】为什么 $K(p)\neq0$ 就使 $p$ 非退化？** 在局部图 $(u,v)\mapsto(u,v,f(u,v))$ 中，$f$ 的 Hessian 行列式（就是 $K$ 公式里那个 $\det$）$=(f_{uu}f_{vv}-f_{uv}^2)$，而
> $$
> K=\frac{f_{uu}f_{vv}-f_{uv}^2}{(1+f_u^2+f_v^2)^2}.
> $$
> 分母恒正，故 $K(p)\neq0\iff$ Hessian 行列式在 $p$ 处非零 $\iff$ $p$ 是 $f$ 的非退化临界点 ✓。**这就是「Gauss 曲率非零 $\iff$ 高度函数非退化」的实质。**
>
> 再判断指标。二维时 Hessian 非退化只有三种可能：
> - 两特征值同为正 $\Rightarrow$ $\det>0$、迹 $>0$ $\Rightarrow$ 极小，指标 $0$；
> - 两特征值同为负 $\Rightarrow$ $\det>0$、迹 $<0$ $\Rightarrow$ 极大，指标 $2$；
> - 一正一负 $\Rightarrow$ $\det<0$ $\Rightarrow$ 鞍点，指标 $1$。
>
> 于是 $\det>0$（即 $K>0$）$\Rightarrow$ 指标 $0$ 或 $2$；$\det<0$（即 $K<0$）$\Rightarrow$ 指标 $1$ ✓。几何上：$K>0$ 表示两个主曲率同号，曲面在 $p$ 附近「向同一侧弯」，$p$ 是局部极值；$K<0$ 表示两主曲率异号，$p$ 是鞍点。

> **【推导】两个计数式怎么拼出 $\chi(S)=2\deg N$。** 记
> $$
> A_\pm^+=\#\{p\in N^{-1}(p_\pm):K(p)>0\},\qquad A_\pm^-=\#\{p\in N^{-1}(p_\pm):K(p)<0\}.
> $$
> 定理 12.16 给出
> $$
> \chi(S)=\bigl(A_+^+ + A_-^+\bigr)-\bigl(A_+^-+A_-^-\bigr),
> $$
> 因为 $N(p)=p_\pm$ 的临界点全体就是 $N^{-1}(p_+)\sqcup N^{-1}(p_-)$（两集合不交），而正曲率点贡献 $+1$、负曲率点贡献 $-1$。定理 11.9 给出
> $$
> \deg N=A_+^+-A_+^-,\qquad \deg N=A_-^+-A_-^-,
> $$
> 第二个式子成立是因为 $N$ 在 $p_-$ 处的定向与在 $p_+$ 处相反（对径点的定向相反），而定理 11.9 对正则值 $p_-$ 的求和符号约定的结果是同一个 $\deg N$（书中的「类似地」）。两式相加即得 $\chi(S)=2\deg N$ ✓。
>
> **注意**：这里用到了「对径点的正则值」这个看似奇怪的条件。为什么需要它？因为要用定理 11.9（$=$ 同一映射在两个正则值上的带符号计数相等）来把 $N^{-1}(p_+)$ 与 $N^{-1}(p_-)$ 的计数联系起来。若 $p_+$ 与 $N(p)$ 的像不相干，就无法得到 $2\deg N$。Sard 定理保证「几乎每对对径点都是正则值对」（坏集是零测集，而 $-\cdot$ 把零测集送到零测集），所以这样的点总能找到。

> **【推导】最后一步：为什么 $N^*(\mathrm{vol}_{S^2})=K\,\mathrm{vol}_S$。** 设 $\mathrm{vol}_S$ 是 $S$ 的体积形式（由 $N$ 与 $\mathbb{R}^3$ 的定向诱导），$\mathrm{vol}_{S^2}$ 是 $S^2$ 的面积形式。由拉回的定义
> $$
> \bigl(N^*\mathrm{vol}_{S^2}\bigr)_p(v,w)=\mathrm{vol}_{S^2}\bigl(d_pN(v),d_pN(w)\bigr)
> =\det(d_pN)\cdot\mathrm{vol}_{S^2}\bigl(v,w\bigr),
> $$
> 最后一个等号用了「二维外形式在自同态下的拉回 $=$ 行列式倍」。而 $T_pS$ 与 $T_{N(p)}S^2$ 是同一平面，$\mathrm{vol}_{S^2}$ 在其上的限制与 $\mathrm{vol}_S$ 相同，故 $N^*\mathrm{vol}_{S^2}=\det(d_pN)\,\mathrm{vol}_S=K\,\mathrm{vol}_S$ ✓。于是
> $$
> \int_S K\,\mathrm{vol}_S=\int_S N^*\mathrm{vol}_{S^2}=\int_{S^2}\mathrm{vol}_{S^2}\cdot\deg N=4\pi\deg N,
> $$
> 中间一步是**度公式**（第 11 章：$\int_S N^*\omega=\deg(N)\int_{S^2}\omega$），而 $\int_{S^2}\mathrm{vol}_{S^2}=4\pi$。结合 (15) 即得 (16) ✓。

> **【例子】三个可以立刻验证的曲面。**
> - $S=S^2$（单位球面）：$N=\mathrm{id}$，$K\equiv1$，$\deg N=1$，$\chi=2$。检验 (16)：$\frac{1}{2\pi}\int_{S^2}1\cdot\mathrm{vol}=4\pi/(2\pi)=2=\chi$ ✓。
> - $S=T^2$（环面）：Gauss 映射的像覆盖 $S^2$ 时「正负抵消」，$\deg N=0$，故 $\int K\,\mathrm{vol}=0$ 且 $\chi=0$ ✓。这解释了环面上 $K$ 有正有负（外侧正、内侧负）而总积分为零。
> - $S$ = 亏格 $g$ 的曲面：$\chi=2-2g$，故 $\frac{1}{2\pi}\int_S K=2-2g$，即 $\int_S K=4\pi(1-g)$。$g=0$ 得 $4\pi$，$g=1$ 得 $0$，$g=2$ 得 $-4\pi$。
>
> **一个实用的记忆法**：Gauss–Bonnet 说「总曲率 $/2\pi$ $=$ Euler 示性数」，而 $\chi$ 是拓扑的，所以**任何**曲面上的曲率积分都被拓扑锁死。

> **【补充】**（超出原书范围）**(15) 式 $\chi(S)=2\deg N$ 的几条推论。**
> 一、**$\deg N$ 是「Gauss 映射绕 $S^2$ 的圈数」**。对 $S^2$ 本身，$N=\mathrm{id}$，$\deg N=1$，$\chi=2$；对环面，Gauss 映射在 $S^2$ 上「正负各覆盖一次」，$\deg N=0$，$\chi=0$；对亏格 $g$ 的曲面，$\deg N=1-g$，故 $\chi=2-2g$ ✓。于是「亏格」可以读作「Gauss 映射的度」：**曲面越「多洞」，法向量绕球面的净圈数越负。**
> 二、**$\deg N$ 必须是整数**，故 $\chi(S)$ 必为偶数——这对**可定向闭曲面**成立（$\chi=2-2g$ 确实是偶数）。但注意 $\mathbb{RP}^2$ 不可定向，$\chi=1$ 是奇数，此公式不适用（Gauss 映射需先定向）。**所以 (15) 的适用范围是「可定向曲面」。**
> 三、**曲率积分的拓扑不变性**：$\int_S K\,\mathrm{vol}$ 只依赖 $S$ 的拓扑（通过 $\chi$），与 $S$ 在 $\mathbb{R}^3$ 中的具体形状无关。你把球面捏成任意凸曲面，只要不撕裂，$\int K=4\pi$ 不变。这是 Gauss–Bonnet 最惊人的结论：**局部几何量（曲率）的积分是整体拓扑量。**
> 四、**与定理 12.1 的对照**：$\chi(S)$ 一方面等于「任何向量场的指标和」（定理 12.1），另一方面等于「曲率积分 $/2\pi$」（(16)）。两条路给出同一个整数，这正是第 21 章 Euler 类的两条计算路径。

> **【与后文】** 第 19 章会定义 Euler 类 $e(TS)\in H^2(S)$，并证明 $\int_S e(TS)=\chi(S)$；第 21 章把它推广到任意偶数维流形：$\chi(M)=\int_M e(TM)$。例 12.18 就是这个一般定理在**二维**的情形，而且是用向量场零点（而非曲率形式）证明的——两条路在 $\chi$ 这个整数上会合。届时你会发现 (16) 的左端 $\frac{1}{2\pi}K\,\mathrm{vol}_S$ 正是 Euler 形式 $e(TS)$ 的曲率表达式。

## 12.16 例 12.19：环面上的高度函数

**例 12.19**　考虑 $\mathbb{R}^3$ 中的环面 $T$。高度函数 $f:T\to\mathbb{R}$ 是一个莫尔斯函数，它有图中标出的四个临界点。（$T$ 的 Gauss 曲率在 $p$ 与 $s$ 处为正，在 $q$ 与 $r$ 处为负，参见例 12.18。）因此 $f$ 是 $T$ 上的莫尔斯函数。$p,q,r,s$ 处的指标分别为 $0,1,1,2$。定理 12.16 给出 $\chi(T)=0$。既然我们知道 $\dim H^0(T)=\dim H^2(T)=1$，就可以算出 $\dim H^1(T)=2$。

> **【译注】** 原文按 $p,q,r,s$ 的顺序给出指标 $0,1,1,2$。按页面图，$p$ 在环面的**最高**处、$s$ 在**最低**处；若 $f$ 是通常的「高度」（向上为正），则 $p$ 应为极大（指标 $2$）、$s$ 应为极小（指标 $0$），即顺序应为 $2,1,1,0$。原文的列表等价于把 $p,s$ 的指标对调（或把「高度」理解为朝下）。**由于指标集合作为多重集都是 $\{0,1,1,2\}$，交错和不受影响**，故 $\chi(T)=0$ 的结论正确。本译本按原文照译，并在此说明。

> **【推导】四个临界点为什么是指标 $0,1,1,2$（次序不计）。** 把环面竖放（如图），高度函数 $f$ 的临界点是「切平面水平」的四点：
> - 最上点 $p$：附近曲面像一个「帽子」，两个主曲率同号（都 $\le0$，因为向下弯）$\Rightarrow$ 极大，指标 $2$；
> - 内侧上点 $q$：附近曲面像一个「马鞍」（沿环的周向向上、沿管子周向向下）$\Rightarrow$ 指标 $1$；
> - 内侧下点 $r$：同理是鞍点，指标 $1$；
> - 最下点 $s$：附近像「碗底」，两个主曲率同号（都 $\ge0$）$\Rightarrow$ 极小，指标 $0$。
>
> 这与例 12.18 的判据一致：$K>0$（$p,s$，外侧）$\Rightarrow$ 指标 $0$ 或 $2$；$K<0$（$q,r$，内侧）$\Rightarrow$ 指标 $1$ ✓。
>
> 交错和 $=(-1)^2+(-1)^1+(-1)^1+(-1)^0=1-1-1+1=0=\chi(T)$ ✓。**这正是「$\chi=0$ 的曲面可以有四个临界点，只要正负配平」的例子。**

> **【推导】由 $\chi(T)=0$ 反推 $\dim H^1(T)=2$。** 环面是连通紧致可定向曲面，故 $H^0(T)=\mathbb{R}$（连通）、$H^2(T)=\mathbb{R}$（可定向闭曲面，由第 9 章）。设 $b_1=\dim H^1(T)$，则
> $$
> \chi(T)=b_0-b_1+b_2=1-b_1+1=2-b_1 .
> $$
> 由 $\chi(T)=0$ 得 $b_1=2$ ✓。这就是第 9 章「$H^1(T^2)=\mathbb{R}^2$」的另一种算法——**用莫尔斯函数数临界点，比直接算上同调容易得多**。这也是莫尔斯理论最实用的地方：它把「算上同调」换成了「数临界点」。

> **【与后文】** 环面是「$\chi=0$」的标准例子：它上面存在处处非零的向量场（例如沿第一个 $S^1$ 因子的旋转场），与定理 12.1 相容。第 13 章（庞加莱对偶）与第 14 章（$\mathbb{CP}^n$）会继续用「临界点计数」算上同调，方法完全一样。

> **【推导】把环面的四个指标算实（给出参数化与 Hessian）。** 把环面竖放，轴沿 $x_1$ 轴，取参数化
> $$
> \Psi(u,v)=\bigl(r\sin v,\ (R+r\cos v)\cos u,\ (R+r\cos v)\sin u\bigr),\qquad 0<r<R .
> $$
> 高度函数就是 $f=x_3=(R+r\cos v)\sin u$。求偏导：
> $$
> f_u=(R+r\cos v)\cos u,\qquad f_v=-r\sin v\sin u .
> $$
> 临界点满足 $f_u=f_v=0$：由 $R+r\cos v>0$ 得 $\cos u=0$，即 $u=\pm\pi/2$；再由 $\sin u=\pm1\ne0$ 得 $\sin v=0$，即 $v=0$ 或 $\pi$。四个临界点是
> $$
> (u,v)=\left(\tfrac\pi2,0\right),\ \left(\tfrac\pi2,\pi\right),\ \left(-\tfrac\pi2,\pi\right),\ \left(-\tfrac\pi2,0\right),
> $$
> 对应空间中 $(0,0,R+r)$（外圈顶）、$(0,0,R-r)$（内圈顶）、$(0,0,-(R-r))$（内圈底）、$(0,0,-(R+r))$（外圈底）。二阶偏导：
> $$
> f_{uu}=-(R+r\cos v)\sin u,\qquad f_{uv}=-r\sin v\cos u,\qquad f_{vv}=-r\cos v\sin u .
> $$
> 逐点代入（注意 $\Psi$ 在这些点是局部微分同胚，故在 $(u,v)$ 坐标里算出的 Hessian 与内蕴 Hessian 有相同的惯性指数）：
> - $(\tfrac\pi2,0)$：$f_{uu}=-(R+r)<0$，$f_{uv}=0$，$f_{vv}=-r<0$，两负 $\Rightarrow$ 指标 $2$，$\iota=+1$（外圈顶，极大）；
> - $(\tfrac\pi2,\pi)$：$f_{uu}=-(R-r)<0$，$f_{uv}=0$，$f_{vv}=+r>0$，一正一负 $\Rightarrow$ 指标 $1$，$\iota=-1$（内圈顶，鞍）；
> - $(-\tfrac\pi2,\pi)$：$f_{uu}=R-r>0$，$f_{vv}=-r<0$ $\Rightarrow$ 指标 $1$，$\iota=-1$（内圈底，鞍）；
> - $(-\tfrac\pi2,0)$：$f_{uu}=R+r>0$，$f_{vv}=r>0$，两正 $\Rightarrow$ 指标 $0$，$\iota=+1$（外圈底，极小）。
>
> 合计 $\iota=+1-1-1+1=0=\chi(T^2)$ ✓。这正是例 12.19 的「四个指标 $0,1,1,2$」的来历（次序按 $(u,v)$ 排列）。**注意 $R-r$ 的符号不影响结论：只要 $r<R$（环面不自交），$R-r>0$，符号如上。**

## 12.17 例 12.20：$\mathbb{RP}^n$ 上的莫尔斯函数

**例 12.20**（$\mathbb{RP}^n$ 上的莫尔斯函数）　$\mathbb{RP}^n$ 上的实函数等同于**偶函数** $f:S^n\to\mathbb{R}$，即对一切 $x\in S^n$ 满足 $f(x)=f(-x)$。让我们试取

$$
f(x)=\sum_{i=0}^{n}a_ix_i^2
$$

其中 $x=(x_0,x_1,\ldots,x_n)\in S^n\subseteq\mathbb{R}^{n+1}$，$a_i$ 为实数。$f$ 在 $x$ 处的微分为

$$
d_xf(v_0,\ldots,v_n)=2\sum_{i=0}^{n}a_ix_iv_i,
$$

其中 $v=(v_0,v_1,\ldots,v_n)\in T_xS^n$，即满足

$$
\sum_{i=0}^{n}x_iv_i=0 .
$$

于是 $x$ 是 $f$ 的临界点当且仅当向量 $x$ 与 $(a_0x_0,a_1x_1,\ldots,a_nx_n)$ **线性相关**。若系数 $a_i$ 互不相同，这恰好发生在 $x=\pm e_i=(0,\ldots,\pm1,\ldots,0)$ 处，且 $f$ 恰有 $2n+2$ 个临界点。诱导出的光滑映射 $\tilde f:\mathbb{RP}^n\to\mathbb{R}$ 于是有 $n+1$ 个临界点 $[e_i]$。在 $\pm e_0\in S^n$ 的邻域内，我们有坐标卡

$$
h_\pm^{-1}(u_1,\ldots,u_n)=\left(\pm\sqrt{1-\sum_{i=1}^{n}u_i^2},\ u_1,\ldots,u_n\right),
$$

而在 $0\in\mathbb{R}^n$ 的邻域内，

$$
f\circ h_\pm^{-1}(u_1,\ldots,u_n)=a_0\left(1-\sum_{i=1}^{n}u_i^2\right)+\sum_{i=1}^{n}a_iu_i^2=a_0+\sum_{i=1}^{n}(a_i-a_0)u_i^2 .
$$

$f\circ h_\pm^{-1}$ 的二阶偏导矩阵（在 $0$ 处）是对角矩阵

$$
\operatorname{diag}\bigl(2(a_1-a_0),\ 2(a_2-a_0),\ \ldots,\ 2(a_n-a_0)\bigr).
$$

故 $\pm e_0$ 是 $f$ 的非退化临界点；每个的指标等于满足 $1\le i\le n$ 且 $a_i<a_0$ 的下标 $i$ 的个数。对其余临界点 $\pm e_j$ 有类似结果。为简单起见，设 $a_0<a_1<a_2<\cdots<a_n$。则 $f:S^n\to\mathbb{R}$ 的两个临界点 $\pm e_j$ 的指标为 $j$。诱导函数 $\tilde f:\mathbb{RP}^n\to\mathbb{R}$ 是莫尔斯函数，临界点为 $[e_j]$、指标为 $j$。对 $\tilde f$ 应用定理 12.16。由于 $c_\lambda=1$（$0\le\lambda\le n$），得

$$
\chi(\mathbb{RP}^n)=\begin{cases}1,&n\ \text{even},\\ 0,&n\ \text{odd}.\end{cases}
$$

这与例 9.31 一致。

> **【译注】这一例的原文有三处笔误，逐一更正：**
> 一、**求和下标**。页面印作 $f(x)=\sum_{i=1}^{n}a_ix_i^2$、$d_xf=2\sum_{i=1}^{n}a_ix_iv_i$、$\sum_{i=1}^{n}x_iv_i=0$，但紧接着又使用了 $a_0$ 与 $x_0$（「$(a_0x_0,\ldots,a_nx_n)$」、坐标卡 $h_\pm^{-1}$ 里的 $\pm\sqrt{1-\sum_{i\ge1}u_i^2}$、以及 $a_0(1-\sum u_i^2)$）。只有把三个求和的**下界改成 $i=0$**，全例才自洽（$x=(x_0,\ldots,x_n)\in S^n\subset\mathbb{R}^{n+1}$ 本来就有 $n+1$ 个坐标）。译文按 $i=0$ 给出。
> 二、**「线性无关」应为「线性相关」**。原文「$x$ 是临界点当且仅当 $x$ 与 $(a_0x_0,\ldots,a_nx_n)$ 线性无关」是错的：正确条件是二者**线性相关**（即 $(a_ix_i)$ 平行于 $x$）。理由见下面【推导】。若按原文的说法，在 $x=\pm e_i$ 处二者恰是线性**相关**的（$(a_ie_i)=a_i e_i$ 平行于 $e_i$），与「恰在 $\pm e_i$ 处取到临界点」矛盾。
> 三、**映射的名字**。原文先写「The induced smooth map $i:\mathbb{RP}^n\to\mathbb{R}$」，后文又写 $\tilde f$；$i$ 显然是 $\tilde f$ 的误植（而且 $i$ 在本书中另有「包含映射」的用法）。译文统一用 $\tilde f$。

> **【推导】为什么临界条件等价于「线性相关」。** $T_xS^n=\{v:\langle x,v\rangle=0\}$。$x$ 临界 $\iff d_xf(v)=0$ 对一切这样的 $v$ 成立 $\iff 2\langle(a_ix_i),v\rangle=0$ 对一切 $v\perp x$ 成立 $\iff (a_ix_i)\perp x^{\perp}\iff (a_ix_i)\in(x^{\perp})^{\perp}=\operatorname{span}(x)$ $\iff$ 两向量线性相关 ✓。
>
> 于是「$x$ 与 $(a_ix_i)$ 相关」意味着存在 $\lambda$ 使 $a_ix_i=\lambda x_i$（对一切 $i$），即对每个 $i$ 有 $x_i(a_i-\lambda)=0$。若 $a_i$ 互不相同，则至多一个 $i$ 满足 $x_i\ne0$，其余坐标为零；再由 $x\in S^n$ 得 $x=\pm e_j$。**这就证明了「恰有 $2n+2$ 个临界点」。** 若某个 $a_i$ 相等，就可能出现整条圆上的临界点（退化），所以「$a_i$ 互不相同」是必要的假设。
>
> 顺带看清「偶函数」的意义：$f(x)=f(-x)$，故 $f$ 在 $\mathbb{RP}^n$（对径点等同）上良定义。而 $f$ 的临界点成对出现（$\pm e_j$ 都是），在商空间里合并为一个 $[e_j]$，故 $\mathbb{RP}^n$ 上恰有 $n+1$ 个临界点。

> **【推导】坐标卡里的计算。** 取 $h_\pm^{-1}(u)=\bigl(\pm\sqrt{1-\|u\|^2},u_1,\ldots,u_n\bigr)$，即把球面在 $x_0=\pm1$ 附近投影到 $(x_1,\ldots,x_n)$ 平面。代入 $f$：$x_0^2=1-\|u\|^2$，$x_i=u_i$（$i\ge1$），故
> $$
> f=a_0x_0^2+\sum_{i\ge1}a_iu_i^2=a_0\bigl(1-\|u\|^2\bigr)+\sum_{i\ge1}a_iu_i^2=a_0+\sum_{i\ge1}(a_i-a_0)u_i^2 .
> $$
> 这是 $u$ 的纯二次函数（一次项为零，因为在 $\pm e_0$ 处是临界点），Hessian 是对角的 $\operatorname{diag}(2(a_i-a_0))$。**负特征值的个数就是满足 $a_i<a_0$ 的 $i$ 的个数**，即指标。$\square$
>
> 一般地，在 $\pm e_j$ 处的坐标卡同理，指标为 $\#\{i:\ a_i<a_j\}$。若 $a_0<a_1<\cdots<a_n$，在 $\pm e_j$ 处恰好有 $j$ 个系数比 $a_j$ 小，故指标 $=j$ ✓。

> **【推导】由 $c_\lambda=1$ 得到 $\chi(\mathbb{RP}^n)$。** $\tilde f$ 的临界点是 $[e_0],\ldots,[e_n]$，指标分别为 $0,1,\ldots,n$，故 $c_\lambda=1$（$0\le\lambda\le n$），于是
> $$
> \chi(\mathbb{RP}^n)=\sum_{\lambda=0}^{n}(-1)^\lambda=\begin{cases}1,&n\ \text{even},\\ 0,&n\ \text{odd}.\end{cases}
> $$
> 核对：$n=1$ 时 $\mathbb{RP}^1=S^1$，$\chi=1-1=0$ ✓（$S^1$ 是圆周）；$n=2$ 时 $\mathbb{RP}^2$，$\chi=1-1+1=1$ ✓；$n=3$ 时 $\chi=0$ ✓。与例 9.31 用上同调算出的结果一致——**又一次说明「数临界点」可以替代「算上同调」。**

> **【例子】用这条结果看「射影空间的向量场」。** $n$ 偶时 $\chi(\mathbb{RP}^n)=1\ne0$，故每个向量场都有零点；$n$ 奇时 $\chi=0$，可以有无处非零的场。例如 $\mathbb{RP}^1=S^1$ 上有旋转场；$\mathbb{RP}^3=SO(3)$ 上有左不变场；而 $\mathbb{RP}^2$ 上任何场必有零点（这也可以由「$\mathbb{RP}^2$ 不可定向」的其它论证得到，但这里是从 $\chi$ 一眼看出的）。

> **【与后文】** 第 14 章会用 $\mathbb{CP}^n$ 上的类似莫尔斯函数（$f=\sum a_i|z_i|^2$）算出 $\chi(\mathbb{CP}^n)=n+1$，进而得到 $H^*(\mathbb{CP}^n)$ 的结构。方法论完全一样：**找一个坐标简单的函数，数各指标的临界点。**

> **【补充】**（超出原书范围，但只用本章方法）**同一套路算 $\mathbb{CP}^n$。** 取 $\mathbb{CP}^n$ 上的函数
> $$
> F([z_0:\cdots:z_n])=\sum_{i=0}^{n}a_i|z_i|^2\Big/\sum_{i=0}^{n}|z_i|^2,
> $$
> 它是 $\mathbb{CP}^n$ 上的光滑函数（分母归一化，与代表元的选取无关）。若 $a_0<\cdots<a_n$ 互不相同，同样的计算给出：临界点恰是 $[e_0],\ldots,[e_n]$，而 $[e_j]$ 处的**实**指标为 $2j$（每个复方向贡献两个负实特征值）。于是
> $$
> c_{2j}=1\ (0\le j\le n),\qquad c_{2j+1}=0,\qquad \chi(\mathbb{CP}^n)=\sum_{j=0}^{n}(-1)^{2j}=n+1 .
> $$
> 与 $S^n$ 的情形对照：实射影空间 $\mathbb{RP}^n$ 的指标是 $0,1,\ldots,n$（交错和是 $1$ 或 $0$），复射影空间的指标是 $0,2,\ldots,2n$（交错和总是 $n+1$）。**这些「指标分布」的信息比 $\chi$ 强得多**——它实际上给出了每个维数的 Betti 数（在 Morse 不等式取等号的情形），第 14 章正是这样算出 $H^{2j}(\mathbb{CP}^n)=\mathbb{R}$、$H^{2j+1}(\mathbb{CP}^n)=0$ 的。

## 12.18【补充】二维相空间实操手册

这一节全部超出原书范围，专为「拿 Poincaré–Hopf 定理做二维相空间分析」的读者写。原书的定理给的是任意维；但你的相空间若来自平面系统（例如单摆、Lotka–Volterra、Hamilton 系统的二维能量面），那它就是**曲面**，此时定理有最具体、最好用的形式。

### (a) $\chi$ 的四种算法

设 $M$ 是紧致曲面（无边界，或有边界但向量场在边界上外向）。$\chi(M)$ 可以用下面任一办法算出，选最方便的即可。

**算法一（定义：贝蒂数）。** $\chi=\sum_i(-1)^i\dim H^i(M)$。对连通闭曲面：$b_0=1$，$b_2=1$（可定向）或 $0$（不可定向），故 $\chi=2-b_1$（可定向）或 $1-b_1$（不可定向）。**这是最慢但最保险的算法。**

**算法二（胞腔/CW 复形）。** 给 $M$ 一个胞腔分解，设 $n_k$ 是 $k$ 维胞腔个数，则 $\chi=\sum_k(-1)^kn_k$。例如：$S^2$ 分解为一个 $0$ 胞腔加一个 $2$ 胞腔（$1+1=2$）；$T^2$ 分解为一个 $0$ 胞腔、两个 $1$ 胞腔、一个 $2$ 胞腔（$1-2+1=0$）。

**算法三（三角剖分）。** 给 $M$ 一个三角剖分，$\chi=V-E+F$（顶点数 $-$ 边数 $+$ 面数）。这对闭曲面总成立。两个常用校验：环面的标准剖分 $9-27+18=0$；$\mathbb{RP}^2$ 的最小剖分（半十二面体）$6-15+10=1$。**这个算法适合「相空间的数值模型已经是网格」的场合。**

**算法四（向量场零点计数）。** 画一个只有孤立零点的向量场，数各零点的指标并相加——由定理 12.1，结果就是 $\chi$。**这是最快、最有几何直觉的算法**：你甚至不需要知道 $M$ 的三角剖分，只要能写出一个向量场并判断零点的类型。

> **【补充】**（超出原书范围）**第五种算法：找「高度函数」数临界点。** 若你的相空间嵌在 $\mathbb{R}^N$ 里（大多数力学系统都是），取一个「高度」或「能量」$f$（定理 12.4 保证：几乎所有的 $p_0$ 使 $f=\frac12\|p-p_0\|^2$ 是莫尔斯函数），然后数 $f$ 的各指标临界点。这常常比画向量场更容易，因为临界点是**解方程** $\nabla f=0$ 得到的，而不是靠观察流的方向。
>
> 例如相空间是某个能量面 $H=E$（二维闭曲面）时，$H$ 本身就是现成的函数；它的临界点就是平衡点，指标由 Hessian 的符号给出，交错和自动等于 $\chi$。**这就是「用 Hamiltonian 直接读出 $\chi$」的操作。** 注意 $H$ 限制在能量面上可能退化（临界点成圆），这时按 12.6 节【例子】的办法微扰一下（换一个 $p_0$ 或加一个小扰动）即可。

与亏格的换算（闭曲面）：
- 可定向、亏格 $g$：$\chi=2-2g$。$g=0,1,2,3$ 分别给出 $2,0,-2,-4$。
- 不可定向、$k$ 个交叉帽：$\chi=2-k$。$\mathbb{RP}^2$（$k=1$）：$1$；Klein 瓶（$k=2$）：$0$。
- 带边、可定向、亏格 $g$、$b$ 个边界分支：$\chi=2-2g-b$。圆盘 $g=0,b=1$：$1$；环带 $g=0,b=2$：$0$；带一个洞的环面 $g=1,b=1$：$-1$。

| 曲面 | $\chi$ | 是否必有平衡点 |
|---|---|---|
| $S^2$ | $2$ | 必有 |
| $T^2$ | $0$ | 不一定（可以没有） |
| $\mathbb{RP}^2$ | $1$ | 必有 |
| 亏格 $2$ 曲面 | $-2$ | 必有 |
| 圆盘 $D^2$ | $1$ | 必有（内点，边界外向时） |

**「必有平衡点」的推理只有一行。** 若紧致 $M$ 上存在处处非零的光滑向量场 $X$，则 $X$ 的零点集为空，故 $\operatorname{Index}(X)=0$（空和）；但定理 12.1 说 $\operatorname{Index}(X)=\chi(M)$。于是 $\chi(M)=0$。**逆否命题：$\chi(M)\neq0$ ⇒ 任何向量场都有零点 ⇒ 相空间必存在平衡点。** 这就是「毛球定理」的一般形式。

> **【例子】把这条判据用到三种常见相空间上。**
> - **单摆的能量面**：状态空间是柱面 $S^1\times\mathbb{R}$（角度 + 角速度），**非紧**；固定能量后常得到一个圆（摆动）或两条直线段（旋转）。这些都不是紧致无边流形，故定理不直接适用——但若把能量面紧化（加上「无穷远」的两个点），会得到 $S^2$，而 $\chi(S^2)=2$，于是紧化后的流必有两个平衡点（对应「摆到最高点」与「越过顶点」）。**这解释了为什么单摆的相图在球面上必须有一对「源/汇」型的点。**
> - **二维球面上的 Hamilton 系统**：$M=S^2$ 紧致，$\chi=2\ne0$，故**任何**向量场都有零点，且指标和为 $2$。若系统是 $\dot x=\nabla H$ 型（$H$ 为莫尔斯函数），零点就是 $H$ 的临界点，指标和 $=\sum(-1)^\lambda=2$；例如「重力摆」有两个平衡点（顶、底），都是 $+1$。
> - **环面 $T^2$ 上的可积系统**：$\chi=0$，故**可以**没有平衡点（例如 $\dot\theta_1=1$、$\dot\theta_2=\sqrt2$ 的常速流，轨道稠密、无平衡点）。这是「环面上一旦有平衡点，必有配平的鞍」的另一面：**平衡点的存在与否是拓扑许可问题，不是方程难易问题。**
>
> 一句话总结：**紧致相空间的 $\chi$ 是一个「平衡点预算」**。$\chi\ne0$ 时预算非零，必有平衡点；预算的符号与大小还约束了平衡点的类型分布（例如 $S^2$ 上「源+汇」比「鞍」多 $2$ 个）。

> **【补充】**（超出原书范围）**边界与「相空间被截断」的情形。** 若 $M$ 是带边紧致曲面，且 $X$ 在边界上**处处指向外侧**（不切于边界，也不为零），则同样有 $\sum_{X(p)=0}\iota(X;p)=\chi(M)$。两个检验：$M=D^2$（$\chi=1$），取径向向外场，原点一个零点、指标 $+1$，和为 $1$ ✓；环带（$\chi=0$）取径向场，无零点，和为 $0$ ✓。
>
> 这条带边版本在「相空间被某个能量面上截断」时很有用。**注意**：若 $X$ 在边界上不满足外向条件，指标和会被边界项修正（这时要补上边界上的绕数贡献），本书未讨论。实操建议：把边界取成「流不可穿越」的曲面（例如能量面），这样向量场自然满足外向条件，定理可以直接用。

### (b) $S^2$ 上的两个完整例子

**例子 1（极向场：一个源、一个汇）。** 取高度函数 $h(x)=x_3$（$x\in S^2$），令 $X=\operatorname{grad}_{S^2}h$，即 $h$ 在球面上的梯度。显式地

$$
X(p)=e_3-\langle e_3,p\rangle p=e_3-x_3p=(-x_1x_3,\ -x_2x_3,\ 1-x_3^2),
$$

它满足 $\langle X(p),p\rangle=0$（切向量场 ✓）。零点：由 $X=0$ 得 $x_1x_3=x_2x_3=0$、$x_3^2=1$，故 $p=\pm e_3$。

- **北极 $N=e_3$**：在坐标卡 $h_+^{-1}(u_1,u_2)=(\sqrt{1-\|u\|^2},u_1,u_2)$ 中，$h=x_3=\sqrt{1-\|u\|^2}=1-\tfrac12\|u\|^2+O(\|u\|^4)$，其梯度为 $-u+O(\|u\|^3)$。故 $X$ 在 $N$ 附近的坐标表达式为 $-u+O(\|u\|^3)$，线性化为 $-\mathrm{id}$，$\det=1>0$，指标 $+1$。流的方向朝北（把点推向 $N$），所以 $N$ 是**汇**。
- **南极 $S=-e_3$**：同法 $h=-1+\tfrac12\|u\|^2+O(\|u\|^4)$，$X\approx+u$，线性化为 $+\mathrm{id}$，指标 $+1$。流**背离** $S$（朝赤道方向去），所以 $S$ 是**源**。

**验证：** $\iota(X;N)+\iota(X;S)=1+1=2=\chi(S^2)$ ✓。这是「北极源 $+$ 南极汇」的标准图像（若把 $X$ 换成 $-X$，源汇互换，指标和不变）。

**例子 2（含鞍点：六个零点）。** 取 $f(x)=x_1^2+2x_2^2$（限制在 $S^2$ 上），$X=\operatorname{grad}_{S^2}f$。由 12.17 节同样的方法，临界点满足 $(2x_1,4x_2,0)=\lambda x$，解得六个点：$\pm e_3$（$f=0$）、$\pm e_1$（$f=1$）、$\pm e_2$（$f=2$）。

逐个算指标（在 $p$ 处取 $T_pS^2$ 的一组正交基 $v,w$，计算 $\frac{d^2}{dt^2}\big|_{0}f(\gamma(t))$，其中 $\gamma$ 是沿 $v$（或 $w$）的测地线，$\gamma''=-\gamma$）：

- $p=\pm e_3$：$T_pS^2=\operatorname{span}(e_1,e_2)$，$\lambda=0$，二阶导 $=2v_1^2+4v_2^2>0$（$v\ne0$），故 Hessian 正定，指标 $0$，$\iota=+1$。
- $p=\pm e_1$：$T_pS^2=\operatorname{span}(e_2,e_3)$，$v=a e_2+b e_3$：二阶导 $=4a^2-\lambda\|v\|^2$，而 $\lambda=\langle\nabla f,p\rangle/\|p\|^2=2$，故 $=4a^2-2a^2-2b^2=2a^2-2b^2$，一正一负，指标 $1$，$\iota=-1$。
- $p=\pm e_2$：$T_pS^2=\operatorname{span}(e_1,e_3)$，$v=ae_1+be_3$：二阶导 $=2a^2-4(a^2+b^2)=-2a^2-4b^2<0$，指标 $2$，$\iota=+1$。

**验证：** $\iota$ 之和 $=1+1-1-1+1+1=2=\chi(S^2)$ ✓。注意这里 $c_0=c_1=c_2=2$，交错和 $=2-2+2=2$，与例子 1 的 $c_0=c_2=1$ 不同，但交错和相同——这正是 12.10 节说的「分布不是不变量，交错和是」。

> **【易错点】平面上的鞍点模型 $X(x_1,x_2)=(x_1,-x_2)$ 不能直接套定理。** 它的唯一零点是原点，线性化行列式 $=-1$，指标 $-1$；而 $\chi(\mathbb{R}^2)=1$（按 (2)，$H^0=\mathbb{R}$）。表面上看矛盾，其实不矛盾：**$\mathbb{R}^2$ 不是紧致的**，定理不适用。你可以在 $\mathbb{R}^2$ 外面加一个「边界」，把场限制在圆盘 $D^2$ 上——但此时场在边界上不满足「外向」条件，所以指标和 $=-1$ 并不等于 $\chi(D^2)=1$（差的部分由边界上的绕数补上）。**这提醒你：用 Poincaré–Hopf 之前，先确认相空间是紧的（或有正确的边界条件）。**

### (d) 指标与稳定性：能说什么、不能说什么

指标是**拓扑**量，稳定性是**分析**量，两者只有很弱的联系，务必分清。

- 指标**不能**决定稳定性：结点（源/汇）、焦点、中心的指标都是 $+1$，但结点与焦点中一个是稳定一个是不稳定（看特征值实部符号），中心是「稳定但不渐近稳定」。所以「$\iota=+1$」既可能是稳定平衡点，也可能是不稳定平衡点。
- 指标**能**给出计数约束：在紧致曲面 $M$ 上，
$$
N_{+}-N_{-}=\chi(M),\qquad N_{\pm}=\#\{p:X(p)=0,\ \iota(X;p)=\pm1\}.
$$
二维时「指标 $-1$」的零点只能是鞍点（在非退化情形），所以这句话读作：**鞍点的个数 $=$ （源 $+$ 汇 $+$ 中心）的个数 $-\chi(M)$。** 例如 $S^2$ 上 $\chi=2$：鞍比「源+汇+中心」少 $2$ 个。**这是一条纯拓扑的计数定律，与方程的具体系数无关。**
- **分岔必须「配平」。** 由于指标和是拓扑不变量，任何局部分岔若改变了某个零点的指标，必须在别处产生补偿：
  - **鞍–结点分岔**（saddle-node）：一对零点（一个鞍 $-1$、一个结点 $+1$）凭空产生或湮灭，指标和变化 $0$ ✓，不违反定理。
  - **叉式分岔**（pitchfork）：一个零点裂成三个（例如 $+1\to+1+1+1$，指标和变化 $+2$），这在**紧致**相空间上不可能单独发生，必须同时有别处的零点配对湮灭来补偿——否则定理被破坏。这也是一个实用的判据：**如果你在数值上看到「分岔前后指标和变了」，那多半是漏掉了远处的零点。**
  - **Hopf 分岔**：一个焦点失稳并生出一个极限环，零点本身不消失、指标不变，定理无碍。此时「稳定性变了但指标没变」——再次说明指标不是稳定性。

> **【补充】**（超出原书范围）**一个常用的自检技巧。** 数值求平衡点后，把各点的 $\operatorname{sign}\det$ 加起来，与 $\chi(M)$ 比较。若不等，几乎一定是三种错误之一：(i) 漏了某个零点（例如在坐标边界附近）；(ii) 某个零点的行列式接近零、符号算错（此时应改用绕数法）；(iii) 相空间不是紧致的（或在边界上不满足外向条件）。**这条自检比逐点验证稳定性可靠得多，因为它检验的是整体一致性。**

### (e) 怎么算一个零点的指标：三步操作

1. **求零点。** 解 $X(p)=0$（数值上用 Newton 法或延拓法），并确认零点是孤立的。
2. **算线性化。** 在零点 $p$ 处算 Jacobi 矩阵 $A=D_pX$（在任一张坐标卡里）。若 $\det A\ne0$，则 $\iota=\operatorname{sign}(\det A)$，结束。
3. **退化情形用绕数。** 若 $\det A=0$，在 $p$ 周围取一个小圆 $\gamma(\theta)=p+r(\cos\theta,\sin\theta)$（$r$ 取得足够小，使圆内无其他零点），计算归一化场
$$
\theta\longmapsto\frac{X(\gamma(\theta))}{\|X(\gamma(\theta))\|}\in S^1
$$
的绕数（即 $X(\gamma(\theta))$ 的辐角总变化量除以 $2\pi$）。这个整数就是 $\iota$。

> **【例子】绕数法的两次实操。** 一、$X(z)=z$（即 $X=(x,y)$，源）：$\gamma(\theta)=re^{\mathrm{i}\theta}$ 时 $X(\gamma)=re^{\mathrm{i}\theta}$，绕数 $1$，$\iota=+1$ ✓。二、$X(z)=z^2$：$\gamma$ 上 $X=r^2e^{2\mathrm{i}\theta}$，绕数 $2$，$\iota=+2$。**注意这个零点的线性化是零矩阵（退化），但指标照样是 $2$，定理照样适用（只要零点孤立）。** 这也是为什么第 11 章的局部指标定义要绕开线性化：线性化只对非退化零点够用。

### (c) 与第 21 章的接口

本章的定理说的是「指标和 $=$ 示性数」，其中指标由**向量场的零点**算出。第 21 章会给出同一个整数的**微分形式**表达式：

$$
\chi(M)=\int_M e(TM),
$$

其中 $e(TM)\in H^n(M)$（$n$ 为偶数）是切丛 $TM$ 的 **Euler 类**，它的 de Rham 代表元由曲率形式给出（二维时就是 $\frac{1}{2\pi}K\,\mathrm{vol}$，见例 12.18 的 (16)）。一句话接口：**Poincaré–Hopf 是「用零点数 $\chi$」，Gauss–Bonnet–Chern 是「用曲率积分算 $\chi$」，两者由同一个整数相等连接；而 Euler 类正是那个把两边焊起来的对象。**

对你的目标（相空间拓扑）而言，两条路各有用处：向量场路线（本章）只需要「画场、判零点类型」，适合定性分析；曲率路线（第 21 章）适合有度量结构的系统（例如力学系统的能量面，其曲率由 Hamiltonian 的 Hessian 决定）。

> **【补充】**（超出原书范围）**二维的 Euler 类长什么样。** 对可定向曲面 $S$，Euler 类 $e(TS)\in H^2(S)$ 的 de Rham 代表元就是
> $$
> e(TS)=\frac{1}{2\pi}K\,\mathrm{vol}_S ,
> $$
> 于是 $\int_S e(TS)=\frac{1}{2\pi}\int_S K\,\mathrm{vol}_S=\chi(S)$（例 12.18 的 (16)）。这是「Euler 类 $=$ 曲率形式」的最简单情形：曲率是「$\chi$ 的局部密度」，把它积分就得到拓扑不变量。第 19 章会证明 $e(TS)$ 的上同调类**不依赖度量**（换一个曲率，积分不变），第 21 章把它推广到任意偶数维流形。
>
> **一句话**：Euler 类是「$\chi$ 的密度」，Poincaré–Hopf 是「密度的积分 $=$ 零点指标和」，Gauss–Bonnet 是「密度的积分 $=$ 曲率积分」——三者是同一件事的三种说法。

> **【补充】**（超出原书范围）**把两条路并排看。** 设 $M$ 是偶数维紧致可定向流形。
> - **本章路线（零点计数）**：任取一个有孤立零点的向量场 $X$，$\chi(M)=\sum_p\iota(X;p)$。优点：只依赖向量场的离散数据（零点的线性化符号）；缺点：需要先找到零点（数值问题），且要求 $M$ 的向量场「可写」。
> - **第 21 章路线（曲率积分）**：任取 $M$ 上的一个联络，$\chi(M)=\int_M e(\nabla)$，其中 $e(\nabla)$ 是由曲率构造的 $n$ 形式。优点：不需要解方程，只需要算曲率（局部量）；缺点：要先有度量或联络，且 $n$ 形式要能积分。
> - **两条路的焊接点**：都等于 $\chi(M)$，所以你可以**用曲率积分算 $\chi$，再用定理 12.1 推断零点的存在性**——这是相空间分析里非常实用的一招：算一个积分（或查表得到 $\chi$），就能断言「任何相流必有平衡点」。

---

## 12.19【补充】工作流程：把定理用到一个具体的相空间上

把前面所有内容压成一张「操作清单」。假设你手里有一个二维相空间（紧致曲面 $M$）与一个光滑向量场 $X$（相流），想知道平衡点的分布限制。

**第一步：确认 $M$ 是紧致的（或边界条件正确）。** 若 $M$ 来自「能量面」「有界区域 + 外向边界」，可以直接用定理 12.1；若 $M$ 非紧（如 $\mathbb{R}^2$、柱面），定理不适用，需要紧化或改用其它工具（例如第 11 章的「局部指标 + 边界度」）。

**第二步：算 $\chi(M)$。** 四条路任选：贝蒂数（定义）、胞腔/三角剖分、亏格公式（$\chi=2-2g$ 或 $2-k$ 或 $2-2g-b$）、或直接画一个「好算的」向量场数零点（定理 12.1 本身）。实践中常用「亏格 + 边界数」：先认出曲面类型，再套公式。

**第三步：找 $X$ 的所有零点（平衡点）。** 这一步是分析（数值）工作，与拓扑无关。注意紧致性保证零点有限（若孤立）。

**第四步：算每个零点的指标。** 非退化用 $\operatorname{sign}\det$；退化用绕数（见 (e)）。二维速查：结点/焦点/中心 $+1$，鞍 $-1$。

**第五步：核对。** 把指标相加，必须等于 $\chi(M)$。不等就回头查（(d) 的【补充】）。

> **【例子】环面上的完整流程。** 取 $M=T^2\subset\mathbb{R}^3$（标准环面，$\chi=0$），$X=\operatorname{grad}_{T^2}f$，$f$ 为高度函数。
> - **第一步**：$T^2$ 紧致无边 ✓。
> - **第二步**：$\chi=2-2\cdot1=0$（或：胞腔分解 $1-2+1=0$；或：$b_0=1,b_1=2,b_2=1$）。
> - **第三步**：$X=0\iff$ $f$ 的临界点。高度函数的临界点为最高点、最低点、内圈最高点、内圈最低点，共 $4$ 个（例 12.19 的图）。
> - **第四步**：指标分别为 $+1$（最高、最低，$\lambda=0$ 或 $2$）与 $-1,-1$（两个内圈鞍点，$\lambda=1$）。合计 $+1-1-1+1=0$。
> - **第五步**：$0=\chi(T^2)$ ✓。
>
> 若把 $X$ 换成「沿第一个 $S^1$ 因子的旋转场」$\partial_{\theta_1}$，它处处非零，零点集为空，指标和 $=0=\chi$ ✓。**同一个 $\chi=0$ 既允许「四个配平的零点」，也允许「一个零点都没有」——这正是 $\chi=0$ 的含义：平衡点是被允许的，但不是被迫的。**

> **【补充】**（超出原书范围）**高维的一句话推广。** 同样的流程对 $n$ 维紧致流形成立，只是「指标速查」变成「数负特征值」：非退化零点处 $\iota=(-1)^{\lambda}$，$\lambda$ 是 Jacobi 矩阵的负实部特征值个数（更准确地说，是线性化的负特征值个数；若线性化有复特征值，则该零点退化，要用绕数）。定理保证 $\sum_p(-1)^{\lambda(p)}=\chi(M)$。**这就是 Poincaré–Hopf 定理的全部实用内容。**

## 本章小结

- **概念链条**：贝蒂数与 $\chi$（12.1）$\to$ 定理 12.1（$\operatorname{Index}(X)=\chi$）$\to$ 临界点与 Hessian（命题 12.2）$\to$ 非退化/莫尔斯函数/指标（定义 12.3）$\to$ 局部标准形（定理 12.6）$\to$ 梯度型向量场（定义 12.7、引理 12.8）$\to$ 局部指标 $=(-1)^\lambda$（引理 12.9）$\to$ 定理 12.11（$\operatorname{Index}(X)=\sum(-1)^\lambda c_\lambda$）$\to$ 水平集手术（引理 12.12、12.13）$\to$ $\chi$ 的增量公式（命题 12.14、引理 12.15）$\to$ 定理 12.16（$\chi=\sum(-1)^\lambda c_\lambda$）$\to$ 两半合璧即定理 12.1。

- **必记结论**：
  1. $\operatorname{Index}(X)=\sum_{X(p)=0}\iota(X;p)=\chi(M)$（紧致 $M$、孤立零点）。
  2. 非退化临界点的指标 $\lambda$ $=$ 负特征值个数 $=$ 负定子空间最大维数；局部指标 $\iota=(-1)^\lambda$。
  3. 莫尔斯引理：非退化临界点附近存在坐标使 $f=f(p)+\sum\delta_ix_i^2$。
  4. 梯度型场：$d_pf(X(p))>0$（非临界点处），临界点附近等于标准形的梯度。
  5. $\chi(M)=\sum_\lambda(-1)^\lambda c_\lambda$（$f$ 为莫尔斯函数，$c_\lambda$ 为指标 $\lambda$ 的临界点数）。
  6. 奇数维紧致流形 $\chi=0$。
  7. Gauss–Bonnet（$S\subset\mathbb{R}^3$）：$\frac{1}{2\pi}\int_S K\,\mathrm{vol}_S=\chi(S)=2\deg N$。
  8. $\chi(\mathbb{RP}^n)=1$（$n$ 偶）、$0$（$n$ 奇）；$\chi(S^n)=1+(-1)^n$；$\chi(\Sigma_g)=2-2g$。

- **一句话总览**：本章证明的等式可以读作「**指标和的守恒律**」：左边是动力学（向量场的零点及其绕数），右边是拓扑（Betti 数的交错和）。证明靠两台机器：**局部标准化**（莫尔斯引理把每个非退化临界点变成二次型，于是指标 $=(-1)^\lambda$）与**全局手术**（水位经过临界点时粘一个手柄，于是 $\chi$ 的增量 $=(-1)^\lambda$）。两台机器在「交错和」处对接，得到 $\operatorname{Index}(X)=\sum_\lambda(-1)^\lambda c_\lambda=\chi(M)$。**记住这个三段式，本章就没有难点了。**

- **本章七个常见坑（自检清单）**：
  1. 把「莫尔斯指标 $\lambda$」「局部指标 $\iota$」「总指标 $\operatorname{Index}$」混为一谈（12.4 节【易错点】）。
  2. 以为 $d_p^2f$ 依赖曲线 $\alpha$ 的选取；其实只依赖 $\alpha'(0)$（12.3 节【推导】）。
  3. 把 Hessian 当成坐标无关的**矩阵**；它按 $J^{\mathsf{T}}HJ$ 变换，坐标无关的是二次型（式 (3)）。
  4. 以为 $\chi(M)\ne0$ 时「某个」向量场有零点；其实是**所有**向量场都有零点。
  5. 在非紧流形（如 $\mathbb{R}^2$）上套定理（12.18(b)【易错点】）。
  6. 把 $c_\lambda$ 当拓扑不变量；只有交错和不变（12.10 节【为什么】）。
  7. 忘记「临界值分层」：式 (14) 的求和必须按同一临界值分组（12.13 节【推导】）。

- **与下一章的接口**：第 13 章（庞加莱对偶）会给出 $H^k(M)\cong H^{n-k}(M)^*$，从而 $b_k=b_{n-k}$；这正是推论 12.17 的另一种解释（$n$ 奇时交错和自动为零）。第 14 章用 $\mathbb{CP}^n$ 上的莫尔斯函数算 $\chi=n+1$ 与上同调环；第 19–21 章把 $\chi$ 写成 Euler 类的积分，给出本章定理的微分形式版本。**无论走哪条路，本章的「零点计数 $=$ 临界点计数 $=$ 上同调交错和」这条三元等式都会反复出现。**
