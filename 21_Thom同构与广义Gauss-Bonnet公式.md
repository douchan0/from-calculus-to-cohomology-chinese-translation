# 第 21 章 托姆同构与广义高斯–博内公式（Thom Isomorphism and the General Gauss–Bonnet Formula）

> **【导读】** 全书只剩最后一件事：把前面所有的线索**收成一条公式**。这一章做三件事。第一，证明**托姆同构**（定理 21.3）：对有向 $m$ 维实丛 $\xi\to M$，紧支集上同调满足 $H^{m+q}_c(E)\cong H^q(M)$，同构由"乘以托姆类 $U$"给出——这个类沿每根纤维的积分恰为 $1$（定义 21.1、21.4）。第二，用它定义 $\hat e(\xi)\in H^m(M)$ 并证明**它就是 Euler 类**（定理 21.11），从而把第 19 章用曲率与分裂定义的 $e$ 与"用托姆类定义的 $\hat e$"统一。第三，把这件事用在切丛上，得到**广义高斯–博内公式**（定理 21.13）：
> $$
> \int_M\operatorname{Pf}\Bigl(\frac{-F^\nabla}{2\pi}\Bigr)=\chi(M^{2n}),
> $$
> 即"曲率形式的多项式积分 $=$ Euler 示性数"。这条公式的意义在于**合流**：右边是拓扑（第 12 章的零点指标、庞加莱–霍普夫），左边是几何（第 17–19 章的联络与曲率），而托姆同构是让两者相等的那座桥。读完本章你应当能够：一、说清托姆同构为什么是"沿纤维积分的逆"，并独立验证托姆类的两条定义性质；二、复现 $\hat e=e$ 的证明（含"常数 $a=1$"那一步）；三、叙述并理解定理 21.9（$\hat e$ 的积分 $=$ 零点指标之和）与它如何推出定理 21.12、21.13；四、把本章的技术放进全书的四层工具里，知道拿到一个相空间该先算什么。预备知识：第 10 章（沿纤维积分）、第 13 章（庞加莱对偶、命题 13.11 的紧对长正合序列、定理 13.9 的归纳原理）、第 15–16 章（向量丛、同伦不变性）、第 18–19 章（陈类、Euler 类、Chern–Weil 理论）、第 20 章（纤维丛上同调的自由模判据）。**本章不再需要新的几何，全部是前面技术的组装。**
>
> 本译本的小节标题（21.1、21.2……）由译者添加，只为便于导航，与原文页码没有对应关系；原书编号（定义 21.1、定理 21.13、式 (5) 等）一律保留。公式以页面图片核对；凡原文有笔误，译文按正确数学内容给出，并在紧邻处加【译注】说明。**本章记号提示**：$\xi$ 是有向实向量丛，$E=E(\xi)$ 是全空间，$m=\operatorname{rank}\xi$，$S(\xi\oplus1)$ 是"$\xi$ 的逐纤维一点紧化"（等价地，$\xi\oplus\varepsilon^1$ 的单位球丛），$s_\infty$ 是"无穷远截面"，$U$ 是托姆类，$\hat e(\xi)$ 是由 $U\wedge U$ 定义的类，$e(\xi)$ 是 Euler 类。**原文用 $e$ 兼指两者之外的第三个东西（第 20 章复情形的 $c_1(H)$），本章不涉及，可以忘掉。**
>
> **本章在全书中的位置**：这是**终点站**。第 1 章问"闭形式何时恰当"，第 3 章答"看 $H^p$"，第 5–7 章把 $H^p$ 算出来并用于不动点定理，第 11–12 章用零点指标算 $\chi$，第 15–19 章用曲率造出示性类，第 20 章证明分裂原理使这些类可算——**而本章证明：这两条完全不同的路线（数零点 vs 积曲率）给出同一个数。** 对你的目标（计算相空间拓扑）而言，本章给出的是**唯一一条"把局部计算与整体拓扑划等号"的公式**，也是全书唯一一条你会在论文里反复引用的公式。

## 21.1 托姆同构：陈述与"一行证明"

设 $\xi$ 是 $M$ 上的有向向量丛，全空间 $E=E(\xi)$。**托姆同构定理**用 $H^*(M)$ 来计算紧支集上同调 $H^*_c(E)$，具体地说：$H^q(M)\cong H^{q+m}_c(E)$，其中 $m=\dim\xi$。

若假设 $\xi$ 光滑（参见习题 15.8）且 $M$ 可定向，则托姆同构定理是庞加莱对偶的推论。事实上，
$$
H^{m+q}_c(E)\cong H_{n-q}(E)^*\cong H^{n-q}(M)^*\cong H^q_c(M),
$$
其中 $n=\dim M$。第二个同构由同伦等价 $E\simeq M$ 诱导。对紧的 $M$，我们在下面给出托姆同构的一个更直接的证明。

> **【推导】把这条"一行证明"的每一步都写出来，并说明它用到了什么。** 设 $\dim_\mathbb{R}M=n$、$\operatorname{rank}\xi=m$，则 $E$ 是 $(m+n)$ 维有向流形（定向由 $M$ 的定向与纤维的定向给出）。
>
> **（甲）第一步：$H^{m+q}_c(E)\cong H_{n-q}(E)^*$。** 这是对**非紧**定向流形 $E$ 的庞加莱对偶（第 13 章）：对 $(m+n)$ 维定向流形 $X$，
> $$
> H^k_c(X)\cong H_{(m+n)-k}(X)^* .
> $$
> 取 $k=m+q$ 得 $(m+n)-(m+q)=n-q$。**注意这里必须用紧支集上同调**：$E$ 非紧（除非 $\xi$ 是零维丛），普通上同调不满足这个对偶。
>
> **（乙）第二步：$H_{n-q}(E)^*\cong H^{n-q}(M)^*$。** 因为 $E$ 与 $M$ 同伦等价：零截面 $s_0:M\to E$ 与投影 $\pi:E\to M$ 满足 $\pi\circ s_0=\mathrm{id}_M$ 与 $s_0\circ\pi\simeq\mathrm{id}_E$（后者用纤维的线性结构：$v\mapsto tv$ 给出同伦，$t:1\to0$）。**同伦等价诱导同调同构**（第 6 章），故 $H_{n-q}(E)\cong H_{n-q}(M)\cong H^{n-q}(M)^*$（最后一步是 $M$ 紧定向的庞加莱对偶）。
>
> **（丙）第三步：$H^{n-q}(M)^*\cong H^q_c(M)$。** 又是 $M$ 的庞加莱对偶：$H^q_c(M)\cong H_{n-q}(M)^*$，而对紧 $M$ 有 $H_{n-q}(M)\cong H^{n-q}(M)^*$（实系数、有限维）。当 $M$ 紧时 $H^q_c(M)=H^q(M)$。
>
> **（丁）这条证明的优点与缺点。** 优点是**一行**；缺点是：一、要假设 $M$ 可定向（托姆同构其实不需要，只需 $\xi$ 有向）；二、**没有告诉你同构具体是什么**（是哪个类乘以什么），而定理 21.3 要给出显式的 $\Phi(x)=(\pi^*x)\wedge U$。**所以下面要重证一遍，给出托姆类 $U$ 的构造——这才是本章的技术核心。**

> **【直观】托姆同构就是"沿纤维积分"的逆。** 第 10 章有**沿纤维积分**的映射
> $$
> \pi_*:\Omega^{m+q}_c(E)\longrightarrow\Omega^q(M),\qquad
> \pi_*(\pi^*\alpha\wedge\beta)=\alpha\wedge\pi_*(\beta),
> $$
> 它把"沿纤维的 $m$ 个方向积掉"，剩下的 $q$ 个方向留给底空间。**托姆同构说：$\pi_*$ 在上同调层面是同构，其逆就是"乘以托姆类"**：
> $$
> \Phi=\bigl(\pi_*\big|_{H^*_c(E)}\bigr)^{-1}.
> $$
> 为什么这是对的？因为托姆类 $U$ 满足 $\pi_*U=1$（沿每根纤维积分为 $1$），于是
> $$
> \pi_*\bigl(\Phi(x)\bigr)=\pi_*\bigl(\pi^*x\wedge U\bigr)=x\wedge\pi_*U=x\cdot1=x .
> $$
> **所以 $\Phi$ 是 $\pi_*$ 的右逆；而同构性说明它也是左逆。** 这个图像比任何代数证明都清楚：**托姆同构 $=$ "把底空间的类沿纤维方向'摊平'成紧支集类"这一操作。**
>
> 一个物理类比：$M$ 是参数空间，纤维是"内部自由度"。$H^q(M)$ 是参数空间的信息，$H^{m+q}_c(E)$ 是"在整个内部自由度上积分后的总量"。**托姆同构说这两者等价——前提是你已经选好了"内部体积的归一化"，而这个归一化正是托姆类。**

> **【为什么】为什么必须用紧支集上同调？** 三个理由。
>
> **一、积分的先决条件。** 沿纤维积分 $\pi_*\omega$ 只对"纤维方向紧支"的形式有定义（否则积分可能发散）。紧支集上同调正是为这类形式准备的。
>
> **二、庞加莱对偶的形式。** 非紧流形的庞加莱对偶必须用 $H^*_c$：$H^k_c(X)\cong H_{n-k}(X)^*$。若用普通上同调，对偶不成立（例如 $\mathbb{R}^n$ 的 $H^0=\mathbb{R}$ 但 $H_n=0$）。
>
> **三、托姆类的"紧支集"本性。** 托姆类 $U$ 在纤维方向是"鼓包形式"（bump form）：在球的内部取常值、在无穷远处为零。**它必须是紧支的，否则不能代表 $H^m_c(E)$ 的类。** 与之相对，$S(\xi\oplus1)$ 上的定向类 $u$（定义 21.1）是**普通**上同调类（$S(\xi\oplus1)$ 紧，故紧支集 $=$ 普通），而 $U$ 是它在 $E$ 上的"紧支版本"。**两者的关系由 (2) 给出，这是全章的技术枢纽。**

> **【与后文】记住这个"对偶链条"，它是全书所有"计算"的骨架：**
> $$
> H^q(M)\ \xrightarrow{\ \Phi\ }\ H^{m+q}_c(E)\ \xrightarrow{\ \text{PD}\ }\ H_{n-q}(E)^*\ \xrightarrow{\ E\simeq M\ }\ H_{n-q}(M)^*\cong H^q(M) .
> $$
> **复合起来是恒同**——这就是托姆同构。**第 13 章的庞加莱对偶、第 6 章的同伦不变性、第 10 章的纤维积分，三条线索在一个公式里汇合。**

## 21.2 球丛、定向类与定理 21.2

