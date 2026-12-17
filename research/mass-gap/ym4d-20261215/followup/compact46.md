# PC46. Uniform compactness for every bounded local prediction at positive time

17 December 2026 UTC. Lead46, OpenAI GPT-6.3 Astra max. Same-family research on the branch inputs below. We give a **conditional** construction including all bounded local positive-time predictions in a precise subsequential sense. The required bounded thermal test at one physical size has not been proved at the positive calibration. We do not assume a continuum identification, ergodicity, empirical or arithmetic input.

## 1. One finite-volume test

Use the isotropic four-dimensional pure Wilson SU(2) action with probability Haar, half trace and $\beta>0$. Take stationary time first on each even spatial cube $n^3$, $\beta$ allowed to vary with the cutoff but held fixed in every spatial comparison. Take $a=1/m$, $m\to\infty$ dyadic, $L=n/m\to\infty$. Use the ordinary physical Perron transfer in stationary coordinates $R_n$, generator $H_n=-m\log R_n$ on its positive spectrum, $Z_b(n)=\operatorname{Tr} R_n^b$ and ordinary neutral log heat $h_b(n)$ including the vacuum. Write $V_n(F)$ for the initial-slice prediction of a future raw reading. At fixed $A,t>0$ put
$$
 \mathcal K_m(A,t)=\left\{R_n^{\lfloor mt\rfloor} V_n(F):
  |F|\le1,\ F\ {\rm gauge\ invariant},\
  \operatorname{supp} F\subset [0,Am]\times[-Am,Am]^3\right\}.          \tag{1}
$$
Support includes link endpoints. Take real functions throughout and complexify the span. The **whole set** in (1) is tested at each cutoff, including functions varying arbitrarily with that cutoff.

Suppose there is **one** pair of even periods $s_0,j$ depending on the cutoff with
$$
              4\le j\le s_0/2,\qquad
              s_0/m\asymp1,\qquad h_j(s_0)=O(1).                   \tag{2}
$$
A bounded log heat suffices here, with no smallness condition. This uses no assumption on the size of $\beta$ or the winding spectrum. Then for every fixed $A,t,\varepsilon>0$ the $\varepsilon$-covering number in Hilbert norm of (1) is bounded independently of all sufficiently large cutoffs. The same holds for the spectral restrictions $1_{[0,E]}(H_n)V_n(F)$ for every fixed $E<\infty$. These assertions bound **metric size**, not rank. They do not preclude an infinite number of directions with shrinking accessible overlap.

**Proof by information across two local records.** Choose an even auxiliary $s\ge s_0$ with $s/m\asymp_A1$, sufficiently large that two reflected copies of the support separated by $2\ell$ steps fit strictly inside an $s/2$ four-box, for $\ell=\lceil j/4\rceil$. In particular we can require $s>16(Am+j+2)$ and $s\le n$ eventually. The ordinary pressure comparison [TC46 (3)](thcritic46.md), using only positive rectangular transfer and $\log Z_j(s_0)\le h_j(s_0)+\log8$, gives
$$
 \log Z_j(s)\le(s/s_0)^3
       \left(\frac{1-j/s}{1-j/s_0}\right)^3 (h_j(s_0)+\log8)\le C_A.
$$
Label the full future link array at delay $\ell$ by $Y$, the time-reflected array on the other side by $X$. They have the same law $\mu$ on a compact finite product. By [MX46 (2)](mixcritic46.md) on these records, with gap $2\ell\ge j/2$, their joint law $\gamma$ in the **original stationary cylinder** has $I(X;Y)\le35 C_A$. The comparison charges the likelihood of the whole record and uses the full ordinary trace on the other side. In particular one does not independently resample each reading. It would also suffice to use gauge-orbit records.

Let $k=d\gamma/d(\mu\otimes\mu)$, $k_M=\min(k,M)$ for $M>1$. Then
$$
 \int |k-k_M|\le(35 C_A+1/e)/\log M,\qquad
                    \|k_M\|_2^2\le M.                              \tag{3}
