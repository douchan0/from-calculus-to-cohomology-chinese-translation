# 第 19 章 Euler 类（The Euler Class）

> **【导读】** 上一章用 Pfaffian 之外的「不变多项式」$\sigma_k,s_k$ 为**复**丛造了陈类。本章做一件几乎平行的事：用 **Pfaffian** 为**定向偶数秩实**丛造一个类，称为 **Euler 类** $e(\xi)$。它与陈类的关系一句话就能说清：**复丛的最高陈类就是其实化丛的 Euler 类**（定理 19.6：$e(\zeta_{\mathbb{R}})=c_k(\zeta)$）。但 Euler 类本身值得单独讲，因为它是「**定向实丛的障碍**」：$e(\xi)\ne0$ 意味着 $\xi$ 没有处处非零的截面；对切丛 $\xi=TM$，这意味着「流形上不存在处处非零的向量场」——这正是第 12 章 Poincaré–Hopf 定理的微分形式版本，第 21 章会证明 $\int_Me(TM)=\chi(M)$。
>
> 本章的技术路线与上一章严格平行，只有一处关键差异：**Pfaffian 只在定向正交归一标架下不变**（$\operatorname{Pf}(BAB^{\mathsf{t}})=\operatorname{Pf}(A)\det B$，附录 B 定理 B.5），所以「换标架」时多出一个 $\det B$ 因子，**要求 $\det B=1$，即标架必须定向**。换成反向标架时，局部的 Pfaffian 形式变号；因此这一构造使用定向。$\operatorname{Pf}(A)^2=\det A$ 则将在命题 19.9 中给出 $e(\xi)^2$ 与最高 Pontryagin 类的关系。
>
> 本章的证明结构：度量联络（定义 19.1）$\to$ 曲率反对称（局部计算）$\to$ Pfaffian 良定义（(1)–(3)）$\to$ 闭性（引理 18.1 的实版本）$\to$ 与度量、联络无关（引理 19.2 + 同伦）$\to$ 定义 19.4 $\to$ 用实分裂原理证明唯一性（定理 19.7、19.8）$\to$ 与陈类、Pontryagin 类的关系（定理 19.6、命题 19.9）。**每一步都能在上一章找到对应物**，读的时候请对照着看。
>
> 预备知识：第 16 章（丛的运算、直和、对偶）、第 17 章（联络、曲率、比安基、迹）、第 18 章（陈类、陈特征、分裂原理、Pfaffian 出现的附录 B）、附录 B（Pfaffian 的定义、定理 B.5 与 B.6）。**19.8 节与 19.9 节是译者加的【补充】**，分别讲「Euler 类作为障碍」与「从第 21 章 Thom 同构导出的 Gysin 序列」。

> 本译本的小节标题由译者添加，与原文页码无对应；原书编号（定义 19.1、引理 19.2、定义 19.4、定理 19.6–19.8、命题 19.9）一律保留。**19.8 节起为译者所加的【补充】**：19.8 讲「Euler 类作为障碍」，19.9 讲 Gysin 序列与 Thom 类，19.10–19.24 是例子、对照表、练习与复盘。第一遍可只读 19.1–19.7（原文部分）。

> **给你的阅读建议**：若你的目标只是「用 Euler 类判断相空间有没有平衡点」，可以只读 19.4、19.5、19.8 三节与 19.23 节的四条判据；若你要做曲率积分（Gauss–Bonnet），请把 19.1–19.5 连起来读；若你要读第 21 章，请先读 19.9 节（Gysin 与 Thom 的预告）。**本章的每个补充节都可以独立阅读，不必按顺序。**

## 19.1 度量联络与反对称的曲率

设 $\xi$ 是 $M$ 上带内积 $\langle\cdot,\cdot\rangle$ 的光滑**实** $2k$ 维向量丛（注意：偶数维）。内积诱导出配对

$$
\langle\cdot,\cdot\rangle:\Omega^i(\xi)\otimes\Omega^j(\xi)\to\Omega^{i+j}(M);\qquad
\langle\omega_1\otimes s_1,\ \omega_2\otimes s_2\rangle=\omega_1\wedge\omega_2\otimes\langle s_1,s_2\rangle,
$$

其中 $\langle s_1,s_2\rangle$ 是把 $p\in M$ 送到 $\langle s_1(p),s_2(p)\rangle$ 的函数，$\omega_1,\omega_2\in\Omega^*(M)$。

**定义 19.1**　$(\xi,\langle\cdot,\cdot\rangle)$ 上的联络 $\nabla$ 称为**度量的**（metric）或**正交的**（orthogonal），如果

$$
\mathrm{d}\langle s_1,s_2\rangle=\langle\nabla s_1,s_2\rangle+\langle s_1,\nabla s_2\rangle .
$$

我们把这一条件用正交归一标架下的联络形式 $A$ 局部地表达出来。设 $e_1,\ldots,e_{2k}\in\Omega^0(\xi)$ 是 $U$ 上的截面，使 $e_1(p),\ldots,e_{2k}(p)$ 对 $p\in U$ 构成 $\xi_p$ 的正交归一基。设 $A$ 是相应的联络形式，

$$
\nabla(e_i)=\sum_jA_{ij}\otimes e_j .
$$

> **【译注】** 原文此处印作「设 $e_1,\ldots,e_k\in\Omega^0(\xi)$」，但 $\xi$ 的秩是 $2k$，一个基应有 $2k$ 个元素；页面图亦如此，属笔误。本译本按 $e_1,\ldots,e_{2k}$ 书写（下面用到的指标 $i,\ell$ 都跑遍 $1,\ldots,2k$）。

对每一对 $(i,\ell)$，在 $U$ 上有 $\langle e_i,e_\ell\rangle=\delta_{i\ell}$，故 $\mathrm{d}\langle e_i,e_\ell\rangle=0$。若 $\nabla$ 是度量的，

$$
\begin{aligned}
0&=\langle\textstyle\sum_jA_{ij}\otimes e_j,\ e_\ell\rangle+\langle e_i,\ \sum_jA_{\ell j}\otimes e_j\rangle\\
&=\sum_jA_{ij}\langle e_j,e_\ell\rangle+\sum_jA_{\ell j}\langle e_i,e_j\rangle=A_{i\ell}+A_{\ell i}.
\end{aligned}
$$

于是**正交归一标架下的联络矩阵是反对称的**。反之，若 $A$ 关于正交归一标架反对称，则 $\nabla$ 是度量的。

> **【推导】把最后一步「反之」也写出来。** 设 $A$ 反对称（$A_{i\ell}+A_{\ell i}=0$）。对任意截面 $s=\sum f_ie_i$、$t=\sum g_\ell e_\ell$，
> $$
> \langle\nabla s,t\rangle+\langle s,\nabla t\rangle
> =\sum_{i,\ell}\bigl(\mathrm{d}f_i\,g_\ell+f_i\,\mathrm{d}g_\ell\bigr)\delta_{i\ell}+\sum_{i,j,\ell}\bigl(f_iA_{ij}g_\ell\delta_{j\ell}+f_ig_\ell A_{\ell j}\delta_{ij}\bigr).
> $$
> 第一组是 $\mathrm{d}\bigl(\sum_if_ig_i\bigr)=\mathrm{d}\langle s,t\rangle$；第二组是
> $$
> \sum_{i,\ell}f_ig_\ell(A_{i\ell}+A_{\ell i})=\sum_{i,\ell}f_ig_\ell\cdot0=0
> $$
> ✓。故 $\nabla$ 度量 ✓。**这条「反对称 $\iff$ 度量」的等价，是本章后续一切计算的前提**：只有反对称的曲率矩阵，才能谈 Pfaffian。

> **【为什么用度量联络】** 度量联络的曲率在正交归一标架中反对称，故可以取 Pfaffian。固定丛的度量后可选多条度量联络；后面会证明得到的上同调类与选择无关。
>
> **【推导】曲率的反对称性。** $A^\mathsf t=-A$ 蕴含 $(\mathrm d A)^\mathsf t=-\mathrm d A$。对于二次项，
> $$
> (A\wedge A)_{ji}
> =\sum_\ell A_{j\ell}\wedge A_{\ell i}
> =\sum_\ell A_{\ell j}\wedge A_{i\ell}
> =-\sum_\ell A_{i\ell}\wedge A_{\ell j}
> =-(A\wedge A)_{ij}.
> $$
> 第二个等号用了两个矩阵元的反对称性，第三个等号用了两个 $1$ 形式互换时出现的负号。两项都反对称，所以 $F=\mathrm d A-A\wedge A$ 反对称。

现在设 $F^\nabla\in\Omega^2(\mathrm{Hom}(\xi,\xi))$ 是**度量联络**的曲率。取 $\xi|_U$ 的正交归一标架后，

$$
\Omega^2\bigl(\mathrm{Hom}(\xi,\xi)|_U\bigr)\cong M_{2k}\bigl(\Omega^2(U)\bigr).
$$

由第 17 章的曲率公式 (10)，相应的 $2$ 形式矩阵为

$$
F^\nabla(\mathbf{e})=\mathrm{d}A-A\wedge A,
$$

其中 $A$ 是相应于 $\mathbf{e}$ 的联络形式。特别地，$F^\nabla(\mathbf{e})$ 反对称，从而可以把附录 B 的 **Pfaffian 多项式**作用于 $F^\nabla(\mathbf{e})$，得到

$$
\operatorname{Pf}\bigl(F^\nabla(\mathbf{e})\bigr)\in\Omega^{2k}(U). \qquad (1)
$$

## 19.2 Pfaffian 与良定义性

> **【补充】回顾 Pfaffian（附录 B）。** 对反对称矩阵 $A\in\mathfrak{so}_{2k}$，令 $\omega(A)=\frac12\sum_{i,j}A_{ij}e_i\wedge e_j$（把 $A$ 看成 $2$ 形式），由
> $$
> \omega(A)\wedge\cdots\wedge\omega(A)=k!\,\operatorname{Pf}(A)\,\mathrm{vol},\qquad \mathrm{vol}=e_1\wedge e_2\wedge\cdots\wedge e_{2k}
> $$
> 定义 $\operatorname{Pf}(A)$。两条基本性质（附录 B 定理 B.5）：
> $$
> \operatorname{Pf}(A)^2=\det(A),\qquad \operatorname{Pf}(BAB^{\mathsf{t}})=\operatorname{Pf}(A)\det(B).
> $$
> 第一条说明 Pfaffian 的平方等于行列式；第二条说明当 $\det B=1$ 时它保持不变——这正是「定向」进入本章的地方。

在 $U$ 上的另一个正交归一标架 $\mathbf{e}'$ 下，

