# A one-cube criterion with inverse polynomial tolerance

Working argument by the OpenAI Codex lead, 15 December 2026. This supersedes the exponential accuracy in [Note 01](../parts/one-box.md), condition (P4), under the same matched Wilson hypotheses. It uses the doubling observation of the [phase note](phase.md). No Wilson bound at the required physical scale is asserted. All claims below depend on the stated comparison and continuum inputs, whose proofs are not certified here.

## Claim and imports

On one spatial cube of side $s$ use the same three ordinary sums as in (P4) and write
$$
 H=Z_2^2/Z_4,\quad D=H(1-Z_3^2/(Z_2Z_4)),\quad Z_j=Z(js/4;s^3).
$$
There exists a finite absolute $A>0$ such that a sufficient condition for the conclusion of the matched gap argument is
$$
                         D\le (2H)^{-A}.                        \tag{C1}
$$
The exponent is unevaluated and could be very large. A consequence independent of knowing its value is that failure of the gap forces a common inverse power lower bound at every size on the representative. It suffices to make $-\log D/\log(2H)$ unbounded there. A mere sequence with $D\to0$ and arbitrarily fast growth of $H$ does not meet that test automatically.

The [pinned notebook](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md) is the source for the following. Use the representative of §253 on all positive real rectangular lengths. Take the common tuning, compact list convergence, positivity, ordinary crossing, and the two readings of a skew torus (1022), as in §§415–417. Use (1017), the heat comparison (P3) of Note 01, and phase multiplication (1097). Only at the end use the implication of Proposition 791 **starting at (1676)**, including all of its construction and physical identification hypotheses. In particular this is a test on limiting ordered spectra above the whole leading level. It does not follow by checking one bare lattice.

The idea is to keep a narrow group of leading levels for a finite number of enlargements. The number of enlargements needed is logarithmic in the rank. For these steps the comparison of two positive power sums can use many repetitions of a *single* interpolation node. Its cost is independent of the number of leading terms. When the accuracy has reached the regime of Lemma 790, use the existing rank-dependent argument indefinitely. The sizes used in this first stage are different from those of Lemma 790.

## Conventions

Put $K=512$, $k=2K$, $R_0=16 k^3$. Fix one prime $p>2 k^3 R_0$ once and for all. It may be included in the fixed constant $C_1$ in the notebook. Every unspecified constant below may depend on these fixed numbers. With spectators understood write
$$
 Z(h;y)=e^{h e(y)}M(h;y),\quad e(y)=\ell y+\kappa(y),\quad
 M(h;y)=\sum_i e^{-h E_i(y)},\quad U_r(h;y)=\sum_{i>r}e^{-h E_i(y)}.
$$
Here $E_1=0$, $\kappa$ is nonnegative decreasing, and missing positions carry zero weight. For $v<x\le y$, $g=\log M(v;x)$, use
$$
 \log M(v;y)\le \frac{y}{x-v}g,\qquad
 E_i(y)\ge\frac{x-v}{y-v}E_i(x)-\frac{g}{x-v}.                     \tag{C2}
$$
Crossing also gives $M(x;y)\ge M(y;x)$ and $(x-v)\kappa(v)\le g$ at fixed spectators. If the first $r$ levels have $4E_r<E_{r+1}$, all $r$ have zero integer momentum. Otherwise repeated doubling of a nonzero label by (1097) would keep infinitely many distinct labels in this finite group. This part does not use (1667).

## An enlargement in one coordinate

Begin a round at time $t$, with $n=pt$, $B=pn$. Enlarge the three axes in turn, keeping the other two lengths as spectators. At step $j=0,1,2$ put $u=k^j t$ and $x=K u$. The active length ranges over $[n,B]$ before and $[n,k^3B]$ after. Assume for all input triples
$$
             U_r(u;y)\le e^{-d},\qquad
             u\sum_{i\le r}E_i(y)\le S\le1,\qquad
             d\ge d_* \log(2r) .                                \tag{C3}
$$
The constant $d_*$ will be sufficiently large and absolute. We show that at $ku=2x$ the new tail is at most $e^{-2d}$ and the new energy sum in these time units is at most $C_0(S+e^{-d})$, with $C_0$ absolute. For extrapolation $S\le1$ suffices. Propagating $S$ requires a smaller absolute bound specified below. The original lengths themselves satisfy the conclusion by taking powers. Consider $B\le b\le k^3B$.

