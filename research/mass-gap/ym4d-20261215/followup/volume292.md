# VS292. A subexponential Wilson matrix from pinned rows

30 December 2026 UTC. Same-lineage working argument using the full stationary transfer of [KS292 §1](slabs292.md) and [finite checks](slabs292.py). The short-period heat upper in §3 is a separate argued input.

## 1. Two slab lengths after selection

Let $L$ be a positive integer and assume
$$
 \log\operatorname{Tr}R^L\le h,\qquad 10L\le h\le n.
$$
Put
$$
 r=\lceil e^{16h}\rceil,\qquad b=\lceil10\beta nL/h\rceil,\qquad a=L+b.
$$
For $r$ row pins $X=(X_i)$ let $K_j=[T^j(X_i,X_l)]_{i,l\le r}$. Choose pins with $K_{2L}$ invertible and
$$
 1-\frac{\operatorname{tr}(K_{2L}^{-1}K_{4L})}{\operatorname{Tr}T^{2L}}
 \le e^{-9h}.                                                       \tag{1}
$$
Such choices exist. Under probability proportional to $\det K_{2L}$ against product row Haar the failure probability is at most $5e^{-5h}$. For **every** passing choice form the normalized matrix as in KS292 (1) with $B=K_{2a}$, $D=K_{2a+1}$, using columns $T^a(\cdot,X_i)$. Then
$$
 \begin{split}
 \text{relative loss errors of KS292 §1} &\le e^{-h/(2L)}
                 &&(k\ge1),\\
 |\operatorname{Tr}\widehat R^k-\operatorname{Tr}R^k|
                &\le e^{-h} &&(k\ge4L).
 \end{split}                                                       \tag{2}
$$
The first line includes all ordered excited losses and the loss on the same true centered input. Neither the choice nor its test uses the infinite-cylinder vacuum.

## 2. Proof