设 $\xi$ 光滑、带内积，$\xi\oplus1$ 记 $\xi$ 与 $M$ 上平凡线丛的（正交）直和。用 $S(\xi\oplus1)$ 记它的单位球丛；等价地，它就是 $E$ 的**逐纤维一点紧化**。令
$$
\pi:S(\xi\oplus1)\to M,\qquad s_\infty:M\to S(\xi\oplus1)
$$
分别是丛投影与"**无穷远截面**"，即 $s_\infty(p)=(0,1)\in\xi_p\oplus\mathbb{R}$。这使 $S(\xi\oplus1)$ 成为 $M$ 上的光滑纤维丛，从而 $H^*(S(\xi\oplus1))$ 成为 $H^*(M)$-模（参见定理 20.1）。$\pi$ 的纤维是 $m$ 维球 $S^m\cong\pi^{-1}(p)$，而 $\xi_p$ 的定向诱导每根纤维 $S^m$ 的定向。特别地，第 10 章的积分同态诱导出固定同构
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
> 而 $v=\infty$ 对应 $(0,1)$。（也可用"以 $(0,-1)$ 为中心的投影"，此时 $\mathbb{R}^m$ 对应 $\mathbb{R}^m\oplus\{0\}$；两种约定差一个符号，不影响"积分为 $1$"的归一化。）
>
> **（乙）整体层面。** 把上面的公式逐纤维地用在 $E$ 上，得到
> $$
> \sigma:E\longrightarrow S(\xi\oplus1)-s_\infty(M),
> $$
> 它是纤维方向的双射、整体连续（因为公式中只用到内积与 $\pi$，都是光滑的），且逆也光滑。**故 $E\cong S(\xi\oplus1)-s_\infty(M)$**。
>
> **（丙）为什么 $s_\infty$ 是"截面"。** $s_\infty(p)=(0,1)$ 在每根纤维中是同一个点（常值），故 $\pi\circ s_\infty=\mathrm{id}_M$。**注意 $s_\infty$ 不是零截面**（零截面在 $E$ 里，对应 $S(\xi\oplus1)$ 中 $(0,-1)$ 那一点），它是"无穷远处的点"。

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
> **（丙）为什么 $i_p^*\pi^*(x)=0$。** 因为 $\pi\circ i_p:\{p\}\to\{p\}$ 是常值映射，故 $i_p^*\pi^*=(\pi\circ i_p)^*=0$ 在任何正次数上。于是 $u$ 的纤维积分为
> $$
> \int_{\pi^{-1}(p)}u=\int_{\pi^{-1}(p)}\pi^*(a)v=a(p)\int_{\pi^{-1}(p)}v=a(p) .
> $$
> 要它等于 $1$ 对一切 $p$ 成立，必须 $a\equiv1$（$a$ 局部常值，只要 $M$ 的每个连通分支上为 $1$；这里要求所有 $p$，故 $a=1$）。
>
> **（丁）为什么要条件 (a)。** 此时 $s_\infty^*(u)=s_\infty^*\pi^*(x)+s_\infty^*(v)=x+s_\infty^*(v)$（因为 $a=1$ 且 $\pi\circ s_\infty=\mathrm{id}$）。令其为零即 $x=-s_\infty^*(v)$。**所以 $u$ 存在且唯一。**

> **【推导】定理 13.9 的四条条件，逐条对着我们的情形解释。**
>
> 定理 13.9 是第 13 章用来证庞加莱对偶的"归纳原理"，其四条条件大致是：
> - **(i) 覆盖中的成员满足性质**：这里指 $V_\beta\in\mathcal{U}$。原文说"第一条是显然的"——**因为 $V_\beta$ 上丛平凡，而平凡丛上的球丛是 $V_\beta\times S^m$，其 $H^m$ 由 $\mathrm{pr}^*(u)$ 生成，纤维积分显然为 $1$**（这其实需要一句解释，见上面的 (ii)）。
> - **(ii) 子集封闭**：$U\in\mathcal{U}$ 且 $U'\subseteq U$ 开 $\Rightarrow U'\in\mathcal{U}$。$\xi_{U'}$ 上的定向类取 $u|_{\pi^{-1}(U')}$ 即可（限制不改变纤维积分）。
> - **(iii) 两两粘合**：即上面验证的迈耶–菲托里斯步骤。**注意这里用到了"唯一性"（对 $\xi_{U_1\cap U_2}$），而唯一性又用到了 $\{1,v\}$ 的自由模结构——所以证明的顺序是：先在每块上造 $v$（用条件 (ii)），再粘起来。**
> - **(iv) 不交并**：$U=\bigsqcup U_i$ 且 $U_i\in\mathcal{U}$ $\Rightarrow U\in\mathcal{U}$，用命题 13.4 的乘积同构。
>
> **定理 13.9 的结论是：若覆盖 $\mathcal{V}$ 满足条件且每个 $V_\beta\in\mathcal{U}$，则 $M\in\mathcal{U}$。** 于是存在整体的定向类。

> **【译注】** 原文在验证条件 (i) 时说"第一条是显然的"，随后在 (ii) 里用了平凡化 $S_U\cong U\times S^m$。**严格地说，条件 (i) 需要"$V_\beta\in\mathcal{U}$"，而这恰恰要造出 $V_\beta$ 上的定向类**——原文把它归入"第一条显然"、把构造放在 (ii) 里，逻辑上略有错位。**正确的顺序**：对 $U\subseteq V_\beta$ 先平凡化，取 $\mathrm{pr}^*u$（这同时验证了 (i) 与 (ii)）。译文按这个顺序理解。

> **【例子】三个最简单的定向类。**
> - $\xi=\varepsilon^1$（$M$ 上的平凡线丛，如 $M=\{pt\}$）：则 $S(\xi\oplus1)=S^2$ 的... 等等：$\varepsilon^1\oplus1=\mathbb{R}^2$ 的单位球是 $S^1$，故 $S(\xi\oplus1)=S^1$，$m=1$，$u\in H^1(S^1)$ 是"积分为 $1$"的类，即基本类。
> - $\xi=\varepsilon^m$（平凡）：$S(\xi\oplus1)=M\times S^m$，$u=\mathrm{pr}_2^*(u_0)$，其中 $u_0\in H^m(S^m)$ 积分为 $1$。此时定理 21.2 说 $H^*(M\times S^m)$ 是以 $\{1,u_0\}$ 为基的自由模——**这正是 Künneth（因为 $H^*(S^m)$ 只有两个生成元）**。
> - $\xi=T M$（$M$ 紧定向）：$S(TM\oplus1)$ 是"$M$ 的切球丛"；$u$ 是它的定向类。**当 $M$ 是偶数维时，$u$ 与 $M$ 的 Euler 类有深刻联系**（见定理 21.12）。

> **【易错点】** 三点。
> - **$u\ne U$**：$u$ 在 $H^m(S(\xi\oplus1))$（普通上同调，球丛紧），$U$ 在 $H^m_c(E)$（紧支集，$E$ 非紧）。**两者由长正合序列 (2) 联系（$u=i_*(U)$）**，不能混。
> - **$s_\infty$ 与零截面**：$s_\infty(p)=(0,1)$ 对应"无穷远"，而零向量 $(0,0)$ 在 $S^m$ 上不是单位向量，故零截面**不是** $s_\infty$；它对应 $S(\xi\oplus1)$ 中的 $(0,-1)$。**定义 21.1(a) 用的是 $s_\infty$，若误用零截面，条件就变成"$u$ 在零截面上为零"，与"紧支"完全相反。**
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

> **【直观】把托姆类想成"沿纤维的鼓包形式"。** 在每根纤维 $\xi_p\cong\mathbb{R}^m$ 上，取一个光滑的、紧支的、积分为 $1$ 的 $m$ 形式（例如"在半径 $1$ 的球内取常值、在球外光滑地降到零"的形式）。**如果能把这些局部的鼓包形式"整体地"粘起来，就得到托姆类 $U$ 的一个代表 $\omega$。** 粘的障碍是什么？沿纤维方向没有障碍（每根纤维独立）；障碍只可能在底空间方向——而定理 21.2 保证它不存在（定向类整体存在）。
>
> **所以托姆类 = "整体存在的、沿纤维归一化的鼓包形式"。** 它的两条性质正是：
> - $\int_{\text{fiber}}U=1$（归一化，定义 21.1(b)）；
> - $U$ 在无穷远为零（紧支，来自定义 21.1(a)）。
>
> **而"乘以 $U$"这个操作，几何上就是"把底空间的一个 $q$ 形式，沿纤维用鼓包形式'加厚'成 $m+q$ 形式"**——它显然可逆（逆就是沿纤维积分），这正是托姆同构。

**定义 21.4**　沿用上一条定理的记号，令 $\hat e(\xi)\in H^m(M)$ 是由
$$
\Phi\bigl(\hat e(\xi)\bigr)=U\wedge U
$$
确定的类。

由于 $H^*_c(E)$ 中的乘法是反交换的（因为代表它的微分形式如此），当 $m$ 为奇数时 $U\wedge U=0$。于是对奇数维有向向量丛有 $\hat e(\xi)=0$。

> **【推导】为什么"$U\wedge U=0$（$m$ 奇）"——把反交换性用对地方。** 设 $\deg U=m$。分次反交换性给出
> $$
> U\wedge U=(-1)^{m\cdot m}U\wedge U=(-1)^{m}U\wedge U .
> $$
> 若 $m$ 为奇数，则 $U\wedge U=-U\wedge U$，故 $2(U\wedge U)=0$，在 $\mathbb{R}$ 上得 $U\wedge U=0$。**注意这里用到"$(-1)^{m^2}=(-1)^m$"（因为 $m^2$ 与 $m$ 同奇偶），以及系数域是 $\mathbb{R}$（特征 $\ne2$）。若在 $\mathbb{Z}/2$ 系数下这个论证失效——那时奇数维也有"Euler 类"（Stiefel–Whitney 类的最高次），这与"实系数下奇数维 Euler 类为零"是同一件事的两面。**
>
> **另一种看法**：$\hat e(\xi)$ 是"沿纤维的鼓包形式自乘后沿纤维积分"的结果。两个 $m$ 形式在 $m$ 维纤维上做楔积，若 $m$ 奇则必然出现反对称配对而抵消——这与上面的代数论证一致。**"奇维数丛的 Euler 类为零"就这样从两个不同角度得到确认。**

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
> **（甲）为什么 $s$ 逆紧。** $s:M\to E$ 是截面，$\pi\circ s=\mathrm{id}_M$。若 $K\subseteq E$ 紧，则 $s^{-1}(K)\subseteq\pi(K)$（因为 $s(p)\in K\Rightarrow p=\pi(s(p))\in\pi(K)$），而 $\pi(K)$ 紧。**所以截面的逆紧性是免费的**，这保证了 $s^*:H^*_c(E)\to H^*_c(M)$ 有定义。
>
> **（乙）为什么 $s\circ\pi\simeq\mathrm{id}_E$。** 定义同伦
> $$
> H:E\times[0,1]\to E,\qquad H(v,t)=(1-t)v+t\,s\bigl(\pi(v)\bigr) ,
> $$
> 其中"数乘"与"加法"用纤维的向量空间结构。$t=0$ 时 $H(v,0)=v$；$t=1$ 时 $H(v,1)=s(\pi(v))=(s\circ\pi)(v)$。**连续性由 $E$ 的向量丛结构（局部平凡化下就是 $\mathbb{R}^m$ 中的线性运算）保证。** 于是 $(s\circ\pi)^*=(\mathrm{id}_E)^*$ 在上同调上。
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
> **（甲）$\widehat f$ 为什么逆紧。** $f^*\xi$ 的全空间 $E'=\{(n,v):n\in N,\ v\in\xi_{f(n)}\}$，$\widehat f(n,v)=(f(n),v)$。若 $K\subseteq E$ 紧，则 $\widehat f^{-1}(K)\subseteq f^{-1}(\pi(K))\times(\text{compact fiber})$——**因为 $N$ 紧、$\pi(K)$ 紧，故 $f^{-1}(\pi(K))$ 紧；而每根纤维上的部分是紧的**（由 $K$ 的紧性）。所以 $\widehat f$ 逆紧，$U'=\widehat f^*U$ 有定义且紧支。
>
> **（乙）为什么 $U'$ 的纤维积分仍为 $1$。** 因为 $\widehat f$ 在每个纤维上是"线性有向同构"：$f^*\xi_p=\xi_{f(p)}$，$\widehat f$ 就是恒同。于是
> $$
> \int_{\text{fiber of }f^*\xi\text{ over }p}U'=\int_{\xi_{f(p)}}\widehat f^*U=\int_{\xi_{f(p)}}U=1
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
代表的类 $U\in H^{m_1+m_2}_c(E_1\times E_2)$。由富比尼定理，$\omega$ 在 $\xi$ 的每根纤维上的积分为 $1$。设 $s_\nu:M\to E_\nu$ 是零截面，则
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
> **（丙）为什么 $(s_1\times s_2)^*\mathrm{pr}_\nu^*\omega_\nu=p_\nu^*s_\nu^*\omega_\nu$。** 因为 $\mathrm{pr}_\nu\circ(s_1\times s_2)=s_\nu\circ p_\nu$（逐点验证：左边 $(p,q)\mapsto s_\nu(p)$，右边也是）。**函子性给出拉回的等式。**
>
> **（丁）为什么最后一步 $(p_\nu\circ\Delta)=\mathrm{id}$。** 对角映射与投影的复合是恒同。于是 $\Delta^*p_\nu^*=\mathrm{id}^*=\mathrm{id}$，式子化为 $\hat e(\xi_1)\hat e(\xi_2)$。