$$
Use $x\log x\ge-1/e$ on the part below one. Denote the operator with kernel $k_M$ by $K_M$. For $G=F-F'$ the reflected Markov identity, then (3), give
$$
 \|R_n^\ell V_n(G)\|^2
   =\mathbb E_\gamma G(X)G(Y)
   \le 2\|K_M G\|_2+4(35 C_A+1/e)/\log M .                         \tag{4}
$$
Only the first equality needs positivity of the reflected law. For $0<\eta<1$ take $\log M=8(35 C_A+1/e)\eta^{-2}$. Truncating $K_M$ after $\lceil256 M\eta^{-4}\rceil$ singular values leaves operator norm at most $\eta^2/16$. A Euclidean $\eta^2/16$-net of the image ball of radius $\sqrt M$ in the retained subspace has cardinality at most
$$
              (1+32\sqrt M/\eta^2)^{\lceil256 M\eta^{-4}\rceil}.
$$
For functions in the same net cell, $\|K_M G\|\le\eta^2/4$, so their distance at $\ell$ is at most $\eta$ by (4). Choose a center from each nonempty cell. The proof allows the most adverse function in the cell. Replacing relative entropy by a squared density bound without the truncation in (3) is generally false.

For $0<k<\ell$, the spectral theorem and Hölder give
$$
 \|R_n^k V_n(G)\|\le2^{1-k/\ell}\|R_n^\ell V_n(G)\|^{k/\ell}.
$$
For $k\ge\ell$ use contraction. Since $\ell/m$ is bounded, this proves (1) at every fixed positive $t$. The additional spectral assertion follows by multiplying the distance at $\ell$ by $e^{\ell E/m}$. The argument is uniform over the bounded raw ball. A growing normalization, such as dividing by a rare event probability, requires separate control.

## 2. A smaller cover under the common heat test

Suppose instead the hypotheses of [LT46 (1)](transport46.md) with $s_0/m\asymp1$, $j/m$ bounded above and $X\le1/2$ hold at every sufficiently large cutoff, using $s=s_0$ there. They imply (2) for even $j$. In this case for $0<\varepsilon\le1/2$ and $d=\log(2/\varepsilon)$ there are covers with
$$
        \log N(\mathcal K_m(A,t),\varepsilon)
           \le \exp\{C_{A,t}\,d\log(2+d)\}.                         \tag{5}
$$
The cutoff threshold may depend on $\varepsilon$. Choose $v$ a dyadic multiple of $s_0$ with $v/m\asymp_{A,t} 1+d$ sufficiently large. In squared distances on (1) apply LT46 (2) to the single bounded word $(\theta G)\tau_{2\lfloor mt\rfloor}G$, including complex conjugation at reflection if needed. Its support fits and its supremum is at most four. Changing $n$ to $v$ costs at most $\varepsilon^2/4$. All local predictions on $v^3$ are neutral since a flat sign is a vertex gauge on each embedded box and the vacuum is neutral.

Take an integer $b\ge j$ with $b/m\asymp\log(2+d)$ and a sufficiently large coefficient. The proof of TC46 (2) from the common heat premise gives $h_b(v)\le\max(1,vj/(s_0 b))^3 X^{b/j}=O(1)$. The rank through energy $E$ on the neutral slice is at most $\exp(bE/m+h_b(v))$. Take $E=C_t d$ large enough that the high-energy norm at $\lfloor mt\rfloor$ is at most $\varepsilon/8$ on each vector. In the projected unit ball use a Euclidean $\varepsilon/8$-net. Members of the same cell have distance at most $\varepsilon/2$ after restoring the tail and at most $\varepsilon$ on the original cube by the squared-distance comparison. The usual disjoint smaller balls in an enlarged ball give (5). This estimate does not prove summability of nuclear norms.

## 3. Translations and the limit of the whole local family

