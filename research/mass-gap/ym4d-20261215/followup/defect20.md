# A normalized charge-local soft crossing interpolation

R20 defect worker, 16 December 2026 UTC. Working argument for actual isotropic Wilson SU(2) neutral spatial transfer, with a soft temporal-cube deformation. It treats a spatial-code-constrained adjoint endpoint, not the unrestricted SO(3) cosh model. Complete normalized heat comparison at physical scale remains open. All reading/review here is same-lineage.

## 1. Actual interpolating operator and its scalar normalization

Use spatial cubic side $n\ge5$, $N=n^3$, $E=3N$ spatial links, $F=3N$ spatial faces. Write $d:\mathbb F_2^E\to\mathbb F_2^F$ for the spatial coboundary, $L=\ker d$, $B=\operatorname{im}d$, $r=\dim B=2N-2$; flat signs have dimension $N+2$. On the gauge-invariant and $L$-invariant spatial SU(2) Haar space, let $U_z$ multiply each link by the sign $z_e$. The resulting finite group of unitaries has character projections $P_q$, $q\in L^\perp=\operatorname{im}d^T$, with link character given by twice the Peter-Weyl spin modulo two.

Let $C$ be the actual positive crossing product convolution with vertex gauge projection, $M$ the full spatial Wilson weight multiplier, so $K_\infty=M^{1/2}CM^{1/2}$ is neutral Wilson. The operators $C,U_z$ commute for all central signs; $M$ commutes with flat signs, sufficient for this neutral space. For $\lambda\in[0,\infty)$ put $\eta=e^{-\lambda}$ and
$$
 a_\lambda=2^{-E}\sum_z\eta^{|dz|}
          =2^{-r}\sum_{w\in B}\eta^{|w|},\quad
 A_\lambda=(2^Ea_\lambda)^{-1}\sum_z \eta^{|dz|}U_z,\quad
 K_\lambda=M^{1/2}CA_\lambda M^{1/2}.
$$
At $\lambda=\infty$, use the limit supported on $L$, so $A_\infty=I$. At $\lambda=0$, $A_0=P_{q=0}$, the link-even projection.

The kinetic parity multipliers are exactly
$$
 R_\lambda(q)=\frac{\sum_{w\in B}\eta^{|w|}(-1)^{\langle q,z(w)\rangle}}
                        {\sum_{w\in B}\eta^{|w|}},\qquad dz(w)=w.\tag{D20.1}
$$
The character is independent of preimage because $q\perp L$. Fourier-expanding each factor $\eta^{(dz)_f}=(1+\eta)[1+t(-1)^{(dz)_f}]/2$, $t=(1-\eta)/(1+\eta)$, gives
$$
 R_\lambda(q)=\frac{\sum_{s:d^Ts=q}t^{|s|}}{\sum_{s:d^Ts=0}t^{|s|}}.
$$
Thus $0\le R_\lambda(q)\le1$, strictly positive for $0<\lambda<\infty$, $R_\lambda(0)=1$ and $0\le K_\lambda\le K_\infty$ in Loewner order. This is a **normalized average of sign operators before insertion of the spatial half weights**; the normalized transfer order is not claimed. The transfers have strictly positive integral kernels on the neutral/gauge-invariant space, finite-cutoff compactness and simple positive Perron tops.

Link to the augmented actual adjoint law $Q$ of A19.3: put $H=\{b_{\rm spatial}(t)\in B\ \forall t\}$ for its sampled spatial bit slices, and $D_\times(b)$ for its mixed (one temporal direction) bad cubes. At each slice choose a lift realizing its exact spatial bit word; each word has the same number $|L|$ of sign preimages. For adjacent exact spatial words, absorb their endpoint signs into the independent crossing-edge soft sign $z$. The mixed cube word is exactly $dz$: in any fixed lifts it is $d b_\times+b_{\rm spatial}(t)+b_{\rm spatial}(t+1)$, and $b_\times=z+z(t)+z(t+1)$ up to the flat exact shifts from temporal-link signs. Thus, for $P\ge4$,
$$
 \operatorname{Tr}K_\lambda^P
 =2^{(N+2)P} a_\lambda^{-P}Z_{\rm ad}(P)
       \mathbb E_Q[1_H \eta^{|D_\times(b)|}].\tag{D20.2}