> **【为什么】这三条引理加起来说明了什么？** 它们说明 $\hat e$ 满足**Euler 类的公理**（定理 19.8）：自然性（21.6）、对 Whitney 和可乘（21.7）、以及一个归一化条件（由例 21.10 提供）。**而公理化的 Euler 类是唯一的（差一个常数倍），于是**
> $$
> \hat e(\xi^{2m})=a^{m/2}\,e(\xi^{2m}) \qquad (3)
> $$
> 对某个常数 $a$ 成立（$m$ 是丛的秩）。**定理 21.11 将证明 $a=1$。**
>
> **这个"公理唯一性"的论证模式值得记住**：要证两个示性类相等，不必逐个丛验证，只需验证它们满足同一组公理，再检查一个"标准例子"上的归一化常数。**这是第 18 章建立陈类公理化时就已经用过的套路，本章只是把它用在 Euler 类上。**
## 21.5 截面的零点、局部指标与三条主定理

在第 11 章我们定义了具有孤立奇点的切向量场的**局部指标**，在第 12 章证明了**庞加莱–霍普夫定理**：局部指标之和等于流形的 Euler 示性数。现在把这些概念推广到紧定向光滑流形 $M$ 上任一有向向量丛 $\xi$ 的截面，只要 $\dim\xi=\dim M=m$。

设 $E=E(\xi)$ 是全空间、$\pi:E\to M$ 是丛投影。令 $s_0:M\to E$ 是 $\xi$ 的**零截面**，它把每个 $p\in M$ 对应到纤维 $\xi_p$ 的原点。再设 $s:M\to E$ 是另一个光滑截面。由于 $s$ 与 $s_0$ 都有单侧逆（$\pi\circ s=\pi\circ s_0=\mathrm{id}_M$），微分 $D_ps$ 与 $D_ps_0$ 都是从 $T_pM$ 到 $T_{s(p)}E$ 的**单射**。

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
> **（丙）为什么 (4) 等价于"图像"。** 设 $V_1=D_ps_0(T_pM)$、$V_2=D_ps(T_pM)$，两者都是 $T_{s_0(p)}E$ 的 $m$ 维子空间，且 $V_1\cap V_2=0$。则 $V_1\oplus V_2=T_{s_0(p)}E$（维数相加）。于是 $V_2$ 是 $V_1$ 上的一个"图像"：每个 $v_1\in V_1$ 唯一地写成 $v_1+v_2$ 的形式并对应到 $v_2$，这给出线性同构 $V_1\to$ ... **标准说法：若 $W=V_1\oplus V_2$，则 $V_2$ 是投影 $W\to V_1$ 的图像，等价地 $V_2$ 是某个线性映射 $A:V_1\to(\text{the other factor})$ 的图像**。在分解 $T_{s_0(p)}E\cong T_pM\oplus\xi_p$ 下，$V_1=T_pM\oplus0$，故 $V_2$ 是 $A:T_pM\to\xi_p$ 的图像。
>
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
> **这个"局部 $=$ 整体"的等式，是本书所有指标定理的原型**（庞加莱–霍普夫、高斯–博内都是它的特例）。证明放在 21.6 节（因为它需要托姆类的显式构造），但定理的**用法**现在就可以看：例 21.10 算一个标准情形，定理 21.11 用它定出常数 $a$，定理 21.12 用它证庞加莱–霍普夫。

**例 21.10**　设 $H$ 是 $\mathbb{CP}^1$ 上的典范复线丛，$H^*$ 是它的对偶，$\xi=(H^*)_\mathbb{R}$ 是底实线丛（有向）。$H$ 是平凡 2 维丛的 subbundle：
$$
E(H)=\bigl\{(L;z)\mid L\in\mathbb{CP}^1,\ z\in L\bigr\}\subset\mathbb{CP}^1\times\mathbb{C}^2
$$
（参见例 17.2）。对偶地，存在从对偶乘积丛到 $H^*$ 的满射，而我们取 $s:\mathbb{CP}^1\to E(H^*)$ 为「对偶乘积丛中由线性形式 $\sigma:\mathbb{C}^2\to\mathbb{C}$、$\sigma(w_0,w_1)=w_1$ 给出的常截面」的像。用 $\mathbb{CP}^1$ 上的齐次坐标说，$s([z_0,z_1])$ 就是 $\sigma$ 在 $H$ 中纤维 $\operatorname{span}_\mathbb{C}(z_0,z_1)$ 上的限制。$s$ 的唯一零点是 $p_0=[1,0]$。在坐标卡 $U_0=\{[1,z]\mid z\in\mathbb{C}\}$ 上，$H$ 有平凡化
$$
U_0\times\mathbb{C}\to H;\qquad ([1,z],a)\longmapsto\bigl([1,z],(a,az)\bigr).
$$
在对偶平凡化中，我们发现 $s|_{U_0}$ 对应于函数 $U_0\to\mathbb{C}$，它把 $[1,z]$ 送到 $z$；因此用局部坐标说，$s$ 就是恒同映射。由此可见 $s$ 在 $p_0$ 处横截于零截面，且 $\iota(s;p_0)=1$。由定理 21.9 我们断言 $I(\hat e(\xi))=1$。

> **【推导】把例 21.10 从头算一遍（这是全章唯一一个可以完全手算的托姆类例子，务必掌握）。**
>
> **（甲）$s$ 的局部表达式为什么是 $z\mapsto z$。** 在 $U_0$ 上，$H$ 的纤维是 $\operatorname{span}_\mathbb{C}(1,z)\subset\mathbb{C}^2$，用平凡化 $a\mapsto(a,az)$ 把 $\mathbb{C}$ 等同到它上面。线性形式 $\sigma(w_0,w_1)=w_1$ 在 $(a,az)$ 上取值 $az$。**所以在平凡化下，$s$ 的纤维坐标是**
> $$
> s([1,z])=az\big|_{a=1}=z ,
> $$
> 即"$z\mapsto z$"。（对偶丛的平凡化与之对偶，坐标同样是 $z$。）
>
> **（乙）零点。** $z=0$ 即 $[1,0]=p_0$。另一个坐标卡 $U_1=\{[w,1]\}$ 上类似地 $s$ 对应于 $w\mapsto w_0$... 具体地，用 $[w,1]$ 与 $w=1/z$，$\sigma$ 的对应函数是 $1$（常数），故在 $U_1$ 上 $s$ 没有零点。**所以唯一零点是 $p_0$。**
>
> **（丙）横截性与指标。** 在坐标 $z$ 下 $s$ 是恒同映射，$D_{p_0}s$ 就是 $\mathbb{R}^2\to\mathbb{R}^2$ 的恒同（把 $\mathbb{C}$ 看作 $\mathbb{R}^2$），行列式 $=1>0$，故 $\iota=+1$。**更直接地**：$D_{p_0}s$ 与零截面的微分横截相交（因为 $z\mapsto z$ 的图像与零截面只交于原点且横截）。
>
> **（丁）所以 $I(\hat e(\xi))=\sum\iota=1$**。**这个"$1$"就是后面定出 $a=1$ 的那个归一化常数——它是 Euler 类理论的"单位 $1$"。**

**定理 21.11**　对紧流形上的有向向量丛，$\hat e(\xi)=e(\xi)$。

*证明.* 由上面的 (3) 已知 $\hat e(\xi^{2m})=a^me(\xi^{2m})$ 对某个常数 $a$ 成立（这里 $2m$ 是丛的秩）；只需证明 $a=1$。对 $\xi_2=(H^*)_\mathbb{R}$，上一个例子表明 $I(\hat e(\xi_2))=1$。另一方面，$e(\xi_2)=c_1(H^*)$（定理 19.6(ii)），而由定理 18.9(i) 与性质 18.11(b)，$I(c_1(H^*))=1$。由于 $I$ 是单射，此情形下 $e(\xi_2)=\hat e(\xi_2)$，故 $a=1$。

若维数 $m$ 为奇数，则我们在定义 21.4 之后的讨论中已看到 $\hat e(\xi)=0$，因此 (5) 中的指标和总是为零。若 $\xi$ 是偶数维的且具有无零点的截面 $s$，则指标和为零，故 $\hat e(\xi)=0$。人们常说 **$\hat e(\xi)$ 是 $\xi$ 存在非零截面的障碍**。注意"非零截面"等价于分裂 $\xi\cong\xi'\oplus\varepsilon^1_M$：事实上，取 $\xi$ 上的内积，并令 $\xi'$ 为 $\xi$ 中由 $s$ 生成的直线所构成的平凡子丛的正交补即可。$\square$

> **【推导】"$I$ 是单射"为什么成立，以及为什么只需一个归一化例子就能定出 $a$。**
>
> **（甲）$I$ 单射。** 对 $M=\mathbb{CP}^1$ 有 $H^2(\mathbb{CP}^1)=\mathbb{R}$，而 $I:H^2(\mathbb{CP}^1)\to\mathbb{R}$ 把生成元送到 $\int_{\mathbb{CP}^1}$ 的积分值，这个值非零（定向流形上基本类的积分不为零）。**一维空间上的非零线性映射是同构，特别地是单射**。
>
> **（乙）为什么 $I(c_1(H^*))=1$。** 这是第 18 章的归一化：$c_1(H)$ 的积分是 $-1$ 或 $1$（依定向约定），而 $c_1(H^*)=-c_1(H)$，两者的积分互为相反数；书中取 $I(c_1(H^*))=1$。**这一步就是"Euler 类理论的单位 $1$"的来源。**
>
> **（丙）为什么"两个类积分相同 $+$ $I$ 单射"就给出相等。** $I(e(\xi_2))=I(\hat e(\xi_2))=1$，故 $I(e-\hat e)=0$；由 $I$ 单射得 $e=\hat e$。
>
> **（丁）为什么由此得 $a=1$。** 由 (3)，$\hat e(\xi_2)=a\,e(\xi_2)$（秩 $2$ 即 $m=1$，故 $a^{m/2}=a^1$）。而 $\hat e(\xi_2)=e(\xi_2)\ne0$，故 $a=1$。
>
> **（戊）奇数维与"偶数维但有非零截面"两种情形为什么自动为零。** 奇数维：$\hat e=e=0$（定义 21.4 之后已证 $\hat e=0$；$e$ 同理，因为奇数秩有向丛的 Euler 类为零，见 20.6 节的【易错点】）。偶数维有非零截面：由定理 21.9（取该无零点截面），$I(e(\xi))=\sum_{\varnothing}\iota=0$；而 $I$ 单射只在 $M=\mathbb{CP}^1$ 这类"最高次一维"的情形成立，一般情形需要另一个论证——**但结论仍对：$e(\xi)=0$**。标准证法是 $e(\xi)=e(\xi'\oplus\varepsilon^1)=e(\xi')\cdot e(\varepsilon^1)=0$（用可乘性与 $e(\varepsilon^1)=0$）。**这条论证更干净，且不依赖积分。**

**定理 21.12**　对任一紧定向光滑流形 $M$，
$$
I\bigl(e(\tau_M)\bigr)=\chi(M).
$$

*证明.* 我们只需把定理 21.9 用在 $\xi=\tau_M$ 上，取 $s$ 为关于某个 Morse 函数的**类梯度向量场** $X$（参见定义 12.7）。引理 12.8 的证明表明 $X$ 横截于零截面，且 (5) 中的和等于 $\operatorname{Index}(X)$。庞加莱–霍普夫定理完成证明。$\square$

