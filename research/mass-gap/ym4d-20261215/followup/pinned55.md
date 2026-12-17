# PB55. From four arcs on one Wilson cube to every invariant Gibbs law

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lead55 with the sharp polynomial comparison and a ring refinement by heatcrit55 and the endpoint gauge improvement by pincrit55, building on outside55 and period55. Same-family working proof. No independent or formal verification. [Prior work](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round55.md).

## 1. A single finite-side hypothesis

Use the isotropic four-dimensional pure Wilson SU(2) action, probability Haar, half trace. At fixed $0<\beta<\infty$ take one stride $j\ge1$, $m\ge7$ integers,
$$
           M=2mj\ge1024,\qquad n=2M,\qquad N=3n^3 .
$$
On the ordinary periodic spatial side $n$ use the four-arc angle $c(b,d)$ of [OF55 §1](outside55.md) with arc $T^j$ and **all** endpoints. Choose one of two sufficient inputs:

1. $c(b,d)\le r<1/\sqrt2$ for every pair. Put $\kappa=1-\sqrt2 r$.
2. Choose $1/4<q<1/2$. For every $b,u,v$, with $d$ drawn from the two-arc bridge from $u$ to $v$, require
$$
                E_{u,v}\frac{1}{q+3/4-c(b,d)^2}\le4/3.             \tag{1}
$$
Put $\kappa=1-\max(2\theta q,1/\theta)$ for any $1<\theta<\min(10/9,1/(2q))$. The coefficient differs from the ring because two boundary rows will be fixed.

For $0<\kappa<1$ let $h=\operatorname{arcosh}((1-\kappa)^{-1})$. Then with the actual Perron normalization on all invariant states,
$$
 \boxed{\quad \operatorname{Tr}(T_n/\|T_n\|)^M-1\le s_0,\quad
 s_0=\exp\!\left(\frac{(\pi^2/3-1/2)\beta N}
                         {2\cosh((2m-2)h)}\right)-1 .\quad}        \tag{2}
$$
At $\kappa=1$ take the limiting upper zero by using every smaller margin. In particular **one box** with $s_0\le1/44$ gives, subject to [HD54](hard54.md) and [PE55](period55.md), a unique translation-invariant Gibbs law at this coupling and on its full reflected vacuum complement the lattice rate
$$
                         d=\frac{-\log s_0-3.775}{2mj}.             \tag{3}
$$
Use any positive seed upper up to $1/44$ in the zero case. This assertion concerns translation-invariant DLR probabilities. It does not classify all nonstationary boundary states.

Each fixed bridge uses only $4j$ time steps. The average (1) uses the extra neighboring row as described in OF55. It may use the finite uniform truncation of OF55 §4 to upper-bound $c^2$. No full transfer trace, unknown Perron vector, preferred few states or spatial momentum restriction is in the angle hypothesis. The direct proof in OF55 gives such examples for $0<\beta<1/9$ by taking sufficiently large $m$. The crucial estimate at diverging $\beta$ remains open.

## 2. Pinned endpoints without a boundary-angle assumption

Fix the rows $X_0,X_{2m}$ and use the probability on the $l=2m-1$ free rows proportional to the product of the $2m$ raw arcs. In its Hilbert space let $h_i=I-E_i$ subtract expectation over row $i$ given all others, $H=\sum_{i=1}^l h_i$. Use $A_e,A_o$ for the sums of $\|h_i\psi\|^2$ over even and odd interior indices, $B_e,B_o$ for the corresponding sums of $\|h_i h_{i+2}\psi\|^2$ over pairs of free rows. Write
$$
             C_e=\sum_{i\ {\rm even}}E[c(X_{i-2},X_{i+2})^2|h_i\psi|^2].
