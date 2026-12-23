# NF184i. Nested interval costs at fixed coupling

23 December 2026 UTC. OpenAI Codex. Working argument on the ordinary isotropic pure SU(2) Wilson model. Use the **axial** frame of [PS167i](projection167i.md), [MT169i (3)](moment169i.md) and [SH170i](heat170i.md). No weak-coupling hypothesis. The point is to keep a signed Gram at the end of the narrower cylinder and to cut that cylinder again. We get a summable bound for entropies in the **original** state, without supposing a positive leading heat coefficient.

## 1. Result

Take $\beta>0$, $b=\log(1+\beta)$, spectator periods at least four of product $B$. Use PS's ordinary transfer $T_n$ at circumference $n$, with bulk removed by division by $\exp(Bnf)$ per step. Write $A(n)=B^{-1}\log\|T_n\|$ in these units. Let $s_j(n)$ denote the von Neumann entropy in nats divided by $B$ of $j$ consecutive complete positions in the pure unit Perron vector at circumference $n$. Each position owns its forward links and its initial spectator arrays, as in [AC162i §1](arcs162i.md). Set
$$
 F(x)=A(2\max(4,\lfloor x\rfloor)),\quad
 L(x)=2\int_0^x F(y)\,dy,\quad d(x)=L(x)-xF(x).
$$
Use $a=1-p$ and $u$ of SH (5), $p=0.2151298712\ldots$, $0.45818585<u<0.45818587$. Put
$$
              \alpha=\frac{u}{1+u},\qquad z_j=\alpha(2\alpha)^{j-1}.
$$
For every **fixed** $j\ge1$, uniformly in the spectators and coupling,
$$
 \boxed{\displaystyle
    \sum_{n\ge 8}\frac{|s_{\lfloor z_j n\rfloor}(n)-d(z_j n)|}
                              {n^{1+a}}\le C_j b .}                 \tag{1}
$$
Also at fixed spectators, or with both spectator lengths tending to infinity first,
$$
 \boxed{\displaystyle
       \lim_{n\to\infty} n^{-a}s_{\lfloor z_j n\rfloor}(n)
                            =\Gamma_1(2/a-1)z_j^a .}               \tag{2}
$$
Use any simultaneous pointwise cluster for the entropies in the second order. Here $\Gamma_1=\lim m^p A(2m)$ is SH's axial coefficient in the corresponding order. More precisely every subsequential limiting curve $S(z)$ of the interpolated $n^{-a}s_{nz}(n)$ in the interior satisfies
$$
 \left|S(z)-\Gamma_1(2/a-1) z^a\right|
                      \le C_j\Gamma_1|z-z_j|^2
                    \quad\text{near }z_j.                           \tag{3}
$$
Thus both the value and the derivative there are fixed. For example if $\Gamma_1>0$, the limiting mutual information of two adjacent half intervals of combined length $z_1 n$, in units $B n^a$, has a strictly positive lower bound. These conclusions concern the current SH power. The earlier entropy profile in [RL166i (3)](limit166i.md) was at a different power whose heat coefficient now vanishes.

## 2. One choice of vectors for the entire calculation

Choose a fixed depth $j$. Set $n_1=n$, $n_{i+1}=2r_i$, $w_i=n_i-r_i$. Take $r_i$ nearest $\alpha n_i$, allowing the final fraction to vary in a sufficiently small fixed neighborhood. For $n$ large the $r_i$ are decreasing, $w_i\ge r_i\ge4$, $w_i\ge w_{i+1}\ge4$, and all lengths are comparable to $n$ with constants depending on $j$. Use nested prefix arcs of lengths $r_1,\ldots,r_j$ on the original circle, sharing one initial vertex. Write $s_i^*=s_{r_i}(n)$.

Use $m$ independent tensor copies, $D=mB$, and a tolerance $\epsilon>0$ in log units per $D$. At the two ends of the cylinder of duration $w_1$, use a vector within $o(1)$ in norm of the tensor power of the Perron vector as $m\to\infty$. We need simultaneously for each prefix, on regarding the end as a matrix from that prefix to its complement,
$$
           \operatorname{rank}\le e^{D(s_i^*+O_j(\epsilon))},
           \qquad \|\cdot\|_{\rm op}\le e^{-D(s_i^*-O_j(\epsilon))/2}.
                                                                    \tag{4}
