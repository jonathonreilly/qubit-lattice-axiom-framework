# FB201. Four-point cost for a bounded Wilson cylinder

26 December 2026 UTC. Use [BC201 (1)–(4)](bridge201.md) on the supplied isotropic four-dimensional pure Wilson SU(2) model, with its actual weights, time-link averaging, both spatial half weights and Perron normalization. This extends the signed equilibrium estimate of [EF201 (2)–(3)](outside201.md) to the full bounded cylinders of BC201. It bounds the contribution of all nearby pairs to one sufficient test for BC201 (4). The sum over distant pairs is open.

## 1. A single cylinder

Use BC201's mesh period $u$, slab width $b$ bounded in physical units, kernel $A$ with $|A(x,y)|\le e^{-bH}(x,y)$ for $b>0$, and $s=u-4b$ positive and large enough for the heat traces below. Here $u,b$ are mesh lengths, with no parity constraint. At zero width take a row multiplier of norm at most one. For smooth $\chi$ compactly supported in $(e,E)$, $0<e<E$, form on finite spectral caps
$$
 B_{fd}=\chi(f-d)e^{bd}P_f A P_d,\qquad
 C_{fd}=e^{u(f-d)}B_{fd},\qquad X=CB^*-B^*B .
$$
Both indices are restricted to the same cap. Use the full $\rho_u=e^{-uH}/Z_u$ throughout. The input factor $e^{bd}$ gives **exactly** the accepted weights of BC201 with $g=|\chi|^2\le1$. For increasing caps taken at the block boundaries below, the Hilbert–Schmidt limit satisfies
$$
 Y=\lim X^*\rho_u^{1/2},\qquad
 \boxed{\ \|Y\|_{HS}^2\le C_\chi(1+u)^3 e^{uE}\ }.                  \tag{1}
$$
The constant may depend on $E$ and the upper bound on $b$. No bounded operator obtained by reversing heat on the whole space is assumed.

Group energies into auxiliary blocks $J=[d_J,d_J+1/u)$ starting at zero, different from BC201's fixed bins. Put
$$
 U_J=\|A P_J\|_4,\qquad V_J=e^{-s d_J} U_J^4,\qquad D=A^* A ,
$$
where $\|\cdot\|_4$ is the Schatten fourth norm. With $s_-$ the mesh floor of $s/2$ and $s_+=s-s_-$,
$$
 \sum_J V_J
 \le \exp(1)\operatorname{Tr}(e^{-sH/2}D e^{-sH/2}D)
 \le \exp(1)\operatorname{Tr}(e^{-s_-H}D e^{-s_+H}D)
 \le \exp(1) Z_u .                                                \tag{2}
$$
Expand the first trace in squared entries of $D$. Keep the within-block terms for the first inequality, since $s/u\le1$. For the second, pair each entry with its transpose and use the arithmetic-geometric mean. Now both outer lengths are mesh lengths. Take absolute values around the cycle and dominate each marked kernel by its ordinary unmarked kernel, at total length $s+4b=u$. At $b=0$ the same argument uses the multiplier $|A|^2\le1$. In particular the fractional powers in the middle comparison require no pointwise positivity.

For nonzero blocks,
$$
 \|P_J B P_F\|_4\lesssim e^{b d_F} U_F,\qquad
 \|P_J C P_F\|_4\lesssim e^{u(d_J-d_F)}e^{b d_F}U_F .
$$
The multiplier by $\chi$ costs at most the absolute integral of its inverse Fourier transform by unitary invariance. On each block the diagonal exponentials differ from their endpoint estimates by bounded factors. From input block $I$ to output $J$, Schatten Hölder gives
$$
 \begin{aligned}
 e^{-ud_I}\|P_J B^*P_F B P_I\|_{HS}^2
  &\lesssim e^{u(d_J-d_I)/2}\sqrt{V_J V_I},\\
 e^{-ud_I}\|P_J B P_F C^* P_I\|_{HS}^2
  &\lesssim e^{u(d_I-d_F)} V_F .
 \end{aligned}                                                     \tag{3}
$$
In the first line the two transitions end in $F$. In the second they start in $F$. Hence each exponential is at most a constant times $e^{uE}$. Given any one of the three blocks there are $O(1+u)$ choices for each of the other two. Use Cauchy on the sum over $F$ first, then sum squares over $J,I$ using $2\sqrt{V_J V_I}\le V_J+V_I$. This gives (1) after (2) and division by $Z_u$. The same estimate with the tail of $\sum V_J$ proves convergence, since all three blocks are within $2E+O(1/u)$ of each other. The argument retains just one exponential even for nonsymmetric marked kernels.

