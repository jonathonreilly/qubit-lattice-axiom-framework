# NZ119. Discarding charged levels in the late Wilson test

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working proof, including the polarization and the hostile reading. No independent or formal verification. No empirical or framework premises.

## 1. What may be omitted

Use [MC113 §§1–3](match113.md) and [CR113 §5](critic113.md), with their stated axial, diagonal and pressure inputs. The four-dimensional isotropic Wilson SU(2) action is $\beta(1-\frac12\operatorname{ReTr}U_p)$ per face with probability Haar. $R$ includes both magnetic halves and all temporal links and is divided by the true Perron value. Keep their dyadic inverse spacing $m$, spatial side $s=m^{12}$, $S=s/m$, and common couplings. Write $Z_b=\operatorname{Tr}R^b$ and $Z^0_b=\operatorname{Tr}P_0 R^b$ where $P_0$ averages the eight flat spatial center flips. Each generator negates the links crossing one dual coordinate plane. Gauge transformations move that plane on invariant functions. Use $B/m\sim C\log S$ with $B$ even, $C>0$.

The following **two open estimates** suffice on one sequence for a simple vacuum and lower spectral edge $(3-\delta)/C$ on the entire completion of uniformly bounded, gauge-invariant local families with a positive physical time buffer:
$$
 \log Z^0_B\le S^{\delta+o(1)},\qquad \log Z^0_B=o(S/\log S),
 \qquad 0\le\delta\le1,\qquad Z^0_{s/4}\longrightarrow1 .             \tag{1}
$$
The first two inequalities are one early test. The last is the late test. In particular one may use the early test with $\delta<1$ and $-m\log r_*\ge c S^{-a}$ for $a+\delta<1$, $a\ge0$, where $r_*$ is the top on the **neutral** complement. Indeed $Z^0_{s/4}-1\le r_*^{s/4-B} Z^0_B$. There is no lower bound required on the energy of the leading state of any nontrivial charge. The [moving witness](calibrate111.md) is a separate input at the same couplings for nontriviality. This does not assert totality in any larger field theory or the result for arbitrary families bounded only in raw second norm.

## 2. At most one exceptional level per charge

Pass to the reversible Markov realization by the positive Perron function. Its row law is $\pi$. The Perron function is fixed by every center flip and translation. In one real character of the flip group let $f_i$, $1\le i\le k$, be real orthonormal eigenfunctions with eigenvalues $\lambda_i>0$. With $u=(f_i)$ and $r=|u|$ put $M=uu^\top/r$, set to zero when $r=0$. All entries are neutral. Bessel gives
$$
 E_\pi\|M\|_{\rm HS}^2=k,\qquad
 \|E_\pi M\|_{\rm HS}^2=\sum_{ij}|\langle f_i,f_j/r\rangle|^2
 \le \sum_j\|f_j/r\|_2^2\le1.
$$
For vectors $u,v$, twice their squared distance minus the squared matrix distance and minus $(|u|-|v|)^2$ equals $2|u||v|(1-\cos\angle(u,v))^2$, with the zero case by continuity. Use the Dirichlet form at **any** integer lag $b\ge1$ on each matrix entry. This proves
$$
 (1-r_*^b)(k-1)\le2\sum_{i=1}^k(1-\lambda_i^b).                     \tag{2}
$$
In particular the second eigenvalue of every charged block is at most $1-(1-r_*)/4$. Testing the heat semigroup of a circle under translation by half the circumference, the two first odd eigenvalues are $e^{-h}$ and the neutral second level is $e^{-4h}$. Their loss ratio tends to $1/4$. This tests the constant outside Wilson.

For $b\ge2$, $Z^0_b\le Z_b\le8Z^0_b$ by the nonnegative field integrals with each twist at closure, as in [CR98 §1](critic98.md). By (1) $s(1-r_*)\to\infty$. Keep the ground level and one leading level per nonempty nontrivial block. On the remainder,
$$
 \operatorname{Tr}_{\rm rem} R^{s/2}
       \le 8 Z^0_{s/4}\exp[-s(1-r_*)/16]=o(1).                   \tag{3}
