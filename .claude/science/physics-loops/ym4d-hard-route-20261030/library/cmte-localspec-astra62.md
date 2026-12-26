# Local Wilson spectral measures at calibrated mesh

Row 2216. Source revision `5ba0efaaf5b8411d2373886ceab34052ad7045c2`. All repository citations refer to this revision.

**PROVED below.** For the smeared scalar plaquette energy and one scalar–tensor word, (9) bounds the difference between the reflected fine correlation and a covariance of two localized conditional means. At all sufficiently fine release cutoffs this difference decays at any prescribed physical rate, at every integer separation. The remaining covariance is taken in the Wilson marginal on the retained links. **ARGUED, open.** Its long-time bound (15) is the first unproved estimate, already for the scalar. The assignment is recorded in `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md:2299`.

## State, insertions and mirrors

**CITED** (choice of state and unit). Fix admissible odd $L$, a reference torus parameter $M$ and a reference level specified by $g_0$ in the range of the fixed-observable release. Use one set of its witnesses $K_j,\nu_j,S$. Write $a=L^{-K_j}$, $\nu_a=\nu_j$ and $\beta_a=g_j^{-2}$, where $g_j$ is the least positive calibrated coupling at that cutoff. Lengths are in the coordinates of the fixed reference observable. In these units one time step is $a$. The *same* $\nu_j$ is used for all insertions. It is the infinite-volume weak limit along its defining periodic Wilson volume sequence at that fixed $(a,\beta_a)$. We work in this state, including any phase mixture it carries. We take the unbounded-time test there, before any continuum limit. `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean:150–151,296–317,331–340` and `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3.lean:6026–6053`.

**PROVED** (two test words). Number the axes $1,2,3,4$, with 4 time. Put $\chi(U)=\operatorname{Re}\operatorname{tr}(U)/2$, $q_p=1-\chi(U_p)$. Unitarity gives $|\chi|\le1$. For a real test $f$ use the released scalar

$$
 S_a(f)=\sum_{p} f(c_p)\,[q_p-\nu_a(q_p)] ,
$$

where each geometric square is counted once and $c_p$ is its centre. Take $F_a=S_a(f)$ first. To specify the tests, take a fixed reference length $\ell>0$, $\rho(s)=\exp[-1/(1-s^2)]$ for $|s|<1$ and zero elsewhere. Set $f(\mathbf x,x_4)=\rho(x_4/\ell-2)\prod_{i=1}^3\rho(x_i/\ell)$, and $h(\mathbf x,x_4)=f(\mathbf x,x_4-3\ell)$. Thus the open time bands are $(\ell,3\ell)$ and $(4\ell,6\ell)$. The normalization of the sum for $S_a$ is the release's face-centre sampling. `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage2.lean:25–39` and `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3.lean:3763–3766,3934–3940`.

For the mixed test use the four-plaquette average

$$
 E_{ij}(x)=(4a^4)^{-1}\sum_{\epsilon,\eta=0}^1
 q_{ij}(x-\epsilon a\hat e_i-\eta a\hat e_j),\quad
 D_a(h)=a^4\sum_x h(x)(E_{13}+E_{14}-E_{23}-E_{24})(x).
$$

