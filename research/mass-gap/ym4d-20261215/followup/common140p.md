# CP140. Two independent Wilson circles on one geometry

21 December 2026 UTC. Working proof using [PS140 (2)–(3)](scalar140p.md), [EC140](envelope140.md) and the complete-row identity of [FD138 §2](lifts138.md). No finite reconstruction, coupling law or hypothesis on the charged gaps enters the transfer calculation. The required upper on the actual crossing is open.

## 1. One finite integral inequality

Take pure isotropic four-dimensional SU(2) with probability Haar, face cost $\beta(1-\operatorname{ReTr}U_p/2)$ at $0<\beta<\infty$, both spatial half weights, temporal links and gauge projection. Write $W_0(t;B)$ for the **raw** partition on a time circle of length $t$ with the eight electric twists averaged. In each spatial rectangle $B$, $R_B$ divides the full transfer by its own ordinary Perron eigenvalue. The additional eight-sign projection $P_0$ retains that eigenvector. Put $g(t;B)=\log\operatorname{Tr}P_0R_B^t$ and $\theta=e^g-1$.

Let $M\ge4$ be integral and $n=2M$. On the geometry $M\times n^3$ use both readings
$$
 B=W_0(M;n,n,n),\qquad C=W_0(n;M,n,n).
$$
The seams for $C$ use one specified long axis as time. The underlying ordinary law has the same partition by rotation, but the projected sums can differ. Use $A=W_0(n;n,n,n)$ only in the proof. Define
$$
 D_1=\log(B^2/A),\quad D_2=\log(C^2/A),\quad
 H=8D_1+7D_2 .
$$
A sufficient test for EC140 at side $2n$ is
$$
                              H\le4.2\cdot10^{-5}.                      \tag{1}
$$
Only the smaller geometry is needed in the two-copy version below. No Perron eigenfunction or thermodynamic pressure needs to be evaluated.

To prove it take the ordinary top pressure per spatial site $p$ of PS140 and abbreviate
$$
 a=g(n;n^3),\quad b=g(M;n^3),\quad c=g(n;M,n,n),\qquad
 L=n^4[p(M,n,n)-p(n,n,n)] .
$$
The exact decompositions in the two orientations give
$$
 D_1=2b-a,\qquad D_2=L+2c-a,\qquad
 H=a+16(b-a)+14c+7L .                                                \tag{2}
$$
Here $b\ge a\ge0$ by spectral positivity and $c,L\ge0$. In particular a signed $D_2$ is allowed. For $D(s;y,z)=p(s,y,z)-p(\infty,y,z)$, the ordinary monotonicity of $sD(s;y,z)$ gives
$$
    L=n^4[D(M;n,n)-D(n;n,n)]\ge (n^4/2)D(M;n,n)=n\kappa(M;n,n).
$$
Thus [PS140 (2)](scalar140p.md) with $s=M$, $r=1/2$ pays $1+2+4=7$ for the three pressure corrections. With $\delta_n=p(n,n,n)-p_*$,
$$
         0\le a+n^4\delta_n\le H.                                    \tag{3}
$$
Use the raw slope argument of PS140 (3) at the **shorter** time $M$. In a step increasing one spatial length by $l$ with spectators $y,z\ge n$ the log raw projected partition grows by at most $l M y z\,p(M,y,z)$ by [P9.3](plateau9.md), including the linear bulk term. The latter pressure is at most $p(M,n,n)$. Sum over three steps to reach any integer rectangle $Q$ with all sides at least $n$ and put $v=|Q|/n^3$. Subtract the actual moving tops, using $p(Q)\ge p_*$. Then
$$
 \begin{aligned}
 g(M;Q)
 &\le b+M(|Q|-n^3)[p(M,n,n)-p(n,n,n)]+M|Q|\delta_n\\
 &\le b+\tfrac12(8v-1)L
 \le \max\{1,(8v-1)/14\}\, H .
 \end{aligned}
