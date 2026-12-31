# SD311. An ordinary Wilson purity of 79/100 suffices for contraction on every larger cube

31 December 2026 UTC. Working argument using the comparison geometry of [HS263 §§2–3](drift263.md), [JP262 §2](parity262.md), [OR263 §§2–3](orbit263.md), [CR141 (5)](critic141.md) and the ordinary case of [DP256 (1)](drift256.md). [Rational interval proof of the scalar estimate](drift311.cpp) and [controls](drift311.py). Same-family research, no independent verification or empirical premise.

## 1. Scope and test

Use four-dimensional isotropic pure Wilson SU(2), probability Haar, cost $\beta(1-\mathrm{Tr}(U_p)/2)$ per positive face. Use both spatial half weights, integrated time links, the entire invariant row space and the actual top normalization $R=T/\|T\|$ on each spatial box. Keep one $0<\beta<\infty$ throughout the side changes. Let $Z_B(t)=\mathrm{Tr}R_B^t$. There are absolute $c>0$ and $M_0$ such that for every even $M\ge M_0$, on taking $B=(2M)^3$,
$$
 \boxed{\quad \frac{Z_B(2M)}{Z_B(M)^2}\ge\frac{79}{100}
 \quad\Longrightarrow\quad
 \|R_{l^3}^h v\|\le e^{-c h/M}\|v\|
 \quad(l\ge2M,\ h\ge0,\ v\perp\Omega_{l^3}).\quad}                 \tag{1}
$$
Here $l,h$ are integers. In particular $Z_B(M)\le10/\sqrt{79}$ suffices. Neither numerical hypothesis is established on the interacting scaling path.

[OR263 (1)](orbit263.md) used $41/50$. [SG267](signed267.md) rules out adding **only** a signed four-axis correction to its fixed potential with its pointwise spectator entropy relaxation in a single-barrier proof even at .7988. We change all three shift weights and the threshold for turning on a quadratic term, keeping a negative coefficient only where no spectator estimate is used. The bound below operates on the four parity classes simultaneously, without replacing the three nonzero classes by the worst multiplicity. The coefficients were selected by numerical exploration of the relaxed drift. The proof uses a separate exhaustive enclosure.

## 2. One common cover

On rectangles with sides $n_i$ divisible by four let $I$ be the ordinary raw integral. For nonempty $D\subset\{1,2,3,4\}$ let $J_D$ be the partition on adjoining the period $n_j/2$ on $j\in D$, zero elsewhere. Put
$$
 Y_D=J_D/\sqrt I,\quad X_i=\log Y_{\{i\}},\quad
 T_r=\sum_{|D|=r}(Y_D-1),\qquad
 S=.78T_2+T_3+.94T_4 .
$$
Define
$$
 \Phi=\sum_i X_i+.023T_2+.000001T_3-.07T_4+.18(S-.145)_+^2,\qquad
 b=.36(S-.145)_+ .                                                   \tag{2}
$$
The derivatives with respect to the individual $Y_D$ of sizes two to four are
$c_2=.023+.78b,\ c_3=.000001+b,\ c_4=-.07+.94b$.

In reading $i$ as time, put $x=\rho^{n_i/2}$ for each excited eigenratio of the ordinary spatial transfer, with multiplicity. Use the joint half-translation signs of the three spatial axes, and put
$$
 u=\sum x,\quad Z=1+u,\quad V=1+\sum x^2,\quad
 A=\sum x\log(1/x),\quad B_*=\sum x^2\log(1/x).
$$
Zero weights cost zero. Let $x_j,A_j$ be the mass and entropy sum for labels with exactly $j$ odd indices, $j=0,1,2,3$, excluding the vacuum. Thus $A=\sum A_j$. Write $R_* = V^{-1/2}$. When $i\in D$, the signed trace in this reading is
$$
 X_i=\log Z-\tfrac12\log V,\qquad
 Y_D=R_*(1+\sum\sigma_D x),