**First get separation, without trying to amplify.** On the old interval $u E_{r+1}\ge d$, hence the first $r$ are stationary. From (C2) at reference $u$ starting at $n$ we have
$$
 \log M(u;b)\le C\log(2r),\qquad
 u E_{r+1}(b)\ge c d-C\log(2r)\ge c' d.                       \tag{C4}
$$
Here and below $c,c'>0$ are fixed, possibly very small. For the tail at $n$ we can do better by starting at $B$ instead. Since $b/B\le k^3$, $(B-u)/(b-u)\ge 1/(2k^3)$ and $n/u\ge p/k^2$, heating after the comparison yields
$$
 U_r(n;b)\le M(u;b)\exp(-(n-u)E_{r+1}(b))\le e^{-d}.
$$
Indeed $(n/u-1)/(2k^3)>2$ by the choice of $p$, so all fixed multiples of $\log(2r)$ are absorbed by increasing $d_*$. Since $M(n;b)\ge M(b;n)$,
$$
 \sum_{i\le r}(1-e^{-nE_i(b)})\le (b/u)S+e^{-d}.                 \tag{C5}
$$
When $S+e^{-d}$ is sufficiently small by an absolute factor, the right hand side is at most $1/2$, and $n\sum_{i\le r} E_i(b)$ is at most twice that right hand side. **Impose this smallness on the input of each step** in addition to (C3). It will be met by the finite iteration below. This proves the required sum estimate. The separation (C4) suffices for the tail argument even without (C5).

**Extrapolate in the length.** Use the same normalization as (1677). For $x\le h\le2x$ put
$$
 P_h(y)=Z(h;y)e^{-(h/x)y e(x)},\qquad
 Q_h(y)=Z(y/p;ph)e^{-(h/x)y e(x)}.
$$
As functions of $y$ both are positive sums of powers with bases in $[0,1]$ in fixed units. For $P$ read $y$ as time and use $e(h)/h\le e(x)/x$. For $Q$ use the same fact at $ph$. When $B/2\le y\le B$, both $y$ and $ph$ are in the old interval and both $h$ and $y/p$ are at least $Ku$. Insert the reciprocal shifts of (1022). They give identical shifted sums. Removing them costs at most twice the ordinary tails on either side because the first $r$ labels are zero. The leading factors in both original readings are at most one after normalization since $y,ph\ge x$. Therefore
$$
                 |P_h(y)-Q_h(y)|\le4e^{-Kd}.                     \tag{C6}
$$

Choose an even $m$ with $\epsilon d\le m\le2\epsilon d$ for a small fixed $\epsilon>0$, by increasing $d_*$. Write the two functions as moments of measures $\lambda,\nu$ in $z\in[0,1]$ at order $(y-B/2)/(B/(2m))$. The mass of each term includes its value at $B/2$. Let $c_1$ be the leading node for $\nu$. The leading $r$ nodes of $\nu$ are within $C/m$ of $c_1$, by $u E_i(ph)\le1$ and $B/(2pu)\le p/2$. They have total mass at most $r$. The rest has mass at most $e^{-Kd}$. Consequently, for $G(z)=(z-c_1)^m$,
$$
 \nu(G)\le r(C/m)^m+e^{-Kd},\qquad
 \lambda(G)\le\nu(G)+4\cdot 2^m e^{-Kd}.
$$
This uses positivity and (C6) at the first $m+1$ integer orders. For target order $a=(2b/B-1)m\in[m,2k^3m]$, take the Taylor polynomial of $z^a$ of degree $m-1$ at $c_1$. Its coefficient sum in modulus is at most $e^{2a}$ and its remainder on $[0,1]$ is at most $e^a G(z)$ by the derivative bound. Thus
$$
 |P_h(b)-Q_h(b)|\le e^{C_3m}\left[e^{-Kd}+r(C/m)^m\right]
                       \le e^{-Kd/2}.                            \tag{C7}
$$
First take $\epsilon$ sufficiently small so that $2C_3\epsilon<K/8$. Then make $d_*$ sufficiently large. Indeed $m\log(m/C)/d$ tends to infinity with $d$ for fixed $\epsilon$, while $\log r\le d/d_*$. The chosen $m$ works for every $h$.

