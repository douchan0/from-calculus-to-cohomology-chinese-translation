# 第 3 章 de Rham 上同调（de Rham Cohomology）

> **【导读】** 第 1 章给了你三台算子 $\operatorname{grad},\operatorname{rot},\operatorname{div}$，两个恒等式 $\operatorname{rot}\circ\operatorname{grad}=0$、$\operatorname{div}\circ\operatorname{rot}=0$，以及两个看起来很神奇的积分构造（定理 1.4 的 $F$、定理 1.6 的 $G$）。本章要把这一整套东西**收进一台机器**，这台机器只有两个零件：形式空间 $\Omega^p(U)$ 和外微分 $\mathrm{d}$。全章做四件事。第一，定义 $p$ 形式与 $\mathrm{d}$，并证明 $\mathrm{d}^2=0$（定义 3.1、3.2，引理 3.5）。第二，证明 $\mathrm{d}$ 被三条公理**唯一**确定（定理 3.7）——这一条看着抽象，实际上是「$\mathrm{d}$ 与坐标无关」的保证，第 9 章把它搬上流形全靠它。第三，定义上同调群 $H^p(U)=\operatorname{Ker}\mathrm{d}/\operatorname{Im}\mathrm{d}$，并证明 $U\mapsto H^p(U)$ 是**反变函子**（定义 3.8、3.10，定理 3.12）。第四，造出**同伦算子** $S_p$ 满足 $\mathrm{d}S_p+S_{p+1}\mathrm{d}=\mathrm{id}$，一举证明**庞加莱引理**：星形开集上 $H^p=0\ (p>0)$（定理 3.15）。读完本章你应当能够：一、对任意写出的形式独立算出 $\mathrm{d}\omega$；二、说清 $\mathrm{d}$ 在 $p=0,1,2$ 上分别**就是** $\operatorname{grad},\operatorname{rot},\operatorname{div}$，并与第 1 章 1.6 节末的字典表逐行对上；三、不看书复现 $S_p$ 的构造与 $\mathrm{d}S_p+S_{p+1}\mathrm{d}=\mathrm{id}$ 的推导；四、把定理 1.4 的 $F$、定理 1.6 的 $G$ 认成 $S_1,S_2$ 的两个特例。预备知识：第 2 章全部（尤其是外积定义 2.5、反交换引理 2.8、行列式引理 2.13、反变函子性式 (4)），加上第 1 章的商空间语言。**不需要**任何拓扑学或同调代数。
>
> 本译本的小节标题（3.1、3.2……）由译者添加，只为便于导航，与原文页码没有对应关系；原书编号（定义 3.1、定理 3.7、式 (1) 等）一律保留，方便对照英文原书。公式以页面图片核对；凡原文有笔误，译文按正确数学内容给出，并在紧邻处加【译注】说明。
>
> **本章在全书中的位置**：这是全书的**发动机**。第 4 章把本章的「$\operatorname{Ker}/\operatorname{Im}$」抽象成链复形语言，第 5 章用它造出迈耶–菲托里斯序列（真正能算的工具），第 6 章证明同伦不变性，第 7 章拿它去证布劳威尔不动点定理，第 9–10 章把它搬上流形并积分。所以本章的每一个构造，后面都会以「定理」的身份再次出现；现在的任务是把它们**一次做对**。

## 3.1 微分形式：把 $\mathrm{Alt}^p(\mathbb{R}^n)$ 挂到每一点上

本章始终约定：$U$ 是 $\mathbb{R}^n$ 中的**开集**，$e_1,\ldots,e_n$ 是标准基，$\epsilon_1,\ldots,\epsilon_n$ 是 $\mathrm{Alt}^1(\mathbb{R}^n)$ 中与它**对偶**的基，即
$$
\epsilon_i(e_j)=\delta_{ij}=\begin{cases}1,&i=j,\\ 0,&i\neq j.\end{cases}
$$
（这是第 2 章 2.17 节的记号；$\epsilon_i$ 就是「取第 $i$ 个坐标」这个线性函数。）

**定义 3.1**（微分形式）　$U$ 上的一个**微分 $p$ 形式**（differential $p$-form）是一个光滑映射
$$
\omega:U\longrightarrow \mathrm{Alt}^p(\mathbb{R}^n).
$$
全体这样的映射构成的向量空间记作 $\Omega^p(U)$。

若 $p=0$，则 $\mathrm{Alt}^0(\mathbb{R}^n)=\mathbb{R}$，而 $\Omega^0(U)$ 就是 $U$ 上全体光滑实值函数构成的空间，即 $\Omega^0(U)=C^\infty(U,\mathbb{R})$。

光滑映射 $\omega:U\to\mathrm{Alt}^p(\mathbb{R}^n)$ 的通常导数记作 $D\omega$，它在 $x$ 处的值记作 $D_x\omega$。这是线性映射
$$
D_x\omega:\mathbb{R}^n\longrightarrow \mathrm{Alt}^p(\mathbb{R}^n),
$$
由
$$
(D_x\omega)(e_i)=\left.\frac{\mathrm{d}}{\mathrm{d}t}\,\omega(x+te_i)\right|_{t=0}=\frac{\partial\omega}{\partial x_i}(x)
$$
确定。

在 $\mathrm{Alt}^p(\mathbb{R}^n)$ 中我们有一组基 $\epsilon_I=\epsilon_{i_1}\wedge\cdots\wedge\epsilon_{i_p}$，其中 $I=(i_1,\ldots,i_p)$ 跑遍所有满足 $1\le i_1<i_2<\cdots<i_p\le n$ 的下标组。于是每个 $\omega\in\Omega^p(U)$ 都可以写成
$$
\omega(x)=\sum_I \omega_I(x)\,\epsilon_I,
$$
其中 $\omega_I(x)$ 是 $x\in U$ 的光滑实值函数。微分 $D_x\omega$ 是线性映射
$$
D_x\omega(e_j)=\sum_I\frac{\partial\omega_I}{\partial x_j}(x)\,\epsilon_I,\qquad j=1,\ldots,n. \qquad (1)
$$
映射 $x\mapsto D_x\omega$ 是从 $U$ 到「$\mathbb{R}^n\to\mathrm{Alt}^p(\mathbb{R}^n)$ 的线性映射」这个向量空间的光滑映射。

> **【译注】** 原文定义 3.1 把值域印成了 $\mathrm{Alt}^1(\mathbb{R}^n)$，下一句又写「若 $p=0$ 则 $\mathrm{Alt}^1(\mathbb{R}^n)=\mathbb{R}$」，两处都是**笔误**，正确的上标是 $p$：$p$ 形式取值为**交替 $p$ 线性型**，$0$ 形式取值为实数。依据：同一段下文写「在 $\mathrm{Alt}^p(\mathbb{R}^n)$ 中有基 $\epsilon_{i_1}\wedge\cdots\wedge\epsilon_{i_p}$」，且定义 3.2 的外微分把 $\Omega^p$ 送到 $\Omega^{p+1}$，若值域真是 $\mathrm{Alt}^1$ 则一切后续都无法成立。另外原文把 $\omega$ 印成了 $w$，译文统一为 $\omega$。

> **【直观】** 一个 $p$ 形式就是「在每一点 $x$ 给出一台仪器 $\omega(x)$，这台仪器吃掉 $p$ 个向量、吐出一个数」。而且这台仪器在每一点都满足：**两个槽位塞进同一个向量，读数就是零**（交替性，定义 2.1）。$p=1$ 时它是「每点一个线性泛函」，也就是最熟悉的「向量场/功形式」；$p=0$ 时它没有槽位可吃，只能吐出一个数，所以就是一个函数；$p=n$ 时它是「每点一个体积测量仪」，只剩一个自由度。整个第 2 章研究的 $\mathrm{Alt}^p(\mathbb{R}^n)$，现在被「粘贴」到 $U$ 的每一点上，并且粘贴方式要求光滑——这就是 $\Omega^p(U)$ 的全部内容。
>
> 一个具体图像：$p=2$、$n=3$ 时，$\omega(x)$ 是「投影到某个法向上的有向面积仪」。$\omega(x)(\xi,\eta)$ 读出的就是「由 $\xi,\eta$ 张成的平行四边形在法向上的有向面积」。它在每一点的法向与「放大率」可以不同，而且随点光滑变化——这正是「通量密度」的数学化。

> **【为什么】为什么要「逐点定义 + 光滑」，而不是直接写 $\sum f_I\,\mathrm{d}x_I$？** 三个理由。
> 一、**这是唯一能让「交替性」逐点起作用的写法。** 若只说「$\omega$ 是 $U$ 上某个形式表达式」，你就无法回答「$\omega$ 在 $x$ 点吃 $(1,0)$ 得多少」，因为表达式里的 $f_I$ 要代 $x$ 才知道。把 $\omega$ 定义成映射 $U\to\mathrm{Alt}^p(\mathbb{R}^n)$，等于把「每点一台仪器」写进定义，交替性便自动是逐点的（在第 2 章已证）。
> 二、**光滑性是为了能求导。** 定义 3.2 需要 $D_x\omega$，而 $D_x\omega$ 存在且连续，恰好就是 $\omega$ 作为「向量值函数」的 $C^1$ 性。注意这里求导**只对 $x$ 求**，不对 $p$ 个槽位求——槽位是形式自己的变量，与微分几何的「切向量」无关。
> 三、**这样定义的值域有现成的线性结构。** $\mathrm{Alt}^p(\mathbb{R}^n)$ 是有限维向量空间，于是 $D_x\omega$ 作为「到向量空间的导数」是标准的（Fréchet 导数），不需要任何新概念。
>
> 换成别的定义会坏在哪里？若把 $p$ 形式定义成「$\Omega^p(U)$ 是 $\{\mathrm{d}x_I\}$ 生成的自由 $C^\infty(U)$-模」，你就丢掉了「$\mathrm{d}x_I$ 是线性映射」这一半信息，第 5 章算 $H^p$ 时无法逐点做线性代数。**逐点定义是「能算」的保证。**

> **【推导】式 (1) 与「$D_x\omega$ 就是逐项求偏导」是同一件事，把这一步写开。** 设 $\omega=\sum_I\omega_I\epsilon_I$。由于 $\epsilon_I$ 是**常**向量（不随 $x$ 变），
> $$
> \begin{aligned}
> \frac{\mathrm{d}}{\mathrm{d}t}\Big|_{t=0}\omega(x+te_j)
> &=\frac{\mathrm{d}}{\mathrm{d}t}\Big|_{t=0}\sum_I\omega_I(x+te_j)\epsilon_I\\
> &=\sum_I\frac{\partial\omega_I}{\partial x_j}(x)\epsilon_I .
> \end{aligned}
> $$
> 这里「求导与有限求和交换」是合法的，因为求和只有 $\binom{n}{p}$ 项（有限）。又 $(D_x\omega)(e_j)$ 按定义就是上式左端，故式 (1) 成立。再对一般的 $\zeta=\sum_j\zeta_j e_j$，由 $D_x\omega$ 的**线性**（它是 $\mathbb{R}^n$ 上的线性映射）得
> $$
> (D_x\omega)(\zeta)=\sum_j\zeta_j(D_x\omega)(e_j)=\sum_j\zeta_j\sum_I\frac{\partial\omega_I}{\partial x_j}(x)\epsilon_I .
> $$
> 请特别注意 $D_x\omega$ 与「$p$ 形式的外微分 $\mathrm{d}_x\omega$」**不是**一个东西：前者是「一次吃掉 1 个向量、吐出 1 个 $p$ 形式」，后者是「一次吃掉 $p+1$ 个向量、吐出 1 个数」。定义 3.2 就是用前者去造后者。

> **【例子】把 $n=2$ 的三种情形摊开看。** 取 $U\subseteq\mathbb{R}^2$。
> - $p=0$：$\omega=f$ 是光滑函数。$\Omega^0(U)=C^\infty(U,\mathbb{R})$。
> - $p=1$：$\omega=\omega_1\epsilon_1+\omega_2\epsilon_2$，而在每点 $\omega(x)(\xi)=\omega_1(x)\xi_1+\omega_2(x)\xi_2$。这就是「功形式」：向量 $\xi$ 走一步，读数就是功。
> - $p=2$：$\mathrm{Alt}^2(\mathbb{R}^2)$ 是一维的，基是 $\epsilon_1\wedge\epsilon_2$，而
>   $$
>   (\epsilon_1\wedge\epsilon_2)(\xi,\eta)=\xi_1\eta_2-\xi_2\eta_1=\det\begin{pmatrix}\xi_1&\eta_1\\ \xi_2&\eta_2\end{pmatrix},
>   $$
>   即「有向面积」。所以 $\omega=h\,\epsilon_1\wedge\epsilon_2$ 就是「每点一个面积放大率 $h(x)$」。
> - 若 $p>2=\dim\mathbb{R}^2$：由第 2 章「$k>\dim V\Rightarrow\mathrm{Alt}^k(V)=0$」，$\Omega^p(U)=0$。**这一点在算上同调时极其重要**：二维区域只有 $H^0,H^1,H^2$ 可能非零，$H^3$ 往后一律为零。

> **【易错点】** 三点。
> - **$\mathrm{d}x_i$ 有两个身份，别混。** 一方面它是「取第 $i$ 个坐标」这个常值 $1$ 形式 $\epsilon_i$；另一方面它是坐标函数 $x_i$ 的外微分 $\mathrm{d}x_i$。例 3.3 会证明二者**相等**，所以记号不冲突——但在证完之前，请把它们当两个东西，否则「$\mathrm{d}(\mathrm{d}x_i)=0$」这句话就变成循环论证。
> - **$\Omega^p(U)$ 的元素是映射，不是表达式。** $\omega=\sum\omega_I\epsilon_I$ 只是同一个映射在某组基下的写法；换基（比如换坐标）后 $\omega_I$ 会变，但 $\omega$ 不变。这正是定理 3.7 要保证的。
> - **「光滑」不是多余的。** 若 $\omega$ 只连续，定义 3.2 里的 $D_x\omega$ 就不存在，整个理论崩掉。第 1 章一上来就限制在 $C^\infty$ 也是同一个原因（见 01 章定理 1.4 的【推导】）。

> **【与后文】** 第 9 章把「$U\subseteq\mathbb{R}^n$」换成「流形 $M$」，把 $\epsilon_I$ 换成局部坐标下的 $\mathrm{d}x_I$，定义 3.1 逐字照搬；第 16 章还会把 $\Omega^p$ 推广成「向量丛取值的微分形式」。现在这个「逐点一台仪器」的图像，那时仍然是唯一正确的读法。

> **【补充】超出原书范围：为什么别的书把 $p$ 形式写成「$\Lambda^pT^*U$ 的截面」。** 第 2 章定理 2.15 说 $\mathrm{Alt}^p(\mathbb{R}^n)$ 的维数是 $\binom{n}{p}$，与 $\Lambda^p(\mathbb{R}^n)$ 相同；事实上二者有**典范同构**
> $$
> \Lambda^p(\mathbb{R}^n)\longrightarrow\mathrm{Alt}^p(\mathbb{R}^n),\qquad
> \xi_1\wedge\cdots\wedge\xi_p\longmapsto\Bigl[(\eta_1,\ldots,\eta_p)\mapsto\det\bigl(\eta_i(\xi_j)\bigr)\Bigr].
> $$
> （右边正是「用 $\eta$ 去测平行多面体」的交替 $p$ 线性型；由引理 2.13 它是良定义的同构。）因此「$U$ 上的 $p$ 形式」也可以读成「$U$ 上 $\Lambda^p(\mathbb{R}^n)$-值的 $C^\infty$ 映射」。到了第 9、15 章，$\mathbb{R}^n$ 换成逐点变化的切空间，「值域随点变」这件事就必须用**丛**来说，于是 $p$ 形式 $=$ 余切丛的 $p$ 次外幂的**截面**：
> $$
> \Omega^p(U)=\Gamma\bigl(\Lambda^pT^*U\bigr).
> $$
> **三种说法（逐点交替型 / $\Lambda^p$ 值映射 / 截面）是同一个东西**，本书只用第一种，因为它最不需要预备知识；但你在别的书上看到的第二种、第三种要认得出。

## 3.2 外微分 $\mathrm{d}$：定义 3.2 与 $\mathrm{d}^2=0$

**定义 3.2**（外微分）　**外微分**（exterior differential）$\mathrm{d}:\Omega^p(U)\to\Omega^{p+1}(U)$ 是如下线性算子：
$$
\mathrm{d}_x\omega(\xi_1,\ldots,\xi_{p+1})=\sum_{l=1}^{p+1}(-1)^{l-1}D_x\omega(\xi_l)\bigl(\xi_1,\ldots,\hat{\xi}_l,\ldots,\xi_{p+1}\bigr),
$$
其中
$$
(\xi_1,\ldots,\hat{\xi}_l,\ldots,\xi_{p+1}):=(\xi_1,\ldots,\xi_{l-1},\xi_{l+1},\ldots,\xi_{p+1}),
$$
即「划掉第 $l$ 个」。

由引理 2.7 可知 $\mathrm{d}_x\omega\in\mathrm{Alt}^{p+1}(\mathbb{R}^n)$。事实上，若 $\xi_i=\xi_{i+1}$，则
$$
\begin{aligned}
&\sum_{l=1}^{p+1}(-1)^{l-1}D_x\omega(\xi_l)(\xi_1,\ldots,\hat{\xi}_l,\ldots,\xi_{p+1})\\
={}&(-1)^{i-1}D_x\omega(\xi_i)(\xi_1,\ldots,\hat{\xi}_i,\ldots,\xi_{p+1})
+(-1)^{i}D_x\omega(\xi_{i+1})(\xi_1,\ldots,\hat{\xi}_{i+1},\ldots,\xi_{p+1}),
\end{aligned}
$$
因为 $(\xi_1,\ldots,\hat{\xi}_i,\ldots,\xi_{p+1})=(\xi_1,\ldots,\hat{\xi}_{i+1},\ldots,\xi_{p+1})$。

> **【为什么】这个公式是从哪儿冒出来的？** 这是全章最值得追问的一行。三个层次的回答，从「机制」到「动机」。
>
> **第一层（机制）：它是「让 $\mathrm{d}(f\epsilon_I)=\mathrm{d}f\wedge\epsilon_I$ 成立」的唯一写法。** 引理 3.4 会证明：若 $\omega=f\epsilon_I$（函数乘常形式），则 $\mathrm{d}\omega=\mathrm{d}f\wedge\epsilon_I$。现在把第 2 章的洗牌公式（定义 2.5）用在 $p=1$ 的情形：对 $\mathrm{d}f\in\mathrm{Alt}^1$ 与 $\epsilon_I\in\mathrm{Alt}^p$，
> $$
> (\mathrm{d}f\wedge\epsilon_I)(\xi_1,\ldots,\xi_{p+1})=\sum_{l=1}^{p+1}(-1)^{l-1}\mathrm{d}f(\xi_l)\,\epsilon_I(\xi_1,\ldots,\hat{\xi}_l,\ldots,\xi_{p+1}).
> $$
> （为什么符号是 $(-1)^{l-1}$：$(1,p)$ 洗牌置换 $\sigma=(l,1,\ldots,\hat{l},\ldots,p+1)$ 把 $l$ 挪到最前面，需要跨过 $l-1$ 个位置，$\operatorname{sign}(\sigma)=(-1)^{l-1}$，见第 2 章 2.5 节。）把 $\mathrm{d}f(\xi_l)$ 换成更一般的 $D_x\omega(\xi_l)$，就得到定义 3.2 的右端。**所以定义 3.2 逐字就是「用 $D_x\omega$ 代替 $\mathrm{d}f$ 的洗牌展开」。**
>
> **第二层（动机）：它把「求导」这件 1 维的事，抬成「吃 $p+1$ 个向量」这件事。** $D_x\omega$ 只能吃一个向量；要吃 $p+1$ 个，唯一的办法是**轮流**让 $D_x\omega$ 吃其中一个，剩下 $p$ 个交给 $\omega(x)$ 自己的槽位。轮流就要有符号，否则重复计算且不交替；符号取 $(-1)^{l-1}$ 恰好使得「$\xi_i=\xi_{i+1}$ 时首尾相消」。
>
> **第三层（结构）：它是「边界算子」的对偶。** 后文（第 10 章的斯托克斯定理）会说
> $$
> \int_{\partial c}\omega=\int_c \mathrm{d}\omega ,
> $$
> 即 $\mathrm{d}$ 与「取边界」$\partial$ 对偶。而「取边界」在单纯形上就是把「第 $l$ 个顶点拿掉」，符号 $(-1)^{l-1}$ 正是单纯形定向的符号。所以定义 3.2 里那个 $(-1)^{l-1}$ 不是技巧，而是**边界的定向**提前出现在这里。这一点现在只需记住，第 10 章会兑现。

> **【直观】** $\mathrm{d}\omega$ 在 $(p+1)$ 个向量上的读数，等于「$\omega$ 沿这 $p+1$ 个方向的一阶变化率的交替化和」。$p=0$ 时它退化为普通的导数：$\mathrm{d}f(\xi)=D_xf(\xi)$，就是方向导数。$p=n-1$ 时它退化为散度（3.3 节会看到）。中间情形没有初等类比，但可以这样想：**$\mathrm{d}$ 是「把 $\omega$ 的变化率打包成一个高一阶的仪器」**，打包方式由「轮流吃一个向量」决定。

> **【推导】「$\mathrm{d}_x\omega$ 是交替的」这一步必须写全（原文只写了相邻情形的一半）。** 设 $\xi_i=\xi_{i+1}$。把和式按 $l$ 分成三类。
>
> （甲）$l\notin\{i,i+1\}$：此时 $(\xi_1,\ldots,\hat{\xi}_l,\ldots,\xi_{p+1})$ 这 $p$ 个向量里**同时**含 $\xi_i$ 与 $\xi_{i+1}$（它们分别位于被划掉的第 $l$ 个之外的两个位置），而 $\xi_i=\xi_{i+1}$，所以这 $p$ 个向量中有两个相同。但 $D_x\omega(\xi_l)\in\mathrm{Alt}^p(\mathbb{R}^n)$ 是交替的，于是
> $$
> D_x\omega(\xi_l)(\xi_1,\ldots,\hat{\xi}_l,\ldots,\xi_{p+1})=0 .
> $$
> **这一类整类为零，一个都不用算。**（这正是作者只写两项的原因。）
>
> （乙）$l=i$ 与 $l=i+1$：这两项的「剩余 $p$ 个向量」是
> $$
> (\xi_1,\ldots,\xi_{i-1},\xi_{i+1},\xi_{i+2},\ldots,\xi_{p+1})
> \quad\text{and}\quad
> (\xi_1,\ldots,\xi_{i-1},\xi_i,\xi_{i+2},\ldots,\xi_{p+1}),
> $$
> 由于 $\xi_i=\xi_{i+1}$，两串**逐项相等**；又 $D_x\omega(\xi_i)=D_x\omega(\xi_{i+1})$（同一个线性映射作用在同一个向量上）。故两项之和为
> $$
> \bigl[(-1)^{i-1}+(-1)^{i}\bigr]D_x\omega(\xi_i)(\cdots)=0 .
> $$
>
> 三类合计为零，故 $\mathrm{d}_x\omega$ 在每对相邻相等输入上为零，由引理 2.7 它是交替的。$\square$
>
> 顺带说明：这个论证**只用到 $\mathrm{Alt}^p$ 的交替性**，没有用到 $\omega$ 的光滑性；光滑性只在「$D_x\omega$ 存在」处用到。

### 例 3.3：$\mathrm{d}x_i=\epsilon_i$，以及 $\mathrm{d}f=\sum\partial_i f\,\mathrm{d}x_i$

**例 3.3**　设 $x_i:U\to\mathbb{R}$ 是第 $i$ 个投影（坐标函数）。则 $\mathrm{d}x_i\in\Omega^1(U)$ 是常值映射 $\mathrm{d}x_i:x\mapsto\epsilon_i$。这由式 (1) 得到。一般地，对 $f\in\Omega^0(U)$，式 (1) 给出
$$
\mathrm{d}_xf(\zeta)=\frac{\partial f}{\partial x_1}\zeta_1+\cdots+\frac{\partial f}{\partial x_n}\zeta_n \qquad (2)
$$
其中 $(\zeta_1,\ldots,\zeta_n)=\zeta$。换言之，
$$
\mathrm{d}f=\sum_{i=1}^{n}\frac{\partial f}{\partial x_i}\,\mathrm{d}x_i .
$$

> **【推导】把 $p=0$ 代进定义 3.2，一行一行算。** $p=0$ 时 $p+1=1$，和式只有 $l=1$ 一项，$(-1)^{0}=1$，而被划掉第 $1$ 个之后剩下的是**空组**，$\mathrm{Alt}^0$ 在空组上的取值规定为 $1$（第 2 章约定 $\mathrm{Alt}^0=\mathbb{R}$，常数就是它自己）。于是
> $$
> \mathrm{d}_xf(\zeta)=D_xf(\zeta)\cdot 1=D_xf(\zeta).
> $$
> 而 $D_xf:\mathbb{R}^n\to\mathbb{R}$ 是 $f$ 的导数，其矩阵就是梯度行向量 $(\partial_1f,\ldots,\partial_nf)$，故 $D_xf(\zeta)=\sum_i\partial_if(x)\zeta_i$，即 (2)。
>
> 再取 $f=x_i$：$\partial_jx_i=\delta_{ij}$，故 $D_xx_i(\zeta)=\zeta_i=\epsilon_i(\zeta)$。于是 $\mathrm{d}x_i$ 作为 $\Omega^1(U)$ 的元素，在每点 $x$ 都等于常向量 $\epsilon_i$，即「常值映射 $x\mapsto\epsilon_i$」。**这就是「$\mathrm{d}x_i=\epsilon_i$」的全部内容**：左边是坐标函数的外微分，右边是「取第 $i$ 个坐标」这个线性泛函，二者是同一个东西。
>
> 最后把 (2) 写成形式语言：$\zeta\mapsto\sum_i\partial_if(x)\zeta_i$ 就是 $\sum_i\partial_if(x)\epsilon_i$ 在 $\zeta$ 上的取值，而 $\epsilon_i=\mathrm{d}x_i$，故 $\mathrm{d}f=\sum_i\partial_if\,\mathrm{d}x_i$。$\square$

