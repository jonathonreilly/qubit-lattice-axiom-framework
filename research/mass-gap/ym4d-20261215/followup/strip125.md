# ST125. Joint transport tails on thin Wilson strips

21 December 2026 UTC. Working proof on pure isotropic four-dimensional Wilson SU(2), probability Haar, plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$, $\beta>0$. No empirical or framework premise. All torus sides are even and at least four. The crossing includes all the links between the two rows and both spatial half-weights. Normalize the transfer by its actual Perron value in each direction. This strengthens [round 124 (3)](sources124-slow.md) on the range used for the wall windows.

## 1. Statement

Choose one coordinate as transfer axis. On each step prescribe any finite list of oriented row paths of lengths $1\le n\le b$ with no underlying row link used twice anywhere **within that step**. A strip compares the path product with that on the next row, transported at both endpoints by the actual crossing links. Call the chord between the two unit quaternions $D_\gamma$. Paths on different steps can use identical positions. Let $k$ be their total number. For $0<\eta\le c_0/b$ with $c_0$ a small absolute constant,
$$
 \boxed{\quad \Pr_{\rm ord}\{D_\gamma\ge\eta\ \text{for every strip}\}
 \le \exp\{k(C-c\beta\eta^2/b)\}. \quad}                         \tag{1}
$$
The constants are absolute, including for bent paths. Several transfer axes are allowed by retaining the largest of at most four groups, losing at most a factor four in the exponent when it is negative. No independent sampling is assumed. A path repeated on one crossing cannot be charged repeatedly by this proof.

## 2. A shifted Gaussian bound with arbitrary positive exterior

Work first on one crossing and transport the next row into the first frame. Denote the row tuples by $x,y$. For a path use its oriented link coordinates $x_i,y_i$, conjugating both for reversed links. This preserves Euclidean distance. Write
$$
 K(x,y)=\exp(-\beta |x-y|^2/2).
$$
Let $H(x,y)$ be an integrable, real symmetric, entrywise nonnegative kernel with nonnegative quadratic form on bounded functions in row Haar measure. For any $j$ disjoint paths on the crossing,
$$
       \int HK\,1_{\{\text{all }j\text{ fail}\}}
       \le e^{j(C-c\beta\eta^2/b)} \int HK,                        \tag{2}
$$
where failure means chord at least $\eta$. Here and below integrals include both row variables.

For a single path put $P_i(x)=x_1\cdots x_i$, $P_0=1$, and
$$
 d_i=\operatorname{Ad}_{P_{i-1}(x)}(x_i y_i^{-1}),\qquad
 V=\sum_i |x_i-y_i|^2.
$$
Then $P_n(x)P_n(y)^{-1}=d_n\cdots d_1$. The difference of this product from $1+\sum_i(d_i-1)$ has norm at most $\sum_{i>l}|d_i-1||d_l-1|\le (n-1)V/2$, by telescoping the preceding partial products of unit norm. The real part of the sum of increments is $-V/2$. On failure one of the six signed imaginary coordinate units $u$ thus gives
$$
  \sum_i u\cdot\operatorname{Im} d_i\ \ge\ (\eta-nV)/\sqrt3 .
$$
Use this weaker version also when the right side is negative. Fix one choice per path and estimate the set where the displayed inequalities hold. For $t=\eta/(16b)$ set
$$
 (Tx)_i=\exp(-t\operatorname{Ad}_{P_{i-1}(x)}^{-1}u)\,x_i.
$$
Use all chosen paths simultaneously and fix untouched coordinates. On each path the change in the logarithm of $K$ divided by $\beta$ is
$$
 (\cos t-1)\sum_i\operatorname{Re}d_i+\sin t\sum_i u\cdot\operatorname{Im}d_i
 \ \ge\ -nt^2/2+t\eta/(2\sqrt3)-tnV
 \ \ge\ \eta^2/(100b)-\eta V/16 .
$$
Replace $\beta$ in $K$ on those paths alone by $(1-\eta)\beta$, writing $K'$ for the new kernel. The change relative to the original unshifted $K$ now includes $+\beta\eta V/2$ per path in addition to $1-\eta$ times the preceding change. Thus
$$
              K'(Tx,y)\ge e^{j\beta\eta^2/(200b)} K(x,y).
$$

