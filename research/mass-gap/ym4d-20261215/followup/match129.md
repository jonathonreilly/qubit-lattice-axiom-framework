# PM129. One lattice step detects the rare edge on spatially smooth row predictions

21 December 2026. Working argument conditional on [MP112 §§1,4](match112.md), [PH70 §1](phase70.md)'s conditional factorization across complete infinite rows, and [MA53 (2)](match53.md)'s cone. Pure four-dimensional isotropic Wilson SU(2), probability Haar, cost $\beta_m(1-\operatorname{ReTr}U_p/2)$. Use the selected infinite-volume phase first, then the same common free refinement $\omega$ on all buffered local families, then arbitrarily late fixed physical waits. No new phase or heat estimate, empirical input or independent verification.

## 1. Test just one row and its immediate predecessor

Let $0<P_m\le1$. Denote by $\mathcal R$ the closed span of reflected vectors of fixed-box gauge-invariant families with strictly positive physical time buffer, uniformly bounded raw second norms and support probabilities $o_\omega(P_m)$. It reduces the physical semigroup by forward invariance and self-adjointness. Its vectors have zero mean. Write $g$ for its lower energy, infinity on the empty sector. Use $P_m=1$ for [PR127](period127.md)'s rare summand or $P_m=J_*^{-2}$ for [OC128 (1)](octaves128.md)'s complement with PR127's moving clipping. In the second version the bounded-height edge still needs OC128's inputs.

Take **one** gauge-invariant event $D$ on the tangential links of a cubical shell of fixed bounded physical size strictly in the future, with fixed positive physical buffer. Allow the event, position and size to depend on the cutoff within one common fixed physical box for the family, and let $p=\Pr(D)>0$, $p=o_\omega(P_m)$. Use the actual stationary spatial row $X_i$ at time $i$. Put
$$
 q(X_0)=\Pr(D\mid X_0),\qquad h=(q-a)_+,\qquad
                  \|h\|_2^2\ge b p
$$
on an $\omega$-large set, for fixed $a,b>0$. The infima below are over these families. All fixed bounds, including $a,b$, may differ between families. Empty infima are infinite. With the physical one-step conditional operator $R$ on the row,
$$
 \boxed{\displaystyle
 g=\inf\lim_\omega \frac{m\langle h,(I-R)h\rangle}{\|h\|_2^2}
   =\frac12\inf\lim_\omega
       \frac{m E\operatorname{Var}(h(X_0)\mid X_{-1})}{\|h\|_2^2}.}   \tag{1}
$$
Each expression lies in $[0,\infty]$. For any $u>g$ both prices can be made strictly smaller than $u$ and $2u$ respectively on the same family satisfying, in all three spatial directions,
$$
              \lim_\omega m\|(I-U_j)h\|_2/\|h\|_2 < u ,             \tag{2}
$$
where $U_j$ shifts by one lattice site. Thus if restricting to (2) with $u=1$, a lower bound $c$ in the second infimum before division by two gives $g\ge\min(1,c/2)$.

The one-step test uses a **local source**. A fixed-box representative for the full row prediction is unnecessary. Recovering $q$ may require a large row. The use of the true conditional transfer retains the two spatial half-weights, time transports and actual normalization. Neither an arbitrary level on the whole row nor an arbitrary rare event with some overlap on local tests may replace these predictions.

## 2. Why an unobserved slow row cannot spoil the lower bound

For $d=1,2$, put $r_d=\langle h,R^dh\rangle/\|h\|^2$. For each fixed integer $k\ge1$, positivity of the probability kernel, $q\ge h$, and spectral Jensen give
$$
         b r_d^{km}\le p^{-1}\langle q,R^{dkm}q\rangle .
$$
By PH70 this right side is the reflected physical return of $1_D/\sqrt p$. Its limit is at most $e^{-dkg}$, interpreted as zero when $g=\infty$. If $\lim_\omega m(1-r_d)=v<\infty$, take the cutoff limit, then $k\to\infty$ to obtain $v\ge d g$. For $d=2$, $\|h\|^2(1-r_2)$ is precisely the mean conditional variance in (1) by stationarity and self-adjointness. No projection of $h$ into the limiting local system has been assumed.

