# 第 13 章 庞加莱对偶（Poincaré Duality）

> **【导读】** 前十二章里，上同调一直是「**只进不出**」的：我们算它、用它判断方程可解性、用它定义度与指标，但从没让它自己和自己对话。本章要做一件听起来像变魔术的事：把 $p$ 维的洞和 $n-p$ 维的洞**配对**起来，并证明这个配对是完美（perfect）的。原书的说法是
> $$
> H^p(M)\cong H^{n-p}(M)^*,
> $$
> 对紧致定向流形成立；对非紧流形则要把右边换成**紧支集**上同调 $H^{n-p}_c(M)^*$。这条定理叫**庞加莱对偶**（Poincaré duality），它是全书后半程（第 14 章 $\mathbb{CP}^n$、第 19 章 Euler 类、第 21 章托姆同构与广义高斯–博内公式）的总闸门：**没有对偶，示性类就只是「从曲率算出来的数」，你不知道它们在测什么；有了对偶，它们测的是子流形的相交。**
>
> 本章的技术路线值得先看一眼，因为它和前面任何一章都不同。书上的证明不是「硬算」，而是**先证一个局部情形（$\mathbb{R}^n$），再用迈耶–菲托里斯序列与五引理把局部情形「传染」到任意开集，最后用开集归纳（定理 13.9）一网打尽**。因此本章有一半篇幅在搭脚手架：紧支集上同调的定义（13.1 节）、它的迈耶–菲托里斯序列与直像同态（13.2 节）、配对与两个交换图表（13.3 节）、以及一个纯集合论的开集归纳引理（13.3 节后半）。脚手架搭完，定理 13.5 的证明只有一句话。读完本章你应该能做到六件事：一、说清为什么积分逼着我们引入紧支集上同调；二、独立复现引理 13.2 与引理 13.7 的证明（包括那个 $(-1)^{p+1}$ 的来历）；三、用五引理把「$U_1,U_2,U_1\cap U_2$ 满足对偶」推成「$U_1\cup U_2$ 满足对偶」；四、对 $S^n$、$\mathbb{T}^2$、$\mathbb{R}^2\setminus\{0\}$ 写出对偶配对的具体形式；五、解释相交形式与签名是什么，并算出 $\mathbb{CP}^2$ 与 $S^2\times S^2$ 的签名；六、说清「$p$ 维洞 $\leftrightarrow$ $n-p$ 维闭子流形」这句话的确切含义。
>
> 本译本的小节标题与编号（13.1、13.2……）由译者添加，只为便于导航，与原文页码没有对应；它们与定义、定理的编号（如引理 13.2、定理 13.5）是两个互不相干的序列。原书本章共十一页（原书第 125–135 页），公式密集、笔误不少，凡有修正都加【译注】。
>
> **本章在全书中的位置**：第 10 章的积分（尤其定理 10.13：$\int_M:H^n_c(M)\to\mathbb{R}$ 是同构）与第 5 章的迈耶–菲托里斯序列是本章的两块砖；第 14 章会用对偶把 $H^*(\mathbb{CP}^n)$ 的杯积结构一次算清；第 19 章的 Euler 类本质上是「零点的对偶类」；第 21 章的托姆同构则是「对偶沿纤维逐点化」的结果。**如果只记一句话：上同调不是一堆向量空间，而是一个带配对的自对偶结构。**

## 13.1 从积分到紧支集上同调

### 13.1.1 对偶的两种面貌

设 $M^n$ 是 $n$ 维紧致定向光滑流形。**庞加莱对偶**说的是
$$
H^p(M)\cong H^{n-p}(M)^*,\qquad p\in\mathbb{Z}, \qquad (1)
$$
其中 $H^{n-p}(M)^*$ 表示 $H^{n-p}(M)$ 上线性形式构成的对偶向量空间。

下面给出的证明基于对 $M$ 的一个开覆盖作归纳。因此我们需要把 (1) 推广到**不必紧致**的定向流形。我们将证明的一般陈述是
$$
H^p(M)\cong H^{n-p}_c(M)^*,\qquad p\in\mathbb{Z}, \qquad (2)
$$
其中下标 $c$ 指**紧支集**（compact support）的 de Rham 上同调。

> **【直观】两条式子的区别只在「谁紧」。** 在 (1) 里两边都是普通上同调；在 (2) 里右边的次数被「搬到」紧支集那一侧。为什么不能只用 (1)？因为 (1) 的证明要用开覆盖归纳，而开覆盖里的每一块（例如 $\mathbb{R}^n$ 的一块）都**不紧**，此时 $H^{n-p}$ 与 $H^{n-p}_c$ 差别巨大：以 $\mathbb{R}^n$ 为例，
> $$
> H^q(\mathbb{R}^n)=\begin{cases}\mathbb{R}, & q=0,\\ 0,& q>0,\end{cases}
> \qquad
> H^q_c(\mathbb{R}^n)=\begin{cases}\mathbb{R}, & q=n,\\ 0,& q<n.\end{cases}
> $$
> 看：**普通上同调只在底部（$q=0$）非零，紧支集上同调只在顶部（$q=n$）非零**——两者恰好「上下颠倒」。这正是对偶的样子：$H^p(\mathbb{R}^n)\cong H^{n-p}_c(\mathbb{R}^n)^*$ 对 $p=0$ 给出 $\mathbb{R}\cong\mathbb{R}^*$，对 $p>0$ 给出 $0\cong0$。若硬用 (1)，就会得到 $\mathbb{R}\cong0$ 的谬论。

### 13.1.2 紧支集上同调的定义

对光滑流形 $M$，令 $\Omega^*_c(M)$ 是 de Rham 复形中由**紧支集**微分形式构成的子复形，即它在 $p$ 次的分量是紧支集 $p$ 形式构成的向量空间 $\Omega^p_c(M)$。$(\Omega^*_c(M),\mathrm{d})$ 的上同调群记作 $H^*_c(M)$，即
$$
H^p_c(M)=\frac{\operatorname{Ker}\bigl(\mathrm{d}:\Omega^p_c(M)\to\Omega^{p+1}_c(M)\bigr)}{\operatorname{Im}\bigl(\mathrm{d}:\Omega^{p-1}_c(M)\to\Omega^p_c(M)\bigr)} .
$$

> **【译注】** 原文此式印作
> $$
> H^p_c(M)=\frac{\operatorname{Ker}(\mathrm{d}:\Omega_c(M)\to\Omega^{p+1}(M))}{\operatorname{Im}(\mathrm{d}:\Omega^{p-1}_c(M)\to\Omega^p_c(M))},
> $$
> 分子里的 $\Omega_c(M)$ 应为 $\Omega^p_c(M)$，目标 $\Omega^{p+1}(M)$ 应为 $\Omega^{p+1}_c(M)$。这不是无关紧要的下标问题：$H^p_c$ 之所以是一个**复形**的上同调，恰恰因为 $\mathrm{d}$ 把紧支集形式送到紧支集形式（支集只会变小），从而 $\mathrm{d}^2=0$ 在这个子复形内成立。

当 $M$ 紧致时 $\Omega^*_c(M)=\Omega^*(M)$，于是此时 $H^*_c(M)=H^*(M)$。

> **【为什么】为什么必须引入 $c$？三个层次的理由。**
>
> **一、积分只在紧支集上无条件收敛。** 第 10 章定义 $\int_M\omega$ 时，若 $M$ 非紧而 $\omega$ 的支集不紧，积分可能发散（例如 $\mathbb{R}$ 上的 $\mathrm{d}x$）。第 10 章的斯托克斯定理（定理 10.8）也要求形式紧支集或流形紧致，否则边界项根本无从谈起。既然本章的配对是
> $$
> ([\omega],[\eta])\longmapsto\int_M\omega\wedge\eta,
> $$
> 那么为了让这个数**对一切** $\eta$ 都有定义，最经济的办法是要求 $\eta$ 紧支集：$\omega\wedge\eta$ 的支集含于 $\operatorname{supp}\eta$，于是积分永远收敛。**这就是 $c$ 的全部来由——它是「让积分有意义」的最小代价。**
>
> **二、只有一边带 $c$，对偶才可能正确。** 由上面的 $\mathbb{R}^n$ 计算可见，普通上同调与紧支集上同调在非紧流形上「上下颠倒」；对偶必须把两者配对，才能两边都非平凡。若两边都用普通上同调（即式 (1)），非紧时立刻失败；若两边都用 $c$，则配对的两个形式都紧支集，$\omega\wedge\eta$ 当然紧支集，但**配对会退化**（因为 $H^p_c$ 与 $H^{n-p}_c$ 通常不能「互补地探测对方」）。第 10 章定理 10.13 给的 $\int_M:H^n_c(M)\xrightarrow{\ \cong\ }\mathbb{R}$ 正是「顶部只有 $c$ 版非零」的精确表述。
>
> **三、$c$ 版上同调才是「对偶于闭链」的那一边。** 几何上，$H^p$ 由**闭 $p$ 维子流形**（闭链）生成，$H^{n-p}_c$ 由**紧支集形式**生成，而紧支集形式正是「有界区域上的测试对象」。两者配对，就是「用一个有界探针去测一个闭链」。这个图像在 13.4 节会展开成相交数。

> **【常见困惑】三个读者一定会问的问题。**
>
> **问一：为什么用「紧支集」而不是「衰减得快」或「$L^2$」？** 因为本章的配对要的是**代数上的干净**：$\int_M\omega\wedge\eta$ 要在**一切**闭形式上都有定义、且只依赖上同调类，这就需要「支集紧」这种**拓扑条件**（在紧集外严格为零），而不是「衰减速度」这种**度量条件**。衰减条件依赖度量，换一个微分同胚就变了；紧支集只依赖拓扑，故与流形结构相容。**这也是为什么 $\Omega^*_c$ 是一个复形（$\mathrm{d}$ 保持紧支集），而「衰减形式」一般不是。**
>
> **问二：为什么不让两边都紧支集？** 那样配对 $H^p_c\times H^{n-p}_c\to\mathbb{R}$ 会退化。直观理由：两个都「只活在有界区域」的对象，无法探测对方在无穷远处的行为；而普通上同调的类（如 $\mathbb{R}^2\setminus\{0\}$ 上的 $\mathrm{d}\theta$）恰恰「活到无穷远」，需要紧支集的探针去截它。**一边有界、一边无界，才能互相看见。**
>
> **问三：$H^p_c$ 与 $H^p$ 到底差在「对象」还是「等价关系」？** 两者都从形式出发，差别有两层：对象层（只取紧支集形式）与等价关系层（恰当要求原形式也紧支集）。第二层常被忽略，却是 $H^1_c(\mathbb{R})=\mathbb{R}$ 的全部来源（见【易错点】一）。**做题时两层都要检查。**

> **【例子】先把最小的几个算出来。**
> - $M=\mathbb{R}^n$：连通非紧，故 $H^0_c=0$（注 13.1(i)）；而 $H^n_c(\mathbb{R}^n)=\mathbb{R}$，由 $f(x)\,\mathrm{d}x_1\wedge\cdots\wedge\mathrm{d}x_n$（$f$ 紧支集、$\int f=1$）代表。
> - $M=S^n$（紧）：$H^q_c=H^q$，即 $q=0,n$ 时 $\mathbb{R}$，其余 $0$。
> - $M=S^1\times\mathbb{R}$（圆柱面，非紧）：$H^0_c=0$，$H^1_c=\mathbb{R}$，$H^2_c=\mathbb{R}$。$H^1_c$ 的生成元可以取成 $\chi(t)\,\mathrm{d}t$（$\chi$ 紧支集、$\int\chi\neq0$！）——注意它是**闭的**（$\mathbb{R}$ 上任何 $1$ 形式都闭）、紧支集，又**不是** $\mathrm{d}f$（$f$ 紧支集），因为若 $\chi(t)\mathrm{d}t=\mathrm{d}f$ 且 $f$ 紧支集，则 $\int\chi\,\mathrm{d}t=\int\mathrm{d}f=0$，矛盾。这个例子说明：**「恰当」在 $\Omega_c$ 里比在 $\Omega$ 里严格得多**（见下面【易错点】）。
> - $M=\mathbb{R}^2\setminus\{0\}$（非紧）：$H^0=\mathbb{R}$，$H^1=\mathbb{R}$，$H^2=0$；由对偶 (2) 得 $H^0_c=0$，$H^1_c=\mathbb{R}$，$H^2_c=\mathbb{R}$。13.4 节会把这四个群与「洞、圈、截口」对上号。

### 13.1.3 真映射与函子性

向量空间 $H^*_c(M)$ 一般**不是**全体光滑映射范畴上的（反变）函子。但是，若 $\varphi:M\to N$ 是**真映射**（proper），即只要 $K$ 紧则 $\varphi^{-1}(K)$ 紧，那么当 $\omega$ 有紧支集时，拉回形式 $\varphi^*(\omega)$ 也有紧支集。事实上
$$
\operatorname{supp}_M\varphi^*(\omega)\subseteq\varphi^{-1}\bigl(\operatorname{supp}_N\omega\bigr).
$$
于是 $\varphi^*$ 成为从 $\Omega^*_c(N)$ 到 $\Omega^*_c(M)$ 的链映射。因此由引理 4.3，有诱导映射
$$
H^p_c(\varphi):H^p_c(N)\to H^p_c(M),
$$
并且 $H^p_c(-)$ 成为光滑流形与光滑真映射范畴上的反变函子。微分同胚是真映射，所以 $M$ 与 $N$ 微分同胚时 $H^p_c(M)\cong H^p_c(N)$。

> **【为什么】为什么偏偏是「真映射」？** 因为函子性要求「拉回后仍有紧支集」，而 $\operatorname{supp}\varphi^*\omega\subseteq\varphi^{-1}(\operatorname{supp}\omega)$：只要 $\varphi^{-1}$ 把紧集拉回紧集，这一步就成立。反过来，若 $\varphi$ 不真，就存在紧集 $K$ 使 $\varphi^{-1}(K)$ 不紧，取 $\omega$ 支集在 $K$ 内、在每点非零，则 $\varphi^*\omega$ 的支集不紧，$H^*_c$ 上的诱导映射无从定义（拉回甚至不是 $\Omega_c$ 之间的映射）。
>
> 注意这个条件在普通上同调里是不需要的：$\varphi^*\omega$ 总有定义，支集大小无所谓。**所以「$c$ 版」比「普通版」对映射更挑剔**——这是用 $c$ 换来的代价。真映射的例子：闭嵌入（紧集的原像是闭子集且含于紧集）、覆盖映射（离散纤维）、微分同胚、以及投影 $M\times K\to M$（$K$ 紧）。

> **【推导】$\operatorname{supp}\varphi^*\omega\subseteq\varphi^{-1}(\operatorname{supp}\omega)$ 的验证。** 设 $x\notin\varphi^{-1}(\operatorname{supp}\omega)$，即 $\varphi(x)\notin\operatorname{supp}\omega$。因 $\operatorname{supp}\omega$ 闭，存在 $\varphi(x)$ 的开邻域 $V$ 使 $\omega|_V=0$。由 $\varphi$ 连续，$\varphi^{-1}(V)$ 是 $x$ 的开邻域，而 $\omega$ 在 $V$ 上为零 $\Rightarrow\varphi^*\omega$ 在 $\varphi^{-1}(V)$ 上为零 $\Rightarrow x\notin\operatorname{supp}\varphi^*\omega$。故补集开，包含关系成立。✓ 右端 $\varphi^{-1}(\operatorname{supp}\omega)$ 是闭集（$\varphi$ 连续），所以只要它紧（这正是 $\varphi$ 真的用处），$\varphi^*\omega$ 就紧支集。✓

**注 13.1**
(i) 向量空间 $H^0_c(M)$ 由**紧支集的局部常值函数** $f:M\to\mathbb{R}$ 组成。这样的 $f$ 在 $M$ 的每个非紧连通分支上必恒为零。特别地，对非紧连通流形 $H^0_c(M)=0$。相比之下，对这种流形 $H^0(M)=\mathbb{R}$。
(ii) 若 $M^n$ 连通、定向、$n$ 维，则由定理 10.13 有同构
$$
\int_M:H^n_c(M)\xrightarrow{\ \cong\ }\mathbb{R},
$$
而由 (i) 与 (2) 可知：$M$ 非紧时 $H^n(M)=0$。

> **【推导】注 13.1 的两句话各补一步。**
>
> **(i) 前半**：$H^0_c(M)=\operatorname{Ker}(\mathrm{d}:\Omega^0_c\to\Omega^1_c)$。$\mathrm{d}f=0$ 当且仅当 $f$ 在每个连通分支上为常数（这是第 1 章定理 1.5 的内容：局部常值 $\Leftrightarrow$ 在连通分支上常值）。若 $f$ 的支集紧，而某个连通分支 $C$ 非紧，则 $f|_C\equiv c$；若 $c\neq0$，则 $\operatorname{supp}f\supseteq C$ 不紧（$C$ 非紧且闭于 $M$，其闭包是自身），与紧支集矛盾。故 $c=0$。✓
>
> **(i) 后半**：若 $M$ 连通非紧，则只有一个分支，由上一句 $H^0_c(M)=0$；而 $H^0(M)=\mathbb{R}$ 由「连通 $\Rightarrow$ 局部常值函数只有常数」给出（定理 1.5）。✓ **这一对反差是全书最经济的一处「$c$ 与非 $c$ 不同」的例证。**
>
> **(ii)**：$\int_M:H^n_c(M)\to\mathbb{R}$ 是同构（定理 10.13，证明用单位分解把形式搬到一张卡上，再用 $\mathbb{R}^n$ 上的普通积分；定向保证换卡时不变号）。另一半：把 (2) 用于 $p=n$，得 $H^n(M)\cong H^0_c(M)^*=0$（$M$ 非紧连通时由 (i)）。✓ **注意这条结论的几何含义：非紧流形没有「顶维的普通上同调」，因为顶维的洞只能被紧支集形式看见**（例如 $\mathbb{R}^2\setminus\{0\}$ 的「面积」是一个紧支集 $2$ 形式给出的，而不是某个整体 $2$ 形式给出的——后者在无穷远处未必可积）。

> **【易错点】$c$ 版最容易错的三处。**
>
> 一、**「恰当」的含义变了。** 在 $\Omega^*_c$ 里，$[\eta]=0$ 要求存在**紧支集**原形式。一个闭的紧支集形式完全可能在普通意义下恰当（$\eta=\mathrm{d}f$）却在 $H^*_c$ 中非零，因为**唯一可能的 $f$ 都不紧支集**。典型例子：$\mathbb{R}$ 上的 $\eta=\chi(x)\mathrm{d}x$（$\chi$ 紧支集、$\int\chi=1$），它的原函数是 $\int_{-\infty}^x\chi$，在 $+\infty$ 处趋于 $1$，不可能紧支集；于是 $[\eta]\neq0\in H^1_c(\mathbb{R})=\mathbb{R}$。**这正是 $H^1_c(\mathbb{R})=\mathbb{R}$ 的全部内容。**
> 二、**「两端」现象。** 非紧流形的「无穷远」可能有多个端（ends）。在 $M=\mathbb{R}^2\setminus\{0\}$ 上，去掉一个紧集后剩下两个端（一个朝着 $0$，一个朝着无穷远），于是 $\mathrm{d}f$ 的两个端可以取不同的常数值，$f$ 不紧支集——这就是 $H^1_c(\mathbb{R}^2\setminus\{0\})=\mathbb{R}$ 的几何来源（13.4 节详述）。**判断 $H^p_c$ 时，先数端。**
> 三、**$H^*_c$ 不是全体光滑映射的函子。** 只有真映射才诱导拉回；一般映射 $f:M\to N$ 的 $\varphi^*\omega$ 可能失去紧支集。做题时若见到「$H^*_c$ 的函子性」，先确认映射是否真。

> **【补充】超出原书范围：用「端」来数 $H^1_c$。** 非紧流形「无穷远处」的形状由**端**（ends）刻画：去掉一个紧集后剩下的连通分支数，取上确界。$\mathbb{R}^n$ 有 $1$ 个端；$S^1\times\mathbb{R}$（圆柱）有 $2$ 个端；$\mathbb{R}^2\setminus\{0\}$ 也有 $2$ 个端（一个朝 $0$，一个朝无穷远）——这解释了为什么它的 $H^1_c=\mathbb{R}$：**两个端之间可以架一座「紧支集的桥」，而桥的对偶类正是那个非零的 $H^1_c$ 类。** 粗略的经验公式是「$H^1_c$ 的维数 $\ge$ 端数 $-1$」，等式在很多情形下成立（例如 $\mathbb{R}^n$ 的端数为 $1$，$H^1_c=0$；$k$ 个点的补集端数为 $k$，$H^1_c=\mathbb{R}^{k-1}$）。**做题时先数端，是判断 $H^*_c$ 的最快启发式。**
>
> **【与后文】** 紧支集上同调在第 13 章之后还会出现两次：第 14 章用它把 $\mathbb{CP}^n$ 的对偶配对写成 $\mathbb{R}[x]/(x^{n+1})$ 上的「系数读取」；第 21 章的托姆同构 $H^p(M)\cong H^{p+k}_c(E)$（$E$ 是秩 $k$ 向量丛）本质上是「沿纤维的紧支集积分」，与本章的 $\int_M:H^n_c\to\mathbb{R}$ 是同一个操作的高维版本。第 10 章定理 10.13 则是本章的「$p=n$ 情形」，务必回看。

## 13.2 紧支集上同调的三大工具：引理 13.2、迈耶–菲托里斯、直像

本章的证明策略是「局部验证 + 全局拼装」，因此需要三件工具：$\mathbb{R}^n$ 的计算（引理 13.2）、把两块拼成一块的长正合序列（定理 13.3）、以及把开子集的上同调送进大空间的手段（直像同态）。三件都在本节。

**引理 13.2**
$$
H^q_c(\mathbb{R}^n)=\begin{cases}\mathbb{R}, & q=n,\\ 0, & q\neq n.\end{cases}
$$