Take $W_a=S_a(f)[D_a(h)-\nu_a(D_a(h))]$. For either word $B_a=F_a,W_a$, set $B_a^\circ=B_a-\nu_a(B_a)$, including the subtraction for the *whole* product. Compactness gives a bounded cylinder at each fixed $a$. For $2a<\ell$ the two enlarged bands are disjoint and above the link mirror. Time reflection reverses the traversal of a temporal square up to a cyclic change of starting point, and preserves its real trace. It interchanges the two time sides of the average for $E_{14},E_{24}$. Both keep their displayed signs. The reflected factor carries complex conjugation and the reflected temporal order. With these spatially symmetric bumps the $1\leftrightarrow2$ symmetry makes $W_a$ odd. Its reflected autocorrelation contains *two* odd insertions and is a genuine four-field test. These statements follow directly by changing variables in the sums and applying $\chi(U^{-1})=\chi(U)$. The oriented convention is also given in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-stress-astra62.md:9–25`.

## Spectral implication at a fixed cutoff

**PROVED** (one-step transfer). Write $\theta_{\rm link}$ for geometric time reflection in the plane $x_4=-a/2$, so $x_4\mapsto-a-x_4$. Let $\tau_k$ translate the support forward $k$ lattice steps. The link form is $(X,Y)_{\rm link}=\nu_a[\overline{\theta_{\rm link}X}\,Y]$. For positive-time cylinders, translation invariance gives $(\tau_iX,\tau_jY)_{\rm link}=(X,\tau_{i+j}Y)_{\rm link}$. With $b_n=\|\tau_n X\|_{\rm link}$, Cauchy–Schwarz gives $b_n^2\le b_0 b_{2n}$, and boundedness gives $b_n\le\|X\|_\infty$. Iteration yields $b_1\le b_0$, including when $b_0=0$. Thus the shift descends to a symmetric contraction $T_a$ on the completion. Since $\theta_0\tau_1=\theta_{\rm link}$, the form $(X,\tau_1X)_{\rm link}$ is the **site**-reflected norm squared of $\tau_1 X$. Site reflection positivity gives $T_a\ge0$. The constant $\Omega=[1]$ has norm one and $T_a\Omega=\Omega$. This construction uses the Wilson reflection positivity specified in the question.

**PROVED** (support of one word). Set $\psi=[B_a^\circ]_{\rm link}$, orthogonal to $\Omega$ by the subtraction in the same state. The spectral theorem gives

$$
 C_a(k)=\nu_a\big[\overline{\theta_{\rm link} B_a^\circ}\,\tau_k B_a^\circ\big]
 =\langle\psi,T_a^k\psi\rangle
 =\int_{[0,1]}\lambda^k\,d\mu_\psi(\lambda),\qquad
 \mu_\psi(A)=\|\mathbf1_A(T_a)\psi\|^2 .
 \tag{1}
$$

In particular $0\le C_a(k)\le C_a(0)=\|\psi\|^2$ at **every** integer $k\ge0$. Its infinite-time limit is $\|\mathbf1_{\{1\}}(T_a)\psi\|^2$ by dominated convergence. Centering removes the component along the constant without presupposing uniqueness of the vacuum. Lattice symmetry and reflection positivity for the chosen scalar witnesses are used in `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage2.lean:25–39,58–67,254–293`.

Fix a physical $m>0$ and put $r=e^{-ma}$. Suppose $C_a(k_i)\le A_{a,B}r^{k_i}$ for an unbounded increasing sequence and one finite prefactor at this fixed cutoff. For any $s\in(r,1]$,

$$
 0\le\mu_\psi([s,1])\le s^{-k_i}C_a(k_i)
 \le A_{a,B}(r/s)^{k_i}\longrightarrow0 .
$$

A countable union removes $(r,1]$, including continuous spectrum as seen by the word. The endpoint $r$ is allowed. Integrating on $[0,r]$ gives

$$
 C_a(k+d)\le r^d C_a(k),\qquad C_a(k)\le\|\psi\|^2 e^{-mak}
 \quad(k,d\ge0).                                             \tag{2}
$$

This includes a null vector. Conversely (2) supplies the sequence estimate. For a probability measure $\mu$ supported in $[0,r]$, replacing it by $(1-\varepsilon)\mu+\varepsilon\delta_s$ with $0<\varepsilon<1$ and $r<s\le1$ changes each moment on a finite window by at most $\varepsilon$ yet creates spectral weight above $r$. With an unrestricted prefactor any finite list of separations admits an exponential envelope. Fitting an effective mass at two separations, or taking just one long time per changing cutoff, therefore leaves the support question open.

**PROVED** (the release's offset). Write $U_a(s)$ for the covariance reflected in the **site** plane $x_4=0$, followed by a shift of the right word by physical time $s$. Translation of both factors in (1) by one step sends the link reflection to the site reflection and $\tau_{2n}$ to $\tau_{2n+1}$. Hence

$$
 U_a((2n+1)a)=C_a(2n),\qquad U_a(a)=\|\psi\|^2 .
$$

A bound by $A e^{-m(2n+1)a}$ at unbounded $n$ therefore tests the *one-step* threshold $e^{-ma}$, with a factor $e^{-2ma}$ per odd-grid increment. Equation (2) gives $U_a((2(n+d)+1)a)\le e^{-2mad}U_a((2n+1)a)$. Based at $a$, its norm prefactor multiplies $e^{-m(s-a)}$. This is the geometry in `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage2.lean:171–191,241–257,296–303,329–358,420–433`. The same translation gives $U_a((k+1)a)=C_a(k)$ at every integer $k\ge0$.

**PROVED** (uniform scalar prefactor). The site-reflected form also admits the shift contraction by the Cauchy–Schwarz argument above, so $U_a(a)\le U_a(0)$. For a fixed scalar word in the release, $U_a(0)$ converges by the separated reflected moment and the one-word mean. In fact $U_a(a)$ has the same limit. Fix $s_0=L^{-h}$. At every sufficiently fine witness cutoff, $s_0/a$ is an integer and $a\le s_0$. Monotonicity of (1) gives $U_a(0)\ge U_a(a)\ge U_a(s_0)$. Take cutoff limits at the two fixed outer times, then $h\to\infty$, using continuity of the scalar continuum covariance at zero. Thus $C_a(0)$ stays bounded on the scalar sequence even before (15) is proved. `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage2.lean:150–162,544–559`.

## Integrating part of the Wilson field

**PROVED** (sources before decimation). Work at fixed $a$. For the real words above let $A=\theta_{\rm link} B_a^\circ,\ G=\tau_k B_a^\circ$, and write $M_A=\|A\|_\infty,\ M_G=\|G\|_\infty$. Form the fine generating integral $\nu_a(\exp(u A+v G))$ with the centering constants held at their zero-source values. Delete all direction-1 links based at spatial sites $\mathbf n\in\mathbb Z^3$ with $n_2+n_3$ even, at every time. The coarse variable $V$ is the collection of all retained links. Its law is the exact marginal $\pi_a$. For instance a $14$ face on a deleted column contributes $f(c_p)q_p$ to the scalar source *inside* the fine integral and changes the weight of the two successive deleted links when the source is on. For a mixed word the exponential contains the whole product $W_a^\circ$.

Let $Z_V(u,v)=\mathbb E[\exp(uA+vG)\mid V]$. The marked coarse law is $Z_V(u,v)\,d\pi_a/\int Z_V(u,v)\,d\pi_a$. Boundedness allows two derivatives at zero. Since $Z_V(0,0)=1$, differentiating $\log\int Z_V\,d\pi_a$ gives the covariance of the two first derivatives of $\log Z_V$ plus the expectation of its mixed derivative. Thus

$$
 C_a(k)=\operatorname{Cov}_{\pi_a}(f_V,g_V)+
       \mathbb E_{\pi_a}[\operatorname{Cov}(A,G\mid V)],\qquad
 f_V=\mathbb E[A\mid V],\quad g_V=\mathbb E[G\mid V].                \tag{3}
$$

At fixed $V$, $\partial_{uv}\log Z_V|_0=\operatorname{Cov}(A,G\mid V)$. Replacing the marked integral by a product of singly marked integrals loses exactly this response. For a complex word use $A=\overline{\theta_{\rm link}B_a^\circ}$ and take real and imaginary parts.

**PROVED** (the actual conditional law). A spatial $1j$ face for $j=2,3$ has opposite parities at its two direction-1 links. Each $14$ face has both direction-1 links on one time column. All other faces use retained links only. On a deleted column write $x_i=U_1(\mathbf n,i)$. Given the retained links its spatial plaquettes give a positive single-site weight $w_i(x_i)$. Its successive time links have kernel

$$
 K_i(x,y)=\exp\{\beta_a\chi(x\,b_i\,y^{-1}c_i^{-1})\},\qquad
 b_i=U_4(\mathbf n+\hat e_1,i),\quad c_i=U_4(\mathbf n,i).
                                                               \tag{4}
$$

The constant factor $e^{-\beta_a}$ per face cancels from normalized conditionals. There is one such crossing plaquette per column step. No plaquette joins different deleted columns. This follows from the Wilson action with one copy per geometric plaquette. `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Wilson.lean:67–82,108–115,124–126,144–161`.

Here and below finite interiors use the Wilson conditional distribution with the outside links fixed. To see that the specification holds for the particular $\nu_a$, first test its defining identity against bounded continuous cylinder functions of the outside on the approximating tori. In a volume containing the interior and its neighbours without wrap, integration of the interior is the same finite Haar integral in every volume, with a strictly positive continuous partition function of the neighbouring links. The resulting test is again continuous and local. Weak convergence and then the monotone class theorem give the identity for bounded measurable tests. Thus the parity choice is made *after* the infinite-volume limit and requires no even-period assumption on the approximating tori.

**PROVED** (one slab, then the next, with the exterior weight). Fix $V$ and both ends of a finite column interval. Let $H_i(x)$ be the partition function of the part to its right given $x_i=x$, including the coupling to the fixed final endpoint. In the interior

$$
 H_i(x)=\int K_i(x,y)w_{i+1}(y)H_{i+1}(y)\,dy,\qquad
 P_i(x,dy)=\frac{K_i(x,y)w_{i+1}(y)H_{i+1}(y)}{H_i(x)}\,dy .
$$

All link integrals use probability Haar. For a function $b$ on the second future slice, integrating that slice and then the intermediate slice gives exactly

$$
 (P_iP_{i+1}b)(x)=
 \frac{\iint K_i(x,y)w_{i+1}(y)K_{i+1}(y,z)w_{i+2}(z)H_{i+2}(z)b(z)\,dz\,dy}
      {H_i(x)} .                                                   \tag{5}
$$

The positive weight in (5) contains the exterior behind both slabs.

For any two starting points $x,x'$, the ratio of the largest to smallest value of $dP_i(x)/dP_i(x')$ is at most $e^{4\beta_a}$, since $e^{-\beta_a}\le K_i\le e^{\beta_a}$ and both rows have the same $w_{i+1}H_{i+1}$. In general a likelihood ratio in $[l,u]$ of mean one gives total variation at most $(1-l)(u-1)/(u-l)$, by bounding $(z-1)_+$ by its chord on that interval. With $D=u/l>1$ the last expression is $(D+1-Dl-1/l)/(D-1)\le(\sqrt D-1)/(\sqrt D+1)$ by AM–GM. Identical rows have zero distance. Hence, with total variation defined as the supremum over events,

$$
 \sup_{x,x'}\|P_i(x,\cdot)-P_i(x',\cdot)\|_{\rm TV}
 \le q_a:=\tanh\beta_a<1.                                        \tag{6}
$$

The oscillation of $P_i b$ is at most $q_a$ times that of $b$, by integration against the difference of two rows. Thus (5) gives a factor $q_a^2$, and $d$ successive steps give $q_a^d$. The reverse recursion gives the same estimate with an arbitrary left exterior weight. The checkerboard of spatial bonds and the column contraction occur in the periodic trace and pinned-bit arguments of `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve7-astra62.md:47–59` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve19-astra62.md:160–170`.