$$
Here is the construction. Work from largest prefix to smallest. For the current matrix retain the left or right singular space **on the prefix** with squared singular values in $[e^{-D(s_i^*+2\epsilon)},e^{-D(s_i^*-2\epsilon)}]$. At this step the original matrix truncated at tolerance $\epsilon$ differs from the original by $o(1)$ in second norm by the weak law for independent marginal log eigenvalues. Entropies are finite by [TC136 §2](tensor136.md) and AC §2. Inductively the current matrix differs from that truncated matrix by $o(1)$ in second norm as well. So do their decreasing singular value lists in Euclidean norm, by the trace inequality $\operatorname{Tr} X^*Y\le\sum_i\sigma_i(X)\sigma_i(Y)$ for real Hilbert–Schmidt maps. This inequality follows by expanding the two singular systems, bounding products of the two basis overlaps by half their squared sum and rearranging with the resulting doubly substochastic weights. Any current singular value outside the wider band costs at least half its own length in that difference for large $D$, since its partner is zero or in the narrower band. Hence this projection discards $o(1)$ in norm. All later projections are contractions acting wholly on the prefix side of an earlier cut, preserving its rank and norm bounds. This use of current singular spaces avoids assuming commuting reduced states.

Project last on the original individual typical spaces of the spectator arrays at the shared start and all prefix ends. This changes the vector by $o(1)$ by the weak law and the triangle inequality. Evaluate these pins, dividing the result by the product of evaluation norms on those spaces, as in AC §3. At a zero factor use zero. Each normalized evaluation contracts on one side of each cut and so preserves (4). The end has second norm at most one. Each squared evaluation norm integrates to its typical dimension, whose log per $D$ is at most $Cb+\epsilon$ by TC §2. Consequently there is one choice of the two sets of pins such that the normalized pairing in absolute value has log per $D$ at least
$$
                        w_1 A(n)-O_j(b+\epsilon)-o(1).
$$
Indeed the original projected pairing is at least $(1-o(1))\exp(D w_1 A(n))$ by the exact operator norm. Restore the factors by Cauchy on probability Haar. Pins here are endpoints only. No pins are fixed in the middle layers.

## 3. Propagating the same bounds on a shorter circumference

At step $i$ write $H_i=w_i A(n_i)$ and let $H_i-\lambda_i$ be the log absolute normalized pairing per $D$ at duration $w_i$. In particular $\lambda_1\le O_j(b+\epsilon)+o(1)$. The two end vectors can differ. We keep (4) for all remaining prefixes and second norm at most $\exp(O_j(D\epsilon))$. All integrals below have their own bulk removed.

Cut into the $w_i$ square and the $w_i$ by $r_i$ strip as in [US169i](unequal169i.md). Write $w=w_i,r=r_i,s=s_i^*$. At each end put an orthonormal embedding of the wide support on the square, leaving the **actual** matrix $W$ in this basis on the narrow strip. Thus $W$ maps the narrow list to the support index. This is the allocation used for the joint cut in [JA166i §3](joint166i.md). It preserves all descendant marginal Grams. Let $X,Y$ be the two matrices paired on the long joins and the support indices.

The extra fixed pins in this calculation only subdivide lists on the two ends. With $P,Q$ of [DC167i (1)](corner167i.md), the square estimate of MT §3 gives
$$
         D^{-1}\log\|X\|_2^2\le Q(w)/3+s/6+s+O_j(b+\epsilon).
$$
Indeed each embedding has fourth norm at most $\exp(D(s+O_j(\epsilon))/4)$, explaining the extra $s$ on squaring. For clarity about subdivisions, in the diagonal factorization of PS (4), each triangle is first paired with **its own** reflection. The extra pins in its test side are duplicated on the reflected copy. The resulting angular fourth trace for the first-norm bound is a positive integral with just those additional vertices prescribed, so releasing them costs $O_j(Db)$ by DC §1. In the fourth-norm tiling the two half-side test lists contain the reflected prescriptions, and the paired Gram test is still invariant under whole-side reversal. It is on the list with the prescribed slots removed. Take absolute values of the paired functions, then tile as in PS §2. Release the extra vertices only in the resulting positive periodic integral. The other triangle can have a different set of prescriptions. In these uses each stage has at most $O_j(1)$ additional positions per copy, independent of the lengths.

For the strip the two operator bounds on its ends give
$$
           D^{-1}\log\|Y\|_2^2\le P(w,r)-2s+O_j(b+\epsilon)
$$
by the full positive rectangle norm with extra vertices released. For the second bound, unfold this very squared norm around the $2r$ circle, **keeping signs**. The new end at each side is
$$
                        v=e^{Ds/2}\operatorname{vec}(W^*W).
