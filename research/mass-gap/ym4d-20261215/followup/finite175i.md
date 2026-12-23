# FT175i. Explicit finite sides and a stronger rate ceiling

23 December 2026 UTC. OpenAI Codex. Working argument on [LC175i](local175i.md), [SW175i](split175i.md), [RE175i](reach175i.md) and their imports. Independent checks needed. This note changes the walk powers. Its claims supersede RE §1 on the common domain.

## 1. Result

Fix $0<\sigma<1/56$ and $p=1/2+\sigma$. On ordinary isotropic Wilson SU(2) tori with $\beta$ sufficiently large, **all even sides at least $64J$** and dyadic
$$
                         1/\epsilon=\sqrt\beta\le J\le C_*\beta^p,
$$
the estimates PE173i (1), DM173i (1), NL173i (1) and JT173i (1) hold under their corresponding split and lag conditions. Here $C_*$ is any fixed positive constant. In particular for $J$ the dyadic floor of $\beta^p$ the two lower bounds RE (3) apply directly and
$$
 \boxed{\quad \gamma_\beta\le C_\sigma\beta^{-1/2-\sigma},\qquad
             (3-\delta_\beta)/C_\beta\le C_\sigma\beta^{-1/2-\sigma}.\quad}     \tag{1}
$$
The conventions are those of RE §1. Positive physical lower rate requires $\liminf\log m_\beta/\log\beta\ge29/56$. We obtain no endpoint estimate at $\sigma=1/56$.

At $m\to\infty$, $m=O(\beta^p)$, the time-system exclusion [PH174i (2)](phase174i.md) holds even for **simultaneous** refinement on even tori with $s/m,n/m\to\infty$. With the thermodynamic limit of even cubes first, the sharper identification [GL175i (1)–(7)](law175i.md) and [FS175i](sector175i.md) holds. We do not deduce that identification in the simultaneous order.

## 2. Parameters and short rectangles

Choose a fixed $14<A<\min(15,1/(4\sigma))$ and set
$$
     K=\lfloor\epsilon^{-1/A}\rfloor,\quad L=K^2,\quad
     \lambda=2A\sigma<1/2,\qquad J\le C K^{A+\lambda}.
$$
Use the two lengths of SW §1. In this proof $\log(2K)$ is denoted by $\ell$. We show that the counterpart of SW (2) costs at most
$$
                  C\left(K^{-1}\ell^2+d_r K^{-1/2}\sqrt\ell\right)
                              =o(d_r^2),                                 \tag{2}
$$
since $d_r\ge c K^{-\lambda}$. We spell out the changes needed for the larger $K$. Simply substituting in the old contact and gradient errors fails.

First LC (1) holds through $C K^2$ also at this $K$. In **LC only** use $M_0=\lceil K^{28/5}\rceil$, $H_0=\lceil K^{61/20}\rceil$. The walk tail is exponentially small in a power since $2(61/20)>28/5$. LC §2 gives the powers $3(61/20)/4-28/5<-3$ and $-A+4(61/20)-28/5<-3$. In LC (5) keep the two errors in $D_eY$ separate as in its proof. Only boundedly many incident faces give the insertion error and the differentiated routes cost $C\epsilon H_0 R^2$. Thus the last coefficient of $u^2$ in the closing estimate is at most
$$
       C\epsilon\sqrt{M_0} R^2(H_0^2+H_0R^2).
$$
The two powers before subtracting $A$ are $2.8+4+6.1=12.9$ and $2.8+8+3.05=13.85$. The coefficient of $u^3$ costs at most the first of these powers times $C\epsilon$. The final route and tiling errors also vanish. This proves the short-rectangle substitution.

Write $M_{\rm fr}(a)$ for the fourth norm of the difference of neighboring frame columns at mesh $a$, with the actual straight comparison. Above $K^2$ use [FH173i (4)](four173i.md), giving $C\epsilon a^{3/4}\sqrt{\log(2a)}$ by the corner recurrence of JM §2. From a dyadic mesh comparable to $K^2$ downward use the improved rectangle estimate in each cell. A halving costs half the old difference plus $C\epsilon\sqrt a$ by coupling corners. Therefore
$$
 M_{\rm fr}(a)\le C\epsilon\left(\sqrt a+a K^{-1/2}\sqrt\ell\right)
                                      \quad(1\le a\le K^2).                 \tag{3}