> **【推导】把这条证明的两个"引用"展开，看清它到底用了什么。**
>
> **（甲）"类梯度向量场"是什么。** 设 $f:M\to\mathbb{R}$ 是 Morse 函数（临界点非退化），$X=\operatorname{grad}f$（关于某黎曼度量）。则 $X$ 的零点恰是 $f$ 的临界点，而 $D_pX=\operatorname{Hess}_p f$（在临界点处），非退化 $\Rightarrow$ 可逆。**所以 $X$ 自动横截于零截面，指标 $\iota(X;p)=\operatorname{sign}\det(\operatorname{Hess}_pf)$，即 Morse 指标给出的 $(-1)^{\text{number of negative eigenvalues}}$。** 这就是引理 12.8 的内容（原书在那里证过一次）。
>
> **（乙）为什么 $\sum_p\iota(X;p)=\operatorname{Index}(X)$。** 第 12 章把 $\operatorname{Index}(X)$ 定义为全部零点局部指标之和；这里 $X$ 的零点就是 $f$ 的临界点，故两者相等。
>
> **（丙）为什么 $\operatorname{Index}(X)=\chi(M)$。** 这就是**庞加莱–霍普夫定理**（第 12 章）：紧定向流形上任何向量场的指标和等于 $\chi(M)$。（Morse 理论给出另一个证明：$\chi(M)=\sum_k(-1)^k(\text{of index }k\text{ critical points})$，与上面的 $\sum\iota$ 相同。）
>
> **（丁）把三者串起来**：
> $$
> I(e(\tau_M))\overset{21.11}{=}I(\hat e(\tau_M))\overset{21.9}{=}\sum_p\iota(X;p)=\operatorname{Index}(X)\overset{\text{P-H}}{=}\chi(M) .
> $$
> **这条链就是"Euler 类的积分 $=$ Euler 示性数"。** 注意每一环都用了一个不同的定理：托姆类与 Euler 类相等（21.11）、指标公式（21.9）、庞加莱–霍普夫（第 12 章）。**全书的技术在这里第一次全部串起来。**

把前两条定理结合起来，就得到经典高斯–博内定理在偶数维紧定向光滑流形上的推广。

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
> 它满足 $\operatorname{Pf}(A)^2=\det(A)$，且在正交变换下不变（差一个行列式符号）。
>
> **（乙）Chern–Weil 定理（第 19 章）说：$e(\nabla)$ 是闭形式，且它的上同调类不依赖 $\nabla$ 的选取，恰等于 Euler 类 $e(\tau_M)$。** 于是
> $$
> \int_Me(\tau_M)=\int_M\operatorname{Pf}\Bigl(\frac{-F^\nabla}{2\pi}\Bigr) .
> $$
> **（丙）把（乙）与定理 21.12 合起来即得定理 21.13**。
>
> **（丁）为什么"任一联络"都行？** 因为 $e(\nabla)$ 的上同调类与联络无关（Chern–Weil），而两个同调类的积分相同。**这就是公式的威力：左边可以随便选联络来算（选好的联络，例如 Levi-Civita 或局部平坦的），右边是拓扑不变量。**
>
> **（戊）$n=1$ 的情形是经典高斯–博内。** $M^2$ 是曲面，$F^\nabla$ 是 $2\times2$ 反对称矩阵值 $2$ 形式，$\operatorname{Pf}(F)=F_{12}$，于是
> $$
> \operatorname{Pf}\Bigl(\frac{-F}{2\pi}\Bigr)=\frac{-1}{2\pi}K\,\mathrm{d}A
> $$
> （$K$ 是高斯曲率），公式变成 $\frac{1}{2\pi}\int_MK\,\mathrm{d}A=\chi(M)$——**这正是经典的 $\int K\,\mathrm{d}A=2\pi\chi$。** 所以定理 21.13 名副其实地"推广"了高斯–博内。
>
> **（己）符号的来源。** 那个负号来自"Euler 形式 $=\operatorname{Pf}(-F/2\pi)$"的约定（与 $c_1$ 的 $-\frac{\sqrt{-1}}{2\pi}\operatorname{tr}F$ 同类）。**不同书的约定可能差一个 $(-1)^n$，但"$\int=\chi$"这个等式在所有约定下都成立**——因为 $\chi$ 与定向无关而与"$e$ 的归一化"绑定。**做题时以你自己书的约定为准，用 $S^2$ 检验一次即可**（$S^2$ 上 $\int\operatorname{Pf}=\chi=2$）。

> **【为什么】定理 21.13 为什么被称为全书的"汇合点"？** 因为它把两条**完全独立**的路线钉在一起：
>
> **路线一（拓扑）：** 零点 $\to$ 局部指标 $\to$ 指标和（第 11–12 章）$\to$ 庞加莱–霍普夫 $\to\chi(M)$。
>
> **路线二（几何）：** 度量 + 联络 $\to$ 曲率 $F^\nabla$ $\to$ 普法夫量 $\to$ 闭形式 $\to$ 积分。
>
> 而托姆同构（本章）证明两者给出同一个数。**这就是"局部曲率的积分 $=$ 整体拓扑"的精确含义**，也是本书书名《从微积分到上同调》的最终兑现：**从微积分（曲率、积分）出发，终点是同调（$\chi$、示性类）。**
>
> **对你的目标（相空间拓扑）而言**，这条公式是最实用的一条：**你可以在任意一个相空间上，用任意一个联络算 $\int\operatorname{Pf}(-F/2\pi)$，得到的必然是 Euler 示性数**；反过来，若你已知 $\chi$，就得到关于曲率积分的一个约束。**双向可用。**
## 21.6 定理 21.9 的证明

本节余下的部分用于证明定理 21.9。设 $p_1,\ldots,p_k$ 是 $s$ 的零点。我们首先构造代表 $U\in H^m_c(E)$ 的闭形式 $\omega\in\Omega^m_c(E)$，以及 $\xi$ 在零点的不相交开邻域 $V_1,\ldots,V_k$ 上的局部平凡化。设 $E_{V_i}$ 是 $V_i$ 在 $E$ 中的原像，并定义 $f_i:E_{V_i}\to\mathbb{R}^m$ 为平凡化 $E_{V_i}\cong V_i\times\mathbb{R}^m$ 与到 $\mathbb{R}^m$ 的投影的复合。

**引理 21.14**　在上述情形下，$V_i$ 与 $f_i$ 可以选得使
$$
\omega|_{E_{V_i}}=f_i^*(\omega_i),\qquad 1\le i\le k,
$$
其中 $\omega_i\in\Omega^m_c(\mathbb{R}^m)$ 是满足 $\int_{\mathbb{R}^m}\omega_i=1$ 的形式。

*证明.* 设 $h:M\to M$ 是满足下述条件的映射：

（$\alpha$）$h$ 光滑同伦于 $\mathrm{id}_M$；

（$\beta$）$h$ 在 $p_i$ 的某个开邻域 $V_i$ 上取常值 $p_i$（$i=1,\ldots,k$）。

由（$\alpha$）与定理 15.21，$\xi'=h^*(\xi)$ 与 $\xi$ 同构，故只需对 $\xi'$ 而非 $\xi$ 构造所需的平凡化与形式。考虑图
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
> **（戊）$F$ 光滑吗？** 在 $\bigcup W_i$ 内部与外部各自光滑；在边界处需要"拼得上"。**关键观察**：若 $p$ 靠近 $\partial W_i$，则 $\|\phi_i(p)\|$ 接近 $1$（或更大），此时 $\rho=1$、$G(\phi_i(p),t)=\phi_i(p)$，故 $F(p,t)=\phi_i^{-1}(\phi_i(p))=p$——**与"外部定义"一致**。所以 $F$ 光滑（这也是为什么 $G$ 要在 $\|x\|\ge1$ 上取恒同）。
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
现在 $e(\xi)\in H^m(M)$ 由 $m$ 形式 $\tilde s^*(\omega)$ 代表，而它在 $M-\bigcup_i\overline W_i$ 上恒为零。由引理 21.14，
$$
\tilde s^*(\omega)|_{V_i}=\bigl(f_i\circ(\tilde s|_{V_i})\bigr)^*(\omega_i),
$$
其中 $f_i\circ(\tilde s|_{V_i})$ 是从 $V_i$ 到 $\mathbb{R}^m$ 中含 $\operatorname{supp}_{\mathbb{R}^m}(\omega_i)$ 的开集的微分同胚。这个微分同胚保持还是反转定向，取决于 $\iota(\tilde s;p_i)=\iota(s;p_i)=\pm1$ 的值。公式 (5) 由下述计算得出：
$$
\begin{aligned}
I\bigl(e(\xi)\bigr)&=\int_M\tilde s^*(\omega)=\sum_{i=1}^{k}\int_{V_i}\bigl(f_i\circ(\tilde s|_{V_i})\bigr)^*(\omega_i)\\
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
> **（己）合起来**：$I(e(\xi))=\sum_i\iota(s;p_i)\cdot1=\sum_i\iota(s;p_i)$。**这就证明了定理 21.9。**

> **【为什么】这个证明为什么"必须"用托姆类，而不能直接算 $e(\xi)$？** 因为 $e(\xi)$ 的定义（第 19 章）是**整体**的（由曲率或分裂给出），而我们要把它与**局部**的零点指标联系起来。**托姆类是唯一一座桥**：它同时具有
> - **整体性**（$U\in H^m_c(E)$ 是整体定义的类，代表元是整体的闭形式 $\omega$）；
> - **局部性**（$U$ 沿每根纤维是"归一化的鼓包"，故在零点的邻域内可以写成 $f_i^*\omega_i$）；
>
> 而 $e(\xi)=s^*U$（定理 21.11 $+$ 引理 21.5）**把整体类拉回到 $M$ 上、沿截面取值**，于是零点的局部数据就"读"出了 $\omega$ 的局部信息。**换句话说：托姆类把"整体"与"局部"装进同一个对象，这正是它能证明指标公式的原因。**

## 21.7 Gysin 序列：托姆同构的另一个面孔

托姆同构还有一个常用形式，即**球丛的 Gysin 序列**。它不是原书的独立定理，而是 (2) 与托姆同构的直接改写，但因为用途极广（第 16 章算球丛上同调时用过），这里补上。

设 $\xi$ 是紧流形 $M$ 上 $m$ 维有向实丛，$S(\xi)\to M$ 是其单位球丛（纤维 $S^{m-1}$），$D(\xi)\to M$ 是单位球盘丛（纤维 $D^m$），$\partial D(\xi)=S(\xi)$。把命题 13.11 用在紧对 $(D(\xi),S(\xi))$ 上，并用托姆同构识别 $H^*_c(D(\xi))=H^*_c(E)\cong H^{*-m}(M)$，得到

**定理（Gysin 序列）**　存在长正合序列
$$
\cdots\to H^{q-m}(M)\xrightarrow{\ \cup e(\xi)\ }H^q(M)\xrightarrow{\ \pi^*\ }H^q\bigl(S(\xi)\bigr)\xrightarrow{\ \ }\ H^{q-m+1}(M)\to\cdots
$$
其中 $\cup e(\xi)$ 是"乘以 Euler 类"。

> **【推导】把 Gysin 序列从 (2) 推出来，并说明为什么那个映射是"乘以 $e(\xi)$"。**
>
> **（甲）从球盘对出发。** 命题 13.11 对紧对 $(D(\xi),S(\xi))$ 给出
> $$
> \begin{aligned}
> \cdots\to H^q_c(\mathring D(\xi))&\xrightarrow{\ i_*^{\mathrm{open}}\ }H^q(D(\xi))\\
> &\xrightarrow{\ j^*\ }H^q(S(\xi))\xrightarrow{\ \delta\ }H^{q+1}_c(\mathring D(\xi))\to\cdots
> \end{aligned}
> $$
> 其中 $\mathring D(\xi)=D(\xi)-S(\xi)$ 是"开球盘丛"，作为丛它与 $E(\xi)$ 同构（都是"纤维 $\cong\mathbb{R}^m$"的丛）。
>
> **（乙）三处识别。**
> - $H^q(D(\xi))\cong H^q(M)$：因为 $D(\xi)\simeq M$（球盘可缩，故 $D(\xi)\to M$ 是同伦等价）。
> - $H^q_c(\mathring D(\xi))=H^q_c(E)\cong H^{q-m}(M)$：托姆同构。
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
> 若 $e(\xi)\ne0$ 且 $H^*(M)$ 已知，可以直接解出 $H^*(S(\xi))$。**第 16 章用它算透镜空间与 Hopf 丛的上同调，第 21 章的托姆同构则给出它的"紧支集版本"。**
>
> **（己）Gysin 与托姆的关系，一句话**：**Gysin 序列 $=$ 托姆同构 $+$ 球盘对的 LES。** 前者是后者的直接改写，所以本章没有单独证它；但它在计算中比托姆同构更常用，因为它把"未知的球丛上同调"夹在"已知的底空间上同调"之间（正合序列的夹逼）。

