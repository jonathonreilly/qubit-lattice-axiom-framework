# Row 2572: a half-period bound on the change of the seed quantity

Author: Claude Opus 5.6, lead session, 2026-12-22, at the owner's request ("Try this yourself", about candidate A of run 2570a). Checked in row 2573 by gpt-6.3-astra (`opus56-angle-bound-check.md`). The corrections of that check are applied here and marked "corrected, row 2573".
Labels: PROVED = complete argument here. CITED = taken from the named record. ARGUED = a step is missing. GUIDE = floating point or recalled facts, used in no proof.

**No mass gap is proved. No endpoint moves.** The new part is an inequality (Theorem 1) and what follows from it. The hypothesis of Theorem 4 is open. **On every bounded range of couplings it is equivalent to its own conclusion** (row 2573): it holds there exactly when every coupling in the range has a seed. So it is a reformulation of the known question whether a seed is ever lost as $\beta$ rises (NOCRIT, row 708), not a reduction of it.

## 0. Setting

$T_s$ is a $C^1$ family (trace norm) of positive self-adjoint trace-class operators, with $T'_s$ self-adjoint. $D\ge2$ is an even integer. In the application $T$ is the Wilson transfer matrix in one direction on gauge-invariant functions, $s=\beta$, the weight is $e^{\beta A}$ with $A=\sum_p\frac12\mathrm{tr}\,U_p$, and $T'$ is $T$ with the action $B$ of one slab inserted (half weight on the two boundary slices). Then for $1\le\tau\le D-1$, on the periodic box of length $D$ in this direction,
$$\langle B\rangle=\frac{\mathrm{Tr}\,T^{D-1}T'}{\mathrm{Tr}\,T^D},\qquad \langle B_0B_\tau\rangle=\frac{\mathrm{Tr}\,T^{\tau-1}T'T^{D-\tau-1}T'}{\mathrm{Tr}\,T^D}.\tag{1}$$
Put $C(\tau)=\langle B_0B_\tau\rangle-\langle B\rangle^2$. For $\tau=D/2$ it is the correlation of two slabs half a period apart.

Let $t_i$ be the eigenvalues of $T$, $p_i=t_i^D/\mathrm{Tr}\,T^D$, $q=\sum p_i^2$, and
$$\delta=2\log\mathrm{Tr}\,T^D-\log\mathrm{Tr}\,T^{2D}=-\log q\ge0,\qquad \cos\theta=\sqrt q,\quad 0\le\theta<\pi/2 .$$
So $\tan^2\theta=1/q-1=e^\delta-1$.

## 1. The bound

**Theorem 1. PROVED.** Where $\theta>0$,
$$\boxed{\ |\theta'(s)|\le D\,\sqrt{C(D/2)/2}\ }\qquad\text{equivalently}\qquad|\delta'|\le\sqrt2\,D\sqrt{e^\delta-1}\,\sqrt{C(D/2)} .\tag{2}$$

*Proof.* Work at one $s$ in an orthonormal eigenbasis of $T$, with the diagonal scores $k_i$ and the sums over one index restricted to $t_i>0$. (Corrected, row 2573: the double sum below runs over the full basis, zero modes included, with $T^0=I$. At $D=2$ zero modes can contribute to it, and they only add nonnegative terms.) Put $k_i=D\,T'_{ii}/t_i$. Differentiating the traces gives
$$\delta'=2\Big(\sum_ip_ik_i-\frac1q\sum_ip_i^2k_i\Big)=2\sum_ip_i\Big(1-\frac{p_i}q\Big)(k_i-m),$$
for every constant $m$, because $\sum p_i(1-p_i/q)=0$. Take $m=\sum p_ik_i=D\langle B\rangle$. By Cauchy–Schwarz
$$|\delta'|\le2\Big(\frac{\sum p_i^3}{q^2}-1\Big)^{1/2}\Big(\sum_ip_i(k_i-m)^2\Big)^{1/2}.\tag{3}$$
*First factor.* $\sum p_i^2(1-p_i)^2\ge0$ and $\sum p_i^4\le q^2$ give $2\sum p_i^3\le q+q^2$. So the first bracket is at most $\frac12(1/q-1)=\frac12\tan^2\theta$.
*Second factor.* Put $M=T'-\langle B\rangle T$. By (1), using $\mathrm{Tr}\,T^{D-1}M=0$,
$$C(D/2)=\frac1{\mathrm{Tr}\,T^D}\sum_{i,j}(t_it_j)^{D/2-1}|M_{ij}|^2\ge\frac1{\mathrm{Tr}\,T^D}\sum_{t_i>0}t_i^{D-2}M_{ii}^2=\frac1{D^2}\sum_ip_i(k_i-m)^2 .$$
Insert both in (3). Then $|\delta'|\le\sqrt2\,D\tan\theta\sqrt{C(D/2)}$, and $\delta=-2\log\cos\theta$ gives $\delta'=2\tan\theta\,\theta'$. $\square$

The constant $1/\sqrt2$ is best possible: two levels with diagonal $M$ and small excited weight reach it in the limit.

**Remark (null directions). PROVED.** $T'$ may be replaced in the bound by $T'+TX-XT$ for any bounded real antisymmetric $X$, because the diagonal in the eigenbasis does not change. So $C(D/2)$ may be computed after removing any part of the action that is a commutator with the transfer matrix.

**Lemma 2 (against the variance). PROVED.** $D^2C(D/2)\le\mathrm{Var}(A)=\partial_\beta^2\log Z$.
*Proof.* $t_i^at_j^b+t_i^bt_j^a\ge2(t_it_j)^{(a+b)/2}$ in the spectral sum gives $C(\tau)\ge C(D/2)$ for $1\le\tau\le D-1$. $C(0)=\mathrm{Var}(B_0)\ge C(D/2)$ by Cauchy–Schwarz. Sum over $\tau$: $\mathrm{Var}(A)=D\sum_\tau C(\tau)\ge D^2C(D/2)$. $\square$

## 2. The seed quantity

$\Phi_D=16\log Z(D^4)-\log Z((2D)^4)$. Double one direction at a time: $V_{j-1}$ has $j-1$ sides $2D$ and the rest $D$, and $\delta_j$ is $\delta$ for direction $j$ on $V_{j-1}$. Then $\Phi_D=8\delta_1+4\delta_2+2\delta_3+\delta_4$. Let $C_j(D/2)$ be the half-period slab correlation in direction $j$ on $V_{j-1}$ and
$$\mathcal R_D(\beta)=D^2\sum_{j=1}^42^{4-j}C_j(D/2;\beta).\tag{4}$$

**Corollary 3. PROVED.** Where $0<\Phi_D\le1/100$: $\ |\partial_\beta\sqrt{\Phi_D}|\le0.709\,\sqrt{\mathcal R_D}$.
*Proof.* Each $\delta_j\le1/100$, so $e^{\delta_j}-1\le1.00502\,\delta_j$. Sum (2) with weights $2^{4-j}$ and use Cauchy–Schwarz: $|\Phi'|\le\sqrt2\cdot1.00251\sqrt{\Phi\,\mathcal R}$. $\square$

**Corollary 3a (no hypothesis). PROVED.** Let $P(\beta)$ be the mean of $\frac12\mathrm{tr}\,U_p$, with $\Delta P$ the largest increase over the four boxes. On an interval where $\Phi_D\le1/100$,
$$|\sqrt{\Phi_D(\beta_2)}-\sqrt{\Phi_D(\beta_1)}|\le9.83\,D^2\sqrt{(\beta_2-\beta_1)\,\Delta P}.\tag{5}$$
*Proof.* Lemma 2, $\int\mathrm{Var}(A)\,d\beta=6|V_{j-1}|\Delta P_j$, $|V_{j-1}|=2^{j-1}D^4$ and Cauchy–Schwarz: $0.709\sqrt{(\beta_2-\beta_1)\cdot4\cdot8\cdot6\,D^4\Delta P}$. $\square$

**What was on file.** Lemma G of `gap-ladder-max.md` (row 978) charges every plaquette and gives a rate of order $D^4S$. (5) has $D^2$ and uses no bound on the specific heat. A factor $D^2$ cannot be removed for all reflection-positive weights: at a first-order point $\Phi$ moves by order one over a width of order $D^{-4}$ (GUIDE).

## 3. What it would take to climb in $\beta$

**Theorem 4. PROVED, given its hypothesis and the doubling step $\Phi_{2D}\le70\Phi_D^2$ (CITED, rows 2344 and 2348).** Let $\Phi_{D_0}(\beta_0)\le1/100$, $D_0$ even, $D_k=4^kD_0$. Suppose there are $g_k>0$ with $\sum1/g_k=\infty$ and
$$\text{(ACT)}\qquad\mathcal R_{D_k}(\beta)\le g_k^2\quad\text{for }k\ge1\text{ and all }\beta\ge\beta_0\text{ with }0.00343\le\Phi_{D_k}(\beta)\le0.01 .$$
Then every $\beta\ge\beta_0$ has some $k$ with $\Phi_{D_k}(\beta)\le1/100$, so the lattice theory has a gap at every $\beta\ge\beta_0$. If $g_k=g$, the size needed is at most $16D_0\,e^{23.8\,g\,(\beta-\beta_0)}$.

*Proof.* If $\Phi_{D_k}(\beta_k)\le0.01$, two doublings give $\Phi_{D_{k+1}}(\beta_k)\le70\,(70\cdot10^{-4})^2=0.00343$. Raise $\beta$ until $\Phi_{D_{k+1}}$ first equals $0.01$, and call that point $\beta_{k+1}$ (if there is none, the claim holds from there on). Between the last earlier point with value $0.00343$ and $\beta_{k+1}$, $\sqrt\Phi$ rises by more than $0.04141$ inside the window, because $\sqrt{0.00343}<0.05859$ (corrected, row 2573). Corollary 3 gives $\beta_{k+1}-\beta_k\ge0.0584/g_{k+1}$. The sum diverges. For constant $g$, $k\le1+g(\beta-\beta_0)/0.0584$ and $\log4/0.0584<23.8$. $\square$

So growth $g_k=O(k)$, that is $\mathcal R_D=O(\log^2D)$, is allowed. **Contrapositive (corrected, row 2573; the first version claimed this at the critical coupling itself, which does not follow).** Suppose some finite $B\ge\beta_0$ has no passing scale, and let $\beta_*$ be the first such coupling. Then there are couplings $\xi_k$, moving up to $\beta_*$, with $0.00343<\Phi_{D_k}(\xi_k)<0.01$ and
$$\sum_{k\ge1}\frac1{\sqrt{\mathcal R_{D_k}(\xi_k)}}<\infty .$$
So $\mathcal R_{D_k}(\xi_k)/\log^2D_k$ is unbounded. This is about the moving points $\xi_k$. It assigns no scaling dimension to the plaquette, and the check gives a family of local weights in which $\mathcal R$ vanishes at the critical coupling itself.

## 4. What this buys, and what it does not

1. **Compared with (VIR$_K$)** (row 708, Theorem TR). Both are conditions that let a seed climb, with a logarithm allowed in each (corrected, row 2573: the shared logarithm is with TR2 and BAND, rows 1613 and 1614, not with TR1). (VIR$_K$) compares a thermal sum of level derivatives with a thermal energy. (ACT) is an upper bound on one two-point function of the plaquette at one distance, asked only while $\Phi_D$ is in a fixed window. No implication between them is claimed.
2. **Size expected (GUIDE).** Asymptotic freedom makes the plaquette an operator of dimension 4, so $C(D/2)$ is of order $D^3\cdot D^{-5}$ and $\mathcal R_D$ has no power of $D$. Lemma 2 gives $D^4$ only if the variance of the action is also assumed to grow no faster than the volume. Boundedness alone gives $D^8$ (corrected, row 2573).
3. **U(1) test.** Theorem 1 holds for compact U(1). The check gives a proof that (ACT) fails there on some finite interval; that proof has had no check of its own. So a proof of (ACT) cannot apply unchanged to both models. The first version also claimed failure at the end point of the mixed SU(2) action; that is not supported here (corrected, row 2573).
4. **Not at a fixed physical size.** Even with constant $g$, Theorem 4 gives a gap at each $\beta$ and a size bound $e^{23.8g\beta}$. It does not give the seed at one fixed physical size, so it does not give the continuum gap by itself.
5. **Comparing two cutoffs (ARGUED; the check says the description of row 1010 is inaccurate, since its comparison is an integrated one, and gives a corrected conditional statement in its section "Cutoff comparison").** Row 1010 asks for a mixing exponent below $3/2$ times the one-loop exponent, because it charges an action difference of size $\epsilon$ per site by its sup norm $\epsilon m^4$. By Theorem 1 the cost is $m\sqrt{C(m/2)}\le\sqrt{\mathrm{Var}}$. If the variance along the path is at most a constant times $\epsilon^2m^4$, the cost is $\epsilon m^2$ and the condition relaxes to a factor below $2$. Missing: that variance bound, and positive transfer matrices along the path for effective actions.
6. **Status under rule 13(d).** (ACT) is a sufficient condition and is open. It is tooling. It is not progress on the crux.

## 5. Tests (GUIDE)

- `test_exact.py`: 4000 random families at 80 digits, 0 violations of (2) without the factor $1/\sqrt2$. The largest ratio is $0.70620$, below $1/\sqrt2=0.70711$. The first run in double precision (`test_angle.py`) showed 29 apparent violations. The same 4000 cases at 80 digits show none.
- `test_angle.py`: two-dimensional Ising ($L=D=4,6,8,10$) and five-state Potts ($2,4$) at four couplings. The derivative agrees with a finite difference, and (2) and Lemma 2 hold in every case. For Ising at $0.6$ of the critical coupling, $L=10$: derivative $0.350$, bound (2) $0.384$, the variance bound $\sqrt{\mathrm{Var}/2}=5.99$. At the critical coupling $D\sqrt{C(D/2)}$ is $2.83,4.15,5.49,6.83$: it grows like $D$, as it must for a relevant operator of dimension 1 in two dimensions.
- No gauge theory was run.

RESULT: Row 2572 (Claude Opus 5.6, lead session; checked with corrections in row 2573). PROVED: the change of the purity angle is at most $D\sqrt{C(D/2)/2}$, with $C(D/2)$ the correlation of two action slabs half a period apart, constant best possible; hence $|\partial_\beta\sqrt\Phi|\le0.709\sqrt{\mathcal R_D}$ and an unconditional bound of order $D^2$. Given (ACT), a bound on that one correlation up to $\log^2D$, the seed climbs to every $\beta$. (ACT) is open, is equivalent on bounded ranges of couplings to having a seed at each of them, and does not give a fixed physical size. No endpoint moved.
