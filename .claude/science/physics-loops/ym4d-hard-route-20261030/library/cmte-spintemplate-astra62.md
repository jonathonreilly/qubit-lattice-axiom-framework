# Which spin estimates carry a gap across cutoffs?

FINISH row 2200. The record for this check is `8cb2f025c03c`. The two spin papers are fixed at `openai/math@4eaee87548250b2682affda7d05d947c05554bae`.

## Evidence convention

PROVED denotes a derivation written out here under its stated hypotheses. CHECKED denotes a calculation or a comparison with the primary text performed by Codex, the author of row 2200. CITED identifies an input taken from a source, with its locator. ARGUED marks a deduction whose needed hypothesis is still open. GUESSED marks a proposed gauge counterpart. Equation numbers below belong to the named paper.

## What is transported

**CHECKED.** The common finite-volume observable is the partition-function defect

$$
 \Delta_\beta(n,w)=4\log Z_\beta(n,w)-\log Z_\beta(2n,2w).
$$

The pinned-cell iterations earn $(\log\ell)/\pi$ for O(4) and $(\log\ell)/(4\pi)$ for O(3) in the long-step variance, before errors. They produce mixing at a length whose excess over the physical scale must be paid for. Mixing and a comparison of bond energies make the defect small at a *reference* bare coupling. A second theorem compares complete effective densities at matched terminal coupling and transfers the small defect to finer cutoffs. Positivity of the microscopic row and column transfers then turns the defect into a bound on the entire excited trace. For O(3) the two costs fit together because $\upsilon/2<\chi<\eta/(2\pi)$. A direct Wilson transcription first needs a twist that changes gauge-invariant data. An ordinary gauge rotation has identically zero action response. [O4, Prop. 2.2][4tv] · [Prop. 9.1 and Thm. 9.2][4assembly] · [O3, Props. 8.1 and 8.3][3trace]

**CITED.** The primary texts are OpenAI's [September 23 O(4) preprint][4pdf] and [October 4 O(3) preprint][3pdf]. The source-line links in this note point to the TeX at the same revision as the PDFs. DHY refers to Ding, Huang and Yang's independent [Theorem 1.1][dhy]. The derivations through the reference-box calculation below were made from these texts before consulting the three lane reads.

## Conventions and the pinned class

**CHECKED.** On the homogeneous square lattice both papers use $H(q)=-\sum_{\{x,y\}}q_x\cdot q_y$, product normalized surface measure, and density $Z^{-1}e^{-\beta H}$. Every unoriented nearest-neighbour edge occurs once. Thus the action up to an additive constant is $\frac{\beta}{2}\sum|q_x-q_y|^2$. Large positive $\beta$ means low temperature. The spins lie on $S^3\subset\mathbb R^4$ or $S^2\subset\mathbb R^3$, in two lattice dimensions, with zero field and no topological term. The homogeneous tests use an unpinned periodic $n$-by-$w$ rectangle, even periods at least four for the reference tests, normalized so $Z_0=1$. A free subgraph has its exterior bonds deleted. A pinned cell is instead $Q(S)=\{0,\ldots,S\}^2$ with a prescribed spin at **every** boundary vertex. Orient its edges in positive lattice directions. Use the full edge coefficient on all nontangential edges and half the coefficient on edges *tangent* to the boundary. These deterministic boundary energies matter when differentiating a pinned partition function. [O4, (1.1)][4intro] · [O4, (3.4)–(3.6)][4local] · [O3, (1.1)][3intro] · [O3, (2.4)–(2.8)][3local]

**PROVED.** For O(4), identify a spin with a unit quaternion, so $q^{-1}=\bar q$. Write $q_yU_eq_x^{-1}=t_e+s_e$ in real and imaginary quaternion components. The physical system has $U_e=1,\ 0\le b_e\le b$. The local proof permits a fixed right twist $U_e\in S^3$ on each edge and $|b_e|\le b$. Write $w_e=b_e$ or $b_e/2$ as above, and $\mathcal A=-\sum w_et_e$. Under the left rotation $q_x\mapsto e^{taf_x}q_x$, $|a|=1,\ a\in{\rm Im}\,\mathbb H$, the real component becomes $t_e\cos(t\Delta f)-(a\cdot s_e)\sin(t\Delta f)$, $\Delta f=f_y-f_x$. Hence $\mathcal A'=\sum w_e(a\cdot s_e)\Delta f,\ \mathcal A''=\sum w_e t_e(\Delta f)^2$. Put $F_e=F_{\mu(e)}(z_e)$ at the rescaled midpoint, $X_S(F)=S^{-1}\sum w_es_e\cdot F_e$, and

$$
 \mathcal H_S(F,G)=S^{-2}\mathbb E\sum w_et_e\,\overline F_e\cdot G_e
                         -{\rm Cov}(X_S(F),X_S(G)).
$$

The covariance conjugates its first entry. The restriction $H_S$ to constant $3\times2$ tests is a real symmetric form. The contact is at most $b|A|^2$ since the half-weight count per spatial direction is $S^2$, and the variance is subtracted. Thus $H_S\preceq bI$ for every pin. The argument uses only this upper bound. [O4, (3.4)–(3.8), source lines 73–129][4local]

**CHECKED.** A cell factor $\mathcal H_c$ always uses its own side $R$ in the normalization. Tile $Q(S)$ by $\ell^2$ cells of side $R=S/\ell$. Given the *complete union of their rings* $\omega$, the interiors are independent. The half edges on shared seams add to an ordinary edge. Conditioning changes each cell's pins while leaving its microscopic interaction, fixed twists and edge bounds in the same class. Rotating the ring moves to another allowed pin and rotating the interior integration variables preserves their product measure. This is the closure used by the induction. The local enlargement $\ell$ varies from step to step. The later exact renormalization uses a separately fixed dyadic factor $L$. [O4, §3.3, lines 194–250][4cells] · [O3, Lemma 2.2, lines 577–603][3gain]

## O(4) from the ring Hessian to a stiffness gain

