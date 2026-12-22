# TP153i. Time prediction for a contractible Wilson loop with averaged links

22 December 2026 UTC. OpenAI Codex, working argument. The section rotation in [PF106 §1](period106.md) and the taper in [ED152i §2](shift152i.md) motivate this calculation. The same-family reader smear proposed the polar sections and their simultaneous rotation. Here the variation runs to two distant rows with unequal ramps. No blocking or continuum input. Independent verification open.

## 1. Observable and claim

On the ordinary periodic spatial cube of side $s$ use the infinite-time stationary Wilson law. The gauge group is SU(2), Haar is probability, the action is $\beta\sum_p(1-\operatorname{Re}U_p)$ on positive faces, and real quaternion part means half trace. A spatial row is $X_t$. The symmetric row transfer includes the two spatial half weights, temporal link integration and gauge projection. Write $P$ for its Markov transform by its positive unit Perron function and true Perron value. The compact strictly positive kernel gives a simple top at these finite sizes. Positivity as an operator follows from the product of $\exp(\beta x\cdot y)$ kernels in temporal gauge and the commuting gauge projection before sandwiching by spatial weights. The path law is also the limit of periodic time circles by the spectral expansion. In particular the finite conditional link specifications below are the Wilson ones, since the end weights of a finite interval are fixed when its outer rows are given.

Take a dyadic transverse width $w$, $K=w^2$, longitudinal length $J$ and
$$
       s\ge 4(J+4w),\qquad r=\frac{J}{\beta K},\qquad
       w\longrightarrow\infty,\quad
       \frac{w^3\log(2w)}{\beta}\longrightarrow0,\quad
       r\longrightarrow0,\quad r\sqrt w\longrightarrow\infty .       \tag{1}
$$
All estimates are uniform along such sequences. For example take $w$ the dyadic floor of $\beta^{3/10}$ and $J=\lfloor\beta^{31/20}\rfloor$. In particular $J/(\beta\log J)$ diverges for this example.

Use spatial coordinates $(i,y,z)$. At each plane $0\le i\le J$ take two transverse squares with sites $(-u,v)$ and $(w+u,v)$ respectively for $0\le u,v<w$. Their anchors are the points with $u=v=0$. In each square take a fixed monotone path from its anchor to each site $z'$ of the square, translated with the plane. Use [LM152i §3](motion152i.md)'s dyadic rule with destination $a=(u,v)$. Visit $\lfloor 2^j a/w\rfloor$ componentwise for $0\le j\le\log_2 w$, joining successive points in coordinate order in $(u,v)$. Write $V_{i,z'}$ for its transport. Suppress the square label. For the positive longitudinal link $U_{i,z'}$ on the row, set
$$
 X_{i,z'}^{\rm link}=V_{i,z'} U_{i,z'}\overline V_{i+1,z'},\qquad
 M_i=K^{-1}\sum_{z'}X_{i,z'}^{\rm link},\qquad H_i=M_i/|M_i| .       \tag{2}
$$
Use the anchor link at zero, a null event by conditioning on one link. Multiply the $J$ factors from the first square in increasing order, cross the straight $w$ links to the second anchor, return by the inverse of its ordered product, and close along the other straight connector. Call the result $W$. All formulas are for the same row. $W$ transforms by conjugation at the first anchor. The loop lies in an embedded box, so its characters are gauge invariant and neutral under all three flat center flips.

For integer $\ell\ge1$ let $\pi_\ell$ be the degree-$\ell$ symmetric power of the fundamental representation, $d=\ell+1$, $\chi_\ell=\operatorname{Tr}\pi_\ell$ and $\lambda=\ell(\ell+2)$. Use the unit round metric on unit quaternions. For **each fixed** $\ell$ set $f=\chi_\ell(W)$. We will show
$$
 W\ \Rightarrow\ {\rm Haar},\qquad
 \limsup\|P^{\lceil T/r\rceil} f\|_2\le d e^{-\lambda T}
                                      \quad(0<T<\infty).             \tag{3}
$$
The first convergence is at one time. For the second, a conditional independence assertion at a single row would miss the factor of order $1/r$ in the lag. The matching one-step estimate in [TM153i](motion153i.md) removes the prefactor in the limiting return and locates its spectral mass.

## 2. Angular score including the two time costs

Take $q=\lceil T/r\rceil$, $p=\lceil D/r\rceil$ for arbitrary fixed $D,T>0$, and condition on everything except the $2JK$ longitudinal links per row inside the two tubes at times $-p<t<q$. Denote the conditioning by $\mathcal E$. In particular it includes $X_q$, $X_{-p}$, every time link and all transverse links. Fix temporal gauge on this finite interval, including its endpoints, by the given time links, taking gauge identity at zero. This only changes variables by prescribed Haar isometries. The conditional law factors over the $2J$ sections, each containing $K$ columns in time. Indeed a face containing two longitudinal links uses the same longitudinal coordinate, and the two transverse squares are separated. Links **within** a section are allowed to interact.