Use continuous volume sampling as in Ayoub Belhadji, Rémi Bardenet and Pierre Chainais, [Definition 1 and Proposition 2 (21)](https://proceedings.mlr.press/v119/belhadji20a/belhadji20a.pdf#page=5). Here are the identities in our normalization. Scaling $T$ to $R$ leaves the sampling law and (1) unchanged. Put $v_x=R^L(\cdot,x)$ and let $Q$ project onto the span of the $v_{X_i}$. The covariance $\int |v_x\rangle\langle v_x|\,dx$ is $R^{2L}$. The integral of the determinant of a $j$-point Gram is $j!e_j$, where $e_j$ is the elementary symmetric sum of $\lambda_i=\rho_i^{2L}$. Indeed expand the Gram determinant by Cauchy–Binet in an eigenbasis, first with finitely many coordinates. Integrating a squared minor gives $j!$ times its eigenvalue product by orthogonality. Increase the number of coordinates and use monotone convergence on the sum of squares. The rank is infinite since before projection the exponential dot product has strictly positive form on every nonzero function by the positive monomial expansion and polynomial density. Multiplication by the positive spatial factor preserves this on invariants, an infinite-dimensional space already by the powers of a loop trace.

The left side in (1) equals $\operatorname{Tr}[(I-Q)R^{2L}]/\operatorname{Tr}R^{2L}$ by the Gram projection formula. Appending one more pin multiplies a nonsingular Gram determinant by $\|(I-Q)v_x\|^2$, and a singular old Gram gives zero for both determinants. Thus
$$
 E\operatorname{Tr}[(I-Q)R^{2L}]
 =\frac{(r+1)e_{r+1}}{e_r}
 \le 2\sum_{i\ge d}\lambda_i\le 5e^{-14h},\qquad d=\lfloor r/2\rfloor .
$$
Every $(r+1)$-subset contains at least $r+1-d$ indices after the first $d$. Sum their possible removals to get the first inequality. Next $\rho_d^L\le e^h/(d+1)$ and $\sum_i\rho_i^L\le e^h$. Markov and $\operatorname{Tr}R^{2L}\ge1$ give the stated success estimate. No efficiency claim for finding or sampling the pins follows.

On (1),
$$
 \|(I-Q)R^L\|^2\le\operatorname{Tr}[(I-Q)R^{2L}]\le e^{-8h}.
$$
Take $G=1_{[e^{-3h},1]}(R^L)$ and $H=1_{[e^{-h},1]}(R^L)$. Then $\|(I-Q)G\|\le e^{-h}$. Apply KS292 (4) with $b$ in place of $J$, these projections and the ratio of their thresholds in $R$ instead of $2\delta/\eta$. Thus for $\Pi$ projecting onto $R^b\operatorname{ran} Q$,
$$
  \|(I-\Pi)H\|\le\zeta=2e^{-2hb/L}\le 2e^{-20\beta n},
  \qquad \|R(I-H)\|\le\eta=e^{-h/L}.
$$
The same estimates of KS292 §§3–4 give the first line of (2), since $12\zeta/g_*^2+12\eta/(1-\eta^2)\le e^{-h/(2L)}$ for $g_*=e^{-\beta n}$. There are at most $e^{2h}$ levels in $H$, and their total heat error is at most $8 e^{2h}\zeta/g_*$. On the remaining levels $\sum\rho_i^{4L}\le e^{-2h}$, and min-max bounds the corresponding normalized Ritz sum at $4L$ by $(1-2\zeta)^{-4L}e^{-2h}\le2e^{-2h}$. Both tails only decrease thereafter. This proves (2).


## 3. Physical scale and discrimination

Use [SH170i §4, last paragraph](heat170i.md#4-from-the-averaging-inequality-to-all-periods), specifically its **even periodic cube** estimate
$$
  \log\operatorname{Tr}R^L\le C s^3\log(1+\beta)\min(s,L)^{-p},\qquad
  p>0.215.
$$
Take [UV235 §1](outside235.md), $\beta/\log m\to11/(3\pi^2)$, $M/m\to A_0>0$, **even** $s\ge2M$, $L$ even and asymptotic to $m^{4/5}$, $h=n m^{-0.17}$. For large $m$ the required upper holds since $0.8p>0.172$ and $\log(1+\beta)=O(\log\log m)$. The other two inequalities on $h$ hold uniformly. Then
$$
  \log r=O(s^3 m^{-0.17}),\qquad 2a+1=O(m^{0.97}\log m)=o(m).
$$
Consequently at one fixed set of passing pins on slabs of vanishing physical thickness the entire ordinary heat at $M$ is captured to absolute error $e^{-h}$, simultaneously with all waiting-time losses to relative error $e^{-h/(2L)}$. The matrix has subexponential dimension in spatial volume along refinement. This does not estimate the numerical conditioning or the remaining heat.

The compact seed of [OR263](orbit263.md) still needs an upper below $10/9$ with slack at $s=2M$, $M$ even. On the selected matrices the immediate estimate at that period, by summing at most $r$ levels each bounded by one, is vacuous. Even importing the short heat and using positivity only bounds the true heat by $e^h$. The massless sign products of [LC291 §5](labels291.md) on $s/m=F\to\infty$, $F\le m$, have $\log\operatorname{Tr}R^L\le C F^3\ll h$, by counting the available binary modes. Yet their two lowest distinct signs have product loss tending to zero, and the logarithmic period fails [GA30.5](activation30.md#limits-and-discrimination). For the finite controls one may use the whole space once the prescribed rank exceeds its dimension. Appending an independent stationary bit of ratio $e^{-1/m^2}$ and any positive weights to the Wilson law costs at most $\log 2$ in log heat. The short bound still holds for large $m$, and the spectral floor used in the proof is unaffected. Its centered unit has interval loss tending to zero regardless of rarity. The short estimate alone cannot exclude it. These comparisons change the model.

**Next.** On passing pins bound the sum of powers of the positive generalized eigenvalues of $(K_{2a+1},K_{2a})$ after division by their actual largest value, keeping the short-period trace in (1). Charge both thermal multiplicity and a possible second near-unit level. The normalized test above has not been established. A uniform interval lower would give the edge and simple vacuum on the total matched construction under [LC291 §5](labels291.md). That nontrivial construction is separate and open. Searches of main and open PRs for Wilson continuous volume sampling, Wilson Nystrom transfer and Wilson determinantal volume found no matches.

