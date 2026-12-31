# SV306. Using spatial variation before whitening

31 December 2026 UTC. Working calculation with [finite controls](smooth306.py), no independent or formal verification.

This sharpens [the box root estimate](score306.md) with the same two choices of measure, conditional laws, reference $Q$, radius $L=\lfloor\beta^{1/5}\rfloor$ and margins. For all $1\le\ell\le\beta^{3/20}$ replace $\ell^{5/2}\beta^{-3/10}$ by
$$
                       \boxed{\ \ell^2\beta^{-3/10}\ }.             \tag{1}
$$
In particular the $q$th powers go to zero for all $\ell=o(\beta^{3/20})$. The proof uses the estimates in that note and makes a different choice of differentiating fields. No extra rectangle or high derivative input is required.

## One field for every face

Use **one** realization of the deterministic averaging rule of WH304 §3 on the common chart for every spatial face of every filling. In particular the resulting matrix function $M_x$ is the same for all those faces. Use it in the derivative at every link **except** the internal spatial links of the small reading cube at time zero. On those links use the exact DB305 tree frame $\operatorname{Ad}_{G_x}$, so DB305 (6), its single-chord corrections and their high moment bounds are unchanged. Write $\bar D_i(h)$ for this field and $\widehat D_i(h)$ for the one using $M_x$ everywhere. Both are supported on the support of $h$. All expectations below use either of the measures in the box root estimate.

For a fixed color $i$, put
$$
 F_f=\widehat D_i(h_f)S-\operatorname{div}\widehat D_i(h_f)
                   -\widehat W_f^i,\qquad
 \widehat W_f=\sqrt\beta M_{x(f)}\operatorname{Im}U_f .
$$
For faces $f,f'$ of the same orientation differing by one translation step in the cube,
$$
 \begin{aligned}
 \|F_f\|_q &\le C_q(L^{-3/2}+L/\sqrt\beta)=:a,\\
 \|F_{f'}-F_f\|_q &\le C_q(L^{-5/2}+\log(2L)/\sqrt\beta)=:b,\\
 \|\bar D_i(h_f)S-\operatorname{div}\bar D_i(h_f)-W_f^i-F_f\|_q
       &\le C_q\sqrt{L/\beta}\log(2\ell).                          \tag{2}
 \end{aligned}
$$
For the first two bounds write $F_f$ as
$$
       \langle h_f,H\rangle-\langle l_f,\partial\widehat W^i\rangle
                              -\langle b_f,\widehat W^i\rangle
$$
using DB305's notation $f=\partial h_f+\partial^*l_f+b_f$. Here $H$ is independent of $f$. Its entry on each edge is the force insertion error after moving to the adjacent face bases, minus the Haar divergence of the averaged unit coefficient scaled by $1/\sqrt\beta$. The force error and each entry of $\partial\widehat W$ are $O_q(1/\sqrt\beta)$ by WH304 (6) and the six-face identity. Each divergence entry is bounded deterministically by $C/\sqrt\beta$ from the traversal estimate in the proof of (3) of the box root note. The first norms of $h_f,l_f$ are $O(L)$ and those of their one-step translation differences are $O(\log(2L))$ by the inverse-fourth-power first differences. Use a translated copy of the same smooth cutoff at each face.

The annular $b_f$ has differences of order $j\le3$ bounded by $C_j L^{-4-j}$ by the cutoff product rule and W10's Green bound at each fixed order. In the pairing with $W$ sum by parts twice in each face plane as in DB305 §3. For $b_f$ the sum of absolute mixed differences is $O(L^{-2})$ over all planes. For $b_{f'}-b_f$ it is $O(L^{-3})$. Each rectangular prefix sum costs $O_q(\sqrt L+L^3/\sqrt\beta)$. Replacing $W$ by $\widehat W$ costs $O_q(\sqrt{L/\beta})$ against $b_f$ and $O_q(1/\sqrt{L\beta})$ against its translated difference by their first norms. This proves the first two lines. For the last, on each replaced link the force difference costs $O_q(\sqrt{L/\beta})$ against its coefficient, by WH304 (6) and Hölder with a scaled six-face force. The divergence change costs $O(1/\sqrt\beta)$ there. The sum of $|h_f|$ on the three-dimensional cube is $O(\log(2\ell))$ by inverse-cube decay. The single change from $\widehat W_f$ to $W_f$ fits the same bound. No derivative hits a coefficient in another link in the divergence.

