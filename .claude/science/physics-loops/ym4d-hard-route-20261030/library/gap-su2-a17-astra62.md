# Repo search

**CITED.** Row 1829 at `7c8cc3c3e`. I searched `origin/main` (`8b11ae2bb95`) and `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141` in the full repository. The search for `U1-TRAJ`, `gap-su2-a17`, the two fractions near “heat”, “sign” or “agreement”, and `late-time large-angle` returned no lines. Two further five-ref searches for monopole cooling, phase slip, principal-branch Duhamel, outward velocity, crossing barriers and neutral charge clusters returned no lines in the paired or exact expressions searched. A capped method search used `Wilson flow`, plaquette or curvature gradient flow, `DeGrand–Toussaint`, and phase slip. The pertinent hits were as follows.

- PR 10114, `ym4d-existence/EXISTENCE.md`, X-FLOW and X-FLOW-NL, lines 427–450. The Wilson flow on a finite compact link space is smooth and equivariant. Its curvature derivative at the flat field is componentwise heat on exact forms. The statement concerns a derivative at one field. Its `checks/x1_criteria.md` tests that derivative on small tori.
- Main, `research/mass-gap/library/gap-skeleton-max.md`, Lemma 2 (HF3), gives the derivative at time zero of the squared norm of a gap eigenfunction under Wilson flow. Main, `docs/MONOPOLE_DERIVED_NOTE.md`, lines 126–142, distinguishes the bare Dirac string energy from a sector free energy. Neither hit supplies the late flow law.
- The November 8 digest identifies PR 10141's free retained-background estimate in `research/ym4d/library/tp1.md` as conditional. In this lane, row 1822, Theorem 2A(3), gives the continuous-lift Duhamel identity and the exact ODE for the unwrapped first Fourier wave. Row 1823 proves the compact heat limit (12), the initial defect price and (16). Check 1824 supplies the fraction in (A17) and identifies the overcount of lift jumps. Row 1814 defines the actual loop. FINISH assigns (A17) to row 1829. The registry's R10 is a posterior score estimate. WMIX-SLICE concerns all whole-slice tests. The named prior file is absent. [November 8 digest](prior/repo-search-2026-11-08.md) · [Row 1822](gap-su2-magsign-u1-neon.md) · [Row 1823](gap-su2-u1traj-astra62.md) · [Check 1824](gap-su2-u1traj-check-opus.md) · [Row 1814](gap-purity-direction3-astra62.md)

**CITED.** The outline index led to Sussman and Alpoge, with Claude and Codex, source supplied at `31a47c543775`. Lines 1735–1762 give the symbol of the curl and its orthogonal projection. Lines 16952–16963 transfer a counterterm to a running Wilson coefficient. Lines 28085–28099 bound a sampled action observable under a Gaussian cutoff. CA-I 4209–4238 cites Bałaban, CMP 122b, Theorem 1, for the effective-density representation under the coupling bound $g_j\in(0,\gamma]$. The spatial cosine flow on one Wilson slice is a different evolution. [Index, chunk 02](sa-index/chunk-02.md) · [Chunk 15](sa-index/chunk-15.md) · [Chunk 25](sa-index/chunk-25.md) · [Obligations](sa-index/obligations.md) · [CA index](sa-index/ca-full/index.tsv) · [Bałaban quotations](lit-balaban.md)

**Finding.** (A17) remains open. Equation (17) controls large principal angles through the full flow time. Equation (18) leaves a signed integer contribution to the square. I can bound it for a field of total input action at most $81/10$. I have no such bound for the full Wilson ensemble.

## Plan

1. Check the prior-work inventory, the registry, and the cited rows. Record each relevant statement and its scope here.
2. Trace the signs, square, flow, and limit order to the indexed source. Fix a proof target that would imply or refute (A17).
3. Test that target against compactness, lattice gauge symmetry, the heat read, and the volume limit. Record each step and its proof status.
4. Check the argument against the original observable. Give the ladder update and result.

## The target

**CITED.** Fix the release data, integers $r\ge1$ and $b\ge4$, and physical flow time $r^2/8$. At cutoff $K$ put $s=rL^K$, $n=2048bs$, $u=n/512$, and $T=s^2/8$ in lattice units. Use the neutral 4D cosine law, with the eight electric cuts at their Wilson weights. There is no spatial twist. The coupling obeys $\beta_K/\log n\to11/(3\pi^2)$. On one slice, $F$ compares the squares of two cosine Fourier amplitudes of the imaginary part of the Wilson-flowed $s$-square. The square lies in plane 12. The two frequencies are $2\pi e_i/n$, $i=1,2$. The sign $H$ uses the same square and weights after scalar heat on the initial principal angles. The target is $\liminf_K|\mathbb E_u FH|\ge17/64$. Agreement probability at least $81/128$ in the lower limit suffices. A refutation requires some fixed $\epsilon>0$ and arbitrarily late $K$ with $|\mathbb E_u FH|\le17/64-\epsilon$. All limits below use this order. [Definition (1)](gap-purity-direction3-astra62.md) · [Heat read (12)](gap-su2-u1traj-astra62.md) · [Check 1824, steps 4 and 7](gap-su2-u1traj-check-opus.md)

## What a crossing contributes to a square

**PROVED by hand.** Work on a single finite slice, in any cut, with the counting inner product. Write $d$ for the spatial curl from links to faces, $D=dd^*$, $S_z=e^{-zD}$, and $P$ for the projection onto $\operatorname{ran}d$ on this slice. Write $\Delta$ for the positive, componentwise spatial Laplacian. Then $S_z=I-P+e^{-z\Delta}P$. Start the continuous plaquette lift at its principal values $a(0)=\alpha$. This choice works even when $d_2\alpha\ne0$, where $d_2$ takes faces to cubes. Put
$$
 y(v)=\operatorname{Arg} e^{ia(v)},\qquad k(v)=(a(v)-y(v))/(2\pi).
$$
Use right limits for $k$ at cut crossings. Each $a_p$ is real analytic on an open interval containing $[0,T]$, and $|\dot a_p|\le16$. There are finitely many changes of $k_p$ on this interval unless the component is constant on a cut, in which case it has no change. A touch with no change can use the common one-sided value. The two endpoint cut events are null under the Wilson slice law. At finite time the link flow is a diffeomorphism, and a plaquette on the cut defines a Haar-null set of links. Thus we may use $k(0)=0$.

Let $\chi_x$ indicate the oriented square. Its coefficients are integers. Its actual phase at $T$, relative to the phase of $S_T\alpha$, is
$$
 \arg W_x(T)-\langle\chi_x,S_T\alpha\rangle
 \equiv \int_0^T\!\langle D e^{-(T-v)\Delta}\chi_x,\,y(v)-\sin y(v)\rangle\,dv
 +2\pi\!\sum_{0<v\le T}\langle (I-S_{T-v})\chi_x,\,\Delta k(v)\rangle
 \pmod {2\pi}.                                                   \tag{1}
