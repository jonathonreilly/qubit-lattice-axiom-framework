# PS224. Removing the local Wilson square against exterior tests

27 December 2026 UTC. Same-family working argument. Independent verification open. [PS224b](physical224b.md) extends the range further.

## 1. Result and scope

Use [PS223 §1](physical223.md) and the notation and inputs of [PS223a](physical223a.md). At each sufficiently large fixed $\beta$ take a translation-invariant Gibbs law for isotropic pure SU(2) in four dimensions with probability Haar and density locally proportional to $\exp[-\beta\sum_p(1-q_p)]$, $q_p=\operatorname{Tr}(U_p)/2$. For a periodic vacuum take the stationary time limit then a local spatial limit before refinement. Keep gauge invariance, local Haar identities, uniform fixed moments of $|1-U_p|/\epsilon$ for $\epsilon=\beta^{-1/2}$, and the reflected sign for nonlinear rooted upper components in every needed direction. The spectral and ordered-space assertions require the positive time representation and site and bond reflection positivity for the words as there. Use the same law for all means and invariant subtractions.

Put
$$
 R=\lfloor\beta^{8/31}\rfloor,\qquad h=\lfloor R^{5/16}\rfloor,\qquad
 v=\epsilon\sqrt R\le R^{-23/16},\qquad \rho=Rv\le R^{-7/16}.
$$
Take $k\ge2$ fixed centered readings of $h_0(x)=(\beta/24)\sum_{p\ni x}(1-q_p)$ or its magnetic sublist with the same coefficient. At mutual sup distances in $[ct,Ct]$, $0<c<C$ fixed, $1\le t\le R$, their moment differs from the free lattice Wick moment of PS223a §1 by at most
$$
          C_k t^{-4k}\big((t/R)^2+R^{-3/16}\big).                  \tag{1}
$$
Individual faces with coefficient $\beta$ also work. The gain over $R_0=\lfloor\beta^{1/4}\rfloor$ comes from a second summed Haar identity and a local projection before taking norms of the quadratic and quartic corrections. In particular, the error $\epsilon^2$ by itself can exceed $R^{-4}$.

The power here exceeds the $0.250025$ of [MC106 (1)](match106.md) for these readings. MC106 treats more general local functions and uses additional raw full-plane and growing rectangle inputs. Neither power reaches $\beta_m\asymp\log m$.

## 2. Initial bounds and the common tree

Use $O_p$ in every fixed finite $L^p$, allowing constants for fixed multiples of the chart size and finitely many enlargements. Keep the PS223a coordinate trees, rooted face components $F_i^a$, rooted links $V$, $K(x)=(1+|x|)^{-3}$, $P=dd^*\Delta^{-1}$ diagonal in color and tests $u_s$ of size $s$ with weights bounded by $Cs^{-4}$ in a cube of radius $Cs$. Suppress fixed shifts and separate the finitely many orientations and colors. For a compact cutoff $r$ write $X_i=F(a_r^i)$, $N_i$ for the exact force and cube remainder and $H_i=X_i+N_i$. The identity [PS223 (6)](physical223.md) is
$$
 E[F_i^a Y]=E[H_i^aY]+E[D_i^aY],\qquad
 D_i^a=\epsilon\sum_e v_{i,e}\partial_{e,a},\quad
 |v_{i,e}|\le CK(e-i).
$$
Here $v_{i,e}$ are the compact edge coefficients and $\partial_{e,a}$ uses the rooted tail generator. Unless a cutoff is specified in an estimate of a norm, auxiliary derivatives can use $l=\lfloor\delta R\rfloor$ with fixed small $\delta>0$.

We first obtain
$$
 V-1=O_p(\epsilon\sqrt d),\quad N_i=O_p(v),\quad
 F(u_s)=O_p(s^{-2}+v).                                               \tag{2}
$$
The first bound is for a link whose peeling segments have lengths at most $d\le CR$, $d\ge1$. The second holds for every allowed cutoff up to $R$. Here and below a common coordinate tree on the larger box can be restricted to any smaller set of marks.

For the start, use PS223a §9 on blocks of length $d_0=\lfloor R^{5/8}\rfloor\ll R_0$. On a small tree a segment sum with bounded deterministic weights costs $O_p(\sqrt{d_0})$. On the large tree first use $V-1=O_p(\epsilon R)$. Transferring one block with one common rotation as in that section costs $O_p(d_0^2\epsilon R)=O_p(\sqrt{d_0})$. A whole segment thus costs $O_p(R^{11/16})$. The linear link expansion of [PS221 §3](matching221.md) with remainder $O_p(\epsilon^2R^2)$ now gives $V-1=O_p(v_1)$ for $v_1=R^{-20/16}$.