**Isolate the tail in the time reading.** Let $v=b/p$. The reason to take $B=pn$ in this first stage is precisely that $n\le v\le k^3 n\le B$. Thus the crossed comparison at $v$ uses a known narrow band. In the variable $h/x$ the two lists in (C7) have bases
$$
 z_i=\exp(x e(b)-b e(x)-xE_i(b)),\qquad
 w_i=\exp(px e(v)-b e(x)-pxE_i(v)).
$$
They are at most one since $b,v\ge x$. Their leading values are each at least $\exp(-b\kappa(x))\ge(2r)^{-C_4}$ by $(n-u)\kappa(u)\le\log M(u;n)$. The $w$ tail at order one is at most $e^{-pKd}$. Compare the measures placing mass $z_i$ at $z_i^{1/m}$ and $w_i$ at $w_i^{1/m}$, using (C7) at $h=x(1+l/m)$ for $0\le l\le m$. With $c_2=w_1^{1/m}$ this gives
$$
 \sum_i z_i(z_i^{1/m}-c_2)^m
   \le r(C/m)^m+e^{-pKd}+2^m e^{-Kd/2}.
$$
Indeed $px E_i(v)\le pK$ for the first $r$. By (C4), for $i>r$ we have $z_i^{1/m}\le\exp(-Kc' d/m)\le1/4$ by reducing $\epsilon$ if necessary. In contrast $c_2\ge3/4$ by increasing $d_*$. Hence
$$
 U_r(x;b)\le (2r)^{C_4}2^m
        \big[r(C/m)^m+e^{-pKd}+2^m e^{-Kd/2}\big]\le e^{-2d}.
$$
The last choices can be made simultaneously by choosing $\epsilon$ first, then $d_*$. Monotonicity gives the assertion at $2x$. All spectator lengths were fixed through this calculation. Previously enlarged spectators cause no change of constants.

## Starting and stopping

Start with the cube of side one in units of $s$. The algebra before (P4) gives $r\le4H$, $U_r(1/2)\le16D$ and $E_{r+1}\ge2\log(1/(16D))$. Moreover for each of the leading $r$, $x_i=e^{-E_i/4}>1/2$ and $1-x_i\le3\sqrt D$ by the same squared residual. Thus $\sum_{i\le r}E_i\le24r\sqrt D$.

Take $t=3/4$. To initialize on $[pt,p^2t]^3$ change one side at a time directly from 1 to its target. Use (C2) at $1/2$ each time. The intermediate log counts at $1/2$ are at most $C\log(2H)$ and the first unwanted energy at least $c\log(1/D)-C\log(2H)$. Thus at time $t$ every intermediate tail is at most $e^{-d_0}$ with $d_0=c_5 A\log(2H)$, for an absolute $c_5>0$ and $A$ sufficiently large. At each change from 1 to $y$ apply (C5) with 1 in place of $n$, using the tail at time 1 just obtained. As $y$ is bounded by an absolute constant, the initial energy sum at time $t$ is bounded by $C(r\sqrt D+e^{-d_0})$. If $D=0$, apply this argument with an arbitrary positive upper bound as small as necessary.

After three successive enlargements the time is $k^3 t$ and all spatial sides range over $[n,k^3 B]$. Restrict to $[k^3 n,k^3 B]$ for the next round. This keeps $n=pt$ and $B=pn$ with the new units. Each individual enlargement doubles $d$. Stop at the first round boundary, including the initial one, with $d\ge C_* r$, where $C_*$ is large enough for the existing (1676) argument. At most $C_6\log(2r)$ individual enlargements are needed. At every step the energy sum is therefore at most
$$
                   (2r)^{C_7}(r\sqrt D+e^{-d_0})
$$
after increasing $C_7$ to absorb the geometric sum of errors. The constants are independent of $A,H,r$. Choosing $A$ sufficiently large enforces the smallness required in (C5) throughout, and $d_0\ge d_*\log(2r)$.

On the final range restrict to $[n,R_0 n]^3$. All first $r$ positions are stationary by the separation and doubling test, so the ordinary tail and every nonzero residue sum satisfy (1676). The remainder of Proposition 791 applies with its original $R_0,p,k$. In particular we do **not** apply its Lemma 790 with the larger interval factor $p$. This proves the claimed conditional improvement.

## What remains

The argument reduces a sufficient accuracy requirement. It supplies no reason why the thermal defect should be small on any actual matched box. The main open input is an upper bound in (C1) or a dynamical alternative. The proof uses limiting ordinary and skew readings on the same representative throughout. The finite checks in polynomial.py are algebraic controls only.