$$
Here $\Delta k(v)$ in the sum denotes the integer jump at $v$. In distributions $dy=-D\sin y\,dv-2\pi\,dk$. Variation of constants for $dy+Dy\,dv$ gives (1) since $DS_z=De^{-z\Delta}$ and $\langle\chi_x,\Delta k(v)\rangle$ is integral. An equivalent expression for the sum without $2\pi$ is $\int_0^T\langle De^{-(T-v)\Delta}\chi_x,k(v)\rangle\,dv$ by integration by parts. This last form uses signed occupation. A jump at the final instant costs zero modulo $2\pi$. An earlier jump can affect the final holonomy through the subsequent evolution.

**PROVED.** Two cancellations have different spatial costs. For a net jump $J=d z$ with integer link cochain $z$, its term in (1), before multiplication by $2\pi$, is congruent to $-\langle e^{-w\Delta}d^*\chi_x,z\rangle$ for $w=T-v$. The sum of absolute values of this test is at most $4s$ for every $w$, because $d^*\chi_x$ is its oriented boundary and heat contracts $\ell^1$. For an arbitrary one-face jump the test is $(I-S_w)\chi_x$. Its $\ell^1$ norm is at most $C s\sqrt{w}$ for $w\ge1$ and $Csw$ for $0\le w\le1$. Integrate $DS_z\chi_x$ from $0$ to $w$ and use the heat difference estimate $\|DS_z\chi_x\|_1\le Cs/\sqrt{1+z}$ from row 1823. Thus a localized exact integer curl can be charged to its link boundary throughout the flow. A single face jump generally changes the two adjacent cube charges. The same cancellation then requires an additional estimate. [Flow identity of row 1822](gap-su2-magsign-u1-neon.md) · [Heat kernel bound of row 1823](gap-su2-u1traj-astra62.md)

## Energy needed to reach the cut from inside

**PROVED by hand.** Let $V(z)=1-\cos z$. Consider a face of positive angle $x\le\pi$ on a spatial slice. Suppose the principal angles on its two cubes have zero signed sum around each cube. Orient the opposite face $h_j$ and the four sides $b_{jm}$ in cube $j$ so that
$$
 x=h_j+\sum_{m=1}^4 b_{jm},\qquad j=1,2.
$$
Orient the four coplanar neighbours $c_m$ as the central face. If its Wilson velocity is outward, then
$$
 \sum_m\sin c_m\ \ge\ 4\sin x+\sum_{jm}\sin b_{jm}.             \tag{2}
$$
Indeed each boundary edge occurs once with the opposite sign in a coplanar neighbour. A side has the sign induced by transporting the opposite face to the central one in the cube identity. Summing the four edge forces gives $\dot x=-4\sin x+\sum_m\sin c_m-\sum_{jm}\sin b_{jm}$. Reversing all signs gives the same test at a negative angle. The fifteen faces used here are distinct.

Put $q=2/\pi$. For every $z\in[-\pi,\pi]$,
$$
 V(z)\ge qz-11/50,\qquad
 V(z)\ge qz-\tfrac12\sin z-1/60,\qquad
 V(z)\ge \tfrac12\sin z-3/25.                                   \tag{3}
$$
Here $q<16/25$ by the elementary bound $\pi>25/8$. For the first inequality the only possible interior minimum of $V(z)-qz$ on $[0,\pi]$ is at $\arcsin q<3/4$. On $[0,3/4]$, Taylor's bound gives $V(z)\ge(61/128)z^2$. Completing the square costs at most $(32/61)(16/25)^2<11/50$. The two endpoints give zero. For the middle inequality let $g=V+\tfrac12\sin-qz$. On $[0,1/2]$, $g''\ge 7/8-1/4=5/8$ and $g'(0)\ge-7/50$, so $g\ge-(4/5)(7/50)^2>-1/60$. On $[1/2,\pi]$, $g'$ starts positive, increases to its maximum, then decreases to a negative value. Hence the minimum is at an endpoint, with $g(\pi)=0$. For $z<0$, both lower bounds follow from $V\ge0$, $\sin z\ge z$ and $q>1/2$. The last inequality follows from $\cos z+\tfrac12\sin z\le\sqrt5/2<1+3/25$.

Use (3) on the two opposite faces, the eight sides and the four coplanar neighbours in that order. Use (2) to remove the side sines. The energy on the fifteen faces is at least
$$
 G(x)= V(x)+2qx+2\sin x-79/75.
                                                                    \tag{4}
$$
At $x=\pi$ this is $371/75>11/\sqrt5$, since $5\cdot371^2>121\cdot75^2$. Thus the strict bound persists on a fixed interval $[\theta,\pi]$ with $\theta<\pi$. Static cube bounds alone omit the four coplanar faces in this calculation.

**PROVED by hand.** A finite-action field on the infinite 4D lattice obeys
$$
 S_4\ \ge\ (\sqrt5/2) S_{\rm sp}(0).                             \tag{5}
$$
Energies here omit $\beta$. Let $e_j=\sqrt{S_{\rm sp}(j)}$. The chord length of a plaquette is $\sqrt{2V}$. On a time cube the ratio of its spatial plaquettes is the product of four temporal plaquettes with signs. The triangle inequality for chords and then Cauchy–Schwarz on these four terms give $(e_{j+1}-e_j)^2\le16 S_{\rm time}(j)$. Each temporal plaquette belongs to four such cubes. Thus $S_4\ge\sum_j(e_j^2+(e_{j+1}-e_j)^2/16)$. The reciprocal of the $00$ entry of $(I+\Delta_{\mathbb Z}/16)^{-1}$ is $\sqrt5/2$. For example its entry is the average over $[-\pi,\pi]$ of $(1+(1-\cos k)/8)^{-1}$, which equals $2/\sqrt5$ by $t=\tan(k/2)$. Cauchy–Schwarz in this quadratic form proves (5).

**PROVED.** If $S_4\le11/2$ on the infinite lattice, its spatial Wilson flow on slice zero stays a fixed distance from the cut for all times. Row 1823's four-cube argument gives a uniform upper bound $\theta_0<\pi$ on all initial principal angles under this action cap. Its four-edge current argument excludes every charged cube under the same cap. Both are local bounds with a strict cost above $11/2$. Choose $\theta>\theta_0$ close enough to $\pi$ for (4). The initial principal spatial lift lies in $\ell^2$ because $z^2\le(\pi^2/2)V(z)$ on the principal interval. Its ODE on $\ell^2$ has a globally Lipschitz vector field and preserves the cube sums. Its spatial energy decreases since its derivative is $-\|d^*\sin a\|_2^2$. By (5) this energy is at most $11/\sqrt5$. At a first hit of $|a_p|=\theta$, all principal cube sums still vanish and the outward derivative is nonnegative. Equation (4) contradicts the energy cap. A first hit, if any occurs in a finite time interval, is attained at a face. The continuous image of that interval in $\ell^2$ is compact and has uniformly small tails. This proves the assertion. [Initial four-cube and current estimates](gap-su2-u1traj-astra62.md)

