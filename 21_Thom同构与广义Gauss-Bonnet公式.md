# 第 21 章 托姆同构与广义高斯–博内公式（Thom Isomorphism and the General Gauss–Bonnet Formula）

> **【导读】** 全书只剩最后一件事：把前面所有的线索**收成一条公式**。这一章做三件事。第一，证明**托姆同构**（定理 21.3）：对紧流形 $M$ 上的有向 $m$ 维实丛 $\xi\to M$，紧支集上同调满足 $H^{m+q}_c(E)\cong H^q(M)$，同构由"乘以托姆类 $U$"给出——这个类沿每根纤维的积分恰为 $1$（定理 21.3；定向类见定义 21.1）。第二，用它定义 $\hat e(\xi)\in H^m(M)$ 并证明**它就是 Euler 类**（定理 21.11），从而把第 19 章用曲率定义的 $e$ 与"用托姆类定义的 $\hat e$"统一。第三，把这件事用在切丛上，得到**广义高斯–博内公式**（定理 21.13）：
> $$
> \int_M\operatorname{Pf}\Bigl(\frac{-F^\nabla}{2\pi}\Bigr)=\chi(M^{2n}),
> $$
> 即"曲率形式的多项式积分 $=$ Euler 示性数"。这条公式的意义在于**合流**：右边是拓扑（第 12 章的零点指标、庞加莱–霍普夫），左边是几何（第 17–19 章的联络与曲率），而托姆同构是让两者相等的那座桥。读完本章你应当能够：一、说清托姆同构为什么是"沿纤维积分的逆"，并独立验证托姆类的两条定义性质；二、复现 $\hat e=e$ 的证明（含"常数 $a=1$"那一步）；三、叙述并理解定理 21.9（$\hat e$ 的积分 $=$ 零点指标之和）与它如何推出定理 21.12、21.13；四、把本章的技术放进全书的四层工具里，知道拿到一个相空间该先算什么。预备知识：第 10 章（沿纤维积分）、第 13 章（庞加莱对偶、命题 13.11 的紧对长正合序列、定理 13.9 的归纳原理）、第 15–16 章（向量丛、同伦不变性）、第 18–19 章（陈类、Euler 类、Chern–Weil 理论）、第 20 章（纤维丛上同调的自由模判据）。**本章不再需要新的几何，全部是前面技术的组装。**
>
> 本译本的小节标题（21.1、21.2……）由译者添加，只为便于导航，与原文页码没有对应关系；原书编号（定义 21.1、定理 21.13、式 (5) 等）一律保留。公式以页面图片核对；凡原文有笔误，译文按正确数学内容给出，并在紧邻处加【译注】说明。**本章记号提示**：$\xi$ 是有向实向量丛，$E=E(\xi)$ 是全空间，$m=\operatorname{rank}\xi$，$S(\xi\oplus1)$ 是"$\xi$ 的逐纤维一点紧化"（等价地，$\xi\oplus\varepsilon^1$ 的单位球丛），$s_\infty$ 是"无穷远截面"，$U$ 是托姆类，$\hat e(\xi)$ 是由 $U\wedge U$ 定义的类，$e(\xi)$ 是 Euler 类。**原文用 $e$ 兼指两者之外的第三个东西（第 20 章复情形的 $c_1(H)$），本章不涉及，可以忘掉。**
>
> **本章在全书中的位置**：这是**终点站**。第 1 章问"闭形式何时恰当"，第 3 章答"看 $H^p$"，第 5–7 章把 $H^p$ 算出来并用于不动点定理，第 11–12 章用零点指标算 $\chi$，第 15–19 章用曲率造出示性类，第 20 章证明分裂原理使这些类可算——**而本章证明：这两条完全不同的路线（数零点 vs 积曲率）给出同一个数。** 对你的目标（计算相空间拓扑）而言，本章给出的将闭定向流形的局部零点指标、曲率积分与 Euler 示性数联系起来。

## 21.1 托姆同构：陈述与"一行证明"

设 $\xi\to M$ 是秩 $m$ 的定向实向量丛，全空间为 $E$。紧致底空间情形的托姆同构为 $H^q(M)\cong H^{q+m}_c(E)$，定理 21.3 会构造这个同构。

先看无边界的 $M$ 也有定向时的论证。记 $n=\dim M$，给 $E$ 取先底空间、后纤维的定向。零截面和纤维线性收缩给出同伦等价 $E\simeq M$，所以 $\pi^*:H^{n-q}(M)\to H^{n-q}(E)$ 是同构。另一方面，沿纤维积分给出 $\pi_*:H^{m+q}_c(E)\to H^q_c(M)$，且满足
$$
\int_E\pi^*\alpha\wedge\beta=\int_M\alpha\wedge\pi_*\beta .
$$
在局部平凡化中，这就是富比尼公式，单位分解把它推广到整个支集。由第 13 章的对偶，$\pi^*$ 是 $\pi_*$ 的代数对偶，故 $\pi_*$ 也是同构。若 $M$ 紧，$H^q_c(M)=H^q(M)$。

> **【译注】** 上面的论证给出 $H^{m+q}_c(E)\cong H^q_c(M)$，底空间非紧时右边需要紧支集。原书的简写也要注意对偶方向。第 13 章识别的是 $H^{n-q}(M)$ 与 $H_c^q(M)$ 的代数对偶。利用纤维积分才能在任意维数的向量空间中从对偶同构推出这里的原映射同构。

> **【直观】托姆同构就是"沿纤维积分"的逆。** 第 10 章有**沿纤维积分**的映射
> $$
> \pi_*:\Omega^{m+q}_c(E)\longrightarrow\Omega^q_c(M),\qquad
> \pi_*(\pi^*\alpha\wedge\beta)=\alpha\wedge\pi_*(\beta),
> $$
> 对公共支集满足纤维紧性条件的形式，它把纤维的 $m$ 个方向积分掉，剩下的 $q$ 个方向留给底空间。**托姆同构说：$\pi_*$ 在上同调层面是同构，其逆就是"乘以托姆类"**：
> $$
> \Phi=(\pi_*:H^{q+m}_c(E)\to H^q(M))^{-1}\qquad(M\text{ 紧}).
> $$
> 为什么这是对的？因为托姆类 $U$ 满足 $\pi_*U=1$（沿每根纤维积分为 $1$），于是
> $$
> \pi_*\bigl(\Phi(x)\bigr)=\pi_*\bigl(\pi^*x\wedge U\bigr)=x\wedge\pi_*U=x\cdot1=x .
> $$
> **所以 $\Phi$ 是 $\pi_*$ 的右逆；而同构性说明它也是左逆。** 这个图像比任何代数证明都清楚：**托姆同构 $=$ "把底空间的类沿纤维方向'摊平'成紧支集类"这一操作。**
>
> 底空间非紧时，也可以对投影限制到支集后是真映射的形式沿纤维积分；对应的 Thom 同构使用这种支集条件，而不是全空间紧支集。

> **【为什么】为什么必须用紧支集上同调？** 三个理由。
>
> **一、积分的先决条件。** 沿纤维积分 $\pi_*\omega$ 只对"纤维方向紧支"的形式有定义（否则积分可能发散）。紧支集上同调正是为这类形式准备的。
>
> **二、庞加莱对偶的形式。** 对无边界的定向 $n$ 维流形，Poincaré 对偶给出 $(H_c^k(X))^*\cong H^{n-k}(X)$。例如 $n>0$ 时 $\mathbb R^n$ 的普通最高次上同调为零，而最高次紧支集上同调为 $\mathbb R$，可通过积分识别。
>
> **三、托姆类的"紧支集"本性。** 托姆类 $U$ 在纤维方向是"鼓包形式"（bump form）：可在坐标球中心附近取常值，并在某一有限半径外为零。**它必须是紧支的，否则不能代表 $H^m_c(E)$ 的类。** 与之相对，$S(\xi\oplus1)$ 上的定向类 $u$（定义 21.1）是**普通**上同调类（$S(\xi\oplus1)$ 紧，故紧支集 $=$ 普通），而 $U$ 是它在 $E$ 上的"紧支版本"。**两者的关系由 (2) 给出，这是全章的技术枢纽。**

> **【与对偶配对的关系】** 在紧定向底空间上，对 $x\in H^q(M)$ 和 $\alpha\in H^{n-q}(M)$ 有
> $$
> \int_E\pi^*\alpha\wedge\Phi(x)=\int_M\alpha\wedge x .
> $$
> 因此，先用托姆同构、再用总空间的配对，与先在底空间配对，得到相同的线性泛函。

## 21.2 球丛、定向类与定理 21.2

设 $\xi$ 光滑、带内积且秩 $m>0$（零秩情形见下方注释），$\xi\oplus1$ 记 $\xi$ 与 $M$ 上平凡线丛的（正交）直和。用 $S(\xi\oplus1)$ 记它的单位球丛；等价地，它就是 $E$ 的**逐纤维一点紧化**。令
$$
\pi:S(\xi\oplus1)\to M,\qquad s_\infty:M\to S(\xi\oplus1)
$$
分别是丛投影与"**无穷远截面**"，即 $s_\infty(p)=(0,1)\in\xi_p\oplus\mathbb{R}$。这使 $S(\xi\oplus1)$ 成为 $M$ 上的光滑纤维丛，从而 $H^*(S(\xi\oplus1))$ 成为 $H^*(M)$-模（参见定理 20.1）。$\pi$ 的纤维是 $m$ 维球面 $S^m\cong\pi^{-1}(p)$；给球面取经下面球极坐标由 $\xi_p$ 定向延伸的定向。特别地，第 10 章的积分同态诱导出固定同构
$$
I:H^m\bigl(\pi^{-1}(p)\bigr)\xrightarrow{\ \cong\ }\mathbb{R}. \qquad (1)
$$
从 $s_\infty(p)$ 出发的球极投影把 $\pi^{-1}(p)-\{s_\infty(p)\}$ 与 $\xi_p$ 等同，并且整体地把全空间 $E$ 与 $S(\xi\oplus1)-s_\infty(M)$ 等同。

> **【推导】为什么 $S(\xi\oplus1)$ 就是"$E$ 的逐纤维一点紧化"，为什么 $E\cong S(\xi\oplus1)-s_\infty(M)$。** 这两句话是全章的几何基础，必须落实。
>
> **（甲）纤维层面。** 固定 $p$，看纤维：$(\xi\oplus1)_p=\xi_p\oplus\mathbb{R}\cong\mathbb{R}^{m+1}$。单位球是 $S^m\subset\mathbb{R}^{m+1}$。而 $\xi_p\cong\mathbb{R}^m$ 的一点紧化是 $S^m=\mathbb{R}^m\cup\{\infty\}$，其中"$\infty$"对应 $S^m$ 上的哪一点？**对应"最后一个坐标为 $1$ 的那个点"，即 $(0,1)$**——因为球极投影（从 $(0,1)$ 出发）把 $S^m-\{(0,1)\}$ 双射到 $\mathbb{R}^m=\{(\zeta,0):\zeta\in\mathbb{R}^m\}$，而 $(0,1)$ 对应"无穷远"。
> 具体公式：对 $v\in\mathbb{R}^m$，对应点是
> $$
> \sigma(v)=\Bigl(\frac{2v}{1+\|v\|^2},\ \frac{\|v\|^2-1}{1+\|v\|^2}\Bigr)\in S^m\subset\mathbb{R}^m\oplus\mathbb{R},
> $$
> 而 $v=\infty$ 对应 $(0,1)$。该坐标把 $\xi_p$ 的定向传给球面纤维的这一开集，从而确定球面的定向。
>
> **（乙）整体层面。** 把上面的公式逐纤维地用在 $E$ 上，得到
> $$
> \sigma:E\longrightarrow S(\xi\oplus1)-s_\infty(M),
> $$
> 它是纤维方向的双射、整体连续（因为公式中只用到内积与 $\pi$，都是光滑的），且逆也光滑。**故 $E\cong S(\xi\oplus1)-s_\infty(M)$**。
>
> **（丙）为什么 $s_\infty$ 是"截面"。** $s_\infty(p)=(0,1)$ 在每根纤维中是同一个点（常值），故 $\pi\circ s_\infty=\mathrm{id}_M$。**注意 $s_\infty$ 并非零截面**（零截面在 $E$ 里，对应 $S(\xi\oplus1)$ 中 $(0,-1)$ 那一点），它是"无穷远处的点"。

**定义 21.1**（定向类）　$\xi$ 的一个**定向类**（orientation class）是上同调类 $u\in H^m(S(\xi\oplus1))$，满足

（a）$s_\infty^*(u)=0$；

（b）对每个 $p\in M$，$u$ 在 $\pi^{-1}(p)$ 上的限制之积分为 $1$。

> **【为什么】这两条各在说什么？** 条件 (b) 是**归一化**：$u$ 沿每根纤维的积分恰为 $1$——这选定了"内部体积的标尺"，与定义托姆类时的"积分为 $1$"是同一个要求。条件 (a) 是**沿 $s_\infty$ 消失**：$u$ 拉回到 $M$ 上为零，等价于说"$u$ 在无穷远附近可以取成零"——这正是它后面能对应一个**紧支**类的原因。
>
> **两条缺一不可**：若只要 (b)，则 $u$ 可以加上 $\pi^*(x)$（$x\in H^m(M)$，$x\ne0$），因为 $\pi^*(x)$ 沿纤维的积分为零（它是从底空间拉上来的，在 $m$ 维纤维上限制为零——因为 $\pi\circ i_p$ 是常值映射，$i_p^*\pi^*=0$ 对正次数成立）。**(a) 恰好把这个自由度固定住**：由 (a)，$s_\infty^*(\pi^*x)=x$ 必须补上 $-s_\infty^*(v)$，于是 $u$ 唯一。**这个"唯一性"的论证就是定理 21.2 证明的前半段。**

**定理 21.2**　每个有向向量丛 $\xi$ 都有唯一的定向类 $u$，且 $H^*(S(\xi\oplus1))$ 是以 $\{1,u\}$ 为基的自由 $H^*(M)$-模。

*证明.* 定理的第二部分由定理 20.1 得到：由例 9.19 与推论 10.14，$H^*(\pi^{-1}(p))$ 以 $1$ 与 $i_p^*(u)$ 为基，其中 $i_p$ 记纤维到全空间 $S(\xi\oplus1)$ 的包含。

