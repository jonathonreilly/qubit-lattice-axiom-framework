# SC280. Simultaneous compression of center signs and the common orientation

29 December 2026 UTC. Working algebra for ordinary Wilson SU(2), periodic spatial side $s\ge4$, $V=s^3$, probability Haar and face cost $\beta(1-\operatorname{Tr}U_p/2)$. Uses [map19.md, M19.4](map19.md). [Exact and numerical diagnostics](signs280.py). No independent verification or continuum inference. We work at large $\beta$. All characters use the same subgroup. Sections 1–3 control the ordinary full transfer on all near-unit states, and §§4–5 justify also erasing [OC280](orientation280.md)'s common reflection at physical aspect.

## 1. An exact erasure formula

Write $T=D C D$ with the two spatial half weights and the integrated kinetic crossing $C\ge0$, $R=T/\rho$, $\rho=\|T\|$. Use endpoint gauge invariants, where a sign on spatial links acts through $z\in\mathbb F_2^{2V+1}$ modulo vertex coboundaries. A spanning tree removes $V-1$ signs from $3V$ links, leaving all chords. Vertex signs act by gauge on invariant functions. The involution $U_z$ commutes with $C$ since applying it to both rows preserves every temporal face. Write $b=|\delta z|$. Delete exactly these $b$ spatial faces in each spatial action to obtain $\widetilde D$, $\widetilde T=\widetilde D C\widetilde D$. Then
$$
 D U_z D=e^{-\beta b}\widetilde D^2 U_z,\qquad [U_z,\widetilde D]=0 .
$$
Each changed half pair sums to $\beta$. By polar decomposition of $C^{1/2}D$ with modulus $T^{1/2}$, $A_z=R^{1/2} U_z R^{1/2}$ has the same nonzero singular values as
$$
 \rho^{-1}C^{1/2}D U_z D C^{1/2}
   = e^{-\beta b}\rho^{-1} C^{1/2}\widetilde D^2 C^{1/2} U_z .
$$
Here $C^{1/2}\widetilde D^2 C^{1/2}$ has the same nonzero spectrum with multiplicities as $\widetilde T$ by swapping an operator and its adjoint in their product. Thus for any integer $j\ge4$
$$
 \frac{\|A_z\|_j}{\|R\|_j}=e^{-\beta b}
     (\operatorname{Tr}\widetilde T^j/\operatorname{Tr}T^j)^{1/j}.
$$
For even $j$, cyclicity gives $\operatorname{Tr}(RU_z)^j=\operatorname{Tr}A_z^j=\|A_z\|_j^j$. Dropping nonnegative action gives the lower $e^{-\beta b}$ and M19.4 with $jb$ marked faces gives $(c_0 e^{-\beta})^b$ above for $j\ge\max(4,\log\beta)$. Send $j\to\infty$ for the operator bound. The lower follows also by testing the deleted transfer on the positive Perron vector.

## 2. One subgroup and all compressions

The flat kernel of $\delta$ has dimension three. On the universal cover, vanishing plaquette parity makes path sums depend only on the endpoints by commuting adjacent coordinate steps. Its three period sums classify the obstruction to a periodic potential, and the three coordinate seams realize all choices. Each image is an even edge set on the dual cubic lattice by summing over the six faces of an elementary cube. Extra homology constraints can be ignored for the upper. Choose a deterministic simple-cycle decomposition into disjoint edge sets, which identifies the image from the subset of cycles. For $0<t<1/10$,
$$
 \sum_z t^{|\delta z|}\le 8\prod_\gamma(1+t^{|\gamma|})
     \le 8\exp(c_1 Vt^4).
$$
Indeed every cycle has length at least four, and there are at most $6V5^{l-1}$ choices at length $l$. For $t=c_0 e^{-\beta}$ choose a random binary linear map with $d$ output bits and kernel $H$. Every nonzero vector survives with probability $2^{-d}$. Thus a choice with nonzero sum at most $2^{-h}$ exists for $d=\lceil 3+h+c_2 V e^{-4\beta}\rceil$, $h>0$. Shrink the kernel to exact codimension if feasible and use the trivial subgroup if $d$ exceeds the ambient dimension. No nonzero flat survives.

