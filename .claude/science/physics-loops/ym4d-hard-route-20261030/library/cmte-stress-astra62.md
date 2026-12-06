# A scalar and a diagonal stress insertion in the same Wilson word

Row 2201 as assigned in the brief, pinned revision `8cb2f025c03c98659c8392d2ddb54bb22f522b58`. Paths beginning with `lean/`, `library/` or `ym4d-cmte-stress/` below are relative to the repository directory `.claude/science/physics-loops/ym4d-hard-route-20261030/`.

**PROVED at finite mesh.** The scalar and the diagonal anisotropy share a centre-blind Wilson word. Reflection reverses its layer order and preserves the local tensor difference, including its two time–space plaquettes. **ARGUED, open in the continuum.** The finite theory gives a nonnegative reflected norm. Its survival after Ward normalization on the calibrated scalar states requires the two-sided bound below.

## Finite Wilson word

**PROVED (definitions and support).** Take the periodic cube $(a\mathbb Z/Na\mathbb Z)^4$, spacing $a>0$, direction 4 as time, and one fundamental $SU(2)$ matrix $U_\mu(x)$ per positive bond. Put $e_\mu=a\hat\mu$, $U_{-\mu}(x)=U_\mu(x-e_\mu)^{-1}$, and use ordered transport from left to right along a path. For $\mu<\nu$ set

$$
 P_{\mu\nu}(y)=U_\mu(y)U_\nu(y+e_\mu)U_\mu(y+e_\nu)^{-1}U_\nu(y)^{-1},
 \qquad q_{\mu\nu}(y)=1-\tfrac12\operatorname{Re}\operatorname{tr}P_{\mu\nu}(y).
$$

The probability measure is product normalized Haar weighted by $Z^{-1}\exp[-\beta\sum_{y,\mu<\nu}q_{\mu\nu}(y)]$, $\beta>0$. Define

$$
 E_{\mu\nu}(x)=\frac{1}{4a^4}\sum_{\epsilon,\eta=0}^1
 q_{\mu\nu}(x-\epsilon e_\mu-\eta e_\nu),\qquad
 S_a=\sum_{\mu<\nu}E_{\mu\nu},\qquad
 D_a=E_{13}+E_{14}-E_{23}-E_{24}.
$$