**CHECKED** (author, second derivation of decay in a column). Normalize $w_{i+1}H_{i+1}\,dy$ to a probability $\xi_i$. Direct comparison of the numerator and denominator gives $P_i(x,\cdot)\ge e^{-2\beta_a}\xi_i$ for every $x$. Couple two chains by drawing the same $\xi_i$ value with this probability, and keep them together once they meet. Their mismatch probability after $d$ steps is at most $(1-e^{-2\beta_a})^d$. This weaker bound independently suffices for the physical rate conclusion below. Both derivations use the Wilson crossing factor (4).

**PROVED** (conditioning on infinitely many retained links). For finitely many deleted columns and finite time intervals, condition additionally on all hidden links outside those intervals. The finite specification just proved factors into a product of column laws with the actual endpoint values. With the right endpoints fixed, changing a left endpoint $R$ steps from the observed interval changes the law on the *whole observed interval* by at most $q_a^R$ in total variation. Propagating to its first slice gives this bound, and applying the common conditional future kernel preserves it. Reverse time to change a right endpoint while keeping the left fixed. For $N$ columns the product-law distance is bounded by the sum over columns, by telescoping products. The error is at most $2Nq_a^R$, uniformly in the endpoints and in $V$. Sending the endpoints to infinity at fixed $a$ proves convergence on every cylinder (a longer interval gives a mixture over the nearer endpoints). It also shows that the conditional law given $V$ has these same limits. Distinct deleted columns are conditionally independent, including in a phase mixture. Their joint marginal on the retained links is still the interacting law $\pi_a$.

