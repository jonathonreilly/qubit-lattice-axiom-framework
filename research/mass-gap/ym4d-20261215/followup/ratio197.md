# RR197. A posterior bound with both complementary trace powers

26 December 2026 UTC. Working proof on the finite ordinary four-dimensional isotropic pure SU(2) Wilson torus. Use probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$ with $0<\beta<\infty$. We use [PA197 §2](pairs197.md)'s sum over the actual ordered prefix. The cancellation for the first information moment at twice the short length is already in [PI147i (2)](pin147i.md). Below an exponential moment retains the other trace and works for unequal arcs.

## 1. Bound

Let the time length be $H$. Take integers $r,t,B\ge1$ with $r+t+B=H$. Use rows $X=X_0$, $U=X_r$, $Y=X_{r+t}$. For all lengths use the same spatial torus and transfer, including the two spatial half weights, time links integrated and divided by its own Perron value. In this note use **stationary coordinates**. Thus $K_l$ is its $l$-step kernel against the squared normalized Perron function times row Haar, denoted by $\pi$. The kernels are symmetric and stochastic. Write $Z_l=\operatorname{Tr}K_l$, $G_l=\log Z_l$ and
$$
             W=G_{2t}+G_{2B}-2G_H.
$$
Take any privately randomized list $S$ on the arc from $X$ to $U$ with independent coins given the field, or just take $S=U$. Define the random conditional divergence
$$
          D=D_{\rm KL}(\mathcal L(S\mid X,Y)\Vert\mathcal L(S\mid X)).
$$
Then
$$
 \boxed{\quad E e^{D/3}\le e^{W/3},\qquad
 E(D^2+6D)\le W^2+6W,\qquad
 I(U;Y\mid X)\le W .\quad}                                      \tag{1}
$$
In particular $W\ge0$. For $r+t\le H/2$, $W\le G_{2t}-G_H$, and the omitted saving is exactly $G_H-G_{2B}$. Both sides of this comparison use true top normalization. A common static multiplicity cancels. An affine decreasing part of $G$ with slope $-c$ still contributes $2rc$ to $W$.

**Proof.** All integrals below use $\pi$ in each row variable. The triple law is $K_r(X,U)K_t(U,Y)K_B(Y,X)/Z_H$. By screening and data processing, $D\le E[\log(AC)\mid X,Y]$, where the likelihood of $U$ given $X,Y$ against $U$ given $X$ in [PA197 (3)](pairs197.md) is written as
$$
         A=\frac{K_H(X,X)}{K_{H-r}(U,X)},\qquad
         C=\frac{K_t(U,Y)}{K_{r+t}(X,Y)} .
$$
Integrating out $Y$ gives $EA=1$, since $\int K_r(X,U)d\pi(U)=1$. Next condition on $X,Y$ in $E\sqrt C$, applying Jensen to the concave square root. The posterior density of $U$ here is $K_r K_t/K_{r+t}$. The factor $K_{r+t}$ in the $X,Y$ marginal cancels the full denominator **after** taking the root. Thus
$$
 E\sqrt C\le\frac1{Z_H}\iint K_B(Y,X)
       \left(\int K_r(X,U)K_t(U,Y)^2d\pi(U)\right)^{1/2}d\pi(X)d\pi(Y)
       \le\frac{\sqrt{Z_{2B}Z_{2t}}}{Z_H}.
$$
The last step is Cauchy in $X,Y$ and $\int K_r(X,U)d\pi(X)=1$. Conditional Jensen and Hölder now give
$$
 E e^{D/3}\le E(AC)^{1/3}
       \le (EA)^{1/3}(E\sqrt C)^{2/3}\le e^{W/3}.
$$
Apply the increasing concave $z\mapsto\log^2z+2\log z$ on $z\ge1$ to $e^{D/3}$. This proves the second bound. Take $S=U$ and ordinary log Jensen for the third. The calculation uses no auxiliary independence of $A,C$. In particular the heat on the long side is retained without a pointwise bound on an inverse kernel.

**A further saving.** Put $f(U)=\sqrt{K_{2t}(U,U)}$, $F=K_r f$, $h(X)=K_H(X,X)$ and $b(X)=K_{2B}(X,X)$. One can replace $W$ throughout (1) by the nonnegative quantity
$$
 W_* = 3\log\frac{\int (hb F^2)^{1/3}\,d\pi}{Z_H}
     \le \log\frac{Z_{2B}\|K_r f\|_2^2}{Z_H^2}\le W .             \tag{2}
