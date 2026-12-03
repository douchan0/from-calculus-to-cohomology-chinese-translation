# 数学记号约定

与[术语表](../../术语表.md)配合使用。正文默认实系数。讨论复向量丛时，纤维可为复向量空间，示性类在本书的 de Rham 表述中仍取实系数；整系数类可能有 de Rham 上同调看不到的挠信息。

| 对象 | 记号与约定 |
|---|---|
| 链复形与上链复形 | $C_n$ 的边界降一次，$C^n$ 的微分升一次，第 4 章把后者也称为「链复形」。各自的链映射均保持次数并与相应微分交换。 |
| 核、像、余核 | $\ker f$、$\operatorname{im} f$、$\operatorname{coker}f=B/\operatorname{im}f$，其中 $f:A\to B$。 |
| 对偶、切空间与余切空间 | $V^*=\operatorname{Hom}(V,\mathbb R)$，$T_xM$、$T_x^*M$。内积给出向量和余向量之间的同构。 |
| 交替形式、外幂与外积 | 有限维实空间上 $\mathrm{Alt}^p(V)\cong\Lambda^p V^*$。$\Lambda^p V$ 由向量生成。外积采用洗牌求和，换为全置换求和须除以 $p!q!$。 |
| 微分形式 | $\Omega^p(M)$ 是 $\Lambda^pT^*M$ 的光滑截面空间。$\mathrm d$ 升一次，$\mathrm d^2=0$。 |
| 拉回与推出 | 光滑 $f:M\to N$ 给出 $D_xf:T_xM\to T_{f(x)}N$ 和 $f^*:\Omega^p(N)\to\Omega^p(M)$。向量场沿一般光滑映射未必能降为目标上的向量场。紧支形式的拉回需要检查支集，例如 $f$ 为真映射时保紧支。 |
| 内乘与李导数 | $(\iota_X\omega)(v_1,\ldots)=\omega(X,v_1,\ldots)$。$\mathcal L_X=\mathrm d\iota_X+\iota_X\mathrm d$，约定用流的拉回求导。 |
| 上同调 | $H^p(M)=Z^p/B^p$。$\omega$ 闭表示 $\mathrm d\omega=0$，恰当表示 $\omega=\mathrm d\eta$，亦译「正合形式」。$[\omega]$ 是类，$\omega$ 是闭代表元。$H_c^p(M)$ 使用紧支复形。 |
| 定向与边界定向 | 正定向标架给出定向。边界采用外向法向量在前。 |
| 联络与曲率 | 本书按 $\nabla e_i=\sum_jA_{ij}\otimes e_j$ 排列，故 $F=\mathrm dA-A\wedge A$。若 $e'=Ge$，则 $A'=(\mathrm dG)G^{-1}+GAG^{-1}$，$F'=GFG^{-1}$。采用输出标号在前的列坐标记法时，矩阵为 $A^t,F^t$，曲率式中二次项取加号。计算普法夫量须先统一指标顺序。和乐描述沿闭路的平行移动。 |
| 主要示性类 | $c_k$ 在次数 $2k$，$p_k$ 在次数 $4k$，秩 $r$ 的有向实丛的 $e$ 在次数 $r$。第 18–19 章给出曲率归一化，第 21 章用托姆类给出任意秩的定义。$\operatorname{ch}$ 为陈特征。 |
| 辛形式与哈密顿向量场 | 取 $\omega=\sum_i\mathrm dq_i\wedge\mathrm dp_i$，$\iota_{X_H}\omega=\mathrm dH$。若记 $\{F,H\}=X_H(F)$，则 $\{F,H\}=\omega(X_F,X_H)$，并有 $\{q_i,p_j\}=\delta_{ij}$。 |
| 度、指标、绕数与环绕数 | 映射的度记 $\deg f$，向量场孤立零点指标是局部归一化的度。绕数用于平面闭曲线绕一点，环绕数亦译连结数，用于两条有向分离闭曲线。纤维丛指局部平凡的映射，霍普夫纤维化是本书的一个实例。 |

第 1 章的二维 $\operatorname{rot}f=\partial_2 f_1-\partial_1 f_2$ 沿用原著。对应的二形式为 $-\operatorname{rot}f\,\mathrm dx_1\wedge\mathrm dx_2$。三维则用标准右手旋度。第 2 章先核对外积，第 3 章再将它逐点用在微分形式上。第 4 章建立连接同态，第 5–6 章使用它及同伦算子。第 10 章的积分定理为第 11–14 章作准备；第 17–19 章学习联络、曲率及示性类，读到分裂原理的证明时转到第 20 章，第 21 章再构造托姆类。
