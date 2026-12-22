# TC164i. A pinned Wilson tile without a small minimum

22 December 2026 UTC. OpenAI Codex. Working proof for [the cut](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round164i.md), pending review. Use the four-dimensional SU(2) Wilson cell fractions, probability Haar, relative Coulomb slice and Gaussian factor $G_\beta$ of [PA160i §§1–2](pinned160i.md). Use [RC118 (3), (5), (6)](rare118.md), the gauge determinant estimate in [MT160i §1](minima160i.md) and [HW161i §1](wall161i.md). Counting norms throughout.

## 1. Local estimate

On a cube of integer side $2\le l\le c\sqrt\beta$ fix the tangential boundary links. Write $J=1+\log(2\beta)$, $\beta$ sufficiently large, and take $c>0$ sufficiently small. Fix a large absolute $K$ (say 40), $\tau=J^{-K}$. For shortest link logs $A$ in a frame let
$$
         F_T(A)=\sum_{e\subset T}|A_e|^4+
                          l\sum_{e\subset\partial T}|A_e|^4 .
$$
In boundary sums take tangential links only. Let $\mathcal G$ mean that **some** frame on the closed cube gives $F_T\le\tau$. Take any one boundary frame with logs $b$ satisfying $l\sum|b|^4\le 10\tau$. Let $Z$ integrate the exponential of minus $\beta$ times the cell energy over the free links. With $q(b)$ the linear minimum of HW, uniformly
$$
 \boxed{\quad
 Z(\mathcal G)\ \le\ G_\beta e^{-\beta q(b)+C\beta},\qquad
 Z\ \ge\ G_\beta e^{-\beta q(b)-C\beta} .
 \quad}                                                           \tag{1}
$$
In particular the **same restricted integral** satisfies every allowed upper, even if the frame used to evaluate its right side was found from one particular filling. The lower has no field restriction. The action of pure boundary faces stays in both integrals. The estimate permits $q$ growing with the side. A bound on the full upper integral in arbitrary frames is not asserted.

## 2. A boundary potential

Use $H b$ for the co-closed linear minimizer including its boundary, $D$ for curl, $d$ for the relative vertex gradient. Write $w_p=|(DHb)_p|$. For a link list $X$ put $B(X)=\sum_p w_p\sum_{e\subset p}|X_e|^2$. We need
$$
 \begin{split}
   \|Hb\|_4^4&\le C J^3 l\sum|b|^4,\qquad
   B(Hb)\le C J^3\|b\|_3^3,\\
   \sum_p w_p&\le C J\|b\|_1,\qquad
   B(X)\le C J\|b\|_3\,\|DX\|_2^2
                   \quad(X\text{ relative},\ d^*X=0).             \tag{2}
 \end{split}
$$
In fact the HW doubled-box kernels from a boundary edge at $z$ to a link or face at $x$ are bounded by $C(1+|x-z|)^{-3}$ for $H$ and $C(1+|x-z|)^{-4}$ for $DH$. For the latter use $Db-D_0\Delta_1^{-1}D_0^*Db$ with the purely tangential faces dropped in the second term. The order-zero kernel in HW acts on sources within one step of the wall. Local incidences and boundedly many images only change the constant. In particular the bound holds throughout the volume. The first fourth-power estimate is HW (1).

Group output bases by minimum coordinate distance $h$ to a side, $0\le h\le l/2$. Each layer lies in a bounded union of three-dimensional planes. On it the row and column absolute sums for $H$ are $O(J)$, and those for $DH$ are $O((1+h)^{-1})$, by dyadic shells starting at distance $h$ up to unit shifts. The associated third-norm bounds follow by Hölder on rows then summing by columns. They apply also to lists of incident links with a bounded displacement. This proves the first-norm bound for $w$ by summation and the bound on $B(Hb)$ by layer Hölder.

For relative co-closed $X$ the third norm on each such layer and its bounded shifts is at most $C\|DX\|_2$. Indeed telescope $|X|^3$ from a slice to the parallel-line average on its component array, as after RC (3). The cubed bound costs at most $C(l^{-1}\sum|X|^3+\|X\|_4^2\|\nabla X\|_2)$, including the slices of normal components. RC (3) and Hölder give the claim. Summing the layer bound proves (2). In particular $\|b\|_3\le C\tau^{1/4}$ and $\|b\|_1\le C l^2\tau^{1/4}$.