$$
where $\sigma_D$ is the product of signs along $D\setminus\{i\}$. This cancels the ordinary top exactly in both lengths. If $i\notin D$, the spectator $J_D$ has positive semidefinite transfer on the spatial quotient. These are the two cases of HS263.

As in OR263, change one side $n_i=n$ to $n+4$ by interpolating the fixed transfers in that reading with real exponents. Only integer endpoints need be common integrals. With dot denoting a derivative in log length, the active derivatives are
$$
 \dot X_i=-A/Z+B_*/V,\qquad
 \dot Y_D=-R_*\sum\sigma_D x\log(1/x)+Y_DB_*/V \quad(i\in D).
$$
For $i\notin D$ we have
$$
 (\log Y_D)^{\cdot}\le\log Y_D+\tfrac12\log V+B_*/V.                     \tag{3}
$$
Indeed the log length derivative of a positive log trace is the log trace minus the entropy of its normalized powers. Discard the nonnegative numerator entropy and retain the entire denominator contribution. The sign of $c_4$ never enters this inequality.

In the active entropy term the coefficients on $A_j$ from the nonsingletons before the factor $R_*$ are
$$
 a=(3c_2+3c_3+c_4,\ c_2-c_3-c_4,\ -c_2-c_3+c_4,\ -3c_2+3c_3-c_4).
$$
This follows by summing the three single spatial signs, the three pairs and the triple for each fixed label. No energy symmetry between different labels is required.

## 3. A scalar bound with all four classes

Use $x=(e,f,g,j)=(x_0,x_1,x_2,x_3)$ in this section only, all nonnegative. Let $u=e+f+g+j$, $d=(1,6,12,8)$ and permit
$$
 .020\le u\le.25,\quad 0\le v\le\sum_i x_i^2/d_i,\quad
 V=1+v,\quad Z=1+u,\quad R_*=V^{-1/2}.
$$
Form the three signed excesses
$$
 z_2=e+(f-g)/3-j,\quad z_3=e-(f+g)/3+j,\quad z_4=e-f+g-j .
$$
Use $Y_r=R_*(1+z_r)$, $T_r=\binom4r(Y_r-1)$, all $X_i=\log(ZR_*)$ and (2) to define the scalar $\Phi$ and coefficients. Define
$$
 H=(4+6c_2Y_2+4c_3Y_3+c_4Y_4)/V,\qquad
 C_i=1/Z+R_*a_i-H x_i/d_i,\qquad \psi(z)=(1+z)\log(1+z).
$$
Then
$$
 \begin{split}
 \Phi/4\le.171\ \Longrightarrow\
 &u\le.205,\quad b<.45,\quad H>0,\quad \min C_i>.35,\\
 &3\log Z+R_*[3c_2\psi(z_2)+c_3\psi(z_3)]
   -\sum_i C_i x_i\log(d_i/x_i)<-.001.                               \tag{4}
 \end{split}
$$
As always the summand at zero is zero.

**Exhaustive enclosure.** The linked C++17 runner proves (4) by bisection starting at $[0,1/4]^4\times[0,1]$, parameterizing $v=r\sum x_i^2/d_i$. At each cell intersect the interval for $u$ with the tested upper and exclude cells disjoint from the tested range. Exclude a cell on $\Phi$ only by its lower bound. Otherwise certify every conclusion or split into closed children covering the parent. The coordinate choice for splitting is only for speed. Arithmetic rounds out at denominator $10^9$ using signed integers, with products in 128 bits. No floating comparisons enter.

Here are the nontrivial enclosure rules. Use the degree six and five alternating bounds for $\log(1+x)$ at the endpoints for $0\le x\le.30$, and $1-v/2\le R_*\le1-v/2+3v^2/8$. The function $\psi$ increases on $[-.30,.30]$. At the upper endpoint $z$ bound it by $z+z^2/2-z^3/6+5z^4/42$ by summing the absolute series tail from degree four with coefficients at most $1/12$. This polynomial is used only as an upper, multiplied by positive factors. Each $x\log(d/x)$ increases up to $.205$ for the specified $d$. At the cell lower endpoint use zero for zero and otherwise remove factors of two from $d/x$ down to $y\in[1,2]$. Use the first eight positive terms of $2\operatorname{arctanh}((y-1)/(y+1))$ for both the reduced argument and two, rounding the fraction down. This suffices after proving $C_i>.35$. With the command in the source the run visited 1936645 boxes including internal nodes, accepted 794412 by the drift test, maximum accepted depth 46, largest accepted upper $-1000004/10^9$. This is a computational part of the working proof.

