# WS45. Simultaneous winding strips at the stationary crossing

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, thcheck45. Same-family adversarial reading of [TH45 §§1–5](theta45.md), with an extension below. Use exactly its supplied isotropic pure Wilson SU(2) dynamics, probability Haar, half trace, fixed coupling across changes of periods, physical transfer normalized by the ordinary Perron value, stationary time limit first at each spatial box. No independent or formal standing.

## 1. Consequences

**At the actual crossing.** Take the hypotheses and notation of TH45 (2), including [CS43 §§1,4](seed43.md), $q_m\ge q_{\rm low}>0$, $z^4(1-z)^2=16 q_{\rm low}$ with $0<z\le2/3$, $m\to\infty$, $\liminf\beta_m/m>0$. Let $L=\log(2\beta)$, $\beta=\beta_m$. For every fixed $0<\epsilon<1$, growing $8\mid s$, $s\le n$,
$$
 s\le\beta^{2-\epsilon},\qquad s=o(m\beta/L)
 \quad\Longrightarrow\quad
 H_0(s/4;s^3)-1\ge c(q_{\rm low})(1+s/m)^{-3/4} z^{s/(4m)} .       \tag{1}
$$
In particular the extension $s\le m\beta^\alpha$ works for every fixed $0<\alpha<1$. The constant can be taken independent of $\epsilon$ after the sequence-dependent threshold. The heat is on the auxiliary cube $s^3$, at the original stationary coupling.

**Given a small collision.** Assume separately [TH44 (1)](theta44.md), $8\mid s$, $\sqrt\beta\le s\le C_0\beta$, $\beta\to\infty$. For even $n$ with $n/s\to\infty$ put
$$
 Y=\min\{n/s,(\beta L)^{1/3}\},\qquad
 P=(n/s)^2 Y/\log^2(2Y).
$$
Then for some $c>0$ and all sufficiently large parameters,
$$
 q(n,n,n,n)\le e^{-cP},\qquad
 0\le-\log(\lambda_{n,e}/\lambda_{n^3})\le s^{-1}e^{-cP}             \tag{2}
$$
in every ordinary electric character. Here $q$ is the ratio for one elementary twist and the $\lambda$'s use ordinary unnormalized transfer eigenvalues. Thus below the crossover the exponent grows as $(n/s)^3/\log^2(2n/s)$. Above it the area coefficient in units of $s$ is at least a constant times $\beta^{1/3}/L^{5/3}$. This is consistent with [VT44](vortex44.md) since the coefficient per lattice area is divided by $s^2\ge\beta$. The hypothesis remains open at the crossing.

## 2. Price of the simultaneous tilts

Use the geometry and notation of TH45 §1, with $r\to\infty$, even $r\le x\le\beta^2$ and even $4\le t\le\beta^2$. Fix $0<\gamma<1/4$ and
$$
 w=\lfloor\min(r/16,\beta^{1-\gamma})\rfloor,\qquad
 K=x/w,\qquad KL^4/\beta=o(1).
$$
Let $D$ be a positive integer and $\rho\to\infty$. For sufficiently small fixed $b_\gamma>0$, suppose
$$
 D\le\min\{r/(2w),\rho/128\},\quad \rho\le rD,\quad
              \frac{\rho t K L}{\beta rD}\le b_\gamma.             \tag{3}
$$
We claim TH45 (1) under these conditions, with absolute constants,
$$
 q(x,t,r,r)\le C\left[H_0(t)-1+e^{-\rho/32}H_0(t/2)\right].        \tag{4}
$$

Take $D$ translates in $y$ of the TH45 §2 construction, at heights $2dw$, $0\le d<D$. Each uses only its own strip since the paths of [SP43 §3](spread43.md) over lengths at most $2w$ have heights less than $w$ and no vertical ends. On each strip write $f_{d,z}$ for the polynomial winding on level $z$, $F_d=r^{-1}\sum_z f_{d,z}$. The $rD$ link supports are disjoint. Every $F_d$ changes sign under $S_x$, is invariant under the other flips, has modulus at most one and has stationary second moment at least $1/5$ for large parameters. This last input uses only TH45 §2 at one height and translation invariance. No comparison of winding signs across strips is required.

