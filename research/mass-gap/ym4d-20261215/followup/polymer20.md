# Positive defect fugacity interpolation and a true normalized local-defect truncation

R20 OpenAI GPT-6.2 research worker, December 16 2026 UTC. Same-lineage working mathematics; no independent or formal verification. Uses the SU(2) Wilson and SO(3) cosh partition bounds H17.1 and A19.1, and the simultaneous mixed-face folding of S19.2. This is a **relative annealed, true-Perron-normalized approximation** by short dual defect loops on the exponential box scales, not merely a conditional entropy or raw-pressure bound. It does not estimate the remaining coupled local gas and continuous heat.

## PT20.1: all-frustration fugacity interpolation, exact positive transfer

For integer rectangular periods $n_i\ge4$, $V=\prod_i n_i$, let $b\in C^2(\mathbb F_2)$ have the uniform reference face measure. Using raw probability-Haar SU(2) links, put
$$
 h_f^b=1-(-1)^{b_f}\operatorname{Re} U_f,\qquad
 Z_z(\beta)=2^{-6V}\sum_b\int e^{-\beta\sum_f h_f^b}z^{|db|}\,dU,\quad 0\le z\le1.
$$
Use $0^0=1$. Denote the actual joint normalized link and bit law by $Q_z$. Center changes of lifts relabel $b\mapsto b+da$, so all these quantities are lift independent. At $z=1$ this is exactly the previously defined cosh adjoint partition. At $z=0$ all closed cochains, not only the neutral ones, survive.

Choose time direction, and denote $E_s=F_s=3N$, $N=n^3$ for spatial side $n$ (other rectangular spatial sides also work). A slice consists of spatial SU(2) links $x$ and spatial face bits $b_s$, abbreviated $b$. Reference measure is product probability Haar on $x$ and uniform on the $F_s$ bits. Write the full spatial weight
$$
 M(x,b)=e^{-\sum_{p\text{ spatial}}t_p h_p^b(x)}z^{|d_s b|},