## 4. The barrier at integer cubes

At a cube, averaging over the spatial permutations gives exactly the three $z_r$ above. The weight $x_i$ in a class of $i$ odd indices is equally distributed among its $\binom3i$ labels. In each label, reflecting the $i$ odd momenta produces at least $2^i$ distinct states at the same energy. Neither index zero nor the Nyquist index can be odd on a side divisible by four. This gives the bound $x_i/d_i$ on an individual level and the stated bound on $v=V-1$. No extra multiplicity at zero momentum was used.

At the starting cube let $p=V/Z^2$. Then $p\le1/Z$ by largest mass and $p\le(1+u^2)/Z^2$. Thus $p\ge.79$ gives $u<.14$ by the smaller root, $X=-\tfrac12\log p<.11787$ and $d'=e^X-1<.1251$. Set $m'=(f+g+j)/\sqrt V\le.14$. Then $T_2\le6d'-4m'$, $T_3\le4d'$, $d'-2m'\le T_4\le d'$. Consequently
$$
 \Phi-4X\le .068004d'+.048m'+.18(9.62d'-.145-3.12m')_+^2 <.211 .
$$
Insert $d'=.1251$ and use convexity in $m'$ to check the two endpoints. This starts $\Phi/4\le.171$, $u\le.205$.

On each cube with these two bounds, stop if $u\le1/31$. Otherwise increase all four sides by four, one at a time. Write $h_0=\log(1+4/n)$ at the starting side $n$. The claim is that for all sufficiently large $n$ uniformly in the coupling
$$
                    \Delta\Phi<-.001 h_0.                              \tag{5}
$$
First, during these four steps every active $u$ is below $.25$. Indeed each $X_i$ starts at most $\log(1.205)$. While active it decreases since $x/Z\ge x^2/V$ for every excited weight in this range ($x Z\le.25(1.25)<1$). Its $u$ decreases directly. While a spectator its positive change is $O(h_0)$ by (3). At each next integer endpoint a reading with $X_i\le\log(1.205)+O(h_0)$ has $u<.25$ by $X_i\ge\tfrac12\log(1+u)$ and then $X_i\ge\log(1+u)-\tfrac12\log(1+u^2)$, increasing up to one. This proves the induction. For these estimates $B_*$ is uniformly bounded since $x\log(1/x)\le1/e_{\rm Euler}$. Every active $Y_D$ is at most $e^{X_i}$, and for a spectator apply (3) to its log. Thus all $Y_D\le1.205+O(h_0)$, including during interpolation. In particular $b\le.659$ for large $n$.

At the ending cube, (5) preserves the potential bound. As just shown $u<.25$ there, so (4) restores $u\le.205$ if $u\ge.020$ and otherwise this already holds. This avoids making any global bound on $X$ from the signed potential alone.

## 5. Proof of (5) and the limits

Suppose a sequence $n\to\infty$ violates (5). The coefficients $1/Z+R_* a_i$ of the negative active entropy terms are all greater than $.09$. Indeed $1/Z\ge.8$, $.8\le R_*\le1$ and
$$
 a=(-.000997+6.28b,\ .092999-1.16b,\ -.093001-.84b,\ .001003-.28b)
$$
with $0\le b\le.659$. At this preliminary step keep **all** $B_*$ contributions as bounded terms. Every spectator coefficient is positive, bounded and bounded away from zero, including $c_3\ge10^{-6}$. Their derivatives in (3) have bounded positive parts, using $Y_D\log Y_D$ for a nonsingleton. Thus the integral of $A$ over the four steps, and the integrals of the negative parts of all spectator derivatives of $X_i,Y_D$, are $O(h_0)$ along the violations. This follows by integrating the derivative of (2) before making any symmetry replacements. The active derivative formulas then also give total variation $O(h_0)$ for each of the quantities in (2), including the always-active four-axis term.

