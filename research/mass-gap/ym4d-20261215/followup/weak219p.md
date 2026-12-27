# WH219p. Two harmonics rule out a hidden invariant in a spatial limit

27 December 2026 UTC. Exploratory argument on the cylinders of [NZ218](neutral218.md), using its mark construction (2), the direction-invariance part of §2 and the separated-pair bounds (8). Same-family work without an independent check. No claim that the new hypothesis holds along logarithmic running.

## 1. A neutral hypothesis with a vanishing error

Fix a finite Wilson coupling, $V=s^3$, a subsequence giving a stationary local spatial limit, and an integer $b\ge1$ independent of $s$ for the limit theorem. The finite estimate (8) below allows arbitrary $b=b_s$. Write $P$ for the finite stationary row transition and $\mu$ for its Perron law. Suppose for every bounded real gauge- and spatial-translation-invariant row function $f$,

$$
 \lambda\operatorname{Var}_\mu f
 \ \le\ \mathcal D_b(f)+\epsilon_s\operatorname{osc}(f)^2,
 \qquad
 \mathcal D_b(f)=\tfrac12 E|f(Y_0)-f(Y_b)|^2,\qquad
 0<\lambda\le1,\quad \epsilon_s\longrightarrow0 .                  \tag{1}
$$

Here $Y_j$ are the stationary rows and oscillation is essential supremum minus essential infimum. The error may vanish arbitrarily slowly. Then the entire local reflected completion satisfies

$$
         \|P_\infty^b|_{\Omega^\perp}\|\le \sqrt{1-\lambda}.         \tag{2}
$$

In the volume-first order take $b=m$ at each inverse spacing $m$, allowing $\lambda=\lambda_m$ with $\liminf_m\lambda_m=\lambda_*>0$, and no common rate in $s$. With the totality, identification, convergence and continuity premises of NZ218 §5, the limiting vacuum is simple and the edge on its complement is at least $-\tfrac12\log(1-\lambda_*)$. For $\lambda_*=1$ apply every smaller bound. This follows by writing the time shift over a fixed physical interval as full strides with the last fraction controlled by the positive spectral calculus, equivalently by bounding $\|P_\infty\|\le(1-\lambda_m)^{1/(2m)}$ on the complement first.

## 2. Local Fourier modes with bounded one-step cost

Use an exact, real, last-bond mark $H$ from NZ218 (2), averaging over the eight spatial reflections for now. Center in each finite law. For the spatial frequency grid put

$$
  X_p=V^{-1/2}\sum_i e^{ip\cdot i}H_i,\qquad F(p)=E|X_p|^2,
  \qquad f_p=E[X_p\mid\text{initial row}].
$$

Here $X_p$ denotes a Fourier reading. With $B_p,R_p$ the corresponding linear combinations of NZ218's real operators, subtracting the same scalar identity in both for centering, $B_p T=T R_p$ and $f_p\Omega=B_p\Omega$ in row Haar space for the Perron-normalized $T$. Uniformly in $p,s$,

$$
 E|X_p-f_p|^2\le C_H,\qquad
 \mathcal D_b(f_p)\le C_H b,\qquad
 \sum_p |f_p|^2\le C_H V\quad\text{pointwise}.                     \tag{3}
$$

Indeed the commutators $[B_p^*,B_p]$ and $[B_p^*,R_p]$ have bounded norm because only $O_H(V)$ pairs touch and each coefficient product has modulus $1/V$. Thus $\|B_p\Omega\|^2=\|B_p^*\Omega\|^2+O_H(1)$ and, as in [RT218 §1](tensor218.md),

$$
 \langle B_p\Omega,T^{-1}B_p\Omega\rangle
 =\langle\Omega,R_p B_p^*\Omega\rangle+O_H(1)
 =\langle B_p^*\Omega,T B_p^*\Omega\rangle+O_H(1).
$$

