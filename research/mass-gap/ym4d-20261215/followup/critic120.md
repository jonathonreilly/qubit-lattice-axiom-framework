# CR120. Where the averaged Wilson lower fails

20 December 2026 UTC. Same-lineage working proofs. No independent verification, physical identification or empirical input. Use the four-dimensional isotropic pure Wilson SU(2) model, probability Haar, cost $\beta(1-\operatorname{ReTr} U_p/2)$, both magnetic halves, all time links and actual Perron normalization. On spatial side $s$, let $G_p$ be the log heat at period $p$ and $G_p^0$ its neutral version in [NZ119](neutral119.md). Then $0\le G_p-G_p^0\le\log 8$ by positivity of all eight twisted integrals and the character projection. All assertions here concern the actual transfer.

## 1. A high endpoint that fails for every reveal

Use dyadic inverse spacing $m$, $s=m^{12}$, $S=s/m$, $B\sim C m\log S$ on the even mesh with stride $2m$, any fixed $C>0$. At $\beta=C_1m^8$, $C_1>0$ fixed, the pressure comparison [IP103i (1)](interface103i.md) gives, for either ordinary or neutral log heat $G$,
$$
    G_B\sim\frac{\pi^2}{15}(s/B)^3,\qquad
    (G_{B-2m}-G_B)/G_B\sim6m/B .                                   \tag{1}
$$
This includes the high endpoint of [RC113](robust113.md) and [GM119](matching119.md). Take $b=m$ in [WW119](window119.md) or its [neutral version](sources119-slow.md), with each sum evaluated on its own prefix laws. With $H=G_{B-2m}-G_B$ we have $V\ge (G_B-8H)/2$, $m^2D/\beta\le64 H$. Consequently
$$
             \frac{m^2 D}{\beta V}=O(1/\log S) .                   \tag{2}
$$
This holds for **every** allowed coding, even one chosen separately at each cutoff. A defect in the round 119 lower with fixed coefficient must itself cost $\gtrsim (s/B)^3$ at the last mesh point. Likewise [PA120 (5)](pair120.md) gives $D_M/V=O(1/\log S)$ for any schedule there with $O(m^2)$ visits per link. An order-one loss without a comparable defect is impossible on this running. None of this puts the first crossing at that endpoint.

**Transferring the pressure.** For a rectangular torus double just one spatial period $r$ to $2r$, keeping cross section of size $A$ fixed. Let $g_j$ be the log heat in that axis. The pressure per vertex before doubling minus that after doubling is
$$
         (g_r-g_{2r}/2)/(rA)\in [0,C\log(2+\beta)/r].
$$
Indeed the normalization cancels, $0\le g_{2r}\le g_r\le g_2$, and $g_2\le CA\log(2+\beta)$ by the identity-cap bound in RC113 §1. The same proof applies to every rectangular cross section with all periods at least four, using the unnormalized kernel bound one and the product cap on both rows and crossing links. Sum the geometric series of errors by doubling each spatial axis successively. At fixed period $p$, coupling and side $s$, this compares the finite pressure to the spatial limit within $C\log(2+\beta)/s$, uniformly in $p$. Sending the time length to infinity also gives the corresponding estimate on the Perron pressures. Equivalently use $g_p/(pA)\le C\log(2+\beta)/p$ to exchange the two pressure limits at fixed coupling. This improves the elementary seam price in [PF115 §5](prefix115.md).

Write $I$ for normalized integration on $[0,\pi]^3$, $\omega=2\operatorname{asinh}\sqrt{\sum_i\sin^2(k_i/2)}$, $J=\log(2+\beta)$. Apply IP103i at fixed coupling and period before inserting the sequence. For either log heat,
$$
 G_p/s^3=6I[-\log(1-e^{-p\omega})]
     +O(p\beta^{-6/11}J^2+\beta^{-5/11}J+pJ/s+s^{-3}).
$$
At $p=B,B-2m$ each error is $o(m/B^4)$, also for $\beta\asymp m^a$ with any fixed $a>22/3$. The integral with its factor six is asymptotic to $\pi^2/(15p^3)$ by scaling $k\mapsto k/p$ and $\omega(k)\ge c|k|$. The negative derivative is $6I[\omega/(e^{p\omega}-1)]\sim\pi^2/(5p^4)$ by the same domination. The radial integrals follow by summing the exponential series. Integrate this derivative over $[B-2m,B]$ to obtain (1). This part depends on the stated pressure estimate. The following lower uses no pressure expansion.

## 2. A longer range for the heat and its drop

For large dyadic $n$, fixed sufficiently large absolute $A_0,H_0$, assume
$$
 \beta\ge A_0 n^6\log^2(2n),\qquad s\ge H_0 n\log(2\beta),
 \qquad p\ge H_0 n,\quad p,s\ \text{even}.
$$
Then
$$
 \boxed{\quad G_p\ge c(s/n)^3 e^{-C p/n},\qquad
       G_p-G_{p+2}\ge \frac{c}{p}(s/n)^3 e^{-C p/n}.\quad}          \tag{3}
