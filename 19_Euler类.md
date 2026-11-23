# 第 19 章 Euler 类（The Euler Class）

> **【导读】** 上一章用 Pfaffian 之外的「不变多项式」$\sigma_k,s_k$ 为**复**丛造了陈类。本章做一件几乎平行的事：用 **Pfaffian** 为**定向实**丛造一个类，称为 **Euler 类** $e(\xi)$。它与陈类的关系一句话就能说清：**复丛的最高陈类就是其实化丛的 Euler 类**（定理 19.6：$e(\zeta_{\mathbb{R}})=c_k(\zeta)$）。但 Euler 类本身值得单独讲，因为它是「**定向实丛的障碍**」：$e(\xi)\ne0$ 意味着 $\xi$ 没有处处非零的截面；对切丛 $\xi=TM$，这意味着「流形上不存在处处非零的向量场」——这正是第 12 章 Poincaré–Hopf 定理的微分形式版本，第 21 章会证明 $\int_Me(TM)=\chi(M)$。
>
> 本章的技术路线与上一章严格平行，只有一处关键差异：**Pfaffian 只在定向正交标架下不变**（$\operatorname{Pf}(BAB^{\mathsf{t}})=\operatorname{Pf}(A)\det B$，附录 B 定理 B.5），所以「换标架」时多出一个 $\det B$ 因子，**要求 $\det B=1$，即标架必须定向**。这就是「Euler 类需要定向」的全部来源。而 Pfaffian 与行列式的关系 $\operatorname{Pf}(A)^2=\det A$ 又解释了为什么 $e(\xi)$ 是「开方后的最高陈类」。
>
> 本章的证明结构：度量联络（定义 19.1）$\to$ 曲率反对称（局部计算）$\to$ Pfaffian 良定义（(1)–(3)）$\to$ 闭性（引理 18.1 的实版本）$\to$ 与度量、联络无关（引理 19.2 + 同伦）$\to$ 定义 19.4 $\to$ 用实分裂原理证明唯一性（定理 19.7、19.8）$\to$ 与陈类、Pontryagin 类的关系（定理 19.6、命题 19.9）。**每一步都能在上一章找到对应物**，读的时候请对照着看。
>
> 预备知识：第 16 章（丛的运算、直和、对偶）、第 17 章（联络、曲率、比安基、迹）、第 18 章（陈类、陈特征、分裂原理、Pfaffian 出现的附录 B）、附录 B（Pfaffian 的定义、定理 B.5 与 B.6）。**19.8 节与 19.9 节是译者加的【补充】**，分别讲「Euler 类作为障碍」与「与第 21 章 Gysin 序列的接口」。

> 本译本的小节标题由译者添加，与原文页码无对应；原书编号（定义 19.1、引理 19.2、定义 19.4、定理 19.6–19.8、命题 19.9）一律保留。**19.8 节起为译者所加的【补充】**：19.8 讲「Euler 类作为障碍」，19.9 讲 Gysin 序列与 Thom 类，19.10–19.24 是例子、对照表、练习与复盘。第一遍可只读 19.1–19.9（原文部分）。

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

我们把这一条件用正交标架下的联络形式 $A$ 局部地表达出来。设 $e_1,\ldots,e_{2k}\in\Omega^0(\xi)$ 是 $U$ 上的截面，使 $e_1(p),\ldots,e_{2k}(p)$ 对 $p\in U$ 构成 $\xi_p$ 的正交基。设 $A$ 是相应的联络形式，

$$
\nabla(e_i)=\sum_jA_{ij}\otimes e_j .
$$

> **【译注】** 原文此处印作「设 $e_1,\ldots,e_k\in\Omega^0(\xi)$」，但 $\xi$ 的秩是 $2k$，一个基应有 $2k$ 个元素；页面图亦如此，属笔误。本译本按 $e_1,\ldots,e_{2k}$ 书写（下面用到的指标 $i,k$ 都跑遍 $1,\ldots,2k$）。

对每一对 $(i,k)$，在 $U$ 上有 $\langle e_i,e_k\rangle=\delta_{ik}$，故 $\mathrm{d}\langle e_i,e_k\rangle=0$。若 $\nabla$ 是度量的，

$$
\begin{aligned}
0&=\langle\textstyle\sum_jA_{ij}\otimes e_j,\ e_k\rangle+\langle e_i,\ \sum_jA_{kj}\otimes e_j\rangle\\
&=\sum_jA_{ij}\langle e_j,e_k\rangle+\sum_jA_{kj}\langle e_i,e_j\rangle=A_{ik}+A_{ki}.
\end{aligned}
$$

于是**正交标架下的联络矩阵是反对称的**。反之，若 $A$ 关于正交标架反对称，则 $\nabla$ 是度量的。

> **【推导】把最后一步「反之」也写出来。** 设 $A$ 反对称（$A_{ik}+A_{ki}=0$）。对任意截面 $s=\sum f_ie_i$、$t=\sum g_ke_k$，
> $$
> \langle\nabla s,t\rangle+\langle s,\nabla t\rangle
> =\sum_{i,k}\bigl(\mathrm{d}f_i\,g_k+f_i\,\mathrm{d}g_k\bigr)\delta_{ik}+\sum_{i,j,k}\bigl(f_iA_{ij}g_k\delta_{jk}+f_ig_kA_{kj}\delta_{ij}\bigr).
> $$
> 第一组是 $\mathrm{d}\bigl(\sum_if_ig_i\bigr)=\mathrm{d}\langle s,t\rangle$；第二组是
> $$
> \sum_{i,k}f_ig_k(A_{ik}+A_{ki})=\sum_{i,k}f_ig_k\cdot0=0
> $$
> ✓。故 $\nabla$ 度量 ✓。**这条「反对称 $\iff$ 度量」的等价，是本章后续一切计算的前提**：只有反对称的曲率矩阵，才能谈 Pfaffian。

> **【为什么】为什么必须要求「度量」和「正交标架」？** 因为 Pfaffian 只对**反对称矩阵**有定义（附录 B）。而曲率矩阵在正交标架下自动反对称：
> $$
> F^\nabla(\mathbf{e})=\mathrm{d}A-A\wedge A,
> $$
> 若 $A$ 反对称（$A^{\mathsf{t}}=-A$），则 $\mathrm{d}A$ 反对称、$A\wedge A$ 也反对称（$(A\wedge A)^{\mathsf{t}}=A^{\mathsf{t}}\wedge A^{\mathsf{t}}=A\wedge A$，而反对称矩阵的 $A\wedge A$ 有 $(A\wedge A)_{ij}=\sum_kA_{ik}\wedge A_{kj}$，其转置为 $\sum_kA_{jk}\wedge A_{ki}=A^2$ 的转置，注意 $1$ 形式的楔积反对称，所以 $A\wedge A$ 的转置是 $-A\wedge A$——**这里要小心符号**，正确的结论是 $F$ 反对称，见下面的推导）。
>
> **换句话说：度量联络是「让曲率落在反对称矩阵里」的唯一办法。** 若用任意联络，曲率矩阵一般不反对称，Pfaffian 无从定义——这就是 Euler 类必须从「度量丛」出发的原因（虽然由推论 19.3，最终的类与度量无关）。

> **【推导】$F^\nabla(\mathbf{e})$ 的反对称性。** 设 $A$ 是 $1$ 形式的反对称矩阵。则 $\mathrm{d}A$ 反对称（逐分量求导不改变转置关系）。对 $A\wedge A$：
> $$
> (A\wedge A)_{ij}=\sum_kA_{ik}\wedge A_{kj},\qquad
> (A\wedge A)_{ji}=\sum_kA_{jk}\wedge A_{ki}=-\sum_kA_{ki}\wedge A_{jk}=\sum_kA_{ik}\wedge A_{kj},
> $$
> 最后一步用了 $A_{ki}=-A_{ik}$（两次负号抵消）与「$1$ 形式楔积交换变号」。故 $(A\wedge A)_{ji}=(A\wedge A)_{ij}$，即 $A\wedge A$ **对称**。于是
> $$
> F_{ji}=(\mathrm{d}A)_{ji}-(A\wedge A)_{ji}=-(\mathrm{d}A)_{ij}-(A\wedge A)_{ij}=-F_{ij}\ ✓,
> $$
> 即 $F$ 反对称 ✓。**注意这里出现了一个「反直觉」的事实：两个反对称矩阵的楔积是对称的。** 记不住的话，用 $A=\begin{pmatrix}0&\alpha\\-\alpha&0\end{pmatrix}$ 试一下：$A\wedge A=\begin{pmatrix}\alpha\wedge\alpha&0\\0&\alpha\wedge\alpha\end{pmatrix}=0$（因为 $\alpha$ 是 $1$ 形式，$\alpha\wedge\alpha=0$），确实对称 ✓。

现在设 $F^\nabla\in\Omega^2(\mathrm{Hom}(\xi,\xi))$ 是**度量联络**的曲率。取 $\xi|_U$ 的正交标架后，

$$
\Omega^2\bigl(\mathrm{Hom}(\xi,\xi)|_U\bigr)\cong M_{2k}\bigl(\Omega^2(U)\bigr).
$$

由 (17.10)，相应的 $2$ 形式矩阵为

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
> 第一条说明 Pfaffian 是「行列式的平方根」；第二条说明它**只在 $\det B=1$ 时不变**——这正是「定向」进入本章的地方。

在 $U$ 上的另一个正交标架 $\mathbf{e}'$ 下，