In one section rotate every longitudinal link at time $t$ on the left by
$$
      \exp(\theta \rho_t A_{z'}),\qquad
      A_{z'}=\operatorname{Ad}_{V_{i,z'}(0)^{-1}} A ,
$$
for a unit imaginary quaternion $A$ and the piecewise linear profile with values $0,1,0$ at $-p,0,q$. These axes are fixed given the exterior. This is Haar preserving and changes $H_i$ at zero by exactly $\exp(\theta A)H_i$. For the score vector $S$ (derivatives of the log density in the three anchor generators), the conditional mean is zero. Twice differentiating the integral gives
$$
 E[(A\cdot S)^2\mid\mathcal E]
   = E[\partial_\theta^2 {\cal S}(0)\mid\mathcal E]
   \le \beta K(1/p+1/q)+R_i(\mathcal E),                             \tag{4}
$$
where $\mathcal S$ is the action. The same nonnegative error works for every unit $A$ and
$$
        E R_i\le C\beta K(p+q)
                  \left(\frac1w+\frac{(w+p+q)^2}{\beta}\right).     \tag{5}
$$

Indeed on the temporal faces the axes coincide in temporal gauge. The second derivative costs at most $\beta(\rho_t-\rho_{t+1})^2$ for each column and step, giving the first term with coefficient one. At most $Cw$ boundary spatial faces per time have just one moving link, costing at most $\beta$ each. On an internal spatial face bring the two multipliers to the same base by the transverse bond at the source plane at time $t$. Write $a,b$ for the two transported velocities including the profile and $U$ for the old face. Up to orientations the new scalar is $\operatorname{Re}(\exp(-\theta b)\exp(\theta a)U)$. Its second derivative has modulus at most $|a-b|^2+2|a-b||1-U|$, by quaternion multiplication and $|b|\le1$.

Uniformly over $A$, the discrepancy is bounded by a constant times the chord to identity of the circuit formed by the two anchor paths at zero, the time rails, and this transverse edge. Replacing the last edge by its time-zero copy costs a sum of at most $|t|$ temporal face chords. At zero a loop of the two paths need not have area $O(w)$. The following bound suffices. In place of an area estimate by its full number of faces, compare each path to a coordinate path using at most $Cw$ in **sum of square roots of rectangle areas**. At dyadic stage $j$ append the two new runs to the already sorted prefix and interchange the intermediate runs, costing one rectangle of sides at most $2^j$. The square roots sum to $O(w)$. The sorted neighbors with the last edge need at most one further such rectangle.

For this argument an elementary weaker rectangle bound than [LM (5)](motion152i.md) suffices. For sides $b,l\le 2w$, (LM (3)–(4)) on the straight path, with the other direction used as time, gives $E|1-U_{\rm rect}|^2\le C l b/\beta$ since $b/\beta=o(1)$. First use finite periodic time long enough and then take its limit. This also gives $E|1-U|^2\le C/\beta$ on any face. Triangle inequality in second norm gives the bound $C(w+p+q)/\sqrt\beta$ for the supremum discrepancy. Taking the conditional expectation of the sum of the absolute bounds as $R_i$, then averaging and applying Cauchy, proves (5). This step makes no claim of good plaquettes at every conditioning.

In particular with $c_0=1/p+1/q$, (1) gives
$$
     \frac{1}{2J}\sum_i E\frac{R_i}{\beta K c_0}
     \le C_{T,D}\big(1/(wr^2)+w^2/(\beta r^2)\big)=o(1).            \tag{6}
$$
The sum includes both tubes. The term $1/(wr^2)$ comes from the abrupt lateral cut. A bounded aspect in time alone would not justify dropping it.

## 3. Fourier contraction with the sharp leading coefficient

For unit $v$ put $Y=\pi_\ell(H_i)v$, $m=E[Y\mid\mathcal E]$ and let $L_j$ be the three infinitesimal matrices. They satisfy $\sum_j L_j^* L_j=\lambda I$. Indeed the sum is scalar by conjugation, and along one generator the weights are $\mathrm i(\ell-2k)$ for $0\le k\le\ell$. Taking traces for all three gives the scalar. Differentiating the rotation identity under the conditional integral gives
$$
    L_j m=-E[S_j(Y-m)\mid\mathcal E].
$$
The rotation formula is exact even for small nonzero averages. One can differentiate by shifting the density against the bounded observable. For a scalar centered random variable the squared norm of its three score pairings is at most the **largest eigenvalue** of the score covariance times its variance, by duality. Apply this separately to the output coordinates, including real and imaginary parts, and sum. Hence
$$
 \lambda |m|^2\le(\beta K c_0+R_i)(1-|m|^2),\qquad
 \|E[\pi_\ell(H_i)\mid\mathcal E]\|
    \le \left(1+\frac{\lambda}{\beta K c_0+R_i}\right)^{-1/2}.       \tag{7}
$$
Taking the trace of the score covariance in this argument would lose a factor three. Taking the inverse of a unit quaternion gives the adjoint and the same bound.

Multiply (7) conditionally over the $2J$ sections, retaining the two fixed unitary connectors. By (6) and Markov, with probability tending to one all but $o(J)$ errors are $o(\beta K c_0)$, for instance by two successive square-root thresholds. Since $\beta K c_0\sim J(1/T+1/D)$, the product is at most
$$
             \exp\{-\lambda/(1/T+1/D)+o(1)\}.                       \tag{8}
$$
The omitted conditional matrices cost at most one. This gives the same limiting upper for the second norm of the conditional matrix in operator norm. Let $D\to\infty$ after the size limit. Taking traces costs $d$, and conditioning down to $X_q$ is a contraction. Reversibility identifies this conditional expectation with $P^q f$. This proves the second part of (3). For an unconditioned Fourier coefficient also send $T\to\infty$. All nontrivial coefficients vanish and the constant stays one. The matrix coefficients span the polynomial restrictions on the unit sphere by tensor products of the fundamental representation and its conjugate, hence are uniformly dense. This proves the first assertion of (3). In particular $Ef\to0$ and $Ef^2\to1$ by character orthogonality.

The upper concerns spectral weight with the actual ground law. It does not bound operator norm on all orthogonal states. At spacings $1/J$ even the indicated scale $r$ would give a physical energy of order $Jr\to\infty$.