For all characters $\chi$ and all these $j$, including infinity,
$$
 \big\||H| R^{1/2}P_\chi R^{1/2}-R\big\|_j\le 2^{-h}\|R\|_j,\qquad
 P_\chi=|H|^{-1}\sum_{z\in H}\chi(z)U_z .
$$
Triangle suffices. $P_\chi R P_\chi$ has the same nonzero eigenvalues as $R^{1/2}P_\chi R^{1/2}$, giving the corresponding comparison of norms or lists. Subtraction on the original space is justified only in the sandwiched order displayed above. Taking the $j$th power of a norm ratio can cost $(1\pm 2^{-h})^j$.

## 3. Necessity for the sum of absolute overlaps

Choose direction-one edges at every first coordinate and at second and third coordinates $0,2,\ldots,2\lfloor s/2\rfloor-2$. These $k=s\lfloor s/2\rfloor^2$ edges have disjoint four-face coboundaries and span an independent subspace $L$ even modulo flats. Let $M=H\cap L$ as a binary code on these $k$ coordinates. Its codimension $d'$ is at most $d$. For $0<x<1$, expanding its indicator into characters gives
$$
 \sum_{a\in M}x^{|a|}
 =2^{-d'}\sum_{y\in M^\perp}(1+x)^{k-|y|}(1-x)^{|y|}
 \ge 2^{-d}(1+x)^k .
$$
Consequently a sum of normalized nonzero overlap norms at most $\epsilon$ requires
$d\ge k\log_2(1+e^{-4\beta})-\log_2(1+\epsilon)$.
This matches the order in $V e^{-4\beta}$ for this sum when it diverges and $\epsilon$ is fixed.

For the trivial-character operator norm alone one still has the necessary bound with $4\beta$ replaced by $6\beta$. Indeed $\operatorname{Tr}(R^l U_z)/\operatorname{Tr}R^l$ compares a single twisted seam to the ordinary circle. For a representative built from the chosen $|a|$ edges, the seam changes the spatial half weight on $4|a|$ faces at cost at most $\beta$ each and the temporal crossings on $|a|$ faces at cost at most $2\beta$ each. Thus the ratio is at least $e^{-6\beta|a|}$. Letting $l\to\infty$ gives this lower on $\langle\psi,U_z\psi\rangle$ for the positive Perron vector. All other overlaps there are nonnegative. Test the trivial compression at $\psi$ and use the same character identity. No matching exponent for the actual norm follows from the absolute-sum lower.

For $s\asymp m$ and $\beta\sim(11/(3\pi^2))\log m$, the two powers of $m$ in these lower bounds are $3-44/(3\pi^2)+o(1)$ and $3-22/\pi^2+o(1)$, both positive. To bound relative errors of the actual $j$-th power traces choose $2^{-h}=o(1/j)$. Even with that choice the comparison alone supplies no upper on the original heat.


## 4. Why summing the reversed orders is affordable

Use the tree of [OC280 §1](orientation280.md). Work on the tree-fixed physical space with simultaneous conjugation invariance. The common inversion $J$ of its chords commutes with each $U_z$. A per-word estimate of order $\exp(-cV/\sqrt\beta)$ would be lost by paying $|H|$. We claim for all sufficiently large $\beta$, $s\ge C\sqrt\beta$ and any coefficients of modulus at most one,
$$
   \boxed{\quad\left\|R^{1/2}
         \left(\sum_{z\in H} c_z U_z J\right)R^{1/2}\right\|
           \le e^{-cV/\sqrt\beta} .\quad}                               \tag{1}
$$
Here no nonzero flat is allowed in $H$. Neither small size nor sparsity of the individual words is required.

Write $F(x)$ for the sum of $1-\operatorname{Re}U_p$ over all spatial faces on the row $x$. For $A_K=\{F>KV/\beta\}$, the repeated-row argument gives
$$
 \|1_{A_K}R^{1/2}\|\le \exp[(-K/8+(3/2)\log 2)V].
$$
Indeed requiring $A_K$ on **every** row of an ordinary circle of even length $l$ costs at most $(e^{-KV/4}2^{3V})^l$ by [TM138 (1)](tails138.md) applied to all spatial faces. The probability is $\operatorname{Tr}((1_{A_K} R1_{A_K})^l)/\operatorname{Tr}R^l$. Take $l$th roots at fixed parameters and then the square root.

Fix $K$ so large that this norm is at most $e^{-5V}$ and write $G=A_K^c$. Inserting $1_G$ on both sides of the sum in (1) costs at most $2|H|e^{-5V}$ in norm, exponentially small even at $|H|\le 2^{2V+1}$. For fixed $x$ the number of words with $U_z Jx\in G$ is at most
$$
   N=\sum_{i=0}^{\lfloor KV/\beta\rfloor}\binom{3V}{i}
       \le \exp(C_K V\log\beta/\beta).
$$
Here we use the same notation for a measure-preserving transformation and its pullback. To see the count, round each spatial face of $Jx$ to the sign maximizing its corrected real part, resolving a zero arbitrarily. If a word's face parities differ from these preferred values on $i$ faces, then $F(U_z Jx)\ge i$. The parities determine the word within $H$. The bound follows from the binomial expansion, weighting terms by $\beta^{-i}$. The reverse count is identical because each transformation is its own inverse. Hence the truncated sum has norm at most $N$ by row Cauchy followed by change of variables. This argument uses the **joint** label on every face of the row.

It remains to exclude the event that any such reversed order is smooth. Put $\tau=L/\sqrt\beta$, $d=\sqrt\tau$, $\alpha=1000d$ and $D_*=\lceil10^6\beta\alpha^2\rceil=O_L(\sqrt\beta)$, with $L$ a sufficiently large fixed constant. Use the disjoint transverse squares and layers $D_*,\ldots,s-1$ from OC280 §3. A point of $G$ has at least $7/8$ of these squares within chord $\tau$ of identity, since there are at least $V/20$ tests and each failure contributes more than $\tau^2/2$. Choose $L^2>320K$.

Consequently if $U_zJx\in G$, then $x$ lies in a **single** event $B_*$ independent of $z$, namely that at least $7/8$ of the reversed tests on $x$ are within chord $\tau$ of **either** center element. On OC280 §§2–3,
$$
                  \|1_{B_*}R^{1/2}\|\le e^{-cV/D_*}.                  \tag{2}
$$
To check the change, in (6) there the target $W$ can be replaced by either $W$ or $-W$ with the same conditioned links. The near-central event for $Y$ still costs at most $1/64$. When $|\operatorname{Im}Y|>d$ the union of the two conditional chord events costs at most $1/32$. The shift calculation uses just $\tau=d^2$, $\alpha=1000d<1/2$ and $D_*\ge10^6\beta\alpha^2$. The same residue choice on each even row and disjoint exposure of final segments now costs at most $(2D_*)^n 2^{N'}32^{-7N'/16}$ on a circle of length $2n$, with $N'\ge cnV/D_*$. This proves (2) by taking roots as in OC280. Multiplying the truncated sum on the left by $1_{B_*}$ leaves it unchanged. Its sandwiched norm therefore costs at most $N e^{-c V/D_*}$. Since $\log\beta/\beta=o(\beta^{-1/2})$, this proves (1).

## 5. All slow states and the physical heat

For $h\ge2$ in §2, write $\epsilon=2^{-h}+e^{-cV/\sqrt\beta}$. For each $\sigma\in\{-1,1\}$ put
$$
 Q=P_\chi(1+\sigma J)/2,\quad
 A=2|H|R^{1/2}Q R^{1/2},\quad K=2|H|Q R Q.
$$
Since $J$ commutes with the sign changes, $Q$ is an orthogonal projection. The nonzero spectra of $K$ and $A$ agree, and (1) gives
$$
 \|A-R\|\le\epsilon,\quad
   \left|2|H|\|Qv\|^2-\|v\|^2\right|
           \le(\epsilon/\lambda)\|v\|^2
       \qquad(v\in1_{[\lambda,1]}(R),\ 0<\lambda\le1).               \tag{3}
$$
Use $R^{-1/2}$ on this band. Thus the estimate is relative for every normalized survivor there after an arbitrary earlier wait. A nontrivial character does not define a positive observation channel. For the trivial character with $\sigma=+1$, $Q$ is ordinary Haar conditioning onto the orbit under the sign subgroup and inversion. In tree gauge choose each non-tree chord lift to have positive real part, off Haar-null ties. This choice is conjugation equivariant. Retain the adjoint list and the coset of the signs modulo $H$, with simultaneous rotations and common inversion quotiented out. Inversion preserves the chosen lift convention. Equivalently take the Gram readings of [OC280 (1)](orientation280.md) for the chosen lifts plus at most $d$ linear sign checks. All three flat bits are still distinguished at a fixed adjoint record, since $\delta$ is injective on $H$. This is a single-row observation, unlike the history in [CP247 §1](attack247.md).

For integer $j\ge4$, $\epsilon<1/4$, write $Z_j=\operatorname{Tr}R^j$. Then
$$
 \boxed{\quad
 \left|\frac{\operatorname{Tr}(K/\|K\|)^j}{Z_j}-1\right|
 \le e^{5j\epsilon}-1+
       (1+4|H|^2)e^{2j\epsilon}(3/4)^{j-2}Z_2 .
 \quad}                                                               \tag{4a}
$$
This estimate alone can lose the volume. The useful bound uses the **separate** errors:
$$
 \boxed{\quad
 \left|\frac{\operatorname{Tr}(K/\|K\|)^j}{Z_j}-1\right|
       \le \exp\big(4j(\epsilon+\Delta_j)\big)-1,\qquad
 \Delta_j=2^{-h}+
 e^{-(1-2/j)cV/\sqrt\beta}
       (2|H|\, Z_2^{1/2})^{2/j},
 \quad}                                                               \tag{4b}
$$
for $j\ge\max(4,\log\beta)$ and $\Delta_j<1/2$.

For (4a), if $\lambda_i(R)\ge1/2$, the log ratio of corresponding normalized eigenvalues differs by at most $5\epsilon$, by the variational principle and $-\log(1-2\epsilon)\le 3\epsilon$, $-\log(1-\epsilon)\le2\epsilon$. In the tail $\lambda_i(A)\le\lambda_i(R)+\epsilon\le3/4$, and $\operatorname{Tr}A^2\le4|H|^2 Z_2$ by $A\le 2|H|R$. This gives (4a). For (4b), the signed $J$ term $B$ in $A$ satisfies (1) and $\|B\|_2\le |H| Z_2^{1/2}$ by Schatten Hölder on each $R^{1/2}U_z J R^{1/2}$. Bound its $j$-norm by $\|B\|^{1-2/j}\|B\|_2^{2/j}$. Apply §2 in Schatten $j$ to the other term, using $\|R\|_j\ge1$. Thus $|\|A\|_j/\|R\|_j-1|\le\Delta_j$. The Perron divisor is within $\epsilon$ of one by (3). Taking logs proves (4b).

On [UV235](outside235.md), take $j=M$ even, $s=2M$, fixed $M/m\to A_0>0$, $h=3\log_2 M$. Since $\log Z_2\le CV\log\beta$ and $M\gg\sqrt\beta\log\beta$, the second term of $\Delta_M$ is exponentially small in $V/\sqrt\beta$ and $M(\epsilon+\Delta_M)\to0$. This proves relative heat preservation **without** an a priori heat upper. The number of retained sign bits is at most $m^{3-44/(3\pi^2)+o(1)}$, beside all continuous adjoint data. For fixed accuracy the lower in §3 for the absolute sum has that same power. The lower on the trivial comparison before normalizing each transfer uses $m^{3-22/\pi^2+o(1)}$. Neither lower rules out further cancellation after each transfer is divided by its own spectral radius.

It now suffices for [OR263 (1)](orbit263.md) that the normalized trivial positive compression have limsup heat strictly below $10/9$ at a sufficiently large fixed $A_0$. Under that missing input the ordinary bound applies to the **whole** vacuum complement at every larger side. Stationary time then spatial volume first at each cutoff, followed by the mesh limit on a total translated Gram match with constants, gives fixed-$T$ contraction $e^{-c T/A_0}$ after every wait as there. The theorem does not assume a lower on the overlap of a chosen family with a slow mode.

**Failure tests and decision.** An independent bit with ratio $e^{-1/m^2}$ carried along in the observation commutes with both operations and multiplies both heats by $2-o(1)$, regardless of its stationary mass. A static doublet gives exactly two. A bit at fixed physical energy $\mu>0$ gives $1+e^{-\mu A_0}+o(1)$ instead. The zero-mode-deleted even massless scalar in OR263 §5 contributes more than $1/9$ excited heat at this aspect, so the strict upper fails also with that tensor factor. The comparisons alone allow all these examples. Retire the absolute-overlap proof of deleting the last sign checks at this tuning. Seek cancellation of the normalized heat change on removing **one more parity constraint**, using the signed character pair on that constraint and retaining the flat labels. The full heat upper, nontrivial total interacting construction, unselected uniqueness and physical edge, including the general-group problem, remain open.

[Tests](signs280.py) cover the erasure identity, character sums, necessary codimension, a false commutation and tensor controls. [Source comparison](sources280.md). The binary identity in §3 is the elementary character expansion underlying the MacWilliams identity. Main and open-PR searches for Wilson center sign subgroup compression and a targeted public search on these terms returned no matching Wilson result. [HE20](hard20.md) instead tests kinetic signs at one crossing. [M19](map19.md) tests a maximum-probability choice using thermal Hamming weights. No novelty or independent standing is claimed.

## 6. One more check, uniformly over the choice of small support

On the physical running of §5, one can already remove any single additional local check of the following form and even a growing list of them. Take any positive integers
$$
                 k=o(e^{4\beta}/M).
$$
This allows $k=\lfloor m^{0.48}\rfloor$. Choose **one** initial subgroup $H$ from §2 with
$$
 h=\lceil k+4k\log_2(1/t)+3\log_2 M\rceil,\qquad t=c_0 e^{-\beta}.
$$
The additional checks at the start cost $O(\beta k+\log M)=o(Ve^{-4\beta})$. After this choice take **any** set of at most $k$ spatial links, with no separation requirement. Let $L$ be the sign subspace they generate modulo vertex signs. Replace $H$ everywhere in §5 by $H'=H+L$. The relative heat conclusion and (3) with error $o(1/M)$ survive, with the same estimates simultaneously for every such choice, including choices made after inspecting the transfer. This means one may forget the sign on each of the chosen links in the invariant observation. It does not assert the same for their union over all choices.

Indeed $L$ contains no nonzero flat since a flat with nonzero period must meet each of $s^2$ parallel coordinate cycles. Every $a\in L$ has $|\delta a|\le4k$. In particular $H\cap L=0$ since each nonzero member of $H$ has $t^{|\delta z|}\le 2^{-h}<t^{4k}$. Now
$$
 \sum_{z\in H'\setminus0} t^{|\delta z|}
 \le \exp(C k t^4)-1+2^k t^{-4k}2^{-h}=o(1/M).
$$
For the first term use the cycle count of §2 rooted at the at most $4k$ dual edges incident to the chosen links, since the whole image of $L$ is supported on that list and $\delta$ is injective there on $L$. For the second term, adding $a$ to a nonzero word of $H$ reduces its weight by at most $4k$. This also proves $H'$ has no nonzero flat. Apply §§2,4–5 with the new small sum in place of $2^{-h}$.

The scale $k t^4$ cannot be improved in order for the absolute sum uniformly in the choice, by taking $k$ disjoint four-face words in §3. Thus the accumulated absolute bound after the $M$th power stops at this scale. For a general new nonflat word $w$ the still unpaid charge in this method is the coset sum $\sum_{z\in H}t^{|\delta(w+z)|}$, in addition to the old sum. The next test is a signed estimate beyond $k\asymp e^{4\beta}/M$ with both Perron subtractions retained.
