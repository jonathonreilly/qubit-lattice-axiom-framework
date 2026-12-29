# CT260. Endpoint cancellation through cubic order

29 December 2026 UTC. Use [FV260 (2)](fluctuation260.md)'s ordinary isotropic Wilson SU(2) fields, $V=s^3$, $b\ge2$, $a=1+b$. Add the other wiring at strength $w\ge0$ **without reducing the original strength**. This changes the interpolation, retaining its original endpoints and Perron cancellation. [Checks](triangle260.py).

For $A=P,Q$ let $U_A$ be the sum of the $9V$ correct half traces on the three changed terminal layers in geometry $A$. Write $\bar A$ for the other geometry. Define
$$
 Z_A(w)=\int\exp[-b S_A+wU_{\bar A}],\quad
 G_A(w)=\log[Z_A(w)/Z_A(0)] .
$$
Here $S_A$ includes all faces. At $w=b$ the two integrands agree, so $\log p_h=G_P(b)-G_Q(b)$. There are absolute $c,C>0$ such that for $0\le w\le c$,
$$
 \left|G_A(w)-\frac{9V}8 w^2-\frac{3V}{16}w^3\right|
       \le C\left[Vw^4+\frac{V+\log a}{b}w^3\right].               \tag{1}
$$
In particular at logarithmic running, $s=6h$ and $h/m$ fixed up to rounding, the signed contribution through $w=o((b/V)^{1/3})$ is $o(1)$. Choosing $w=\epsilon(b/V)^{1/3}$ for fixed $\epsilon>0$ costs at most $C'\epsilon^3+o(1)$. The range estimate charged order $Vw$.

## 1. A common orbit before averaging the base field

Freeze any base field. Average over the $3V$ independent Haar rotations of FV260 using the correct geometry, transforming both incoming and outgoing links. For each spatial edge $e=u\to v$ and incoming row $i$ denote the lower spatial link transported by its two true time links by $L_i=T_u^{-1} L_e T_v$, and its correct first-row partner by $X_i$. Suppress $e$ in both. The wrong terms on this edge are
$$
 W_{ij}=H_i\cdot J_j,\qquad
 H_i=k_{i,u}L_i k_{i,v}^{-1},\quad J_i=k_{i,u}X_i k_{i,v}^{-1}
$$
for a directed three-cycle of pairs. Put $c_{i,e}=L_i\cdot X_i$. For each row $E_k H_i J_i^\top=(c_{i,e}/4)I_4$ by invariance under simultaneous left and right multiplication in quaternion coordinates. A matrix commuting with both acts by a real scalar, fixed here by the trace.

Each wrong term is centered with second moment $1/4$ by uniformity on the sphere. Distinct terms are orthogonal by the central flips in FV260. In a third moment each vertex variable must occur evenly by those flips. The three spatial edges must coincide. Otherwise there is a spatial endpoint of degree one among them, since the simple spatial graph has no triangle and has no parallel edges. On the same edge all three pairs must occur once by parity. Their product has mean $\prod_i c_{i,e}/16$ by contraction of three independent second-moment matrices. Hence
$$
 \log E_k e^{w U_{\bar A}}
     =\frac{9V}8 w^2+\frac{w^3}{16}\sum_e\prod_i c_{i,e}+O(Vw^4).    \tag{2}
$$

For uniformity join two wrong terms sharing a rotation. The degree is at most $D=44$. On any induced set $B$ write $L_B=E_k\prod_{i\in B}(1+g_i)$ with $g_i=e^{w W_i}-1$, indexing individual terms. For complex $|w|$ small, $|g_i|\le2|w|$. At $i\in B$, expansion by the selected connected component containing $i$ gives
$$
 L_B=L_{B\setminus\{i\}}+
 \sum_{C\subseteq B:\ i\in C,\ C\ \mathrm{connected}}
      (E_k\prod_{j\in C}g_j)L_{B\setminus N[C]} ,
$$
using independence for disjoint rotation sets and closed neighborhood $N[C]$. There are at most $D^{2(l-1)}$ connected choices of size $l$ by traversing a spanning tree from $i$ and back. Induct from $L_\varnothing=1$ that $|L_B/L_{B\setminus\{i\}}-1|\le1/2$. Indeed delete at most $(D+1)l$ more vertices in the denominator, paying at most two each by induction. The resulting geometric majorant $\sum_{l\ge1}D^{2(l-1)}(2|w|)^l2^{(D+1)l}$ is at most $1/2$ on an absolute disk. Summing the analytic logs of the ratios gives $|\log L_B|\le C|B|$ there. Cauchy on a smaller disk proves (2)'s remainder.

## 2. Restoring the Wilson law

At $w=0$ the gauge average in (2) leaves the ordinary integral unchanged when averaged over its base. The cubic deficit obeys
$$
 0\le 3V-\sum_e\prod_i c_{i,e}
       \le D_A:=\sum_{e,i}(1-c_{i,e}),\qquad
 E_{A,0}D_A\le C(V+\log a)/b .
$$
Indeed multiplying by $e^{bD_A/2}$ weakens just three time steps to half temporal strength, keeping the magnetic factors. Each modified step divided by the original Perron root costs at most $e^{CV}$ in operator norm by [PW260 §1](power260.md)'s one-link integration and cap lower bound. Each of the two cycles retains an ordinary step with trace norm at most $e^{CV}a^{9/2}$ there. Other ordinary factors are contractions. The original normalized traces are at least one. Jensen applied to this exponential moment proves the last estimate. For (1) exponentiate (2), bound the deficit below by zero for the upper bound, and use Jensen on the negative deficit for the lower bound. No expansion of an unnormalized extensive error has been made.

**Decision.** The independent gauge quadratic contribution cancels. The first possible response contains one **common** spatial edge of all three cuts. Bound the signed continuation from $\epsilon(b/V)^{1/3}$ to $b$ on the [SW259 (4)](sweep259.md) mesh at [UV235](outside235.md) running. The disk above does not reach that interval in full. Independent product copies multiply the log and both errors by their number. Reusing one orbit would change the moments. The [DS260](supplemental260.md) sign obstruction concerns the original path, and the single slow-bit endpoint control of SW259 still requires the sweep. Same-family working argument only. No order-one estimate on the full interval or physical conclusion.
