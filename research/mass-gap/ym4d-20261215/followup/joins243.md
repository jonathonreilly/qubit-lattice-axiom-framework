# RJ243. Reversal removes the logarithm at the dyadic joins

28 December 2026 UTC. On the [DW243](dyadic243.md) inputs, uniformly on **every real unit** of its putative band,
$$
                     \boxed{2\beta J\ge 1+c/\sqrt\beta} .          \tag{1}
$$
Here $c>0$ is absolute for all sufficiently large parameters. Use the supplied four-dimensional isotropic Wilson SU(2), probability Haar, $\beta(1-\operatorname{Tr}U_p/2)$ once per square, even spatial torus side at least eight, $\beta\asymp\log m$, $N=1+\lfloor m/\sqrt\beta\rfloor$ and $0<E\le1/m$. Keep the actual open stationary path with the Perron ends, both spatial half weights and the divisor $\lambda^N$. Use [PB241](pin241.md) for the full weighted inverse $J$ and [WI243](inverse243.md) for its derivative tests. No one-row budget, coupling derivative or bound on the dimension or rarity of the band is needed.

Take $h$ the largest power of two at most $c_1\sqrt\beta$. In the notation of DW243 assume $\delta=\beta^{-1}+(2\beta J-1)_+\le c_0 h/\beta$. Choose $c_1$ sufficiently small, then $c_0$ sufficiently small. The new point is an improvement of DW243 (15) on its **actual** test,
$$
 E\sum_{\rm stars}\chi b_* |M_j-\xi|
    \lesssim [h\sqrt{\delta/\beta}+(h/N+\eta)h/\sqrt\beta]D .      \tag{2}
$$
We use the two exterior amplitudes of DW243. The cutoff and the minimum $b_*$ can depend jointly on the path. We remove them by Cauchy only **after** summing the retained errors at a fixed scale.

## 1. A reversible lift of the actual raw path

Fix a star. Adjoin an initially independent uniform unit quaternion $B$ to the raw stationary row chain. On the step $X\to Y$ put $B'=Q(X,Y)B$ as in WI243 §2. This is a stationary reversible Markov chain under $\pi$ times Haar. Indeed the raw chain is reversible, $Q(Y,X)=Q(X,Y)^{-1}$, and the left multiplication preserves Haar. The null set where the normalizing sum vanishes can use the identity. The extra initial frame conjugates all $C_{il}$ and $R_{uv,l}$ of DW243 simultaneously by its inverse, preserving the norms below, including those of sums. We may therefore return to $B_j=1$ in any such expectation.

For a stationary reversible chain and any square-integrable real vector function $L$ of a length-$n$ block (including both endpoints) changing sign under path reversal, take $M$ successive blocks meeting at their endpoints. Then
$$
               E\left|\sum_{d=1}^M L_d\right|^2\le M E|L_1|^2 . \tag{3}
$$
Write $v$ for the conditional mean given the initial state. The mean given the final state is $-v$ at that state. If $K$ is the $n$-step operator, the lag-$l$ pairing for $l\ge1$ is $-\langle v,K^{l-1}v\rangle$ by the Markov property. For $-1\le x\le1$, $\sum_{l=1}^{M-1}(M-l)x^{l-1}\ge0$. Pair consecutive terms when $x<0$. Spectral calculus proves (3) even if the lifted kernel has negative spectrum. This bound need not survive an arbitrary tilt of the chain.

## 2. Symmetrize before summing

Suppress the six-link sum in the algebra. For each subinterval use
$$
 G_{uv}=\sum_l\frac{C_{ul}+C_{vl}}2\times\operatorname{Im}R_{uv,l}.
$$
This reverses sign, since $R_{uv,l}=(\bar B_v X_{vl})\overline{(\bar B_u X_{ul})}$ in the lifted state. With $w$ the midpoint of an even length $n=v-u$, put $L=G_{uw}+G_{wv}-G_{uv}$. This also reverses sign. Write $A=R_{uw,l}$ and $B=R_{wv,l}$ just in this formula. Since $R_{uv,l}=BA$, the contribution to $2L$ is
$$
 (C_w-C_v)\times\operatorname{Im}A
 +(C_w-C_u)\times\operatorname{Im}B
 -(C_u+C_v)\times\operatorname{Im}[(B-1)(A-1)] .                 \tag{4}
$$

Let $M=h/n$, $p=M^{1/8}$, $s=\sqrt{n/\beta}$. Retain a block for this star if the sum of $6-\kappa_i$ **on this block alone** is at most $\eta=64 h/\beta$ and both half-interval chords $|A-1|,|B-1|$ are at most $ps$ on all six links. This test is invariant under reversal and depends only on the lifted block. Denote the zeroed-out version by $L^0$. There is no cutoff derivative here. We have split the score pairing after differentiating the full test.

In fact the lifted field estimate holds even without the defect event. The one-step squared change of $C$ is at most a constant times the corresponding squared change of $A_i$ in WI243 plus $|Q_i-1|^2 T_{i+1}$ per star. Here $|Q_i-1|^2\lesssim b_i^0$ by normalizing the six-link sum when $b_i^0$ is small, and by boundedness otherwise. Thus WI243 (1), (6) give total squared loss $O(\delta D)$. Apply $1-x^n\le n(1-x)$ on $[-1,1]$ in the lifted chain to get $O(n\delta D)$ for either half-block. In this application the block lengths $n\ge2$ are even, so the lifted $n$-step operator in (3) is itself positive semidefinite. Therefore (4) and $E\sum |C_i|^2\lesssim D$ give
$$
 E\sum_{\rm stars}|L^0|^2
 \lesssim (p^2s^2 n\delta+p^4s^4)D
 \lesssim p^4 n^2 (\delta/\beta)D.