$$
The second term retains the entire coarser contribution. The unit difference costs $O_4(\epsilon)$ and the bound in (3) also holds for straight comparisons of arbitrary lengths $a\le C K$ starting within a cell. To see this, couple to corners through the next larger dyadic mesh, sum the changes over the finer meshes and compare the bounded number of neighboring coarse corners. The same argument works on the short fixed-fraction slabs of JM with fraction-dependent constants. For the comparison to one common coordinate column on a block of side $H=K^3$, the crude full-scale fourth norm still suffices.
$$
       \eta=C(\epsilon J^{3/4}\sqrt{\log(2J)}+\epsilon H^2)\le C K^{-3.1}
$$
because $-A/4+3\lambda/4<-3.125$. The logarithm here is absorbed with strict slack.

## 3. Contacts and filters

Use $M=K^4$ and $H=K^3$ in SW §2. The walk cannot be confined by its maximum possible displacement. In a common frame of radius a sufficiently large fixed multiple of $H$, extend the face array by zero. All starting stencil positions for a block and collars are in a smaller concentric box with margin at least $H$. At every time through $M$ the discarded walk mass past the margin is $O(\exp(-cK^2))$. This remains negligible after all polynomial counts. If multiple walks are convolved, allow the corresponding fixed multiple of the time in this estimate. In comparing moments, truncate the pre-averaged *other* slots to the smaller box first using these tails. Choose the initial margin large enough for this extra truncation. Uniform moments of the individual faces bound the discarded terms. For the infinite free comparison use the same tails without requiring any torus embedding of distant points.

Improve the error in [DS174i (4)](stencils174i.md) before multiplying by the coefficient sums. For the variable index let $C$ be its moment with the remaining fixed face slots and $P_0$ the contracted expression subtracted in DS (3). By the first-order identities immediately below that formula,
$$
      d(C-P_0)=O(\epsilon H^2),\qquad d^*(C-P_0)=O(\epsilon H^2)
$$
in the common box with unit margins. Indeed $dP_0=0$ and $d^*P_0$ is the contact term. Apply $I-Q^M=G(dd^*+d^*d)$ as in LC (3). Put **one difference** on the walk, so the accumulated error is $C\sqrt M\epsilon H^2$, with the negligible exterior error above. There the moments and projection entries are bounded independently of position. Multiplying by all four coefficient sums gives
$$
                  C K^4\sqrt M\epsilon H^2=O(K^{12-A})=O(K^{-2}).
$$
The last averaged slot costs $O_4(K^{-1})$ as in SW §2 using LC at side $K$. Moving differences to separate walk fractions is legitimate on the zero-extended scalar lists. Thus the pair and fourth errors and (3) of SW hold unchanged. This use of two derivatives in different places is necessary. The undifferentiated telescoping error would be $O(K^{14-A})$.

## 4. Gradient, block and determinant

Repeat SW §§3–4. The following checks give (2).