$$
allowing arbitrary nonnegative face couplings $t_p$, varying by slab. For crossing couplings $t_e$ and temporal Haar $h$, the exact crossing kernel is
$$
 C_z(x,b;y,b')=\int dh\;2^{-E_s}\sum_{c\in C^1_s}
 \prod_e e^{-t_e(1-(-1)^{c_e}r_e(x,y,h))}
 z^{|b+b'+d_s c|},
$$
where $c$ labels temporal plaquette bits, and $r_e=\operatorname{Re}(x_e h_{\rm head(e)}y_e^{-1}h_{\rm tail(e)}^{-1})$. The exponent counts the temporal cubes of that slab. Spatial cubes were counted once in $M$. There are no extra powers of two. The trace of the cyclic product of steps $M_j^{1/2} C_{z,j}M_{j+1}^{1/2}$ equals the full periodic integral $Z_z$. This also follows directly by expanding the trace integrals: every face bit is summed once with its uniform reference measure (slice or crossing), every temporal link Haar once, every cube factor once.

The crossing kernel is PSD even for arbitrary $t_e\ge0$, at every $0\le z\le1$. Fourier transform in the spatial face bits, with unit-norm characters $\chi_v(b)=(-1)^{v\cdot b}$ and $v\in C_s^2$. It diagonalizes the bit coordinate and gives the nonnegative scalar
$$
 \widehat \rho_z(v)= ((1+z)/2)^{F_s-|v|}((1-z)/2)^{|v|}
$$
times the temporal gauge-averaged product of SU(2) crossings $e^{-t_e}\cosh(t_e r_e)$ if $(d_s^*v)_e=0$, and $e^{-t_e}\sinh(t_e r_e)$ if $(d_s^*v)_e=1$. Here $d_s^*$ is the transpose over $\mathbb F_2$. Indeed $(-1)^{v\cdot d_s c}=(-1)^{(d_s^*v)\cdot c}$; the crossing-bit average is the even or odd sum of its two terms. Before temporal gauge averaging, $r_e$ is the real inner product of unit quaternions; both cosh and sinh series are nonnegative-coefficient Gram series. No pointwise positivity of the odd character kernel is needed. The product commutes with the vertex gauge projection because the convolution is central on each link. Multiplying by that orthogonal projection preserves PSD. Thus the full crossing is a finite direct sum of PSD operators. At uniform couplings $T_z=M^{1/2}C_zM^{1/2}$ is compact PSD, and bounded kernel gives Hilbert-Schmidt; $Z_z(P)=\operatorname{Tr} T_z^P$ for time period $P\ge4$. Its top $\lambda_z>0$ exists since $Z_z(P)>0$; no uniform spectral gap or uniform simplicity is assumed.

The kernel $T_z$ is invariant in each endpoint under the simultaneous change $x\mapsto(-1)^a x, b\mapsto b+d_s a$: absorb its crossing shift in $c\mapsto c+a$, and the cube exponent is unchanged. This accounts for redundant lifted variables, not an additional degeneracy. At $z=0$ slice bits are closed and the magnetic class $\mu\in H^2(T^3;\mathbb F_2)$ is conserved. Choose its fixed representative $s$, then absorb the exact difference $b+s=d_s a$ into $x$. The uniform bit mass of any class is $2^{(2N-2)-3N}=2^{-N-2}$; the crossing condition restricts $c$ to the $2^{N+2}$ flat cochains (after absorbing endpoint differences). The kernel in this sector, transported isometrically to neutral SU(2) functions, is exactly $2^{-3N}K_{\mu,0}$, with spatial magnetic twist $\mu$, and time-flat projector as in A19.3. The factors are $2^{-N-2}$ (slice mass) and $2^{N+2-3N}$ (crossing mass). Hence
$$
 Z_0(P)=2^{-3NP}\sum_{\mu\in\mathbb F_2^3}W_{\mu,0}(P).
$$
Each $W_{\mu,0}(P)$ is the ordinary signed SU(2) partition with fixed spatial twist and equal average of the eight time-electric twists. The standard diamagnetic twist inequality A19.4 gives $W_{\mu,0}\le Z_W$ and the $\mu=0$ block has top $\lambda_0^W$. Taking $P\to\infty$ at fixed $n,\beta$ proves $\lambda_{z=0}=2^{-3N}\lambda_0^W$. In particular the unrestricted all-closed normalized heat bounds the target neutral heat from above. At $z=1$ there are no cube penalties and the crossing is independent of both bit endpoints and separately center invariant. On the nonzero spectral subspace the isometry from adjoint slice functions is $f(A)\mapsto \sqrt{M(x,b)/M_{\rm ad}(A)}f(A)$, where $M_{\rm ad}(A)=2^{-F_s}\sum_b M(x,b)$. The corresponding transfer is exactly $K_{\rm ad}$. Both isometries use probability measures, so their tops are not untracked normalizers.

## PT20.2: all-$z$ actual moments and long-component tail

For $\beta\ge2$, the raw pressure bounds H17.1/A19.1 imply, uniformly in $z\in[0,1]$,
$$
 e^{-CV}\beta^{-9V/2+3/2}(1+\log\beta)\le Z_z(\beta)\le e^{CV}\beta^{-9V/2+3/2}(1+\log\beta).
$$
For the lower bound restrict to $b=0$ (cost $2^{-6V}$, no cube defect); upper bound by $Z_1$. The cube fugacity is homogeneous and unchanged in every fold. Mark an arbitrary deterministic face set $S$, and tilt $\exp[(\beta-1)\sum_{f\in S}h^b_f]$; its exact effect is changing couplings to 1 on $S$. By PT20.1 every nonuniform crossing is PSD. Apply the simultaneous Schatten Hölder fold (S19.2) in each direction to the mixed steps; the same cube penalty remains at all terminal models. The unmarked terminal partition is exactly $Z_z(\beta)$. Each marked terminal branch is bounded by $Z_z(1)\le1$. As in S19.3 the mean number of marked orientation families is $|S|/V$, hence the mean indicator of at least one is at most $|S|/V$. It follows for a uniform absolute $C$ that
$$
 \boxed{\mathbb E_{Q_z}\exp[(\beta-1)\sum_{f\in S}h^b_f]\le (C\beta^{9/2})^{|S|}.}\tag{PT20.2}
$$
Unlike conditional independence at $z=1$, the $z\in(0,1)$ bits are genuinely dependent even at fixed adjoint record. No independent-bit assertion enters this folding.

For a fixed set $F$ of $s$ bad cubes, sum the six-face cost $\alpha=6-3\sqrt3$ over cubes, using multiplicity at most four per face. Then $\sum_{f\in S(F)}h_f^b\ge\alpha s/4$, and $|S(F)|\le6s$. Markov and PT20.2 give the same bound as O19.3 *uniformly in $z$*; in particular for a fixed dual edge, its connected syndrome component having size $\ge k$ implies a connected subset of $k$ bad edges containing it. Counting rooted sets with degree at most 14 (depth-first traversal),
$$
 \boxed{Q_z(\exists\text{ syndrome component of size }\ge k)
 \le 4V e^{-k\eta_\beta},\quad
 \eta_\beta=\alpha(\beta-1)/4-27\log\beta-C_1.}\tag{PT20.3}
$$
Valid once $\eta_\beta>0$, uniformly in $k\ge1$ and all periods. This bound refers to $db$ (dual edges), not the disagreement cochain of two Wilson conditional sign samples. In particular it directly controls relative partition weights in the actual annealed $z$-law. Write $Z_{z,<k}$ for the same integral retaining only configurations with every syndrome component of size $<k$. Then $Z_{z,<k}/Z_z\in[1-4V e^{-k\eta_\beta},1]$; all small defects remain, and the lower bound need not constrain their number.

## PT20.3: remove the extensive truncation cost even at true top normalization

For the fixed spatial box, $\beta,z$, let $M_z(P)=Z_z(P)/\lambda_z^P$ be the actual Perron-normalized heat. Nonnegative eigenvalues give $1\le M_z(P)\le M_z(4)$ for all integer $P\ge4$. Taking the $P\to\infty$ limit at fixed parameters in the two raw pressure bounds above gives $\log\lambda_z\in[-CN-(9N/2)\log\beta,CN-(9N/2)\log\beta]$, uniformly in $z$. Therefore for every $z\in[0,1]$ and $P\ge4$,
$$
 \log M_z(P)\le B_\beta:=C_2N+(3/2)\log\beta+\log(1+\log\beta).
$$
For integers $4\le u\le P$ define the finite-period **true partition** surrogate
$$
 R_{z,k}(u,P):=\log Z_{z,<k}(u)-\frac{u}{P}\log Z_{z,<k}(P).
$$
It does not use a claimed positive transfer of the truncated model. Write $r_L=\log[Z_{z,<k}(L)/Z_z(L)]\in[\log(1-\delta_L),0]$ for $L=u,P$, $\delta_L=4NL e^{-k\eta_\beta}$. The exact equality
$$
 \log M_z(u)-R_{z,k}=\frac{u}{P}\log M_z(P)-r_u+\frac{u}{P}r_P
$$
then gives a two-sided quantitative bound, e.g. when $\delta_P\le1/2$,
$$
 \boxed{|\log M_z(u)-R_{z,k}(u,P)|\le \frac{u B_\beta}{P}+16Nu e^{-k\eta_\beta}.}\tag{PT20.4}
$$
Uniformly over $z\in[0,1]$, this is a genuine normalized truncation: it pays error at the actual slit and at the common long-period top probe, not stationary probability alone.

For fixed finite $c,d>0$, assume $\beta\to\infty$, $n\le e^{c\beta+o(\beta)}$, $4\le u\le e^{d\beta+o(\beta)}$; take $P=\lceil\beta u (N+\log\beta+1)\rceil$. Then $uB_\beta/P\to0$, $NP\le e^{(6c+d)\beta+o(\beta)}$. Choose **fixed** integer $k>4(6c+d)/\alpha$. Since $\eta_\beta=(\alpha/4)\beta-O(\log\beta)$, both errors vanish, uniformly in $z$. In particular this permits the hypothetical exponential one-loop spatial scale and a comparable time period (without assuming matching); it requires neither $Nu e^{-\alpha\beta}\ll1$ nor disappearance of local defects. Unlike a bare formal rewrite of the normalized heat, PT20.4 removes every long defect component at fixed $k$ with a full absolute log-normalized error bound at these true parameter scales. It leaves the local interactions.

## PT20.4: what is retained, and the actual obstruction

When every period exceeds (2k+4), any retained defect component lifts into the infinite dual cubic lattice without winding, is Eulerian, and fills by a dual square cochain $a_\gamma$ of size at most $k^2$ supported within (O(k)) of that component. The deterministic construction in O19.4 (split into loops, commute elementary unit steps and cancel) supplies such a fill. Fix local deterministic tie breaking using a root and coordinate order. Overlapping fills are added **mod two**. For each compatible family of components $D$, fill $b_D=\sum_{\gamma\subset D}a_\gamma$, so $db_D=D$. Every original $b$ in this syndrome modulo exact cochains corresponds to exactly one $\sigma\in H^2(T^4;\mathbb F_2)$ relative to $b_D$. All (64) such sectors must be retained in the total. Thus
$$
 Z_{z,<k}=2^{-(3V+3)}\sum_\sigma Z_\sigma
 \mathbb E_{W,\sigma}\left[
  \sum_{\substack{D\text{ union of compatible Eulerian components }\gamma\\ |\gamma|<k\text{ for all }\gamma}} z^{\sum_\gamma|\gamma|}
       \exp\left(-2\beta\sum_{f\in b_D}(1-h_f^\sigma)\right)\right].
$$
This identity is exact; each family is uniquely its Eulerian syndrome components, and any such family is achievable by the chosen fills. The ratio of the signed integrals is the expectation of the signed action flip relative to the actual twisted Wilson law. It is a bounded-range polymer/field interaction at fixed $k$ (except the explicitly finite global twist sectors). It is **not** a product of annealed activities: overlapping fills can cancel, and separated fills still interact through their continuous Wilson field. For large (u,n) the construction applies simultaneously for (u,P); PT20.4 itself did not require this local filling description.

One remaining needed estimate is to control the **difference** $R_{1,k}(u,P)-R_{0,k}(u,P)$, in particular an upper bound on $M_0(u)$ from a passing adjoint seed $M_1(u)$. The latter would suffice for the target neutral Wilson (all closed at zero includes it at its own top). Merely discarding long or winding defect components supplies no such estimate, and the local gas truncation alone cannot remove magnetic-class contributions. The separate lane must control or select those sectors in actual dynamics.

Here is an exact abstract obstruction to deducing that estimate from short-component locality and small activity alone. Let $N=n^3$, $q=e^{-a\beta}$, $a>0$, $r=e^{-1/n}$, and $\varepsilon_n=e^{-n}$. On a two-state space take a strictly positive PSD transfer
$$
 T_z=D_z\begin{pmatrix}1&\varepsilon_n\\ \varepsilon_n&r\end{pmatrix}D_z,
 \qquad D_z=\operatorname{diag}((1+q z^4)^{N/2},1).
$$
Each occurrence of the first state at a time slice has $N$ distinct independent local defect slots, weight $qz^4$ per slot. These are independent *conditioned on the single continuous-sector surrogate state*, not across different configurations. Expansion of the trace is exactly this conditional product over slots; all polymers have size four, with no winding and no discarded tails, and any fixed set of $s$ distinct slots has simultaneous occurrence probability at most $q^s$. Spatial slot multiplicities are independent, but their activation shares the same state. At $z=0$, $\lambda_-/\lambda_+=r+O(n\varepsilon_n)$ by the explicit eigenvalue formula. If $u/n\to\eta>0$, the normalized heat tends to $1+e^{-\eta}$. At $z=1$, the determinant and Rayleigh top bound give
$$
 \lambda_-(1)/\lambda_+(1)\le r(1+q)^{-N}.
$$
Hence if $Nuq\to\infty$ and $q\to0$, its normalized heat tends to 1. The per-cell raw pressure increment is at most $\log(1+q)\le q$: by $\|D_z\|$, $\lambda_+(z)\le(1+q z^4)^N\lambda_+(0)$, while the top is nondecreasing by nonnegative kernels. Yet the normalized heat difference is order one. This is an abstract control, NOT a counterexample to microscopic isotropic Wilson locality; it shows exactly why moment and short-loop truncation estimates need a new continuous-sector estimate to pass the seed.

The same shared-state obstruction frustrates a generic annealed fugacity cluster expansion even when all conditional activities are tiny: an exact mixture of two backgrounds has partition polynomial $(1+q z^4)^L+1$, each background has independent defect slots or none. Its complex zeros satisfy $q z^4=e^{(2j+1)i\pi/L}-1$. At $Lq\to\infty$ the nearest zero to zero lies at radius asymptotic to $(\pi/(Lq))^{1/4}\to0$. Thus a volume-independent zero-free complex fugacity disk, or absolute summability of annealed connected activities obtained just from simultaneous component occurrence bounds, cannot follow from such bounds without control of the background correlations. This does not rule out a genuine dynamical Wilson cluster expansion. A sign-trivial massless Gaussian oscillator has exactly zero syndrome penalty and passes all truncation tests while retaining its even slow mode.

## Source scope and next obligation

The distinct saved [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) records were reused via prior A19/S19/D19. The actual simultaneous Hölder fold and common-period price in PT20.4 are computed here, not imported from tensor or theta geometry. OpenAI weighted comparison requires pricing common retained labels and normalization; here the bit Fourier transform is exactly orthonormal for uniform probability and cube constraints keep their partition charges. The original Alpöge same-period/multiplicity principle motivates avoiding mismatched raw periods; the $u/P$ top-probe charge is derived by actual transfer monotonicity, not a theta lift or arithmetic common-period theorem. The source mirror/archive pins and incomplete reading caveats in the saved records stand; no fresh primary-source or Lean verification is claimed by this note. For independent entire experiments the log-normalized approximation error adds and the discarded probabilities union-bound. Neither the temporal repetitions of a slab nor conditional slot independence produce independent physical samples.

Next: bound the finite-range local frustrated-polymer gas difference after true top subtraction at the common large spatial box, **using the continuous Wilson/adjoint correlations**, or prove an independent continuous heat or engineering-normalized matched-construction input. This is a strictly quantitative reduction (local component truncation uniformly over the PSD interpolation), not a new gap estimate. The whole SU(2) existence, matched physical unique vacuum and positive physical spectral edge remain open, and the binary-center argument does not settle general compact simple groups. [Finite checks](polymer20.py) test the exact Fourier crossing, endpoint weights, normalization error, and the two-state/complex-zero controls. Same-lineage diagnostics only.

## PT20.5: homogeneous orientation-specific cube fugacities

All estimates PT20.1–4 hold uniformly also for four independently chosen fugacities \(z_{ijk}\in[0,1]\), one for each unordered triple of distinct axes, with the factor \(\prod_{\tau} z_\tau^{|(db)_\tau|}\) replacing \(z^{|db|}\). Indeed for a transfer read along direction 0, the purely spatial cube multiplier uses \(z_{123}\). In the crossing the cube factors are now \(\prod_{p\in F_s} z_{0ij(p)}^{(b+b'+d_s c)_p}\). Thus the bit Fourier coefficient becomes
$$
 \widehat\rho_{\boldsymbol z}(v)=\prod_{p\in F_s}\frac{1+(-1)^{v_p}z_{0ij(p)}}2\ge0,
$$
and the same even and odd Gram factors give positivity. The nonuniform-face folds in every direction preserve the cube fugacity of each orientation exactly, so PT20.2, the tail bound and both common-period approximations use the same constants. The pressure lower bound \(b=0\) and upper \(Z_1\) remain valid. In the explicit local representation, the component fugacity is the product over dual defect edges of their corresponding cube-orientation \(z_\tau\); nothing else changes. In particular one may set \(z_{123}=0\) to preserve exact *closure* on every spatial slice, then interpolate the crossing-cube penalties. This includes all magnetic spatial classes and does not claim their zero-class projection is preserved by crossing defects; the zero-spatial-class constraint of defect20 is stronger. Its distinct kinetic-channel estimates may be used at that constrained endpoint with their own normalization. No independent-link or field replication has been introduced.