For this section impose (2) and the separate condition
$$
                         D=1+\log Z_{n/2}(n)=o(L).                 \tag{6}
$$
A small common test as in §2 ensures (6) by TC46 and the factor eight. Neither (2) nor (6) alone is used as a positive gap conclusion.

**Modulus.** For unit spatial translation $U_i$ one has
$$
 \lim_{\delta\downarrow0}\limsup_m\
  \sup_{\substack{v\in\mathcal K_m(A,t)\\ |h|\le\delta m}}
                        \|(1-U_i^h)v\|=0 .                         \tag{7}
$$
For a direct argument using just (6), choose integer $k=\lfloor L\rfloor$, $\ell=\lfloor n/10\rfloor$, $1\le h\le\delta m$, and use the positive diagonal $U_+=U_{e_0+e_i}$. Put $B=(1-U_+^h)^kF$ and $g=V_n(F)$. The Markov property gives $V_n(B)=(1-R_n^h U_i^h)^k g$. Apply [CE43 (2)–(4)](cone43.md) at delay $\ell$. The whole width including $kh$ fits for small $\delta$. Expand just the reflected copy, at coefficient price $2^k$. The other mark has $k$ diagonal differences in gaps with base separation at least $n/6$ in levels. Their displacement $kh$ stays inside the Cauchy margin for sufficiently small $\delta$. Consequently
$$
        \|R_n^\ell (1-R_n^h U_i^h)^k g\|^2
               \le Z_{n/2}(n)^2 (C k h/n)^k .                     \tag{8}
$$
At energy $\le E$ where $|1-U_i^h|\ge\eta$ in the joint spectral calculus, the difference multiplier before its $k$th power has modulus at least $\eta-\delta E$. Take $\delta E<\eta/2$ and $(4 C\delta/\eta^2)e^{E}<1/2$. The corresponding mass is bounded by $e^{2D+2E\ell/m}(4C\delta/\eta^2)^k=o(1)$. This works uniformly including odd $h$, and negative steps have the same squared modulus. The remaining part at energy $\le E$ costs $\eta^2$, and the higher band costs at most $4e^{-2\lfloor mt\rfloor E/m}$ in squared norm. Taking $E$ large then $\eta$ small proves (7). The time modulus at positive delay is immediate by $\sup_{x\ge0} x e^{-t x}=1/(et)$. Neither argument asserts a raw modulus for an arbitrary local mark.

**Extraction.** Take bounded future boxes with integer $A\ge1$, dyadic $t>0$ and covering radii $2^{-l}$, $l=1,2,\ldots$. For each triple choose in each sufficiently large cutoff a finite list of center marks, with bounded list length by §1. Pad by zero and use zero before the threshold. These give countably many sequences. For each center also take every forward-time four-dimensional box average over shifts in $\{0,\ldots,\lfloor\gamma m\rfloor\}^4$, with positive dyadic $\gamma$ tending to zero. Include the spatial shifts with the same positive convention. The norm discrepancy at positive delay tends uniformly to zero as $\gamma\downarrow0$ after the cutoff limit by (7), the triangle inequality and the time modulus. This regularization of the countable family was suggested by compactcritic46. The raw modulus of each averaged sequence is bounded by the moved boundary fraction, at most $2|h|_1/(1+\lfloor\gamma m\rfloor)$ for a lattice displacement $h$.

Use the countable algebra of these **averaged** labels with all dyadic spacetime translates, time reflections, signed coordinate permutations and rational polynomials. A prescribed countable family of uniformly bounded, local sequences with a common deterministic translation modulus per sequence and all its signed axis permutations such as the [MC35 §4](matching35.md) mark $W$ may be included. Signed permutation here means that each relabeled raw observable is also included. Invariance of its joint law under a change of time axis needs a separate argument. Choose a subsequence on which every finite raw joint moment converges. Bounded ranges, polynomial density on the finite product of intervals and consistency give a probability law on the countable product (equivalently take weak limits on that compact metrizable space). Dyadic shifts are exact eventually for any finite list. Translation invariance, reality and site-reflection positivity pass to the limit, since they are identities or inequalities on finite lists. The raw modulus of each generator gives strong continuity of the shift action on the raw $L^2$ space by density, including after extending dyadics to real displacements. Arbitrary unsmoothed marks need not have such a raw modulus.