*证明.* 上面的注记已给出 $q=0$ 与 $q=n$ 的结果（$q=0$：$\mathbb{R}^n$ 连通非紧，由注 13.1(i) 得 $0$；$q=n$：由注 13.1(ii) 得 $\mathbb{R}$），故可设 $0<q<n$。我们把 $\mathbb{R}^n$ 与 $S^n\setminus\{p_0\}$ 等同（例如用立体投影），于是只需证明
$$
H^q_c\bigl(S^n\setminus\{p_0\}\bigr)=0 .
$$
现在链复形 $\Omega^*_c(S^n\setminus\{p_0\})$ 是 $\Omega^*_c(S^n)$ 中由「在 $p_0$ 的某邻域内为零」的微分形式构成的子复形。

设 $\omega\in\Omega^q_c(S^n\setminus\{p_0\})$ 是闭形式。由 $H^q(S^n)=0$（例 9.29），$\omega$ 在 $\Omega^*(S^n)$ 中恰当，故存在 $\tau\in\Omega^{q-1}(S^n)$ 使 $\mathrm{d}\tau=\omega$。我们要证明 $\tau$ 可以取成在 $p_0$ 的某邻域内为零。设 $W$ 是 $\{p_0\}$ 的开邻域，微分同胚于 $\mathbb{R}^n$，且 $\omega|_W=0$。

若 $q=1$，则 $\tau$ 是 $S^n$ 上的函数，在 $W$ 上是常数，记 $\tau|_W=a$。于是 $\kappa=\tau-a\in\Omega^0_c(S^n\setminus\{p_0\})$ 且 $\mathrm{d}\kappa=\omega$。

若 $2\le q<n$，则利用 $H^{q-1}(W)\cong H^{q-1}(\mathbb{R}^n)=0$ 以及 $\tau|_W$ 是闭形式，可找到 $\sigma\in\Omega^{q-2}(W)$ 使 $\mathrm{d}\sigma=\tau|_W$。现在取光滑函数 $\varphi:S^n\to[0,1]$，使 $\operatorname{supp}(\varphi)\subset W$ 且在 $\{p_0\}$ 的一个更小的开邻域 $U\subset W$ 上取值为 $1$。$W$ 上的形式 $\varphi\sigma$ 可以延拓到整个 $S^n$：在 $S^n-W$ 上赋值为零。把延拓后的形式记作 $\tilde\sigma$，并令 $\kappa=\tau-\mathrm{d}\tilde\sigma$。则 $\kappa|_U=0$ 且 $\mathrm{d}\kappa=\mathrm{d}\tau-\mathrm{d}\mathrm{d}\tilde\sigma=\omega$。$\square$

> **【译注】** 原文（原书第 126 页）此处有三处排印错误：
> ①「so there is a $\tau\in\Omega^{q-1}(S^n)$ with $\mathrm{d}r=\omega$」中的 $\mathrm{d}r$ 应为 $\mathrm{d}\tau$；
> ②末句「$\mathrm{d}\kappa=\mathrm{d}\tau+\mathrm{d}\mathrm{d}\tilde\sigma=\omega$」中的加号应为减号（$\kappa=\tau-\mathrm{d}\tilde\sigma$，故 $\mathrm{d}\kappa=\mathrm{d}\tau-\mathrm{d}^2\tilde\sigma$；当然 $\mathrm{d}^2=0$，数值上无差别，但符号必须与 $\kappa$ 的定义一致）；
> ③「the form $\varphi\sigma$ on $W$」中的 $\varphi$ 在原文里印成了 $\phi$ 与 $\varphi$ 两种字形，本译本统一为 $\varphi$。

> **【为什么】引理 13.2 为什么是整章的支点？** 因为庞加莱对偶要在**任意**流形上成立，而证明的第一块砖必须是「某个具体空间算得出来」。$\mathbb{R}^n$ 就是那个空间：它的普通上同调是「底部一个 $\mathbb{R}$」，紧支集上同调是「顶部一个 $\mathbb{R}$」，两者恰好互为对偶。全部归纳（定理 13.9）就是把这个「底部与顶部」的模式沿着开覆盖传染出去。
>
> 引理的内容还可以这样读：$\mathbb{R}^n$ 的**普通**上同调测不到任何「顶维的洞」（$H^n(\mathbb{R}^n)=0$，因为 $\mathbb{R}^n$ 没有紧的 $n$ 维闭链），而**紧支集**上同调测得到（$H^n_c(\mathbb{R}^n)=\mathbb{R}$，由「体积」$\int$ 探测）。**测得到与测不到，取决于你的探针是否有界。** 这就是 13.1 节【为什么】第三条的图像。

> **【推导】引理 13.2 的证明逐步拆开——尤其是「为什么 $\kappa$ 有紧支集」。** 原文这段证明很紧凑，而它的每个细节都对应一个容易含糊的地方。
>
> **第一步：为什么可以换成 $S^n\setminus\{p_0\}$。** 立体投影给出微分同胚 $\mathbb{R}^n\cong S^n\setminus\{p_0\}$。微分同胚是真映射（紧集的原像是紧集），故由 13.1.3 的函子性，$H^q_c(\mathbb{R}^n)\cong H^q_c(S^n\setminus\{p_0\})$。**这一步的作用是把「非紧的 $\mathbb{R}^n$」换成「紧流形挖掉一点」，于是可以借 $S^n$ 的紧性做全局论证**（$S^n$ 上的形式自动紧支集，$\Omega^*_c(S^n)=\Omega^*(S^n)$）。
>
> **第二步：为什么 $\omega$ 在 $S^n$ 上恰当。** $\omega$ 是 $S^n\setminus\{p_0\}$ 上的紧支集形式，把它在 $p_0$ 附近补零，就得到 $S^n$ 上的形式（仍记作 $\omega$），它闭（$p_0$ 附近为零，其余处闭）。$0<q<n$ 时 $H^q(S^n)=0$，故存在**整体**的 $\tau$ 使 $\mathrm{d}\tau=\omega$。麻烦在于：这个 $\tau$ 在 $p_0$ 附近不必为零，所以不能直接当作 $\Omega^{q-1}_c(S^n\setminus\{p_0\})$ 的元素。**整个证明就是「修正 $\tau$ 使其在 $p_0$ 附近消失」的过程。**
>
> **第三步：$q=1$。** $\tau$ 是函数，$\mathrm{d}\tau=\omega$ 在 $W$ 上为零，故 $\tau|_W$ 局部常值；$W$ 微分同胚于 $\mathbb{R}^n$ 故连通，于是 $\tau|_W\equiv a$。减去常数 $a$：$\kappa=\tau-a$ 满足 $\mathrm{d}\kappa=\omega$ 且在 $W$ 上为零，故 $\operatorname{supp}\kappa\subseteq S^n\setminus W$，这是紧集（闭子集 $S^n$ 紧）。✓
>
> **第四步：$2\le q<n$。** 此时 $\tau|_W$ 闭（$\mathrm{d}\tau|_W=\omega|_W=0$），而 $H^{q-1}(W)=H^{q-1}(\mathbb{R}^n)=0$（因 $0<q-1<n$），故 $\tau|_W=\mathrm{d}\sigma$ 对某 $\sigma\in\Omega^{q-2}(W)$。取 $\varphi$ 在 $U$（$p_0$ 的较小邻域）上为 $1$、支集在 $W$ 内，令 $\tilde\sigma=\varphi\sigma$（在 $S^n-W$ 上补零）——**这是关键的一步：乘 $\varphi$ 把 $\sigma$ 变成整体定义的紧支集形式，而 $\varphi$ 在 $U$ 上为 $1$ 保证在 $p_0$ 附近「不改变 $\sigma$」**。
> 于是 $\kappa=\tau-\mathrm{d}\tilde\sigma$ 满足：在 $U$ 上 $\tilde\sigma=\sigma$，故 $\mathrm{d}\tilde\sigma=\mathrm{d}\sigma=\tau$，于是 $\kappa|_U=0$；而 $\mathrm{d}\kappa=\mathrm{d}\tau-\mathrm{d}^2\tilde\sigma=\omega$。$\operatorname{supp}\kappa\subseteq S^n\setminus U$ 紧 ✓，故 $\kappa\in\Omega^{q-1}_c(S^n\setminus\{p_0\})$ 且 $\mathrm{d}\kappa=\omega$，即 $[\omega]=0$。✓
>
> **为什么不能直接把 $\tau$ 截断？** 因为 $\mathrm{d}(\varphi\tau)=\mathrm{d}\varphi\wedge\tau+\varphi\mathrm{d}\tau$；右端第二项是 $\varphi\omega=\omega$（在 $W$ 外 $\omega$ 未必为零），第一项多出一个 $\mathrm{d}\varphi\wedge\tau$。**截断 $\tau$ 会改变它的微分**，而截断 $\sigma$（$\sigma$ 是 $\tau$ 的「原形式」）则不改变：$\mathrm{d}\tilde\sigma=\varphi\,\mathrm{d}\sigma+\mathrm{d}\varphi\wedge\sigma$，但我们要的只是 $\mathrm{d}\tilde\sigma|_U=\mathrm{d}\sigma|_U=\tau|_U$，在 $U$ 上 $\varphi\equiv1$、$\mathrm{d}\varphi\equiv0$，所以没问题。**这就是为什么证明要「先解出 $\sigma$ 再截断」，而不是「截断 $\tau$」。**

> **【易错点】** 引理 13.2 的证明里有两个高发错误。
>
> 一、**把 $H^q(S^n)=0$ 用错范围**。它只在 $0<q<n$ 时成立；$q=0,n$ 时 $H^q(S^n)=\mathbb{R}$。原文开头正因此把这两种情形单独处理。若你在 $q=n$ 时也写「$\omega$ 恰当」，就会得到 $H^n_c(\mathbb{R}^n)=0$ 的荒谬结论。
> 二、**忘记 $\mathrm{d}\sigma=\tau|_W$ 中的 $\sigma$ 只在 $W$ 上有定义**。$\sigma$ 不是整体形式，$\tilde\sigma$ 才是；写证明时必须区分这两者，否则「$\kappa=\tau-\mathrm{d}\sigma$」这句话没有意义（$\sigma$ 在 $W$ 外无定义）。

### 13.2.1 直像同态

设 $V\subset U$ 是光滑流形 $M$ 的开子集，$i:V\to U$ 是包含映射。存在诱导链映射
$$
i_*:\Omega^*_c(V)\to\Omega^*_c(U),
$$
定义为
$$
i_*(\omega)|_V=\omega,\qquad i_*(\omega)|_{U-\operatorname{supp}(\omega)}=0,
$$
其中 $\omega\in\Omega^p_c(V)$。于是得到线性映射
$$
i_*:H^p_c(V)\to H^p_c(U), \qquad (3)
$$
称为**正像同态**（direct image homomorphism，或**前推**）。给定第二个包含 $j:W\to V$，有 $(i\circ j)_*(\omega)=i_*\circ j_*(\omega)$，于是 $(H^p_c(-),i_*)$ 成为「给定流形的开子集与包含映射」范畴上的**共变**函子。

> **【为什么】为什么 $c$ 版有「前推」，而普通上同调只有「拉回」？** 因为紧支集形式可以**补零延拓**：$V$ 上的形式支集紧，把它在 $U\setminus V$ 上补零，就得到 $U$ 上的紧支集形式。普通形式上没有这个操作（补零会破坏光滑性，除非形式在边界附近已经为零——而紧支集恰好保证「在 $V$ 的边界附近为零」）。
>
> 于是出现一个漂亮的对称：
>
> - **普通上同调是反变的**：限制映射 $H^p(U)\to H^p(V)$，方向「从大到小」；
> - **紧支集上同调是共变的**：补零延拓 $H^p_c(V)\to H^p_c(U)$，方向「从小到大」。
>
会在 13.3 节的交换图表里扮演主角：引理 13.6 说对偶 $D^p$ 把「限制」变成「前推的对偶」，也就是说，**对偶把这两种方向恰好调换**。这正是「对偶」一词的精确含义。

> **【推导】$i_*$ 是链映射：$\mathrm{d}\,i_*\omega=i_*\,\mathrm{d}\omega$。** 分两片验证。在 $V$ 上：两边都是 $\mathrm{d}\omega$。在 $U\setminus\operatorname{supp}\omega$ 上：左边 $\mathrm{d}(0)=0$，右边 $i_*(\mathrm{d}\omega)$ 的支集含于 $\operatorname{supp}\mathrm{d}\omega\subseteq\operatorname{supp}\omega$，故在 $U\setminus\operatorname{supp}\omega$ 上也为零 ✓。中间地带？没有中间地带：$i_*\omega$ 的定义只涉及两片 $V$ 与 $U\setminus\operatorname{supp}\omega$，它们的并是 $U$（因为 $\operatorname{supp}\omega\subseteq V$），且两片都是开集，在交叠 $V\setminus\operatorname{supp}\omega$ 上两边的定义一致（都是 $0$）。光滑性由「两片开集上的光滑定义在交叠处一致」保证（与第 8 章引理 8.12 的论证同型）。✓

### 13.2.2 紧支集上同调的迈耶–菲托里斯序列

对这个函子也有迈耶–菲托里斯定理。事实上，若 $U_1$、$U_2$ 是 $M$ 的开子集，并集为 $U$，而 $i_\nu:U_\nu\to U$、$j_\nu:U_1\cap U_2\to U_\nu$ 是包含映射，则序列
$$
0\to\Omega^p_c(U_1\cap U_2)\xrightarrow{J_q}\Omega^p_c(U_1)\oplus\Omega^p_c(U_2)\xrightarrow{I_q}\Omega^p_c(U)\to0 \qquad (4)
$$
正合，其中
$$
I_q(\omega_1,\omega_2)=i_{1*}(\omega_1)+i_{2*}(\omega_2),\qquad J_q(\omega)=\bigl(j_{1*}(\omega),-j_{2*}(\omega)\bigr).
$$
正合性的验证留给读者，只需说明：$I_q$ 的满射性用到 $U$ 上从属于覆盖 $\{U_\nu\}$ 的光滑单位分解；参见定理 5.1。

**定理 13.3（迈耶–菲托里斯）**　在上述记号下，有正合序列
$$
\cdots\to H^q_c(U_1\cap U_2)\xrightarrow{J_*}H^q_c(U_1)\oplus H^q_c(U_2)\xrightarrow{I_*}H^q_c(U)\xrightarrow{\partial_*}H^{q+1}_c(U_1\cap U_2)\to\cdots
$$

*证明.* 这是把定理 4.9 应用于 (4)。$\square$

把定理 13.3 与定理 5.2 对照，读者会注意到：**所有箭头的方向都反过来了**。

> **【例子】用两个 MV 序列算圆柱面 $S^1\times\mathbb{R}$，并当场验证对偶。** 这个例子把 13.2 节的两件工具（普通 MV 与紧支集 MV）并排使用一遍，也把 13.1 节的「端」落实成数字。
>
> 取 $M=S^1\times\mathbb{R}$，$U_1=(S^1\setminus\{p\})\times\mathbb{R}\cong\mathbb{R}^2$、$U_2=(S^1\setminus\{q\})\times\mathbb{R}\cong\mathbb{R}^2$，则 $U_1\cap U_2=(S^1\setminus\{p,q\})\times\mathbb{R}$ 是**两块**，每块 $\cong\mathbb{R}^2$。
>
> **紧支集侧**（定理 13.3）：由引理 13.2，$H^q_c(U_\nu)$ 只在 $q=2$ 时为 $\mathbb{R}$；$H^q_c(U_1\cap U_2)$ 只在 $q=2$ 时为 $\mathbb{R}^2$。长正合序列在 $q=1,2$ 处给出
> $$
> 0=H^1_c(U_1\cap U_2)\to H^1_c(U_1)\oplus H^1_c(U_2)=0\to H^1_c(M)\xrightarrow{\partial_*}H^2_c(U_1\cap U_2)=\mathbb{R}^2\xrightarrow{J_*}H^2_c(U_1)\oplus H^2_c(U_2)=\mathbb{R}^2\to H^2_c(M)\to0 .
> $$
> 其中 $J_*(\alpha,\beta)=(\alpha+\beta,-(\alpha+\beta))$（两块都同时含于 $U_1$ 与 $U_2$，故前推就是相加）。于是 $\operatorname{rank}J_*=1$，得
> $$
> H^1_c(M)\cong\ker J_*=\mathbb{R},\qquad H^2_c(M)\cong\mathbb{R}^2/\operatorname{im}J_*=\mathbb{R}.
> $$
> **普通侧**（定理 5.2）：$H^0(U_\nu)=\mathbb{R}$、$H^0(U_1\cap U_2)=\mathbb{R}^2$、$H^1(U_\nu)=0$。序列在 $q=0,1$ 处给出
> $$
> 0\to H^0(M)=\mathbb{R}\to H^0(U_1)\oplus H^0(U_2)=\mathbb{R}^2\xrightarrow{(i_1^*-i_2^*)}H^0(U_1\cap U_2)=\mathbb{R}^2\xrightarrow{\partial^*}H^1(M)\to H^1(U_1)\oplus H^1(U_2)=0,
> $$
> 而 $i_1^*-i_2^*$ 把 $(a,b)$ 送到两个分量都等于 $a-b$ 的常值对，像是对角线 $\{(c,c)\}$（$1$ 维），故 $H^1(M)\cong\mathbb{R}^2/\{(c,c)\}\cong\mathbb{R}$ ✓（与「圆柱 $\simeq S^1$」一致）。
>
> **验证对偶**：$H^0=\mathbb{R}\cong H^2_c{}^*=\mathbb{R}^*$ ✓；$H^1=\mathbb{R}\cong H^1_c{}^*=\mathbb{R}^*$ ✓；$H^2=0\cong H^0_c{}^*=0$ ✓。**三项全对，且注意 $H^0_c=0$ 正是「$M$ 连通非紧」（注 13.1(i)）。**
>
> 最后把 $H^1_c$ 的生成元写出来：$\chi(t)\,\mathrm{d}t$（$\chi$ 紧支集、$\int\chi=1$）。它是闭的、紧支集的，且**不是** $\mathrm{d}f$（$f$ 紧支集），因为 $\int\chi\,\mathrm{d}t=1\neq0$。**几何上它是「横切圆柱的一条紧支集截线」，而对偶的 $H^1$ 生成元是「绕圆柱一圈的闭曲线」——两者相交数 $1$。** 这正是 13.4 节的图像在非紧情形下的第一次完整实现。

为后面使用方便，我们把定义 4.5 明确写出来。$\partial_*[\omega]\in H^{q+1}_c(U_1\cap U_2)$ 的定义如下：把 $\omega$ 写成 $\omega=\omega_1+\omega_2$，其中 $\omega_\nu\in\Omega^q_c(U)$ 且 $\operatorname{supp}_U(\omega_\nu)\subset U_\nu$。则 $\mathrm{d}\omega_1$ 与 $-\mathrm{d}\omega_2$ 在 $U_1\cap U_2$ 上一致，其共同值
$$
\tau=\mathrm{d}\omega_1|_{U_1\cap U_2}=-\mathrm{d}\omega_2|_{U_1\cap U_2}
$$
是 $\Omega^{q+1}_c(U_1\cap U_2)$ 中的闭形式，代表 $\partial_*[\omega]$。

> **【推导】(4) 的正合性，逐段证明。** 原文说「留给读者」，但这里每一段都用到一个不同的想法，值得写全。
>
> **一、$J_q$ 单射。** 若 $J_q(\omega)=0$，则 $j_{1*}\omega=0$，而 $j_{1*}$ 是补零延拓（在 $U_1\cap U_2$ 上限制为 $\omega$），故 $\omega=0$。✓
>
> **二、$\operatorname{Im}J_q\subseteq\operatorname{Ker}I_q$。** 对 $\omega\in\Omega^p_c(U_1\cap U_2)$，
> $$
> I_qJ_q(\omega)=i_{1*}j_{1*}\omega-i_{2*}j_{2*}\omega .
> $$
> 但 $i_{1*}j_{1*}\omega$ 与 $i_{2*}j_{2*}\omega$ 都等于「$\omega$ 在 $U\setminus(U_1\cap U_2)$ 上补零」所得的同一个形式（先延拓到 $U_1$ 再延拓到 $U$，与先延拓到 $U_2$ 再延拓到 $U$，结果相同），故差为 $0$。✓
>
> **三、$\operatorname{Ker}I_q\subseteq\operatorname{Im}J_q$。** 设 $I_q(\omega_1,\omega_2)=0$，即 $i_{1*}\omega_1=-i_{2*}\omega_2$（$U$ 上的等式）。在 $U_1\setminus U_2$ 上，右端 $i_{2*}\omega_2=0$，故 $i_{1*}\omega_1=0$，即 $\omega_1|_{U_1\setminus U_2}=0$；同理 $\omega_2|_{U_2\setminus U_1}=0$。于是在 $U_1\cap U_2$ 上可定义 $\omega:=j_1^*\omega_1$，且 $j_1^*\omega_1=-j_2^*\omega_2$，故 $j_{1*}\omega=\omega_1$、$j_{2*}\omega=-\omega_2$，即 $J_q(\omega)=(\omega_1,\omega_2)$ ✓。
>
> **四、$I_q$ 满射。** 取 $U$ 上从属于 $\{U_1,U_2\}$ 的光滑单位分解 $\rho_1+\rho_2\equiv1$（$\operatorname{supp}\rho_\nu\subset U_\nu$，见定理 5.1）。给定 $\omega\in\Omega^p_c(U)$，令 $\omega_\nu=\rho_\nu\omega$。则 $\operatorname{supp}\omega_\nu\subseteq\operatorname{supp}\rho_\nu\cap\operatorname{supp}\omega$ 紧（闭子集 $\times$ 紧）且含于 $U_\nu$，故 $\omega_\nu\in\Omega^p_c(U_\nu)$；而
> $$
> I_q(\omega_1,\omega_2)=i_{1*}(\rho_1\omega)+i_{2*}(\rho_2\omega)=(\rho_1+\rho_2)\omega=\omega . \qquad\checkmark
> $$
> **注意满射性是这四条里唯一需要单位分解的**——也就是唯一用到「$U$ 是流形、可数第二可数」的地方。$\square$