## The ordered fillings

Write $e=(x,j)$ for a positive spatial cube edge, with lower corner of the cube taken as zero and tree order $1,2,3$. Its filling $p_e$ slides the appended step $j$ in the ordered path to $x$ to its proper position. Explicitly for each $l>j$ it takes the negatively oriented $(j,l)$ faces based at
$$
            (x_1,\ldots,x_{l-1},t,0,\ldots,0),
                         \qquad 0\le t<x_l .
$$
This is zero on tree edges. On the chord $e$ we have the sharper replacement
$$
             \|Z_e-\langle p_e,W\rangle\|_q
                       \le C_q\ell^{3/2}/\sqrt\beta .               \tag{3}
$$
Indeed at each adjacent interchange the ratio of the path before to the path after, with the latter inverted on the right, is the signed face conjugated by the ordered path to its base. These ratios $R_t$ telescope in order to the chord quaternion. Every partial product compares the original path with a path having at most one split axial run and the moved single step. Sorting this bounded number of runs gives $\|1-\prod_{v<t}R_v\|_{2q}\le C_q\sqrt{\ell/\beta}$ by the rectangle moments. Also $\|1-R_t\|_{2q}\le C_q/\sqrt\beta$. Expand the product minus one by inserting $R_t-1$ after each preceding product. Replacing those preceding products by one costs $O_q(\ell^{3/2}/\beta)$. Taking the scaled imaginary part proves (3).

## Energy of the common smooth part

Set $A_e=\langle p_e,F\rangle$ on **all** spatial cube links. Then $A_e=0$ on the tree and $(JA)_e=A_e$ on the chord list, where $J$ has the signed loops as rows. The explicit strips give
$$
  \|A_e\|_q\le C\ell a,\qquad
  \|A_e-A_{e'}\|_q\le C(a+\ell b)
$$
for neighboring parallel cube links. Moving the base by one step translates at most $2\ell$ common faces and adds or removes at most one terminal face. Extend each component to four dimensions by clamping its spatial coordinates to the allowed base intervals for that component, copying in time, and multiplying by a scalar cutoff equal to one on the reading cube and zero at maximum-coordinate distance $\ell$ or greater, with nearest differences at most $1/\ell$. Use zero for the time component. The resulting finite edge form $\widetilde A$ has at most $C\ell^4$ nonzero terms and differences, each difference $O_q(a+\ell b)$. Pointwise Gram projection gives
$$
 |C^{-1/2}J\widetilde A|^2
          \le \langle\widetilde A,\Delta\widetilde A\rangle .
$$
Indeed the rows of $C^{-1/2}J\Delta^{-1/2}$ are orthonormal in the infinite-lattice edge space. Apply them to $\Delta^{1/2}\widetilde A$ using the Fourier multipliers. The right side is the sum of squared nearest differences. Minkowski therefore bounds the whitened smooth part in $L^q$ by $C\ell^2(a+\ell b)$ without taking a random spatial supremum.

For the remaining terms use $\|\Sigma^{-1/2}\|\le4$. Sum the last line of (2) over each filling and use (3). There are $O(\ell^3)$ scalar entries. Add the single-chord correction from the box root estimate. Thus the corrected score for the new fields satisfies
$$
 \begin{aligned}
 \|\,|\Sigma^{-1/2}B|\,\|_q
 &\le C_q\left[\ell^2(a+\ell b)
      +\ell^{5/2}\sqrt{L/\beta}\log(2\ell)
      +\ell^3/\sqrt\beta+\ell^{5/2}/\sqrt\beta\right]\\
 &\le C_q\ell^2\beta^{-3/10}.
 \end{aligned}
$$
For example the logarithmic terms after division by the final scale are $O(\beta^{-1/20}\log\beta)$ and $O(\beta^{-1/40}\log\beta)$ in the stated range. The common cutoff derivative is identical to that for the exact fields because the cutoff uses only internal links. The likelihood-root argument now proves (1). This bound concerns one box with a collar. It still permits a signal encoded only on a larger set.
