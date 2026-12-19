# FP94. How much of the force integrals lies on the scale $d/\beta$?

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof using [CH94](chart94.md), [SI94](signed94.md), [CB66](cubic66.md). Independent check open. The three pressure experiments use different measures.

Use $B=2d$, $V=s^3$, $N=3V$, $S=V/d^3$ on the ordinary SU(2) Wilson circles of [FR62](force62.md), [CI62](circle62.md) and [OP86](opposite86.md). Define four nats-valued functions of **unscaled** unit-sphere heat time $\tau$. All noises are independent.
* $P_F=-\log A(\tau)=N\int_\tau^\infty d_{\rm FR}$ uses the two wirings and their geometric tilt in FR62.
* $P_C=L(\tau)=4N\int_\tau^\infty j_{\rm CI}$ compares the four displays at the quarter turns of the period-$4d$ circle to two independent opposite-display pairs from period $2d$.
* $P_O=Q(\tau)=2N\int_\tau^\infty f_{\rm OP}$ is the information between the heated opposite pair at $0,2d$ and the clean pair at $d,3d$ on the long circle.
* $P_M=I(X_0;U_d)$ uses period $2d$ and heats just its opposite spatial row $X_d$ to $U_d$.

## 1. A part of the two-period integral at every fixed coupling

Write $K(\tau)$ for the information on the **long** circle between the two groups of displays $(0,d)$ and $(2d,3d)$. With $m_\tau$ the first group's law there, and $p_\tau$ the joint law of the two heated opposite rows on the **short** circle,
$$
 \begin{split}
 P_C(\tau)&=K(\tau)+2D(m_\tau\Vert p_\tau),\\
 0\le P_C(\tau)-K(\tau)&\le 2(G_{2d}+G_{6d}-2G_{4d}).             \tag{1}
 \end{split}
$$
Both summands decrease with $\tau$. This follows by the product chain rule and [CP75 (3)](period75.md). Indeed with the normalized transfer $R$, $m_0/p_0=e^{G_{2d}-G_{4d}}R^{3d}(x,y)/R^d(x,y)$, and $\log\int m_0^2/p_0=G_{2d}+G_{6d}-2G_{4d}$. Use Jensen and data processing. In particular the difference of the two positive measures $-dP_C$ and $-dK$ is positive. Its entire mass per site tends to zero at each fixed $\beta>0$ in the spatial-first, then long-period limit since the normalized $G$'s tend to the same residual. This statement is uniform over sets of noise durations. It leaves the measure $-dK$ itself to control.

A separate bound at all sizes is
$$
                         P_F(\tau)\le2P_M(\tau).                   \tag{2}
$$
For the density $p(x,z)$ of the partly heated short pair write $B_*(x,z)=\sqrt{p(x,z)}$ as an integral operator and let $a,b$ be its two **density** marginals' square roots, meaning $a^2=\int p\,dz,\ b^2=\int p\,dx$. Then
$$
 A(\tau)=\operatorname{Tr}(B_*B_*^*)^2
       \ge |\langle a,B_* b\rangle|^4\ge e^{-2P_M(\tau)} .
$$
Expand the trace in four kernels, use the largest singular value with unit test vectors, then Jensen under $p$. This uses only one heat display per short pair.

## 2. Quantitative results on increasing periods

Now impose exactly the joint limit and size conditions of SI94, including $d^4\beta^{-1/3}\log^{2/3}(2\beta)\to0$. Put $t=\tau\beta/d$, $p_*=\pi^2/64$ and define
$$
 \begin{split}
 J(t)&=\frac3{2\pi^2}\int_0^\infty x^2
      \log\frac{\coth x+4tx}{\tanh x+4tx}\,dx,\\
 M(t)&=\frac3{2\pi^2}\int_0^\infty x^2
  \log\frac{[(c+z)^2-a^2]^2}
    {(\coth(x/2)+z)(\tanh(x/2)+z)(\tanh x+z)^2}\,dx,\\
 &\hspace{15mm}c=\coth(2x),\quad a=\cosh x/\sinh(2x),\quad z=4tx .
 \end{split}
$$
We obtain uniformly on the positive half-line including zero
$$
 \boxed{\begin{aligned}
 P_O(td/\beta)/S&=J(t)+o(1),\qquad P_M(td/\beta)/S=J(t)+o(1),\\
 P_F(td/\beta)/S&\le\min(p_*,2J(t))+o(1),\\
 K(td/\beta)/S&=M(t)+o(1),\\
 M(t)-o(1)\ \le\ P_C(td/\beta)/S
                &\le M(t)+\tfrac{34}{81}p_*+o(1).
 \end{aligned}}                                                    \tag{3}
$$
Here $J(0)=p_*$, $M(0)=47p_*/81$ and both functions tend to zero at infinity. The full masses $P_F(0)/S,P_C(0)/S$ tend to $p_*$ by CB66 §4. Hence the following consequences concern the **actual integrals**.

