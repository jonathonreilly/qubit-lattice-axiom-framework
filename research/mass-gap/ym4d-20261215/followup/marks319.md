# MC319. Stationary Wilson readings from marked ordinary circles

31 December 2026 UTC. Working consequence of [SL319 §§1–4](labels319.md) with [exact finite tests](marks319.py). The unmarked spectrum does not identify a continuum field. Here one common positive read recovers the **stationary law of a whole connector** at fixed cutoff and side, with a uniform error over bounded marks. No assumption of a preferred phase. No construction of an interacting limit.

## 1. Retain the mark in both contractions

Use SL319's normalized isotropic four-dimensional pure Wilson SU(2) model with probability Haar, both spatial half weights, integrated temporal links, the true Perron divisor and the entire invariant space. Keep its notation $l,b,r,Q,z,A,H,S,B,F,D,M,p_{ij}$, $b>4l$ even, and its fixed pin list. Let $f$ be any complex gauge-invariant reading of absolute value at most one on the connector of length $b/2-2l$ from $y$ to $v$ in the four-row integral of SL319 (5). Include any internal links in its support. Denote its inserted kernel by $H_f$, so $|H_f|\le H$ pointwise and $\|H_f\|\le1$ by domination. The true stationary mean is $\langle\Omega,H_f\Omega\rangle$ for the positive Haar unit vacuum. Define
$$
  Y^f_{ij}=\frac{E_b[f\,1_{\{\text{labels }i,j\}}]}{\sqrt{p_{ij}}},
  \qquad D_f=F^*H_fF,\qquad Y^1=M .
$$
An empty cell contributes zero. Let $J_*$ be the right side of SL319 (5). Then **simultaneously for all such marks**
$$
 \boxed{\qquad
 \|\sqrt{Z_b}\,Y^f-D_f\|_{\rm HS}\le 2J_*,
 \qquad (E_{\rm pins}J_*^2)^{1/2}\le3z/\sqrt r .
 \qquad}                                                           \tag{1}
$$

In SL319 (5) keep the actual connector path, disintegrating the same unmarked $H$ for both integrals. In each cell the two real nonnegative square-root densities $u,v'$ with respect to the common weighted measure give the two marked answers by applying
$$
                   u\longmapsto \langle u,fu\rangle/\|u\| .
$$
For the comparison, the numerator factors into $D_f(i,j)D(i,j)$ and the positive denominator is $D(i,j)$. For the true term the numerator uses the mass $Z_b p_{ij}$ before insertion. The map, zero at zero, is 2-Lipschitz. For a real mark at a unit input its derivative vector has squared norm $4E f^2-3(E f)^2\le4$ under the squared input. Use homogeneity on each ray and integrate along a segment, splitting at zero if needed. For complex marks take the real part after the phase rotation realizing the absolute difference. Now sum the squared estimates and apply the bound on the density difference **before** marginalization in SL319 (5). This proves (1) with the same quadratic remainder.

## 2. A single normalized read

Put $W=(Y^1+(Y^1)^\top)/2$, $C=W/\|W\|$, and choose a real nonnegative unit eigenvector $u_0$ at the positive top of $W$. Use
$$
 h=\|B-A\|,\quad \alpha=\|\sqrt{Z_b} W-D\|,\quad
 \epsilon=h+\alpha\le1/4,\quad \xi_f=\|\sqrt{Z_b}Y^f-D_f\|,
 \quad g=1-\rho_1^{b/2}.
$$
The following bound only uses these errors, so it applies to empirical inputs as well. The read is linear, positive and takes one to one.
$$
 \boxed{\quad
 \left|\frac{u_0^*Y^f u_0}{\|W\|}-\langle\Omega,H_f\Omega\rangle\right|
        \le 2\xi_f+20\epsilon/g .
 \quad}                                                            \tag{2}
$$
Indeed put $q=Fu_0$ and $t=\sqrt{Z_b}\|W\|$. The polar comparison of SL319 gives $|t-1|\le\epsilon$ and $\|C-D\|\le\epsilon+\alpha$. Also $1-2\epsilon\le t-\alpha\le\langle q,H q\rangle\le\|q\|^2\le1+h$. Since $AH=S$,
$$
 FC-SF=F(C-D)+(B-A)HF,\qquad
 \|FC-SF\|\le2\sqrt{1+h}\,\epsilon .