Use the time-reflected inner product on the positive-time polynomial span, quotient by its nullspace and complete, including the constant. For fixed future words with a positive time margin the Gram matrices, positive-time translations and spatial translations are the limits of the corresponding cut-prediction pairings. The cutoff contractions therefore descend to positive self-adjoint contractions in time and commuting unitaries in space, with the semigroup identities. Continuity at zero follows from raw continuity and conditional contraction. Thus there is a strongly continuous positive-energy semigroup with a fixed unit constant. Boundary words defined from positive times by this continuity create no extra Hilbert vectors. This is a separable reflected observable system. No assumption of continuum rotation covariance is made.

**Scope of totality.** At each $(A,t)$ all cutoff vectors of (1) are within arbitrarily small prescribed tolerance of a finite list of these same labels for all sufficiently large cutoffs, by the net choice followed by the small shift average. Conversely these finite lists have convergent mutual Gram entries. For any extra bounded local vector sequence with positive buffer, pass to a further subsequence along which its nearest label at each successive tolerance is fixed. The limiting labels are Cauchy since their distances at finite cutoff are bounded by the sum of tolerances. The limit vector gives the extra sequence's norm and every pairing with the existing countable family. A countable number of extra sequences may be treated simultaneously. Equivalently the finite lists rule out any additional **orthogonal** vector of nonzero norm in any joint Gram extension from this class. An arbitrary real positive buffer may be replaced by a smaller dyadic one, shifting the raw reading further into the future. Uniformly square-integrable raw sequences are included by clipping with uniform second-moment tail control. A general sequence may have more than one cluster point. The argument does not turn every norm-one cutoff state into a bounded local reading. It gives no automatic control of operators requiring divergent renormalization or global charged sectors.

## 4. A logarithmic upper below two would also settle the local vacuum test

The following test is useful independently of the compactness assertion. It uses an auxiliary cube **at the original coupling**, without a winding-size condition and without any heat hypothesis on $n$. Use a new period $j$ independent of the one in (2). Let $s\le n$ be even, $S=s/m\to\infty$, $j$ even with $j/m\sim C_*\log S$, $0<C_*<\infty$. Suppose
$$
              h_j(s)=O(1),\qquad r_s^s\longrightarrow0             \tag{9}
$$
where $r_s$ is the ordinary neutral norm off the vacuum. One sufficient single-period premise is
$$
       \operatorname{Tr}\Pi_0 R_s^j\le 2-\eta_m,\qquad
       0<\eta_m\le1,\qquad \eta_m S/\log S\longrightarrow\infty .  \tag{10}
$$
Indeed $r_s^s\le(1-\eta_m)^{s/j}$. This allows the upper in (10) to approach two. No fixed positive cutoff energy bound is required.

On any matched positive-time span of bounded local readings, (9) gives a **simple vacuum and a physical lower edge at least $3/C_*$** on its orthogonal complement. The steps are as follows.