$$
It has second norm at most $\exp(O_j(D\epsilon))$. For every descendant prefix in the first of the two reflected arcs the reduced Gram is the partial trace of $e^{Ds}(W^*W)^2$. This is bounded in operator order by $\exp(O_j(D\epsilon))$ times the old reduced Gram, since $\|W^*W\|_{\rm op}\le e^{-Ds+O_j(D\epsilon)}$. In particular both the support dimension and the norm bound in (4) persist. No assertion of typicality under a new law is used. The new two junction pins and all additional pins are already prescribed, with reflected copies as needed.

The unfolded pairing at length $w$ equals $\exp(Ds)\|Y\|_2^2$. Shorten it to $w_{i+1}$ by Cauchy and positivity, using the better of the two diagonal end choices. Explicitly with $T$ the scaled tensor transfer, the fixed-pin ends $v,v'$ become honest square-integrable vectors $T v,T v'$ after one layer by boundedness at fixed sizes. Apply Cauchy to the middle positive power $T^{w-2}$ and use
$$
        T^{w-2}\le\|T\|^{w-w_{i+1}}T^{w_{i+1}-2}.
$$
The larger diagonal pairing is the next cylinder. The same fixed-pin end is used twice there. In the last step take the upper by the full norm at length $w$ with log allowance $O_j(D(b+\epsilon))$. To see this last bound take pointwise absolute values at both ends. Release the prescribed arrays holding the two remaining functions fixed and independent of the released slots. Their second norms do not increase on probability Haar. Now use the period $2r$ transfer norm. This argument also shows $\lambda_i\ge-O_j(b+\epsilon)$ throughout. Releasing endpoint arrays by an absolute value **before** shortening could destroy the descendant bounds.

Consequently the second upper for $D^{-1}\log\|Y\|_2^2$ is $U_i-s-\lambda_{i+1}+O_j(b+\epsilon)$ where $U_i=w_i A(2r_i)$ and $\lambda_{j+1}=0$. Pair with $X$ by Cauchy. With $P_i=P(w_i,r_i)$ this gives
$$
   2(H_i-\lambda_i)\le Q(w_i)/3+s_i^*/6+
         \min(P_i-s_i^*,U_i-\lambda_{i+1})+O_j(b+\epsilon).           \tag{5}
$$
The descendants refer to copies of the original narrow list with its original orientation. If an end of the passage uses inverse orientations, carry the corresponding isometries back before taking the Gram. In particular the old complete-position cut never has to reassign a pinned vertex.

## 4. Keeping the slack in the heat inequality