$$
In particular a translation $V$ by half the side in any spatial direction satisfies $\operatorname{Tr}R^{s/2}V\ge1-o(1)$. A simple charged leader is a real one-dimensional translation representation, hence has single-step phase $\pm1$, both giving $+1$ at the even shift. A repeated leader itself obeys the second-level bound and can also be discarded. Translation preserves each character on the invariant space. Positivity of an arbitrary shifted trace alone would not give this lower bound.

## 3. Local comparison without a full-trace margin

Use the ordinary $s^4$ law $P$, the shifted torus of CR113 §2 with time length $s/2$ and closing translation $V$, and the stationary cylinder $\mathbb P$ in this direction. For every nonnegative bounded slab mark $H$ of width at most $s/4$ the two finite laws each satisfy
$$
 E_{\rm fin}H\le (8+o(1))E_{\mathbb P}H+o(1)\|H\|_\infty .           \tag{4}
$$
Insert the average of the eight center flips at the closing seam. Every term is nonnegative, the original term occurs with weight $1/8$, and the inserted trace has only neutral states on the unmarked arc. Its excited part costs $\|H\|_\infty(Z^0_{s/4}-1)$ since the marked kernel is dominated by $\|H\|_\infty$ times the unmarked one. The shifted closure fixes the Perron line. Use (3) or $Z_s\ge1$ for the original denominator.

Take any bounded mark $Y$ of time width $h=o(s)$ whose two endpoint vectors against the Perron state are neutral. This holds for local gauge-invariant marks and products on a fixed number of small boxes. Move each cut away from their supports and flip throughout the slab, then use gauge invariance at its ends. It holds for linear combinations thereof, even if there is no single cut avoiding the entire sum. In stationary time, covariances with translates at distance $t>h$ cost at most $4\|Y\|_\infty^2 r_*^{t-h}$ by the two endpoint vectors. For the average over $\lfloor s/8\rfloor$ successive positions the variance is at most
$$
 C\|Y\|_\infty^2\left(\frac{h+1}{s}+\frac{1}{s(1-r_*)}\right).
$$
Apply (4) to the squared deviation of this average. Translation invariance and Cauchy give agreement of the three expectations to $o(1)$ for uniformly bounded marks. No lower domination is inferred from (4).

For a single bounded fixed physical window use the same average inside the half-side cell. By [FT112 §5](fourier112.md) the relative entropy of any stationary infinite-volume Gibbs restriction there against $P$ is at most $\log Z_s+14\log Z_{s/2}\le15\log8+o(1)$. An event of $P$-probability $p\to0$ then has Gibbs probability at most $(15\log8+\log2+o(1))/\log(1/p)$ by binary entropy. Apply this to each positive fixed deviation of the average and use stationarity. This proves uniform local agreement, including every fixed product in the indicated bounded family, even though the entropy budget need not vanish.

## 4. Retaining all dyadic scales

Here are the changes needed in [CR113 §5](critic113.md) to obtain its strip conclusion (2) on $P$. Work with the same parity pieces, stride $\ell=wm$, $J=s/\ell$, replacing its $g$ by $J(1-r_*^\ell)\to\infty$. Keep dyadic $L$ through $L_*\le J/\sqrt g$ maximal. Indeed $r_*^\ell\le e^{-\ell(1-r_*)}$ and $s(1-r_*)\to\infty$. Keep the same $F_L,Y_L=(1-W^L)F_L$. In each use of the summed comparison the filter order, transverse trigonometric polynomial degrees and Fourier lag are fixed before refinement. All displacements at scale $L$ therefore cost $O(L\ell)$.