$$
F^\nabla(\mathbf{e}')_p=B_p\,F^\nabla(\mathbf{e})_p\,B_p^{-1}, \qquad (2)
$$

其中 $B_p$ 是 $\mathbf{e}(p)$ 与 $\mathbf{e}'(p)$ 之间的正交过渡矩阵。现在进一步假设向量丛 $\xi$ 是**定向的**，且 $\mathbf{e}(p)$、$\mathbf{e}'(p)$ 是 $\xi_p$ 的**定向**正交归一基。则 $B_p\in SO_{2k}$，从而由定理 B.5，

$$
\operatorname{Pf}\bigl(F^\nabla(\mathbf{e})\bigr)=\operatorname{Pf}\bigl(F^\nabla(\mathbf{e}')\bigr). \qquad (3)
$$

于是 $\operatorname{Pf}(F^\nabla)$ 成为 $M$ 上良定义的**整体** $2k$ 形式。引理 18.1 的证明表明 $\operatorname{Pf}(F^\nabla)$ 是**闭**的 $2k$ 形式。

> **【推导】为什么 (3) 成立、而一般的 $B$ 不行。** 由 (2) 与定理 B.5(ii)：
> $$
> \operatorname{Pf}\bigl(F(\mathbf{e}')\bigr)=\operatorname{Pf}\bigl(BF(\mathbf{e})B^{-1}\bigr)=\operatorname{Pf}\bigl(BF(\mathbf{e})B^{\mathsf{t}}\bigr)=\operatorname{Pf}\bigl(F(\mathbf{e})\bigr)\det B .
> $$
> 最后一步用了 $B^{-1}=B^{\mathsf{t}}$（正交矩阵）。**如果 $B\in O_{2k}$ 但 $\det B=-1$，则 $\operatorname{Pf}$ 变号**——所以「不依赖标架」只在 $SO_{2k}$ 中成立，即**必须在定向标架之间比较**。这就是「Euler 类需要定向」的全部内容：**Pfaffian 是 $SO_{2k}$-不变的，而不是 $O_{2k}$-不变的。**
>
> **对照陈类**：陈类用的是 $\sigma_k$，而 $\sigma_k(gAg^{-1})=\sigma_k(A)$ 对**一切**可逆 $g$ 成立（$\sigma_k$ 是共轭不变的），所以复丛不需要额外的定向。**这就是「陈类总存在、Euler 类需要定向」的根本差别。**

> **【推导】为什么 $\operatorname{Pf}(F^\nabla)$ 是闭的。** 对反对称矩阵 $X,B$ 及 $P=\operatorname{Pf}$，沿 $e^{tX}Be^{-tX}$ 在 $t=0$ 处求导，得到 $\mathrm DP_B(XB-BX)=0$，其中 $\mathrm DP_B$ 是多项式的微分。这个等式是矩阵元的多项式恒等式，可将 $B$ 换成由 $2$ 形式组成的 $F$。
>
> 在局部写 $A=\sum_\ell \alpha_\ell X_\ell$，其中 $X_\ell$ 是固定的反对称矩阵，$\alpha_\ell$ 是 $1$ 形式。由比安基恒等式，
> $$
> \mathrm dP(F)=\mathrm DP_F(\mathrm d F)
> =\sum_\ell\alpha_\ell\wedge\mathrm DP_F(X_\ell F-FX_\ell)=0.
> $$
> 这里沿用了引理 18.1 的计算思想，只需要 $P$ 在 $SO(2k)$ 的共轭下不变。

## 19.3 与度量、联络无关：引理 19.2 与推论 19.3

还必须验证：它的上同调类**与 $\xi$ 上度量的选取、以及与度量相容联络的选取无关**。

首先注意：**联络可以用单位分解拼起来**。若 $(\nabla_\alpha)_{\alpha\in A}$ 是 $\xi$ 上的一族联络，$(\rho_\alpha)_{\alpha\in A}$ 是 $M$ 上的光滑单位分解，则

$$
\nabla s=\sum_\alpha\rho_\alpha\nabla_\alpha s
$$

定义了 $\xi$ 上的一个联络。进一步，若每个 $\nabla_\alpha$ 关于度量 $g=\langle\cdot,\cdot\rangle$ 是度量的，则 $\nabla=\sum_\alpha\rho_\alpha\nabla_\alpha$ 也是度量的。事实上，若

$$
\mathrm{d}\langle s_1,s_2\rangle=\langle\nabla_\alpha s_1,s_2\rangle+\langle s_1,\nabla_\alpha s_2\rangle, \qquad (4)
$$

则

$$
\begin{aligned}
\langle\nabla s_1,s_2\rangle+\langle s_1,\nabla s_2\rangle
&=\sum_\alpha\langle\rho_\alpha\nabla_\alpha s_1,s_2\rangle+\sum_\alpha\langle s_1,\rho_\alpha\nabla_\alpha s_2\rangle\\
&=\sum_\alpha\rho_\alpha\bigl(\langle\nabla_\alpha s_1,s_2\rangle+\langle s_1,\nabla_\alpha s_2\rangle\bigr)
=\sum_\alpha\rho_\alpha\,\mathrm{d}\langle s_1,s_2\rangle=\mathrm{d}\langle s_1,s_2\rangle .
\end{aligned}
$$

在这个计算中，我们只用到 (4) 在包含 $\operatorname{supp}_M(\rho_\alpha)$ 的开集上成立，而不必在整个 $M$ 上成立。这一点将在下面引理 19.2 的证明中用到。

考虑映射

$$
M\begin{array}{c}\xrightarrow{i_0}\\[-2mm]\xrightarrow[i_1]{}\end{array}M\times\mathbb{R}\xrightarrow{\ \pi\ }M
$$

其中 $i_\nu(x)=(x,\nu)$、$\pi(x,t)=x$，并令 $\tilde\xi=\pi^*(\xi)$ 是 $M\times\mathbb{R}$ 上的丛。则 $i_\nu^*(\tilde\xi)=\xi$（$\nu=0,1$），并且：

**引理 19.2**　对 $M$ 上光滑实向量丛 $\xi$ 上任意选取的内积与度量联络 $g_\nu,\nabla_\nu$（$\nu=0,1$），存在 $\tilde\xi$ 上的内积 $\tilde g$ 与相容的度量联络 $\tilde\nabla$，使得 $i_\nu^*(\tilde g)=g_\nu$、$i_\nu^*(\tilde\nabla)=\nabla_\nu$。

*证明.* 可以用 $\pi^*$ 把度量 $g_\nu$ 与度量联络 $\nabla_\nu$ 拉回到 $\tilde\xi$。取 $M\times\mathbb{R}$ 上从属于覆盖 $M\times(-\infty,3/4)$ 与 $M\times(1/4,\infty)$ 的单位分解 $\{\rho_0,\rho_1\}$。则

$$
\tilde g=\rho_0\pi^*(g_0)+\rho_1\pi^*(g_1)
$$

是 $\tilde\xi$ 上的度量，它在 $M\times(-\infty,1/4)$ 上与 $\pi^*(g_0)$ 一致、在 $M\times(3/4,\infty)$ 上与 $\pi^*(g_1)$ 一致。特别地 $i_\nu^*(\tilde g)=g_\nu$。

设 $\nabla_{\mathrm{mid}}$ 是 $\tilde\xi$ 上与 $\tilde g$ 相容的任一度量联络。我们有三个与 $\tilde g$ 相容的联络：$\pi^*(\nabla_0)$、$\nabla_{\mathrm{mid}}$、$\pi^*(\nabla_1)$，分别在 $M\times(-\infty,1/4)$、$M\times(1/8,7/8)$、$M\times(3/4,\infty)$ 上相容。用从属于这个覆盖的单位分解把三个联络拼起来，得到 $M\times\mathbb{R}$ 上的联络 $\tilde\nabla$。它关于 $\tilde g$ 是度量的，且按构造 $i_\nu^*\tilde\nabla=\nabla_\nu$。$\square$

**推论 19.3**　固定丛的定向后，上同调类 $\bigl[\operatorname{Pf}(F^\nabla)\bigr]\in H^{2k}(M)$ 与度量的选取、以及与度量相容联络的选取都无关。

*证明.* 设 $(g_0,\nabla_0)$ 与 $(g_1,\nabla_1)$ 是两个不同的选择，$(\tilde g,\tilde\nabla)$ 是上一引理给出的度量与联络。则 $i_\nu^*\bigl(F^{\tilde\nabla}\bigr)=F^{\nabla_\nu}$，故

$$
i_\nu^*\operatorname{Pf}\bigl(F^{\tilde\nabla}\bigr)=\operatorname{Pf}\bigl(F^{\nabla_\nu}\bigr).
$$

映射 $i_0$ 与 $i_1$ 同伦，故 $i_0^*=i_1^*:H^{2k}(M\times\mathbb{R})\to H^{2k}(M)$。因此 $\operatorname{Pf}(F^{\nabla_0})$ 与 $\operatorname{Pf}(F^{\nabla_1})$ 的上同调类相同。$\square$

> **【推导】为什么 $\{\rho_0,\rho_1\}$ 的选取能同时「插值度量」并「插值联络」。** 关键在于**两个截断函数的支集保证两端有固定的度量**：$\rho_0$ 支集在 $t<3/4$、$\rho_1$ 支集在 $t>1/4$，于是：
> - 在 $t<1/4$：$\rho_1=0$、$\rho_0=1$（因为 $\rho_0+\rho_1=1$ 且 $\rho_1$ 支集在 $t>1/4$），故 $\tilde g=\pi^*g_0$ ✓；
> - 在 $t>3/4$：$\rho_0=0$，故 $\tilde g=\pi^*g_1$ ✓；
> - 在中间 $1/4<t<3/4$：两权重非负、和为 $1$，$\tilde g$ 是凸组合，仍是度量（正定性的凸组合仍正定）✓。
>
> 对联络，同样的道理：三个联络的相容区分别是 $t<1/4$、$1/8<t<7/8$、$t>3/4$，它们的并覆盖整个 $\mathbb{R}$，故单位分解可以拼出处处定义的联络，且在两个端点处恰好等于 $\pi^*\nabla_\nu$ ✓。**这就是「用 $M\times\mathbb{R}$ 造同伦」的标准技术：把「两个选择」放在 $t=0$ 与 $t=1$ 的切片上，中间用截断函数过渡。**

> **【为什么】为什么「与联络无关」这一步不能省？** 因为 $\operatorname{Pf}(F^\nabla)$ 的定义**显式依赖** $\nabla$（与度量）。若不证明无关性，我们得到的就不是丛的不变量，而是「联络的不变量」。 它的证明方式与引理 18.2 完全一样（$M\times\mathbb{R}$ + 同伦），只是把「凸组合联络」换成了「凸组合度量 + 拼接联络」。

## 19.4 定义 19.4 与 Gauss–Bonnet 形式（例 19.5）

**定义 19.4**　实系数上同调类

$$
e(\xi)=\left[\operatorname{Pf}\left(\frac{-F^\nabla}{2\pi}\right)\right]\in H^{2k}(M)
$$

称为定向实 $2k$ 维向量丛 $\xi$ 的 **Euler 类**。

> **【推导】把 $\operatorname{Pf}(-F/2\pi)$ 的符号理清。** 对 $2k\times2k$ 反对称矩阵 $A$，$\operatorname{Pf}(-A)=(-1)^k\operatorname{Pf}(A)$（每个 $A_{ij}$ 变号，而 $\operatorname{Pf}$ 是 $k$ 次齐次的，且每一项含 $k$ 个矩阵元）。故
> $$
> \operatorname{Pf}\left(\frac{-F}{2\pi}\right)=\frac{(-1)^k}{(2\pi)^k}\operatorname{Pf}(F).
> $$
> **这个 $(-1)^k$ 与第 18 章陈类定义里的 $\frac{-1}{2\pi\sqrt{-1}}$ 的因子是「同一个约定」的两面**：在定理 19.6 中你会看到，它正好把 $\operatorname{Pf}$ 与 $\det$ 的符号对齐。

**例 19.5**　设 $M$ 是带黎曼度量的定向曲面，$\xi=\tau^*\cong\tau_M$ 是余切丛。设 $e_1,e_2$ 是 $\Omega^0(\tau^*|_U)=\Omega^1(U)$ 的定向正交归一标架，使得在 $U$ 上 $e_1\wedge e_2=\mathrm{vol}$。设 $a_1,a_2$ 是由

$$
\mathrm{d}e_1=a_1\,(e_1\wedge e_2),\qquad \mathrm{d}e_2=a_2\,(e_1\wedge e_2)
$$

确定的 $U$ 上的光滑函数，并令 $A_{12}=a_1e_1+a_2e_2$。给 $\tau^*|_U$ 配以联络形式

$$
A=\begin{pmatrix}0&A_{12}\\-A_{12}&0\end{pmatrix},
$$

于是 $\nabla(e_1)=A_{12}\otimes e_2$、$\nabla(e_2)=-A_{12}\otimes e_1$。这就是所谓的 **Levi-Civita 联络**（参见习题 19.6）。由第 17 章的曲率公式 (10)，

$$
F^\nabla=\mathrm{d}A-A\wedge A=\begin{pmatrix}0&\mathrm{d}A_{12}\\-\mathrm{d}A_{12}&0\end{pmatrix},
$$

因为 $A_{12}\wedge A_{12}=0$。此时 $\operatorname{Pf}(F^\nabla)=\mathrm{d}A_{12}$ 称为 **Gauss–Bonnet 形式**，而**高斯曲率** $\kappa\in\Omega^0(M)$ 由

$$
-\kappa\,\mathrm{vol}=\operatorname{Pf}\bigl(F^\nabla\bigr)
$$

定义。这个定义与例 12.18 相容；参见习题 19.6。

> **【推导】逐块核对例 19.5。**
> **一、$A_{12}\wedge A_{12}=0$。** $A_{12}$ 是 $1$ 形式（由 $e_1,e_2$ 的线性组合），而 $1$ 形式与自身的楔积为零 ✓。于是 $A\wedge A$ 的 $(1,2)$ 分量为 $A_{11}\wedge A_{12}+A_{12}\wedge A_{22}=0$（对角线为零），$(1,1)$ 分量为 $A_{12}\wedge A_{21}=A_{12}\wedge(-A_{12})=0$ ✓。所以 $F=\mathrm{d}A$。
>
> **二、$\operatorname{Pf}(F)=\mathrm{d}A_{12}$。** 对 $2\times2$ 反对称矩阵 $\begin{pmatrix}0&f\\-f&0\end{pmatrix}$，$\operatorname{Pf}=f$ ✓（附录 B (4)：$\omega(A)=f\,e_1\wedge e_2$，此处 $k=1$，故 $\omega=\operatorname{Pf}(A)\,\mathrm{vol}$，从而 $\operatorname{Pf}=f$）。
>
> **三、为什么 $\nabla(e_1)=A_{12}\otimes e_2$、$\nabla(e_2)=-A_{12}\otimes e_1$ 是度量的。** 因为 $A$ 反对称（$A_{12}=-A_{21}$），由 19.1 节的等价性，$\nabla$ 度量 ✓。
>
> **四、为什么它来自 Levi-Civita 联络。** 对给定度量，先取切丛的列维–奇维塔联络，再对偶化。令 $\omega_{ij}$ 为相应余切标架的联络矩阵；在正交归一标架中，它和切丛的矩阵相同，因为 $-\omega^{\mathsf t}=\omega$。将切丛无挠性代入 $1$ 形式外微分的定义，就得 $\mathrm d e_i=\sum_j\omega_{ij}\wedge e_j$。写 $\omega_{12}=b_1e_1+b_2e_2$，代入 $i=1,2$，分别得到 $\mathrm d e_1=b_1\mathrm{vol}$ 与 $\mathrm d e_2=b_2\mathrm{vol}$，所以 $\omega_{12}=A_{12}$。
>
> **五、符号核对（单位球面）。** 取 $M=S^2$ 的单位度量，$\kappa=1$、$\int_{S^2}\kappa\,\mathrm{vol}=4\pi$。于是 $\int\operatorname{Pf}(F)=-\int\kappa\,\mathrm{vol}=-4\pi$，故
> $$
> \int_{S^2}e(\tau_{S^2})=\int\operatorname{Pf}\left(\frac{-F}{2\pi}\right)=\frac{-1}{2\pi}\int\operatorname{Pf}(F)=\frac{-1}{2\pi}(-4\pi)=2=\chi(S^2)\ ✓ .
> $$
> **这个 $2$ 就是第 12 章的 Euler 数。** 第 21 章会证明它对一切闭定向偶数维流形成立（$\int e(TM)=\chi(M)$）。

> **【为什么】为什么定义 $\kappa$ 时要带一个负号？** 因为 $\operatorname{Pf}(F)$ 在单位球面上是 $-\mathrm{vol}$，其积分是 $-4\pi$，而高斯曲率 $\kappa$ 习惯上取 $+1$。负号的作用就是让 $\kappa$ 与「球面向外弯曲」的直觉一致。**这条符号约定与第 12 章例 12.18 的 $K=\det(dN)$ 相容**：在单位球面上 $N=\mathrm{id}$，$K=1$，而 $\int K\,\mathrm{vol}=4\pi=2\pi\chi$ ✓。

## 19.5 Hermitian 情形与复丛：定理 19.6

对带**埃尔米特度量**的复向量丛，也有**度量联络**（或**埃尔米特联络**）的概念：定义 19.1 照搬，只把 $\langle\cdot,\cdot\rangle$ 换成复丛上的埃尔米特内积。埃尔米特联络在局部正交归一标架下的联络形式是**斜埃尔米特**的，而不是斜对称的：

$$
A_{ik}+\bar A_{ki}=0,\qquad\text{即}\quad A^*+A=0 . \qquad (5)
$$

设 $(\zeta,\langle\cdot,\cdot\rangle_{\mathbb{C}})$ 是复 $k$ 维的光滑埃尔米特向量丛，带埃尔米特联络。其底层的**实**向量丛 $\zeta_{\mathbb{R}}$ 自然定向，并继承内积 $\langle\cdot,\cdot\rangle_{\mathbb{R}}$（即 $\langle\cdot,\cdot\rangle_{\mathbb{C}}$ 的实部）与一个正交联络。

若 $A$ 是 $(\zeta,\langle\cdot,\cdot\rangle_{\mathbb{C}})$ 关于正交归一标架 $\mathbf{e}$ 的斜埃尔米特联络形式，则底层实情形的联络形式是 $A_{\mathbb{R}}$，其中标架按 $(e_1,\mathrm{i}e_1,\ldots,e_k,\mathrm{i}e_k)$ 排列。这里继续用 $\nabla e_i=\sum_j A_{ij}\otimes e_j$ 的指标顺序。将标架基向量按输入编号列写的通常实化换成此约定时，每个复数 $a+\mathrm{i}b$ 对应的实块为 $\begin{pmatrix}a&b\\-b&a\end{pmatrix}$。所以式 (6) 使用定理 B.6 的按行约定，

$$
\operatorname{Pf}\bigl(F^\nabla(\mathbf{e})_{\mathbb{R}}\bigr)=(-\mathrm{i})^k\det\bigl(F^\nabla(\mathbf{e})\bigr). \qquad (6)
$$

对复向量丛 $\zeta$，我们用 $e(\zeta)$ 记 $e(\zeta_{\mathbb{R}})$。于是有

**定理 19.6**

(i) 对复 $k$ 维向量丛 $\zeta$，$e(\zeta)=c_k(\zeta)$。

(ii) 对定向且均为偶数秩的实向量丛 $\xi_1,\xi_2$，$e(\xi_1\oplus\xi_2)=e(\xi_1)e(\xi_2)$。

(iii) 对光滑映射 $f:N\to M$，有 $e(f^*(\xi))=f^*e(\xi)$。

*证明.* 第一条由 (6) 与定义 18.3 的比较得到。事实上，$\sigma_k:M_k(\mathbb{C})\to\mathbb{C}$ 正是行列式，故由 (6)，

$$
\operatorname{Pf}\left(\frac{-F^\nabla_{\mathbb{R}}}{2\pi}\right)=\frac{(-1)^k}{(2\pi)^k}\operatorname{Pf}\bigl(F^\nabla_{\mathbb{R}}\bigr)=\frac{\mathrm{i}^k}{(2\pi)^k}\sigma_k\bigl(F^\nabla\bigr),
$$

当 $F^\nabla$ 是 $(\zeta,\langle\cdot,\cdot\rangle_{\mathbb{C}})$ 上埃尔米特联络的曲率时。于是

$$
\operatorname{Pf}\left(\frac{-F^\nabla_{\mathbb{R}}}{2\pi}\right)=\sigma_k\left(\frac{\mathrm{i}F^\nabla}{2\pi}\right).
$$

这就证明了 (i)。

第二个断言与定理 18.6 类似。对 $\xi_1\oplus\xi_2$ 取直和联络及直和定向，$F^\nabla=F^{\nabla_1}\oplus F^{\nabla_2}$，而对矩阵 $A,B$ 有

$$
\operatorname{Pf}(A\oplus B)=\operatorname{Pf}(A)\operatorname{Pf}(B).
$$

最后，拉回联络的曲率是原曲率的拉回，且拉回保持组成 Pfaffian 的外积，因此 (iii) 成立。$\square$

> **【推导】把 (i) 的符号算到底。** 定义 18.3(i) 说 $c_k(\zeta)=[\sigma_k(\frac{\mathrm{i}}{2\pi}F^\nabla)]$。而定理要证的是
> $$
> e(\zeta_{\mathbb{R}})=\left[\operatorname{Pf}\left(\frac{-F^\nabla_{\mathbb{R}}}{2\pi}\right)\right]\overset{?}{=}\left[\sigma_k\left(\frac{\mathrm{i}}{2\pi}F^\nabla\right)\right].
> $$
> 由 (6)：
> $$
> \operatorname{Pf}\left(\frac{-F_{\mathbb{R}}}{2\pi}\right)=\frac{(-1)^k}{(2\pi)^k}\operatorname{Pf}(F_{\mathbb{R}})=\frac{(-1)^k}{(2\pi)^k}(-\mathrm{i})^k\det(F).
> $$
> 而 $(-1)^k(-\mathrm{i})^k=(\mathrm{i})^k$（因为 $-\mathrm{i}=\mathrm{i}^{-1}$，$(-1)^k=\mathrm{i}^{2k}$，故 $(-1)^k(-\mathrm{i})^k=\mathrm{i}^{2k}\mathrm{i}^{-k}=\mathrm{i}^k$）。于是
> $$
> \operatorname{Pf}\left(\frac{-F_{\mathbb{R}}}{2\pi}\right)=\left(\frac{\mathrm{i}}{2\pi}\right)^k\det(F)=\sigma_k\left(\frac{\mathrm{i}F}{2\pi}\right)
> $$
> （对 $k\times k$ 矩阵，$\sigma_k=\det$）✓。**符号完全对上，这正是 (6) 里 $(-\mathrm{i})^k$ 与定义 19.4 里 $(-1)^k$ 相互配合的结果。**

> **【为什么是最高陈类】** 曲率的实化矩阵为 $2k\times2k$，Pfaffian 是 $k$ 次齐次的，所得形式为 $2k$ 次。式 (6) 使它对应于原 $k\times k$ 复曲率矩阵的行列式，也就是 $\sigma_k$。

> **【例子】$\mathbb{CP}^1$ 上的两个计算。** 取 $\zeta=H_1$（复线丛）。则 $e(H_{1,\mathbb{R}})=c_1(H_1)$，故
> $$
> \int_{\mathbb{CP}^1}e(H_{1,\mathbb{R}})=-1\ ✓
> $$
> （由定理 18.4）。取 $\zeta=\tau_{\mathbb{CP}^1}$（复秩 $1$）。则 $e(\tau)=c_1(\tau)=-2c_1(H)$，故
> $$
> \int_{\mathbb{CP}^1}e(\tau)=2=\chi(S^2)\ ✓ .
> $$
> **两个积分一个是 $-1$、一个是 $+2$**，两个都是实平面丛的 Euler 数。后一个丛恰为底流形的切丛，所以它的 Euler 数还等于底流形的 Euler 示性数。

## 19.6 唯一性：实分裂原理与定理 19.8

为了证明 Euler 类的唯一性，我们需要实定向向量丛版本的**分裂原理**：

**定理 19.7**（实分裂原理）　对 $M$ 上任一定向实向量丛 $\zeta$，存在流形 $T(\zeta)$ 与光滑真映射 $f:T(\zeta)\to M$，使得

(i) $f^*:H^*(M)\to H^*(T)$ 是单射；

(ii) 当 $\dim\zeta=2n$ 时 $f^*(\zeta)=\gamma_1\oplus\cdots\oplus\gamma_n$；当 $\dim\zeta=2n+1$ 时 $f^*(\zeta)=\gamma_1\oplus\cdots\oplus\gamma_n\oplus\varepsilon^1$，其中 $\gamma_1,\ldots,\gamma_n$ 是定向 $2$ 平面丛，$\varepsilon^1$ 是平凡线丛。

本定理的证明推迟到下一章。

**定理 19.8**　设在各个底流形上，对每个偶秩定向实向量丛的同构类 $\zeta^{2n}$ 都配了一个类 $\hat e(\zeta^{2n})\in H^{2n}(M)$，满足

(i) 对光滑映射 $f:N\to M$，$f^*(\hat e(\zeta))=\hat e(f^*(\zeta))$；

(ii) 对同一底空间上的定向偶数维实向量丛，$\hat e(\zeta_1\oplus\zeta_2)=\hat e(\zeta_1)\hat e(\zeta_2)$。

则存在实常数 $a\in\mathbb{R}$，使得 $\hat e(\zeta^{2n})=a^n e(\zeta^{2n})$。

*证明.* 给定 $M$ 上的复线丛 $L$，可以定义 $c(L)=\hat e(L_{\mathbb{R}})$。则 $f^*c(L)=c(f^*L)$，而定理 18.9 证明开头所用的论证表明 $c(L)=a\,c_1(L)$，其中固定的 $a$ 由 $\mathbb{CP}^1$ 的典范线丛确定。于是对每个定向 $2$ 平面丛 $\gamma$，$\hat e(\gamma)=a\,e(\gamma)$。事实上，定向 $2$ 平面丛必是某个复线丛的实化 $L_{\mathbb{R}}$，且该复线丛在同构意义下唯一：只需把「乘以 $\sqrt{-1}$」定义为「正向旋转 $\pi/2$」即可。给定两种度量时，可取一个保定向的光滑纤维等距同构，它把两种正向旋转相互对应，故复线丛同构类相同。

若 $\zeta^{2n}=\gamma_1\oplus\cdots\oplus\gamma_n$ 是定向 $2$ 平面丛之和，则可以用 (ii) 与定理 19.6(ii) 看出 $\hat e(\zeta^{2n})=a^ne(\zeta^{2n})$。最后由定理 19.7 推出一般情形。$\square$

> **【推导】为什么「定向 $2$ 平面丛 $=$ 复线丛的实化」。** 设 $\gamma$ 是定向 $2$ 平面丛，带内积。在每根纤维上定义一个线性映射 $J$：把 $v$ 逆时针旋转 $\pi/2$（用定向与内积定义「逆时针」）。则 $J^2=-\mathrm{id}$，且 $J$ 光滑地随底点变化。于是 $\gamma$ 获得复结构（$i\cdot v:=Jv$），成为一个复线丛 $L$，而 $\gamma=L_{\mathbb{R}}$ ✓。反之，复线丛的实化自然带定向（复结构给出定向）✓。**这是一条非常干净的「二维拓扑 $\leftrightarrow$ 复结构」对应，也是定理 19.8 把「$2$ 平面丛」化归「复线丛」的关键。**

> **【为什么】定理 19.8 说「任何满足两条公理的类都与 $e$ 成比例，且系数为 $a^n$」。** 这条定理的意义是：**Euler 类由「自然性 + 直和乘性 + 次数」三条几乎唯一地确定**（固定秩 $2n$ 时差一个 $a^n$）。这与定理 18.9（陈类的三条公理唯一确定）是平行的。**换句话说：你不需要记住定义 19.4 里那个 $\operatorname{Pf}(-F/2\pi)$，只要承认「存在一个满足自然性与乘性的最高次类」，它就必须是 $e$ 的倍数；而定义 19.4 只是把那个倍数定成 $1$。** 这就是「公理化」的力量。

## 19.7 Pontryagin 类与 $e^2$：命题 19.9

在第 18 章 (14) 中我们定义过实向量丛的 **Pontryagin 类**：

$$
p_k(\zeta)=(-1)^k c_{2k}(\zeta_{\mathbb{C}}).
$$

全 Pontryagin 类

$$
p(\zeta)=1+p_1(\zeta)+p_2(\zeta)+\cdots \qquad (7)
$$

是**指数式**的：$p(\zeta_1\oplus\zeta_2)=p(\zeta_1)p(\zeta_2)$。这可以由全陈类的指数性质与性质 18.11（复化丛的奇次陈类为零）推出。

**命题 19.9**　对定向 $2k$ 维实向量丛 $\zeta$，$p_k(\zeta)=e(\zeta)^2$。

*证明.* 给 $\zeta$ 一个度量 $\langle\cdot,\cdot\rangle$，并选一个相容的度量联络 $\nabla$。则 $e(\zeta)$ 局部由 $\frac{(-1)^k}{(2\pi)^k}\operatorname{Pf}(F^\nabla(\mathbf{e}))$ 代表，其中 $\mathbf{e}$ 是定向正交归一标架。若在复化丛 $\zeta_{\mathbb{C}}$ 上用复化度量，则 $\mathbf{e}$ 仍是正交归一标架，而 $\nabla$ 成为 $(\zeta_{\mathbb{C}},\langle\cdot,\cdot\rangle)$ 上的埃尔米特联络。于是 $F^\nabla(\mathbf{e})$ 就是 $\zeta_{\mathbb{C}}$ 的曲率形式，而 $c_{2k}(\zeta_{\mathbb{C}})$ 由 $\frac{\mathrm{i}^{2k}}{(2\pi)^{2k}}\det(F^\nabla(\mathbf{e}))$ 代表。命题现在由附录 B 的定理 B.5(i) 推出。$\square$

> **【推导】把符号与 $2$ 次方核对。** 由定义，
> $$
> e(\zeta)=\left[\frac{(-1)^k}{(2\pi)^k}\operatorname{Pf}(F)\right],\qquad
> c_{2k}(\zeta_{\mathbb{C}})=\left[\frac{\mathrm{i}^{2k}}{(2\pi)^{2k}}\det(F)\right]=\left[\frac{(-1)^k}{(2\pi)^{2k}}\det(F)\right].
> $$
> 于是
> $$
> p_k(\zeta)=(-1)^kc_{2k}(\zeta_{\mathbb{C}})=\left[\frac{(-1)^k(-1)^k}{(2\pi)^{2k}}\det F\right]=\left[\frac{\det F}{(2\pi)^{2k}}\right],
> $$
> 而
> $$
> e(\zeta)^2=\left[\frac{(-1)^k}{(2\pi)^k}\operatorname{Pf}(F)\right]^2=\left[\frac{\operatorname{Pf}(F)^2}{(2\pi)^{2k}}\right]=\left[\frac{\det F}{(2\pi)^{2k}}\right],
> $$
> 最后一步用 $\operatorname{Pf}(F)^2=\det F$（定理 B.5(i)）✓。两边相等 ✓。**这里的符号是「两个 $(-1)^k$ 相乘变成 $+1$」与「$(\operatorname{Pf})^2$ 消掉 $(-1)^k$」这两件事的合流。**

> **【为什么】** $p_j$ 的次数为 $4j$。命题 19.9 只把定向秩 $2k$ 实丛的 $p_k$ 写成次数 $2k$ 的 Euler 类的平方。比如定向实平面丛有 $p_1=e^2$，但定向实四平面丛满足的是 $p_2=e^2$。
>
> **【例子】** 取 $h=c_1(H_2^*)$，在复定向下 $\int_{\mathbb{CP}^2}h^2=1$。对复切丛有 $c_1=3h$、$c_2=3h^2$。所以其实切丛的 $e=c_2=3h^2$，$p_1=c_1^2-2c_2=3h^2$。Euler 数与第一 Pontryagin 数均为 $3$，相交形式的签名为 $1$。$p_2$ 落在八次上同调，在这里为零。

## 19.8【补充】Euler 类作为障碍：没有处处非零的截面

这一节超出原书范围，讲 Euler 类最重要的几何意义。原书在本章只把它定义为「Pfaffian 的上同调类」，没有展开它「测量什么」；但对你的目标（相空间的向量场）来说，这一节才是重点。

**命题（Euler 类是障碍）。** 设 $\xi\to M$ 是定向实偶秩向量丛。若 $\xi$ 存在**处处非零**的光滑截面，则 $e(\xi)=0$。

*证明.* 选取丛度量并将 $s$ 单位化，记 $L$ 为它张成的平凡线丛。用平凡联络和任何 $L^\perp$ 上的度量联络给 $L\oplus L^\perp$ 配上直和联络。曲率矩阵的第一行和第一列为零。普法夫量的每一项都要用一次第一个指标，因而全为零。这给出 $e(\xi)=0$。$\square$

> **【补充】** 第 21 章用托姆类为任意秩的定向实丛构造实系数 Euler 类。奇秩时，纤维映射 $v\mapsto-v$ 反转纤维定向，同时固定零截面。因此零截面拉回的类等于其相反数，在实系数下为零。带整系数时，这个论证只得到 $2e=0$。
>
> 若 $e(\xi)\ne0$，则 $\xi$ 无法有处处非零的截面。一般情形下，$e(\xi)=0$ 只表示这一个障碍消失。闭连通流形的切丛有一个特殊的逆命题，见 §19.23。
>
> **【例子】实系数 Euler 类为零仍可能没有处处非零截面。** 把 $\mathbb{RP}^2$ 上的典范实线丛复化，得到复线丛 $L$。其底层实平面丛自然定向。因为 $H^2(\mathbb{RP}^2;\mathbb R)=0$（第 9 章），它的实系数 Euler 类为零。
>
> 假如 $L$ 有处处非零截面，选取每条实直线的单位代表 $x\in S^2$，把截面写成 $f(x)x$，单位化后有 $f:S^2\to S^1$，且 $f(-x)=-f(x)$。由于 $S^2$ 单连通，存在连续实函数 $\theta$ 使 $f=e^{\mathrm i\theta}$。于是 $\theta(-x)-\theta(x)$ 是 $\pi$ 的奇数倍。这个差连续，球面连通，所以差是常数。把 $x$ 换成 $-x$ 后，差变号，又必须是同一个常数，矛盾。

> **【例子】三个立刻可用的结论。**
> 一、**球面**：$e(TS^2)=c_1(TS^2)$，积分为 $2\ne0$，故 $TS^2$ 没有处处非零截面——**毛球定理** ✓。
> 二、**环面**：沿一个 $S^1$ 因子的旋转场是 $TT^2$ 的处处非零截面，因此 $e(TT^2)=0$✓。
> 三、**奇数维流形**：$TM$ 是奇数维丛，故实系数 $e(TM)=0$，见本节的托姆类解释——这与「闭奇数维流形上存在处处非零向量场」（第 12 章推论 12.17 的配套结论）一致 ✓。

> **【与后文】与第 12 章的关系。** 第 12 章的 Poincaré–Hopf 定理说：
> $$
> \sum_{X(p)=0}\iota(X;p)=\chi(M).
> $$
> 本章的 Euler 类给出另一个等式（第 21 章证明）：
> $$
> \int_Me(TM)=\chi(M).
> $$
> 两者其实是**同一件事的两种说法**：左边是「零点的指标和」，右边是「曲率的积分」。对闭定向流形上只有孤立零点的向量场，由这两条等式可得 $\sum\iota(X;p)=\int_Me(TM)$——这就是「Euler 类 = 零点障碍」的定量版本。

## 19.9【补充】Gysin 序列与 Thom 类：Euler 类的拓扑版本

这一节超出原书范围，用两段话说明 Euler 类的「拓扑定义」，为第 21 章铺路。

**（一）Gysin 序列。** 设 $\xi\to M$ 是定向 $2k$ 维实向量丛，$S(\xi)\to M$ 是其单位球丛（纤维 $S^{2k-1}$）。则存在长正合序列

$$
\cdots\to H^{i-2k}(M)\xrightarrow{\ \cup e(\xi)\ }H^i(M)\xrightarrow{\ \pi^*\ }H^i(S(\xi))\xrightarrow{\ }\ H^{i-2k+1}(M)\to\cdots
$$

称为 **Gysin 序列**。若 $e(\xi)=0$，乘积箭头都为零，故 $\pi^*$ 单射，每个连接同态满射。若 $e(\xi)\ne0$，则 $\pi^*(e(\xi))=0$，因为 $e(\xi)$ 是 $1$ 乘以 Euler 类的结果。可在第 21 章 §21.7 按次数追踪这条序列。

**（二）Thom 类。** 第 21 章会构造 **Thom 类** $\Phi\in H^{2k}(E(\xi),E_0(\xi))$（$E_0$ 是去零截面），并证明 **Thom 同构**
$$
H^i(M)\xrightarrow{\ \alpha\mapsto\pi^*\alpha\cup\Phi\ }H^{i+2k}(E(\xi),E_0(\xi))
$$
是同构。在这个语言下：
- **Euler 类就是 Thom 类沿零截面的拉回**：$e(\xi)=s_0^*j(\Phi)$（$s_0:M\to E(\xi)$ 是零截面，$j$ 忘掉相对条件）；
- **切丛的 Euler 数是零截面的自相交数**：$\int_Me(TM)=\chi(M)$ 是「零截面与自己的相交数」，而第 12 章说它是「零点指标和」。

> **【补充】三种定义的等价性（一张表）。** 到此为止，Euler 类有三种等价的描述：
> | 描述 | 用什么 | 适合做什么 |
> |---|---|---|
> | Pfaffian：$e=[\operatorname{Pf}(-F/2\pi)]$ | 度量 + 联络 | 计算（曲率积分） |
> | 最高陈类：$e(\zeta_{\mathbb{R}})=c_k(\zeta)$ | 复结构 | 与陈类互推 |
> | Thom 类拉回：$e=s_0^*j(\Phi)$ | 纯拓扑 | 证明障碍与自然性 |
>
> **三者给出同一个类**（定理 19.6 给出前两者的关系，第 21 章给出与第三者的关系）。**你的任务不是记住三个定义，而是知道「什么时候用哪一个」**：算积分用第一个，算复流形用第二个，证存在性/障碍用第三个。

## 19.10【补充】四个例子：$S^2$、环面、$\mathbb{CP}^n$、奇数维流形

这一节超出原书范围，用四个例子把 Euler 类「用一遍」。

**例一：$S^2$。** 取单位球面的自然度量与定向。由例 19.5，$\operatorname{Pf}(F)=-\kappa\,\mathrm{vol}=-\mathrm{vol}$（$\kappa=1$），故
$$
e(TS^2)=\left[\operatorname{Pf}\left(\frac{-F}{2\pi}\right)\right]=\left[\frac{\mathrm{vol}}{2\pi}\right],\qquad
\int_{S^2}e(TS^2)=\frac{1}{2\pi}\int_{S^2}\mathrm{vol}=\frac{4\pi}{2\pi}=2 .
$$
另一方面 $e(TS^2)=c_1(TS^2)$（定理 19.6），而由例 18.13，$c_1(TS^2)=-2x$、$\int x=-1$，故 $\int e=2$ ✓。**两条路（曲率与陈类）给出同一个 $2=\chi(S^2)$。**

**例二：环面 $T^2$。** 取平坦度量（由 $\mathbb{R}^2$ 诱导）。则曲率 $F=0$，故 $e(TT^2)=0$，$\int e=0=\chi(T^2)$ ✓。**几何上：平坦环面有处处非零的向量场（沿一个 $S^1$ 因子的平移场），故 Euler 类必须为零。** 沿两个 $S^1$ 因子的方向给出全局标架，所以 $TT^2$ 是平凡丛。具有处处非零截面的丛也可以非平凡，例如 $S^2$ 上的 $\varepsilon^1\oplus H_1$ 作为复丛有 $c_1=c_1(H_1)\ne0$，而最高陈类为零。

**例三：$\mathbb{CP}^n$。** 由定理 19.6 与例 18.13，
$$
e(T\mathbb{CP}^n)=c_n(T\mathbb{CP}^n)=(-1)^n(n+1)x^n,\qquad x=c_1(H).
$$
于是
$$
\int_{\mathbb{CP}^n}e(T\mathbb{CP}^n)=(-1)^n(n+1)\int x^n=(-1)^n(n+1)(-1)^n=n+1=\chi(\mathbb{CP}^n)\ ✓ .
$$
**对 $n=1$：$e=-2x$，积分 $2$ ✓；对 $n=2$：$e=3x^2$，积分 $3$ ✓。** 这两个数与第 12 章例 12.20 的 $\chi(\mathbb{CP}^n)=n+1$ 完全一致。

**例四：奇数维流形。** 设 $M$ 是闭的定向奇数维流形。则 $TM$ 的秩为奇数，按托姆类定义，实系数 $e(TM)=0$。**这与「闭奇数维流形上存在处处非零的向量场」（第 12 章推论 12.17 的配套结论）一致**：闭奇数维流形的 Euler 示性数为零。结合 §19.23，可取处处非零的切向量场。例如 $S^3$ 上有左不变向量场、$SO(3)$ 上有旋转场 ✓。

> **【易错点】三个关于「Euler 类与 $\chi$」的误解。**
> 一、对紧致、定向、无边界流形，使用第 21 章由托姆类定义的 Euler 类时，$\int_M e(TM)=\chi(M)$。在奇数维，两边都为零。偶数维时，这个类有本章给出的曲率代表。
> 二、不可定向切丛没有本章定义的普通实系数 Euler 类。它仍有顶阶 Stiefel–Whitney 类，在模 $2$ 基本类上取值得到 $\chi(M)\bmod2$。本书的 de Rham 工具使用实系数。
> 三、非紧流形的 Euler 类仍有定义；对整个流形的积分可能不收敛，而且一般不能用普通顶次上同调类定义整流形的积分；第 12 章的紧致性假设在这里再次出现。

## 19.11【补充】四种示性类的对照与六个常见误区

这一节超出原书范围，把本章与第 18 章的示性类放在一张表里对照。

| 名称 | 适用对象 | 定义 | 关键性质 |
|---|---|---|---|
| 陈类 $c_k$ | 复丛 | $[\sigma_k(\frac{\mathrm{i}}{2\pi}F)]$ | $c(\xi\oplus\eta)=c(\xi)c(\eta)$；$c_k(\xi^*)=(-1)^kc_k$ |
| Euler 类 $e$ | 定向实偶维丛 | $[\operatorname{Pf}(\frac{-F}{2\pi})]$ | $e(\xi\oplus\eta)=e(\xi)e(\eta)$；$e(\zeta_{\mathbb{R}})=c_k(\zeta)$ |
| Pontryagin $p_k$ | 实丛 | $(-1)^kc_{2k}(\eta_{\mathbb{C}})$ | $p(\eta_1\oplus\eta_2)=p(\eta_1)p(\eta_2)$；定向秩 $2k$ 时 $p_k=e^2$ |
| 陈特征 $\mathrm{ch}$ | 复丛 | $[s_k(\frac{\mathrm{i}}{2\pi}F)]/k!$ | 直和加性、张量积乘性 |

> **【常见误区一：把 $e$ 与 $c_k$ 的方向搞反。** 正确的等式是 $e(\zeta_{\mathbb{R}})=c_k(\zeta)$（**先复丛、后实化**）。反过来 $c_k(\eta_{\mathbb{C}})$ 一般**不是** $e(\eta)$：例如 $\eta$ 是定向实 $2$ 平面丛时 $\eta_{\mathbb{C}}\cong L\oplus L^*$，故 $c_2(\eta_{\mathbb{C}})=-c_1(L)^2=-e(\eta)^2$，差一个符号。底层实丛与复化丛的秩及两条公式的次数都不同。
>
> **【常见误区二：以为 Euler 类对非定向丛也有定义。** 本章的普通实系数构造需要定向。$\operatorname{Pf}(BAB^{\mathsf{t}})=\operatorname{Pf}(A)\det B$，若 $\det B=-1$ 则 Pfaffian 变号，故无法在 $O_{2k}$ 标架间比较。也可使用定向局部系数的 Euler 类，或用模 $2$ 系数的顶阶 Stiefel–Whitney 类。
>
> **【常见误区三：忘记 Euler 类依赖定向。** 反定向时 $e$ 变号（因为 Pfaffian 变号）。所以「$\int e=\chi$」里的 $e$ 必须配一个定向；对不可定向流形这个积分无意义（但 $\chi\bmod2$ 仍有意义）。
>
> **【常见误区四：以为奇数维丛的 Euler 类「不存在」。** 托姆类给出此时的实系数 Euler 类，且该类为零；任意秩的乘性由第 21 章的 Thom 类乘积给出。
>
> **【常见误区五：把 $p_k$ 与 $c_{2k}$ 的定义符号搞反。** $p_k=(-1)^kc_{2k}(\eta_{\mathbb{C}})$，**带 $(-1)^k$**。这个符号正是为了让 $p_k=e^2$（命题 19.9）成立。
>
> **【常见误区六：以为 $\operatorname{ch}$ 与 $c$ 是「两套独立理论」。** 给定秩后，正次数分量互相决定（牛顿恒等式）；$c$ 适合直和、$\operatorname{ch}$ 适合张量积，仅此而已。

## 19.12【补充】实分裂原理的证明思路（第 20 章前瞻）

定理 19.7（实分裂原理）的证明推迟到第 20 章，但它的思路值得先知道，因为它解释了「为什么定向 $2$ 平面丛是关键」。

**（一）构造 $T(\zeta)$。** 设 $\zeta$ 是定向实 $2n$ 维丛（带度量）。考虑「**正交分裂**」：在每一点 $x$，选一个有序的正交直和分解
$$
\zeta_x=\gamma_1\oplus\cdots\oplus\gamma_n,\qquad \dim\gamma_j=2,
$$
其中每个 $\gamma_j$ 带定向，且定向的「和」等于 $\zeta_x$ 的定向。所有这样的分解构成一个空间（纤维是旗流形 $SO(2n)/(SO(2)\times\cdots\times SO(2))$，即「正交旗流形」）。令 $T(\zeta)$ 为这些分解的全体构成的丛，$f:T(\zeta)\to M$ 为忘记分解的投影。则按构造 $f^*(\zeta)=\gamma_1\oplus\cdots\oplus\gamma_n$ ✓，其中每个 $\gamma_j$ 是定向 $2$ 平面丛 ✓。

**（二）为什么 $f^*$ 单射。** 第 20 章通过逐步选择定向平面来证明：先取定向二平面格拉斯曼丛，在拉回丛中取典范定向平面丛及其正交补。相应的纤维基给出 Leray–Hirsch 分解，因而这一步的上同调拉回是单射。再对正交补重复，有限步后得到所有平面因子，奇秩时另剩一条定向实线丛，它是平凡的。

**（三）为什么化归到「定向 $2$ 平面丛」。** 因为定向 $2$ 平面丛等价于复线丛（19.6 节【推导】：$J=$ 逆时针转 $\pi/2$）。于是：
- Euler 类的研究化归为**复线丛**的研究；
- 而复线丛的 $c_1$ 已经被第 18 章算得清清楚楚（$\mathbb{CP}^\infty$ 上的万有线丛）；
- 于是「一般定向丛的 Euler 类」由「$2$ 平面丛的 Euler 类」的乘积决定（定理 19.6(ii)）。

> **【为什么】这条思路与复情形的分裂原理完全平行。** 复情形：把 $\xi$ 拉回到它的旗丛，使它分裂成复线丛。实情形：把 $\zeta$ 拉回到它的定向正交旗丛，使它分裂成定向 $2$ 平面丛。**两者的共同点是：通过旗选出子空间及其补空间，把拉回丛拆成「一维（复）/二维（实）」的直和，再用「拉回单射」把结论送回来。** 这就是第 20 章要证的「分裂原理」的一般形式。

## 19.13【补充】五个练习（附解答）

这一节超出原书范围，用五个小练习检验你对 Euler 类的掌握。

**练习一：证明对定向 $2$ 维丛 $\gamma$，反定向后 Euler 类变号。**
*解答.* 若 $\gamma=L_{\mathbb{R}}$（$L$ 为复线丛），反定向相当于把复结构换成共轭线丛 $\bar L$，用埃尔米特度量可识别 $\bar L\cong L^*$。于是
$$
e(\gamma^{\text{op}})=e(L^*_{\mathbb{R}})=c_1(L^*)=-c_1(L)=-e(\gamma)\ ✓.
$$
（用定理 19.6 与性质 18.11(b)。）$\square$
**这条练习说明**：Euler 类**依赖定向**，这与陈类（不依赖）形成对照。

**练习二：证明 $e(\xi\oplus\varepsilon^1)=0$ 对任何定向偶维丛 $\xi$。**
*解答.* 平凡实线因子提供了处处非零截面。若用第 21 章的任意秩 Thom 类定义，非零截面与零截面同伦，且它拉回的 Thom 类为零。因此 $e(\xi\oplus\varepsilon^1)=0$。$\square$

**练习三：用两条路算 $\int_{S^2}e(TS^2)$。**
*解答.* **路一（曲率）**：例 19.5 给出 $\operatorname{Pf}(F)=-\kappa\,\mathrm{vol}=-\mathrm{vol}$，故
$$
\int e=\int\operatorname{Pf}\Bigl(\frac{-F}{2\pi}\Bigr)=\frac{1}{2\pi}\int\mathrm{vol}=\frac{4\pi}{2\pi}=2\ ✓.
$$
**路二（陈类）**：$e(TS^2)=c_1(TS^2)$，而 $c_1(TS^2)=-2x$、$\int x=-1$，故 $\int e=2$ ✓。$\square$
**两条路给出同一个数，这个数就是 $\chi(S^2)$。**

**练习四：证明闭的连通定向曲面 $\Sigma_g$ 的 $\int e(T\Sigma_g)=2-2g$。**
*解答.* 由 $\int e(TM)=\chi(M)$（第 21 章）与 $\chi(\Sigma_g)=2-2g$，立得。**若不想引用第 21 章**，也可以用 Gauss–Bonnet：$\int e=\frac{1}{2\pi}\int\kappa\,\mathrm{vol}=\chi=2-2g$ ✓。$\square$

**练习五：证明定向 $4$ 维丛的 $p_1=e^2$ 与 $p_2=e^2$ 中，只有 $p_2=e^2$ 是命题 19.9 的内容，而 $p_1$ 不是。**
*解答.* 命题 19.9 说 $p_k(\zeta)=e(\zeta)^2$，其中 $\zeta$ 是定向 $2k$ 维丛。对 $4$ 维丛，$k=2$，故 $p_2=e^2$ ✓。而 $p_1$ 是另一个不变量：$p_1=c_1^2-2c_2$（对复曲面），如果实四平面丛来自复秩二丛，那么 $e=c_2$，从而 $p_1=c_1^2-2e$，**不是** $e^2$ ✓。$\square$
**这条练习说明**：$p_k=e^2$ 只对「$k$ 等于丛的半维数」成立，不是对一切 $k$。

## 19.14【补充】答疑：五个常见问题

**问一：为什么 Euler 类用 Pfaffian，而陈类用 $\sigma_k$？** 实秩 $2k$ 的度量丛的曲率矩阵为 $2k\times2k$ 反对称矩阵。它的行列式是 $2k$ 次多项式，给出 $4k$ 形式，Pfaffian 为 $k$ 次，给出所需的 $2k$ 形式。**一句话：Pfaffian 是「实反对称矩阵的行列式平方根」，$\sigma_k$ 对 $k\times k$ 复矩阵是行列式。** 两者通过埃尔米特丛的实化由定理 B.6 联系：$\operatorname{Pf}(A_{\mathbb{R}})=(-\mathrm{i})^k\det A$。

**问二：为什么 $e(\xi)\ne0$ 就说明没有处处非零截面？** 因为 Euler 类是「第一个障碍」（19.8 节）。直观上：若有处处非零截面 $s$，则 $\xi$ 分裂出平凡线丛 $\mathbb{R}s$，由这个分解取直和联络后，偶秩曲率矩阵有一整行和列为零，故 Pfaffian 为零。仅知道实系数 Euler 类为零一般不能推出有非零截面，见 §19.8 的例子。

**问三：$e(TM)$ 与 $\chi(M)$ 是什么关系？** 对闭定向偶数维流形，$\int_Me(TM)=\chi(M)$（第 21 章）。对奇数维流形，两边都为零。**这是第 12 章 Poincaré–Hopf 定理的「曲率版本」**：零点指标和 $=\chi$，而零点指标和又等于 $\int e(TM)$。

**问四：定理 19.8 里的 $a^n$ 为什么是 $n$ 次方？** 因为 $\hat e$ 对直和乘性，而 $2n$ 维丛分裂成 $n$ 个 $2$ 平面丛；若每个 $2$ 平面丛的类都等于 $a\,e$，则乘积是 $a^n$ 乘各因子的 Euler 类之积 ✓。**这也解释了为什么 $a$ 由「$2$ 平面丛」一个情形就决定了。**

**问五：Euler 类能像陈类一样「用分裂原理」算吗？** 能：实分裂原理（定理 19.7）把定向丛拆成定向 $2$ 平面丛，而每个 $2$ 平面丛等价于复线丛，其 Euler 类就是 $c_1$。于是 $f^*e(\zeta)=e(\gamma_1)\cdots e(\gamma_n)=c_1(L_1)\cdots c_1(L_n)$ ✓。**这正是定理 19.8 证明的实质。**

## 19.15【补充】本章在全书中的位置：一张路线图

本章是「曲率 $\to$ 拓扑」主线的第二站。把它放回全书的脉络：

- **第 17 章**给出联络与曲率（局部测量）；
- **第 18 章**用不变多项式把曲率变成陈类（复情形）；
- **本章**用 Pfaffian 把曲率变成 Euler 类（定向实情形），并证明 $e(\zeta_{\mathbb{R}})=c_k(\zeta)$（与陈类会合）；
- **第 20 章**证明分裂原理（本章定理 19.7 与第 18 章定理 18.10 的证明）；
- **第 21 章**证明 $\int_Me(TM)=\chi(M)$（本章与第 12 章的会合），并给出 Thom 同构；
- **第 12 章**（回顾）说 $\sum\iota(X;p)=\chi(M)$。

于是全书的后半可以画成一条链：

$$
\text{connection}\ \nabla\ \longrightarrow\ \text{curvature}\ F\ \xrightarrow{\ \operatorname{Pf}\ }\ e(TM)\ \xrightarrow{\ \int_M\ }\ \chi(M)\ \xleftarrow{\ \text{sum of indices}\ }\ \text{vector field}\ X.
$$

链条串起第 17 章的曲率定义、本章的 Pfaffian 构造、第 21 章的广义高斯–博内公式和第 12 章的 Poincaré–Hopf 定理。**本章负责的是中间那一段：从曲率到 Euler 类。**

> **【一句话】** Euler 类是「**定向实丛的最高示性类**」，它有一个由曲率给出的闭形式代表，又是**处处非零截面的障碍**（可判断），还是**陈类的实化**（可与第 18 章互推）。**三种身份，一个类。**

## 19.16【补充】Gauss–Bonnet 定理：本章与第 12 章的会合点

这一节超出原书范围，说明 Gauss–Bonnet 定理在本书的逻辑里处于什么位置，以及它的两条证明路线。

**（一）定理的内容。** 设 $S$ 是闭的定向曲面，带黎曼度量，高斯曲率 $\kappa$，则
$$
\frac{1}{2\pi}\int_S\kappa\,\mathrm{vol}=\chi(S).
$$
第 12 章例 12.18 对嵌入 $\mathbb R^3$ 并带诱导度量的情形，用 Gauss 映射的度证明了该式。本章给它一个新的解读。

**（二）本章的路线。** 由例 19.5，$\operatorname{Pf}(F^\nabla)=-\kappa\,\mathrm{vol}$，故
$$
e(TS)=\left[\operatorname{Pf}\left(\frac{-F^\nabla}{2\pi}\right)\right]=\left[\frac{\kappa\,\mathrm{vol}}{2\pi}\right].
$$
于是
$$
\int_S e(TS)=\frac{1}{2\pi}\int_S\kappa\,\mathrm{vol}.
$$
**因此 Gauss–Bonnet 定理等价于「$\int_S e(TS)=\chi(S)$」**——而后者是第 21 章的一般定理（对任何偶数维紧致定向流形）在二维的特例。**换句话说：本书先用「曲率」定义 $e(TS)$，再用「一般定理」算出它的积分，最后回到二维得到 Gauss–Bonnet。这与 Gauss 当年的路线（先有曲率积分，再发现它等于拓扑量）正好相反，但逻辑上更清晰。**

**（三）两条路线对照。** 
- **第 12 章的路线**：用 Gauss 映射 $N:S\to S^2$，证明 $\deg N=\chi(S)/2$，再用 $\int_S N^*\mathrm{vol}_{S^2}=\deg N\cdot4\pi$ 得到 $\int\kappa\,\mathrm{vol}=2\pi\chi$。**优点**：只用映射的度，不需要联络。
- **本章的路线**：用 Levi-Civita 联络算 $\operatorname{Pf}(F)$，得到 $-\kappa\,\mathrm{vol}$，乘 $-1/(2\pi)$ 后得到 Euler 形式；再用 Euler 类的积分 $=\chi$。**优点**：可以推广到任意偶数维（Gauss–Bonnet–Chern），第 12 章的证明使用曲面在三维欧氏空间中的单位法向。

> **【为什么】为什么「Euler 类的积分 $=\chi$」能推出 Gauss–Bonnet，而不是反过来？** 因为在本章的逻辑里，$e(TS)$ 的**定义**是曲率的 Pfaffian，而 $\int e=\chi$ 是**定理**（第 21 章）。所以「曲率积分 $=\chi$」是定理的推论，而不是定义。**这正是陈–Weil 理论的精神：把「几何量」定义为示性类的代表元，再用拓扑定理算它的积分。**

## 19.17【补充】Euler 类与相交数：$\int e$ 的几何意义

这一节超出原书范围，用「相交数」解释 $\int_Me(TM)$ 为什么等于 $\chi(M)$。这是 Thom 同构的直观版本。

**（一）零截面与一般截面。** 设 $\xi\to M$ 是定向实 $2k$ 维丛，$M$ 是闭的定向 $2k$ 维流形（故 $\xi$ 与 $TM$ 同秩）。零截面 $s_0:M\to E(\xi)$ 的像是一个 $2k$ 维子流形；一个**一般位置**的截面 $s:M\to E(\xi)$ 与 $s_0(M)$ 的交点是「$s$ 的零点」$Z=\{p:s(p)=0\}$（有限个）。**相交数**定义为
$$
\#(s_0,s)=\sum_{p\in Z}\operatorname{sign}\det\bigl(D^{\mathrm{vert}}_p s\bigr)
$$
（$D_p^{\mathrm{vert}}s:T_pM\to\xi_p$ 是 $s$ 在局部平凡化中纤维分量的导数。零点处换定向标架时，关于标架导数的项消失，剩下的标架变换保定向，故行列式符号不变）。

**（二）相交数 $=\int e(\xi)$。** 这是 Thom 同构的核心结论（第 21 章）：**Thom 类在总空间中代表零截面的对偶，沿零截面拉回得到 Euler 类**，故
$$
\int_Me(\xi)=\#(s_0,s)
$$
对一般位置的截面成立。

**（三）对 $TM$ 的特例。** 取 $\xi=TM$，则截面 $s$ 就是向量场 $X$，零点就是平衡点，而 $\operatorname{sign}\det(D_pX)=\iota(X;p)$（第 11 章引理 11.20）。于是
$$
\int_Me(TM)=\sum_{X(p)=0}\iota(X;p).
$$
**结合第 12 章的 Poincaré–Hopf 定理（右边 $=\chi(M)$），就得到 $\int_Me(TM)=\chi(M)$。** 

> **【为什么】这就是「Euler 类 $=$ 零点障碍」的定量版本。** 19.8 节说「$e\ne0$ ⇒ 没有处处非零截面」（定性）；本节说「$\int e$ $=$ 零点指标和」（定量）。**两者其实是同一件事的两面**：若 $X$ 处处非零，则零点是空集，指标和为零，故 $\int e=0$；反之若 $\int e\ne0$，任何 $X$ 都必须有零点。**「相交数」这个视角把「障碍」与「计数」统一起来了。**

> **【补充】与 Thom 类的关系。** 上面的论证用到了第 21 章的 **Thom 类**。Thom 类 $\Phi\in H^{2k}(E(\xi),E_0(\xi))$ 忘掉相对条件后，沿零截面拉回得到 $e(\xi)$，而「与零截面相交」对应于「用 $\Phi$ 积分」。**所以本节是第 21 章的一个「预告」**；严格的证明（Thom 同构的存在性）在第 21 章。

## 19.18【补充】一个完整的计算：$S^2$ 的 Euler 类与曲率

这一节超出原书范围，把 $S^2$ 的 Euler 类从头算一遍，作为本章的「总练习」。

**（一）联络。** 取 $S^2$ 的单位度量与定向。在定向正交归一余标架 $e_1=\mathrm d\theta,\;e_2=\sin\theta\,\mathrm d\varphi$（$\theta$ 为余纬）下，Levi-Civita 联络的形式是
$$
A=\begin{pmatrix}0&A_{12}\\-A_{12}&0\end{pmatrix},\qquad A_{12}=a_1e_1+a_2e_2,
$$
由于 $\mathrm d e_1=0$ 且 $\mathrm d e_2=\cos\theta\,\mathrm d\theta\wedge\mathrm d\varphi$，有 $a_1=0$、$a_2=\cot\theta$、$A_{12}=\cos\theta\,\mathrm d\varphi$。在球坐标有效的开集上 $\mathrm d A_{12}=-\sin\theta\,\mathrm d\theta\wedge\mathrm d\varphi=-\mathrm{vol}$。曲率
$$
F=\mathrm{d}A=\begin{pmatrix}0&\mathrm{d}A_{12}\\-\mathrm{d}A_{12}&0\end{pmatrix},\qquad \operatorname{Pf}(F)=\mathrm{d}A_{12}.
$$

**（二）曲率与 Gauss 曲率。** 由定义 $-\kappa\,\mathrm{vol}=\operatorname{Pf}(F)=\mathrm{d}A_{12}$。对单位球面 $\kappa=1$，故
$$
\operatorname{Pf}(F)=-\mathrm{vol}.
$$

**（三）Euler 类。** 由定义 19.4，
$$
e(TS^2)=\left[\operatorname{Pf}\left(\frac{-F}{2\pi}\right)\right]=\left[\frac{-\operatorname{Pf}(F)}{2\pi}\right]=\left[\frac{\mathrm{vol}}{2\pi}\right].
$$
于是
$$
\int_{S^2}e(TS^2)=\frac{1}{2\pi}\int_{S^2}\mathrm{vol}=\frac{4\pi}{2\pi}=2=\chi(S^2)\ ✓.
$$

**（四）与陈类的核对。** 另一方面，$S^2=\mathbb{CP}^1$ 有复结构，$TS^2=\tau_{\mathbb{CP}^1}$ 是复线丛（复秩 $1$）。由定理 19.6，$e(TS^2)=c_1(TS^2)$。而由例 18.13，$c_1(\tau_{\mathbb{CP}^1})=-2x$（$x=c_1(H)$，$\int x=-1$），故
$$
\int_{S^2}e(TS^2)=-2\int x=2\ ✓.
$$
**两条路（曲率与陈类）给出同一个 $2$。** 这就是本章与第 18 章「会合」的最简单实例。

> **【为什么】这个计算值得反复练。** 它把本章的五个环节全部走了一遍：**度量**（单位球面）$\to$ **联络**（Levi-Civita）$\to$ **曲率**（$F=\mathrm{d}A$）$\to$ **Pfaffian**（$\operatorname{Pf}(F)=-\mathrm{vol}$）$\to$ **积分**（$2$）。**任何一个环节出错（符号、因子 $2\pi$、定向），最后的数就不会是 $2$。** 所以它是检验你是否真正掌握本章的最好练习。

## 19.19【补充】从向量场奇点到 Euler 类：一条完整的翻译链

这一节超出原书范围。它把「向量场的零点」「局部指标」「Euler 类」「Euler 示性数」四件事串成一条链，因为这是你的目标（相空间平衡点）最直接的数学内容。

**（一）四个对象。** 
1. **向量场** $X\in\Omega^0(TM)$：相空间上的一个「速度场」。
2. **零点** $Z=\{p:X(p)=0\}$：相空间的平衡点。
3. **局部指标** $\iota(X;p)\in\mathbb{Z}$：平衡点的「绕数」（第 11 章）。
4. **Euler 类** $e(TM)\in H^{2k}(M)$：切丛的拓扑障碍（本章）。

**（二）三条等式把它们连起来。** 这里设 $M$ 是闭的定向偶数维流形，$X$ 的零点均孤立。
- **第 12 章**：$\sum_{p\in Z}\iota(X;p)=\chi(M)$（Poincaré–Hopf）。
- **本章 + 第 21 章**：$\int_Me(TM)=\chi(M)$（Euler 类的积分）。
- **相交数（19.17 节）**：$\int_Me(TM)=\sum_{p\in Z}\iota(X;p)$（对一般位置的 $X$）。

三条合起来，就是**同一个整数 $\chi(M)$ 的三种算法**。**这不是巧合，而是「Euler 类是零截面的 Poincaré 对偶」这一事实的三种表述。**

**（三）翻译的方向。** 实际计算时，三条等式可以「反向」使用：
- 若你能算出 $\chi(M)$（例如由亏格或胞腔），你就知道任一只有孤立零点的向量场的零点指标和；
- 若你能找到一个处处非零的向量场，你就知道 $\chi(M)=0$；
- 若你能算出 $\int_Me(TM)$（例如用曲率），你就知道 $\chi(M)$，从而约束各零点指标的总和。

> **【为什么】这条翻译链对相空间分析有什么用？** 它给了你三个独立的「检验」：
> 一、**数值上**求出所有平衡点、算 Jacobi 行列式符号，加起来应与 $\chi$ 相等——若所有零点均非退化，总和不等时应核对是否漏了点或算错了指标。
> 二、**定性上**若 $\chi\ne0$，任何相流都必有平衡点——不需要解方程。
> 三、**几何上**若相空间带有复结构或度量，$\int e(TM)$ 可以用曲率算——不用找平衡点就能知道「平衡点的总指标」。
>
> **三者互相印证，这是拓扑方法在动力系统里最实用的地方。**

## 19.20【补充】不可定向情形与 Stiefel–Whitney 类

Euler 类的普通实系数版本需要定向；不可定向实丛可以使用其定向局部系数中的 Euler 类。所有实丛都可定义模 $2$ 的 Stiefel–Whitney 类 $w_j(\xi)\in H^j(M;\mathbb Z/2)$。它们满足自然性与直和乘法公式，其中 $w_1$ 检测丛的可定向性。

定向实秩 $r$ 的丛的顶阶类 $w_r$ 是整系数 Euler 类的模 $2$ 约化。即便丛不定向，也可用模 $2$ Thom 类定义 $w_r$。对闭的 $m$ 维流形，$\langle w_m(TM),[M]_{\mathbb Z/2}\rangle=\chi(M)\bmod2$。它是在所有零点均非退化时的零点数的奇偶性。比如 $\mathbb{RP}^2$ 不可定向，故 $w_1(TM)\ne0$；它的 Euler 示性数为 $1$，故 $w_2(TM)$ 也非零。

## 19.21【补充】十道判断题（附答案）

这一节超出原书范围，用十道判断题查漏。

1. **判断**：定义 19.4 的曲率公式适用于任意实向量丛。**错**。这条公式使用偶秩和定向。第 21 章的 Thom 类可处理任意秩的定向实丛。
2. **判断**：$e(\xi)$ 与度量、联络的选取无关。**对**。推论 19.3。
3. **判断**：$e(\xi_1\oplus\xi_2)=e(\xi_1)+e(\xi_2)$。**错**。是**乘性**：$e(\xi_1\oplus\xi_2)=e(\xi_1)e(\xi_2)$。
4. **判断**：对复 $k$ 维丛 $\zeta$，$e(\zeta_{\mathbb{R}})=c_k(\zeta)$。**对**。定理 19.6(i)。
5. **判断**：$e(\xi)\ne0$ 蕴含 $\xi$ 没有处处非零截面。**对**。19.8 节的障碍命题。
6. **判断**：$e(\xi)=0$ 蕴含 $\xi$ 平凡。**错**。反例：$\mathbb{RP}^2$ 上 §19.8 的定向实平面丛。它的实 Euler 类为零，但连一个处处非零的截面也没有。
7. **判断**：对定向 $2k$ 维丛，$p_k(\zeta)=e(\zeta)^2$。**对**。命题 19.9。
8. **判断**：$\int_{S^2}e(TS^2)=2$。**对**。19.18 节。
9. **判断**：奇数维流形的 $e(TM)$ 一般不为零。**错**。奇数秩定向丛的实 Euler 类为零。
10. **判断**：$\int_Me(TM)=\chi(M)$ 对一切紧致流形成立。**错**。通常的实系数等式用于闭定向流形。对闭定向奇数维流形，使用任意秩 Thom 类得到的 Euler 类时，双方都为零，积分仍有意义。

**评分**：8 题以上正确说明本章过关；6–7 题请重读 19.1、19.5、19.8 三节；5 题以下建议从 19.1 重来。

## 19.22【补充】接口总表与符号速查

这一节超出原书范围，作为本章的收尾工具页。

**（一）与其它各章的接口。**

| 章 | 给出的对象 | 与 Euler 类的关系 |
|---|---|---|
| 第 11 章 | 局部指标 $\iota(X;p)$、映射的度 | $\iota$ 是 $e(TM)$ 的「局部贡献」（19.17 节） |
| 第 12 章 | Poincaré–Hopf：$\sum\iota=\chi$ | 与 $\int e=\chi$ 是同一定理的两面 |
| 第 16 章 | 丛的运算、度量、直和分解 | $e$ 的乘性、正交补分解的基础 |
| 第 17 章 | 联络、曲率、比安基 | $e$ 由归一化的 $\operatorname{Pf}(-F/(2\pi))$ 定义 |
| 第 18 章 | 陈类、陈特征、分裂原理 | $e(\zeta_{\mathbb{R}})=c_k(\zeta)$；$p_k=e^2$ |
| 第 21 章 | Thom 同构、Gauss–Bonnet–Chern | $\int e=\chi$；Euler 类来自 Thom 类沿零截面的拉回 |

**（二）符号速查。**
- $F^\nabla$：曲率（$2$ 形式，矩阵值）。
- $\operatorname{Pf}$：Pfaffian，满足 $\operatorname{Pf}(A)^2=\det A$、$\operatorname{Pf}(BAB^{\mathsf{t}})=\operatorname{Pf}(A)\det B$。
- $e(\xi)=[\operatorname{Pf}(-F^\nabla/2\pi)]$：Euler 类（定向实偶维丛）。
- $c_k(\xi)=[\sigma_k(\mathrm{i}F/2\pi)]$：陈类（复丛）。
- $p_k(\eta)=(-1)^kc_{2k}(\eta_{\mathbb{C}})$：Pontryagin 类（实丛）。
- $e(\zeta)=e(\zeta_{\mathbb{R}})$：复丛的 Euler 类（即其实化丛的）。
- 约定：$\dim\xi=2k$ 时 $e\in H^{2k}$；奇数秩的定向实丛的实 Euler 类为零。

**（三）三条必须记住的等式。**
$$
e(\zeta_{\mathbb{R}})=c_k(\zeta),\qquad p_k(\eta)=e(\eta)^2,\qquad \int_Me(TM)=\chi(M).
$$
第一式用于复秩 $k$ 的 $\zeta$，第二式用于定向实秩 $2k$ 的 $\eta$；积分式用于闭定向流形。前两条是本章与第 18 章的关系，第三条是本章与第 12、21 章的关系。**三条合起来，就是全书后半的「骨架」。**

> **【为什么】为什么把这三条单独列出来？** 因为它们各自回答一个不同的问题：
> - 第一条：**复丛的示性类如何变成实丛的**（几何：复化/实化）；
> - 第二条：**Euler 类的平方如何给出指定次数的 Pontryagin 类**（代数：Pfaffian 与行列式）；
> - 第三条：**曲率积分如何变成拓扑不变量**（分析 $\to$ 拓扑）。
>
> **若你在考试或研究中卡住，先问自己「我要用的是哪一条」，再去查对应的公式，比死记整章更有效。**

## 19.23【补充】把 Euler 类用到相空间：四条可以直接用的判据

这一节超出原书范围，是本章与你的目标（相空间拓扑）之间最短的一条路。四条判据都由本章的定理直接推出，不需要新的理论。

**判据一：$\chi\ne0$ ⇒ 必有平衡点。** 设相空间 $M$ 是闭的连通定向偶数维流形，相流是 $X\in\Omega^0(TM)$。若 $X$ 处处非零，则由 19.8 节，$e(TM)=0$，从而 $\int e(TM)=0$，而由第 21 章 $\int e(TM)=\chi(M)$，故 $\chi(M)=0$。**逆否：$\chi(M)\ne0$ ⇒ 任何 $X$ 都有零点。** 这是第 12 章定理 12.1 的另一种说法，但这里的论证只用「Euler 类是障碍」，不需要数零点指标。

**判据二：$\chi=0$ 时存在无零点的向量场。** 对闭连通流形的切丛，这个逆向结论是 Hopf 的零点消去定理。判断给定的场是否有零点仍需用它自身的信息。若流形不连通，应在每个连通分支上分别检查 Euler 示性数。[Milnor《Topology from the Differentiable Viewpoint》第 6 节](https://www.ux1.eiu.edu/~cidelman/Classes/4855%20and%205220/Supplementary%20Texts/MilnorTopDiffVpt.pdf)

**判据三：平衡点的指标和 $=\chi$，且分布受限。** 若 $X$ 只有孤立零点，则 $\sum_p\iota(X;p)=\int_Me(TM)=\chi(M)$。**这条判据的实用形式**：若是二维且所有零点非退化，$\iota$ 等于线性化行列式的符号，故
$$
N_{+}-N_{-}=\chi(M),\qquad N_{\pm}=\#\{p:\ \operatorname{sign}\det(D_pX)=\pm1\}.
$$
例如 $S^2$ 上正指标的零点比负指标的零点多 $2$ 个；环面上正负相等。**这是纯拓扑的计数定律，与方程的具体系数无关。**

**判据四：复相空间时 $e=c_n$，可用曲率算。** 若 $M$ 是闭的复 $n$ 维流形，或配有相容概复结构的闭辛流形，则由定理 19.6，$e(TM)=c_n(TM)$，故
$$
\chi(M)=\int_Mc_n(TM)=\int_M\sigma_n\left(\frac{\mathrm{i}}{2\pi}F\right).
$$
**于是「平衡点的总指标」可以用曲率积分算出来，完全不需要解方程。** 对 Kähler 流形，$c_1$ 与 Ricci 形式有关（18.14 节），这给了「几何控制拓扑」的一条具体通道。

> **【例子】用一个相空间把四条判据走一遍。** 取 $M=S^2$（$\chi=2$，紧致可定向）。
> - **判据一**：$\chi=2\ne0$ ⇒ 任何相流都有平衡点（毛球定理）✓。
> - **判据二**：不适用（$\chi\ne0$）——$S^2$ 上不存在处处非零的向量场 ✓。
> - **判据三**：设相流是 $\dot x=\operatorname{grad}h$（$h$ 为高度函数）。零点为北极（汇）与南极（源），指标各 $+1$，和 $=2=\chi$ ✓。
> - **判据四**：$e(TS^2)=c_1(TS^2)=-2x$，$\int e=2$ ✓（19.18 节用曲率也算了一遍）。
>
> **四条判据给出的结论完全一致**，而它们各自的证明来自不同的章节（12、19、21）。**这种「一个事实、多种证明」的结构，正是本书后半的特点。**

> **【补充】一条实用的工作顺序。** 拿到一个具体的相空间，建议按下面的顺序试：
> 1. **能不能不计算就判断「必有平衡点」？** 若 $\chi\ne0$（用亏格、胞腔或已知的 $\chi$），答案是「必有」，不用解方程。
> 2. **能不能构造处处非零的场？** 若 $\chi=0$，试试平移场或旋转场；成功则「可以没有平衡点」。
> 3. **平衡点的总指标是多少？** 若已知 $\chi$，则总指标 $=\chi$；用它检查数值求出的平衡点是否漏了。
> 4. **能不能用曲率算 $\chi$？** 若相空间有自然的度量或复结构，用 $\int c_n$，或在曲面上用 $\frac1{2\pi}\int\kappa\,\mathrm{vol}$，分别核对，与 1–3 对照。
>
> **这四步不需要高深的理论，只需要本章与第 12 章的几条等式。** 它们是「拓扑约束动力学」最朴素、也最可靠的工具。

## 19.24【补充】结语：Euler 类的三种面孔

写到最后，用三句话概括 Euler 类，作为本章的收尾。

**面孔一：它是曲率。** $e(\xi)=[\operatorname{Pf}(-F^\nabla/2\pi)]$。这让你能**计算**：给定度量与联络，写出曲率矩阵，取 Pfaffian，在闭链上积分。本章 19.18 节对 $S^2$ 的计算就是这个面孔的实例。

**面孔二：它是障碍。** $e(\xi)\ne0$ ⇒ 没有处处非零截面。这让你能**判断**：若能证明 Euler 类非零，就能排除处处非零截面。毛球定理就是这个面孔的实例。

**面孔三：它是实化的最高陈类。** $e(\zeta_{\mathbb{R}})=c_k(\zeta)$。这让你能**翻译**：把复丛的结果搬到实丛，比较 Euler 类、复丛的最高陈类及指定次数的 Pontryagin 类。命题 19.9（$p_k=e^2$）就是这个面孔的实例。

**三种面孔，同一个类。** 本书的路径是「先建立面孔一（定义），再证明面孔三（定理 19.6），最后用面孔二与第 21 章算出 $\int e=\chi$」。**你若只记住一个，请记住面孔二**——因为它是唯一一个「不需要计算就能得出结论」的，也是相空间分析里最常用的。

> **【为什么】为什么 Euler 类值得用一整章来讲？** 因为它是全书三条主线的**交点**：
> - **分析**（联络、曲率、Pfaffian）；
> - **代数**（不变多项式、外幂、行列式）；
> - **拓扑**（上同调、障碍、Poincaré 对偶）。
>
> 三者在一个类上会合，而这一类又恰好给出「Euler 示性数」这个最基本的拓扑不变量。**所以本章既是技术的总结，也是全书主题的缩影：用微分形式的计算，得到拓扑的结论。**

## 本章小结

- **概念链条**：度量联络（定义 19.1）$\to$ 反对称曲率（(1)）$\to$ Pfaffian 良定义（(2)、(3)）$\to$ 闭性（引理 18.1 的实版本）$\to$ 与度量、联络无关（引理 19.2、推论 19.3）$\to$ 定义 19.4 $\to$ Gauss–Bonnet 形式（例 19.5）$\to$ Hermitian 情形与 $e(\zeta)=c_k(\zeta)$（定理 19.6）$\to$ 实分裂原理与唯一性（定理 19.7、19.8）$\to$ Pontryagin 类与 $p_k=e^2$（命题 19.9）。

- **必记结论**：
  1. $e(\xi)=[\operatorname{Pf}(-F^\nabla/2\pi)]\in H^{2k}(M)$，$\xi$ 是定向实 $2k$ 维丛。
  2. 正交归一标架下联络形式反对称，曲率反对称；Pfaffian 在 $SO_{2k}$ 下不变（定向反转时变号）——**所以需要定向**。
  3. 与度量、联络无关（$M\times\mathbb{R}$ 上的同伦 + 单位分解拼接）。
  4. $e(\zeta_{\mathbb{R}})=c_k(\zeta)$（复丛的最高陈类 $=$ 实化的 Euler 类）。
  5. $e(\xi_1\oplus\xi_2)=e(\xi_1)e(\xi_2)$，$e(f^*\xi)=f^*e(\xi)$。
  6. $p_k(\zeta)=e(\zeta)^2$（定向 $2k$ 维丛）。
  7. 障碍：$e(\xi)\ne0$ ⇒ 无处处非零截面。对 $TM$：$\int e(TM)=\chi(M)$（第 21 章）。
  8. $e(TS^2)$ 的积分为 $2$；$e(T\mathbb{CP}^n)$ 的积分为 $n+1$；奇数维丛 $e=0$。

- **一句话总览**：本章只做了一件事：**把「行列式的平方根」作用在反对称曲率上**。Pfaffian 给出 $2k$ 形式，比安基保证它闭，同伦保证它与联络无关，于是得到一个只依赖丛的类。而「Pfaffian 只在定向标架下不变」这一条，就是 Euler 类需要定向的全部原因。

- **本章五个常见坑（自检清单）**：
  1. 忘记 Euler 类需要定向（过渡矩阵的行列式为 $-1$ 时 Pfaffian 变号）。
  2. 把 $e(\zeta_{\mathbb{R}})=c_k(\zeta)$ 的方向写反（应是先复丛、后实化）。
  3. 以为奇数维丛的 $e$ 「不存在」（第 21 章定义后可证明它在实系数下为零）。
  4. 以为 $e=0$ ⇒ 丛平凡（反例见 19.8 节的定向实平面丛）。
  5. 忘记 $p_k=e^2$ 只对「半维数」成立（实秩四的两边同次公式是 $p_2=e^2$）。

- **本章的地位**：在全书里，本章是「曲率 $\to$ 拓扑」主线的第二站，也是「第 12 章（零点）—第 18 章（陈类）—第 19 章（Euler 类）—第 21 章（Thom 同构）」这条链上的关键一环。它把 Pfaffian 这个纯代数的对象变成了一个拓扑类，并用它同时解释了「障碍」与「计数」两种现象。**若你只记住本章的一个公式，请记住 $e(\xi)=[\operatorname{Pf}(-F^\nabla/2\pi)]$；若你只记住一个结论，请记住 $\int_Me(TM)=\chi(M)$。**

- **一句话总览**：本章的骨架是三句话：**「用 Pfaffian 把反对称曲率变成普通微分形式」（定义）；「它在定向标架下不变，故定义了一个整体形式」（良定义）；「它闭、且与联络无关，故是一个拓扑类」（引理与推论）**。剩下的内容都是这三句话的推论与例子。**记住这三句，本章就没有难点了。**

- **本章的一句提醒**：Euler 类的记号 $e$ 与自然常数无关；它只是 Euler（欧拉）的名字。读的时候若被 $e$ 混淆，可把它读作「欧拉类」。

- **与你的目标的接口**：把本章的四条判据（19.23 节）与第 12 章的 Poincaré–Hopf 定理并排放在一起，就得到一张「相空间平衡点」的完整判据表：$\chi\ne0$ ⇒ 必有平衡点；$\chi=0$ ⇒ 可能有、也可能没有；孤立平衡点的指标和 $=\chi$；若相空间有复结构，$\chi$ 可用曲率积分独立算出。**这些公式约束的是指标和，通常无法仅凭它们确定平衡点的个数或位置。**

- **与下一章的接口**：第 20 章证明实分裂原理（定理 19.7）与复分裂原理（定理 18.10），使本章与第 18 章的所有计算合法化。第 21 章证明 $\int_Me(TM)=\chi(M)$ 与 Thom 同构，把本章的 $e(TM)$ 与第 12 章的零点指标和焊在一起。**到那时，全书的主线就完整了：联络 $\to$ 曲率 $\to$ 示性类 $\to$ Euler 示性数。** 而本章的 $\int_{S^2}e(TS^2)=2$、$\int_{\mathbb{CP}^n}e(T\mathbb{CP}^n)=n+1$、$\int e=\chi$ 这三个具体结论，将是你在第 21 章里反复遇到的「检验点」。