> **【补充】超出原书范围：Gysin 序列与"超渡"（transgression）。** Gysin 序列中的连接同态
> $$
> \tau:H^q(S(\xi))\longrightarrow H^{q-m+1}(M)
> $$
> 称为**超渡**。它的几何含义是：一个球丛上的类，若它"限制到纤维上是恰当的"，就可以沿纤维积分得到底空间上的类。**在 de Rham 层面，超渡由"先在纤维方向求原形式、再沿球面积分"给出**，这正是陈–韦伊理论中"把联络形式沿纤维积分得到示性形式"的技术来源（第 17–19 章的构造都可以用超渡解释）。**原书没有引入这个词，但它在文献里极常见；知道"Gysin 的连接同态 $=$ 超渡"能让你读懂很多示性类的论文。** 此处只作定位。
## 21.8 【补充】超出原书范围：全书四层工具与"相空间清单"

全书读到这里，你手里有四层工具。它们不是并列的四套技术，而是**一层压一层**的：每一层都建立在前一层之上，而最后一层（托姆/对偶）把前二层"配对"起来。下面按你的目标（计算微分方程相空间的拓扑）把它们梳理一遍，然后给一张可执行的操作清单。

### 第一层：上同调 $H^*$——"洞"的账本

**工具**：de Rham 复形（第 3 章）、同伦不变性（第 6 章）、迈耶–菲托里斯序列（第 5 章）、Künneth（第 4 章【补充】）、Gysin（21.7 节）、庞加莱对偶（第 13 章）。

**回答什么问题**：
- 相空间有几个连通分支？（$\dim H^0$）
- 有几个 $p$ 维的"洞"？（$\dim H^p$，即 Betti 数 $b_p$）
- 两个相空间是否同伦等价/微分同胚？（比较 $H^*$ 与环结构）
- 是否存在"闭但不恰当"的 $1$ 形式？（$H^1\ne0$，即存在不可积的守恒量候选）

**怎么算**：把 $M$ 拆成几块已知的（例如用能量面、用坐标卡覆盖），跑迈耶–菲托里斯；或者把 $M$ 与一个已知空间同伦等价（第 6 章），例如 $M\simeq$ 某个低维复形。

**注意**：$H^*$ 是**同伦型**的不变量，比微分同胚弱。所以"$H^*$ 相同"**不能**推出相空间相同；但"$H^*$ 不同"**一定**推出不同——这就是它的用途：**做否证**。

### 第二层：Euler 示性数 $\chi$——"一个数概括拓扑"

**工具**：$\chi=\sum_p(-1)^pb_p$；四种算法——（a）de Rham 复形的维数交替和（第 3 章）；（b）胞腔/单纯剖分的交替计数（20.7 节）；（c）向量场零点指标之和（第 12 章庞加莱–霍普夫）；（d）曲率积分的普法夫量（本章定理 21.13）。

**回答什么问题**：
- 相空间是否可能承载**处处非零**的向量场？（$\chi\ne0$ 则不能——毛球定理的推广）
- 平衡点的指标之和是多少？（就是 $\chi$）
- 一个给定的哈密顿系统，其不动点指标分布是否自洽？

**为什么它是"第二层"**：因为 $\chi$ 比整个 $H^*$ 弱得多（只有一个数），但**它可以用四种完全不同的方式算**，这四种方式互相校验。**在实际问题里，$\chi$ 往往是你唯一能算出来的整体不变量**——所以它的价值极高。

**注意**：（c）与（d）的相等就是本章的定理 21.12 与 21.13，它是"局部 $=$ 整体"的范例。

### 第三层：示性类——几何结构的"拓扑指纹"

**工具**：陈类 $c_i$（第 18 章）、Euler 类 $e$（第 19 章）、Pontryagin 类 $p_i$（第 19 章）；计算靠**分裂原理**（第 20 章）与**万有性**（20.8 节）；从曲率算靠 **Chern–Weil 理论**（第 17–19 章）。

**回答什么问题**：
- 相空间是否可定向？（$w_1$，本书不涉及；实系数下看 $e$ 的存在）
- 是否存在处处非零的向量场/截面？（$e(TM)\ne0$ 则不存在——本章定理 21.11 之后的讨论）
- 复结构是否存在、是否唯一？（$c_i$ 的约束）
- 辛结构/体积形式是否存在？（$e$ 与 $[\omega^n]$ 的关系）

**怎么算**：两类路子。**代数路**：用分裂原理把丛拆成线丛/2 平面丛，把示性类写成对称多项式（第 20 章）。**几何路**：用联络算曲率，取不变多项式（Chern–Weil），得到显式的闭形式再积分（第 17–19 章）。

**注意**：示性类是**向量丛**的不变量，不是流形的不变量；要用它们研究流形，必须指定一个丛（通常是 $TM$、$T^*M$、或相空间上的某个自然丛）。

### 第四层：托姆同构与对偶——把"局部"与"整体"配对

**工具**：托姆同构 $\Phi:H^q(M)\cong H^{q+m}_c(E)$（定理 21.3）、托姆类 $U$（定义 21.4）、Gysin 序列（21.7 节）、庞加莱对偶（第 13 章）、相交形式（第 13 章）。

**回答什么问题**：
- 一个整体类在某个子流形上的积分是多少？（用托姆类）
- 两个子流形是否必须相交？（相交数非零则不能分离）
- 一个"局部构造"（零点、奇点、轨道）能否延拓成整体的？（托姆类是障碍）
- 向量场的零点指标和怎么算？（定理 21.9）

**为什么它是"第四层"**：因为托姆同构**用到了前三层**：它用 $H^*$（第一层）做对象，用 $e$（第三层）做归一化，用 $\chi$（第二层）做最终的应用。**它是"装配层"**。

### 拿到一个相空间，先算什么：八步清单

设 $M$ 是一个自治系统 $\dot x=X(x)$ 的相空间（光滑流形），$X$ 是光滑向量场。

1. **认清 $M$**：维数 $n$、是否紧、是否可定向、是否有边界。**这一步决定了后面哪些工具可用**（托姆同构与庞加莱对偶要求可定向；$\chi$ 的公式要求紧、无边界）。
2. **数连通分支**：$\dim H^0(M)=$ 分支数。若 $M$ 是能量面 $H^{-1}(c)$，先看 $c$ 是否为正则值。
3. **找 $M$ 的"骨架"**：$M$ 是否同伦等价于一个低维复形？（例如能量面在鞍点附近 $\simeq$ 一个球面 wedge；周期轨的管状邻域 $\simeq S^1$）**用第 6 章的同伦不变性把 $M$ 换成一个好算的空间。**
4. **算 $H^*$**：用迈耶–菲托里斯（拆成两块已知的）、Gysin（若有球丛结构，例如 $S^{n-1}\to$ 能量面 $\to$ 某个约化空间）、或 Künneth（若有乘积结构）。记下 Betti 数。
5. **算 $\chi$ 并交叉验证**：$\chi=\sum(-1)^pb_p$。若你还有别的算法（胞腔、零点指标），必须得到同一个数——**不一致就说明某一步算错了**。
6. **看向量场 $X$**：找平衡点（$X(p)=0$），算每个平衡点处的线性化 $DX(p)$，指标 $=\operatorname{sign}\det DX(p)$（当 $DX(p)$ 非奇异）。用庞加莱–霍普夫核对：$\sum\operatorname{ind}=\chi(M)$。**若平衡点不全非退化，先扰动或看高阶项。**
7. **找守恒量/不变形式**：解 $\mathrm{d}\omega=0$（闭形式）。若 $\omega$ 恰当，它给出一个守恒量；若 $\omega$ 闭而不恰当，它给出一个**周期**（沿闭轨的积分非零）——这正是 $H^1(M)\ne0$ 的动力学意义。**计算 $H^1$ 就等于判断"存在多少独立的不可积守恒量候选"。**
8. **加几何结构（若有）**：若系统是哈密顿的（辛结构 $\omega$）、或有黎曼/复结构，用第三层的示性类给出更强的约束。例如：辛流形必有 $[\omega]\in H^2$ 非零；复流形有 $c_1$ 的约束；紧 Kähler 流形上 $b_{2p}\ge1$。**这些是"拓扑禁止"型结论：它们告诉你某些动力学行为不可能发生。**

| 你想知道 | 用哪层工具 | 一句话 |
|---|---|---|
| 有几个洞 | 第一层 $H^*$ | 算 Betti 数 |
| 能否有处处非零的向量场 | 第二/三层 $\chi$、$e$ | $\chi\ne0$ 或 $e\ne0$ 就不能 |
| 平衡点指标之和 | 第二层 | 等于 $\chi(M)$ |
| 两个子流形是否必须相交 | 第四层 | 相交数非零 |
| 是否存在不可积的守恒量 | 第一层 $H^1$ | $H^1\ne0$ 就有候选 |
| 曲率积分的值 | 第二/三层 | 等于 $\chi$（定理 21.13） |

> **【常见困惑】"这四层工具，我该先学哪层？"** 顺序就是书序：**先 $H^*$（第 3–7 章），再 $\chi$（第 12 章），再示性类（第 15–20 章），最后托姆（第 21 章）。** 但**用法是倒过来的**：实际研究一个相空间时，往往先算 $\chi$（最容易），再算 $H^*$（最有信息），最后才用示性类与托姆（需要额外几何结构）。**"学"与"用"的顺序相反，这是数学里常见的现象：越高级的工具，用起来越"最后才需要"，但它的证明依赖前面全部。**

> **【补充】超出原书范围：这四层工具的"盲区"。** 诚实地列一下它们**做不到**什么，这对判断"该不该换工具"很重要：
> - **挠（torsion）看不见**：de Rham 上同调用实系数，$\mathbb{Z}/2$ 型的环路结构（如 $\mathbb{RP}^2$ 的 $H_1$）消失。要用整系数上同调或 Stiefel–Whitney 类（$\mathbb{Z}/2$ 系数）。
> - **基本群看不见**：$H^*$ 只看到 $\pi_1$ 的交换化。两个空间可以有相同的 $H^*$ 但不同的 $\pi_1$（例如透镜空间）。要用覆盖空间理论。
> - **微分结构看不见**：$H^*$ 是同伦不变量。要用 de Rham 上同调的**环结构**（有时能区分）或更高的不变量（例如同调球面）。
> - **动力学细节看不见**：这些都是"整体拓扑"工具，无法区分同一流形上的两个不同向量场（除了它们的零点指标和）。**要研究具体轨道的稳定性、周期、混沌，需要动力系统自身的工具（Lyapunov 函数、Poincaré 映射、KAM 理论等）。**
>
> **知道盲区，才知道边界在哪儿。** 本书给你的是一套强大的"整体拓扑"工具，它不是万能的；但它能回答的问题，答案往往是**精确且不可改进的**（例如"这个相空间上任何向量场至少有两个零点"）。
## 21.9 例子库：五个检验

> **【例子】检验一：$S^2$ 上的广义高斯–博内。** 取 $M=S^2$（$n=1$，$2n=2$），标准度量与 Levi-Civita 联络，高斯曲率 $K\equiv1$。由定理 21.13，
> $$
> \int_{S^2}\operatorname{Pf}\Bigl(\frac{-F^\nabla}{2\pi}\Bigr)=\frac{1}{2\pi}\int_{S^2}K\,\mathrm{d}A=\frac{1}{2\pi}\cdot4\pi=2=\chi(S^2),
> $$
> 而 $H^*(S^2)$ 给出 $b_0=b_2=1$，$\chi=1-0+1=2$。**同时 $e(TS^2)\in H^2(S^2)$ 的积分是 $2$，故 $e(TS^2)\ne0$——这就是毛球定理：$S^2$ 上不存在处处非零的切向量场。** 这条链把第 12 章（指标）、第 19 章（曲率）、本章（托姆）串在一起。