## A growing time interval in the actual compact law

**PROVED by hand.** There exist constants $c>0$, $\theta_1<\pi$ and $\delta>0$, independent of $K$, such that for any specified spatial face $p$ on the slice,
$$
 \Pr_u\!\left(\sup_{0\le v\le cR}|a_p(v)|>\theta_1\right)
 \le n^{-2-\delta},\qquad
 R=\left\lfloor \frac{\beta^{1/3}}{\log(2+\beta)}\right\rfloor.          \tag{6}
$$
Here the continuous lift starts from the principal angles. The probability includes all eight cuts. This gives a bound on creation of large angles by the actual dynamics at times that grow faster than $\log\beta$.

To localize (5), fix $J$ and use only the time slices $-J,\ldots,J$ with the temporal intervals between them. For a fixed spatial set of faces in a box define $e_j$ with just those faces at each time. The chord argument uses their incident temporal faces with multiplicity at most four. The minimum of $\sum_{-J}^J e_j^2+\sum_{-J}^{J-1}(e_{j+1}-e_j)^2/16$ at $e_0=1$ increases to $\sqrt5/2$. Indeed the finite minima are monotone by restriction and bounded by the infinite minimum. A diagonal subsequence of minimizers has $e_0=1$ and its infinite sum is at most their limiting energy by finite partial sums. Denote the finite minimum by $h_J$.

Choose $\theta_0<\theta<\theta_1<\pi$, with the initial near-cut price strictly above $11/2$ for $|\alpha|\ge\theta_0$. Choose $\theta$ close enough to $\pi$, then $J$ large enough, then $\eta>0$ small enough, that
$$
 G(\theta)-2q\eta>(11/2)/h_J.
$$
This is possible by the strict inequality after (4). Take the original spacetime plaquettes in a spatial box of radius $3R$ about $p$ and time radius $J+4$, including incident faces. Call their set $B$. Suppose their energy is at most $11/2$. Every principal spatial angle in the concentric box of radius $2R+2$ is below $\theta_0$ in absolute value. Every cube sum there is zero. The local witnesses of row 1823 fit in $B$ at late $K$. Also the spatial energy on that smaller box at time zero is at most $(11/2)/h_J$.

Among the disjoint spatial shells of fixed thickness four between radii $R$ and $2R$, one has energy $O(1/R)$. Each angle in it has modulus $O(R^{-1/2})$, since $z^2\le(\pi^2/2)V(z)$. In the middle of that shell truncate the initial real face array to zero outside a concentric box. Use the resulting array $\widetilde a(0)$ on $\mathbb Z^3$. It agrees with the true array on the inner box of radius $R-O(1)$. Its total energy is at most $(11/2)/h_J$. Each cube sum has modulus at most $\eta$ for sufficiently large $R$. Only cubes meeting the truncation surface can acquire an error, and all six faces of each such cube lie in the shell. No choice of a boundary link potential is needed.

Evolve $\widetilde a$ by the same face ODE. It conserves these real cube sums and decreases the energy on $\mathbb Z^3$. At a first outward hit of $\theta$ the right side of (4) loses at most $2q\eta$, because each identity for an opposite face and its four sides can miss $x$ by at most $\eta$. This contradicts the energy bound. The compactness argument in $\ell^2$ above justifies the first hit. Hence $|\widetilde a|<\theta$ for all flow times.

Extend the true finite-torus input periodically. The two face ODEs have componentwise Lipschitz matrix $|D|$, with row sum at most 16 and fixed spatial range. Their difference at time zero is at most $\pi$ and vanishes at all faces within graph distance $m\ge c_0R$ of $p$. Iterating the integral inequality bounds the difference at $p$ by $\pi\sum_{j\ge m}(16v)^j/j!$. This also follows by the convergent operator exponential on bounded arrays. Choose $c>0$ so $16ecR/m\le1/2$. For $v\le cR$, the bound is at most $2\pi\,2^{-m}$ by $j!\ge(j/e)^j$. At late $K$ this is less than $\theta_1-\theta$.

Thus the event in (6) requires $\sum_B V>11/2$ in the input. Row 1823 (4) gives probability at most $8[C\sqrt{1+\beta}]^{|B|}e^{-11\beta/2}$. Here $|B|\le C_JR^3$ and $R^3\log(2+\beta)=o(\beta)$. The exponent in units of $\log n$ tends to $-121/(6\pi^2)<-2$. Any fixed $0<\delta<121/(6\pi^2)-2$ works after increasing $K$. This proves (6). On row 1823's event $G_0$, its exact lift differs from this one by the time-independent $-2\pi N$. Equation (5) of that row bounds the density and multiplicity of $N$. The deterministic bound $|a_p(v)|\le\pi+16v$ therefore also pays the lifted large-angle integral on $[0,cR]$ in row 1823 (16), using a threshold at least $\theta_1$.