Equivalently start at $x$, take signed directions $((-1)^\epsilon\mu,(-1)^\eta\nu)$, then their negatives in the same sequence, and average the four loop energies. Moving the start around the square conjugates its holonomy. Reversing its orientation complex-conjugates its trace. Thus each of the four squares occurs once in the displayed average, including a square that wraps a periodic cut. Each $E_{\mu\nu}$ depends on the boundary links of those four squares in $x+[-a,a]\hat\mu+[-a,a]\hat\nu$. A spatial plane uses time $t=x_4$. A temporal plane uses links in the two slabs $[t-a,t]$ and $[t,t+a]$. The density has dimension four. The factor $a^{-4}$ is included only here. **CITED** for the Wilson conventions in this checkout, [Wilson.lean, lines 67–86 and 109–161](../lean/gapchain/GapChain/Wilson.lean#L67-L161 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Wilson.lean:67").

**PROVED (choice of tests).** Fix a physical length $b>0$ and a real, nonnegative, even smooth bump $\rho$ supported in $[-1/4,1/4]$, with $\rho(0)=1$. Use

$$
 f(\mathbf x,t)=\rho(t/b-2)\prod_{i=1}^3\rho(x_i/b),
 \qquad h(\mathbf x,t)=\rho(t/b-5)\prod_{i=1}^3\rho(x_i/b).
$$

Periodize within boxes large enough to leave the supports and their reflections away from the opposite mirror. For $0<a\le b$ the time supports enlarged by $a$ at either end fit in $[3b/4,13b/4]$ and $[15b/4,25b/4]$, respectively. These are disjoint and strictly in positive time. For fine meshes and for the explicit mesh $a=b$ the bumps sample nonempty sets. Take real constants $z_S,z_D$, initially nonzero, and put

$$
 A=z_S\left(a^4\sum_x f(x)S_a(x)-m_f\right),\quad
 H=z_D\,a^4\sum_x h(x)D_a(x),\qquad B=A\,H .
$$

Here $m_f=\langle a^4\sum f S_a\rangle$ in the chosen cutoff state. One can hold that same mean fixed on all approximating tori as in Stage 0. For a test on a single torus one can use its own mean. Both halves of the reflected product use the identical constant. The time order in $B$ is $A,H$. The site sums carry $a^4=a^3a$, including the time quadrature. No spatial volume divisor occurs.

**PROVED (representation by layer marks).** Write the layer with lower time $ca$ as $((u,v),k)$, where $u,v$ are spatial links at $ca,(c+1)a$ and $k(\mathbf y)$ is the temporal link between them. For a leaf $p=(\mathbf y,c;\mu,\nu)$ in canonical positive orientation use the following real continuous marks, which the transfer word reads as complex-valued functions.

$$
 M_{ij,\mathbf y}((u,v),k)=1-\tfrac12\operatorname{Re}\operatorname{tr}
 \big[u_i(\mathbf y)u_j(\mathbf y+e_i)u_i(\mathbf y+e_j)^{-1}u_j(\mathbf y)^{-1}\big],
$$

$$
 M_{i4,\mathbf y}((u,v),k)=1-\tfrac12\operatorname{Re}\operatorname{tr}
 \big[u_i(\mathbf y)k(\mathbf y+e_i)v_i(\mathbf y)^{-1}k(\mathbf y)^{-1}\big].
$$

The second formula reads both spatial slices and both temporal bonds. At time index $c$ the actual joint chart supplies $((z_{c-1}.2,z_c.2),z_c.1)$. Its first spatial argument is the physical lower slice. The predecessor in the definition of `WordFamily.value` implements this convention. **CITED** for the chart, the real face marks, their centre-blindness, their norm bounds and the equality of the two periodic expectations, [Stage3.lean, lines 3508–3515 and 3623–3625](../lean/gapchain/GapChain/Stage3.lean#L3508-L3625 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3.lean:3508"), [lines 3693–3695 and 3729–3805](../lean/gapchain/GapChain/Stage3.lean#L3693-L3805 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3.lean:3693"), [lines 3864–3909](../lean/gapchain/GapChain/Stage3.lean#L3864-L3909 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3.lean:3864"), [lines 4258–4263](../lean/gapchain/GapChain/Stage3.lean#L4258-L4263 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3.lean:4258") and [lines 4557–4565](../lean/gapchain/GapChain/Stage3.lean#L4557-L4565 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3.lean:4557").

Index a scalar leaf $j=(x,p,\epsilon,\eta)$ by a sampled site, one of the six planes and one of the four corners. Its coefficient is $\alpha_j=z_S f(x)/4$, its base is $y_j=x-\epsilon e_\mu-\eta e_\nu$, and its layer is $c_j=(y_j)_4/a$. Include a scalar label $\varnothing$ of coefficient $-z_Sm_f$ with mark 1 on every layer. A tensor leaf $k$ has coefficient $\delta_k=z_D h(x)d_p/4$, with $d_{13}=d_{14}=1$, $d_{23}=d_{24}=-1$ and $d_{12}=d_{34}=0$. For either field with window origin $l$ and width $w$, set $L_j(t)=M_j$ at residue $t=c_j-l\bmod N$ and $L_j(t)=1$ elsewhere. Take $l$ the minimum used lower layer and $w=1+\max c_j-l$ before periodizing. All nonidentity marks are then in the image of $\mathrm{Fin}\,w\to\mathbb Z/N$. The added identity label obeys the same support condition.

If $l_H=l_A+w_A+d$, with $d\ge0$ blank layers, the mixed family is $F_B=F_A.\mathrm{separated}(F_H,d)$. Its label is $(j,k)$, its coefficient is $\alpha_j\delta_k$, and its layer mark is $L_j(t)L_k(t-w_A-d)$. Its value at $l_A$ is exactly $B$ on each configuration. This follows by expanding two finite sums and multiplying each mark at its assigned layer, including the identity factors. The transfer list for one summand consists of the scalar list, $d$ units, then the tensor list. For example the term with the forward $12$ scalar square and the backward-time $14$ tensor square at their respective central sites has coefficient $z_Sz_D f(\mathbf0,2b)h(\mathbf0,5b)/16$ at $a=b$. Its active layers are 2 and 4. **CITED** for the literal interfaces and product identities, [Stage3b.lean, lines 24–42 and 44–108](../lean/gapchain/GapChain/Stage3b.lean#L24-L108 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3b.lean:24").

**PROVED (gauge and centre).** A local vertex gauge transformation multiplies the transport on the left and right by the gauges at the two endpoints, with the second inverted. Adjacent endpoint factors cancel around each square, leaving conjugation at the start. In particular the $k$'s in $M_{i4}$ cancel the independent gauge transformations on the two time slices. Every mark and the full word are gauge invariant. For a spatial axis $i$, multiply all positive $i$-bonds starting at residue zero in that direction, on every time slice, by $-I$. On an $ij$-square both parallel $i$-edges have the same $i$-coordinate. On an $i4$-square they have that coordinate on adjacent slices. In each case the two central signs cancel, including on an inverse edge. Other planes acquire none. Thus for all three cuts and their products the mark satisfies $M((\mathrm{flip}\,u,\mathrm{flip}\,v),k)=M((u,v),k)$, exactly `CentreBlind`. The identity mark and products inherit this property. **CITED** for the eight slice actions, [Stage0.lean, lines 33–44 and 70–72](../lean/gapchain/GapChain/Stage0.lean#L33-L72 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean:33").

**PROVED (link reflection).** Use the site involution $r(\mathbf x,t)=(\mathbf x,-a-t)$ on the time circle. Its mirror is at $-a/2$. With $\Theta F(U)=\overline{F(r^*U)}$, the positive-bond pullbacks are

$$
 (r^*U)_i(x)=U_i(rx),\qquad (r^*U)_4(x)=U_4(rx-e_4)^{-1}.
$$

For a forward $i4$ plaquette at $x$ let $y=rx-e_4$, and write $A_0=U_i(y),\ K_1=U_4(y+e_i),\ C=U_i(y+e_4),\ K_0=U_4(y)$. Substituting the four reflected links gives

$$
 P_{i4}(x;r^*U)=C K_1^{-1}A_0^{-1}K_0
               =K_0^{-1}P_{i4}(y;U)^{-1}K_0 .
$$

The conjugation moves the base from the lower vertex $y$ to $rx$. Unitarity gives $\operatorname{tr}P^{-1}=\overline{\operatorname{tr}P}$. Taking the real trace leaves $q_{i4}(y)$ with positive sign. A spatial $ij$-square goes to the forward $ij$-square at $rx$. In the temporal clover the lower corner $x-\epsilon e_i-\eta e_4$ therefore goes to $rx-\epsilon e_i-(1-\eta)e_4$. Summing $\eta$ proves $\Theta E_{i4}(x)=E_{i4}(rx)$. The spatial case follows directly. Both $S_a$ and $D_a$ are reflection even as local components.

The entire slab $[c,c+1]$ in mesh units reflects to $[-2-c,-1-c]$. Its mark on the latter slab is

$$
 M^\theta((u,v),k)=\overline{M((v,u),k^{-1})},\qquad
 k^{-1}(\mathbf y)=k(\mathbf y)^{-1}.
$$

In particular a lower-slice spatial mark becomes an upper-slice spatial mark there. The same rule is the transfer-kernel adjoint. Exchange the two boundaries, invert the integrated temporal links (Haar invariant), and conjugate. The Wilson spatial half-weights exchange and the temporal real trace is invariant by the loop identity above. For a window $[l,l+w-1]$ the reflected anchor is $-l-w-1$, and internal index $j$ goes to $w-1-j$. Thus $\Theta B$ has chronological order $\Theta H,\Theta A$, each list internally reversed with $M^\theta$, and coefficient $\overline{\alpha_j\delta_k}$. Equivalently its two test functions are $\overline h\circ r,\overline f\circ r$ in that order for real normalizations. Pointwise Wilson numbers commute. Reversal matters in the transfer list. The anti-linear action also conjugates any complex coefficient of a linear combination of words.

At $a=b$ each test samples only its central site. The forward support in lower-layer units is $[1,2]$, one blank layer, then $[4,5]$. The reflected support is $[-7,-6]$, one blank, then $[-4,-3]$. For the sample $12,14$ term above the reflected marks occur at $-6,-4$ in tensor–scalar order. The spatial mark at $-4$ reads the upper slice $-3$. In general a window starting at $l$ and its reflection have $2l+1$ intervening slabs since the exclusive end of the reflected window is $-l-1$. Here the two full words have widths 5, anchors $-7,1$ and **three** blank slabs between them. The theorem's second anchor is $-7+(5+3)=1\bmod N$. This also checks the one-step offset in the released convention. Translating the pair $(\Theta\,\tau_{na}X,\tau_{na}Y)$ by $(n+1)a$ gives the site-reflected $X$ and $\tau_{(2n+1)a}Y$, where $\tau$ translates the support forward. **CITED** for the odd-grid convention, [Stage0.lean, lines 212–231](../lean/gapchain/GapChain/Stage0.lean#L212-L231 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean:212") and [Stage2.lean, lines 342–359](../lean/gapchain/GapChain/Stage2.lean#L342-L359 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage2.lean:342").

**PROVED (nontriviality and the axis-exchange test).** At the sample mesh, vary a single outgoing 1-link at the tensor site through matrices $V\in SU(2)$, keeping all its other nearby links at the identity. In each of planes $13,14$, the two incident leaves using that bond each contribute $q(V)=1-\operatorname{Re}\operatorname{tr}V/2$. The negative planes miss it. Consequently $a^4 D_a(\mathbf0,5b)=q(V)$. Independently varying the analogous link $W$ at the scalar site gives $a^4 S_a(\mathbf0,2b)=3q(W)/2$ by the same incidence argument in its three planes. The mixed polynomial takes the values $z_Sz_D(3q(W)/2-m_f)q(V)$. It is nonconstant for every choice of $m_f$ and nonzero $z_Sz_D$. Continuity and the strictly positive finite Wilson density give positive ordinary variance.

Let $\sigma$ exchange coordinates 1 and 2, transforming the links as well. The four leaves are permuted under $\sigma$, with the real trace unchanged by any orientation reversal. Thus $S_a(x)\mapsto S_a(\sigma x)$ and $D_a(x)\mapsto -D_a(\sigma x)$. The sum of the four signed constant terms in $D_a$ is identically zero. More strongly, a state-independent local identity counterterm in this channel has a coefficient equal to its own negative under the exchange, hence zero in a symmetry-preserving scheme. The same excludes scalar $F^2$ mixing in this difference. Translation invariance and the exchange give $\langle D_a(x)\rangle=0$ on the symmetric torus and its periodic weak limits. For our exchange-even $f,h$, $B$ and $\Theta B$ are odd, so their means vanish and $\langle(\Theta A)H\rangle=0$. The two-tensor norm and $\langle(\Theta B)B\rangle$ are exchange even. To test the base point, put the only nonidentity spatial link at $y=rx-e_4$ in direction $i$. Then $q_{i4}(y)>0$, whereas $q_{i4}(rx)=0$. The one-layer shift is observable.

**PROVED (sign of the finite norm).** For either parity of the time period and these positive-half supports, $Q(X)=\langle(\Theta X)X\rangle\ge0$ for $X=H,B$ and their positive-half gauge-invariant linear combinations. For even period, condition on the time links crossing the two link mirrors. For each fixed choice, change vertex gauges at one endpoint of each crossing link to put those links at the identity. The endpoints can be chosen disjoint. The remaining product Haar measure, the gauge-invariant marks and the Wilson weights transform covariantly, so integrating out the crossing links gives the same half-integral with unit seam links. The noncrossing plaquette weights factor into a positive-half weight and its reflected copy. Each crossing plaquette gives, up to a positive constant, the kernel

$$
 k(u,v)=\exp\!\left[(\beta/2)\operatorname{Re}\operatorname{tr}(uv^\dagger)\right]
$$

on the two parallel spatial bonds. Its exponent is $\beta/2$ times a real Hilbert–Schmidt inner product on matrices. The exponential series writes $k$ as a sum of Gram kernels of tensor powers with nonnegative coefficients. Products over the finitely many seam bonds on both mirrors remain Gram kernels, by tensoring. The series converge uniformly on the compact group. Integrating the two halves gives a sum of squares of half-integrals, divided by a positive partition function. This proves the sign for the reflected product, including the two temporal plaquette pairs. For odd $N=2m+1$ the opposite mirror passes through the fixed slice $m$. Condition on its spatial links, integrate its spatial plaquette weight once, and apply the same Gram argument at the near link mirror. All temporal plaquettes incident on the fixed slice have partners in the opposite half. Integrating that slice with its positive weight preserves the sign. Polarization gives Cauchy–Schwarz. At fixed mesh the marked products are bounded continuous cylinder functions, so they pass along the very volume subsequence defining each $\nu_j$. This includes odd-period approximants. **CITED** for the weak-convergence interface, [Stage3.lean, lines 6026–6029 and 6043–6053](../lean/gapchain/GapChain/Stage3.lean#L6026-L6053 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3.lean:6026"). **CITED** for the original lattice reflection-positivity result, [Osterwalder and Seiler, *Gauge field theories on a lattice*, Ann. Phys. 110 (1978), 440–471](https://doi.org/10.1016/0003-4916(78)90039-8).

This argument supplies no strict lower bound. Indeed at $\beta=0$ the two half observables on these separated supports depend on independent Haar links. The reflected norm of the exchange-odd $H$ or $B$ then equals the squared modulus of its zero mean. This exact limiting case explains why nonconstancy or ordinary variance alone cannot establish a positive reflected norm. The calibrated sequence below has $\beta_j>0$.

### Fixed-mesh cost and continuum cost

**PROVED (cost).** Define $L_a(f)=a^4\sum_x |f(x)|$ on the unwrapped support, and likewise for $h$. It is bounded as $a\downarrow0$, with limit $\int|f|$. A single real face mark, including its reflection, has sup norm at most 2 because its half trace lies in $[-1,1]$. Reflection is an isometry on marks by the involution of the compact window. In Stage 3b the cost is the sum of absolute coefficients times products of the sup norms of the ordered layer marks. When the windows fit,

$$
 \begin{split}
 K_A&\le |z_S|\big(12a^{-4}L_a(f)+|m_f|\big)
       \le24|z_S|\,a^{-4}L_a(f),\\
 K_H&\le 8|z_D|\,a^{-4}L_a(h),\\
 K_B&=K_AK_H,\qquad K_{\Theta B}=K_B .
 \end{split}
$$

Here $K$ denotes the actual family cost in the last line. Each of the six scalar planes or four signed tensor planes pays $4(2/4)$ per sampled site. The mean is bounded by the same uncentred scalar cost. Identity layers cost one, including every layer in the gap. The equality for the product also follows directly by factoring the two finite sums. The powers are upper bounds from applying absolute values in the cost. **CITED** for the cost, the support condition, its multiplication and the pointwise bound, [Stage3b.lean, lines 27–42 and 74–138](../lean/gapchain/GapChain/Stage3b.lean#L27-L138 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3b.lean:27").

At fixed $a$, the spatial sum per marked time is over the spatial support of a bump, of order $a^{-3}$ for these fixed physical tests. The number of relevant times is of order $a^{-1}$. The label sets, widths and all three displayed budgets can be chosen before the box, and do not acquire a factor $N^3$ as the spatial volume grows. Use the pointwise norm bound or $2K_{\Theta B}K_B$ for a covariance on any sufficiently large torus where the windows fit.

**CITED (conditional separated bound).** Let $u,w$ be the reflected and positive widths, $g$ the number of intervening blank layers, $\tau_N=\mathrm{thermal}(\lfloor N/2\rfloor)$ for Stage 3b's spectrum on this cube, and $r>0$ a rate in lattice steps. The theorem assumes $\beta>0$, $r\le\mathrm{gap}$ for that spectrum, $4(u+g+w+1)+6\le N$ and $\tau_N\le1$. Use its real joint functions $G=\Theta B,\ P=B$ on the same periodic cube, chart and state. The zero means above identify its covariance with the reflected norm. The theorem gives

$$
 |\mathrm{Cov}(G,P)|\le 2KM e^{-rg}
   +\mathrm{covarianceError}(K,M,u,w,g,r)\sqrt{N^{-1}+\tau_N},
 \qquad K=K_{\Theta B},\quad M=K_B .
$$

Here $N$ is the side in sites, so $N^{-1}$ is the inverse side. At the sample mesh $u=w=5,\ g=3$ and the theorem needs $N\ge62$. At fixed $a,g,r$, removal of the displayed error in a volume limit needs control giving $\tau_N\to0$ there with a common admissible $r$. The bound above does not supply those spectral hypotheses. **CITED** for the real periodic mean, the trivial comparison, the error functions and the exact theorem, [Stage3b.lean, lines 263–265, 477–497 and 553–598](../lean/gapchain/GapChain/Stage3b.lean#L553-L598 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3b.lean:553").

**PROVED (price as $a\downarrow0$).** With $z_D=2\beta Z_3$ as specified below, absolute cost gives $K_B=O(|z_S\,2\beta Z_3|a^{-8})$. The reflected mixed product pays $O(|z_S\,2\beta Z_3|^2a^{-16})$. A reflected tensor pair alone pays $O(|2\beta Z_3|^2a^{-8})$. Each additional smeared dimension-four field in this construction costs an additional $O(|z|a^{-4})$ before cancellations. A sum of counterterm representatives pays the sum of their individual absolute budgets. Along the calibration $a_j=L^{-K(j)}$, the bare $\beta_j$ grows proportionally to $\log(1/a_j)$. The calibration provides no value of $Z_3$. At a fixed positive physical separation the number $g$ of blank layers scales like $1/a$. A physical rate $m$ corresponds to $r=ma$. The leading exponential is then finite. For these fixed supports the widths are $O(1/a)$, and the sum in Stage 3b's `meanError` is $\sum_{k\in\mathbb Z} e^{-r|k|}=(1+e^{-r})/(1-e^{-r})=O(1/a)$. At this rate the coefficient of the finite-side square root is $O(KM/a)$. None of these absolute bounds gives a uniform renormalized two-point function or a positive lower limit. **CITED** for the calibrated coupling and mesh convention, [Stage0.lean, lines 150–155 and 298–309](../lean/gapchain/GapChain/Stage0.lean#L298-L309 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean:298") and [Stage3.lean, lines 5994–6003](../lean/gapchain/GapChain/Stage3.lean#L5994-L6003 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3.lean:5994").

### Lean scratch instantiation

**CHECKED by Codex against the pinned source, without kernel replay.** The scratch module imports `GapChain.Stage3b`. Physical axes 1 through 4 are Lean indices 0 through 3, with `TimeAxis.timeIdx` last. It builds the individual squares from `Wilson.Plane × Bool × Bool` and uses `faceEnergy_translated_layerMark` on those squares. It reads the real part to give the real-valued observable required by the covariance theorem. The provider's pointwise face equality already has real left-hand side. The forward and reflected families use the same leaf labels, with reversed layer slots, boundary exchange and temporal-link inversion in the reflected reader.

| Scratch declaration | Role |
|---|---|
| `square`, `mark`, `mark_blind`, `mark_read` | Select a particular geometric plaquette, retain its centre-blind witness and read its integer time translates in the physical chart. |
| `reflected_loop`, `windowIn`, `reflectJoint` | Implement the inverse-holonomy identity and both notions of reflected coordinates. In joint coordinates, $z'_c.1=(z_{-2-c}.1)^{-1}$, $z'_c.2=z_{-3-c}.2$, since $z_c.2$ stores the spatial slice at $c+1$. |
| `slot`, `oneSite`, `scalarCoeff`, `tensorCoeff` | Supply the `WordFamily.support` proof and the coefficients at $a=b$, including the scalar identity term. |
| `readSite_coe`, `readPair_coe`, `pair_cost` | Match the real joint functions to `WordFamily.value` and instantiate `WordFamily.separated_cost`. |
| `mixed_reflected_covariance` | Apply `separated_periodic_covariance` to the two constructed width-five families using the two preceding value identities and their actual costs. The size, positive rate, spectral gap and thermal hypotheses remain visible. |

With the real coefficient functions `x = scalarCoeff m zS` and `y = tensorCoeff zD`, the application in the scratch proof is

```lean
  exact separated_periodic_covariance hβ Γ (pairFamily Γ true) (pairFamily Γ false)
    (pairCoeff y x) (pairCoeff x y) s 3
    (readPair Γ true y x s) (readPair Γ false x y (s + ((5+3 : ℕ) : ZMod Γ.side)))
    (readPair_coe Γ true y x s) (readPair_coe Γ false x y _) le_rfl le_rfl hr gap size small
```

The additional proposition `PhysicalMirrorIdentity Γ` is stated explicitly in the file. In the zero-origin time chart it asks for the reflected reversed reader at $-7$ to equal the positive reader at $1$ on `reflectJoint Γ E z`, for every joint configuration and all three real coefficients. The equality follows on paper by changing each layer index $c\mapsto-2-c$ and using the mark reflection above. That physical equality is separate from the formal covariance call. At general mesh the analogous typed-list bridge would identify products of labelled scalar/tensor smearings, their reflected partners and translates with `WordFamily.value` **pointwise on the same chart**. The existing `cutoff_word_family` quantifies only over lists of scalar tests. The written construction provides the finite bridge for this word. **CITED** in [MixedWord.lean, lines 21–88](../ym4d-cmte-stress/MixedWord.lean#L21-L88 ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmte-stress/MixedWord.lean:21"), [lines 92–168](../ym4d-cmte-stress/MixedWord.lean#L92-L168 ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmte-stress/MixedWord.lean:92"), [lines 170–201](../ym4d-cmte-stress/MixedWord.lean#L170-L201 ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmte-stress/MixedWord.lean:170") and [Stage3b.lean, lines 434–454 and 567–579](../lean/gapchain/GapChain/Stage3b.lean#L434-L454 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3b.lean:434").

**CHECKED by Codex (replay outcome).** The remote memory preflight returned SSH exit 255, “Operation not permitted”. No memory percentage was available and no Lean job started. The new file places `#print axioms` immediately after each theorem. The verbatim output from those commands is empty. The checked-in project pins Lean 4.33.1. Its upstream Stage 3b receipt reports the same source SHA-256 values for Stage 0, Stage 3 and Stage 3b as the pinned checkout. For the imported theorem only, that receipt gives the following verbatim line.

```text
'GapChain.Stage3b.separated_periodic_covariance' depends on axioms: [propext, Classical.choice, Quot.sound]
```

A Lean 4.36.0 replay of the new declarations requires a compatible build of the imported modules. In the private replay directory with those modules on `LEAN_PATH`, the requested invocation is `~/.elan/bin/lean -j1 -M 4000 MixedWord.lean` after a free-memory reading of at least 40 percent. The 4.33.1 receipt applies only to the upstream declaration. **CITED** in [toolchain, line 1](../lean/gapchain/lean-toolchain#L1 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/lean-toolchain:1"), [RECEIPT-3b.md, lines 26, 38–42 and 95](../lean/gapchain/RECEIPT-3b.md#L95 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/RECEIPT-3b.md:95") and [the row's preflight log, lines 1–5](../ym4d-cmte-stress/replay.log#L1-L5 ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmte-stress/replay.log:1").

## First missing continuum bound

**CITED (which states and which observables).** Fix one scalar witness $(L,M,g_0,K,v,\nu,S)$ from `FixedObservableWitnesses`. Use precisely $a_j=L^{-K(j)}$, $\beta_j=\mathrm{betaAt}(L,M,K(j),g_0)$ and the same periodic infinite-volume limits $\nu_j$ for *every* field label. A further common subsequence preserves the already converged scalar moments. Stage 0 specifies scalar moments, including scalar nontriviality witnesses. Stage 3b's `monomial` evaluates one particular scalar smeared energy minus its $\nu_j$ mean. Neither source quantifies over tensor species. The observable content of the Millennium problem includes local fields associated with gauge-invariant curvature polynomials and covariant derivatives, their short-distance behavior and a stress tensor. **CITED** in [Stage0.lean, lines 223–241 and 296–333](../lean/gapchain/GapChain/Stage0.lean#L296-L333 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean:296"), [Stage3b.lean, lines 388–394 and 434–443](../lean/gapchain/GapChain/Stage3b.lean#L388-L443 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3b.lean:388") and [Jaffe and Witten, §4, p. 6, including footnote 1](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6).

If the original simultaneous finite tori $v(j)$ are part of a claimed mixed limit, one also needs $\langle W_j\rangle_{a_j,v(j)}-\langle W_j\rangle_{\nu_j}\to0$ on that refinement for each renormalized mixed word $W_j$. Fixed-mesh weak convergence justifies choosing a sufficiently large volume for each fixed list and cutoff. It supplies no uniform rate for the prescribed diagonal $v(j)$.

**PROVED (a scalar discretization issue).** Interchange the site and leaf sums. The weight on a scalar plaquette of lower corner $y$ in the construction here is the corner average

$$
 \bar f_p=\tfrac14\{f(y)+f(y+e_\mu)+f(y+e_\nu)+f(y+e_\mu+e_\nu)\}.
$$

The released scalar uses $f(y+(e_\mu+e_\nu)/2)$. Taylor expansion about the face centre cancels the first derivatives in $\bar f_p$. The difference is $O(a^2\|D^2 f\|_\infty)$ per face and there are $O(a^{-4})$ relevant faces. Thus the absolute uncentred bound on the smeared difference is only $O(a^{-2})$. To inherit the scalar witness for this corner quadrature requires an estimate making the centred difference negligible in the required joint correlations. To include the released scalar *exactly* as a companion species, take every face whose centre meets the support, once with coefficient $f(p.\mathrm{center})$, and set $z_S=1$ for it. Equivalently distribute that coefficient by quarters over all four vertices of each such face. Both constructions use the same face marks and Wilson states. This keeps the scalar witness available while testing the corner representative. **CITED** for the physical sampling and rescaling, [Stage3.lean, lines 3984–3992](../lean/gapchain/GapChain/Stage3.lean#L3984-L3992 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3.lean:3984") and [lines 6148–6155](../lean/gapchain/GapChain/Stage3.lean#L6148-L6155 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3.lean:6148").

**PROVED (bare normalization as a response).** Write $D_a[h]=a^4\sum_xh(x)D_a(x)=\sum_p d_p\bar h_p q_p$ and $h^-=h\circ r$. Use the two independent anisotropy sources $s,t$ in the *same* periodic integral,

$$
 S_{s,t}(U)=\beta\sum_p q_p(U)\exp[-2d_p(s\bar h_p+t\bar h^-_p)],\qquad
 {\cal Z}(s,t)=\int e^{-S_{s,t}}\,dU .
$$

For uniform $h=1,t=0$ the weights are the inverse-metric factors for $\mathrm{diag}(e^{2s},e^{-2s},1,1)$, of determinant one. This fixes the sign and the factor 2 in our bare candidate $-\partial_s S_{s,0}|_0=2\beta D_a[h]$. For the compact $h$ used in the norm, no face has both $\bar h_p\ne0$ and $\bar h^-_p\ne0$. Consequently $\partial_s\partial_t S_{s,t}|_0=0$. Differentiation under the finite compact integral gives the exact, measurable target

$$
 \partial_s\partial_t\log{\cal Z}(0,0)
   =(2\beta)^2\operatorname{Cov}\!\left(D_a[h^-],D_a[h]\right)
   =(2\beta)^2\langle(\Theta D_a[h])D_a[h]\rangle .
$$

The mixed derivative thus measures the reflected tensor norm using partition functions at the original Wilson coupling. Each identity holds on the finite torus. At fixed mesh one can pass the covariance observable itself to $\nu_j$. Interchanging infinite-volume free-energy differentiation with a limit requires a separate limit argument.

**ARGUED (physical normalization to test).** Use the metric derivative $2\beta_jD_{a_j}$ as the bare trial, and $H_j^R(h)=2\beta_j Z_3(a_j)D_{a_j}[h]$ in a one-operator diagonal basis. $Z_3=1$ is a specified bare trial value. The translation Ward identity must determine the physical normalization independently of the norm measurement. The motivation from smooth links uses a Hermitian curvature convention, $P_{\mu\nu}=\exp(i a^2 F_{\mu\nu}+O(a^3))$. In this convention $a^{-4}q_{\mu\nu}\to\operatorname{tr}(F_{\mu\nu}^2)/4$. The difference of diagonal contractions cancels the $12$ plane, leaving $13,14,23,24$ with the four displayed signs. With generators normalized by $\operatorname{tr}t^A t^B=\delta^{AB}/2$, the quadratic action per plaquette and colour is $\beta a^4(F^A)^2/8$, with density $\beta(F^A)^2/8$. Rescaling $F^A_{\rm can}=\sqrt{\beta}\,F^A/2$ puts it in canonical Maxwell units and turns the bare stress difference into $\sum_{A,p}d_p(F^A_{{\rm can},p})^2$. This gives the normalization of the Gaussian comparison below.

On an isotropic hypercubic regulator the diagonal traceless tensor is a three-dimensional representation. The off-diagonal components form a six-dimensional representation with its own matching factor $Z_6$. The trace is a singlet. Within parity-even, dimension-four, pure-gauge curvature bilinears, invariance of the diagonal components under each axis sign flip restricts them to linear combinations of $\operatorname{tr}F_{\mu\nu}^2$. For a diagonal entry with distinguished coordinate $i$, the remaining permutations distinguish just the planes containing $i$ and the planes avoiding it. Subtracting the 22 entry from the 11 entry leaves one diagonal combination up to scale. There is no gauge-invariant dimension-two trace linear in an $SU(2)$ curvature. In a larger lattice basis one must match any operators in the same representation, control irrelevant admixtures, and account for equations of motion and local contact terms. Multiplicative matching of the single displayed operator on these particular states is an obligation. Identically conserved improvement terms, if admitted, require a convention beyond a divergence identity. The trace and its possible vacuum subtraction need their own normalization for the full $T_{\mu\nu}$. The traceless difference removes a common identity term exactly.

For example, in the convention where the integrated stress flux generates translations of scalar probes $O_i$, the distributional identity to match is

$$
 \partial_\mu^x\left\langle T^R_{\mu\nu}(x)\prod_i O_i(x_i)\right\rangle
 =-\sum_i\delta^{(4)}(x-x_i)\,
       \partial_\nu^{x_i}\left\langle\prod_i O_i(x_i)\right\rangle .
$$

The derivative sums over $\mu$, with the $x_i$ mutually distinct here. The coefficient of the translation generator is fixed to one. Checking zero divergence away from all insertions leaves the overall scale free. Tensor or differentiated probe insertions require their corresponding local variation terms. Matching sufficiently many independent probes fixes nonredundant same-symmetry coefficients and the relative diagonal/off-diagonal normalization. **CITED** for the hypercubic decomposition and a nonperturbative normalization strategy, [Giusti and Pepe, equations (26)–(27), p. 3](https://arxiv.org/pdf/1503.07042#page=3). Their numerical implementation used $SU(3)$. No numerical constant from it is used here. **CITED** for local translation Ward identities and their contacts, [Del Debbio, Patella and Rago, §6, equations (6.8)–(6.10)](https://arxiv.org/pdf/1306.1173#page=15).

**ARGUED (open two-sided bound).** For the fixed bump $h$ above, put

$$
 Q_j(h)=\langle(\Theta_{a_j} H_j^R(h))H_j^R(h)\rangle_{\nu_j}.
$$

Use the full Ward-normalized sum in this definition if matching requires several operators. The first missing estimate for a surviving witness is, on one refinement $j_k$ of the calibrated scalar sequence,

$$
 \boxed{\quad 0<c_h\ \le\ \liminf_k Q_{j_k}(h)
       \ \le\ \limsup_k Q_{j_k}(h)\ \le C_h<\infty .\quad}
$$

This bound would give a further convergent subsequence for this one norm. To speak of the field, that subsequence must carry the joint scalar, tensor and mixed moments, with continuous dependence on tests. A reusable version proves uniform upper bounds in test seminorms on separated mixed tuples and the lower bound for at least one named $h$. The bare Hessian above, multiplied by $Z_3(a_j)^2$ in the multiplicative scheme, is precisely the quantity whose survival needs proof. Reflection positivity gives $Q_j\ge0$. The displayed absolute-cost estimate diverges at fixed physical support for the bare trial. It gives no finite uniform upper bound for the Ward-normalized tensor. The symmetry-odd scalar–tensor overlap vanishes. Using it as a positive witness would fail.

There is a second limit in the reflection itself. Write $r_0(\mathbf x,t)=(\mathbf x,-t)$. Then $h\circ r_{a_j}\to h\circ r_0$ in the smooth test-function topology. A uniform bilinear estimate on the two separated supports would bound the change in the reflected pair by $C_h\,p_s(h\circ r_{a_j}-h\circ r_0)\to0$, with a fixed test seminorm $p_s$. This identifies the limit using the moving link mirror with the OS norm at the continuum mirror.

A second way to seek the lower bound is to take an exchange-odd scalar probe $Y_j=S_j(p)S_j(q)-S_j(p\circ\sigma)S_j(q\circ\sigma)$. Use the released centred scalar here, with smooth positive-time tests in disjoint time bands, for instance $p$ the translate of $f$ by $b\hat 1$, and $q$ the same-shaped bump at $(\mathbf0,4b)$. Its reflected overlap with $H_j^R(h)$ is symmetry allowed. By the finite reflected Gram inequality a limit inferior $\eta>0$ for the absolute overlap and a uniform $0<Q_j(Y_j)\le C$ would imply $\liminf Q_j(h)\ge\eta^2/C$. Here $Q_j(Y_j)=\langle(\Theta_{a_j}Y_j)Y_j\rangle_{\nu_j}$. This route needs an actual nonzero mixed matrix element. Neither the Ward equation written as a target nor the finite transfer upper bound supplies it. No such lower bound or joint tensor limit has been obtained.

If the specified normalization gives zero limiting reflected norm, the chosen vector is null in the Osterwalder–Schrader quotient. Vanishing for every positive-time $h$ would remove this one-insertion representative as a source of states. A failed finite reflection law would have invalidated the proposed reflected pair already. A positive result would distinguish a state orthogonal to exchange-even scalar probes. Scalar polynomials with asymmetric smearings can themselves be exchange odd. To claim a new state orthogonal to the *entire* scalar cyclic space one needs, for example, a strictly positive distance $\inf_{Y\in\mathcal A_S^+}\|[H^R(h)]-[Y]\|_{\rm OS}$ in the joint reconstruction. The scalar-only gap does not settle this distance.

### A positive comparison at separated points

**PROVED (Gaussian comparison only).** There is a quantitative short-distance comparison that would decide the lower-bound test. In the linearized theory take three independent canonically normalized Maxwell colours, with potential covariance $\delta_{\mu\nu}\delta^{AB}/(4\pi^2|x|^2)$ in Feynman gauge. Use $D_{\rm free}=\sum_{A,p}d_p :(F^A_p)^2:$, the difference of the two canonical Maxwell stresses. All points in the following calculation are separated. Put $n=x/|x|$, $J=I-2nn^{\mathsf T}$, and $L=\mathrm{diag}(1,-1,0,0)$. Antisymmetrizing the two derivatives of the potential covariance gives, for ordered plane labels $p=(i,j),q=(k,l)$,

$$
 C_{pq}(x)=\frac{J_{ik}J_{jl}-J_{il}J_{jk}}{\pi^2|x|^4}
           =\frac{(\bigwedge^2J)_{pq}}{\pi^2|x|^4}
$$

per colour. The connected square–square contraction has the two cross-pairings $2C_{pq}^2$. To sum with the signs, let $L^{[2]}(u\wedge v)=Lu\wedge v+u\wedge Lv$. Its eigenvalue on plane $ij$ is $d_{ij}=L_{ii}+L_{jj}$. Conjugating by $\bigwedge^2J$ carries $L^{[2]}$ to $(JLJ)^{[2]}$. For any symmetric $H$, the diagonal entries of $H^{[2]}$ are $H_{ii}+H_{jj}$. Summing $(L_{ii}+L_{jj})(H_{ii}+H_{jj})$ over $i<j$ gives $2\operatorname{tr}(LH)$ in four dimensions since $\operatorname{tr}L=0$. The three colours therefore give

$$
 \langle D_{\rm free}(x)D_{\rm free}(0)\rangle
 =\frac{12}{\pi^4|x|^8}\operatorname{tr}(LJLJ)
 =\frac{12\,[2-4(n_1^2+n_2^2)+4(n_1^2-n_2^2)^2]}{\pi^4|x|^8}.
$$

The coefficient on the pure time axis is $24/\pi^4$. For the continuum reflection $t\mapsto-t$, every difference of a point in $\mathrm{supp}\,h$ and one in the reflected support has $|x_4|\ge 19b/2$, each spatial component at most $b/2$ in absolute value, and $|x|\le\sqrt{111}\,b<11b$. Hence $n_1^2+n_2^2<1/4$, the square bracket exceeds one, and

$$
 Q_{\rm free}(h) \ \ge\ \frac{12}{\pi^4(11b)^8}\Big(\int h(x)\,d^4x\Big)^2>0 .
$$

The positivity here comes from a tensor pair. It requires neither a coincident variance nor a symmetry-forbidden one-tensor average.

**ARGUED (a sufficient Wilson estimate).** Fix the Ward normalization in canonical units first. For one sufficiently small *fixed physical* $b$, a bound $\limsup_k|Q_{j_k}(h)-Q_{\rm free}(h)|\le\eta Q_{\rm free}(h)$ with $\eta<1$ on the calibrated subsequence would give both sides of the boxed estimate. The cutoff is removed with $a_{j_k}/b\to0$. Small bare coupling and a classical plaquette expansion furnish no such control of a normalized composite two-point function. The interacting comparison estimate remains open.

### Rotation, growth and reconstruction

**PROVED (tensor transformation conditional on the identification).** Choose the active rotation $R e_1=(e_1+e_2)/\sqrt2,\ R e_2=(-e_1+e_2)/\sqrt2$, fixing directions 3 and 4, and set $h_R(x)=h(R^{-1}x)$. Direct multiplication gives $RLR^{\mathsf T}=e_1e_2^{\mathsf T}+e_2e_1^{\mathsf T}$. A symmetric stress tensor therefore takes $T_{11}-T_{22}$ to $+2T_{12}$, with the inverse rotation giving the minus sign. A possible lattice partner uses an oriented clover curvature at a common base $x$. With $P^{\epsilon\eta}_{ij}(x)$ the signed loop defined above, set

$$
 {\cal F}_{ij}^a(x)=\frac{1}{8\mathrm{i}a^2}
  \sum_{\epsilon,\eta}(-1)^{\epsilon+\eta}
  [P^{\epsilon\eta}_{ij}(x)-P^{\epsilon\eta}_{ij}(x)^\dagger]_0 .
$$

Here superscript $a$ denotes mesh, and subscript 0 takes the traceless part. Both curvatures in a product conjugate at $x$. The smooth-field companion to our normalization is
$\frac{\beta}{2}\sum_{\rho=3,4}\operatorname{Re}\operatorname{tr}({\cal F}_{1\rho}^a{\cal F}_{2\rho}^a)$, with its own matching $Z_6(a)$. For smooth links the signed sum gives $F_{ij}+o(1)$, so the diagonal and off-diagonal bare coefficients agree in the same contraction convention.

**ARGUED (sign-sensitive mixed test).** With $Y$ the exchange-odd difference of two scalar products specified above and $Y_R$ formed by rotating each of its tests, require on a single joint limit

$$
 \langle(\Theta Y)(T_{11}-T_{22})(h)\rangle
   =2\langle(\Theta Y_R)T_{12}(h_R)\rangle .
$$

The spatial rotation commutes with the time mirror. Both sides have allowed parity. This test can see a relative sign if the overlap is nonzero. A companion test using the original mixed word is $Q(S(f)(T_{11}-T_{22})(h))=4Q(S(f_R)T_{12}(h_R))$. A hypercubic rotation permutes axes and signs. A $\pi/4$ rotation takes the lattice to a different grid. These equations test the continuum moments.

**ARGUED (sufficient estimates for full covariance and growth).** For renormalized mixed Schwinger distributions of every degree, one sufficient target is a common bound

$$
 |S^{(j)}_{A_1\ldots A_n}(F)|\le C_0 C^n(n!)^\gamma\,p_{k(n+1)}(F),
$$

with $C_0,C>0$, finite $\gamma\ge0$ and a fixed nonnegative integer $k$, uniformly in the calibrated cutoffs and the component labels. Here $p_m(F)$ is a Schwartz seminorm on the $4n$ variables, for example the maximum of $\sup_x(1+|x|)^m|\partial^\alpha F(x)|$ over $|\alpha|\le m$. The order displayed grows at most linearly in $n$. Impose a second bound on the difference between each moment and the moment with all tests and indices rotated, with the same right side multiplied by $\varepsilon_j(R)\to0$, for generators of a dense subgroup of $O(4)$, including an orientation-reversing transformation. Use the scalar and symmetric-tensor representations, including the sign on components with one time index at a time reflection. For each fixed $n$ the finite label set, the seminorm estimate and the continuous action on tests extend invariance to all rotations and reflections, by composition and density. A diagonal extraction on countable dense test sets followed by the same equicontinuity gives common subsequences for all these moments. The factorial bound controls growth with the number of insertions. A single $\pi/4$ test and fixed-degree bounds do not give either conclusion.

Extensions across partial diagonals must specify contact terms compatible with the translation identity, permutation symmetry, reflection positivity and the chosen reconstruction space. For a domain of tests flat on partial diagonals, one may instead prove that each permitted delta distribution and its derivatives annihilate that domain. A larger test space requires a matching extension. Finally an all-states gap requires a common $m>0$ and exponential contraction of the vacuum-orthogonal time semigroup on a dense joint family, extending by continuity after the null quotient. An enlargement to all required gauge-invariant local fields needs a corresponding density argument. Stage 0 states this contraction on its reconstructed scalar space and attaches it to a physical seed. Its theorem addresses the Hilbert space of that observable. **CITED** in [Stage0.lean, lines 176–180, 226–241 and 342–356](../lean/gapchain/GapChain/Stage0.lean#L342-L356 ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean:342") and [Jaffe and Witten, §4, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6).

RESULT: PROVED the mixed finite Wilson word, its link-reflected partner and their centre, support and cost properties. CHECKED by source inspection that the scratch declarations specialize Stage 3b. The requested kernel replay was blocked before launch. The interacting continuum norm is unresolved. The first unproved estimate is a finite upper bound and a strictly positive lower bound for the Ward-normalized reflected tensor pair on a common refinement carrying the scalar and tensor moments of the same calibrated Wilson states.