## 3. Detecting arbitrarily low surviving energies by a single shell

Suppose $g<u$. Choose $g<u_0<u_1<u_2<u$. By totality in $\mathcal R$ a real local family $F$ of raw norm at most one and support probability $p_F=o_\omega(P_m)$ has nonzero spectral weight below $u_0$. Translate forward a fixed physical amount to fit a slightly larger cubical shell in the future. This preserves positive weight by injectivity. Replace $F$ by its conditional mean $v$ given the entire closed exterior of that shell. By the finite Wilson Gibbs rule it is a gauge-invariant function just of the tangential links. Every past test is exterior, so the reflected vector is unchanged. Also $\|v\|_1\le\sqrt{p_F}$. Delete $|v|\le P_m^{-1/2}$ at squared raw loss at most $\sqrt{p_F/P_m}$. The remaining support has probability at most $\sqrt{p_F P_m}=o_\omega(P_m)$.

Here is the [RS117 §2](surfaces117.md) selection on that support. Take absolute values, increasing every uncentered reflected return by positivity of the underlying law. Thus at any fixed integer delay $t$ the limiting return is at least $w e^{-u_0 t}$ for some $w>0$ independent of $t$. At the cutoff let $z$ be the supremum of normalized reflected returns of indicators of gauge-invariant subsets of the support at this delay. The nonnegative mark of raw norm at most one has return at most $\Phi(z)=z(1-\log z)$, $\Phi(0)=0$. Indeed, with tail function $L$, at levels $x>y>0$ the joint mass is at most $\min(L(x),z\sqrt{L(x)L(y)})$ by reflection Cauchy. Integrate twice on this triangle, using the first term for $y<zx$, then setting $y=sx$ and applying Cauchy in $x$ with $\int xL(x)\,dx\le1/2$. Choose one large fixed $t$ with $\Phi(e^{-u_1t})<we^{-u_0t}$. A near-maximizing shell indicator divided by $\sqrt p$ then has limiting return strictly above $e^{-u_1t}$ and hence nonzero weight below $u_1$. Fix it before any later translation. Choices outside $\omega$-large sets are immaterial.

Let $\nu$ be the limiting spectral measure of this normalized indicator, with lower support point $\gamma<u_1$. Move its event forward another fixed integer physical distance $L>0$. Its new row prediction is $q=R^{Lm}q_0$ by PH70. Put $\rho=\lim_\omega\|q\|^2/p=\int e^{-2LE}d\nu>0$. Then
$$
 \lim_\omega\frac{m\langle q,(I-R^d)q\rangle}{\|q\|^2}
       = d\,\frac{\int E e^{-2LE}d\nu}{\rho},\qquad
 \lim_\omega\frac{m^2\|(I-U_j)q\|^2}{\|q\|^2}
       \le \frac{\int E^2e^{-2LE}d\nu}{\rho}.                       \tag{3}
$$
Indeed in physical energy $E=-m\log R$, fixed-time matching gives convergence on continuous functions of $e^{-E}$ by polynomial approximation. The multipliers $m(1-e^{-dE/m})$ converge on compact intervals and are bounded by $dE$. For the spatial term MA53 bounds $m^2|1-e^{ik_j}|^2$ by $4m^2\sinh^2(E/(2m))\le E^2e^{E/m}$. The cone extends from local invariant row functions to the invariant row space by second-norm density and joint spectral projection. The common factor $e^{-2LE}$ controls both tails, including the zero transfer eigenvalue. The tilted first and second moments tend to $\gamma,\gamma^2$ as $L\to\infty$, by splitting above $\gamma+\epsilon$ and using positive mass below $\gamma+\epsilon/2$.