The rough bound in PS223a (3) applies with $B=Rv_1=R^{-4/16}$. For clarity, the derivative needed in its power inequality is in the **same** color. The frame term vanishes, and by PS223a (13) the remaining point error against the incidence is $O_p(v_1^2 K(i-j))$. Indeed the longitudinal dot error is quadratic and the cross term requires a perpendicular mismatch. The two size-$s$ tests therefore cost $O_p(s^{-4}+v_1^2s^{-3})=O_p(s^{-4})$ since $Rv_1^2\le1$. This avoids using $\epsilon R^2\le1$.

With $V-1=O_p(w)$ for $w=v_1$ or $v$, one step of PS223a (6)–(9) bounds a point $N$ by
$$
 O_p\left(Rw B + R\epsilon w +
              \sqrt{w^2+R(w^3+\epsilon w^2)}\right).
$$
Indeed the exact coefficient and chosen-color derivative in that calculation cost $w$ and $\epsilon w W_{ij}$, respectively, and PS223a (5) applies. The dyadic transfer of PS223 §3 costs $O_p(w(1+RB))$ by summing $sw(s^{-2}+B)$. Thus the reflected absorption in PS223a (3) permits $B=R^{-8/16}$ after one step at $v_1$. Now PS223a (4) bounds every length-$d$ segment by $O_p(\sqrt d)$ since $d(B+\sqrt{v_1})\le C\sqrt d$. The link expansion with error $O_p(\epsilon^2d^2)$ yields the first bound of (2). At $w=v$ each step allows $B$ to be replaced by $v+\rho B$ up to fixed constants, proving (2) after finitely many steps. This uses fixed moment orders only, increased finitely often for Hölder. In particular $H_i=O_p(v)$ at cutoff $l$.

## 3. A second summed identity

We give the estimates for the common tree and the final change of tree together. Write $S$ for a bound at all fixed moment orders on size-comparable-to-$R$ tests, meaning any fixed positive ratio and bounded test constants. Initially $S=v$. For $R^{7/8}\le t\le R$ we claim
$$
 \begin{split}
 N(u_t),\quad F'(u_t)-A_* F(u_t)&=O_p(v/t+\rho S+R^{-33/16}),\\
 N_{\rm far}&=O_p(\epsilon h^{-1/2}+\rho S+R^{-33/16}).              \tag{3}
 \end{split}