$$
Indeed a uniformly chosen spatial face word is exact with reference probability $2^{-N-2}$; division by it at each slice gives the prefactor. The crossing sign soft average uses reference probability $2^{-E}$ followed by division by $a_\lambda$. This normalization is independent of the spatial fields and common to every time-step. At $\lambda=\infty$, $a_\infty=2^{-r}$ and $H,D_\times=0$ is exactly $C_0$: spatial cubes automatically close, and no spatial winding class remains. The factor becomes $2^{3NP}$, recovering A19.3. At $\lambda=0$, $a_0=1$, all crossing bits are independent before Gibbs weighting while spatial exactness is still enforced. The nonzero spectrum there is adjoint convolution with spatial multiplier $\mathbb E_{\text{link signs}}M$ (project onto link-even states before and after $M$; equality of nonzero spectra of $X^*X$ and $XX^*$). This is **not** the independent-face spatial cosh multiplier, nor A19's $G$ projection onto preferred spatial parity.

In particular the extensive explicit scalar $2^{N+2}/a_\lambda$ cancels from the finite-period divided by Perron heat exactly, with no rare-volume restriction. The remaining change is the actual $R_\lambda(q)$ in the kinetic channels.

## 2. Uniform charge-local estimate including wrapping components

There exist absolute $\eta_*>0,C<\infty$ such that for $n\ge5$, $0<\eta\le\eta_*$, all $q,q'\in\operatorname{im}d^T$,
$$
\begin{split}
 |\log R_\lambda(q)-\log R_\lambda(q')|&\le C |q+q'|\eta^4,\\
 |\log R_\lambda(q)-\log R_\lambda(q')
       +2(|q|-|q'|)\eta^4|&\le C |q+q'|\eta^5,\\
 |\partial_\lambda\log R_\lambda(q)-\partial_\lambda\log R_\lambda(q')
        -8(|q|-|q'|)\eta^4|&\le C |q+q'|\eta^5 .
\end{split}\tag{D20.3}
$$
In particular $e^{-C |q|\eta^4}\le R_\lambda(q)\le1$. There is no independent volume or wrapping-area term in the log difference.

Proof. On the spatial dual lattice a closed face cochain is an Eulerian dual-edge set; each nonempty connected component $\gamma$ has size $s\ge4$. Polymers are these connected closed components, compatible when vertex-disjoint. Rooted count $A^s$ is absolute. Exact class has zero class in $H_1(\mathbb T^3;\mathbb F_2)$; the total must be exact, not each component. Choose $s_q$ with $d^Ts_q=q$. Then on exact $w$ the character in D20.1 is $(-1)^{\langle s_q,w\rangle}$. For each of the eight characters $\xi$ of the dual homology let $Z(q,\xi;\eta)$ be the unrestricted compatible gas with activity
$$
 w_\gamma=\eta^{|\gamma|}(-1)^{\langle s_q,\gamma\rangle}\xi([\gamma]).
$$
The exact signed enumerator is $\bar Z(q;\eta)=8^{-1}\sum_\xi Z(q,\xi;\eta)$. This includes families of nonexact components with exact total.

Finite polymer derivative estimate, allowed complex activities: let $Z_I$ be compatibility polynomial on any subset of the finite polymer set, and allow $|w_\gamma|\le h^{|\gamma|}$, small absolute $h>0$. For each polymer,
$$
 2\sum_{\delta\not\sim\gamma}|w_\delta|e^{|\delta|}\le |\gamma|,
 \qquad |w_\gamma|e^{|\gamma|}\le1/2
$$
by rooted counting at the at most $2|\gamma|$ vertices. The first sum may include $\gamma$. Choose $h$ small enough that both hold on full activity polydisc. The deletion recursion $Z_I=Z_{I\setminus\gamma}+w_\gamma Z_{I\setminus[\gamma]}$ proves by finite induction
$$
 Z_I\ne0,\quad
 |Z_I/Z_{I\setminus\gamma}-1|\le |w_\gamma|e^{|\gamma|}.
$$
Here $[\gamma]$ is $\gamma$ and its incompatible neighbors: delete those neighbors one at a time in the ratio on the smaller set, use $|1+z|^{-1}\le e^{2|z|}$ for $|z|\le1/2$. It follows $\left|\partial_{w_\gamma}\log Z_I\right|=|Z_{I\setminus[\gamma]}/Z_I|\le2e^{|\gamma|}$. There is an analytic log normalized to zero at zero activities (simply connected polydisc and nonvanishing). For any two activity arrays therein,
$$
 |\log Z_I(w)-\log Z_I(w')|\le2\sum_\gamma e^{|\gamma|}|w_\gamma-w'_\gamma|.\tag{D20.4}
$$

If $|\gamma|=s<n$, the component lifts without winding to the infinite cubic dual lattice (cycle displacements would require at least $n$ edges). It is exact and admits a filling in dual squares inside a ball of radius $Cs$ of its support. Decompose into closed Eulerian paths, commute different-axis steps until opposite steps cancel. All intermediate vertices remain in the coordinate box of the path, and each swap introduces one square. The resulting primal edge cochain $z_\gamma$ has $dz_\gamma=\gamma$ after projecting to the torus. If signs attached to this polymer differ for $q,q'$, then $\langle q+q',z_\gamma\rangle=1$; some edge of $q+q'$ lies within $Cs$ of its support. For $s\ge n$ entire spatial torus has diameter $O(s)$, so the same counting condition applies trivially if $q+q'\ne0$, regardless of homology or fillings. If $q=q'$, choose same $s_q$. For each $s$, number of differing-sign polymers at fixed $\xi$ is at most $C |q+q'| s^3 A^s$. Substitution in D20.4 gives a complex-analytic log difference bounded by $C |q+q'| |\eta|^4$ throughout small fixed disk. No product probability across polymers was assumed.

Changing $\xi$ affects only nonexact polymers with $s\ge n$. Hence for every $q$, $|\log Z(q,\xi;\eta)-\log Z(q,1;\eta)|\le C N (A'|\eta|)^n$ (enlarge absolute base). This is uniformly at most $C'|\eta|^5$ for $n\ge5$ on smaller disk, by $N=n^3$ and geometric decay. Choose disk so ratios $Z(q,\xi)/Z(q,1)$ lie within radius $1/4$ about 1. Their average has analytic log of size at most $C'|\eta|^5$. Thus $\bar Z(q)$ is nonzero uniformly on this disk; log comparison for exact enumerators has the same $C|q+q'||\eta|^4$ bound (if $q\ne q'$ Hamming difference is at least 1; if equal comparison is zero). This pays projection cost before taking log of averaged signed partition.

The degree-four exact coefficient comes only from a single elementary dual square, because $n\ge5$ and each nonempty Eulerian component has length at least four. Each such square equals $d$ of exactly one primal edge sign basis element. Its weight sign is $(-1)^{q_e}$, so coefficient in $\log\bar Z(q)-\log\bar Z(q')$ is $-2(|q|-|q'|)$. No degrees 1–3 since gas has none. Subtract this coefficient, apply analytic estimate on fixed circle and Cauchy coefficient bounds, and use $\partial_\lambda=-\eta\partial_\eta$; on a still smaller disk remaining series and its log-parameter derivative are each bounded by $C|q+q'|\eta^5$. Proves D20.3 without infinite-volume expansion or Wilson Gibbs field independence.

## 3. Differential normalized heat bound on actual Wilson-deformed transfer

Let $\Lambda_\lambda=\|K_\lambda\|$, $M_\lambda(u)=\operatorname{Tr}K_\lambda^u/\Lambda_\lambda^u$. At fixed $n,\beta$, $u\ge4$, $\lambda$ finite in small-$\eta$ range, set $V=C^{1/2}M^{1/2}$, so $K_\lambda=V^*A_\lambda V$. For any unit eigenvector $\psi_j$ with positive eigenvalue $\kappa_j$, define a probability
$$
 \nu_{j,\lambda}(q)= R_\lambda(q) \|P_q V\psi_j\|^2/\kappa_j .
$$
The ground state is constructed using the actual simple Perron vector (not a fixed reference measure). Define $\nu_{u,\lambda}=\sum_j \kappa_j^u\nu_{j,\lambda}/\operatorname{Tr}K_\lambda^u$. Independent of basis within eigenvalue degeneracies. Differentiating positive trace and simple top at fixed volume, with $D_\lambda(q)=\partial_\lambda\log R_\lambda(q)$, yields
$$
 \partial_\lambda\log M_\lambda(u)
 =u\,[\mathbb E_{\nu_{u,\lambda}} D_\lambda-
             \mathbb E_{\nu_{0,\lambda}}D_\lambda].\tag{D20.5}
$$
Trace differentiations justified by bounded analytic multipliers on finite label space, Hilbert-Schmidt crossing and $u\ge4$; top simple by positive kernel. Perron normalization removes scalar terms. By D20.3 and any coupling of the two actual kinetic parity distributions, minimize expected Hamming cost:
$$
\begin{split}
 |\partial_\lambda\log M_\lambda(u)|&\le C u\eta^4
             W_{1,\rm Ham}(\nu_{u,\lambda},\nu_{0,\lambda}),\\
 |\partial_\lambda\log M_\lambda(u)
   -8u\eta^4(\mathbb E_{\nu_{u,\lambda}}|q|
      -\mathbb E_{\nu_{0,\lambda}}|q|)|&\le C u\eta^5
             W_{1,\rm Ham}(\nu_{u,\lambda},\nu_{0,\lambda}).
\end{split}\tag{D20.6}
$$
This supplies a charge-local differential bound and its leading local term; compare by integrating from any sufficiently large $\lambda$ to infinity at fixed $n,\beta,u$. The estimate is uniform in $\beta$, so the actual parity distributions require dynamical control. If $u\int_{\lambda}^{\infty} e^{-4s}W_{1,\rm Ham}(\nu_{u,s},\nu_{0,s})\,ds\to0$ along a varying-volume sequence, normalized heat ratio tends to one without extra $N$ factor. Merely applying $W_1\le3N$ gives an extensive bound; convergence at fixed cutoff cannot be interchanged with physical limit. Controls only large-$\lambda$ part of interpolation, not $\lambda=0$ end. A bound on difference of local parity occupancies at inverse-volume accuracy would control the leading term even without full Hamming coupling there. No such estimate on actual Wilson low energy states is available here.

## 4. Falsification controls

The mathematical structure used for D20.6 alone cannot force a normalized heat comparison on exponential volumes. On finite quotient edge-sign group take $M=1$ and strictly positive PSD convolution with kernel $1+(1-\epsilon)\chi_{q_*}(x+y)$, $q_*\in\operatorname{im}d^T$ a sum of many disjoint elementary plaquette boundaries so $|q_*|\asymp N$. This rank-two kernel has top 1 and other nonzero eigenvalue $1-\epsilon$. Same normalized soft sign average changes only latter to $(1-\epsilon)R_\lambda(q_*)$. By D20.3, after reducing $\eta_*$, $R_\lambda(q_*)\le e^{-|q_*|\eta^4}$. With integers $u\to\infty$, $\epsilon=u^{-2}$, $uN\eta^4\to\infty$, one heat tends to 2 and other to 1, despite both tops exactly 1. Scalar canceled, each local channel difference small, slow mode has extensive parity change. This is abstract nonlocal positive convolution, **not microscopic Wilson product crossing**. It rules out inference from positivity, scalar volume subtraction, bounded heat and charge-local log multiplier alone. Leaves actual low-energy Hamming coupling open. A massless oscillator tensor factor of trivial parity makes both heats identically contain $1/(1-e^{-4\pi u/n})$, so exact binary comparison still cannot supply continuous seed.

## 5. Sources, replication and next action

Reused saved [OpenAI](reading-openai.md) source pin (Euclidean intro.tex 12–118, arithmetic main 432–520,2013–2064 and abelian code cut 6991–7084, adelic/simultaneous 368–459 and 683–780, Dedekind 444–512,5813–5876) and distinct [Alpöge](reading-alpoge.md) p.4 November outline and December mirror module readings M40988, M29208, M71675, M62381, M98999 and M13249. The concrete new common-cover comparison is finite Fourier character cut with exact code multiplicities, weighted signed log estimate charging per differing label. The derivative compares two normalized quantities at same cutoff and period including actual Perron contribution; no arithmetic tensor or iterated theta theorem is used. Primary retrieval, pin and mirror limitations remain as in saved records; no new primary verification claimed here. Independent replication of whole transfer adds log heat and derivative costs; reusing same link fields or summing polymers is not independent replication. [Finite diagnostics](defect20.py) check exact code sums, normalization, coefficient, complex polymer comparison and nonlocal/massless controls; not independent proof verification.

Next: bound actual kinetic Hamming discrepancy or its local signed cluster observables with vacuum included; carry deformation through missing spatial and temporal soft-constraint interpolation to genuine physical aspect, or derive independent continuous heat or matched noncontact construction. Neither SU(2) mass gap, matched continuum, nor general compact simple-group problem closed.

## 6. Independent endpoint bound: soft charge-area damping near the constrained adjoint end

For $q\in\operatorname{im}d^T$ define $m(q)=\min_{d^Ts=q}|s|$ (minimum number of faces filling that primal edge cycle, modulo two). For $0<t=\tanh(\lambda/2)\le t_*$ with a sufficiently small absolute $t_*>0$, the exact Fourier ratio also gives
$$
 \boxed{t^{m(q)}\le R_\lambda(q)\le (C t)^{m(q)}}\qquad(q\ne0),\quad R_\lambda(0)=1.\tag{D20.7}
$$
For arbitrary $0<t<1$,
$$
 |\log R_\lambda(q)-\log R_\lambda(q')|
       \le |\log t|\,m(q+q').\tag{D20.8}
$$
For lower bound and D20.8, translate every surface with boundary $q'$ by a fixed minimal surface with boundary $q+q'$. This is a bijection and changes area by at most $m(q+q')$. The positive denominator is the same.

For upper bound D20.7, decompose any face set $s$ with $d^Ts=q$ into connected face components (adjacency at shared edge). Their boundary supports are disjoint: if an edge is shared by two components, they would be adjacent. Hence every component of nonzero boundary meets some edge of $q$, and their total boundary is $q$. Removing all closed components leaves a face set of area $k\ge m(q)$: its boundary remains $q$. For any fixed family of nonclosed components, sum the compatible closed completions; this sum is at most the denominator $\sum_{c:d^Tc=0}t^{|c|}$, with no topology restriction omitted. The remaining positive ratio is bounded by $\sum t^k$ over nonclosed component families of total area $k$ and boundary $q$. Each component can be rooted at one distinct edge of its own nonzero boundary (e.g. lexicographic minimum); choose subset of roots among $|q|$ edges, then sizes summing to $k$ in the root order, then connected rooted face supports. The count is at most $2^{|q|}2^k A^k\le A_1^k$ because every boundary has size at most four times total area. Overcounting incompatible families only enlarges this bound. Sum geometric series in $A_1t$, absorb $2$ into absolute base using $k\ge m(q)\ge1$. Thus for the actual kinetic perturbation,
$$
 0\le K_\lambda-K_0
 \le \sum_{q\ne0}(Ct)^{m(q)} M^{1/2}CP_q M^{1/2}.
$$
The upper is useful only with the spatial half weights retained; it is not a relative comparison to the actual Perron top at $\lambda=0$. This complementary derivation attacks the opposite end of the interpolation without invoking a continuous field expansion. It does not bridge the intermediate $\lambda$ range or remove the difference between the spatial-code-constrained adjoint endpoint and the unrestricted adjoint model. In particular the bound $\|K_\lambda-K_0\|\le Ct\|K_\infty\|$ alone cannot control normalized heats unless the ratio of actual tops is paid. The same rank-two and massless tests continue to pass as *negative* controls against a positive-edge inference.