> **【为什么】为什么 $c$ 版的 MV 序列「箭头全反」？** 因为 (4) 里的两个映射是**前推**（补零延拓），而普通 MV 序列（定理 5.2）里的两个映射是**限制**（拉回）。前推把「小集合」送到「大集合」，故序列写成
> $$
> 0\to\Omega^p(U_1\cap U_2)\to\Omega^p(U_1)\oplus\Omega^p(U_2)\to\Omega^p(U)\to0
> $$
> 时方向是「从小到大」；而普通版本的限制映射是「从大到小」，于是同一个短正合序列被写成
> $$
> 0\to\Omega^p(U)\to\Omega^p(U_1)\oplus\Omega^p(U_2)\to\Omega^p(U_1\cap U_2)\to0 .
> $$
> 两者的长正合序列因此方向相反。**记忆法：$c$ 版的连接同态 $\partial_*$ 升次（$q\to q+1$），普通版的 $\partial^*$ 也升次，但前者的「起点」是交集、后者是并集。** 引理 13.7 会精确说明这两个 $\partial$ 在对偶下如何对应（相差 $(-1)^{p+1}$）。

> **【推导】$\partial_*$ 的显式公式为什么良定义。** 给定闭的 $\omega\in\Omega^q_c(U)$，拆分 $\omega=\omega_1+\omega_2$（$\operatorname{supp}\omega_\nu\subset U_\nu$）一般不唯一。要证 $\tau=\mathrm{d}\omega_1|_{U_1\cap U_2}$ 的上同调类与拆分无关。
>
> **先验证 $\tau$ 确实是 $U_1\cap U_2$ 上的紧支集闭形式。** $0=\mathrm{d}\omega=\mathrm{d}\omega_1+\mathrm{d}\omega_2$；在 $U_1\cap U_2$ 上得 $\mathrm{d}\omega_1=-\mathrm{d}\omega_2$。在 $U_1\setminus U_2$ 上 $\omega_2\equiv0$（支集在 $U_2$），故 $\mathrm{d}\omega_1=\mathrm{d}\omega=0$ 那里；同理在 $U_2\setminus U_1$ 上 $\mathrm{d}\omega_2=0$。于是 $\mathrm{d}\omega_1$ 的支集含于 $U_1\cap U_2$，而且是紧的（含于 $\operatorname{supp}\omega_1$ 紧）✓。闭性显然（$\mathrm{d}\tau=\mathrm{d}^2\omega_1=0$）✓。
>
> **再验证与拆分无关。** 设 $\omega=\omega_1+\omega_2=\omega_1'+\omega_2'$ 是两种拆分，令 $\delta_\nu=\omega_\nu-\omega_\nu'\in\Omega^q_c(U_\nu)$。则 $\delta_1+\delta_2=0$ 于 $U$，故 $\delta_1=-\delta_2$ 于 $U$，且 $\delta_1$ 的支集含于 $U_1\cap U_2$（在 $U_1\setminus U_2$ 上 $\delta_1=-\delta_2=0$）。于是
> $$
> \tau-\tau'=\mathrm{d}\omega_1-\mathrm{d}\omega_1'=\mathrm{d}\delta_1=\mathrm{d}(j_{1*}\delta_1),
> $$
> 其中 $j_{1*}\delta_1\in\Omega^q_c(U_1\cap U_2)$（$\delta_1$ 已看成交集上的形式）。所以 $\tau-\tau'$ 在 $H^{q+1}_c(U_1\cap U_2)$ 中为零 ✓。**这就是「连接同态良定义」的标准论证：两种选择的差是一个恰当形式，其原形式仍是紧支集。**
>
> **最后验证 $\partial_*$ 与 $\mathrm{d}$ 交换（即 $\partial_*$ 确实是链映射诱导的）。** 由定理 4.9 的一般构造，$\partial_*[\omega]=[\tau]$ 的定义使得 $\partial_*\mathrm{d}=\mathrm{d}\partial_*$ 自动成立（两边都由同一个蛇引理的图表给出）。具体地，若 $\omega=\mathrm{d}\eta$，则取 $\eta=\eta_1+\eta_2$ 并令 $\omega_\nu=\mathrm{d}\eta_\nu$，此时 $\tau=\mathrm{d}^2\eta_1=0$，故 $\partial_*[\mathrm{d}\eta]=0$ ✓。这与「$\partial_*$ 是长正合序列的一部分」相容。

**命题 13.4**　设 $\{U_\alpha\mid\alpha\in A\}$ 是光滑流形 $M$ 中一族两两不交的开子集，并集为 $U$。则有同构
(i) $H^q(U)\to\prod_{\alpha\in A}H^q(U_\alpha)$，$[\omega]\mapsto[i_\alpha^*(\omega)]$；
(ii) $\bigoplus_{\alpha\in A}H^q_c(U_\alpha)\to H^q_c(U)$，$([\omega_\alpha])_{\alpha\in A}\mapsto\sum_\alpha i_{\alpha*}([\omega_\alpha])$，其中 $i_\alpha:U_\alpha\to U$ 表示包含映射。

*证明.* 有同构
$$
\Psi^q:\Omega^q(U)\to\prod_{\alpha\in A}\Omega^q(U_\alpha),\qquad \Psi^q(\omega)=\bigl(i_\alpha^*(\omega)\bigr)_{\alpha\in A},
$$
$$
\Phi^q:\Omega^q_c(U)\to\bigoplus_{\alpha\in A}\Omega^q_c(U_\alpha),\qquad \Phi^q\bigl((\omega_\alpha)_{\alpha\in A}\bigr)=\sum_{\alpha\in A}i_{\alpha*}(\omega_\alpha),
$$
它们给出链复形的同构——只要给 $\prod\Omega^*(U_\alpha)$ 配上微分 $\mathrm{d}((\tau_\alpha)_{\alpha\in A})=(\mathrm{d}\tau_\alpha)_{\alpha\in A}$，并把 $\bigoplus\Omega^*_c(U_\alpha)\subset\prod\Omega^*_c(U_\alpha)\subset\prod\Omega^*(U_\alpha)$ 看成子复形。$\square$

> **【推导】命题 13.4 的证明里两个容易漏的点。**
>
> **一、$\Psi^q$ 是双射。** 单射：若所有 $i_\alpha^*\omega=0$，则 $\omega$ 在每个 $U_\alpha$ 上为零，而 $\{U_\alpha\}$ 覆盖 $U$，故 $\omega=0$ ✓。满射：给定一族 $(\omega_\alpha)$，在 $U$ 上定义 $\omega|_{U_\alpha}=\omega_\alpha$；由于 $U_\alpha$ 两两不交且都是开集，$\omega$ 是 $U$ 上良定义的光滑形式 ✓。**「两两不交」这个假设正是为了让「逐块定义」自动光滑**（若两块相交，就必须验证在交叠处一致）。
>
> **二、$\Phi^q$ 的像确实在 $\bigoplus$ 里（即有限项非零）。** 给定 $\omega\in\Omega^q_c(U)$，因 $\operatorname{supp}\omega$ 紧而 $\{U_\alpha\}$ 是**两两不交的开覆盖**，紧集 $\operatorname{supp}\omega$ 只能与有限多个 $U_\alpha$ 相交：若有无穷多个 $U_\alpha$ 与之相交，因它们两两不交，每个都含有一点不被其余任何一块覆盖，于是 $\{U_\alpha\}$ 是 $\operatorname{supp}\omega$ 的开覆盖却取不出有限子覆盖，与紧性矛盾 ✓。所以 $\Phi^q(\omega)$ 只有有限多个非零分量，落在直和里。**这里是「紧」与「直和」的第一次握手：紧支集把「可能无穷多块」压成「有限多块」。**
>
> **三、为什么 (i) 是直积、(ii) 是直和。** 这是本命题最值得记住的对照：普通上同调允许「无穷多个分量各自非零」（没有紧性限制），所以对偶空间自然是**直积**；紧支集上同调只能有有限多个分量非零，所以是**直和**。而线性代数里「直和的对偶 $=$ 直积的对偶」，于是 (ii) 的对偶恰好是 (i) 型的直积——这正是原文在 (6) 处要用的。

> **【例子】命题 13.4 的最小例子：两个不交的开区间。** 取 $M=\mathbb{R}$，$U_1=(-2,-1)$、$U_2=(1,2)$，$U=U_1\sqcup U_2$。则
> $$
> H^0(U)=\mathbb{R}^2,\qquad H^0_c(U)=0,\qquad H^1(U)=H^1_c(U)=0,
> $$
> 因为每块都微分同胚于 $\mathbb{R}$（故 $H^1=0$、$H^0=\mathbb{R}$、$H^0_c=H^1_c=0$ 由引理 13.2 的 $n=1$ 情形与注 13.1(i)）。**这里 $H^0_c(U)=0$ 而不是 $\mathbb{R}^2$**，值得停一下：注 13.1(i) 说「非紧连通分支上的紧支集局部常值函数必为零」，而开区间作为流形本身**不紧**，所以两个分支上的紧支集常值函数都只能为零。想要 $H^0_c\ne0$，必须整个流形紧——例如把 $U$ 换成 $S^1\sqcup S^1$，那时 $H^0_c=\mathbb{R}^2$、$H^0=\mathbb{R}^2$。
>
> 这个例子说明两件事：一、**$H^*_c$ 对「紧」极其敏感**，「开区间」永远贡献不了 $H^0_c$；二、命题 13.4 的两条同构在有限个分支时都退化为「逐分支计算再相加/相乘」，真正的区别要到无穷多个分支（或无穷多个紧分支）时才显现。

### 13.2.3 对偶空间的正合性

把向量空间 $A$ 送到其对偶空间 $A^*=\operatorname{Hom}_{\mathbb{R}}(A,\mathbb{R})$ 的反变函子是**正合**的：若 $A\xrightarrow{\varphi}B\xrightarrow{\psi}C$ 是向量空间的正合序列，则 $A^*\xleftarrow{\varphi^*}B^*\xleftarrow{\psi^*}C^*$ 也正合。$\varphi^*\circ\psi^*=0$ 是清楚的；另一个包含 $\operatorname{Ker}\varphi^*\subseteq\operatorname{Im}\psi^*$ 成立，是因为定义在 $\operatorname{Im}\psi$ 上的线性映射可以延拓为 $C$ 上的线性映射（$C$ 无限维时这一步用到佐恩引理）。

因此我们可以把定理 13.3 的正合序列对偶化，得到正合序列
$$
\cdots\to H^{q+1}_c(U_1\cap U_2)^*\xrightarrow{\partial^!}H^q_c(U)^*\xrightarrow{I^!}H^q_c(U_1)^*\oplus H^q_c(U_2)^*\xrightarrow{J^!}H^q_c(U_1\cap U_2)^*\to\cdots \qquad (5)
$$
其中
$$
I^!(\alpha)=\bigl(i^!_1(\alpha),i^!_2(\alpha)\bigr),\qquad J^!(\alpha_1,\alpha_2)=j^!_1(\alpha_1)-j^!_2(\alpha_2),
$$
这里 $i^!_1:H^q_c(U)^*\to H^q_c(U_1)^*$ 表示 $i_{1*}$ 的向量空间对偶，等等。直和的对偶是直积，故命题 13.4(ii) 给出同构
$$
H^q_c(U)^*\xrightarrow{\ \cong\ }\prod_{\alpha\in A}H^q_c(U_\alpha)^*,\qquad \beta\mapsto\bigl(i^!_\alpha(\beta)\bigr)_{\alpha\in A}. \qquad (6)
$$

> **【为什么】为什么需要「对偶函子正合」这一条？** 因为本章的证明是「**在长正合序列上做五引理**」：要比较两行长正合序列，必须保证对偶化后**仍然正合**。若对偶函子不正合，五引理就无从下手。而这条性质在有限维时是平凡的（有限维空间的对偶再对偶回到自身），在无限维时却需要佐恩引理——因为「延拓线性泛函」不是构造性的。
>
> 请注意这里的逻辑顺序：先有 $c$ 版 MV（定理 13.3），再对它取对偶得到 (5)，然后用 (5) 与引理 13.6、13.7 拼出 Corollary 13.8 的交换图表，最后五引理。**整章的技术骨架就是这一个「对偶化的长正合序列」。**

> **【易错点】** 关于 (5) 的三个记号陷阱。
>
> 一、**$i^!$ 与 $i^*$ 不是一回事**。本章用了三套上标：$i^*$ 是形式/上同调的限制（拉回），$i_*$ 是紧支集形式的前推（补零延拓），$i^!$ 是 $i_*$ 的对偶（泛函的拉回）。原文在 (5) 下方写「the vector space dual of $i^*_1$」，其中 $i^*_1$ 应为 $i_{1*}$——因为 $i_{1*}$ 才是 $H^q_c(U_1)\to H^q_c(U)$ 的映射，它的对偶才是 $i^!_1:H^q_c(U)^*\to H^q_c(U_1)^*$。**这是原书的一处笔误，读到这里务必停下来对一遍方向。**
> 二、**$\partial^!$ 与 $\partial_*$ 方向相反**：$\partial_*:H^q_c(U)\to H^{q+1}_c(U_1\cap U_2)$，故 $\partial^!:H^{q+1}_c(U_1\cap U_2)^*\to H^q_c(U)^*$。在 (5) 里 $\partial^!$ 排在序列最左端，正是因为它「降次」。
> 三、**直和的对偶是直积**：不要写成 $\bigoplus_\alpha H^q_c(U_\alpha)^*$。无限多个 $U_\alpha$ 时两者不同，而 (6) 的正确形式是直积。

## 13.3 对偶配对与定理 13.5

### 13.3.1 配对与对偶映射

对定向 $n$ 维流形，楔积定义了双线性映射
$$
\Omega^p(M)\times\Omega^{n-p}_c(M)\to\Omega^n(M),
$$
因为 $\operatorname{supp}(\omega_1\wedge\omega_2)\subseteq\operatorname{supp}(\omega_1)\cap\operatorname{supp}(\omega_2)$（右边紧，因为其中一个因子紧支集）。它诱导双线性映射
$$
H^p(M)\times H^{n-p}_c(M)\to H^n(M),
$$
再与积分复合（参看注 13.1(ii)），得到双线性配对
$$
H^p(M)\times H^{n-p}_c(M)\to\mathbb{R};\qquad ([\omega_1],[\omega_2])\longmapsto\int_M\omega_1\wedge\omega_2,
$$
它又给出线性映射
$$
D^p_M:H^p(M)\to H^{n-p}_c(M)^* .
$$

> **【译注】** 原文此处的楔积那一行印作 $\Omega_p(M)\times\Omega^{n-p}_c(M)\to\Omega_n(M)$，下标应为上标：$\Omega^p(M)\times\Omega^{n-p}_c(M)\to\Omega^n(M)$。这不只是字体问题——de Rham 复形的指标是上标，本章后面所有的 $H^p$、$\Omega^p$ 都遵循这一约定。

> **【推导】配对为什么在**上同调层面**良定义。** 要证两点：一、$\omega_1,\omega_2$ 都闭时 $\omega_1\wedge\omega_2$ 闭（显然：$\mathrm{d}(\omega_1\wedge\omega_2)=\mathrm{d}\omega_1\wedge\omega_2+(-1)^p\omega_1\wedge\mathrm{d}\omega_2=0$）；二、积分值只依赖上同调类。
>
> 设 $\omega_1'=\omega_1+\mathrm{d}\alpha$（$\alpha\in\Omega^{p-1}(M)$），则
> $$
> \int_M\omega_1'\wedge\omega_2-\int_M\omega_1\wedge\omega_2=\int_M\mathrm{d}\alpha\wedge\omega_2=\pm\int_M\mathrm{d}(\alpha\wedge\omega_2)=0,
> $$
> 最后一步用斯托克斯定理——**对紧支集形式成立，且无边界项**（定理 10.8；这里 $\alpha\wedge\omega_2$ 紧支集，因为 $\omega_2$ 紧支集）。符号 $\pm$ 来自 $\mathrm{d}(\alpha\wedge\omega_2)=\mathrm{d}\alpha\wedge\omega_2+(-1)^{p-1}\alpha\wedge\mathrm{d}\omega_2$，第二项因 $\omega_2$ 闭而为零。✓
>
> 同理，若 $\omega_2'=\omega_2+\mathrm{d}\beta$（$\beta\in\Omega^{n-p-1}_c(M)$），则
> $$
> \int_M\omega_1\wedge\mathrm{d}\beta=\pm\int_M\mathrm{d}(\omega_1\wedge\beta)=0 .
> $$
> ✓ **注意这里 $\omega_1$ 不必紧支集**：$\omega_1\wedge\beta$ 紧支集是因为 $\beta$ 紧支集。**这正是「一边带 $c$ 就够」的技术含义。**

**定理 13.5（庞加莱对偶）**　对定向光滑 $n$ 维流形，$D^p_M$ 对一切 $p$ 都是同构。

证明基于一串引理。

> **【为什么】三个「为什么」——把定理读薄。**
>
> **为什么是 $n-p$？** 因为楔积必须凑够 $n$ 次才能积分：$p+(n-p)=n$。这是纯粹的次数记账，没有别的玄机。但它的含义很深：**洞的「维数」是互补的**。$1$ 维的洞（圈）被 $(n-1)$ 维的对象（超曲面）探测；$0$ 维的洞（连通分支）被 $n$ 维的对象（体积/基本类）探测。所以「$H^p$ 对偶于 $H^{n-p}_c$」这句话，几何上就是「**$p$ 维闭链与 $(n-p)$ 维闭链相交**」。
>
> **为什么是 $*$（对偶空间）？** 因为配对给的不是一个数，而是「一个形式对另一个形式的**线性泛函**」：固定 $[\omega_1]$，就得到 $H^{n-p}_c(M)$ 上的一个线性泛函 $[\omega_2]\mapsto\int\omega_1\wedge\omega_2$。定理说：**这个「取内积」的映射是满的**，即 $H^{n-p}_c(M)$ 上每一个线性泛函都来自某个 $[\omega_1]$。换句话说，配对是**完美配对**（perfect pairing）：它把 $H^p$ 与 $H^{n-p}_c$ 变成互为对偶的两半。「$*$」不是装饰，它是「另一半」的记号。
>
> **为什么必须 $c$？** 因为若 $\omega_2$ 不紧支集，$\int\omega_1\wedge\omega_2$ 可能发散（见 13.1 节），配对根本无定义。而若两边都紧支集，则形如「$H^p_c\times H^{n-p}_c\to\mathbb{R}$」的配对会退化（两边都「太小」，探测不到对方）。**一边普通、一边紧支集，恰好互补**——这是本章最该记住的一句口号。

> **【常见困惑】关于 (2) 式的三个典型疑问。**
>
> **问一：为什么定理 13.5 里写的是 $H^p\to H^{n-p}_c{}^*$，而不是反过来的 $H^{n-p}_c\to H^p{}^*$？** 两种写法等价（都是「完美配对」的另一半），但书上的方向有一个实际好处：$D^p_M$ 的**定义域是普通上同调**，而普通上同调通常更好算（有 MV、同伦不变性、庞加莱引理）。**把「好算的一边」放在定义域，把「难算的一边」放在对偶里**，这是计算上的最优选择。第 14 章算 $\mathbb{CP}^n$ 时正是这样用的。
>
> **问二：「完美配对」到底保证了什么？** 保证两件事：一、若 $[\omega]\neq0$，则存在 $[\eta]$ 使 $\int\omega\wedge\eta\neq0$（**非退化**，即没有「和谁都配不上」的非零类）；二、若泛函 $\ell$ 是任意的，则存在唯一的 $[\omega]$ 实现它（**满射**，即没有「实现不了的泛函」）。两条合起来才是同构。只证其一是不够的——很多教材在这里含糊，请务必分清。
>
> **问三：为什么不用 $\int\omega\wedge\eta$ 定义内积、然后说「$H^p$ 是 Hilbert 空间」？** 因为 $\int\omega\wedge\eta$ **不是正定的**（$\omega\wedge\omega$ 在奇数阶为零、在偶数阶也未必同号），它是**交错/对称双线性形式**，不是内积。这一点在 13.6 节定义相交形式时会再出现：$\mu$ 是对称或反对称的，但**不是**正定的——它的「正负惯性指数」才是有意义的量（签名）。

### 13.3.2 两条交换图表

**引理 13.6**　设 $V\subseteq U\subseteq M^n$ 是开子集。则图表
$$
\begin{array}{ccc}
H^p(U) & \xrightarrow{\ H^p(i)\ } & H^p(V)\\[1mm]
{\scriptstyle D^p_U}\big\downarrow & & \big\downarrow{\scriptstyle D^p_V}\\[1mm]
H^{n-p}_c(U)^* & \xrightarrow{\ i^!\ } & H^{n-p}_c(V)^*
\end{array}
$$
交换。

*证明.* 设 $\omega\in\Omega^p(U)$、$\tau\in\Omega^{n-p}_c(V)$ 是闭形式，分别代表 $[\omega]$ 与 $[\tau]$。则
$$
D^p_V\circ H^p(i)\bigl([\omega]\bigr)\bigl([\tau]\bigr)=D^p_V\bigl([i^*(\omega)]\bigr)[\tau]=\int_V i^*(\omega)\wedge\tau,
$$
$$
i^!\circ D^p_U\bigl([\omega]\bigr)\bigl([\tau]\bigr)=D^p_U\bigl([\omega]\bigr)\bigl[i_*(\tau)\bigr]=\int_U i^*(\omega)\wedge i_*(\tau).
$$
由于 $\operatorname{supp}_U\bigl(\omega\wedge i_*(\tau)\bigr)\subset\operatorname{supp}_U(i_*(\tau))=\operatorname{supp}_V(\tau)$，第二个积分其实可以只在 $V$ 上积；而两个 $n$ 形式 $i^*(\omega)\wedge\tau$ 与 $\omega\wedge i_*(\tau)$ 在 $V$ 上相等。$\square$