$$
Here $A_i=\operatorname{Ad}_{G'_iG_i^{-1}}$ is the change of frame and $*$ is the center of the test. In the second line use a tree rooted at its mark $x$, with $N_{\rm far}$ the part of $N_x$ on equation sites farther than $h$ from $x$. The cutoff defining $N$ may be any allowed one up to $R$.

Each expression is a bounded sum of
$$
 Z=\sum_i g_i F_i^a,\quad g_i=w_i b_i,\quad
 |w_i|\le C(\tau+|i-x|)^{-3},\quad
 b_i=O_p(v),\qquad \sum_i|w_i|\le CR.
$$
Use $\tau=t$ in the first line and $h$ in the second. For $N$ these are the exact terms of PS223a (6), with $b_i=O_p(\epsilon\sqrt{1+|i-x|})$ at the rooted mark. For transfer take $w_i=t u_i$ and $b_i$ one component of $(A_i-A_*)e_a/t$. Neighboring relative frames differ by $O_p(v)$ by the link identity. Hence this choice gives the same bound on $b_i$ and $\sum|w_i|\le Ct$.

Use $W_{ij}$ of PS223a (5), including the paths of both trees to $i$ and $*$ when needed. It is majorized by boundedly many direct $K$ terms and sums of $K(e-j)$ on coordinate paths of boundedly many runs. The derivatives of $b_i$ in arbitrary color cost $O_p(\epsilon W_{ij})$. In color $a$ they cost
$$
 D_j^a b_i=
 \begin{cases}
 O_p(\epsilon v W_{ij}) &\text{for }N,\\
 O_p(\epsilon\rho W_{ij}/t)&\text{for transfer}.
 \end{cases}                                                       \tag{4}
$$
The first bound is PS223a (7). For the second, differentiating $G_i^{-1}$ gives no contribution on $e_a$. An insertion along $G'_i$ at an edge with positive-link tail $y$ acts on $A_i e_a$ by the commutator with $\pm A_y e_a$, times the edge coefficient and $\epsilon$. This also holds on an inverse traversal by inserting after the inverse. Subtract $A_i e_a$ in the commutator. The difference costs $O_p(Rv)$ by neighboring frames. Apply the same calculation at $*$.

For all these weights, with $T_j=\sum_i |w_i|K(j-i)$, one has
$$
 \begin{gathered}
 T_j\le C(\tau+|j-x|)^{-2},\qquad
 \sum_i |w_i|W_{ji}\le C/\tau,\qquad \sum_i |w_i|T_i\le C,\\
 \sum_j T_j\le CR^2,\qquad \sum_j T_j^2\le C\log(2R),\qquad
 \sum_j T_j W_{ij}\le C\log(2R).                                   \tag{5}
 \end{gathered}
$$
Sums involving $T$ are restricted to the enlarged chart. For the first bound split into distances below half $|j-x|$ at either center and the remaining dyadic shells, using the scale $\tau$ instead when $|j-x|\le 2\tau$. The same split gives $K*T\le C(1+|\cdot-x|)^{-1}$. Sum these two convolution bounds along each path for the two $W$ estimates. The others follow by shell counting.

For even $p\ge2$ use PS223a (8), bounding $\|Z\|_p$ by $\|L_1\|_p+\sqrt{(p-1)\|L_2\|_{p/2}}$ where
$$
 L_1=\sum_i(g_iH_i^a+D_i^a g_i),\qquad
 L_2=\sum_{ij} g_i(g_jD_i^a F_j^a+(D_i^a g_j)F_j^a).
$$
The differentiated part of $L_1$ costs $O_p(\epsilon\rho)$ by (4), and $\sum_i g_i X_i^a=O_p(\rho S)$. The first part of $L_2$ costs
$$
 O_p\left(\sum_i |w_i|^2\|b_i\|_{2p}^2+v^4\right).
$$
Use the bounded deterministic $\ell^2$ operator $P-P*a_l$ pointwise on the random coefficients, then the longitudinal error $O_p(v^2K(j-i))$ and (5). The sum of squares is $O(v^2/t^2)$ for either size-$t$ test. For the tail it is $O(\epsilon^2/h)$ by summing $K^2(1+|i-x|)$ outside $h$. The other part of $L_2$ costs $O_p(\epsilon v^2 R/\tau)$ by (4)–(5), using $\sum |w_j|\le Ct$ for transfer. Its largest order is $R^{-66/16}$.

It remains to bound $\sum_i g_i N_i^a$. Bounding the factors separately would cost $Rv^2$, larger than $R^{-2}$. Expand $N_i$ on this same tree by PS223a (6), separating each orientation, shift and selected field color $d$. The resulting sums have form
$$
 Z'=\sum_j g'_j F_j^d,\qquad
 g'_j=c_j\sum_i k_{ji}w_i b_i,\qquad |k_{ji}|\le CK(j-i).
$$
The equation coefficient $c_j$ depends on its own site, independently of the center $i$ of the Green weight. It has the first bound of (4) in color $d$. In particular $g'_j=O_p(v^2 T_j)$. Use the same power inequality on $Z'$. The $H$ part of $L'_1$ costs $O_p(v^3R^2)$. Differentiation of $c_j$ costs $O_p(\epsilon v^2 R^2)$ in the sum. Differentiation of $b_i$ costs $O_p(\epsilon v R)$ by the arbitrary-color bound and $\sum_j K(j-i)W_{ij}\le C$.

The field derivative in $L'_2$ costs $O_p((v^4+v^6 R^2)\log(2R))$ by the deterministic operator, longitudinal error and (5). For the coefficient derivative use
$$
 D_l^d g'_j=O_p\left(\epsilon v\sum_i |w_i| K(j-i)(W_{jl}+W_{il})\right).
$$
Multiplying by $g'_l F_j^d$ and summing first over $l$ costs $O_p(\epsilon v^3 R^2\log(2R))$ by (5). Its square root is $O(R^{-34/16}\sqrt{\log(2R)})$. All terms give $Z'=O_p(R^{-33/16})$, proving (3).

## 4. Smooth comparison

At size comparable to $R$, use the first line of (3) in the proof of PS223a (3) in place of the point residual and the dyadic transfer. It permits
$$
                         S_{\rm new}=R^{-2}+\rho S
$$
up to fixed constants. Indeed at $l=\lfloor\delta R\rfloor$ let $M$ be the norm of the component in the reflected sign test. The reflected difference $W$ has $M\le C_p\|W\|_p$. Translates have norm at most $3M+C_{p,\delta}(v/l+\rho S+R^{-33/16})$ after the common rotation. The translated cutoff kernels at radius $R$ differ in first norm by $O(\delta)$. Thus the smoothed part in the equation for $W$ costs $C_p\delta M+O_{p,\delta}(R^{-2}+\rho S)$, the averaged residual has the latter order and the same-color derivative costs $O_{p,\delta}(R^{-4})$. Absorb for small fixed $\delta$. The power inequality for any other size-$s$ average, $R^{7/8}\le s\le R$, uses this bound on the translated $l$ averages and (3). Starting with $S=v$, two improvements suffice. We obtain
$$
 \begin{gathered}
 F(u_t)=O_p(t^{-2}),\qquad H(u_t)=O_p(R^{-2}),\qquad
 F'(u_t)-A_* F(u_t)=O_p(R^{-2}),\\
 N_{\rm far}=O_p(R^{-33/16}),\qquad
 D_{u_t}F(u'_t)=P(u_t,u'_t)+O_p(R^{-2}t^{-2}).                     \tag{6}
 \end{gathered}
$$
Use cutoff $l$ for $H$ and the derivative. To see the last estimate in mixed colors, the direct error costs $O_p(vt^{-3})$. In the frame term $D_{u_t}G_i=\epsilon c_i e_a G_i$ the path coefficient $c_i$ is deterministic and $|c_i|\le Ct^{-2}$ by summing the smoothed edge bound along the path. Thus the frame commutator costs $O_p(\epsilon t^{-4})$ by the first bound on arbitrary size-$t$ tests. The removed free pair costs $O(R^{-2}t^{-2})$ by second norms. This proves (6). The induction of PS223a (11) now compares products of $n$ smooth components with the free Gaussian products up to $O_n(R^{-2}t^{-2(n-1)})$.

## 5. The local projection

Take $R^{7/8}\le t\le R$. Use a different chart for each marked face, rooted at that face, with cutoff $r=\lfloor c't\rfloor$, $c'$ so small that all supports, incident plaquettes and paths remain disjoint between marks, also after the fixed enlargements in this section. For a scalar $L$ write $L\equiv L'$ if $E[LY]=E[L'Y]$ for every smooth test supported outside the enlarged chart. This equality passes to the mean. Inserting a further factor from inside the chart is not licensed by it. All local identities below have support of radius $O(r)$, even when larger charts were used to prove norms.