1. All of the alternating force mass has the indicated continuous tail profile. In the geometric tilt, every upper cutoff $\tau/(d/\beta)\to\infty$ exhausts the mass below it. This improves the sufficient $d^3/\beta$ scale of [HC94 §3](capacity94.md) for FR62.
2. In CI62, every scaled interval $[t_1,t_2]$ receives at least $M(t_1)-M(t_2)-o(1)$ in units of $S$, by (1). Given any $\delta>0$, a fixed compact interval **inside** $(0,\infty)$ captures at least the fraction $47/81-\delta$ for all sufficiently late inputs. In particular every median heat duration lies between two positive constant multiples of $d/\beta$. The unassigned fraction may still be as large as $34/81$ by this argument. [GW85](growing85.md) gives the whole CI62 profile and its derivative in a smaller range of growing periods.
3. No assertion on the support or rate at arbitrarily large periods for a single fixed coupling follows from (3).

## 3. Proof of the information limits

Here are details for applying CH94 to several displays, since absolute entropy errors at all spatial frequencies could overwhelm the result. Use $u=2d$ or $4d$, and any two disjoint nonempty groups of the two or four indicated rows. In each group heat any subset for the common duration. Work at fixed $t>0$ or zero. The clean and extended divergence costs are $o(S)$ by CB66 and CH94. Use the displayed transverse coordinates on heated rows and the entire clean charts on clean ones. By CH94 §4 and the root information argument of SI94 §2, omitting noisy seams and conditioning on the root links cost $o(S)$ altogether.

Under the reference at fixed roots one has independent spatial modes. Fix one such mode of frequency $\omega$, collecting the twist on the last step as in SI94. In one colour eigenphase $\phi$ write $A_\phi$ for the $u$-time precision and $C_\phi=A_\phi^{-1}$. Complex phases are counted together for the real plane. For **every nonempty** principal subset $E$ of times,
$$
 \frac{\det (C_\phi)_{E,E}}{\det (C_0)_{E,E}}
   =\frac{\det A_0}{\det A_\phi}
   =\frac{(1-e^{-u\omega})^2}{|1-e^{-u\omega+i\phi}|^2}
   =:b_\phi\le1.                                                  \tag{4}
$$
The first equality uses the complementary minor by Schur elimination. The complement is a collection of paths, so every remaining phase can be gauged off. The second is TP65 §2. For a heated covariance submatrix add $2td$ at each heated diagonal. By expanding those diagonal entries the determinant is a nonnegative weighted sum of the previous principal minors including possibly the empty one. The ratio to identity twist is therefore between $b_\phi$ and one. The Gaussian group information is half the log product of the two group determinants divided by the union determinant. Its deviation from identity twist is bounded in absolute value by $3(-\log b_\phi)/2$. Summing and averaging this estimate costs $o(S)$ by the **clean** determinant price.

For the centered log ratio in (4) of SI94 one may diagonalize the cross covariance after whitening each group separately. A singular value $\rho$ gives one correlated standard normal pair, with information $-\frac12\log(1-\rho^2)$ and centered log moment $-\frac12\log(1-z^2\rho^2)$ at argument $|z|\le1/2$, by the same two-residual calculation. The sum is bounded by $Cz^2 S$ **uniformly in the roots**. Indeed heating can only decrease information, and the clean identity value plus the total bound from (4) is $O(S)$ even at the most adverse phases. The latter bound uses $-\log b_\phi\le2\log\coth(u\omega/2)$. At identity the clean covariances in units $(2\sinh\omega)^{-1}$ have eigenvalues between $\tanh(d\omega/2)$ and $\coth(d\omega/2)$ by the explicit matrices below. The log condition number has an integrable logarithm at zero and exponential decay at infinity as in SI94 §3. Thus the two entropy comparisons of SI94 §2 at $\pm z$, sending $z$ to zero after the size limits, identify the actual information up to $o(S)$ with its identity-twist Gaussian value.

For the short pair at $x=d\omega$ the dimensionless clean covariance has diagonal $\coth x$ and off-diagonal $1/\sinh x$ by summing the exponential images in SI94. The variance given the other end is $\tanh x$. For the long circle the corresponding four-by-four circulant has first row
$$
                 (c,a,1/\sinh(2x),a).
$$
Its eigenvalues are $\coth(x/2),\tanh(x/2),\tanh x,\tanh x$. For the alternating experiment the marginal of the two opposite entries has eigenvalues $\coth x,\tanh x$, whereas given the other two their covariance is $\tanh x$ times identity by separation. Thus both the partly heated short pair and the alternating experiment give the same determinant ratio. For $K$ the marginal of each adjacent pair has eigenvalues $c+a,c-a$. Each heated coordinate adds $4td\sinh\omega$ in these units. The Riemann argument of SI94 §3 gives the integrals in (3), with the clean bound above for domination. All three informations are nonincreasing, so continuity and decay of the limits give uniform convergence as in SI94.

At zero the logarithm in $J$ is $2\log\coth x$. In $M$ it is
$$
       2\log\frac{\sinh(3x)\cosh x}{\sinh^2(2x)}
       =2\{\log(1-e^{-6x})+\log(1+e^{-2x})-2\log(1-e^{-4x})\}.
$$
By integration of the series, $M(0)=\pi^2(-1/108+7/32+1/16)/30=47p_*/81$. This and (1)–(2) finish (3). Using only a small divergence of each law to its own Gaussian approximation would not justify replacing the cross-period divergence by the Gaussian one.