## 3. The common chart

Gauge the pins to the chosen $b$ by a fixed extension. This leaves both integrals unchanged with their transformed pins. For a member of $\mathcal G$ the transition from its witnessing boundary gauge has gradient of third norm $\le C\tau^{1/4}$ by the edge equation. The normalized boundary extension of RC (5) has fourth gradient norm $\le C J^{1/4}\tau^{1/4}$. Apply it to the witness. This provides small logs in the desired pins and an interior gauge equal to identity at the boundary relative to those pins. By PA §2 the field has co-closed logs of fourth norm $o(1)$ there. These arguments concern the image of a chart. They do not change variables using a selected frame of the sampled interior.

Use the affine slice $A=Hb+X$ with $X$ relative and co-closed, on $\|A\|_4\le\rho$ for sufficiently small fixed $\rho>0$. It covers the indicated event. By RC (6) and MT §1 the orbit integral on its image has Euclidean slice density equal to the constant prefactor of $G_\beta$ times $\exp(O(l^2))$. Indeed the first log trace vanishes by the cross-product color entries and the remaining log error is bounded by $C\|A\|_2^2\le Cl^2\rho^2$. The constant is the same for all pins. Orthogonality gives the quadratic action $q(b)+\|DX\|_2^2/2$, since faces of nonunit weight have zero relative curl. After factoring it out take $X$ Gaussian with this latter precision multiplied by $\beta$. The three colors are independent copies.

## 4. The cubic at large boundary energy

On this chart the difference of the Wilson cell energy from the quadratic one is
$$
        \sum_{p} W_p\, (DA)_p\cdot P_p(A)+O(\|A\|_4^4),             \tag{3}
$$
where $W_p$ is its cell fraction and $P_p$ is a bounded signed sum of cross products of the incident logs. This follows by multiplying the four oriented quaternion exponentials to second degree in the imaginary part. The squared real discrepancy starts in degree four. The $DHb$ part of (3) is bounded by $C(B(Hb)+B(X))$.

For every fixed coefficient $a>0$ needed below, at large $\beta$,
$$
                      E e^{a\beta B(X)}\le e^{C_a l^2}.              \tag{4}
$$
In standard Gaussian coordinates the positive quadratic form $\beta B(X)$ has operator norm $O(J\|b\|_3)=o(1)$ by (2), and trace $\le C\sum w_p\le C l^2$ by bounded link evaluation in RC (3). Diagonalize and use $-\log(1-x)\le2x$ at $0\le x\le1/2$.

For the $DX$ part split the dot product into three sums $L_i$ by its differentiated color $i$. **Given the other two colors** the coefficient of $DX_i$ is fixed. Its squared norm is at most $C\sum_{j\ne i}\|A_j\|_4^4$, by the cross product and bounded incidence. The covariance of $\sqrt\beta DX_i$ is the projection onto the curl range. Hence at either sign
$$
  E[1_{\|A\|_4\le\rho} e^{\pm a\beta L_i}]
  \le E\left[1_{\max_{j\ne i}\|A_j\|_4\le\rho}
               \exp\Big(C_a\beta\sum_{j\ne i}\|A_j\|_4^4\Big)\right]
  \le e^{C'_a\beta}.                                               \tag{5}
$$
Only the differentiated color's restriction was dropped in integrating it. The bound uses the remaining cutoffs, so no untruncated positive quartic moment is invoked. Hölder on the three factors and (4), the deterministic part of (2) and the quartic remainder now give the first inequality of (1).

For the lower restrict instead to $\|X\|_4\le\rho/2$, which fits by (2) and has Gaussian mass at least half since $E\|X\|_4^4\le Cl^4/\beta^2$ and $c$ was chosen small. The conditional mean of each $L_i$ vanishes by flipping $X_i$ alone. The conditional expectation of $\beta B(X)$ is at most twice the trace bound. Jensen on this restriction with (2)–(3) and the lower Jacobian estimate gives the second inequality of (1).

The restriction on the old fields must be accounted for in the exchange. Discarding its complement for free, or paying $C\beta$ on every microscopic cube, would not give the required estimate.