Fix one output color $b$, suppress the mark, and write $D=D_{\rm mark}^b$. The two exact identities of PS223 (6),(13) give
$$
 (F^b)^2\equiv (X^b+N^b)^2+D(F^b+X^b+N^b)
                =(X^b+N^b)^2+2DF^b-D^2 S_{\rm loc}.               \tag{7}
$$
Indeed $X^b+N^b=F^b-D S_{\rm loc}$ identically, taking $S_{\rm loc}$ to contain all incident action terms. In $D^2 S_{\rm loc}$ the tail generators have zero derivative by PS223a §8.

Write $N^b=N_{\rm near}+N_{\rm far}$ with the split of (3). The near part is $O_p(\epsilon)$. To see this use the first power inequality in §3 with $w_i$ cut off to $|i-x|\le h$, $\sum |w_i|\le Ch$, $b_i=O_p(\epsilon\sqrt{1+|i-x|})$ and just $H_i=O_p(v)$. Its first coefficient costs $O_p(\epsilon h^{3/2}v+\epsilon v h)$ and the second $O_p(\epsilon^2+v^4+\epsilon v^2h)$ by (4)–(5) at $\tau=1$. Hence the square in (7) may discard $N_{\rm far}$ at cost
$$
 O_p\big((t^{-2}+\epsilon)R^{-33/16}\big)=O_p(R^{-2}t^{-2}).
$$
For the near part use the first-order cube and force expansion of PS221 §3:
$$
 N_{\rm near}=\epsilon Q_b(F)+O_p(\epsilon^2 h^3).