At each active point the eight ratios $Y_D e^{-X_i}$ for $i\in D$ are the character means of the thermal parity probabilities. Fourier inversion gives every such probability within $O(h_0)$ of its initial cube value in that orientation. In particular within a weight class the label masses differ by $O(h_0)$, since multiplication by the current $Z$ is bounded. Reflection multiplicities still hold on the mixed box, without permuting unequal sides. Every individual weight in class $i$ is at most $x_i/d_i+O(h_0)$, where again $x_i$ is the current excited class mass. Hence
$$
 V-1\le\sum x_i^2/d_i+O(h_0),\qquad
 B_*\le\sum_i (x_i/d_i) A_i+O(h_0) A,\qquad
 A_i\ge x_i\log(d_i/x_i)-O(h_0).
$$
The last error is uniform at zero by $z\log(1+a/z)\le a$. All active $u$ exceed $.020$ for large $n$ since $u\ge X_i$ and initially $X_i\ge u-u^2$ with $1/31<u\le.205$.

Every size-$r$ nonsingleton amplitude differs from the current $Y_r$ of §3 by $O(h_0)$, using the average over active subsets of that cardinality and comparing all amplitudes to the symmetric starting cube. The three spectator singletons agree with the current active $X_i$ to this accuracy as well. Thus the scalar point satisfies the hypotheses of (4) up to $O(h_0)$. By compactness all its limit points satisfy the closed hypotheses exactly. Consequently $H>0$ and $\min C_i>.35$ for large $n$ by the strict margins in (4).

There are three spectator singletons, three spectator pairs and one spectator triple. Substitute (3) and the active formulas. The sum of the coefficient terms multiplying $B_*$ is $H+O(h_0)$, accounting for all fifteen normalized amplitudes or logs. We obtain
$$
 \begin{split}
 \dot\Phi
 &\le 3\log Z+R_*[3c_2\psi(z_2)+c_3\psi(z_3)]
      -\sum_i (1/Z+R_*a_i) A_i+H B_*+O(h_0)(1+A)\\
 &\le -.001+o(1)+O(h_0)A .
 \end{split}
$$
Here (4) applies by the same compactness and continuity argument. The error containing $A$ has integral $O(h_0^2)$. Integrating over length $4h_0$ contradicts the supposed violation. This proves (5).

The maintained potential is bounded below by an absolute constant since the amplitudes are bounded and $X_i\ge0$. Summing (5) therefore reaches $u\le1/31$ at a side $n_*\le C M$ with absolute $C$. Apply DP256 (1) at $n_*/2$. For intermediate sides $l$ between a visited $n$ and $n+4$, use the ordinary enlargement comparison CR141 (5) at time and comparison time $n/2$, as in OR263 §5. The log heat increases by a factor at most $(1+8/n)^3$, so the heat excess stays below $1/2$ for sufficiently large $M$. Taking $n/2$ roots on these sides and using $n\le CM$ proves (1).

The state in (1) can be any normalized nonzero centered survivor after an arbitrary previous wait, with no lower on the overlap. Use stationary time first and then the spatial limit at each cutoff. If $m$ is inverse lattice spacing, $M/m\to A_0\in(0,\infty)$, and the test holds along the matching sequence, take $h=\lfloor mT\rfloor$ for each fixed $T>0$. Assume convergent means and positive-time translated Gram functions on a total matched space with constants and a strongly continuous translation semigroup. To use only positive-time Grams, compare squared norms at positive delays $s$ and $s+T$ using the difference of the floored times in (1), then let $s\downarrow0$ and use density. The spectral theorem then gives a simple vacuum there and lower edge at least $c/A_0$. This is the stationary conclusion. Unselected Gibbs identification, an interacting total construction and a group-general theorem remain separate.