In detail, the short rectangles in [AT43 (1)](thin43.md) fit because $2w\le r/8$ and $2w\le\beta$ eventually. The unequal-period extension is the one in CS43 §3. On the chosen slice one can union over the polynomial number of positions and rectangle sizes, independently of the auxiliary time period $N\ge r$. A fixed normalization order as in TH45 §2 makes the first-norm error vanish after all $O(K)$ blocks. Site reflection in $x$ gives the unit second moment floor $1/4$ by [FW43 (9)](fan43.md). The same note's §6 and SP43 (5) cost $O((e^{C_pKL/\beta}-1)(1+\log r))=o(1)$ in squared norm between the single winding and its $z$ average. The frequency count uses nonzero $z$ frequency and the maximum of centered residues divided by their own periods. This is uniform in $N$ and passes to the stationary limit at fixed spatial periods. None of these errors is charged to an exponentially small event.

For signs $a_d=\pm1$ let $U_a=D^{-1}\sum_d a_d F_d$. Use the TH45 §3 frozen polynomials on all $rD$ supports, with $h=\rho/(rD)\le1$ and with the sign on each support multiplied by $a_d$. There is a saving in the coefficient bound for order $k\ge1$ with Taylor degree $J=\lceil CL\rceil$,
$$
 \sum_{j=1}^{\min(k,J)}\binom{k}{j}j^{k-j}h^j
 \le h((1+J)^k-J^k)\le hk(1+J)^{k-1}.
$$
In particular the first derivative pays no $J$. For clarity, the derivative bound of [YS43 (2)](yshift43.md) takes one independent set of sampled links per class of a partition of the ordered derivative positions. In one pairing, the two collections of sets are independent. If $Z$ counts the common links of two such sets then $Z$ is a sum over independent blocks of terms bounded by $C_p w$, with mean at most $A=C_p K L$. For $B=A+C_p w$ the secant of $e^{u/B}$ on $[0,B]$ gives $\mathbb E e^{Z/B}-1\le C A/B$. Thus $\mathbb E Z^k\le Ck! A B^{k-1}$. Even when two partitions reuse classes in different patterns, Hölder on the $k$ positions bounds the expected product of their intersection counts by this same moment.

The ordered-coordinate form of [FK36 (3)](fock36.md) divides by $k!$. Including the four real coordinates per common link and the coefficient bound on each side, the nonempty relative error per support is at most
$$
 C_p h^2\frac{A}{\beta}\sum_{k\ge1} k^2
             \left(\frac{C_p(J+1)^2 B}{\beta}\right)^{k-1}
             \le C_p h^2 K L/\beta .
$$
The ratio tends to zero by $KL^4/\beta=o(1)$ and $w\le\beta^{1-\gamma}$. Add the empty-term Taylor error and put $d_*=C_p(\beta^{-12}+h^2 K L/\beta)$. The differentiated sums factor at fixed links because the coordinates of different supports are disjoint. The crossed pairing dominates the ordinary kernel times $e^{\rho(U_a(Y)-U_a(X))-2rD d_*}$, and the two equal-sign pairings are bounded in modulus by the ordinary kernel times $e^{2rD d_*}$. Gauge projection on both arguments preserves these pointwise inequalities by invariance of the winding on unit links. Including the two true half weights, the diagonal Gram operators therefore have norm at most $e^{2rD d_*}$ after Perron normalization. Cauchy on their two feature maps bounds the crossed norm by the same quantity. Positive kernel domination and telescoping give
$$
 \|e^{-\rho U_a} R^j e^{\rho U_a}\|\le e^{4jrD d_*},\qquad j\le t .
$$

## 3. Why separate signs work

Set $G=D^{-1}\sum_d|F_d|$ and
$$
 I(X,Y)=D^{-1}\sum_d |F_d(Y)-F_d(X)|
       =\max_{a\in\{\pm1\}^D}(U_a(Y)-U_a(X)).
$$
The positive kernel $K_j=R^j 1_{I\ge1/16}$, with an entrywise mark, satisfies
$$
 \|K_j\|\le 2^D e^{-\rho/16+4trD d_*}\le e^{-\rho/32},
 \qquad j\in\{t/2,t\}.
$$
Indeed $trD\beta^{-12}=o(1)$ and (3) makes $4trD d_*\le\rho/64$ by choosing $b_\gamma$ sufficiently small. The sign count is paid on the whole arc once. Choosing one common sign could lose every increment for opposite strip values.

The neutral sets $A_0=\{G\le1/16\}$ and $B_0=\{G\ge1/8\}$ have $\pi(B_0)\ge3/35$, since $\pi G\ge1/5$. Between these sets $I\ge1/16$. Testing $K_t$ on the ordinary Perron vector and bounding their covariance by the centered neutral norm at lag $t$ gives
$$
 \pi(A_0)\le(35/3)(e^{-\rho/32}+H_0(t)-1).