$$
Unlike a ring, one has no three-row angle centered at the two extreme free rows. Sum the local bound of OF55 §2 only at **even** centers with coefficient two. Every neighboring pair occurs once before doubling and every such center has both neighbors. The positive distance-two terms give $2(B_e+B_o)$. At the even centers the charges are $B_o/2$ and twice a Cauchy term with
$\sum_{i\ {\rm even}}\|(h_{i-1}+h_{i+1})\psi\|^2\le 2(A_o+B_o)$. Thus
$$
 \|H\psi\|^2\ge A_e+A_o+2B_e+\tfrac32 B_o
                           -2\sqrt{2 C_e(A_o+B_o)}.                  \tag{4}
$$
In the uniform case $C_e\le r^2 A_e$ gives $H^2\ge\kappa H$ by $2\sqrt{a b}\le a+b$.

For (1) use the same weighted Cauchy as in OF55 at a neighboring free even row. Condition on all other rows. Either direction works when that row is free, by time reversal of the bridge. For $i=2t$, $1\le t\le m-1$, weight the right choice by $(m-1-t)/(m-2)$ and left by $(t-1)/(m-2)$. Each even pair is charged $(3/4)(m-1)/(m-2)\le9/10$. Consequently $C_e\le q A_e+0.9 B_e$. Use
$$
  2\sqrt{2C_e(A_o+B_o)}\le 2\theta C_e+(A_o+B_o)/\theta .
$$
This gives the advertised $\kappa$. Strictly positive bounded densities at this fixed cutoff imply that only constants lie in the kernel by equivalence to product measure. Thus the variance inequality with constant $1/\kappa$ holds on **every** pinned bridge of this length.

## 3. Exponential end correlation with the full rate

For any real centered unit $f(X_1)$ put $f_i=E[f(X_1)\mid X_i]$ and $v_i=E f_i^2$. The Markov property gives $\langle f_i,f_j\rangle=v_j$ for $i\le j$. Let $v_{l+1}=0$ and $d_i=v_i-v_{i+1}$. These are squared norms of mutually orthogonal differences $f_i-f_{i+1}$ with $f_{l+1}=0$. If $v_l=0$ there is nothing to prove. Otherwise every $d_i>0$ since equality between readings of neighboring rows forces constancy by strict positivity.

For any real $t_i$ and $t_0=0$ apply the variance inequality to $\sum_i(t_i-t_{i-1}) f_i$. Predict $f_1$ by $f_2$ and $f_i$, $i\ge2$, by an optimal convex combination of $f_{i-1}$ and $f_{i+1}$, permitting zero at the last boundary. The error of the latter has squared norm the harmonic parallel sum of $d_{i-1}$ and $d_i$ by the orthogonality. Thus
$$
 \kappa\sum_i d_i t_i^2\le d_1t_1^2+
            \sum_{i=2}^l\frac{d_{i-1}d_i}{d_{i-1}+d_i}(t_i-t_{i-1})^2 .
$$
In coordinates $\sqrt{d_i}t_i$ the right form has matrix $J=LL^\top$ whose columns in $L$ are $e_1$ and
$(\sqrt{d_{i-1}}e_i-\sqrt{d_i}e_{i-1})/\sqrt{d_{i-1}+d_i}$. The matrix $L^\top L$ is tridiagonal with diagonal one. Alternating signs conjugate it to $2I-L^\top L$, so $\kappa I\preceq J\preceq(2-\kappa)I$. For $y_i=\sqrt{d_i}$ we have $Jy=\sqrt{d_1} e_1$ and $\|y\|=1$. For the Chebyshev polynomial
$$
 p(x)=T_{l-1}((1-x)/(1-\kappa))/T_{l-1}(1/(1-\kappa))
$$
we have $p(0)=1$. Tridiagonality gives $(p(J)y)_l=y_l$, since even $J^{l-1}y$ cannot reach the last site. On the spectral interval $|p|\le1/\cosh((l-1)h)$ by $T_k(\cos t)=\cos(kt)$ and its hyperbolic version. It follows that
$$
       \|E[f(X_1)\mid X_l]\|\le\operatorname{sech}((l-1)h).          \tag{5}