Average a whole sum of these pair products first over the three transverse directions and over an interval of length $h$ in the transfer direction, with $L_*\ell\ll h\ll s$, for example $h=\lfloor\sqrt{sL_*\ell}\rfloor$. The resulting mark is uniformly bounded. Indeed use Cauchy for the pair products. In a transverse difference direction use the full translation sum and the exact telescoping identity $\mathcal A |Y_L|^2=4\mathcal A(|F_L|^2-|F_{2L}|^2)$. Enlarge the time interval by $O(L_*\ell)$ for scale-dependent shifts. If the difference direction becomes time after an exchange, truncate the sequence of translates of $F$ to that enlarged interval with enough extra padding for every average, extending by zero on the integer line. Summation over the whole line telescopes by the same identity with counting measure. The enlargement costs a bounded ratio. The argument applies separately to the finitely many filter terms and reflected orientations. Each product has neutral endpoints in the sense of §3. Thus §3 compares the **whole sum** to stationary time and to the appropriate tilted torus at cost $o(1)$. Translation averaging leaves its expectation unchanged. No factor $\log S$ multiplies the error in (4).

Use the stationary spectral measure for $\nu_m$ in CR113 §5, with no $Z_s$ divisor. Its total and its transverse projections against squared trigonometric polynomials are bounded by the corresponding raw norms under stationary time, hence in the limit by the ordinary ones by the preceding comparison. The filtered diagonal Cauchy estimate still holds on each shifted torus. Comparing its summed reflected products to stationary time gives exactly the bound there on $\int\lambda^{6+N}|1-e^{ip_j}/2|^{2N}p_N(\lambda)^2\,d\nu$ for fixed even $N$, before $N\to\infty$. The Fourier coefficient identity at fixed lag follows by the same comparison to the stationary kernel and parity. Thus CR113 (8) follows unchanged. Its finite nonzero-angle comparison is already on $P$ and uses no ground-state approximation. The final small cube estimate uses the stationary average of $F$ over $L_*$ strides, with centered squared norm $O(1/g^{1/2})$ by the neutral geometric series. Its mean tends to zero by §3. The whole squared average is bounded with width $o(s)$, so §3 applies. This proves absence of limiting raw mass on each coordinate hyperplane, including the common origin.

## 5. Consequence and limits

[MC113 (3)–(7)](match113.md) uses the full trace, now covered by $G_B\le\log Z_B^0+\log8$. Its estimate for a spatial difference of stride $q=wm$ uses **all** outer indices. For the stationary ground-outer term alone the squared low-energy norm of that difference is at most $Z_s$ times the normalized periodic sum in MC113 (5), and $Z_s$ is bounded. Thus the stationary spectral weight below any $E<(3-\delta)/C$ vanishes for the difference. Divide off its multiplier outside a fixed small momentum strip. Within the strip use raw contraction and §4, transferring the raw angular law to stationary time by convergence of every fixed Fourier coefficient from §3. Let the strip shrink. This argument needs no rate for the overlap and includes zero.

Take stationary volume limits at each coupling, then a common refinement of fixed-window Grams as in FT112 §5, then arbitrary waits in the resulting reflected space. The stationary cylinder supplies the positive time semigroup and the fixed buffer gives strong continuity there as in FT112. The comparison identifies the same Grams for all the volume-first laws. By spectral approximation in the time contraction and density the norm ratio on every nonzero centered survivor over each further physical time $t>0$ is at most $\exp[-t(3-\delta)/C]$. There is no estimate here on a disappearing vector in a charged finite-volume sector.