> **【推导】引理 13.6 的两处「显然」补全。**
>
> **一、为什么 $\operatorname{supp}_U(i_*\tau)=\operatorname{supp}_V(\tau)$。** $i_*\tau$ 是 $\tau$ 在 $U\setminus V$ 上补零所得，故其非零点集与 $\tau$ 的非零点集相同，闭包也相同（$\tau$ 紧支集，在 $V$ 的边界附近为零，故两个闭包一致）✓。
>
> **二、为什么两个 $n$ 形式在 $V$ 上相等。** 在 $V$ 上 $i_*(\tau)=\tau$、$i^*(\omega)=\omega$，故两者都等于 $\omega|_V\wedge\tau$ ✓。而在 $V$ 外，$i_*\tau=0$，故 $\omega\wedge i_*\tau=0$；但 $i^*\omega$ 在 $V$ 外没有定义（$i^*$ 只在 $V$ 上给出形式），这正是原文说「第二个积分其实可以只在 $V$ 上积」的理由：被积形式支集在 $V$ 里，$U\setminus V$ 上的取值无关紧要。**这一步是全章最容易被读者当作「废话」跳过、而实际上要靠紧支集才能成立的步骤。**
>
> **三、$i^!$ 的方向为什么是「从 $U$ 的对偶到 $V$ 的对偶」。** 因为 $i_*:H^{n-p}_c(V)\to H^{n-p}_c(U)$ 是共变的，其对偶 $i^!$ 反变：$i^!(\beta)=\beta\circ i_*$。写成交换图表就是上面那个方向。✓

**引理 13.7**　设 $U_1,U_2$ 是 $M^n$ 的开子集，并集为 $U$。则图表
$$
\begin{array}{ccc}
H^p(U_1\cap U_2) & \xrightarrow{\ \partial_*\ } & H^{p+1}(U)\\[1mm]
{\scriptstyle D^p_{U_1\cap U_2}}\big\downarrow & & \big\downarrow{\scriptstyle D^{p+1}_U}\\[1mm]
H^{n-p}_c(U_1\cap U_2)^* & \xrightarrow{\ (-1)^{p+1}\partial^!\ } & H^{n-p-1}_c(U)^*
\end{array}
$$
交换。这里 $\partial_*$ 是定理 5.2 的迈耶–菲托里斯序列中的边界映射，$\partial^!$ 来自 (5)。

*证明.* 设 $\omega\in\Omega^p(U_1\cap U_2)$、$\tau\in\Omega^{n-p-1}_c(U)$ 是闭形式。我们把 $\omega$ 写成 $\omega=j_1^*(\omega_1)-j_2^*(\omega_2)$，其中 $\omega_\nu\in\Omega^p(U_\nu)$，而 $j_\nu:U_1\cap U_2\to U_\nu$ 是包含映射。设 $\kappa\in\Omega^{p+1}(U)$ 是满足 $i_\nu^*(\kappa)=\mathrm{d}\omega_\nu$ 的 $(p+1)$ 形式，其中 $i_\nu:U_\nu\to U$ 是包含映射。则 $\kappa$ 代表 $\partial_*([\omega])$，于是
$$
D^{p+1}_U\partial_*([\omega])\bigl([\tau]\bigr)=D^{p+1}_U\bigl([\kappa]\bigr)[\tau]=\int_U\kappa\wedge\tau .
$$
定理 13.3 的证明之后曾指出：$\partial_*[\tau]\in H^{n-p}_c(U_1\cap U_2)$ 的代表元可按如下步骤得到：把 $\tau$ 写成 $\tau=\tau_1+\tau_2$，其中
$$
\tau_\nu\in\Omega^{n-p-1}_c(U_\nu),\qquad \operatorname{supp}(\tau_\nu)\subset U_\nu,
$$
并令 $\sigma=j_1^*(\mathrm{d}\tau_1)=-j_2^*(\mathrm{d}\tau_2)$。则 $\sigma$ 是闭的 $(n-p)$ 形式，代表 $\partial_*([\tau])$。于是
$$
\partial^!D^p_{U_1\cap U_2}([\omega])\bigl([\tau]\bigr)=D^p_{U_1\cap U_2}([\omega])[\sigma]=\int_{U_1\cap U_2}\omega\wedge\sigma .
$$
我们要证明两个积分相差符号 $(-1)^{p+1}$。我们有
$$
\int_U\kappa\wedge\tau=\int_U\kappa\wedge\tau_1+\int_U\kappa\wedge\tau_2=\int_{U_1}\mathrm{d}\omega_1\wedge\tau_1-\int_{U_2}\mathrm{d}\omega_2\wedge\tau_2,
$$
因为 $\operatorname{supp}(\tau_\nu)\subseteq U_\nu$。现在
$$
\mathrm{d}(\omega_\nu\wedge\tau_\nu)=\mathrm{d}\omega_\nu\wedge\tau_\nu+(-1)^p\omega_\nu\wedge\mathrm{d}\tau_\nu,
$$
而由推论 10.9，
$$
\int_{U_\nu}\mathrm{d}(\omega_\nu\wedge\tau_\nu)=0,
$$
于是
$$
(-1)^{p+1}\int_U\kappa\wedge\tau=\int_{U_1}\omega_1\wedge\mathrm{d}\tau_1+\int_{U_2}\omega_2\wedge\mathrm{d}\tau_2 .
$$
另一方面，$\mathrm{d}\tau_1|_{U_1}=j_{1*}(\sigma)$、$\mathrm{d}\tau_2|_{U_2}=-j_{2*}(\sigma)$，故
$$
\begin{aligned}
\int_{U_1}\omega_1\wedge\mathrm{d}\tau_1+\int_{U_2}\omega_2\wedge\mathrm{d}\tau_2
&=\int_{U_1}\omega_1\wedge j_{1*}(\sigma)-\int_{U_2}\omega_2\wedge j_{2*}(\sigma)\\
&=\int_{U_1\cap U_2}j_1^*(\omega_1)\wedge\sigma-\int_{U_1\cap U_2}j_2^*(\omega_2)\wedge\sigma\\
&=\int_{U_1\cap U_2}\omega\wedge\sigma . \qquad\square
\end{aligned}
$$

> **【译注】** 原书第 130 页这段计算有四处排印问题，都会直接影响读者的验算，逐一列出：
> ① 原文「Now $\mathrm{d}(\omega_\nu\wedge\tau_\nu)+(-1)^p\omega_\nu\wedge\mathrm{d}\tau_\nu=0$」把两个不同的陈述糅成了一句。正确的等式是
> $$
> \mathrm{d}(\omega_\nu\wedge\tau_\nu)=\mathrm{d}\omega_\nu\wedge\tau_\nu+(-1)^p\omega_\nu\wedge\mathrm{d}\tau_\nu,
> $$
> 而「积分为零」是下一句（推论 10.9）的内容。**符号必须从 $\mathrm{d}\omega_\nu\wedge\tau_\nu=\mathrm{d}(\omega_\nu\wedge\tau_\nu)-(-1)^p\omega_\nu\wedge\mathrm{d}\tau_\nu$ 解出**，这正是 $(-1)^{p+1}$ 的来源。
> ② 原文两处积分下限印作 $U_1\cap U_1$，应为 $U_1\cap U_2$。
> ③ 原文「$\mathrm{d}\tau_1|_{U_1}=j_{1*}(\sigma)$」中的 $j_{1*}$ 容易误读成拉回；它是**前推**（补零延拓），理由见下面的【推导】。
> ④ 原文在本页上方用 $\partial_*$ 表示紧支集侧的长正合序列边界、下方又用 $\partial^*$ 表示普通 MV 的边界，混用了两种记号；本译本统一为：紧支集侧记 $\partial_*$，普通侧记 $\partial^*$，并保留原书的 $\partial^!$。

> **【推导】引理 13.7 的证明拆成五步，每步都说明「凭什么」。**
>
> **第一步：$\omega$ 的拆分。** 取 $U_1,U_2$ 上的单位分解 $\rho_1+\rho_2\equiv1$（$\operatorname{supp}\rho_\nu\subset U_\nu$），令 $\omega_1=\rho_1\omega$、$\omega_2=-\rho_2\omega$，则 $j_1^*\omega_1-j_2^*\omega_2=(\rho_1+\rho_2)\omega=\omega$ ✓。**注意 $\rho_\nu\omega$ 在 $U_\nu$ 上有定义（$\rho_\nu$ 的支集在 $U_\nu$ 内），故 $\omega_\nu$ 合法。**
>
> **第二步：$\kappa$ 的存在与「一致」。** 需要 $i_1^*\kappa=\mathrm{d}\omega_1$ 与 $i_2^*\kappa=\mathrm{d}\omega_2$ 拼成一个整体形式，这要求两者在 $U_1\cap U_2$ 上相等：由 $\omega$ 闭，$0=\mathrm{d}\omega=\mathrm{d}j_1^*\omega_1-\mathrm{d}j_2^*\omega_2$，故 $j_1^*(\mathrm{d}\omega_1)=j_2^*(\mathrm{d}\omega_2)$ ✓。于是可用单位分解把两片拼成 $U$ 上的 $\kappa$ ✓。这就是原文「$\kappa$ 代表 $\partial_*([\omega])$」的实际含义（对照 13.2 节末 $\partial_*$ 的显式公式）。
>
> **第三步：$\sigma$ 的支集与闭性。** $\tau$ 闭，$\tau=\tau_1+\tau_2$。在 $U_1\setminus U_2$ 上 $\tau_2\equiv0$，故 $\mathrm{d}\tau_1=\mathrm{d}\tau=0$；于是 $\mathrm{d}\tau_1$ 的支集含于 $U_1\cap U_2$，且紧（含于 $\operatorname{supp}\tau_1$ 紧）。故 $\mathrm{d}\tau_1=j_{1*}(\sigma)$，其中 $\sigma=j_1^*(\mathrm{d}\tau_1)\in\Omega^{n-p}_c(U_1\cap U_2)$ ✓，且 $\sigma$ 闭（$\mathrm{d}\sigma=j_1^*(\mathrm{d}^2\tau_1)=0$）✓。同理 $\mathrm{d}\tau_2=-j_{2*}(\sigma)$。
>
> **第四步：符号计算。** 从 $\mathrm{d}(\omega_\nu\wedge\tau_\nu)=\mathrm{d}\omega_\nu\wedge\tau_\nu+(-1)^p\omega_\nu\wedge\mathrm{d}\tau_\nu$ 与 $\int\mathrm{d}(\omega_\nu\wedge\tau_\nu)=0$ 得
> $$
> \int_{U_\nu}\mathrm{d}\omega_\nu\wedge\tau_\nu=-(-1)^p\int_{U_\nu}\omega_\nu\wedge\mathrm{d}\tau_\nu=(-1)^{p+1}\int_{U_\nu}\omega_\nu\wedge\mathrm{d}\tau_\nu .
> $$
> 把 $\int_U\kappa\wedge\tau=\int_{U_1}\mathrm{d}\omega_1\wedge\tau_1-\int_{U_2}\mathrm{d}\omega_2\wedge\tau_2$ 代入，即得 $(-1)^{p+1}\int_U\kappa\wedge\tau=\int\omega_1\wedge\mathrm{d}\tau_1+\int\omega_2\wedge\mathrm{d}\tau_2$ ✓。
>
> **第五步：把 $\mathrm{d}\tau_\nu$ 换成 $\sigma$。** 因 $\mathrm{d}\tau_1=j_{1*}\sigma$ 是补零延拓，
> $$
> \int_{U_1}\omega_1\wedge j_{1*}\sigma=\int_{U_1\cap U_2}j_1^*\omega_1\wedge\sigma,
> $$
> 因为 $j_{1*}\sigma$ 在 $U_1\setminus U_2$ 上为零 ✓；第二项同理，注意 $\mathrm{d}\tau_2=-j_{2*}\sigma$ 带来负号，于是
> $$
> \int_{U_1}\omega_1\wedge\mathrm{d}\tau_1+\int_{U_2}\omega_2\wedge\mathrm{d}\tau_2=\int_{U_1\cap U_2}\bigl(j_1^*\omega_1-j_2^*\omega_2\bigr)\wedge\sigma=\int_{U_1\cap U_2}\omega\wedge\sigma .
> $$
> 合并第四、五步即得 $D^{p+1}_U\partial_*([\omega])([\tau])=(-1)^{p+1}\partial^!D^p_{U_1\cap U_2}([\omega])([\tau])$ ✓，正是图表的交换性。

> **【易错点】那个 $(-1)^{p+1}$ 从哪来、为什么必须留着？** 它来自两处：一、$\mathrm{d}(\omega\wedge\tau)$ 展开时的 $(-1)^p$；二、$\mathrm{d}\tau_2=-j_{2*}\sigma$ 的负号。若把 $(-1)^{p+1}$ 扔掉，图表就不交换；但由于五引理只关心「是否同构」，**这个符号在证明定理 13.5 时其实不影响结论**（同构乘一个非零常数仍是同构）。它真正重要的地方是第 21 章：托姆同构与超渡（transgression）里的符号约定要和这里一致，才能让高斯–博内公式不带错误的符号。**所以现在就养成习惯：符号必须算对，哪怕眼下用不上。**

### 13.3.3 局部到整体：五引理与开集归纳

**推论 13.8**
(i) 设 $U_1,U_2$ 是 $M^n$ 的开子集。若 $U_1$、$U_2$、$U_1\cap U_2$ 都满足庞加莱对偶，则 $U=U_1\cup U_2$ 也满足。
(ii) 设 $(U_\alpha)_{\alpha\in A}$ 是 $M^n$ 中一族两两不交的开子集。若每个 $U_\alpha$ 满足庞加莱对偶，则并集 $U=\bigcup_\alpha U_\alpha$ 也满足。
(iii) 每个微分同胚于 $\mathbb{R}^n$ 的开子集 $V\subseteq M^n$ 都满足庞加莱对偶。

*证明.* 考虑图表
$$
\begin{array}{ccccccc}
H^p(U) & \xrightarrow{i^*} & H^p(U_1)\oplus H^p(U_2) & \xrightarrow{j^*} & H^p(U_1\cap U_2) & \xrightarrow{\partial_*} & H^{p+1}(U)\\
{\scriptstyle D^p_U}\big\downarrow & & \big\downarrow{\scriptstyle D^p_{U_1}\oplus D^p_{U_2}} & & \big\downarrow{\scriptstyle D^p_{U_1\cap U_2}} & & \big\downarrow{\scriptstyle D^{p+1}_U}\\
H^{n-p}_c(U)^* & \xrightarrow{i^!} & H^{n-p}_c(U_1)^*\oplus H^{n-p}_c(U_2)^* & \xrightarrow{j^!} & H^{n-p}_c(U_1\cap U_2)^* & \xrightarrow{(-1)^{p+1}\partial^!} & H^{n-p-1}_c(U)^*
\end{array}
$$
由上面两条引理，这是交换图表。我们的假设是：$D^p_{U_1}\oplus D^p_{U_2}$ 与 $D^p_{U_1\cap U_2}$ 对一切 $p$ 都是同构；于是由**五引理**（参看习题 4.1）以及关于 $p$ 的降序归纳，可知 $D^p_U$ 也是同构。

(ii) 的证明用交换图表
$$
\begin{array}{ccc}
H^p(U) & \longrightarrow & \prod_{\alpha\in A}H^p(U_\alpha)\\[1mm]
{\scriptstyle D^p_U}\big\downarrow & & \big\downarrow{\scriptstyle \prod D^p_{U_\alpha}}\\[1mm]
H^{n-p}_c(U)^* & \longrightarrow & \prod_{\alpha\in A}H^{n-p}_c(U_\alpha)^*
\end{array}
$$
水平映射由命题 13.4 给出（同构），右竖直映射按假设是同构。$\square$

> **【译注】** 推论 13.8(iii) 的证明（原书第 131 页）有一处引用错误：原文写「together with Theorem 3.15 and Lemma 13.12」，其中 **Lemma 13.12 应为 Lemma 13.2**——这里要用的是 $H^q_c(\mathbb{R}^n)$ 的计算（引理 13.2），而 13.12 是本章末尾关于紧流形对 $(N,M)$ 的引理，与 $\mathbb{R}^n$ 无关。

> **【推导】(iii) 的证明：唯一需要检查的是 $p=0$。** 设 $V$ 微分同胚于 $\mathbb{R}^n$。由微分同胚的函子性（13.1.3）与第 3 章的庞加莱引理（定理 3.15）：
> $$
> H^p(V)\cong H^p(\mathbb{R}^n)=\begin{cases}\mathbb{R},&p=0,\\0,&p>0,\end{cases}
> \qquad
> H^{n-p}_c(V)\cong H^{n-p}_c(\mathbb{R}^n)=\begin{cases}\mathbb{R},&p=0,\\0,&p>0,\end{cases}
> $$
> 第二行用的是引理 13.2。于是对 $p>0$，两边都是 $0$，$D^p_V$ 只能是零映射，自动是同构（$0\to0$）；**唯一有内容的是 $p=0$**，此时要证
> $$
> D^0_V:H^0(V)=\mathbb{R}\cdot1\longrightarrow H^n_c(V)^*\cong\mathbb{R}
> $$
> 非零。原文说：常数函数 $1$ 被送到 $H^n_c(V)^*$ 的基元素
> $$
> \int_V:H^n_c(V)\to\mathbb{R}
> $$
> 上。验证：对 $[\eta]\in H^n_c(V)$，
> $$
> D^0_V([1])[\eta]=\int_V1\wedge\eta=\int_V\eta,
> $$
> 这正是线性泛函 $\int_V$；由定理 10.13，它是 $H^n_c(V)\to\mathbb{R}$ 的同构，故在 $H^n_c(V)^*\cong\mathbb{R}$ 中非零 ✓。于是 $D^0_V$ 把非零向量送到非零泛函，是同构 ✓。
>
> **这个证明的结构值得记住：一般 $p$ 全部由「两边为零」免费得到，唯一要动手的是 $p=0$，而 $p=0$ 的验证就是「$\int$ 非零」。** 后面定理 13.5 的整个归纳，本质上就是把这一句「$\int$ 非零」沿着开覆盖搬运。

> **【为什么】五引理在这类证明里为什么总是出现？** 因为「同构性」是逐点的、局部的性质，而长正合序列恰好提供了「把局部信息串成整体」的机制。五引理说的是：**在两行正合序列之间，如果五对竖直映射里有四对是同构，那么第五对（中间那对）也是**。于是证明「$D^p_U$ 是同构」被归约为「$D^{q}$ 在更小的块上是同构」——这就是归纳。
>
> 严格地说，推论 13.8(i) 的论证还需要一点装配，原文略去了：把 $D^q_{U_1}\oplus D^q_{U_2}$、$D^q_{U_1\cap U_2}$ 对**所有** $q$ 同构作为假设，要证 $D^p_U$ 同构，应对 $p$ **降序归纳**：$p>n$ 时两边为零（$\Omega^p=0$），命题平凡；设 $D^{p+1}_U$ 已证同构，把它与已知的 $D^{p-1}_{U_1\cap U_2}$、$D^p_{U_1}\oplus D^p_{U_2}$、$D^p_{U_1\cap U_2}$ 一起放进五引理的五个位置，即得 $D^p_U$ 同构。**原文「it follows by the 5-lemma」省略的正是这个归纳起点与归纳方向。**