1. By [MX46 §2](mixcritic46.md), stationary expectations at $n$ and $s$ and the ordinary $s^4$ expectations agree up to $o(1)$ on each fixed physical local box, uniformly in bounded tests. To see the version of that proof used here, take $p=o(s)$ with $r_s^p=o(1)$, available since $-s\log r_s\to\infty$. For example take $p=\max(1,\lceil s/\sqrt{-s\log r_s}\rceil)$, using 1 at zero. The lower bound on $\pi_s|\psi|$ there holds uniformly over all flat eigenvectors with eigenvalue $\ell$ satisfying $\ell^s\ge c>0$ since $\ell^p\to1$. The discarded trace tail costs $O(\sqrt c\,Z_j(s))$ and $Z_j(s)\le8e^{h_j(s)}=O(1)$. Thus the short local time mean concentrates in ordinary $s^4$ probability, hence also under $P_n$ by the bounded entropy comparison. Its expectation equals the local expectation in either translation-invariant law. This also establishes invariance of limiting **local** laws under signed coordinate permutations by comparison to the ordinary cube.
2. Every fixed positive-time Gram matrix, including centering, consequently has the same limit on $s$. Use [RR46 (1)–(2)](rows46.md) on this box with $\delta=0$ to exclude the positive interval $(0,3/C_*)$. Use [ZC46 (1)](zcritic46.md) on the same side. There $D_s=1+\log Z_{s/2}(s)=O(1)$, so the diverging physical return delay $S=o((S/D_s)^3)$ detects the full limiting atom at zero. For a **centered** local prediction its return on $s$ is bounded by $r_s^s$ times the squared initial bound. Local predictions are neutral by contractibility. Hence there is no centered zero atom. The transfer in step 1 concerns fixed boxes and waits only. No comparison of a return at a growing time between two volumes was used.
3. The low spectral projection, including zero after centering, kills each such vector and therefore their entire closed centered span. For every vector $v$ there, all physical waits $w\ge0$ and increments $\tau>0$, the limiting semigroup obeys
$$
           \|e^{-(w+\tau)H}v\|\le e^{-3\tau/C_*}\|e^{-wH}v\| .    \tag{11}
$$
This conclusion holds inside the limit. It is weaker than the cutoff assertion of LT46 §3, where the waits can also vary arbitrarily with the cutoff and no local restriction on neutral states is needed.

If (2) and (9) hold together, the construction of §3 applies on $n$ even without (6). Indeed prove (7) on $s$ using $D_s=O(1)$ and then use step 1 on the bounded local word giving each squared distance, including the small spatial shift. At the actual MC35 calibration with $q_m=q>0$, the supplied limits and margins there, include the true translated mark $W$ and the specified finite differences. The time-differenced word has zero mean, a strict positive time margin and limiting squared reflected norm $q$. The resulting separable observable system is then nontrivial and (11) applies on its full vacuum complement. In particular this would simultaneously test the energy-zero sector and the slowest positive modes without a phase selection among bounded local Gram limits.

For (9) alone the continuity and symmetry conclusions apply to the prescribed regular **countable** family and the gap statement to its completion. Uniform finite covers for every positive-time local ball were proved with the extra (2). Under §2's stronger small common test, (9) can also be avoided by the direct neutral norm estimate (4) of LT46 on every larger cube.


### Near two on the original cube

At $s=n$ remove step 1 entirely, so the stronger **cubic** delay in ZC46 can be used. It suffices that $h_j(n)=O(1)$ and
$$
               L^3[-m\log r_n]\longrightarrow\infty .              \tag{12}
$$
Indeed take any physical delay diverging but $o(L^3)$ at which $r_n$ to the corresponding number of steps tends to zero. For example set $u_m=\min(L^2,L^3[-m\log r_n])$ and use $\lceil m L^3/\sqrt{u_m}\rceil$ steps. Then the return detects the atom by ZC46 and kills every centered local vector. The other steps and rate (11) are unchanged. In particular (10) on this box only needs $\eta_m L^3/\log L\to\infty$. This variant alone does not use a permutation comparison to the ordinary torus.

At the [MC35 §4](matching35.md) stationary calibration under [TH46 §5](theta46.md), take dyadic $m\to\infty$, $n/m^2\to\infty$, all specified bridge and averaging margins, $q_m\ge q>0$ with $q$ fixed, and $\xi$ as there. One can even allow a small **excess over two** in a restricted logarithmic window. Suppose on the original box
$$
 \begin{gathered}
   j/m=T\sim C_*\log L,\qquad 3\le C_*|\log\xi|<6,\qquad
   H_j^0=\operatorname{Tr}\Pi_0 R_n^j\le2+O(L^{-d}),\\
                         d>C_*|\log\xi|-3 .                         \tag{13}
 \end{gathered}