特别地，只需找到一个满足定义 21.1(b) 的类 $v$。事实上，若 $v$ 是这样的类，则 $H^m(S(\xi\oplus1))$ 中任何另一个类都有形状
$$
u=\pi^*(x)+\pi^*(a)\wedge v
$$
其中 $x\in H^m(M)$、$a\in H^0(M)$。$\pi^*(x)$ 在 $\pi^{-1}(p)$ 上的限制对所有 $p$ 都为零，故若 $u$ 要满足定义 21.1(b)，局部常值函数 $a$ 必须在每个 $p\in M$ 处取值 $1$。但此时
$$
s_\infty^*(u)=x+s_\infty^*(v),
$$
而 $s_\infty^*(u)=0$ 当且仅当 $x=-s_\infty^*(v)$。

满足条件 (b) 的类 $u\in H^m(S(\xi\oplus1))$ 的存在性基于定理 13.9。记 $S_U=\pi^{-1}(U)$，其中 $U\subseteq M$ 开，并令 $\mathcal{U}$ 为使限制 $\xi_U=\xi|_U$ 满足定理结论的开集 $U$ 的集合。上面的讨论表明：$U\in\mathcal{U}$ 当且仅当存在 $H^m(S_U)$ 中的类，它在每根纤维 $\pi^{-1}(p)$（$p\in U$）上的积分等于 $1$。取定理 13.9 中的覆盖 $\mathcal{V}=(V_\beta)$ 为使 $\xi|_{V_\beta}$ 平凡的开集（$\xi|_{V_\beta}\cong\varepsilon^m_{V_\beta}$）。我们需要验证定理 13.9 的四条条件。

第一条是显然的。若 $U\subseteq V_\beta$，则可以（与黎曼度量相容地）平凡化 $\xi_U$，从而把 $S_U$ 与 $U\times S^m$ 等同。令
$$
S_U\cong U\times S^m\xrightarrow{\ \mathrm{pr}\ }S^m
$$
为所得的投影，并取 $u\in H^m(S^m)$ 使其积分为 $1$。则 $\mathrm{pr}^*(u)$ 限制到每根纤维上给出积分为 $1$ 的类，于是定理 13.9 的条件 (ii) 满足。下面验证条件 (iii)。设 $U_1,U_2,U_1\cap U_2$ 都属于 $\mathcal{U}$。定向类 $u_\nu\in H^m(S_{U_\nu})$（$\nu=1,2$）限制到 $H^m(S_{U_1\cap U_2})$ 中，仍满足 $\xi_{U_1\cap U_2}$ 的条件 (a) 与 (b)。对 $\xi_{U_1\cap U_2}$ 用唯一性可知 $u_1$ 与 $u_2$ 在 $S_{U_1\cap U_2}$ 上有相同的限制。在迈耶–菲托里斯序列
$$
H^m(S_{U_1\cup U_2})\xrightarrow{\ I^*\ }H^m(S_{U_1})\oplus H^m(S_{U_2})\xrightarrow{\ J^*\ }H^m(S_{U_1\cap U_2})
$$
中，$(u_1,u_2)\in\operatorname{Ker}J^*=\operatorname{Im}I^*$，故可找到 $u\in H^m(S_{U_1\cup U_2})$，使它在 $S_{U_\nu}$ 上的限制为 $u_\nu$。这个类在所有纤维 $\pi^{-1}(p)\subseteq S_{U_1\cup U_2}$ 上的积分为 $1$，故 $U_1\cup U_2\in\mathcal{U}$。

最后考虑 $\mathcal{U}$ 中一列互不相交的开集 $U_1,U_2,\ldots$，其并为 $U=\bigcup_iU_i$。由命题 13.4 有同构
$$
H^m(S_U)\to\prod_iH^m(S_{U_i}),
$$
定向类族 $u_i\in H^m(S_{U_i})$ 是某个 $u\in H^m(S_U)$ 的像，而该 $u$ 在所有纤维 $\pi^{-1}(p)\subseteq S_U$ 上的积分为 $1$。故 $U\in\mathcal{U}$。于是定理 13.9 表明 $M\in\mathcal{U}$。$\square$

> **【推导】把"只需找到满足 (b) 的 $v$"这一段补全：为什么由 $v$ 能造出唯一的 $u$？**
>
> **（甲）为什么 $v$ 存在就能用定理 20.1。** 由 (b)，$i_p^*(v)$ 在 $H^m(S^m)$ 中的积分为 $1\ne0$，故非零；而 $H^*(S^m)$ 只有 $0$ 与 $m$ 两次，故 $\{1,i_p^*(v)\}$ 是 $H^*(S^m)$ 的基。于是定理 20.1 给出：$H^*(S(\xi\oplus1))$ 是以 $\{1,v\}$ 为基的自由 $H^*(M)$-模。
>
> **（乙）为什么 $u$ 必须写成 $\pi^*(x)+\pi^*(a)v$。** 因为 $u\in H^m$ 而基是 $\{1,v\}$（$v$ 的次数也是 $m$），自由模结构说
> $$
> u=\pi^*(x)\cdot1+\pi^*(y)\cdot v
> $$
> 其中 $x\in H^m(M)$、$y\in H^0(M)$（**次数必须配上**：$u$ 与 $v$ 都是 $m$ 次，故系数 $y$ 必须是 $0$ 次）。把 $y$ 记作 $a$ 即得书上的写法。**这一步的"次数记账"是原文省掉的，但它是为什么 $a$ 是"局部常值函数"（$H^0(M)$）而不是别的类的原因。**
>
> **（丙）为什么 $i_p^*\pi^*(x)=0$。** 因为 $\pi\circ i_p:\pi^{-1}(p)\to M$ 是常值映射，故 $i_p^*\pi^*=(\pi\circ i_p)^*=0$ 在任何正次数上。于是 $u$ 的纤维积分为
> $$
> \int_{\pi^{-1}(p)}u=\int_{\pi^{-1}(p)}\pi^*(a)v=a(p)\int_{\pi^{-1}(p)}v=a(p) .
> $$
> 要它等于 $1$ 对一切 $p$ 成立，必须 $a\equiv1$（$a$ 局部常值，只要 $M$ 的每个连通分支上为 $1$；这里要求所有 $p$，故 $a=1$）。
>
> **（丁）为什么要条件 (a)。** 此时 $s_\infty^*(u)=s_\infty^*\pi^*(x)+s_\infty^*(v)=x+s_\infty^*(v)$（因为 $a=1$ 且 $\pi\circ s_\infty=\mathrm{id}$）。令其为零即 $x=-s_\infty^*(v)$。**所以 $u$ 存在且唯一。**

> **【推导】定理 13.9 的四条条件。** (i) 空集的条件平凡。对 (ii)，取定向的正交平凡化，拉回球面上积分为 $1$ 的生成元，再减掉它沿 $s_\infty$ 的拉回经 $\pi$ 提升得到的项。(iii) 两块开集与其交都已具有定向类时，用唯一性得到交集上的一致性，再由迈耶–菲托里斯给出并集的类，最后用同样的减法保证 (a)。(iv) 对可数不交并，普通上同调是各分量上同调的直积，可以逐分量取定向类。

> **【例子】三个最简单的定向类。**
> - 若底空间是单点、$\xi=\mathbb R$ 取正定向，则 $S(\xi\oplus1)=S^1$，$u$ 是积分为 $1$ 的一次上同调类。
> - 零秩平凡丛可直接处理：$E=M$，$S(\xi\oplus1)=M\sqcup M$，$u$ 在有限点那一份取 $1$、在无穷远那一份取 $0$。于是 $1,u$ 仍给出模基，Thom 同构为恒等映射。

> - $\xi=\varepsilon^m$（平凡）：$S(\xi\oplus1)=M\times S^m$，$u=\mathrm{pr}_2^*(u_0)$，其中 $u_0\in H^m(S^m)$ 积分为 $1$。此时定理 21.2 说 $H^*(M\times S^m)$ 是以 $\{1,u_0\}$ 为基的自由模——**这正是 Künneth（因为 $H^*(S^m)$ 只有两个生成元）**。
> - $\xi=T M$（$M$ 紧定向）：$S(TM\oplus1)$ 是"$M$ 的切球丛"；$u$ 是它的定向类。**当 $M$ 是偶数维时，$u$ 与 $M$ 的 Euler 类有深刻联系**（见定理 21.12）。

> **【易错点】** 三点。
> - **$u\ne U$**：$u$ 在 $H^m(S(\xi\oplus1))$（普通上同调，球丛紧），$U$ 在 $H^m_c(E)$（紧支集，$E$ 非紧）。**两者由长正合序列 (2) 联系（$u=i_*(U)$）**，不能混。
> - **$s_\infty$ 与零截面**：$s_\infty(p)=(0,1)$ 对应"无穷远"，而零向量 $(0,0)$ 在 $S^m$ 上不是单位向量，故零截面**不是** $s_\infty$；它对应 $S(\xi\oplus1)$ 中的 $(0,-1)$。**定义 21.1(a) 用的是 $s_\infty$，沿零截面的拉回一般是 Euler 类，可能非零。**
> - **"纤维积分为 $1$"依赖定向**：若把 $\xi$ 的定向反过来，则 $u$ 变号。所以"唯一性"是在**固定定向**之后说的。**原文的"unique"隐含此意。**

## 21.3 托姆类与托姆同构：定理 21.3

上面这些并不要求 $M$ 紧；但若 $M$ 紧，我们可以把命题 13.11 用在紧流形对 $(S(\xi\oplus1),s_\infty(M))$ 上。由于 $S(\xi\oplus1)-s_\infty(M)\cong E$ 且 $s_\infty(M)\cong M$，我们得到长正合序列
$$
\begin{aligned}
\cdots&\xrightarrow{\ \delta\ }H^q_c(E)\xrightarrow{\ i_*\ }H^q(S(\xi\oplus1))\\
&\xrightarrow{\ s_\infty^*\ }H^q(M)\xrightarrow{\ \delta\ }H^{q+1}_c(E)\to\cdots .
\end{aligned}
$$
现在 $s_\infty^*\circ\pi^*=(\pi\circ s_\infty)^*=\mathrm{id}$，故 $s_\infty^*$ 是满射、$\delta=0$。由正合性，$i_*$ 是单射，于是得到短正合序列
$$
0\to H^*_c(E)\xrightarrow{\ i_*\ }H^*(S(\xi\oplus1))\xrightarrow{\ s_\infty^*\ }H^*(M)\to0 . \qquad (2)
$$

**定理 21.3**（托姆同构）　设 $\xi$ 是紧流形 $M$ 上 $m$ 维有向实向量丛。则存在唯一的类 $U\in H^m_c(E)$，它在每根纤维 $\xi_p$ 上的积分为 $1$，且映射
$$
\Phi:H^q(M)\xrightarrow{\ \cong\ }H^{m+q}_c(E);\qquad \Phi(x)=(\pi^*x)\wedge U
$$
是同构。类 $U=\Phi(1)$ 称为**托姆类**（Thom class）。

*证明.* 正合序列 (2) 表明定向类 $u\in H^m(S(\xi\oplus1))$ 有形状 $u=i_*(U)$，其中 $U\in H^m_c(E)$ 是唯一确定的。第一个论断现在由定理 21.2 得出。(2) 中的同态 $i_*$ 与 $s_\infty^*$ 都是 $H^*(M)$-线性的，而定理 21.2 的最后一部分表明 $H^*_c(E)$ 是由 $U$ 生成的自由 $H^*(M)$-模。于是 $\Phi$ 是同构。$\square$

> **【推导】为什么 $s_\infty^*$ 是满射、$\delta=0$、$i_*$ 单射——这一串推理的依据逐条给出。**
>
> **（甲）$s_\infty^*$ 满。** 因为 $s_\infty^*\circ\pi^*=\mathrm{id}_{H^*(M)}$：$\pi\circ s_\infty=\mathrm{id}_M$。**一个映射若有右逆，它就是满射**。
>
> **（乙）$\delta=0$。** 正合性说 $\operatorname{Im}(s_\infty^*)=\operatorname{Ker}\delta$。由（甲），$\operatorname{Im}s_\infty^*=H^*(M)$，故 $\operatorname{Ker}\delta=H^*(M)$，即 $\delta$ 是零映射。
>
> **（丙）$i_*$ 单。** 正合性说 $\operatorname{Ker}i_*=\operatorname{Im}\delta=0$。
>
> **（丁）为什么 $i_*$ 与 $s_\infty^*$ 是 $H^*(M)$-线性的。** 因为 $i$ 与 $s_\infty$ 都"位于 $\pi$ 之上"：$i:E\hookrightarrow S(\xi\oplus1)$ 满足 $\pi_{S}\circ i=\pi_E$；而 $\pi_S\circ s_\infty=\mathrm{id}$。于是对 $x\in H^*(M)$，
> $$
> i_*\bigl(\pi_E^*(x)\wedge\alpha\bigr)=\pi_S^*(x)\wedge i_*(\alpha),\qquad
> s_\infty^*\bigl(\pi_S^*(x)\wedge\beta\bigr)=x\wedge s_\infty^*(\beta),
> $$
> 即两者都与"乘以底空间类"交换。
>
> **（戊）为什么"$H^*_c(E)$ 由 $U$ 生成的自由 $H^*(M)$-模"就推出 $\Phi$ 是同构。** 自由模意味着每个元素唯一地写成 $\pi^*(x)\wedge U$（$x\in H^*(M)$），而 $\Phi(x)=$ 那个元素。所以 $\Phi$ 是双射，且由（丁）它还是 $H^*(M)$-线性的。**注意这里"唯一性"是关键：若表示不唯一，$\Phi$ 就不是单射。**

> **【直观】托姆类的局部代表。** 在每根纤维 $\xi_p\cong\mathbb{R}^m$ 上，取一个光滑的、紧支的、积分为 $1$ 的 $m$ 形式（例如取一个紧支光滑函数乘欧氏体积形式，再归一化积分）。**如果能把这些局部的鼓包形式"整体地"粘起来，就得到托姆类 $U$ 的一个代表 $\omega$。** 粘的障碍是什么？直接用单位分解拼接局部闭代表会出现单位分解的导数项。定理 21.2 与序列 (2) 在上同调上解决了全局代表的存在性。
>
> **所以托姆类 = "整体存在的、沿纤维归一化的鼓包形式"。** 它的两条性质正是：
> - $\int_{\text{fiber}}U=1$（归一化，定义 21.1(b)）；
> - $U$ 在无穷远为零（紧支，来自定义 21.1(a)）。
>
> **而"乘以 $U$"这个操作，几何上就是"把底空间的一个 $q$ 形式，沿纤维用鼓包形式'加厚'成 $m+q$ 形式"**沿纤维积分给出左逆；定理 21.3 的同构证明还保证这是唯一的逆。