> **【推导】五引理的证明（照抄一遍，你以后会反复用）。** 设两行正合、图表交换：
> $$
> \begin{array}{ccccccccc}
> A_1 & \xrightarrow{\alpha_1} & A_2 & \xrightarrow{\alpha_2} & A_3 & \xrightarrow{\alpha_3} & A_4 & \xrightarrow{\alpha_4} & A_5\\
> {\scriptstyle f_1}\big\downarrow & & {\scriptstyle f_2}\big\downarrow & & {\scriptstyle f_3}\big\downarrow & & {\scriptstyle f_4}\big\downarrow & & {\scriptstyle f_5}\big\downarrow\\
> B_1 & \xrightarrow{\beta_1} & B_2 & \xrightarrow{\beta_2} & B_3 & \xrightarrow{\beta_3} & B_4 & \xrightarrow{\beta_4} & B_5
> \end{array}
> $$
> 设 $f_1,f_2,f_4,f_5$ 是同构，证 $f_3$ 是同构。
>
> **单射。** 设 $a_3\in A_3$、$f_3(a_3)=0$。则 $f_4(\alpha_3(a_3))=\beta_3(f_3(a_3))=0$，而 $f_4$ 单射，故 $\alpha_3(a_3)=0$，即 $a_3\in\operatorname{Ker}\alpha_3=\operatorname{Im}\alpha_2$。取 $a_2$ 使 $a_3=\alpha_2(a_2)$。则 $\beta_2(f_2(a_2))=f_3(\alpha_2(a_2))=f_3(a_3)=0$，故 $f_2(a_2)\in\operatorname{Ker}\beta_2=\operatorname{Im}\beta_1$，取 $b_1$ 使 $f_2(a_2)=\beta_1(b_1)$；再由 $f_1$ 满射取 $a_1$ 使 $b_1=f_1(a_1)$。于是
> $$
> f_2\bigl(a_2-\alpha_1(a_1)\bigr)=f_2(a_2)-f_2f_1(a_1)=\beta_1(b_1)-\beta_1(b_1)=0,
> $$
> 而 $f_2$ 单射，故 $a_2=\alpha_1(a_1)$。于是 $a_3=\alpha_2\alpha_1(a_1)=0$ ✓（用到 $\alpha_2\alpha_1=0$，即上一段正合性）。
>
> **满射。** 设 $b_3\in B_3$。由 $f_4$ 满射，存在 $a_4$ 使 $f_4(a_4)=\beta_3(b_3)$。于是 $f_5(\alpha_4(a_4))=\beta_4(f_4(a_4))=\beta_4\beta_3(b_3)=0$，由 $f_5$ 单射得 $\alpha_4(a_4)=0$。故 $a_4=\alpha_3(a_3)$ 对某 $a_3$（正合性）。考察 $b_3-f_3(a_3)$：它被 $\beta_3$ 送到 $\beta_3(b_3)-\beta_3f_3(a_3)=\beta_3(b_3)-f_4\alpha_3(a_3)=0$，故 $b_3-f_3(a_3)=\beta_2(b_2)$ 对某 $b_2$。由 $f_2$ 满射取 $a_2$ 使 $b_2=f_2(a_2)$，令 $a_3'=a_3+\alpha_2(a_2)$，则
> $$
> f_3(a_3')=f_3(a_3)+f_3\alpha_2(a_2)=f_3(a_3)+\beta_2f_2(a_2)=f_3(a_3)+\beta_2(b_2)=b_3
> $$
> ✓。故 $f_3$ 满射。$\square$
>
> **注意证明只用到「两行正合」与「图表交换」，没有用到任何额外结构。** 这就是为什么五引理能同时服务于 MV（定理 5.2、13.3）、链复形的长正合序列（定理 4.9）、以及本章的对偶图表——它是同调代数的「通用螺丝刀」。
>
> **【例子】五引理 + 归纳的最简单演练：$M=\mathbb{R}$。** 取 $U_1=(-\infty,1)$、$U_2=(-1,\infty)$，则 $U=\mathbb{R}$、$U_1\cap U_2=(-1,1)$，三块都微分同胚于 $\mathbb{R}$，由 (iii) 都满足对偶；由 (i)，$\mathbb{R}$ 满足对偶。验证：$p=0$ 时 $H^0(\mathbb{R})=\mathbb{R}$、$H^1_c(\mathbb{R})=\mathbb{R}$，配对 $(1,\eta)\mapsto\int\eta$ 是同构 ✓；$p=1$ 时 $H^1(\mathbb{R})=0$、$H^0_c(\mathbb{R})=0$ ✓。
>
> **$\mathbb{R}^2\setminus\{0\}$ 的演练**：取 $U_1=\mathbb{R}^2\setminus\{(x,0)\mid x\le0\}$（沿负实轴切开的平面）、$U_2=\mathbb{R}^2\setminus\{(x,0)\mid x\ge0\}$，两块都同胚于 $\mathbb{R}^2$，交集是两个半平面之并（两块 $\mathbb{R}^2$）——由 (ii) 交集满足对偶，由 (i) 整体满足对偶。**这是推论 13.8 的第一次真正使用，也是 13.4 节算例的基础。**

**定理 13.9（开集归纳）**　设 $M^n$ 是光滑 $n$ 维流形，带开覆盖 $\mathcal{V}=(V_\beta)_{\beta\in B}$。设 $\mathcal{U}$ 是 $M$ 的一族开子集，满足以下四个条件：
(i) $\varnothing\in\mathcal{U}$。
(ii) 任何微分同胚于 $\mathbb{R}^n$ 的开子集 $U\in V_\beta$ 属于 $\mathcal{U}$。
(iii) 若 $U_1$、$U_2$、$U_1\cap U_2$ 属于 $\mathcal{U}$，则 $U_1\cup U_2\in\mathcal{U}$。
(iv) 若 $U_1,U_2,\ldots$ 是一列两两不交的开子集且 $U_i\in\mathcal{U}$，则它们的并 $\bigcup_iU_i\in\mathcal{U}$。

则 $M^n$ 属于 $\mathcal{U}$。

> **【译注】** 条件 (iii) 原文印作「If $U_1,U_1,U_1\cap U_2$ belongs to $\mathcal{U}$」，第二个 $U_1$ 应为 $U_2$。条件 (iv) 中「disjointj」是「disjoint」的排印错误。

> **【为什么】这个「开集归纳」到底在归纳什么？** 它不是在归纳维数，也不是在归纳覆盖的块数，而是在归纳「**满足性质的开集能拼多大**」。四个条件说的是：空集满足；足够小的块（同胚于 $\mathbb{R}^n$ 的坐标块）满足；两块加交集满足则并满足（这是 MV + 五引理的输出）；不交并满足（这是命题 13.4 的输出）。结论是：**整个流形满足**。
>
> 这个引理的价值在于它把「对偶对任意流形成立」这种全局命题，归约成「对偶对 $\mathbb{R}^n$ 成立」这种局部命题。**它是本章的「胶水定理」**：局部结果通过它流遍整个流形。同样的归纳模式在微分拓扑里反复出现（例如证明每个流形有黎曼度量、任意两个嵌入同伦等），值得单独记住。
>
> 注意条件 (iv) 限定「两两不交」，这是命题 13.4(ii) 的直接翻版；一般的可数并会破坏它（可数无穷多个相交的块无法用直和拆开）。

**引理 13.10**　在定理 13.9 的情形下，设 $U_1,U_2,\ldots$ 是一列开子集，它们都**相对紧**（即闭包紧）且满足
(i) 对任意有限子集 $J$，$\bigcap_{j\in J}U_j\in\mathcal{U}$；
(ii) $(U_j)_{j\in\mathbb{N}}$ 是局部有限的。

则并 $U_1\cup U_2\cup\cdots$ 属于 $\mathcal{U}$。

*证明.* 我们先对 $m$ 归纳证明：对任意指标集 $\{j_1,\ldots,j_m\}$，都有 $U_{j_1}\cup\cdots\cup U_{j_m}\in\mathcal{U}$。$m=1,2$ 的情形由 (i) 与定理 13.9 的条件 (iii) 得到。设 $m\ge3$ 且对 $m-1$ 个指标的情形成立。令 $V=U_{j_2}\cup\cdots\cup U_{j_m}$，则
$$
U_{j_1}\cap V=\bigcup_{\nu=2}^{m}U_{j_1}\cap U_{j_\nu}\in\mathcal{U}
$$
——这是把归纳假设用于新序列 $(U_{j_1}\cap U_j)_{j\in\mathbb{N}}$ 的结果；再由定理 13.9 的条件 (iii) 得 $U_{j_1}\cup\cdots\cup U_{j_m}\in\mathcal{U}$。由于由 (i) 有 $U_i\cap U_j\in\mathcal{U}$，我们还得到
$$
\bigcup_{\nu=1}^{m}U_{i_\nu}\cap U_{j_\nu}\in\mathcal{U} \qquad (7)
$$
对任意 $2m$ 个指标 $i_1,j_1,\ldots,i_m,j_m$ 成立。

下面归纳地定义指标集 $I_m$ 与开集 $W_m\subseteq M$：$I_1=\{1\}$、$W_1=U_1$，而对 $m\ge2$
$$
I_m=\{m\}\cup\{i\mid i>m,\ U_i\cap W_{m-1}\neq\varnothing\}-\bigcup_{j=1}^{m-1}I_j,\qquad W_m=\bigcup_{i\in I_m}U_i . \qquad (8)
$$
若 $I_{m-1}$ 有限，则 $W_{m-1}$ 相对紧，由 (ii)，$W_{m-1}$ 只与有限多个 $U_i$ 相交。这说明 $I_m$ 对一切 $m$ 确实有限。此外，若 $m\ge2$ 不属于任何 $I_j$（$j<m$），则由 $I_m$ 的定义它必属于 $I_m$。所以 $\mathbb{N}$ 是这些有限集 $I_m$ 的不交并。

既然已知有限并属于 $\mathcal{U}$，就有 $W_m\in\mathcal{U}$（若 $I_m=\varnothing$，则 $W_m=\varnothing\in\mathcal{U}$）。同样由 (7) 得
$$
W_m\cap W_{m+1}=\bigcup_{(i,j)\in I_m\times I_{m+1}}U_i\cap U_j\in\mathcal{U}.
$$
还要注意由 (8) 可知：当 $k\ge m+2$ 时 $W_m\cap W_k=\varnothing$。事实上，若交集非空，则存在 $i\in I_k$ 使 $W_m\cap U_i\neq\varnothing$，于是由 (8)，$i\in I_j$ 对某个 $j\le m+1$，与 $i\in I_k$（$k\ge m+2$，故 $I_k$ 与诸 $I_j$ 不交）矛盾。

现在用定理 13.9 的条件 (iv) 可知下列三个集合属于 $\mathcal{U}$：
$$
W^{(0)}=\bigcup_{j=1}^{\infty}W_{2j},\qquad W^{(1)}=\bigcup_{j=1}^{\infty}W_{2j-1},\qquad W^{(0)}\cap W^{(1)}=\bigcup_{j=1}^{\infty}\bigl(W_{j}\cap W_{j+1}\bigr).
$$
但于是定理 13.9 的条件 (iii) 蕴涵 $\bigcup_{i=1}^{\infty}U_i=W^{(0)}\cup W^{(1)}\in\mathcal{U}$。$\square$

> **【译注】** 引理 13.10 的证明在原文中有三处小错：①开头「we show by induction on $m$ that $U_{j_1}\cup\ldots\cup U_{j_m}\ldots$」漏了结论「$\in\mathcal{U}$」；②「there would exsit $i\in I_k$」中 exsit 应为 exist；③「and by (8) $i\in I_i$ for some $j\le m+1$」中的 $I_i$ 应为 $I_j$（否则下标 $i$ 与 $j$ 混乱，论证不成立）。

> **【推导】引理 13.10 的三个关键点。**
>
> **一、为什么 $I_m$ 有限（因而 $W_m$ 相对紧）。** $I_m$ 的元素分两类：$m$ 本身，以及「$>m$ 且与 $W_{m-1}$ 相交」的下标。后者有限，因为 $W_{m-1}$ 相对紧而族 $(U_i)$ 局部有限：相对紧集的闭包紧，紧集只与局部有限族中有限多个成员相交（局部有限性给出每点一个只交有限多个成员的邻域，紧性取有限子覆盖）✓。于是 $W_m$ 是有限多个相对紧开集之并，仍相对紧 ✓。
>
> **二、为什么 $\mathbb{N}$ 是诸 $I_m$ 的不交并。** 每个 $m$ 恰属于一个 $I_m$：若 $m$ 不属于 $I_1,\ldots,I_{m-1}$，则由定义 $m\in I_m$（$I_m$ 的第一项就是 $\{m\}$）；而 $I_m$ 与 $I_j$（$j<m$）不交是由定义中「减去 $\bigcup_{j<m}I_j$」保证的 ✓。
>
> **三、为什么 $W_m\cap W_k=\varnothing$（$k\ge m+2$）。** 若 $x\in W_m\cap W_k$，则 $x\in U_i$ 对某 $i\in I_m$、$x\in U_{i'}$ 对某 $i'\in I_k$；但 $W_m\cap U_{i'}\neq\varnothing$（$x$ 就在其中），于是由 (8) 的定义，$i'$ 满足「与 $W_{m'-1}$ 相交」的条件，对某个 $m'\le m+1$，从而 $i'$ 属于某个 $I_j$（$j\le m+1$）。而 $i'\in I_k$ 与 $I_k$ 和 $I_j$ 不交（$j<k$）矛盾 ✓。
>
> **这个「隔一个不相交」的性质正是为条件 (iv) 服务的**：$W^{(0)}$ 是偶数块之并、$W^{(1)}$ 是奇数块之并，各自内部的两两不交由「$k\ge m+2$」保证；而 $W^{(0)}\cap W^{(1)}$ 拆成相邻块之交 $W_j\cap W_{j+1}$ 的并，由 (7) 型论证属于 $\mathcal{U}$。**没有这一步，「可数并」就无法用条件 (iv) 处理。**

*证明*（定理 13.9）。先考虑特殊情形：$M=W\subseteq\mathbb{R}^n$ 是开子集。在 $\mathbb{R}^n$ 上取最大范数
$$
\|x\|_\infty=\max_{1\le i\le n}|x_i|,
$$
其开球是方体 $\prod_{i=1}^n(a_i,b_i)$。命题 A.6 的论证给出一列开 $\|\cdot\|_\infty$-球 $U_j$，使得
(i) $W=\bigcup_{j=1}^\infty U_j=\bigcup_{j=1}^\infty\overline{U_j}$；
(ii) $(U_j)_{j\in\mathbb{N}}$ 局部有限；
(iii) 每个 $U_j$ 含于至少一个 $V_\beta$ 中。

有限交 $U_{j_1}\cap\cdots\cap U_{j_m}$ 或为空、或是形如 $\prod_{i=1}^n(a_i,b_i)$ 的方体，故微分同胚于 $\mathbb{R}^n$。于是由引理 13.10 可推出 $W\in\mathcal{U}$。

一般情形下，先考虑一个开坐标卡 $(U,h)$，$h:U\to W$ 是到开子集 $W\subseteq\mathbb{R}^n$ 的微分同胚。把上述特殊情形用于 $W$、覆盖 $(h^{-1}(V_\beta))_{\beta\in B}$，以及 $\mathcal{U}^h=$「$W$ 中那些 $h^{-1}$-像属于给定 $\mathcal{U}$ 的开集」，结论是每个坐标卡 $U\in\mathcal{U}$。

若 $M$ 紧，则对由坐标卡构成的有限覆盖应用引理 13.10 的论证，得 $M\in\mathcal{U}$。非紧情形，我们使用由一列相对紧坐标卡构成的局部有限覆盖；参看定理 9.11。（也可以改用相对紧坐标卡代替圆盘，模仿命题 A.6 的证明来构造所需覆盖。）$\square$

> **【推导】为什么「有限交是方体」就够了？** 引理 13.10 的条件 (i) 要求**任意有限交**属于 $\mathcal{U}$。若每个 $U_j$ 是 $\|\cdot\|_\infty$-球（方体），则有限交仍是方体（$n$ 个区间之交还是区间，可能为空集），故微分同胚于 $\mathbb{R}^n$ 或为空；由定理 13.9 的条件 (ii)（空集情形用 (i)）知它属于 $\mathcal{U}$ ✓。**用最大范数而不是欧氏范数，唯一的原因就是「方体的有限交还是方体」——欧氏球的交不是球，条件 (i) 就不好验证。** 这是本章少见的「为了技术方便选一个好用的度量」的例子。
>
> 另外注意条件 (iii) 的用法：$U_j$ 含于某个 $V_\beta$ 中，这保证 $U_j$ 是「覆盖里的坐标块」，从而条件 (ii) 适用。**开覆盖 $\mathcal{V}$ 在整个定理里只起这一个作用：为每个小方体指定一个「合法出身」。**

*证明*（定理 13.5）。令
$$
\mathcal{U}=\{U\subseteq M^n\mid U\ \text{open},\ D^p_U\ \text{is an isomorphism for all}\ p\},
$$
并令 $\mathcal{V}=(V_\beta)_{\beta\in B}$ 是只含 $M$ 本身的平凡覆盖。推论 13.8 告诉我们定理 13.9 的假设全部满足，故 $M\in\mathcal{U}$。$\square$

> **【推导】定理 13.5 的证明其实只有这一句，为什么？** 因为前面所有工作都是在验证定理 13.9 的四个条件：
> - (i) $\varnothing\in\mathcal{U}$：空集上两边都是 $0$，同构 ✓（见推论 13.8(iii) 的讨论）。
> - (ii) 微分同胚于 $\mathbb{R}^n$ 的开集属于 $\mathcal{U}$：推论 13.8(iii) ✓。
> - (iii) $U_1,U_2,U_1\cap U_2$ 满足则并满足：推论 13.8(i) ✓。
> - (iv) 不交并：推论 13.8(ii) ✓。
>
> 于是由定理 13.9，$M\in\mathcal{U}$，即 $D^p_M$ 对一切 $p$ 同构 ✓。**平凡覆盖 $\mathcal{V}=\{M\}$ 的选择说明：条件 (ii) 只需要「每个坐标块满足」，而这一点由 (iii) 对 $\mathbb{R}^n$ 的验证保证。** 整个证明的「重量」全部压在推论 13.8 上，而推论 13.8 的重量压在引理 13.6、13.7 上，再往下压在 13.2 节的 MV 与引理 13.2 上。**这就是本章的证明结构：一根链条，从 $\mathbb{R}^n$ 一路搭到任意流形。**

> **【与后文】** 定理 13.5 一旦成立，第 14 章就能把 $\mathbb{CP}^n$ 的上同调配对写成「$\mathbb{R}[x]/(x^{n+1})$ 上的系数读取」：$H^{2p}(\mathbb{CP}^n)\cong H^{2n-2p}_c(\mathbb{CP}^n)^*$，而后者由 $\int x^{n-p}$ 生成。第 19 章的 Euler 类则是「零点的对偶类」：向量场的零点集（带符号计数）代表 $e(TM)$，其积分由对偶等于 $\chi(M)$。第 21 章的托姆同构把本章的配对沿纤维逐点化，得到 $\int_M e(TM)=\chi(M)$ 的最终形式。**换句话说：本章证明的不是一个定理，而是后面八章共用的语法。**

## 13.4 对偶的几何含义：$p$ 维洞与 $n-p$ 维子流形的相交数

> **【补充】超出原书范围。** 原书在本章只把对偶用作技术工具，几何解释留到第 21 章的托姆同构。但你在读完定理 13.5 之后最该问的是「**这个同构在几何上是什么**」。本节用【补充】的口吻把它讲清楚：$H^p$ 的类由 $p$ 维闭子流形代表，$H^{n-p}_c$ 的类由紧支集形式代表，配对就是**相交数**。所用的工具（管状邻域、Thom 形式）在第 9 章定理 9.23 与第 21 章才正式展开，此处只作定位与算例。

### 13.4.1 闭子流形的对偶类

设 $M^n$ 定向，$N^{n-p}\subseteq M$ 是**闭的定向子流形**（$N$ 紧，或至少 $N$ 的「管状邻域」可紧支集截断）。考虑线性泛函
$$
I_N:H^p(M)\to\mathbb{R},\qquad I_N([\omega])=\int_N i^*\omega,
$$
其中 $i:N\hookrightarrow M$。$I_N$ 是良定义的：若 $\omega$ 换成 $\omega+\mathrm{d}\alpha$，则 $i^*\omega$ 换成 $i^*\omega+\mathrm{d}(i^*\alpha)$，而 $N$ 是闭的（无边），故 $\int_N\mathrm{d}(i^*\alpha)=0$（定理 10.8）。于是由定理 13.5，存在**唯一**的上同调类
$$
[\eta_N]\in H^{n-p}_c(M)
$$
使得对一切闭的 $[\omega]\in H^p(M)$，
$$
\int_M\omega\wedge\eta_N=\int_N\omega . \qquad (11)
$$
这个 $[\eta_N]$ 称为 $N$ 的**庞加莱对偶类**（Poincaré dual class）。它的代表元可以取成支集落在 $N$ 的一个管状邻域 $V$ 内的形式：$\eta_N$ 在 $V$ 的纤维方向上像一个「$\delta$ 函数」（更准确地说，是一个紧支集的纤维体积形式，沿纤维积分等于 $1$），在 $V$ 外补零。

> **【直观】对偶类长什么样？** 想象 $M=\mathbb{R}^2$、$N=\{y=0\}$（$x$ 轴，$p=n-1=1$）。对偶类应是 $H^1_c(\mathbb{R}^2)$ 中的元素，代表元可以取
> $$
> \eta_N=f(y)\,\mathrm{d}y,
> $$
> 其中 $f$ 是紧支集的光滑函数、$\int_{\mathbb{R}}f=1$、支集在 $y=0$ 的小邻域内。**注意它是 $\mathrm{d}y$ 而不是 $\mathrm{d}x$：对偶形式必须「横截于 $N$」，即在法方向上取微分。** 验证 (11)：对 $\omega=a\,\mathrm{d}x+b\,\mathrm{d}y$，
> $$
> \int_{\mathbb{R}^2}\omega\wedge\eta_N=\int_{\mathbb{R}^2}(a\,\mathrm{d}x+b\,\mathrm{d}y)\wedge f(y)\,\mathrm{d}y=\int_{\mathbb{R}^2}a(x,y)f(y)\,\mathrm{d}x\,\mathrm{d}y .
> $$
> 当 $f$ 集中在 $y=0$ 附近（$\int f=1$）时，右端趋于 $\int_{\mathbb{R}}a(x,0)\,\mathrm{d}x=\int_N\omega$ ✓（对紧支集的 $\omega$，这个极限就是等式）。**要点是：$\eta_N$ 只在 $y=0$ 附近「活着」，沿 $y$ 方向积掉后恰好剩下沿 $N$ 的积分。** 这正是「$\delta$ 函数」的几何版本：**对偶类 = 法方向的 $\delta$，切方向的常值。**

> **【推导】对偶类怎么造出来（管状邻域 + 纤维积分）。** (11) 只用泛函存在性定义了对偶类，没给构造。要把它写出来，需要第 9 章的管状邻域定理（定理 9.23）：存在 $N$ 的开邻域（管状邻域）$V$ 与收缩 $r:V\to N$（$r|_N=\mathrm{id}_N$），且 $V$ 的每根纤维 $r^{-1}(x)$ 是 $k=n-(n-p)=p$ 维圆盘。取纤维上的紧支集 $p$ 形式 $\nu$（沿每根纤维积分等于 $1$，支集在纤维内部）。把 $\nu$ 沿纤维「积掉」，就得到 $M$ 上的一个 $(n-p)$ 形式 $\eta_N$：具体地说，对 $M$ 的 $p$ 个切向量，先用 $\mathrm{d}r$ 把它们投影到纤维方向、用 $\nu$ 求值，然后在纤维上积分。于是 $\eta_N\in\Omega^{n-p}_c(M)$、支集在 $V$ 内、且对闭的 $p$ 形式 $\omega$，
> $$
> \int_M\omega\wedge\eta_N=\int_N\Bigl(\int_{\text{fiber}}\nu\Bigr)i^*\omega=\int_N\omega
> $$
> ✓（第一步把积分拆成「沿纤维」再「沿 $N$」，这是 Fubini；第二步用 $\int_{\text{fiber}}\nu=1$）。**这就是 Thom 形式的原型**：第 21 章会把这段构造写成「沿纤维积分 $\pi_*$」并证明它给出同构 $H^p(N)\cong H^{p+k}_c(E)$。原文用「存在唯一」绕开了构造，代价是你不知道 $\eta_N$ 长什么样；上面的公式补上了这一点。

> **【为什么】为什么对偶类必然紧支集？** 因为它代表 $H^{n-p}_c$ 的类；若 $N$ 紧，$\eta_N$ 可以取成支集在紧的管状邻域里。若 $N$ 非紧（例如 $\mathbb{R}^2$ 中的 $x$ 轴），则对偶类只落在 $H^{n-p}$（非 $c$）中，式 (11) 也要用普通上同调——**这正是「闭子流形」一词在定理里的作用**。第 21 章的托姆同构会把这个「$\delta$ 沿法向」的构造系统化：对向量丛 $\pi:E\to N$，$H^p(N)\cong H^{p+k}_c(E)$（$k=\operatorname{rank}$），其证明就是把 $\eta_N$ 的构造沿纤维逐点做一遍。

### 13.4.2 相交数

设 $N_1^{p}$ 与 $N_2^{n-p}$ 是 $M^n$ 中两个闭定向子流形，且**横截相交**（即在每个交点 $x$ 处 $T_xN_1+T_xN_2=T_xM$）。定义它们的**相交数**
$$
N_1\cdot N_2=\sum_{x\in N_1\cap N_2}\varepsilon(x)\in\mathbb{Z},
$$
其中 $\varepsilon(x)=+1$ 或 $-1$，取决于「$N_1$ 的定向基接上 $N_2$ 的定向基」是否与 $M$ 的定向一致；横截性保证交点离散，闭性（至少一个紧）保证交点有限。

> **【推导】(11) 用两次就得到相交数公式：**
> $$
> N_1\cdot N_2=\int_M\eta_{N_1}\wedge\eta_{N_2}. \qquad (12)
> $$
> 取 $N_1,N_2$ 的管状邻域并把 $\eta_{N_1},\eta_{N_2}$ 取成「横向 $\delta$」。在局部模型 $\mathbb{R}^n=\mathbb{R}^p\times\mathbb{R}^{n-p}$ 中令 $N_1=\{y=0\}$、$N_2=\{x=0\}$，取
> $$
> \eta_{N_2}=g(x)\,\mathrm{d}x_1\wedge\cdots\wedge\mathrm{d}x_p,\qquad \eta_{N_1}=f(y)\,\mathrm{d}y_1\wedge\cdots\wedge\mathrm{d}y_{n-p},
> $$
> 其中 $f,g$ 是紧支集鼓包、$\int f=\int g=1$、$f$ 在 $0$ 附近为 $1$、$g$ 在 $0$ 附近为 $1$。则
> $$
> \eta_{N_1}\wedge\eta_{N_2}=(-1)^{p(n-p)}f(y)g(x)\,\mathrm{d}y\wedge\mathrm{d}x,
> $$
> 积分给出 $\pm1$。符号由「$\mathrm{d}x\wedge\mathrm{d}y$ 与 $M$ 的定向是否一致」决定，**按上述 $\varepsilon(x)$ 的约定取定向后恰为 $+1$**。一般情形把每个交点附近的局部模型拼起来（交点有限、互不干扰），即得 (12)。✓
>
> **这个推导说明了 (12) 的全部内容：相交数 = 两个对偶类的杯积的积分。** 换句话说，**几何的「交点数」与代数的「杯积」是同一件事的两种写法**——这是庞加莱对偶最有用的一句话。

> **【例子】$S^n$：对偶的最简形式。** 取 $M=S^n$，$H^0=\mathbb{R}$（由 $1$ 生成）、$H^n=\mathbb{R}$（由体积形式 $\mathrm{vol}$ 生成）、$H^0_c=\mathbb{R}$、$H^n_c=\mathbb{R}$。
> - $p=0$：$D^0:H^0\to H^n_c{}^*$ 把 $1$ 送到 $\int_{S^n}$。几何上，$1\in H^0$ 的对偶是 $n$ 维闭子流形 $S^n$ 本身；配对 $(1,\eta)\mapsto\int_{S^n}\eta$ 就是「$S^n$ 与 $S^n$ 的相交数 $=1$」。
> - $p=n$：$D^n:H^n\to H^0_c{}^*$ 把 $[\mathrm{vol}]$ 送到「在一点取值」的泛函（因为 $H^0_c=\mathbb{R}$，其泛函由「在哪点取常数值」决定，而常数函数只有整体常数）。几何上，$[\mathrm{vol}]$ 的对偶是 $0$ 维闭子流形——**一个点**；配对就是「点与 $S^n$ 的相交数 $=1$」。
> - 中间次数：$H^p(S^n)=0$（$0<p<n$），对应「$S^n$ 没有中间的洞」——**没有 $p$ 维闭子流形可代表非零类，也没有 $(n-p)$ 维的洞可与之相交。** 对偶在这里的表现是「两边同时为零」。

> **【例子】$\mathbb{T}^2$：相交数矩阵。** 取 $M=\mathbb{T}^2=\mathbb{R}^2/\mathbb{Z}^2$，坐标 $(\theta_1,\theta_2)$，$H^1=\mathbb{R}^2$，基
> $$
> \alpha=\left[\frac{\mathrm{d}\theta_1}{2\pi}\right],\qquad \beta=\left[\frac{\mathrm{d}\theta_2}{2\pi}\right].
> $$
> 令 $C_1=\{(\theta_1,\theta_2)\mid\theta_1=0\}$（「经线」）、$C_2=\{\theta_2=0\}$（「纬线」），都是 $1$ 维闭子流形。它们的对偶类分别是 $\beta$ 与 $\alpha$（差一个符号，取决于定向约定）：例如
> $$
> \int_{\mathbb{T}^2}\omega\wedge\frac{\mathrm{d}\theta_1}{2\pi}=\int_{C_1}\omega
> $$
> 对闭 $1$ 形式 $\omega$ 成立——这正是 (11) 的 $\mathbb{T}^2$ 版本。于是相交数
> $$
> C_1\cdot C_2=\int_{\mathbb{T}^2}\frac{\mathrm{d}\theta_1}{2\pi}\wedge\frac{\mathrm{d}\theta_2}{2\pi}=\frac{1}{4\pi^2}\int_0^{2\pi}\!\!\int_0^{2\pi}\mathrm{d}\theta_1\mathrm{d}\theta_2=1,
> $$
> 与「两条坐标圆恰交于一点、横截」相符 ✓。矩阵形式：在基 $(\alpha,\beta)$ 下，相交形式（13.6.2 节定义）是
> $$
> \begin{pmatrix}0&1\\-1&0\end{pmatrix},
> $$
> 因为 $\alpha\wedge\alpha=\beta\wedge\beta=0$（$1$ 形式自乘为零）、$\int\alpha\wedge\beta=1$。**反对称——这与「$k=1$ 时 $\mu$ 是 $(-1)^k$-对称」一致（13.6.2 节）。**

> **【例子】$\mathbb{R}^2\setminus\{0\}$：非紧情形到底特殊在哪。** 取 $M=\mathbb{R}^2\setminus\{0\}$，$n=2$。上同调：
> $$
> H^0=\mathbb{R},\qquad H^1=\mathbb{R},\qquad H^2=0;\qquad H^0_c=0,\qquad H^1_c=\mathbb{R},\qquad H^2_c=\mathbb{R}.
> $$
> 由对偶 (2)：$H^1\cong H^{1}_c{}^*=\mathbb{R}^*$ ✓；$H^0\cong H^2_c{}^*=\mathbb{R}^*$ ✓；$H^2\cong H^0_c{}^*=0$ ✓（这就是注 13.1(ii) 的「非紧流形没有顶维普通上同调」）。
> - $H^1$ 的生成元是 $\omega=\dfrac{\mathrm{d}\theta}{2\pi}$——它是闭的、**不**恰当（绕数 $1$），且**不**紧支集（在 $0$ 与 $\infty$ 附近都不为零）。
> - $H^1_c$ 的生成元可以取成 $\eta=\chi'(r)\,\mathrm{d}r$，其中 $\chi\equiv1$ 在 $r<1$、$\chi\equiv0$ 在 $r>2$（于是 $\eta$ 是支集在圆环 $1\le r\le2$ 内的闭 $1$ 形式）。**它不是恰当形式**：若 $\eta=\mathrm{d}f$ 且 $f$ 紧支集，则 $\int\eta=\int\mathrm{d}f=0$，但直接算得 $\int_{\mathbb{R}^2\setminus\{0\}}\eta=2\pi\bigl(\chi(\infty)-\chi(0)\bigr)=-2\pi\neq0$。**注意这个 $2\pi$ 是「$\mathrm{d}r$ 的积分」，不是绕数——非紧时两个「洞」一个在 $0$、一个在 $\infty$。**
> - 配对：直接计算得 $\int_{\mathbb{R}^2\setminus\{0\}}\dfrac{\mathrm{d}\theta}{2\pi}\wedge\eta=1$。理由是 $\mathrm{d}\theta\wedge\mathrm{d}r=-\dfrac{1}{r}\mathrm{d}x\wedge\mathrm{d}y$，故该积分等于 $-\dfrac{1}{2\pi}\int_0^\infty\chi'(r)\dfrac{1}{r}\,2\pi r\,\mathrm{d}r=-\int_0^\infty\chi'(r)\,\mathrm{d}r=1$ ✓。
> - 几何解释：$\omega$ 的对偶是「绕 $0$ 的小圆圈」$C$（$H_1$ 的生成元），$\eta$ 的对偶是「截口」——一条从 $0$ 附近到 $\infty$ 附近的**紧支集**横截曲线（严格说是带厚度的环带），$C$ 与它恰交一次，故相交数 $1$ ✓。
>
> **非紧情形要小心三件事**：一、$H^n(M)=0$，所以「基本类」不在 $H^n$ 而在 $H^n_c$；二、$H^0_c=0$，所以「连通分支数」不会被 $H^n_c$ 探测；三、非紧流形的闭子流形可能不紧，其对偶类可能落在普通上同调而非 $H^*_c$。**三条合起来就是「为什么定理 13.5 必须写成 $H^p\cong H^{n-p}_c{}^*$ 而不是 $H^p\cong H^{n-p}{}^*$」。**

> **【例子】三个流形的一张对照表。** 下表把「$p$ 维洞」「对偶的 $(n-p)$ 维对象」「配对值」三列并排（表中取 $p=1$，$n=2$）：
>
> | 流形 | $p=1$ 的洞 | 对偶的 $(n-p)$ 维对象 |
> |---|---|---|
> | $S^2$ | 无（$H^1=0$） | 无（$H^1_c=0$） |
> | $\mathbb{T}^2$ | 经线 $\alpha$、纬线 $\beta$ | 纬线、经线（互相对偶） |
> | $\mathbb{R}^2\setminus\{0\}$ | 绕洞的圈（$\mathrm{d}\theta$） | 紧支集截口（$\chi'\mathrm{d}r$） |
>
> 三行的共同点是：**洞与对偶对象的总数相等**（$0=0$、$2=2$、$1=1$）——这就是「同构」两个字的几何内容；不同点是：$S^2$ 的洞「自己被自己封住」（$H^1=0$），$\mathbb{T}^2$ 的洞「互相穿过」（相交数 $1$），$\mathbb{R}^2\setminus\{0\}$ 的洞「需要一个紧支集的探针才测得到」（$c$ 的必要性）。

> **【易错点】几何翻译的三处常见误读。**
>
> 一、**「$p$ 维洞」不一定是子流形**。$H^p(M)$ 的一般元素是闭 $p$ 形式的类，未必有闭子流形代表（de Rham 定理保证有「闭链」代表，但要取光滑子流形需要横截逼近）。**正确的说法是「由闭 $p$ 维链代表」，闭子流形只是最常见的情形。**
> 二、**相交数依赖定向**。$N_1\cdot N_2=(-1)^{p(n-p)}N_2\cdot N_1$；$k$ 为奇数时相交形式是**反对称**的（$\mathbb{T}^2$ 的例子），$k$ 为偶数时对称。忘记定向就会把符号搞错，但「是否为零」不受影响。
> 三、**非紧时「闭子流形」必须真的闭**。$\mathbb{R}^2$ 中的开区间 $(0,1)\times\{0\}$ 不是闭子流形，不能直接当闭链用；它的「对偶」需要额外说明（用相对上同调或紧支集）。

> **【补充】超出原书范围：相空间里的相交数为什么是「存在性障碍」。** 在二维相空间（$n=2$）中，双曲平衡点 $p$ 的稳定流形 $W^s$ 与不稳定流形 $W^u$ 是两条 $1$ 维子流形，在 $p$ 处横截相交，其带符号相交数为 $\pm1$，而**这个符号正是第 11 章局部指标的符号**（$\operatorname{sign}\det DF(p)$，取法定向而定；见第 11 章）。更重要的是：$W^s$ 与 $W^u$ 的相交数在 $H_1$ 的同调类意义下是**扰动不变量**（因为它等于对偶类的杯积，而同调类在小扰动下不变）。于是「某条同宿轨的相交数非零」就给出一个**存在性障碍**：任何保持同调类的扰动都不能把这条轨道消掉；反之，若相交数为零，轨道可以被「推掉」。第 13 章的配对因此在动力系统里变成一句口号：**相交数不为零 $\Rightarrow$ 不变流形必须相交 $\Rightarrow$ 相应轨道必须存在。** 这一段只作定位，不展开（Conley 指标、Morse 分解是它的现代版本，见 00 导读书目）。

## 13.5 对偶能算出什么：贝蒂数、Euler 示性数与四个算例

> **【补充】超出原书范围，但完全在本书语言之内。** 原书在定理 13.5 之后直接转向紧流形对与签名，没有停下来问「这条定理能算什么」。但对你的目标（算相空间的拓扑）来说，这一节可能是全章最实用的：对偶给你两条「免费的」对称性，让你**只算一半的贝蒂数**。

### 13.5.1 贝蒂数的对称性

设 $M^n$ 定向。对偶 $D^p_M:H^p(M)\xrightarrow{\cong}H^{n-p}_c(M)^*$ 立即给出维数等式
$$
\dim H^p(M)=\dim H^{n-p}_c(M)\qquad\text{for all }p. \qquad (13)
$$
若 $M$ 还紧，则 $H^*_c=H^*$，于是
$$
b_p(M)=b_{n-p}(M),\qquad b_p:=\dim H^p(M). \qquad (14)
$$
这就是**贝蒂数的庞加莱对偶对称性**。

> **【推导】(13) 与 (14) 只差一步：紧时 $H^*_c=H^*$。** 由 13.1.2，$M$ 紧时 $\Omega^*_c=\Omega^*$，故 $H^p_c=H^p$；代入 (13) 并把 $\dim H^{n-p}_c$ 换成 $\dim H^{n-p}$，得 (14) ✓。**非紧时不能这样换**，只能得到「普通与紧支集交叉对称」——这正是 13.4 节 $\mathbb{R}^2\setminus\{0\}$ 例子里 $H^1=\mathbb{R}$ 而 $H^1_c=\mathbb{R}$、$H^0=\mathbb{R}$ 而 $H^2_c=\mathbb{R}$、$H^2=0$ 而 $H^0_c=0$ 的对照。

> **【为什么】为什么这条对称性对「算」特别有用？** 因为计算上同调时，次数越高越难（要写高次形式、要处理组合爆炸）。对偶告诉你：$b_p$ 与 $b_{n-p}$ 相等，**只需算到中间次数**。例如 $4$ 维流形只需算 $b_0,b_1,b_2$（$b_0=b_4$、$b_1=b_3$ 自动成立）；$6$ 维只需算 $b_0,b_1,b_2,b_3$。你以后算相空间（常常是 $4$ 维或 $6$ 维）时会天天用它。
>
> 更一般地，这条对称性解释了为什么「洞的分布」总是对称的：$n$ 维流形有 $p$ 维洞，就必有 $(n-p)$ 维洞。**低维的洞由「圈」测，高维的洞由「包住东西的壳」测，两者数量相等。** 这不是巧合，而是楔积配对的直接后果。

> **【例子】用对称性检查 $S^2\times S^2$ 的贝蒂数。** 由 Künneth 公式（或 MV 两次），$b_0=1$、$b_1=0$、$b_2=2$、$b_3=0$、$b_4=1$。对偶对称性要求 $b_0=b_4$ ✓、$b_1=b_3$ ✓、$b_2=b_2$ ✓——**全部满足，而且它替你省掉了 $b_3$ 与 $b_4$ 的计算**（这两个本来要写 $3$ 形式、$4$ 形式才能算）。$\chi=1-0+2-0+1=4$，与「$\chi(S^2\times S^2)=\chi(S^2)^2=4$」一致 ✓。
>
> **这个检查值得养成习惯**：每次算完一个流形的贝蒂数，先看对称性是否满足；不满足一定是算错了。**对偶是最便宜的验算工具。**

> **【推导】$n$ 为奇数时 $\chi(M)=0$（$M$ 紧定向）。** 由 (14)，
> $$
> \chi(M)=\sum_{p=0}^{n}(-1)^pb_p=\sum_{p=0}^{n}(-1)^pb_{n-p}.
> $$
> 把右端的求和指标换成 $q=n-p$：
> $$
> \sum_{p}(-1)^pb_{n-p}=\sum_{q}(-1)^{n-q}b_q=(-1)^n\sum_q(-1)^qb_q=(-1)^n\chi(M).
> $$
> 若 $n$ 为奇数，则 $\chi(M)=-\chi(M)$，故 $\chi(M)=0$ ✓。**注意这个论证只用到对偶与 $n$ 奇，不需要知道任何具体的 $b_p$。** 例：$\chi(S^3)=0$、$\chi(S^1\times S^2)=0$、$\chi(\mathbb{T}^3)=0$；而 $\chi(S^2)=2$、$\chi(\mathbb{CP}^2)=3$ 所在维数都是偶数，不矛盾。

### 13.5.2 四个算例

> **【例子】$S^n$（紧）。** $b_0=b_n=1$，其余 $0$；对偶对称性 $b_p=b_{n-p}$ 显然满足。$\chi(S^n)=1+(-1)^n$：$n$ 偶时为 $2$（例如 $S^2$ 是相空间里最常见的紧能量面），$n$ 奇时为 $0$。

> **【例子】闭曲面 $\Sigma_g$（亏格 $g$，紧定向）。** 由第 5 章的迈耶–菲托里斯计算（或由对偶 + 欧拉示性数），
> $$
> b_0=b_2=1,\qquad b_1=2g,\qquad \chi(\Sigma_g)=2-2g .
> $$
> 对偶对称性给出 $b_1=b_1$（自动）与 $b_0=b_2=1$ ✓。**$g=0$ 是 $S^2$，$g=1$ 是 $\mathbb{T}^2$。** 注意 $\Sigma_1=\mathbb{T}^2$ 的 $b_1=2$ 与 13.4 节的「经线 $+$ 纬线」两个独立圈一致；$\Sigma_2$（双环面）的 $b_1=4$，即「四个独立的圈」——画图可以验证：两个洞各贡献两个圈。

> **【例子】$\mathbb{R}^2\setminus P_k$（非紧，$k\ge1$；$P_k$ 为 $k$ 个不同点）。** 用迈耶–菲托里斯归纳：每挖掉一点，$H^1$ 增加一维。于是
> $$
> H^0=\mathbb{R},\qquad H^1=\mathbb{R}^k,\qquad H^p=0\ (p\ge2).
> $$
> 由对偶 (13)：$H^2_c\cong H^0{}^*=\mathbb{R}$、$H^1_c\cong H^1{}^*=\mathbb{R}^k$、$H^0_c\cong H^2{}^*=0$ ✓。**这是一族「$H^1$ 全部来自洞、$H^1_c$ 全部来自截口」的典型例子**：$k$ 个洞对应 $k$ 个独立截口，配对矩阵在合适的基下为单位阵。若 $k=1$，就是 13.4 节的 $\mathbb{R}^2\setminus\{0\}$。

> **【例子】$S^n\setminus P_k$（非紧，$k\ge1$；$P_k$ 为 $k$ 个不同点）。** 这是上一个例子的高维版本，也是「紧流形挖点」的模型。由 MV 归纳（每次挖点相当于「$S^n$ 去掉一点 $\cong\mathbb{R}^n$ 再粘回去」）：
> $$
> H^0=\mathbb{R},\qquad H^{n-1}=\mathbb{R}^{k-1},\qquad H^p=0\ \text{otherwise} .
> $$
> 由对偶：$H^n_c\cong H^0{}^*=\mathbb{R}$、$H^1_c\cong H^{n-1}{}^*=\mathbb{R}^{k-1}$、$H^0_c\cong H^n{}^*=0$ ✓。**特别地，$S^2$ 挖三个点：$H^1=\mathbb{R}^2$，对偶地 $H^1_c=\mathbb{R}^2$。** 这三个点把球面分成三块「洞」，任何两块之间的连线给出独立的圈——这与「$k$ 个点的配置空间的上同调」是同一件事的起点（配置空间正是相空间研究的常客）。

> **【例子】$S^1\times S^2$（紧，$3$ 维）。** 由 Künneth 或 MV：$b_0=b_3=1$、$b_1=b_2=1$。对偶对称性 $b_p=b_{3-p}$ 把 $b_0$ 与 $b_3$、$b_1$ 与 $b_2$ 配成对，恰好成立 ✓。$\chi=1-1+1-1=0$，与「$3$ 维紧定向流形 $\chi=0$」一致（13.5.1 的推论）。**这类「奇数维、贝蒂数成对相等」的现象，是相空间里最常见的形态**（例如三自由度哈密顿系统的能量面常常是 $5$ 维，$b_p=b_{5-p}$）。

> **【补充】超出原书范围：定向不可省的一个反例。** 若不对定向作任何要求，对偶就会失效。最简的反例是 $\mathbb{RP}^2$：它是紧的、连通的、$2$ 维的，但**不可定向**。实系数下
> $$
> H^0(\mathbb{RP}^2)=\mathbb{R},\qquad H^1(\mathbb{RP}^2)=0,\qquad H^2(\mathbb{RP}^2)=0,
> $$
> 最后一项是因为不可定向的闭流形没有体积形式，顶维 de Rham 上同调为零（第 10 章）。若对偶 (1) 成立，则 $H^0\cong H^2{}^*=0$，与 $H^0=\mathbb{R}$ 矛盾。**所以定理 13.5 里的「定向」不是技术性的小条件，而是定理成立的前提。**
>
> 那么不可定向流形就没有对偶了吗？有，但要把系数换掉：用**扭系数**（twisted coefficients，即「局部系数系」$\mathbb{R}$ 沿定向层扭转），或者把 $H^n$ 换成「带定向层张量的上同调」。本书不涉及这套语言；你只需记住：**凡是要用庞加莱对偶，先检查定向。** 判断定向的实用办法：$n$ 维闭流形可定向 $\iff$ $H^n(M)=\mathbb{R}$（有体积形式）；$\mathbb{RP}^n$ 当 $n$ 偶时不可定向，当 $n$ 奇时可定向——这条在第 10 章已经出现过。

> **【易错点】对偶对称性最容易被误用的三种情形。**
>
> 一、**非紧时 $b_p=b_{n-p}$ 一般不成立**。正确的关系是 $\dim H^p=\dim H^{n-p}_c$。例如 $\mathbb{R}^n$：$b_0=1$、$b_n=0$，而 $n>0$ 时 $b_0\ne b_n$——对称性在非紧时**失效**，替换它的是「普通 vs 紧支集」的交叉对称。
> 二、**对偶不保证「同构由几何给出」**。$D^p_M$ 是同构，但它依赖 $M$ 的定向；把定向反过来，$D^p_M$ 变号（这是 13.6 节签名要考虑定向的原因）。
> 三、**$b_p$ 有限不等于「好算」**。对偶只给对称性，不给数值；要算数值还得靠 MV（第 5 章）、同伦不变性（第 6 章）或第 14 章 $\mathbb{CP}^n$ 的乘法结构。

> **【补充】超出原书范围：与奇异上同调、Borel–Moore 同调的关系。** 本章的 $H^p_c$ 与拓扑里的 **Borel–Moore 同调**（局部有限链的同调）是同一回事的 de Rham 版本；对偶 (2) 在拓扑里的原始形式是
> $$
> H^p(M)\cong H^{lf}_{n-p}(M)^*,
> $$
> 其中 $H^{lf}$ 是局部有限同调。对紧流形，$H^{lf}=H$，回到经典形式 $H^p\cong H_{n-p}{}^*$。本书只用 de Rham 版本，但你在读代数拓扑书（如 Hatcher）时会看到「Poincaré duality: $H^k(M)\cong H_{n-k}(M)$」的写法——**两者通过 de Rham 定理等同起来**。此处只作定位。

### 13.5.3 对偶与杯积：为什么它能算出乘法结构

上同调不只是「一堆向量空间」，它还有**乘法**：对 $[\omega]\in H^p(M)$、$[\eta]\in H^q(M)$，定义
$$
[\omega]\smile[\eta]:=[\omega\wedge\eta]\in H^{p+q}(M).
$$
良定义性依赖乘积法则：若 $\omega$ 换成 $\omega+\mathrm{d}\alpha$，则
$$
(\omega+\mathrm{d}\alpha)\wedge\eta=\omega\wedge\eta+\mathrm{d}\alpha\wedge\eta=\omega\wedge\eta\pm\mathrm{d}(\alpha\wedge\eta)\mp(-1)^{p}\alpha\wedge\mathrm{d}\eta,
$$
最后一项因 $\eta$ 闭而消失，故只差一个恰当形式 ✓。这个乘法叫**杯积**（cup product），它使 $H^*(M)=\bigoplus_pH^p(M)$ 成为一个**分次交换环**：$[\omega]\smile[\eta]=(-1)^{pq}[\eta]\smile[\omega]$（因为 $\omega\wedge\eta=(-1)^{pq}\eta\wedge\omega$）。拉回 $f^*$ 还是环同态：$f^*(\omega\smile\eta)=f^*\omega\smile f^*\eta$——**上同调因此是一个「反变函子到分次环」**，比单纯的反变函子到向量空间携带更多信息。

**对偶怎么看杯积？** 把 (11) 与楔积的结合律放在一起：对 $a\in H^p$、$b\in H^q$、$c\in H^{n-p-q}_c$，
$$
\bigl\langle D^{p+q}_M(a\smile b),\,c\bigr\rangle=\int_M a\wedge b\wedge c=\bigl\langle D^p_M(a),\,b\wedge c\bigr\rangle . \qquad (15)
$$
**这句话是本章与第 14 章之间的桥梁**：它说「杯积在对偶下的转置，就是『再与 $b$ 相交一次』」。几何版本更直白：若 $a$ 的对偶是子流形 $N_a$、$b$ 的对偶是 $N_b$，则 $a\smile b$ 的对偶就是 $N_a\cap N_b$（当它们横截相交时）。**于是「算上同调环」= 「算子流形的相交」，这就是代数的乘法在几何里的样子。**

> **【为什么】为什么杯积比贝蒂数「更强」？** 因为贝蒂数只数「洞的个数」，杯积记录「洞怎么套在一起」。两个最简的对照说明这件事：
>
> - $\mathbb{T}^2$：$H^1=\mathbb{R}\alpha\oplus\mathbb{R}\beta$，且 $\alpha\smile\beta$ 是体积类 $\ne0$（因为经线与纬线相交数 $1$，13.4 节），故 $H^*(\mathbb{T}^2)=\Lambda^*_{\mathbb{R}}(\alpha,\beta)$（外代数），$H^2=\mathbb{R}$。
> - $S^1\vee S^1$（两个圆在一点粘合）：$H^1=\mathbb{R}^2$（两个独立的圈），但 $H^2=0$，故 $\alpha\smile\beta=0$ 对一切 $\alpha,\beta\in H^1$。**贝蒂数与环面完全相同（$1,2,1$），但上同调环不同（$H^2$ 一个非零一个为零）。**
>
> 结论：**环面的两个洞「互相穿过」，8 字形（两个圆粘一点）的两个洞「互不相干」。** 对偶把这件事翻译成「相交数 $1$ 与 $0$」——这是贝蒂数看不见的差别。

> **【例子】$\mathbb{CP}^n$ 的环结构（第 14 章的预告）。** 设 $x\in H^2(\mathbb{CP}^n)$ 是超平面 $\mathbb{CP}^{n-1}\subset\mathbb{CP}^n$ 的对偶类。任意两个线性子空间可以横截相交成更低维的线性子空间；特别地，$x^p$ 是线性子空间 $\mathbb{CP}^{n-p}\subset\mathbb{CP}^{n}$ 的对偶类（$x^2$ 对偶于 $\mathbb{CP}^{n-2}$，……，$x^n$ 对偶于一个点），故
> $$
> \int_{\mathbb{CP}^n}x^n=1 ,
> $$
> 且 $x^{n+1}=0$（次数超过 $2n$ 没有空间）。于是
> $$
> H^*(\mathbb{CP}^n)=\mathbb{R}[x]/(x^{n+1}),
> $$
> 每个 $H^{2p}$ 一维、奇数维为零。**注意这个结论的「乘法」部分完全来自相交数，而不是来自任何形式计算**——这正是对偶的威力。第 14 章会用 MV 严格证明 $H^{2p}$ 一维，再用本节 (15) 读出乘法。

> **【易错点】杯积的四个记号陷阱。**
>
> 一、**$\smile$ 与 $\wedge$ 不是同一个东西**：$\wedge$ 是形式层面的乘法（有具体公式），$\smile$ 是它在**上同调层面**诱导的乘法（只在类上有定义）。写 $[\omega]\smile[\eta]=[\omega\wedge\eta]$ 时必须带上括号，否则会被误读成「先积再取类」与「先取类再积」的混淆。
> 二、**分次交换的符号是 $(-1)^{pq}$，不是 $(-1)^{p+q}$**。$1$ 形式与 $1$ 形式交换出 $-1$（所以 $\mathbb{T}^2$ 上 $\alpha\smile\beta=-\beta\smile\alpha$），$1$ 形式与 $2$ 形式交换**不**出符号。这个符号与第 2 章外积的符号约定必须一致，否则第 14 章算 $\mathbb{CP}^n$ 的 $x^{n+1}=0$ 时会差号。
> 三、**$H^*_c$ 也有杯积**（两个紧支集形式之楔积仍紧支集），但 $H^*_c$ **对一般光滑映射不函子**（只有真映射才诱导拉回，13.1.3）。所以「用杯积比较两个空间」通常只在普通上同调 $H^*$ 上做。
> 四、**杯积不区分定向**，但**配对区分**。$\smile$ 在不可定向流形上照样有定义，而 $\int\omega\wedge\eta$ 需要定向才有号。**这就是为什么 13.5.3 的 (15) 式只在定向流形上成立。**

> **【补充】超出原书范围：对相空间为什么要关心环结构。** 相空间的贝蒂数告诉你有几个「洞」，但**环结构告诉你能不能把一个洞「绕过」另一个洞**。在哈密顿系统里，两个周期轨的相交数（= 它们对偶类的杯积）若不为零，则它们不能通过保辛同痕分开；在可积系统里，作用量–角变量给出的环面 $\mathbb{T}^n$ 的 $H^1$ 上，杯积就是「哪个角变量与哪个角变量对偶」的配对。第 13 章的配对因此不只是「算个不变量」，它给出**相空间里哪些子流形必须相交**的判据——这与 13.4 节末的【补充】是同一件事的代数版本。

## 13.6 紧流形对的长正合序列、相交形式与签名

本章最后一段回到紧流形。先给一个「挖掉子流形」的长正合序列（它是第 21 章 Gysin 序列的原型），再定义相交形式与签名。

### 13.6.1 紧流形对 $(N,M)$

设 $(N,M)$ 是**光滑紧流形对**，即 $M$ 是光滑紧流形 $N$ 的光滑紧子流形。令 $U$ 是补集 $U=N-M$，并令
$$
i:U\to N,\qquad j:M\to N
$$
是包含映射。则有

**命题 13.11**　存在长正合序列
$$
\cdots\to H^{q-1}(M)\xrightarrow{\delta}H^q_c(U)\xrightarrow{i_*}H^q(N)\xrightarrow{j^*}H^q(M)\to\cdots
$$

这个结果的证明基于下面三条：

**引理 13.12**
(i) $j^*=\Omega^q(j):\Omega^q(N)\to\Omega^q(M)$ 是满射。
(ii) 若 $\omega\in\Omega^q(M)$ 是闭形式，则存在 $q$ 形式 $\tau\in\Omega^q(N)$ 使得 $j^*(\tau)=\omega$，且 $\mathrm{d}\tau$ 在 $N$ 的某个含 $M$ 的开集上恒为零。
(iii) 若 $\tau\in\Omega^q(N)$ 满足 $\operatorname{supp}_N(\mathrm{d}\tau)\cap M=\varnothing$ 且 $j^*(\tau)$ 恰当，则存在形式 $\sigma\in\Omega^{q-1}(N)$，使得 $\tau-\mathrm{d}\sigma$ 在 $N$ 的某个含 $M$ 的开集上恒为零。

> **【译注】** 引理 13.12(ii) 原文印作「there exists a $q$-form $\tau\in\Omega^q(N)$ such that $j^*(\tau)=\omega$ and such that $\mathrm{d}r\,\tau$ is $\tau-\mathrm{d}\sigma$ is identically zero some open set in $N$ containing $M$」，这是三处排印错误叠在一起：$\mathrm{d}r$ 应为 $\mathrm{d}\tau$；多出来的「$\tau-\mathrm{d}\sigma$ is」是排版时把 (iii) 的句子误植入 (ii)；「some open set」前漏了介词「on」。正确读法是：**$j^*(\tau)=\omega$ 且 $\mathrm{d}\tau$ 在含 $M$ 的某开集上为零**。这一读法与下面的证明完全吻合（证明中 $\mathrm{d}\tau$ 在 $\varphi\equiv1$ 的 $W$ 上为零）。

*证明.* 由定理 8.11，可设 $N$ 是 $\mathbb{R}^k$ 的光滑子流形。定理 9.23 给出 $\mathbb{R}^k$ 中的管状邻域及相应的光滑包含与收缩 $(V_N,i_N,r_N)$、$(V_M,i_M,r_M)$，分别对应 $N$ 与 $M$；我们可以安排 $V_M\subseteq V_N$。取光滑函数 $\varphi:N\to[0,1]$，使 $\operatorname{supp}_N(\varphi)\subseteq N\cap V_N$，且 $\varphi$ 在某个含 $M$ 的开集 $W\subseteq N\cap V_M$ 上恒等于 $1$。

设 $\omega\in\Omega^q(M)$ 是闭形式，令 $\tilde\omega=r_M^*(\omega)\in\Omega^q(N\cap V_M)$。则 (ii) 可由「定义 $\tau\in\Omega^q(N)$ 在 $N\cap V_M$ 上等于 $\varphi\tilde\omega$、在 $N$ 的其余部分平凡延拓」得到。同样的论证给出 (i)。

为证 (iii)，令
$$
\tilde\tau=r_N^*(\tau)|_{V_M}\in\Omega^q(V_M).
$$
条件 $\operatorname{supp}_N(\mathrm{d}\tau)\cap M=\varnothing$ 蕴涵 $\mathrm{d}r_N^*(\tau)=r_N^*(\mathrm{d}\tau)$ 在 $M$ 的某邻域上为零。因此 $V_M$ 可以取得足够小，使得 $\mathrm{d}\tilde\tau=0$。

注意
$$
i_M^*(\tilde\tau)=(i_N\circ j)^*(r_N^*(\tau))=j^*\circ i_N^*\circ r_N^*(\tau)=j^*(\tau),
$$
故 $[i_M^*(\tilde\tau)]=0$ 于 $H^q(M)$。由推论 9.28 得 $[\tilde\tau]=0$ 于 $H^q(V_M)$。用包含 $N\cap V_M\to V_M$ 拉回，得知 $\tau|_{N\cap V_M}$ 恰当。现在取 $\sigma_0\in\Omega^{q-1}(N\cap V_M)$ 使 $\mathrm{d}\sigma_0=\tau|_{N\cap V_M}$，并定义 $\sigma\in\Omega^{q-1}(N)$ 为「在 $N\cap V_M$ 上等于 $\varphi\sigma_0$、在 $N$ 的其余部分平凡延拓」。则 $\tau-\mathrm{d}\sigma$ 在 $W$ 上为零。$\square$

> **【推导】引理 13.12 的证明里三个「没写出来」的要点。**
>
> **一、为什么 $\mathrm{d}\tau$ 在 $W$ 上为零。** $\tau=\varphi\tilde\omega$，故
> $$
> \mathrm{d}\tau=\mathrm{d}\varphi\wedge\tilde\omega+\varphi\,\mathrm{d}\tilde\omega .
> $$
> 在 $W$ 上 $\varphi\equiv1$，故 $\mathrm{d}\varphi=0$；又 $\mathrm{d}\tilde\omega=\mathrm{d}r_M^*\omega=r_M^*(\mathrm{d}\omega)=0$（$\omega$ 闭）。于是 $\mathrm{d}\tau=0$ 于 $W\supseteq M$ ✓。**这就是 (ii) 的完整内容：$\tau$ 是 $\omega$ 的「整体延拓」，而它的微分在 $M$ 附近消失，因为 $M$ 附近 $\tau$ 就是 $\omega$ 沿收缩的拉回。**
>
> **二、(i) 为什么由同一构造给出。** (i) 只要求满射（不要求 $\mathrm{d}\tau$ 消失）。同样取 $\tau=\varphi\tilde\omega$，则 $j^*(\tau)=\varphi|_M\cdot j^*r_M^*\omega=\omega$（在 $M$ 上 $\varphi=1$、$r_M\circ j=\mathrm{id}_M$）✓。
>
> **三、(iii) 的「两次截断」。** 先把 $\tau$ 拉到 $V_M$ 上得 $\tilde\tau$，它在 $M$ 上拉回为 $j^*\tau$；由假设 $j^*\tau$ 恰当，故 $[i_M^*\tilde\tau]=0$。再用「$V_M$ 与 $M$ 同伦等价」（收缩 $r_M$ 给出）得 $[\tilde\tau]=0$，于是 $\tau|_{N\cap V_M}$ 恰当，有 $\sigma_0$。最后把 $\sigma_0$ **乘 $\varphi$ 再延拓**，使 $\sigma$ 整体定义且 $\tau-\mathrm{d}\sigma$ 在 $\varphi\equiv1$ 的 $W$ 上为零（$\mathrm{d}\sigma=\mathrm{d}\varphi\wedge\sigma_0+\varphi\,\mathrm{d}\sigma_0$，在 $W$ 上第一项为零、第二项等于 $\tau$）✓。**注意这里又用了一次「截断 $\sigma$ 而不是截断 $\tau$」的技巧——与引理 13.2 证明中的手法完全同型。**

*证明*（命题 13.11）。由引理 13.12(i)，有链复形的短正合序列
$$
0\to\Omega^*(N,M)\to\Omega^*(N)\xrightarrow{j^*}\Omega^*(M)\to0,
$$
其中 $\Omega^q(N,M)$ 定义为 $\Omega^q(j)$ 的核。用 $H^*(N,M)$ 记 $(\Omega^*(N,M),\mathrm{d})$ 的上同调。则由定理 4.9 得长正合序列
$$
\cdots\to H^{q-1}(M)\to H^q(N,M)\to H^q(N)\xrightarrow{j^*}H^q(M)\to\cdots
$$
链映射 $i_*:\Omega^*_c(U)\to\Omega^*(N)$ 的像落在 $\Omega^*(N,M)$ 中，故只需证明
$$
i_*:\Omega^*_c(U)\to\Omega^*(N,M)
$$
在上同调层面诱导同构；这样就能把上一个序列中的 $H^q(N,M)$ 换成 $H^q_c(U)$。

先看单射性。设 $[\omega]$ 在 $H^q(i_*):H^q_c(U)\to H^q(N,M)$ 的核中，它由闭 $q$ 形式 $\omega\in\Omega^q_c(U)$ 代表。则 $i_*(\omega)=\mathrm{d}\tau$ 对某 $\tau\in\Omega^{q-1}(N,M)$。由于 $j^*(\tau)=0$ 且 $\operatorname{supp}_N(\mathrm{d}\tau)\subseteq U$，可对 $\tau$ 应用引理 13.12(iii)，找到 $\sigma\in\Omega^{q-2}(N)$ 使 $\tau-\mathrm{d}\sigma$ 在 $M$ 的某开邻域上为零。于是
$$
\kappa=(\tau-\mathrm{d}\sigma)|_U\in\Omega^{q-1}_c(U),\qquad \mathrm{d}\kappa=\omega,
$$
故 $[\omega]=0$。

再看满射性。设 $[\omega]\in H^q(N,M)$ 由闭 $q$ 形式 $\omega\in\Omega^q(N,M)$ 代表。用引理 13.12(iii) 找到 $\sigma\in\Omega^{q-1}(N)$，使得 $\omega-\mathrm{d}\sigma$ 在含 $M$ 的某开集上为零。注意
$$
\mathrm{d}(j^*(\sigma))=j^*(\mathrm{d}\sigma)=j^*(\omega)=0 .
$$
由引理 13.12(ii) 可取 $\tau\in\Omega^{q-1}(N)$ 使 $j^*(\sigma)=j^*(\tau)$，且 $\mathrm{d}\tau$ 在 $M$ 的某邻域上为零。于是 $\sigma-\tau\in\Omega^{q-1}(N,M)$，令
$$
\kappa=\bigl(\omega-\mathrm{d}(\sigma-\tau)\bigr)|_U=\bigl(\omega-\mathrm{d}\sigma\bigr)|_U+\mathrm{d}\tau|_U\in\Omega^q_c(U),
$$
即得 $[\omega]=[\omega-\mathrm{d}(\sigma-\tau)]=H^q(i_*)[\kappa]$。$\square$

> **【例子】用命题 13.11 算 $S^2$ 挖两点。** 取 $N=S^2$、$M=\{p_1,p_2\}$（两个点，$0$ 维紧子流形），则 $U=N-M=S^2\setminus\{p_1,p_2\}$。代入序列，在 $q=1$ 附近：
> $$
> H^0(S^2)=\mathbb{R}\xrightarrow{j^*}H^0(M)=\mathbb{R}^2\xrightarrow{\delta}H^1_c(U)\xrightarrow{i_*}H^1(S^2)=0 .
> $$
> $j^*$ 是「把常数限制到两个点」，像是对角线，故 $\operatorname{coker}j^*=\mathbb{R}$，从而 $H^1_c(U)\cong\mathbb{R}$ ✓。再看 $q=2$：
> $$
> H^1(M)=0\to H^2_c(U)\xrightarrow{i_*}H^2(S^2)=\mathbb{R}\xrightarrow{j^*}H^2(M)=0,
> $$
> 故 $H^2_c(U)\cong\mathbb{R}$ ✓。于是由对偶：$H^1(U)\cong H^1_c(U)^*=\mathbb{R}$、$H^0(U)=\mathbb{R}$、$H^2(U)\cong H^0_c(U)^*=0$——与 13.5.2 的「$S^2$ 挖 $k$ 个点，$H^1=\mathbb{R}^{k-1}$」在 $k=2$ 时一致 ✓。**这条序列的好处是：不必再跑一遍 MV，只要知道 $N$ 与 $M$ 的上同调，补集的 $H^*_c$ 就是免费的。**
>
> **【为什么】这条长正合序列为什么重要？** 它把一个「流形对」的信息组织成一条可计算的链：
> $$
> \cdots\to H^{q-1}(M)\xrightarrow{\delta}H^q_c(N-M)\xrightarrow{i_*}H^q(N)\xrightarrow{j^*}H^q(M)\to\cdots
> $$
> 于是「知道 $N$ 与 $M$ 的上同调，就得到补集 $N-M$ 的紧支集上同调」。例如 $N=S^2$、$M=\{p_1,\ldots,p_k\}$（$0$ 维子流形）时，$N-M=S^2\setminus P_k$（挖去 $k$ 个点），用序列立刻得到 $H^1_c=\mathbb{R}^{k-1}$，与 13.5.2 的计算一致。**第 21 章的 Gysin 序列、第 19 章 Euler 类的「零点障碍」解释，都是这条序列的变形。**
>
> 另外注意证明的骨架与第 5 章 MV 完全平行：**短正合序列 $\to$ 长正合序列（定理 4.9）$\to$ 用紧支集形式实现那个「商」**。差别只在于这里「商」是 $\Omega^*(N,M)=\ker j^*$（相对形式），而 MV 那里是「两块形式的和」。**这正是「相对上同调」与「紧支集上同调」在光滑范畴里等价的证明**——引理 13.12 就是这座桥。

> **【易错点】命题 13.11 的三处记号陷阱。**
>
> 一、**$H^q_c(U)$ 与 $H^q(N,M)$ 的等价是「通过 $i_*$」实现的**，不是恒等。写证明时必须先说明 $i_*$ 落在 $\ker j^*$ 里（因为 $i_*$ 的形式在 $M$ 附近为零，故 $j^*i_*=0$）。
> 二、**$U=N-M$ 开，$M$ 闭**（$M$ 紧于 Hausdorff 空间 $N$ 中故闭）。这保证 $U$ 是流形、$i:U\to N$ 是开嵌入，从而 $i_*$ 有定义。
> 三、**$\delta$ 的方向**：$\delta:H^{q-1}(M)\to H^q_c(U)$。它是「先限制到 $M$、再取 $\mathrm{d}$」的对偶物；在 $M$ 是 $0$ 维（$k$ 个点）时，$\delta$ 把「$M$ 上的局部常值函数」送到「每个点周围的小球面」——这正是「挖点后多出 $k-1$ 个圈」的来源。

### 13.6.2 相交形式与签名

最后介绍 $4$ 的倍数维定向紧流形的一个重要的**签名不变量**。给定 $2k$ 维紧光滑流形 $M^{2k}$，它的**相交形式**（intersection form）是双线性形式
$$
\mu:H^k(M)\times H^k(M)\to\mathbb{R},\qquad \mu([\alpha],[\beta])=\int_M\alpha\wedge\beta . \qquad (9)
$$
它是 $(-1)^k$-对称的，即
$$
\mu([\alpha],[\beta])=(-1)^k\mu([\beta],[\alpha]).
$$
我们关注 $k\equiv0\pmod 2$ 的情形，此时 $\mu$ 是对称的。所有这样的双线性形式都可以对角化，即存在基 $e_1,\ldots,e_m$ 使
$$
\mu(e_i,e_j)=\begin{cases}\alpha_i, & i=j,\\ 0, & i\neq j,\end{cases}\qquad \alpha_i\neq0. \qquad (10)
$$
给定 $\mu$ 的一个对角化，定义**签名**（signature）为
$$
\sigma(\mu)=\#\{i\mid\alpha_i>0\}-\#\{i\mid\alpha_i<0\}.
$$
这个数与所选取的对角化无关。对相交形式，我们知道 $\alpha_i\neq0$ 对一切 $i$ 成立，因为由庞加莱对偶，$\mu$ 的伴随 $D^k_M$ 是同构。

**定义 13.13**　定向闭 $4k$ 维流形的**签名**是其相交形式的签名。

> **【译注】** 式 (10) 原文印作「$\mu(e_i,e_j)=1$（$i=j$）、$0$（$i\neq j$）」，这与紧接着的 $\sigma(\mu)=\#\{i\mid\alpha_i>0\}-\#\{i\mid\alpha_i<0\}$ 自相矛盾（若对角元全是 $1$，就不会出现 $\alpha_i$）。正确的理解分两步：**先对角化**得 $\mu(e_i,e_j)=\alpha_i\delta_{ij}$、$\alpha_i\ne0$（这是 (10) 应有的样子）；**再按需缩放基**（$e_i\mapsto e_i/\sqrt{|\alpha_i|}$）可把对角元规范成 $\pm1$。原文把两步压成一行，漏掉了 $\alpha_i$。另：原文「its intersection fonn」中 fonn 应为 form；「$\mu:h^k(M)\times H^k(M)$」中小写 $h$ 应为 $H$；「we know that $(\alpha_i\neq0$」多了一个左括号。

> **【推导】为什么 $\mu$ 是 $(-1)^k$-对称、为什么非退化、为什么 $\sigma$ 与对角化无关。** 三件事都不难，但都值得写清。
>
> **一、$(-1)^k$-对称。** 对 $\alpha,\beta\in\Omega^k(M)$，
> $$
> \alpha\wedge\beta=(-1)^{k\cdot k}\beta\wedge\alpha=(-1)^k\beta\wedge\alpha,
> $$
> 因为 $k^2\equiv k\pmod 2$。两边积分即得 ✓。**所以 $k$ 奇时 $\mu$ 是交错形式（$\mu(\alpha,\alpha)=0$），$k$ 偶时才是对称形式。** 这也解释了 13.4 节 $\mathbb{T}^2$ 的矩阵 $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$：$k=1$ 奇，必然交错。
>
> **二、非退化。** 若 $\mu([\alpha],\cdot)=0$，即对一切 $[\beta]\in H^k(M)$ 有 $\int_M\alpha\wedge\beta=0$，则 $D^k_M([\alpha])=0$；由定理 13.5，$D^k_M$ 是同构，故 $[\alpha]=0$ ✓。**所以对角化中的 $\alpha_i$ 全不为零**——这正是原文那句话的含义：非退化 $\Leftrightarrow$ 伴随映射是同构 $\Leftrightarrow$ 对偶。
>
> **三、$\sigma$ 与对角化无关（Sylvester 惯性定理）。** 设两组基给出的正、负个数分别为 $(p,q)$ 与 $(p',q')$。考虑子空间 $V_+=\operatorname{span}\{e_i\mid\alpha_i>0\}$（$\mu$ 在其上正定）与 $V'_-=\operatorname{span}\{e'_j\mid\alpha'_j<0\}$（$\mu$ 在其上负定）。若 $V_+\cap V'_-\neq\{0\}$，取 $0\ne v$ 在其中，则 $\mu(v,v)>0$（因 $v\in V_+$）且 $\mu(v,v)<0$（因 $v\in V'_-$），矛盾。故 $V_+\cap V'_-=\{0\}$，于是
> $$
> p+(m-p')=\dim V_++\dim V'_-\le m\ \Longrightarrow\ p\le p'.
> $$
> 交换角色得 $p'\le p$，故 $p=p'$，从而 $q=m-p=m-p'=q'$ ✓。**这就是「惯性」：正、负惯性指数是形式本身的不变量，与基无关。**
>
> **四、$4k$ 维才定义的原因。** 签名要求 $\mu$ **对称**，而 $\mu$ 的对称性要求 $k$ 偶；$n=2k$，故 $n\equiv0\pmod4$。$n\equiv2\pmod4$（如 $S^2$、$\mathbb{T}^2$）时 $k$ 奇、$\mu$ 交错，没有签名可言——**这类流形的「签名」恒为零，不是不想定义，而是没东西可定义。**

> **【例子】四个签名计算。**
> - **$S^4$**：$H^2(S^4)=0$，故 $\mu=0$，$\sigma=0$。
> - **$\mathbb{CP}^2$**：$H^2(\mathbb{CP}^2)=\mathbb{R}$（由超平面类 $x$ 生成），$H^4=\mathbb{R}$，且 $\int_{\mathbb{CP}^2}x\wedge x=1$（超平面与自己交于一点）。故 $\mu(1,1)=1$，$\sigma=1$。**这是「正定」的典型。**
> - **$S^2\times S^2$**：$H^2=\mathbb{R}^2$（由 $a=\mathrm{pr}_1^*\omega$、$b=\mathrm{pr}_2^*\omega$ 生成，$\omega$ 是 $S^2$ 的面积形式）。由 Fubini，$a\wedge a=b\wedge b=0$（因为 $\omega\wedge\omega=0$ 在 $2$ 维的 $S^2$ 上），而 $\int a\wedge b=1$。故矩阵 $\begin{pmatrix}0&1\\1&0\end{pmatrix}$，对角化后为 $\operatorname{diag}(1,-1)$，$\sigma=0$。**这与 $\mathbb{CP}^2$ 的 $\sigma=1$ 形成对照。**
> - **$\mathbb{T}^4$**：$H^2=\mathbb{R}^6$，相交形式在基 $\mathrm{d}\theta_i\wedge\mathrm{d}\theta_j/(2\pi)^2$ 下是 $\begin{pmatrix}0&I_3\\I_3&0\end{pmatrix}$ 型，对角化后三个 $+1$、三个 $-1$，$\sigma=0$。**环面的签名总为零**（可定向平坦流形的通性）。
>
> **【例子】$\mathbb{CP}^2$ 与 $\overline{\mathbb{CP}^2}$ 的连通和。** 记 $\overline{\mathbb{CP}^2}$ 为反定向的 $\mathbb{CP}^2$，则 $\sigma(\overline{\mathbb{CP}^2})=-1$。由签名的加性（见下一段【补充】），
> $$
> \sigma(\mathbb{CP}^2\#\overline{\mathbb{CP}^2})=1+(-1)=0,\qquad \sigma(\mathbb{CP}^2\#\mathbb{CP}^2)=1+1=2 .
> $$
> 而 $S^2\times S^2$ 的签名也是 $0$。**于是 $\mathbb{CP}^2\#\overline{\mathbb{CP}^2}$ 与 $S^2\times S^2$ 的签名相同、$b_2$ 也相同（都是 $2$），但它们的相交形式不同**（前者是 $\operatorname{diag}(1,-1)$，后者是 $\begin{pmatrix}0&1\\1&0\end{pmatrix}$；两者在实基下合同，但整系数下不同）。这提醒你：**签名是「弱」不变量——相同签名不蕴含同胚**；要区分它们需要更强的工具（如 Kirby–Siebenmann 不变量或 Donaldson 理论）。

> **注意 $\sigma$ 的符号依赖定向**：把 $M$ 的定向反过来，$\mu$ 变号，$\sigma$ 变号。所以严格地说，签名是「定向流形」的不变量；不过「$\sigma=0$」这个判断与定向无关。

> **【为什么】签名为什么值得单独命名？** 三个理由。
> 一、**它是微分同胚不变量，而且可算**。$b_2$ 只是维数，签名是「正负部分的差」——它区分了 $b_2$ 相同但几何不同的流形。例如 $\mathbb{CP}^2\#\mathbb{CP}^2$ 与 $S^2\times S^2$ 的 $b_2$ 都是 $2$，签名分别为 $2$ 与 $0$，故不微分同胚。
> 二、**它是「拓扑障碍」**。由 Donaldson 定理（1983），光滑闭单连通 $4$ 维流形若相交形式正定，则必为若干 $\mathbb{CP}^2$ 的连通和——这条定理的证明用了 Yang–Mills 方程，是 20 世纪 80 年代拓扑学的分水岭。**签名在这里不是「一个数」，而是「能不能光滑地实现某个拓扑型」的判据。**
> 三、**它是示性数的原型**。第 21 章的高斯–博内公式说 $\int_M e(TM)=\chi(M)$；**Hirzebruch 签名定理**说 $4k$ 维闭定向流形的签名等于 $L$-亏格的积分，$L$ 是庞特里亚金类的多项式。两者结构相同：**一个拓扑不变量 $=$ 某个示性类的积分**。本章只搭了「对偶」这台机器，第 21 章才把它接到「曲率」上。

> **【补充】超出原书范围：签名与连通和。** 签名对连通和是**加性**的：$\sigma(M_1\#M_2)=\sigma(M_1)+\sigma(M_2)$（$4k$ 维、定向连通和）。这是因为它由相交形式决定，而连通和的 $H^{2k}$ 是两个因子的直和，相交形式逐块相加。于是 $\sigma(\mathbb{CP}^2\#\mathbb{CP}^2)=2$、$\sigma(\mathbb{CP}^2\#\overline{\mathbb{CP}^2})=0$（$\overline{\mathbb{CP}^2}$ 是反定向的 $\mathbb{CP}^2$，$\sigma=-1$）。**这条性质使签名成为四维拓扑里最容易操作的数值不变量之一。** 此处只作定位。

> **【与后文】** 命题 13.11 的长正合序列在第 21 章会以 **Gysin 序列**的形式重现（把 $M$ 换成向量丛的零截面、把 $U$ 换成丛去掉零截面）；引理 13.12 的「沿管状邻域收缩 $+$ 截断」技术在托姆同构的证明里逐字复用；而相交形式与签名则在第 19、20 章用于定义 Euler 类与陈类的配对，在第 21 章由高斯–博内公式与 $\chi(M)$ 挂钩。**本章的最后一个定义（定义 13.13）看起来孤立，其实是全书后半程「示性数」概念的第一次露面。**

## 13.7 复盘：这个证明为什么必须这样组织

读到本章末尾，你可能会有一个合理的抱怨：**定理 13.5 的陈述只有一行，证明却绕了十几页。** 这一节把「为什么绕」讲清楚，因为同样的组织方式在后面还会出现（第 21 章的托姆同构、Gysin 序列都照此办理）。

**第一，为什么局部模型选 $\mathbb{R}^n$，而不是球或方体？** 因为归纳的「原子」必须同时满足三件事：上同调算得出来（庞加莱引理：$H^{p>0}=0$）、紧支集上同调算得出来（引理 13.2：只有顶维非零）、并且任意两块的交集仍是同一类对象（$\mathbb{R}^n$ 的开子集之交还是 $\mathbb{R}^n$ 的开子集）。球做不到最后一条（两球之交不是球），方体做得到但不是流形的标准局部模型。**$\mathbb{R}^n$ 是唯一同时满足三条的「原子」。**

**第二，为什么必须先证紧支集版本？** 因为归纳要处理的开集（坐标块、坐标块之并）**不紧**。在非紧块上，$H^{n-p}$ 与 $H^{n-p}_c$ 差别巨大（引理 13.2：一个是 $0$、一个是 $\mathbb{R}$），若一开始就写 $H^p\cong H^{n-p}{}^*$，归纳第一步就崩。**先证一般（$c$）版本、再 specialize 到紧情形**，是这类证明的标准策略：一般版本在归纳中封闭，特殊版本是推论。

**第三，为什么用「开集归纳」（定理 13.9）而不是「对覆盖的块数归纳」？** 后者会卡住：MV 序列只能把**两块**合成一块，而合成后的并集通常不再是覆盖里的成员，于是「块数归纳」无从下手。开集归纳换了一个归纳对象——不是「覆盖的块数」，而是「满足性质的开集能拼多大」——于是 MV 每次都能用，且可以用局部有限性把可数无穷多个块整理成「隔块不交」的两族（引理 13.10），从而绕开「可数并与直和不相容」的障碍。**这个技巧值得单独记住：处理可数并时，把下标按奇偶分成两族，使同族内两两不交。**

**第四，定向与光滑分别在哪里被用到？** 定向用在两处：积分 $\int_M$ 要有号（定理 10.13），以及 $H^n_c(M)\cong\mathbb{R}$（引理 13.2 的 $q=n$ 情形）。光滑用在三处：单位分解（定理 5.1，MV 的满射性）、管状邻域与斯托克斯（引理 13.12、命题 13.11）、以及「闭形式局部可积出原函数」（引理 13.2 的证明）。**若把光滑换成拓扑，这三处都要换成奇异上同调 + 帽积的语言，结论仍然成立（这就是拓扑版的庞加莱对偶），但证明完全不同。**

**第五，这套模板的通用形状。** 把它抽象出来是五步：
>
> - 局部计算（$\mathbb{R}^n$ 上的庞加莱引理，加上引理 13.2）；
> - 拼合公式（迈耶–菲托里斯序列，定理 5.2 与定理 13.3）；
> - 五引理（把「两块都同构」升级为「并集同构」）；
> - 开集归纳（定理 13.9 与引理 13.10，把局部结论升级为全局结论）；
> - 全局定理（定理 13.5）。
>
（托姆同构、Gysin 序列、de Rham 定理的流形版本），几乎都长这个样子。**你以后遇到「显然对但证明很长」的定理，先找这五步，通常能找到。**

## 本章小结

**概念链条。** 积分只在紧支集上无条件收敛（13.1）$\to$ 定义 $\Omega^p_c$ 与 $H^p_c$（式 (2) 的两边）$\to$ 三件工具：$\mathbb{R}^n$ 的计算（引理 13.2）、紧支集的 MV 序列（定理 13.3）、直像同态（式 (3)）$\to$ 楔积 $+$ 积分给出配对，从而给出 $D^p_M:H^p(M)\to H^{n-p}_c(M)^*$（13.3.1）$\to$ 两条交换图表：限制 vs 前推的对偶（引理 13.6）、MV 边界 vs 对偶边界（引理 13.7，符号 $(-1)^{p+1}$）$\to$ 五引理 $+$ 降序归纳（推论 13.8）$\to$ 开集归纳（定理 13.9、引理 13.10）$\to$ **定理 13.5：$D^p_M$ 是同构**$\to$ 几何翻译：$p$ 维洞 $\leftrightarrow$ $(n-p)$ 维闭子流形，配对 $=$ 相交数（13.4）$\to$ 应用：$b_p=b_{n-p}$、$n$ 奇则 $\chi=0$、四个算例（13.5.1–13.5.2）$\to$ 杯积与对偶的关系（式 (15)，13.5.3）$\to$ 紧对的长正合序列（命题 13.11）与相交形式/签名（式 (9)、(10)、定义 13.13）$\to$ 复盘：为什么证明必须这样组织（13.7）。

**必记结论。**

- **两种对偶形式**：$M$ 紧时 $H^p(M)\cong H^{n-p}(M)^*$（式 (1)）；一般情形 $H^p(M)\cong H^{n-p}_c(M)^*$（式 (2)）。**非紧时绝不可写成 $H^{n-p}$。**
- **$\mathbb{R}^n$ 的两个计算**：$H^q(\mathbb{R}^n)=\mathbb{R}$ 仅当 $q=0$；$H^q_c(\mathbb{R}^n)=\mathbb{R}$ 仅当 $q=n$（引理 13.2）。**「上下颠倒」是对偶的最朴素样本。**
- **配对**：$([\omega_1],[\omega_2])\mapsto\int_M\omega_1\wedge\omega_2$；要它良定义只需一边紧支集，要它非退化必须一边普通、一边紧支集。
- **两条交换图表**：$D^p_V\circ H^p(i)=i^!\circ D^p_U$（引理 13.6）；$D^{p+1}_U\circ\partial_*=(-1)^{p+1}\partial^!\circ D^p_{U_1\cap U_2}$（引理 13.7）。
- **证明结构**：局部（$\mathbb{R}^n$）$\to$ MV $+$ 五引理 $\to$ 不交并 $\to$ 开集归纳 $\to$ 任意流形。**记住这条链，比记住定理陈述更有用。**
- **贝蒂数对称性**：$M$ 紧定向时 $b_p=b_{n-p}$；$n$ 奇时 $\chi(M)=0$。非紧时改用 $\dim H^p=\dim H^{n-p}_c$。
- **几何翻译**：$[\eta_N]\in H^{n-p}_c(M)$ 由 $\int_M\omega\wedge\eta_N=\int_N\omega$ 唯一刻画；两闭子流形的相交数 $N_1\cdot N_2=\int_M\eta_{N_1}\wedge\eta_{N_2}$。
- **相交形式与签名**：$\mu([\alpha],[\beta])=\int_M\alpha\wedge\beta$ 是 $(-1)^k$-对称的、非退化的；$4k$ 维时对角化得正负惯性指数，签名 $=$ 正个数 $-$ 负个数。$\sigma(\mathbb{CP}^2)=1$、$\sigma(S^2\times S^2)=0$、$\sigma(\mathbb{T}^4)=0$。
- **杯积与对偶**：$\smile$ 是分次交换乘法，$\langle D(a\smile b),c\rangle=\langle D(a),b\wedge c\rangle$（式 (15)）；几何上 $a\smile b$ 对偶于两子流形的相交。**环结构比贝蒂数强**：$\mathbb{T}^2$ 与 $S^1\vee S^1$ 的贝蒂数相同而环不同。

**与下一章的接口。** 第 14 章要算 $\mathbb{CP}^n$ 的上同调环。没有对偶，你只能算出「每个偶数次一维」；有了对偶，你还能算出**杯积**：$H^{2p}\times H^{2q}\to H^{2(p+q)}$ 的对偶描述是「两个子流形相交，再取对偶」，于是 $x^p\smile x^q=x^{p+q}$ 立刻可见，$H^*(\mathbb{CP}^n)=\mathbb{R}[x]/(x^{n+1})$ 的乘法结构随之落地。第 19 章的 Euler 类 $e(TM)\in H^n(M)$ 正是「零点的对偶类」：向量场的零点（带符号）给出 $e(TM)$ 的庞加莱对偶，于是 $\int_M e(TM)=\chi(M)$ 成为「零点计数」的积分版本——这就是第 12 章庞加莱–霍普夫定理的示性类形式。第 21 章把本章的配对沿纤维逐点化，得到托姆同构与广义高斯–博内公式。**一句话：本章是「对偶」的诞生地，后面八章都是它的应用。**

**给读者的建议。** 若只带走一句话，请带走这句：**上同调不是一堆向量空间，而是一个自带配对的自对偶结构；$p$ 维的洞与 $(n-p)$ 维的洞通过「相交」互为对偶，而积分 $\int\omega\wedge\eta$ 就是这个配对的数值化。** 检验自己是否读懂，最省事的办法是做三件事：一、不看书画出定理 13.5 的证明链条（引理 13.2 $\to$ 定理 13.3 $\to$ 引理 13.6、13.7 $\to$ 推论 13.8 $\to$ 定理 13.9 $\to$ 定理 13.5）；二、对 $\mathbb{T}^2$ 写出相交矩阵并解释它为什么反对称；三、算 $\mathbb{R}^2\setminus\{0\}$ 的 $H^*$ 与 $H^*_c$，并指出哪一个生成元是紧支集的、另一个为什么不是。三件都能完成，第 14 章会非常顺。






