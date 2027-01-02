# FINISH row 2236: the complete winding column on the two Wilson tori

Author: Claude Opus 5.5 (laptop subagent). Source revision of the record read:
`~/ym4d-lead/clone` at `33f1229d73a49567270001d1b00327d4ff3e7639`. Definitions and equation
numbers (1)-(18) are those of `library/cmte-exactblock-astra62.md` (below "CMTE").

Status: complete.

## 0. Summary

* **PROVED (exact form).** For any footprint $F$ of transverse cells, the complete time-winding
  coefficient is $C^F(m)=\log(1+S_F(hm))+m\,\Delta e_F(h(m-2)-1)$, (T1). Here $S_F$ is the excited
  heat trace of the positive transfer $T_F$ and $\Delta e_F\ge0$ is the relaxation of the free time
  end. All fine face sets, all bent tubes and all low modes with their multiplicities are inside.
  For one column, peeling identifies $T_Q$ with the open cube $\{0,\dots,h-1\}^3$ with free boundary.
* **PROVED (two periods).** $(q-1)\log(1+S_F(N))\le qC^F(m)-C^F(qm)\le q\log(1+S_F(N))+qm\Delta e_F$,
  (T2), by convexity of the open-end term. So the column part of (4) is never negative. It is at most
  $\tau/8$ only if $\log(1+S_Q(N))\le1/(2592m^3q^3)$, and it is at most $\tau/8$ if
  $\log(1+S_Q(N))+m\Delta e_Q\le(q-1)/(2592m^3q^4)$.
* **Not proved (first open step).** No gap of the needed size is proved at any width. The refresh gap
  $e^{-6\beta h^3}$ misses at every fixed $h$. A fixed-$h$ price needs a fine gap $\ge N^{-1+\epsilon}$
  (an exact drift identity and an ARGUED Harris route are given). With crude prefactors, even a gap
  of physical size certifies only $h\lesssim(N/\log N)^{1/4}$. At the endpoint the column is priced
  iff, up to the factor $q/(q-1)$ and the open-end term, the free-boundary physical cube has excited
  thermal sum $\le1/(2592n_0^3q^3)$ at time $n_0$; uniform (G)+(H) suffice.
* **PROVED (join).** The two-column join is exact, (J), for face and anti-diagonal neighbours (the
  only link-adjacent pairs). The remainder runs up to footprints equal to the whole transverse torus.
* **PROVED (coexistence check).** For $w_*$, every fixed-depth, fixed-footprint contribution tends to
  $0$ while $\Phi^*>\tau$. Column and join bounds therefore cannot by themselves give the torus bound.

## 1. Setting

**CITED (CMTE (2)–(4), (11), (14)).** Fix a depth $h\mid N$, a longitudinal axis (called time,
index $0$) and $m=D/h$ on a torus of period $D\in\{N,qN\}$. A *footprint* $F$ is a finite set of
transverse $h$-cells; $Q_F$ is the union of their base blocks. For a set $U$ of time layers,
$A_h(U\times F)$ is the set of fine faces assigned to the cells $U\times F$. Write

$$
 C^F(m)=\sum_{S\subseteq F\times\mathbb Z_m,\ \pi_0(S)=\mathbb Z_m} C_h(S),
$$

where $\pi_0$ is the projection to time layers. For one cell, $C^{\{a\}}(m)=C_h(m)$ of CMTE (14).

**CITED (CMTE (11)).** $\Omega_F$ is the product of Haar copies of SU(2) on the spatial links
touched by a spatial or temporal plaquette based in $Q_F$. $v_F(X)$ is the product of the spatial
plaquette weights based in $Q_F$. $B_F(X,Y)$ integrates the temporal links: it has $n_t=3|Q_F|$
factors $w$ and a vertex gauge average. $T_F=v_F^{1/2}B_Fv_F^{1/2}$ is positive semidefinite and
Hilbert–Schmidt, with a simple top eigenvalue $\lambda_0$ and a positive eigenfunction $\varphi_0$.
CMTE proves this for one column; the proof uses only gauge covariance of the selected edges, so it
holds for every $F$.