## 2. What remains for the two-copy test

For $n=L^{3+o(1)}$ spatial translates on a grid with a bounded number in each unit ball, use $Y_i$ from (1). At a cut $z$ the total accepted mass crossing from $d<z$ to $f\ge z$ equals
$$
 \left\langle\sum_i Y_i,\ \rho_u^{1/2}1_{[z,\infty)}(H)\right\rangle_{HS}.
$$
Indeed $\rho_u C=B\rho_u$ on each cap. Cyclicity as in EF201 (2) gives the difference of the output and input indicators times the BC201 weights. Pass to the limit by (1) and monotone convergence of the positive crossing mass. The pairing against $\rho_u^{1/2}$ vanishes, so centering the indicator bounds this flux by $\|\sum_iY_i\|_{HS}/2$.

For any fixed bins of width $\Delta<e$, take the cut at each bin's upper boundary. Every accepted transition from the bin crosses and none goes backwards. Translational invariance thus gives
$$
 \mathcal C_\Delta\le w\max_I\mu(I)\le
                \frac{w}{2n}\left\|\sum_iY_i\right\|_{HS}.           \tag{4}
$$
For a larger fixed width use a fixed finite subdivision and Cauchy. Smooth square filters suffice for the positive-band exclusion. A prescribed $0\le g\le1$ with closed support inside $(e,E)$ can also be dominated by such a square, since coincidence increases under pointwise enlargement.

For $0\le\kappa<3$ set $r=L^{\kappa/3}$, or enlarge it by a subpower factor. By (1) and Cauchy the sum of absolute inner products over ordered pairs at physical distance at most $r$ is at most $n e^{uE}L^{\kappa+o(1)}$ when $u=O(\log L)$. Thus a sufficient remaining input at BC201's **same selected period** is just
$$
 \sum_{\operatorname{dist}(i,j)>r}\operatorname{Re}\langle Y_i,Y_j\rangle_{HS}
       \le n e^{uE}L^{\kappa+o(1)} .                               \tag{5}
$$
Equations (4)–(5) then give BC201 (4), since $w\le1$. The signed sum, heat bound, total thermal match and vacuum uniqueness are distinct obligations. No operator norm locality of the lattice logarithm or sampling access to a spectral cap was used.

## 3. Controls

Take one bit of energy $\nu>0$ in the row basis where the energy vectors are $(1,\pm1)/\sqrt2$. Use the mark $M=\operatorname{diag}(1,-1)$ at the output face of a slab of any fixed mesh width, so $A=M e^{-bH}$. Filter with value one at $\nu$. Then $B$ is the unit raising operator and $\|Y\|_{HS}^2=e^{u\nu}$. Taking $n$ identical copies of the **mark on this same bit** gives squared sum $n^2 e^{u\nu}$, with coincidence $(1-p)^2$, $p=(1+e^{u\nu})^{-1}$. Thus the individual bound can hold while (5) fails.

On $n$ independent bits with one mark per site the cross terms vanish by centering. For $\Delta<\nu$ the accepted input distribution for one mark is $1-p$ times the law of $\operatorname{Bin}(n-1,p)$ in units of $\nu$. Consequently
$$
 \mathcal C_\Delta\asymp (1-p)^2/\sqrt{1+(n-1)p(1-p)}.
$$
For the upper bound use Parseval and integrate $(1-4p(1-p)\sin^2(t/2))^{n-1}$ against $dt/(2\pi)$ on $[-\pi,\pi]$, using $\sin(|t|/2)\ge |t|/\pi$. For the lower, half the probability lies in $O(1+\sqrt{(n-1)p(1-p)})$ consecutive sites by Chebyshev, then use Cauchy. This achieves the order of (4) when $np$ grows. A passive static factor leaves these costs unchanged. The massless power trajectory already fails the heat input under [TA200 (5)](thermal200.md).

[Finite probes](blocks201.py) compare nonsymmetric kernels on both parities, the block estimates and the bit examples. The detailed-balance comparison and primary reading are in EF201 §4. Main code and open PR searches for thermal Schatten, Wilson four point heat and compensated cylinder returned no matching method.