* For the local shift replacement on $c^0$ use the **whole path** of each summand in the walk expansion of JM §3. Each transported path of at most $C L$ steps differs from the comparison route between its endpoints by $O_8(\epsilon L^2)$, by sorting the whole path with at most $C L^2$ elementary swaps and cancelling opposite steps. This estimate uses no dyadic run restriction. Pair with $\|c^0\|_8\le C\epsilon^{-1/2}$ and sum the $O(L)$ coefficient weight in $d G_{3,L}d^*$. The total fourth-norm error is $O(\epsilon^{1/2}L^3)=O(K^{-1})$. Changing to block routes on the retained probability average costs $O(\epsilon^{1/2}H^2)=O(K^{-1})$ as well. Changing shifts on the elementary curl of $c^0$ costs $O(\epsilon^{1/2}L^2)$ before the $O(L)$ factor, still sufficient.
* Where a bounded column discrepancy multiplies one or two raw scaled faces, use $\eta^{0.98}$ instead of $\eta^{1/2}$ in the substitution. Indeed interpolation between its fourth and supremum norms bounds the $4/0.98$ norm by $C\eta^{0.98}$. The remaining Hölder exponent for a fourth norm is 200, and the face factors have all fixed moments. Expand filters before this estimate. Both $L\eta^{0.98}$ and $K^2\eta^{0.98}$ are $O(K^{-1})$. The same replacement works for bounded transport errors against faces. We do **not** assume arbitrarily high uniform moments of $c^0$. In the comparison to the common column the curl has already been taken, leaving raw faces, while the leftover walk on $c^0$ stays intact.
* By (3), in the interval summation of SW (4) at length $K$ the maximal prefix norm is at most $C\sqrt{K\ell}+C K\epsilon^{1/2}L^2$. Hence the averaged gradient costs $O_4(K^{-1/2}\sqrt\ell)$. Its square, mask term and split products of SW (5) give (2), including the collar cost $O((L/r+L/H)\sqrt\ell)$. Partial blocks still have the volume bound of SW, with $K^4 H^{-4}=K^{-8}$. The same free integral and scalar-face cutoff apply.
* With $R_0=\sqrt{J\log(2J)}\le C K^{A/2+0.3}$, the largest nonlocal bound $C\epsilon K^4(K+R_0)$ in SW §4 is $O(K^{-1})$. The layers cost $O(K^6/r)$, and all the other incident errors in that section are bounded by (2). This proves the second derivative estimate, with no conditioning on pins.
* For the higher derivatives retain the sharper absolute sum $O(K)$ of $U_K$ from DS §2 in [FH (7)](four173i.md). Differentiating the capped faces gives row and column sums $O(K)$ before $\theta$. Differentiating routes or the frame instead gives row norm $O(\epsilon K^2(K+R_0))$ including the cap. Thus $\|F\|_{\rm HS}\le C K^{1.5}$ and $\|F\|_{\rm op}\le C(\theta K+ K^{0.5-A+2+A/2+0.3})\le C K^{-4.2}$. Keep the old $O(\epsilon K^4)$ before scaling for the derivative in active parallel columns. The Schur product has trace norm at most $C K^{1-A+4+A/2+0.3}\le C K^{-1.7}$. Remove it first as in RE §2, then the cubic log cost is $O(K^{-4.2+3})$. The first trace correction costs at most $C K^{0.5-A+3+1.5}$, and the second is $O(\theta\epsilon K^6)$. The direct action derivatives in FH §5 remain bounded. Hence the finite change, fourth derivative and score bounds of RE §2 hold.

## 5. Observations and limits

Now $\epsilon\le C J^{-28/29}$. In LM173i §2 use averaging length $\lfloor J^{1/12}\rfloor$, since $3/2+2/12$, $1+2/12$ and $2-1/12$ are all below $56/29$. All higher derivative and insertion errors of RE §2 still vanish. This proves the required input for the actual-torus spectral secant and likelihood arguments of RE §3, hence the finite bounds and (1). Every local comparison fits on these tori. The radius $H_0$ of the extra LC calculation and the block and walk collars are $o(1/\epsilon)$, and the original physical frame margins are unchanged.

For [JT173i (1)–(2)](joint173i.md) use the same two-sided score at lag $J$ and unchanged initial derivative. In simultaneous refinement every fixed integer $R$ gives a dyadic floor of $Rm$ within the range for a suitable fixed $C_*$. The leading mask energy and LM one-step constants are uniform, with the $C_*$-dependent errors vanishing for each fixed $R$ before increasing it. For shorter scales the frozen estimates of JT apply. Its countable time construction and PH §§2–4 with the distant multiplier therefore give the claimed time-component result.

For volume first the proof of RE §4 uses this new (2) in MX. Even the enlarged mixed trace insertion costs at most $C\epsilon^2 L^2(m\log(2m)+K^4)=o(1)$ in the corrected range. In AV, $0.51+5/6-28/29<0.38$. In SP use $0.08$ for the relative error in (5) and $0.07$ for the final spatial modulus, since $28/29-0.88>0.08$ and $28/29-0.89>0.07$. The finite-moment requirements of the spatial continuity proof can be increased. UC and GL then apply unchanged. This last step still uses volume-first rectangle estimates on the **large** paths and the corresponding diagonal positivity. LC on short rectangles alone does not give either input.