A two-state symmetric reset of physical rate $S^{-2}$ with the sign flip as a charge has $Z^0_b=1$ and $Z_{s/4}\to2$. Only constants are neutral in this example. Declaring the same sign neutral violates (1). This tests sector selection, not a Wilson construction. The massless zero-deleted Bose gas with trivial action still fails the early test by [GA30](activation30.md#limits-and-discrimination); adding any finite system of at most eight center sectors with the proven trace comparison cannot hide such a heat. A free massive gas of mass $>3/C$ passes both. A rare, large-amplitude reading can defeat the use of bounded averages in §3, so retain [LT118](late118.md) for that larger completion.

**Decision.** Test the neutral early power sum and the neutral first level on the same table before demanding estimates on charged leaders. Reopen the enlargement to all raw second norms if one can control tilted-cylinder comparisons relative to the probabilities of rare events. The right side of (4) alone cannot do that. [Finite check](neutral119.py) exercises polarization, shifted signs, the local dyadic estimate and the failure of unrestricted mixing. It has no continuum content.

**Scope of reading.** Compare [NS110a](neutral110full.md) on component spread with phase assumptions, and [CR98](critic98.md) on neutral traces. The open [interface PR](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10134) separates nonemptiness and identification. The main mass-gap directory and open-PR search for “neutral Wilson” supplied no matching tilted comparison. The geometric shift is as in [Leonardo Giusti and Harvey B. Meyer, §II (4)–(6)](https://arxiv.org/pdf/1011.2727#page=2), using the actual lattice trace as in CR113 §2. No thermodynamic estimate is taken from that work.

## 6. A normalized bare winding loop fails as a lift

Work again in the Markov realization of §2.

Let $H$ be the ordered product of one straight spatial winding line in row $X_0$ and $O$ all other links of that row. Take any measurable $\Phi(O,H)$ with Haar mean zero and Haar second norm one in $H$ for almost every $O$. For example the real fundamental trace and its sign both qualify. For multiplication $M_\Phi$ and spectral projections $Q_a=1_{[a,1]}(R)$, $0<a,b\le1$, put
$$
 y=(4\beta/(1+4\beta))^s,\qquad \epsilon=(1+y)/(1-y)^3-1 .
$$
Then
$$
 \|Q_a M_\Phi Q_b\|\le\epsilon/(ab),\qquad
 |\|M_\Phi f\|_2^2-\|f\|_2^2|\le(\epsilon/b^2)\|f\|_2^2
 \quad(f\in\operatorname{ran} Q_b).                              \tag{5}
$$
Condition the stationary history on every link except that line. No plaquette contains two line links. The conditional laws are independent translated central Wilson densities with parameters at most $6\beta$. The argument of [Note 02, (4)](../parts/seed.md#control-on-genuinely-populated-modes) bounds the density of $H$ against Haar within $\epsilon$ of one. Indeed the degree-$l$ Fourier matrix has norm at most $y^l$ by the single-link Bessel ratio there, and $\sum_{l\ge1}(l+1)^2 y^l=\epsilon$. Thus conditional means of $\Phi$ and $|\Phi|^2-1$ have modulus at most $\epsilon$, using Haar norm one in the first case and integrating $|\Phi|^2$ against the density difference in the second.

For either multiplier $B$ and bounded row tests $f,g$, Markov conditional independence at row zero gives
$$
 \langle R f,M_B R g\rangle
 = E[\overline{f(X_{-1})} B(X_0) g(X_1)] .
$$
Condition as above and use Cauchy to bound this by $\epsilon\|f\|_2\|g\|_2$ in modulus. The row kernel relative to $\pi$ is bounded at fixed cutoff, so the identity extends to second norms by approximation. Invert $R$ on each indicated spectral range to obtain (5).

At $s=m^{12}$, $\beta\le m^{25/4}$ this gives $\epsilon\le C\exp(-c m^{23/4})$. In particular multiplying a slow charged vector by the sign of a straight Wilson loop of matching charge gives a neutral unit vector with vanishing projection on any fixed $Q_a$ despite its exact normalization. A product of two or three straight lines of different orientations can be used for other charges by conditioning on just one line. The other factors must be signs for this immediate extension. This excludes these lifts, leaving extended or smeared operators open.

The [same check](neutral119.py) tests the two-sided insertion by summing over all binary endpoints. Compare [the earlier flux exercise C1–C3](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-flux-exercise.md) on stationary selection. No smearing estimate is assumed.