$$
The last step uses $H\ge b+7L$ from (2). The time $M<n$ costs the explicitly retained $L$ term. Thus on $[n,12n]^3$, (1) gives
$$
   \theta(2n;Q)\le\big(\exp[(8\cdot12^3-1)\,4.2\cdot10^{-5}/14]-1\big)^4
                   <4^{-9}.
$$
This powers the entire neutral spectrum at each fixed rectangle and includes all four required EC140 corners.

In particular at the [AP138 first finite crossing](application138.md) under [EC140 §3](envelope140.md)'s motion, coupling and matching inputs, use $M/m\to T_*>0$ finite. With $\alpha=\log(4^9/7^6)$ the resulting centered lower edge is at least $\alpha/(4T_*)$ on the common strictly buffered completion. Take volume first at each coupling and then fixed-window limits. The bound applies to every nonzero centered survivor after every previous wait. This would give a unique vacuum and a moving state on that completion, without identifying an interacting field or a larger total space.

## 2. Two copies and a bounded test on the small torus alone

Here take even $M$. Mix orientations $B,C$ using an initially fair choice, average the appropriate seam signs, and weight by the Wilson integrand **before** normalizing. Thus after selection the probability of label $B$ is $p=B/(B+C)$. This differs from mixing the already normalized laws with equal probabilities.

Draw two independent copies, including independent orientation labels. Given two $B$ labels use their antipodal spatial row pairs $(X_i,Y_i)$, $i=1,2$. Use an independent uniform flat sign average in **each** of the two half-period arcs of each path. The common projected partition stays $B$ by commutation and $P_0^2=P_0$. With $K$ the raw kernel of $P_0$ times the $M/2$ power of the raw transfer, put
$$
 l=K(X_1,Y_1)K(X_2,Y_2),\quad v=K(X_1,Y_2)K(X_2,Y_1),\quad
 U=\frac{2lv}{l^2+v^2}.
$$
The two-pair density is $l^2/B^2$ against Haar. Interchanging $Y_1,Y_2$ preserves $U$ and Haar. Hence $S=E[U\mid BB]=\int lv/B^2=A/B^2$, by symmetry and the four-kernel trace. This is the complete-row purity. Use the score
$$
 \tau=1-1/400000,\qquad
 Z=1_{BB}(15U-\tau)-7\tau\,1_{\text{different labels}}.
$$
A sufficient condition using the original continuous law is
$$
                              EZ\ge0 .                                 \tag{4}
$$
Indeed $EZ=p^2[15S-\tau(1+14C/B)]$. Concavity of $x^{14/15}$ gives $S\ge\tau(C/B)^{14/15}$. Consequently
$$
                 H=-15\log S+14\log(C/B)\le-15\log\tau
                  \le15/399999 < 4.2\cdot10^{-5}.
$$
There are two possible orders of different labels, each charged seven. In fact $BC\ge A$ because $\log(BC/A)=b-a+c+L/2\ge0$. Thus with $x=C/B$ we have $x\ge S$ and $H=-\log S+14\log(x/S)$, a sum of nonnegative terms. Equivalently (4) asks for
$$
                   (1-S)+14(x-S)\le(1-\tau)(1+14x).
$$
Reusing one label and field in both positions forces $U=1$ whenever that label is $B$ and removes the different-label cost. The resulting positive mean gives no information.

For an implementation with bounded acceptance probabilities, generate one mixed field by proposing its orientation fairly, the links by probability Haar and the signs uniformly, then accepting with the Wilson weight. The mean number of proposals is at most $e^J$ for $J=12\beta M n^3$ since there are $6Mn^3$ faces and each costs at most $2\beta$. For two $B$ pairs there is also an exact procedure for the inner score.

