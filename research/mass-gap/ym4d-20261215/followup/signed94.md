# SI94. Noise profile of the signed incident information

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [IC94](incident94.md), [CH94](chart94.md) and [CB66](cubic66.md). Independent check open. This answers the positive-time signed test of [round 93](sources93.md) in a joint weak-coupling window. The order with coupling fixed and arbitrarily large period is still open.

Take the ordinary isotropic four-dimensional Wilson SU(2) torus, probability Haar, action $\beta$ times the sum of one minus plaquette half traces. Use the side and tile conditions of CH94, $V=s^3$, period $4d$, $d\ge4$, and put
$$
 \beta,d\to\infty,\qquad \eta=d^4\epsilon_*\to0,\qquad
 \epsilon_*=\beta^{-1/3}\log^{2/3}(2\beta).
$$
This includes $d=\beta^{a+o(1)}$ for $0<a<1/12$, with even $s\ge C\beta^{4/3}\log^5(2\beta)$ or space first. Write $X$ for row zero, $R$ for the two full rows at $\pm d$, and $A,C$ for both incident steps, i.e. the two neighboring spatial rows each with the intervening time links. Let $U_\tau$ be the independent unit-sphere heat display of **all** spatial links of $X$ with generator $\Delta$ and time $\tau$. Write
$$
 \begin{split}
 D(U)&=I(A;C\mid U)-I(A;C\mid U,R),\\
 F(t)&=\frac{3}{2\pi^2}\int_0^\infty x^2
        \log\frac{\coth(2x)+4tx}{\tanh x+4tx}\,dx .
 \end{split}
$$
Then, uniformly over $0\le t<\infty$, with $\tau=td/\beta$,
$$
 \boxed{\quad
 \frac{d^3}{V} I(U_\tau;R)=F(t)+o(1),\qquad
 \frac{d^3}{V} D(U_\tau)=\frac{9\pi^2}{1024}-F(t)+o(1) .\quad}   \tag{1}
$$
The first limit is strictly decreasing from $9\pi^2/1024$ to zero. In particular for every **fixed positive** $\tau$ the signed difference has the full positive coefficient $9\pi^2/1024$. For $\tau=o(d/\beta)$ it has zero coefficient. This is per spatial site. Divide by three per spatial link. A sharper tail is
$$
       \frac{t d^3}{V} I(U_{td/\beta};R)\longrightarrow\frac3{128}
        \qquad(t\to\infty,\ \eta t^2\to0).                         \tag{2}
$$

## 1. A calculation with the twist present

First take $t=0$ or $t$ bounded below by a positive constant with $\eta(1+t)^2\to0$. We keep $H$, all root temporal links of the open spatial tiles, in the conditioning. Primes below refer to the display in CH94, with no change at zero. Under the Gaussian comparison law at fixed $H$ the only nontrivial observations are transverse modes. The exact rows include independent tree and unused coordinates under that law. We suppress those coordinates in Gaussian formulas only.

On one mode of frequency $\omega=2\operatorname{asinh}\sqrt{\sum_i\sin^2(p_i/2)}$, the energy is
$$
   \frac12\sum_j \left\{(2\cosh\omega-2)|q_j|^2+
                    |q_j-O_j q_{j+1}|^2\right\},
$$
where $O_j$ is the adjoint rotation of the root link. This is [TP65 §2](pressure65.md) with rotations left in place. Diagonalize the rotation around the whole circle at row zero with eigenphases $0,\theta,-\theta$, and write $\phi$ for one of them, counted in real dimension. Set $r=e^{-4d\omega}$. The variance at zero and the conditional variance at zero given the two clean pins in $R$ are respectively
$$
 c_\phi=\frac{1}{2\sinh\omega}
             \frac{1-r^2}{1-2r\cos\phi+r^2},\qquad
 v=\frac{\tanh(d\omega)}{2\sinh\omega}.
$$
Indeed the inverse on the infinite time line is $e^{-|j|\omega}/(2\sinh\omega)$ by the difference equation. Sum its translates with the successive winding rotations. At zero each symmetric pair gives the real part, which yields $c_\phi$. For the conditional variance solve on the open interval of length $2d$ after rotating frames to remove its transports. The two homogeneous solutions vanishing at the respective ends are the hyperbolic sines of the distances times $\omega$. The midpoint diagonal is $\sinh^2(d\omega)/(\sinh\omega\sinh(2d\omega))=v$. Correspondingly $v\le c_\pi\le c_\phi\le c_0$.

The display adds variance $2h=2td$ independently in each real transverse coordinate. The comparison information per real coordinate given $H$ is
$$
        w_\phi=\frac12\log\frac{c_\phi+2h}{v+2h}.
$$
In particular
$$
 0\le w_0-w_\phi\le \tfrac12\log(c_0/c_\phi)
       =\tfrac12\log\frac{1-2r\cos\phi+r^2}{(1-r)^2}.               \tag{3}
$$
The last term is precisely the contribution to $\log(J_I/J_O)$ in TP65. This avoids any division by a small winding angle.

## 2. Compare the actual information

Let $S=V/d^3$ and write $W$ for the log ratio of the comparison density of the retained display given $H,R$ to its density given $H$. At zero use the **whole** clean row. At positive time retain the internal displayed transverse coordinates as in CH94 §4. Use the full row-by-row forest coordinates for $R$ in both laws. All these variables under the true law are functions of the corresponding spatial observations alone, except $H$ itself. Put $w(H)=\sum w_\phi$, and $w_*$ its value at identity rotations.