$$
Choose fixed $0<z<\xi$ with $C_*|\log z|<\min(6,3+d)$. The reserve of [TH46 §5](theta46.md) and [VC45 §2](vhcheck45.md) on the original cube give at least $c_z L^3$ neutral off-vacuum directions through energy $|\log z|$. Remove **one** eigenvector of the largest off-vacuum eigenvalue, including when that eigenvalue is multiple. Such an eigenvector exists by compactness and the positive reserve. The remaining directions still cost heat even when the removed vector is almost invisible. Thus
$$
 1-r_n^j\ge 2-H_j^0 + (c_z L^3-1) z^T
          \ \gtrsim_z\ L^3 z^T
          = L^{3-C_*|\log z|+o(1)}.                                \tag{14}
$$
Here the strict exponent choice absorbs the allowed excess. Now $L^3[-m\log r_n]\ge L^3(1-r_n^j)/T\to\infty$. This proves (12) and hence (11). No spectral test detecting the top state individually is presumed. [SP46](swap46.md) gives a different threshold for the bounded swap read. The cases $C_*|\log\xi|\ge6$ or equality in the power comparison with $d$ need extra information for this particular subtraction. Below 3 a bounded short log heat at the actual calibration is already excluded. This is a use of rank **to pay for potentially hidden states**, with a remaining unproved upper on the true trace.

## 5. Attempts to falsify the implications

* A massless free Bose field with the zero oscillator omitted fails (9) and (10), with order $(S/\log S)^3$ contributing modes at the logarithmic time. It can pass a bounded fixed-volume test of the form (2). This distinguishes compactness from a spectral gap.
* A single neutral sign at energy $S^{-2}$ changes the neutral trace factor at $C_*\log S$ to $1+\exp(-C_*\log S/S^2)$. Even alone it misses two by only $O(\log S/S^2)$ and fails (10). It passes a bounded-heat test. The cubic threshold on the original cube is weaker. A visible sign at $S^{-2}$ is excluded there by the Wilson-specific ZC46 estimate even at bounded long log heat. A sign at $S^{-3}$ lies at the boundary and is not excluded by that estimate. A sign at $1/\sqrt{\log S}$ would pass (10) by itself. If locally readable with nonvanishing weight it would contradict ZC46, which uses the full Wilson geometry. No abstract trace statement alone excludes the latter example.
* At energy one a count of $\lfloor S^3\rfloor$ independent bits has log heat at most $S^3 e^{-j/m}$ and passes (10) when $C_*>3$. For an actual calibration (9) requires $C_*|\log\xi|\ge3$ by MX46 (5). Neither model supplies an upper on Wilson heat.
* A law with a rare perfectly shared label can have bounded information and arbitrarily large squared density integral. Take $N$ equiprobable rare labels of total mass $1/\log N$ and one ordinary outcome. Its entropy is bounded and the squared density integral is $N+1$. Normalizing a rare indicator can defeat (4)'s uniform boundedness. This also illustrates why coverage of bounded positive-time predictions cannot by itself identify a full physical theory. An extra tensor factor invisible to the matched algebra remains an adverse test.

For a stronger spatial modulus under (6) see [CC46](compactcritic46.md). The [finite controls](compact46.py) exercise the entropy truncation, translation alias, strict threshold and hidden-sector arithmetic. Reuse [the round record](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round46.md), MC35, [GA30](activation30.md), CE43, TC46, MX46 and LT46. This argument uses no external criterion for continuum identification. The primary open estimates are (2) and (9) or an adequate common upper at that **same** coupling. Even with these premises the result above supplies no proof of continuous Euclidean rotations, a Yang–Mills field or local net identification, uniqueness of the full scaling limit, completeness beyond the specified class, or the general group problem.