> **【例子】检验二：环面 $T^2$。** $K\equiv0$（平坦度量），故 $\int\operatorname{Pf}=0=\chi(T^2)$（$b_0=1,b_1=2,b_2=1$，$\chi=0$）。**而 $\chi=0$ 允许处处非零的向量场**——确实存在（常向量场）。**注意这里"$e(TS^1)=0$"与"$T^2$ 可平行化"是同一件事的两面。**

> **【例子】检验三：平凡丛的托姆类就是"鼓包形式"。** 取 $M=\{pt\}$、$\xi=\varepsilon^m$，则 $E=\mathbb{R}^m$，托姆类 $U\in H^m_c(\mathbb{R}^m)$ 由"任意积分为 $1$ 的紧支 $m$ 形式"代表——**因为 $H^m_c(\mathbb{R}^m)=\mathbb{R}$ 一维，而"积分为 $1$"恰好把它归一化**。此时定理 21.3 说 $\Phi:\mathbb{R}\to H^m_c(\mathbb{R}^m)$ 是同构，$\Phi(1)=U$。**这是最朴素的托姆同构：$H^0(\{pt\})=\mathbb{R}$ 与 $\mathbb{R}^m$ 的紧支最高次上同调同构。**
>
> **推广**：$\xi=\varepsilon^m_M$（$M$ 上平凡），则 $U=\mathrm{pr}_2^*(u_0)$（$u_0$ 是 $\mathbb{R}^m$ 上的鼓包形式），定理 21.3 退化为
> $$
> H^q(M)\cong H^{q+m}_c(M\times\mathbb{R}^m)\cong H^q(M)\otimes H^m_c(\mathbb{R}^m),
> $$
> **正是 Künneth**。

> **【例子】检验四：$S^1$ 的切丛。** $\xi=TS^1$（$m=1$，奇数维），由定义 21.4 之后的结果，$\hat e(\xi)=0$，且 $\chi(S^1)=0$。**而定理 21.9 的指标和：取 $s=$ 常向量场（无零点），空和 $=0=I(0)$**。**这个例子说明"奇数维丛 Euler 类为零"与"紧流形上可以有无零点向量场"是一致的。**

> **【例子】检验五：Hopf 丛与 Gysin。** 设 $\xi=H$（$\mathbb{CP}^1$ 上的典范线丛，作为复线丛），其底实丛 $\xi_\mathbb{R}$ 的 Euler 类 $e(\xi_\mathbb{R})=c_1(H)$，积分 $=-1$（或 $+1$，取决于 $c_1$ 的归一化）。球丛 $S(\xi_\mathbb{R})=S^3$（Hopf 丛），Gysin 序列（21.7 节，$m=2$）给出
> $$
> \cdots\to H^{q-2}(\mathbb{CP}^1)\xrightarrow{\ \cup e\ }H^q(\mathbb{CP}^1)\xrightarrow{\ \pi^*\ }H^q(S^3)\to\cdots
> $$
> 取 $q=2$：$H^0=\mathbb{R}\xrightarrow{\ \cup e\ }H^2=\mathbb{R}\xrightarrow{\ \pi^*\ }H^2(S^3)=0$，故 $\cup e$ 是满射（即 $e\ne0$）；取 $q=3$：$H^1=0\to H^3(\mathbb{CP}^1)=0\to H^3(S^3)=\mathbb{R}\to H^2(\mathbb{CP}^1)=\mathbb{R}\xrightarrow{\ \cup e\ }H^4=0$，故 $H^3(S^3)\cong\mathbb{R}$。**Gysin 序列在一行之内同时算出 $e\ne0$ 与 $H^3(S^3)=\mathbb{R}$，这就是它的实用价值。**

## 21.10 记号速查与三条铁律

本章的记号比第 20 章少，但仍有几处容易混。

| 记号 | 含义 | 所在空间 |
|---|---|---|
| $\xi$、$E=E(\xi)$ | 有向实丛与全空间，$m=\operatorname{rank}\xi$ | — |
| $S(\xi\oplus1)$ | 逐纤维一点紧化 $=$ 单位球丛，纤维 $S^m$ | 紧流形 |
| $s_\infty$ | 无穷远截面 $p\mapsto(0,1)$ | $M\to S(\xi\oplus1)$ |
| $u$ | 定向类，$s_\infty^*u=0$、纤维积分 $1$ | $H^m(S(\xi\oplus1))$ |
| $U$ | 托姆类，$i_*U=u$、纤维积分 $1$ | $H^m_c(E)$ |
| $\hat e(\xi)$ | 由 $\Phi(\hat e)=U\wedge U$ 定义 | $H^m(M)$ |
| $e(\xi)$ | Euler 类（第 19 章） | $H^m(M)$ |
| $\iota(s;p)$ | 截面零点处的局部指标 $\pm1$ | $\{+1,-1\}$ |

> **【易错点】三条铁律。**
>
> **铁律一：$u\ne U$，差一个紧支集。** $u$ 在球丛上（紧，故普通上同调 $=$ 紧支集），$U$ 在 $E$ 上（非紧，必须紧支）。**两者由 (2) 的 $i_*$ 联系：$u=i_*U$。** 若你把两者混为一谈，就会问出"为什么 $U$ 的纤维积分是 $1$ 而 $u$ 也是，却不是同一个类"——**因为在 $E$ 与球丛上"纤维"的含义不同**（$E$ 的纤维是 $\mathbb{R}^m$ 非紧，球丛的纤维是 $S^m$ 紧；后者是前者的紧化）。
>
> **铁律二："乘以 $U$"提 $m$ 次，"乘以 $e$"提 $m$ 次，不要混。** $\Phi(x)=\pi^*x\wedge U$ 把 $q$ 次提到 $m+q$ 次；$e(\xi)\in H^m(M)$ 乘上去也提 $m$ 次。**两者次数相同，但住的空间不同**（$\Phi$ 的靶是 $H^*_c(E)$，乘 $e$ 的靶是 $H^*(M)$）。**联系是定理 21.11 之后的 $\Phi(e(\xi))=U\wedge U$（差一个符号/约定）。**
>
> **铁律三：局部指标 $\iota$ 依赖定向，但指标和 $\sum\iota$ 不依赖。** 若把 $M$ 或 $\xi$ 的定向反过来，每个 $\iota$ 都变号、$\hat e$ 也变号，故 (5) 两边同时变号，等式仍成立。**所以"指标和"是一个与定向无关的量（当维数为偶数时）**；而单个 $\iota$ 是有向的量。**这就是为什么 $\chi(M)$ 与定向无关。**

> **【译注】本章原文笔误清单（影响理解的）。**

| 位置 | 原文 | 应为 |
|---|---|---|
| 引理 21.14 证明 | $F(p,t)=\phi_i^{-1}\circ F(\phi_i(p),t)$ | 右边的 $F$ 应为 $G$ |
| 定义 21.4 后 | "$U\wedge U=0$ if $m$ is odd"（依赖反交换） | 正确，但需说明特征 $\ne2$ |
| 定理 21.11 证明 | $\hat e(\xi^{2m})=a^me(\xi^{2m})$ | 指数 $m/2$ 与 $m$ 的用法需与秩对齐 |
| 定理 21.13 | $\operatorname{Pf}(-F^\nabla/2\pi)$ | 符号依约定，见【推导】(己) |
| 定理 21.2 证明 | "we leave conditions (i),(ii),(iv) to the reader" | 条件 (i) 的验证应与 (ii) 一并给出 |

> **【为什么】为什么这一章的笔误比前面少？** 因为本章的技术是"组装"：托姆类、Euler 类、指标这些对象在第 10–19 章都已经定义好，本章只是把它们按逻辑顺序接起来。**组装的环节少，出错的机会就少。** 唯一的例外是引理 21.14 里那个 $F$/$G$ 的混淆——**这类"同名不同物"的错误恰恰是组装阶段的典型错误。** 读任何"综合型"的章节时，都要特别留意"同一个字母是否指同一个东西"。
## 21.11 【补充】超出原书范围：托姆类与相交数

托姆类最漂亮的用途之一是计算**相交数**。第 13 章用庞加莱对偶定义过相交形式，但那里用的是"对偶类"，而托姆类给出了对偶类的**显式代表**——**庞加莱对偶类 $=$ 法丛的托姆类（延拓为零）**。本节把这件事说清楚，并给出三个立即可用的推论。

### 庞加莱对偶 $=$ 法丛的托姆类

设 $M$ 是紧定向 $n$ 维流形，$A\subseteq M$ 是闭定向子流形，$\dim A=n-p$，法丛 $\nu\to A$ 的秩为 $p$。取 $A$ 的一个管状邻域，它微分同胚于法丛的球盘丛，而其内部同胚于 $\nu$ 的全空间 $E(\nu)$。于是有"延拓为零"的映射
$$
H^p_c\bigl(E(\nu)\bigr)\longrightarrow H^p(M),
$$
它把紧支于管状邻域内部的形式延拓为 $M$ 上的形式（在邻域外为零）。**定义 $A$ 的庞加莱对偶类为**
$$
\eta_A:=(\text{the extension of the Thom class }U_\nu)\in H^p(M).
$$

> **【推导】验证 $\eta_A$ 确实是 $A$ 的庞加莱对偶，即对任意 $p$ 形式 $\beta$，
> $$
> \int_M\eta_A\wedge\beta=\int_A\beta|_A .
> $$
> 用托姆类的"沿纤维积分 $1$"性质：在管状邻域 $E(\nu)\cong$ 邻域内，把 $\beta$ 沿纤维展开，则 $\int_{\text{fiber}}U_\nu\wedge\beta=\beta|_A$（因为 $U_\nu$ 沿纤维积分为 $1$，而 $\beta$ 的限制就是"沿纤维积掉"的结果）。**这就是"沿纤维积分"（第 10 章）的标准应用**：
> $$
> \int_{E(\nu)}U_\nu\wedge\beta=\int_A\pi_*\bigl(U_\nu\wedge\beta\bigr)=\int_A\beta|_A\cdot\pi_*U_\nu=\int_A\beta|_A .
> $$
> 而邻域外 $\eta_A=0$，故在 $M$ 上的积分等于在邻域上的积分。**所以"托姆类"与"庞加莱对偶类"是同一个东西的两种说法**：前者强调"沿纤维归一化"，后者强调"与 $A$ 对偶"。**第 13 章的抽象对偶，在这里有了显式代表。**

### 推论一：Euler 类 $=$ 零截面的自交数

取 $A=s_0(M)\subseteq E(\xi)$（零截面），其法丛就是 $\xi$ 本身，故 $\eta_A=U$（托姆类）。于是由引理 21.5 与定理 21.11，
$$
e(\xi)=s_0^*(U)=s_0^*(\eta_{s_0(M)}) .
$$
**几何含义**：$e(\xi)$ 是"零截面的自交数"——把零截面稍微扰动一下（用一个截面 $s$），它与原来的零截面相交于 $s$ 的零点，每个零点贡献 $\pm1$（正是局部指标！）。**于是定理 21.9 可以重述为：**
$$
\int_Me(\xi)=s_0(M)\cdot s_0(M)=\text{(signed count of intersections)}=\sum_p\iota(s;p) .
$$
**这就是定理 21.9 的几何证明思路**（原书用的是形式版本的托姆类；两者本质相同）。

> **【例子】$S^2$ 上的自交数。** 取 $M=S^2$、$\xi=TS^2$（$p=2$）。零截面 $s_0(S^2)\subset TS^2$ 是 $4$ 维流形中的 $2$ 维子流形。它的自交数是
> $$
> \int_{S^2}e(TS^2)=\chi(S^2)=2 .
> $$
> **直观上**：把零截面沿"北向"扰动，扰动后的截面（一个向量场）与原零截面交于该向量场的零点；取一个只有两个指标 $+1$ 零点的向量场（例如"从南极指向北极"的梯度场），交点数是 $2$。**这是"$e=$ 自交数"最直观的例子。**

