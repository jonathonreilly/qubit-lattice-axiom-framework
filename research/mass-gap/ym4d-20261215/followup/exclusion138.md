# EX138. A high-coupling obstruction to one neutral Wilson box

21 December 2026 UTC. Same-family working proof. Use ordinary isotropic four-dimensional Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$, all time links, both spatial half weights, gauge projection and each transfer's own Perron normalization. Independent verification open. No empirical assumption.

## 1. What the one-box bound would force

Write $R_B$ for the transfer on a periodic spatial rectangle $B$, $P_0$ for the average of the eight flat signs, $Z(t;B)=\operatorname{Tr}R_B^t$, $\theta(t;B)=\operatorname{Tr}P_0 R_B^t-1$. Take even $n$, integer $4\le M\le n/32$, $\beta\to\infty$. With [CW36 §§2–3](charge36.md), [P9.3](plateau9.md), [CR137](critic137.md), [G6](grid138.md) and [NF138](match138.md), a single
$$
                        \theta(M;n^3)\le 3/8                           \tag{1}
$$
has the following consequences.

* If $M/n\le2^{-31}$, the stationary infinite-volume centered lattice edge is at least $1/(2^{19}M)$. Simply power to $2M$ and use CR137.
* If $2^{-31}<M/n\le1/32$ and $\beta/n\to\infty$ with $n\to\infty$, then eventually **all four** G6 tests at smallest side $24n$ and period $24M$ hold. In particular the same centered edge is at least $5/(384M)$.

The second assertion uses the seven slow charged states to propagate a **neutral** estimate without an order-one loss per side. It does not assert those states are ordinary local excitations. In both cases NF138 gives uniqueness among translation-invariant Gibbs probabilities at that cutoff.

On the additional weak-field inputs of [MW47 (1), §§2–7](matching47.md) and the two-packet Fourier limit of [RL111 §2](refine111.md), (1) along $M\to\infty$ requires
$$
              \boxed{\quad \beta=o(M^{3/2+\eta})\quad
                             \text{for every }\eta>0 .\quad}          \tag{2}
$$
Equivalently for any fixed $c,\eta>0$, $\theta(M;n^3)>3/8$ eventually when $\beta\ge c M^{3/2+\eta}$ and $n\ge32M$. With [MP112 (3)](match112.md)'s shorter Ward comparison instead of MW47 one gets $\beta=O(M^6\log^2(2M))$. These are implications on named working proofs. In particular (2) does not use an assumed power-law bare running. The low end, including logarithmic running, is unresolved.

## 2. Keeping the charged leaders in both readings

In the second case we need the following observation on even rectangular spatial boxes with sides between $c_0 n$ and $C_0 n$, for fixed positive $c_0,C_0$. For every $t=O(n)$, $t\ge1$, each of the seven nontrivial characters contributes at least $1-o(1)$ to $Z(t;B)$. Here and below errors can depend on fixed aspect bounds. We give the details of the rectangular extension because these sectors are required on the **crossed** box as well.

Take the straight winding half trace $f_i$ based at the origin in direction $i$ of length $n_i$, and $F_i$ its average over the $n_j n_k$ transverse spatial translates. Put $A_i=((1+4/\beta)^{n_i}-1)/4=O(n/\beta)=o(1)$. In an ordinary time circle of length $u\ge\max n_i$ use [FK36 §1](fock36.md) and CW36 (3). At nonzero frequency in any transverse direction $b$ the unnormalized Fourier coefficient of the two-point function of $f_i$ is bounded by $A_i/(1-\cos k_b)$. Indeed the layer Fourier vector has squared coefficient sum one on disjoint paths, so its adjacent squared increment costs $A_i$, with the *positive normalized return kernel* of the ordinary circle. The ratio-of-eigenvalues calculation of CW36 §2 uses just the length of direction $b$.