**定义 21.4**　沿用上一条定理的记号，令 $\hat e(\xi)\in H^m(M)$ 是由
$$
\Phi\bigl(\hat e(\xi)\bigr)=U\wedge U
$$
确定的类。

由于 $H^*_c(E)$ 中的乘法满足分次交换律（因为代表它的微分形式如此），当 $m$ 为奇数时 $U\wedge U=0$。于是对奇数维有向向量丛有 $\hat e(\xi)=0$。

> **【推导】为什么"$U\wedge U=0$（$m$ 奇）"——把反交换性用对地方。** 设 $\deg U=m$。分次反交换性给出
> $$
> U\wedge U=(-1)^{m\cdot m}U\wedge U=(-1)^{m}U\wedge U .
> $$
> 若 $m$ 为奇数，则 $U\wedge U=-U\wedge U$，故 $2(U\wedge U)=0$，在 $\mathbb{R}$ 上得 $U\wedge U=0$。**注意这里用到"$(-1)^{m^2}=(-1)^m$"（因为 $m^2$ 与 $m$ 同奇偶），以及系数域是 $\mathbb{R}$（特征 $\ne2$）。若在 $\mathbb{Z}/2$ 系数下这个论证失效——那时奇数维也有"Euler 类"（Stiefel–Whitney 类的最高次），这与"实系数下奇数维 Euler 类为零"是同一件事的两面。**
>
> 该论证用于总空间上 $U$ 的楔积，而不是把两个形式先限制到纤维上。用整系数时它只能推出 $2\hat e=0$。

> **【为什么】为什么用 $\hat e$ 而不用"$i_p^*(U)$"之类更直接的量？** 因为 $\hat e(\xi)$ 是**底空间上的类**（$H^m(M)$），可以积分、可以与其它示性类相乘；而 $U$ 在 $E$ 上（$E$ 是 $m+n$ 维的，不好直接用）。**$\hat e$ 的构造方式（$U\wedge U$ 再拉回）是"用托姆类造一个底空间类"的标准手法**，它在下面的三条引理中表现出与 Euler 类完全相同的性质——这就是定理 21.11（$\hat e=e$）的伏笔。
>
> **一个细节**：$\Phi(\hat e)=U\wedge U$ 说的是"$\hat e$ 是 $U^2$ 在托姆同构下的原像"。由于 $\Phi$ 是同构，$\hat e$ 存在且唯一。

## 21.4 $\hat e$ 的三条性质：引理 21.5、21.6、21.7

**引理 21.5**　设 $s:M\to E$ 是 $E$ 的任一光滑截面。则 $\hat e(\xi)=s^*(U)$。

*证明.* 由于 $s$ 是逆紧映射，它诱导同态
$$
H^*_c(E)\to H^*_c(M)=H^*(M),
$$
参见第 13 章。代表 $U$ 的闭形式 $\omega\in\Omega^m_c(E)$ 也定义了一个类 $[\omega]\in H^m(E)$。现在 $s\circ\pi:E\to E$ 与 $\mathrm{id}_E$ 同伦（利用纤维中的线性结构），故 $[\omega]=[\pi^*s^*(\omega)]$。但此时
$$
\Phi\bigl(s^*(U)\bigr)=(\pi^*s^*(U))\wedge U=[\pi^*s^*(\omega)]\wedge U=[\omega]\wedge U=U\wedge U .
$$
$\square$

> **【推导】把这条引理的每一步讲透——它是全章"最有技巧"的一步。**
>
> **（甲）为什么 $s$ 逆紧。** $s:M\to E$ 是截面，$\pi\circ s=\mathrm{id}_M$。若 $K\subseteq E$ 紧，则 $s^{-1}(K)$ 是紧集 $\pi(K)$ 的闭子集（因为 $s(p)\in K\Rightarrow p=\pi(s(p))\in\pi(K)$），而 $\pi(K)$ 紧。**所以截面的逆紧性是免费的**，这保证了 $s^*:H^*_c(E)\to H^*_c(M)$ 有定义。
>
> **（乙）为什么 $s\circ\pi\simeq\mathrm{id}_E$。** 定义同伦
> $$
> H:E\times[0,1]\to E,\qquad H(v,t)=(1-t)v+t\,s\bigl(\pi(v)\bigr) ,
> $$
> 其中"数乘"与"加法"用纤维的向量空间结构。$t=0$ 时 $H(v,0)=v$；$t=1$ 时 $H(v,1)=s(\pi(v))=(s\circ\pi)(v)$。**连续性由 $E$ 的向量丛结构（局部平凡化下就是 $\mathbb{R}^m$ 中的线性运算）保证。** 这个同伦在普通上同调上给出 $(s\circ\pi)^*=\mathrm{id}$。
>
> **（丙）为什么 $[\omega]=[\pi^*s^*\omega]$。** 由（乙），$s\circ\pi\simeq\mathrm{id}$，故
> $$
> \pi^*s^*[\omega]=(s\circ\pi)^*[\omega]=\mathrm{id}^*[\omega]=[\omega] .
> $$
> **注意这里 $s^*[\omega]$ 指"先把 $\omega$ 看作 $H^m(E)$ 的类再拉回"，与 $s^*(U)$（紧支集版本）在 $H^m(M)$ 中重合**——因为 $M$ 紧，$H^*_c(M)=H^*(M)$。
>
> **（丁）为什么 $\Phi(s^*U)=\pi^*s^*U\wedge U$。** 这就是 $\Phi$ 的定义（定理 21.3）：$\Phi(x)=\pi^*x\wedge U$，取 $x=s^*U$。
>
> **（戊）收口。** 于是 $\Phi(s^*U)=U\wedge U=\Phi(\hat e(\xi))$，由 $\Phi$ 单射得 $s^*U=\hat e(\xi)$。**注意这里"$\Phi$ 单射"是关键——它把"$E$ 上的等式"翻译成"$M$ 上的等式"。**
>
> **一句话：$\hat e(\xi)$ 就是"托姆类沿任意截面的拉回"。** 这与 Euler 类的几何定义（"零点的障碍"）已经非常接近了：**若截面 $s$ 与零截面横截相交，则 $s^*U$ 可以由 $s$ 的零点处的局部数据算出来**——这就是 21.5 节的内容。

**引理 21.6**　设 $f:N\to M$ 是紧流形间的光滑映射，$\xi$ 是 $M$ 上的有向向量丛。则 $\hat e(f^*\xi)=f^*\hat e(\xi)$。