**PROVED consequence for an observable on the stated law.** Run spatial Wilson flow to $v_0=cR$, take its principal angles, then use scalar heat for $T-v_0$. Let $H'$ be the sign of its two square amplitudes. Then $\Pr_u(H'\ne H)\to0$. To see this, start on row 1823's event $G_0$ with the closed real lift $a^c(0)=\alpha-2\pi N$. The initial correction after final-time heat costs $O(s^2n^{-2-\delta'})$ in expected absolute square flux by that row's bounded filling. At $v_0$ the change from $a^c(v_0)$ to the principal values has the same bound with an extra $C(1+v_0)$ factor, by (6) and $|a_p(v_0)|\le\pi+16v_0$. Here $\delta'>0$ may be smaller than in (6). For the Duhamel integral from $0$ to $v_0$, the test $D e^{-(T-v)\Delta}\chi$ has bounded $\ell^1$ norm since $v_0<T/2$. The potential-norm inequality in the proof of row 1823 (16) holds with upper endpoint $v_0$ and bounds the integrated mean energy by $C(\beta^{-1}+\int_0^{v_0}Q)$. It bounds the mean absolute source $|a^c-\sin a^c|$ after integration by the same quantity. By (6) the extra integral is at most a polynomial in $R$ times $n^{-2-\delta'}$. Translation averaging over bases gives an amplitude error $o(\beta^{-1/2})$ in probability, since $\Pr(G_0^c)\to0$. On that scale row 1823 gives a two-dimensional Gaussian limit with positive variance in each independent coordinate. The two tie lines have limiting mass zero. This proves the assertion and, by time translation, gives the same midpoint limit as (12) for $H'$.

## What one bounded-action field can do by the final time

**PROVED by hand.** On a sufficiently large periodic torus, assume the **total** initial 4D action without $\beta$ is at most $81/10$. For the true flow all the way to $T=s^2/8$,
$$
 \sum_x\left|W_x(T)-\exp\big(i\langle\chi_x,e^{-T\Delta}\alpha\rangle\big)\right|
 \le C s^2\log(2+T).                                               \tag{7}
$$
The bound allows the flow to create, move and remove charges. It applies to a single bounded-action field, including fields above the cap in (6). Its per-base error at fixed $b$ is $O(\log n/n)$. The following details matter when two charges move across the torus.

Choose $J$ so $(81/10)/h_J<73/10$ using (5). Applied to all spatial faces on the time interval about the measured slice, the trace bound gives spatial energy $E<73/10$ at time zero and at every later flow time. A spatial cube of charge $m$ has signed face sum $2\pi m$. Identify a face with a dual edge and a cube with a dual vertex. At every flow time the charges can be paired by integer paths of bounded total length. Here is the energy argument.

- A charged cube pays at least $59/20$ on its six faces. The three alternatives of row 1823 are $3$, $2+5V(\pi/5)$ and $4$, and $\cos(\pi/5)<81/100$. Two adjacent charged cubes with a shared face of absolute angle $x$ pay at least $\min\{4,V(x)+10V((2\pi-x)/5)\}$. Each group of five outer faces has absolute sum at least $2\pi-x$. The second term decreases on $[0,\pi]$ since its derivative is at most $1-2\sin(\pi/5)<0$. At $\pi$ it exceeds $39/10$. Two charged cubes with disjoint faces pay at least $59/10$.
- Suppose a charge is alone in a box of dual radius $D_0$. The outward flux through each cubical shell is still $2\pi m$. For radii $j\ge1$ its $N_j=6(2j+1)^2$ edges therefore cost at least $N_j V(2\pi/N_j)$. For fixed absolute sum $2\pi$, a minimizer with a saturated angle costs at least two. Otherwise all angles are equal by the single-sum minimization in row 1823. The equal-angle cost here is less than two. These shells use disjoint faces. Taylor's bound gives $N_j V(2\pi/N_j)\ge(99/100)(\pi^2/3)(2j+1)^{-2}$. The infinite sum of $(2j+1)^{-2}$ from $j=1$ is at least $1/9+1/25+1/14$, by integration from $3$ for the last term. Together with $59/20$ and $\pi>25/8$ these bounds exceed $73/20$. Fix a finite $D_0$ for which the strict inequality holds.
- Join charged vertices within distance $2D_0+4$ in the maximum norm. A singleton component costs more than $73/20$ by the shells. Any larger component already costs more than $73/20$ on its first two cubes. The test faces for different components are disjoint. Since $E<73/10$, there is at most one component. The total charge is zero on a torus. Also the number of charged vertices is bounded because each face pays for at most two cubes. The component thus has bounded diameter, and positive and negative units can be joined inside a bounded box. Dualizing gives an integer face array $B$ of bounded $\ell^1$ norm with $d_2B=m$.

These bounds also hold if each cut in the definition of the principal angle moves by at most a fixed small $\varepsilon>0$. For precision, use a slightly smaller root bound than $59/20$ if needed. Each of the finitely many local inequalities that must exceed $73/20$ has a strict margin at $\varepsilon=0$. If it failed for a sequence $\varepsilon\downarrow0$, a convergent subsequence of the finitely many angle coordinates in $[-\pi-\varepsilon,\pi+\varepsilon]$ would violate it at zero. Integer sums and absolute flux lower bounds pass to the limit. This permits a choice of cuts that controls the number of jumps.

Choose each face's cut independently and uniformly within $\varepsilon$ of $\pi$, fixed throughout the flow. Write $y_p$ for the representative between cut minus $2\pi$ and cut, and $N=(a-y)/(2\pi)$. The expected total number of crossings over these auxiliary choices is at most
$$
 (2\varepsilon)^{-1}\int_0^T\sum_{p:\,\mathrm{dist}(a_p,\pi+2\pi\mathbb Z)\le\varepsilon}|\dot a_p|\,dv
 \le C E\sqrt T.                                                   \tag{8}
$$
The first bound follows by integrating the crossing count over levels on the monotone pieces of each analytic coordinate. Constant coordinates give zero for almost every cut. At most $E/(1+\cos\varepsilon)$ faces lie in this band at each time. Also $\int_0^T\|\dot a\|_2^2\,dv\le\|d\|^2 E$ by action dissipation. This proves the second bound. Almost every choice avoids simultaneous crossings since the image of a smooth time curve in the two cut coordinates has area zero. Fix a choice with at most $C(1+\sqrt T)$ crossings. These auxiliary cuts leave every holonomy fixed.

Use the bounded filling $B(v)$ of the instantaneous charge $d_2 y(v)/(2\pi)$, fixed by a rule depending only on the charges and zero for the empty set. Between crossings it is constant. At one crossing the array $\delta N+\delta B$ is closed, since $d_2a$ is conserved. It is supported in a bounded box. Indeed an unchanged component keeps its filling. Each changed component lies within bounded distance of a changed vertex, and the two changed vertices share the crossed face. A closed integer face array in such a box is $dz$ for an integer link array of bounded norm here. In dual variables split its bounded circulation into walks and commute perpendicular steps, filling each interchange with a plaquette as in row 1823 (5). Lifting the box to the cover is valid at large $n$, including at a periodic seam. Summing over crossings gives
$$
 N(v)=N(0)+B(0)-B(v)+dZ(v),\qquad \sup_v\|Z(v)\|_1\le C(1+\sqrt T).
                                                                    \tag{9}
$$
The initial $N(0)$ is supported on faces initially in the cut band and has bounded norm. Equation (9) keeps a history of exact shifts even if a neutral pair goes around a period.

Apply Duhamel to the continuous lift with $a(0)=\alpha$. The source is $y-\sin y+2\pi N$. Its first part has bounded $\ell^1$ norm since $|z-\sin z|\le C V(z)$ on $[-\pi-\varepsilon,\pi+\varepsilon]$. The first three terms in (9) also have bounded norm. Pairing these terms with the square and summing over bases costs at most $C\int_0^T s(1+w)^{-1/2}dw\le Cs^2$, by the kernel bound after (1). For the last term move $d$ to the test. The resulting kernel is $\Delta e^{-w\Delta}d^*\chi$, of norm at most $Cs/(1+w)$. Indeed a second difference factors into two first differences of heat at time $w/2$ by convolution, and summing over the three coordinates gives $\|\Delta e^{-w\Delta}\|_{1\to1}\le C/(1+w)$. Now (9) gives $Cs(1+\sqrt T)\log(2+T)$.

Finally the linear flow on the initial lift used $S_T$, whereas $H$ uses scalar heat. With the original principal cut let $B_\alpha$ be the bounded filling of $d_2\alpha/(2\pi)$. The form $\alpha-2\pi B_\alpha$ is closed, so $S_T$ and $e^{-T\Delta}$ agree on it, including its harmonic part. Their difference on the filling is tested by $\int_0^T d_2^*d_2 e^{-w\Delta}\chi\,dw$, whose norm is at most $Cs^2\log(2+T)$ by the same two-difference bound. Sum over bases, then use $|e^{it}-e^{it'}|\le |t-t'|$. This proves (7).

## When the change of force is active

**PROVED by hand.** Write $p(z)$ for row 1823's Lipschitz force, equal to $\sin z$ on $|z|\le\theta_1$ and equal to $z\sin(\theta_1)/\theta_1$ outside. On $G_0$, start its evolution $f_*(v)$ at the closed lift $a^c(0)$ used above. There is a fixed lattice time $v_1$ such that, with probability tending to one,
$$
 \sup_{v_1\le v\le T}\|f_*(v)\|_\infty<\theta_1.                   \tag{10}
$$
Consequently both evolutions solve the *same* Wilson equation on this entire interval. Only their data at $v_1$ can differ.

First consider closed data on $\mathbb Z^3$ with $\ell^2$ norm bounded by a fixed $M$. The potential of $p$ lies between positive constant multiples of $z^2$, and $zp(z)\ge c z^2$. Dissipation gives a uniform $\ell^2$ bound $M'$ and $\int_0^\infty\|d^*p(f_*)\|_2^2\,dv\le C M^2$. Given any $e>0$, a closed field $f$ with norm at most $M'$ and $\|f\|_\infty\ge e$ has $\|d^*p(f)\|_2\ge c(e,M')>0$. Otherwise translate a large coordinate to the origin and take a pointwise convergent subsequence. The limit has finite norm, is closed, has $d^*p(f)=0$ and has a nonzero coordinate. Every closed $\ell^2$ two-form on the infinite cubic lattice is in the closure of the range of $d$. In Fourier space this holds off zero by the curl symbol, and truncation away from zero converges in $\ell^2$. Hence $\langle f,p(f)\rangle=0$, which contradicts coercivity. The time integral therefore gives a time $v_*\le C(M,e)$ when $\|f_*(v_*)\|_\infty\le e$.

Write $H_z=e^{-z\Delta}$ in this section. Its $2\to\infty$ norm on the infinite lattice is at most $C(1+z)^{-3/4}$, by the product Fourier integral for $\|H_z\delta_0\|_2$. Also $\|DH_z\|_{\infty\to\infty}\le C/(1+z)$ by two first differences, on both lattices. The linear term from $v_*$ has norm at most $\min(e,CM'(1+z)^{-3/4})$, and hence at most $a(1+z)^{-1/2}$ with $a=e^{1/3}(CM')^{2/3}$. For any $0<\nu<1$,
$$
 \int_0^z\frac{(1+t)^{-3\nu}}{1+z-t}\,dt\le C_\nu(1+z)^{-\nu}.
                                                                    \tag{11}
$$
Split at $z/2$. The first half costs $C(1+z)^{-1}\int_0^{z/2}(1+t)^{-3\nu}dt$, and the other costs $C(1+z)^{-3\nu}\log(2+z)$. Since $|f-p(f)|\le C|f|^3$, Duhamel and (11) bound the nonlinear contribution by $C_\nu(2a)^3(1+z)^{-\nu}$ up to a first hit of the envelope $2a(1+z)^{-\nu}$. Choose $e$ so this is strictly less than $a(1+z)^{-\nu}$ for $\nu=1/2$. There is no first hit. Thus for all these bounded-energy inputs $\|f_*(v)\|_\infty\le C_M(1+v)^{-1/2}$ after a fixed time. The constants are independent of the particular input.

For the random periodic data let $d_\beta=\log(2+\beta)/\beta$ and $j=\sin\alpha$. On an event of probability tending to one, for **all** spatial coordinate rectangles $A$ on the measured slice, in all orientations,
$$
 \sum_{p\in A} (|a^c_p(0)|^2+|a^c_p(0)-j_p|)
       \le C(1+|A|d_\beta).                                       \tag{12}
$$
To see this, $|\alpha|^2+|\alpha-\sin\alpha|\le C V(\alpha)$. Row 1823's $N$ is bounded on $G_0$ and vanishes except within a fixed distance of a charged spacetime cube. Its indicator is bounded by a constant times the sum of the initial energies in a fixed neighbourhood, by the charged-cube price. Thus the left side is bounded by $C\sum_{B_A}V$ with $|B_A|\le C'|A|$ and fixed multiplicity. The exponential moment of row 1823 (4), followed by a union bound over $O(n^6)$ rectangles, gives (12). Choose the constant to absorb both $\log n/\beta$ and the moment prefactor.

Also, with probability tending to one,
$$
 \|H_z a^c(0)\|_\infty\le C(1+z)^{-3/4}+C d_\beta
 \qquad(0\le z\le T).                                             \tag{13}
$$
For $j$, use the sub-Gaussian bound of row 1823 (8) with the heat kernel as test. Its $\ell^2$ norm is at most $C(1+z)^{-3/4}$ up to $T\le n^2$, by the periodic Fourier sum. Union over $O(n^3(1+T))$ tests at integer times costs a bounded factor $C\sqrt{\log n/\beta}$ in this estimate. Heat contracts the supremum between them. For $a^c(0)-j$, apply (12) with positive weights. The 1D cyclic heat kernel is even and decreases from zero to the antipode: its successive differences obey nearest-neighbour heat with nonnegative off-diagonal entries and killing at the endpoints, starting nonnegative. Thus it is a nonnegative combination of centred interval indicators, including the whole circle. The sum of the coefficients is its value at zero, at most $C(1+z)^{-1/2}$ up to $n^2$. The three products give rectangle indicators. The coefficients sum to $O((1+z)^{-3/2})$ and their volume-weighted sum is one. This proves (13).

For any fixed interval of lattice time, all local limits of translates of these initial fields are closed infinite-lattice inputs with $\ell^2$ norm at most a fixed $M$, by (12) on successively larger fixed boxes. Finite-time flow converges under this local limit. The initial supremum is bounded and iteration of the finite-range Lipschitz matrix gives the factorial tail used in (6), with a fixed Lipschitz constant for $p$. Taking subsequences at a maximizing site and a converging time therefore transfers the infinite-lattice bounds to each fixed time interval. In particular we may take $v_1$ arbitrarily large but fixed and then $K$ sufficiently large to have $\|f_*(v_1)\|_\infty\le C_M v_1^{-1/2}$ and $\sup_{[0,v_1]}\|f_*\|_\infty\le C_M$. The latter constant uses the energy bound for the infinite-lattice limits and is independent of the chosen $v_1$.

Apply $H_z$ to Duhamel at $v_1$. Equation (13) for the initial heat term (with $z+v_1\le T$) and the bounded early source give
$$
 \|H_z f_*(v_1)\|_\infty\le
 \min\{C_M v_1^{-1/2},\ C_M(1+v_1)(1+z)^{-3/4}+C d_\beta\}.
$$
Using $\min(X,Y)\le X^{5/6}Y^{1/6}$ on the two decaying bounds gives $a_1(1+z)^{-1/8}+C d_\beta$, with $a_1\le C_M v_1^{-1/4}$ for $v_1\ge1$. Repeat the first-hit argument with twice this envelope. The decaying cubic term is paid by (11). The constant cubic term costs at most $C'd_\beta^3\log(2+T)=o(d_\beta)$ since $\log n=O(\beta)$. Choose $v_1$ first to make $a_1$ small, then $K$ to make $d_\beta$ small. The envelope stays below $\theta_1$ and proves (10).

**PROVED consequence for the actual Wilson lift.** On an event $\mathcal G_K\subset G_0$ with probability tending to one, the contribution up to $V_K=n^{2/5}$ in row 1823 (14) has mean absolute flux error for a square, averaged over its base and multiplied by $\sqrt\beta$, tending to zero. More precisely, for a fixed $\theta_2\in(\theta_1,\pi)$,
$$
 \int_0^{V_K}\! n^{-3}\mathbb E_u\!\left[\mathbf1_{\mathcal G_K}
   \sum_p (1+|a^c_p(v)|)\mathbf1_{|a^c_p(v)|>\theta_2}\right]dv
 \le C(1+V_K)^5 n^{-2-\delta}=O(n^{-\delta}).                    \tag{14}
$$
Use the events for (10)–(13). During $[0,v_1]$ the forcing $p(f_*)-\sin f_*$ vanishes at a face unless a fixed initial spacetime box about that face has energy greater than $11/2$. Indeed the shell truncation proof of (6) applies to $p$ as well. In that proof $p=\sin$ on the entire truncated trajectory. The initial filling $N$ vanishes in the inner box once its distance to the outer boundary exceeds the fixed radius of the current filling. Choose the box radius sufficiently large for this and for the finite time $v_1$ and the gap $\theta_1-\theta$. By (4) of row 1823 the probability of such a box is at most $C(1+\beta)^{C'}e^{-11\beta/2}\le n^{-2-\delta}$ for some fixed $\delta>0$. After $v_1$ the forcing is zero everywhere by (10).

Both lifts start at $a^c(0)$. Compare their ODEs by putting $-D(\sin a^c-\sin f_*)$ in the difference and treating the remaining term as a source supported in $[0,v_1]$. It is bounded there and its spatial support is within one stencil of the exceptional initial boxes. If none is within graph distance $C_0 V_K$ of a face, the factorial tail with row sum 16 bounds the difference at that face by $C e^{-V_K}$ throughout $[0,V_K]$, for $C_0$ large enough. At that face $|f_*|\le\theta_1$ also in the early interval by the same local comparison. Hence $|a^c|\le\theta_2$ there. The union of possible locations costs $C(1+V_K)^3 n^{-2-\delta}$ per face. The true lift has $|a^c|\le C+16V_K$ since its initial filling is bounded. Integration gives (14). The energy argument of row 1823 (16) on $[0,V_K]$ applies with the time-independent indicator $\mathbf1_{\mathcal G_K}$ and threshold $\theta_2$. Since $V_K<T/2$ at late $K$, the remaining heat test for this part of (14) of that row has bounded norm. The stated flux error follows from $C\sqrt\beta(\beta^{-1}+n^{-\delta})\to0$.

## A compact large-angle bound through the full flow

**PROVED by hand.** The reference in (10) also satisfies, on an event of probability tending to one,
$$
 \int_{v_1}^T\|f_*(v)\|_\infty^2\,dv\le C[1+\log^2(2+\beta)]=o(\beta).
                                                                    \tag{15}
$$
Here and below the event can shrink by $o(1)$ probability. A concentration estimate for the **signed** initial remainder at long wavelengths supplies this improvement over (13).

Let $g(x)=x-\sin x$ on the principal interval. For every real test $h$ on a spatial slice there are uniform positive constants with
$$
 \mathbb E_u e^{t\langle h,g(\alpha)\rangle}
 \le C\exp(Ct^2\|h\|_2^2)\qquad (|t|\,\|h\|_\infty\le c).
                                                                    \tag{16}
$$
Use the positive dual array law of row 1823 (9)–(11), with coefficients $b_m=I_m(\beta)$, $B_m=I_m(5\beta)$ and $i a_m=\widehat{g e^{\beta\cos}}(m)/b_m$. Colour the plaquettes with a fixed number of colours so the twenty-face neighbourhoods at the four boundary edges of distinct faces of one colour, including their central faces, are disjoint. Bounded incidence gives such a colouring. For a subset $S$ of one colour, the removal proof of (10) of that row gives
$$
 Q(M_p=m_p,\ p\in S)\le8\prod_{p\in S}\left[\frac{b_{m_p}}{b_0}
            \min\{1,(B_{m_p}/b_0^5)^4\}\right].
$$
Indeed for each specified index one may either expose the twenty other faces or leave them in the remaining character integral. Make this choice separately to take the smaller bound. The four five-face convolutions use disjoint variables. The residual charged character integral costs at most its untwisted zero-current integral, and the zeros on the exposed faces give the denominator bound. The factor eight covers the cuts only once.

The sum over $m$ of the one-index factor on the right times $|a_m|^2$ is bounded by a constant independent of $\beta$. For the horizontal contour part at $|m|\le\beta^{2/3}$ use the bound $C/\beta$ of row 1823 (11), $b_m/b_0\le1$, and sum over at most $2\beta^{2/3}+1$ indices. For the remaining horizontal part use that row's summable $C(1+|m|/\beta)^2 e^{-I_\beta(m)}$ tail. Its vertical part uses exactly the second factor above and has the summable bound following (11), with exponent at most $-3\beta$. Thus $\mathbb E_Q\prod_{p\in S}|a_{M_p}|^2\le 8C^{|S|}$.

On one colour write $x_p=t h_p$. If $|x_p|\,\|g\|_\infty\le1/2$, then $e^{\sum x_p g_p}\le e^{C\sum x_p^2}\prod(1+x_pg_p)$ by the scalar logarithm inequality. Under the dual integral each factor becomes $1+i x_p a_{M_p}$. Taking the modulus and using Cauchy–Schwarz costs at most $[\mathbb E_Q\prod(1+x_p^2 a_{M_p}^2)]^{1/2}$. Expansion over subsets and the preceding bound give $\sqrt8\exp(C\sum x_p^2)$. The insertions can first be taken as Fejér sums of the weighted functions, as in row 1823 (9). The product bound on the dual side gives domination on every finite lattice. Hölder across colours gives (16), with a smaller $c$. This proof uses only second moments at each exposed index.

For the initial filling let $p_\beta=C(1+\beta)^{12}e^{-11\beta/2}$. On $G_0$, a nonzero $N_p$ has a witness of total input energy greater than $11/2$ on at most 24 faces within a fixed distance, with a bounded number of choices. For separated faces the witnesses are disjoint. Row 1823 (4) gives the joint upper bound $8p_\beta^{|S|}$ for specified separated nonzero sites, including the choice of witnesses. Colour by that fixed separation. Expanding $\prod(1+(e^t-1)\mathbf1_{G_0,N_p\ne0})$ on a colour, then using Hölder as above with fixed $t>0$, bounds the exponential moment for the count in $A$ by $C e^{C|A|p_\beta}$. By a union bound every spatial rectangle has count at most $C(\log n+|A|p_\beta)$ with probability tending to one. The bounded multiplicity of $N$ and the interval representation after (13) bound $\|H_z N\|_\infty$ by $C[\log n\,(1+z)^{-3/2}+p_\beta]$.

For $g(\alpha)$, optimizing the Chernoff bound in (16) up to the tilt cap gives a deviation of at most $C[\sqrt{\log n}\,\|h\|_2+\log n\,\|h\|_\infty]$ simultaneously for the heat tests at all integer times and positions with probability tending to one. Both signs of $t$ are allowed. Using $a^c(0)=j+g(\alpha)-2\pi N$ on $G_0$ gives the second estimate
$$
 \|H_z a^c(0)\|_\infty\le C\big[\sqrt\beta(1+z)^{-3/4}
                     +\beta(1+z)^{-3/2}+p_\beta\big],\quad 0\le z\le T.
$$
As in (13), the heat contraction fills the times between integers. Up to $z=\beta^2$, use (13). Beyond it, integrate the square of this second estimate. The first part costs $C[1+\beta^2 d_\beta^2]$, the second $C[1+T p_\beta^2]$ with $T p_\beta^2=o(1)$. The fixed early source from $[0,v_1]$ contributes a function bounded by $C_{v_1}/(1+z)$ after further heat. We obtain $\int_0^{T-v_1}\|H_z f_*(v_1)\|_\infty^2 dz\le C[1+\log^2(2+\beta)]$.

To transfer this integral to the nonlinear solution, put $h(z)=\|f_*(v_1+z)\|_\infty$ and $k(z)=(1+z)^{-1}$ for $z\ge0$. Duhamel gives $h\le\|H_z f_*(v_1)\|_\infty+C k*h^3$. From the proof of (10), $h^2\le C[a_1^2(1+z)^{-1/4}+d_\beta^2]$. By Young's convolution inequality and Hölder,
$$
 \|k*((1+z)^{-1/4}h)\|_2\le
 \|k\|_{8/7}\|(1+z)^{-1/4}\|_8\|h\|_2 .
$$
For the constant multiplier use $\|k\|_{L^1(0,T)}=\log(1+T)$. Choose $v_1$ large enough and then $K$ large enough that the two terms multiplied by $C a_1^2$ and $C d_\beta^2$ cost at most half of $\|h\|_2$. This proves (15).

**PROVED for the actual compact law.** Write $w=a^c-f_*$, $E_w(v)=\sum_p V(w_p(v))$. On the events above there is a fixed $\delta_1>0$ for which
$$
 n^{-3}\mathbb E_u\!\left[\mathbf1_{\mathcal G_K}
  \left(\sup_{v_1\le v\le T}E_w(v)+
             \int_{v_1}^T\|\dot w(v)\|_2^2\,dv\right)\right]
 \le n^{-2-\delta_1}.                                             \tag{17}
$$
On $[0,v_1]$ apply $\ell^1$ Gronwall to the difference equation in the proof of (14). Its bounded forcing is supported next to the exceptional boxes of that proof. The expected count on $\mathcal G_K$ is at most $Cn^3 n^{-2-\delta}$. The fixed time costs a constant, so $n^{-3}\mathbb E[\mathbf1_{\mathcal G_K}\|w(v_1)\|_1]\le Cn^{-2-\delta}$. This bounds the initial relative energy as well.

On $[v_1,T]$ set $q=\sin(f_*+w)-\sin f_*-\sin w$. The identity $q=(\cos f_*-1)\sin w-\sin f_*\, V(w)$ gives $\|q\|_2^2\le C\|f_*\|_\infty^2E_w$. Since $\dot w=-D(\sin w+q)$, one has
$$
 \partial_v E_w\le-\tfrac12\|d^*\sin w\|_2^2+C\|f_*\|_\infty^2E_w .
$$
Use the integrating factor of the positive term. Equation (15) costs $\exp(C[1+\log^2(2+\beta)])=n^{o(1)}$. The integrated dissipation bounds $\int\|\dot w\|_2^2$ by the bounded operator norms of $d,d^*$ and the bound on $q$. Taking $0<\delta_1<\delta$ proves (17). In particular the conditional expected density of faces whose **principal** Wilson angle has modulus above a fixed threshold close to $\pi$ is $O(n^{-2-\delta_1})$, uniformly on the late interval, given $\mathcal G_K$. There $\|f_*\|_\infty$ is small by (10) and its envelope, and one such face costs a fixed positive amount of $E_w$. The lift in row 1823 (16) can count a face of arbitrarily small compact relative energy.

## The term still present in the measured square

**PROVED by hand.** On $[v_1,T]$ take a bounded representative $u_p(v)$ of $w_p(v)$ with a cut within a fixed small $\varepsilon$ of $\pi$. Put $k_p=(w_p-u_p)/(2\pi)$. Denote the square holonomy of the modified flow by $W^*_x$. Define the signed angle
$$
 I_x=2\pi\int_{v_1}^T\langle D H_{T-v}\chi_x,k(v)\rangle\,dv .
$$
Then the full compact law obeys
$$
 \sqrt\beta\, n^{-3}\sum_x\mathbb E_u\!
   \left[\mathbf1_{\mathcal G_K}|W_x(T)-W^*_x(T)e^{iI_x}|\right]\longrightarrow0.
                                                                    \tag{18}
$$
Indeed $w$ is closed and solves $\dot w=-D(\sin w+q)$. Its Duhamel source is $u-\sin u-q+2\pi k$. The starting term costs at most $Cs^2 n^{-2-\delta}$ in mean, using $\|H_{T-v_1}\chi\|_1=s^2$ and the early $\ell^1$ bound for $w(v_1)$. Put $P_K=n^{-2-\delta_1}$. The compact terms $|u-\sin u|$ and $|\sin f_*|V(w)$ are bounded by $C V(w)$ and cost at most $Cs^2P_K$, by (17) and the time integral of the square kernel. The part $(\cos f_*-1)\sin w$ costs at most $Cs\sqrt{P_K}[1+\log^2(2+\beta)]$. Here the instantaneous spatial mean of $|\sin w|$ is at most $(2E_w/n^3)^{1/2}$, the kernel norm is at most $Cs$, and (15) holds pathwise on the event. Each of these costs is $o(\beta^{-1/2})$. The elementary chord bound proves (18). It holds even if the auxiliary cuts are chosen after observing the path, since the estimates are uniform over the stated range.

**PROVED implication, with an open premise.** Suppose that, on events of probability tending to one, the relative cube charges $d_2u/(2\pi)$ throughout $[v_1,T]$ have integer fillings $B(v)$ with the following two bounds. The total filling length is at most $C$ times the number of charge units at that time. Each single cut crossing can be accommodated by changing the filling only within distance $C$ of that crossing, with bounded change of multiplicity. Require this for almost every choice of auxiliary cuts in the fixed band. Then (A17) holds, with $\Pr(F=H)\to1$.

To check the implication, the charge count is bounded by $C E_w$ since a charged cube must have at least one angle of absolute value at least $\pi/3$ in the extended principal interval. Choose cuts by the counting argument of (8). With the supremum of $E_w$ and its kinetic integral in (17), the expected total number of relative jumps per site is at most $C\sqrt{T}P_K$, by Cauchy–Schwarz. Cuts can be chosen per path within a factor two of the auxiliary mean. As in (9),
$k(v)=k(v_1)+B(v_1)-B(v)+dZ(v)$, with $\sup_v\|Z(v)\|_1$ bounded by $C$ times the jump count. The starting sheet has $\|k(v_1)\|_1\le C\|w(v_1)\|_1$. The three undifferentiated terms cost $Cs^2P_K$ in the mean of $|I_x|$. For $dZ$ use the boundary kernel $Cs/(1+T-v)$, which costs $Cs\sqrt T\log(2+T)P_K$. Multiplication by $\sqrt\beta$ still gives zero in the limit. Row 1823 bounds the modified-flow error by $O(\beta^{-1})$ on the admitted event, after averaging over square bases. Its initial filling costs $O(n^{-\delta'})$ for some $\delta'>0$. The two rescaled heat amplitudes have a nonsingular Gaussian limit. Their tie probability tends to zero. Equation (18) would then give agreement in probability and hence (A17). This filling premise controls signed spatial transport of defects. A bound on just the number of large-angle faces, including (17), leaves their separation free.

**PROVED test of the remaining premise.** Even a volume-independent bound on both the *total* compact energy and the total kinetic integral permits a charge pair at distance $n/2$. On the spatial dual torus let $\partial$ be divergence, with $\partial\partial^*=\Delta$, and let $G$ be the scalar mean-zero Green function. Take an oriented straight path $K_j$ of length $j$ from a fixed vertex, $0\le j\le n/2$, and put
$$
 u_j=2\pi(\partial^*G\partial K_j+\overline K_j),\qquad
 w_j=u_j-2\pi K_j.
$$
Here $\overline K_j$ is the componentwise mean. The dual edge array $w_j$ has zero divergence and zero mean, hence is a real spatial curl in primal variables. Its exponentials are genuine periodic link plaquettes. The gradient of $G\delta_0$ in a fixed direction has extrema at the two source vertices of its difference equation by the maximum principle. The extreme magnitude is $G(0)-G(e_i)=(1-n^{-3})/6$ by coordinate symmetry and the equation at zero. Thus $|u_j|\le 2\pi/3+\pi/n^2<\pi$ for large $n$. These are the actual principal values. Their energy is bounded uniformly: $G(0)=n^{-3}\sum_{k\ne0}\lambda(k)^{-1}\le C$ by three-dimensional shell counting, so $\|\partial^*G\partial K_j\|_2^2\le4G(0)$ and $\|\overline K_j\|_2^2=O(1/n)$. At $j=n/2$ any integer filling has length at least $n/2$, by pairing its divergence with the distance from the starting vertex.

Join the successive real curls linearly, with equal time steps $2T/n$. Each difference is $-2\pi$ times the orthogonal projection of one dual edge off gradients and constants. Its norm is at most $2\pi$. The chord triangle inequality bounds the total compact energy also between steps. The kinetic integral over $[0,T]$ is at most $(2\pi)^2(n/2)^2/T=O_b(1)$. This path starts at zero. It tests exactly the information about energy and motion in (17). The Wilson ODE starting at zero stays there. Thus the example supplies no Wilson counterexample. A proof using (18) still needs information about the actual evolution or cancellations in the two measured waves.

**PROVED distinction between local and total action.** On the original slice the expected number of initial boxes in (6) above $11/2$ is $O(n^{1-\delta})$. With probability tending to one, every one of those boxes has initial action at most $81/10$: the probability of any violation is at most $n^3 e^{-(81/10)\beta+o(\beta)}=o(1)$ because $(81/10)11/(3\pi^2)>3$. This explains the second cap in (7). A full-time estimate of its size for *each change in the presence of the other fields* would have the right scale, since $s^2\log(2+T)n^{-2-\delta}=o(\beta^{-1/2})$. Equation (7) bounds one field evolved on its own. Superposing two such solutions introduces $\sin(a+a')-\sin a-\sin a'$ in the force.

In fact the global cap in (7) has probability tending to zero. Pick $m\ge c n^3$ spatial links on a fixed separated sublattice and mark one incident spatial plaquette per link. No plaquette contains two of the links. Conditional on the other links and the cut, the selected link angles are independent, with densities proportional to $\exp(\rho\cos(\theta-\phi))$, $0\le\rho\le6\beta$. Their densities against angular Lebesgue measure are bounded by $C\sqrt{1+\beta}$ by the $I_0$ estimate of row 1823. The same bound holds for each marked principal angle. For a fixed small $d>0$, each has conditional probability at most $1/4$ of lying within $d/\sqrt{1+\beta}$ of zero. Conditional variance of the count is at most $m$. Chebyshev therefore gives probability $O(1/m)$ that half or more lie there. The others alone supply energy at least $c' n^3/(1+\beta)$. The bound is uniform in the conditioning.

## Ladder update

**PROVED by hand, author only.** On the specified 4D compact trajectory, the smooth comparison solves the Wilson equation after a fixed lattice time, with probability tending to one. The compact relative energy and kinetic integral per site are $O(n^{-2-\delta_1})$ on those events, in the sense of (17). The estimated terms in the square comparison (18) are smaller than the Gaussian amplitude scale $\beta_K^{-1/2}$. These are written arguments. An exact rational arithmetic and oriented-incidence check was used as a guide for (2)–(6) and the shell margins. No proof step uses a computation. There is no Lean certificate or independent proof check for this row.

**ARGUED.** S5's U(1) test remains undecided. I have neither the $17/64$ lower bound for $|\mathbb E_u F_0H_0|$ in the lower limit nor a subsequence that violates it. The outstanding quantity in (18) measures the signed effect of integer sheets at the final square. The bounded-action result (7) controls this effect for an isolated field. The missing estimate must allow the rare sources to evolve together with all the other Wilson degrees of freedom. Check 1824 still supplies the implication from (A17) to (U1-TRAJ). The dimension clause of test 2 still awaits a 4D $SU(2)$ proof. This research note grants no status. [Check 1824](gap-su2-u1traj-check-opus.md) · [SU2 ladder](ladders/SU2.md)

**GUESSED.** The two signs agree with probability tending to one, as suggested in check 1824. The estimates in this row leave that probability undetermined.

RESULT: (A17) remains open. The full-time compact large-angle estimate (17) leaves the signed integer contribution (18) uncontrolled in the Wilson ensemble.
