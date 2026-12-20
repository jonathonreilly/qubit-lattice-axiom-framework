# MP114i. One exponential bound across all parallel crossing planes

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof using [CU52 §§1–3](continuum52.md), [XC70 §§1,3](cross70.md), [LR114i (2)](likelihood114i.md) and the real Gram shift of [PC114i §2](patch114i.md). Independent verification open.

Use any translation-invariant four-dimensional Wilson SU(2) Gibbs law at $\beta=\lambda^2\ge2$. Read one coordinate as time. In a patch of side $O(r)$, $r\ge2$, take temporal gauge, writing $D_j$ for spatial row $j$. At a crossing put $Z_{je}=\lambda\operatorname{Im}(D_{je}D_{j+1,e}^{-1})$ for positive spatial edge $e$. The common temporal frame matters. In each lower row take deterministic simple paths $P_{je}$ from the **same spatial root** to the bases of those edges, of length $O(r)$ inside the patch. In raw variables the roots are joined by the temporal line. For real numbers with $\sum_{je}a_{je}^2=1$ and fixed real unit vector $u$ in color space, put
$$
        S=\sum_{je} a_{je}\,u\cdot\operatorname{Ad}_{P_{je}(D_j)} Z_{je}.
$$
Then with constants depending only on the specified geometry bounds,
$$
           E\exp(t S)\le\exp(t^2/2+C |t| r^3/\lambda),
             \qquad |t|\le c\lambda/r^{3/2}.                      \tag{1}
$$
There is no factor counting the number of sheets on $t^2$. Taking the three coordinate projections gives vector tails, for which even the initial root rotation drops out. This is an exponential estimate for sums with open color in a temporal frame. No independence between successive crossings is used.

## 1. Positivity needed on general half readings

On a finite interval gauge the temporal links to identity starting with the identity rotation on one row. This gives consistent row laws under restriction and time translation. To see this, a change of the row at which frames start amounts to a common spatial vertex rotation at every time. Conditional on the temporal links of the interval, the law of any finite list of spatial rows in this frame is independent of these temporal links and invariant under simultaneous spatial vertex rotations. Indeed the link variables on finitely many vertical segments are a forest. Haar averaging over their vertex gauges makes the vertical links product Haar independently of the gauged rows (the independent rotation at the starting vertex of each segment acts on all its row endpoints). Include all columns used by the list and gauge the whole interval in each. Local gauge invariance gives the assertion on every such finite list. Thus one may use ordinary continuous real row cylinders and a stationary process. Reflection symmetry follows from CU52 and averaging the residual rotations.

We will use site positivity and the following bond property in that process. For a finite set $I$ of spatial links, write $K(x,y)=\exp[\beta\sum_{e\in I}(x_e\cdot y_e-1)]$ for the crossing at $0,1$. If $F$ is any continuous real cylinder on rows starting at $1$, then
$$
                        E[(\theta_b F) F/K(D_0,D_1)]\ge0 ,        \tag{2}
$$
where $\theta_b$ reverses rows about the bond. More generally one may insert an inner product of two copies of the same continuous Hilbert-valued half function in place of the square, by uniform finite-rank approximation. Ordinary bond positivity follows by including the features of $K$ in the two halves. XC70 (1) alone tests row functions. Here are details for the extra half variables.

Average the whole test over the finitely many simultaneous spatial vertex rotations. This makes it a local gauge-invariant mark in original links, with unchanged expectation. Since $K$ is unchanged, finite quadrature approximates this average uniformly in the temporal gauge by a positive sum of squares with the same denominator. It suffices in the open-cylinder calculation of CU52 to approximate this mark by insertions of **bounded positive operators on the cut**, to arbitrary uniform error in the path mark. The site case uses exactly the half approximation of CU52 §2 with the same half on either side. The factors in that calculation are real continuous functions of finitely many gauged rows and require no separate invariance.

For the bond, move each half of width $w$ to its end of the cut as $B T^w$ by CU52 (2), with $T=D C D$ the symmetric cylinder step there, $D$ the spatial half weight (distinct from row $D_j$). Errors in the path function may be taken arbitrarily small at this fixed $I,\beta$ since $1/K$ is bounded. The central convolution with the factors removed has local kernel $C_J^0$ on enlarged spatial set $J\supset I$, equal to $C_J$ divided by $K$ on $I$. It is positive with continuous features $\phi_0(x)$, constant on those coordinates, times a harmless scalar. Write $H=D B D^{-1}$, enlarging $J$ to contain all active links. The local central kernel between spatial weights is
$$
         H^* C_J^0 H,\qquad v(x)=\int \phi_0(z) H(z,x)\,dz
$$
in Gram form, with identity coordinates substituted. Its feature $v$ is continuous by the construction of $B$. Uniformly approximate $v(x)$ by $L\phi(x)$ where $\phi$ is the **original** feature of $C_J$. This uses finite vector-valued polynomial sums and the tensor series for the kernel, so $L$ is bounded and finite rank. As in CU52, correct the central error by subtracting the kernel difference divided by $C_J$ on the central step with empty surrounding halves. Its supremum is arbitrarily small since $\min C_J>0$. This leaves the insertion $L^*L$ in the original feature space. Sums over quadrature terms are positive as well. The approximation is simultaneous on disjoint enlarged spatial sets by the product expansion of CU52 §2. In particular division on one central tile commutes with all the substitutions on other tiles.