$$
Thus $\|(I-\Pi_\Omega)q\|\le2\sqrt{1+h}\,\epsilon/g$. The sign $q\ge0$ implies $\|q/\|q\|-\Omega\|\le2\sqrt5\,\epsilon/g$ by comparing squared distance with twice the squared orthogonal component of the unit vector. Replace the numerator scaled by $\sqrt{Z_b}$ by $\langle q,H_f q\rangle$ at cost $\xi_f$, divide by $t\ge3/4$, and use $|\|q\|^2/t-1|\le4\epsilon$ and $\|H_f\|\le1$. This proves (2).

At population level the errors are bounded by $\xi_f\le2J_*$ and $\epsilon\le\|B-A\|_{\rm HS}+J_*$. Hence this controls total variation on invariant connector events including rare events, with **absolute** error only. Small absolute error alone gives no multiplicative estimate for an event of smaller probability. For short connector readings, telescoping the same identity also gives
$$
 \|FC^k F^*-R^{2l+kb/2}\|\le h+2(1+h)k\epsilon,\qquad k\ge0 .          \tag{3}
$$
Use $FF^*=B$ for the last comparison. This avoids changing the tested vectors between delays.

## 3. Sampling, matching and tests

For $n$ independent validation circles at fixed pins, use the empirical conditional average of $f$ times the square root of its empirical cell frequency. Symmetrize $Y^1$ **after** taking entrywise roots for this version of (2). Given the counts, each occupied cell contributes conditional squared error at most $1/n$ from its mark average. The cross term with the frequency error has mean zero, and the latter contributes at most $r^2/n$ summed over all cells by SL319 (9). Thus the RMS Hilbert–Schmidt error against $D_f$ after multiplication by $\sqrt{Z_b}$ is at most
$$
                    6z/\sqrt r+\sqrt{2Z_b}\,r/\sqrt n .
$$
The analogous estimate for $W$ follows by contraction of symmetrization. This is for each mark fixed independently of validation sampling. For a fixed finite family use a union bound. No empirical uniformity over all measurable marks follows. Repeated conditional coins on the same circle do not supply new independent paths.

On the first or third scaling of SL319 §4 at $\beta\asymp\log m$, using SH170i and SH318b on their stated inputs, (2) has vanishing error at even $s\ge c_0 m$. For a finite collection of translated bounded cylinder products including reflected pairs and means, choose $b$ so that one connector contains their supports with room for all translations. Use the same positive read on the whole collection. A physical slab can require a **long** marked circle even though SL319 (10) for unmarked heat works on short circles. Under uniform square integrability in the true stationary laws, clip the individual readings first, apply (2) to their bounded products after rescaling, then remove clipping on the stationary side by Cauchy. No clipping conclusion for unbounded validation samples is implied.

For arbitrary Hilbert inputs there is a deterministic alternative requiring prescribed overlaps. Use $\alpha_i,\widetilde B$ of the deterministic option in SL319 §4, put $a=\|B\|$, $\widehat\lambda=\|\widetilde B\|^{1/(2l)}$, and take $h<1$. For $t\ge l$ set
$$
 x_t(v)_i=\sqrt{\alpha_i}(T^t v)(t_i)/\widehat\lambda^t,\qquad
 x_t(v)=a^{-t/(2l)}F^*R^{t-l}v.
$$
For $t,u\ge l$,
$$
 \left|\langle x_t(v),x_u(w)\rangle-\langle R^t v,R^u w\rangle\right|
 \le [(1+h)(1-h)^{-(t+u)/(2l)}-1]\,
        \|R^{t-l}v\|\|R^{u-l}w\| .                                  \tag{4}
$$
Indeed sandwich $a^{-(t+u)/(2l)}B-A$ and use $1-h\le a\le1+h$, $\|A\|=1$. At fixed positive physical delays (4) tends to zero on the SL319 accurate lists for inputs bounded in norm after half their delay, even when their raw norms diverge. It requires evaluating the marked columns, which is a separate input.

**Decision.** Compare the centered Gram of one specified interacting family across two cutoffs using the same connector marks, with stationarity in time first and spatial limits at fixed cutoff before the continuum identification. A failure of convergence or a zero connected norm defeats that proposed identification. A family confined to one tensor factor cannot detect a decoupled sign, even with exact (2). Both a gapped reset and a collapsing sign can have perfect marked recovery. The six massless modes fail SL319's compact heat test, independently of this agreement. Keep SL319 (13) as the primary absolute estimate. Equations (1)–(4) do not prove convergence, totality, nontriviality, unselected vacuum uniqueness or a physical lower edge. Same-family work only.
