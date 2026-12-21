# An exact bounded signed walk test under the true Wilson prefix law

21 December 2026 UTC. Working proof on [the paired test §§1–2](replicas138.md), with [WK138i](walk138i.md)'s finite-budget failure as the control. For four-dimensional pure isotropic Wilson SU(2), keep the same Haar normalization, both spatial halves, integrated time links, vertex invariance and each box's own Perron divisor. Same-family review only. The signed statistic below can be negative. It estimates a product mean exactly with no walk truncation bias. No estimate of that mean at the physical crossing has been obtained.

## 1. The conditional experiment

Fix a full outer history under the ordinary one-hidden-flip law $A$ or the two-separately-averaged-arc law $P$ of [NP137 §1](project137.md). At gate $i$ in a list of size $n$, $f,h$ are the true current-link densities at the same earlier $Y$ pins, with or without $X$, respectively. Do not condition the proposals on any future pin. Keep the cap of [LC135](local135.md), or the whole group. With cap mass $v$, normalized cap Haar $\nu$ and $q=v(f+h)/2$, put
$$
 a=(f-h)/(f+h),\qquad s_i=\int q a^2\,d\nu,\qquad
 \mathcal U=E\left[1-\prod_i(1-s_i)\right].
$$
The paired-test bound is $vp_\sigma(U)\le L$, $L=C\ell^{3/2}$ on the cap, for a normalized conditional six-face tilt $p_\sigma$ with $|\sigma|\le6\beta$. For all links with whole-group cap instead use $L=C(1+\beta)^{3/2}$ by the same polar estimate. Increase $L$ to at least one.

Draw one $U$ from $(f+h)/2$ by a fair label and one field. Off cap the score is zero. Otherwise, given this **same** $U$, run independent walks from zero. Every proposal in every walk independently chooses a fair sign, draws a fresh conditional field for $f$ or $h$ at the original pins with the appropriate new posterior labels, and accepts a step of that sign with probability $vp_\sigma(U)/L$. The field is never conditioned on $U$. Kill that walk on its first return to zero at a positive accepted count. Run at most $b$ rounds, except that a walk with zero acceptances is extended until its first accepted step. Give a killed walk mark $Z=0$, otherwise the sign of its first accepted step.

Given $U$, acceptance times are independent of the accepted signs, which have mean $a$. At any deterministic positive accepted horizon the first-return paths cancel in the signed mean: their initial balanced segment and its sign reverse have the same weight. Hence
$$
 E Z=a,\qquad E Z^2=r,\qquad
 0\le r^2-a^2\le 4L/[(b+1)q].                                    \tag{1}
$$
Indeed $r=E u_D$ where $D$ is binomial with parameters $b,q/L$ and $u_l$ is the nonlazy survival probability of the paired test. The extension leaves $u_0=u_1=1$. Use $u_l^2-a^2\le4/(l+1)$ there and Jensen. Opposite nonzero marks on a pair have probability $(r^2-a^2)/2$. Thus the spurious unsigned survival in WK138i can cancel at finite budget, including exactly zero bias.

## 2. Keep the output in a fixed interval

An immediate unbiased product of signed pair scores could be as large as $2^n$. Use a variable number of replicas and one additional coin. Start $W=1$, $j=0$. At a visited gate set
$$
 k=(j+2)^2,\qquad b=\lceil k(k-1)nL\rceil,\qquad
 T=\frac{(\sum_{l=1}^k Z_l)^2-\sum_{l=1}^k Z_l^2}{k(k-1)} .
$$
Use $k$ independent walks as above at the shared $U$, with new randomness at every gate. Stop the gate early and take $T=0$ if fewer than two walks remain alive. Off cap set $T=0$.

* For $T\ge0$, set $W=0$ and stop the list with probability $T$, otherwise leave $W,j$ unchanged.
* For $T<0$, replace $W$ by $W(1-T)$ and increment $j$ by one.

Because $T$ is the average over distinct ordered pairs, $E[T\mid\text{history, past trials}]=s_i$ for every incoming $j$. The conditional mean multiplier is $1-s_i$. Extend the stopped zero through all remaining gates. Since $-1/(k-1)\le T\le1$,
$$
 0\le W\le\prod_{h=2}^{j+1}\frac{h^2}{h^2-1}=\frac{2(j+1)}{j+2}<2,\qquad
 E[1-W]=\mathcal U,\qquad |1-W|\le1.                               \tag{2}
$$
Every computation of the second term in $T$ matters. At two accepted steps with positive-sign probability $3/4$, signed survival has mean $1/2$ while unsigned survival has mean $5/8$. The corresponding independent pair expectations are $1/4$ and $25/64$. Reusing a walk would give $5/8$ even for the signed square.