> **【例子】$n=2$ 的两个手算。**
> - $f(x_1,x_2)=x_1^2x_2$：$\mathrm{d}f=2x_1x_2\,\mathrm{d}x_1+x_1^2\,\mathrm{d}x_2$。
> - $f(x_1,x_2)=\arctan(x_2/x_1)$（在 $x_1>0$ 上）：$\mathrm{d}f=\dfrac{-x_2\,\mathrm{d}x_1+x_1\,\mathrm{d}x_2}{x_1^2+x_2^2}$。这正是第 1 章例 1.2 的那个 $1$ 形式！也就是说，例 1.2 的「闭而不恰当」在形式语言里读作：$f=\theta$（极角）在割开的平面上存在，$\mathrm{d}\theta$ 就是那个形式；但 $\theta$ 不能整体定义在 $\mathbb{R}^2\setminus\{0\}$ 上，所以那个形式**不是某个整体函数的外微分**。

> **【易错点】** $\mathrm{d}f=\sum\partial_if\,\mathrm{d}x_i$ 里的 $\mathrm{d}x_i$ 必须理解成**基**（常 $1$ 形式），不是「无穷小量」。所以 $\mathrm{d}f=0$ 是「$f$ 的梯度为零」的精确写法，而不是「$f$ 的变化量为零」这种含糊说法。

### 引理 3.4：$\mathrm{d}(f\epsilon_I)=\mathrm{d}f\wedge\epsilon_I$

**引理 3.4**　若 $\omega(x)=f(x)\epsilon_I$，则 $\mathrm{d}_x\omega=\mathrm{d}_xf\wedge\epsilon_I$。

*证明.* 由式 (1)，
$$
\begin{aligned}
D_x\omega(\zeta)&=(D_xf)(\zeta)\,\epsilon_I
=\Bigl(\frac{\partial f}{\partial x_1}\zeta_1+\cdots+\frac{\partial f}{\partial x_n}\zeta_n\Bigr)\epsilon_I\\
&=\mathrm{d}_xf(\zeta)\,\epsilon_I ,
\end{aligned}
$$
而定义 3.2 给出
$$
\begin{aligned}
\mathrm{d}_x\omega(\xi_1,\ldots,\xi_{p+1})
&=\sum_{k=1}^{p+1}(-1)^{k-1}\mathrm{d}_xf(\xi_k)\,\epsilon_I\bigl(\xi_1,\ldots,\hat{\xi}_k,\ldots,\xi_{p+1}\bigr)\\
&=[\mathrm{d}_xf\wedge\epsilon_I](\xi_1,\ldots,\xi_{p+1}) .
\end{aligned}
$$
$\square$

> **【推导】最后一步就是「$p=1$ 的洗牌公式」，写出来对一遍。** 按定义 2.5，取 $\omega_1=\mathrm{d}_xf\in\mathrm{Alt}^1$、$\omega_2=\epsilon_I\in\mathrm{Alt}^p$，则
> $$
> \begin{aligned}
> (\omega_1\wedge\omega_2)(\xi_1,\ldots,\xi_{p+1})
> =\sum_{\sigma\in S(1,p)}\operatorname{sign}(\sigma)\,\omega_1(\xi_{\sigma(1)})\,\omega_2(\xi_{\sigma(2)},\ldots,\xi_{\sigma(p+1)}).
> \end{aligned}
> $$
> $S(1,p)$ 的每个元素由「哪一个下标被送到 $\omega_1$」唯一决定：若第 $k$ 个下标去 $\omega_1$，则 $\sigma=(k,1,2,\ldots,\hat{k},\ldots,p+1)$，它把 $k$ 跨过 $k-1$ 个位置，故 $\operatorname{sign}(\sigma)=(-1)^{k-1}$。代进去正是上式第一行。**所以引理 3.4 只是「定义 3.2 与定义 2.5 在 $p=1$ 处对齐」这句话。**

> **【为什么】这条引理是全部计算的入口。** 有了它，任何「函数 × 常形式」的外微分不必回到定义 3.2，直接用 $\mathrm{d}f\wedge$ 即可；再配合定理 3.7 的「$\mathrm{d}$ 是导子」，一般形式的求导就完全程序化了。**后面所有 $\mathrm{d}$ 的计算都走这条路。**

引理 3.4 之后，书中记录了一条基的乘法规则：对 $\epsilon_I\in\mathrm{Alt}^p(\mathbb{R}^n)$，
$$
\epsilon_k\wedge\epsilon_I=\begin{cases}0, & k\in I,\\ (-1)^{r}\epsilon_J, & k\notin I,\end{cases}
$$
其中 $r$ 由 $i_r<k<i_{r+1}$ 确定（约定 $i_0=0$、$i_{p+1}=n+1$），而 $J=(i_1,\ldots,i_r,k,i_{r+1},\ldots,i_p)$。

> **【推导】这条规则只是「$k$ 要插进去得跨过 $r$ 个基向量」。** $k\notin I$ 时，$\epsilon_k$ 要在排序后的下标组里插到第 $r+1$ 个位置，即跨过 $\epsilon_{i_1},\ldots,\epsilon_{i_r}$ 这 $r$ 个，每跨一个变一次号，共 $(-1)^r$。$k\in I$ 时 $\epsilon_k$ 出现两次，$\epsilon_k\wedge\epsilon_k=0$。
>
> **【译注】** 原文把 $J$ 印成 $(i_1,\ldots,i_r,k,\ldots,i_p)$，省略号吞掉了 $k$ 之后的那些下标；正确的写法是 $J=(i_1,\ldots,i_r,k,i_{r+1},\ldots,i_p)$，长度必须是 $p+1$。

### 引理 3.5：$\mathrm{d}^2=0$

**引理 3.5**　对 $p\ge0$，复合 $\Omega^p(U)\to\Omega^{p+1}(U)\to\Omega^{p+2}(U)$ 恒为零。

*证明.* 设 $\omega=f\epsilon_I$。则
$$
\begin{aligned}
\mathrm{d}\omega&=\mathrm{d}f\wedge\epsilon_I\\
&=\frac{\partial f}{\partial x_1}\epsilon_1\wedge\epsilon_I+\cdots+\frac{\partial f}{\partial x_n}\epsilon_n\wedge\epsilon_I .
\end{aligned}
$$
再用 $\epsilon_i\wedge\epsilon_i=0$ 与 $\epsilon_i\wedge\epsilon_j=-\epsilon_j\wedge\epsilon_i$，得
$$
\begin{aligned}
\mathrm{d}^2\omega
&=\sum_{i,j=1}^{n}\frac{\partial^2f}{\partial x_i\partial x_j}\,\epsilon_i\wedge(\epsilon_j\wedge\epsilon_I)\\
&=\sum_{i<j}\Bigl(\frac{\partial^2f}{\partial x_i\partial x_j}-\frac{\partial^2f}{\partial x_j\partial x_i}\Bigr)\epsilon_i\wedge\epsilon_j\wedge\epsilon_I\\
&=0 .
\end{aligned}
$$
$\square$

> **【推导】「$=\sum_{i<j}(\cdots)$」这一步跳了三个动作，逐个补。**
>
> **动作一：展开 $\mathrm{d}(\mathrm{d}\omega)$。** 由引理 3.4（对每个 $\epsilon_i\wedge\epsilon_I$ 这个常形式用）与定理 3.7 的线性，
> $$
> \begin{aligned}
> \mathrm{d}^2\omega
> &=\mathrm{d}\Bigl(\sum_i\frac{\partial f}{\partial x_i}\epsilon_i\wedge\epsilon_I\Bigr)
> =\sum_i\mathrm{d}\Bigl(\frac{\partial f}{\partial x_i}\Bigr)\wedge\epsilon_i\wedge\epsilon_I\\
> &=\sum_{i,j}\frac{\partial^2f}{\partial x_j\partial x_i}\,\epsilon_j\wedge\epsilon_i\wedge\epsilon_I .
> \end{aligned}
> $$
> 把哑指标 $i,j$ 互换（只是改名字），得 $\sum_{i,j}\partial_i\partial_jf\,\epsilon_i\wedge\epsilon_j\wedge\epsilon_I$，这里 $\partial_i\partial_jf=\partial^2f/\partial x_i\partial x_j$。
>
> **动作二：丢掉 $i=j$ 的项。** $i=j$ 时 $\epsilon_i\wedge\epsilon_i=0$（第 2 章引理 2.8 之前的基本事实：$\epsilon\wedge\epsilon=(-\epsilon)\wedge\epsilon$ 迫使它为零，或直接由反交换 $(-1)^{1\cdot1}=-1$）。
>
> **动作三：把 $i>j$ 的项翻成 $i<j$ 的项。** 对 $i\neq j$ 的每一**对** $\{i,j\}$，两项之和是
> $$
> \partial_i\partial_jf\,\epsilon_i\wedge\epsilon_j\wedge\epsilon_I+\partial_j\partial_if\,\epsilon_j\wedge\epsilon_i\wedge\epsilon_I
> =\bigl(\partial_i\partial_jf-\partial_j\partial_if\bigr)\epsilon_i\wedge\epsilon_j\wedge\epsilon_I ,
> $$
> 用了 $\epsilon_j\wedge\epsilon_i=-\epsilon_i\wedge\epsilon_j$（注意 $\epsilon_I$ 在右边不动：交换的是前两个因子）。对 $i<j$ 求和即得上式。最后 $f$ 光滑 $\Rightarrow$ 混合偏导可交换 $\Rightarrow$ 每个系数为零。$\square$

> **【为什么】$\mathrm{d}^2=0$ 是整章最重要的一条恒等式，理由有三。**
> 一、**它是 $H^p$ 能定义的前提。** 定义 3.8 要取商 $\operatorname{Ker}\mathrm{d}/\operatorname{Im}\mathrm{d}$，而商要有意义必须 $\operatorname{Im}\mathrm{d}\subseteq\operatorname{Ker}\mathrm{d}$，这正是 $\mathrm{d}^2=0$。第 1 章的 $\operatorname{rot}\circ\operatorname{grad}=0$、$\operatorname{div}\circ\operatorname{rot}=0$ 就是它的两个特例（3.3 节）。
> 二、**它是「拓扑」进入代数的唯一入口。** $\mathrm{d}^2=0$ 只用到「混合偏导可交换」这一条**分析**事实，与 $U$ 的形状完全无关；而 $\operatorname{Ker}\mathrm{d}=\operatorname{Im}\mathrm{d}$ 是否成立（即 $H^p=0$ 与否）却强烈依赖 $U$ 的形状。**$H^p$ 度量的是「$\mathrm{d}^2=0$ 之外还差多少」。**
> 三、**它把 $(\Omega^*(U),\wedge,\mathrm{d})$ 变成微分分次代数**（见本节末），从而第 5、6 章的所有代数机器（链复形、正合序列、链同伦）都能直接开进来。

> **【易错点】** $\mathrm{d}^2=0$ 有两个常见误解。
> - 「$\mathrm{d}^2=0$ 说明 $\mathrm{d}$ 作用两次没有信息」——**恰好相反**，它说明「$\mathrm{d}$ 的像落在下一个 $\mathrm{d}$ 的核里」，即 $\operatorname{Im}\mathrm{d}^{p}\subseteq\operatorname{Ker}\mathrm{d}^{p+1}$，而 $H^{p+1}=\operatorname{Ker}/\operatorname{Im}$ 度量的正是这个包含有多大。信息全在「差」里。
> - 「$\mathrm{d}^2=0$ 是因为 $\epsilon_i\wedge\epsilon_i=0$」——只说对一半。真正的两半是：**反交换**（丢掉 $i=j$）与**混合偏导可交换**（$i\neq j$ 相消）。若 $f$ 只是 $C^1$ 而非 $C^2$，第二半就没了，$\mathrm{d}^2f$ 可以不为零。**光滑性在这里第二次被用到**（第一次在第 1 章定理 1.4 的证明里）。

> **【与后文】** 引理 3.5 在第 4 章会被抽象成「链复形的公理 $d^{p+1}\circ d^p=0$」；第 5 章的迈耶–菲托里斯序列、第 6 章的同伦不变性，全部只用到这一条公理加上正合性。**换句话说，$\mathrm{d}^2=0$ 是本章交给后面所有章节的唯一「输入」。**

### 外积与莱布尼茨法则：引理 3.6，以及 DGA

$\mathrm{Alt}^*(\mathbb{R}^n)$ 中的外积通过
$$
(\omega_1\wedge\omega_2)(x)=\omega_1(x)\wedge\omega_2(x)
$$
诱导出 $\Omega^*(U)$ 上的外积。$p$ 形式与 $q$ 形式的外积是 $(p+q)$ 形式，于是得到一个双线性映射
$$
\wedge:\Omega^p(U)\times\Omega^q(U)\longrightarrow\Omega^{p+q}(U).
$$
对光滑函数 $f\in C^\infty(U,\mathbb{R})$，有
$$
(f\omega_1)\wedge\omega_2=f(\omega_1\wedge\omega_2)=\omega_1\wedge(f\omega_2),
$$
这只是 $\mathrm{Alt}^*(\mathbb{R}^n)$ 中乘法双线性的逐点表述。还要注意：当 $f\in\Omega^0(U)$、$\omega\in\Omega^p(U)$ 时 $f\wedge\omega=f\omega$。

> **【推导】为什么 $(f\omega_1)\wedge\omega_2=f(\omega_1\wedge\omega_2)$？** 逐点验证：在 $x$ 处，
> $$
> \bigl((f\omega_1)\wedge\omega_2\bigr)(x)=(f(x)\omega_1(x))\wedge\omega_2(x)=f(x)\bigl(\omega_1(x)\wedge\omega_2(x)\bigr),
> $$
> 第一步是「逐点定义」，第二步是 $\mathrm{Alt}^*$ 中数乘与 $\wedge$ 的双线性（第 2 章定义 2.5 的直接推论：每个被加项都含因子 $\omega_1$，可以提出标量）。光滑性：$f\omega_1$ 光滑（光滑函数乘光滑映射），$\wedge$ 是双线性连续运算，故结果光滑。$\square$

**引理 3.6**（莱布尼茨法则）　对 $\omega_1\in\Omega^p(U)$ 与 $\omega_2\in\Omega^q(U)$，
$$
\mathrm{d}(\omega_1\wedge\omega_2)=\mathrm{d}\omega_1\wedge\omega_2+(-1)^p\,\omega_1\wedge\mathrm{d}\omega_2 .
$$

*证明.* 只需在 $\omega_1=f\epsilon_I$、$\omega_2=g\epsilon_J$ 的情形证明（一般情形由双线性相加）。此时 $\omega_1\wedge\omega_2=fg\,\epsilon_I\wedge\epsilon_J$，于是
$$
\begin{aligned}
\mathrm{d}(\omega_1\wedge\omega_2)
&=\mathrm{d}(fg)\wedge\epsilon_I\wedge\epsilon_J=\bigl((\mathrm{d}f)g+f\,\mathrm{d}g\bigr)\wedge\epsilon_I\wedge\epsilon_J\\
&=\mathrm{d}f\,g\wedge\epsilon_I\wedge\epsilon_J+f\,\mathrm{d}g\wedge\epsilon_I\wedge\epsilon_J\\
&=\mathrm{d}f\wedge\epsilon_I\wedge g\epsilon_J+(-1)^p f\epsilon_I\wedge\mathrm{d}g\wedge\epsilon_J\\
&=\mathrm{d}\omega_1\wedge\omega_2+(-1)^p\omega_1\wedge\mathrm{d}\omega_2 .
\end{aligned}
$$
$\square$

> **【推导】第三行到第四行是两个动作，务必看清。**
> - 第一项：$\mathrm{d}f\,g\wedge\epsilon_I\wedge\epsilon_J=(\mathrm{d}f\wedge\epsilon_I)\wedge(g\epsilon_J)$——把标量 $g$ 挪到后面去。这一步**没有符号**，因为 $g$ 是 $0$ 形式（数是分次交换的）。
> - 第二项：$f\,\mathrm{d}g\wedge\epsilon_I\wedge\epsilon_J$ 里，$\mathrm{d}g$ 是 $1$ 形式，要跨过 $\epsilon_I$（$p$ 个因子）才能贴到 $\epsilon_J$ 前面，每跨一个变号，共 $(-1)^p$：
>   $$
>   \mathrm{d}g\wedge\epsilon_I=(-1)^p\epsilon_I\wedge\mathrm{d}g .
>   $$
>   于是 $f\mathrm{d}g\wedge\epsilon_I\wedge\epsilon_J=(-1)^pf\epsilon_I\wedge\mathrm{d}g\wedge\epsilon_J=(-1)^p\omega_1\wedge\mathrm{d}\omega_2$。
>
> **符号 $(-1)^p$ 的唯一来源就是「$1$ 形式 $\mathrm{d}g$ 跨过 $p$ 个因子」。** 这是全书符号系统的样板：以后遇到任何「把某个 $k$ 形式挪过 $l$ 形式」的动作，符号都是 $(-1)^{kl}$（引理 2.8）。
>
> 还要注意：证明中**没有**用到 $\mathrm{d}\epsilon_I=0$ 之外的任何信息——而 $\mathrm{d}\epsilon_I=0$ 是因为 $\epsilon_I$ 是常映射，由式 (1) 直接得到。这也解释了为什么「$\mathrm{d}$ 是导子」这件事在形式层面如此干净：**常形式的导数为零，一切符号都来自交换次序。**

> **【易错点】** 若 $\omega_1$ 是 $0$ 形式（$p=0$），引理 3.6 退化为 $\mathrm{d}(f\omega)= \mathrm{d}f\wedge\omega+f\,\mathrm{d}\omega$，**没有符号**。初学者常在这里多写一个负号；记住「$p=0$ 时 $(-1)^p=1$」。

总结一下：我们已经引入了**反交换代数** $\Omega^*(U)$，带一个**微分**
$$
\mathrm{d}:\Omega^*(U)\to\Omega^{*+1}(U),\qquad \mathrm{d}\circ\mathrm{d}=0,
$$
并且 $\mathrm{d}$ 是**导子**（满足引理 3.6）：$(\Omega^*(U),\mathrm{d})$ 是一个**交换微分分次代数**（commutative DGA，differential graded algebra）。它称为 $U$ 的 **de Rham 复形**（de Rham complex）。

> **【补充】超出原书范围：「DGA」这个词为什么值得记。** 一个 DGA 就是「分次代数 + 次数 $+1$ 的导子 + 导子平方为零」这三件套。它的用处是：**所有只用 $\wedge,\mathrm{d},\mathrm{d}^2=0$ 与莱布尼茨法则证明的命题，对任何 DGA 都成立**。第 18–20 章算陈类时用的正是这一点：那里把 $\Omega^*(U)$ 换成「矩阵值形式」，$\mathrm{d}$ 换成协变微分 $D$，莱布尼茨法则照旧，于是「$D^2$ 是零」失败的程度（曲率）恰好给出示性类。**所以本章的 DGA 不是术语装饰，而是第 17–21 章的语法。** 这里只作定位，不展开。

> **【与后文】** 第 5 章会在 DGA 层面做迈耶–菲托里斯：把 $U=U_1\cup U_2$ 的形式复形写成 $0\to\Omega^*(U)\to\Omega^*(U_1)\oplus\Omega^*(U_2)\to\Omega^*(U_1\cap U_2)\to0$，而这之所以是「链复形的短正合序列」，靠的就是引理 3.6 与 $\mathrm{d}^2=0$。
## 3.3 $\mathrm{d}$ 的唯一性：定理 3.7

**定理 3.7**　存在**恰好一个**线性算子族
$$
\mathrm{d}:\Omega^p(U)\longrightarrow\Omega^{p+1}(U),\qquad p=0,1,2,\ldots,
$$
使得

（i）对 $f\in\Omega^0(U)$，有 $\mathrm{d}f=\dfrac{\partial f}{\partial x_1}\epsilon_1+\cdots+\dfrac{\partial f}{\partial x_n}\epsilon_n$；

（ii）$\mathrm{d}\circ\mathrm{d}=0$；

（iii）若 $\omega_1\in\Omega^p(U)$，则
$$
\mathrm{d}(\omega_1\wedge\omega_2)=\mathrm{d}\omega_1\wedge\omega_2+(-1)^p\,\omega_1\wedge\mathrm{d}\omega_2 .
$$

> **【译注】原文这条定理印得很乱，共三处笔误。** 一、开头写「$\mathrm{d}:\Omega^0(U)\to\Omega^{p+1}(U)$」，量词与指标混在一起，正确说法是「一列算子 $\mathrm{d}:\Omega^p(U)\to\Omega^{p+1}(U)$，$p=0,1,\ldots$」。二、（i）的条件写成了「$f\in\Omega^*(U)$」，应为 $f\in\Omega^0(U)$（$0$ 形式才有「梯度」这回事）。三、（iii）的右端印成「$\mathrm{d}\omega_1\wedge\omega_2+(-1)^p\mathrm{d}\omega_1\wedge\mathrm{d}\omega_1$」，两项都含 $\mathrm{d}\omega_1$，显然是错的；对照引理 3.6 的正确形式与本节证明中实际使用的那一行，应为 $(-1)^p\omega_1\wedge\mathrm{d}\omega_2$。**若照印文理解，条件 (iii) 连 $\omega_2$ 都不出现，根本不可能刻画 $\mathrm{d}$。**

> **【为什么】这条「唯一性」定理要说明什么？** 表面上看它只是说「定义 3.2 造出来的 $\mathrm{d}$ 是唯一的」，像一句废话。实际上它做的是**给 $\mathrm{d}$ 写一份「无坐标的公理说明书」**，这件事有三个不可替代的用处。
>
> **一、它是「$\mathrm{d}$ 与坐标无关」的证明。** 定义 3.2 用了 $x_1,\ldots,x_n$ 这组坐标（因为 $D_x\omega$ 与 $\epsilon_i$ 都是相对标准基写的）。若换一组坐标——例如把 $U$ 旋转、或（第 9 章）换成流形上的局部坐标卡——定义 3.2 造出来的算子会不会变？定理 3.7 回答：**不会**，因为新坐标下的算子也满足 (i)(ii)(iii)，而满足这三条的东西只有一个。所以 $\mathrm{d}$ 是**内蕴**的。这一点在第 9 章是生死攸关的：流形上没有整体坐标，若 $\mathrm{d}$ 依赖坐标，理论就无法定义。
>
> **二、它把「计算 $\mathrm{d}$」变成纯代数操作。** 有了 (i) 与 (iii)，任何 $\omega=\sum_I\omega_I\mathrm{d}x_I$ 的 $\mathrm{d}$ 都可以机械地算出：先对系数用 (i)，再用 (iii) 把 $\mathrm{d}$ 推进外积，最后用 (ii) 或「常形式的 $\mathrm{d}$ 为零」收尾。**你从此不必回到定义 3.2 那个 $(-1)^{l-1}$ 的和式**（除非要验证交替性）。
>
> **三、它是「公理化」的范例。** 后文所有算子（第 9 章的流形上的 $\mathrm{d}$、第 17 章的协变微分 $D$、第 18 章的 $D^2$）都照这个模式定义：**列出几条性质，证明满足它们的东西唯一，于是存在性由构造给出、内蕴性由唯一性给出。** 这是本书贯穿全书的方法论。

*证明.* 我们已经按定义 3.2 造出了 $\mathrm{d}$ 并验证了三条性质（引理 3.4、3.5、3.6）。反过来，设 $\mathrm{d}'$ 是满足 (i)(ii)(iii) 的线性算子族，我们来证明 $\mathrm{d}'=\mathrm{d}$。

**第一步：在 $0$ 形式上二者相等。** 由 (i)，$\mathrm{d}'f=\sum_i\partial_if\,\epsilon_i=\mathrm{d}f$ 对一切 $f\in\Omega^0(U)$ 成立。特别地，对坐标函数 $x_i:U\to\mathbb{R}$，有 $\mathrm{d}'x_i=\mathrm{d}x_i$。