$$
For $G^0$ each right side may be reduced by $\log 8$. This sharpens [LC66 (2)](local66.md) on these sides. The required patch radius is now a fixed multiple of $n$ instead of $n^{1+\sigma}$. The key is to estimate the mean absolute annular error by the counting second norm of its coefficient list.

In particular at $B$ of §1 choose the largest dyadic $n\le B/H_0$. For any polynomially bounded $\beta\ge C_2 B^6\log^2(2B)$, $C_2$ sufficiently large, both log heats are $\gtrsim(s/B)^3$ and both two-step drops are $\gtrsim s^3/B^4$. This includes $m^{25/4}$ in [RL111](refine111.md). On such a running the round 119 early test with exponent $\delta<1$ fails. So does the averaged lower over the entire mesh with its allowed discounted defect at sufficiently large $C$ depending on the proposed lower constant. Indeed the initial discounted term is then $o(1)$ and the defect bound is $S^{\delta+o(1)}$. A conclusion conditional on the first crossing still requires estimating that particular coupling.

There is a stronger restriction if one is willing to use the whole period in the exponential. Write $C_*$ for the coefficient in $B/m\sim C_*\log S$ and $C_3$ for the exponent constant in (3). For every $\delta<3$ choose a fixed dyadic $K$ with $3-C_3 C_*/K>\delta$. Use $n=Km$ at $p=B$. Thus on polynomially bounded couplings even
$$
 \beta\ge A_0 (Km)^6\log^2(2Km)
$$
on a subsequence contradicts $G_B^0\le S^{\delta+o(1)}$ there. In fact $(s/n)^3=(S/K)^3$ and the exponential is $S^{-C_3 C_*/K+o(1)}$. The constants depend on the target period and exponent. Compare LC66 §4 for a separate obstruction in volume-first packet Grams. This restriction on the heat test alone is not a bound on the coupling chosen by a motion crossing.

### 2.1. Estimating the annular remainder

Use [W10.2–8](ward10.md) and the rectangular and reflected versions in LC66 §1. Set $\lambda=\sqrt\beta$. Use its two spatial 12-face packets of scale $n$ with smooth even time bump, $k=3$ differences in direction 3, cell side $4n$ and centers separated by $8n$ in time. The coefficients are $n^{k-2}\nabla_3^k\varphi((x-\mathrm{center})/n)$ times a unit color. Use a single packet or both with arbitrary colors. Let $f$ denote the resulting two-form, $F$ the field of scaled imaginary plaquettes transported on the common grid of LC66 and $X=\langle f,F\rangle$. Set the radius $R=Dn$ with $D$ a large **fixed** power of two. Require all periods in this experiment to exceed $200R$. The selected spatial axis for a shift will always have length $s$.

As in W10, cut the potentials $d^*\Delta^{-1} f,d\Delta^{-1} f$ at radii $R,2R$, giving $h,l$. With $e=f-dh-d^*l$,
$$
     \|e\|_1\le C n^2 D^{-k},\qquad \|e\|_2\le C D^{-k-2}.
$$
Indeed the commutators on $O(R^4)$ cells have size $C n^{k+2}R^{-4-k}$ by the first difference of the cutoff and the differentiated Green bound. Use the following estimate at each fixed grid for any deterministic real color list $a$ on these faces:
$$
       E|\langle a,F\rangle|\le C\|a\|_2+C(R/\lambda)\|a\|_1         \tag{4}
$$
when $R^3/\lambda$ and $R\log(2\beta)/s$ are at most one. Constants are absolute for the specified grids. In particular $E|\langle e,F\rangle|\le C D^{-k-2}+C D^{1-k} n^3/\lambda$.

Here is the justification for (4), including the change in range from [PF115 §2](prefix115.md). Separate the six orientations and three colors, and normalize a nonzero scalar list to second norm one. Each face has a spatial direction. Use it as the transfer axis, either orientation sign being allowed. From the common root first travel on that axis to the lower layer of the face, then by a simple coordinate path in the layer to its base. Replacing the grid path by this one costs $C R/\lambda$ in second norm of its holonomy by the rectangle sorting in W10.6–7. The sum of square roots of segment lengths on both paths is $O(\sqrt R)$, including the reflected connector. Cauchy against the scaled face second moment from [H17.3](heat17.md) gives the second term in (4). All paths may be drawn from the same lower grid corner.

In temporal gauge on this axis in the patch, the new reading is exactly the shifted chord sum $S_*$ of PF115 §2, up to orientation. At tilt $t=\pm1$ its proof gives
$$
       \log E e^{tS_*}\le 1/2+C R^3/\lambda+C R\log(2\beta)/s .