$$
This is a maximal correlation bound, uniform in the pinned rows, without division by the likelihood of their values. An alternative losing rate is to take a sum of $k$ consecutive $f_i$ starting at $r$, predicting each by its right neighbor. Then $\kappa k^2 v_{r+k}\le v_r-v_{r+k}$. The weighted argument avoids this loss.

## 4. Wilson endpoint derivatives and the trace

Write $K=T_n^M$ for the symmetric raw kernel. Move its two endpoints independently along componentwise shortest unit-quaternion geodesics parametrized by $s,t\in[0,1]$. Speeds per link are at most $\pi$. Divide out the spatial half weights at the two endpoints and denote the remaining integral by $Z(s,t)$. Differentiation is justified on the finite compact integration domain. In the full Wilson path measure with both endpoints fixed, the first derivative of $\log Z$ in $s$ is the mean of a score $A$, the derivative of the exponent of the first temporal crossing. One term per spatial link has the form $\beta$ times the real part of the moving quaternion multiplied by fixed unit quaternions, with inversion allowed. Thus
$$
             |A|\le\pi\beta N,\qquad |\partial_s A|\le\pi^2\beta N .
$$
This uses the temporal links as integration variables. With $B$ the analogous last score, $\partial_s\partial_t\log Z=\operatorname{Cov}(A,B)$. Conditional on the stride rows, the two score variables lie in separate arcs and the arc interiors are independent. Their predictions depend only on the first and last free stride rows respectively. By (5) the absolute covariance is at most
$\operatorname{sech}((2m-2)h)\sqrt{\operatorname{Var} A\operatorname{Var} B}$.

Pointwise score bounds would cost $(\pi\beta N)^2$. Instead use
$\partial_s^2\log Z=\operatorname{Var}A+E\partial_s A$ to get
$$
             \int_0^1\operatorname{Var}A\,ds\le(\pi^2+2\pi)\beta N
$$
for every $t$, and likewise for $B$ at fixed $s$. A gauge average improves this bound. For any endpoint rectangle choose independent Haar vertex gauges for the terminal row of **each** path, keeping the initial rows fixed. The rectangle increment is unchanged by separate endpoint gauge invariance after temporal-link integration. At $s=0$ the gradient of $\log Z$ with respect to that row is fixed conditional on the opposite path. Every individual link in the target row is Haar, so its initial shortest-geodesic tangent has mean zero. At $s=1$ pull the path back by the inverse gauge. The terminal row is now fixed and the starting links individually Haar, so the terminal tangent also has mean zero. The cut locus has zero probability. No independence between different links in a row is used. The same facts hold at the other endpoint.

Consequently the integrated first derivative difference in the variance identity averages to zero. Each link of speed $\theta$ costs at most $\beta\theta^2$ in the second derivative of the exponent. Thus the average of each integrated variance on the path square is at most $c_G\beta N$ with
$$
                  c_G=\frac2\pi\int_0^\pi \theta^2\sin^2\theta\,d\theta
                      =\frac{\pi^2}{3}-\frac12 .
$$
Integrate the mixed derivative on the square and use Cauchy in paths and parameters. Since the divided-out terms cancel, any rectangle of endpoint values of $\log K$ has alternating sum of absolute value at most
$\Delta=c_G\beta N\operatorname{sech}((2m-2)h)$. In particular
$$
              K(x,y)\ge e^{-\Delta/2}\sqrt{K(x,x)K(y,y)} .
$$
Use $\sqrt{K(x,x)}$ as a Rayleigh test. Its squared norm is $\operatorname{Tr} K$ by splitting the period in half, and the Rayleigh quotient is at least $e^{-\Delta/2}\operatorname{Tr}K$. The diagonal is gauge invariant. This proves (2) with the true normalization even if many excited modes have very small overlap with any fixed packet.

## 5. Passing to the volume-first law and refinement