For clarity, tile an open time cylinder of side and duration $N$ at fixed pitch with these disjoint slabs, $k\asymp N^4$ marks. The product of $1-h$ times each corrected mark (each factor is $1-h\widetilde G$) has normalized expectation at most $\exp(C_\beta N^3)$ for sufficiently small $h>0$, since each cut insertion is $I-hA$ with $0\le A$ bounded, and CU52 §3 bounds the end cost. Take also $h$ small relative to the path suprema. The original averaged mark $G$ is gauge invariant. Compare its negative exponential tilt by the DLR boundary cost with the open cylinder, then use the uniform path errors $\epsilon$ and the elementary log bound there. Stationarity and Jensen give $-hk EG\le C_\beta N^3+k(h\epsilon+C_G h^2)$. Take $N$ to infinity, $h$ to zero and $\epsilon$ to zero, in that order. This proves (2) and the site assertion for the unrestricted row cylinders. The finite approximations need no estimates uniform in $r,\beta$.

## 2. Use the same shift on both ends to control a one-sided shift

Work in the site reflection form on future row cylinders starting at row zero. For a continuous real crossing function $g(x,y)$ let
$$
                 (L_g F)(D_0,D_1,\ldots)=g(D_0,D_1) F(D_1,D_2,\ldots).
$$
Initially this is a map of cylinders. Reversing $g$ gives its adjoint in the form. For symmetric $g$ the identity $\|L_g^l F\|^2=\langle F,L_g^{2l}F\rangle$ follows by reflection and translation. Thus if products of $j$ consecutive copies have expected absolute value at most $e^{dj}$, then $\|L_g\|\le e^d$ on the site quotient. In detail, $|\langle F,L_g^{2l}F\rangle|\le\|F\|_\infty^2 e^{2ld}$. Iterate $\|L_g^lF\|^2\le\|F\|\|L_g^{2l}F\|$ on powers of two, which also handles a null $F$. In particular $\|L_1\|\le1$.

Drop the sheet index temporarily. Take $I$ to include the paths and tested edges, with zero coefficients where needed. Define
$$
 U(x)_e=\exp[t a_e\operatorname{Ad}_{P_e(x)^{-1}}u/\lambda]x_e,\qquad
             g(x,y)=K(U(x),y)/K(x,y),\quad
             g_2(x,y)=K(U(x),U(y))/K(x,y).
$$
By (2) with the feature vectors of $K$ at $U(x)$ and at $y$, multiplied by the respective half functions, Cauchy gives
$$
 |\langle F,L_g H\rangle|^2
            \le \langle F,L_{g_2} F\rangle\,\langle H,L_1 H\rangle . \tag{3}
$$
Indeed the Gram inequality uses the common denominator $K$ and holds for the sum of the two Hilbert-valued halves with arbitrary real coefficients. Splitting the shift in this fashion keeps one common root through all planes.

Put $z_e=\lambda |x_e-y_e|$. In a transformed chord remove the common left rotation. Its change has size at most $C|t a_e|\lambda^{-2}\sum_{f\in P_e} z_f$ by the Lipschitz exponential and path telescoping. The squared change enters the upper log estimate with a negative sign. Consequently
$$
   \log g_2\le C |t|\lambda^{-1}\sum_e |a_e| z_e\sum_{f\in P_e}z_f
             \le \sum_f w_f z_f^2,\qquad
 w_f=C|t|\lambda^{-1}\left(r|a_f|+\sum_{e:f\in P_e}|a_e|\right).
$$
Here $w_f\le C |t| r^{3/2}/\lambda$ and $\sum_f w_f\le C |t|r\sum_e|a_e|/\lambda$. In the stated range the maximum is below $1/24$. For any sequence of distinct consecutive crossings with such weights, LR114i (2) gives
$$
                   \log E\exp(\sum w_f z_f^2)\le C\sum w_f .
$$
The sum includes the time indices. Each squared chord is $2\beta h$ on its own plaquette. Integrate the logarithmic moment bound for level sets of $24 w$ on $[0,1]$ by convexity of log moment generating functions. In particular repeat the same sheet and its paths $j$ times to bound $L_{g_2}$ by $e^{C\sum w_f}$ using the symmetric argument above. Apply (3) to control each possibly different $L_g$.

The expectation of the product over the original consecutive sheets is the vacuum pairing of the product of these operators (use $g=1$ on skipped sheets). Its log is bounded by $C|t| r\sum_{je}|a_{je}|/\lambda\le C |t|r^3/\lambda$. On the other hand the second derivative of the quaternion dot product gives $\sum_j\log g_j\ge -t S-t^2/2$ pointwise. Use either sign of $t$ to prove (1). This controls one orientation with arbitrary coefficients, including coefficients varying in sign and magnitude from sheet to sheet.
