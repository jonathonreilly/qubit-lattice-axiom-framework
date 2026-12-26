# IN204. Which complex couplings can contribute to the retained three-circle integral?

26 December 2026 UTC. Same-lineage working argument on ordinary pure Wilson SU(2) in four dimensions. Use probability Haar, both spatial halves, temporal gauge integration and the true Perron divisor. The estimate below removes charges outside a narrowing region and bounds the cost of deleting very close approaches to the real line. It leaves a signed sum **inside** that region uncontrolled.

## 1. Two paths to the same isotropic integral

Use [HT203 (1)](heat203.md) with even $s\ge a\ge64$, $V=s^3$, periods $a,2a,3a$, $R=\lfloor a/8\rfloor$, and sufficiently large $\beta$. Write $I$ for its integral with coefficients $4,-1,-3$ at $2a,a,3a$, so $I=K/(Va)+O_\beta(\exp[-c_0 a/(1+\beta)^{1/4}])$. Let $F_j(z)$ be the raw partition at period $j$, omitting the additive action constants and dividing by its own value at $z=0$. Use either of these paths, holding the same prescription at all three periods.

* All couplings are $z$. Take $r=1/3$ by [OA60 (1)](outside60.md).
* Spatial couplings are $z$ and temporal couplings are $\beta$. Take $r=c/\beta$ by [CT21.1](continuous21.md), whose spatial plaquette coefficient is $2\gamma$.

For $U=\log F_a-2\log F_{2a}+\log F_{3a}$ on the real line, the second path requires one constant correction. Write $K(x)$ for the second time difference of the raw logs **before** division by $F_j^{\rm raw}(0)$. Then
$$
 U(x)=K(x)-K(0),\qquad K(\beta)=K,\qquad
 \sup_{0\le x\le 2r}|K(x)|/(Va)\le C_\beta e^{-d a/\beta}.             \tag{1}
$$
Indeed the Perron terms cancel exactly at each real nonnegative coupling. With $G_j$ the resulting log heat, convexity and monotonicity give $0\le K(x)\le G_a$. On the second path CT21 uses $\lfloor a/\lceil A\beta\rceil\rfloor$ whole blocks and dominates by the unrestricted transfer with the same top. Take $a$ large enough at fixed $\beta$, and reduce the absolute $d>0$ for both paths. No comparison by monotonicity in the coupling is used.

## 2. A bound independent of the spatial size

Take an integer $p\ge1$, $\lambda>0$, $0<\eta\le1$, $b=\beta+\eta$ and a real $1\le k\le da/(2\beta)$. On $0<x=\operatorname{Re}z<b$ put
$$
 W(z)=(z/r)^p e^{\lambda(z-r)}\frac{b-r}{b-z},\qquad
 \Phi(z)=p|\arg z|+\lambda|\operatorname{Im}z|
           +\arctan\frac{|\operatorname{Im}z|}{b-x}.
$$
Where $\Phi<\pi/2$ off the real slit $(0,r]$, let $B+B^{-1}=2W$ with $|B|<1$, $h=B^3$, $H=h(\beta)>0$. On $(r,\beta]$, $h$ is real and strictly decreasing. Write $\sigma(v)=\operatorname{ord}_v F_a-2\operatorname{ord}_v F_{2a}+\operatorname{ord}_v F_{3a}$. For each such zero write $x=\operatorname{Re}v$. Keep **only** the zeros satisfying
$$
 r/3<x<\beta+19\eta/20,\quad
 \Phi(v)<\pi/6,\quad u_v=\operatorname{Re}h(v)>H/2,\quad
 |\operatorname{Im}v|>\exp[-k(u_v-H/2)].                              \tag{2}
$$
With constants allowed to depend on $\beta,p,\lambda,\eta$ and the chosen path, independently of $a,s,k$,
$$
 \boxed{\displaystyle
 I=\frac1{Va}\operatorname{Re}\sum_{(2)}\sigma(v)
    \int_{2r}^{\beta}\frac{\exp(k[h(v)-h(t)])}{t-v}\,dt
 +O\left((1+k)^2 e^{-kH/2}+e^{-c_0 a/(1+\beta)^{1/4}}\right).}          \tag{3}
$$
This differs from [FZ202 (1)](zeros202.md) in using an entire **real** seed interval, allowing a path without high contact at zero and squeezing the domain at both ends. In particular, no complex nonvanishing estimate is required around the seed.