$$
For the positive integral with closure $S_x$, the start in $A_0$ costs at most $8[\pi(A_0)+H_0(t)-1]$ after dividing by the ordinary Perron power. Indeed the single closure trace with the indicator is bounded by eight times the neutral projected trace with the same indicator since all eight closure integrals are nonnegative. The latter trace has the displayed vacuum contribution and the full neutral remainder as upper bound. Elsewhere $I(X,S_xX)=2G(X)>1/8$. At least one half of the path has $I\ge1/16$ by the triangle inequality. Each half costs at most $\|K_{t/2}\|\operatorname{Tr} R^{t/2}$ by the trace norm inequality, valid even though the marked kernel need not be positive semidefinite. Divide by $M(t)\ge1$ and use $M(t/2)\le8H_0(t/2)$ as in [LC43 §1](liftcheck43.md). This proves (4).

For (1) use $x=r=t=s$, $\gamma=\epsilon/4$, $D=\lfloor s/(2w)\rfloor\asymp K$. Set
$$
 U=\min(s,\beta/L),\quad V=1+s/m+K,\quad\rho=\sqrt{UV}.
$$
Then $K\le C(1+s\beta^{-1+\gamma})=O(1+\beta^{1-3\epsilon/4})$ and $K/s=1/w\to0$. Thus $V=o(U)$, $D=o(\rho)$, $\rho=o(s)$ and $\rho K L/(\beta D)=o(1)$. For $\delta_s=H_0(s/4)-1\le1$, powering gives $H_0(s)-1\le\delta_s^4$ and $H_0(s/2)\le2$. As in TH45 §1, deletion of incident twists and electric Fourier inversion give $\eta_s\le16q(s,s,s,s)$ for the maximum charged deficit. In CS43 (6) the error $e^{-\rho/32}$ is negligible compared with $z^{1+s/m}/(1+s/m)^3$ since $\rho/V\to\infty$. This gives (1), immediate also for $\delta_s>1$.

## 4. A shorter start for the area iteration

For (2) take $\gamma=1/8$ and a sufficiently small fixed $c_*>0$. Let
$$
 \rho=\lfloor\min\{n/s,c_*(\beta L)^{1/3}\}\rfloor,\quad
 X=s\rho,\quad v_0=2^k,\quad r=s v_0,
$$
where $k$ is least with $2^k\ge A_0\log(2\rho)$ for a sufficiently large absolute $A_0$. Thus $\rho\asymp Y\to\infty$. At $x=t=X$ choose $D=\lfloor\min(r/(2w),\rho/128)\rfloor$. Eventually $X\ge r\ge\rho$, $X\le\beta^2$, and $K\le C\rho(1+\beta^\gamma)$, so $KL^4/\beta=o(1)$. Since $K/D\le C(\rho/v_0+1+\beta^\gamma)$, the last quantity in (3) is at most
$$
 C\left(\frac{\rho^3 L}{\beta v_0^2}
     +\frac{\rho^2(1+\beta^\gamma)L}{\beta v_0}\right).
$$
The second term tends to zero even at the upper cap. The first is at most $C' c_*^3$ eventually by monotonicity of $u^3/\log^2(2u)$ at large $u$ and $\log(c_*(\beta L)^{1/3})\sim L/3$. Choose $c_*$ small enough for (3). Constants here can depend on $C_0$.

We spell out the change of window, since a fixed $\log\beta$ width would spoil the smaller values of $n/s$. For $u=2^j r$ and $v=u/s$ take even sides in
$$
                  [u,128s\rho^3 v^4].
$$
The common heat $M^+$ sums the 64 twist integrals with coefficient $1/8$ and divides by the ordinary Perron power. The three pressure secants of TH44 (3) apply on all spatial sides at least $u$, so throughout this window
$$
 \log M^+_{u/2}\le(2^{-v}/2048)(256\rho^3v^3)^3 .
$$
Writing $\kappa=(\log 2)/8$, the excess over one of the heat itself is at most $e^{-2\kappa v}$ by the choice of $A_0$. This uses only $v\ge A_0\log(2\rho)$ and the fixed gap between $\log 2$ and $2\kappa$. Removing the ordinary vacuum and powering the positive remainder gives $H_0(t')-1\le e^{-4\kappa t'/s}$ at $t'\ge u/2$. In (4) at $X,X,r,r$ this proves $q(X,X,r,r)\le e^{-c_0\rho}$.