$$
To check the hypotheses directly, the path within each layer has length $O(R)$ and the sum of absolute coefficients per sheet is $O(R^{3/2})$. Thus the largest load in the two-end shift is $O(R^{3/2}/\lambda)$, below $1/24$ for large $n$. The sum of the loads on all active sheets is $O(R^3/\lambda)$ by Cauchy over $O(R^4)$ faces. The action moment [LR114i (2)](likelihood114i.md) on these ordinary rectangles follows by its trace Hölder proof and the rectangular partition ratio of H17.1, or the finite count in PF115 §2. Repeating an individual sheet by Schatten Hölder at exponent $s$ charges its loads once after taking the $s$th root. On each of the $O(R)$ active sheets, keeping one unaveraged vertex at the seam costs at most $C\beta^{3/2}$ by the six-staple cap before taking the $s$th root. This uses only the shift estimate of PF115, without its subsequent patch comparison or its shorter choice of radius. The long spatial direction pays for the seam even if the time period is only of order $R$. Both signs of the tilt now bound $E|S_*|$ by an absolute constant. Rescale and sum the finitely many lists to prove (4).

Write $F_n$ for the real packet mark $\operatorname{sinc}$ of the length of the vector sum, with its actual local dyadic paths. In LC66 (5) the error can now be replaced by
$$
          C\big[n^3\log(2R)/\lambda+ D^{-k-2}\big].               \tag{5}
$$
Indeed the discarded term in the characteristic equation is bounded by $E|\langle e,F\rangle|$ even with an exterior multiplier of modulus at most one. The two differentiated potentials have size $O(1/n)$ inside radius $20n$, $O(n^{k+2}r^{-3-k})$ on larger shells of radius $r$. The cube and action errors cost $C n^3\log(2R)/\lambda$ on summing W10.7 over shells with these weights. The packet derivative costs $C Rn/\lambda$ since every path has length $O(R)$, absorbed when $n\ge D$. The exterior multiplier is never differentiated. This leaves the same variance and covariance in the characteristic equation, since the cutoff equals one on both supports. Integrating that equation and then averaging the two independent colors on the same field gives (5), with the reflected paths and fixed local cells of LC66. Choose $D$ large first, then $A_0,H_0$ and $n$ large. The error is as small as any prescribed fixed tolerance. In particular it bounds the first absolute moment of the discrepancy of each exterior conditional mean from $\mu_n=e^{-v_n/2}$, where $v_n$ is the scalar projected variance. The facing reflected pair at center separation $8n$ has expectation exceeding $\mu_n^2$ by a fixed positive constant by LC66 (6).

### 2.2. Keeping the predictor subtraction

Use the construction of [LC66 §3](local66.md) with $r=100R$, $w=r+4n$, $b=p+2w$, time circumference $2b$ and $N\gtrsim(s/R)^3$ spatial copies separated by $100R$. Choose $H_0$ so $p\ge20w$. Form the odd differences $O_i=\tau_r F_i-\theta\tau_r F_i$ and subtract $P_i=E[O_i\mid X_0,O_{<i}]$, keeping odd versions, to give $L_i$. All the conditioning lies in the exterior of each individual packet, so $E P_i^2$ is arbitrarily small by (5) and boundedness. These predictions are subtracted before changing the time separation.

For $c(t)=-N^{-1}\sum E L_i\tau_t L_i$ the skew insertion is antisymmetric by reversal of the whole marked slab. Thus $c(t)$ on $[2w,2b-2w]$ is a sum of nonnegative multiples of $r_a^{t-2w}r_j^{2b-2w-t}$ in the normalized transfer eigenvalues. It is log convex and $c(2w)\le4$. At $t=2w+4n$ the facing packets have centers $8n$ apart and the three other pairings use exterior separation. By (5) and Cauchy for both predictor replacements $c(2w+4n)\ge c_*>0$. Hence $c(b)\ge c e^{-C p/n}$.

The complete slabs $A,D'$ of radius $w$ at $0,b$ obey
$$
          c N c(b)^2\le I(A;D'\mid X_0)\le 2(G_p-G_{2b}).
$$
For the first inequality use conditional Pinsker successively on the bounded $O_i$ and pair the change in prediction with $\tau_b L_i$, as in [HD66 (3)](drop66.md). For the second inequality majorize the two unmarked crossings by geometric means of their kernel diagonals. The resulting product weights on each complete slab integrate to at most $e^{G_p}$ by contraction across its width. Subtract the antipodal information at least $G_{2b}$ as in HD66 (2). This proves the heat lower. The first two-step drop is at least the average drop over $(2b-p)/2=O(p)$ two-step intervals by convexity, proving (3).

**Scope.** The positive heat lower uses a Wilson measurement with bounded magnitude. It cannot be removed by dropping charged leaders. Neither (1) nor (3) estimates the heat on a logarithmic coupling sequence. The post-wait contraction of [NZ119 §5](neutral119.md) still requires its early and late estimates at the actual calibration, with stationary volume limits before common refinement and arbitrary waits after refinement. No contradiction to that conditional result follows.

[Python 3 controls](critic120.py) check the doubling identity, a skew insertion and the exponent margins. Main searches for Wilson slope and Wilson pressure Ward found no matches. The open PR search returned unrelated #10131 and #10172 on the first query. No priority or independent standing is claimed.