$$
The quadratic $Q_b$ has coefficient first norm at most $Ch^2$, with **different colors in each pair**. This follows from the transported commutator and the two-imaginary-factor cross product. Each local segment has length $O(h)$ and the Green first norm is $O(h)$. The error is the second-order local cost $\epsilon^2 h^2$ summed against the same weights. In particular $\epsilon Q_b=O_p(\epsilon)$ by the near-part estimate.

For the derivative in (7) its value at identity is a constant $c_b$. We claim
$$
  2DF^b-D^2S_{\rm loc}
      =c_b+\epsilon^2 B_b(F)+O_p(\epsilon^2/h+\epsilon^3h^3),         \tag{8}
$$
where $B_b$ is quadratic with coefficient first norm $O(h^2)$ in the near chart. In the Hessian an incident pair carries the product of two edge weights, bounded by $CK(i-x)^2$. Its departure from the flat value is $O_p(\epsilon^2(1+|i-x|))$ before these weights by the frozen-generator calculation of PS223a §8. The tail sum is $O_p(\epsilon^2/h)$. For the remaining terms each prefix is a product of $O(h)$ rooted faces or inverses. In the near chart use
$$
                    q=1-\epsilon^2 |F|^2/2+O_p(\epsilon^4).
$$
This follows exactly from $1-q=(\epsilon^2|F|^2+(1-q)^2)/2$. Expand the products through degree two with error $O_p(\epsilon^3h^3)$ by telescoping three chord differences, as in [PS221a](matching221_extra.md). The coefficient first norms at degrees one and two cost $O(h)$ and $O(h^2)$. For the Hessian, the two unsigned transported generators are unit vectors initially both $e_b$. Their dot product has no linear term, and their cross product multiplies the imaginary face. For $DF^b$ the same fact holds with one generator fixed at $e_b$ and there is no frame term. This leaves only the quadratic and the stated error since $\sum K^2<\infty$. This verifies (8) without differentiating a truncated expansion of $N$.

The additional scalar correction is exactly $\epsilon^{-2}(1-q)^2/2=\epsilon^2 |F|^4/8+O_p(\epsilon^4)$ on top of $|F|^2/2$. Thus after summing colors with factor $1/2$, the action $\beta(1-q)$ has a representative
$$
 c+\tfrac12|X|^2+\epsilon\sum_b X^b Q_b(F)+\epsilon^2 B(F)
                              +O_p(R^{-2}t^{-2}),                   \tag{9}
$$
where $B$ has degrees two and four with coefficient first norm $O(h^4)$. Here $B$ includes the near squares $Q_b^2/2$. The errors in obtaining (9) are bounded by (8), the discarded tail cost and $O_p((t^{-2}+\epsilon)\epsilon^2 h^3+\epsilon^4)$.

Now project the last two explicit corrections **before taking their norms**. For every point in these polynomials use the identity of §2 on the marked tree at cutoff $r$:
$$
 H_i=O_p(v),\qquad D_i^a F_j^d=P_{ij}^{ad}+O_p(v),\qquad
 D_i^a X^b=O_p(t^{-3}+\epsilon t^{-2}).
$$
The first bound uses (2),(6) and $t^{-2}\le v$ up to constants. In the second the removed pair costs $O(t^{-2})$ by second norms, with direct error $O_p(v)$ and frame error $O_p(\epsilon)$ by path summability. In the third the direct bound is the $K$ average. The deterministic point path coefficient is bounded, so (6) controls the commutator as a weighted smooth average.

In a point product of degree at most four, use the identity on one factor. Keep the $H$ term and all derivative errors in the local representative. Recur only on the remaining point products multiplying deterministic pairs. Thus the product is equivalent to its free mean plus a local $O_p(v)$ by Hölder, including coincidences. It follows that $\epsilon^2 B$ is equivalent to a constant plus $O_p(\epsilon^2 h^4 v)=O_p(R^{-4})$. For each monomial $X^b F_i^a F_j^d$ of the other correction, apply the identity once to $F_i^a$ keeping $X^b$ inside the derivative. The free pair is zero since $a\ne d$. The entire correction therefore has a representative of order
$$
 O_p\big(\epsilon h^2(vt^{-2}+t^{-3}+\epsilon t^{-2})\big)
                                  =O_p(R^{-2}t^{-2}).