Take the maximum $x$ of absolute centered residues divided by their respective lengths in the three transverse axes. The frequencies entering $E|f_i-F_i|^2$ have a nonzero spatial component, so $x\ge1/(C_0 n)$. For $y\ge1/(C_0 n)$ their fraction at $x\le y$ is $O_{c_0,C_0}(y^3)$ by multiplying the three counts $1+2y n_b$, with $n_b=u$ in time. Thus the normalized sum of $A_i/(8x^2)$ is $O_{c_0,C_0}(A_i)$. Send $u\to\infty$ first at fixed box and coupling. On the stationary row the product of the squared $f_i$ for any subset $I$ has expectation at least $4^{-|I|}$ by CW36 (5). The other based lines lie on the cut plane in each use of the adjoint projection. No equality of side lengths is involved. Bounded telescoping gives a norm floor $1/16$ eventually for all $\prod_{i\in I}F_i$.

The stationary Dirichlet price of $F_i$ is at most $A_i/(2 n_j n_k)$ by [AR28.1](arithmetic28.md), again with disjoint translates. Telescoping the product increment and squaring costs a factor at most three on the sum of these prices. Hence the normalized loss is $O(1/(n\beta))$. The seven products are in different nontrivial characters exactly. Spectral Jensen yields the requested seven lower bounds, also for the corresponding ratios after any prior wait. No trial on the centered neutral space was used.

## 3. A factor per extension, with no additive constant

Set $t=24M\le3n/4$. Hold two other sides fixed and abbreviate the remaining spatial argument by $y$. As in P9 write $E(y)$ for the ordinary raw log top, $\ell=\lim E(y)/y$ and $\kappa(y)=E(y)-y\ell\ge0$, nonincreasing. Define $g(y)=\log(Z(t;y)/8)$. The **ordinary** partition read in two directions gives
$$
        n\kappa(t)-t\kappa(n)
             = g(n)-\log(Z(n;t)/8).
$$
In the second case of §1 all crossed sides, including $t$, are comparable to $n$. Section 2 gives $\log(Z(n;t)/8)\ge-o(1)$, whence
$$
              (n-t)\kappa(t)\le g(n)+o(1).
$$
For $Y\ge n$ compare the same positive crossed sum at $Y,n$, bounding each extra power by the ordinary top in direction $y$. It follows that
$$
 \begin{split}
 g(Y)-g(n)&\le (Y-n)\kappa(t)+t(\kappa(n)-\kappa(Y))\\
          &\le (Y-n+t)\kappa(t),\\
 g(Y)&\le \frac{Y}{n-t}g(n)+o(1)\qquad (Y\le 768n).                \tag{3}
 \end{split}
$$
The last substitution uses the nonnegative coefficient $Y-n+t$. For a uniform upper iterate the ratio with the positive part of $g(n)$. Dividing only the original partition by eight, or replacing the crossed lower by the Perron term alone, would incur a $\log 8$ loss in the slope.

Initially $Z(t;n^3)\le 8(1+\theta(t;n^3))$ by nonnegativity of every twisted integral and the neutral projection. Consequently $g(n)\le(3/8)^{24}$ by (1) and powering on that same cube. Change the three sides one at a time to either $24n$ or $144n$. Each ratio in (3) is at most $576$, so on every target box
$$
 \log(Z(t;B)/8)\le576^3(3/8)^{24}+o(1)<1/80.
$$
Subtract one vacuum and the seven lower bounds of §2 at the **target**. This gives $\theta(t;B)\le8(e^{1/80}-1)+o(1)<1/4$. Now $8\mid t$, $t\le24n/32$, as required in G6. Its norm and pressure estimates suffice for NF138 (1) and its stationary limit.

There is a separate version without G6. Start with $\theta(M;n^3)\le1/4$ and change to $24n,768n$. Then $3072^3 4^{-24}<1/80$. Apply [GR137](grid137.md) to get edge at least $1/(96M)$ in the second case. The same exclusion (2) follows with threshold $1/4$.

## 4. A neutral signal on a much larger box

Suppose (2) fails along a subsequence with $\beta\ge c M^{3/2+\eta}$ and (1). Pass to one of the aspect cases. The second then has $\beta/n\to\infty$. By §1 the unique stationary Gibbs law has centered time transfer norm at most $e^{-1/(2^{19}M)}$. Write $\lambda=\sqrt\beta$, choose $0<d<1/100$ with $(3/2+\eta)(2/3-d/2)>1$, and let $r$ be the dyadic floor of $\lambda^{4/3-d}$. Then
$$
 \lambda^{31/25}\le r\le\lambda^{4/3-d},\qquad r/M\to\infty .
$$
The probe length $r$ need not fit inside the seed cube.