**A global count.** For either path and every $l>0$, the number of zeros of $F_j$ in $|\operatorname{Im}z|\le l$, over **all** real parts and counted with multiplicity, is at most $C V j l$. Indeed $F_j$ is the Laplace transform of a probability measure supported in $[-6Vj,6Vj]$. At any real $y$, subtract the tangent of $P=\log F_j$ from the log modulus on the radius-$4l$ circle by dividing out the corresponding nonvanishing exponential. The result is at most $4l[P'(y+4l)-P'(y-4l)]$ by positivity and convexity. Jensen bounds the count at radius $2l$ by this number divided by $\log 2$. Sum over $y\in l\mathbb Z$. The slope increments have bounded overlap and $|P'|\le6Vj$. In particular, for $0<l\le1$,
$$
 \frac1{Va}\sum_{|\operatorname{Im}v|\le l}|\sigma(v)|
   \int_{2r}^\beta\frac{dt}{|t-v|}
       \le C_\beta l(1+\log(1/l)).                                  \tag{4}
$$
Use the bound $C_\beta+\!2\log(1/|\operatorname{Im}v|)$ and integrate the count. This removes a possible logarithm of the volume.

**Contour.** Use $x_-<\operatorname{Re}z<x_+$ and $\Phi<\phi$, with $x_-\in(r/4,r/3)$, $x_+\in(\beta+19\eta/20,\beta+39\eta/40)$, $\pi/4<\phi<\pi/3$. Remove the real slit $[x_-,r]$. The four outer arcs admit a simultaneous choice avoiding all poles with
$$
                  \int_{\rm outer}|U'(z)|\,|dz|\le C Va .
$$
Here $U'$ denotes the meromorphic logarithmic derivative combination. On every fixed bounded disk its area norm is $O(Va)$. For each partition apply Jensen at zero on a disk four times as large. Factor the $O(Va)$ zeros inside an intermediate disk of twice to three times the original radius by disk Blaschke factors. The remaining log modulus is harmonic, bounded above by $C Va$ and nonnegative at zero. Its gradient on the original disk is $O(Va)$ by the Poisson formula for the harmonic deficit. Each removed logarithmic derivative has bounded area norm there by integrability of $|z-v|^{-1}$. Average the two vertical boundaries and the two level curves over their indicated ranges, extending arcs to the maximal ranges. On the upper arc $\partial_y\Phi\ge\lambda$, and all first derivatives are bounded on this compact region. The lower arc follows by reflection. Fubini gives the choice.

On these outer arcs $\operatorname{Re}h\le H/2$. In fact write $B=\rho e^{i\theta}$, $|\theta|<\pi/2$. Then $|\arg W|=\Phi\le|\theta|$ by the defining equation. Positivity of $\operatorname{Re} B^3$ requires $|\theta|<\pi/6$, hence $\operatorname{Re}W>\sqrt3/2$. This excludes both level curves and the left boundary, where $|z|\le2x_-$ and $|W|\le2/3$. For $x\ge\beta+19\eta/20$ in the contour, $|b-z|\le2(b-x)\le\eta/10$, so $|W(z)|\ge10 W(\beta)$. Use $|B|\le1/|W|$ and $B(\beta)\ge1/(2W(\beta))$. The same left and right exclusions hold throughout the corresponding end strips.

Apply the residue theorem to $e^{kh(z)}U'(z)/(z-t)$ for real $2r\le t\le\beta$. After division by $e^{kh(t)}$ each pole gives $+\sigma(v)e^{k(h(v)-h(t))}/(t-v)$ in $U'(t)$. The outer integral costs $O(Va e^{-kH/2})$. On either bank of the slit integrate by parts along the real coordinate, using $K'=U'$. The bank values of $B$ lie on the unit circle and have total variation at most $\pi$ since $W(x)$ increases to one. Thus the boundary and integral terms together cost at most $C_\beta Va(1+k)e^{k-da/\beta}$ by (1), before division. The small closing arcs vanish at fixed finite sizes since there are no real poles, and the two bank values at the right tip agree. Integrating $U'$ from $2r$ to $\beta$ restores $K(\beta)-K(2r)$, so (1) pays the constant too.

The poles with $u_v\le H/2$ cost $O(Va e^{-kH/2})$ by (4) and the bounded contour height. For the other poles excluded by their small imaginary parts group them by $n=\lfloor k(u_v-H/2)\rfloor$. Then $|\operatorname{Im}v|\le e^{-n}$ while the exponential weight is at most $e^{n+1-kH/2}$. Apply (4) and sum $0\le n\le k$. Every remaining pole satisfies (2), and all poles satisfying (2) lie inside every allowed contour. This proves (3).

## 3. Scale and controls

For $m\to\infty$, $\beta\to\infty$, $\beta\le C_0\log m$, choose for example
$$
 \lambda=1/(30C_0),\quad \eta=m^{-1/30},\quad
 p=\max(1,\lfloor\log m/(60\log\log m)\rfloor).