### 推论二：两个子流形的相交数

设 $A,B\subseteq M$ 是闭定向子流形，$\dim A=n-p$、$\dim B=p$，且横截相交（即在交点处 $T_aA\oplus T_aB=T_aM$）。则
$$
A\cdot B:=\int_M\eta_A\wedge\eta_B=\int_B\eta_A=\sum_{a\in A\cap B}\operatorname{sign}(a),
$$
其中 $\operatorname{sign}(a)$ 由"$T_aA\oplus T_aB$ 的定向与 $T_aM$ 的定向是否一致"决定（$+1$ 或 $-1$）。

> **【推导】为什么"相交数 $=\int_B\eta_A$"是对的。** 因为 $\eta_A$ 的支集在 $A$ 的管状邻域内，而 $B$ 与该邻域的交是"$B$ 在若干点附近的小片"。$\eta_A$ 沿法纤维积分为 $1$，故 $\int_B\eta_A$ 就是"$B$ 穿过管状邻域的次数，带符号"——**每一次穿过对应一个交点，符号由定向决定**。**这与"$A\cdot B=\sum\pm1$"的拓扑定义一致。**

> **【例子】环面上的两条曲线。** 取 $M=T^2=\mathbb{R}^2/\mathbb{Z}^2$，$A=\{x_1=0\}$（一个圆）、$B=\{x_2=0\}$（另一个圆）。它们交于一点，符号 $+1$，故 $A\cdot B=1$。而 $\eta_A=\mathrm{d}x_2$、$\eta_B=\mathrm{d}x_1$（适当归一化），$\int_{T^2}\mathrm{d}x_2\wedge\mathrm{d}x_1=-1$ 或 $+1$ 取决于定向——**调好符号后与 $1$ 相符**。**若把 $B$ 换成"斜率为 $2$ 的闭曲线"，则 $A\cdot B=2$（相交两次）**——**相交数正是"绕数"的推广**（第 11 章的环绕数在这里获得统一的解释）。

### 推论三：相交形式与"必须相交"的判据

由推论二，相交数只依赖上同调类，故**若 $A\cdot B\ne0$，则任何与 $A$ 同调的闭子流形必与 $B$ 相交**（因为它们有相同的 $\eta_A$，故相交数相同）。**这就是"相交数给出存在性障碍"的精确含义**：

> **两条子流形若相交数非零，就不可能被扰动分开。**

> **【为什么】这条判据对你的目标（相空间）有什么用？** 它把"动力学的不变流形"变成了"不可分离的拓扑对象"：
> - 平衡点的**稳定流形** $W^s$ 与**不稳定流形** $W^u$ 若相交数非零，则它们的相交（同宿轨道）**不可能被小扰动消除**——这是同宿轨道存在性的拓扑障碍。
> - 周期轨的管状邻域与某个截面（Poincaré 截面）的相交数非零，则该周期轨**必须穿过**该截面。
> - 在哈密顿系统里，能量面与某个子流形的相交数给出"该能量面上必须有周期轨"的判据（这类论证在辛几何里发展成了 Floer 同调）。
>
> **一句话：相交数是"拓扑层面的存在性定理"**，而托姆类给了它可计算的形式。**这是本章与你的目标之间最直接的一座桥。**

> **【补充】超出原书范围：相交形式与庞加莱对偶的完整图景。** 第 13 章的庞加莱对偶给出
> $$
> H^p(M)\times H^{n-p}(M)\longrightarrow\mathbb{R},\qquad ([\alpha],[\beta])\longmapsto\int_M\alpha\wedge\beta ,
> $$
> 这是**非退化**配对。把它限制在两个子流形的对偶类上，就得到相交形式。**对偶数维流形，$p=n/2$ 时的自配对 $A\cdot A$ 叫做自交数**，它的符号与"$A$ 的法丛的 Euler 类"的积分有关——这正是推论一。**在 $4$ 维流形上，相交形式是分类流形的核心不变量（Freedman 定理），这是本章技术的最高级应用之一**，但完全超出本书范围，此处只作定位。
## 21.12 本章的逻辑结构：一张依赖图

本章定理多、引用密，最后梳理一次"谁用谁"，以免读成一盘散沙。

| 结果 | 依赖 | 作用 |
|---|---|---|
| 定理 21.2（定向类存在唯一） | 定理 20.1、定理 13.9、命题 13.4 | 造出 $u$，球丛上同调自由 |
| 式 (2)（短正合序列） | 命题 13.11、$s_\infty^*\pi^*=\mathrm{id}$ | 把 $u$ 变成紧支类 $U$ |
| 定理 21.3（托姆同构） | (2)、定理 21.2 | 主定理：$H^q(M)\cong H^{m+q}_c(E)$ |
| 定义 21.4（$\hat e$） | 定理 21.3、反交换性 | 造底空间类 |
| 引理 21.5（$s^*U=\hat e$） | 引理 21.3、$s\circ\pi\simeq\mathrm{id}$ | $\hat e$ 的几何意义 |
| 引理 21.6、21.7（自然性、可乘性） | 引理 21.5、富比尼 | $\hat e$ 满足 Euler 类公理 |
| 定理 21.11（$\hat e=e$） | 引理 21.5–21.7、定理 19.8、例 21.10 | 统一两条定义 |
| 定理 21.9（指标公式） | 引理 21.14、换元公式、定理 21.11 | 局部 $=$ 整体 |
| 定理 21.12（$\int e=\chi$） | 定理 21.9、引理 12.8、庞加莱–霍普夫 | 拓扑版 |
| 定理 21.13（广义 G–B） | 定理 21.12、Chern–Weil（第 19 章） | 几何版 |
| 21.7 节（Gysin） | (2)、托姆同构、球盘对 | 球丛上同调的计算工具 |

> **【推导】这张图告诉你"证明的骨架"是什么。** 全章只有**两个**真正的构造性步骤：
> 1. **造 $u$**（定理 21.2）：在球丛上用定理 13.9 归纳，得到一个"沿纤维积分为 $1$、沿无穷远为零"的类。
> 2. **把 $u$ 变成 $U$**（式 (2)）：用紧对的长正合序列，$u=i_*U$。
>
> **其余全是"用"。** 托姆同构是"乘以 $U$"；$\hat e$ 是"$U^2$ 的原像"；三条引理是"$U$ 的函子性"；定理 21.9 是"$U$ 的局部展开"；定理 21.12、21.13 是"把 21.9 用在切丛上"。**所以本章的技术重量集中在 21.2 与 21.3 两节；后面的 21.4–21.6 是"把这两节的结果榨干"。** 若时间有限，**优先吃透 21.2 与 21.3**，其余可以按需回查。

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

> **【推导】把普法夫量定义成"2 形式的外幂系数"——这样所有符号自动正确。** 设 $A=(a_{ij})$ 是 $2n\times2n$ 反对称矩阵，对应 2 形式
> $$
> \omega_A=\sum_{i<j}a_{ij}\,\mathrm{d}x_i\wedge\mathrm{d}x_j .
> $$
> 则 $\omega_A^n$ 是最高次形式，必为某常数乘 $\mathrm{d}x_1\wedge\cdots\wedge\mathrm{d}x_{2n}$。**定义**
> $$
> \omega_A^n=n!\,\operatorname{Pf}(A)\,\mathrm{d}x_1\wedge\cdots\wedge\mathrm{d}x_{2n} .
> $$
> **$n=1$**：$\omega_A=a_{12}\mathrm{d}x_1\wedge\mathrm{d}x_2$，故 $\operatorname{Pf}(A)=a_{12}$，而 $\det A=a_{12}^2=\operatorname{Pf}^2$。
>
> **$n=2$**：$\omega_A=\sum_{i<j}a_{ij}\mathrm{d}x_i\wedge\mathrm{d}x_j$，展开 $\omega_A\wedge\omega_A$ 并收集 $\mathrm{d}x_1\wedge\mathrm{d}x_2\wedge\mathrm{d}x_3\wedge\mathrm{d}x_4$ 的系数：来自 $\{12\}\cup\{34\}$ 的贡献 $2a_{12}a_{34}$（两个次序都算），来自 $\{13\}\cup\{24\}$ 的贡献 $-2a_{13}a_{24}$（交换次序时出一个负号），来自 $\{14\}\cup\{23\}$ 的贡献 $2a_{14}a_{23}$。故
> $$
> \omega_A^2=2\bigl(a_{12}a_{34}-a_{13}a_{24}+a_{14}a_{23}\bigr)\mathrm{d}x_1\wedge\cdots\wedge\mathrm{d}x_4 ,
> $$
> 与 $\omega_A^2=2!\,\operatorname{Pf}(A)\,\mathrm{d}x_1\wedge\cdots\wedge\mathrm{d}x_4$ 比较得
> $$
> \operatorname{Pf}(A)=a_{12}a_{34}-a_{13}a_{24}+a_{14}a_{23} \qquad(4\times4\text{ standard formula}) .
> $$
>
> **$\operatorname{Pf}^2=\det$ 的证明**：由 $\omega_A$ 是 2 形式，$\omega_A^n\wedge\omega_A^n=\omega_A^{2n}$；而 $\omega_A^{2n}$ 与 $\det$ 的定义（用 $\omega_A$ 的矩阵在基下的行列式）一致，两边比较系数即得。**这条性质是"普法夫量是行列式的平方根"的精确含义，也是它能充当"体积元"的原因。**
>
> **结论**：**唯一需要记住的是 $\omega_A^n=n!\operatorname{Pf}(A)\mathrm{d}x_1\wedge\cdots\wedge\mathrm{d}x_{2n}$。** 它自动处理了所有符号与重复计数，比组合公式好用得多。

**（乙）为什么必须偶数维。** 反对称矩阵在奇数阶时**必然奇异**（$\det A=\det(-A^t)=(-1)^{2n+1}\det A=-\det A$），故 $\det=\operatorname{Pf}^2=0$。所以"普法夫量"只在偶数阶有非平凡的定义。**几何上**：Euler 形式是"体积形式的类比"，而定向流形上只有偶数维才能用"$n$ 次外幂"造出最高次形式——**奇数维的 Euler 类恒为零，所以没有"Euler 形式"可言。**

**（丙）为什么用 $\operatorname{Pf}$ 而不用 $\det$。** 因为 $\det(F^\nabla)$ 是**偶数次**的外形式之积，但它不是"最高次"——对 $2n$ 维丛，$\det(F)$ 是 $4n$ 次形式，超出维数（为零）；而 $\operatorname{Pf}(F)$ 恰好是 $2n$ 次，正好是体积形式的次数。**所以 $\operatorname{Pf}$ 是"把曲率变成最高次形式"的唯一自然方式。** 这也解释了为什么 Euler 类只对偶数维丛存在。

> **【常见困惑】"定理 21.13 只对偶数维，那奇数维流形的 Euler 示性数怎么办？"** 答案是：**奇数维紧流形的 $\chi=0$**（庞加莱对偶给出 $b_p=b_{n-p}$，$n$ 奇时交替和为零），所以"$\int=\chi$"退化为"$0=0$"，不需要公式。**而奇数维流形的 Euler 类（若有切丛）也恒为零**（20.6 节的论证：$e(E)=-e(E)$）。**两边都为零，公式平凡成立。** 所以定理 21.13 只写偶数维，不是遗漏，而是"奇数维无内容"。

## 21.14 【补充】超出原书范围：Euler 类的三张面孔

同一张脸，三种画法。本章与第 19 章给出的三条定义，其实说的是同一个类。把它们并排放在一起，是本章最好的复习。

| 面孔 | 定义方式 | 直观 |
|---|---|---|
| **障碍** | $e(\xi)=s^*(U)$，$s$ 横截于零截面 | "有没有非零截面"的障碍 |
| **曲率** | $e(\xi)=\bigl[\operatorname{Pf}(-F^\nabla/2\pi)\bigr]$ | 曲率的普法夫量的积分 |
| **自交** | $e(\xi)$ 对偶于零截面的自交 | 零截面"自己和自己相交几次" |