At fixed $H$ under the comparison law the centered part of $W$ for one real coordinate is half the difference of the squares of the standardized marginal and conditional residuals. Their correlation is $\sqrt{(v+2h)/(c_\phi+2h)}$. A real orthogonal basis diagonalizing the marginal covariance also diagonalizes the conditional covariance, which is scalar. The residual pairs are independent in this basis, since the Gaussian prediction is independent of the conditional error. The calculation of [AC66 §2](arc66.md) gives
$$
 \log E_{Q^+}[\exp(z(W-w(H)))\mid H]
    =-\tfrac12\sum\log\left(1-z^2\frac{c_\phi-v}{c_\phi+2h}\right)
    \le C z^2 w_*,\qquad |z|\le1/2.                               \tag{4}
$$
At zero $Q^+$ denotes $Q$. For the last bound use $1-y\le-\log y$ on $0<y\le1$.

By CH94 (1) at positive time, or CB66 (2) at zero, the full divergence plus the expected price in (3) is at most $C S\eta(1+t)$, since $L^2/\beta=O(\epsilon_*)$. The display condition $Ltd/\beta\le c_0$ holds eventually by the hypothesis on $\eta(1+t)^2$. The chain rule gives the retained conditional information under the true law as $E_{P^+}W$ up to this divergence, by subtracting the two mean conditional divergences. Apply the entropy inequality at $\pm z$ to (4), then use (3). This bounds its difference from $w_*$ by
$$
          C S\eta(1+t)/z+C z w_* ,\qquad 0<z\le1/2 .               \tag{5}
$$
For the actual display, restore the missing links as in CH94 §4 at cost $O(V\epsilon_*)$ when heated. The displayed internal frames need no charge by that same section. At zero no link was omitted. Removing $H$ costs at most $I(H;\text{all clean spatial rows})$ by the chain rule and the independent sampling of the display. This is at most $C Vd\log(2\beta L)/L^3$ by [AC66 (3)](arc66.md). Indeed each root affects at most $C L^3$ face factors at fixed remaining forest variables. A product of root balls of radii $(2\beta L^3)^{-1}$ about a joint maximizer of their conditional density proves the bound by comparison with Haar. These additional costs fit in (5). In particular the calculation does not supply the true predictor with unobserved temporal rotations.

## 3. Limits and uniformity

For the identity winding, the summand in $2w_*$ is
$$
 \log\frac{\coth(2d\omega)+4td\sinh\omega}
           {\tanh(d\omega)+4td\sinh\omega}.
$$
There are $3(\#\{i:j_i>0\}-1)_+$ real copies at $p=\pi j/L$, $0\le j_i<L$, in every complete tile. Set $y=dp$. The mesh $\pi d/L$ tends to zero and the covered spatial fraction tends to one. We get $w_*/S\to F(t)$ at fixed $t$ from the six interior copies, the half in the logarithm and the positive octant's solid angle $\pi/2$.

Here are details also giving $w_*/S\le C/(1+t)$ and the tail in (2). On the full momentum cube, $d\omega$ and $d\sinh\omega$ are comparable with $|y|$. At $t=0$ the summand is bounded by $C(1+|\log |y||)$ near zero and $C e^{-c|y|}$ at infinity, and it dominates the unweighted summand for all times. For the summand times $t$ use $\log(1+b)\le b$ and
$$
             \coth(2x)-\tanh x=1/\sinh(2x).
$$
A majorant is $C/|y|^2$ near zero and $Ce^{-c|y|}$ at infinity. Both sets of bounds sum uniformly after multiplication by the mesh cubed, by shells in integer max norm with at most $C k^2$ indices on shell $k\ge1$. The innermost ball of radius $\delta$ costs $O(\delta)$ even for the second bound. The index zero has no transverse mode. On compact annuli use ordinary Riemann convergence, with the coordinate planes negligible and $d\sinh\omega,d\omega\to|y|$ uniformly. For $t\to\infty$ the weighted summand tends there uniformly to $1/(4|y|\sinh(2|y|))$. Hence
$$
  \lim_{t\to\infty}\frac{t w_*}{S}
       =\frac{3}{8\pi^2}\int_0^\infty\frac{x\,dx}{\sinh(2x)}
       =\frac{3}{128}
$$
along joint growing sequences. The integral is $\frac12\sum_{m\ {\rm odd}>0}m^{-2}=\pi^2/16$. In (5) choose $z=(1+t)\sqrt\eta$. The error divided by $S$ is $O(\sqrt\eta)$, proving the first pointwise limit and (2).

At $t=0$, integrate $\log\coth x=2\sum_{m\ {\rm odd}>0}e^{-2mx}/m$ to get $\int x^2\log\coth x\,dx=\pi^4/192$ over the positive half-line. The second term with argument $2x$ adds one eighth of that integral. This gives $F(0)=9\pi^2/1024$. The same majorants prove continuity and decay of $F$, and the integrand proves strict decrease. Mutual information decreases with heat by data processing. Thus pointwise convergence of the scaled information is uniform by a finite partition of the compactified positive half-line into intervals of small $F$ variation, using nonnegativity on the final tail. This step does not extrapolate a Gaussian approximation of link noise to long durations.

Finally [IC94 (1)](incident94.md) with $m=\lfloor d/2\rfloor$ bounds the entire discrepancy between $D$ and $I(X;R)-I(U_\tau;R)$ by $O(V/d^4)$ using CB66 §4, uniformly over time. This proves the second part of (1). No derivative limit for the signed test is claimed. Nor is this information the two-period likelihood ratio in [CI62](circle62.md). The fixed-$\beta$ residual, large-distance exponential rate and continuum identification are separate questions.