$$
This proves
$$
 \boxed{\displaystyle
 \beta(1-q)-E[\beta(1-q)]\ \equiv\
 \tfrac12(|X|^2-E|X|^2)+O_p(R^{-2}t^{-2}).}                         \tag{10}
$$
The remainder is a smooth local function in the enlarged marked chart. In particular (10) bounds the conditional projection error onto its exterior by $L^p$ contraction, using density of smooth cylinders. It is not a small random-norm difference for the bare observable.

## 6. Products, physical scale and checks

Use (10) successively on disjoint charts. Each replacement has norm $O_p(t^{-4})$. Once all replacements are made, use (6) for transfer to one common tree. The rotation disappears in the squared length and the error is $O_p(R^{-2}t^{-2})$ per reading. Hölder and the smooth recursion in §4 now give error $O_k(t^{-4k}(t/R)^2)$. Centering removes the within-reading free pairs. Each crossing pair is exactly the point pair since $a_r=\delta_0-\Delta b_r$, $P\Delta=dd^*$ is local, and the supports are disjoint. Sum with the actual coefficients $1/24$ and bounded shifts. For $t<R^{7/8}$ apply PS223a §9 at $R_0\asymp R^{31/32}$, where $(t/R_0)^2+R_0^{-3/2}t=O(R^{-3/16})$. This proves (1).

For either scalar return the atom at one is at most $C(R)=O(R^{-8})$. With the spectral hypotheses the argument of PS223a §7 gives (14) there at the new $R$. Indeed after subtracting this atom the relative errors at $\lfloor c_*R\rfloor$ and twice this lag are $O(c_*^2+c_*^8)+o(1)$, with nonzero free coefficients $1/(4\pi^4)$ and $1/(8\pi^4)$ for the full and magnetic readings respectively. Fix $c_*$ small first, then use log convexity. With the additional information inputs of [PS223, final section](physical223.md#consequence-for-information-bounds) the same argument at the first five multiples gives its one-step lower with the new $R$, since the free second differences are strictly positive.

If $m\to\infty$, $m=o(R)$, (1) gives the same nonzero separated free Wick moments for the $m^4$ times centered readings as in PS223a §7. With the stated reflection hypotheses the ordered words of these readings have a simple time vacuum and zero centered edge. This uses the same continuity away from contacts, contraction and Wick clustering argument, with the nonzero one-insertion return proportional to $(2s+t)^{-8}$ for an insertion at $s>0$. This statement concerns the indicated scalar space. The ratio lower $\exp(-Km/R)$ still allows a vanishing ratio at logarithmic running. A nontrivial total interacting identification, unselected uniqueness there and its physical gap remain open.

**Prior work and decision.** Compared PS223a, MC106 §§1–2 and [PS222b §3](physical222b.md). A default-branch search for “Wilson exterior Wick” returned no result. Open PR searches for “Wilson” and “Yang-Mills” included #10114, #10132, #10133 and #10135. No proof from them is used in this extension. A targeted search on weak-coupling SU(2) Gaussian comparison led to Sourav Chatterjee, [arXiv:2401.10507v4](https://arxiv.org/pdf/2401.10507), Theorem 3.2 and Lemma 5.9, especially (5.7), (5.11)–(5.12). The theorem takes a unitary-gauge Yang–Mills–Higgs periodic weak limit, lattice spacing $a$, $\alpha g=ca$ and $g=O(a^{50d})$. The box proof compares conditional densities on a small-field event with boundary constraint (5.7), keeping a Gaussian tail and the normalization loss in (5.12). The Proca coefficient there is $\alpha^2g^2/2$. That method of controlling both interior and boundary errors motivates testing the exterior here. No such mass term, conditional total variation estimate, or field event is assumed. All estimates in (10) use the original pure Wilson law.

The [finite controls](physical224.py) test exponent accounting, the need for a second summed estimate and the local projection including the differentiated smooth factor, and the relative rotation on rational quaternions. The rotation control initially used conjugation in place of negation on a product with nonzero real part. That assertion failed. The control now subtracts all four components in the commutator. The Gaussian quadrature was extended from degree five to seven so it integrates both sides of the fourth-product check separately, including their common degree-six term. These tests do not verify the analytic estimates or continuum claims. At this choice of $h$ the coefficient derivative in the tail of (3) can use the full allowed cost after multiplication by $\epsilon$. [PS224b](physical224b.md) keeps the local distances in that derivative. The physical return ratio on one law remains a separate obligation.