Fix $L$ large enough for the two bounds in (3) to be strictly below $d u_2,u_2^2$. Now $\|q-h\|^2\le a E q=ap$. All three difference forms for spatial shifts and the two temporal forms decrease under the 1-Lipschitz clipping, by the stationary two-endpoint formula. Taking $a$ sufficiently small compared with $\rho$ and then $b$ small proves (1)–(2). Each use of $L$ is fixed before applying the final test. An error for a local approximation to $q$ can also be made $o(\sqrt p/m)$ by increasing a finite observation window separately at each cutoff, by the martingale convergence theorem. Such an approximation preserves these normalized estimates. No bound on that window follows.

## 4. An indicator version and a local redraw

For fixed physical $\tau>0$ retain the families $D,p,q$ of §1 and replace its clipping conditions by $A=\{q>r\}$, $r\ge a>0$ possibly varying, $\Pr(A)\ge bp$. Write $d_\tau(A)$ for the probability of leaving it after $\lceil m\tau\rceil$ actual steps given membership. Let $s_j(A)$ be the analogous exit probability for one spatial translation. For $c>0$ set
$$
 B_c=\inf\lim_\omega\left(d_\tau(A)+c m\sum_{j=1}^3s_j(A)\right).
$$
Then
$$
          1-e^{-g\tau}\le B_c\le\sqrt{1-e^{-2g\tau}}+3cg             \tag{4}