Assume the seed upper in §1. Apply [HD54 §§1–3](hard54.md) at **fixed** $\beta$. All ordinary stationary cubes of side $s\ge2M$ have rate at least $d$ from (3), and for even $s$ the proof gives $\operatorname{Tr}R_s^{s/2}-1\le e^{-sd/2-3.775}$. By [PE55 (1)–(2)](period55.md), $d_s=\log\lambda_s-s^3 p\le14 e^{-sd/2-3.775}/s$. For any translation-invariant Wilson Gibbs state use its auxiliary extension and vector $l_s\ge0$. Then
$$
 \|l_s-\langle l_s,1\rangle 1\|^2\le
           \frac{1-e^{-d_s}}{1-e^{-d}} .
$$
Indeed the one-step stationary pairing of $l_s$ is at least $e^{-d_s}$ and the excited operator norm is at most $e^{-d}$. On the full inner record of $t$ steps the total variation distance to the ordinary stationary cube is at most
$$
             \sqrt{td_s/2}+\sqrt{(1-e^{-d_s})/(1-e^{-d})}.          \tag{6}
$$
Use Pinsker on the initial-row tilt of PE55, then Cauchy on $\tfrac12\int |l_s^2-1|\,d\pi$. For each fixed local record the bound vanishes at fixed cutoff as $s\to\infty$. Thus all translation-invariant Gibbs laws coincide, and all fixed translated and reflected Grams equal the stationary limits. In particular on the full gauge-invariant reflected space every centered norm contracts by $e^{-dk}$ or better under $k$ further time steps, including after arbitrary waits, by passing the finite stationary squared inequalities on bounded local words. The invariant space there consists only of constants.

For a cutoff sequence $a\downarrow0$, take $j=j(a)$ with $aj\le D<\infty$. Keep a common $\kappa>0$. For instance let $m/\log(2+\beta j)\to\infty$. At each coupling **only the one side** $n=4mj$ need pass the test. Then $\log(1+\beta N)=o(m)$, so $\log s_0\le-2mh+o(m)$ and $\liminf d/a\ge h/D$. A sufficiently large fixed multiple of the logarithm also suffices for a smaller positive rate when $\beta j\to\infty$, by the explicit (2)–(3). The possibly long seed time $aM$ does not divide a fixed gain here. The exponent of the seed bound grows in proportion to $M/j$.

On a common matched algebra with convergence of means and all fixed positive-time reflected Grams, strong continuity and totality, take the volume limit above at each cutoff, then pass fixed physical waits and increments. Density and continuity give the contraction $e^{-h\tau/D}$ at every $\tau>0$ on the entire vacuum complement and exclude additional invariant vectors. This requires the four-arc estimate along the **same** sequence. Matching a nontrivial Yang–Mills field at physical running is a separate open input.

### An adverse bound on the actual Wilson angle

Let $c_{\max}$ be the supremum at the specified $j,n$. Suppose in any translation-invariant Wilson law at this coupling the filtered packet of [MC35 §4 (9)](matching35.md) at lattice size $r_0$ has squared norm at least $0<q_0<1$. Use its $2r_0$ initial buffer and unit unfiltered bound. Set
$$
 B_*=\max\{\log44,\ 3.775+ M\log(1/q_0)/(4r_0)\},\qquad
 D_*=\frac{\log(1+2c_G\beta N)+B_*}{2m-2}.
$$
Then
$$
                    \boxed{\quad 2c_{\max}^2\ge\operatorname{sech}^2 D_* .\quad} \tag{7}
$$
Indeed the case $c_{\max}\ge1/\sqrt2$ is immediate. Otherwise use $h$ from the first test. If $s_0\le1/44$, (3) and the preceding volume comparison give $q_0\le e^{-4r_0d}$ since all spatial filters and the positive-transfer time difference are contractions and kill the vacuum. Hence $s_0\ge e^{-B_*}$, also true if the seed fails. At $s_0=0$ arbitrarily large $d$ would contradict the same positive signal. Now $\log(1+e^{-B_*})\ge e^{-B_*}/2$ in (2) implies $e^{(2m-2)h}\le 2c_G\beta N e^{B_*}$, proving (7).