> **【推导】三张面孔为什么是同一张脸——三句话的证明。**
>
> **（甲）障碍 $=$ 自交。** 由推论一：零截面的对偶类是托姆类 $U$，其自交数是 $\int_Me(\xi)$；而 $e(\xi)=s_0^*U$（引理 21.5 $+$ 定理 21.11）。**所以"障碍"与"自交"是同一件事的两种说法：$e$ 既是"零点计数"，又是"自交数"。**
>
> **（乙）自交 $=$ 曲率。** 由 Chern–Weil（第 19 章）：$\operatorname{Pf}(-F^\nabla/2\pi)$ 的上同调类与联络无关，且在标准例子（$S^2$ 或 $\mathbb{CP}^1$）上与 $e$ 的归一化一致；由公理唯一性（定理 19.8）两者相等。**所以"曲率"是"自交"的解析表达。**
>
> **（丙）三合一。** 于是
> $$
> \begin{aligned}
> \underbrace{\#\{\text{zeroes, signed}\}}_{\text{obstruction}}
> &=\underbrace{\int_Me(\xi)}_{\text{self-intersection}}\\
> &=\underbrace{\int_M\operatorname{Pf}\Bigl(\frac{-F^\nabla}{2\pi}\Bigr)}_{\text{curvature}} .
> \end{aligned}
> $$
> **第一等号是定理 21.9，第二等号是定理 21.11 $+$ Chern–Weil，第三等号是定理 21.13。** 三个定理，一条链。

> **【为什么】为什么要专门强调"三张面孔"？** 因为**不同的面孔适合不同的计算**：
> - 要**证明不存在性**（"没有非零截面"），用**障碍**面孔：只要 $e\ne0$。
> - 要**从方程算**（"给定度量/联络，积分是多少"），用**曲率**面孔：直接积 $\operatorname{Pf}$。
> - 要**做几何/拓扑的计数**（"两条子流形相交几次"），用**自交**面孔：算相交数。
>
> **同一个类，三种用法，这是示性类理论最实用的地方。** 而把三者等同起来的，正是本章的托姆同构——**它把"障碍"（截面）、"自交"（子流形）、"曲率"（微分形式）三种语言翻译成同一个上同调类。**

## 21.15 自检六问与继续阅读的方向

### 自检六问（能答上来就算读完本章）

**问一：为什么托姆同构的靶是紧支集上同调？** 因为托姆类是"沿纤维的鼓包形式"，它在纤维方向紧支；而沿纤维积分只在紧支形式上定义。**用普通上同调则托姆类不存在**（$E$ 非紧，$H^m(E)$ 一般不等于 $H^m_c(E)$）。

**问二：定向类 $u$ 与托姆类 $U$ 的关系是什么？** $u=i_*(U)$，其中 $i:E\hookrightarrow S(\xi\oplus1)$ 是"挖掉无穷远截面"的包含。$u$ 在球丛上（紧，普通 $=$ 紧支），$U$ 在全空间上（非紧，必须紧支）。**$s_\infty^*u=0$ 正是"$u$ 来自紧支类"的标记。**

**问三：为什么 $\hat e(\xi)=e(\xi)$ 的证明只需检查一个例子？** 因为 $\hat e$ 满足 Euler 类的公理（自然性 $+$ 可乘性），而公理化的 Euler 类在偶数维上只差一个常数倍（式 (3)）；这个常数由 $\mathbb{CP}^1$ 上的典范例子（例 21.10）定出为 $1$。**"公理 $+$ 一个归一化例子"就是示性类相等的标准证法。**

**问四：定理 21.9 的右边为什么是 $\pm1$ 的和，而不是"零点个数"？** 因为每个零点贡献的是**局部指标** $\iota(s;p)=\operatorname{sign}\det(D_pF)$，可以为负。**若去掉符号，等式就不成立**（例如 $S^2$ 上"从南极指向北极"的梯度场：两个零点、指标都是 $+1$，和为 $2=\chi(S^2)$；而若取一个有 $4$ 个零点的向量场，指标可以是 $+1,+1,+1,-1$，和为 $2$ 而零点个数是 $4$）。

**问五：广义高斯–博内公式为什么被称为"广义"？** 因为 $n=1$ 时它退化为经典高斯–博内 $\int_MK\,\mathrm{d}A=2\pi\chi(M)$；$n>1$ 时它用"普法夫量"代替"高斯曲率"，是同一个等式在高维的推广。**"广义"之处还在于：它对任一度量联络都成立**（左边与联络无关，因为它是一个示性类的积分）。

**问六：为什么用 $S(\xi\oplus1)$ 而不是 $S(\xi)$？** 两个原因。一、**纤维维数要对**：$S(\xi)$ 的纤维是 $S^{m-1}$，而托姆同构要把 $H^q(M)$ 送到 $H^{q+m}$，需要"沿纤维积掉 $m$ 个方向"；加一个平凡线丛后纤维变成 $S^m$，正好与 $E$ 的纤维维数 $m$ 匹配。二、**要有无穷远截面**：$S(\xi)$ 一般没有自然截面（球丛是否存在截面本身是拓扑问题），而 $S(\xi\oplus1)$ 有 $s_\infty(p)=(0,1)$，即"逐纤维一点紧化的无穷远点"，永远存在。**所以 $\xi\oplus1$ 不是技术赘余，而是"让球丛自带一个无穷远点"的必要装置。**从另一个角度看，$S(\xi\oplus1)$ 就是 $E$ 的逐纤维紧化——**"紧化"这个操作本身就把"无穷远"变成了一个具体的点，从而让"在无穷远处消失"（定义 21.1(a)）成为一条可以书写的条件。**

### 继续阅读的方向

本书到此结束。若你要往深处走，下面四条路线按"离本书最近"排序：

1. **奇异/单纯上同调与 de Rham 定理**：本书只用 de Rham 理论（实系数、微分形式）。要把计算结果与组合/胞腔信息对照（例如整系数、挠），需要奇异上同调。标准教材：Hatcher《Algebraic Topology》第 2–3 章；Bott–Tu《Differential Forms in Algebraic Topology》给出 de Rham 版本的完整处理（含谱序列与 Čech–de Rham 同构）。
2. **示性类的完整理论**：Milnor–Stasheff《Characteristic Classes》是经典，含本章第 20 章略去的"有向格拉斯曼流形胞腔"与"万有丛的 Borel 呈现"。陈类的公理化处理见 Husemoller《Fibre Bundles》。
3. **指标定理**：本章的定理 21.9、21.12 是**指标定理**的最初形态（把分析量 $=$ 拓扑量）。进一步是 Atiyah–Singer 指标定理（椭圆算子、$K$ 理论、热核证明）。入门可读 Roe《Elliptic Operators, Topology and Asymptotic Methods》或 Berline–Getzler–Vergne。
4. **辛几何与动力系统**（最贴合你的目标）：本章的相交数、Euler 类、Poincaré–Hopf 在辛流形上有更强的形式（Arnold 猜想、Floer 同调、Gromov–Witten 不变量）。入门：Arnold《Mathematical Methods of Classical Mechanics》（相空间的几何）；进阶：McDuff–Salamon《Introduction to Symplectic Topology》。

> **【与后文】** 严格地说，本章是全书最后一章，没有"后文"。但若把"后文"理解为"书的边界之外"，那么**下一站就是第 21.15 节列出的四条路线**。**其中第 4 条（辛几何）与你的目标最直接相关**：它把本书的"静态拓扑"（洞、Euler 数、示性类）升级为"动态拓扑"（周期轨的存在性、哈密顿系统的刚性），而你手里的 $H^*$、$\chi$、$e$、托姆类正是那门理论的入场券。

---

## 本章小结

- **概念链条**：有向丛 $\xi$ $\to$ 球丛 $S(\xi\oplus1)$（逐纤维一点紧化）$\to$ 无穷远截面 $s_\infty$ $\to$ **定向类 $u$**（定义 21.1：$s_\infty^*u=0$、纤维积分 $1$）$\to$ 定理 21.2（存在唯一，球丛上同调自由）$\to$ 紧对长正合序列与式 (2) $\to$ **托姆类 $U$**（$i_*U=u$）$\to$ **定理 21.3（托姆同构）** $\Phi(x)=\pi^*x\wedge U$ $\to$ **定义 21.4（$\hat e$：$\Phi(\hat e)=U\wedge U$）** $\to$ 引理 21.5（$s^*U$）$\to$ 引理 21.6、21.7（自然性、可乘性）$\to$ **定理 21.11（$\hat e=e$）** $\to$ 横截性与局部指标（定义 21.8）$\to$ **定理 21.9（$I(\hat e)=\sum\iota$）** $\to$ 引理 21.14 与式 (7)（定理 21.9 的证明）$\to$ **定理 21.12（$\int e(\tau_M)=\chi(M)$）** $\to$ **定理 21.13（广义高斯–博内）** $\to$ Gysin 序列（21.7 节）$\to$ 相交数（21.11 节）。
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
  10. $e(\xi)$ $=$ 零截面的自交数；相交数 $=\int_M\eta_A\wedge\eta_B$。
- **与全书的接口（也是本书的收束）**：本章把全书四条主线接在一起：
  - **分析线**（第 3、10 章）：外微分、斯托克斯、沿纤维积分 $\to$ 托姆类的"沿纤维归一化"；
  - **拓扑线**（第 5–7、13 章）：上同调、同伦不变性、庞加莱对偶 $\to$ 托姆同构与相交数；
  - **几何线**（第 15–20 章）：联络、曲率、示性类、分裂原理 $\to$ Euler 类 $=$ 曲率积分；
  - **动力学线**（第 11–12 章）：零点、局部指标、庞加莱–霍普夫 $\to$ 定理 21.9、21.12。
  **四条线在定理 21.13 处汇合**：
  $$
  \begin{aligned}
\underbrace{\int_M\operatorname{Pf}\Bigl(\frac{-F^\nabla}{2\pi}\Bigr)}_{\text{curvature (geometry)}}
&=\chi(M)\\
&=\underbrace{\sum_{X(p)=0}\operatorname{ind}(X;p)}_{\text{index sum (dynamics)}} .
\end{aligned}
  $$
  **这条公式就是全书的名字：《从微积分到上同调》——从微积分的曲率积分出发，走到上同调的 Euler 示性数。**

> **【结语】** 读到这里，你已经走完了从"什么时候有原函数"（第 1 章）到"曲率积分等于 Euler 示性数"（第 21 章）的全过程。回头看一眼：**全书只做了一件事——把"局部的、可计算的量"与"整体的、拓扑的量"划等号。** 第 1 章的两个积分构造是它的雏形，第 3 章的同伦算子是它的第一次系统化，第 12 章的指标公式与第 21 章的高斯–博内公式是它的两次大成。**而支撑这一切的技术，只有三件：外微分与 $\mathrm{d}^2=0$（第 3 章）、正合序列（第 4 章）、以及托姆类（本章）。**
>
> 对你的目标（计算微分方程相空间的拓扑）而言，最后的建议是：**先用 $\chi$ 与 $H^*$ 把相空间的整体形状摸清楚，再用示性类与托姆同构回答"哪些动力学行为被拓扑禁止"。** 前者给你地图，后者给你边界。**而"地图 $+$ 边界"正是理解一个动力系统最要紧的两件事。**若你只记住一句话，请记住这一句：**拓扑不改变动力学，但它规定了动力学能在哪里发生。**这句话是全书四层工具的共同精神：它们不告诉你轨道怎么走，但告诉你哪些轨道根本不可能存在。

> **【最后的建议】如果只允许你带走三件东西，带走这三件。** 一、**$\mathrm{d}^2=0$**：它让"闭"与"恰当"分家，而两者之差就是全部拓扑（第 3 章）。二、**长正合序列**：它是唯一的"算法"，把无法直接算的量夹在已知量之间（第 4、5 章）。三、**托姆类**：它让局部与整体划等号，从而让曲率积分等于 Euler 示性数（本章）。**其余的定理、公式、技巧，都可以在需要时回头查；但这三件是"思维方式"，查不到，只能长在身上。**
