# Row 2228. Independent check of the one-wall twist identities

**CHECKED by OpenAI Codex** at `33f1229d73a49567270001d1b00327d4ff3e7639`. The five verdicts concern the stated results of Claude Fable 5.2 in row 2218. The dispatch is recorded in `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md`, lines 2301 and 2311. All source lines below refer to this revision.

**CITED sources.**

- `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-wilsonsew-fable.md`, lines 21–102, 117–136 and 215–242, contains the claims checked here.
- `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-p4-band-carbon.md`, lines 91–101 and 131–149, gives the one-wall normalization and sewing identity (3.6).
- `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-p4-band-carbon-check-astra62.md`, lines 10–31, records the prior check of those two inputs.

**CITED (setup).** On $(\mathbb Z/n)^3$ take $D\ge1$, $n\ge3$ integers and homogeneous $\beta>0$. The moving wall has all $s$-links $e^{\theta X}$ and its other links one. At the opposite wall all spatial links are prescribed by $z$. The log weight sums $\beta\operatorname{Re}U_p$ over plaquettes, with half weight on each bounding spatial slice. Every temporal link and every interior spatial link is integrated with Haar probability. [Row 2218, lines 23–29](cmte-wilsonsew-fable.md#L23)

**PROVED (normalization).** Write $N=n^3$, $X$ for a unit imaginary quaternion and $z$ for the prescribed far slice. Set $u_D(z)=-(\log k_D)''(0,z)$ throughout. The angle per moving wall link has field derivative $-Da^2$, and the four-volume is $DNa^4$. Thus $H(D)=D u_D(\mathbf 1)/N$. All expectations below are at zero source. The integrals are over finite products of compact groups with smooth, strictly positive density, so differentiation under the integral and division by the mass are valid.

## 1. The first derivative and sewing — HOLDS

**PROVED (SU(2)).** In the original links, let $P_x=U_0(x+s,0)U_s(x,1)^{-1}U_0(x,0)^{-1}$ at zero source, taking $U_s(x,1)=z_s(x)$ for $D=1$. The wall score is $J=-\beta X\cdot\sum_x\operatorname{Im}P_x$. Simultaneous left multiplication of the first temporal links by $h$ conjugates every incident time plaquette at zero, preserves its real part and Haar measure, and fixes $z$. Therefore $\mathbb E_z\sum_x\operatorname{Im}P_x$ is fixed by every spatial rotation in colour space. It is zero, so $k'_D(0,z)=k_D(0,z)\mathbb E_zJ=0$ for each $z$. At finite source the same change conjugates the source $e^{\theta X}$ inside the trace. This gives direction independence of the second derivative and $u_D(z)=-k''_D(0,z)/k_D(0,z)$. [Row 2218, lines 23–35 and 43–47](cmte-wilsonsew-fable.md#L23)

**PROVED (U(1) witness).** At $D=1$ choose $z_s(x)=e^{i\varphi}$ and all transverse links one. Up to a positive angle-independent factor, the mass is $F(\theta-\varphi)$, where the site angles $a_x$ of the temporal links have Haar measure and the bond angles in the weight are $a_{x+\mu}-a_x+\mathbf 1_{\mu=s}(\theta-\varphi)$. Expanding the two exponentials in $e^{\beta\cos y}=\exp((\beta/2)e^{iy})\exp((\beta/2)e^{-iy})$ gives a strictly positive coefficient $I_m=\sum_{k\ge0}(\beta/2)^{2k+|m|}/(k!(k+|m|)!)$ for every integer $m$ when $\beta>0$. Integration over the $a_x$ imposes zero divergence on the integer bond currents $m$. With $w(m)=\sum_{e\parallel s}m_e$,
$$
 F'(0)=0,\qquad
 F''(0)=-\sum_{\operatorname{div}m=0} w(m)^2\prod_e I_{m_e}<0 .
$$
The first equality pairs $m$ with $-m$. For strictness put one unit of current around one periodic $s$-line, giving $w=n$. The factorial tails justify both derivatives. Hence $F'(-\varphi)\ne0$ for every sufficiently small positive $\varphi$ (and, by analyticity, outside an isolated set of zeros). The flat pin itself has zero first derivative.

**PROVED (sign of the correction).** For $d\ge1$, $b\ge2$ integers, split the action at $d$. The two spatial half weights make the full cut weight, so $Z(\theta)=\int k_d(\theta,z)k_{(b-1)d}(z,\mathbf1)\,dz$. Write $P$ for this normalized integral at zero and $s(z)=(\log k_d)'(0,z)$. Then $Z'/Z=\mathbb E_P s$ and $Z''/Z=\mathbb E_P[(\log k_d)''+s^2]$. Subtraction gives
$$
 -(\log Z)''(0)=\mathbb E_P u_d(z)-\operatorname{Var}_P s(z).
$$
SU(2) has $s(z)=0$ at each pin. In the U(1) example $s$ is continuous and takes different values at the flat and shifted pins. Since $P$ has full support, its variance is strictly positive in that sewing. The variance correction is for the *logarithmic* pin curvature. [Row 2218, lines 35–41](cmte-wilsonsew-fable.md#L35)

## 2. The transported twist and its Abelian limit — HOLDS

**PROVED (change of measure and endpoints).** Starting at $G_x(0)=1$, set $G_x(t+1)=G_x(t)U_0(x,t)$, transport each spatial link to $B_\mu(x,t)=G_x(t)U_\mu(x,t)G_{x+\mu}(t)^{-1}$, and set $T_x=G_x(D)$. The inverse map first takes successive quotients of the $G$'s and then undoes the two translations on each free spatial link. In that order each conditional Haar factor is preserved. The time plaquette based on a $\mu$-link has real part $\operatorname{Re}(B_\mu(x,t)B_\mu(x,t+1)^{-1})$, since the two temporal transports cancel. Spatial plaquettes change by conjugation at the base point. The unused $G$'s integrate to one. The far endpoint is $B_\mu(x,D)=T_x z_\mu(x)T_{x+\mu}^{-1}$, with $T$ still integrated. [Row 2218, lines 61–74](cmte-wilsonsew-fable.md#L61)

**PROVED (two differentiated plaquettes).** Write $c_t=c(t)$ with $c_0=1$, $c_D=0$, and $\Delta_t=c_t-c_{t+1}$. Translate the interior $B_s(x,t)$ on the left by $e^{\theta c_t X}$. Including the actual moving wall factor at $t=0$, cyclicity makes the time–$s$ real trace $\operatorname{Re}(e^{\theta\Delta_t X}P_{x,t})$ with $P_{x,t}=B_s(x,t)B_s(x,t+1)^{-1}$ evaluated at zero. Its first and negative second derivatives are $-\Delta_t X\cdot\operatorname{Im}P_{x,t}$ and $\Delta_t^2\operatorname{Re}P_{x,t}$.

For the spatial $(s,j)$ plaquette put $Q=B_s(x,t)B_j(x+s,t)B_s(x+j,t)^{-1}$ and $E=B_j(x,t)$, with $v=\operatorname{Im}Q$, $w=\operatorname{Im}E$. The spatial real trace becomes $\operatorname{Re}(e^{\theta c_t X}Qe^{-\theta c_t X}E^{-1})$. Quaternion multiplication gives $[X,Q]=2X\times v$ and $[X,[X,Q]]=4((X\cdot v)X-v)$. Multiplication by $E^{-1}$ takes the real part of either imaginary derivative to its dot product with $w$. This fixes the orientations and both signs. Plaquettes in the outer slices have constant real trace as a function of the source. Define $\sum_{\rm time}$ over $(x,0\le t<D)$ and $\sum_{\rm space}$ over $(x,j\ne s,1\le t<D)$. For the transformed action $\widetilde A_\theta$ the score and negative second derivative at zero are therefore
$$
\begin{aligned}
 L_X=\widetilde A'_0
   &=-\beta\sum_{\rm time}\Delta_t X\cdot\operatorname{Im}P_{x,t}
        +2\beta\sum_{\rm space}c_t X\cdot(v\times w),\\
 K_X=-\widetilde A''_0
   &=\beta\sum_{\rm time}\Delta_t^2\operatorname{Re}P_{x,t}
        +4\beta\sum_{\rm space}c_t^2\{v\cdot w-(X\cdot v)(X\cdot w)\}.
\end{aligned}
$$
The generator $R_c$ of this translation has Haar divergence zero. With $\delta_V=\operatorname{div}_{\rm Haar}V+V A_0$, the chain rule gives $L_X=J+\delta_{R_c}$. The integral with action $\widetilde A_\theta$ has the original mass for every $\theta$, hence $\mathbb E_z L_X=0$ by item 1. Differentiating that mass twice gives
$$
 u_D(z)=\mathbb E_z K_X-\operatorname{Var}_z L_X.
$$
In particular the commutator contribution has the displayed sign in the identity, although $v\cdot w-(X\cdot v)(X\cdot w)$ can have either sign on a configuration. For $L_X=X\cdot\mathbf L$, summing over three orthonormal axes gives $\sum_i(e_i\cdot v)(e_i\cdot w)=v\cdot w$ and $\sum_i L_{e_i}^2=|\mathbf L|^2$. Since $u_D(z)$ is axis independent, the spatial coefficient in the averaged formula is $8\beta/3$ and the subtracted score term is $\mathbb E_z|\mathbf L|^2/3$. [Row 2218, lines 76–85](cmte-wilsonsew-fable.md#L76)

**PROVED (U(1)).** Both translations on a spatial plaquette cancel in the Abelian group. If $\alpha_{x,t}=\arg P_{x,t}$ at zero, the time trace is $\cos(\alpha_{x,t}+\theta\Delta_t)$. Differentiating the negative log mass gives $u_D(z)$ equal to
$$
 \beta\sum_{\rm time}\Delta_t^2\,\mathbb E_z\cos\alpha_{x,t}
 -\operatorname{Var}_z\!\left(\beta\sum_{\rm time}\Delta_t\sin\alpha_{x,t}\right).
$$
The variance includes centering at an arbitrary pin. Taking $\Delta_t=1/D$, its subtraction yields $D u_D(z)/N\le\beta\,\bar m_D(z)\le\beta$, where $\bar m_D(z)=(DN)^{-1}\sum_{\rm time}\mathbb E_z\cos\alpha_{x,t}$. At $z=\mathbf1$ this proves $H^{U(1)}(D)\le\beta$ for all integers $D,n\ge1$. [Row 2218, lines 87–92](cmte-wilsonsew-fable.md#L87)

## 3. The response identity and its residual — HOLDS

**PROVED.** A smooth field $W$ may act on any integrated $(B,T)$ variable. The divergence of $fWe^{A_0}$ integrates to zero in product Haar volume. Dividing by the mass gives $\mathbb E[f\delta_W]=-\mathbb E[Wf]$. Use $f=L_X$ and $f=\delta_W$ separately. Since $\mathbb E L_X=0$ in SU(2), expansion of the square gives
$$
 \mathbb E[(L_X+\delta_W)^2]
 =\operatorname{Var} L_X-2\mathbb E[W L_X]-\mathbb E[W\delta_W].
$$
Linearity of weighted divergence and item 2 identify the left side with $\operatorname{Res}(W)=\mathbb E[(J+\delta_{R_c+W})^2]\ge0$. Substituting for $\operatorname{Var}L_X$ in item 2 and taking $z=\mathbf1$ gives exactly
$$
 H(D)=\frac D N\{\mathbb E[-\widetilde A''_0]-2\mathbb E[W\widetilde A'_0]-\mathbb E[W\delta_W]\}
       -\frac D N\operatorname{Res}(W).
$$
Both action derivatives here are those **after** the transport twist. Dropping the square gives an upper bound. [Row 2218, lines 49–58 and 96–102](cmte-wilsonsew-fable.md#L96)

## 4. The uniform ceiling — HOLDS

**PROVED (energy estimate with slack in the constant).** Take flat walls, $n\ge3$, $D\ge1$ integers and $\beta\ge1$. Put $e(q)=1-\operatorname{Re}q=|q-1|^2/2$ and let $S$ sum $e$ over the time and interior spatial plaquettes. Subtract the action at the identity configuration from the log weight. The shifted mass is $Z=\int e^{-\beta S}\,dB\,dT$ with reference volume one and the same normalized law. Jensen applied to $\mathbb E_\beta e^{\beta S}=1/Z$ gives $\beta\mathbb E_\beta S\le-\log Z$.

Set $r=1/(2\sqrt\beta)$. A Haar unit quaternion has angle density $2\sin^2 u/\pi$ on $[0,\pi]$, by the spherical area element on $S^3$. The angle ball $u\le r$ lies in $|q-1|\le r$ because $2\sin(u/2)\le u$. Concavity gives $\sin u\ge 2u/\pi\ge u/2$ there, using $2<\pi<4$ from $\pi/4=\int_0^1(1+x^2)^{-1}dx$. The chordal ball therefore has probability at least $r^3/(6\pi)\ge r^3/32$. Restrict all $[3(D-1)+1]N\le3DN$ independent frame variables to these balls. The far link is a product of two such variables or inverses. The chordal triangle inequality $|pq-1|\le |p-1|+|q-1|$ then puts each time plaquette within $3r$ and each interior spatial plaquette within $4r$ of one. There are at most $6DN$ such plaquettes, so $S\le48DNr^2$ on the event. Its probability is at least $(2^8\beta^{3/2})^{-3DN}$. It follows that
$$
 \frac{\beta\mathbb E_\beta S}{DN}
 \le\frac{-\log Z}{DN}
 \le12+24\log2+\tfrac92\log\beta
 \le36+\tfrac92\log\beta\le40+9\log\beta .
$$
Here $\log 2=\int_1^2 du/u\le1$. This proves the energy input to Proposition F with room in both constants. [Row 2218, lines 119–126](cmte-wilsonsew-fable.md#L119)

**PROVED (counting the spatial terms).** For any $k$ unit quaternions, the same triangle inequality followed by Cauchy–Schwarz gives $e(q_1\cdots q_k)\le k\sum_i e(q_i)$, also for inverse links since $e(q^{-1})=e(q)$. Define $P^\mu_{x,h}=B_\mu(x,h)B_\mu(x,h+1)^{-1}$ and $S_\mu(t)=\sum_x\sum_{h<t}e(P^\mu_{x,h})$ with $0\le h<t$. The time product in increasing order telescopes to $B_\mu(x,t)^{-1}$ at the flat starting wall. Therefore $\sum_x e(B_\mu(x,t))\le tS_\mu(t)$ configuration by configuration.

The $v,w$ of item 2 satisfy $v\cdot w\le(|v|^2+|w|^2)/2\le e(Q)+e(E)$ because $|\operatorname{Im}q|^2=e(q)(1+\operatorname{Re}q)$. In $Q$ two of the three links have direction $s$ and one has direction $j$. The single link in $E$ has direction $j$. Summing over periodic $x$ removes the shifts in their base points. At a fixed $t,j$ this bounds $\sum_x v\cdot w$ by $t[6S_s(t)+4S_j(t)]$. The two choices of $j$ give at most $12t\sum_\mu S_\mu(t)\le12tS$ in total.

**PROVED (height factor).** For $c_t=1-t/D$, reflection $t\mapsto D-t$ gives $2\sum t(D-t)^2=D\sum t(D-t)$ over $1\le t<D$. The last sum counts the triples $0\le i<t<j\le D$ by their middle element and equals $\binom{D+1}{3}$. Thus $\sum_{1\le t<D} t c_t^2=(D^2-1)/12$, including the empty sum at $D=1$. The kernel certificate below proves this same identity for all heights by a polynomial finite difference.

In the axis-averaged formula of item 2 the time part contributes $\beta\bar m_D(\mathbf1)$ to $H$, with $\bar m_D(\mathbf1)=(DN)^{-1}\sum_{\rm time}\mathbb E_\beta\operatorname{Re}P_{x,t}$. The spatial part is bounded by $(8\beta D/(3N))\,12\,\mathbb E_\beta S\,\sum_{1\le t<D} t c_t^2$. Discarding the subtracted score variance gives
$$
 H(D)\le\beta\bar m_D(\mathbf1)+\frac83D^2(D^2-1)(9\log\beta+40)
       \le\beta+\frac83D^2(D^2-1)(9\log\beta+40).
$$
All spatial counts were made before taking the expectation. The constant is uniform in $n$. [Row 2218, lines 130–136](cmte-wilsonsew-fable.md#L130)

## 5. Exact variance at a fixed cut and the scope of matched pins — HOLDS

**PROVED (conditional variances and gains).** In the original link variables write $x$ for the variables strictly below the cut, $z$ for its spatial links and $y$ for the remaining free variables. The split action gives the zero-source joint law $P(dz)\mu_z(dx)\nu_z(dy)$. The raw wall score $J$ depends only on $(x,z)$. By item 1, $\mathbb E[J\mid z,y]=\int J\,d\mu_z=0$. Thus $\operatorname{Var}_{bd}J=\mathbb E_P\operatorname{Var}_{d,z}J$, with no variance of a conditional mean.

If $V$ has velocity only in $x$, differentiating its coefficients and the density in the $x$ directions gives exactly $\delta_V=\operatorname{div}_x V+V A^{\rm low}$. This is the weighted divergence in $\mu_z$ with $(z,y)$ held as parameters. Define $G(V)=2\mathbb E[VJ]-\mathbb E[\delta_V^2]$ and $r(V)=\mathbb E[(J+\delta_V)^2]$. Integration by parts gives $G+r=\operatorname{Var}J$. Conditioning the two terms in $G$ and the square in $r$ separately gives
$$
 G_{bd}(V)=\int P(dz)\nu_z(dy)\,G_{d,z}(V_{z,y}),\qquad
 r_{bd}(V)=\int P(dz)\nu_z(dy)\,r_{d,z}(V_{z,y}).
$$
This also specifies the outer expectation when the coefficients of $V$ depend on upper links. [Row 2218, lines 215–223](cmte-wilsonsew-fable.md#L215)

**PROVED (an exact response exists).** Choose a unit imaginary $Y\perp X$. Let $L_Y$ generate simultaneous left translation by $e^{aY}$ on all first-layer temporal links in the original variables. This field moves only lower variables, including for $d=1$. Its flow preserves Haar volume and the zero-source action at every prescribed $z$, so $\delta_{L_Y}=0$. Along the flow each $P_x$ in the raw score is conjugated by $e^{aY}$. The double commutator from item 2 and $X\perp Y$ give $L_Y^2J=-4J$. Consequently the smooth field
$$
 V_*=\tfrac14(L_Y J)L_Y,\qquad
 \delta_{V_*}=\tfrac14 L_Y^2J=-J
$$
has zero residual at every pin. It attains the full variance in $G$, including in the sewn slab. Exactness is a property of the chosen response. For example, $V=0$ fixes the cut and has residual $\operatorname{Var}J$. At $d=2$ and a flat pin, take first-layer temporal links one and all level-one $s$-links equal to $e^{aX}$ with $0<a<\pi$. Then $J=\beta N\sin a$. Positivity of the density and continuity give a strictly positive second moment, while its mean is zero.

**PROVED (what cancels).** At pin $z$, the bare negative second action derivative has mean $B(z)=\beta\sum_x\mathbb E_z\operatorname{Re}P_x$. Thus $u_d(z)=C(z)-r(z)$ where $C(z)=B(z)-G_{d,z}(V_z)$ for any chosen lower response. Use the same definitions for an individually chosen flat-pin response and, if upper parameters are present, take their conditional average. Item 1 then yields
$$
 H(d)-H(bd)
 =\frac dN\{C(\mathbf1)-b\mathbb E_PC(z)\}
  -\frac dN\{r(\mathbf1)-b\mathbb E_Pr(z)\}.
$$
The flat residual is subtracted and the pin-averaged residual is added. Even with $r=0$ at every pin, this reduces to $(d/N)[u_d(\mathbf1)-b\mathbb E_P u_d(z)]$. Its sign requires a flat-versus-rough estimate. At the common parent normalization the *matched* difference has mean $(bd/N)\mathbb E_P[u_d(z)-\mathbb E_Pu_d]=0$. The two physical stiffnesses have different normalizations and the short slab has a prescribed flat pin. [Row 2218, lines 220–225](cmte-wilsonsew-fable.md#L220)

**PROVED (scope).** Matching the same lower-slab response fibre by fibre against its own average under the same pin law cannot supply a strictly positive average gain, even when its coefficients depend on the entire configuration. This leaves open quantitative comparisons of flat and rough pins, different trial fields or pin laws with independent estimates, and responses with velocity on the cut or on upper links, which lie outside the lower-only divergence identity.

**PROVED (the other identities labelled proved in §7).** For a general full-slab field let $\bar V(z)=\mathbb E[V_{\rm cut}\mid z]$ and $p(z)$ be the cut density relative to Haar. For smooth $f(z)$, integration by parts first on the full slab and then on the cut gives $\mathbb E[f\delta_V]=-\mathbb E_P[\bar V f]=\mathbb E_P[f(\operatorname{div}_{\rm Haar}\bar V+\bar V\log p)]$. This identifies $\mathbb E[\delta_V\mid z]$ and conditional Jensen gives $\mathbb E[\delta_V^2]\ge\mathbb E_P[(\mathbb E[\delta_V\mid z])^2]$. Holding the **projected cut field** $\bar V$ fixed when $p$ changes to $p'$ changes its weighted divergence by $\bar V\log(p'/p)$. Substituting the two products of kernels gives exactly the sum of log-ratio derivatives in row 2218. Each kernel derivative $\bar V\log k$ is the conditional average of $\bar V A$ by differentiating its defining integral, including its spatial half weight. Reprojecting a full field under a different law can also change $\bar V$. [Row 2218, lines 231–237](cmte-wilsonsew-fable.md#L231)

**CHECKED by OpenAI Codex (interface formula only).** Yes. Substituting $D=b^2d$, $t=bd$, $c_t=1-1/b$ into item 2 gives the score and direct terms in line 241, with $E=G_x(bd)z_j(x)G_{x+j}(bd)^{-1}$. [Row 2218, lines 240–242](cmte-wilsonsew-fable.md#L240)

## Kernel record and limits of the check

**CHECKED by the Lean 4.36.0 kernel.** The certificate `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteg-checktwist/TwistCheck.lean` imports only `Init`. It verifies the colour algebra over a commutative ring, the denominator-cleared numerical inequalities over natural numbers, and $12\sum_{t=0}^{D-1}t(D-t)^2=D^2(D^2-1)$ for every natural $D$ over the integers. The source SHA-256 is `e952335252d59b52cd14979769dca1f81fa8de5eb2a6b4187e95deffbec7e468`. The integral identities and inequalities have written proofs above.

**CHECKED by OpenAI Codex (replay).** The SSH alias failed to resolve from the assigned checkout, which was already on the Mac mini. The checker ran directly there in the assigned `r2228` replay folder on the SSD. Free memory was 64% before launch. Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, exited 0 with `lean -j1 -M 4000 TwistCheck.lean`. The complete checker output is reproduced verbatim from `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteg-checktwist/lean-output.txt`.

```text
'TwistCheck2228.spatialFirst' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwistCheck2228.spatialSecond' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwistCheck2228.threeAxes' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwistCheck2228.ceilingConstants' does not depend on any axioms
'TwistCheck2228.primitiveStep' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwistCheck2228.prefixIdentity' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwistCheck2228.profileSum' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**CHECKED scope.** All five requested steps were checked. The numerical sections 5, 6, 8 and 9 and the estimates and further conclusions labelled ARGUED in §7 were skipped as directed. The §7 interface check covers only its displayed formula.

RESULT: 1 HOLDS (SU(2) stationarity and U(1) variance correction) | 2 HOLDS (transported twist and Abelian ceiling) | 3 HOLDS (signed residual) | 4 HOLDS (uniform ceiling) | 5 HOLDS (attainable cut-fixing variance and matched-pin averaging in the stated scope) | first failing step: none | first unproved step within scope: none.