For a Gaussian kernel with possibly different widths on different coordinates, Fourier inversion represents it as an average of products of unit complex exponentials with conjugate frequencies. Consequently
$$
 (\int H K'(Tx,y))^2\le (\int H K'(Tx,Ty))(\int H K'(x,y))
$$
by Cauchy in the nonnegative form integrated over frequencies. No change of Haar variables by $T$ is made. Broadening a Gaussian from $\beta$ to $\alpha\beta$, $0<\alpha\le1$, on $q$ real coordinates increases its integral against $H$ by at most $\alpha^{-q/2}$ by comparing the Fourier densities pointwise under this same nonnegative form.

On each path
$$
 |Tx-Ty|_{\rm path}\ge(1-2nt)|x-y|_{\rm path}.
$$
Indeed the difference of the two left multipliers at position $i$ has norm at most $2t\sum_{l<i}|x_l-y_l|$ by conjugation and telescoping. The strictly lower triangular sum has Euclidean operator norm at most $n$. Hence, using entrywise nonnegativity, $K'(Tx,Ty)$ inside the integral can be bounded above by the unshifted Gaussian at $\alpha=(1-\eta)(1-2bt)^2$ on the marked coordinates. There are at most $4bj$ such real coordinates. The total Fourier comparison costs $\exp(Cbj\eta)\le\exp(Cj)$. Sum over the $6^j$ choices. This proves (2). It also explains why an uncontrolled exterior with just pointwise positive entries would not suffice.

## 3. Paying on every crossing

For one marked step let $R$ be the normalized unmarked operator and $A$ its kernel with all the chosen failure indicators inside the integral over the crossing links. Both are real symmetric and invariant under separate vertex gauges of the two rows. Row reversal transports each chord isometrically. We have $0\le A\le R$ entrywise and $R$ positive semidefinite. We do **not** assume $A$ positive semidefinite.

Let $p$ be the even length of this axis. Set $B=A^{(p-2)/2}R A^{(p-2)/2}$. This is both entrywise nonnegative and positive semidefinite. Thus
$$
 \operatorname{Tr} A^p\le\operatorname{Tr} A^{p-1}R
    =\operatorname{Tr} AB
    \le e^{j(C-c\beta\eta^2/b)}\operatorname{Tr} RB
    \le e^{j(C-c\beta\eta^2/b)}\|R\|_p^2\|A\|_p^{p-2}.              \tag{3}
$$
The first comparison integrates the nonnegative cyclic kernel. For the middle comparison, change the next row by the crossing gauges in $A$. Separate gauge invariance of $B$ and of the half-weights leaves exactly (2) with $H$ equal to $B$ times those two weights and the constant normalization. The last comparison is Schatten Hölder. These kernels are bounded on the compact finite lattice. Even $p$ makes the left side $\|A\|_p^p$, so the marked Schatten norm pays half the exponent. Taking the cyclic trace of the actual list of $p$ operators, differing from step to step, and applying Hölder cancels $\|R\|_p^p=\operatorname{Tr}R^p$ in the denominator. This proves (1) after changing constants. In particular an operator-norm estimate with a dimension loss is unnecessary.

## 4. Consequences on the moving walls

In [CW124 §3](tensor124.md) test the **actual** chord of each partial axial strip at threshold $\eta=\epsilon b^{-2}$, including the full strip and all base transverse faces. In the axial frame this is precisely the deviation from the base transverse link, with the final transport included at the top. These tests suffice in the proof there wherever the sum of the individual plaquette chords was used. They need not bound that sum. The tests defining the restricted integrals themselves are unchanged.

In any specified list of $q$ disjoint padded candidate intervals for one tube, choose one failed witness in each. For a transverse spatial transfer axis the marked paths from different intervals on one crossing are disjoint because their times differ. For a temporal axis they are on distinct steps. Taking the largest axis class and summing over at most $[C(b+1)^4(T+9)]^q$ choices gives
$$
 \Pr_{\rm ord}(\text{all }q\text{ intervals fail})\le
     \left[C(b+1)^4(T+9)e^{-c\epsilon^2\beta/b^5}\right]^q.         \tag{4}
$$
Here $T=\lceil C_1 b\log(2+\beta)\rceil$. Under
$$
              b^5\log(2+\beta)\le c_*\beta
$$
the bracket is at most $(2+\beta)^{-A}$ for any fixed required $A$ by choosing $c_*$ sufficiently small. [NW124 (2)](neutral124.md) applies to the **whole** list in one seam-free band, costing a factor eight and a square root. For two replicas drawn given the same record, use Cauchy on each split of failures between the two copies, then sum over splits as in CW124 (2). This costs another square root, even when the conditional law can concentrate. No power of a marginal probability was used.

It follows on the other premises of [WS124 §5](walls124.md) and NW124 that their wall-information and overlap conclusions hold with this mesh condition replacing $b^6\le c_*\beta$. Keep $b\le\sqrt m$ dividing $s=m^{12}$, $L\ge c m\log S$ in the NW124 range, $\beta\to\infty$ polynomially bounded in $m$, and the same padding $O(b\log m)$ and thickening. With $\beta\ge c'\log m$ this permits a wall fraction per layer $O(1/b)$ at dyadic $b\asymp\min(\sqrt m,(\beta/\log(2+\beta))^{1/5})$. Total band size can still be of order $s^3\log m$. The common signal between two shifted grids may stay large even if all conditioned interiors exchange. A shared static bit has zero increment on every crossing. A gapless Gaussian field also has small local increments after multiplying it by a small scalar, with all information preserved by that invertible change. Thus (1) does not give a physical rate.

**Reading and decision.** Searches of main and open PRs for Wilson strip transport, Wilson Schatten crossing and Wilson Gaussian domination returned no matches. A literature search on tails and reflection inequalities located E. T. Tomboulis and L. G. Yaffe, *Finite temperature SU(2) lattice gauge theory*, Appendix I.A (A1.1)–(A1.3), on expectation comparisons by bisection. No such comparison or external tail theorem enters here. [GA30](activation30.md) uses a Schatten bound with fractional padding. Here the intervening positive operator in (3) pays for an indefinite mark. The [finite check](strip125.py) tests the nonlinear shift, path order and cyclic sandwich and exhibits the failure of duplicating a path. Next test long transport with the intervening row law retained. The gain here is simultaneous short transport and a larger allowable mesh. The upper on the surviving information, the identification of a nontrivial continuum theory and independent checks are open.