$$
when $g<\infty$. The lower persists at infinity. For the lower use $q\ge a1_A$ in §2 with $k$ powers of the physical lag, replacing $b$ by $a^2 b$. For the upper use §3 before clipping and weight thresholds by $\Pr(q>r)d(r^2)$, total $\|q\|^2$. For stationary endpoints with values $q,q'$ the average exit is $E|q^2-q'^2|/(2\|q\|^2)$, bounded by $\sqrt{1-(Eqq'/\|q\|^2)^2}$ and by $\|q-q'\|_2/\|q\|_2$. Use the first bound for time, where the limiting correlation tends to $e^{-\gamma\tau}$ as $L$ increases, and the second for space with (3). Deleting $r<a$ and levels of mass below $bp$ costs at most $(2a+b)p$ of threshold weight by $E q=p$. Choose $a,b$ small after $L$, then a surviving threshold at each cutoff, then let the slack and $u-g$ decrease. This proves (4). Positivity of the infimum still detects a gap if restricted to $\lim_\omega m\sum s_j\le1$, since at $g=0$ both nonnegative terms can be made arbitrarily small.

**Next test.** In (1) condition additionally on every link except a color of spatial links of $X_0$, no two on one plaquette. For example use orientation and the parity of the sum of the two transverse spatial coordinates, averaging the resulting variances over this fixed cover. By nesting of the conditioning fields this can only decrease the mean conditional variance. Each redraw uses independent single-link laws with all six staples by DLR. A uniform lower $c>0$ after the same $m/\|h\|^2$ scaling on (2) at $u=1$ therefore suffices. It is open and may be stronger than the exact test. The simultaneous infinite product is understood through its finite subcollections. A single favorable spatial color would also suffice if the lower held throughout. Failure on the extra conditioning alone would leave (1) undecided.

## 5. One-link tests on the conditional color product

For a color $C$ above let $\mathcal F_C$ record all links outside it. Conditionally the link $U_e\in S^3$ for $e\in C$ has density proportional to $\exp(\lambda_e n_e\cdot U_e)$ against Haar, with $\lambda_e n_e$ the sum of the six oriented staple vectors times $\beta_m$ in the quaternion real scalar product, $0\le\lambda_e\le6\beta_m$, $|n_e|=1$. At zero choose any unit direction. Write
$$
 v_e=\operatorname{Cov}(h,U_e\mid\mathcal F_C),\quad
 L_e=1+\lambda_e,\qquad
 W_e=L_e |v_e-(n_e\cdot v_e)n_e|^2+ L_e^2 |n_e\cdot v_e|^2 .
$$
There is an absolute $c_0>0$ such that
$$
 E\operatorname{Var}(h(X_0)\mid X_{-1})
   \ \ge\ \frac16\sum_C E\operatorname{Var}(h\mid\mathcal F_C)
   \ \ge\ c_0\sum_C\sum_{e\in C} E W_e .                           \tag{5}
$$
Indeed $z=1-n_e\cdot U_e$ has density proportional to $e^{-\lambda_e z}\sqrt{z(2-z)}$ on $[0,2]$. Integration on $[0,1/L_e]$ bounds its normalizer below by $c L_e^{-3/2}$. For $\lambda_e\ge1$ extend the numerator for the $k$th moment to the positive line after bounding $\sqrt{2-z}$ by $\sqrt2$. Thus $E(z^k\mid\mathcal F_C)\le C_k L_e^{-k}$ for $k=1,2$, also directly for $\lambda_e<1$. The axial variance is at most the second moment of $z$ and the sum of transverse variances at most twice its first. Use an orthonormal basis starting with $n_e$. By rotational symmetry the four centered coordinates are orthogonal, and between different links conditional independence gives orthogonality. Apply Bessel's inequality with their actual variances, then increase finite subsets to the color. Conditioning on all but one link separately and summing would be invalid here. For two independent fair signs their product has variance one but the sum of the two individual conditional variances is two.

Consequently the open sufficient test in §4 can start by seeking a uniform positive lower on $m\sum_e E W_e/\|h\|^2$ for the spatially constrained clipped predictions. This term can miss higher conditional degrees. If it fails, retain the full conditional product variances before discarding the redraw route.

**Controls.** For a local rare bit take $D$ to be its value one at fixed positive physical time. The binary row of stationary mass $p\to0$ and refresh persistence $e^{-g/m}$ gives the two prices $g,2g$ on fixed nonempty clipped predictions in the limit. Adjoin independently a bit of the same mass with persistence $e^{-1/m^2}$, invisible to the specified local system. Its union with the local rare event has positive normalized local overlap but a return tending to $(1+e^{-g\tau})/2$. Taking the hidden mass $Kp$ for arbitrarily large fixed $K$ makes this return arbitrarily close to one while retaining positive overlap in each family. Such a union violates the lower prediction requirement on its hidden-only part. For a separate failure of extra conditioning, let a hidden *auxiliary coordinate* in every row be an independent noisy copy of the local bit given that bit, with flip probability $p/m^2$. The row transition first updates the original bit and then samples the auxiliary one. This reversible positive operator is the compression through conditional expectation onto the original coordinate, the original transition and isometric inclusion. The forecast of the original bit at any fixed positive physical lag depends only on its present value. Redrawing the auxiliary coordinate alone makes no change. On redrawing the original alone with the copy fixed, even the mean square prediction error using the copy as the original bit is at most $p/m^2$ for the clipped mark. Thus both separate redraw prices vanish after scaling, despite the positive physical price at $g>0$ for an admissible fixed clipping. These controls test the row comparisons without Wilson spatial or Gibbs hypotheses. [Finite checks](match129.py) also test coarea and the extra conditioning.

**Reading.** [MA59](match59.md), [CR60 §2](critic60.md), [MA60](match60.md), [MC98](matching98.md), RS117 and [BR128](bridge128.md) use artificial chains, likelihood or multiple-time tests. Here domination by a local source works after arbitrarily many **physical** powers on a complete row. Main and open PR searches for Wilson rare shell, Wilson small set expansion, Reeh Schlieder ultraproduct and Yang–Mills reflection positivity stationarity yielded no matching result. For a comparison beyond this setting, James R. Lee, Shayan Oveis Gharan and Luca Trevisan, [§1.2 and §5.1(v), PDF pp. 9 and 31](https://arxiv.org/pdf/1111.1055#page=9), sweep a radial threshold on subsets of a finite weighted graph. Here the one threshold must simultaneously retain source mass and control microscopic spatial variation. No graph theorem is imported.

For a different spectral hypothesis compare Guy Cohen and Michael Lin, [Corollary 3.11 and Proposition 3.12(i), p. 8](https://arxiv.org/pdf/2206.08003#page=8). For one hyperbounded bi-stochastic Markov operator they obtain quasi-compactness on each $L^r$, $1<r<\infty$. With quasi-compactness at one such exponent they give exponential norm convergence on multiples of the period. No such mapping bound or rate uniform over the changing Wilson laws is used in (1).