*证明.* 有拉回图
$$
\begin{array}{ccc}
E' & \xrightarrow{\ \widehat f\ } & E\\
\big\downarrow & & \big\downarrow\\
N & \xrightarrow{\ f\ } & M
\end{array}
$$
其中 $E$ 与 $E'$ 分别是 $\xi$ 与 $f^*\xi$ 的全空间。映射 $\widehat f$ 逆紧，故定理 21.3 中的类 $U\in H^m_c(E)$ 拉回为 $U'=\widehat f^*(U)\in H^m_c(E')$。由于 $\widehat f$ 把纤维 $f^*\xi_p$ 线性有向同构地映到 $\xi_{f(p)}$，$U'$ 在纤维上的积分为 $1$。另有交换图
$$
\begin{array}{ccc}
E' & \xrightarrow{\ \widehat f\ } & E\\
\big\uparrow{\scriptstyle s'} & & \big\uparrow{\scriptstyle s}\\
N & \xrightarrow{\ f\ } & M
\end{array}
$$
其中 $s$ 与 $s'$ 是零截面。由引理 21.5，
$$
\hat e(f^*\xi)=(s')^*(U')=(s')^*\widehat f^*(U)=(\widehat f\circ s')^*(U)=(s\circ f)^*(U)=f^*s^*(U)=f^*\bigl(\hat e(\xi)\bigr).
$$
$\square$

> **【推导】这条引理看起来"显然"，实际上有三个需要确认的点。**
>
> **（甲）$\widehat f$ 为什么是真映射。** 对紧集 $K\subseteq E$，其原像是 $N\times K$ 中满足 $f(n)=\pi(v)$ 的点对 $(n,v)$。这是闭子集，因为 $M$ 是 Hausdorff 的。$N\times K$ 紧，故原像紧。
>
> **（乙）为什么 $U'$ 的纤维积分仍为 $1$。** 因为 $\widehat f$ 在每个纤维上是"线性有向同构"：$f^*\xi_p=\xi_{f(p)}$，$\widehat f$ 就是恒同。于是
> $$
> \int_{\text{fiber of }f^*\xi\text{ over }p}U'=\int_{(f^*\xi)_p}\widehat f^*U=\int_{\xi_{f(p)}}U=1
> $$
>（拉回沿纤维的积分不变，因为纤维映射是恒同）。
>
> **（丙）为什么 $s'$ 与 $s$ 构成交换图，即 $\widehat f\circ s'=s\circ f$。** 逐点验证：$s'(p)=(p,0)$（$f^*\xi$ 在 $p$ 处的零向量），$\widehat f(p,0)=(f(p),0)=s(f(p))$。**这就是"零截面的自然性"，它是 $\hat e$ 自然性的全部来源。**
>
> **一句话：$\hat e$ 的自然性 $=$ 托姆类的自然性（拉回沿纤维积分不变）$+$ 零截面的自然性。**

**引理 21.7**　若 $\xi_1,\xi_2$ 是紧流形 $M$ 上的有向实向量丛，则 $\hat e(\xi_1\oplus\xi_2)=\hat e(\xi_1)\hat e(\xi_2)$。

*证明.* 设 $\xi_\nu$ 的全空间为 $E_\nu$、丛投影为 $\pi_\nu:E_\nu\to M$、纤维维数为 $m_\nu$，并设 $U_\nu\in H^{m_\nu}_c(E_\nu)$ 由定理 21.3 给出。乘积映射
$$
\pi_1\times\pi_2:E_1\times E_2\to M\times M
$$
是 $M\times M$ 上某个 $(m_1+m_2)$ 维有向向量丛 $\xi$ 的投影，且 $\Delta^*(\xi)=\xi_1\oplus\xi_2$，其中 $\Delta:M\to M\times M$ 是对角映射。

若 $\mathrm{pr}_\nu:E_1\times E_2\to E_\nu$ 是投影，$\omega_\nu\in\Omega^{m_\nu}_c(E_\nu)$ 是代表 $U_\nu$ 的闭形式，则我们可以构造由
$$
\omega=\mathrm{pr}_1^*(\omega_1)\wedge\mathrm{pr}_2^*(\omega_2)
$$
代表的类 $U\in H^{m_1+m_2}_c(E_1\times E_2)$。若各代表的支集为 $K_1,K_2$，乘积的支集在紧集 $K_1\times K_2$ 中。由富比尼定理，$\omega$ 在 $\xi$ 的每根纤维上的积分为 $1$。设 $s_\nu:M\to E_\nu$ 是零截面，则
$$
\hat e(\xi)=(s_1\times s_2)^*(U)=\bigl[(s_1\times s_2)^*(\omega)\bigr]
=\bigl[(s_1\times s_2)^*\circ\mathrm{pr}_1^*(\omega_1)\bigr]\,\bigl[(s_1\times s_2)^*\circ\mathrm{pr}_2^*(\omega_2)\bigr].
$$
若 $p_\nu:M\times M\to M$ 记投影，则
$$
\bigl[(s_1\times s_2)^*\circ\mathrm{pr}_\nu^*(\omega_\nu)\bigr]=\bigl[p_\nu^*\circ s_\nu^*(\omega_\nu)\bigr]=p_\nu^*\bigl(\hat e(\xi_\nu)\bigr),
$$
故 $\hat e(\xi)=p_1^*(\hat e(\xi_1))\wedge p_2^*(\hat e(\xi_2))$。最后由引理 21.6，
$$
\hat e(\xi_1\oplus\xi_2)=\hat e(\Delta^*\xi)=\Delta^*\bigl(\hat e(\xi)\bigr)
=\Delta^*p_1^*(\hat e(\xi_1))\cdot\Delta^*p_2^*(\hat e(\xi_2))
=(p_1\circ\Delta)^*(\hat e(\xi_1))\cdot(p_2\circ\Delta)^*(\hat e(\xi_2))
=\hat e(\xi_1)\hat e(\xi_2).
$$
$\square$

> **【推导】为什么用 $M\times M$ 与对角映射，而不直接在 $M$ 上做？** 因为 $\xi_1\oplus\xi_2$ 的托姆类不能简单地由 $U_1,U_2$ 相乘得到——$U_1$ 与 $U_2$ 住在**不同的空间** $E_1$、$E_2$ 上。**正确的做法是把它们搬到同一个空间 $E_1\times E_2$ 上（在那里可以楔积），再用对角映射拉回 $M$。** 这条"乘积 $+$ 对角"的技巧在代数拓扑里随处可见（它把"两个丛的运算"化归为"一个丛在乘积空间上的运算"）。
>
> **（甲）为什么 $\Delta^*\xi=\xi_1\oplus\xi_2$。** 在 $p\in M$ 处，$\Delta^*\xi$ 的纤维是 $\xi_{(p,p)}=(\xi_1)_p\oplus(\xi_2)_p$（按 $\xi$ 的构造）**这就是 $\xi$ 被设计出来的目的**。
>
> **（乙）为什么富比尼给出"纤维积分为 $1$"。** $\xi$ 在 $(p,q)$ 处的纤维是 $(\xi_1)_p\oplus(\xi_2)_q$，$\omega=\mathrm{pr}_1^*\omega_1\wedge\mathrm{pr}_2^*\omega_2$ 在该纤维上的积分是
> $$
> \Bigl(\int_{(\xi_1)_p}\omega_1\Bigr)\cdot\Bigl(\int_{(\xi_2)_q}\omega_2\Bigr)=1\cdot1=1
> $$
>（富比尼定理：重积分 $=$ 累次积分；符号由 $\omega_1,\omega_2$ 的次序决定，而我们已按"先 $\xi_1$ 后 $\xi_2$"的定向取好）。
>
> **（丙）为什么 $(s_1\times s_2)^*\mathrm{pr}_\nu^*\omega_\nu=p_\nu^*s_\nu^*\omega_\nu$。** 因为 $\mathrm{pr}_\nu\circ(s_1\times s_2)=s_\nu\circ p_\nu$（逐点验证：当 $\nu=1$ 时两边都给 $s_1(p)$，当 $\nu=2$ 时两边都给 $s_2(q)$）。**函子性给出拉回的等式。**
>
> **（丁）为什么最后一步 $(p_\nu\circ\Delta)=\mathrm{id}$。** 对角映射与投影的复合是恒同。于是 $\Delta^*p_\nu^*=\mathrm{id}^*=\mathrm{id}$，式子化为 $\hat e(\xi_1)\hat e(\xi_2)$。

> **【为什么】这三条引理加起来说明了什么？** 它们说明 $\hat e$ 满足**Euler 类的公理**（定理 19.8）：自然性（21.6）、对 Whitney 和可乘（21.7）、以及一个归一化条件（由例 21.10 提供）。**而公理化的 Euler 类是唯一的（差一个常数倍），于是**
> $$
> \hat e(\xi)=a^{m/2}e(\xi)\qquad(m=\operatorname{rank}\xi\text{ 为偶数}) \qquad (3)
> $$
> 对某个常数 $a$ 成立（$m$ 是丛的秩）。**定理 21.11 将证明 $a=1$。**
>
> **这个"公理唯一性"的论证模式值得记住**：要证两个示性类相等，不必逐个丛验证，只需验证它们满足同一组公理，再检查一个"标准例子"上的归一化常数。**这是第 18 章建立陈类公理化时就已经用过的套路，本章只是把它用在 Euler 类上。**

## 21.5 截面的零点、局部指标与三条主定理

在第 11 章我们定义了具有孤立奇点的切向量场的**局部指标**，在第 12 章证明了**庞加莱–霍普夫定理**：局部指标之和等于流形的 Euler 示性数。现在把这些概念推广到闭定向光滑流形 $M$ 上任一有向向量丛 $\xi$ 的截面，只要 $\dim\xi=\dim M=m$。

设 $E=E(\xi)$ 是全空间、$\pi:E\to M$ 是丛投影。令 $s_0:M\to E$ 是 $\xi$ 的**零截面**，它把每个 $p\in M$ 对应到纤维 $\xi_p$ 的原点。再设 $s:M\to E$ 是另一个光滑截面。由于 $s$ 与 $s_0$ 都有单侧逆（$\pi\circ s=\pi\circ s_0=\mathrm{id}_M$），微分 $D_ps$ 与 $D_ps_0$ 都是从 $T_pM$ 出发的单射；在零点处两者有同一值域切空间。

**定义 21.8**（横截性与局部指标）　设 $p\in M$ 是 $s$ 的零点（奇点），即 $s(p)=s_0(p)$。若
$$
D_ps(T_pM)\cap D_ps_0(T_pM)=0, \qquad (4)
$$
则称 $s$ 在 $p$ 处**横截于** $s_0$；若这对 $s$ 的所有零点都成立，则称 $s$ **横截于** $s_0$。

切空间 $T_{s_0(p)}E$ 是零截面的切空间 $D_ps_0(T_pM)$ 与纤维 $\xi_p$ 在 $s_0(p)$ 处的切空间（自然等同于 $\xi_p$ 本身）的直和，换言之
$$
T_{s_0(p)}E\cong T_pM\oplus\xi_p .
$$
在这个等同下，(4) 等价于说 $D_ps(T_pM)$ 是某个线性同构 $A:T_pM\to\xi_p$ 的**图像**。两个向量空间都已定向；定义**局部指标** $\iota(s;p)$ 为 $+1$（若 $A$ 保持定向）、$-1$（若不然）。在 $\xi=\tau_M$（切丛）的特殊情形，这与定义 11.16 一致（参见引理 11.20）。

给定 $\xi$ 在 $U$ 上的有向局部平凡化 $\xi|_U\cong U\times\mathbb{R}^m$，我们可以把 $s$ 在 $U$ 上的限制与光滑映射 $F:U\to\mathbb{R}^m$ 等同。则 $A:T_pM\to\xi_p$ 对应于 $D_pF:T_pM\to\mathbb{R}^m$，而 (4) 变成「$D_pF$ 是同构」。于是 $\iota(s;p)=\pm1$，符号取决于 $D_pF$ 的定向行为。**逆函数定理**表明 $F$ 在 $p$ 处是局部微分同胚。特别地，(4) 迫使 $p$ 是 $s$ 的**孤立**零点。若 $s:M\to E$ 横截于零截面，则 $s$ 的零点个数有限（因为假设 $M$ 紧）。

> **【推导】把"$T_{s_0(p)}E\cong T_pM\oplus\xi_p$"与"图像"这两句话落实。**
>
> **（甲）为什么 $D_ps$ 与 $D_ps_0$ 是单射。** 由 $\pi\circ s=\mathrm{id}_M$，链式法则给出 $D_{s(p)}\pi\circ D_ps=\mathrm{id}_{T_pM}$，故 $D_ps$ 有左逆、从而是单射（$s_0$ 同理）。
>
> **（乙）为什么 $T_{s_0(p)}E=D_ps_0(T_pM)\oplus\xi_p$。** 向量丛的局部模型是 $U\times\mathbb{R}^m\to U$。在 $(p,0)$ 处，
> $$
> T_{(p,0)}(U\times\mathbb{R}^m)=T_pU\oplus\mathbb{R}^m=T_pU\oplus(\text{fiber at }p),
> $$
> 而零截面的微分 $D_ps_0$ 把 $T_pU$ 送到第一个因子（$v\mapsto(v,0)$）。**所以"零截面的切空间"与"纤维的切空间"确实是直和的两个因子**——这是向量丛特有的性质（一般纤维丛没有零截面，也就没有这个分裂）。
>
> **（丙）为什么 (4) 等价于图像条件。** 由于 $\pi\circ s=\mathrm{id}$，在 $T_{s_0(p)}E\cong T_pM\oplus\xi_p$ 中有 $D_ps(v)=(v,Av)$，其中 $A$ 是它的竖直分量。这个图像与 $T_pM\oplus0$ 的交等同于 $\ker A$。因此 (4) 等价于 $A$ 单射；两边维数相同，故 $A$ 是同构。

> **（丁）为什么"$A$ 保持定向"给出 $\pm1$。** $A$ 是两个 $m$ 维有向空间之间的同构，其行列式（相对于有向基）非零，符号即定向行为。**这个 $\pm1$ 与第 11 章切向量场的指标是同一个东西**：切向量场的零点指标定义为 $D_pX$ 的行列式符号（当 $D_pX$ 非奇异时），而现在 $X$ 就是 $s$、$D_pX$ 就是 $A$。
>
> **（戊）为什么 $p$ 是孤立零点。** 在局部平凡化下 $s$ 就是 $F$，而 $D_pF$ 可逆；由逆函数定理，$F$ 在 $p$ 附近是微分同胚、从而只有 $p$ 一个零点。**注意这只在横截的情形成立**：若 $D_pF$ 奇异，零点可能成片出现（例如恒零截面）。
>
> **（己）为什么零点有限。** 每个零点是孤立的，而 $M$ 紧：若零点无穷多，则它们有聚点 $p^*$，由连续性 $s(p^*)=s_0(p^*)$，与"$p^*$ 是孤立零点"矛盾。

**定理 21.9**　在上述情形下，若 $s$ 横截于零截面，则
$$
I\bigl(\hat e(\xi)\bigr)=\sum_p\iota(s;p), \qquad (5)
$$
其中求和跑遍 $s$ 的零点，$I:H^m(M)\to\mathbb{R}$ 是积分同态。

> **【为什么】这条定理就是"Euler 类 $=$ 零点的障碍"的精确陈述。** 左边 $I(\hat e(\xi))=\int_M\hat e(\xi)$ 是一个**整体**的数；右边是**局部**的 $\pm1$ 之和。定理说两者相等。**这意味着**：
> - 若 $s$ 有零点，则右边的和（带符号）恰好算出左边；
> - 若 $\xi$ 有处处非零的截面，则右边为空和 $=0$，故 $\int\hat e(\xi)=0$；**特别地，若 $I(\hat e)\ne0$，则任何截面必有零点**——这就是"$\hat e$ 是存在非零截面的障碍"。
>
> **这个"局部 $=$ 整体"的等式，是本书所有指标定理的原型**（庞加莱–霍普夫、高斯–博内都是它的特例）。证明放在 21.6 节（在那里选取适合换元计算的托姆类代表），但定理的**用法**现在就可以看：例 21.10 算一个标准情形，定理 21.11 用它定出常数 $a$，定理 21.12 将它与庞加莱–霍普夫合用。

**例 21.10**　设 $H$ 是 $\mathbb{CP}^1$ 上的典范复线丛，$H^*$ 是它的对偶，$\xi=(H^*)_\mathbb{R}$ 是带复定向的底层实平面丛。$H$ 是平凡复秩二丛的子丛：
$$
E(H)=\bigl\{(L;z)\mid L\in\mathbb{CP}^1,\ z\in L\bigr\}\subset\mathbb{CP}^1\times\mathbb{C}^2
$$
（参见例 17.9）。对偶地，存在从对偶乘积丛到 $H^*$ 的满射，而我们取 $s:\mathbb{CP}^1\to E(H^*)$ 为「对偶乘积丛中由线性形式 $\sigma:\mathbb{C}^2\to\mathbb{C}$、$\sigma(w_0,w_1)=w_1$ 给出的常截面」的像。用 $\mathbb{CP}^1$ 上的齐次坐标说，$s([z_0,z_1])$ 就是 $\sigma$ 在 $H$ 中纤维 $\operatorname{span}_\mathbb{C}(z_0,z_1)$ 上的限制。$s$ 的唯一零点是 $p_0=[1,0]$。在坐标卡 $U_0=\{[1,z]\mid z\in\mathbb{C}\}$ 上，$H$ 有平凡化
$$
U_0\times\mathbb{C}\to H;\qquad ([1,z],a)\longmapsto\bigl([1,z],(a,az)\bigr).
$$
在对偶平凡化中，我们发现 $s|_{U_0}$ 对应于函数 $U_0\to\mathbb{C}$，它把 $[1,z]$ 送到 $z$；因此用局部坐标说，$s$ 就是恒同映射。由此可见 $s$ 在 $p_0$ 处横截于零截面，且 $\iota(s;p_0)=1$。由定理 21.9 我们断言 $I(\hat e(\xi))=1$。

> **【推导】逐点核对例 21.10。**
>
> **（甲）$s$ 的局部表达式为什么是 $z\mapsto z$。** 在 $U_0$ 上，$H$ 的纤维是 $\operatorname{span}_\mathbb{C}(1,z)\subset\mathbb{C}^2$，用平凡化 $a\mapsto(a,az)$ 把 $\mathbb{C}$ 等同到它上面。线性形式 $\sigma(w_0,w_1)=w_1$ 在 $(a,az)$ 上取值 $az$。**所以在平凡化下，$s$ 的纤维坐标是**
> $$
> s([1,z])=az\big|_{a=1}=z ,
> $$
> 即"$z\mapsto z$"。（对偶丛的平凡化与之对偶，坐标同样是 $z$。）
>
> **（乙）零点。** $z=0$ 即 $[1,0]=p_0$。另一个坐标卡 $U_1=\{[w,1]\}$ 上，用 $[w,1]$ 与 $w=1/z$，$\sigma$ 的对应函数是 $1$（常数），故在 $U_1$ 上 $s$ 没有零点。**所以唯一零点是 $p_0$。**
>
> **（丙）横截性与指标。** 在坐标 $z$ 下 $s$ 是恒同映射，$D_{p_0}s$ 就是 $\mathbb{R}^2\to\mathbb{R}^2$ 的恒同（把 $\mathbb{C}$ 看作 $\mathbb{R}^2$），行列式 $=1>0$，故 $\iota=+1$。**更直接地**：$D_{p_0}s$ 与零截面的微分横截相交（因为 $z\mapsto z$ 的图像与零截面只交于原点且横截）。
>
> **（丁）所以 $I(\hat e(\xi))=\sum\iota=1$**。**这个"$1$"就是后面定出 $a=1$ 的那个归一化常数——它是 Euler 类理论的"单位 $1$"。**

**定理 21.11**　对紧流形上的定向偶秩实向量丛，$\hat e(\xi)=e(\xi)$。

*证明.* 由上面的 (3) 已知 $\hat e(\xi^{2m})=a^me(\xi^{2m})$ 对某个常数 $a$ 成立（这里 $2m$ 是丛的秩）；只需证明 $a=1$。对 $\xi_2=(H^*)_\mathbb{R}$，上一个例子表明 $I(\hat e(\xi_2))=1$。另一方面，$e(\xi_2)=c_1(H^*)$（定理 19.6(i)），而由定理 18.4 与性质 18.11(b)，$I(c_1(H^*))=1$。由于 $I$ 是单射，此情形下 $e(\xi_2)=\hat e(\xi_2)$，故 $a=1$。

若秩 $m$ 为奇数，则定义 21.4 给出实系数 Euler 类 $\hat e(\xi)=0$；它可用来把第 19 章的偶秩定义扩展到奇秩，因此 (5) 中的指标和总是为零。若 $\xi$ 具有处处非零的截面，则按第 19 章 §19.8，$e(\xi)=0$。人们常说 **$\hat e(\xi)$ 是 $\xi$ 存在非零截面的障碍**。注意"非零截面"等价于分裂 $\xi\cong\xi'\oplus\varepsilon^1_M$：事实上，取 $\xi$ 上的内积，并令 $\xi'$ 为 $\xi$ 中由 $s$ 生成的直线所构成的平凡子丛的正交补即可。$\square$

> **【推导】"$I$ 是单射"为什么成立，以及为什么只需一个归一化例子就能定出 $a$。**
>
> **（甲）$I$ 单射。** 对 $M=\mathbb{CP}^1$ 有 $H^2(\mathbb{CP}^1)=\mathbb{R}$，而 $I:H^2(\mathbb{CP}^1)\to\mathbb{R}$ 把生成元送到 $\int_{\mathbb{CP}^1}$ 的积分值，这个值非零（定向流形上基本类的积分不为零）。**一维空间上的非零线性映射是同构，特别地是单射**。
>
> **（乙）为什么 $I(c_1(H^*))=1$。** 第 18 章在复定向下算出 $I(c_1(H))=-1$，而 $c_1(H^*)=-c_1(H)$，所以对偶线丛的第一陈数为 $+1$。**这一步就是"Euler 类理论的单位 $1$"的来源。**
>
> **（丙）为什么"两个类积分相同 $+$ $I$ 单射"就给出相等。** $I(e(\xi_2))=I(\hat e(\xi_2))=1$，故 $I(e-\hat e)=0$；由 $I$ 单射得 $e=\hat e$。
>
> **（丁）为什么由此得 $a=1$。** 由 (3)，$\hat e(\xi_2)=a\,e(\xi_2)$（此时秩为 $2$，秩的一半是 $1$）。而 $\hat e(\xi_2)=e(\xi_2)\ne0$，故 $a=1$。
>
> **（戊）非零截面为何使类消失。** 选一个丛度量。底空间紧、截面处处非零，故其范数有正的下界；托姆类代表的支集紧，故其纤维范数有上界。把截面放大足够多就能避开代表的支集，拉回形式为零。由引理 21.5，得到整个类 $\hat e(\xi)=0$，无需依赖顶次的积分同构。

**定理 21.12**　对任一闭定向光滑流形 $M$，
$$
I\bigl(e(\tau_M)\bigr)=\chi(M).
$$

*证明.* 我们只需把定理 21.9 用在 $\xi=\tau_M$ 上，取 $s$ 为关于某个 Morse 函数的**类梯度向量场** $X$（参见定义 12.7）。引理 12.8 的证明表明 $X$ 横截于零截面，且 (5) 中的和等于 $\operatorname{Index}(X)$。庞加莱–霍普夫定理完成证明。$\square$

> **【推导】把这条证明的两个"引用"展开，看清它到底用了什么。**
>
> **（甲）"类梯度向量场"是什么。** 设 $f:M\to\mathbb{R}$ 是 Morse 函数（临界点非退化），$X=\operatorname{grad}f$（关于某黎曼度量）。则 $X$ 的零点恰是 $f$ 的临界点，而 $D_pX=g_p^{-1}\operatorname{Hess}_p f$，即用度量把 Hessian 的一个指标变成向量，非退化 $\Rightarrow$ 可逆。**所以 $X$ 自动横截于零截面，指标 $\iota(X;p)=\operatorname{sign}\det(\operatorname{Hess}_pf)$，即 Morse 指标给出的 $(-1)^{\text{number of negative eigenvalues}}$。** 这就是引理 12.8 的内容（原书在那里证过一次）。
>
> **（乙）为什么 $\sum_p\iota(X;p)=\operatorname{Index}(X)$。** 第 12 章把 $\operatorname{Index}(X)$ 定义为全部零点局部指标之和；这里 $X$ 的零点就是 $f$ 的临界点，故两者相等。
>
> **（丙）为什么 $\operatorname{Index}(X)=\chi(M)$。** 这就是**庞加莱–霍普夫定理**（第 12 章）：闭定向流形上有孤立零点的向量场，其指标和等于 $\chi(M)$。（Morse 理论给出另一个证明：$\chi(M)=\sum_k(-1)^k(\text{of index }k\text{ critical points})$，与上面的 $\sum\iota$ 相同。）
>
> **（丁）把三者串起来**：
> $$
> I(e(\tau_M))\overset{21.11}{=}I(\hat e(\tau_M))\overset{21.9}{=}\sum_p\iota(X;p)=\operatorname{Index}(X)\overset{\text{P-H}}{=}\chi(M) .
> $$
> **这条链就是"Euler 类的积分 $=$ Euler 示性数"。** 注意每一环都用了一个不同的定理：托姆类与 Euler 类相等（21.11）、指标公式（21.9）、庞加莱–霍普夫（第 12 章）。**全书的技术在这里第一次全部串起来。**

把前两条定理结合起来，就得到经典高斯–博内定理在闭定向偶数维光滑流形上的推广。

**定理 21.13**（广义高斯–博内公式）
$$
\int_M\operatorname{Pf}\Bigl(\frac{-F^\nabla}{2\pi}\Bigr)=\chi(M^{2n}),
$$
其中 $F^\nabla$ 是 $M^{2n}$ 的切丛上**任一**度量联络的曲率。

> **【推导】为什么这条公式是定理 21.12 的"几何版本"——把 Chern–Weil 那一环补上。**
>
> **（甲）Euler 形式。** 第 17–19 章对带度量联络 $\nabla$ 的有向 $2n$ 维实丛构造了**Euler 形式**
> $$
> e(\nabla)=\operatorname{Pf}\Bigl(\frac{-F^\nabla}{2\pi}\Bigr)\in\Omega^{2n}(M),
> $$
> 其中 $F^\nabla$ 是曲率 2 形式（局部是 $\mathfrak{so}(2n)$-值矩阵），$\operatorname{Pf}$ 是**普法夫量**（pfaffian）：对反对称矩阵 $A$，
> $$
> \operatorname{Pf}(A)=\frac{1}{2^nn!}\sum_{\sigma\in S_{2n}}\operatorname{sign}(\sigma)a_{\sigma(1)\sigma(2)}\cdots a_{\sigma(2n-1)\sigma(2n)},
> $$
> 它满足 $\operatorname{Pf}(A)^2=\det(A)$，在保定向的正交变换下不变，反定向时变号。
>
> **（乙）Chern–Weil 定理（第 19 章）说：$e(\nabla)$ 是闭形式，且它的上同调类不依赖 $\nabla$ 的选取，恰等于 Euler 类 $e(\tau_M)$。** 于是
> $$
> \int_Me(\tau_M)=\int_M\operatorname{Pf}\Bigl(\frac{-F^\nabla}{2\pi}\Bigr) .
> $$
> **（丙）把（乙）与定理 21.12 合起来即得定理 21.13**。
>
> **（丁）为什么"任一联络"都行？** 因为 $e(\nabla)$ 的上同调类与联络无关（Chern–Weil），同一个类的不同闭形式代表具有相同积分。**这就是公式的威力：左边可选任意度量联络；曲面上常取列维–奇维塔联络来直接得到高斯曲率，右边是拓扑不变量。**
>
> **（戊）$n=1$ 的情形是经典高斯–博内。** 曲面上取列维–奇维塔联络，$F^\nabla$ 是 $2\times2$ 反对称矩阵值 $2$ 形式，$\operatorname{Pf}(F)=F_{12}$，于是
> $$
> \operatorname{Pf}\Bigl(\frac{-F}{2\pi}\Bigr)=\frac{1}{2\pi}K\,\mathrm{d}A
> $$
> （$K$ 是高斯曲率），公式变成 $\frac{1}{2\pi}\int_MK\,\mathrm{d}A=\chi(M)$——**这正是经典的 $\int K\,\mathrm{d}A=2\pi\chi$。** 所以定理 21.13 名副其实地"推广"了高斯–博内。
>
> **（己）符号核对。** 例 19.5 在原书的矩阵约定下有 $F_{12}=-K\,\mathrm dA$，所以 $\operatorname{Pf}(-F/(2\pi))=K\,\mathrm dA/(2\pi)$。在单位球面上积分等于 $4\pi/(2\pi)=2$。若改变曲率或 Pfaffian 的约定，相应的归一化也须一致改变。

> **【为什么】定理 21.13 为什么被称为全书的"汇合点"？** 因为它把两条**完全独立**的路线钉在一起：
>
> **路线一（拓扑）：** 零点 $\to$ 局部指标 $\to$ 指标和（第 11–12 章）$\to$ 庞加莱–霍普夫 $\to\chi(M)$。
>
> **路线二（几何）：** 度量 + 联络 $\to$ 曲率 $F^\nabla$ $\to$ 普法夫量 $\to$ 闭形式 $\to$ 积分。
>
> 而托姆同构（本章）证明两者给出同一个数。**这就是"局部曲率的积分 $=$ 整体拓扑"的精确含义**，也是本书书名《从微积分到上同调》的最终兑现：**从微积分（曲率、积分）出发，终点是同调（$\chi$、示性类）。**
>
> **对你的目标（相空间拓扑）而言**，这条公式是最实用的一条：**你可以在闭定向偶数维相空间的切丛上，用度量联络算 $\int\operatorname{Pf}(-F/2\pi)$，得到的必然是 Euler 示性数**；反过来，若你已知 $\chi$，就得到关于曲率积分的一个约束。**双向可用。**

## 21.6 定理 21.9 的证明

本节余下的部分用于证明定理 21.9。设 $p_1,\ldots,p_k$ 是 $s$ 的零点。我们首先构造代表 $U\in H^m_c(E)$ 的闭形式 $\omega\in\Omega^m_c(E)$，以及 $\xi$ 在零点的不相交开邻域 $V_1,\ldots,V_k$ 上的局部平凡化。设 $E_{V_i}$ 是 $V_i$ 在 $E$ 中的原像，并定义 $f_i:E_{V_i}\to\mathbb{R}^m$ 为平凡化 $E_{V_i}\cong V_i\times\mathbb{R}^m$ 与到 $\mathbb{R}^m$ 的投影的复合。

**引理 21.14**　在上述情形下，可选托姆类的闭代表 $\omega$ 及有向平凡化，使得
$$
\omega|_{E_{V_i}}=f_i^*(\omega_i),\qquad 1\le i\le k,
$$
其中 $\omega_i\in\Omega^m_c(\mathbb{R}^m)$ 是满足 $\int_{\mathbb{R}^m}\omega_i=1$ 的形式。

*证明.* 设 $h:M\to M$ 是满足下述条件的映射：

（$\alpha$）$h$ 光滑同伦于 $\mathrm{id}_M$；

（$\beta$）$h$ 在 $p_i$ 的某个开邻域 $V_i$ 上取常值 $p_i$（$i=1,\ldots,k$）。

由（$\alpha$）与定理 15.21，$\xi'=h^*(\xi)$ 与 $\xi$ 保定向同构，故只需对 $\xi'$ 而非 $\xi$ 构造所需的平凡化与形式。考虑图
$$
\begin{array}{ccc}
E' & \xrightarrow{\ \widetilde h\ } & E\\
\big\downarrow{\scriptstyle\pi'} & & \big\downarrow{\scriptstyle\pi}\\
M & \xrightarrow{\ h\ } & M
\end{array}
$$
其中 $E=E(\xi)$、$E'=E(\xi')$。取闭形式 $\omega\in\Omega^m_c(E)$，它在 $\xi$ 的每根纤维上的积分为 $1$。则 $\omega'=\widetilde h^*(\omega)\in\Omega^m_c(E')$ 在 $\xi'$ 的每根纤维上的积分为 $1$。由于 $h(V_i)=p_i$，有 $\widetilde h:E'_{V_i}\to\xi_{p_i}$。我们取一个有向线性同构 $\xi_{p_i}\cong\mathbb{R}^m$，并令 $\omega_i\in\Omega^m_c(\mathbb{R}^m)$ 对应该同构下 $\omega|_{\xi_{p_i}}\in\Omega^m_c(\xi_{p_i})$ 的像，$f_i$ 对应 $\widetilde h$。则
$$
\omega'|_{E'_{V_i}}=f_i^*(\omega_i),\qquad \int_{\mathbb{R}^m}\omega_i=1,\qquad 1\le i\le k,
$$
正是所需。