$$
Indeed $E[Af(U)\mid X]=F(X)$. In the preceding conditional Jensen calculation use $C/f(U)$ in place of $C$ and integrate out $Y$ by Cauchy with $X$ fixed. The second squared norm is now $\int K_r(X,U)K_{2t}(U,U)/f(U)\,d\pi(U)=F(X)$. Thus $E[\sqrt{C/f(U)}\mid X]\le\sqrt{b(X) F(X)}/h(X)$. Conditional Hölder on $(Af)(C/f)$ and integration against the true $X$ marginal $h\,d\pi/Z_H$ give $Ee^{D/3}\le e^{W_*/3}$. The last two inequalities in (2) follow by Hölder and contraction on $L^2(\pi)$. When $f$ is nonconstant the last inequality is strict by simplicity of the Perron state and $r>0$.

## 2. One reflected circle

Take even $H=2j$, $r+t\le j$. In [TS196 §3](stack196.md) keep the initial pin and ordered list through $r$ and reflect by $x\mapsto 2(r+t)-x$ in time. Use the true private signs. Set $l_i=2t+2(r-r_i)$. Then
$$
 \sum_i B_{D_i}(l_i)\le 2W,\qquad
 P_2(2t)=\sum_{i<k} B_{J_{ik}}(l_k)\le\tfrac14(W^2+6W).          \tag{3}
$$
For the first inequality apply [IP191 (3)](offset191.md) to the ordered list. The opposite cut is $X_{r+t-j}$ and each mark keeps its own face. Conditioning further on $X$ and the actual prefix gives the sum of squared posterior drifts, at most $2ED$ by binary Pinsker. The second inequality follows from PA197 (2) and the conditional Bessel and drift bounds below it, giving $P_2\le E(D^2+D)/4$. These steps include $r+t=j$, when the opposite cut already equals the pin. Both lists still use independent private coins. For odd initial gap use the arithmetic mean of the bounds for its two neighboring even gaps if admissible, by [IP191 (4)](offset191.md).

For example, for the original TS196 gap $g=\lfloor j/2\rfloor$ and $r=\lfloor j/4\rfloor$, both neighboring choices of $2t$ when needed have $2t\ge2r$ and $2B\ge H$. Thus $G_{2r}-G_H$ suffices in place of $W$ in (3). This doubles the heat time up to rounding relative to PA197 (1) and preserves the squared dependence at large cost. For the information $Q$ of TS196 (2) itself take $t=g$ in (1), which needs no parity interpolation.

## 3. A nearly full period

On the same sequence and pressure input [TS196 (1)](stack196.md), use its grid with $D_{\rm sp}$ the spatial shortening, $u$ the separating time and $W_{\rm list}$ the temporal span. Select integers
$$
   D_{\rm sp}+W_{\rm list}+m=o(r),\qquad r=o(H),\qquad t=j-r.
$$
This is possible by the grid assumptions. Move the final layer to $r$. In TS196 (5)–(6) both gaps to the pin still exceed $D_{\rm sp}$, the earlier same-site marks remain separated by $4u$, and the list fits a half period. The pressure comparison and $e=o(1)$ are unchanged. Now $W=G_{H-2r}-G_H$. Suppose on one such sequence
$$
               G_{H-2r}-G_H\le L^{\delta+o(1)},\qquad 0\le\delta<3.
$$
At fixed $l/m\to v>0$ use (3) and the log convexity of each residual return between zero and its individual gap. Jensen on the common power yields
$$
 \sqrt{B_F(l)}\le e+
        \min(1,2W/N)^{l/[2(2t+2W_{\rm list})]} .
$$
Indeed each return at zero is at most one and the sum uses only the actual list. Since $2t+2W_{\rm list}\sim H\sim 2C_*m\log L$, the limiting upper for $B_F(l)$ is $\exp[-(3-\delta)v/(2C_*)]$. As in TS196 (8) a matched bounded reading excludes the open band $(0,(3-\delta)/(2C_*))$ by the time difference and then $v\to\infty$. A total match and separate vacuum simplicity would give the norm factor on every orthogonal state after every wait. Neither is established. This longer trace test trades a factor in the certified edge for the later heat time. The first-moment implication uses just PI147i (2) at the half-period cut. The exponential bound above also controls the full pair sum on this geometry.

**Controls.** [Finite tests](ratio197.py) use nonconstant Perron coordinates and both complementary lengths. They test the actual conditional likelihood and a mistaken use of row counting measure. The Maxwell example [MW197](maxwell197.md) shows why a strict power saving needs a separate estimate. No independent or formal verification.