## 6. Discrimination, including an adverse signed test

* A two-state weight $x=\rho^M=.13$ gives $(1+x^2)/(1+x)^2$ between .79 and .82. It therefore distinguishes the two ordinary tests, as does the first witness of SG267. The second SG267 list also tests the sign. Delete just $-.07T_4$ from (2) and take $f=.165$, $v=f^2/6$, other masses zero. Then $b=0$, $\Phi/4<.167$, $C_1<.772$ and $f\log(6/f)<.594$. The relaxed drift in (4) exceeds $.003$ by the fourth-order lower on $\log(1+f)$ and $\psi(.055)\ge.055$. A collapsing sign with $M(-\log\rho)\to0$ gives purity tending to $1/2$, independent of its stationary probabilities. A fixed positive physical energy passes at sufficiently large fixed $M/m$. A gap with very large degeneracies need not pass. The directional reset comparison in OR263 §5 has purity tending to $e^{-1/4}<.79$ even with growing gap.
* For the zero-oscillator-deleted free massless grid with **even** total occupation on side $2M$, use the single-particle weights $q_z=e^{-\pi|z|}$ at this aspect. These also lower bound the lattice oscillator weights for fixed indices at large $M$ by the sine and inverse hyperbolic sine dispersion. The runner sums the nonzero grid $|z|_\infty\le3$. Writing $Q,Q_2$ for the sums of $q_z,q_z^2$, respectively, the two- and four-particle contributions give $u\ge(Q^2+Q_2)/2+Q^4/24>.126$. The largest excited weight is less than $.003$ since the least one-particle exponent tends to $\pi>3$. Thus $V/Z^2\le(1+.003u)/(1+u)^2<.79$. This checks the **actual purity** and the heat test in §1. The unprojected grid already fails by its single quanta. No Wilson geometric hypotheses are assigned to either comparison.
* A caveat matters for attempts to drop the ordinary input. Use only **one** orientation of this even continuum grid. Supply the fifteen scalar quantities in (2) by permutation from that one spectral list. The resulting surrogate **passes** $\Phi/4\le.171,\ u\le.205$ despite the missing physical edge. To verify, the runner bounds $\sum q_z<.49$ and $|\sum \sigma q_z|<.16$ for each nonidentity half translation, with $\sigma=(-1)^{\sum_{i\in D}z_i}$ on the spatial shift. The omitted shells of max radius $n\ge4$ cost at most $\sum(24n^2+2)(.044)^n$ with successive ratio below $.088$. For a sign pattern the even trace is the average of $\prod(1\pm\sigma q_z)^{-1}$. In each log the terms of degree at least two cost at most $w=.044\cdot.49/[2(1-.044)]$. Thus $Z\le e^w\cosh(.49)<1.14$ and all shifted numerators are at most $e^w\cosh(.16)<1.03$. Since $V\ge1$ and these numerators are positive, $S<.29$ and $\Phi/4<.171$ directly. The one-orientation list does not supply the common raw quotients with positive spectator transfers throughout the changes of sides. Keeping the ordinary test in (1) avoids relying on this surrogate to discriminate.

The power sums in [MP311](metric311.md) can now be tested with any fixed strict slack above .79, as the absolute heat errors tend to zero and the true heats are at least one. In [JK311 (8)](jump311.md) an upper $10/\sqrt{79}$ at $j=M$ suffices. See [the two source comparisons and replication calculation](sources311.md).

**Decision.** The restriction in SG267 is overcome by assigning different weights to the three classes and preserving all four multiplicities in (4). The two-list obstruction is still valid for the earlier ansatz. Stop tuning a relaxed drift alone. The gapless even control is already close to the new threshold and passes the signed surrogate. Attack an absolute bound on $Z_{(2M)^3}(M)$ or the ordinary ratio on the actual interacting tuning. In parallel keep the all-wait conditional update question in JK311 with [RJ311](radial311.md), and [TC310](twocut310.md) for the unselected vacuum. No actual positive physical margin has been obtained.