剩下要构造具有所述性质的 $h$。为此我们用一个光滑映射 $G:\mathbb{R}^m\times\mathbb{R}\to\mathbb{R}^m$，它满足：
$$
G(x,0)=0\quad\text{for }x\in\tfrac12D^m,\qquad
G(x,1)=x\quad\text{for }x\in\mathbb{R}^m,\qquad
G(x,t)=x\quad\text{for }t\in\mathbb{R},\ x\in\mathbb{R}^m-D^m .
$$
例如可以取
$$
G(x,t)=\bigl((1-t)\rho(\|x\|)+t\bigr)x, \qquad (6)
$$
其中 $\rho:\mathbb{R}\to\mathbb{R}$ 是光滑函数，满足
$$
\rho(y)=\begin{cases}0, & y\le\tfrac12,\\ 1, & y\ge1.\end{cases}
$$
现在如下构造同伦 $F:M\times\mathbb{R}\to M$。取不相交的坐标卡 $W_i$（$1\le i\le k$）与微分同胚 $\phi_i:W_i\to\mathbb{R}^m$，使 $\phi_i(p_i)=0$，并定义
$$
F(p,t)=\begin{cases}\phi_i^{-1}\circ G\bigl(\phi_i(p),t\bigr), & p\in W_i,\\ p, & p\notin\bigcup_iW_i .\end{cases}
$$
则对 $h(p)=F(p,0)$ 有（$\alpha$）成立，而对 $V_i=\phi_i^{-1}\bigl(\tfrac12\mathring D^m\bigr)$ 有（$\beta$）成立。$\square$

> **【译注】** 原文在这个证明里把 $F(p,t)$ 的定义写成「$\phi_i^{-1}\circ F(\phi_i(p),t)$」，**右边的 $F$ 应为 $G$**——否则 $F$ 自我指涉，定义不成立。依据：上一段刚定义了 $G:\mathbb{R}^m\times\mathbb{R}\to\mathbb{R}^m$，而这里的复合必须是"先 $\phi_i$、再 $G$、再 $\phi_i^{-1}$"，量纲才对。**这是一个纯粹的印刷错误，但会让人以为定义是循环的。**