## What decays in physical units

**PROVED** (localization and the conditional covariance). Enclose the link endpoints of $A,G$ in integer time intervals $I_A,I_G$. Suppose $d=\inf I_G-\sup I_A>0$. Let $N_A,N_G$ be the numbers of deleted columns used by the insertions and $N_\cap$ the number used by both. They are finite and invariant under temporal translation at fixed $a$. For an integer $R\ge0$, let $\mathcal V_{A,R}$ contain the retained links read by $A$ and by the factors (4) and $w_i$ of its columns in $I_A$ padded by $R$ steps on each side. Include the retained staples in the transitions to the two endpoints, extending the time window by at most one more step on either side. It is a finite spatial neighbourhood of the source, with at most one transverse plaquette added around each participating column. Put $f_R=\mathbb E[A\mid\mathcal V_{A,R}]$ and define $\mathcal V_{G,R},g_R$ in the same way. These are means in the chosen state.

For fixed local retained data, conditioning on everything else gives a mixture over the column endpoints. Any two choices of endpoint laws give expectations of $A$ differing by at most $2M_A\cdot 2N_A q_a^R$, by (6). Averaging over either the remote retained links or all the exterior proves

$$
 \|f_V-f_R\|_\infty\le4 M_A N_A q_a^R,\qquad
 \|g_V-g_R\|_\infty\le4 M_G N_G q_a^R .                          \tag{7}
$$

The norms here are essential suprema. At fixed $V$, first integrate the columns used on only one side. Condition on the shared columns through the last slice of $I_A$. Changing their last values changes the conditional expectation of $G$ by at most $2M_G N_\cap q_a^d$, by (6) and the product comparison. Subtract its conditional average, multiply by $A$, and average. The same reasoning on finite intervals with fixed exterior passes to the limits just constructed. It gives