$$
F^\nabla(\mathbf{e}')_p=B_p\,F^\nabla(\mathbf{e})\,B_p^{-1}, \qquad (2)
$$

其中 $B_p$ 是 $\mathbf{e}(p)$ 与 $\mathbf{e}'(p)$ 之间的正交过渡矩阵。现在进一步假设向量丛 $\xi$ 是**定向的**，且 $\mathbf{e}(p)$、$\mathbf{e}'(p)$ 是 $\xi_p$ 的**定向**正交基。则 $B_p\in SO_{2k}$，从而由定理 B.5，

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

> **【为什么】为什么 $\operatorname{Pf}(F^\nabla)$ 是闭的？** 两条理由。
> **一、直接套用引理 18.1。** 引理 18.1 对**任意**不变多项式成立，而 Pfaffian 在 $SO_{2k}$ 下不变，故它的证明（比安基 + 不变性 + 迹）逐字照搬——只需把「$GL_{2k}$ 不变」换成「$SO_{2k}$ 不变」，而证明中只用到「$P'(A)$ 与 $A$ 对易」，这条对 Pfaffian 也成立（Pfaffian 是与 $A$ 的多项式关系，且 $A$ 反对称）。
> **二、用 $\operatorname{Pf}^2=\det$ 绕过。** 因为 $\operatorname{Pf}(F)^2=\det(F)$，而 $\det=\sigma_{2k}$ 是不变多项式（陈类的最高阶），故 $\mathrm{d}\bigl(\operatorname{Pf}(F)^2\bigr)=0$；在 $\operatorname{Pf}(F)\ne0$ 的地方可推出 $\mathrm{d}\operatorname{Pf}(F)=0$，再由连续性处处成立（$\operatorname{Pf}(F)$ 是光滑形式，零点集是闭集，其补集稠密）。**这条「先平方再开方」的论证很漂亮，但它要求 $\operatorname{Pf}(F)$ 不恒为零；严格的做法还是第一条。**
>
> 本书采用的是「引理 18.1 的证明」这条路线：比安基恒等式 + 反对称性 $\Rightarrow$ $\mathrm{d}\operatorname{Pf}(F)=0$。细节与 18.2 节完全平行，不再重复。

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

设 $\tilde\nabla$ 是 $\tilde\xi$ 上与 $\tilde g$ 相容的任一度量联络。我们有三个与 $\tilde g$ 相容的联络：$\pi^*(\nabla_0)$、$\tilde\nabla$、$\pi^*(\nabla_1)$，分别在 $M\times(-\infty,1/4)$、$M\times(1/8,7/8)$、$M\times(3/4,\infty)$ 上相容。用从属于这个覆盖的单位分解把三个联络拼起来，得到 $M\times\mathbb{R}$ 上的联络 $\tilde\nabla$。它关于 $\tilde g$ 是度量的，且按构造 $i_\nu^*\tilde\nabla=\nabla_\nu$。$\square$

**推论 19.3**　上同调类 $\bigl[\operatorname{Pf}(F^\nabla)\bigr]\in H^{2k}(M)$ 与度量的选取、以及与度量相容联络的选取都无关。

*证明.* 设 $(g_0,\nabla_0)$ 与 $(g_1,\nabla_1)$ 是两个不同的选择，$(\tilde g,\tilde\nabla)$ 是上一引理给出的度量与联络。则 $i_\nu^*\bigl(F^{\tilde\nabla}\bigr)=F^{\nabla_\nu}$，故

$$
i_\nu^*\operatorname{Pf}\bigl(F^{\tilde\nabla}\bigr)=\operatorname{Pf}\bigl(F^{\nabla_\nu}\bigr).
$$

映射 $i_0$ 与 $i_1$ 同伦，故 $i_0^*=i_1^*:H^n(M\times\mathbb{R})\to H^n(M)$。因此 $\operatorname{Pf}(F^{\nabla_0})$ 与 $\operatorname{Pf}(F^{\nabla_1})$ 的上同调类相同。$\square$

> **【推导】为什么 $\{\rho_0,\rho_1\}$ 的选取能同时「插值度量」并「插值联络」。** 关键在于**两个截断函数的支集重叠区足够宽**：$\rho_0$ 支集在 $t<3/4$、$\rho_1$ 支集在 $t>1/4$，于是：
> - 在 $t<1/4$：$\rho_1=0$、$\rho_0=1$（因为 $\rho_0+\rho_1=1$ 且 $\rho_1$ 支集在 $t>1/4$），故 $\tilde g=\pi^*g_0$ ✓；
> - 在 $t>3/4$：$\rho_0=0$，故 $\tilde g=\pi^*g_1$ ✓；
> - 在中间 $1/4<t<3/4$：两者都非零，$\tilde g$ 是凸组合，仍是度量（正定性的凸组合仍正定）✓。
>
> 对联络，同样的道理：三个联络的相容区分别是 $t<1/4$、$1/8<t<7/8$、$t>3/4$，它们的并覆盖整个 $\mathbb{R}$，故单位分解可以拼出处处定义的联络，且在两个端点处恰好等于 $\pi^*\nabla_\nu$ ✓。**这就是「用 $M\times\mathbb{R}$ 造同伦」的标准技术：把「两个选择」放在 $t=0$ 与 $t=1$ 的切片上，中间用截断函数过渡。**

> **【为什么】为什么「与联络无关」这一步不能省？** 因为 $\operatorname{Pf}(F^\nabla)$ 的定义**显式依赖** $\nabla$（与度量）。若不证明无关性，我们得到的就不是丛的不变量，而是「联络的不变量」。**推论 19.3 是 Euler 类作为拓扑类的合法性证书。** 它的证明方式与引理 18.2 完全一样（$M\times\mathbb{R}$ + 同伦），只是把「凸组合联络」换成了「凸组合度量 + 拼接联络」。

## 19.4 定义 19.4 与 Gauss–Bonnet 形式（例 19.5）

**定义 19.4**　上同调类

$$
e(\xi)=\left[\operatorname{Pf}\left(\frac{-F^\nabla}{2\pi}\right)\right]\in H^{2k}(M)
$$

称为定向实 $2k$ 维向量丛 $\xi$ 的 **Euler 类**。

> **【推导】把 $\operatorname{Pf}(-F/2\pi)$ 的符号理清。** 对 $2k\times2k$ 反对称矩阵 $A$，$\operatorname{Pf}(-A)=(-1)^k\operatorname{Pf}(A)$（每个 $A_{ij}$ 变号，而 $\operatorname{Pf}$ 是 $k$ 次齐次的，且每一项含 $k$ 个矩阵元）。故
> $$
> \operatorname{Pf}\left(\frac{-F}{2\pi}\right)=\frac{(-1)^k}{(2\pi)^k}\operatorname{Pf}(F).
> $$
> **这个 $(-1)^k$ 与第 18 章陈类定义里的 $\frac{-1}{2\pi\sqrt{-1}}$ 的因子是「同一个约定」的两面**：在定理 19.6 中你会看到，它正好把 $\operatorname{Pf}$ 与 $\det$ 的符号对齐。

**例 19.5**　设 $M$ 是带黎曼度量的定向曲面，$\xi=\tau^*\cong\tau_M$ 是余切丛。设 $e_1,e_2$ 是 $\Omega^0(\tau^*|_U)=\Omega^1(U)$ 的定向正交标架，使得在 $U$ 上 $e_1\wedge e_2=\mathrm{vol}$。设 $a_1,a_2$ 是由

$$
\mathrm{d}e_1=a_1\,(e_1\wedge e_2),\qquad \mathrm{d}e_2=a_2\,(e_1\wedge e_2)
$$

确定的 $U$ 上的光滑函数，并令 $A_{12}=a_1e_1+a_2e_2$。给 $\tau^*|_U$ 配以联络形式

$$
A=\begin{pmatrix}0&A_{12}\\-A_{12}&0\end{pmatrix},
$$

于是 $\nabla(e_1)=A_{12}\otimes e_2$、$\nabla(e_2)=-A_{12}\otimes e_1$。这就是所谓的 **Levi-Civita 联络**（参见习题 19.6）。由 (17.10)，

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
> **二、$\operatorname{Pf}(F)=\mathrm{d}A_{12}$。** 对 $2\times2$ 反对称矩阵 $\begin{pmatrix}0&f\\-f&0\end{pmatrix}$，$\operatorname{Pf}=f$ ✓（附录 B (4)：$\omega(A)=f\,e_1\wedge e_2$，$\omega\wedge\omega=2f^2\mathrm{vol}$，故 $\operatorname{Pf}=f$）。
>
> **三、为什么 $\nabla(e_1)=A_{12}\otimes e_2$、$\nabla(e_2)=-A_{12}\otimes e_1$ 是度量的。** 因为 $A$ 反对称（$A_{12}=-A_{21}$），由 19.1 节的等价性，$\nabla$ 度量 ✓。
>
> **四、为什么它是 Levi-Civita（无挠）。** 无挠条件在二维曲面上等价于「$\mathrm{d}e_1=a_1\,\mathrm{vol}$、$\mathrm{d}e_2=a_2\,\mathrm{vol}$ 中的 $a_i$ 恰好由联络形式刻画」——这正是 $A_{12}=a_1e_1+a_2e_2$ 的取法。严格的验证见习题 19.6。**直观上：Levi-Civita 联络是「唯一同时度量且无挠」的联络，而在定向曲面上它恰好使 $F=\mathrm{d}A$ 成为「体积形式的导数」。**
>
> **五、符号核对（单位球面）。** 取 $M=S^2$ 的单位度量，$\kappa=1$、$\int_{S^2}\kappa\,\mathrm{vol}=4\pi$。于是 $\int\operatorname{Pf}(F)=-\int\kappa\,\mathrm{vol}=-4\pi$，故
> $$
> \int_{S^2}e(\tau_{S^2})=\int\operatorname{Pf}\left(\frac{-F}{2\pi}\right)=\frac{-1}{2\pi}\int\operatorname{Pf}(F)=\frac{-1}{2\pi}(-4\pi)=2=\chi(S^2)\ ✓ .
> $$
> **这个 $2$ 就是第 12 章的 Euler 数。** 第 21 章会证明它对一切偶数维紧致可定向流形成立（$\int e(TM)=\chi(M)$）。

> **【为什么】为什么定义 $\kappa$ 时要带一个负号？** 因为 $\operatorname{Pf}(F)$ 在单位球面上等于 $-4\pi<0$，而高斯曲率 $\kappa$ 习惯上取 $+1$。负号的作用就是让 $\kappa$ 与「球面向外弯曲」的直觉一致。**这条符号约定与第 12 章例 12.18 的 $K=\det(dN)$ 相容**：在单位球面上 $N=\mathrm{id}$，$K=1$，而 $\int K\,\mathrm{vol}=4\pi=2\pi\chi$ ✓。

## 19.5 Hermitian 情形与复丛：定理 19.6

对带**埃尔米特度量**的复向量丛，也有**度量联络**（或**埃尔米特联络**）的概念：定义 19.1 照搬，只把 $\langle\cdot,\cdot\rangle$ 换成复丛上的埃尔米特内积。埃尔米特联络在局部正交标架下的联络形式是**斜埃尔米特**的，而不是斜对称的：

$$
A_{ik}+\bar A_{ki}=0,\qquad\text{equivalently}\quad A^*+A=0 . \qquad (5)
$$

设 $(\zeta,\langle\cdot,\cdot\rangle_{\mathbb{C}})$ 是复 $k$ 维的光滑埃尔米特向量丛，带埃尔米特联络。其底层的**实**向量丛 $\zeta_{\mathbb{R}}$ 自然定向，并继承内积 $\langle\cdot,\cdot\rangle_{\mathbb{R}}$（即 $\langle\cdot,\cdot\rangle_{\mathbb{C}}$ 的实部）与一个正交联络。

若 $A$ 是 $(\zeta,\langle\cdot,\cdot\rangle_{\mathbb{C}})$ 关于正交标架 $\mathbf{e}$ 的斜埃尔米特联络形式，则底层实情形的联络形式是 $A_{\mathbb{R}}$，即由通常的嵌入 $M_k(\mathbb{C})\hookrightarrow M_{2k}(\mathbb{R})$ 给出的 $1$ 形式矩阵。这个嵌入把斜埃尔米特矩阵送到斜对称矩阵，并且由定理 B.6，

$$
\operatorname{Pf}\bigl(F^\nabla(\mathbf{e})_{\mathbb{R}}\bigr)=(-\mathrm{i})^k\det\bigl(F^\nabla(\mathbf{e})\bigr). \qquad (6)
$$

对复向量丛 $\zeta$，我们用 $e(\zeta)$ 记 $e(\zeta_{\mathbb{R}})$。于是有

**定理 19.6**

(i) 对复 $k$ 维向量丛 $\zeta$，$e(\zeta)=c_k(\zeta)$。

(ii) 对定向实向量丛 $\xi_1,\xi_2$，$e(\xi_1\oplus\xi_2)=e(\xi_1)e(\xi_2)$。

(iii) $e(f^*(\xi))=f^*e(\xi)$。

*证明.* 第一条由 (6) 与定义 18.3 的比较得到。事实上，$\sigma_k:M_k(\mathbb{C})\to\mathbb{C}$ 正是行列式，故由 (6)，

$$
\operatorname{Pf}\left(\frac{-F^\nabla_{\mathbb{R}}}{2\pi}\right)=\frac{(-1)^k}{(2\pi)^k}\operatorname{Pf}\bigl(F^\nabla_{\mathbb{R}}\bigr)=\frac{\mathrm{i}^k}{(2\pi)^k}\sigma_k\bigl(F^\nabla\bigr),
$$

当 $F^\nabla$ 是 $(\zeta,\langle\cdot,\cdot\rangle_{\mathbb{C}})$ 上埃尔米特联络的曲率时。于是

$$
\operatorname{Pf}\left(\frac{-F^\nabla_{\mathbb{R}}}{2\pi}\right)=\sigma_k\left(\frac{\mathrm{i}F^\nabla}{2\pi}\right).
$$

这就证明了 (i)。

第二个断言与定理 18.6 类似。对 $\zeta_1\oplus\zeta_2$ 取直和联络，$F^\nabla=F^{\nabla_1}\oplus F^{\nabla_2}$，而对矩阵 $A,B$ 有

$$
\operatorname{Pf}(A\oplus B)=\operatorname{Pf}(A)\operatorname{Pf}(B).
$$

最后，断言 (iii) 由 (17.13) 推出。$\square$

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

> **【为什么】为什么 $e(\zeta)=c_k(\zeta)$ 是「最高陈类」而不是别的？** 因为 Pfaffian 是「实化后的行列式平方根」，而 $k$ 阶行列式正是最高阶的初等对称函数。**几何上**：$\zeta$ 的复秩 $k$ 对应实秩 $2k$，最高陈类 $c_k$ 衡量「复体积的扭结」；实化后，这个扭结恰好表现为「实体积的扭结」，即 Euler 类。**一句话：Euler 类是陈类在实化下的「影子」，而最高陈类是唯一有实影子的那个。**

> **【例子】$\mathbb{CP}^1$ 上的两个计算。** 取 $\zeta=H_1$（复线丛）。则 $e(H_{1,\mathbb{R}})=c_1(H_1)$，故
> $$
> \int_{\mathbb{CP}^1}e(H_{1,\mathbb{R}})=-1\ ✓
> $$
> （由定理 18.4）。取 $\zeta=\tau_{\mathbb{CP}^1}$（复秩 $1$）。则 $e(\tau)=c_1(\tau)=-2c_1(H)$，故
> $$
> \int_{\mathbb{CP}^1}e(\tau)=2=\chi(S^2)\ ✓ .
> $$
> **两个积分一个是 $-1$、一个是 $+2$**，差别在于前者是线丛、后者是切丛。**Euler 类的积分才是 Euler 数；线丛的 $c_1$ 积分只是「扭度」。**

## 19.6 唯一性：实分裂原理与定理 19.8

为了证明 Euler 类的唯一性，我们需要实定向向量丛版本的**分裂原理**：

**定理 19.7**（实分裂原理）　对 $M$ 上任一定向实向量丛 $\zeta$，存在流形 $T(\zeta)$ 与光滑真映射 $f:T(\zeta)\to M$，使得

(i) $f^*:H^*(M)\to H^*(T)$ 是单射；

(ii) 当 $\dim\zeta=2n$ 时 $f^*(\zeta)=\gamma_1\oplus\cdots\oplus\gamma_n$；当 $\dim\zeta=2n+1$ 时 $f^*(\zeta)=\gamma_1\oplus\cdots\oplus\gamma_n\oplus\varepsilon^1$，其中 $\gamma_1,\ldots,\gamma_n$ 是定向 $2$ 平面丛，$\varepsilon^1$ 是平凡线丛。

本定理的证明推迟到下一章。

**定理 19.8**　设对 $M$ 上每个 $2n$ 维定向实向量丛的同构类 $\zeta^{2n}$ 都配了一个类 $\hat e(\zeta^{2n})\in H^{2n}(M)$，满足

(i) 对光滑映射 $f:N\to M$，$f^*(\hat e(\zeta))=\hat e(f^*(\zeta))$；

(ii) 对同一底空间上的定向偶数维实向量丛，$\hat e(\zeta_1\oplus\zeta_2)=\hat e(\zeta_1)\hat e(\zeta_2)$。

则存在实常数 $a\in\mathbb{R}$，使得 $\hat e(\zeta^{2n})=a^n e(\zeta^{2n})$。

*证明.* 给定 $M$ 上的复线丛 $L$，可以定义 $c(L)=\hat e(L_{\mathbb{R}})$。则 $f^*c(L)=c(f^*L)$，而定理 18.9 证明开头所用的论证表明 $c(L)=a\,c_1(L)$。于是对每个定向 $2$ 平面丛 $\gamma$，$\hat e(\gamma)=a\,e(\gamma)$。事实上，定向 $2$ 平面丛必是某个复线丛的实化 $L_{\mathbb{R}}$，且该复线丛在同构意义下唯一：只需把「乘以 $\sqrt{-1}$」定义为「正向旋转 $\pi/2$」即可。

若 $\zeta^{2n}=\gamma_1\oplus\cdots\oplus\gamma_n$ 是定向 $2$ 平面丛之和，则可以用 (ii) 与定理 19.6(ii) 看出 $\hat e(\zeta^{2n})=a^ne(\zeta^{2n})$。最后由定理 19.7 推出一般情形。$\square$

> **【推导】为什么「定向 $2$ 平面丛 $=$ 复线丛的实化」。** 设 $\gamma$ 是定向 $2$ 平面丛，带内积。在每根纤维上定义一个线性映射 $J$：把 $v$ 逆时针旋转 $\pi/2$（用定向与内积定义「逆时针」）。则 $J^2=-\mathrm{id}$，且 $J$ 光滑地随底点变化。于是 $\gamma$ 获得复结构（$i\cdot v:=Jv$），成为一个复线丛 $L$，而 $\gamma=L_{\mathbb{R}}$ ✓。反之，复线丛的实化自然带定向（复结构给出定向）✓。**这是一条非常干净的「二维拓扑 $\leftrightarrow$ 复结构」对应，也是定理 19.8 把「$2$ 平面丛」化归「复线丛」的关键。**

> **【为什么】定理 19.8 说「任何满足两条公理的类都与 $e$ 成比例」。** 这条定理的意义是：**Euler 类由「自然性 + 直和乘性 + 次数」三条几乎唯一地确定**（差一个常数）。这与定理 18.9（陈类的三条公理唯一确定）是平行的。**换句话说：你不需要记住定义 19.4 里那个 $\operatorname{Pf}(-F/2\pi)$，只要承认「存在一个满足自然性与乘性的最高次类」，它就必须是 $e$ 的倍数；而定义 19.4 只是把那个倍数定成 $1$。** 这就是「公理化」的力量。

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

*证明.* 给 $\zeta$ 一个度量 $\langle\cdot,\cdot\rangle$，并选一个相容的度量联络 $\nabla$。则 $e(\zeta)$ 局部由 $\frac{(-1)^k}{(2\pi)^k}\operatorname{Pf}(F^\nabla(\mathbf{e}))$ 代表，其中 $\mathbf{e}$ 是正交标架。若在复化丛 $\zeta_{\mathbb{C}}$ 上用复化度量，则 $\mathbf{e}$ 仍是正交标架，而 $\nabla$ 成为 $(\zeta_{\mathbb{C}},\langle\cdot,\cdot\rangle)$ 上的埃尔米特联络。于是 $F^\nabla(\mathbf{e})$ 就是 $\zeta_{\mathbb{C}}$ 的曲率形式，而 $c_{2k}(\zeta_{\mathbb{C}})$ 由 $\frac{\mathrm{i}^{2k}}{(2\pi)^{2k}}\det(F^\nabla(\mathbf{e}))$ 代表。命题现在由附录 B 的定理 B.5(i) 推出。$\square$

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

> **【为什么】为什么 $p_k=e^2$ 值得单独证？** 因为它把三种示性类（陈、Euler、Pontryagin）的关系一次说清：
> - **陈类** $c_k$：复丛，用 $\sigma_k$；
> - **Euler 类** $e$：定向实丛（偶数维），用 $\operatorname{Pf}$；
> - **Pontryagin 类** $p_k$：实丛（任意维），用复化后的 $c_{2k}$。
>
> 命题 19.9 说：**Pontryagin 类是 Euler 类的平方**。这解释了两件事：一、为什么实丛的 Pontryagin 类只有偶次（$p_k$ 的次数是 $4k$，故实丛的 Pontryagin 类只住在 $4$ 的倍数维上）；二、为什么「$p_1$ 与签名」的公式（$\sigma=\frac13\int p_1$）在四维流形上有效——因为 $p_1$ 是 $e^2$，而 $e$ 是「二维的类」。**一句话：Pontryagin 类是「Euler 类的平方」，因此它的信息量是 Euler 类的一半。**

> **【例子】四维流形上的三个数。** 设 $M$ 是紧致定向四维流形，记 $x$ 为 $H^2$ 的生成元（以 $\mathbb{CP}^2$ 为例）。则
> $$
> e(TM)=c_2(TM),\qquad p_1(TM)=c_1^2-2c_2,\qquad p_2(TM)=e^2 .
> $$
> 对 $\mathbb{CP}^2$：$c_1=3x$、$c_2=3x^2$，故 $e=3x^2$、$p_1=9x^2-6x^2=3x^2$、$p_2=e^2=9x^4=0$（$H^8(\mathbb{CP}^2)=0$）。于是
> $$
> \chi=\int e=3,\qquad \sigma=\frac13\int p_1=1,\qquad \int p_2=0\ ✓ .
> $$
> **三个数（$\chi$、$\sigma$、$\int p_2$）都是拓扑不变量，而 $\chi$ 与 $\sigma$ 是其中最基本的两个。** 第 21 章会证明 $\int e=\chi$；签名定理（不在本书范围）给出 $\sigma=\frac13\int p_1$。

## 19.8【补充】Euler 类作为障碍：没有处处非零的截面

这一节超出原书范围，讲 Euler 类最重要的几何意义。原书在本章只把它定义为「Pfaffian 的上同调类」，没有展开它「测量什么」；但对你的目标（相空间的向量场）来说，这一节才是重点。

**命题（Euler 类是障碍）。** 设 $\xi\to M$ 是定向实 $2k$ 维向量丛。若 $\xi$ 存在**处处非零**的光滑截面，则 $e(\xi)=0$。

*证明.* 取 $\xi$ 上的度量。设 $s$ 是处处非零截面，令 $L=\mathbb{R}\cdot s$ 为由 $s$ 张成的一维子丛（处处非零故是线丛），$L^\perp$ 为其正交补。则 $\xi=L\oplus L^\perp$（第 16 章 16.10 节的分解），故由定理 19.6(ii)，
$$
e(\xi)=e(L)\,e(L^\perp).
$$
但 $\dim L=1$ 是奇数，而 Euler 类只对偶数维定向丛定义；按约定，**奇数维定向丛的 Euler 类为零**（因为它总有处处非零截面，见下文）。于是 $e(\xi)=0$ ✓。$\square$

> **【推导】为什么「奇数维定向丛的 Euler 类为零」是合理的约定。** 对奇数维定向丛 $\eta$（$\dim=2k+1$），它的「最高类」应该住在 $H^{2k+1}(M)$——但 Euler 类的构造需要 Pfaffian，而 Pfaffian 只对**偶数阶**反对称矩阵有定义。因此按定义 $e(\eta)=0$。从几何上看这也对：奇数维定向丛**总能**找到处处非零截面（可以用度量 + 单位球丛的欧拉示性数为零来论证），所以「障碍」本就为零。**这个约定在定理 19.6(ii) 的证明中被隐式使用（$e(\varepsilon^1)=0$）。**

> **【为什么】为什么这条命题是「障碍」？** 因为它的逆否命题是：**$e(\xi)\ne0$ ⇒ $\xi$ 没有处处非零截面**。这正是「障碍」的含义：$e(\xi)$ 是「找一个处处非零截面」这件事的**拓扑障碍**。而且这个障碍是**完全的**（这是 Hopf 的定理）：对紧致底空间上的定向丛，$e(\xi)=0$ **当且仅当**存在处处非零截面。本书没有证明充分性（它需要障碍理论或 Gysin 序列，见 19.9 节），但必要性（上面的命题）已经足够解释「Euler 类的几何意义」。

> **【例子】三个立刻可用的结论。**
> 一、**球面**：$e(TS^2)=c_1(TS^2)$，积分为 $2\ne0$，故 $TS^2$ 没有处处非零截面——**毛球定理** ✓。
> 二、**环面**：$e(TT^2)=0$（因为 $\chi(T^2)=0$，而 $\int e=\chi$），故 $TT^2$ 有处处非零截面（例如沿一个 $S^1$ 因子的旋转场）✓。
> 三、**奇数维流形**：$TM$ 是奇数维丛，故 $e(TM)=0$ 按约定——这与「奇数维紧致流形上存在处处非零向量场」（第 12 章推论 12.17 的配套结论）一致 ✓。

> **【与后文】与第 12 章的关系。** 第 12 章的 Poincaré–Hopf 定理说：
> $$
> \sum_{X(p)=0}\iota(X;p)=\chi(M).
> $$
> 本章的 Euler 类给出另一个等式（第 21 章证明）：
> $$
> \int_Me(TM)=\chi(M).
> $$
> 两者其实是**同一件事的两种说法**：左边是「零点的指标和」，右边是「曲率的积分」。第 21 章会证明，**对任何只有孤立零点的向量场，$\sum\iota(X;p)=\int_Me(TM)$**——这就是「Euler 类 = 零点障碍」的定量版本。

## 19.9【补充】Gysin 序列与 Thom 类：Euler 类的拓扑版本

这一节超出原书范围，用两段话说明 Euler 类的「拓扑定义」，为第 21 章铺路。

**（一）Gysin 序列。** 设 $\xi\to M$ 是定向 $2k$ 维实向量丛，$S(\xi)\to M$ 是其单位球丛（纤维 $S^{2k-1}$）。则存在长正合序列

$$
\cdots\to H^{i-2k}(M)\xrightarrow{\ \cup e(\xi)\ }H^i(M)\xrightarrow{\ \pi^*\ }H^i(S(\xi))\xrightarrow{\ }\ H^{i-2k+1}(M)\to\cdots
$$

称为 **Gysin 序列**。它的几何含义是：**「沿纤维积分」与「乘以 Euler 类」互为伴随**（在链复形的意义下）。由这条序列可以读出：
- 若 $e(\xi)=0$，则 $\pi^*:H^i(M)\to H^i(S(\xi))$ 满射——这正是「存在处处非零截面」（截面给出 $S(\xi)$ 的一个「半边」）的代数影子；
- 若 $e(\xi)\ne0$，则 $\cup e$ 的核与余核非零，$\pi^*$ 不满射——障碍出现。

> **【为什么】Gysin 序列值得知道（虽然不在本书范围）。** 因为它把「Euler 类」从「Pfaffian 的上同调类」升级为「球丛的拓扑不变量」：**不需要度量、不需要联络，只用球丛与长正合序列**。这也解释了为什么 Euler 类在**任何**定向实丛上都有定义（不限于切丛），以及为什么它可以用来判断「能否找到处处非零截面」。

**（二）Thom 类。** 第 21 章会构造 **Thom 类** $\Phi\in H^{2k}(E(\xi),E_0(\xi))$（$E_0$ 是去零截面），并证明 **Thom 同构**
$$
H^i(M)\xrightarrow{\ \cup\Phi\ }H^{i+2k}(E(\xi),E_0(\xi))
$$
是同构。在这个语言下：
- **Euler 类就是 Thom 类沿零截面的拉回**：$e(\xi)=s_0^*\Phi$（$s_0:M\to E(\xi)$ 是零截面）；
- **Euler 类的积分就是「Thom 类与零截面的相交数」**：$\int_Me(TM)=\chi(M)$ 是「零截面与自己的相交数」，而第 12 章说它是「零点指标和」。

> **【补充】三种定义的等价性（一张表）。** 到此为止，Euler 类有三种等价的描述：
> | 描述 | 用什么 | 适合做什么 |
> |---|---|---|
> | Pfaffian：$e=[\operatorname{Pf}(-F/2\pi)]$ | 度量 + 联络 | 计算（曲率积分） |
> | 最高陈类：$e(\zeta_{\mathbb{R}})=c_k(\zeta)$ | 复结构 | 与陈类互推 |
> | Thom 类拉回：$e=s_0^*\Phi$ | 纯拓扑 | 证明障碍与自然性 |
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

**例二：环面 $T^2$。** 取平坦度量（由 $\mathbb{R}^2$ 诱导）。则曲率 $F=0$，故 $e(TT^2)=0$，$\int e=0=\chi(T^2)$ ✓。**几何上：平坦环面有处处非零的向量场（沿一个 $S^1$ 因子的平移场），故 Euler 类必须为零。** 这也说明「Euler 类为零」不意味着「丛平凡」：$TT^2$ 不平凡（环面不可缩），但它的 Euler 类为零。

**例三：$\mathbb{CP}^n$。** 由定理 19.6 与例 18.13，
$$
e(T\mathbb{CP}^n)=c_n(T\mathbb{CP}^n)=(-1)^n(n+1)x^n,\qquad x=c_1(H).
$$
于是
$$
\int_{\mathbb{CP}^n}e(T\mathbb{CP}^n)=(-1)^n(n+1)\int x^n=(-1)^n(n+1)(-1)^n=n+1=\chi(\mathbb{CP}^n)\ ✓ .
$$
**对 $n=1$：$e=-2x$，积分 $2$ ✓；对 $n=2$：$e=3x^2$，积分 $3$ ✓。** 这两个数与第 12 章例 12.20 的 $\chi(\mathbb{CP}^n)=n+1$ 完全一致。

**例四：奇数维流形。** 设 $M$ 是紧致可定向的奇数维流形。则 $TM$ 的秩为奇数，按约定 $e(TM)=0$。**这与「奇数维紧致流形上存在处处非零的向量场」（第 12 章推论 12.17 的配套结论）一致**：障碍为零，故可以有处处非零的场。例如 $S^3$ 上有左不变向量场、$SO(3)$ 上有旋转场 ✓。

> **【易错点】三个关于「Euler 类与 $\chi$」的误解。**
> 一、**$\int e(TM)=\chi(M)$ 只对紧致可定向的偶数维流形成立。** 奇数维时 $e$ 按约定为零，而 $\chi$ 也为零（推论 12.17），两者仍一致，但「积分」在奇数维上无从谈起（$e$ 是奇数次的类，而奇数维流形的最高维是奇数——**等等**：若 $\dim M$ 为奇数，$TM$ 是奇数维丛，$e=0$ 且没有「$2k$ 次类」可言）。**严格说：Euler 类只在偶数维丛上有定义；对奇数维流形，等式应理解为「两边都为零」。**
> 二、**不可定向流形没有 Euler 类**（但有 $\mathbb{Z}/2$ 系数的 Stiefel–Whitney 类 $w_n$，它的「积分」给出 $\chi\bmod2$）。例如 $\mathbb{RP}^2$ 的 $w_2$ 非零，对应 $\chi=1$（奇数）。
> 三、**非紧流形的 Euler 类仍有定义，但积分不一定收敛**；第 12 章的紧致性假设在这里再次出现。

## 19.11【补充】四种示性类的对照与六个常见误区

这一节超出原书范围，把本章与第 18 章的示性类放在一张表里对照。

| 名称 | 适用对象 | 定义 | 关键性质 |
|---|---|---|---|
| 陈类 $c_k$ | 复丛 | $[\sigma_k(\frac{\mathrm{i}}{2\pi}F)]$ | $c(\xi\oplus\eta)=c(\xi)c(\eta)$；$c_k(\xi^*)=(-1)^kc_k$ |
| Euler 类 $e$ | 定向实偶维丛 | $[\operatorname{Pf}(\frac{-F}{2\pi})]$ | $e(\xi\oplus\eta)=e(\xi)e(\eta)$；$e(\zeta_{\mathbb{R}})=c_k(\zeta)$ |
| Pontryagin $p_k$ | 实丛 | $(-1)^kc_{2k}(\eta_{\mathbb{C}})$ | $p(\eta_1\oplus\eta_2)=p(\eta_1)p(\eta_2)$；$p_k=e^2$ |
| 陈特征 $\mathrm{ch}$ | 复丛 | $[s_k(\frac{\mathrm{i}}{2\pi}F)]/k!$ | 直和加性、张量积乘性 |

> **【常见误区一：把 $e$ 与 $c_k$ 的方向搞反。** 正确的等式是 $e(\zeta_{\mathbb{R}})=c_k(\zeta)$（**先复丛、后实化**）。反过来 $c_k(\eta_{\mathbb{C}})$ 一般**不是** $e(\eta)$：例如 $\eta$ 是实 2 维丛时 $\eta_{\mathbb{C}}\cong L\oplus L^*$，故 $c_2(\eta_{\mathbb{C}})=-c_1(L)^2=-e(\eta)^2$，差一个符号。**记忆法：实化后「开方」，复化后「平方」。**
>
> **【常见误区二：以为 Euler 类对非定向丛也有定义。** 没有。$\operatorname{Pf}(BAB^{\mathsf{t}})=\operatorname{Pf}(A)\det B$，若 $\det B=-1$ 则 Pfaffian 变号，故无法在 $O_{2k}$ 标架间比较。**不可定向的替代物是 $w_n$（Stiefel–Whitney 类）。**
>
> **【常见误区三：忘记 Euler 类依赖定向。** 反定向时 $e$ 变号（因为 Pfaffian 变号）。所以「$\int e=\chi$」里的 $e$ 必须配一个定向；对不可定向流形这个积分无意义（但 $\chi\bmod2$ 仍有意义）。
>
> **【常见误区四：以为奇数维丛的 Euler 类「不存在」。** 按约定它等于零；这个约定在定理 19.6(ii)（$e(\xi_1\oplus\xi_2)=e(\xi_1)e(\xi_2)$，其中可能有一个因子是奇数维）中被使用。**没有这个约定，直和公式会在「加一个平凡线丛」时出错。**
>
> **【常见误区五：把 $p_k$ 与 $c_{2k}$ 的定义符号搞反。** $p_k=(-1)^kc_{2k}(\eta_{\mathbb{C}})$，**带 $(-1)^k$**。这个符号正是为了让 $p_k=e^2$（命题 19.9）成立。
>
> **【常见误区六：以为 $\operatorname{ch}$ 与 $c$ 是「两套独立理论」。** 它们互相决定（牛顿恒等式）；$c$ 适合直和、$\operatorname{ch}$ 适合张量积，仅此而已。

## 19.12【补充】实分裂原理的证明思路（第 20 章前瞻）

定理 19.7（实分裂原理）的证明推迟到第 20 章，但它的思路值得先知道，因为它解释了「为什么定向 $2$ 平面丛是关键」。

**（一）构造 $T(\zeta)$。** 设 $\zeta$ 是定向实 $2n$ 维丛（带度量）。考虑「**正交分裂**」：在每一点 $x$，选一个有序的正交直和分解
$$
\zeta_x=\gamma_1\oplus\cdots\oplus\gamma_n,\qquad \dim\gamma_j=2,
$$
其中每个 $\gamma_j$ 带定向，且定向的「和」等于 $\zeta_x$ 的定向。所有这样的分解构成一个空间（纤维是旗流形 $SO(2n)/(SO(2)\times\cdots\times SO(2))$，即「正交旗流形」）。令 $T(\zeta)$ 为这些分解的全体构成的丛，$f:T(\zeta)\to M$ 为忘记分解的投影。则按构造 $f^*(\zeta)=\gamma_1\oplus\cdots\oplus\gamma_n$ ✓，其中每个 $\gamma_j$ 是定向 $2$ 平面丛 ✓。

**（二）为什么 $f^*$ 单射。** 这是第 20 章的内容（用旗流形的上同调：$f$ 的纤维是齐性空间，其上有「万有」的 $2$ 形式 $x_1,\ldots,x_n$，而 $H^*(T)$ 作为 $H^*(M)$-模由这些 $x_j$ 的对称多项式生成；$f^*$ 在 $H^*(M)$ 上是单射）。**直观上：纤维的「参数」（分解的选择）足够多，使得 $M$ 上的类不会在拉回中丢失信息。**

**（三）为什么化归到「定向 $2$ 平面丛」。** 因为定向 $2$ 平面丛等价于复线丛（19.6 节【推导】：$J=$ 逆时针转 $\pi/2$）。于是：
- Euler 类的研究化归为**复线丛**的研究；
- 而复线丛的 $c_1$ 已经被第 18 章算得清清楚楚（$\mathbb{CP}^\infty$ 上的万有线丛）；
- 于是「一般定向丛的 Euler 类」由「$2$ 平面丛的 Euler 类」的乘积决定（定理 19.6(ii)）。

> **【为什么】这条思路与复情形的分裂原理完全平行。** 复情形：把 $\xi$ 拉回到旗流形，使它分裂成复线丛。实情形：把 $\zeta$ 拉回到「正交旗流形」，使它分裂成定向 $2$ 平面丛。**两者的共同点是：用「选一组基」把丛拆成「一维（复）/二维（实）」的直和，再用「拉回单射」把结论送回来。** 这就是第 20 章要证的「分裂原理」的一般形式。

## 19.13【补充】五个练习（附解答）

这一节超出原书范围，用五个小练习检验你对 Euler 类的掌握。

**练习一：证明对定向 $2$ 维丛 $\gamma$，反定向后 Euler 类变号。**
*解答.* 若 $\gamma=L_{\mathbb{R}}$（$L$ 为复线丛），反定向相当于把复结构换成共轭 $\bar L=L^*$。于是
$$
e(\gamma^{\text{op}})=e(L^*_{\mathbb{R}})=c_1(L^*)=-c_1(L)=-e(\gamma)\ ✓.
$$
（用定理 19.6 与性质 18.11(b)。）$\square$
**这条练习说明**：Euler 类**依赖定向**，这与陈类（不依赖）形成对照。

**练习二：证明 $e(\xi\oplus\varepsilon^1)=0$ 对任何定向偶维丛 $\xi$。**
*解答.* 由定理 19.6(ii)，$e(\xi\oplus\varepsilon^1)=e(\xi)e(\varepsilon^1)$。而 $\varepsilon^1$ 是 $1$ 维丛（奇数维），按约定 $e(\varepsilon^1)=0$，故乘积为零 ✓。$\square$
**几何意义**：$\xi\oplus\varepsilon^1$ 明显有处处非零截面（取平凡因子的单位截面），故障碍为零——与「$e=0$」一致 ✓。

**练习三：用两条路算 $\int_{S^2}e(TS^2)$。**
*解答.* **路一（曲率）**：例 19.5 给出 $\operatorname{Pf}(F)=-\kappa\,\mathrm{vol}=-\mathrm{vol}$，故
$$
\int e=\int\operatorname{Pf}\Bigl(\frac{-F}{2\pi}\Bigr)=\frac{1}{2\pi}\int\mathrm{vol}=\frac{4\pi}{2\pi}=2\ ✓.
$$
**路二（陈类）**：$e(TS^2)=c_1(TS^2)$，而 $c_1(TS^2)=-2x$、$\int x=-1$，故 $\int e=2$ ✓。$\square$
**两条路给出同一个数，这个数就是 $\chi(S^2)$。**

**练习四：证明紧致定向曲面 $\Sigma_g$ 的 $\int e(T\Sigma_g)=2-2g$。**
*解答.* 由 $\int e(TM)=\chi(M)$（第 21 章）与 $\chi(\Sigma_g)=2-2g$，立得。**若不想引用第 21 章**，也可以用 Gauss–Bonnet：$\int e=\frac{1}{2\pi}\int\kappa\,\mathrm{vol}=\chi=2-2g$ ✓。$\square$

**练习五：证明定向 $4$ 维丛的 $p_1=e^2$ 与 $p_2=e^2$ 中，只有 $p_2=e^2$ 是命题 19.9 的内容，而 $p_1$ 不是。**
*解答.* 命题 19.9 说 $p_k(\zeta)=e(\zeta)^2$，其中 $\zeta$ 是定向 $2k$ 维丛。对 $4$ 维丛，$k=2$，故 $p_2=e^2$ ✓。而 $p_1$ 是另一个不变量：$p_1=c_1^2-2c_2$（对复曲面），它与 $e=c_2$ 的关系是 $p_1=c_1^2-2e$，**不是** $e^2$ ✓。$\square$
**这条练习说明**：$p_k=e^2$ 只对「$k$ 等于丛的半维数」成立，不是对一切 $k$。

## 19.14【补充】答疑：五个常见问题

**问一：为什么 Euler 类用 Pfaffian，而陈类用 $\sigma_k$？** 因为实丛没有复结构，不能取「$k$ 阶行列式」；但定向实丛的曲率是**反对称**矩阵，而 Pfaffian 正是反对称矩阵的「典范多项式」（在 $SO$ 下不变）。**一句话：Pfaffian 是「实反对称矩阵的行列式平方根」，$\sigma_k$ 是「复矩阵的行列式」。** 两者在复化后由定理 B.6 联系：$\operatorname{Pf}(A_{\mathbb{R}})=(-\mathrm{i})^k\det A$。

**问二：为什么 $e(\xi)\ne0$ 就说明没有处处非零截面？** 因为 Euler 类是「第一个障碍」（19.8 节）。直观上：若有处处非零截面 $s$，则 $\xi$ 分裂出平凡线丛 $\mathbb{R}s$，而 $e(\mathbb{R}s)=0$，由乘性 $e(\xi)=0$。**反过来（$e=0$ ⇒ 有截面）需要障碍理论，本书未证。**

**问三：$e(TM)$ 与 $\chi(M)$ 是什么关系？** 对紧致可定向偶数维流形，$\int_Me(TM)=\chi(M)$（第 21 章）。对奇数维流形，两边都为零。**这是第 12 章 Poincaré–Hopf 定理的「曲率版本」**：零点指标和 $=\chi$，而零点指标和又等于 $\int e(TM)$。

**问四：定理 19.8 里的 $a^n$ 为什么是 $n$ 次方？** 因为 $\hat e$ 对直和乘性，而 $2n$ 维丛分裂成 $n$ 个 $2$ 平面丛；若每个 $2$ 平面丛的类都等于 $a\,e$，则直和的类是 $a^n e^n$ ✓。**这也解释了为什么 $a$ 由「$2$ 平面丛」一个情形就决定了。**

**问五：Euler 类能像陈类一样「用分裂原理」算吗？** 能：实分裂原理（定理 19.7）把定向丛拆成定向 $2$ 平面丛，而每个 $2$ 平面丛等价于复线丛，其 Euler 类就是 $c_1$。于是 $e(\zeta)=e(\gamma_1)\cdots e(\gamma_n)=c_1(L_1)\cdots c_1(L_n)$ ✓。**这正是定理 19.8 证明的实质。**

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

**这条链的每一段都是一个定理**：第 17 章的曲率定义、本章的 Pfaffian 构造、第 21 章的 Gauss–Bonnet–Chern、第 12 章的 Poincaré–Hopf。**本章负责的是中间那一段：从曲率到 Euler 类。**

> **【一句话】** Euler 类是「**定向实丛的最高示性类**」，它既是**曲率的积分**（可计算），又是**处处非零截面的障碍**（可判断），还是**陈类的实化**（可与第 18 章互推）。**三种身份，一个类。**

## 19.16【补充】Gauss–Bonnet 定理：本章与第 12 章的会合点

这一节超出原书范围，说明 Gauss–Bonnet 定理在本书的逻辑里处于什么位置，以及它的两条证明路线。

**（一）定理的内容。** 设 $S$ 是紧致定向曲面，带黎曼度量，高斯曲率 $\kappa$，则
$$
\frac{1}{2\pi}\int_S\kappa\,\mathrm{vol}=\chi(S).
$$
这是第 12 章例 12.18 用「Gauss 映射的度」证明过的公式。本章给它一个新的解读。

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
- **本章的路线**：用 Levi-Civita 联络算 $\operatorname{Pf}(F)$，得到 $\kappa\,\mathrm{vol}$；再用 Euler 类的积分 $=\chi$。**优点**：可以推广到任意偶数维（Gauss–Bonnet–Chern），而第 12 章的路线只适用于曲面（因为只有曲面的法向是一维、Gauss 映射才存在）。

> **【为什么】为什么「Euler 类的积分 $=\chi$」能推出 Gauss–Bonnet，而不是反过来？** 因为在本章的逻辑里，$e(TS)$ 的**定义**是曲率的 Pfaffian，而 $\int e=\chi$ 是**定理**（第 21 章）。所以「曲率积分 $=\chi$」是定理的推论，而不是定义。**这正是陈–Weil 理论的精神：把「几何量」定义为示性类的代表元，再用拓扑定理算它的积分。**

## 19.17【补充】Euler 类与相交数：$\int e$ 的几何意义

这一节超出原书范围，用「相交数」解释 $\int_Me(TM)$ 为什么等于 $\chi(M)$。这是 Thom 同构的直观版本。

**（一）零截面与一般截面。** 设 $\xi\to M$ 是定向实 $2k$ 维丛，$M$ 是紧致定向 $2k$ 维流形（故 $\xi$ 与 $TM$ 同秩）。零截面 $s_0:M\to E(\xi)$ 的像是一个 $2k$ 维子流形；一个**一般位置**的截面 $s:M\to E(\xi)$ 与 $s_0(M)$ 的交点是「$s$ 的零点」$Z=\{p:s(p)=0\}$（有限个）。**相交数**定义为
$$
\#(s_0,s)=\sum_{p\in Z}\operatorname{sign}\det\bigl(D_p s\bigr)
$$
（$D_ps:\xi_p\to\xi_p$ 是 $s$ 在零点的线性化，需先选一个局部平凡化；符号与平凡化无关，因为定向丛的标架变换行列式为正）。

**（二）相交数 $=\int e(\xi)$。** 这是 Thom 同构的核心结论（第 21 章）：**Euler 类就是零截面的 Poincaré 对偶**，故
$$
\int_Me(\xi)=\#(s_0,s)
$$
对一般位置的截面成立。

**（三）对 $TM$ 的特例。** 取 $\xi=TM$，则截面 $s$ 就是向量场 $X$，零点就是平衡点，而 $\operatorname{sign}\det(D_pX)=\iota(X;p)$（第 11 章引理 11.20：非退化零点的局部指标等于线性化行列式的符号）。于是
$$
\int_Me(TM)=\sum_{X(p)=0}\iota(X;p).
$$
**结合第 12 章的 Poincaré–Hopf 定理（右边 $=\chi(M)$），就得到 $\int_Me(TM)=\chi(M)$。** 

> **【为什么】这就是「Euler 类 $=$ 零点障碍」的定量版本。** 19.8 节说「$e\ne0$ ⇒ 没有处处非零截面」（定性）；本节说「$\int e$ $=$ 零点指标和」（定量）。**两者其实是同一件事的两面**：若 $X$ 处处非零，则零点是空集，指标和为零，故 $\int e=0$；反之若 $\int e\ne0$，任何 $X$ 都必须有零点。**「相交数」这个视角把「障碍」与「计数」统一起来了。**

> **【补充】与 Thom 类的关系。** 上面的论证用到了一个事实：「Euler 类是零截面的 Poincaré 对偶」。这正是第 21 章的 **Thom 类**：Thom 类 $\Phi\in H^{2k}(E(\xi),E_0(\xi))$ 限制到零截面上就是 $e(\xi)$，而「与零截面相交」对应于「用 $\Phi$ 积分」。**所以本节是第 21 章的一个「预告」**；严格的证明（Thom 同构的存在性）在第 21 章。

## 19.18【补充】一个完整的计算：$S^2$ 的 Euler 类与曲率

这一节超出原书范围，把 $S^2$ 的 Euler 类从头算一遍，作为本章的「总练习」。

**（一）联络。** 取 $S^2$ 的单位度量与定向。在正交标架 $e_1,e_2$（$e_1\wedge e_2=\mathrm{vol}$）下，Levi-Civita 联络的形式是
$$
A=\begin{pmatrix}0&A_{12}\\-A_{12}&0\end{pmatrix},\qquad A_{12}=a_1e_1+a_2e_2,
$$
其中 $\mathrm{d}e_1=a_1\mathrm{vol}$、$\mathrm{d}e_2=a_2\mathrm{vol}$（例 19.5）。曲率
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

**（二）三条等式把它们连起来。** 
- **第 12 章**：$\sum_{p\in Z}\iota(X;p)=\chi(M)$（Poincaré–Hopf）。
- **本章 + 第 21 章**：$\int_Me(TM)=\chi(M)$（Euler 类的积分）。
- **相交数（19.17 节）**：$\int_Me(TM)=\sum_{p\in Z}\iota(X;p)$（对一般位置的 $X$）。

三条合起来，就是**同一个整数 $\chi(M)$ 的三种算法**。**这不是巧合，而是「Euler 类是零截面的 Poincaré 对偶」这一事实的三种表述。**

**（三）翻译的方向。** 实际计算时，三条等式可以「反向」使用：
- 若你能算出 $\chi(M)$（例如由亏格或胞腔），你就知道**任何**向量场的零点指标和；
- 若你能找到一个处处非零的向量场，你就知道 $\chi(M)=0$；
- 若你能算出 $\int_Me(TM)$（例如用曲率），你就知道 $\chi(M)$，从而知道「平衡点必须怎么分布」。

> **【为什么】这条翻译链对相空间分析有什么用？** 它给了你三个独立的「检验」：
> 一、**数值上**求出所有平衡点、算 Jacobi 行列式符号，加起来应与 $\chi$ 相等——若不等，说明漏了平衡点（19.17 节的相交数观点保证这一点）。
> 二、**定性上**若 $\chi\ne0$，任何相流都必有平衡点——不需要解方程。
> 三、**几何上**若相空间带有复结构或度量，$\int e(TM)$ 可以用曲率算——不用找平衡点就能知道「平衡点的总指标」。
>
> **三者互相印证，这是拓扑方法在动力系统里最实用的地方。**

## 19.20【补充】不可定向情形：Stiefel–Whitney 类一瞥

这一节超出原书范围。本章的 Euler 类要求**定向**；若流形不可定向（例如 $\mathbb{RP}^2$、Klein 瓶），就没有 $e(TM)$。替代物是 **Stiefel–Whitney 类** $w_k(\xi)\in H^k(M;\mathbb{Z}/2)$。

**（一）定义方式（一句话）。** 把「Pfaffian」换成「行列式的模 $2$ 约化」：$w_k$ 可以由「一般位置的 $n-k+1$ 个截面的线性相关集」的模 $2$ 上同调类定义，也可以用「对称多项式的模 $2$ 版本」定义（附录 B 的 $\sigma_k$ 在 $\mathbb{Z}/2$ 上的像）。**关键性质**：$w_k(\xi\oplus\eta)=\sum_{i+j=k}w_i(\xi)w_j(\eta)$（模 $2$ 的 Whitney 公式）、$w_k(f^*\xi)=f^*w_k(\xi)$。

**（二）与 Euler 类的关系。** 对定向丛，$w_{2k}(\xi)$ 是 $e(\xi)$ 模 $2$ 的约化。特别地，$w_{2k}(TM)\ne0$ ⇒ 没有处处非零的 $2k$ 个「独立」向量场；而 $w_1(TM)=0$ ⇔ $M$ 可定向。**例如 $\mathbb{RP}^2$ 的 $w_1\ne0$（不可定向）、$w_2\ne0$（$=e$ 模 $2$，对应 $\chi=1$ 为奇数）。**

**（三）对你的目标。** 若相空间不可定向（例如某些约化系统），Euler 类失效，但 $w_n$ 仍然告诉你「平衡点的模 $2$ 计数」。**不过对绝大多数力学系统，相空间是可定向的（辛流形必可定向，第 16 章 16.12 节），所以本章的 Euler 类够用。**

## 19.21【补充】十道判断题（附答案）

这一节超出原书范围，用十道判断题查漏。

1. **判断**：Euler 类对任何实向量丛都有定义。**错**。只对**定向偶数维**丛有定义（Pfaffian 需要反对称矩阵与定向）。
2. **判断**：$e(\xi)$ 与度量、联络的选取无关。**对**。推论 19.3。
3. **判断**：$e(\xi_1\oplus\xi_2)=e(\xi_1)+e(\xi_2)$。**错**。是**乘性**：$e(\xi_1\oplus\xi_2)=e(\xi_1)e(\xi_2)$。
4. **判断**：对复 $k$ 维丛 $\zeta$，$e(\zeta_{\mathbb{R}})=c_k(\zeta)$。**对**。定理 19.6(i)。
5. **判断**：$e(\xi)\ne0$ 蕴含 $\xi$ 没有处处非零截面。**对**。19.8 节的障碍命题。
6. **判断**：$e(\xi)=0$ 蕴含 $\xi$ 平凡。**错**。反例：$TT^2$（Euler 类为零但不平凡）。
7. **判断**：对定向 $2k$ 维丛，$p_k(\zeta)=e(\zeta)^2$。**对**。命题 19.9。
8. **判断**：$\int_{S^2}e(TS^2)=2$。**对**。19.18 节。
9. **判断**：奇数维流形的 $e(TM)$ 一般不为零。**错**。奇数维丛按约定 $e=0$。
10. **判断**：$\int_Me(TM)=\chi(M)$ 对一切紧致流形成立。**错**。需 $M$ **紧致、可定向、偶数维**；奇数维时两边都为零（作为约定），但「积分」本身要在偶数维才有意义。

**评分**：8 题以上正确说明本章过关；6–7 题请重读 19.1、19.5、19.8 三节；5 题以下建议从 19.1 重来。

## 19.22【补充】接口总表与符号速查

这一节超出原书范围，作为本章的收尾工具页。

**（一）与其它各章的接口。**

| 章 | 给出的对象 | 与 Euler 类的关系 |
|---|---|---|
| 第 11 章 | 局部指标 $\iota(X;p)$、映射的度 | $\iota$ 是 $e(TM)$ 的「局部贡献」（19.17 节） |
| 第 12 章 | Poincaré–Hopf：$\sum\iota=\chi$ | 与 $\int e=\chi$ 是同一定理的两面 |
| 第 16 章 | 丛的运算、度量、直和分解 | $e$ 的乘性、正交补分解的基础 |
| 第 17 章 | 联络、曲率、比安基 | $e$ 由 $\operatorname{Pf}(F)$ 定义 |
| 第 18 章 | 陈类、陈特征、分裂原理 | $e(\zeta_{\mathbb{R}})=c_k(\zeta)$；$p_k=e^2$ |
| 第 21 章 | Thom 同构、Gauss–Bonnet–Chern | $\int e=\chi$；$e=$ 零截面的 Poincaré 对偶 |

**（二）符号速查。**
- $F^\nabla$：曲率（$2$ 形式，矩阵值）。
- $\operatorname{Pf}$：Pfaffian，满足 $\operatorname{Pf}(A)^2=\det A$、$\operatorname{Pf}(BAB^{\mathsf{t}})=\operatorname{Pf}(A)\det B$。
- $e(\xi)=[\operatorname{Pf}(-F^\nabla/2\pi)]$：Euler 类（定向实偶维丛）。
- $c_k(\xi)=[\sigma_k(\mathrm{i}F/2\pi)]$：陈类（复丛）。
- $p_k(\eta)=(-1)^kc_{2k}(\eta_{\mathbb{C}})$：Pontryagin 类（实丛）。
- $e(\zeta)=e(\zeta_{\mathbb{R}})$：复丛的 Euler 类（即其实化丛的）。
- 约定：$\dim\xi=2k$ 时 $e\in H^{2k}$；奇数维丛 $e=0$。

**（三）三条必须记住的等式。**
$$
e(\zeta_{\mathbb{R}})=c_k(\zeta),\qquad p_k(\zeta)=e(\zeta)^2,\qquad \int_Me(TM)=\chi(M).
$$
前两条是本章与第 18 章的关系，第三条是本章与第 12、21 章的关系。**三条合起来，就是全书后半的「骨架」。**

> **【为什么】为什么把这三条单独列出来？** 因为它们各自回答一个不同的问题：
> - 第一条：**复丛的示性类如何变成实丛的**（几何：复化/实化）；
> - 第二条：**Euler 类与 Pontryagin 类如何互推**（代数：Pfaffian 与行列式）；
> - 第三条：**曲率积分如何变成拓扑不变量**（分析 $\to$ 拓扑）。
>
> **若你在考试或研究中卡住，先问自己「我要用的是哪一条」，再去查对应的公式，比死记整章更有效。**

## 19.23【补充】把 Euler 类用到相空间：四条可以直接用的判据

这一节超出原书范围，是本章与你的目标（相空间拓扑）之间最短的一条路。四条判据都由本章的定理直接推出，不需要新的理论。

**判据一：$\chi\ne0$ ⇒ 必有平衡点。** 设相空间 $M$ 是紧致可定向的偶数维流形，相流是 $X\in\Omega^0(TM)$。若 $X$ 处处非零，则由 19.8 节，$e(TM)=0$，从而 $\int e(TM)=0$，而由第 21 章 $\int e(TM)=\chi(M)$，故 $\chi(M)=0$。**逆否：$\chi(M)\ne0$ ⇒ 任何 $X$ 都有零点。** 这是第 12 章定理 12.1 的另一种说法，但这里的论证只用「Euler 类是障碍」，不需要数零点指标。

**判据二：$\chi=0$ 时可以有「无平衡点」的相流。** 反之，若 $\chi(M)=0$，则 $e(TM)$ 的积分为零，**障碍消失**——但注意：$e(TM)=0$ 是「存在处处非零截面」的**必要**条件，不是充分条件（充分性需要障碍理论）。**实际做法**：直接构造一个处处非零的向量场（例如环面上的平移场），比引用定理更快。

**判据三：平衡点的指标和 $=\chi$，且分布受限。** 若 $X$ 只有孤立零点，则 $\sum_p\iota(X;p)=\int_Me(TM)=\chi(M)$。**这条判据的实用形式**：在二维情形，$\iota=+1$（源、汇、中心）与 $\iota=-1$（鞍），故
$$
N_{+}-N_{-}=\chi(M),\qquad N_{\pm}=\#\{p:\ \operatorname{sign}\det(D_pX)=\pm1\}.
$$
例如 $S^2$ 上「源+汇」比「鞍」多 $2$ 个；环面上正负相等。**这是纯拓扑的计数定律，与方程的具体系数无关。**

**判据四：复相空间时 $e=c_n$，可用曲率算。** 若 $M$ 是复 $n$ 维流形（或带复结构的辛流形），则由定理 19.6，$e(TM)=c_n(TM)$，故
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
> 4. **能不能用曲率算 $\chi$？** 若相空间有自然的度量或复结构，用 $\int c_n$ 或 $\int\kappa\,\mathrm{vol}$ 独立算一次，与 1–3 对照。
>
> **这四步不需要高深的理论，只需要本章与第 12 章的几条等式。** 它们是「拓扑约束动力学」最朴素、也最可靠的工具。

## 19.24【补充】结语：Euler 类的三种面孔

写到最后，用三句话概括 Euler 类，作为本章的收尾。

**面孔一：它是曲率。** $e(\xi)=[\operatorname{Pf}(-F^\nabla/2\pi)]$。这让你能**计算**：给定度量与联络，写出曲率矩阵，取 Pfaffian，在闭链上积分。本章 19.18 节对 $S^2$ 的计算就是这个面孔的实例。

**面孔二：它是障碍。** $e(\xi)\ne0$ ⇒ 没有处处非零截面。这让你能**判断**：不需要任何计算，只看一个上同调类是否为零，就知道「能不能把场梳平」。毛球定理就是这个面孔的实例。

**面孔三：它是实化的最高陈类。** $e(\zeta_{\mathbb{R}})=c_k(\zeta)$。这让你能**翻译**：把复丛的结果搬到实丛，把 Euler 类与陈类、Pontryagin 类互相转换。命题 19.9（$p_k=e^2$）就是这个面孔的实例。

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
  2. 正交标架下联络形式反对称，曲率反对称；Pfaffian 在 $SO_{2k}$ 下不变（$O_{2k}$ 下变号）——**所以需要定向**。
  3. 与度量、联络无关（$M\times\mathbb{R}$ 上的同伦 + 单位分解拼接）。
  4. $e(\zeta_{\mathbb{R}})=c_k(\zeta)$（复丛的最高陈类 $=$ 实化的 Euler 类）。
  5. $e(\xi_1\oplus\xi_2)=e(\xi_1)e(\xi_2)$，$e(f^*\xi)=f^*e(\xi)$。
  6. $p_k(\zeta)=e(\zeta)^2$（定向 $2k$ 维丛）。
  7. 障碍：$e(\xi)\ne0$ ⇒ 无处处非零截面。对 $TM$：$\int e(TM)=\chi(M)$（第 21 章）。
  8. $e(TS^2)$ 的积分为 $2$；$e(T\mathbb{CP}^n)$ 的积分为 $n+1$；奇数维丛 $e=0$。

- **一句话总览**：本章只做了一件事：**把「行列式的平方根」作用在反对称曲率上**。Pfaffian 给出 $2k$ 形式，比安基保证它闭，同伦保证它与联络无关，于是得到一个只依赖丛的类。而「Pfaffian 只在定向标架下不变」这一条，就是 Euler 类需要定向的全部原因。

- **本章五个常见坑（自检清单）**：
  1. 忘记 Euler 类需要定向（Pfaffian 在 $O_{2k}$ 下变号）。
  2. 把 $e(\zeta_{\mathbb{R}})=c_k(\zeta)$ 的方向写反（应是先复丛、后实化）。
  3. 以为奇数维丛的 $e$ 「不存在」（按约定为零，且这个约定在直和公式中必须使用）。
  4. 以为 $e=0$ ⇒ 丛平凡（反例：$TT^2$）。
  5. 忘记 $p_k=e^2$ 只对「半维数」成立（$p_1\ne e^2$ 对 4 维丛）。

- **本章的地位**：在全书里，本章是「曲率 $\to$ 拓扑」主线的第二站，也是「第 12 章（零点）—第 18 章（陈类）—第 19 章（Euler 类）—第 21 章（Thom 同构）」这条链上的关键一环。它把 Pfaffian 这个纯代数的对象变成了一个拓扑类，并用它同时解释了「障碍」与「计数」两种现象。**若你只记住本章的一个公式，请记住 $e(\xi)=[\operatorname{Pf}(-F^\nabla/2\pi)]$；若你只记住一个结论，请记住 $\int_Me(TM)=\chi(M)$。**

- **一句话总览**：本章的骨架是三句话：**「用 Pfaffian 把反对称曲率变成一个数」（定义）；「它在定向标架下不变，故定义了一个整体形式」（良定义）；「它闭、且与联络无关，故是一个拓扑类」（引理与推论）**。剩下的内容都是这三句话的推论与例子。**记住这三句，本章就没有难点了。**

- **本章的一句提醒**：Euler 类的记号 $e$ 与自然常数无关，也与「Euler 数 $e=2.718\ldots$」无关；它只是 Euler（欧拉）的名字。读的时候若被 $e$ 混淆，可把它读作「欧拉类」。

- **与你的目标的接口**：把本章的四条判据（19.23 节）与第 12 章的 Poincaré–Hopf 定理并排放在一起，就得到一张「相空间平衡点」的完整判据表：$\chi\ne0$ ⇒ 必有平衡点；$\chi=0$ ⇒ 可能有、也可能没有；平衡点的指标和 $=\chi$；若相空间有复结构，$\chi$ 可用曲率积分独立算出。**四句话，覆盖了「相空间里平衡点存在吗、有多少、怎么分布」这三个问题的定性部分。**

- **与下一章的接口**：第 20 章证明实分裂原理（定理 19.7）与复分裂原理（定理 18.10），使本章与第 18 章的所有计算合法化。第 21 章证明 $\int_Me(TM)=\chi(M)$ 与 Thom 同构，把本章的 $e(TM)$ 与第 12 章的零点指标和焊在一起。**到那时，全书的主线就完整了：联络 $\to$ 曲率 $\to$ 示性类 $\to$ Euler 示性数。** 而本章的 $e(TS^2)=2$、$e(T\mathbb{CP}^n)=n+1$、$\int e=\chi$ 这三个具体结论，将是你在第 21 章里反复遇到的「检验点」。