> **【推导】把 $G$ 的三个条件与 $\rho$ 的作用逐条对上，并验证 $h$ 满足（$\alpha$）（$\beta$）。**
>
> **（甲）$G(x,0)=0$ 对 $\|x\|\le\tfrac12$。** 由 (6)，$G(x,0)=\rho(\|x\|)x$；当 $\|x\|\le\tfrac12$ 时 $\rho=0$，故 $G=0$。
>
> **（乙）$G(x,1)=x$。** $G(x,1)=\bigl(0\cdot\rho+1\bigr)x=x$（系数 $(1-t)\rho+t$ 在 $t=1$ 时恒为 $1$）。
>
> **（丙）$G(x,t)=x$ 对 $\|x\|\ge1$。** 此时 $\rho=1$，系数 $(1-t)\cdot1+t=1$，故 $G=x$。
>
> **（丁）为什么这三个条件恰好给出（$\alpha$）（$\beta$）。**
> - $F(p,1)=\phi_i^{-1}(G(\phi_i(p),1))=\phi_i^{-1}(\phi_i(p))=p$ 对 $p\in W_i$；对 $p\notin\cup W_i$ 显然。**故 $F(\cdot,1)=\mathrm{id}_M$，即 $F$ 是从 $h=F(\cdot,0)$ 到 $\mathrm{id}$ 的同伦**（这正是（$\alpha$））。
> - $h(p)=F(p,0)=\phi_i^{-1}(G(\phi_i(p),0))$；当 $p\in V_i=\phi_i^{-1}(\tfrac12\mathring D^m)$ 时 $\|\phi_i(p)\|<\tfrac12$，故 $G(\phi_i(p),0)=0$，于是 $h(p)=\phi_i^{-1}(0)=p_i$ 为常值（这正是（$\beta$））。
>
> **（戊）$F$ 光滑吗？** 在 $\bigcup W_i$ 内部与外部各自光滑；在边界处需要"拼得上"。**关键观察**：若 $p$ 位于 $W_i$ 中闭单位球原像之外，则 $\|\phi_i(p)\|>1$；闭单位球的原像紧含于 $W_i$，此时 $\rho=1$、$G(\phi_i(p),t)=\phi_i(p)$，故 $F(p,t)=\phi_i^{-1}(\phi_i(p))=p$——**与"外部定义"一致**。所以 $F$ 光滑（这也是为什么 $G$ 要在 $\|x\|\ge1$ 上取恒同）。
>
> **（己）为什么需要"$h$ 常值于 $V_i$"这个看似奇怪的构造。** 因为要**把"零点附近的丛"平凡化成一个标准的 $\mathbb{R}^m$**。$h$ 把 $V_i$ 整个压到 $p_i$，于是 $h^*\xi$ 在 $V_i$ 上就是常丛 $\xi_{p_i}$——**这就给出一个免费的平凡化**。**代价是换了一个丛 $\xi'=h^*\xi$；但同伦不变性（定理 15.21）保证 $\xi'\cong\xi$，所以"对 $\xi'$ 证"等于"对 $\xi$ 证"。** 这是本章最巧妙的一步：**用同伦把"局部平凡化"变成"整体构造"。**

### 定理 21.9 的证明

取如引理 21.14 的数据。把 $V_i$ 换成 $p_i$ 的更小开邻域，可设 $f_i\circ(s|_{V_i})$ 把 $V_i$ 微分同胚地映到 $\mathbb{R}^m$ 的开集上。取 $p_i$ 的开邻域 $W_i$，使 $\overline W_i\subseteq V_i$。由于 $M-\bigcup_iW_i$ 与 $\operatorname{supp}_E(\omega)$ 都紧，可以找到常数 $c>0$，使伸缩后的截面 $\tilde s=cs$ 满足
$$
\operatorname{supp}_{\mathbb{R}^m}(\omega_i)\subset f_i\bigl(\tilde s(V_i)\bigr),\qquad 1\le i\le k,
$$
$$
\tilde s\Bigl(M-\bigcup_iW_i\Bigr)\cap\operatorname{supp}_E(\omega)=\varnothing .
$$
由引理 21.5，$\hat e(\xi)\in H^m(M)$ 由 $m$ 形式 $\tilde s^*(\omega)$ 代表，而它在 $M-\bigcup_i\overline W_i$ 上恒为零。由引理 21.14，
$$
\tilde s^*(\omega)|_{V_i}=\bigl(f_i\circ(\tilde s|_{V_i})\bigr)^*(\omega_i),
$$
可取各 $V_i$ 连通。映射 $f_i\circ(\tilde s|_{V_i})$ 是从 $V_i$ 到 $\mathbb{R}^m$ 中含 $\operatorname{supp}_{\mathbb{R}^m}(\omega_i)$ 的开集的微分同胚。这个微分同胚保持还是反转定向，取决于 $\iota(\tilde s;p_i)=\iota(s;p_i)=\pm1$ 的值。公式 (5) 由下述计算得出：
$$
\begin{aligned}
I\bigl(\hat e(\xi)\bigr)&=\int_M\tilde s^*(\omega)=\sum_{i=1}^{k}\int_{V_i}\bigl(f_i\circ(\tilde s|_{V_i})\bigr)^*(\omega_i)\\
&=\sum_{i=1}^{k}\iota(s;p_i)\int_{\mathbb{R}^m}\omega_i=\sum_{i=1}^{k}\iota(s;p_i) . \qquad (7)
\end{aligned}
$$
$\square$

> **【推导】这五行计算里有四个"为什么"，逐个交代。**
>
> **（甲）为什么可以假设 $f_i\circ(s|_{V_i})$ 是微分同胚。** 由横截性，$D_{p_i}(f_i\circ s)$ 可逆；由逆函数定理，$f_i\circ s$ 在 $p_i$ 附近是局部微分同胚。**把 $V_i$ 缩小到该微分同胚的像的"原像"里**，即得。**注意这一步用掉了横截性——这是定理 21.9 假设的全部用武之地。**
>
> **（乙）为什么"伸缩"能同时满足两个条件。** 令 $\tilde s=cs$（$c>0$ 常数）。则
> - $\tilde s(V_i)=c\cdot s(V_i)$：**放大 $c$ 倍**，故只要 $c$ 足够大，就能把 $\operatorname{supp}(\omega_i)$（紧集）装进 $f_i(\tilde s(V_i))$；
> - $\tilde s(M-\cup W_i)=c\cdot s(M-\cup W_i)$：而 $s$ 在 $M-\cup W_i$ 上**没有零点**（零点都在 $W_i$ 里），故 $s(M-\cup W_i)$ 是紧集且不经过零截面；放大 $c$ 足够大后，它就离开 $\operatorname{supp}_E(\omega)$（后者紧）。
>
> **关键**：$\tilde s$ 与 $s$ 只差一个正数因子，故**横截性、局部指标的符号都不变**（$\iota(\tilde s;p_i)=\iota(s;p_i)$）。**这就是为什么允许"伸缩"：它不改变任何要计算的量，只改变支集的位置。**
>
> **（丙）为什么 $\tilde s^*(\omega)$ 在 $M-\cup\overline W_i$ 上恒为零。** 因为 $\tilde s(M-\cup W_i)\cap\operatorname{supp}(\omega)=\varnothing$，即 $\omega$ 在 $\tilde s$ 的像上为零，故拉回为零（在闭包上也一样，由连续性）。
>
> **（丁）为什么积分可以拆成各 $V_i$ 上的和。** 因为 $\tilde s^*(\omega)$ 的支集含在 $\bigcup_i\overline W_i\subseteq\bigcup_iV_i$ 中，而 $V_i$ 互不相交。
>
> **（戊）为什么每个 $\int_{V_i}(f_i\circ\tilde s)^*\omega_i=\iota(s;p_i)\int_{\mathbb{R}^m}\omega_i$。** 这是**换元公式**：若 $g:V_i\to\mathbb{R}^m$ 是保持定向的微分同胚，则 $\int_{V_i}g^*\omega_i=\int_{g(V_i)}\omega_i=\int_{\mathbb{R}^m}\omega_i$（因为 $\omega_i$ 的支集在 $g(V_i)$ 内）；若 $g$ 反转定向，则多一个负号。**而"保持/反转定向"正是 $\iota$ 的定义。**
>
> **（己）合起来**：$I(\hat e(\xi))=\sum_i\iota(s;p_i)\cdot1=\sum_i\iota(s;p_i)$。**这就证明了定理 21.9。**

> **【证明在这里用到的性质】** 一方面 $U$ 是整体闭类，另一方面引理 21.14 允许在每个零点附近选用由纤维拉回的代表。引理 21.5 先得到 $\hat e(\xi)=s^*U$，局部换元再给出指标公式。与曲率类的比较在定理 21.11 中使用这个公式。

## 21.7 Gysin 序列：托姆同构的另一个面孔

托姆同构还有一个常用形式，即**球丛的 Gysin 序列**。它不是原书的独立定理，而由球盘对的正合序列和托姆同构导出，但因为用途极广（第 16 章算球丛上同调时用过），这里补上。

设 $\xi$ 是闭流形 $M$ 上正秩 $m$ 的定向实丛，$S(\xi)\to M$ 是其单位球丛（纤维 $S^{m-1}$），$D(\xi)\to M$ 是单位球盘丛（纤维 $D^m$），$\partial D(\xi)=S(\xi)$。把命题 13.11 用在紧对 $(D(\xi),S(\xi))$ 上，并用托姆同构识别 $H^*_c(\mathring D(\xi))\cong H^*_c(E)\cong H^{*-m}(M)$，得到

**定理（Gysin 序列）**　存在长正合序列
$$
\cdots\to H^{q-m}(M)\xrightarrow{\ \cup e(\xi)\ }H^q(M)\xrightarrow{\ \pi^*\ }H^q\bigl(S(\xi)\bigr)\xrightarrow{\ \ }\ H^{q-m+1}(M)\to\cdots
$$
其中 $\cup e(\xi)$ 是"乘以 Euler 类"。

> **【推导】用球盘对推导 Gysin 序列，并说明为什么那个映射是"乘以 $e(\xi)$"。**
>
> **（甲）从球盘对出发。** 命题 13.11 对紧对 $(D(\xi),S(\xi))$ 给出
> $$
> \begin{aligned}
> \cdots\to H^q_c(\mathring D(\xi))&\xrightarrow{\ i_*^{\mathrm{open}}\ }H^q(D(\xi))\\
> &\xrightarrow{\ j^*\ }H^q(S(\xi))\xrightarrow{\ \delta\ }H^{q+1}_c(\mathring D(\xi))\to\cdots
> \end{aligned}
> $$
> 其中 $\mathring D(\xi)=D(\xi)-S(\xi)$ 是"开球盘丛"，径向映射 $v\mapsto v/\sqrt{1+\|v\|^2}$ 给出 $E(\xi)$ 到它的逐纤维微分同胚。
>
> **（乙）三处识别。**
> - $H^q(D(\xi))\cong H^q(M)$：因为 $D(\xi)\simeq M$（球盘可缩，故 $D(\xi)\to M$ 是同伦等价）。
> - $H^q_c(\mathring D(\xi))\cong H^q_c(E)\cong H^{q-m}(M)$：托姆同构。
> - 映射 $j^*$ 就是 $\pi^*$（球丛投影限制在边界上）。
>
> **（丙）第一个映射是什么？** 它是复合
> $$
> H^{q-m}(M)\xrightarrow{\ \Phi\ }H^q_c(E)\xrightarrow{\ (\text{iso})^{-1}\ }H^q_c(\mathring D)\xrightarrow{\ i_*^{\mathrm{open}}\ }H^q(D)\xrightarrow{\ \cong\ }H^q(M) .
> $$
> 由托姆同构 $\Phi(x)=\pi^*x\wedge U$，而 $i_*^{\mathrm{open}}$ 是"把紧支类看作普通类"，最后的同构是"沿 $D\simeq M$ 的拉回"。**合起来，这就是"乘以 Euler 类"**：几何上，$i_*^{\mathrm{open}}$ 把"紧支于内部的鼓包形式"变成"整个球盘上的形式"，而后者拉回 $M$ 上就是 $s^*U=e(\xi)$ 乘以 $x$。**严格证明要用 $e(\xi)=s_0^*U$（$s_0$ 零截面）与 $\pi^*$ 的相容性；结论是**
> $$
> H^{q-m}(M)\ni x\ \longmapsto\ x\cup e(\xi)\in H^q(M) .
> $$
> **（丁）于是得到 Gysin 序列**。
>
> **（戊）应用举例：$S^1$-丛（$m=2$）。** 此时
> $$
> \cdots\to H^{q-2}(M)\xrightarrow{\ \cup e\ }H^q(M)\xrightarrow{\ \pi^*\ }H^q(S(\xi))\xrightarrow{\ \ }\ H^{q-1}(M)\to\cdots
> $$
> 知道 $H^*(M)$ 的环和 $e(\xi)$ 后，可由各乘法映射的核和余核算出 $H^*(S(\xi))$ 的分次向量空间；乘法还需进一步论证。
>
> **（己）Gysin 与托姆的关系，一句话**：**Gysin 序列 $=$ 托姆同构 $+$ 球盘对的 LES。** 前者由后者导出；但它在计算中比托姆同构更常用，因为它把"未知的球丛上同调"夹在"已知的底空间上同调"之间（正合序列的夹逼）。

> **【沿纤维积分】** Gysin 序列中从 $H^q(S(\xi))$ 到 $H^{q-m+1}(M)$ 的映射，在相容的符号约定下由沿球面纤维积分给出。固定每根球面为相应有向球盘的边界，使用延拓代表的外微分和纤维上的斯托克斯定理即可得到这个关系。连接同态与沿纤维积分若采用不同的分次符号，只相差相应的符号，正合性不变。

## 21.8 【补充】用全书工具研究相空间

设 $M$ 是光滑相空间，$X$ 是自治系统的向量场。先记录流形的维数、连通分支、紧致性、边界与定向。需要使用向量丛时，再记录其秩与纤维定向。

1. **上同调。** 当 $M$ 的连通分支有限时，$\dim H^0(M)$ 等于分支数。可用已知空间的同伦模型、迈耶–菲托里斯序列或乘积公式计算 $H^*(M)$。比较上同调及其乘法可排除某些同伦等价。能量面的光滑性首先要检查能量值是否为正则值。
2. **Euler 示性数。** 在有限型情形可用贝蒂数或有限胞腔交错求和。对闭流形，有孤立零点的切向量场的指标和等于 $\chi(M)$；若零点非退化，可由线性化行列式的符号逐个计算。若 $\chi(M)\ne0$，每个光滑向量场至少有一个零点。零点的具体数目、位置和稳定性还取决于向量场。
3. **示性类。** 先指定一个向量丛，再谈它的示性类。例如 $e(TM)\ne0$ 排除处处非零的向量场；偶数秩定向实丛可用度量联络的曲率计算 Euler 类。丛是否可定向由模 $2$ 的 $w_1$ 检测。闭辛流形有 $[\omega]^n\ne0$，因为辛体积 $\omega^n/n!$ 的积分为正，所以其正次数 $[\omega]^j$（$1\le j\le n$）都是非零的。
4. **托姆同构与对偶。** 有向法丛的托姆类给出子流形对偶类的代表；Gysin 序列可以计算定向球丛的上同调群。相交数非零时，代表相应同调类的闭子流形不能彼此分离。