The same window supports TH45 (8). For each spatial triple inside it, the elementary twist at time $u$ can be cut transversely. The unprojected magnetic trace is at most eight times its neutral trace, included in the excess. Thus the twist ratio is at most $8e^{-2\kappa v}$. Inverting all electric twists at time $u$ by deletion and $M(u)\le16$ gives $H_e(u)\ge1-128e^{-2\kappa v}$. Against $H_e(u/2)\le1+e^{-2\kappa v}$ this leaves a single top and a remaining trace at $u/2$ of at most $130e^{-2\kappa v}$. At $t'\ge u/2$ the tail is therefore at most $e^{-2\kappa t'/s}$ for large $v$. A transverse increase by a factor $p\ge1$ powers a positive trace, costing $(16q)^p$. For an incident increase the four paired differences of character traces have absolute size at most $16q$ each by deletion before powering. Removing both tails in each pair, using the $p$-Lipschitz power map on $[0,1]$ and restoring both tails costs in total at most $80p(q+e^{-2\kappa t'/s})$. This uses the old time $t'$ in that orientation.

Use $X_j=4^j X$ and $Q_j=q(X_j,X_j,2^jr,2^jr)$. All intermediate steps of TH45 §5 fit the new window. Two transverse doublings and two incident quadruplings give
$$
 Q_{j+1}\le C(Q_j^4+e^{-2\kappa\rho4^j}),\qquad C=2\cdot320^2\cdot16^6 .
$$
For fixed $0<c_1<\min(c_0,\kappa/2)$ induction yields $-\log Q_j\ge c_1\rho4^j+\log(2C)$ for large $\rho$. The reserve pays the sum of the two contributions at each step.

Choose $X_j\le n<4 X_j$. Use $T=n$ or the least even integer at least $s\rho(n/r)^2$. The latter exceeds $n$ eventually since $s\rho X/r^2=(\rho/v_0)^2\to\infty$. It satisfies $T/s\le16\cdot16^j\rho^3/v_0^2+2/s$, inside the window. Extending the incident sides first to $T,n$ costs $O(\log(2\rho)+j)=o(\rho4^j)$ in the logarithm, uniformly in $j$, with the two additive errors bounded by the same exponential as in the recurrence before multiplication by the extension factors. Then increase both transverse sides by $p=n/(2^jr)$, spending at most $2\log16$ per final copy. Consequently
$$
 -\log q(T,n,n,n)\ge c_2 p^2 \rho4^j
                 = c_2 \rho (n/r)^2\ge c_3 P .
$$
At the larger $T$, every nonidentity electric twist satisfies the same bound by permutation and deletion. At that spatial cube use the largest dyadic multiple of $r$ at most $n$ to apply the charged tail bound. Hence the largest normalized eigenvalue in each character to power $T$ is at least $1-16e^{-c_2\rho(n/r)^2}-e^{-2\kappa T/s}$. Taking logs gives (2).

## 5. Scope and controls

I found no failing step in TH45 §§1–5 on its stated prior inputs. One possible pitfall in the original amplification is using a narrower pressure window at the long incident period. For its $\rho=\beta^b$, $X=s\lceil\rho\rceil$, $r=s2^k$, that period obeys $T/s\le64\cdot16^j\rho^3/2^{2k}+2/s$, so the original window suffices. The enlargement here is chosen from the actual $\rho$.

[Finite diagnostics](thcheck45.py) test the ordered partition count, opposite strip signs, half-path split and scale costs. The support count $rD$ concerns auxiliary coordinates, while the $2^D$ penalty pays all possible sign vectors on one Wilson field. On independent replicas the exponential prices multiply and the logarithmic losses add. Repeating one sample supplies no independence. An extra independent neutral bit, even a static one, cancels from every twist ratio but increases the neutral heat. The lower bound (1) permits the free massless oscillator of energy $2\pi/s$ and cannot identify a positive edge.

I used the [round digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round45.md) and the searches recorded in TH45 and its dependencies. Targeted default-branch code and open-PR searches for “electric twist” with “winding” returned no matches, with the code result marked incomplete. A targeted literature search on Polyakov loops, electric flux, transfer inequalities and twist concentration led back to Philippe de Forcrand and Lorenz von Smekal, [pp. 1–2](https://arxiv.org/pdf/hep-lat/0107018), on the coclosed plaquette signs and finite Fourier transform. No phase or measurement is used.

The next test is an opposing bound $-\log q(n,n,n,n)=o((n/s)^3/\log^2(2n/s))$ along even sides $1\ll n/s\le(\beta L)^{1/3}$, at a proposed physical seed $s$ in the stated range. This would exclude the small collision there. No such bound on the integrated marginal, solution of the critical neutral heat, or matched continuum claim follows here.