$$
 |\operatorname{Cov}(A,G\mid V)|\le 2M_A M_G N_\cap q_a^d
 \quad\text{for }\pi_a\text{-almost every }V .                     \tag{8}
$$

For disjoint sets of columns the right side is zero.

There is also an explicit finite-integral version of (7). On each participating column keep its padded segment with the two endpoint links, integrate the endpoints with Haar, and use the fine Wilson weights $w_i,K_i$ on the inside and the transitions to the endpoints. Divide the integral with $A$ inserted by the same integral without $A$. This cylinder function is a mixture of the fixed-end conditional means, so exactly the same diameter bound (7) compares it to $f_V$. The same holds for $G$. These approximants can replace $f_R,g_R$ in (9) and (11)–(15), using the bound $M_A M_G$ for their covariance when needed. The Wilson marginal $\pi_a$ in which their covariance is taken is the original one.

**PROVED** (Wilson inequality). Write $K_R(d)=|\operatorname{Cov}_{\pi_a}(f_R,g_R)|$. Replacing each of $f_V,g_V$ once in (3), Cauchy–Schwarz bounds the two changes by $M_G\|f_V-f_R\|_\infty$ and $M_A\|g_V-g_R\|_\infty$. Thus even the *signed* difference between $C_a(k)$ and $\operatorname{Cov}_{\pi_a}(f_R,g_R)$ is bounded in absolute value by the last two terms of

$$
 \boxed{\quad
 0\le C_a(k)\le\min\!\left\{\|\psi\|^2,\
 K_R(d)+4 M_A M_G(N_A+N_G)q_a^R+2M_A M_G N_\cap q_a^d\right\}.
 \quad}                                                           \tag{9}
$$

This holds for every separation with $d>0$, for the scalar, the mixed word and any bounded real cylinder of this form. Equation (1) covers all remaining times. The same norm estimates apply to bounded complex words using absolute covariance and the variation bound for complex tests. By conditional Jensen and Cauchy–Schwarz, $K_R(d)\le\sqrt{\operatorname{Var}_{\nu_a}(A)\operatorname{Var}_{\nu_a}(G)}$. Equation (14) below gives a second bound for this covariance.

**PROVED** (physical rate for the conditional terms). Write $s=ad$ and

$$
 \gamma_a=-a^{-1}\log\tanh\beta_a
 =a^{-1}\log\frac{1+e^{-2\beta_a}}{1-e^{-2\beta_a}}
 \ \ge\ 2a^{-1}e^{-2\beta_a}.
                                                                    \tag{10}
$$

