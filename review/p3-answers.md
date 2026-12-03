# 第 1–3 章自测参考解答

[返回学习检查](29_前三章学习检查.md)

## 第 1 章

1. $x\cdot f(tx) = x_1+2tx_1x_2$，因此 $F=x_1+x_1x_2$，梯度为 $(1+x_2,x_1)$。
2. 两个偏导都是 $(x_2^2-x_1^2)/(x_1^2+x_2^2)^2$。沿 $\gamma(t)=(\cos t,\sin t)$，场值等于 $\gamma'(t)$，内积为 $1$，周期为 $2\pi$。
3. 令 $A(x)=F(tx)$。分量计算得 $\operatorname{rot}(A\times x)=2A+(x\cdot\nabla)A-x\operatorname{div}A$。第一分量由 $\partial_2(A_1x_2-A_2x_1)-\partial_3(A_3x_1-A_1x_3)$ 展开，其余循环换标。故取 $tA\times x$ 时得到 $2tF(tx)+t^2 DF(tx)x$，即 $\frac{\mathrm d}{\mathrm dt}(t^2F(tx))$。积分端点为 $F(x)$ 与零。
4. $W$ 关于原点星形，场闭，定理 1.6 保证存在势；两势之差为常数，所以归一化解唯一。令 $a=x_1^2+x_2^2-1<0$。圆盘内 $F(x_1,x_2,0)=0$，积分 $a/(x_3^2+a^2)$ 得 $F=\arctan(x_3/a)$。

## 第 2 章

1. 系数为行列式 $1\cdot4-2\cdot3=-2$，结果是 $-2e^1\wedge e^2$。
2. 对任意置换先将两个块内的编号各自排成升序，得唯一洗牌 $\sigma$ 与唯一块内置换 $\rho$，原置换为 $\sigma\circ\rho$。块内求值引入 $\operatorname{sgn}\rho$，与置换符号中的同一因子抵消。每个洗牌出现 $p!q!$ 次。
3. $i$ 送标准基到对偶基，$j$ 依次送到 $e^{23}, e^{31}, e^{12}$，故均为同构。若 $v_1=e_1,v_2=e_2$，两边都是 $e^{12}$。循环换标覆盖其余不同基向量，交换顺序两边变号，相等基向量两边为零，再由双线性推广。
4. 取 $\omega=e^{12}+e^{34}$。平方中两个纯平方有重复指标，两个交叉项换序符号为 $(-1)^4=1$，所以 $\omega^2=2e^{1234}\ne0$。

## 第 3 章

1. 二维中以 $f$ 对应零形式、以 $(a,b)$ 对应 $a\,\mathrm dx+b\,\mathrm dy$、以 $g$ 对应 $-g\,\mathrm dx\wedge\mathrm dy$。因此 $\mathrm d(a\,\mathrm dx+b\,\mathrm dy)=(\partial_xb-\partial_ya)\mathrm dx\wedge\mathrm dy$ 正好对应第 1 章旋度。在三维，用标准体积形式 $\mu$，二形式对应 $\iota_X\mu$，三形式对应 $g\mu$。展开外微分分别得到 $\iota_{\operatorname{rot}X}\mu$ 和 $(\operatorname{div}X)\mu$。
2. $z^{-1}\mathrm dz=((x\,\mathrm dx+y\,\mathrm dy)+\mathrm i(x\,\mathrm dy-y\,\mathrm dx))/(x^2+y^2)$。实部是 $\mathrm d\log r$，虚部沿单位圆拉回为 $\mathrm dt$。
3. 系数 $x$ 沿径向变为 $tx$，二形式的同伦算子另外带一个 $t$。得 $S_2\omega=\tfrac x3(x\,\mathrm dy-y\,\mathrm dx)$。求外微分的两项分别给出 $\tfrac{2x}3$ 与 $\tfrac x3$ 倍的面积形式。
4. 取圆心 $(2,0)$、半径 $1/2$ 的圆。形式在右半平面上等于 $\mathrm d\arctan(y/x)$，故这个周期是零。在绕原点的单位圆上积分为 $2\pi$，足以排除全局势。