**PROVED — (3.16).** Let $u$ be a scalar profile zero on the outer pinned boundary. On the inner rings follow $e^{t a u}\omega$ and extend the same rotation into each cell in its integral. For any such extension the integral is the pinned partition function at the rotated ring. Twice differentiating its negative logarithm gives $\mathbb E_c\mathcal A_c''-{\rm Var}_c(\mathcal A_c')$. For $d_Su=S(u_y-u_x)$ the score in that cell is $\ell^{-1}X_c(a\,d_Su)$, and its contact uses $\ell^{-2}R^{-2}$. Therefore, with $S_g=-\sum_c\log Z_c$,

$$
 D_u^2S_g(\omega)=\ell^{-2}\sum_c\mathcal H_c(a\,d_Su,a\,d_Su).
$$

Here the test in the Hessian is an exact gradient along a single Lie algebra axis. The later constant test $A$ may have two independent colour columns. The identity holds at the specified ring configuration. When one also integrates the rings, a further variance of conditional means appears with a minus sign. [O4, (3.6), §3.3, lines 206–250][4cells]

**PROVED — (3.19).** For real constant $A$, set $j(A)=\mathbb E[X_S(A)\mid\omega]$. The contact adds over cells and conditional independence gives ${\rm Var}(X_S\mid\omega)=\ell^{-2}\sum_c{\rm Var}_c X_c$. Total variance consequently gives

$$
 H_S(A,A)=\ell^{-2}\sum_c\mathbb E\,H_c(A,A)-{\rm Var}\,j(A).
$$

Assume $B^{-D}\le h\le B,\ b\le B,\ H_c\preceq hI$ for *all* pins in the class. Choose $h<v\le2B$, $c_0\ge B^{-D'}$, $C_c=vI-H_c-c_0P_a\succeq B^{-D'}I$, where $P_a$ projects onto the two spatial components in colour $a$. Independently of the rings take standard six-dimensional $n_c$ and two-dimensional $n_{0,c}$ of covariance $c_0I$, independent across cells and families. Add $\ell^{-1}\sum_c(\sqrt{C_c}n_c+a n_{0,c})\cdot A$ to $j(A)$ to obtain $J(A)$. At fixed rings the added term has mean zero and variance exactly $\ell^{-2}\sum_c A\cdot(vI-H_c)A$. Eliminating the cell term proves

$$
 \boxed{H_S(A,A)=v|A|^2-{\rm Var}\,J(A).}
$$

A larger lower bound on this variance gives a smaller upper bound on the physical stiffness. The auxiliary noise has its specified conditional covariance even when $H_c$ has negative eigenvalues. [O4, (3.17)–(3.19), lines 261–284][4gauss]

**PROVED — (3.21).** To identify the measure in the adjoint identity, take the paper's boundary-zero Fourier potentials $f_i=\psi\varphi_i$, resolve the linear projection of the $n_0$ noises onto their gradients, and write $\theta=f\cdot p$. With $G_0=\ell^{-2}\sum_c\nabla f(z_c)\nabla f(z_c)^T$, the resulting $p$ has covariance $(c_0G_0)^{-1}$ before the ring change. $G_0>0$ follows from exact band quadrature and the boundary-zero condition. Keep fixed the residual $n_0^0$, the untwisted rings $\omega^0=e^{-a\theta}\omega$, and the orthogonally rotated and shifted $n_c^0$ of (3.20). The Gaussian split, Haar rotation and triangular orthogonal translation give the conditional potential

$$
 V(p)=\tfrac12 c_0p^TG_0p+S_g(e^{a\theta}\omega^0)
       +\tfrac12\sum_c|n_c^0+\sqrt{C_c^0}\,a\nabla\theta(z_c)/\ell|^2 .
$$

For translations $\partial_i$ in potential directions at fixed base data, $\partial_i^*=-\partial_i+V_i$ in $e^{-V}dp$, and $[\partial_j,\partial_i^*]=V_{ij}$. Set $S_Y=\sum_i\partial_i^*Y_i$. Then $\mathbb E[S_Y\mid{\rm base}]=0$, and two integrations by parts give

$$
 \mathbb E S_Y^2
 =\sum_{ij}\mathbb E\,Y_j\,\partial_j(\partial_i^*Y_i)
 =\sum_{ij}\mathbb E[(\partial_iY_j)(\partial_jY_i)+Y_j V_{ji}Y_i].
$$

This holds conditionally and after averaging. The positive Gaussian quadratic controls the tails, the finite ring action is bounded, and the tests and their derivatives have polynomial growth. The crossed derivative sum has no prescribed sign. This identity alone gives no lower variance bound. [O4, (3.20)–(3.21), lines 286–327][4gauss]

**CHECKED — input that supplies a signal.** Differentiating the imaginary part of $e^{t\eta_y}(t_e+s_e)e^{-t\eta_x}$ gives $t_e(\eta_y-\eta_x)+(\eta_y+\eta_x)\times s_e$. For a compact profile, integration by parts gives $\mathbb E[(D\mathcal A)X(F)]=\mathbb E[D X(F)]$. Equation (3.8) then cancels the contact against the gradient score. For a transverse test $F\perp a$, $F'=-a\times F$, the rigid part leaves **two** copies of $uF'$. More explicitly, (3.29) gives

$$
 \partial_u j(F)=2j(uF')+j(r_u F')+\ell^{-2}\sum_c\mathcal H_c(a\,d_Su,F),
 \qquad (r_u)_e=u_y+u_x-2u(z_e).
$$

The Gaussian drift adds $C_c$ to the anchored mixed contact. Its sum with $H_c$ is $vI-c_0P_a$, so pairing $a\nabla u$ with $F\perp a$ cancels it. The second difference $r_u$ and the anchor replacement are controlled by band separation. The paper controls the errors in the summed square, $\mathbb E\sum_i|\partial_iJ(F)-2J(u_iF')|^2\le B^{-N}\|F\|_2^2$, for its band-limited directions. This is (3.28), a quantitative use of a noncommuting rotation. Lemma 3.2 bounds $\|X_Q(F)\|_p\le C_p(1+b)\log(2+S)\|F\|_{C^1}$ for fixed $p<\infty$. It extracts transverse currents from two oppositely rotated scores on a buffered patch and sums the patches by their distance to the pins. This holds up to $\log(2+S)\le16B$. In (3.35) one applies the Ward identity to the *exact* discrete gradient before replacing it by its leading Fourier symbol. [O4, (3.7)–(3.8)][4local] · [Lemma 3.2, (3.10)–(3.12)][4mom] · [(3.25), (3.28)–(3.35), lines 396–510][4bands]

**CITED — hypotheses of the band estimates.** Fix sufficiently large $D$, then $D'>D$, a target inverse-power accuracy and $J$ large for this accuracy. Throughout, $S=\ell R$, $\log(2+S)\le16B$, $K/\ell\le B^{-J}$, $Bm\le K$ and $m=\lceil B^4\rceil$. There are at most $CK^2$ directions in the boundary-zero potential span. They obey $\|\nabla\sum d_i u_i\|_2\le C|d|$ and have bounded sampled gradients. For transverse deterministic tests of band $O(K)$, these hypotheses give (3.28). Off an event of probability $e^{-B^3}$, (3.25) gives $\partial_u^2V\le(v+B^{-N})\|\nabla u\|_2^2$ simultaneously. The polynomial bound on the exceptional event suffices since $\log\ell\le16B$. [O4, §3.5, (3.22)–(3.28)][4bandhyp]

**PROVED from the paper's band estimates — first decisive inequality.** Take $|A|=1$, $a$ perpendicular to both columns of $A$, $A'=-a\times A$. On $2\pi\mathbb Z^2$ use $M=B^J$, $K=\ell/B^J$, $K_1=\ell/B^{4J}$, $K_2=\ell/B^{3J}$ in a long step, with $\ell\ge B^{10J}$, and put $T=\sum_{M\le |k|\le K_1}|k|^{-2}$, $T_w\asymp1+\log(K_2/M)$. The boundary cutoff $\chi=\psi^2$ has $I_\chi=\int\chi^2\ge1-CB^{-2}$. Integrating $r^{-2}$ against $2\pi r\,dr/(2\pi)^2$ gives $T=(2\pi)^{-1}\log(K_1/M)+O(M^{-1})$, with both signs counted. Take paired sine/cosine modes and the paper's tests

$$
 u_i=\chi\varphi_i/|k_i|,\quad
 G_i=d_S\{\chi(A'\widehat k_i)\widetilde\varphi_i/|k_i|\},\quad
 Y_i=J(G_i)/|k_i|.
$$

Annulus symmetry gives $\sum |k|^{-2}\widehat k\widehat k^T=(T/2)I$. In the same-frequency Ward pairing this leaves $v I_\chi T/2$ in $\sum\mathbb E Y_i^2$. Differentiating $J(A)$ gives the additional factor two. Thus with an arbitrarily suppressed error $\varepsilon=O(B^{-N_*})$,

$$
 \mathbb E[J(A)S_Y]=\sum_i\mathbb E[Y_i\partial_iJ(A)]
        =v I_\chi T+O(\varepsilon),\qquad
 \mathbb E\,Y^TV''Y\le v^2 I_\chi T/2+O(\varepsilon).
$$

Here (3.25) bounds the Hessian on the good event and the gradient Gram norm of the $u_i$ is at most $(1+Cm/M)^2$, with $m=\lceil B^4\rceil$. [O4, (3.36)–(3.38), lines 531–577][4annulus] · [(3.43)–(3.44), lines 697–725][4sig]

**CHECKED.** The remaining price in (3.21) is $\big|\sum_{ij}\mathbb E(\partial_jY_i)(\partial_iY_j)\big|\le C[vT^2+v(v+T_w)]$, (3.45). Its second term matters. At total frequency $n=k+l$, a longitudinal exact gradient costs $O(v)$ by (3.35), summing to $O(vT^2)$. For two transverse factors $|\sin(k,n)\sin(l,n)|\le\min(1,\min(|k|,|l|)/|n|)$. In the range $|k|\le |n|/2$ this replaces the logarithmic sum of $|k|^{-2}$ by the sum of $1/(|n|\,|k|)$, which is bounded in two dimensions. The symmetric range and the comparable-frequency tail obey the same bound. Now (3.42), the weighted current estimate $W^r\le Cv(v+T_w)$, pays for the two transverse components. To see why the weighted estimate closes, let $G_p^r$ be the exact gradients on the probe annulus $2M\le |k_p|\le4M$, $b_p=|k_p|^{-2}$, and $u_i=\sqrt{w(k_i)}\psi\varphi_i$. Set $U^r=\sum_{pi}b_p\mathbb E[J(G_p^r u_i)^2]$. Testing the adjoint divergences with the other colour gives signal $2U^r$ up to an inverse-power error. The probe gradients cost at most $Cv$ by (3.39). In (3.21) the Hessian costs $CvU^r$, and two differentiated directions cost $CT_wU^{r'}$ because $w*w\le CT_ww$. Cauchy–Schwarz for the larger of $U^r,U^{r'}$ therefore gives $U^2\le Cv(v+T_w)U+O(vB^{-N_*})$. Solving this quadratic gives $U\le Cv(v+T_w)$ since $v\ge B^{-D}$. At each total frequency, pairing opposite probe modes cancels their odd-even interference and coordinate reflections separate the two spatial components. Their positive diagonal weights give (3.42). This is the control of the crossed array needed in (3.50). [O4, (3.39)–(3.42), lines 598–694][4weighted] · [(3.45)–(3.49), lines 727–787][4cross]

**PROVED.** Cauchy–Schwarz against the centered $S_Y$ divides the *square* of that signal by the divergence variance. The resulting quotient is (3.50),

$$
 {\rm Var}\,J(A)\ \ge\
 \frac{(vI_\chi T+O(\varepsilon))^2}
 {v^2 I_\chi T/2+C[vT^2+v(v+T_w)]+O(\varepsilon)} .
$$

Divide through by the principal denominator and use $(1+x)^{-1}\ge1-x$. For $v\ge h\ge1,\ \log\ell\le h$, the correction to $2 I_\chi T$ is bounded by $C(1+T^2/v+T_w/v)$. Since $\log(K_1/M)=\log\ell-5J\log B$, this gives

$$
 {\rm Var}\,J(A)\ge\frac{\log\ell}{\pi}
       -C_J\{\log B+(\log\ell)^2/v\}.
$$

In (3.19) one must also pay $v-h$. With $v=h+1,\ c_0=1/2,\ \ell=\lceil e^{\sqrt{h\log B}}\rceil,\ h\ge A_0\log B$, the actual decrement obeys $h-h_{\rm next}\ge(\log\ell)/\pi-C_J\log B\ge c\sqrt{h\log B}$. The square root of $h$ drops by at least $c'\sqrt{\log B}$ per long step, so summing the reversed inequality $\log\ell\le\pi(h-h_{\rm next})+C_J\log B$ costs at most $\pi b+C_D\sqrt{B\log B}$ in log side. [O4, (3.50)–(3.54), lines 789–875][4steps]

**PROVED.** Below $C\log B$ take $K_1=8M,\ K_2=256M$, so $T,T_w\asymp1$. The same quotient is bounded below by $c v^2/(v^2+v)\ge c_{\rm sh}\min(v,1)$, uniformly down to $h\ge B^{-D}$, by taking $D'>D$ and $N_*$ large. Fix $0<\delta<c_{\rm sh}/4$, then $v=h+\delta\min(h,1),\ c_0=\delta\min(h,1)/2,\ \ell=\lceil B^{11J}\rceil$. Thus $h_{\rm next}\le h-c\min(h,1)$, which decreases $h$ additively above one and multiplicatively below one. $O_D(\log B)$ such steps cost $O_D((\log B)^2)$ in log side. They reach a common $R_*$ with $H_{R_*}\preceq B^{-D}I$ and $\log R_*\le\pi b+C_D\sqrt{B\log B}$. Taking $B=\max(B_*,b)$ also covers bounded $b$. The accumulated side and the proposed next side satisfy (3.9) since $\pi b+o(B)+B<16B$ for large $B$. [O4, (3.52)–(3.54), lines 823–875][4steps]

## O(3) and the strict saving in Proposition 2.1

**PROVED.** The O(3) pins and the half-edge convention are the same, now with untwisted $0\le\beta_e\le b$. The current is $s_e=q_x\times q_y$ and the contact matrix is $E_e=(q_x\cdot q_y)I-(q_xq_y^T+q_yq_x^T)/2$. With the same normalization of $X_S$, replace $t_eI$ by $E_e$ in $\mathcal H_S$. Since $a^TE_ea=q_x^{\perp a}\cdot q_y^{\perp a}$ for unit $a$, $H_S\preceq bI$. Under $q_x' = u_x\times q_x$, the vector triple-product identity gives

$$
 D_us_e=q_x(u_x\cdot q_y)-q_y(u_y\cdot q_x)+(q_x\cdot q_y)(u_y-u_x)
       =E_e(u_y-u_x)+\tfrac12(u_y+u_x)\times s_e .
$$

An ordinary rigid rotation thus rotates the current with coefficient one. For the same divergence and the two annular tests, (2.25) yields $vI_\chi T/2$ in the numerator *before* squaring. The Hessian cost is still $v^2 I_\chi T/2$ and (2.26)–(2.27) give the same order of crossed cost. Repeating the variance quotient gives $I_\chi T/2$ to leading order, one quarter of the O(4) gain. In full, under Lemma 2.2's $\log(2+S)\le16B$ size condition and uniform $H_R\preceq hI,\ B^{-D}\le h\le B$, the long variance bound is $(\log\ell)/(4\pi)-C_J[\log B+(\log\ell)^2/v]$. The short one is $c_{\rm sh}\min(v,1)$. Starting from a common side $R$, the same choices of $v,c_0,\ell$ reach $H_{R_*}\preceq B^{-D}I$ with $\log(R_*/R)\le4\pi h+C_D\sqrt{B\log B}$. The conditioned laws are again microscopic pinned cells. [O3, (2.4)–(2.10)][3local] · [Lemma 2.2, (2.14)][3iter] · [(2.25), (2.27)–(2.30)][3gain]

**PROVED from the log-cutoff energy estimate — why $4\pi$ can be beaten.** Fix small $u>0$ and take $S=\lfloor e^{2\pi b u}\rfloor$. At any site at distance at least $S/b$ from the pins, write its marginal $e^{-F}d\sigma$. Rotate that spin along a unit-speed great circle, extending by a log-radial profile equal to one near it and zero outside radius $S/(2b)$. The free-energy second derivative is contact minus variance. Its upper bound is $b$ times the cutoff energy $(2\pi+o(1))/\log S$, since the squared radial slope integrates to $2\pi/\log S$, with the lattice error $o(1/\log S)$. Thus $\nabla^2 F\preceq a g$, $a=(1+o_b(1))/u$, uniformly in all strengths and pins. For unit $v$, set $z=v\cdot q,\ Y=\nabla z,\ M=\mathbb E z^2$. On $S^2$, ${\rm div}\,Y=-2z,\ |Y|^2=1-z^2,\ \nabla_Y Y=-zY$. Integrating ${\rm div}(zY e^{-F})$ and ${\rm div}((YF)Y e^{-F})$ gives

$$
 \mathbb E zYF=1-3M,\qquad
 \mathbb E[(YF)^2]=\mathbb E\{\nabla^2F(Y,Y)-3zYF\}\le a+6 .
$$

Cauchy–Schwarz gives $(1-3M)^2\le M(a+6)$. If $M\le2u$, this yields $M\ge(1-6u)^2/(a+6)$. The alternative is $M>2u$. First fix small $u$, then large $b$, giving $M\ge7u/8$. On an interior bond $\mathbb E[v^TE_ev]\le\sqrt{(1-M_x)(1-M_y)}\le1-7u/8$. The boundary strip costs an $O(1/b)$ fraction, the strengths are nonnegative, and covariance is subtracted. This proves $H_S\preceq b(1-3u/4)I$. Paying for the initial square and applying Lemma 2.2 with this improved $h$ yields

$$
 \log R_*\le 2\pi bu+4\pi b(1-3u/4)+O_D(\sqrt{b\log b})
             =(4\pi-\pi u)b+o(b).
$$

The proposed next side adds at most $b$ in log length, within $16b$. The polynomial enlargement for rotations also fits, e.g. with $\eta=\pi u/2$ in $X(b)=C e^{(4\pi-\eta)b}$. The strict saving is already needed at the first square. [O3, Lemma 2.3, (2.31)–(2.33), lines 605–698][3seed]

## From small stiffness to an even observable

**CHECKED.** For O(4) (3.55)–(3.62) and O(3) (2.34)–(2.37) the first exit is a *one-site* estimate. Enlarge to $s=R_*M_*$, $M_*=\lceil B^{D+C_0}\rceil$. Subdivide a bounded collar into $R_*$-squares and leftover strips. A smooth fixed-axis profile has a gradient of order $M_*^{-1}$ in small-cell units. The stiffness and gradient-replacement estimates, summed over cells, give $D_f^2F_{\rm ring}\le CB^{-D}$, including the strip cost $O(B/M_*)$. Haar integration by parts bounds the squared score by this upper bound, hence the squared $L^2$ displacement of the square-root density under a bounded rotation by $CB^{-D}$. For a compact $d_0$-dimensional smooth profile family with bounded derivatives and a bounded smooth homotopy to identity, take $D>10d_0+10$. The moment and mesh estimates make the probability of a large displacement $\zeta(B)\to0$, uniformly in conditioning outside the collar. Rectangles of side in $[s,2s]$ cover the required tori. [O4, (3.55)–(3.58), lines 879–940][4rot] · [O3, (2.34)–(2.36), lines 700–753][3rot]

**CHECKED.** Introduce independent coarse Haar orientations in $S^3$ with identity at the pinned boundary. They act by left multiplication in O(4). For O(3) use the cover $S^3\to SO(3)$ acting on $S^2$. Conditional on the relative ring spins, the orientations have finite-range interactions. The profile estimate is uniform over the trial orientations around a vertex. Disjoint collars in a bounded colouring give $\Pr(E\text{ all bad})\le\zeta^{|E|/C}$. At a good vertex a one-site conditional density minorizes $e^{-\epsilon}$ times Haar, also under a partial reveal. A fixed disagreement path of length $r$ has averaged cost at most $(1-e^{-\epsilon}+\zeta^{1/C})^r$, which beats the bounded-degree path count. Comparing with a common rotation at a pinned boundary and Haar-averaging kills the one-site mean. Conditioning around $x$, away from $y$, gives

$$
 |\mathbb E\,O(q_x)O'(q_y)|\le C\|O\|_\infty\|O'\|_\infty e^{-c d(x,y)/s}
$$

for **any bounded Haar-centered one-site function** $O$ and bounded one-site $O'$ in the unpinned geometry. This stronger class of *one-site tests* is used below. A bond energy is unchanged by the common rotation, so that averaging step gives it no decay estimate. [O4, (3.59)–(3.62), lines 943–1015][4charged] · [O3, (2.37), lines 755–824][3charged]

**CHECKED — the actual neutral comparison.** Restore the untwisted, unpinned, zero-field ferromagnet with arbitrary $0\le\beta_e\le b$, including bonds set to zero. In O(4), write $q=(\cos\alpha\,z,\sin\alpha\,w)$ with $z,w\in S^1$ and one-site angle law $\sin(2\alpha)d\alpha$ on $[0,\pi/2]$. In O(3), $z\in S^1,\ w=\pm1$, and the angle law is $\cos\alpha\,d\alpha$. Given all $\alpha$, the two sectors are independent, with strengths $\beta_e\cos\alpha_x\cos\alpha_y$ and $\beta_e\sin\alpha_x\sin\alpha_y$. Each circle in turn splits into $(\tau^1\cos\gamma,\tau^2\sin\gamma)$ with two independent zero-field ferromagnetic Ising models conditional on the unsigned angles. Positivity of XY cosine-energy means and their covariances follows by the doubled-angle Ginibre argument. Ising has the corresponding signs and coupling monotonicity. Mixed log derivatives of each angle marginal are nonnegative because products of first coupling derivatives have the same sign within each sector, and the mixed endpoint derivative of an edge strength is nonnegative. The angle law is associated. These statements apply to the conditional circle/sign models. General $O(3)$ or $O(4)$ componentwise association is unnecessary. [O4, §3.11.1–2, lines 1018–1089][4assoc] · [O3, §2.5, lines 826–891][3neutral]

**PROVED — how the powers and the conditional means enter.** In one XY sector let $c_{ij}=\langle s_i\cdot s_j\rangle$. For reflection in a coordinate, condition on the unsigned reflecting coordinates and the perpendicular components. Ising cluster signs then give $\mathbb E[|x_i||x_j|{\bf1}_{i\leftrightarrow j}]=c_{ij}/2$ in this zero-field circle law by rotation invariance. The uniform one-site marginal gives $\Pr(|x_i|<t)\le Ct$. Hence $\Pr(i\leftrightarrow j)\le Ct+C t^{-2}c_{ij}\le C'c_{ij}^{1/3}$ after optimizing. An odd sign test and the angle $\gamma-\pi/4$ (odd under coordinate exchange) have their two-point expectations bounded by this connection probability times their sup norms. For associated variables $X_i$,

$$
 |{\rm Cov}(f,g)|\le\sum_{ij}{\rm Lip}_i(f){\rm Lip}_j(g){\rm Cov}(X_i,X_j).
$$

Apply association to $\sum_i{\rm Lip}_i(f)X_i\pm f$ and the analogous functions for $g$. This bounds the conditional sign covariance, including the direct sign sector in O(3). [O4, (3.63)–(3.65), lines 1024–1104][4assoc] · [O3, (2.38), lines 847–882][3neutral]

**CHECKED.** The total covariance has a second term, ${\rm Cov}(\mathbb E[F\mid\gamma],\mathbb E[G\mid\gamma])$. These conditional means can depend on angles at every site. In the conditional sign law cut bonds crossing a radius-$u$ neighborhood of each support, $u$ a fixed fraction of the separation. Hold the **original angle marginal** fixed. The resulting means are local. Differentiating with respect to one angle acts only on the observable and the incident couplings, bounding each individual Lipschitz norm by $C(1+b)L_F$, $L_F=\|F\|_\infty+\max_i{\rm Lip}_i(F)$. Restoring the cut bonds integrates covariances with their sign products. Coupling monotonicity dominates the weakened sign correlations by the original conditional correlations. This gives (3.65), with sums of $c_{ij}^{1/3}$ over separated neighborhoods and from each support to the endpoints of its own cut.

At the outer $\alpha$ level the normalized circle coordinates and $\alpha-\pi/4$ for O(4), or the circle coordinates, ${\rm sign}(q_3)$, and $\alpha-(\pi/2-1)$ for O(3), are bounded Haar-centered one-site functions. The charged bound therefore controls $\mathbb E_\alpha c^t_{ij}$ and ${\rm Cov}(\alpha_i,\alpha_j)$. Jensen transfers it to $\mathbb E_\alpha[(c^t_{ij})^{1/3}]$. Cut and restore the outer sector bonds as well, on the original $\alpha$ marginal. Here the restoration cost uses the *inner* conditional bound for $F$ against the distant cosine or sign bond. Boundedness of the means makes $L^1$ control sufficient. This proves the comparison needed for even $q_x\cdot q_y$, including under all the intermediate cuts. [O4, (3.65)–(3.67), lines 1091–1181][4neutral] · [O3, (2.38)–(2.39), lines 868–922][3neutral]

**CHECKED — outputs and boundary conditions.** For O(4), Thm. 3.1 proves (3.2) with a polynomial $C(1+b+|A|+|A'|+d)^{20} L_FL_G$ multiplying $e^{-cd/\Xi(b)}$, $\log\Xi(b)=\pi b+C\sqrt{(1+b)\log(2+b)}$, all $b\ge0$. For O(3), Prop. 2.1(i) gives (2.2) with fixed polynomial power $p$ and $X(b)=C e^{(4\pi-\eta)b}$, $b\ge b_0$. Here $d$ is maximum-norm distance, periodic on a torus. These are covariances of bounded **local Lipschitz** functions on unpinned rectangular tori whose two sides are at least $C\Xi(b)$ or $CX(b)$, respectively. The same estimates hold on every finite free subgraph with ambient distance. Constants are uniform over individual edge weakenings. The homogeneous local periodic limit is unique by cutting around a fixed support to the same free region. The estimate depends explicitly on the supports and their separation. It gives no uniform decay assertion for arbitrary nonlocal torus observables or for bond energies under arbitrary fixed boundary spins. [O4, Thm. 3.1, lines 14–57][4pre] · [O3, Prop. 2.1, lines 10–51][3pre]

**PROVED from these outputs.** At fixed $0\le t\le b$, cut the same free patch about a central bond out of both tori. Restoring any edge of strength $t$ changes the central expectation by the integral of a connected bond–bond covariance. The central bond is at distance of order the shorter period from the cut. The number of cut bonds and the support prefactors are polynomial. After the cuts the central expectations coincide. Thus the difference of the original local bond expectations is at most a polynomial times $e^{-c\min(n,w)/X(b)}$, or $e^{-cn/\Xi(b)}$ in the O(4) square. Hold the maximum-strength parameter $b$ fixed while integrating.

Here $t$ is the common homogeneous inverse coupling before cutting. On a homogeneous square $\partial_t\Delta_t(n,n)=8n^2(e_t(n)-e_t(2n))$, with $e_t$ a single horizontal bond mean. On a rectangle the derivative is $4nw$ times the sum of the horizontal and vertical differences. Since $\Delta_0=0$, integration gives the upper bound. Transfer positivity in both directions gives the lower bound $0\le\Delta$. This is O(4) (3.3) and O(3) Prop. 2.1(ii), (2.3), for homogeneous even periods, in O(3) with bounded aspect and $\min(n,w)\ge CX(b)$. Explicitly, O(3) gives $0\le\Delta_b(n,w)\le C(1+b+n+w)^p e^{-c\min(n,w)/X(b)}$ when $\kappa^{-1}\le n/w\le\kappa$, with constants allowed to depend on fixed $\kappa\ge1$. O(4) gives $0\le\Delta_b(n,n)\le C(1+b)^pn^pe^{-cn/\Xi(b)}$. Only the even bond comparison is needed for this partition-function derivative. [O4, (3.69)–(3.70), lines 1246–1282][4cut] · [O3, end of Prop. 2.1, lines 924–943][3cut]

## Which cutoff supplies the gap estimate?

**CITED — the inputs to O(3) §8.** Along ordinary, admitted trajectories with the same prescribed terminal inverse coupling $H$, Prop. 6.2 (6.5) gives

$$
 a_N=L^{-N},\qquad \beta_N=H+\gamma N+O_{L,H}(\log(2+N)),\qquad
 \gamma=(\log L)/(2\pi).
$$

Here $L$ is fixed and sufficiently large, then $H$ sufficiently large for the estimates. Prop. 6.3 aligns the final $K$ layers of trajectories $N\ge K$, with zero *terminal* coupling discrepancy. The one-step bound (5.2) contracts the shape discrepancy by $q<L^{-2+\upsilon}$, with separate errors for mismatched couplings and free histories. The coupling discrepancy itself has a terminal boundary condition. Prop. 6.3 solves these coupled inequalities with bounded incoming shape, obtaining $C_H(1+K)^C\rho^{K-j}$ for the combined discrepancy at layer $j$, where $\rho<L^{-2+\upsilon}$. At $j=0$ the strict inequality absorbs the polynomial in $K$. In (6.9) the scalar-stripped exponents differ by at most $D_Hv\delta_K$ on admitted terminal volume $v$, the weighted per-site covering-activity discrepancy by $D_H\delta_K$, and $\delta_K=L^{-(2-\upsilon)K}$. These are results about exact densities with regular and large-gradient terms. A beta-function coefficient alone supplies neither estimate. [O3, Thm. 5.1 (5.2)][3rg] · [(6.5), lines 160–179][3shoot] · [(6.8)–(6.9), lines 260–344][3match]

**PROVED from (6.9) and (7.2).** On a common terminal rectangle write $\widehat Z_i=\int e^{X_i}\Xi_i$, with the per-volume bulk scalar removed. Prop. 7.1 uses the standard positive, reflection-positive base endpoint on an admitted axis torus, a common set of covering rules, and the weighted activity cap. Its integrated comparison gives
$\int e^{X_1}|\Xi_2-\Xi_1|/\widehat Z_1\le e^{\varepsilon}-1$, since summing the support-hit discrepancy over sites gives $\varepsilon=D_Hv\delta_K$. For two actual endpoints $\Xi_2\ge0$ and $e^{-\varepsilon}\le e^{X_2-X_1}\le e^\varepsilon$. Thus $\widehat Z_2/\widehat Z_1$ lies between $e^{-\varepsilon}(2-e^\varepsilon)$ and $e^{2\varepsilon}$. For sufficiently small $\varepsilon$, $|\log\widehat Z_2-\log\widehat Z_1|\le C\varepsilon$. At volume $4v$ use the same argument with $4\varepsilon$. Each exact bulk scalar is proportional to the terminal area and cancels between $4\log Z(v)$ and $\log Z(4v)$ within its own trajectory. The resulting defect difference is $O_H(v\delta_K)$, uniformly in $N\ge K$. [O3, Prop. 7.1 (7.2), lines 62–81][3int] · [§7.6, lines 588–607][3intuse]

**PROVED — second decisive inequality, O(3) (8.3).** Fix a finite list of positive rational aspect pairs $(u_1,u_2)$. At reference depth $K$, (2.1) and (6.5) give the *microscopic* length bound

$$
 X(\beta_K)\le C_H(1+K)^{C_H}L^{(2-\eta/(2\pi))K}.
$$

Thus the available upper bound on the *physical* mixing length $a_K X(\beta_K)$ costs $L^{(1-\eta/(2\pi))K}$ up to a polynomial. Here $\chi$ denotes a size exponent. Take a physical reference side $m_K\asymp L^{(1-\chi)K}$, rounding to an allowed common multiple to clear denominators and impose even tile counts and periods. Substituting the rounded size gives the two bounds

$$
 \frac{\min(u_i)m_K L^K}{X(\beta_K)}
   \ \ge\ c_H(1+K)^{-C_H} L^{(\eta/(2\pi)-\chi)K},\qquad
 m_K^2\delta_K=O\!\left(L^{-(2\chi-\upsilon)K}\right).
$$

The first ratio must grow, the second product must vanish. They do so precisely with strict exponential room in this choice when

$$
 \boxed{\quad \upsilon/2<\chi<\min(1,\eta/(2\pi)) .\quad}
$$

Equivalently the paper needs $2-\chi>(4\pi-\eta)/(2\pi)$ and $2(1-\chi)<2-\upsilon$. The **volume loss** is the terminal area $u_1u_2m_K^2$ (four times this on the doubled test). The **contraction loss** is $\upsilon$ off exponent two. The mixing margin is $\eta/(2\pi)-\chi$ per depth in base $L$, and the density margin is $2\chi-\upsilon$. Existence requires sufficiently small $\upsilon$, in particular $\upsilon<\eta/\pi$. Without the strict saving below $4\pi b$, this choice has no positive window. The microscopic preliminary exponent is $4\pi-\eta$ per unit of inverse coupling, versus the one-loop length exponent $2\pi$. Their ratio is $2-\eta/(2\pi)$. In physical units one subtracts one more power of $L^K$ for the lattice spacing. [O3, (2.1), (2.33)][3seed] · [Prop. 8.1 (8.1)–(8.3), lines 33–107][3ref]

**CHECKED — order of limits.** Apply Prop. 2.1(ii) at $\beta_K$ to $(u_1,u_2)m_K L^K$. Its exponential beats the polynomial in the microscopic periods since the side/length ratio itself grows exponentially in $K$. The defect tends to zero at this *reference* cutoff. For every $N\ge K$, compare the two cutoffs on the **same terminal** rectangle of side factors $(u_1,u_2)m_K$. The preceding bound on the defect difference is uniform in $N-K$. If only consecutive estimates are used at this same physical side, the tail costs at most $C_Hm_K^2\sum_{j\ge K}L^{-(2-\upsilon)j}=O_H(m_K^2\delta_K)$. Prop. 6.3 already gives the direct comparison. Choose **one** $K_0$ making the reference defect plus comparison error $\le2^{-10}$ simultaneously for the finite aspect list, then **freeze** $M_0=m_{K_0}$. For each finer $N$, the physical side is $M_0$, the microscopic sides are $(u_1,u_2)M_0L^N$, and (8.2) holds there. Applying the preliminary bound afresh on a fixed physical side at $\beta_N$ would not give this result. §8 treats the shot family. For the later family $\beta=\vartheta_N+s,\ |s|\le R$, Lemma 13.4 retunes the reference trajectory to the same terminal coupling and obtains (13.6) uniformly. This extra matching is needed to change the quantifier on $\beta$. [O3, Prop. 8.1, lines 54–107][3ref] · [Lemma 13.4, lines 274–325][3offset]

**CHECKED — the corresponding O(4) passage.** Prop. 9.1 compares the defect $D_N(h;M)=\Delta_{\beta_N(h)}(ML^N,ML^N)$ with $D_K(h;M)$ at *equal* terminal coupling $h\in I_H$. For admitted $N\ge K$ large, dyadic $M\ge M_{\min}$, $(2M)^2\le e^{c_HK}$, the difference is at most $C_H e^{-d_HK}$. This uses Thm. 7.2, matched complete terminal representations, and Thm. 8.2, comparison on a common good set with small exceptional probability under **both** normalized laws. The exact per-area scalar cancels. Calibration (9.4) gives $\beta_K(h)=(\log L)K/\pi+(\log K)/(2\pi)+O_{L,H}(1)$. Pick dyadic $M_K$ with $\log M_K=K^{3/4}+O(1)$. Then

$$
 \log\!\frac{M_K L^K}{\Xi(\beta_K(h))}
       =K^{3/4}-O_{L,H}(\sqrt{K\log K}),\qquad 2\log(2M_K)=o(K).
$$

The first inequality makes Thm. 3.1's preliminary test small, the second admits comparison even on the doubled torus. Freeze $K_0,M_0=M_{K_0}$ once the test plus comparison error is $\le2^{-10}$, uniformly in $h$. Thm. 9.2 carries the test to every admitted $N\ge K_0$. Prop. 7.1 covers all sufficiently large bare couplings. The resulting cutoff bound is $m_{\rm lat}(\beta_N(h))\ge(\log2)/(M_0L^N)$, or $c\sqrt\beta e^{-\pi\beta}$ at large $\beta$. The preliminary length by itself includes a divergent loss on this physical scale. [O4, Prop. 9.1, (9.1)–(9.4), lines 11–95][4compare] · [Thm. 9.2, lines 97–139][4freeze]

**PROVED from the positive-transfer criterion.** For either homogeneous model $Z(n,w)={\rm Tr}\,T_w^n$. The cross-row factors $e^{\beta s\cdot s'}$ have positive tensor-power expansions, and the within-row factors multiply both sides equally. Thus the eigenvalues are nonnegative. Strict positivity of the integral kernel makes the top eigenvalue simple. Put $p=2\log Z(n,w)-\log Z(2n,w)$, and $q$ for doubling in the other direction. For $t_i=\lambda_i^n/\sum_j\lambda_j^n$, $e^{-p}=\sum_i t_i^2\le t_1=1/(1+s_n)$, where $s_n=\sum_{i\ge2}(\lambda_i/\lambda_1)^n$ is the relative excited trace. It follows that $s_n\le e^p-1$. Since $s_{2n}\le s_n^2$, $p(2n,w)\le2(e^p-1)^2\le4p^2$ for $p\le1/4$. The identities $\Delta=2p(n,w)+q(2n,w)=2q(n,w)+p(n,2w)$ give $p(n,2w),q(2n,w)\le\Delta$. Squaring once bounds $p(2n,2w)\le4\Delta^2$. The rectangle identity gives $q(4n,w)\le2\Delta+4\Delta^2\le3\Delta$. Squaring in the other direction then gives $\Delta(2n,2w)\le44\Delta^2\le64\Delta^2$ in the $\Delta\le2^{-10}$ regime. Iteration yields $\Delta(2^kn,2^kw)\le64^{-1}(64\Delta(n,w))^{2^k}\le64^{-1}2^{-2^k}$. On squares the bound $(\lambda_2/\lambda_1)^{2^kn}\le2p(2^kn,2^kn)\le\Delta(2^kn,2^kn)$ gives $\lambda_2(2^kn)/\lambda_1(2^kn)\le e^{-(\log2)/n}$.

All transfer sectors enter the trace. For a bounded continuous slab insertion $F$ spanning $r$ transfer steps, pointwise $|K_{w,F}|\le\|F\|_\infty T_w^r$ gives $\|K_{w,F}/\lambda_1(w)^r\|\le\|F\|_\infty$. Inserting the spectral bound between two slabs and taking the periodic limit yields the plane gap. With $n=M_0L^N$ the physical gap lower bound is $(\log2)/M_0$ in coarse-side units. For O(3), Thm. 8.4 takes an aspect list containing $(1,1),(1,25)$, augmented for half-period tests. On its dyadic rectangles a bounded observable supported within both half-periods has torus-to-plane error at most $C\|F\|_\infty e^{-c2^k}$. Plane observables in time slabs separated by $d$ transfer edges have covariance at most $\|F\|_\infty\|G\|_\infty e^{-(\log 2)d/(M_0L^N)}$. Cor. 8.5 gives the physical gap before constructing the continuum field. [O4, Lemma 2.1 and Prop. 2.2][4tv] · [slab insertion and periodic limit][4slab] · [O3, Lemma 8.2 and Prop. 8.3][3doubling] · [Thm. 8.4][3volume] · [Cor. 8.5][3phys]

## An independent spin bound and the missing boundary comparison

**CITED — Ding, Huang and Yang.** Their Hamiltonian (1.1) adds to the interior bond sum a coupling to each prescribed *external* boundary spin. In Theorem 1.1, integer $N\ge3$, $\beta>0$, (1.3) bounds the central spin magnetization by $c_\beta^{-1}e^{-c_\beta L}$ for boundary data constant across the boundary in each coordinate. Equation (1.4) bounds the spin two-point function by $c_\beta^{-1}e^{-c_\beta|x-y|_2}$ for $x,y\in B_{L/2}$ in the **free** box $B_L$. Remark 1.2 allows strengths $\beta\sqrt{J_xJ_y}$, $0\le J_x\le1$. This restriction ties together all edges at a vertex. Remark 1.3 leaves general spin boundary data open. The theorem supplies neither a bound for a pair of bond energies on a periodic torus nor the numerical dependence of the length on $\beta$ needed in (8.3). [DHY, pp. 1–2, (1.1)–(1.4) and Remarks 1.2–1.3, PDF text lines 24–102][dhy]

**PROVED — a repair within the same spin law.** Let $c_{xy}=\mathbb E(q_x\cdot q_y)$ in any finite unpinned, zero-field $O(n)$ ferromagnet with untwisted nonnegative edges, $n=3,4$. For a unit vector $\nu$, fix the perpendicular components and the magnitudes $r_x=|\nu\cdot q_x|$. The remaining signs have zero-field Ising couplings $\beta_e r_xr_y$. Expanding each Ising bond weight as $e^{J}[(1-p)+p\,{\bf1}_{\sigma_x=\sigma_y}]$, $p=1-e^{-2J}$, leaves independent fair signs on the connected components of occupied bonds. Rotational invariance gives

$$
 \mathbb E[r_xr_y{\bf1}_{x\leftrightarrow y}]=c_{xy}/n .
$$

Each site is Haar, so $\Pr(r_x<t)\le C_n t$ for $0<t\le1/2$, by the sphere coordinate density proportional to $(1-r^2)^{(n-3)/2}$. Splitting on the two small-coordinate events gives $\Pr(x\leftrightarrow y)\le 2C_n t+c_{xy}/(nt^2)\le C'_n c_{xy}^{1/3}$ after optimizing, using the trivial bound near one and a limit at zero. A bounded one-site function odd under reflection normal to $\nu$ is a sign times a function of the conditioned data. Its product with any bounded function at $y$ averages to zero on distinct components. This proves the same bound times the two supremum norms for such a pair.

For a general bounded $f$ of Haar mean zero, average $f(q)-f(Uq)$ over Haar $U\in O(n)$. Each $U$ is a product of at most $n$ hyperplane reflections. To see this, reflect $Ue_1$ to $e_1$ when they differ and continue on $e_1^\perp$. Telescoping the composition gives at most $n$ differences $h(q)-h(Rq)$ with $R$ a reflection and $\|h\|_\infty=\|f\|_\infty$. Each difference is odd under its own $R$. The estimate for each fixed $U$ is uniform in the factorization, so Haar averaging proves

$$
 |\mathbb E f(q_x)g(q_y)|\le C_n\|f\|_\infty\|g\|_\infty c_{xy}^{1/3}.
$$

This verifies how a spin **coordinate** bound can supply the bounded one-site tests of (3.66) or (2.39) for the very same law. The conditional decomposition and the two bond restorations above then bound two local bond energies. For example, DHY (1.4) gives an exponential covariance bound for two bonds in a free box when their enlarged neighborhoods and cut endpoints lie inside $B_{L/2}$. Fractional powers reduce the decay rate, and the polynomial counting factors are harmless at fixed $\beta$. For the proof of (3.69) or Prop. 2.1(ii) as written one still needs the input on the unpinned tori along the independent bond weakenings, at the required length as $\beta$ grows. The spin papers obtain that input through their pinned-cell and orientation estimates. [O4, embedded reflection and (3.64)–(3.67)][4neutralproof] · [O3, (2.38)–(2.39)][3neutral] · [DHY, Thm. 1.1, (1.4)][dhy]

**PROVED — a narrower interpolation also suffices.** Put a one-vertex-thick separating layer around the central patch and let $\lambda_x=t$ on the layer, $1$ elsewhere, $0\le t\le1$. With strengths $\beta\lambda_x\lambda_y$, the law at zero has the same detached inner free patch in both rectangles. The derivative at $t$ is a sum of covariances with layer bonds, each coefficient bounded by $2\beta$. This replaces independent bond control along this particular interpolation by control of site-factorized strengths, exactly the form in DHY Remark 1.2 with $J_x=\lambda_x^2$. It still requires a *periodic* bound for two separated bonds, in boxes of the right size as $\beta$ grows. This is the downstream use one can narrow. [DHY, Remark 1.2][dhy] · [O4, common-cutout comparison][4cut]

## The first O(2) obstruction

**PROVED.** The answer depends on whether the start includes the sharpened O(3) first square. In that start, the first dimension-sensitive implication is the conversion of a one-site second moment into a reduction of the **bond contact** in Lemma 2.3. A rotation about $v$ on $S^2$ has generator $J_v q=v\times q$ and $-J_v^2=I-vv^T$. This is the projector that made $\mathbb E(v\cdot q)^2$ pay for the contact. For a unit-speed planar rotation $J$, $J^2=-I$. The contact on an $S^1$ bond is $q_x\cdot q_y$, with no missing axial component. If the plane is embedded in $\mathbb R^3$, the available rotation axis is normal to that plane and the spin component along it vanishes identically. The angular score, the log-cutoff one-site Hessian and an angular fluctuation estimate survive. The contact saving used in (2.33) has lost its premise. [O3, (2.5)–(2.8)][3local] · [Lemma 2.3, lines 643–698][3seed]

**CHECKED — diagnostic in the allowed strength class.** Isolate an interior planar bond of strength $b$ by setting its incident exterior strengths to zero. Its common orientation is Haar for every $b$ and all pins. Thus each endpoint has $\mathbb E(v\cdot q)^2=1/2$ in every in-plane unit direction. The relative angle has density proportional to $e^{b\cos\theta}$. For each $0<\epsilon<2$, comparing $\{\cos\theta\le1-\epsilon\}$ with the positive-length arc $\{\cos\theta\ge1-\epsilon/2\}$ bounds its probability by $C_\epsilon e^{-b\epsilon/2}$. Hence the contact tends to one. An in-plane moment bound by itself cannot enforce $1-7u/8$ on each bond. This tests the local inference. The stiffness of a whole square still contains the current covariance, whose size this test leaves open.

**PROVED.** Starting only with $H_R\preceq bI$, both spin proofs also need a second, noncommuting current direction. In the XY model $s_e=\sin(\theta_y-\theta_x)$ and $D_us_e=\cos(\theta_y-\theta_x)(u_y-u_x)$. A rigid rotation leaves the current invariant. The transverse-current extraction used already in the proof of O(4) (3.10)–(3.12), or O(3) (2.12)–(2.13), has no second axis. In the long-step test there is no unit $A'=-a\times A$ and hence no Ward pairing producing the positive leading numerator in (3.43) or (2.25). The single-axis Hessian, total variance, Gaussian augmentation, the commuting-derivative identity and the two-dimensional annular logarithm can all hold without that signal. Their validity does not imply a gain exceeding $v-h$. This identifies the first use in the proof with the crude start, as well as the earlier missing input if one demands O(3)'s improved seed. [O4, Lemma 3.2 and (3.12)][4mom] · [O3, current moments][3mom] · [O4, (3.43)–(3.44)][4sig]

**CITED.** In the homogeneous nearest-neighbour XY model on $\mathbb Z^2$, van Engelenburg and Lis, Theorem 1(ii), give a power-law *lower* bound on the spin two-point function at and below the transition temperature. A positive exponential mixing rate in the full chain would contradict this bound. The algebra above locates the failure without assuming an exact value for the XY helicity modulus. [van Engelenburg–Lis, p. 2, Theorem 1, PDF text lines 75–95][xy]

## Five stages of a proposed Wilson calculation

The middle column is **CHECKED** against the cited spin arguments above. The right column is **GUESSED** as a list of requirements for a four-dimensional Wilson proof. A local action, a positive transfer operator and a perturbative running coupling have different jobs in this chain.

| Stage | Spin implication and source | What the Wilson analogue would have to supply |
|---|---|---|
| Start | O(4) (3.4)–(3.6) and O(3) (2.6)–(2.8) bound the pinned twist form above by $bI$. O(3) Lemma 2.3 adds a saving on the first square that pays more in subsequent length than that square costs. [O(4)][4local] · [O(3)][3seed] | Specify a continuous change of physical boundary data or background curvature, its normalization, directions and pins. Derive its current, contact and upper bound. If the reference-box arithmetic needs an initial saving, price it for this contact. |
| Class | Complete interface rings make the interiors conditionally independent, preserve all microscopic edge conditions, and give the Hessian sum (3.16) and the negative variance in (3.19). This holds for every new pin. O(3) Lemma 2.2 states the quantifiers. [O(4)][4cells] · [O(3)][3iter] | Choose complete interface links, allocate shared plaquette actions consistently, and handle boundary gauge equivalences and constraints. Show that conditioning and every trial physical deformation stay in a class on which the estimates are uniform. |
| Long step | The noncommuting current, the same-frequency gradient estimate and the crossed-term bound give (3.50)–(3.51) or (2.28)–(2.29). The lower bound on the augmented variance pays $v-h$ and lowers the *upper* bound at $\ell R$. [O(4)][4steps] · [O(3)][3gain] | Exhibit a nonzero signal for a physical current and an upper bound on the full divergence variance, including the crossed term. Their quotient must beat the augmentation cost and errors for every pin. The two-dimensional mode weight and coefficient would require a new calculation. |
| Short step | O(4) (3.52)–(3.54) and O(3) (2.30), Lemma 2.2, give $h_{\rm next}\le h-c\min(h,1)$ on polynomial enlargements, all the way to $B^{-D}$. [O(4)][4steps] · [O(3)][3gain] | Prove a uniform gain down to the small-response threshold. Control the number of steps, total physical size, and any small-field or large-field errors at every proposed next size. |
| Exit | Cheap rotations give Haar-centered one-site decorrelation. The conditional ferromagnets then control even bond covariances along cuts. Integrating in the coupling makes $\Delta$ small on one reference torus. O(4) Prop. 9.1 or O(3) Props. 6.3, 7.1 and 8.1 carry this to a fixed physical box at finer cutoffs. Two-direction positive transfer gives the full excited-trace bound. [O(4)][4neutral] · [O(4) transfer][4freeze] · [O(3)][3ref] · [O(3) transfer][3trace] | Connect the small response to *gauge-invariant* local energies in the periodic and weakened laws used to compare volumes. Establish a reference defect with an explicit length and compare the normalized partition functions at each finer cutoff on that same physical box and its double. If the integrated error is proportional to the coarse four-volume, that volume times the discrepancy must be small. Verify the final trace criterion in the required physical sectors. |

**PROVED — why the direct twist fails at the start.** Under a site gauge change $U_{xy}\mapsto g_xU_{xy}g_y^{-1}$, the plaquette product based at $x$ becomes $g_xU_pg_x^{-1}$. Its trace is constant pointwise. Haar change of link variables gives the same pinned integral for boundary data related by this change. Following that orbit therefore yields zero action score and zero physical response. The abstract Gaussian augmentation can manufacture variance even on this orbit. It gives no information about a plaquette-energy correlation. A possible correction is to prescribe boundary holonomies with *changing conjugacy class* and differentiate their free energy. The first unsupported arrow is the identification of a physical, pin-uniform Wilson response with the spin response. Even granting a candidate start and closed class, the first unsupported estimate is the long-step lower variance bound with enough gain for *that* response. None of the spin lemmas establishes either statement for links. **ARGUED.** Controlling this one response would still leave the neutral comparison and the cutoff-uniform partition-function comparison as separate obligations.

## Comparison with the three prior reads

The source list gives repository-relative paths. Line numbers refer to commit `8cb2f025c`.

- **CHECKED — row 1007.** Lines 48–54 and 102–109 correctly limit the DHY theorem to spin observables with specified box boundary conditions. The missing input to the periodic energy derivative can be stated more narrowly than general boundary mixing. Bond–bond covariances on unpinned tori with weakened bonds along the collar suffice. The same-law reflection argument above repairs the free-box observable implication. Its hypotheses end before the change to periodic, independently weakened tori. Lines 201–211 correctly connect a *small* square defect to excited weight. In the notation of Lemma 8.2 one already has $s_n(2n)\le e^{p(n,2n)}-1\le e^{\Delta(n,n)}-1$. The repeated bound in line 191 reads $64^{-1}2^{-2^k}$ in (8.8). Line 212 attributes a near-$L^{-2}$ contraction to the O(4) construction. Its stated full comparison instead uses $L^{-1}<q<1$, and its regular-error estimate costs $C/L+o(1)$. The sharper contraction is used in O(3). [O(4), Thm. 5.1][4rg] · [O(4), Lemma 5.5][4error] · [O(3), (5.2)][3rg] · [Prop. 6.3][3match] · [O(3), (8.6)–(8.9)][3doubling]
- **CHECKED — row 1009.** Lines 102–118, 175–199 and 205–214 of the pinned-cell read locate the Gaussian, the two neutral localizations and the one-cutoff use of O(4) mixing. There are three qualifications. First, (3.20) supplies Gaussian tails for integration by parts. The bound on $V''$ in (3.25) is an **upper** bound on a good event. Global log-concavity does not follow from it. Second, lines 351–356 and 459–469 infer that Lemma 2.3's saving is available for $S^1$. The planar generator calculation above removes that inference and the resulting credit for a universal one-axis saving. Third, at the endpoint $\eta=\upsilon=0$ mentioned in lines 339–342, an exact $L^{-2}$ contraction alone supplies no room. At leading powers the mixing bound needs $m_K/L^K$ large and the volume error needs $(m_K/L^K)^2$ small. A further favorable subleading estimate would have to pay the logarithm of the mixing prefactor as well. In the actual proof Lemma 2.3 and (8.3) give strict room. [O(4), (3.20)–(3.21)][4gauss] · [O(4), (3.25)][4bandhyp] · [O(3), Lemma 2.3][3seed] · [O(3), (8.3)][3ref]
- **CHECKED — row 1010.** Lines 138–150 and 176–182 of the continuum read settle the alternative posed in lines 43–44. The mixing input is at the bare $\beta_K$ on the original nearest-neighbour model. $H$ labels the matched terminal densities. Holding $M_0=m_{K_0}$ fixed is what gives a cutoff-uniform physical length. Lines 153–170 correctly identify the second superscript in (8.8). The algebra described in line 160 uses compatible rectangular traces, positivity in both directions and a defect already below threshold. It cannot supply the initial small defect. The cutoff comparison uses the strict volume margin even when the later trace argument has no dependence on the spin dimension. [O(3), Prop. 8.1][3ref] · [rectangular transfer estimates][3doubling]

**CHECKED — scope of verification.** I derived the Ward-to-variance quotient and the reference-box inequalities above from the pinned primary texts and checked the signs and domains of the intermediate steps against their source lines. I used the stated current-moment, weighted-current, coarse-orientation and exact renormalization estimates where identified. This is a reconstruction of their use, with the complete effective-density matching and covering estimates cited as inputs. The checks are analytic. No enumerated finite computation or numerical fit enters the proof, and no Lean job was run.

### Repository sources for the prior-read comparison

- Row 1007, lines 48–54, 102–109 and 186–212, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/prior/gap-2don-proofs-read-opus.md`.
- Row 1009, lines 102–118, 175–199, 205–214, 329–356 and 459–469, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/prior/gap-o4-pinned-cell-read-opus.md`.
- Row 1010, lines 43–61, 138–170 and 176–182, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/prior/gap-o3-continuum-rg-read-opus.md`.

[4pdf]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/paper.pdf
[4intro]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/introduction.tex#L4-L25
[4local]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L73-L129
[4mom]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L134-L192
[4cells]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L194-L251
[4gauss]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L254-L327
[4bandhyp]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L338-L440
[4bands]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L396-L510
[4annulus]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L519-L577
[4sig]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L697-L725
[4weighted]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L598-L694
[4cross]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L727-L787
[4steps]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L789-L875
[4rot]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L879-L940
[4charged]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L943-L1015
[4assoc]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L1018-L1104
[4neutral]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L1091-L1181
[4neutralproof]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L1064-L1181
[4pre]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L14-L57
[4cut]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L1246-L1282
[4assembly]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/assembly.tex#L11-L139
[4compare]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/assembly.tex#L11-L95
[4freeze]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/assembly.tex#L97-L139
[4slab]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/finite-volume.tex#L151-L213
[4tv]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/finite-volume.tex#L15-L155
[4rg]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/renormalization.tex#L253-L290
[4error]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/renormalization.tex#L1144-L1156
[3pdf]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/massive-continuum-o3.pdf
[3intro]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/introduction.tex#L6-L21
[3local]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/preliminary.tex#L60-L125
[3mom]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/preliminary.tex#L125-L178
[3gain]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/preliminary.tex#L369-L603
[3iter]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/preliminary.tex#L179-L198
[3seed]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/preliminary.tex#L605-L698
[3rot]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/preliminary.tex#L700-L753
[3charged]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/preliminary.tex#L755-L824
[3neutral]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/preliminary.tex#L826-L922
[3pre]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/preliminary.tex#L10-L51
[3cut]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/preliminary.tex#L924-L943
[3shoot]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/shooting.tex#L160-L179
[3rg]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/rg.tex#L80-L123
[3match]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/shooting.tex#L260-L344
[3int]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/comparison.tex#L62-L81
[3intuse]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/comparison.tex#L588-L607
[3ref]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/trace.tex#L33-L107
[3offset]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/volume.tex#L274-L341
[3trace]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/trace.tex#L33-L253
[3doubling]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/trace.tex#L141-L256
[3volume]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/trace.tex#L307-L344
[3phys]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/trace.tex#L421-L437
[dhy]: https://arxiv.org/pdf/2611.04908v1#page=2
[xy]: https://arxiv.org/pdf/2110.09465v2#page=2

RESULT: PROVED from the cited spin estimates, the pinned response gives a variance gain and a small reference-box defect, and matched effective densities carry that defect to every finer admitted cutoff at one fixed physical size. The planar contact saving and the direct use of a free-box spin bound on periodic bond energies both fail as inferences. The first unproved Wilson step is a physical twist with a uniform pinned response. Given such a start, its long-step variance gain is the first missing scale estimate.