The inequality follows by integrating $2/(1-u^2)$ from $0$ to $e^{-2\beta_a}$. Thus (8) costs $2M_A M_G N_\cap e^{-\gamma_a s}$, for unbounded physical separation at each fixed $a$. On the release witnesses one also has $\beta_a/\log(1/a)\to b=11/(3\pi^2)<1/2$ in reference units. The slope is an extra clause of the fixed-observable witnesses used here. The strict numerical inequality follows from $\pi>3$. `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean:234–241,296–316`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve7-check-opus.md:320–326` and [fixed-observable release, lines 18–39](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/Formulation/FixedObservableContinuum.lean#L18-L39).

Choose $b<c<1/2$. Eventually $\gamma_a\ge 2a^{2c-1}$, which diverges. With $R=\lfloor d/3\rfloor$ the retained windows are separated by at least $d-2R-2$ steps. The tail in (7) is bounded by its prefactor times $q_a^{-1}e^{-\gamma_a s/3}$.

**PROVED** (explicit price for the two words). Use the tight time intervals of their link endpoints. If the earliest endpoint of $B_a$ is at time $a b_a$, reflection puts the last endpoint of $A$ at $-a(1+b_a)$, and $G$ starts at $a(k+b_a)$. Thus $d=k+2b_a+1$. Both explicit words have $a b_a\ge\ell/2$ at sufficiently fine mesh, by their compact support margins. Write $p_B=1$ for the scalar and $p_B=2$ for the mixed product. Each smeared factor is a weighted sum of bounded plaquettes with sum of absolute coefficients $O_\ell(a^{-4})$, because each set of face centres of a given plane, and the clover sampling sites, lie in a translate of $a\mathbb Z^4$ in a fixed compact box. Centering at most doubles a sup norm. Hence $M_A,M_G=O_\ell(a^{-4p_B})$, and $N_A,N_G=O_\ell(a^{-3})$ by counting spatial sites in that box enlarged by a single plaquette. Any $a$-dependence of $R$ extends these columns only in time. Since $q_a\to1$, (9) gives, for a constant $C_\ell$ independent of $a,k$ on a fine tail,

$$
 \big|C_a(k)-\operatorname{Cov}_{\pi_a}(f_R,g_R)\big|
 \le C_\ell a^{-8p_B-3}\exp[-\gamma_a(ak+\ell)/3]
 \qquad(k=0,1,\ldots).                                            \tag{10a}
$$

In particular, for **any fixed inverse physical length** $m_*>0$, this is bounded by $\varepsilon_{a,B}e^{-m_*ak}$ on all sufficiently fine witness cutoffs, with $\varepsilon_{a,B}=C_\ell a^{-8p_B-3}e^{-\gamma_a\ell/3}$ tending to zero faster than every positive power of $a$. The calculation first proves the estimates at unbounded $k$ at fixed $a$. The last assertion uses the calibrated slope to express their strength as $a$ decreases. The same argument applies to any fixed finite combination of such compact plaquette words with a common positive time margin and polynomially bounded cutoff sup norms. At each fixed positive time on a common odd grid, the retained-link covariance consequently has the released scalar covariance as its limit.

## Two slabs for the remaining coarse covariance

**PROVED** (integration in the exterior marginal). Evaluate $f_R(V),g_R(V)$ as cylinder functions in $\nu_a$, which gives exactly their joint law under $\pi_a$. Take a finite spatial box containing their spatial neighbourhoods and a time interval containing both padded time bands in its interior. Cut it at a spatial slice in the blank gap. Let $\eta$ fix all exterior links, including the two spatial endcaps and lateral boundary data. Use the same spatial box on each slice, with internal spatial bonds those having both endpoints in the box. Integrate the temporal links based in the box between successive slices. Write $x$ for the internal spatial links on one slice and $z$ for their values at the common cut. Partition the Wilson plaquettes touching the interior between the slabs, putting each spatial plaquette at a common time in just one slab. Let $K_-(\eta,z),K_+(z,\eta)$ be the corresponding unnormalized Haar integrals and $K_-^{f_R},K_+^{g_R}$ their singly marked versions. At fixed $(\eta,z)$ the two interiors have product conditional law, because every plaquette meeting both closed slabs depends on at most one of their open interiors. In particular the seam is distributed by

$$
 \Pi(d\eta,dz)=\nu_a^{\rm ext}(d\eta)
   \frac{K_-(\eta,z)K_+(z,\eta)\,dz}{\int K_-(\eta,z')K_+(z',\eta)\,dz'} .  \tag{11}
$$

The outer marginal is that of the full Wilson state. On a finite torus its unnormalized weight includes the denominator of (11) multiplied by the exterior Wilson factor. Endcaps can be correlated through the outside. Define $u=K_-^{f_R}/K_-$ and $v=K_+^{g_R}/K_+$. Integration of the first marked slab, then the second, gives the exact identity

$$
 \operatorname{Cov}_{\pi_a}(f_R,g_R)=\operatorname{Cov}_{\Pi}(u,v).
                                                                    \tag{12}
$$

Indeed their product moment and both one-point functions follow by cancelling the factors in (11). Subtracting the product of the one-point functions gives (12). For the Wilson slab product see `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3.lean:821–841`. The sublattice integral and composition identity also appear for the pure Wilson gauge action in [Lüscher and Weisz, §3.2–3.3](https://arxiv.org/pdf/hep-lat/0108014#page=5).

**PROVED** (what iterating across a full cut costs). Write $N$ for the number of internal spatial bonds in one slice of this box. Conditional on $\eta$, integrate the temporal links of a single blank layer. Its kernel from $x$ to $y$ has the form

$$
 w_{i+1}(y;\eta)\int J_i(h;\eta)\prod_{e\ {\rm internal}}
 \exp\{\beta_a\chi(x_e b_e(h,\eta)y_e^{-1}c_e(h,\eta)^{-1})\}\,dh.  \tag{13}
$$

Here $h$ consists of the interior temporal links. A spatial plaquette lies on one slice and contributes to $w$. A temporal plaquette with internal spatial edge $e$ has just the displayed two spatial edges. Every other temporal plaquette has fixed spatial edges and contributes to the positive $J_i$. This accounts for the plaquettes at the lateral boundary as well. With $w_{i+1}$ taken out, (13) lies between $e^{-N\beta_a}\int J_i\,dh$ and $e^{N\beta_a}\int J_i\,dh$. Reweighting by the actual future partition function and dividing by the row integral gives the same likelihood-ratio proof as (5)–(6), now with coefficient $q_{a,N}=\tanh(N\beta_a)$. It applies successively with each newly integrated exterior. In particular, if $D$ is the number of blank transfers between the padded supports, conditioning on the last spatial slice of the first support and propagating to the first slice of the second gives

$$
 \begin{aligned}
 K_R(d)&\le 2 M_A M_G q_{a,N}^{D}
    +\left|\operatorname{Cov}_{\nu_a^{\rm ext}}
          \big(\mathbb E[f_R\mid\eta],\mathbb E[g_R\mid\eta]\big)\right|,\\
 &\hspace{30mm}D\ge d-2R-2\quad\text{when the padded supports are disjoint}.
 \end{aligned}                                                       \tag{14}
$$

This is (3) again, now over $\eta$. The first term bounds the conditional product after subtracting its two conditional means, using the oscillation estimate across the blank transfers. The second term keeps their joint exterior response.

At fixed $a,\beta_a$, the guaranteed inverse length $-\log q_{a,N}/a$ tends to zero as the transverse box grows. Even a box just covering the chosen fixed *physical* bump has $N=N_a\to\infty$ on refinement. Because $\beta_a/\log(1/a)\to b>0$, $e^{-2N_a\beta_a}/a\to0$ and $-a^{-1}\log\tanh(N_a\beta_a)\to0$ by (10)'s logarithm formula. This loss concerns the price obtained from (13). The joint exterior covariance in (14) has only its Cauchy–Schwarz bound here. Closing (9) through this integration requires control under the joint exterior law.

**PROVED** (independent Haar test). Replace the blocking by $V$ sampled from product Haar independently of the entire fine field, keeping precisely the same $\nu_a,A,G$. Now $Z_V(u,v)=\nu_a(e^{uA+vG})$ almost surely. The two conditional means are constants (zero here), every localization error vanishes and the coarse covariance is zero. The conditional covariance in (3) is exactly $C_a(k)$, for every $k$. This uses independence of $V$ from the fine variables, which is stronger than having Haar one-link marginals.

**ARGUED** (first unproved long-time estimate). In (9) choose $R=\lfloor d/3\rfloor$. The remaining target, already for $B_a=S_a(f)$, is

$$
 |\operatorname{Cov}_{\pi_a}(f_R,g_R)|\le A_{a,B}\,e^{-m a k}
 \quad\text{at unbounded }k\text{ at each good }a,\qquad m>0
 \text{ in fixed physical units}.                                  \tag{15}
$$

At sufficiently fine cutoffs (10a) makes (15) equivalent to the same envelope for the fine correlation on that sequence, up to a finite prefactor. Take $m_*\ge m$ and use the triangle inequality in either direction. Any slower decay of the fine word must reappear in these retained-link covariances. The localizing radius varies with the separation, so their interpretation here is as ordinary covariances under the exact marginal. For a uniform gap on words the $m$ in (15) must be common.

## Which continuum space the estimate would control

**CITED** (cutoff quantifiers). For the scalar release, `ExpClusters` requires, for *each* finite complex combination $Z$ of positive-time separated $C_c^1$ scalar tuples, arbitrarily large $j$ along the **chosen** witness sequence, and at each such $j$ one finite constant for all odd times. `Inputs` specifies strict increase of $K_j$, positivity of the calibrated couplings, the named infinite-volume states, and convergence along that sequence of **all** centered scalar moments on separated tuples to the moment functional of one $S$. For positive-time compact tests, take $a$ small enough for their common positive support margin. The good cutoff set may depend on $Z$. At each such cutoff the prefactor, the first time tested and the unbounded set of tested times may depend on both $Z$ and $a$. The physical $m$ is independent of all of them. The support proof (1)–(2) upgrades such a time sequence at a good cutoff to the all-odd-time hypothesis using $C_a(0)e^{ma}$ as a possible odd-grid prefactor. `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean:208–241`.

**PROVED** (passing the bound). Fix a word and coarse physical times $s_0=L^{-h}$, $s_1=(2n+1)L^{-h}$. Since $L$ is odd, both are odd-grid times at every finer cutoff $K_j\ge h$. Equation (2) compares the corresponding correlations with factor $e^{-m(s_1-s_0)}$. Their limits at these two *fixed* times exist on the chosen state sequence, so the comparison passes along this word's good cutoffs. No bound uniform in $a$ on its initial lattice norm is needed. Let $h\to\infty$ and choose coarse odd times tending to any prescribed $s\ge0$. Continuity of the reconstructed time semigroup gives $C_Z(s)\le C_Z(0)e^{-ms}$ with the continuum squared reflected norm. This fixed-time passage avoids assuming convergence along moving tests. The scalar reconstruction, refinement and completion are in `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage2.lean:92–109,150–162,445–485,497–514`.

**ARGUED** (mixed-field input needed). For the trial $W_a$, use the same states, gauge action, reference length, reflected geometries and, if a continuum field is specified, its fixed renormalization prescription on both halves. One needs the limits of the individual means and centered products that define the renormalized fields (or an equivalent formulation with their deterministic, possibly divergent, subtractions already made). In particular one needs $\nu_a(S^\circ D^\circ)$ and the separated joint moment

$$
 \nu_a\!\left[(\theta D^\circ)(\theta S^\circ)
                     (\tau S^\circ)(\tau D^\circ)\right],
$$

with the specified smears, their reflected partners, and the fixed displacements in the grid argument. Subtracting $|\nu_a(S^\circ D^\circ)|^2$ gives the word covariance. Here $S^\circ,D^\circ$ denote the centered factors and the tests are real. For linear combinations one needs all the cross terms as well, including the three-field pairings of the scalar with $W_a$. Symmetries can kill individual terms for the chosen bumps. The general requirement is one joint limiting functional for all separated mixed lists, their means, and their reflected translated concatenations, with the positivity, time covariance and continuity needed for reconstruction. One may use a common refinement preserving these limits if each word still has arbitrarily fine good cutoffs **on it**. Independently extracted limits for different words do not specify a joint Gram matrix. The scalar `Inputs` only supplies scalar moments. Identifying the oriented field as physical stress would require a normalization and a nonzero limiting reflected norm.

**PROVED** (density and other vacua, conditional on those inputs). Suppose the projected centered words are dense in $\Omega^\perp$ in the target OS Hilbert space, and satisfy the common bound after the moment limit. Continuity of $v\mapsto\langle v,T(s)v\rangle$ extends the bound to this closed subspace. Self-adjointness and the semigroup law at $2s$ give
$\|T(s)v\|^2=\langle v,T(2s)v\rangle\le e^{-2ms}\|v\|^2$.
If another vacuum vector is fixed by every shift, subtract its projection on $\Omega$. At any $s>0$ its remaining norm must then be zero. At a single cutoff the parallel statement follows by continuity of the projection $\mathbf1_{(e^{-ma},1]}(T_a)$ if it annihilates a dense centered span at that cutoff. Word-dependent cutoff sets do not establish such simultaneous fixed-cutoff density. For scalars the completed-space implication and its vacuum corollary are `GapChain.Stage2.massGap_of_expClusters` and `GapChain.Stage2.uniqueVacuum_of_expClusters` in `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage2.lean:562–618`. A theorem on the full local gauge-invariant space would also need density there of the joint limiting fields. Two successful word tests alone would control only their own spectral measures and the span they generate under the transfer.

**CITED** (periodic cost removed). With cube side $N_{\rm box}$, blank gap $g$, rate $r$ in lattice units and word costs $K,M$, `separated_periodic_covariance` pays

$$
 2KM e^{-rg}+
 \mathrm{covarianceError}(K,M,u,w,g,r)
 \sqrt{\,N_{\rm box}^{-1}+\mathrm{thermal}(N_{\rm box}/2)\,}.
$$

It assumes a lower bound on the finite-box gap, sufficient room for the insertions, and $\mathrm{thermal}(N_{\rm box}/2)\le1$. The marked trace before the time-average comparison already pays $2\,\mathrm{thermal}(h)$ times the word costs on its return arc. Here $\mathrm{thermal}(h)=\sum_{\alpha\ne\mathrm{vac}}(\lambda_\alpha/\lambda_{\rm vac})^h$ in the enumerated box spectrum, with multiplicities and one distinguished top slot removed. Equation (1) replaces this thermal sum by the spectral measure of one vector, of total mass $\|\psi\|^2$. The use of the infinite-volume state removes the closing-arc sum and the associated comparison of periodic means to vacuum means. Inequality (15) is the remaining dynamical cost. `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3b.lean:222–237,553–554,565–591`, `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/TheoremS.lean:318–335` and `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Wilson.lean:397–410`.

**CHECKED** (author). I compared the state, slope, scalar cutoff quantifiers, odd-grid offset, completed-space implication and periodic thermal term with the pinned declarations cited above. The column and slab estimates are written arguments. Equation (15) remains an open target. They use no enumerated finite data, floating-point estimates or new Lean theorems. The remote memory preflight was denied before any Lean job started, so there is no kernel or axiom output for this row.

RESULT: PROVED the fixed-cutoff spectral-support criterion and the all-separation Wilson bounds (9) and (10a) for the scalar and mixed test. Integrating two further slabs retained the joint exterior covariance, and the guaranteed rate from the full spatial cut vanishes as its size grows. The first unproved step is (15), physical-rate decay of the localized conditional means’ covariance under the actual retained-link law. The full scalar bound and the joint mixed-field gap remain open.