**PROVED (row normalization).** $\int B_F(X,Y)\,dY=z^{n_t}$ for every $X$. Each link variable
$Y_e$ occurs in exactly one factor $w(X_eH Y_e^{-1}H'^{-1})$. Haar invariance gives $z$ for that
factor at every fixed $H,H'$. The gauge average then has mass one.

**PROVED (peeling; interpretation only).** If a link lies in exactly one plaquette $p$ of a face set
$A$, then $Z(A)=z\,Z(A\setminus\{p\})$, by integrating that link first. For one column apply this
three times. (i) A spatial plaquette based at $x\in Q$ in the plane $(i,j)$ with $x_i=h-1$ owns the
link from $x+e_i$ in direction $j$. Every other plaquette through that link has a base outside $Q$.
(ii) A temporal plaquette based at $x$ in direction $i$ with $x_i=h-1$ owns the temporal link at
$x+e_i$. (iii) In an open run, a temporal plaquette based in the last slice owns its spatial link in
the slice after the run. After these removals the remaining faces are exactly the faces with all four
vertices in $Q\times I$. The column is therefore SU(2) lattice gauge theory on the **open cube**
$\{0,\dots,h-1\}^3$ (free boundary) times the time set, times a power of $z$ that is linear in the
time length. Such a factor cancels in every coefficient below. The cube complex is contractible, so
a flat connection on it is pure gauge: the single column has no transverse almost-flat modes. The
time holonomy is integrated exactly by the gauge projection in $B$.
Exact set check: `cmteg-windingcol-opus/combinatorics.py` confirms the peeled set for
$h=2,3,4$, periodic and open runs (output `combinatorics.out`).

## 2. The exact spectral form of the column coefficient

**PROVED (Lemma 1: masses as spectral sums).** Let $\lambda_0>\lambda_1\ge\lambda_2\ge\dots\ge0$ be
the eigenvalues of $T_F$ with orthonormal eigenfunctions $\varphi_i$. Then

$$
 e^{p_F(m)}:=Z(A_h(\mathbb Z_m\times F))=\operatorname{Tr}T_F^{hm}=\sum_i\lambda_i^{hm},
$$
$$
 e^{f_F(k)}:=Z(A_h(\text{run of }k\text{ layers}\times F))
   =z^{n_t}\langle v_F^{1/2},T_F^{hk-1}v_F^{1/2}\rangle
   =z^{n_t}\sum_i c_i\lambda_i^{hk-1},\qquad c_i=\langle v_F^{1/2},\varphi_i\rangle^2\ge0 .
$$

The cyclic product of $v_FB_F$ is the masked Wilson integrand after the temporal links are integrated
(CMTE (11)), and $\operatorname{Tr}(v_FB_F)^D=\operatorname{Tr}T_F^D$ by similarity. An open run
of $t=hk$ slices is $\int v(X_0)B(X_0,X_1)\cdots v(X_{t-1})B(X_{t-1},X_t)$. The last integral over
$X_t$ gives $z^{n_t}$ by the row normalization. The rest is
$\langle v^{1/2},T^{t-1}v^{1/2}\rangle$. Also $c_0>0$, since $\varphi_0>0$ and $v_F>0$.

Put $\rho_i=\lambda_i/\lambda_0$, $\gamma_i=c_i/c_0$ and

$$
 S_F(t)=\sum_{i\ge1}\rho_i^{\,t},\qquad
 e_F(s)=\log\Big(1+\sum_{i\ge1}\gamma_i\rho_i^{\,s}\Big),\qquad
 \Delta e_F(s)=e_F(s)-e_F(s+h).
$$

**PROVED (Theorem 1).** For $m\ge3$,

$$
 \boxed{\;C^F(m)=\log\big(1+S_F(hm)\big)+m\,\Delta e_F\big(h(m-2)-1\big)\;}
 \tag{T1}
$$

and both terms are nonnegative. In particular $0\le\log(1+S_Q(hm))\le C_h(m)$ for one column.

*Proof.* Let $G(U)=\log Z(A_h(U\times F))$ for $U\subseteq\mathbb Z_m$ and
$D(V)=\sum_{S:\pi_0(S)=V}C_h(S)$. By (2)–(3), $G(U)=\sum_{V\subseteq U}D(V)$. Runs of layers that
are separated by an empty layer have no common fine link (CMTE (14)), so $G$ is additive over them.
Möbius inversion then gives $D(V)=0$ unless $V$ is an arc or all of $\mathbb Z_m$. Translation by
one layer is a symmetry. CMTE's counting for (14) applies unchanged and gives
$C^F(m)=p_F(m)-m[f_F(m-1)-f_F(m-2)]$. Insert Lemma 1:
$p_F(m)=hm\log\lambda_0+\log(1+S_F(hm))$ and
$f_F(k)=\text{const}+(hk-1)\log\lambda_0+e_F(hk-1)$. The terms $hm\log\lambda_0$ cancel. All
$\rho_i\in[0,1]$ and $\gamma_i\ge0$, so $e_F$ is nonincreasing and $\Delta e_F\ge0$. ∎

The scalar factors $z^{n_t}$, and every factor $z$ removed by peeling, cancel exactly. Hence $C^F$
does not change if $w$ is multiplied by a constant. CMTE (15) is the special case that replaces
$\rho_1$ by the refresh bound $1-\eta_h$.

**CHECKED (author, floating-point guide only).** On the three-dimensional analogue with $h=2$
(after peeling: one plaquette angle, character basis), the value of $C(m)$ from partition functions
matches (T1) to 6–7 digits for $m=3,4,5$ at $\beta=2,8,32$. All computed $c_i\ge0$ up to
$10^{-28}$. Files `toy3d.py`, `toy3d_formula.py`, outputs `*.out`.

## 3. The two periods

**PROVED (Theorem 2).** Let $F$ have transverse span less than $m-1$, so its column reads the same
complex on both tori. Put $N=hm$. Then

$$
 \boxed{\;(q-1)\log\big(1+S_F(N)\big)\ \le\ qC^F(m)-C^F(qm)\ \le\
 q\log\big(1+S_F(N)\big)+qm\,\Delta e_F(N-2h-1).\;}
 \tag{T2}
$$

*Proof.* The operator $T_F$ is the same on both tori; only the time length changes. The function
$e_F(s)=\log\sum_{i\ge0}\gamma_i e^{s\log\rho_i}$ ($\gamma_0=1$) is a log-sum of exponentials of
affine functions with nonnegative weights, hence convex. So $\Delta e_F$ is nonincreasing, and
$\Delta e_F(qN-2h-1)\le\Delta e_F(N-2h-1)$. By (T1),

$$
 qC^F(m)-C^F(qm)=q\log(1+S_F(N))-\log(1+S_F(qN))
   +qm\,[\Delta e_F(N-2h-1)-\Delta e_F(qN-2h-1)].
$$

The bracket is in $[0,\Delta e_F(N-2h-1)]$, and $0\le S_F(qN)\le S_F(N)$. ∎

**PROVED (Corollary: one column, all four orientations).** With
$X_{\rm col}=4m^3q^3[qC_h(m)-C_h(qm)]$,

$$
 4m^3q^3(q-1)\log(1+S_Q(N))\ \le\ X_{\rm col}\ \le\
 4m^3q^4\big[\log(1+S_Q(N))+m\,\Delta e_Q(N-2h-1)\big].
 \tag{C}
$$

So the complete column part of (4) is **never negative**. The large torus cannot cancel it. Since
$\tau/8=(q-1)/648$:

* *Necessary* for $X_{\rm col}\le\tau/8$: $\log(1+S_Q(N))\le1/(2592\,m^3q^3)$.
* *Sufficient*: $\log(1+S_Q(N))+m\,\Delta e_Q(N-2h-1)\le(q-1)/(2592\,m^3q^4)$.

The two thresholds differ by the factor $q/(q-1)$ and the open-end term only. Since
$S_Q(N)\ge g_1\rho_1^N$ ($g_1$ the multiplicity of $\lambda_1$), the lower bound in (C) is a
Wilson contribution that defeats any column estimate smaller than
$4m^3q^3(q-1)\log(1+g_1\rho_1^{N})$.

**PROVED (sheet bookkeeping).** The straight extrusions $C_D\times\gamma$ whose carrier is a single
column have $c(\Sigma)=W_\beta\ge0$ and are inside $C_h$. Either keep them in the column and drop them
from $S_D$ in (8), which only removes nonnegative terms, so (8) still bounds the rest; or subtract
them, which lowers the left side of (C) by at most $4m^3q^4\sum_{\gamma\subset\text{col}}W_\beta(|\gamma|N)$,
a part of $q^4P_N$.

## 4. Dependence on the width h

Write $g_h=-\log\rho_1(h,\beta)$ for the fine-step gap of $T_Q$ and $\varepsilon_h=h\,g_h$ for the
gap per cell. Here $T_Q$ is the unpeeled operator of CMTE (11), with $3h^3$ spatial and $3h^3$
temporal plaquettes per slice.

**PROVED (crude a priori bounds).** (a) $\operatorname{Tr}T_Q=\int v(X)B(X,X)\,dX\le1$, because
$v,B\le1$. (b) $\lambda_0\ge\langle1,T_Q1\rangle\ge e^{-6\beta h^3}$, by Jensen under product Haar
measure. Each plaquette holonomy is then Haar distributed and $\mathbb E_{\rm Haar}[d]=1$.
(c) $\varphi_0\le\lambda_0^{-1}\int\varphi_0$ pointwise, since $T_Q\le1$ pointwise. Hence
$1\le(\int\varphi_0)^2/\lambda_0$, and $c_0\ge(\inf v)(\int\varphi_0)^2\ge e^{-6\beta h^3}\lambda_0\ge
e^{-12\beta h^3}$. Also $\sum_i c_i=\int v\le1$. Consequently

$$
 \log(1+S_Q(N))\le\rho_1^{N-1}e^{6\beta h^3},\qquad
 \Delta e_Q(N-2h-1)\le\rho_1^{N-2h-1}e^{12\beta h^3},
$$

and the sufficient condition holds whenever

$$
 g_h\,(N-2h-1)\ \ge\ 12\beta h^3+\log\frac{2592\,m^3q^4(1+m)}{q-1}.
 \tag{R}
$$

Conversely the necessary condition and $S_Q\ge\rho_1^N$ force $g_hN\ge\log(1296\,m^3q^3)$.

**CITED (CMTE (15) and the text after it).** The refresh minorization gives only
$1-\rho_1\ge\eta_h=e^{-6\beta h^3}$, and $N\eta_h\to0$ on the release witnesses at every fixed $h$.
So (R) is not met by any proved gap. This is the failure "on refinement" of the brief, now located:
the column needs a gap, not a refresh.

**Fixed $h$ ($h=L$ or $L^2$).** Here $m=N/h\to\infty$ and $12\beta_Kh^3=O(\log N)$. So (R) holds for
all late witnesses if $g_h(\beta_K)\ge N^{-1+\epsilon}$ for some $\epsilon>0$; equivalently
$g_h\ge e^{-c\beta_K}$ with $c<3\pi^2/11\approx2.69$. The necessary condition needs
$g_h\gtrsim 3\log N/N$. Thus at fixed width the column is priced if and only if the fine gap is not
much smaller than $(\log N)/N$ (up to the factor $h^3$ in (R)).
*ARGUED (not proved).* As $\beta\to\infty$ at fixed $h$ the gap should tend to a positive harmonic
value $\omega(h)$. The open-cube complex is contractible, so the Hessian of the Wilson action is
nondegenerate transverse to gauge orbits. The 3D $h=2$ toy (guide only) gives $g\to3.51$ for
$\beta=8,\dots,64$ (`toy3d.out`).

**PROVED (an exact drift identity for a fixed-$h$ proof).** Let
$P(X,dY)=T(X,Y)\varphi_0(Y)/(\lambda_0\varphi_0(X))\,dY$. This is CMTE's kernel, since
$r\propto v^{1/2}\varphi_0$. It is reversible for $\varphi_0^2dX$ with spectrum $\{\rho_i\}$. For
$V=v^{-1/2}/\varphi_0\propto1/r$,

$$
 PV=\kappa\,v\,V,\qquad \kappa=z^{n_t}/\lambda_0\ge1 .
$$

The proof is one line from the row normalization. Thus $PV\le V/2$ off the set
$\mathcal C=\{\beta\sum_pd_p\le\log2\kappa\}$.
*ARGUED (route, not carried out).* Harris's theorem would need (i) $\log\kappa=O(h^3\log\beta)$
from a trial state, (ii) near-flat implies near-pure-gauge on the open cube with link distance
$\le c\,h\sqrt{\max_pd_p}$ in an axial gauge, and (iii) a minorization on $\mathcal C$. Step (iii)
loses $\exp(-c\,h^4\sqrt{\beta\log\kappa})$ through the Lipschitz ratio of $B$, and a reversible-chain
theorem turns this into an $L^2$ gap. That would give
$g_h\ge\exp(-c'h^4\sqrt{\beta\log\beta})=N^{-o(1)}$. Hence (R) would hold for
$h\le c''(\log N/\log\log N)^{1/8}$. Every single-block argument of this kind loses
$e^{-c\,{\rm poly}(h)}$, so it cannot reach large $h$.

**Growing $h$.** Assume even the physically expected gap $g_h\ge c/h$, a per-cell gap $c$. Then (R)
needs $c(N-2h-1)/h\ge12\beta h^3+O(\log N)$, i.e. $h^4\lesssim cN/(12\beta_K)\approx
cN/(4.46\log N)$. So criterion (R), with its crude prefactors, can certify the column at most up to
$h\approx N^{1/4}$, about a quarter of the blocking steps. This is a limit of the method, not a
failure of the column. Beyond that the prefactors
$e^{6\beta h^3},e^{12\beta h^3}$ must be replaced by bounds that are uniform in the cutoff.

**The physical endpoint $h=L^K$, $m=n_0$.** *PROVED (sufficient condition).* Suppose that for
some fixed $m_1\le n_0-2$, uniformly along the witnesses,

$$
 \text{(G)}\ \ \varepsilon_{L^K}\ge\varepsilon_*>0,\qquad
 \text{(H)}\ \ S_Q(L^Km_1)\le\Sigma_*,\quad E_Q(L^Km_1-1)\le\Gamma_*,
 \qquad E_Q(s):=\sum_{i\ge1}\gamma_i\rho_i^{\,s}.
$$

Then $\Sigma_i\rho_i^{a+b}\le\rho_1^b\Sigma_i\rho_i^a$ gives
$C_h(n_0)\le(\Sigma_*+n_0\Gamma_*)e^{-\varepsilon_*(n_0-2-m_1)}$, so
$X_{\rm col}\le4n_0^3q^4(\Sigma_*+n_0\Gamma_*)e^{-\varepsilon_*(n_0-2-m_1)}$, which is at most
$\tau/8$ once $n_0$ is large for the given $q$. (Here $\Delta e_Q(s)\le e_Q(s)\le E_Q(s)$ and
$E_Q(h(n_0-2)-1)\le\rho_1^{h(n_0-2-m_1)}E_Q(hm_1-1)$ are used.)
*PROVED (necessary condition).* By (C), the single column alone exceeds $\tau/8$ unless
$\log(1+S_Q(n_0L^K))\le1/(2592n_0^3q^3)$. With $S_Q\ge g_1e^{-n_0\varepsilon}$ and
$\log(1+x)\ge x/2$ on $[0,1]$, this forces
$\varepsilon\ge\log(1296\,g_1n_0^3q^3)/n_0$. Values for $g_1=1$ (`thresholds.out`):

| $q$ | $n_0=8$ | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|
| 256 | 3.755 | 2.008 | 1.069 | 0.567 | 0.300 |
| 1024 | 4.275 | 2.267 | 1.199 | 0.632 | 0.332 |

(per-cell gap of the free-boundary physical cube that is necessary; the threshold for
$\log(1+S)$ itself is $4.5\cdot10^{-14}$ at $q=256$, $n_0=8$.)

*ARGUED (meaning).* $S_Q(n_0L^K)$ is the excited thermal sum, at Euclidean time $n_0$, of the
free-boundary cube of physical side one, and $\Delta e_Q$ is the relaxation of its free time
boundary. (G) is a uniform finite-volume spectral gap of that box in the continuum limit. (H) is
ultraviolet finiteness of its thermal sum and boundary state at a fixed physical time; two-sided
UV-stability bounds for log masses on this box would give the first half of (H). Neither is proved
here. I did not search the record for them beyond the files cited. Whether the unit cell is at small
renormalized coupling depends on the calibration level `fixedPhysicalLevel g₀`
(`lean/gapchain/GapChain/Stage0.lean:304`); I did not check what that level is.

## 5. The first transverse join

No column price is proved (Section 4), so the join below is exact but its price is conditional in the
same way.

**PROVED (which cells can share a link).** The faces assigned to cells $A$ and $B$ share a fine link
only if $B-A\in\{0,\pm e_\mu,\ e_\mu-e_\nu\ (\mu\ne\nu)\}$, and each of these 20 nonzero differences
occurs. A face based at $x$ in the plane $(\mu,\nu)$ has the links $(x,\mu),(x,\nu),(x+e_\mu,\nu),
(x+e_\nu,\mu)$, so a link $(s,\kappa)$ of it has $s=x+\epsilon e_\alpha$ with $\epsilon\in\{0,1\}$,
$\alpha\ne\kappa$. Then ${\rm cell}(s)-{\rm cell}(x)\in\{0,e_\alpha\}$. If $(s,\kappa)$ is also in a
face based at $y$, then ${\rm cell}(y)-{\rm cell}(x)\in\{0,e_\alpha,-e_{\alpha'},e_\alpha-e_{\alpha'}\}$.
For the converse with $e_\mu-e_\nu$, take a third direction $\kappa$, $x$ at the top of $A$ in
direction $\mu$ and $y=x+e_\mu-e_\nu$; the faces $(x;\mu,\kappa)$ and $(y;\nu,\kappa)$ share
$(x+e_\mu,\kappa)$. Exact enumeration for $h=2,3$ gives the same 20 differences
(`combinatorics.out`). Since $c(A)=0$ for a link-disconnected face set, $C_h(S)\ne0$ only for $S$
connected in this adjacency. Its transverse shadow joins two columns iff their offset is $\pm e_i$
(face pair) or $\pm(e_i-e_j)$ (anti-diagonal pair). For any other two columns the joint log mass is
additive and the join vanishes.

**PROVED (the join).** For a pair $F=\{a,b\}$ of either kind put

$$
 J(m)=C^{\{a,b\}}(m)-C^{\{a\}}(m)-C^{\{b\}}(m)
 =\sum_{\substack{S\subseteq(\{a,b\})\times\mathbb Z_m,\ \pi_0(S)=\mathbb Z_m\\ S\text{ meets both columns}}}C_h(S).
$$

This is the cyclic coefficient with both columns active at each occupied time, minus both one-column
coefficients. Theorem 2, applied to $\{a,b\}$, $\{a\}$ and $\{b\}$, gives

$$
 (q-1)L_{ab}-2q\big(L_Q+m\Delta e_Q\big)\ \le\ qJ(m)-J(qm)\ \le\
 q\big(L_{ab}+m\Delta e_{ab}\big)-2(q-1)L_Q,
 \tag{J}
$$

with $L_F=\log(1+S_F(N))$ and all $\Delta e$ at $N-2h-1$. Per orientation there are $3m^3$ face
pairs and $3m^3$ anti-diagonal pairs on the small torus, and $q^3$ times as many upstairs. Axis
permutations preserve the base-point convention, so the pair contribution to (4) is

$$
 12m^3q^3\big[(qJ_{\rm f}(m)-J_{\rm f}(qm))+(qJ_{\rm a}(m)-J_{\rm a}(qm))\big].
$$

For the face pair, peeling leaves the open box $2h\times h\times h$. For the anti-diagonal pair the
union is not a box, but Theorems 1–2 do not use the shape.

*Carriers in $J$ (exact).* Every time-winding carrier inside the two columns that meets both:
straight extrusions of transverse cycles using faces of both cells (remove these from (8) or here,
not both); bent tubes that cross between the columns; carriers whose layer coverage is shared, joined
through the time-diagonal adjacency $e_0-e_i$; one-column windings with excursions into the
neighbour; and every exterior-interaction (mixed) carrier of these faces.
*ARGUED (size).* If $S_{ab}\gg S_Q$, as a larger box with a smaller gap suggests, (J) makes the pair
contribution positive and at least about $12m^3q^3(q-1)L_{ab}$. The pair join is then **larger**
than the single column, not a small correction.

**What remains on the physical tori (PROVED as a list; no price).** After the exact local lift,
(8), single columns and pairs, the remainder of (18) contains: (i) time-winding carriers of each
orientation whose connected transverse footprint has at least three cells, up to the **entire**
transverse torus ($n_0^3$ cells downstairs, $(qn_0)^3$ upstairs); (ii) among these, footprints with
holes or with transverse winding, where nontrivial almost-flat holonomies first appear; (iii)
carriers winding in two or more directions, which must be counted once; (iv) far-rooted carriers
that wind in no direction; (v) all their exterior interactions. Theorem 2 prices any **fixed**
footprint shape by its own $S_F$. It does not apply to the full transverse torus, whose operator
differs between the two periods. At the endpoint the footprint sizes run up to $n_0^3$, so the
Möbius-connected parts $\widehat J_F=\sum_{F'\subseteq F}(-1)^{|F|-|F'|}C^{F'}$ must decay in $|F|$
for the sum to close. That decay is a clustering statement at the physical scale.

## 6. The coexistence weight against the inference to the full torus

**PROVED (Theorem 4).** Let $w_*(d)=e^{-b_*d}+e^{t_*}e^{-Hb_*d}$ be the fixed weight of CMTE
lines 235–251, with $\Phi_q^*(N)\ge(q-1)\log(72/71)>\tau$ for all even $N\ge8$, $q\ge256$ (CMTE (17),
CITED). Fix $h$ and a finite list of footprint shapes. Then the total contribution to $\Phi^*$ of
their Möbius-connected time-winding coefficients, over all translates, all four orientations and both
tori, tends to $0$ as $N\to\infty$ with $h\mid N$.

*Proof.* $w_*$ is a positive class function with nonnegative character coefficients (each term is the
exponential of a nonnegative multiple of $\chi_1$, up to a positive constant). So Lemma 1 and Theorems
1–2 hold, $T_F$ has a strictly positive continuous kernel, $\lambda_0$ is simple, and $T_F$ is compact
and positive semidefinite. Hence $\rho_1(F)<1$. Its spectral data do not depend on $N$. $T_F$ is trace
class (Mercer), so $S_F(1)<\infty$, and $\sum_{i\ge1}\gamma_i\le\int v/c_0<\infty$. Then
$C^F(m)\le\rho_1^{N-2h-1}(1+m)K_F$ with $K_F$ independent of $N$, and the same holds at $qm$. Each
$\widehat J_F$ is a finite signed sum of such terms. There are $O(m^3)$ translates. The product decays
exponentially in $N=hm$. ∎

*Consequence.* A bound on the complete column, and on any fixed list of joins, at a fixed depth is
compatible with a full pressure defect above $\tau$. No inference from such bounds to the torus is
valid. It must use a property that $w_*$ lacks. I make no such inference.
*ARGUED (endpoint geometry).* At $h=N/n_0$ the free boundary of a large box should select one phase
of $w_*$, and both phases are massive, so the $w_*$ column is expected to pass even there. The $w_*$
defect then sits in footprints that wrap the transverse torus, where periodicity keeps both phases
(compare the excited sum $S\ge1/71$ in CMTE (17)). Not proved.

## 7. Relation to the effective-action class

**CITED (`library/gap-effkp-check-opus.md` §9, lines 109–124).** Entry into that class needs
per-carrier full-group sup norms below $\epsilon e^{-\kappa}$, about $10^{-137}$ at the weakest example,
and a fundamental Wilson head with $|\beta_p|\le0.816$.
**ARGUED.** Theorems 1–4 concern integrated scalars. They give no field-dependent activity and no
head. The natural size of $C_h(n_0)$ is $e^{-n_0\varepsilon}$ for a whole column, not a per-cell
activity. Nothing here supports a claim of entry. (CMTE's Haar-output kernel shows integrated
scalars can carry the whole defect.)

## 8. Verification

* Exact set computations (Python, `cmteg-windingcol-opus/combinatorics.py`): cell link-adjacency for
  $h=2,3$; peeling for $h=2,3,4$, periodic and open. Output `combinatorics.out`. These corroborate
  written proofs; no proof step rests on them.
* Floating-point guides: `toy3d.py`, `toy3d_formula.py` (identity (T1) and gap on the 3D $h=2$
  toy), `thresholds.py` (the table in Section 4). Guides only.
* Lean: not run. No step uses an exact finite computation; the threshold table is illustrative and
  the theorems are symbolic in $q,n_0,h$.
* Not checked independently: everything here is the author's single derivation. The cited inputs
  (CMTE (11), (14), (17), the coexistence input) were read but not re-derived.

RESULT: PROVED the exact spectral form (T1) of the complete winding-column coefficient for any
footprint (for one column: the free-boundary open cube), and the two-period bracket (T2):
$4m^3q^3(q-1)\log(1+S_Q(N))\le$ column defect $\le4m^3q^4[\log(1+S_Q(N))+m\Delta e_Q]$. The column
defect is never negative, so it fits $\tau/8$ essentially iff $\log(1+S_Q(N))\le1/(2592m^3q^3)$.
PROVED the exact two-column join (face and anti-diagonal pairs only) and listed the remainder up to
the whole transverse torus. PROVED that for the coexistence weight all fixed-depth, fixed-footprint
terms vanish while $\Phi^*>\tau$, so no inference to the torus from them. FAILED: no proved gap meets
the requirement at any $h$; the refresh gap misses at every fixed $h$, and crude prefactors stop any
gap-based certificate at $h\approx N^{1/4}$. First unproved step: at fixed $h$, a fine gap
$1-\rho_1(h,\beta_K)\ge N^{-1+\epsilon}$; at the physical endpoint, the uniform free-boundary unit-cube
bound $\log(1+S_Q(n_0L^K))+n_0\Delta e_Q\le(q-1)/(2592n_0^3q^4)$ (e.g. via (G)+(H)). Beyond that, the
remainder needs decay of the Möbius-connected footprint terms up to the full transverse torus.