**第二步：$\mathrm{d}'\epsilon_i=0$。** 由例 3.3，$\mathrm{d}x_i=\epsilon_i$（常值映射）。于是
$$
\mathrm{d}'\epsilon_i=\mathrm{d}'(\mathrm{d}'x_i)=(\mathrm{d}'\circ\mathrm{d}')x_i=0
$$
（中间一步是把 $\mathrm{d}'x_i$ 写成 $\epsilon_i$；最后一步用 (ii)）。

**第三步：$\mathrm{d}'\epsilon_I=0$ 对一切下标组 $I$ 成立。** 对 $p=|I|$ 归纳。$p=0$ 时 $\epsilon_\varnothing=1$ 是常函数，$\mathrm{d}'1=0$ 由第一步（$\partial_i1=0$）。设结论对 $p-1$ 成立，记 $I=(i_1,J)$ 且 $\epsilon_I=\epsilon_{i_1}\wedge\epsilon_J$。由 (iii)（此时 $\omega_1=\epsilon_{i_1}\in\Omega^1$，故 $p=1$，符号是 $(-1)^1=-1$）：
$$
\mathrm{d}'\epsilon_I=\mathrm{d}'\epsilon_{i_1}\wedge\epsilon_J-\epsilon_{i_1}\wedge\mathrm{d}'\epsilon_J=0-0=0,
$$
两步分别用第二步与归纳假设。

**第四步：对一般的 $\omega=f\epsilon_I$ 计算。** 把 $f$ 看成 $0$ 形式，$\omega=f\wedge\epsilon_I$，由 (iii)（$p=0$，符号为 $+1$）：
$$
\mathrm{d}'\omega=\mathrm{d}'f\wedge\epsilon_I+f\wedge\mathrm{d}'\epsilon_I=\mathrm{d}f\wedge\epsilon_I+0=\mathrm{d}f\wedge\epsilon_I=\mathrm{d}\omega,
$$
最后一步用引理 3.4。

**第五步：由线性推广到一切形式。** 任何 $p$ 形式都是有限和 $\omega=\sum_I\omega_I\epsilon_I$，而 $\mathrm{d},\mathrm{d}'$ 都是线性的，故 $\mathrm{d}'\omega=\sum_I\mathrm{d}'\omega_I\epsilon_I=\sum_I\mathrm{d}(\omega_I\epsilon_I)=\mathrm{d}\omega$。于是 $\mathrm{d}=\mathrm{d}'$ 在一切 $\Omega^p(U)$ 上成立。$\square$

> **【推导】第三步里那个「对 $p$ 归纳」到底是什么形式？** 把它写成显式公式，避免「归纳假设」四个字掩盖步骤。设 $I=(i_1<i_2<\cdots<i_p)$。反复用 (iii)：
> $$
> \begin{aligned}
> \mathrm{d}'(\epsilon_{i_1}\wedge\cdots\wedge\epsilon_{i_p})
> &=\mathrm{d}'\epsilon_{i_1}\wedge(\epsilon_{i_2}\wedge\cdots\wedge\epsilon_{i_p})
> +(-1)^{1}\epsilon_{i_1}\wedge\mathrm{d}'(\epsilon_{i_2}\wedge\cdots\wedge\epsilon_{i_p})\\
> &=0-\epsilon_{i_1}\wedge\mathrm{d}'(\epsilon_{i_2}\wedge\cdots\wedge\epsilon_{i_p})\\
> &=\cdots=(-1)^{1+2+\cdots+(p-1)}\epsilon_{i_1}\wedge\cdots\wedge\epsilon_{i_{p-1}}\wedge\mathrm{d}'\epsilon_{i_p}=0 .
> \end{aligned}
> $$
> 关键是**每一步都有一个因子 $\mathrm{d}'\epsilon_{i_k}=0$**，所以整条链归零，符号长什么样都无所谓。这也说明：$\mathrm{d}'$ 在常形式上为零，是 (i)+(ii) 的**必然后果**，不是额外假设。**换个说法：$\mathrm{d}$ 只有「作用在非常值系数上」才有内容。**

> **【常见困惑】「既然要证唯一性，为什么证明里又用了 $\mathrm{d}$ 的性质（引理 3.4、例 3.3）？」** 这不是循环论证，请注意逻辑结构：**存在性**那一半是「我们已造的 $\mathrm{d}$ 满足三条」，用的是引理 3.4/3.5/3.6（这些已在前面证完）；**唯一性**那一半是「任何满足三条的 $\mathrm{d}'$ 都等于已造的 $\mathrm{d}$」，其中引理 3.4 只用来把 $\mathrm{d}f\wedge\epsilon_I$ 认成 $\mathrm{d}(f\epsilon_I)$——那是对**已造的** $\mathrm{d}$ 陈述的已知事实，作为「靶子」使用，不涉及 $\mathrm{d}'$。所以整条逻辑是：先造一个候选，再证明任何候选都等于它。

> **【例子】用公理 (i)(iii) 而不是定义 3.2 重算一个 $\mathrm{d}$。** 取 $U\subseteq\mathbb{R}^3$、$\omega=x_1x_2\,\mathrm{d}x_1\wedge\mathrm{d}x_3$。由 (iii)（$p=0$ 的 $\mathrm{d}(f\wedge\tau)=\mathrm{d}f\wedge\tau+f\,\mathrm{d}\tau$，再把 $\mathrm{d}\tau=0$ 用上）：
> $$
> \mathrm{d}\omega=\mathrm{d}(x_1x_2)\wedge\mathrm{d}x_1\wedge\mathrm{d}x_3=(x_2\,\mathrm{d}x_1+x_1\,\mathrm{d}x_2)\wedge\mathrm{d}x_1\wedge\mathrm{d}x_3 .
> $$
> 前一项含 $\mathrm{d}x_1\wedge\mathrm{d}x_1=0$，故只剩 $x_1\,\mathrm{d}x_2\wedge\mathrm{d}x_1\wedge\mathrm{d}x_3=-x_1\,\mathrm{d}x_1\wedge\mathrm{d}x_2\wedge\mathrm{d}x_3$。**一次交换，一个负号，答案到手。** 若回到定义 3.2，你要对 $4$ 个 $l$ 逐项算 $D_x\omega(\xi_l)$，容易出错。这就是定理 3.7 的实际价值。

### 3.3.1 $\mathbb{R}^3$ 上的字典：$\mathrm{d}$ 就是 $\operatorname{grad},\operatorname{rot},\operatorname{div}$

对 $\mathbb{R}^3$ 中的开集 $U$，$\mathrm{d}:\Omega^1(U)\to\Omega^2(U)$ 由下式给出：
$$
\begin{aligned}
\mathrm{d}(f_1\epsilon_1+f_2\epsilon_2+f_3\epsilon_3)
&=\mathrm{d}f_1\wedge\epsilon_1+\mathrm{d}f_2\wedge\epsilon_2+\mathrm{d}f_3\wedge\epsilon_3\\
&=\Bigl(\frac{\partial f_2}{\partial x_1}-\frac{\partial f_1}{\partial x_2}\Bigr)\epsilon_1\wedge\epsilon_2
+\Bigl(\frac{\partial f_3}{\partial x_2}-\frac{\partial f_2}{\partial x_3}\Bigr)\epsilon_2\wedge\epsilon_3\\
&\qquad+\Bigl(\frac{\partial f_1}{\partial x_3}-\frac{\partial f_3}{\partial x_1}\Bigr)\epsilon_3\wedge\epsilon_1 .
\end{aligned}
$$
第一个等号来自定理 3.7(iii)：$\epsilon_i:U\to\mathrm{Alt}^1(\mathbb{R}^3)$ 是常映射，故由式 (1) 得 $\mathrm{d}\epsilon_i=0$。另一种说法是：我们已经注意到 $1$ 形式 $\epsilon_i$ 与 $\mathrm{d}x_i$ 一致，故由定理 3.7(ii) 得 $\mathrm{d}\epsilon_i=\mathrm{d}\circ\mathrm{d}(x_i)=0$。第二个等号来自反交换性 $\epsilon_i\wedge\epsilon_j=-\epsilon_j\wedge\epsilon_i$ 与定理 3.7(i)。

完全类似地可以算出
$$
\mathrm{d}(g_3\epsilon_1\wedge\epsilon_2+g_1\epsilon_2\wedge\epsilon_3+g_2\epsilon_3\wedge\epsilon_1)
=\Bigl(\frac{\partial g_1}{\partial x_1}+\frac{\partial g_2}{\partial x_2}+\frac{\partial g_3}{\partial x_3}\Bigr)\epsilon_1\wedge\epsilon_2\wedge\epsilon_3 .
$$

> **【推导】第二个等号：九项逐项算（原文说「来自反交换性」，我们把九项写出来）。** 记 $\partial_i=\partial/\partial x_i$，并记住 $\epsilon_1\wedge\epsilon_2,\epsilon_2\wedge\epsilon_3,\epsilon_3\wedge\epsilon_1$ 是 $\mathrm{Alt}^2(\mathbb{R}^3)$ 的一组基。
>
> $\mathrm{d}(f_1\epsilon_1)=\mathrm{d}f_1\wedge\epsilon_1=(\partial_1f_1\epsilon_1+\partial_2f_1\epsilon_2+\partial_3f_1\epsilon_3)\wedge\epsilon_1$。三项中 $\epsilon_1\wedge\epsilon_1=0$，剩下
> $$
> \partial_2f_1\,\epsilon_2\wedge\epsilon_1+\partial_3f_1\,\epsilon_3\wedge\epsilon_1=-\partial_2f_1\,\epsilon_1\wedge\epsilon_2+\partial_3f_1\,\epsilon_3\wedge\epsilon_1 .
> $$
> $\mathrm{d}(f_2\epsilon_2)=(\partial_1f_2\epsilon_1+\partial_2f_2\epsilon_2+\partial_3f_2\epsilon_3)\wedge\epsilon_2$ 中 $\epsilon_2\wedge\epsilon_2=0$，剩下
> $$
> \partial_1f_2\,\epsilon_1\wedge\epsilon_2+\partial_3f_2\,\epsilon_3\wedge\epsilon_2=\partial_1f_2\,\epsilon_1\wedge\epsilon_2-\partial_3f_2\,\epsilon_2\wedge\epsilon_3 .
> $$
> $\mathrm{d}(f_3\epsilon_3)=(\partial_1f_3\epsilon_1+\partial_2f_3\epsilon_2+\partial_3f_3\epsilon_3)\wedge\epsilon_3$ 中 $\epsilon_3\wedge\epsilon_3=0$，剩下
> $$
> \partial_1f_3\,\epsilon_1\wedge\epsilon_3+\partial_2f_3\,\epsilon_2\wedge\epsilon_3=-\partial_1f_3\,\epsilon_3\wedge\epsilon_1+\partial_2f_3\,\epsilon_2\wedge\epsilon_3 .
> $$
> 三式相加，按基 $\{\epsilon_1\wedge\epsilon_2,\epsilon_2\wedge\epsilon_3,\epsilon_3\wedge\epsilon_1\}$ 收集：
> $$
> \epsilon_1\wedge\epsilon_2:\ \partial_1f_2-\partial_2f_1;\qquad
> \epsilon_2\wedge\epsilon_3:\ \partial_2f_3-\partial_3f_2;\qquad
> \epsilon_3\wedge\epsilon_1:\ \partial_3f_1-\partial_1f_3 .
> $$
> 与原文三项逐字相符。**请把这三个系数与第 1 章 1.6 节的 $\operatorname{rot}$ 公式对照**：
> $$
> \operatorname{rot}(f)=\Bigl(\partial_2f_3-\partial_3f_2,\ \partial_3f_1-\partial_1f_3,\ \partial_1f_2-\partial_2f_1\Bigr),
> $$
> 而这恰好是上面三个系数按**循环顺序**重新排列：$\epsilon_1\wedge\epsilon_2$ 的系数是 $\operatorname{rot}(f)$ 的第三分量，$\epsilon_2\wedge\epsilon_3$ 的系数是第一分量，$\epsilon_3\wedge\epsilon_1$ 的系数是第二分量。**这就是「$\mathrm{d}$ 在 $1$ 形式上等于 $\operatorname{rot}$」的全部内容**：差的只是一个「用基给向量场编码」的约定。

> **【推导】$2$ 形式上的 $\mathrm{d}$ 与 $\operatorname{div}$：同样九项，但这次要看清「谁是向量场」。** 设
> $$
> \omega=g_3\,\epsilon_1\wedge\epsilon_2+g_1\,\epsilon_2\wedge\epsilon_3+g_2\,\epsilon_3\wedge\epsilon_1 .
> $$
> 三项分别算：
> $$
> \mathrm{d}(g_3\epsilon_1\wedge\epsilon_2)=\mathrm{d}g_3\wedge\epsilon_1\wedge\epsilon_2=\partial_3g_3\,\epsilon_3\wedge\epsilon_1\wedge\epsilon_2 ,
> $$
> 因为 $\mathrm{d}g_3$ 的三个单项里，只有含 $\epsilon_3$ 的那项活下来（$\epsilon_1,\epsilon_2$ 会撞上重复因子）。再把 $\epsilon_3\wedge\epsilon_1\wedge\epsilon_2$ 换成 $\epsilon_1\wedge\epsilon_2\wedge\epsilon_3$：$\epsilon_3$ 跨过两个因子，符号 $(-1)^2=+1$，故该项为 $\partial_3g_3\,\epsilon_1\wedge\epsilon_2\wedge\epsilon_3$。同理
> $$
> \mathrm{d}(g_1\epsilon_2\wedge\epsilon_3)=\partial_1g_1\,\epsilon_1\wedge\epsilon_2\wedge\epsilon_3,\qquad
> \mathrm{d}(g_2\epsilon_3\wedge\epsilon_1)=\partial_2g_2\,\epsilon_1\wedge\epsilon_2\wedge\epsilon_3 .
> $$
> 三项相加即得原文公式。**注意这里的编码顺序是「$\epsilon_1\wedge\epsilon_2$ 配 $g_3$」**，即第 $3$ 分量配「垂直于第 $3$ 轴的面积元」，这不是笔误，而是「$2$ 形式 ↔ 向量场」的正确对应（见下）。

把这两段与 $p=0$ 的情形合起来，就得到第 1 章 1.6 节末那张字典表的完全版：

| 向量分析 | 微分形式 | 对应关系（$\mathbb{R}^3$，$U$ 开） |
|---|---|---|
| 光滑函数 $f$ | $0$ 形式 | $\mathrm{d}f\leftrightarrow\operatorname{grad}f$ |
| 向量场 $F$ | $1$ 形式 $F_1\mathrm{d}x_1+F_2\mathrm{d}x_2+F_3\mathrm{d}x_3$ | $\mathrm{d}\leftrightarrow\operatorname{rot}$ |
| 向量场 $F$ | $2$ 形式 $F_1\mathrm{d}x_2\wedge\mathrm{d}x_3+F_2\mathrm{d}x_3\wedge\mathrm{d}x_1+F_3\mathrm{d}x_1\wedge\mathrm{d}x_2$ | $\mathrm{d}\leftrightarrow\operatorname{div}$ |
| 光滑函数 $f$ | $3$ 形式 $f\,\mathrm{d}x_1\wedge\mathrm{d}x_2\wedge\mathrm{d}x_3$ | $\mathrm{d}\leftrightarrow$ 零（$U\subseteq\mathbb{R}^3$ 时 $\Omega^4=0$） |

而两个复合恒等式就是 $\mathrm{d}^2=0$ 的两个特例：$\operatorname{rot}\circ\operatorname{grad}=0$（引理 3.5 在 $p=0$ 处）与 $\operatorname{div}\circ\operatorname{rot}=0$（引理 3.5 在 $p=1$ 处）。**第 1 章用两页篇幅分别验证的两条恒等式，在这里是同一行 $\mathrm{d}^2=0$ 的两个次数。**

> **【为什么】为什么 $1$ 形式与 $2$ 形式要配**不同**的编码？** 这是初学 de Rham 理论最容易糊掉的一点，务必说透。$\mathbb{R}^3$ 里「向量场」与「形式」之间有两套**都合理**但**不同**的对应：
> - **功形式（work form）**：$X\mapsto X^\flat:=\langle X,\cdot\rangle=X_1\mathrm{d}x_1+X_2\mathrm{d}x_2+X_3\mathrm{d}x_3$。「沿曲线 $\gamma$ 积分 $\langle X,\gamma'\rangle\mathrm{d}t$」算的是**功**。
> - **通量形式（flux form）**：$X\mapsto\iota_X\mathrm{vol}:=X_1\mathrm{d}x_2\wedge\mathrm{d}x_3+X_2\mathrm{d}x_3\wedge\mathrm{d}x_1+X_3\mathrm{d}x_1\wedge\mathrm{d}x_2$。「沿曲面 $S$ 积分」算的是**通量**（流量）。
>
> $\operatorname{grad}$ 把函数变成「最陡上升方向」，它是功形式的导数（沿方向求导）；$\operatorname{div}$ 把向量场变成「源的密度」，它是通量形式的导数（体积的膨胀率）。**两个算子扮演的角色不同，所以必须用不同的编码。** 若硬用同一套编码，「$\mathrm{d}$ 在 $1$ 形式上是 $\operatorname{rot}$、在 $2$ 形式上是 $\operatorname{div}$」这句话就不成立。
>
> 数学上二者的关系是**霍奇星算子**（Hodge star）$\star$：$\iota_X\mathrm{vol}=\star(X^\flat)$。$\star$ 是「把 $p$ 形式换成 $(n-p)$ 形式、按右手定向补足面积元」的线性同构，见下。

> **【补充】超出原书范围：霍奇星算子与「$\mathrm{d}$ 的三个化身」的统一写法。** 在 $\mathbb{R}^3$ 上取定定向与欧氏内积，定义 $\star:\Omega^p(U)\to\Omega^{3-p}(U)$ 为
> $$
> \star(\epsilon_{i_1}\wedge\cdots\wedge\epsilon_{i_p})=\operatorname{sign}(\sigma)\,\epsilon_{j_1}\wedge\cdots\wedge\epsilon_{j_{3-p}},
> $$
> 其中 $(i_1<\cdots<i_p,j_1<\cdots<j_{3-p})$ 是 $(1,2,3)$ 的一个排列，$\operatorname{sign}(\sigma)$ 是这个排列的符号。例如 $\star1=\epsilon_1\wedge\epsilon_2\wedge\epsilon_3$，$\star\epsilon_1=\epsilon_2\wedge\epsilon_3$，$\star(\epsilon_1\wedge\epsilon_2)=\epsilon_3$，且 $\star\star=\mathrm{id}$（在 $\mathbb{R}^3$ 上）。于是三个经典算子可以统一写成
> $$
> \operatorname{grad}f\leftrightarrow\mathrm{d}f,\qquad
> \operatorname{rot}X\leftrightarrow\star\,\mathrm{d}(X^\flat),\qquad
> \operatorname{div}X\leftrightarrow\star\,\mathrm{d}(\star X^\flat).
> $$
> 这不是新定理，只是把上面的字典改写；它的价值在于**立刻看出「为什么 $\mathrm{d}^2=0$ 会给出两个恒等式」**：$\star\mathrm{d}\star\mathrm{d}=\star\mathrm{d}^2\star=0$ 与 $\mathrm{d}\star\mathrm{d}\star=0$ 是同一件事的两次化妆。**再进一步**，拉普拉斯–贝尔特拉米算子 $\Delta=\star\mathrm{d}\star\mathrm{d}+\mathrm{d}\star\mathrm{d}\star$ 也由此而来，而霍奇分解定理（每个形式 $=$ 恰当 $+$ 余恰当 $+$ 调和）说的是「$H^p(U)$ 与调和形式同构」——这是 de Rham 理论与椭圆算子理论的接口，本书不涉及，但对「计算相空间拓扑」的读者是重要方向（数值上可以解 $\Delta\omega=0$ 来抓上同调类）。此处只作定位。

> **【例子】一个具体的向量场，两条路都走一遍。** 取 $X(x)=(x_2,-x_1,0)$（绕 $x_3$ 轴的刚性旋转场；第 1 章定理 1.6 之后那个「把 $G$ 算出来」的例子里用过它）。
> - **功形式路线**：$\omega=x_2\mathrm{d}x_1-x_1\mathrm{d}x_2$。由上面的公式，
>   $$
>   \mathrm{d}\omega=(\partial_1(-x_1)-\partial_2x_2)\mathrm{d}x_1\wedge\mathrm{d}x_2=-2\,\mathrm{d}x_1\wedge\mathrm{d}x_2 ,
>   $$
>   剩下两个系数为零（因为 $\omega$ 不含 $\mathrm{d}x_3$）。对照「$\epsilon_1\wedge\epsilon_2$ 配第三分量」，得 $\operatorname{rot}X=(0,0,-2)$。直接算：$(\operatorname{rot}X)_3=\partial_1X_2-\partial_2X_1=-1-1=-2$。
> - **通量形式路线**：$\eta=\iota_X\mathrm{vol}=x_2\mathrm{d}x_2\wedge\mathrm{d}x_3-x_1\mathrm{d}x_3\wedge\mathrm{d}x_1$。按 $2$ 形式的公式（注意 $g_1=X_1=x_2$，$g_2=X_2=-x_1$，$g_3=X_3=0$），
>   $$
>   \mathrm{d}\eta=(\partial_1x_2+\partial_2(-x_1)+\partial_30)\,\mathrm{vol}=0 ,
>   $$
>   即 $\operatorname{div}X=0$（旋转场无源，符合直觉：流入等于流出）。
> - **再加一步**：$\operatorname{rot}X=(0,0,-2)$ 是常向量场，其散度为零，这对应 $\mathrm{d}^2\omega=\mathrm{d}(-2\mathrm{d}x_1\wedge\mathrm{d}x_2)=0$。**「先 rot 再 div 得零」就是 $\mathrm{d}^2=0$。**

> **【易错点】** 三点，都是踩过的坑。
> - $\mathrm{d}$ 在 $1$ 形式上给出的是**向量**（$\operatorname{rot}$），在 $2$ 形式上给出的是**数**（$\operatorname{div}$）。别把两者都写成「向量」：$\operatorname{div}$ 的结果是标量，$\mathrm{d}$ 的结果是 $3$ 形式，两者都是 $1$ 维的，自然的对应是「数 $\leftrightarrow$ 体积形式的倍数」。
> - 在 $\mathbb{R}^2$ 上，$\operatorname{rot}$ 是**标量** $\partial_1f_2-\partial_2f_1$，对应 $\mathrm{d}$ 在 $1$ 形式上的唯一系数（基是 $\epsilon_1\wedge\epsilon_2$）。不要照搬三维的三分量公式。
> - 「$\mathrm{d}$ 的公式里有 $(-1)^{l-1}$」与「$\mathrm{d}$ 是导子」是**同一件事的两种说法**，但计算时用后者，验证交替性时用前者。**不要用定义 3.2 去算具体形式**，那是自找麻烦。

> **【与后文】** 这张字典在全书出现三次：第 7 章用它把「$H^1(\mathbb{R}^3\setminus S)\cong\mathbb{R}$」翻译成「存在无旋但非梯度的场」，从而证明布劳威尔不动点定理；第 10 章用它把斯托克斯定理写成 $\int_{\partial c}\omega=\int_c\mathrm{d}\omega$（并说明经典的分部积分公式、格林公式、高斯公式都是它的特例）；第 19 章用它把 Euler 类与 $\operatorname{div}$ 型的「指标密度」联系起来。**建议现在就把这张表抄在笔记本第一页。**
## 3.4 上同调群：定义 3.8 与引理 3.9

**定义 3.8**（de Rham 上同调群）　第 $p$ 个（de Rham）**上同调群**是商向量空间
$$
H^p(U)=\frac{\operatorname{Ker}\bigl(\mathrm{d}:\Omega^p(U)\to\Omega^{p+1}(U)\bigr)}{\operatorname{Im}\bigl(\mathrm{d}:\Omega^{p-1}(U)\to\Omega^p(U)\bigr)} .
$$
特别地，$p<0$ 时 $H^p(U)=0$；而 $H^0(U)$ 是 $\mathrm{d}:C^\infty(U)\to\Omega^1(U)$ 的核。

> **【译注】** 原文把 $H^p(U)$ 叫作 cohomology **group**（群），但本书只在 $\mathbb{R}$ 上的向量空间里工作，所以它其实是**商向量空间**；「群」是历史沿用（一般系数下才是群）。译文保留「群」这个名称（与术语表一致），但请在读的时候想成「向量空间」，这样维数、基、线性映射才有意义。第 4 章会把它放进「链复形」的一般框架，那时「群」的称呼更显得是习惯而非必要。

> **【为什么】为什么是「商」，而不是「核」或「像」？** 这是全章概念上最关键的一步，值得从零讲起。
>
> 我们想度量的是：「闭形式是否都恰当」。设
> $$
> Z^p(U):=\operatorname{Ker}\mathrm{d}\subseteq\Omega^p(U),\qquad B^p(U):=\operatorname{Im}\bigl(\mathrm{d}:\Omega^{p-1}\to\Omega^p\bigr)\subseteq\Omega^p(U).
> $$
> 由 $\mathrm{d}^2=0$ 有 $B^p\subseteq Z^p$。**两个自然的想法都不行**：
> - 用 $Z^p$ 本身度量：不行。$Z^p$ 永远是无穷维的（随便乘个光滑函数就得到新的闭形式），它的维数与「洞」无关。
> - 用 $Z^p\setminus B^p$ 度量：不行。它只是个集合，没有线性结构，没法算维数。
>
> 正确的做法是**把恰当形式当成零**：两个闭形式 $\omega,\omega'$ 若相差一个恰当形式，就认为它们「等价」，因为它们在同一条「可积路径」上——$\omega-\omega'=\mathrm{d}\eta$ 意味着二者的环路积分完全相同（第 10 章的斯托克斯定理），即它们给出**同一个物理测量**。于是商空间
> $$
> H^p=Z^p/B^p
> $$
> 的每个元素是一个等价类 $[\omega]=\omega+B^p$，而「$H^p=0$」正好读作「$Z^p=B^p$，即每个闭形式都恰当」。**商掉 $B^p$ 不是技术手段，而是「把测量上无法区分的两个形式视为同一」这一物理原则的代数化。**
>
> 换个角度：$H^p$ 是「$\mathrm{d}$ 这个线性映射的**失效程度**」。若把 $\Omega^*$ 看成一条流水线，$\mathrm{d}$ 把 $p$ 形式送往 $p+1$ 形式，$\mathrm{d}^2=0$ 保证流水线不「打架」，而 $H^p$ 度量的是「上一站的产物是否恰好填满下一站的原料」——这正是第 4 章「正合性」的语言。

> **【直观】** $H^p(U)$ 的第 $p$ 维「洞」的个数 $=\dim H^p(U)$。为什么？可以把闭 $p$ 形式想成「$p$ 维的测量仪」：它测的是 $p$ 维的「环路」（第 10 章会严格化成「对 $p$ 维链积分」）。恰当形式测出来永远是零（斯托克斯：$\int_{\partial c}\eta=\int_c\mathrm{d}\eta$，而闭链 $\partial c=0$）。于是 $H^p$ 的元素就是「测得出非零读数、且读数只依赖同调类」的那些仪器——**一个 $p$ 维洞就是一个「别人测不到、它测得到」的方向。**
>
> 具体到 $p=1$：$\omega$ 闭（$\mathrm{d}\omega=0$）意味着「沿小圈积分是零」（局部无旋）；$\omega$ 不恰当时，存在某个绕洞的大圈，沿它积分非零。第 1 章例 1.2 的 $2\pi$ 就是这个读数。**所以 $H^1$ 就是「绕洞读数」构成的空间。**

### $H^0$：连通性

先算最容易被忽视的 $H^0$。$H^0(U)$ 是 $\mathrm{d}:C^\infty(U)\to\Omega^1(U)$ 的核，因此是那些**导数全为零**的映射 $f\in C^\infty(U,\mathbb{R})$ 构成的空间。这恰好是**局部常值**映射的空间。

先回忆拓扑上的几个事实（原文在此处插入）：在开集 $U$ 上定义等价关系 $q_1\sim q_2$，如果存在连续曲线 $\alpha:[a,b]\to U$ 使 $\alpha(a)=q_1$、$\alpha(b)=q_2$。等价类把 $U$ 分成互不相交的开子集，它们就是 $U$ 的**连通分支**。$U$ 的连通分支是 $U$ 的极大非空子集 $W$，它不能写成 $W$ 的两个非空开子集（在 $\mathbb{R}^n$ 诱导的拓扑下）的不相交并。开集 $U\subseteq\mathbb{R}^n$ 至多有可数多个连通分支（在每个分支里可以选一个有有理坐标的点）。

> **【推导】「等价类就是连通分支」与「至多可数」这两句话要补全。**
>
> **（甲）等价类是开集。** 设 $V$ 是一个等价类，$y\in V$。由 $U$ 开，存在 $r>0$ 使球 $B(y,r)\subseteq U$。球是凸的，故对任意 $z\in B(y,r)$，线段 $t\mapsto y+t(z-y)$（$t\in[0,1]$）整段落在 $B(y,r)\subseteq U$ 内，是一条连接 $y$ 与 $z$ 的连续曲线，于是 $z\sim y$，即 $B(y,r)\subseteq V$。故 $V$ 开。
>
> **（乙）等价类也是闭的（在 $U$ 中）。** 设 $y_n\in V$、$y_n\to y\in U$。取球 $B(y,r)\subseteq U$，则某个 $y_n\in B(y,r)$。任取 $z\in B(y,r)$：先沿 $V$ 内的道路从 $x_0$ 走到 $y_n$（若需要），再沿球内直线段从 $y_n$ 走到 $z$，得 $z\sim y_n\sim x_0$，故 $B(y,r)\subseteq V$，特别地 $y\in V$。于是 $V$ 在 $U$ 中闭。
>
> **（丙）等价类 $=$ 连通分支。** 每个等价类是连通的（道路上任意两点可用道路相连，而道路连通 $\Rightarrow$ 连通），且由（甲）（乙）它既开又闭；$U$ 连通时既开又闭的非空子集只能是 $U$ 本身，故连通的开集只有一个等价类。一般情形下 $U$ 被分成互不相交的连通开集之并，这些正是连通分支（极大连通子集）。**所以对开集而言，「道路连通分支」与「连通分支」是同一件事**——这条在一般拓扑空间里不成立，但对 $\mathbb{R}^n$ 的开集成立。
>
> **（丁）可数性。** 每个连通分支非空且开，故含至少一个点；$\mathbb{Q}^n$ 在 $\mathbb{R}^n$ 中稠密，故每个分支含至少一个有有理坐标的点。不同的分支互不相交，于是「每个分支选一个有理点」给出分支集合到 $\mathbb{Q}^n$ 的单射。$\mathbb{Q}^n$ 可数，故分支至多可数。**注意这条对一般拓扑空间不成立**（例如 $\mathbb{R}$ 上的离散拓扑有无穷不可数多个分支），它是 $\mathbb{R}^n$ 的**第二可数性**（存在可数拓扑基）的推论。

**引理 3.9**　$H^0(U)$ 是「在 $U$ 的每个连通分支上取常值」的映射 $U\to\mathbb{R}$ 构成的向量空间。

*证明.* 局部常值函数 $f:U\to\mathbb{R}$ 给出 $U$ 的一个划分：分成互不相交的开集 $f^{-1}(c)$，$c\in\mathbb{R}$。因此 $f:U\to\mathbb{R}$ 局部常值，当且仅当 $f$ 在每个连通分支上是常值。$\square$

> **【推导】把「当且仅当」两边都写出。**
>
> **（$\Leftarrow$）** 设 $f$ 在每个连通分支上为常值。任取 $x\in U$，设 $W$ 是含 $x$ 的分支。由上面的（甲），$W$ 是开集，故 $W$ 是 $x$ 的一个邻域，$f$ 在 $W$ 上恒等于 $f(x)$，即 $f$ 在 $x$ 处局部常值。
>
> **（$\Rightarrow$）** 设 $f$ 局部常值。对每个 $c\in\mathbb{R}$，$f^{-1}(c)$ 是开集（对每个 $x\in f^{-1}(c)$，存在邻域 $V_x$ 使 $f|_{V_x}\equiv f(x)=c$，故 $V_x\subseteq f^{-1}(c)$）。这些 $f^{-1}(c)$ 互不相交且并成 $U$。设 $W$ 是一个连通分支，则
> $$
> W=\bigcup_{c\in\mathbb{R}}\bigl(W\cap f^{-1}(c)\bigr)
> $$
> 是 $W$ 的一族互不相交的开子集（相对于 $W$ 的诱导拓扑）之并。$W$ 连通，故只能有一个非空；即 $f$ 在 $W$ 上为常值。$\square$
>
> **为什么「$f$ 导数全为零 $\Rightarrow$ $f$ 局部常值」也值得写一句**：在 $x$ 处取球 $B(x,r)\subseteq U$，球是凸的，沿直线段用中值定理：对任意 $y\in B(x,r)$，
> $$
> f(y)-f(x)=\int_0^1\frac{\mathrm{d}}{\mathrm{d}t}f\bigl(x+t(y-x)\bigr)\mathrm{d}t=\int_0^1\langle\operatorname{grad}f\bigl(x+t(y-x)\bigr),\,y-x\rangle\,\mathrm{d}t=0 .
> $$
> 故 $f$ 在球上为常值。**注意：这里第一次出现「凸性/星形性」的影子**——「导数零 $\Rightarrow$ 局部常值」是纯粹的局部事实（只需球），但「局部常值 $\Rightarrow$ 整体常值」是拓扑事实（需要连通）。**$H^0$ 把这两件事分开计量：它的元素是「每个分支一个常数」的族。**

> **【补充】超出原书范围：连通分支数作为 $H^0$ 的维数，以及它与相空间的关系。** 用 $\pi_0(U)$ 记 $U$ 的连通分支构成的集合，则
> $$
> \dim_{\mathbb{R}}H^0(U)=\#\pi_0(U),
> $$
> 右端是非负整数或 $+\infty$。**这个数是拓扑的、不是分析的**：它只依赖 $U$ 的连通性，不依赖任何度量。
>
> 对你（读者）的目标来说这不是一句纯拓扑的闲话：微分方程 $\dot x=X(x)$ 的**相空间**若分成若干互不相通的分支，则轨道永远无法跨越分支。$H^0$ 正是「守恒量/不变区域」最粗的不变量。第 7 章还会用它证「$\mathbb{R}^n$ 中球的边界不能收缩到球内」这类事实（若 $\partial B$ 与 $\mathbb{R}^n\setminus\{0\}$ 同伦等价，则 $H^0$ 的维数会给出矛盾）。

> **【例子】三个 $H^0$。**
> - $U=\mathbb{R}^2$：连通，故 $H^0(\mathbb{R}^2)=\mathbb{R}$（所有常函数），$\dim=1$。
> - $U=\mathbb{R}^2\setminus\{0\}$：仍连通（绕开原点即可），故 $H^0=\mathbb{R}$，$\dim=1$。**注意：$H^0$ 看不出这个洞**，它只记录连通性；洞要靠 $H^1$。
> - $U=\{x\in\mathbb{R}^2: \|x\|>1\}\cup\{x\in\mathbb{R}^2: \|x\|<1/2\}$（两个同心环带）：两个分支，$H^0=\mathbb{R}^2$。
> - $U=\mathbb{R}\setminus\{0\}$：两个分支 $(-\infty,0)$ 与 $(0,\infty)$，$H^0=\mathbb{R}^2$。**这个例子说明「$U$ 连通」不能用「$U$ 是区间」来代替**：去掉一点就不连通了。

> **【易错点】** $H^0(U)=\mathbb{R}$ 等价于 $U$ **连通**，不等价于 $U$ 星形、道路连通或凸。连通的开集未必道路连通（一般拓扑空间里可以举反例），但**对 $\mathbb{R}^n$ 的开集，连通 $\Leftrightarrow$ 道路连通**（上面的（丙）），所以在这个语境里三者可以互换。**第 9 章上流形后这个等价要重新检查。**

### 闭形式、恰当形式与上同调类

$\Omega^p(U)$ 中满足 $\mathrm{d}\omega=0$ 的元素称为**闭 $p$ 形式**（closed $p$-form）。$\Omega^p(U)$ 中来自像 $\Omega^{p-1}(U)\subset\Omega^p(U)$ 的元素称为**恰当 $p$ 形式**（exact $p$-form）。因此第 $p$ 个上同调群度量的是「是否每个闭 $p$ 形式都恰当」。这个条件成立当且仅当 $H^p(U)=0$。一个闭 $p$ 形式 $\omega\in\Omega^p(U)$ 给出一个**上同调类**（cohomology class），记作
$$
[\omega]=\omega+\mathrm{d}\Omega^{p-1}(U)\in H^p(U),
$$
且 $[\omega]=[\omega']$ 当且仅当 $\omega-\omega'$ 恰当。一般而言，闭 $p$ 形式的空间与恰当 $p$ 形式的空间都是无穷维的；相反，$H^p(U)$ 通常是有限维的。

> **【译注】** 原文此处有三处小笔误：一、上同调群印成 $H^p(u)$，小写 $u$ 应为大写 $U$；二、「闭 $p$ 形式」的归属写成 $\omega\subset\Omega^p(U)$，应为 $\omega\in\Omega^p(U)$（$\subset$ 是集合包含，不是元素属于）；三、「恰当形式」被说成「$\Omega^{p-1}(U)$ 的像」，严格说应是「$\mathrm{d}:\Omega^{p-1}(U)\to\Omega^p(U)$ 的像」（作为映射的像，而非空间的像）。译文按正确内容给出。
>
> 另外「$H^p(U)$ 通常是有限维的」是一个**需要证明**的定理（对紧流形成立，见第 10 章之后的讨论与 de Rham 定理），不是显然的。对本读者而言更实用的是反过来的信息：**当 $H^p\neq0$ 时，它的维数（贝蒂数）往往很小**，因为拓扑不变量本来就少。

> **【为什么】「闭」与「恰当」这两个名字从哪来？** 它们来自微分方程的术语。「闭」= $\mathrm{d}\omega=0$，是一组**偏微分方程**（对 $\omega=\sum f_I\mathrm{d}x_I$，它是 $\binom{n}{p+1}$ 个方程）；「恰当」= $\omega=\mathrm{d}\eta$，是「存在原形式」。于是 $H^p$ 度量的是「这个一阶偏微分方程组在 $U$ 上是否总是可解」。第 1 章的 $\operatorname{rot}f=0$（闭）与「$f=\operatorname{grad}F$」（恰当）就是 $p=1$ 的情形。**整个 de Rham 理论就是「一阶线性偏微分方程组可解性」的拓扑障碍理论。**

> **【例子】一维的极端情形（重要的反面教材）。** 取 $U=(0,1)$（一个区间），$\omega=f(x)\mathrm{d}x$ 是任意 $1$ 形式。则 $f$ 有原函数 $F(x)=\int_{1/2}^{x}f$，故 $\omega=\mathrm{d}F$ **总是恰当**，于是 $H^1((0,1))=0$。**而 $\Omega^1((0,1))$ 与 $Z^1$ 都是无穷维的**：$f$ 任取。所以「维数大」不等于「上同调大」——$H^1$ 只看「闭但非恰当」的差额，不看总量。这也是为什么 $\dim H^p$ 能成为有用的**拓扑**不变量：它对「加一个恰当形式」「乘一个光滑函数」都不敏感。

### 上同调上的乘法：式 (3)

我们可以定义一个双线性、结合、反交换的乘法
$$
H^p(U)\times H^q(U)\longrightarrow H^{p+q}(U) \qquad (3)
$$
通过令 $[\omega_1][\omega_2]=[\omega_1\wedge\omega_2]$。这是良定义的，因为（设 $\omega_1$ 闭、$\omega_2$ 闭，$p=\deg\omega_1$）
$$
\begin{aligned}
(\omega_1+\mathrm{d}\eta_1)\wedge(\omega_2+\mathrm{d}\eta_2)
&=\omega_1\wedge\omega_2+\mathrm{d}\eta_1\wedge\omega_2+\omega_1\wedge\mathrm{d}\eta_2+\mathrm{d}\eta_1\wedge\mathrm{d}\eta_2\\
&=\omega_1\wedge\omega_2+\mathrm{d}\bigl(\eta_1\wedge\omega_2+(-1)^p\omega_1\wedge\eta_2+\eta_1\wedge\mathrm{d}\eta_2\bigr) .
\end{aligned}
$$

> **【译注】原文这里的中间式有两处笔误：** 第一行印成「$+\mathrm{d}\eta_1\wedge\omega_2+\mathrm{d}\eta_1\wedge\omega_2+\mathrm{d}\eta_1\wedge\mathrm{d}\eta_2$」（$\mathrm{d}\eta_1\wedge\omega_2$ 重复了一次，丢了 $\omega_1\wedge\mathrm{d}\eta_2$）；第二行印成「$\mathrm{d}(\eta_1\wedge\omega_2+(-1)^p\omega_1\wedge\omega_2+\eta_1\wedge\mathrm{d}\eta_2)$」（第二个因子应为 $\eta_2$ 而不是 $\omega_2$）。正确的推导见下面的【推导】。

> **【推导】逐项验证「加上恰当形式后，类的乘积不变」。** 记 $p=\deg\omega_1$、$q=\deg\omega_2$。四个展开项逐个处理。
>
> **（甲）$\mathrm{d}\eta_1\wedge\omega_2=\mathrm{d}(\eta_1\wedge\omega_2)$。** 由引理 3.6，
> $$
> \mathrm{d}(\eta_1\wedge\omega_2)=\mathrm{d}\eta_1\wedge\omega_2+(-1)^{p-1}\eta_1\wedge\mathrm{d}\omega_2=\mathrm{d}\eta_1\wedge\omega_2 ,
> $$
> 因为 $\omega_2$ 闭，$\mathrm{d}\omega_2=0$。（记住 $\eta_1$ 是 $(p-1)$ 形式，故符号是 $(-1)^{p-1}$。）
>
> **（乙）$\omega_1\wedge\mathrm{d}\eta_2=(-1)^p\mathrm{d}(\omega_1\wedge\eta_2)$。** 同样由引理 3.6，
> $$
> \mathrm{d}(\omega_1\wedge\eta_2)=\mathrm{d}\omega_1\wedge\eta_2+(-1)^p\omega_1\wedge\mathrm{d}\eta_2=(-1)^p\omega_1\wedge\mathrm{d}\eta_2 ,
> $$
> 因为 $\omega_1$ 闭。两边乘 $(-1)^p$（注意 $(-1)^p\cdot(-1)^p=1$）得（乙）。
>
> **（丙）$\mathrm{d}\eta_1\wedge\mathrm{d}\eta_2=\mathrm{d}(\eta_1\wedge\mathrm{d}\eta_2)$。** 由引理 3.6 并注意 $\mathrm{d}(\mathrm{d}\eta_2)=0$：
> $$
> \mathrm{d}(\eta_1\wedge\mathrm{d}\eta_2)=\mathrm{d}\eta_1\wedge\mathrm{d}\eta_2+(-1)^{p-1}\eta_1\wedge\mathrm{d}^2\eta_2=\mathrm{d}\eta_1\wedge\mathrm{d}\eta_2 .
> $$
>
> 三式相加，括号里就是 $\eta_1\wedge\omega_2+(-1)^p\omega_1\wedge\eta_2+\eta_1\wedge\mathrm{d}\eta_2$。于是乘积只差一个恰当形式，故**上同调类相同**，乘法良定义。$\square$
>
> **反交换性**：由引理 2.8，$\omega_1\wedge\omega_2=(-1)^{pq}\omega_2\wedge\omega_1$，取类即得 $[\omega_1][\omega_2]=(-1)^{pq}[\omega_2][\omega_1]$。**结合性**：外积结合（引理 2.9）逐点传递到类上。**双线性**：外积与取类都是线性的。

> **【为什么】这个乘法为什么重要？** 因为它把 $\bigoplus_p H^p(U)$ 变成一个**分次交换环** $H^*(U)$，而环结构比「每个 $H^p$ 的维数」携带**更多**信息。经典例子：$\dim H^*(S^2)=\dim H^*(S^1\times S^1)=4$，但作为环，$H^*(S^2)$ 有 $[S^2]\smile[S^2]=0$（次数超过维数），而 $H^*(\mathbb{T}^2)$ 有 $[\alpha]\smile[\beta]\neq0$（$\alpha,\beta$ 是两个 $1$ 维类的乘积非零）。**环结构能区分「维数相同的两个空间」。** 对你（读者）的目标，这意味着：相空间的**上同调环**（而不只是贝蒂数）才能完整刻画「洞如何相交」。第 13 章的庞加莱对偶会把「$\smile$」翻译成「子流形的相交数」，那时对动力系统的应用（不变流形的相交障碍）才真正到位。

> **【与后文】** 第 5 章会用迈耶–菲托里斯序列算出 $H^*(\mathbb{R}^2\setminus\{0\})$、$H^*(S^n)$ 的**加法**结构，并在例 5.4 附近真正算出 $H^1(\mathbb{R}^2\setminus\{0\})=\mathbb{R}$；环结构则要等到第 13 章（庞加莱对偶）与第 14 章（$\mathbb{CP}^n$ 的上同调环）。**现在只需记住：(3) 式让 $H^*$ 成为环，而不只是向量空间序列。**
## 3.5 拉回：$\Omega^p$ 是反变函子（定义 3.10，定理 3.12）

我们想把 $U\mapsto H^p(U)$ 做成一个**反变函子**。也就是说，对开集 $U_1\subseteq\mathbb{R}^n$ 与 $U_2\subseteq\mathbb{R}^m$ 之间的光滑映射 $\phi:U_1\to U_2$，要定义一个线性映射
$$
H^p(\phi):H^p(U_2)\longrightarrow H^p(U_1),
$$
使得
$$
H^p(\phi_2\circ\phi_1)=H^p(\phi_1)\circ H^p(\phi_2),\qquad H^p(\mathrm{id})=\mathrm{id}. \qquad (4)
$$
为此先把 $\Omega^*(-)$ 做成反变函子。

> **【为什么】为什么是「反变」？方向为什么反过来？** 这是本节最需要想通的一件事。
>
> 想象 $\phi:U_1\to U_2$ 是一张「把 $U_1$ 映到 $U_2$ 里的地图」，而 $\omega$ 是 $U_2$ 上的一个测量仪。你手上没有 $U_2$ 的点，只有 $U_1$ 的点 $x$ 和它的像 $\phi(x)$。要在 $x$ 处造一台测量仪，唯一的办法是：**把 $U_1$ 处的切向量先送到 $U_2$（用 $D_x\phi$），再让 $\omega(\phi(x))$ 去测它们。** 于是
> $$
> (\phi^*\omega)_x(\xi_1,\ldots,\xi_p):=\omega_{\phi(x)}\bigl(D_x\phi(\xi_1),\ldots,D_x\phi(\xi_p)\bigr).
> $$
> **测量仪往回拉（$\phi^*$），是因为切向量往前推（$D\phi$）。** 这就是「反变」二字的全部内容：$\phi$ 向前，$\phi^*$ 向后。
>
> 反过来说，你为什么**不能**把 $U_1$ 上的形式「推前」到 $U_2$？因为 $\phi$ 可能不是单射：$U_2$ 中一个点可能有多个原像，各自给出不同的测量值，无法统一。**推前需要额外信息（紧支集、定向、度），拉回不需要。** 这是微分形式理论中一条极其实用的不对称性，第 9 章定义流形间的映射时也照此办理。
>
> 还有一个更朴素的理由：复合的顺序。若 $U_1\xrightarrow{\phi_1}U_2\xrightarrow{\phi_2}U_3$，则「先把 $U_3$ 的仪器拉到 $U_1$」有两种做法——一次拉到底，或先拉到 $U_2$ 再拉到 $U_1$。二者必须相等：
> $$
> (\phi_2\circ\phi_1)^*=\phi_1^*\circ\phi_2^* .
> $$
> 注意右边的顺序**反了**：先作用的是 $\phi_2^*$。这正是「反变函子」的定义（式 (4)）。**若你写成 $\phi_2^*\circ\phi_1^*$，量纲都不对：$\phi_1^*$ 吃的是 $U_2$ 上的形式，而 $\phi_2^*$ 的输入是 $U_3$ 上的形式。** 方向是记号的必然结果，不是约定。

**定义 3.10**（拉回）　设 $U_1\subseteq\mathbb{R}^n$、$U_2\subseteq\mathbb{R}^m$ 是开集，$\phi:U_1\to U_2$ 是光滑映射。**诱导同态**（induced morphism）$\Omega^p(\phi):\Omega^p(U_2)\to\Omega^p(U_1)$ 定义为
$$
\Omega^p(\phi)(\omega)_x=\mathrm{Alt}^p(D_x\phi)\circ\omega(\phi(x)),\qquad
\Omega^0(\phi)(\omega)_x=\omega_{\phi(x)} .
$$

通常把 $\Omega^p(\phi)$ 写作 $\phi^*$。注意 (4) 的类似式成立。事实上，
$$
\phi^*(\omega)_x(\xi_1,\ldots,\xi_p)=\omega_{\phi(x)}\bigl(D_x\phi(\xi_1),\ldots,D_x\phi(\xi_p)\bigr),
$$
而由链式法则 $D_x(\psi\circ\phi)=D_{\phi(x)}\psi\circ D_x\phi$（对 $\phi:U_1\to U_2$、$\psi:U_2\to U_3$），容易看出
$$
\Omega^p(\psi\circ\phi)=\Omega^p(\phi)\circ\Omega^p(\psi),\qquad \Omega^p(\mathrm{id}_U)=\mathrm{id}_{\Omega^p(U)} .
$$
还要注意：若 $i:U_1\hookrightarrow U_2$ 是包含映射，则 $\Omega^p(i)(\omega)=\omega\circ i$，因为此时 $D_xi=\mathrm{id}$。

> **【推导】定义 3.10 里那个 $\mathrm{Alt}^p(D_x\phi)$ 是什么？把第 2 章式 (4) 抄过来对一遍。** 第 2 章 2.17 节说过：线性映射 $T:V\to W$ 诱导
> $$
> \mathrm{Alt}^p(T):\mathrm{Alt}^p(W)\to\mathrm{Alt}^p(V),\qquad
> \bigl(\mathrm{Alt}^p(T)(\omega)\bigr)(\xi_1,\ldots,\xi_p)=\omega(T\xi_1,\ldots,T\xi_p).
> $$
> 现在 $T=D_x\phi:\mathbb{R}^n\to\mathbb{R}^m$（注意**方向是 $U_1$ 的切空间到 $U_2$ 的切空间**），故
> $$
> \mathrm{Alt}^p(D_x\phi):\mathrm{Alt}^p(\mathbb{R}^m)\longrightarrow\mathrm{Alt}^p(\mathbb{R}^n),
> $$
> 正好把 $\omega(\phi(x))\in\mathrm{Alt}^p(\mathbb{R}^m)$ 送到 $\mathrm{Alt}^p(\mathbb{R}^n)$ 中的元素。于是 $\phi^*\omega$ 在 $x$ 处的值有了定义，且 $\phi^*\omega:U_1\to\mathrm{Alt}^p(\mathbb{R}^n)$。
>
> **光滑性**：$x\mapsto D_x\phi$ 光滑（$\phi$ 光滑），$x\mapsto\omega(\phi(x))$ 光滑（复合），而 $\mathrm{Alt}^p$ 对自变量是（多）线性的，故复合光滑。因此 $\phi^*\omega\in\Omega^p(U_1)$，定义合法。
>
> **$p=0$ 的例外**：$\mathrm{Alt}^0=\mathbb{R}$，$\mathrm{Alt}^0(D_x\phi)$ 只能是恒同（$\mathbb{R}\to\mathbb{R}$ 的恒等），于是 $(\phi^*f)(x)=f(\phi(x))$，即普通复合。这就是定义里单独写 $\Omega^0(\phi)(\omega)_x=\omega_{\phi(x)}$ 的原因。
>
> **$p=1$ 的显式样子**（最常算的情形）：
> $$
> (\phi^*\omega)_x(\xi)=\omega_{\phi(x)}\bigl(D_x\phi(\xi)\bigr)=\sum_{k=1}^{m}\omega_k(\phi(x))\,\bigl(D_x\phi(\xi)\bigr)_k
> =\sum_{k=1}^{m}\omega_k(\phi(x))\sum_{l=1}^{n}\frac{\partial\phi_k}{\partial x_l}(x)\xi_l ,
> $$
> 即「**把 $\omega$ 的系数复合上 $\phi$，再乘雅可比矩阵**」。这就是微积分里「微分形式换元」的公式。

> **【直观】** 拉回就是「**换坐标**」。若 $\phi$ 是微分同胚，$\phi^*$ 把 $U_2$ 上的测量仪搬到 $U_1$ 上；若 $\phi$ 是一条曲线 $\gamma:(a,b)\to U$，$\gamma^*\omega$ 就是「沿曲线走时，$\omega$ 的读数」——一个 $1$ 形式在区间上，可写成 $g(t)\mathrm{d}t$，而 $g(t)$ 就是「瞬时功率」（例 3.13(i) 会算）。若 $\phi$ 是球坐标/极坐标变换，$\phi^*$ 就是把「$\mathrm{d}x\wedge\mathrm{d}y$」换成「$r\,\mathrm{d}r\wedge\mathrm{d}\theta$」的那台机器（第 10 章积分时天天用）。

> **【例子】把 $n=m=1$、$\phi(t)=t^2$ 的情形算穿。** $\omega=x\,\mathrm{d}x$ 在 $\mathbb{R}$ 上。则 $\phi^*\omega=t^2\,\mathrm{d}(t^2)=t^2\cdot2t\,\mathrm{d}t=2t^3\mathrm{d}t$。而按定义：$(\phi^*\omega)_t(\xi)=\omega_{t^2}(D_t\phi\cdot\xi)=t^2\cdot(2t\xi)=2t^3\xi$。**注意这里 $\phi$ 不是单射（$t$ 与 $-t$ 同像），但拉回照样有定义**——这印证了上面「拉回不需要单射」的说法。

### 例 3.11：常值形式的拉回

**例 3.11**　对常值 $1$ 形式 $\epsilon_i\in\Omega^1(U_2)$，有
$$
\phi^*(\epsilon_i)=\sum_{k=1}^{n}\frac{\partial\phi_i}{\partial x_k}\epsilon_k=\mathrm{d}\phi_i ,
$$
其中 $\phi_i$ 是 $\phi$ 的第 $i$ 个坐标函数。为看出这一点，取 $\zeta\in\mathbb{R}^n$。则
$$
\begin{aligned}
\phi^*(\epsilon_i)(\zeta)
&=\epsilon_i\bigl(D_x\phi(\zeta)\bigr)
=\epsilon_i\Bigl(\sum_{k=1}^{m}\Bigl(\sum_{l=1}^{n}\frac{\partial\phi_k}{\partial x_l}\zeta_l\Bigr)e_k\Bigr)\\
&=\sum_{l=1}^{n}\frac{\partial\phi_i}{\partial x_l}\zeta_l
=\sum_{l=1}^{n}\frac{\partial\phi_i}{\partial x_l}\epsilon_l(\zeta)
=\mathrm{d}\phi_i(\zeta).
\end{aligned}
$$

> **【推导】这个计算的每一步都在做什么。** 第一行是定义 3.10（$p=1$）。第二行：把 $D_x\phi(\zeta)\in\mathbb{R}^m$ 用标准基展开，$D_x\phi$ 的矩阵是雅可比矩阵 $(\partial\phi_k/\partial x_l)$，故第 $k$ 个分量是 $\sum_l(\partial\phi_k/\partial x_l)\zeta_l$。第三行：$\epsilon_i$ 的作用是「取第 $i$ 个坐标」，所以只留下 $k=i$ 的那一项。第四行：认出 $\epsilon_l(\zeta)=\zeta_l$。最后一行：由例 3.3，$\mathrm{d}\phi_i=\sum_l\partial_l\phi_i\,\epsilon_l$。
>
> **结论的读法**：$\phi^*(\epsilon_i)=\mathrm{d}\phi_i$。特别地，当 $\phi$ 是坐标变换（$m=n$）时，**常值形式 $\mathrm{d}y_i$ 的拉回就是新坐标函数的外微分**——这正是「微分形式换元」最常用的形式。

> **【译注】** 原文在此处把指标范围印得混乱（求和上限写成 $n$ 与 $m$ 混用，中间还有一处 $\sum_l(\cdots)$ 漏了外层括号）。约定如下：$\phi:U_1\subseteq\mathbb{R}^n\to U_2\subseteq\mathbb{R}^m$，所以**定义域方向**的指标是 $l=1,\ldots,n$，**值域方向**的指标是 $k,i=1,\ldots,m$。译文按此统一。

### 定理 3.12：拉回保持外积、与 $\mathrm{d}$ 交换

**定理 3.12**　按定义 3.10，我们有

（i）$\phi^*(\omega\wedge\tau)=\phi^*(\omega)\wedge\phi^*(\tau)$；

（ii）$\phi^*(f)=f\circ\phi$，若 $f\in\Omega^0(U_2)$；

（iii）$\mathrm{d}\phi^*(\omega)=\phi^*(\mathrm{d}\omega)$。

反之，若 $\phi':\Omega^*(U_2)\to\Omega^*(U_1)$ 是满足这三条条件的线性映射，则 $\phi'=\phi^*$。

*证明.* 取 $x\in U_1$，$\xi_1,\ldots,\xi_{p+q}\in\mathbb{R}^n$。则
$$
\begin{aligned}
&\phi^*(\omega\wedge\tau)_x(\xi_1,\ldots,\xi_{p+q})
=(\omega\wedge\tau)_{\phi(x)}\bigl(D_x\phi(\xi_1),\ldots,D_x\phi(\xi_{p+q})\bigr)\\
&=\sum_{\sigma}\operatorname{sign}(\sigma)\Bigl[\omega_{\phi(x)}\bigl(D_x\phi(\xi_{\sigma(1)}),\ldots,D_x\phi(\xi_{\sigma(p)})\bigr)\\
&\qquad\qquad\qquad\qquad\cdot\tau_{\phi(x)}\bigl(D_x\phi(\xi_{\sigma(p+1)}),\ldots,D_x\phi(\xi_{\sigma(p+q)})\bigr)\Bigr]\\
&=\sum_{\sigma}\operatorname{sign}(\sigma)\,\phi^*(\omega)_x\bigl(\xi_{\sigma(1)},\ldots,\xi_{\sigma(p)}\bigr)\\
&\qquad\cdot\phi^*(\tau)_x\bigl(\xi_{\sigma(p+1)},\ldots,\xi_{\sigma(p+q)}\bigr)\\
&=\bigl(\phi^*(\omega)_x\wedge\phi^*(\tau)_x\bigr)(\xi_1,\ldots,\xi_{p+q}) .
\end{aligned}
$$
这就在 $p>0$、$q>0$ 时证明了 (i)。若 $p=0$ 或 $q=0$，证明完全类似但更简单。性质 (ii) 已含在 $0$ 次映射 $\phi^*$ 的定义中。所以只剩 (iii)。

先对 $f\in\Omega^0(U_2)$ 证明 $\mathrm{d}\phi^*(f)=\phi^*(\mathrm{d}f)$。我们有
$$
\mathrm{d}f=\sum_{k=1}^{m}\frac{\partial f}{\partial x_k}\epsilon_k=\sum_{k=1}^{m}\frac{\partial f}{\partial x_k}\wedge\epsilon_k ,
$$
其中 $\epsilon_k$ 看作 $\Omega^1(U_2)$ 中取常值 $\epsilon_k$ 的元素。由 (i) 与 (ii) 得
$$
\begin{aligned}
\phi^*(\mathrm{d}f)
&=\sum_{k=1}^{m}\phi^*\Bigl(\frac{\partial f}{\partial x_k}\Bigr)\wedge\phi^*(\epsilon_k)
=\sum_{k=1}^{m}\Bigl(\frac{\partial f}{\partial x_k}\circ\phi\Bigr)\wedge\Bigl(\sum_{l=1}^{n}\frac{\partial\phi_k}{\partial x_l}\epsilon_l\Bigr)\\
&=\sum_{k=1}^{m}\sum_{l=1}^{n}\Bigl(\frac{\partial f}{\partial x_k}\circ\phi\Bigr)\Bigl(\frac{\partial\phi_k}{\partial x_l}\Bigr)\epsilon_l
=\sum_{l=1}^{n}\Biggl(\sum_{k=1}^{m}\Bigl(\frac{\partial f}{\partial x_k}\circ\phi\Bigr)\frac{\partial\phi_k}{\partial x_l}\Biggr)\epsilon_l\\
&=\sum_{l=1}^{n}\frac{\partial(f\circ\phi)}{\partial x_l}\epsilon_l=\mathrm{d}(f\circ\phi)=\mathrm{d}(\phi^*f).
\end{aligned}
$$
对一般情形 $\omega=f\epsilon_I=f\wedge\epsilon_I$，引理 3.6 给出 $\mathrm{d}\omega=\mathrm{d}f\wedge\epsilon_I$，因为 $\mathrm{d}\epsilon_I=0$。于是
$$
\begin{aligned}
\phi^*(\mathrm{d}\omega)&=\phi^*(\mathrm{d}f)\wedge\phi^*(\epsilon_I)
=\mathrm{d}(\phi^*f)\wedge\phi^*(\epsilon_I)\\
&=\mathrm{d}\bigl(\phi^*f\wedge\phi^*(\epsilon_I)\bigr)=\mathrm{d}(\phi^*\omega).
\end{aligned}
$$
倒数第二个等号用了引理 3.6 与 $\mathrm{d}\phi^*(\epsilon_I)=0$：
$$
\mathrm{d}\phi^*(\epsilon_I)=\mathrm{d}\bigl(\phi^*(\epsilon_{i_1})\wedge\cdots\wedge\phi^*(\epsilon_{i_p})\bigr)
=\sum_{k}(-1)^{k-1}\phi^*(\epsilon_{i_1})\wedge\cdots\wedge\mathrm{d}\phi^*(\epsilon_{i_k})\wedge\cdots\wedge\phi^*(\epsilon_{i_p})=0,
$$
因为由例 3.11 与引理 3.5，$\mathrm{d}\phi^*(\epsilon_{i_k})=0$。$\square$

> **【推导】(i) 的证明里那个求和是什么？** 第二行用的是定义 2.5 的洗牌展开，其中 $\sigma$ 跑遍 $(p,q)$ 洗牌置换 $S(p,q)$；第三行把 $\mathrm{Alt}^p(D_x\phi)$ 的定义（「把每个变元用 $D_x\phi$ 推过去」）代回，认出两个方括号分别是 $\phi^*\omega$ 与 $\phi^*\tau$ 在相应变元上的值；第四行再用一次定义 2.5。**整个证明是「两边都按同一组洗牌展开，逐项对照」**，没有任何创造性。这也说明定理 3.12(i) 的本质是：**$\mathrm{Alt}^p$ 的反变函子性（第 2 章式 (4)）与「逐点定义外积」这件事可以交换次序。**
>
> **$p=0$ 或 $q=0$ 为什么「更简单」？** 此时 $\omega$ 是函数，$(\omega\wedge\tau)=f\tau$，而 $\phi^*(f\tau)=(f\circ\phi)(\phi^*\tau)=\phi^*(f)\wedge\phi^*(\tau)$，一步到位。洗牌集合 $S(0,q)$ 只有一个元素（恒等置换），符号为 $+1$，所以形式上也自动成立。

> **【推导】(iii) 的第一段就是链式法则，逐项对一遍。** 关键在于最后一步：$\sum_k(\partial_kf\circ\phi)(\partial\phi_k/\partial x_l)$ 正是链式法则给出的 $\partial(f\circ\phi)/\partial x_l$。把它写开：
> $$
> \begin{aligned}
\frac{\partial}{\partial x_l}\bigl[f(\phi_1(x),\ldots,\phi_m(x))\bigr]
&=\sum_{k=1}^{m}\frac{\partial f}{\partial y_k}\Big|_{\phi(x)}\cdot\frac{\partial\phi_k}{\partial x_l}(x).
\end{aligned}
> $$
> **所以 (iii) 对 $0$ 形式成立，就是多元链式法则。** 一般情形靠引理 3.6 把 $\mathrm{d}$ 推进外积，而「$\mathrm{d}\phi^*(\epsilon_I)=0$」保证没有多余项。**这里要特别注意：$\mathrm{d}\phi^*(\epsilon_{i_k})=0$ 用的是例 3.11（$\phi^*\epsilon_{i_k}=\mathrm{d}\phi_{i_k}$）与 $\mathrm{d}^2=0$（引理 3.5）。所以 (iii) 的证明真正用到的三件东西是：链式法则、莱布尼茨法则、$\mathrm{d}^2=0$。**

> **【推导】「反之」那半句：为什么三条条件决定了 $\phi'$？** 逻辑与定理 3.7 的同构：设 $\phi'$ 满足 (i)(ii)(iii)。由 (ii)，$\phi'$ 在 $0$ 形式上等于 $\phi^*$。特别地 $\phi'(x_i)=\phi^*x_i=\phi_i$（其中 $x_i$ 是**值域** $U_2$ 上的坐标函数）；由 (iii)，$\phi'(\mathrm{d}x_i)=\mathrm{d}\phi'(x_i)=\mathrm{d}\phi_i=\phi^*(\mathrm{d}x_i)$。再由 (i)，对 $\mathrm{d}x_I=\mathrm{d}x_{i_1}\wedge\cdots\wedge\mathrm{d}x_{i_p}$，
> $$
> \phi'(\mathrm{d}x_I)=\phi'(\mathrm{d}x_{i_1})\wedge\cdots\wedge\phi'(\mathrm{d}x_{i_p})=\phi^*(\mathrm{d}x_I),
> $$
> 最后对 $\omega=f\,\mathrm{d}x_I=f\wedge\mathrm{d}x_I$ 用 (i) 与 (ii)：
> $$
> \phi'(\omega)=\phi'(f)\wedge\phi'(\mathrm{d}x_I)=(f\circ\phi)\wedge\phi^*(\mathrm{d}x_I)=\phi^*(\omega).
> $$
> 由线性，$\phi'=\phi^*$ 在 $\Omega^*(U_2)$ 上成立。$\square$
>
> **一句话总结定理 3.12：拉回是「微分分次代数」之间的同态**（保 $\wedge$、保次数、与 $\mathrm{d}$ 交换），而且被这三条性质唯一确定。**这三条性质就是「DGA 同态」的定义。** 第 18 章算示性类时，「陈类由曲率形式决定」这句话的严格含义正是「$\phi^*$ 与陈–韦伊构造交换」，依据就是本定理。

> **【易错点】** 三个高频错误。
> - **$\phi^*$ 与 $\phi_*$ 不分。** 本书只定义拉回。推前（$\phi_*\omega$）一般不存在；强行定义需要「沿纤维积分」，那是第 10 章的积分理论。
> - **$\mathrm{d}\phi^*=\phi^*\mathrm{d}$ 是「交换」，不是「反交换」。** 拉回是 $0$ 次映射，与 $\mathrm{d}$ 次数无冲突。若你写成 $\mathrm{d}\phi^*=-\phi^*\mathrm{d}$，就是把它当成了奇次映射。
> - **$\phi^*(\mathrm{d}x_I)$ 不是 $\mathrm{d}(\phi^*x_I)$ 的简写，而是同一个东西的两种合法写法。** 由 (iii) 它们相等；用哪种取决于方便。

### 记号 $\mathrm{d}x_I$

下面用起来方便，采用例 3.3 的记号，把（常值）$p$ 形式 $\epsilon_{i_1}\wedge\cdots\wedge\epsilon_{i_p}$ 写成
$$
\mathrm{d}x_I=\mathrm{d}x_{i_1}\wedge\cdots\wedge\mathrm{d}x_{i_p}.
$$
于是任意 $p$ 形式可以写成
$$
\omega(x)=\sum_I\omega_I(x)\,\mathrm{d}x_I ,
$$
而例 3.11 变成：当 $y_i:U_2\to\mathbb{R}$ 是第 $i$ 个坐标函数、$\phi_i=y_i\circ\phi$ 是 $\phi$ 的第 $i$ 个坐标时，
$$
\phi^*(\mathrm{d}y_i)=\mathrm{d}\phi_i ,
$$
参见定理 3.12(ii)(iii)。

> **【译注】** 原文在这里把「$\phi^*(\mathrm{d}y_i)=\mathrm{d}\phi_i$」的来源写成「Example 3.11 becomes」，语气上像是新结论，其实是例 3.11 的改写；译文补上「当 $y_i$ 是第 $i$ 个坐标函数时」这个前提。另外注意 $\mathrm{d}x_I$ 这个记号有**双重身份**：作为常值形式它是 $\epsilon_I$；作为「坐标函数的外积」它是 $\mathrm{d}x_{i_1}\wedge\cdots$。例 3.3 保证二者一致，所以从今往后不再区分。**但请记住：$\mathrm{d}(\mathrm{d}x_I)=0$，因为它是常值形式**（这是引理 3.5 与引理 3.4 反复用到的）。

### 例 3.13、例 3.14：三个必会的具体拉回

**例 3.13**　（i）设 $\gamma:(a,b)\to U$ 是 $U$ 中的光滑曲线，$\gamma=(\gamma_1,\ldots,\gamma_n)$，而
$$
\omega=f_1\mathrm{d}x_1+\cdots+f_n\mathrm{d}x_n
$$
是 $U$ 上的 $1$ 形式。则
$$
\begin{aligned}
\gamma^*(\omega)
&=\gamma^*(f_1)\wedge\gamma^*(\mathrm{d}x_1)+\cdots+\gamma^*(f_n)\wedge\gamma^*(\mathrm{d}x_n)\\
&=\gamma^*(f_1)\,\mathrm{d}(\gamma^*(x_1))+\cdots+\gamma^*(f_n)\,\mathrm{d}(\gamma^*(x_n))\\
&=(f_1\circ\gamma)\,\mathrm{d}\gamma_1+\cdots+(f_n\circ\gamma)\,\mathrm{d}\gamma_n\\
&=\bigl[(f_1\circ\gamma)\gamma_1'+\cdots+(f_n\circ\gamma)\gamma_n'\bigr]\mathrm{d}t\\
&=\langle f(\gamma(t)),\gamma'(t)\rangle\,\mathrm{d}t .
\end{aligned}
$$
这里 $\langle\cdot,\cdot\rangle$ 是通常的内积。与例 1.8 比较。

（ii）设 $\phi:U_1\to U_2$ 是 $\mathbb{R}^n$ 中开集之间的光滑映射。则
$$
\phi^*(\mathrm{d}x_1\wedge\cdots\wedge\mathrm{d}x_n)=\det(D_x\phi)\,\mathrm{d}x_1\wedge\cdots\wedge\mathrm{d}x_n .
$$
事实上，由定理 3.12，
$$
\begin{aligned}
\phi^*(\mathrm{d}x_1\wedge\cdots\wedge\mathrm{d}x_n)
&=\phi^*(\mathrm{d}x_1)\wedge\cdots\wedge\phi^*(\mathrm{d}x_n)=\mathrm{d}\phi^*(x_1)\wedge\cdots\wedge\mathrm{d}\phi^*(x_n)\\
&=\mathrm{d}\phi_1\wedge\cdots\wedge\mathrm{d}\phi_n=\det(D_x\phi)\,\mathrm{d}x_1\wedge\cdots\wedge\mathrm{d}x_n .
\end{aligned}
$$
最后一个等号是引理 2.13 的推论。

> **【推导】(i) 的第三行到第四行：$\mathrm{d}\gamma_i=\gamma_i'\mathrm{d}t$。** 因为 $\gamma_i:(a,b)\to\mathbb{R}$ 是一元函数，$\mathrm{d}\gamma_i=\gamma_i'(t)\mathrm{d}t$（例 3.3 的 $n=1$ 情形）。故 $(f_i\circ\gamma)\mathrm{d}\gamma_i=(f_i\circ\gamma)\gamma_i'\mathrm{d}t$。
>
> **(i) 的读法**：$\gamma^*\omega$ 是区间 $(a,b)$ 上的 $1$ 形式，必可写成 $g(t)\mathrm{d}t$，而 $g(t)=\langle f(\gamma(t)),\gamma'(t)\rangle$。**这说明「拉回」在曲线情形就是「把 $\omega$ 沿曲线取值」**，而第 1 章的线积分 $\int_\gamma\omega:=\int_a^b\langle f(\gamma),\gamma'\rangle\mathrm{d}t$ 正是「$\gamma^*\omega$ 在 $[a,b]$ 上的积分」。第 10 章会把这件事升格为定义：$\int_\gamma\omega:=\int_{(a,b)}\gamma^*\omega$。**例 1.8 的能量积分、例 1.2 的 $2\pi$，都装进这个框架。**

> **【推导】(ii) 的最后一步为什么是「引理 2.13 的推论」？把行列式算出来。** 由例 3.3，
> $$
> \mathrm{d}\phi_i=\sum_{l=1}^{n}\frac{\partial\phi_i}{\partial x_l}\mathrm{d}x_l ,
> $$
> 于是
> $$
> \mathrm{d}\phi_1\wedge\cdots\wedge\mathrm{d}\phi_n
> =\sum_{l_1,\ldots,l_n}\frac{\partial\phi_1}{\partial x_{l_1}}\cdots\frac{\partial\phi_n}{\partial x_{l_n}}
> \,\mathrm{d}x_{l_1}\wedge\cdots\wedge\mathrm{d}x_{l_n}.
> $$
> 右端每一项中，若 $l_1,\ldots,l_n$ 有重复，则 $\mathrm{d}x_{l}\wedge\mathrm{d}x_{l}=0$，该项为零；若互不相同，则 $(l_1,\ldots,l_n)$ 是 $(1,\ldots,n)$ 的一个置换 $\sigma$，且 $\mathrm{d}x_{l_1}\wedge\cdots\wedge\mathrm{d}x_{l_n}=\operatorname{sign}(\sigma)\mathrm{d}x_1\wedge\cdots\wedge\mathrm{d}x_n$（引理 2.2 的反复应用）。于是系数为
> $$
> \sum_{\sigma}\operatorname{sign}(\sigma)\frac{\partial\phi_1}{\partial x_{\sigma(1)}}\cdots\frac{\partial\phi_n}{\partial x_{\sigma(n)}}
> =\det\Bigl(\frac{\partial\phi_i}{\partial x_j}\Bigr)=\det(D_x\phi),
> $$
> 最后一步是行列式的 Leibniz 公式（引理 2.13 正是把它翻译成外积语言）。$\square$
>
> **【为什么】(ii) 极其重要？** 它是「**体积形式的拉回 $=$ 行列式乘体积形式**」，也就是微积分里「换元公式要乘雅可比行列式」的**形式版本**。第 10 章积分流形时，$\int_{\phi(U)}\omega=\int_U\phi^*\omega$ 这条定义之所以自洽（不依赖参数化），全靠 (ii) 提供的这个因子在坐标变换下自动调整。**如果没有定理 3.12(iii)，积分根本无法定义。**

**例 3.14**　若 $\phi:\mathbb{R}^n\times\mathbb{R}\to\mathbb{R}^n$ 由 $\phi(x,t)=\psi(t)x$ 给出，其中 $\psi(t)$ 是光滑实值函数，则
$$
\phi^*(\mathrm{d}x_i)=x_i\psi'(t)\,\mathrm{d}t+\psi(t)\,\mathrm{d}x_i .
$$

> **【译注】** 原文把「其中 $\psi(t)$ 是光滑实值函数」误印成「其中 $\phi(t)$ 是……」，同一句里 $\phi$ 有两种含义，是笔误。
>
> **【推导】一行算完，但要看清「谁对谁求导」。** $\phi$ 的第 $i$ 个坐标函数是 $\phi_i(x,t)=\psi(t)x_i$，故
> $$
> \mathrm{d}\phi_i=\frac{\partial\phi_i}{\partial t}\mathrm{d}t+\sum_{j=1}^{n}\frac{\partial\phi_i}{\partial x_j}\mathrm{d}x_j
=\psi'(t)x_i\,\mathrm{d}t+\psi(t)\,\mathrm{d}x_i ,
> $$
> 而由例 3.11，$\phi^*(\mathrm{d}x_i)=\mathrm{d}\phi_i$。$\square$
>
> **【与后文】这个例子是定理 3.15（庞加莱引理）证明里的核心计算。** 那里取 $\psi$ 是一个在 $t\le0$ 时为 $0$、在 $t\ge1$ 时为 $1$ 的截断函数（式 (5)），于是 $\phi(x,0)=0$（把所有点压到原点）、$\phi(x,1)=x$（恒同）。**拉回 $\phi^*$ 因此把「$U$ 上的形式」变成「$U\times\mathbb{R}$ 上的形式」，而 $\mathrm{d}t$ 前的系数正是「沿射线方向的变化率」——这就是同伦算子的原料。** 请把这条公式记住，下一节立刻要用。

### 上同调层面的拉回

现在可以对光滑映射 $\phi:U_1\to U_2$ 定义线性映射
$$
H^p(\phi):H^p(U_2)\to H^p(U_1),\qquad H^p(\phi)[\omega]=[\Omega^p(\phi)(\omega)]\ (=[\phi^*\omega]).
$$
这个定义不依赖代表元的选取，因为（设 $\mathrm{d}\upsilon=0$ 是另一个代表，即 $\omega-\upsilon$ 恰当）
$$
\phi^*(\omega+\mathrm{d}\upsilon)=\phi^*(\omega)+\phi^*(\mathrm{d}\upsilon)=\phi^*(\omega)+\mathrm{d}\phi^*(\upsilon),
$$
即 $\phi^*\omega$ 与 $\phi^*\upsilon$ 只差一个恰当形式，属于同一个上同调类。又
$$
H^{p+q}(\phi)\bigl([\omega_1][\omega_2]\bigr)=\bigl(H^p(\phi)[\omega_1]\bigr)\bigl(H^q(\phi)[\omega_2]\bigr),
$$
于是 $H^*(\phi):H^*(U_2)\to H^*(U_1)$ 是**分次代数同态**。

> **【译注】** 原文在此把「$\phi^*(\omega+\mathrm{d}\upsilon)=\phi^*(\omega)+\phi^*(\omega)+\mathrm{d}\phi^*(\upsilon)$」印错了（第二项应为 $\phi^*(\mathrm{d}\upsilon)$，且应合并为 $\mathrm{d}\phi^*\upsilon$）。译文按正确内容给出。另外原文把 $H^p(U)$ 的**群**结构与环结构混称，译文统一用「分次代数同态」。
>
> **【推导】函子性 (4) 现在可以逐条验证了。** 设 $U_1\xrightarrow{\phi_1}U_2\xrightarrow{\phi_2}U_3$。
> - **复合**：由定理 3.12 之前的 $\Omega^p(\phi_2\circ\phi_1)=\Omega^p(\phi_1)\circ\Omega^p(\phi_2)$，取上同调类即得
>   $$
>   H^p(\phi_2\circ\phi_1)=H^p(\phi_1)\circ H^p(\phi_2).
>   $$
> - **恒同**：$\mathrm{id}^*=\mathrm{id}$，故 $H^p(\mathrm{id})=\mathrm{id}$。
> - **线性**：$[\omega]\mapsto[\phi^*\omega]$ 是线性映射（商映射与 $\phi^*$ 都线性）。
> - **保积**：上面已验证。
>
> 所以 $H^p$ 是从「欧氏开集 + 光滑映射」范畴到「向量空间 + 线性映射」范畴的**反变函子**；$H^*$ 则是到「分次交换代数」范畴的反变函子。$\square$

> **【为什么】「函子」这个词值得单独强调吗？** 值得，因为**它是「拓扑不变量」这句话的精确含义**。函子性 $H^p(\phi_2\circ\phi_1)=H^p(\phi_1)\circ H^p(\phi_2)$ 有两个直接推论：
> - 若 $\phi$ 是微分同胚（有光滑逆 $\psi$），则 $H^p(\phi)$ 是**同构**：因为 $H^p(\phi)\circ H^p(\psi)=H^p(\mathrm{id})=\mathrm{id}$ 且反向亦然。**于是「微分同胚的空间有同构的上同调」——上同调是微分同胚不变量。**
> - 若两个空间的上同调不同构，它们**不可能**微分同胚。这是上同调作为「不变量」的全部用法：**比较**。
>
> 第 6 章会把「微分同胚」弱化成「同伦等价」，结论仍成立（同伦不变性），那时上同调就成为**同伦型**的不变量——比微分同胚不变量粗，但更容易计算。**这条路线是全书的主线：先有函子性，再有同伦不变性，再有迈耶–菲托里斯，最后才能算。**

> **【易错点】** $H^p(\phi)$ 的方向：它是 $H^p(U_2)\to H^p(U_1)$，与 $\phi$ 反向。写复合时务必 $\phi_2\circ\phi_1\mapsto H^p(\phi_1)\circ H^p(\phi_2)$。**一个记法技巧：把 $H^p(\phi)$ 想成 $\phi^*$，那么「上标星号」自然提示方向反转。**

> **【与后文】** 第 6 章定理 6.7（同伦不变性）会说：若 $\phi,\psi:U_1\to U_2$ 同伦，则 $H^p(\phi)=H^p(\psi)$。它的证明用到的正是本节的两个工具：定理 3.12(iii)（$\mathrm{d}$ 与拉回交换）与同伦算子。**所以本节是第 6 章的技术准备，不只是「记号整理」。**
## 3.6 庞加莱引理：定理 3.15

**定理 3.15**（庞加莱引理，Poincaré's Lemma）　若 $U$ 是**星形**开集，则 $H^p(U)=0$ 对 $p>0$ 成立，且 $H^0(U)=\mathbb{R}$。

> **【译注】** 原文没有写「$U\subseteq\mathbb{R}^n$」，也没有写「$U$ 非空」。两点都要补：星形的定义（定义 1.3）要求存在 $x_0\in U$ 使所有线段落在 $U$ 内，故 $U\neq\varnothing$ 自动成立，$H^0(U)=\mathbb{R}$ 才成立（否则 $H^0=0$）。另外「$H^p(U)=0$」的意思是「每个闭 $p$ 形式都恰当」，不是「没有 $p$ 形式」。

> **【直观】站在原点看，整个 $U$ 是一把「扇子」。** 星形（关于原点）意味着：对每个 $x\in U$ 与每个 $t\in[0,1]$，点 $tx$ 都在 $U$ 内。于是 $U$ 里所有点都能沿**射线**缩到原点，而且缩的过程中不离开 $U$。**庞加莱引理说的就是：既然能把整个空间连续缩成一点，那么「洞」就一个也没有。**
>
> 更具体地图象化 $p=1$：设 $\omega$ 闭。要证 $\omega=\mathrm{d}F$，就得造 $F$。沿射线积分是唯一的办法：
> $$
> F(x)=\int_0^1\omega_{tx}(x)\,\mathrm{d}t=\int_0^1\langle f(tx),x\rangle\mathrm{d}t ,
> $$
> 这正是第 1 章定理 1.4 的公式。**所以定理 3.15 不过是「把定理 1.4 的做法对每个 $p$ 各做一遍，并把它们统一成一个算子」。**
>
> 反过来，$\mathbb{R}^2\setminus\{0\}$ **不是**星形的：没有任何一点能「看到」全部——总有一条射线被原点挡住。而它确实有洞（$H^1=\mathbb{R}$，第 1 章例 1.2 与第 5 章例 5.4）。**星形性是「无洞」的一个可验证的充分条件。**

> **【为什么】为什么「星形」这个条件恰好够用，而「连通」不够？** 因为证明只需要一件事：**存在一族把 $U$ 压到一点的映射，且这族映射对 $x$ 光滑、对 $t$ 光滑，并且 $t=0$ 时的像落在 $U$ 内。** 星形（关于原点）给出的族是
> $$
> \phi(x,t)=\psi(t)x,\qquad \psi(0)=0,\ \psi(1)=1,
> $$
> 它的像是射线段 $\{\psi(t)x:0\le t\le1\}\subseteq U$（星形性保证）。**「连通」给不出这样的族**：连通只保证「存在一条道路」，但道路依赖 $x$，无法保证对 $x$ 光滑，也无法保证「同时」把所有的点压过去。**要的是「一致的收缩」，不是「各自能连到一点」。**
>
> 这个要求在第 6 章会被正式命名为「$U$ 可缩到一点（同伦等价于一点）」，而定理 3.15 会成为「同伦不变性」的一个特例。**星形是可缩的**（这是最容易验证的一类可缩），但可缩不蕴含星形（见本节末【补充】）。所以定理 3.15 的假设比必要的强——这是作者为了「现在就能证明」而付的代价。

### 证明的总体路线

我们可以假设 $U$ 关于原点 $0\in\mathbb{R}^n$ 星形，并希望构造线性算子
$$
S_p:\Omega^p(U)\longrightarrow\Omega^{p-1}(U)
$$
使得
$$
\mathrm{d}S_p+S_{p+1}\mathrm{d}=\mathrm{id}\quad (p>0),\qquad S_1\mathrm{d}=\mathrm{id}-e,
$$
这样的算子立刻蕴含定理：因为对闭 $p$ 形式（$p>0$）有 $\mathrm{d}S_p(\omega)=\omega$，故 $[\omega]=0$；而 $p=0$ 时 $\omega-\omega(0)=S_1\mathrm{d}\omega=0$，故 $\omega$ 必为常数。

> **【为什么】为什么「造一个算子」比「逐个形式造原形式」强？** 两个理由。一、**统一性**：逐个造时，$p=1$ 与 $p=2$ 的公式看起来完全不同（定理 1.4 的 $F$ 与定理 1.6 的 $G$ 差一个叉积），而一旦有了 $S_p$，它们只是同一个公式在两个次数上的取值。二、**可计算性**：$\mathrm{d}S_p+S_{p+1}\mathrm{d}=\mathrm{id}$ 是一个**算子恒等式**，一旦验证，任何具体形式都可以机械地求出原形式，不必每次重新积分。**这正是第 1 章「变魔术的积分」的谜底：它不是魔术，是算子恒等式在低次数上的展开。**
>
> 还要注意这个恒等式的形式：它不是 $\mathrm{d}S_p=\mathrm{id}$，而是 $\mathrm{d}S_p+S_{p+1}\mathrm{d}=\mathrm{id}$。为什么要加第二项？因为 $S_p$ 把 $p$ 形式送到 $(p-1)$ 形式，$\mathrm{d}S_p$ 回到 $p$ 形式，而 $S_{p+1}\mathrm{d}$ 也是 $p$ 形式到 $p$ 形式。**只有两者之和才可能等于恒同**；单看 $\mathrm{d}S_p$，它在闭形式上就等于 $\mathrm{id}$，但在非闭形式上不必。**第二项精确地补偿了「$\omega$ 不闭」的部分。** 这与第 4 章的「链同伦」定义（定义 4.10）逐字一致，见第 4 章注 4.12。

**第一步：先在 $U\times\mathbb{R}$ 上造 $\hat S_p$。**

我们要构造
$$
\hat S_p:\Omega^p(U\times\mathbb{R})\longrightarrow\Omega^{p-1}(U).
$$
$U\times\mathbb{R}$ 上的每个 $\omega\in\Omega^p(U\times\mathbb{R})$ 都可以写成
$$
\omega=\sum_I f_I(x,t)\,\mathrm{d}x_I+\sum_J g_J(x,t)\,\mathrm{d}t\wedge\mathrm{d}x_J ,
$$
其中 $I=(i_1,\ldots,i_p)$、$J=(j_1,\ldots,j_{p-1})$。定义
$$
\hat S_p(\omega)=\sum_J\Bigl(\int_0^1 g_J(x,t)\,\mathrm{d}t\Bigr)\mathrm{d}x_J .
$$

> **【译注】原文这里有两处需要说明。**
>
> 一、原文把分解式写成 $\omega=\sum_I f_I\mathrm{d}x_I+\sum_J g_J\,\mathrm{d}x_J\wedge\mathrm{d}t$，并把 $\hat S_p(\omega)$ 里的系数印成 $g_J(0,t)$（$0$ 应为 $x$）。**$g_J(0,t)$ 显然是错的**：$\hat S_p$ 的输出是 $U$ 上的形式，系数只能是 $x$ 的函数，而对 $t$ 积分后 $t$ 已消去；若真取 $g_J(0,t)$，则输出了一个常数系数，后面的 $\mathrm{d}\hat S_p$ 会恒为零，整个证明崩溃。正确写法是 $g_J(x,t)$。
>
> 二、**分解式里 $\mathrm{d}t$ 的位置决定了符号。** 原文写 $\mathrm{d}x_J\wedge\mathrm{d}t$，但它紧接着的中间计算（第三行那个负号）只有在把 $\mathrm{d}t$ 一律放到**最前面**时才成立。理由是
> $$
> \mathrm{d}t\wedge\mathrm{d}x_J=(-1)^{p-1}\mathrm{d}x_J\wedge\mathrm{d}t ,
> $$
> 两种写法差一个 $(-1)^{p-1}$，而 $\hat S_p$ 取出的是「$\mathrm{d}t$ 前面的那个系数」。若按原文的书写（$\mathrm{d}x_J\wedge\mathrm{d}t$）去抽取，则 $\mathrm{d}\hat S_p$ 与 $\hat S_{p+1}\mathrm{d}$ 中含 $\partial g_J/\partial x_i$ 的两项会**相加**而不是相消，恒等式就不成立了。译文统一采用 $\mathrm{d}t$ 在前的分解，并在下面把这一步的符号写清。

**第二步：计算 $\mathrm{d}\hat S_p+\hat S_{p+1}\mathrm{d}$。**

由定义，
$$
\begin{aligned}
\mathrm{d}\hat S_p(\omega)+\hat S_{p+1}\mathrm{d}(\omega)
&=\sum_{J,i}\Bigl(\int_0^1\frac{\partial g_J(x,t)}{\partial x_i}\mathrm{d}t\Bigr)\mathrm{d}x_i\wedge\mathrm{d}x_J\\
&\qquad+\sum_I\Bigl(\int_0^1\frac{\partial f_I(x,t)}{\partial t}\mathrm{d}t\Bigr)\mathrm{d}x_I\\
&\qquad-\sum_{J,i}\Bigl(\int_0^1\frac{\partial g_J}{\partial x_i}\mathrm{d}t\Bigr)\mathrm{d}x_i\wedge\mathrm{d}x_J\\
&=\sum_I\Bigl(\int_0^1\frac{\partial f_I(x,t)}{\partial t}\mathrm{d}t\Bigr)\mathrm{d}x_I\\
&=\sum_I f_I(x,1)\,\mathrm{d}x_I-\sum_I f_I(x,0)\,\mathrm{d}x_I .
\end{aligned}
$$

**第三步：用截断函数把它拉回 $U$。**

把这个结果用在 $\phi^*(\omega)$ 上，其中
$$
\phi:U\times\mathbb{R}\to U,\qquad \phi(x,t)=\psi(t)x,
$$
而 $\psi(t)$ 是满足下式的光滑函数：
$$
\begin{cases}
\psi(t)=0, & t\le 0,\\
\psi(t)=1, & t\ge 1,\\
0\le\psi(t)\le 1, & \text{otherwise}.
\end{cases} \qquad (5)
$$
定义 $S_p(\omega)=\hat S_p(\phi^*(\omega))$，其中 $\hat S_p:\Omega^p(U\times\mathbb{R})\to\Omega^{p-1}(U)$ 如上。设 $\omega=\sum_I h_I(x)\mathrm{d}x_I$。由例 3.14，
$$
\phi^*(\omega)=\sum_I h_I(\psi(t)x)\,\mathrm{d}\bigl(\psi(t)x_{i_1}\bigr)\wedge\cdots\wedge\mathrm{d}\bigl(\psi(t)x_{i_p}\bigr),
$$

**第四步：认出 $f_I$，收口。**

用上面的记号，我们得到
$$
\sum_I f_I(x,t)\,\mathrm{d}x_I=\sum_I h_I(\psi(t)x)\,\psi(t)^p\,\mathrm{d}x_I .
$$
这意味着
$$
\mathrm{d}S_p(\omega)+S_{p+1}\mathrm{d}\omega=
\begin{cases}
\displaystyle\sum_I h_I(x)\,\mathrm{d}x_I=\omega, & p>0,\\[2mm]
\omega(x)-\omega(0), & p=0 .
\end{cases}
$$
$\square$

> **【推导】第二步里那三行是怎么来的？逐项写开。**
>
> **（甲）$\mathrm{d}\hat S_p(\omega)$。** 记 $G_J(x):=\int_0^1g_J(x,t)\mathrm{d}t$，则 $\hat S_p(\omega)=\sum_JG_J\,\mathrm{d}x_J$，于是
> $$
> \begin{aligned}
> \mathrm{d}\hat S_p(\omega)&=\sum_J\mathrm{d}G_J\wedge\mathrm{d}x_J
> =\sum_{J,i}\frac{\partial G_J}{\partial x_i}\mathrm{d}x_i\wedge\mathrm{d}x_J\\
> &=\sum_{J,i}\Bigl(\int_0^1\frac{\partial g_J}{\partial x_i}\mathrm{d}t\Bigr)\mathrm{d}x_i\wedge\mathrm{d}x_J .
> \end{aligned}
> $$
> 这里「求导与积分交换」是合法的：$g_J$ 在 $[0,1]\times$（紧集）上光滑，故 $\partial_{x_i}g_J$ 连续，可用莱布尼茨积分法则。
>
> **（乙）先把 $\mathrm{d}\omega$ 的「$\mathrm{d}t$ 部分」抽出来。**
> $$
> \mathrm{d}\omega=\sum_I\mathrm{d}f_I\wedge\mathrm{d}x_I+\sum_J\mathrm{d}(g_J\,\mathrm{d}t\wedge\mathrm{d}x_J).
> $$
> 第一项：$\mathrm{d}f_I=\sum_i\partial_{x_i}f_I\,\mathrm{d}x_i+\partial_tf_I\,\mathrm{d}t$，其中含 $\mathrm{d}t$ 的项是 $\sum_I\partial_tf_I\,\mathrm{d}t\wedge\mathrm{d}x_I$，而 $\mathrm{d}t$ 已在最前，系数就是 $\partial_tf_I$。
>
> 第二项要用「$1$ 形式 $\mathrm{d}t$ 从前面穿过」的规则。由 $\mathrm{d}(\alpha\wedge\beta)=\mathrm{d}\alpha\wedge\beta+(-1)^{|\alpha|}\alpha\wedge\mathrm{d}\beta$（这里就是引理 3.6，取 $\alpha=\mathrm{d}t$，$|\alpha|=1$）：
> $$
> \mathrm{d}(\mathrm{d}t\wedge g_J\mathrm{d}x_J)=\mathrm{d}(\mathrm{d}t)\wedge g_J\mathrm{d}x_J-\mathrm{d}t\wedge\mathrm{d}(g_J\mathrm{d}x_J)
> =-\mathrm{d}t\wedge\mathrm{d}(g_J\mathrm{d}x_J),
> $$
> 因为 $\mathrm{d}(\mathrm{d}t)=\mathrm{d}^2t=0$。再把 $\mathrm{d}(g_J\mathrm{d}x_J)=\sum_i\partial_{x_i}g_J\,\mathrm{d}x_i\wedge\mathrm{d}x_J+\partial_tg_J\,\mathrm{d}t\wedge\mathrm{d}x_J$ 代入，第二项中含 $\mathrm{d}t$ 的部分是
> $$
> -\mathrm{d}t\wedge\Bigl(\sum_i\partial_{x_i}g_J\,\mathrm{d}x_i\wedge\mathrm{d}x_J\Bigr)-\mathrm{d}t\wedge\partial_tg_J\,\mathrm{d}t\wedge\mathrm{d}x_J .
> $$
> 最后那个含 $\mathrm{d}t\wedge\mathrm{d}t=0$，故整项为 $-\sum_{J,i}\partial_{x_i}g_J\,\mathrm{d}t\wedge\mathrm{d}x_i\wedge\mathrm{d}x_J$。
>
> **（丙）$\hat S_{p+1}$ 抽出 $\mathrm{d}t$ 前的系数。** 由定义（对 $(p+1)$ 形式用 $\hat S_{p+1}$），
> $$
> \begin{aligned}
> \hat S_{p+1}(\mathrm{d}\omega)
> &=\sum_I\Bigl(\int_0^1\partial_tf_I\,\mathrm{d}t\Bigr)\mathrm{d}x_I\\
> &\qquad-\sum_{J,i}\Bigl(\int_0^1\partial_{x_i}g_J\,\mathrm{d}t\Bigr)\mathrm{d}x_i\wedge\mathrm{d}x_J .
> \end{aligned}
> $$
> **这就是原文第三行那个负号的来源**：它来自（乙）中「$\mathrm{d}t$ 在前的导数要带一个负号」（因为 $\mathrm{d}(\mathrm{d}t\wedge\cdots)=-\mathrm{d}t\wedge\mathrm{d}(\cdots)$）。
>
> **（丁）相加。** （甲）与（丙）的第二项**逐项相同、符号相反**（注意 $\mathrm{d}x_i\wedge\mathrm{d}x_J$ 的顺序在两边一致），故相消；剩下的正是 $\sum_I\bigl(\int_0^1\partial_tf_I\mathrm{d}t\bigr)\mathrm{d}x_I$。再用微积分基本定理：
> $$
> \int_0^1\frac{\partial f_I}{\partial t}(x,t)\,\mathrm{d}t=f_I(x,1)-f_I(x,0).
> $$
> $\square$
>
> **请体会这个证明的结构**：真正的「积分」只发生在一处（对 $t$ 积分），而 $\mathrm{d}t$ 前的系数恰好把「$\mathrm{d}$ 在 $U\times\mathbb{R}$ 上的作用」分解成「沿 $U$ 方向」与「沿 $t$ 方向」，前者与 $\mathrm{d}\hat S_p$ 相消，后者被微积分基本定理收口。**这就是「把空间上的微分方程换成时间轴上的导数」这一招的一般形式。**

> **【推导】第四步：$f_I$ 与 $g_J$ 的显式公式，以及 $t=1,0$ 处取什么值。**
>
> 设 $\omega=\sum_Ih_I(x)\mathrm{d}x_I$。由例 3.14，$\mathrm{d}(\psi(t)x_{i})=\psi(t)\mathrm{d}x_i+\psi'(t)x_i\mathrm{d}t$，记后者为「$\mathrm{d}t$ 项」。把 $p$ 个括号乘开，每乘一个括号，要么取 $\psi\mathrm{d}x_i$（记为「$\mathrm{d}x$ 选择」），要么取 $\psi'x_i\mathrm{d}t$（「$\mathrm{d}t$ 选择」）。
>
> - **全取 $\mathrm{d}x$**：得 $\psi^p\mathrm{d}x_{i_1}\wedge\cdots\wedge\mathrm{d}x_{i_p}=\psi^p\mathrm{d}x_I$。故
>   $$
>   f_I(x,t)=h_I(\psi(t)x)\,\psi(t)^p .
>   $$
> - **只在第 $r$ 个括号取 $\mathrm{d}t$**：得 $\psi^{p-1}\psi'x_{i_r}\,\mathrm{d}x_{i_1}\wedge\cdots\wedge\mathrm{d}x_{i_{r-1}}\wedge\mathrm{d}t\wedge\mathrm{d}x_{i_{r+1}}\wedge\cdots$，把 $\mathrm{d}t$ 移到最前需跨过 $r-1$ 个 $\mathrm{d}x$，符号 $(-1)^{r-1}$。故
>   $$
>   g_{I\setminus\{i_r\}}(x,t)=(-1)^{r-1}h_I(\psi(t)x)\,\psi(t)^{p-1}\psi'(t)\,x_{i_r} .
>   $$
> - **取两个以上 $\mathrm{d}t$**：含 $\mathrm{d}t\wedge\mathrm{d}t=0$，整项为零。
>
> 于是第二步的结论给出（把 $x$ 换成自变量、把 $\phi^*\omega$ 的 $f_I$ 代入）
> $$
> \mathrm{d}S_p(\omega)+S_{p+1}\mathrm{d}\omega=\sum_I\bigl[h_I(\psi(1)x)\psi(1)^p-h_I(\psi(0)x)\psi(0)^p\bigr]\mathrm{d}x_I .
> $$
> 由 (5)：$\psi(1)=1$，故第一项是 $h_I(x)$；$\psi(0)=0$，故第二项是 $h_I(0)\cdot0^p$，当 $p>0$ 时为零（$0^p=0$），当 $p=0$ 时为 $h(x)$ 在 $x=0$ 的取值（因为 $0^0$ 在「空乘积」的意义下取 $1$）。整理即得所要的两种情形。$\square$
>
> **注意 $p=0$ 时的情形要单独看**：此时 $\omega=h$ 是函数，$\hat S_0$ 没有定义（$\Omega^{-1}=0$），所以恒等式退化为 $S_1\mathrm{d}h=h-h(0)$。**这正是微积分基本定理**：
> $$
> \int_0^1\frac{\mathrm{d}}{\mathrm{d}t}h(\psi(t)x)\,\mathrm{d}t=h(\psi(1)x)-h(\psi(0)x)=h(x)-h(0).
> $$

### 同伦算子的显式积分公式

定理 3.15 的证明是「构造 + 验证」，但 $S_p$ 长什么样还不够透明。下面把它写成显式积分。

> **【推导】用换元 $u=\psi(t)$ 把 $S_p$ 化成一个漂亮的积分。** 由上面的显式公式，
> $$
> \begin{aligned}
> S_p(\omega)&=\hat S_p(\phi^*\omega)\\
> &=\sum_I\sum_{r=1}^{p}(-1)^{r-1}\Bigl(\int_0^1h_I(\psi(t)x)\psi(t)^{p-1}\psi'(t)x_{i_r}\,\mathrm{d}t\Bigr)\mathrm{d}x_{I\setminus\{i_r\}} .
> \end{aligned}
> $$
> 令 $u=\psi(t)$，则 $\mathrm{d}u=\psi'(t)\mathrm{d}t$，而 $\psi(0)=0$、$\psi(1)=1$，故
> $$
> \int_0^1h_I(\psi(t)x)\psi(t)^{p-1}\psi'(t)\,\mathrm{d}t=\int_0^1h_I(ux)\,u^{p-1}\,\mathrm{d}u .
> $$
> 于是
> $$
> S_p(\omega)(x)=\int_0^1u^{p-1}\sum_I h_I(ux)\sum_{r=1}^{p}(-1)^{r-1}x_{i_r}\,\mathrm{d}x_{I\setminus\{i_r\}}\,\mathrm{d}u .
> $$
> 记内层求和为 $\iota_x(\omega(ux))$，其中 $\iota_x$ 是**用向量 $x=(x_1,\ldots,x_n)$ 作内乘**（第 2 章术语表的「内乘/缩并」），即对 $\omega(ux)=\sum_Ih_I(ux)\mathrm{d}x_I$ 约定
> $$
> \begin{aligned}
> \iota_x(\mathrm{d}x_{i_1}\wedge\cdots\wedge\mathrm{d}x_{i_p})
> =\sum_{r=1}^{p}(-1)^{r-1}x_{i_r}\,\mathrm{d}x_{i_1}\wedge\cdots\wedge\widehat{\mathrm{d}x_{i_r}}\wedge\cdots\wedge\mathrm{d}x_{i_p} .
> \end{aligned}
> $$
> 于是得到**显式公式**
> $$
> S_p(\omega)(x)=\int_0^1t^{p-1}\,\iota_x\bigl(\omega(tx)\bigr)\,\mathrm{d}t,\qquad p\ge1, \qquad (6)
> $$
> 其中 $\omega(tx):=\sum_Ih_I(tx)\mathrm{d}x_I$ 表示「把系数在 $tx$ 处取值、基 $\mathrm{d}x_I$ 不动」。

> **【推导】权 $t^{p-1}$ 从哪来？——它是链式法则的产物，不是凑的。** 换元时 $\psi(t)^{p-1}\psi'(t)\mathrm{d}t$ 变成 $u^{p-1}\mathrm{d}u$。那个 $\psi^{p-1}$ 来自「$p$ 个括号中有 $p-1$ 个取 $\mathrm{d}x$」（每个贡献一个 $\psi$），$\psi'$ 来自「一个取 $\mathrm{d}t$」。**所以 $t^{p-1}$ 的指数 $p-1$ = 「没取 $\mathrm{d}t$ 的括号个数」。** 这也解释了为什么第 1 章的 $F$（$p=1$）没有 $t$ 的因子（$t^0=1$），而 $G$（$p=2$）有一个 $t$：**次数越高，权的次数越高。**

> **【易错点】把 (6) 里的 $t^{p-1}$ 丢掉，会得到一个**错**的公式。** 这是一个最值得亲手验的反例。取 $U=\mathbb{R}^2$、$\omega=\mathrm{d}x_1\wedge\mathrm{d}x_2$（$p=2$）。
> - 正确公式：$\iota_x(\omega)=\iota_x(\mathrm{d}x_1\wedge\mathrm{d}x_2)=x_1\mathrm{d}x_2-x_2\mathrm{d}x_1$，故
>   $$
>   S_2(\omega)=\int_0^1t\,(x_1\mathrm{d}x_2-x_2\mathrm{d}x_1)\mathrm{d}t=\tfrac12(x_1\mathrm{d}x_2-x_2\mathrm{d}x_1),
>   $$
>   于是 $\mathrm{d}S_2(\omega)=\tfrac12(\mathrm{d}x_1\wedge\mathrm{d}x_2+\mathrm{d}x_1\wedge\mathrm{d}x_2)=\mathrm{d}x_1\wedge\mathrm{d}x_2=\omega$（因为 $\mathrm{d}(-x_2\mathrm{d}x_1)=-\mathrm{d}x_2\wedge\mathrm{d}x_1=+\mathrm{d}x_1\wedge\mathrm{d}x_2$）。
> - 若丢掉 $t$，得 $\tilde S_2(\omega)=x_1\mathrm{d}x_2-x_2\mathrm{d}x_1$，则 $\mathrm{d}\tilde S_2(\omega)=2\,\mathrm{d}x_1\wedge\mathrm{d}x_2=2\omega\ne\omega$。
>
> **所以 $\mathrm{d}S+S\mathrm{d}=\mathrm{id}$ 中的「$\mathrm{id}$」是靠 $t^{p-1}$ 里的 $1/p$ 型因子（这里 $\int_0^1t\,\mathrm{d}t=\tfrac12$ 配上两项各贡献 $1$）凑出来的。少了权，就差一个与次数有关的倍数。** 这条反例请务必亲手算一遍，它是理解同伦算子最快的路。

> **【推导】逐项验证 (6) 在 $p=1,2$ 时确实满足 $\mathrm{d}S+S\mathrm{d}=\mathrm{id}$。**
>
> **$p=1$**：$\omega=\sum_if_i\mathrm{d}x_i$，$\iota_x(\omega(tx))=\sum_if_i(tx)x_i$，故
> $$
> S_1(\omega)(x)=\int_0^1\sum_if_i(tx)x_i\,\mathrm{d}t .
> $$
> 这就是定理 1.4 的 $F$（见下文）。若 $\mathrm{d}\omega=0$，则 $S_1\mathrm{d}\omega=0$，于是 $\mathrm{d}S_1(\omega)=\omega$，即 $\omega=\mathrm{d}F$。**这正是定理 1.4。**
>
> **$p=2$、$n=2$**：$\omega=h\,\mathrm{d}x_1\wedge\mathrm{d}x_2$，则 $S_2(\omega)=x_1H\mathrm{d}x_2-x_2H\mathrm{d}x_1$，其中 $H(x)=\int_0^1t\,h(tx)\mathrm{d}t$。于是
> $$
> \begin{aligned}
> \mathrm{d}S_2(\omega)
> &=\bigl(\partial_1(x_1H)\bigr)\mathrm{d}x_1\wedge\mathrm{d}x_2+\bigl(\partial_2(x_2H)\bigr)\mathrm{d}x_1\wedge\mathrm{d}x_2\\
> &=\bigl(2H+x_1\partial_1H+x_2\partial_2H\bigr)\mathrm{d}x_1\wedge\mathrm{d}x_2 .
> \end{aligned}
> $$
> 另一方面 $\mathrm{d}\omega$ 是 $3$ 形式，在 $\mathbb{R}^2$ 上为零，故 $S_3\mathrm{d}\omega=0$。要证的就是 $2H+x\cdot\nabla H=h$。计算：
> $$
> x\cdot\nabla H=\int_0^1t\cdot t\,(x\cdot\nabla h)(tx)\,\mathrm{d}t=\int_0^1t^2\frac{\mathrm{d}}{\mathrm{d}t}\bigl[h(tx)\bigr]\mathrm{d}t ,
> $$
> 分部积分（$u=t^2$、$\mathrm{d}v=\frac{\mathrm{d}}{\mathrm{d}t}h(tx)\mathrm{d}t$）：
> $$
> \int_0^1t^2\frac{\mathrm{d}}{\mathrm{d}t}h(tx)\mathrm{d}t=\Bigl[t^2h(tx)\Bigr]_0^1-\int_0^12t\,h(tx)\mathrm{d}t=h(x)-2H .
> $$
> 故 $2H+x\cdot\nabla H=h$。**验证完毕。** 注意这一步的实质：**「$2H$」与「$-2H$」相消，剩下 $h(x)$**——而那个 $2$ 恰好来自「$2$ 次形式的两个因子」。$p$ 一般时，$\mathrm{d}S_p$ 会给出 $pH$ 型的项，与分部积分产生的 $-pH$ 相消；**这就是 $t^{p-1}$ 指数必须是 $p-1$ 的深层原因。**

> **【补充】超出原书范围：一般的同伦算子与「链同伦」。** 上面 (6) 可以写成不依赖具体形式的样子：对任何光滑同伦 $H:U\times[0,1]\to V$，定义
> $$
> K(\omega)=\int_0^1\iota_{\partial_t}\bigl(H^*\omega\bigr)\mathrm{d}t ,
> $$
> 则 $H_1^*\omega-H_0^*\omega=\mathrm{d}K\omega+K\mathrm{d}\omega$，其中 $H_t(x)=H(x,t)$。**证明的方法与本节完全一样**：把 $\mathrm{d}$ 在 $U\times[0,1]$ 上分解成「$U$ 方向」与「$t$ 方向」，前者与 $\mathrm{d}K$ 相消，后者由微积分基本定理化成 $t=1$ 与 $t=0$ 的差。定理 3.15 是取 $H(x,t)=\psi(t)x$（$H_0$ 为常映射、$H_1=\mathrm{id}$）的特例。
>
> **这条一般形式就是第 6 章「同伦不变性」的证明核心**：它告诉你「同伦的映射在形式上相差一个 $\mathrm{d}K+K\mathrm{d}$」，于是在上同调层面相等。第 4 章的「链同伦」（定义 4.10）正是这句话的代数版本。**换言之，你现在看到的不是一个定理的证明，而是全书最重要的一条**机制**的第一次出现。** 此处只作定位，第 6 章给出完整陈述。

> **【常见困惑】为什么不干脆取 $\psi(t)=t$？截断函数 (5) 的三个条件各自在干什么？** 三个条件各管一件事。
>
> **一、$\psi(t)=1$ 对 $t\ge1$：保证收口处得到 $\omega$ 本身。** 收口用的是 $f_I(x,1)-f_I(x,0)$，而 $f_I(x,1)=h_I(\psi(1)x)\psi(1)^p$。要它等于 $h_I(x)$，必须 $\psi(1)=1$。**若 $\psi(1)=\lambda\ne1$，则 $S_p$ 只能把 $\omega$ 复原成 $\lambda^p$ 倍，恒等式不成立。**
>
> **二、$\psi(t)=0$ 对 $t\le0$：保证 $t=0$ 处的像落在 $U$ 内，且 $\phi$ 在整个 $U\times\mathbb{R}$ 上有定义。** 若取 $\psi(t)=t$，则 $\phi(x,t)=tx$ 只对 $t\in[0,1]$ 保证在 $U$ 内（星形性只承诺这一段），$t<0$ 时 $tx$ 可能跑出 $U$，$\phi$ 就没有定义了。而 $\hat S_p$ 需要对 $t$ 从 $0$ 积到 $1$，并且要求 $\phi$ 光滑——把 $t\le0$ 的部分压成常映射 $0$（$0\in U$ 是星形中心）就解决了：定义域扩成整个 $U\times\mathbb{R}$，且 $\phi(x,0)=0$ 仍成立。
>
> **三、$0\le\psi\le1$：保证 $t\in[0,1]$ 时 $\psi(t)x$ 仍在 $U$ 内（星形性只对系数在 $[0,1]$ 的倍数承诺），并保证 $\phi$ 光滑。** 若 $\psi$ 取到 $>1$ 的值，$\psi(t)x$ 可能跑出 $U$。
>
> **那为什么算出 (6) 时可以「取 $\psi(t)=t$」？** 因为 (6) 是**换元后的结果**：积分变量从 $t$ 换成了 $u=\psi(t)$，而 $\psi$ 单调地把 $[0,1]$ 映到 $[0,1]$，故换元不改变积分值。**换句话说：$\psi$ 只是「参数化」的作用，(6) 与 $\psi$ 的具体形状无关——这正是为什么庞加莱引理的结论如此干净。** 但在**证明**阶段必须用满足 (5) 的 $\psi$，否则 $\phi$ 的定义域与光滑性都成问题。**这是「技术性假设」与「本质内容」分离的典型例子。**

### 与第 1 章的两个积分构造对账：$S_1=F$，$S_2=G$

现在可以兑现第 1 章的承诺：定理 1.4 的 $F$ 与定理 1.6 的 $G$ **就是** $S_1,S_2$ 在低维的具体样子。

- **$S_1=$ 定理 1.4 的 $F$。** 取 $n=2$，$\omega=f_1\mathrm{d}x_1+f_2\mathrm{d}x_2$。由 (6)（$p=1$，$t^{p-1}=1$）：
  $$
  S_1(\omega)(x)=\int_0^1\iota_x\bigl(\omega(tx)\bigr)\mathrm{d}t=\int_0^1\bigl[x_1f_1(tx)+x_2f_2(tx)\bigr]\mathrm{d}t .
  $$
  这与第 1 章定理 1.4 证明中的 $F$ 逐字相同。而「$\omega$ 闭 $\Rightarrow\omega=\mathrm{d}S_1\omega$」正是「$\operatorname{rot}f=0\Rightarrow f=\operatorname{grad}F$」。
- **$S_2=$ 定理 1.6 的 $G$。** 取 $n=3$，把向量场 $F=(F_1,F_2,F_3)$ 编码成 $2$ 形式（通量形式，见 3.3 节）
  $$
  \omega=F_1\mathrm{d}x_2\wedge\mathrm{d}x_3+F_2\mathrm{d}x_3\wedge\mathrm{d}x_1+F_3\mathrm{d}x_1\wedge\mathrm{d}x_2 .
  $$
  先算内乘：$\iota_x\omega$ 的三个分量分别是
  $$
  F_1(x_2\mathrm{d}x_3-x_3\mathrm{d}x_2)+F_2(x_3\mathrm{d}x_1-x_1\mathrm{d}x_3)+F_3(x_1\mathrm{d}x_2-x_2\mathrm{d}x_1),
  $$
  按「$1$ 形式 ↔ 向量场」的功形式编码，对应的向量正是 $F\times x$（逐分量核对：第一分量 $F_2x_3-F_3x_2=(F\times x)_1$）。故由 (6)（$p=2$，权为 $t$）：
  $$
  S_2(\omega)(x)\longleftrightarrow\int_0^1t\,\bigl(F(tx)\times x\bigr)\mathrm{d}t=\int_0^1F(tx)\times(tx)\,\mathrm{d}t=G(x),
  $$
  最后一步用了 $t(F(tx)\times x)=F(tx)\times(tx)$。**这与定理 1.6 的 $G$ 逐字相同。** 而「$\mathrm{d}\omega=0\Leftrightarrow\operatorname{div}F=0$，$\omega=\mathrm{d}S_2\omega\Leftrightarrow F=\operatorname{rot}G$」正是定理 1.6 的内容。
- **$p=0$：** $S_1\mathrm{d}f=f-f(0)$，即微积分基本定理，也给出 $H^0=\mathbb{R}$。

> **【一个对照表，把三层收编列清楚】**
>
> | 第 1 章 | 第 3 章 | 统一说法 |
> |---|---|---|
> | $\operatorname{grad}$、$\operatorname{rot}$、$\operatorname{div}$ | $\mathrm{d}$ 在 $p=0,1,2$ | 同一个 $\mathrm{d}$ |
> | $\operatorname{rot}\circ\operatorname{grad}=0$、$\operatorname{div}\circ\operatorname{rot}=0$ | $\mathrm{d}^2=0$ | 同一条恒等式 |
> | 定理 1.4 的 $F$、定理 1.6 的 $G$ | $S_1,S_2$ | 同一个同伦算子 |
> | 定理 1.4、1.5、1.6（$U$ 星形时 $H^{1},H^{0},H^{2}$ 的情形） | 定理 3.15 | 同一条庞加莱引理 |
>
> **读法**：第 1 章是「实验报告」，第 3 章是「理论」。实验里三个算子的相似性让人怀疑「背后是一个东西」，理论给出答案：那个东西就是 $\mathrm{d}$；实验里两个积分构造的相似性同样让人怀疑，答案是 $S_p$。**这就是为什么第 1 章要花那么多篇幅手算——不手算，你就看不出该往哪儿抽象。**

> **【例子】三个具体的星形开集，以及一个非星形。**
> - $U=\mathbb{R}^n$：关于原点星形，故 $H^p(\mathbb{R}^n)=0\ (p>0)$、$H^0=\mathbb{R}$。这是最常用的情形。
> - $U$ 是开球 $B(0,r)$ 或开半空间 $\{x_1>0\}$：都星形（关于球心/任一点），结论同上。
> - $U$ 是**非凸**的星形集：例如 $\mathbb{R}^2$ 中「五角星」的内部。它不凸，但关于中心星形，故**仍然** $H^1=0$。**这说明「凸」不是关键，「能一致地缩到一点」才是关键。** 请把这个例子记住：它是「$H^1=0$ 并不意味着 $U$ 凸」的反例。
> - $U=\mathbb{R}^2\setminus\{0\}$：不星形（任何点 $x_0$ 都有一条射线穿过原点，或线段绕过原点时被挡住），实际上 $H^1(U)=\mathbb{R}\ne0$。**这个非零恰好是第 1 章例 1.2 的那个 $2\pi$。**

> **【常见困惑】「星形能不能弱化成道路连通？」** 不能，而且 $\mathbb{R}^2\setminus\{0\}$ 就是反例：它道路连通（任意两点可用绕开原点的折线相连），但 $H^1\ne0$。**道路连通只保证「点与点能连」，庞加莱引理的证明需要的是「整个空间能一致地缩成一点」**——这是强得多的条件。第 6 章会把它精确化为「可缩」（contractible），并证明可缩就够（定理 3.15 的假设可以放宽）。但「道路连通」永远不够，因为 $H^1$ 恰恰度量「绕洞的环路」。
>
> 顺带回答第 1 章遗留的一个问题：定理 1.5 里「$U$ 星形 $\Rightarrow$ $H^0=\mathbb{R}$」这一步，本质上只用到「星形 $\Rightarrow$ 连通」，而连通性对 $H^0$ 已经足够。**所以在 $H^0$ 这一层，星形是浪费的假设；在 $H^1$ 及以上，星形才是必需的。** 这正是「不同次数的上同调度量不同层次的拓扑」的第一个迹象。

> **【补充】超出原书范围：星形、可缩、同伦等价三者的关系。** 三个条件严格递减：
> $$
> \text{convex}\ \Longrightarrow\ \text{star-shaped}\ \Longrightarrow\ \text{contractible}\ \Longrightarrow\ H^p=0\ (p>0).
> $$
> 前两个箭头是定义级别的（凸集关于任一点星形；星形集沿射线缩到 $x_0$）。第三个箭头是第 6 章的同伦不变性。**反过来都不成立。**
> - 星形不必凸：五角星内部。
> - 可缩不必星形：$U=\mathbb{R}^2\setminus\{(t,0):t\ge0\}$（挖掉一条**闭**射线）是开集，用 $z\mapsto\sqrt z$ 可把它同胚地送到右半平面（凸），故可缩；但它不星形——从 $x_0$ 出发到「射线另一侧」的某些点，线段必穿过被挖掉的射线。**注意「挖掉闭射线」与「挖掉一点」完全不同：前者不产生洞（$H^1=0$），后者产生洞（$H^1=\mathbb{R}$）。** 这个对比极其值得记住，它说明「洞」不是「缺了东西」，而是「缺的方式让环路套不住」。
> - $H^p=0\ (p>0)$ 不必可缩：存在所谓「同调球」的空间，上同调与点相同但不同伦等价（例如 Poincaré 同调球面）。**这类例子说明 de Rham 上同调比同伦型粗**——它看不见「基本群」层面的信息。本书不涉及，知道边界在哪儿即可。

> **【补充】超出原书范围：庞加莱引理的「局部」用法与「整体」困难。** 庞加莱引理是**局部**定理：它说「每一点都有一个星形邻域，在其上闭形式都恰当」。于是任何闭形式都**局部**恰当，但整体未必（例 1.2）。**这个「局部恰当、整体不恰当」的落差就是 $H^p$ 的全部内容**，而第 5 章的迈耶–菲托里斯序列正是把「局部数据缝成整体」的标准机器：把 $U$ 覆盖成两块星形开集，二者与它们的交都是星形（若 $U$ 是「两个凸集的并」这类形状），于是三处的 $H^p$ 都已知（大部分为零），长正合序列就给出 $H^p(U)$。**所以庞加莱引理不是终点，而是「计算」的起点：它是迈耶–菲托里斯序列里唯一不需要算的输入。**

### 定理 3.15 的三个直接推论

1. **$\mathbb{R}^n$ 上没有「整体洞」**：$H^p(\mathbb{R}^n)=0\ (p>0)$。特别地，$\mathbb{R}^3$ 上每个无旋场都是梯度场、每个无散场都是旋度场——这就是第 1 章定理 1.5、1.6 的一般形式。
2. **局部形式的整体化障碍是拓扑的**：若 $U$ 星形，则「闭 $\Rightarrow$ 恰当」无障碍；若 $U$ 有洞，障碍由 $H^p(U)$ 度量。
3. **同伦算子的存在性可以「搬运」**：若 $V\subseteq U$ 且 $V$ 星形，则 $V$ 上的闭形式都恰当，且原形式可由 (6) 显式写出。**这使得「在局部构造原形式」成为可执行的计算，而不只是存在性陈述。**

> **【与后文】定理 3.15 在后面被反复使用，至少有四处。**
> - **第 5 章**：迈耶–菲托里斯序列的输入。「$U_1,U_2,U_1\cap U_2$ 都星形 $\Rightarrow$ 它们的 $H^{p>0}=0$」是算 $H^*(S^n)$、$H^*(\mathbb{R}^n\setminus\{0\})$ 的关键。
> - **第 6 章**：同伦不变性的模型。那里的定理会说「同伦的映射诱导相同的上同调映射」，证明就是把 $S_p$ 推广成「沿同伦的积分」。
> - **第 7 章**：布劳威尔不动点定理。证明要用「$\mathbb{R}^n$ 上球面的 $H^{n-1}\ne0$」，其计算依赖「球的内部星形 $\Rightarrow$ 内部无上同调」。
> - **第 9–10 章**：流形上的庞加莱引理（每点的坐标卡是星形的），是「局部」与「整体」分离的技术基础。
>
> **一句话总结本章**：第 1 章问「什么时候闭形式恰当」，第 3 章答「看 $H^p$」，并证明「星形区域上没有障碍」；而「有障碍时障碍长什么样」，要等第 5 章真正算出来。

## 3.7 计算示范，以及两条补充主线

### 3.7.1 完整跑一遍：用同伦算子造出原形式并验算

抽象定理最好的消化方式是完整算一个例子。取 $U=\mathbb{R}^3$（关于原点星形），取第 1 章定理 1.6 之后那个例子里的刚性旋转场 $F(x)=(x_2,-x_1,0)$，它满足 $\operatorname{div}F=0$。按 3.3 节的字典，对应的 $2$ 形式是
$$
\omega=F_1\mathrm{d}x_2\wedge\mathrm{d}x_3+F_2\mathrm{d}x_3\wedge\mathrm{d}x_1+F_3\mathrm{d}x_1\wedge\mathrm{d}x_2
=x_2\,\mathrm{d}x_2\wedge\mathrm{d}x_3-x_1\,\mathrm{d}x_3\wedge\mathrm{d}x_1 .
$$
**第一步：确认 $\omega$ 闭。** 由 $2$ 形式的求导公式，
$$
\mathrm{d}\omega=\Bigl(\frac{\partial F_1}{\partial x_1}+\frac{\partial F_2}{\partial x_2}+\frac{\partial F_3}{\partial x_3}\Bigr)
\mathrm{d}x_1\wedge\mathrm{d}x_2\wedge\mathrm{d}x_3=(0+0+0)\,\mathrm{vol}=0 .
$$
（$\operatorname{div}F=0$）

**第二步：用 (6) 算 $S_2\omega$。** 由 $S_2\omega\leftrightarrow G(x)=\int_0^1F(tx)\times(tx)\,\mathrm{d}t$（3.6 节最后一段），而 $F(tx)=(tx_2,-tx_1,0)$，故
$$
F(tx)\times(tx)=\bigl(-t^2x_1x_3,\ -t^2x_2x_3,\ t^2(x_1^2+x_2^2)\bigr),
$$
积分得
$$
G(x)=\Bigl(-\frac{x_1x_3}{3},\ -\frac{x_2x_3}{3},\ \frac{x_1^2+x_2^2}{3}\Bigr),
\qquad
\eta:=S_2\omega=G_1\mathrm{d}x_1+G_2\mathrm{d}x_2+G_3\mathrm{d}x_3 .
$$
**第三步：验算 $\mathrm{d}\eta=\omega$。** 逐系数算（用 $1$ 形式的求导公式，见 3.3 节）：
$$
\begin{aligned}
\mathrm{d}x_1\wedge\mathrm{d}x_2:\quad &\partial_1G_2-\partial_2G_1=-\frac{x_3}{3}+\frac{x_3}{3}=0,\\
\mathrm{d}x_2\wedge\mathrm{d}x_3:\quad &\partial_2G_3-\partial_3G_2=\frac{2x_2}{3}+\frac{x_2}{3}=x_2,\\
\mathrm{d}x_3\wedge\mathrm{d}x_1:\quad &\partial_3G_1-\partial_1G_3=-\frac{x_1}{3}-\frac{2x_1}{3}=-x_1 .
\end{aligned}
$$
三个系数依次是 $0,x_2,-x_1$，与 $F=(x_2,-x_1,0)$ 的编码完全一致，故 $\mathrm{d}\eta=\omega$。**同时这也验证了定理 1.6：$\operatorname{rot}G=F$。**

> **【推导】为什么 $\frac13$ 会出现？它从哪里来？** 它来自权 $t^{p-1}=t$ 与 $F$ 的一次齐次性：$F(tx)=tF(x)$，故 $F(tx)\times(tx)=t^2(F(x)\times x)$，而 $\int_0^1t^2\mathrm{d}t=\frac13$。**一般规律**：若 $\omega=\sum_Ih_I\mathrm{d}x_I$ 的系数 $h_I$ 是 $k$ 次齐次的，则 $S_p\omega$ 的系数是 $\frac{1}{k+p}$ 乘上某个齐次表达式，因为权 $t^{p-1}$ 与齐次性 $t^k$ 相乘给出 $\int_0^1t^{k+p-1}\mathrm{d}t=\frac{1}{k+p}$。**这个「分母 $=k+p$」的规律能让你一眼检查同伦算子的结果是否可能对。**

### 3.7.2 【补充】超出原书范围：de Rham 定理、贝蒂数与 Euler 示性数

到这里你手里有一个**可计算**的不变量 $H^p(U)$，但本书还没告诉你它和「拓扑」的哪一部分对应。补上这一句（本书第 10 章之后才会正式用到）：

**de Rham 定理**：对光滑流形 $M$，de Rham 上同调与以 $\mathbb{R}$ 为系数的奇异上同调自然同构：
$$
H^p_{\mathrm{dR}}(M)\cong H^p_{\mathrm{sing}}(M;\mathbb{R}).
$$
它有两层意思。**好消息**：你在本章用纯分析（外微分）造出的东西，真的等于拓扑学家用单纯形/胞腔算出的东西，所以第 12 章的 $\chi(M)$、第 13 章的庞加莱对偶都可以放心用。**边界**：系数是 $\mathbb{R}$，所以 de Rham 上同调**看不见挠（torsion）**。例如 $\mathbb{RP}^2$ 的整系数同调是 $H_0=\mathbb{Z}$、$H_1=\mathbb{Z}/2$，但实 de Rham 上同调是 $H^0=\mathbb{R},H^1=0,H^2=0$——那个 $\mathbb{Z}/2$ 消失了。**本书只做实的理论，所以这个损失可以接受；但若你的相空间有「挠型」的环路结构，de Rham 上同调测不到它。** 这是读完本书后应当知道的边界。

有了同构，就可以定义
$$
b_p:=\dim_{\mathbb{R}}H^p(M),\qquad \chi(M):=\sum_{p\ge0}(-1)^pb_p .
$$
对 $\mathbb{R}^n$ 中的星形开集，$b_0=1$、$b_{p>0}=0$，故 $\chi=1$（与「可缩」一致）。几个你会反复遇到的例子：$S^1$ 有 $b_0=b_1=1$、$\chi=0$；$S^2$ 有 $b_0=b_2=1$、$\chi=2$；环面 $\mathbb{T}^2$ 有 $b_0=b_2=1,b_1=2$、$\chi=0$。**$\chi$ 是第一个「用一个数概括整体拓扑」的量**，而第 12 章的庞加莱–霍普夫定理会把它与向量场零点绑定：
$$
\sum_{p:\,X(p)=0}\operatorname{ind}(X;p)=\chi(M).
$$
**这就是你的目标的核心公式**：数一数平衡点的指标，就得到相空间的 Euler 示性数；反之，知道 $\chi$ 就知道任何向量场必须有零点。本章的 $H^p$ 是这条公式的**输入端**——不会算 $H^p$，就不认识 $\chi$。

> **【补充】超出原书范围：为什么「$H^p$ 通常有限维」而「闭形式无穷维」不矛盾。** 设 $M$ 是紧流形，可以证明每个上同调类都有唯一一个「调和代表元」（霍奇理论），而调和形式构成有限维空间。于是 $H^p$ 有限维，尽管 $Z^p$ 与 $B^p$ 都无穷维。**直觉**：$B^p$ 也是无穷维的，且「几乎」填满 $Z^p$，差额才有限。这个「差额有限」是椭圆算子正则性的深刻结论（椭圆算子的核与余核有限维），本书不证明，此处只作定位；第 13 章的庞加莱对偶会给出另一种（更代数的）解释：$H^p$ 与 $H^{n-p}$ 同构，而后者由「紧支集」控制。

### 3.7.3 【常见困惑】四问四答

**问一：$H^p$ 是商空间，那到底怎么算出它的维数？** 本章只给了两个极端：星形时为零（定理 3.15），以及 $p=0$ 时等于连通分支数（引理 3.9）。中间情形要靠**正合序列**：把 $U$ 拆成两块已知的空间，用长正合序列把三个 $H^*$ 的维数绑在一个线性方程组里解出来。这正是第 4 章（造机器）与第 5 章（用机器）的内容。**所以本章结束时你「会定义但不太会算」，这是设计好的：先有语言，再有算法。**

**问二：既然 $\operatorname{Ker}\mathrm{d}$ 与 $\operatorname{Im}\mathrm{d}$ 都无穷维，凭什么说 $H^p$ 是「洞的个数」？** 因为「洞」不是「闭形式有多少」，而是「闭形式比恰当形式多多少」。最朴素的类比：整数与偶数都可数，但「整数/偶数」是二元群 $\mathbb{Z}/2$——**商能提取出「无穷减无穷」的有限残余**。$H^p$ 正是这个残余，而它恰好是拓扑不变量。**这也是为什么 3.4 节要强调「闭 $\ne$ 恰当」：商掉恰当形式，剩下的才是拓扑。**

**问三：定义 3.2 里那个 $(-1)^{l-1}$ 到底是「必须这样」还是「习惯」？** 是**必须**，但必须的方式是「为了让三条公理成立」。具体说：符号必须使得「$\xi_i=\xi_{i+1}$ 时相消」（交替性），并且使得 $\mathrm{d}(f\epsilon_I)=\mathrm{d}f\wedge\epsilon_I$（引理 3.4）。前者要求相邻两项符号相反，后者要求符号等于 $(1,p)$ 洗牌置换的符号——两者给出同一个答案 $(-1)^{l-1}$。**若改成 $(-1)^{l}$，你会得到一个「负的 $\mathrm{d}$」：$\mathrm{d}^2=0$ 仍成立、$H^p$ 不变，但莱布尼茨法则的符号会全反，定理 3.7 的唯一性被破坏。** 所以符号的选择等价于「让 $\mathrm{d}$ 成为导子」。

**问四：拉回为什么保 $\wedge$ 却反复合？这两件事矛盾吗？** 不矛盾。$\wedge$ 是**逐点**的代数运算，而「逐点」与「拉回」交换（拉回就是逐点地拉），所以 $\phi^*$ 保 $\wedge$；复合反序则是「方向」的事——$\phi^*$ 把值域上的形式搬到定义域上，两次搬运自然按相反顺序进行。**一句话：$\wedge$ 是「同一处的运算」，复合是「不同处之间的搬运」，两件事互不干涉。**

### 3.7.4 极坐标：一次必会的拉回计算

设 $\phi:(0,\infty)\times(0,2\pi)\to\mathbb{R}^2$ 为 $\phi(r,\theta)=(r\cos\theta,r\sin\theta)$。这是第 10 章积分换元的基础，也是检验你是否真的会用定义 3.10 的试金石。**注意 $\phi$ 不是满射**（漏掉正 $x_1$ 轴上的点），但这不影响拉回。

**（甲）$1$ 形式。** 由例 3.11，$\phi^*(\mathrm{d}x_1)=\mathrm{d}\phi_1=\mathrm{d}(r\cos\theta)=\cos\theta\,\mathrm{d}r-r\sin\theta\,\mathrm{d}\theta$，同理 $\phi^*(\mathrm{d}x_2)=\sin\theta\,\mathrm{d}r+r\cos\theta\,\mathrm{d}\theta$。

**（乙）$2$ 形式。** 用定理 3.12(i) 与 (甲)：
$$
\begin{aligned}
\phi^*(\mathrm{d}x_1\wedge\mathrm{d}x_2)
&=\phi^*(\mathrm{d}x_1)\wedge\phi^*(\mathrm{d}x_2)\\
&=(\cos\theta\,\mathrm{d}r-r\sin\theta\,\mathrm{d}\theta)\wedge(\sin\theta\,\mathrm{d}r+r\cos\theta\,\mathrm{d}\theta)\\
&=\cos\theta\cdot r\cos\theta\;\mathrm{d}r\wedge\mathrm{d}\theta-r\sin\theta\cdot\sin\theta\;\mathrm{d}\theta\wedge\mathrm{d}r\\
&=\bigl(r\cos^2\theta+r\sin^2\theta\bigr)\mathrm{d}r\wedge\mathrm{d}\theta=r\,\mathrm{d}r\wedge\mathrm{d}\theta .
\end{aligned}
$$
（中间用了 $\mathrm{d}\theta\wedge\mathrm{d}r=-\mathrm{d}r\wedge\mathrm{d}\theta$ 与 $\mathrm{d}r\wedge\mathrm{d}r=\mathrm{d}\theta\wedge\mathrm{d}\theta=0$。）

**（丙）与例 3.13(ii) 对账。** $\phi$ 的雅可比矩阵是
$$
D\phi=\begin{pmatrix}\cos\theta&-r\sin\theta\\ \sin\theta&r\cos\theta\end{pmatrix},\qquad \det(D\phi)=r\cos^2\theta+r\sin^2\theta=r ,
$$
故例 3.13(ii) 直接给出 $\phi^*(\mathrm{d}x_1\wedge\mathrm{d}x_2)=r\,\mathrm{d}r\wedge\mathrm{d}\theta$。**两条路一致，这说明「$\mathrm{d}$ 与拉回交换」不是抽象废话：正是它保证「先换元再求体积形式」等于「先求体积形式再换元」，微积分里那个 $r$ 因子因此有了代数解释。**

> **【易错点】** 三个坑。
> - **漏掉 $\det$ 因子**：把 $\phi^*(\mathrm{d}x_1\wedge\mathrm{d}x_2)$ 写成 $\mathrm{d}r\wedge\mathrm{d}\theta$（漏 $r$）。这在计算面积时会错得离谱（圆的面积会算成 $2\pi$ 而不是 $\pi$）。
> - **搞错 $\mathrm{d}\theta$ 的符号方向**：$\mathrm{d}\theta\wedge\mathrm{d}r=-\mathrm{d}r\wedge\mathrm{d}\theta$。这个负号决定了定向；若你希望 $(\mathrm{d}r,\mathrm{d}\theta)$ 是正定向，就必须接受 $(\mathrm{d}\theta,\mathrm{d}r)$ 是负定向。
> - **忘了 $\phi$ 的定义域限制**：$\theta\in(0,2\pi)$ 漏掉一条射线，所以 $\phi^*$ 只能说「在开集上」是形式层面的同构；要谈整体（例如证明 $H^1(\mathbb{R}^2\setminus\{0\})=\mathbb{R}$），必须用两个这样的坐标卡拼接，这正是第 5 章迈耶–菲托里斯序列要做的事。**而那个拼接不上的「差」恰恰就是「$2\pi$」——上同调又一次度量了坐标卡的缝隙。**

### 3.7.5 一点结构上的澄清：$\Omega^p(U)$ 是模，$\mathrm{Alt}^p$ 是空间

最后把三层对象的关系说清，避免后面几章混淆：
- $\mathrm{Alt}^p(\mathbb{R}^n)$ 是**一个**有限维向量空间（第 2 章的对象），$\dim=\binom{n}{p}$。
- $\Omega^p(U)$ 是**函数空间**（映射 $U\to\mathrm{Alt}^p$），无穷维，但它还是 $C^\infty(U,\mathbb{R})$ 上的**模**：可以对形式逐点乘函数，$(f\omega)(x)=f(x)\omega(x)$。**注意「$\Omega^p(U)$ 是模」这句话在流形上才显出威力**（第 9 章：$\Omega^p(M)$ 是 $\Omega^0(M)$-模，而「向量场」也是 $\Omega^0(M)$-模，二者结构不同）。
- $\mathrm{Alt}^p(\mathbb{R}^n)$ 与 $\Omega^p(U)$ 的**维数不同、身份不同**：前者是「一台仪器」，后者是「一族仪器」。**说「$\omega\in\Omega^p(U)$ 是一个 $p$ 形式」，说的是后者；说「$\omega(x)\in\mathrm{Alt}^p$」，说的是前者。** 这个区别在第 9 章定义流形上的形式时会被反复强调（因为流形上「一族仪器」不能简单写成 $M\to\mathrm{Alt}^p$，必须粘起来）。

> **【与后文】** 第 9 章会把 $\Omega^p(U)$ 换成 $\Omega^p(M)$（流形上），第 16 章会把它换成「向量丛取值的 $p$ 形式」$\Omega^p(M;E)$，第 18 章再换成「矩阵值形式」$\Omega^p(M;\mathfrak{gl}(r,\mathbb{C}))$。**但每一层都保持三件事：$\wedge$、$\mathrm{d}$、$\mathrm{d}^2=0$。** 所以本章学的语法永不过时。

## 3.8 两种补充视角，以及本章笔误清单

### 3.8.1 算子视角：$\mathrm{d}=\sum_i\epsilon_i\wedge\partial_i$，而 $\mathrm{d}^2=0$ 是「反对易」

引理 3.5 的证明是「展开 + 配对相消」。还有一种更省力的记账方式，值得掌握，因为它把「$\mathrm{d}^2=0$」变成一句**代数**话。

把 $\epsilon_i\wedge$ 看成一个算子（「左乘 $\epsilon_i$」），把 $\partial_i=\partial/\partial x_i$ 看成另一个算子。由定理 3.7 与例 3.3，在 $\omega=\sum_I\omega_I\mathrm{d}x_I$ 上
$$
\mathrm{d}\omega=\sum_i\mathrm{d}x_i\wedge\partial_i\omega=\sum_i\epsilon_i\wedge\frac{\partial\omega}{\partial x_i},
$$
其中 $\partial_i$ 作用在系数上（对基 $\mathrm{d}x_I$ 求导得零）。于是形式上
$$
\mathrm{d}=\sum_{i=1}^{n}\epsilon_i\wedge\partial_i .
$$
现在算 $\mathrm{d}^2$：注意 $\partial_i$ 与 $\epsilon_j\wedge$ **作用在不同的东西上**——$\partial_i$ 只碰系数，$\epsilon_j\wedge$ 只碰基——所以它们**可交换**；而 $\epsilon_i\wedge\epsilon_j=-\epsilon_j\wedge\epsilon_i$（反交换），$\partial_i\partial_j=\partial_j\partial_i$（可交换）。故
$$
\mathrm{d}^2=\sum_{i,j}\epsilon_i\wedge\partial_i\epsilon_j\wedge\partial_j=\sum_{i,j}\epsilon_i\wedge\epsilon_j\wedge\partial_i\partial_j .
$$
把 $(i,j)$ 与 $(j,i)$ 两项配对：
$$
\epsilon_i\epsilon_j\partial_i\partial_j+\epsilon_j\epsilon_i\partial_j\partial_i=\epsilon_i\epsilon_j\partial_i\partial_j-\epsilon_i\epsilon_j\partial_i\partial_j=0 .
$$
$i=j$ 时 $\epsilon_i\wedge\epsilon_i=0$。**所以 $\mathrm{d}^2=0$ 的根源是一对相反的对称性：外积反交换、偏导可交换。** 这比引理 3.5 的展开更接近本质，也是超对称代数里「费米变量反对易、玻色变量可交换」的同一个机制。**注意这只是记账方式的简化，严格性仍要靠引理 3.5 的逐项验证**（因为「$\epsilon_i\wedge$ 与 $\partial_j$ 可交换」需要说明：它们分别作用在基与系数上，互不干涉）。

### 3.8.2 复形视角：把 $\Omega^*$ 画成一串箭头

把本章的机器画成图，第 4 章的语言就呼之欲出了：
$$
0\longrightarrow\Omega^0(U)\xrightarrow{\ \mathrm{d}\ }\Omega^1(U)\xrightarrow{\ \mathrm{d}\ }\Omega^2(U)
\xrightarrow{\ \mathrm{d}\ }\cdots\xrightarrow{\ \mathrm{d}\ }\Omega^n(U)\longrightarrow0 .
$$
- **$\mathrm{d}^2=0$** 说的是「每个箭头复合下一个箭头得零」，即「前一个像包含于后一个核」。这正是定义 4.2 之前的「链复形」公理。
- **$H^p(U)=\operatorname{Ker}\mathrm{d}/\operatorname{Im}\mathrm{d}$** 说的是「第 $p$ 个箭头的核比上一个箭头的像多出多少」。这正是定义 4.2。
- **「$U$ 星形 $\Rightarrow H^p=0$」** 说的是「这串箭头处处正合」（定义 4.1 之前的「正合」）。于是庞加莱引理可以一句话重述：**星形开集的 de Rham 复形是正合序列。**
- **$H^0=\mathbb{R}$** 说的是「最左边的箭头是单射，且余核是一维」——这正是「序列在 $\Omega^0$ 处正合且 $\operatorname{Ker}\mathrm{d}=\mathbb{R}$」。

> **【与后文】** 第 5 章的迈耶–菲托里斯序列会把这串箭头**纵向**排成三行（对应 $U_1,U_2,U_1\cap U_2$），再用「蛇形追踪」把三行的上同调编成一条长正合序列。**你现在看到的这条水平箭头链，就是那条长序列的来源。** 建议在这一页折个角：第 4 章全章都是为了让你能读懂「纵向三行 + 斜向连接」这张图。

> **【补充】超出原书范围：增广复形与「正合性 $=$ 无洞」的精确含义。** 若把常数 $\mathbb{R}$ 接在最左边，得到**增广 de Rham 复形**
> $$
> 0\longrightarrow\mathbb{R}\longrightarrow\Omega^0(U)\xrightarrow{\ \mathrm{d}\ }\Omega^1(U)\xrightarrow{\ \mathrm{d}\ }\cdots
> $$
> 其中第一个箭头把常数 $\lambda$ 送到常函数 $\lambda$。由引理 3.9，这个箭头是单射、像恰为 $\operatorname{Ker}(\mathrm{d}:\Omega^0\to\Omega^1)$，所以「复形在 $\Omega^0$ 处正合」等价于 $H^0(U)=\mathbb{R}$（即 $U$ 连通）。于是**庞加莱引理可以完全等价地重述为：$U$ 星形时，增广复形是正合序列。**
>
> 这个重述的价值在于它把「拓扑」翻译成了「线性代数的正合性」，从而可以**逐段搬运**：任何保持正合性的操作（例如第 4 章的链映射、第 5 章的长正合序列）都自动保持「无洞」这个结论。**第 5 章算 $H^*(S^n)$ 时，用的正是「增广复形 + 迈耶–菲托里斯」这一套。**

### 3.8.3 本章原文笔误清单（供对照英文原书）

| 位置 | 原文 | 应为 |
|---|---|---|
| 定义 3.1 | $\omega:U\to\mathrm{Alt}^1(\mathbb{R}^n)$ | $\mathrm{Alt}^p(\mathbb{R}^n)$ |
| 定义 3.1 后 | 若 $p=0$ 则 $\mathrm{Alt}^1=\mathbb{R}$ | $\mathrm{Alt}^0=\mathbb{R}$ |
| 例 3.3 | $\mathrm{d}x_i\Omega^1(U)$；$\partial f/\partial x_i\cdot\zeta_1$ | $\mathrm{d}x_i\in\Omega^1(U)$；$\partial f/\partial x_1$ |
| 引理 3.5 标题 | 「is indentity zero」 | identically zero |
| 引理 3.5 后 | $J=(i_1,\ldots,i_r,k,\ldots,i_p)$ | $J=(i_1,\ldots,i_r,k,i_{r+1},\ldots,i_p)$ |
| 定理 3.7 | $\mathrm{d}:\Omega^0(U)\to\Omega^{p+1}(U)$；$f\in\Omega^*(U)$ | $\mathrm{d}:\Omega^p(U)\to\Omega^{p+1}(U)$；$f\in\Omega^0(U)$ |
| 定理 3.7(iii) | $\mathrm{d}\omega_1\wedge\omega_2+(-1)^p\mathrm{d}\omega_1\wedge\mathrm{d}\omega_1$ | $+\;(-1)^p\omega_1\wedge\mathrm{d}\omega_2$ |
| 定理 3.7 证明后 | 「for an open set $V$ in $\mathbb{R}^3$」 | $U$ |
| 式 (3) 后 | $\mathrm{d}\eta_1\wedge\omega_2$ 出现两次；$(-1)^p\omega_1\wedge\omega_2$ | $\omega_1\wedge\mathrm{d}\eta_2$；$(-1)^p\omega_1\wedge\eta_2$ |
| 定义 3.10 | 「is defines by」 | is defined by |
| 定理 3.12 证明 | $D_x(\phi\circ\phi)=D_{\phi(x)}\phi\circ D_x\phi$ | $D_x(\psi\circ\phi)=D_{\phi(x)}\psi\circ D_x\phi$ |
| 定理 3.12(iii) 证明 | $\mathrm{d}f=\sum_{i=k}^{n}\frac{\partial f}{\partial x_k}\epsilon_k$ | $\sum_{k=1}^{m}\frac{\partial f}{\partial x_k}\epsilon_k$ |
| 例 3.14 | 「where $\phi(t)$ is a smooth function」 | $\psi(t)$ |
| 定理 3.15 前 | $\phi^*(\omega+\mathrm{d}v)=\phi^*(\omega)+\phi^*(\omega)+\mathrm{d}\phi^*(v)$ | $\phi^*(\omega)+\mathrm{d}\phi^*(v)$ |
| 定理 3.15 证明 | $\hat S_p(\omega)=\sum(\int_0^1g_J(0,t)\mathrm{d}t)\mathrm{d}x_J$ | $g_J(x,t)$；且分解式应把 $\mathrm{d}t$ 写在前面 |

> **【译注】** 上表只列「影响理解」的错误；纯排版问题（如 $\omega$ 印成 $w$、上标 $p$ 印成 $1$）不一一列举。**如果你手里的英文原书与表中「原文」栏一致，请以「应为」栏为准**；本译本正文已全部按正确内容给出。

---

## 本章小结

- **概念链条**：$k$ 线性与交替（第 2 章）$\to$ 微分 $p$ 形式 $\Omega^p(U)$（定义 3.1，逐点交替型 + 对 $x$ 光滑）$\to$ 外微分 $\mathrm{d}$（定义 3.2，$(-1)^{l-1}$ 的洗牌和）$\to$ $\mathrm{d}$ 的三条公理与唯一性（定理 3.7）$\to$ $\mathrm{d}^2=0$（引理 3.5）与莱布尼茨法则（引理 3.6）$\to$ de Rham 复形（DGA）$\to$ 上同调群 $H^p=\operatorname{Ker}\mathrm{d}/\operatorname{Im}\mathrm{d}$（定义 3.8）$\to$ $H^0=$ 局部常值 $=$ 连通分支数（引理 3.9）$\to$ 环结构 $\smile$（式 (3)）$\to$ 拉回 $\phi^*$（定义 3.10）与三条性质（定理 3.12）$\to$ 反变函子 $H^p$（式 (4)）$\to$ 同伦算子 $S_p$（式 (6)）与 $\mathrm{d}S_p+S_{p+1}\mathrm{d}=\mathrm{id}$ $\to$ **庞加莱引理**（定理 3.15）。
- **必记结论**（请背下来）：
  1. $\mathrm{d}f=\sum_i\partial_if\,\mathrm{d}x_i$，$\mathrm{d}(\mathrm{d}x_I)=0$，$\mathrm{d}^2=0$。
  2. $\mathrm{d}(\omega\wedge\tau)=\mathrm{d}\omega\wedge\tau+(-1)^{\deg\omega}\omega\wedge\mathrm{d}\tau$。
  3. $H^0(U)=\{\text{locally constant functions}\}$，$\dim H^0=\#\pi_0(U)$。
  4. $[\omega]=[\omega']\iff\omega-\omega'$ 恰当；$H^p=0\iff$ 每个闭 $p$ 形式都恰当。
  5. $\phi^*(\omega\wedge\tau)=\phi^*\omega\wedge\phi^*\tau$，$\mathrm{d}\phi^*=\phi^*\mathrm{d}$，$H^p(\phi_2\circ\phi_1)=H^p(\phi_1)\circ H^p(\phi_2)$。
  6. $S_p\omega(x)=\int_0^1t^{p-1}\iota_x(\omega(tx))\mathrm{d}t$，$\mathrm{d}S_p+S_{p+1}\mathrm{d}=\mathrm{id}\ (p>0)$，$S_1\mathrm{d}=\mathrm{id}-e$。
  7. 星形开集：$H^p=0\ (p>0)$，$H^0=\mathbb{R}$。
  8. $\mathbb{R}^3$ 字典：$\mathrm{d}$ 在 $p=0,1,2$ 上分别是 $\operatorname{grad},\operatorname{rot},\operatorname{div}$；$\mathrm{d}^2=0$ 即两条经典恒等式。
- **与下一章的接口**：本章的所有计算都建立在「$\operatorname{Ker}\mathrm{d}/\operatorname{Im}\mathrm{d}$」这个模式上，而**第 4 章要把这个模式抽象成「链复形 + 链映射 + 正合序列」**。具体地：
  - 定义 3.8 的 $H^p$ 成为定义 4.2 的特例（de Rham 复形是一个链复形）；
  - 定理 3.12 的「$\mathrm{d}\phi^*=\phi^*\mathrm{d}$」成为定义 4.2 的「链映射」条件；
  - 定理 3.15 的 $\mathrm{d}S_p+S_{p+1}\mathrm{d}=\mathrm{id}$ 成为定义 4.10 的「链同伦」，并由引理 4.11 一句话推出 $H^p=0$（注 4.12）；
  - 第 5 章的迈耶–菲托里斯序列则是定理 4.9（长正合序列）在 de Rham 复形上的应用。
  **换句话说：本章造好了机器，第 4 章造好了「机器的说明书」，第 5 章开始用说明书真正算出数来。**