> **【守恒量与闭形式】** $H^1(M)$ 的非零元素对应闭而不恰当的 $1$ 形式，因而在某个闭链上有非零周期。这条闭链未必是一条动力系统轨道。函数 $f$ 是 $X$ 的第一积分，当且仅当 $X(f)=\mathrm df(X)=0$；恰当性本身无法保证这个条件。
>
> **【信息的范围】** 实系数上同调看不到整系数的挠。$H^1(M;\mathbb R)$ 只能通过到加法群 $\mathbb R$ 的同态获取基本群的部分交换信息；整个上同调环仍是同伦不变量。研究具体轨道的稳定性或周期还需要向量场、守恒量等动力系统数据。

## 21.9 例子库：五个检验

> **【例子】检验一：$S^2$ 上的广义高斯–博内。** 取 $M=S^2$（$n=1$，$2n=2$），标准度量与 Levi-Civita 联络，高斯曲率 $K\equiv1$。由定理 21.13，
> $$
> \int_{S^2}\operatorname{Pf}\Bigl(\frac{-F^\nabla}{2\pi}\Bigr)=\frac{1}{2\pi}\int_{S^2}K\,\mathrm{d}A=\frac{1}{2\pi}\cdot4\pi=2=\chi(S^2),
> $$
> 而 $H^*(S^2)$ 给出 $b_0=b_2=1$，$\chi=1-0+1=2$。**同时 $e(TS^2)\in H^2(S^2)$ 的积分是 $2$，故 $e(TS^2)\ne0$——这就是毛球定理：$S^2$ 上不存在处处非零的切向量场。** 这条链把第 12 章（指标）、第 19 章（曲率）、本章（托姆）串在一起。

> **【例子】检验二：环面 $T^2$。** $K\equiv0$（平坦度量），故 $\int\operatorname{Pf}=0=\chi(T^2)$（$b_0=1,b_1=2,b_2=1$，$\chi=0$）。**而 $\chi=0$ 允许处处非零的向量场**——确实存在（常向量场）。在两个圆周因子各取一个平移向量场，还能得到环面切丛的一组全局标架。

> **【例子】检验三：平凡丛的托姆类就是"鼓包形式"。** 取 $M=\{pt\}$、$\xi=\varepsilon^m$，则 $E=\mathbb{R}^m$，托姆类 $U\in H^m_c(\mathbb{R}^m)$ 由"任意积分为 $1$ 的紧支 $m$ 形式"代表——**因为 $H^m_c(\mathbb{R}^m)=\mathbb{R}$ 一维，而"积分为 $1$"恰好把它归一化**。此时定理 21.3 说 $\Phi:\mathbb{R}\to H^m_c(\mathbb{R}^m)$ 是同构，$\Phi(1)=U$。**这是最朴素的托姆同构：$H^0(\{pt\})=\mathbb{R}$ 与 $\mathbb{R}^m$ 的紧支最高次上同调同构。**
>
> **推广**：$M$ 紧、$\xi=\varepsilon^m_M$（平凡丛），则 $U=\mathrm{pr}_2^*(u_0)$（$u_0$ 是 $\mathbb{R}^m$ 上的鼓包形式），定理 21.3 退化为
> $$
> H^q(M)\cong H^{q+m}_c(M\times\mathbb{R}^m)\cong H^q(M)\otimes H^m_c(\mathbb{R}^m),
> $$
> **正是 Künneth**。

> **【例子】检验四：$S^1$ 的切丛。** $\xi=TS^1$（$m=1$，奇数维），由定义 21.4 之后的结果，$\hat e(\xi)=0$，且 $\chi(S^1)=0$。**而定理 21.9 的指标和：取 $s=$ 常向量场（无零点），空和 $=0=I(0)$**。**这个例子说明"奇数维丛 Euler 类为零"与"紧流形上可以有无零点向量场"是一致的。**

> **【例子】检验五：Hopf 丛与 Gysin。** 设 $\xi=H$（$\mathbb{CP}^1$ 上的典范线丛，作为复线丛），其底实丛 $\xi_\mathbb{R}$ 的 Euler 类 $e(\xi_\mathbb{R})=c_1(H)$，在本书的复定向与归一化下积分为 $-1$。球丛 $S(\xi_\mathbb{R})=S^3$（Hopf 丛），Gysin 序列（21.7 节，$m=2$）给出
> $$
> \cdots\to H^{q-2}(\mathbb{CP}^1)\xrightarrow{\ \cup e\ }H^q(\mathbb{CP}^1)\xrightarrow{\ \pi^*\ }H^q(S^3)\to\cdots
> $$
> 取 $q=2$：$H^0=\mathbb{R}\xrightarrow{\ \cup e\ }H^2=\mathbb{R}\xrightarrow{\ \pi^*\ }H^2(S^3)=0$，故 $\cup e$ 是满射（即 $e\ne0$）；取 $q=3$：$H^1=0\to H^3(\mathbb{CP}^1)=0\to H^3(S^3)=\mathbb{R}\to H^2(\mathbb{CP}^1)=\mathbb{R}\xrightarrow{\ \cup e\ }H^4=0$，故 $H^3(S^3)\cong\mathbb{R}$。**若先用第一陈数知道 $e\ne0$，Gysin 序列就给出 $H^1(S^3)=H^2(S^3)=0$、$H^3(S^3)\cong\mathbb R$。**

## 21.10 记号速查与三条铁律

本章的记号比第 20 章少，但仍有几处容易混。

| 记号 | 含义 | 所在空间 |
|---|---|---|
| $\xi$、$E=E(\xi)$ | 有向实丛与全空间，$m=\operatorname{rank}\xi$ | — |
| $S(\xi\oplus1)$ | 逐纤维一点紧化 $=$ 单位球丛，纤维 $S^m$ | $M$ 紧时为紧流形 |
| $s_\infty$ | 无穷远截面 $p\mapsto(0,1)$ | $M\to S(\xi\oplus1)$ |
| $u$ | 定向类，$s_\infty^*u=0$、纤维积分 $1$ | $H^m(S(\xi\oplus1))$ |
| $U$ | 托姆类，$i_*U=u$、纤维积分 $1$ | $H^m_c(E)$ |
| $\hat e(\xi)$ | 由 $\Phi(\hat e)=U\wedge U$ 定义 | $H^m(M)$ |
| $e(\xi)$ | Euler 类（第 19 章） | $H^m(M)$ |
| $\iota(s;p)$ | 截面零点处的横截零点处的局部指标 $\pm1$ | $\{+1,-1\}$ |

> **【易错点】三条铁律。**
>
> **铁律一：$u\ne U$，差一个紧支集。** $u$ 在球丛上（紧，故普通上同调 $=$ 紧支集），$U$ 在 $E$ 上（非紧，必须紧支）。**两者由 (2) 的 $i_*$ 联系：$u=i_*U$。** 若你把两者混为一谈，就会问出"为什么 $U$ 的纤维积分是 $1$ 而 $u$ 也是，却不是同一个类"——**因为在 $E$ 与球丛上"纤维"的含义不同**（$E$ 的纤维是 $\mathbb{R}^m$ 非紧，球丛的纤维是 $S^m$ 紧；后者是前者的紧化）。
>
> **铁律二："乘以 $U$"提 $m$ 次，"乘以 $e$"提 $m$ 次，不要混。** $\Phi(x)=\pi^*x\wedge U$ 把 $q$ 次提到 $m+q$ 次；$e(\xi)\in H^m(M)$ 乘上去也提 $m$ 次。**两者次数相同，但住的空间不同**（$\Phi$ 的靶是 $H^*_c(E)$，乘 $e$ 的靶是 $H^*(M)$）。**联系是定理 21.11 之后的 $\Phi(e(\xi))=U\wedge U$。**
>
> **铁律三：先固定定向。** 单独反转底流形定向或纤维定向，局部指标和会变号。反转底流形定向改变积分的符号；反转纤维定向改变 Euler 类的符号。对切丛，纤维定向由底流形定向诱导；一起反转时，每个指标及指标和都保持不变。
>
> **【原文勘误】** 例 21.10 的环境底空间是 $\mathbb{CP}^1$，不是 $\mathbb{CP}^2$，所用典范线丛见例 17.9。原书定理 21.11 的证明引用了定理 19.6(ii)，应为 (i)。引理 21.14 构造 $F$ 时，右端使用先前定义的局部映射 $G$。

## 21.11 【补充】托姆类与相交数

### 用法丛的托姆类构造庞加莱对偶代表

设 $M$ 是闭定向 $n$ 维流形，$A\subseteq M$ 是闭定向嵌入子流形，余维为 $p$。给法丛 $\nu\to A$ 取使“$TA$ 后接 $\nu$”得到 $TM|_A$ 定向的定向。取开管状邻域，把它与 $E(\nu)$ 微分同胚地识别。由沿邻域外延零，法丛的托姆类 $U_\nu\in H^p_c(E(\nu))$ 给出 $\eta_A\in H^p(M)$。

对任意闭的 $(n-p)$ 形式 $\beta$，用零截面收缩可知，$\beta$ 在邻域上的上同调类等于 $\pi_\nu^*(\beta|_A)$ 的类。两者的差在邻域内是恰当的；乘上有紧支集的闭托姆形式后，其积分由斯托克斯为零。因此按先底后纤维的约定，
$$
\int_M\beta\wedge\eta_A
=\int_{E(\nu)}\pi_\nu^*(\beta|_A)\wedge U_\nu
=\int_A\beta|_A.
$$
所以 $\eta_A$ 是 $A$ 的庞加莱对偶类。

### 零截面的自交

零截面在向量丛总空间中的法丛就是原丛。总空间中的相对托姆类给出零截面的对偶；沿零截面拉回到 $M$，得到 Euler 类 $e(\xi)$。当秩等于底空间维数时，$\int_Me(\xi)$ 是零截面的自交数。可将零截面用一个横截截面替代，交点就是该截面的零点，局部符号由定理 21.9 给出。

### 两个子流形的相交数

若 $A,B$ 是有序的闭定向嵌入子流形，维数之和为 $n$，且两者横截，则它们只有有限个交点。每点的符号取决于按 $T_pA,T_pB$ 的顺序拼接的基与 $T_pM$ 的定向是否相符。按以上约定，
$$
A\cdot B=\int_B\eta_A|_B=\int_M\eta_A\wedge\eta_B .
$$
第一个等号可在每个交点附近用从 $T_pB$ 到 $A$ 的法空间的微分及托姆类归一化验证。若相交数非零，同调类保持不变时，两者无法被移动成不相交。

> **【交叉检验】** 交换 $A,B$，两个对偶类互换会产生 $(-1)^{\deg\eta_A\deg\eta_B}$。在 $n$ 为偶数且 $\deg\eta_A=\deg\eta_B=n/2$ 时，这就是中间次数相交形式的对称或斜对称约定。

## 21.12 本章的逻辑结构：一张依赖图

本章定理多、引用密，最后梳理一次"谁用谁"，以免读成一盘散沙。

| 结果 | 依赖 | 作用 |
|---|---|---|
| 定理 21.2（定向类存在唯一） | 定理 20.1、定理 13.9、命题 13.4 | 造出 $u$，球丛上同调自由 |
| 式 (2)（短正合序列） | 命题 13.11、$s_\infty^*\pi^*=\mathrm{id}$ | 把 $u$ 变成紧支类 $U$ |
| 定理 21.3（托姆同构） | (2)、定理 21.2 | 主定理：$H^q(M)\cong H^{m+q}_c(E)$ |
| 定义 21.4（$\hat e$） | 定理 21.3、反交换性 | 造底空间类 |
| 引理 21.5（$s^*U=\hat e$） | 定理 21.3、$s\circ\pi\simeq\mathrm{id}$ | $\hat e$ 的几何意义 |
| 引理 21.6、21.7（自然性、可乘性） | 引理 21.5、富比尼 | $\hat e$ 满足 Euler 类公理 |
| 定理 21.11（$\hat e=e$） | 引理 21.5–21.7、定理 19.8、例 21.10 | 统一两条定义 |
| 定理 21.9（指标公式） | 引理 21.5、21.14 与换元公式 | 局部 $=$ 整体 |
| 定理 21.12（$\int e=\chi$） | 定理 21.9、21.11、引理 12.8 与庞加莱–霍普夫 | 拓扑版 |
| 定理 21.13（广义 G–B） | 定理 21.12、Chern–Weil（第 19 章） | 几何版 |
| 21.7 节（Gysin） | 托姆同构、球盘对的长正合序列 | 球丛上同调的计算工具 |

> **【推导】这张图告诉你"证明的骨架"是什么。** 全章只有**两个**真正的构造性步骤：
> 1. **造 $u$**（定理 21.2）：在球丛上用定理 13.9 归纳，得到一个"沿纤维积分为 $1$、沿无穷远为零"的类。
> 2. **把 $u$ 变成 $U$**（式 (2)）：用紧对的长正合序列，$u=i_*U$。
>
> 引理 21.14 还要构造适于零点附近计算的代表。 托姆同构是"乘以 $U$"；$\hat e$ 是"$U^2$ 的原像"；三条引理是"$U$ 的函子性"；定理 21.9 是"$U$ 的局部展开"；定理 21.12、21.13 是"把 21.9 用在切丛上"。**所以定理 21.2–21.3 的全局构造和引理 21.14 的局部构造分别支撑定理 21.9 的两个步骤。** 若时间有限，**优先吃透 21.2 与 21.3**，其余可以按需回查。

## 21.13 【补充】超出原书范围：普法夫量、行列式与"为什么必须是偶数维"

定理 21.13 的左边是 $\operatorname{Pf}(-F^\nabla/2\pi)$，其中 $\operatorname{Pf}$ 是普法夫量。初学者常问：**为什么不用行列式？为什么只对偶数维？** 这两问的答案其实是同一件事。