1. Conditional on all four rows, propose either assignment fairly. Fill the two corresponding half circles independently with Haar interiors, all temporal links and independent seam signs, holding those rows fixed. Accept with the product of the two raw half weights, counting each spatial end with weight one half. Redraw everything except the rows at every rejection. The accepted assignment is diagonal with probability $q=l/(l+v)$, at most $e^J$ proposals in expectation. The action bound still holds because the total half-weighted volume of the two pieces is that of one circle.
2. Use **one** accepted assignment and return $U'=2\,1_{\mathrm{swapped}}$. Although its conditional mean given the four ordered rows is $2v/(l+v)$, averaging the ordered expression with its image under interchange of $Y_1,Y_2$ gives
$$
 E[U'\mid BB]=B^{-2}\int\frac{l^2 v+v^2 l}{l+v}=B^{-2}\int lv=S .
$$
This uses the square in the sampling density and the first power in the assignment redraw. Replacing the redraw weights by their squares gives the smaller averaged integrand $2l^2v^2/(l^2+v^2)$ in place of $lv$.
3. Substitute $U'$ in $Z$. The mean is unchanged. The expected effort per trial is at most $3e^J$ proposals, two outer fields and at most one inner assignment before rejection factors. Each assignment proposal fills two half circles. The score is in an interval of length at most $36$. For absolute precision $u$ and failure probability $\eta$ it suffices by Hoeffding to use $\lceil 36^2\log(2/\eta)/(2u^2)\rceil$ independent trials.

These costs assume exact idealized draws. The proposal bound grows exponentially in the spacetime volume. The sign in (4) still requires an estimate on the true Wilson law.

## 3. An ordinary test and adverse examples

For an alternative sufficient condition replace **all three** raw sums by the ordinary untwisted partitions. Then $C=B$ by isotropy. Positivity and the Perron normalization give (2) with ordinary full log heats, and the neutral $b$ is bounded by its ordinary counterpart. The pressure in (3) is unchanged. Thus it suffices that the ordinary complete-row purity $A/B^2$ be at least $\tau$. This uses a single ratio with no charged-gap premise. A long-lived charged level can defeat this ordinary test. Knowing only that no charged levels survive a later limit supplies no quantitative bound on the ordinary heat at this period.

For any additional neutral level of energy $E$ at $n^3$, (2) gives $H\ge b\ge\log(1+e^{-ME})$, regardless of overlap or stationary mass. It fails (1) if $ME\to0$. A zero-deleted gapless parity control with $E\le4\pi/n$ also fails because $\log(1+e^{-2\pi})>4.2\cdot10^{-5}$. A single massive mode in each orientation with equal energies and $L=0$ has $H\to0$ as $ME\to\infty$, and $S,C/B\to1$, so it eventually passes both tests. These are controls of the expressions, without assigning them the Wilson crossed spectra. [Exact checks](common140p.py) include rare levels, assignment probabilities, orientation choices made before normalization and examples of failed shortcuts.

**Decision.** Test (4) at a longer fixed physical period on the finite crossing, using the shared rows only inside each score. In particular bound the deficit of $S$ and the excess of $C/B$ jointly, retaining the orientation sign in the latter. Neither term has the necessary upper here. The score changes the geometry and the required precision relative to the one- and two-shape tests of PS140. No transfer of a numerical result between these tests is licensed.

The [PS140 source discussion](scalar140p.md) records the separate Alpöge and OpenAI work on common periods, multiplication costs and independent labels. Here the pressure charge is paid once per new direction by a geometric inequality. No arithmetic divisibility estimate is used. For related prior context see Alberto Francescato, [three-dimensional doubling defect, v2, pp. 1–2](https://hexagonmath.org/pdf/2612.00919v2), which credits the Sussman–Alpöge programme. That source treats a cubic ordinary defect with a different dimension, geometry and coupling range. Its numerical and analytic claims are not premises of this calculation. Searches on projected electric flux, rotated tori and finite-size doubling supplied no additional estimate used here.