The inverse sees $B_p\Omega=T R_p\Omega$ on the injective space. Use $1-x\le x^{-1}-1$ and $1-x^b\le b(1-x)$ for $0<x\le1$. For the raw second moment the exact disjoint insertions give $F(p)=\langle\Omega,B_{-p}B_p\Omega\rangle+O_H(1)$, since nearby pairs have fixed bounds. Cauchy, reality and the commutator bound give $F(p)\le\|B_p\Omega\|^2+O_H(1)$. Conditional variance proves the first inequality. Parseval followed by conditional Jensen gives the last inequality. In particular (1) applied to the centered $f_0$, with sup norm $O_H(\sqrt V)$, yields $F(0)\le C_{H,\lambda}(b+\epsilon_s V)$.

## 3. An estimate using two harmonics and reflected halves

For an axis write $p=(k,q)$ with $0<|k|<\pi/8$ in principal coordinates and $q$ an arbitrary transverse frequency. Form the four complex readings

$$
 Z=(X_{k,q},X_{-k,q},X_{2k,q},X_{-2k,q})=(z_+,z_-,w_+,w_-).
$$

Use the six real or complex entries of $\Phi(Z)$ given by the four moduli and

$$
  \frac{z_+z_-\overline{w_+w_-}}{\|Z\|^3},\qquad
  \frac{(z_+\overline{z_-})^2\overline{w_+}w_-}{\|Z\|^5},             \tag{4}
$$

where the fractions vanish at zero. They are invariant under **all** spatial translations. The map is globally Lipschitz by positive degree-one homogeneity and the bounded derivatives of the two fractions on the unit sphere. Complex variances use squared modulus.

Omit centers within a fixed distance $w$ of the two reflection planes through axial coordinates $0$ and $s/2$, with $w$ larger than the support radius. Call the resulting tuple $Z^\circ$. There is an absolute constant $C$ such that whenever

$$
                  1/8\le F(2k,q)/F(k,q)\le 2,\qquad F(k,q)>0 ,
$$

one has

$$
 F(k,q)\le C\left(E\|\Phi(Z)-E\Phi(Z)\|^2
                         +E\|Z-Z^\circ\|^2\right).                  \tag{5}
$$

We give the proof, including the conditioning and the role of the second frequency.

**Conditional copies.** First take a finite ordinary temporal circle. The halves, reflected into a common positive half, are conditionally independent with the same law for the retained gauge-invariant marks. At even side condition on the tangential rows at $0$ and $s/2$. At $s=2d+1$ condition on row $0$ and gauge-fix the crossing links from $d$ to $-d$ to identity by vertex rotations on the row at $-d$. For fixed values of the crossing links this is a Haar-preserving change of all remaining incident links. It leaves the row at zero and gauge-invariant marks unchanged. The crossing plaquette factors on corresponding tangential links $x,y\in S^3$ are now

$$
 e^{\beta(x\cdot y-1)}=\int
 e^{\sqrt\beta\,g\cdot x-\beta}e^{\sqrt\beta\,g\cdot y-\beta}
 \,d\gamma_4(g)
$$

with standard Gaussian $\gamma_4$. Use one variable per crossing plaquette and condition on those variables too in this augmented law. Both half weights are identical after reflection. The retained marks depend only on their half. For each fixed $s$ the stationary joint law can be approximated arbitrarily closely in weak topology and in the moments used here by sufficiently long ordinary circles. Equivalently prove (5) first on the finite circles with the ratio in $[1/9,3]$ and then pass to stationarity for ratios in $[1/8,2]$.

Consequently $Z^\circ=(a+b',b+a',c+d',d+c')$ where $(a,b,c,d)$ and its primed copy are conditionally independent and identically distributed. The half sums at positive and negative $k$ use the **same** transverse frequency $q$. Reflection exchanges them. Complex conjugation of the entire half would incorrectly negate $q$.

**Contradiction by compactness.** If (5) fails on the wider interval, divide each four-tuple and both halves by $\sqrt{F(k,q)}$ along a sequence with right side inside parentheses tending to zero after this scaling. The scaled $Z$ has bounded second moment, and so does $Z^\circ$. To make the halves tight, subtract the conditional means of $a,c$ from them and add those same means to $b,d$, respectively, in both copies. This preserves all four sums. The identity