Use the ungated, unsmoothed real mark $F$ of RL111 §2. It is sinc of the length of a three-color sum of transported $\lambda\operatorname{Im}U_{12}$, with a product bump around time $r/2$ in a box of side $<r/8$ and weights $r^{30}\nabla_3^{32}\varphi(x/r)$. It is continuous, gauge and flat invariant on its local support and bounded by one. For reflection $\Theta$ at time zero and forward translation $\tau$,
$$
 E[(\Theta F)(\tau_{4r}F-\tau_{8r}F)]
                 \longrightarrow d_1>0.                               \tag{4}
$$
Here is the exact interface. At each fixed coupling first approximate both expectations of the unique stationary Gibbs law by a periodic four-cube of arbitrarily large even side $s$, to error $1/r$, requiring also $s\ge r^3(1+\log(2+\beta))$. This is possible by the fixed-cutoff periodic-limit statement of NF138, for each of the two continuous finite-support products separately on the same cube. Thus the chosen cubes have $s/r^2\to\infty$, as required in MW47 (1). This choice also exceeds the $64r^2$ and $\log\beta$ margins of MP112 (3) eventually. The original $n$ need not satisfy that margin.

Use MW47's **fixed-list characteristic comparison**, including its chart, higher-moment and strip inputs. There are just two packets at a time. The weights are $O(r^{-2})$ by the smooth finite difference. Both components use spatial $12$ faces, so time reflection requires no time-face base shift in the covariance convention of [CR45 §1](critic45.md). Connect the two local dyadic trees, including the reflected one, by boundedly many coordinate runs to one common root as in MP112 §3. This leaves the two norms unchanged and gives the required logarithmic run counts inside a fixed multiple of the lift. Average the two unit colors independently after the scalar characteristic comparison. No lower covariance determinant, exterior likelihood estimate or growing list is needed. The comparison uses fixed enlargement first, then arbitrarily large enlargement. The limit of the two expectations is $e^{-v_0}\sinh(c_j)/c_j$, $j=4,8$, by the Fourier integral of RL111 §2. Its integrand is nonnegative with a strictly positive part at nonzero momentum, and the delay contributes $e^{-j|p|}$. Thus $c_4>c_8>0$ and the difference $d_1$ is strictly positive. This uses the packet comparison underlying MP112 (3a). Its calibration conclusion alone would not justify the step. Alternatively [MA56 §5](match56.md) extends the characteristic comparison to the indicated high band on its additional DLR inputs. Its lower endpoint was checked above. The periodic diagonal argument avoids using that extension or the smaller chart range of MA56 (1).

The left side of (4) is the centered reflected difference because the constants cancel. By the spectral theorem and raw contraction it is in $[0,\exp(-4r/(2^{19}M))]$. This tends to zero, a contradiction. If the weaker upper $O(M^6\log^2(2M))$ fails, take a subsequence with the ratio tending to infinity. Use a dyadic $r\gg M$ with $r/M\to\infty$ sufficiently slowly that $r^6\log^2(2r)=o(\beta)$. The same periodic choice permits MP112 (3) directly, since $r^3\log r/\sqrt\beta+r^{-30}+r^4/\beta=o(1)$. The gated and ungated expectations there differ by $o(1)$, and the zero-shift calculation is included. This proves the weaker assertion without MW47.

## 5. Checks and limits

A transfer with the regular action of the eight signs and no further degrees of freedom can have seven arbitrarily slow charged levels with $\theta=0$ identically. Squaring each of its real normalized eigencharacters gives a constant. A neutral winding amplitude therefore needs its own variance lower bound. The proof instead uses the crossed ordinary pressure and an independently normalized local curvature mark. It leaves $M$ of order $\beta^{2/3}$ and larger open at this precision. [Exact controls](exclusion138.py) test the rectangle costs, aspect changes, ordinary normalization, angular side counting and the failed square test. They do not certify the packet inputs. Compare [EH44 (1)–(3)](exterior44.md) for the earlier large-aspect lower and smaller fixed-aspect threshold, [W10](ward10.md) for the original coupling restriction, [DW136](critic136.md) for the full trace, [FW43](fan43.md) for the role of transverse averages and the source record of [FX138 §5](flux138.md) for the twist convention.