$$
Since $H\ge(2W(\beta))^{-3}$ and $\log(\beta/r)\le(2+o(1))\log\log m$, $H\ge m^{-3/10-o(1)}$. At each sufficiently large **fixed** cutoff take $k=a/(mH)$ for large $a$, admissible since $mH/\beta\to\infty$. With $s=mL$ and $a\sim m C_*\log L$ the error in (3) is at most $L^{-C_*/2+o(1)}$ for sufficiently large fixed cutoffs, volume first. No uniform bound on the prefactors in a joint limit is claimed. In (2) the allowed height is $O(x/p)$ on compact real intervals and $O(\eta)$ at $x=\beta$. Also the total absolute charges satisfying (2) per spacetime site are $O(1/\lambda)$ by the count. Their **weighted** sum can be much more expensive.

* For transfer eigenvalues $1,e^{z-\beta-E}$, $E>0$, at $z=\beta$ the transfer in the constant and sign basis has simple top and positive kernel. The zeros lie at $\beta+E+i(2j+1)\pi/t$ for period $t$. Gapped products with $E\ge E_0>\eta$ have no charge in (2). For independent factors with energies dense and uniformly distributed on $(0,1)$ in the spatial limit, the product completion has arbitrarily slow signs. Its second difference per factor is asymptotic to $\pi^2/(36a)$ by integrating $\log(1+e^{-aE})$ and its two rescalings. The same asymptotic holds on an equally spaced midpoint grid of $V\gg a$ factors by bounded variation. Both examples have a small real seed. The latter forces surviving charges in (3)'s contour calculation for $K/(Va)$. A passive independent static bit cancels exactly.
* Absolute values even inside (2) can fail for a strictly positive gapped transfer. At fixed parameters take
$$
 T(z)=\begin{pmatrix}1&\epsilon e^{(z-x_0)/2}\\
 \epsilon e^{(z-x_0)/2}&e^{z-x_0}\end{pmatrix},\qquad 2r<x_0<\beta,\quad 0<\epsilon<1 .
$$
It is positive definite with a simple top on the real line. Traces have positive Laplace coefficients. The ratio of eigenvalues is bounded below one on the seed and at $\beta$. From $\operatorname{Tr}T^j=2(\det T)^{j/2}\cos(j\arccos(\operatorname{Tr}T/(2\sqrt{\det T})))$, the nearest upper zero of $\operatorname{Tr}T^{3a}$ is $v_a=x_0+2i\arccos(\sqrt{1-\epsilon^2}\cos(\pi/(6a)))$, absent at $a,2a$. Choose $\epsilon$ small and fixed so $\operatorname{Re}h(\lim v_a)>H$ and $\Phi(\lim v_a)<\pi/6$. For $k$ a sufficiently small fixed multiple of $a$, that term's complex modulus grows exponentially. Indeed after factoring out $e^{k(h(v_a)-H)}$, the integral times $k$ tends to $1/[(\beta-\lim v_a)|h'(\beta)|]$ by changing variables to $h(t)-H$. Independent replication preserves this obstruction per factor. These comparisons have no Wilson identification.

[Finite checks](inside204b.py) test the signed contour identity, the branch and angular bounds, the gapped pole and the gapless coefficient. On the analytic test $1+e^{j(z-x_0)}$ a single 160-node quadrature on the upper arc missed the contour identity by $0.0318$ near a pole. Splitting that arc at $x_0$ resolved the discrepancy at the original tolerance $2\cdot10^{-9}$. No Wilson zeros were estimated. For method comparison see Yury Grabovsky and Narek Hovsepyan, [Theorem 3.3 and §6](https://faculty.cst.temple.edu/~yury/annulus.pdf), on bounded holomorphic functions in a Bernstein ellipse with weighted interval data. Their inverse Joukowski coordinate has modulus greater than one. Here we take its reciprocal on a different domain and keep poles. Shuai Shao and Ke Shi, [Lemma 19 and §4.1](https://arxiv.org/pdf/2509.06623#page=12), use high contact and a circular bound for analytic functions. The present estimate uses neither their Ising ratios nor zero-freeness. Main code and open PR searches for “Joukowski”, “Fisher zeros”, “slit thermal” and “ellipse Wilson” gave no matching estimate. No novelty or independent verification claimed.

**Decision.** Keep the signs and test the sum in (3) on either of the two coupling paths, on overlapping windows as in [CR203 (1)](critic203.md). The unrestricted absolute pole count cannot supply the missing upper even for the displayed gapped control. No interacting power saving on the whole integral, matched total construction, vacuum uniqueness or physical gap follows here.