$$
Apply (3) to this retained function, for each star. Since $E\sum b_*^2\lesssim D$, Cauchy gives
$$
 E\sum_{\rm stars}\chi b_*\left|\sum_{d=1}^M L_d^0\right|
             \lesssim M^{-1/4}h\sqrt{\delta/\beta}\, D.            \tag{5}
$$
The gain would be lost by first taking absolute values on each retained block.

## 3. Discarded terms and the full derivative

On $\chi>0$ no block fails the defect test. Put $W=\max_l\{|A_l-1|,|B_l-1|\}$ on this block. For $r=1,2,3$,
$$
                  E\sum\chi b_*^2 W^{2r}\lesssim s^{2r}D.
$$
The sixth moment follows exactly as in DW243 (13). The one-coordinate tilt of size $\sqrt{\beta/n}$ bounds the exponential of each standardized signed raw difference with the two outside amplitudes, and hence its sixth power. The conditional second moment of the raw difference dominates half the squared transported chord. Conditional Jensen with power three and the fixed weight $\chi b_*^2$ gives the sixth moment claimed. The maximum is over a fixed list. Thus inserting $1_{W>ps}$ in the second or fourth moments costs an additional factor $p^{-2}$ by using the next moment. Pairing (4) by Cauchy with the unweighted field bounds on the retained defect event gives
$$
 E\sum\chi b_* |L-L^0|
   \lesssim p^{-1}(\sqrt{n\delta}\,s+s^2)D
   \lesssim p^{-1} n\sqrt{\delta/\beta}\, D .
$$
Summing over the $M$ blocks costs at most $C M^{-1/8} h\sqrt{\delta/\beta}D$. Both this and (5) sum over all dyadic $M$ with an absolute constant.

To recover (2) use DW243 §2 through the unit-interval commutator. Replacing a left field there by the two-end average costs $O(hD\sqrt{\delta/\beta})$ by its (13) at length one. At the other end of the telescoping sum replace $(C_j+C_k)/2$ by $\widehat A$ at cost $O(\sqrt{h\delta}\sqrt{h/\beta}\,D)$ by the same estimate at length $h$ and WI243 (4). Keep the $-1/3$ factor of the commutator. This proves (2) including the coefficient error in DW243. Replacing symmetrized fields on *every* intermediate scale separately would have reintroduced the logarithm.

Here are the constant choices when inserting (2) into DW243. The retained amplitude in its (12) is now at least $(1-O(\delta)-O(\sqrt{h\delta}))D$ in the first estimate. The second is unchanged. Fix the threshold $K$ in $\rho$ large so the lost weighted mass by DW243 (13) is small. Take $c_1$ small so the error $O(\sqrt{h\eta}\,D)$ in its ramp derivative is small, since $h\eta\le64c_1^2$. Thus (14) there still gives $Z_j\gtrsim (h/\beta)D$. The derivative prices in its §3 require only that $h\eta$ and $h\delta$ be bounded and the exponential cutoff tail hold. They still give WI243 (10). In the pairing the relative error is now
$$
                 O_K(\sqrt{h\delta}+(h/N+\eta)\sqrt h).
$$
The second term tends to zero and $h\delta\le c_0 c_1^2$. Choose $c_0$ small. The same lower on the pairing and the full derivative upper in WI243 (9)–(10) contradict (3) **of WI243** for sufficiently small $c_0$, forcing $\delta\gtrsim h/\beta$. This proves (1). On any single eigenunit with $\beta q/C_r\le1+O(1/\beta)$, the actual residual therefore satisfies $\langle R,A^{-1}R\rangle/V\ge c'\beta^{-3/2}$ by WI243 §6.

## 4. Decision, controls and remaining step

The weakest sufficient upper obtained here is $2\beta J\le1+o(\beta^{-1/2})$ on the slowest invariant unit if in the band, with no restriction on the inverse fields. Test it on the actual two-pin correction of [PB241 (7)–(8)](pin241.md) or jointly on its row and bond terms in (9). Merely summing the individual estimates for a divergence supported on one parity is inadequate near saturation by [EP242](endpoint242.md). The new lower does not assert the upper and cannot exclude any energy by itself. If the upper held uniformly at this schedule, the squared retained ratio over $m$ steps would be at most $e^{-2}$ on every nonzero centered signal after every wait, by spectral calculus. The stated finite-side test is stronger than what may be necessary in a matched local limit. A simple limiting vacuum, a nonzero total interacting construction and the general group problem remain open.

The massless Bose, flat and collapsing Wilson comparisons in DW243 and WI243 are unchanged. In particular the flat scalar can satisfy the proposed upper without (1). Reversal is not sufficient for the gain without the transverse Wilson pairing. The extra countercheck for (3) is a constant block reading. It gives $M^2$ in the square and lacks the reversal sign. For independent Wilson replicas the law used for (3) is the product before weighting and the original divisor is paid per copy. The deterministic overlap and moment costs in DW243 still apply. Neither dyadic blocks nor repeated frames on one path count as independently sampled paths.

This uses the common-family tests and source record of [WI243](inverse243.md) with the reversal mechanism of [GI242](inverse242.md). The comparison is between retained and discarded errors on the same placements. No arithmetic theorem is assumed. [Finite diagnostics](joins243.py) test reversal, negative spectrum, noncommutative order and the powers in (5). Same-lineage working argument only.

A main and open PR search for Wilson reversible dyadic antisymmetric score returned no match. A literature search led to [Antisymmetric functionals of reversible Markov processes](https://www.numdam.org/article/AIHPB_1995__31_1_177_0.pdf), abstract and discrete-time discussion, on limit theorems for reversible processes. Equation (3) here is a direct finite covariance computation with no ergodic or limit theorem premise.