The conditional probability of incrementing $j$ is at most $\binom k2 2L/(b+1)\le1/n$ by (1), since a negative score requires an opposite surviving pair. The denominator $q$ cancels on integrating $q\,d\nu$. Therefore reaching stage $j$ costs probability at most $\binom nj n^{-j}\le1/j!$, by iterated conditioning. At a visited gate the expected field count is at most
$$
             1+kL+k(k-1)[b\,s_i+4L(1+\log b)] .
$$
Charge blank extensions by $kL$ in the cap integral. At each earlier round the number of live walks, provided at least two remain, is bounded by the number of ordered live pairs. Sum their survival bounds as in (1). The kill probability at a visit is at least $s_i$ because $E T_+\ge E T$. Thus the expected sum of $s_i$ over visits to stage $j$ is at most the probability of reaching it. Summing the displayed costs, including at most $n$ visits per stage and the factorial tail, gives
$$
             E[\#\text{ conditional fields}]=O(nL(1+\log(nL))).
$$
For whole-list precision $\epsilon$ and failure probability $\eta$, $\lceil1/(\eta\epsilon^2)\rceil$ independent outer histories with independent auxiliary experiments suffice by Chebyshev. These are ideal conditional draws. Even one exact field can require exponential rejection work as in the paired test. No faster order than WK138i is claimed.

## 3. Two different sufficient upper bounds

For [FP136 (2)](prefix136.md) keep its actual suffix, initial pins, logarithmic caps and calibration. Since $1-\prod(1-s_i)\ge(1-e^{-1})(1\wedge\sum s_i)$, a bound $\mathcal U_A\le1/5000$ leaves margin for $1/3000$ after the vanishing projection and tail errors of LC135 (4). This tests the capped exact triangular integrals before projection.

For the projected law take **all links** of a G4 box with the whole group. Then
$$
 \mathcal U_P\le1/44\quad\Longrightarrow\quad
            1+\theta(M)\le (88/79)^2<5/4.                           \tag{3}
$$
Here are the constants. Let $H=P_X\otimes P_Y$, $z=H_{<i}/P_{<i}$, $z'=z h/f$, $c=\prod_{l<i}(1-s_l)$. Put
$$
 g(z)=\begin{cases}\sqrt z&z\le1,\\3/2-1/(2z)&z\ge1.\end{cases}
$$
This differentiable concave function lies between zero and $\min(\sqrt z,3/2)$. For $z,w>0$, $w\ne z$, set
$$
 D(z,w)=2z(z+w)\frac{g(z)+g'(z)(w-z)-g(w)}{(z-w)^2}\le3 .
$$
Below one the expression is at most $\sqrt z$, above one it is $1/z+1/w$. For $z=1+v,w=a^2$, $v\ge0,0\le a\le1$, the coefficients of $z(z-w)^2(3-D)$ in ascending powers of $v$ are
$$
 2(1-a)^2(1+3a+a^2),\quad (1-a)(4+10a-7a^2-3a^3),\quad
 2+6a-9a^2+2a^3,\quad 2a .
$$
For $z=a^2,w=1+v$ the coefficients of $w(z-w)^2(3-D)$ are
$$
 (1-a)^2(3+5a+3a^2-a^3),\quad (1-a)(9+6a-a^2-5a^3+a^4),\quad
 9-3a-3a^2-2a^3,\quad 3-a .
$$
All are nonnegative by bounding powers on $[0,1]$ (the first list's cubic third coefficient is concave with positive endpoints). Substitute $w=z'$ and take the $f$-expectation to get a conditional drop in $g$ at most $3s_i$. Thus the drop in $cg$ is at most $(3+3/2)c s_i$. Telescope from $z=c=1$ and use $c_{\rm end}g(z_{\rm end})\le\sqrt{z_{\rm end}}$. The affinity is at least $1-(9/2)\mathcal U_P$, and at most $(1+\theta(M))^{-1/2}$ by NP137 §2. This proves (3).

The next estimate is an actual signed upper on each of [G4](four138.md)'s four boxes at [AP138](application138.md)'s finite crossing outside the [RT139](rate139.md) exclusion, or the ordinary suffix bound on its own inputs. An independent tiny neutral mode would still violate (3) through the full trace. The bounded statistic changes neither the order of physical limits nor the matching obligations. [Finite controls](signedcuts139.js) use toy probabilities, with no Wilson simulation.

V8 replay gave 96 walk parameter cases. At the symmetric two-step four-walk control the negative probability was 0.3984375 and kill probability 0.0703125. The weighted-covariance lower at trace 5/4, 3/2 and 2 was respectively 0.36347277, 0.65065243 and 1.08433119. These diagnostics cover formulas, not the actual asymptotic upper.