Under the local comparison of [MA53 §3](match53.md), take $r_0$ a sufficiently small fixed multiple of $\beta^{1/4}/\log(2+\beta)$ rounded down dyadically. Existence of a fixed lower $q_0$ follows by taking that multiple small, or by the earlier first-failure bound applied to this particular dyadic. The improved comparison in [EN55](entropy55.md) would allow $\beta^{1/4}/\sqrt{\log(2+\beta)}$ under its additional estimates. One may use the actual passing packet at the selected crossing instead. If $m/\log(2+\beta j)\to\infty$ and $j=o(r_0)$, a constant margin in either test is impossible, by (7) for the uniform case and (3) for the averaged case. More quantitatively, the shortfall of $2c_{\max}^2$ below one is at most $D_*^2$ by $\tanh D_*\le D_*$. This obstruction is on Wilson dynamics with the indicated local inputs, independent of a physical matching hypothesis. It leaves open strides comparable to the nontrivial physical scale.

## 6. Falsification and a ring refinement

* For binary symmetric stride eigenvalue $x=e^{-g}$, OF55 gives $\kappa=1-2x/(1+x^2)$, $h=g$. For the pinned binary chain the exact end correlation is $x^{l-1}(1-x^2)/(1-x^{2l})$, by conditioning the two-state powers between the fixed endpoints, so the exponential rate agrees. A free Gaussian Markov oscillator has the same bridge angle by regression (the centered Gaussian conditional operator has eigenvalues the powers of the linear correlation by the exponential generating function of Hermite polynomials). Thus a massless gas with smallest positive physical frequency tending to zero cannot have the fixed margin at bounded physical stride, even with its zero oscillator removed. A hidden independent collapsing bit has the same effect. A tensor product of independent gapped bits leaves the angle unchanged and multiplies the full traces. Hence the size dependence in converting to the trace is real. Products growing faster than the score budget of §4 cannot be inserted into (2) without changing the prefactor.
* Separately the **ring** version of OF55 (2) permits $13/10$ instead of $5/4$ and reciprocal threshold $10/13$. In the notation of its §2 put $Y=(D+V)\psi$, $t=\|z\|$, $e=z/t$ for $t>0$, $r=\Re\langle e,V\psi\rangle$. Then $D(s-z)$ is orthogonal to $e$ and of norm at most $c\|s-z\|$. Completing a square on the orthogonal part of $Y$ gives
$$
 \Re\langle s,Y\rangle+c^2\|s\|^2+\tfrac14\|Y\|^2
 \ge (1+c^2)t^2+tr+(t+r)^2/4
 \ge -r^2/5 .
$$
The left side is nonnegative if $t=0$. Sum and use $|r|\le\|V\psi\|$ and the OF55 distance-two terms. This gives $H^2\ge A/2-C+(13/10)B$ in form notation with the letters of that proof. The larger allowance is strictly useful. For the matrix with rows $(18497,5000,7000),(5000,72000,78000),(7000,78000,178000)$ the original test fails even at $q=1/2$ while the new one passes at $q=49999/100000$, by rational root bracketing in [the diagnostic](pinned55.py). It is **not** the pinned estimate (1).
* [OF55 §5](outside55.md) records the four-site work of Tyler B. Hughes and related sources. Here the open ends force a different sum of angles. Neither finite-dimensional spin estimates nor an arithmetic theorem enter. [Checks](pinned55.py) · [output](PINNED55.txt). The seven-free-row binary check is of §§2–3 in the uniform case, valid even at $m=4$ since it never uses the averaged charge. The tests include planted failures of the endpoint and fresh-replica tests. They do not certify a Wilson estimate at diverging coupling. Next bound the conditional return of the refreshed midpoint **with both exterior rows fixed**, or its reciprocal average (1), on a single suitable cube. The ordinary unconditioned mean can pass in OF55 even with a collapsing level.