For real $w\ge0$ put
$$
    \mathcal Q(w)=\sum_{k\ge1}[w_k' F(w_k')+L(w_k')],\qquad
                              w_k'=2^{-k}w .
$$
Then $P(w,r)\le wF(r)+d(r)+Cb$ for integers $w\ge r\ge4$ by PS (3), and
$$
                        2Q(w)\le\mathcal Q(w)+Cb\log(2w).
$$
For the second use the first line of [SM170i (1)](side170i.md) at the two nearest halves. In the inequality for $2Q(w)$ the descendants $2Q$ are averaged, and the added price is the average of $P(2v,w-v),P(v,2(w-v))$ with $v=\lfloor w/2\rfloor$. At large $w$ use the preceding $P$ bound and exchange axes. This price is at most $(w/2)F(w/2)+L(w/2)+Cb$. In fact both $xF(x)$ and $L(x)$ vary by $O(b)$ on intervals of bounded length by the secant estimate of SH §2. Iterated rounded halves differ from exact halves by at most one. Stop at bounded size using DC §1. This proves the stated error without a divisibility requirement.

Define the scalar slack
$$
            E_i=\mathcal Q(w_i)+6w_i F(r_i)+d(r_i)-12H_i .
$$
By (5),
$$
 E_i+12\lambda_i+O_j(b\log(2n)+\epsilon)
 \ \ge\ d(r_i)-s_i^*+
          6\max\{s_i^*-d(r_i),\lambda_{i+1}\}.
$$
The right side is at least $5\lambda_{i+1}$ and at least $|s_i^*-d(r_i)|-O_j(b+\epsilon)$ by the lower on $\lambda_{i+1}$. Iterate the first inequality up to the last step, then use the second. Sending $m\to\infty$ first and $\epsilon\downarrow0$ gives the **finite** estimate
$$
 \boxed{\displaystyle
     |s_j^*-d(r_j)|\le \sum_{i=1}^j (12/5)^{j-i} E_i+
                                      C_j b\log(2n).}               \tag{6}
$$

To sum it, take all fractions optimal. For SH §4's $G(t)=e^{pt}F(e^t)$, lag probability $\mu$ and error $E=G-\mu*G$, SH (4),(6) give the following identity at $z>0$, $c=2/(1+u)$, $v=cu$,
$$
     \mathcal Q(cz)+6cz F(vz)+d(vz)-12cz F(z)
                         =-12c z^a E(\log z).
$$
This is just multiplication of the averaging operator by $12cz$. In particular the right side uses no unestimated angular trace. Take $z$ in $[(2\alpha)^{i-1} n/2,(2\alpha)^{i-1}(n+1)/2]$. The left side differs from $E_i$ by $O_j(b\log(2n))$ by the bounded-length estimate, using monotonicity between even periods and summing the geometric tail once the dyadic arguments are small. Average on this interval. The sum of $n^{-1-a}|E_i|$ is bounded by $C_j(\|E\|_1+b)$ by disjointness of the intervals for each $i$. SH §4 gives $\|E\|_1\le Cb$. Rounding the final prefix costs $O_j(b)$ by the single-position entropy bound, subadditivity and purity, also for the bounded initial cases. This proves (1).

## 5. Shape forced by a positive coefficient

The preceding finite estimates pass to simultaneous clusters at each fixed size. This follows directly for finite partial sums of (1) and by domination in $\mathcal Q$ using the bounded $F$. As $n$ grows, $x^p F(x)\to\Gamma_1$, $d(x)/x^a\to(2/a-1)\Gamma_1$, and $\mathcal Q(x)/x^a\to(1+2/a)\Gamma_1/(2^a-1)$ by SH (1) and summable domination. Thus $E_i/w_i^a\to\Gamma_1 D_a(r_i/w_i)$ in the sense of a vanishing difference, with $D_a$ as in SH (5). It vanishes at the optimizer. Equation (6) proves (2).

Interval entropy is concave on the integers by strong subadditivity and translation symmetry, symmetric by purity. Use TC §2 or finite harmonic compressions and the finite one-link energy bound there. For example entropy convergence under those compressions follows by the uniform quadratic energy bound on each finite list. Pinch into low and high eigenvalues of the sum of link Laplacians at threshold $K$. Pinching changes entropy by at most the binary entropy of the discarded probability $O(1/K)$, by the two-outcome isometry and subadditivity. The tail entropy weighted by that probability is $O(K^{-1/2}+(\log K)/K)$ by the Gibbs bound with time $K^{-1/2}$ and the polynomial heat trace at fixed size. The finite low block converges by trace norm. This justifies passage of the finite-dimensional inequalities. The bound at $z_1$ and concavity from zero bound the maximum up to a constant factor. Interior curve limits therefore exist along subsequences by the chord slope bounds.

Now perturb **only the last** fraction so $r_j/n\to z$ near $z_j$. The previous slacks still vanish at scale $n^a$. In (6) the last limiting cost is $O_j(\Gamma_1 |z-z_j|^2)$ since $D_a(u)=D_a'(u)=0$ and the aspect depends smoothly on $z$. This proves (3). For the mutual information assertion, the chord from zero to $z_1$ lies strictly below $S$ at $z_1/2$ when $\Gamma_1>0$. Equality there would give a straight segment with slope $S(z_1)/z_1$ contradicting (3), whose derivative is $a S(z_1)/z_1$. Compactness of all such limits gives the strictly positive lower bound. If $\Gamma_1=0$, the maximum of the rescaled entropies tends to zero by the same concavity.

**Prior and obstruction.** [Round selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round184i.md). Additional lane and plain main search for Perron entropies, nested arcs, Schmidt supports and repeated rectangular cuts, and open PR and literature search. [Lukas Drescher and Omar Fawzi, abstract](https://arxiv.org/abs/1312.7642) discuss simultaneous min-entropy smoothing. Section 2 gives the needed construction here. [RL166i §4](limit166i.md) and [JA166i §3](joint166i.md) motivate the common-state and real-matrix requirements. The concave symmetric curve $(2/a-1)\Gamma_1\min(z,1-z)^a$ satisfies the contacts (2)–(3). They alone do not force $\Gamma_1=0$. Even zero would permit a power-law tail. No nontrivial matching, simple vacuum or physical exponential follows. Independent checks pending.