$$
 E(|a+b'|^2\mid\mathcal B)=
 \operatorname{Var}(a\mid\mathcal B)+\operatorname{Var}(b\mid\mathcal B)
       +|E(a+b\mid\mathcal B)|^2
$$

for the conditioning data $\mathcal B$ bounds the adjusted second moments, and likewise for $c,d$. The laws of the random conditional distributions $\nu$ of the adjusted halves are tight on the probability measures on $\mathbb C^4$. Indeed the sets $\int\|v\|^2\,d\nu(v)\le M$ are weakly compact by tightness and lower semicontinuity, and their complements have probability $O(1/M)$. Pass to a limit. Since $\nu\mapsto\nu\otimes\nu$ is weakly continuous, the limiting pair law remains a mixture of identical product laws. The full tuple and the sums of the limiting halves have the same distribution by the vanishing strip error.

The moduli of the first pair now equal one almost surely, since their second moments are one, their variances vanish and spatial reflection identifies the two means. The other two moduli similarly equal the same positive constant after a subsequence. Divide the last two entries and their half components by this constant. Both fractions in (4) had vanishing variances with bounded means and now all four moduli are one. Thus for fixed unit complex $C_0,\alpha$,

$$
 z_+z_-= C_0 w_+w_-,\qquad
 w_+/w_-=\alpha(z_+/z_-)^2 .                                        \tag{6}
$$

These closed identities, including unit moduli, apply to every support pair of almost every conditional product law. In particular set both halves equal. Then $u=a+b=z_+=z_-$, $v=c+d=w_+=w_-$ and $\alpha=1$, $u=\pm\sqrt{C_0}\,v$ using one fixed square root. The two independent signs agree with conditional probability at least $1/2$. On that event

$$
 |z_++z_-|=|u+u'|=|v+v'|=|w_++w_-|.
$$

Putting $R=z_+/z_-$, squaring and using (6) gives $\operatorname{Re}R=\operatorname{Re}R^2$, hence $R^3=1$. This gives probability at least $1/2$ to the three cube roots.

On the other hand the full tuple before trimming transforms under axial shifts, so the law of $R$ is invariant in the limit under rotations of order at least eight or under the full circle. Indeed the finite rotations are generated by $e^{2ik}$, whose order is at least eight for the allowed $k$. Pass to a subsequence with constant order or orders tending to infinity, and in the latter case approximate each rotation by grid rotations. The limiting denominator is nonzero. The probability of the three roots is at most $3/8$ by averaging, a contradiction. This proves (5).


## 4. Summing the test without a loss in the number of frequencies

For $A(q)=s^{-1}\sum_u F(u,q)$, the transverse transfer representation in [NZ218 (5)](neutral218.md) gives

$$
 \tfrac14 F(k,q)-C_w A(q)\le F(2k,q)\le F(k,q)+C_w A(q)              \tag{7}
$$

for the above $k$. Indeed short lags have magnitude at most $A(q)$. In the slab representation beyond the width $w$, terms with eigenvalue ratio $t\le1/2$ sum absolutely at cost $O_w(A(q))$. Complete each larger ratio to all lags with factor $t^{-w}\le 2^w$ and an error $O_w(A(q))$. At nonzero frequency the completed sum at $t=1$ vanishes. At $1/2<t<1$ it is a nonnegative multiple of $((1-t)^2+4t\sin^2(k/2))^{-1}$ with numerator independent of the frequency. The denominator at $2k$ is between one and four times its value at $k$. This proves (7). Consequently failures of the ratio bounds in (5) cost $F(k,q)\le C_w A(q)$.

Fix $0<\delta<\pi/8$ and one axis. Range over **all** $q$ and $0<|k|\le\delta$ for that axis. The sum of the failure costs is $O_H(\delta V)$ by Parseval and $\sum_q A(q)=s^{-1}\sum_p F(p)$. The sum of strip errors in (5) is $O_H(V/s)$ by Parseval on the omitted set and bounded multiplicity of the maps $(k,q)\mapsto(\pm k,q),(\pm2k,q)$. For a collection of $N$ tuples inside this slab, (3) and Lipschitz continuity show that replacing $X$ by $f$ everywhere in the features costs $O_H(N)$ in total expected squared error.

Write $h$ for the real vector of the resulting invariant features from all the tuples, separating real and imaginary parts. Then $\|h\|^2\le C_H V$ pointwise, and the sum of the Dirichlet forms of its coordinates is $O_H(bN)$ by (3). To sum the errors in (1) take a single test
$\exp(i\langle g,h\rangle/\sqrt V)$, using (1) on real and imaginary parts, then average over a fresh standard Gaussian vector $g$. For independent row values $h,h'$ the averaged variance is

$$
 E[1-e^{-\|h-h'\|^2/(2V)}]\ge (c_H/V) E\|h-Eh\|^2
$$

since the exponent is bounded. The averaged Dirichlet form uses the same expression with the actual stationary pair at distance $b$ and is bounded above by the sum of the coordinate forms divided by $V$. The two oscillation squares total at most eight. Thus $E\|h-Eh\|^2\le C_{H,\lambda}(bN+V\epsilon_s)$. For the punctured slab take $N=O(\delta V)$, and for the cube take only tuples with $\max_i|q_i|\le\delta$, so $N=O(V\delta(\delta+s^{-1})^2)$. The strip and failure bounds are valid for either selection. Cover the nonzero portion of the cube by the three restricted slabs and include the zero-mode bound in (3). Thus, uniformly in every integer $b\ge1$ even if it depends on $s$, (1) at that stride implies

$$
 \frac1V\sum_{0<|p_a|\le\delta} F(p)
 \le C_{H,\lambda}(b\delta+s^{-1}+\epsilon_s),\qquad
 \frac1V\sum_{\max_a |p_a|\le\delta} F(p)
 \le C_{H,\lambda}(\delta+s^{-1}+b(\delta+s^{-1})^3+\epsilon_s).                       \tag{8}
$$

For fixed $b$, consequently the centered limiting mark has no mass at the spatial origin. Fixed Fourier coefficients converge on the chosen local subsequence, so apply the open-cube inequality for weak convergence and then send $\delta$ to zero. As in NZ218 §3, an odd parity component in even one axis already has nonpositive lag correlations beyond the support width in that axis. Its directional average therefore has vanishing variance. Averaging $H$ over the eight reflections leaves only the even component. The result extends to each original word by the equal-start replacement at the end of that section, using fixed boxes before the spatial limit. In detail the squared norm of the centered common invariant projection of a real polynomial word $W$ is at most $\eta(1+2\|W\|_\infty+\eta)$ for every approximation error $\eta>0$, by replacing its first moment and all distant pairs of its second moment. Density then removes the polynomial restriction. Finally the directional commutator argument of NZ218 §2, which uses no uniform gap, puts each one-axis invariant in the common invariant space. Thus every individual spatial axis is ergodic on the raw gauge-invariant space.

## 5. The separated products see the same weak gap

Use $G,Z_x,\mathcal X_s,D_s(t)$ as in NZ218 §4, so $Z_x=V^{-1/2}\sum_i G_iG_{i+x}$ and every cyclic axial distance of $x\in\mathcal X_s$ exceeds $\lfloor\sqrt s\rfloor$. We first claim

$$
                   \sup_{s,x\in\mathcal X_s}E|Z_x|^4<\infty .        \tag{9}
$$

Expand with four uniform locations $y_i$, giving prefactor $V^2$. For the eight labeled centers $y_i,y_i+x$, [GA30](activation30.md) with the unrestricted-position grouping in [RT218 §4](tensor218.md) bounds the absolute expectation by a constant times the product over all axes and all eight labels of $(1+d)^{-2/3}$, where $d$ is nearest other cyclic distance in that axis. The exponent follows by geometric averaging the three single-axis second-difference bounds for the absolute expectation. In each coordinate apply Cauchy between the four starts and four ends in the location average. For either side the new exponent is $4/3$. Every factor is bounded by the sum of the same-pair term $(1+|x_a|_{\rm cyc})^{-4/3}\le s^{-2/3}$ and terms $(1+|y_i-y_j+u x_a|_{\rm cyc})^{-4/3}$ for $j\ne i$, $u\in\{-1,0,1\}$ in that coordinate. When $\ell$ factors are of the latter type the directed graph has outdegree at most one, so a spanning forest keeps at least $\ell/2$ edges. Summing at leaves successively costs $O(s^{-1})$ per kept edge by summability. The total is $O(s^{-\ell/2-2(4-\ell)/3})=O(s^{-2})$ per axis. The three axes cancel $V^2$, proving (9).

Let $v_x$ denote the centered conditional future representative of $Z_x$ on the row at the reflection plane, so

$$
 D_s(t)=V^{-1}\sum_{x\in\mathcal X_s}\langle v_x,P^t v_x\rangle .
$$

The representatives are spatially invariant, with bounded fourth moments by (9) and conditional Jensen. In the convention where the plane bisects a bond the identical reasoning uses an additional positive $P$ in the pairing and bounds that pairing above by the row pairing without this factor. For fixed nonnegative integer $j$ the functions $u=P^{jb}v_x$ retain those moment bounds. Clip at $\pm M$ in (1) and compare to $u$ in second norm with error $O(1/M)$ by the fourth moments. Since $P^b$ is a positive contraction and $\epsilon_s\to0$, first letting $s$ grow and then $M$ grow yields uniformly in $x$

$$
             \langle u,P^b u\rangle\le(1-\lambda)\|u\|^2+o_s(1).
$$

Using $P^{2b}\le P^b$ alone here would lose half the exponent. Instead apply the inequality with $u=P^{jb/2}v_x$ whenever $jb$ is even. For odd $jb$, the same conclusion follows by uniform polynomial approximation of $t^{jb/2}$ on $[0,1]$, since each fixed finite linear combination of integer powers has a uniform fourth-moment bound and the approximation error is controlled in second norm. Hence
$\langle v_x,P^{(j+1)b}v_x\rangle\le(1-\lambda)\langle v_x,P^{jb}v_x\rangle+o_s(1)$ for each fixed $j$. Iterate before taking the spatial limit. By NZ218 (8) and the bounded second moment at zero,

$$
          \langle[G],P_\infty^{nb}[G]\rangle^2
                      \le C_F(1-\lambda)^n,\qquad n=1,2,\ldots .
$$

The spectral theorem and directional ergodicity give (2) by the same dense difference argument as NZ218 §5. No rates of convergence of local moments or of $\epsilon_s$ enter.


## 6. Sets of nonvanishing stationary mass suffice

Here is one sufficient test using the genuine stationary pair. For some $0<\kappa<1$ and $\delta_s\downarrow0$, suppose for all invariant events $A$ with $\delta_s\le\mu(A)\le1/2$,

$$
                  \Pr(Y_0\in A,Y_b\notin A)\ge\kappa\mu(A).         \tag{10}
$$

It suffices that at each fixed threshold $\delta>0$ the limiting lower conductance is at least a common positive number. A diagonal choice of thresholds then gives (10) for any smaller positive number. Conversely (1) on indicators gives (10) for $\kappa=\lambda/4$ beyond a threshold $4\epsilon_s/\lambda$, enlarged to a decreasing envelope if needed.

The conversion below follows the level-set and median method of Christophe Andrieu, Anthony Lee, Sam Power and Andi Q. Wang, [*Weak Poincaré Inequalities for Markov chains*, §3.1, Definition 34, Theorem 35 and proofs using Lemmas 40 and 42, pp. 25–30](https://arxiv.org/pdf/2312.11689#page=25). We retain the second Cauchy factor before taking a tangent. Write $g_\pm=(\pm(f-\operatorname{med} f))_+$ and let $L=\sum_\pm\|g_\pm\|^2$, $d=\sum_\pm\mathcal D_b(g_\pm)$. We have $L\ge\operatorname{Var}f$, $d\le\mathcal D_b(f)$ pointwise after integrating the squared increments, and $d\le L$ by positivity of the spectrum. For either sign the level sets of $g^2$ have mass at most $1/2$. Integrating (10) over levels and discarding smaller sets at cost $\delta_s\|g\|_\infty^2$ gives

$$
 \kappa(\|g\|^2-\delta_s\|g\|_\infty^2)
 \le\tfrac12 E|g(Y_0)^2-g(Y_b)^2|
 \le\sqrt{\mathcal D_b(g)(2\|g\|^2-\mathcal D_b(g))}.
$$

Sum by Cauchy. The two sup squares sum to at most $\operatorname{osc}(f)^2$, so with $a=\delta_s\operatorname{osc}(f)^2$ one has $\kappa(L-a)\le\sqrt{d(2L-d)}$. For $L>0$ invert on $0\le d/L\le1$ and take the tangent of the convex function $1-\sqrt{1-\kappa^2 t^2}$ at one, evaluated at $t=(1-a/L)_+$. This gives (1) with

$$
 \lambda=1-\sqrt{1-\kappa^2},\qquad
 \epsilon_s=\frac{\kappa^2}{\sqrt{1-\kappa^2}}\delta_s .
$$

The case $L=0$ is automatic. At $b=m$ a common $\kappa$ therefore gives a conditional physical edge at least $-\tfrac14\log(1-\kappa^2)$. This does not supply the Wilson estimate (10).

## 7. Discriminating controls and scope

* Let independent fair bits have one-bond nonconstant ratio $e^{-M/m}$, $M>0$, and take $b=m$. The Walsh products give (1) with $\lambda=1-e^{-M}$ and zero defect even before restricting to invariant functions. Adjoin a translation-invariant independent bit of stationary mass $p_s\to0$ on one value, with nonconstant one-bond ratio $e^{-1/(ms)}$. Condition on this bit. On the subspace of functions with zero mean over the fair bits for each value, the $m$-step norm stays at most $e^{-M}$. The variance of the mean depending only on the extra bit is at most $p_s(1-p_s)\operatorname{osc}(f)^2$. Thus (1) still holds with error $\lambda p_s(1-p_s)$ even for arbitrarily slow decay of $p_s$, while NZ218 (9) fails. Keeping $p_s=1/2$ instead violates (1) on the bit itself. The examples separate the hypotheses on comparison laws.
* For an opposite soft Gaussian mode in a massless box of physical side $L=s/m$, take the two real Fourier coordinates $Y\sim N(0,I_2)$ transforming by rotations. At one physical stride their coordinate correlation is $\rho=e^{-2\pi/L}$. The invariant $U=e^{-|Y|^2/2}$ is uniform on $[0,1]$. For the coupled copy $Y'$ the Gaussian integral gives $E[UU']=1/(4-\rho^2)$ by taking the determinant in each of the two independent coordinate pairs. Hence $\operatorname{Var} U=1/12$ while $\mathcal D_m(U)=1/3-1/(4-\rho^2)\to0$. This bounded test defeats (1) even if the zero oscillator has been removed. Replacing the mode by a massive one with frequency at least $M$ keeps the Dirichlet quotient at least $4(1-e^{-2M})/(4-e^{-2M})$.
* Keeping only one pair of moduli in the reflected-halves argument would admit $(a,b)=(e^{i\theta},0)$ and an independent copy with uniform phase. The two full modes then have unit modulus and their ratio is uniform. Conversely on a cyclic group of order three with uniform cube roots $a$, take $b=c=0,d=a$. Then $z_+=a,z_-=a',w_+=a',w_-=a$. The two fractions in (4) and all moduli are constant, yet the tuple transforms with frequencies $\pm k,\pm 2k$ in law under cube-root rotation. This shows why the low-frequency order restriction matters.
* The exact test (5) used all four modes of the **same** mark on one torus. Independent additional Fourier samples would lose the diagonal identities. The contact and predictor costs depend on the fixed mark and coupling, so the argument gives no uniform control on diagonally varying cutoffs and volumes.

Main-branch code and open-PR searches for “translation invariant weak Poincaré” and “neutral sector spectral defect” found no matching estimate in the returned results. The earlier searches and normalization choices of [218](sources218.md) apply. No claim of priority, independent review, formal replay, physical matching, or proof of (1) for Wilson theory is made.


[Finite controls](weak219p.py) use exact arithmetic on comparison laws and elementary counts.