**（甲）普法夫量的定义与基本性质。** 对 $2n\times2n$ 反对称矩阵 $A$（$A^t=-A$），定义
$$
\operatorname{Pf}(A)=\frac{1}{2^nn!}\sum_{\sigma\in S_{2n}}\operatorname{sign}(\sigma)\,a_{\sigma(1)\sigma(2)}a_{\sigma(3)\sigma(4)}\cdots a_{\sigma(2n-1)\sigma(2n)} .
$$
它有两条基本性质：
$$
\operatorname{Pf}(A)^2=\det(A),\qquad \operatorname{Pf}(QAQ^t)=\det(Q)\operatorname{Pf}(A)\quad(Q\ \text{orthogonal}).
$$

> **【推导】从外幂读出普法夫量的符号。** 固定有序基，并始终按同样的坐标顺序读取最高次形式的系数。设 $A=(a_{ij})$ 是 $2n\times2n$ 反对称矩阵，对应 $2$ 形式
> $$
> \omega_A=\sum_{i<j}a_{ij}\,\mathrm{d}x_i\wedge\mathrm{d}x_j .
> $$
> 则 $\omega_A^n$ 是最高次形式，必为某常数乘 $\mathrm{d}x_1\wedge\cdots\wedge\mathrm{d}x_{2n}$。**定义**
> $$
> \omega_A^n=n!\,\operatorname{Pf}(A)\,\mathrm{d}x_1\wedge\cdots\wedge\mathrm{d}x_{2n} .
> $$
> **$n=1$**：$\omega_A=a_{12}\mathrm{d}x_1\wedge\mathrm{d}x_2$，故 $\operatorname{Pf}(A)=a_{12}$，而 $\det A=a_{12}^2=\operatorname{Pf}^2$。
>
> **$n=2$**：$\omega_A=\sum_{i<j}a_{ij}\mathrm{d}x_i\wedge\mathrm{d}x_j$，展开 $\omega_A\wedge\omega_A$ 并收集 $\mathrm{d}x_1\wedge\mathrm{d}x_2\wedge\mathrm{d}x_3\wedge\mathrm{d}x_4$ 的系数：来自 $\{12\}\cup\{34\}$ 的贡献 $2a_{12}a_{34}$（两个次序都算），来自 $\{13\}\cup\{24\}$ 的贡献 $-2a_{13}a_{24}$（把 $1,3,2,4$ 排成 $1,2,3,4$ 有一次交换；两个二形式因子的次序互换不变号），来自 $\{14\}\cup\{23\}$ 的贡献 $2a_{14}a_{23}$。故
> $$
> \omega_A^2=2\bigl(a_{12}a_{34}-a_{13}a_{24}+a_{14}a_{23}\bigr)\mathrm{d}x_1\wedge\cdots\wedge\mathrm{d}x_4 ,
> $$
> 与 $\omega_A^2=2!\,\operatorname{Pf}(A)\,\mathrm{d}x_1\wedge\cdots\wedge\mathrm{d}x_4$ 比较得
> $$
> \operatorname{Pf}(A)=a_{12}a_{34}-a_{13}a_{24}+a_{14}a_{23} \qquad(4\times4\text{ standard formula}) .
> $$
>
> **普法夫量的平方。** 定理 B.5 给出 $\operatorname{Pf}(A)^2=\det A$。对实斜对称矩阵，可选正交基将它化为二维斜对称块，逐块核对，再用定理 B.5 的换基公式。
>
> **结论**：**唯一需要记住的是 $\omega_A^n=n!\operatorname{Pf}(A)\mathrm{d}x_1\wedge\cdots\wedge\mathrm{d}x_{2n}$。** 它自动处理了所有符号与重复计数，比组合公式好用得多。

**（乙）为什么普法夫量使用偶数阶矩阵。** 反对称矩阵的普法夫量把全部指标两两配对，因此矩阵阶数要是偶数。在奇数阶，$\det A=\det(-A^\mathsf t)=-\det A$，故实系数下行列式为零。奇秩定向丛仍可用托姆类定义 Euler 类，实系数下它为零。

**（丙）为何 Euler 形式用普法夫量。** 对秩 $2n$ 的丛，行列式对曲率的矩阵元是 $2n$ 次齐次多项式，给 $4n$ 形式。普法夫量是 $n$ 次齐次的，才给出与丛秩同次的 $2n$ 形式。若丛是 $2n$ 维流形的切丛，只有后一种形式可以在流形上积分。

> **【奇数维流形】** 对闭定向奇数维流形，庞加莱对偶将奇、偶次数的贝蒂数配对，故 $\chi(M)=0$。此时实 Euler 类也为零，定理 21.12 的两边都为零。

## 21.14 【补充】Euler 类的三种用法

| 用法 | 公式 | 所需条件 |
|---|---|---|
| 排除处处非零截面 | $e(\xi)=s^*U$；若 $e\ne0$ 则每个截面有零点 | 底空间紧、实丛定向 |
| 用曲率计算 | $e(\xi)=[\operatorname{Pf}(-F^\nabla/(2\pi))]$ | 丛为定向偶秩，联络保度量 |
| 计算零截面的自交数 | $I(e(\xi))=\sum_{s(p)=0}\iota(s;p)$ | 底流形闭定向、秩等于其维数，$s$ 横截于零截面 |

定理 21.11 说明托姆构造与偶秩曲率构造得到同一类。应用到切丛，再用庞加莱–霍普夫定理，便得到定理 21.13 的曲率积分。

## 21.15 自检六问与继续阅读的方向

### 自检六问（能答上来就算读完本章）

**问一：为什么托姆同构的靶是紧支集上同调？** 因为托姆类是"沿纤维的鼓包形式"，它在纤维方向紧支；而紧支集保证沿纤维积分收敛并得到底空间上的紧支集形式。托姆类有忘掉支集后的普通上同调像，但该像一般不再保留归一化。例如底空间为单点、秩为正时，这个像为零。

**问二：定向类 $u$ 与托姆类 $U$ 的关系是什么？** $u=i_*(U)$，其中 $i:E\hookrightarrow S(\xi\oplus1)$ 是"挖掉无穷远截面"的包含。$u$ 在球丛上（紧，普通 $=$ 紧支），$U$ 在全空间上（非紧，必须紧支）。**$s_\infty^*u=0$ 正是"$u$ 来自紧支类"的标记。**

**问三：为什么 $\hat e(\xi)=e(\xi)$ 的证明只需检查一个例子？** 因为 $\hat e$ 满足 Euler 类的公理（自然性 $+$ 可乘性），而公理化的 Euler 类在偶数维上只差一个常数倍（式 (3)）；这个常数由 $\mathbb{CP}^1$ 上的典范例子（例 21.10）定出为 $1$。**"公理 $+$ 一个归一化例子"就是示性类相等的标准证法。**

**问四：定理 21.9 的右边为什么是 $\pm1$ 的和，而不是"零点个数"？** 因为每个零点贡献的是**局部指标** $\iota(s;p)=\operatorname{sign}\det(D_pF)$，可以为负。**若去掉符号，等式就不成立**。例如在球面高度函数对应的梯度场上，局部再产生一个极值点与一个鞍点后，零点多两个，新增指标和仍为零。

**问五：广义高斯–博内公式为什么被称为"广义"？** 因为 $n=1$ 时它对列维–奇维塔联络给出经典高斯–博内 $\int_MK\,\mathrm{d}A=2\pi\chi(M)$；$n>1$ 时它用"普法夫量"代替"高斯曲率"，是同一个等式在高维的推广。**"广义"之处还在于：它对任一度量联络都成立**（左边与联络无关，因为它是一个示性类的积分）。

**问六：为什么用 $S(\xi\oplus1)$ 而不是 $S(\xi)$？** 两个原因。一、**纤维维数要对**：$S(\xi)$ 的纤维是 $S^{m-1}$，而托姆同构要把 $H^q(M)$ 送到 $H^{q+m}$，需要"沿纤维积掉 $m$ 个方向"；加一个平凡线丛后纤维变成 $S^m$，正好与 $E$ 的纤维维数 $m$ 匹配。二、**要有无穷远截面**：$S(\xi)$ 一般没有自然截面（球丛是否存在截面本身是拓扑问题），而 $S(\xi\oplus1)$ 有 $s_\infty(p)=(0,1)$，即"逐纤维一点紧化的无穷远点"，永远存在。**所以 $\xi\oplus1$ 不是技术赘余，而是"让球丛自带一个无穷远点"的必要装置。**从另一个角度看，$S(\xi\oplus1)$ 就是 $E$ 的逐纤维紧化——**"紧化"这个操作本身就把"无穷远"变成了一个具体的点，从而让"在无穷远处消失"（定义 21.1(a)）成为一条可以书写的条件。**

### 继续阅读的方向

本书到此结束。若你要往深处走，下面四条路线按"离本书最近"排序：

1. **奇异/单纯上同调与 de Rham 定理**：本书只用 de Rham 理论（实系数、微分形式）。要把计算结果与组合/胞腔信息对照（例如整系数、挠），需要奇异上同调。标准教材：Hatcher《Algebraic Topology》第 2–3 章；Bott–Tu《Differential Forms in Algebraic Topology》给出 de Rham 版本的完整处理（含谱序列与 Čech–de Rham 同构）。
2. **示性类的完整理论**：Milnor–Stasheff《Characteristic Classes》是经典，可进一步学习整系数示性类、Euler 类、陈类和 Stiefel–Whitney 类。陈类的公理化处理见 Husemoller《Fibre Bundles》。
3. **指标定理**：本章的定理 21.9、21.12 是**指标定理**的最初形态（把分析量 $=$ 拓扑量）。进一步是 Atiyah–Singer 指标定理（椭圆算子、$K$ 理论、热核证明）。入门可读 Roe《Elliptic Operators, Topology and Asymptotic Methods》或 Berline–Getzler–Vergne。
4. **辛几何与动力系统**（最贴合你的目标）：本章的相交数、Euler 类、Poincaré–Hopf 在辛流形上有更强的形式（Arnold 猜想、Floer 同调、Gromov–Witten 不变量）。入门：Arnold《Mathematical Methods of Classical Mechanics》（相空间的几何）；进阶：McDuff–Salamon《Introduction to Symplectic Topology》。

> **【与后文】** 严格地说，本章是全书最后一章，没有"后文"。但若把"后文"理解为"书的边界之外"，那么**下一站就是第 21.15 节列出的四条路线**。**其中第 4 条（辛几何）与你的目标最直接相关**：它把本书的"静态拓扑"（洞、Euler 数、示性类）升级为"动态拓扑"（周期轨的存在性、哈密顿系统的刚性），而你手里的 $H^*$、$\chi$、$e$、托姆类正是那门理论的入场券。

---

## 本章小结

- **概念链条**：有向丛 $\xi$ $\to$ 球丛 $S(\xi\oplus1)$（逐纤维一点紧化）$\to$ 无穷远截面 $s_\infty$ $\to$ **定向类 $u$**（定义 21.1：$s_\infty^*u=0$、纤维积分 $1$）$\to$ 定理 21.2（存在唯一，球丛上同调自由）$\to$ 紧对长正合序列与式 (2) $\to$ **托姆类 $U$**（$i_*U=u$）$\to$ **定理 21.3（托姆同构）** $\Phi(x)=\pi^*x\wedge U$ $\to$ **定义 21.4（$\hat e$：$\Phi(\hat e)=U\wedge U$）** $\to$ 引理 21.5（$s^*U$）$\to$ 引理 21.6、21.7（自然性、可乘性）；引理 21.14 与局部指标（定义 21.8）$\to$ **定理 21.9（$I(\hat e)=\sum\iota$）** $\to$ 例 21.10（归一化）$\to$ **定理 21.11（$\hat e=e$）**$\to$ **定理 21.12（$\int e(\tau_M)=\chi(M)$）** $\to$ **定理 21.13（广义高斯–博内）** $\to$ Gysin 序列（21.7 节）$\to$ 相交数（21.11 节）。
- **必记结论**：
  1. $H^{m+q}_c(E)\cong H^q(M)$，同构为 $\Phi(x)=\pi^*x\wedge U$（托姆同构）。
  2. 托姆类 $U$ 的特征：$s_\infty^*(i_*U)=0$，且沿每根纤维积分为 $1$。
  3. $\hat e(\xi)=s^*(U)$（任意截面 $s$）；$\hat e$ 自然、可乘。
  4. **$\hat e(\xi)=e(\xi)$**（定理 21.11）——托姆类定义与 Euler 类定义一致。
  5. 奇数维有向丛：$e=\hat e=0$。
  6. $I(\hat e(\xi))=\sum_p\iota(s;p)$：整体积分 $=$ 零点指标之和（$s$ 横截）。
  7. $\int_Me(\tau_M)=\chi(M)$：Euler 类的积分是 Euler 示性数。
  8. $\int_M\operatorname{Pf}(-F^\nabla/2\pi)=\chi(M^{2n})$：广义高斯–博内。
  9. Gysin 序列：$\cdots\to H^{q-m}(M)\xrightarrow{\cup e}H^q(M)\xrightarrow{\pi^*}H^q(S(\xi))\to H^{q-m+1}(M)\to\cdots$。
  10. 当底的维数等于丛秩时，$\int_Me(\xi)$ 是零截面的自交数；互补维数子流形的相交数为 $\int_M\eta_A\wedge\eta_B$。
- **与全书的接口（也是本书的收束）**：本章把全书四条主线接在一起：
  - **分析线**（第 3、10 章）：外微分、斯托克斯、沿纤维积分 $\to$ 托姆类的"沿纤维归一化"；
  - **拓扑线**（第 5–7、13 章）：上同调、同伦不变性、庞加莱对偶 $\to$ 托姆同构与相交数；
  - **几何线**（第 15–20 章）：联络、曲率、示性类、分裂原理 $\to$ Euler 类 $=$ 曲率积分；
  - **动力学线**（第 11–12 章）：零点、局部指标、庞加莱–霍普夫 $\to$ 定理 21.9、21.12。
  对闭定向偶数维流形，若 $X$ 只有孤立零点，则
  $$
  \begin{aligned}
\underbrace{\int_M\operatorname{Pf}\Bigl(\frac{-F^\nabla}{2\pi}\Bigr)}_{\text{curvature (geometry)}}
&=\chi(M)\\
&=\underbrace{\sum_{X(p)=0}\operatorname{ind}(X;p)}_{\text{index sum (dynamics)}} .
\end{aligned}
  $$


> **【结语】** 曲率的微分形式给出了 Euler 类的代表，托姆类把它与横截零点的局部指标联系起来。计算具体向量场时，拓扑给的是指标和的约束；零点的位置、个数和稳定性还需要分析向量场本身。
