# PF264. Changing the Wilson closure while preserving every plaquette trace

29 December 2026 UTC. Working proof on [ST227 (2)](tilt227.md) and the ordering in [JC254 (4)](join254.md). The separate upper in §5 uses [SJ262 §§2–3](signed262.md). [Exact finite checks](flow264.py). Same-family exploratory work with no independent or formal verification.

## 1. The scalar record

Take the two normalized laws of [UF264 §1](fold264.md). Use pure isotropic Wilson SU(2), product probability Haar, $H_p=\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, $s,M$ positive multiples of eight and $V=s^3$. In law 0 two independent $M$-circles close separately. In law 1 the two closing successors are interchanged to form one $2M$-circle. Retain all time links in the path integral. With $Q_j=\operatorname{Tr}T^j$ for the transfer with both spatial halves and integrated time links, the two normalizers are $Q_M^2,Q_{2M}$. Put $P=Q_{2M}/Q_M^2\le1$ by positivity.

Record **every exact individual plaquette trace**, including the time faces and both sheet labels. Equivalently record the array of $H_p$. The slots are indexed by the sheet, the base site and the two increasing directions of the face. Time is direction zero. The orientation at $x$ is $+i,+j,-i,-j$ for $i<j$. At the seam the sheet is specified by the tail of the first time link. Write $\nu_i$ for these two record laws. With densities relative to their sum, for all sufficiently large $\beta$ there is an absolute $C$ such that
$$
 \boxed{\quad e^{-CV}\beta^{-9/2}\ \le\
 D_H=\int\min(d\nu_0,d\nu_1)\ \le\
 A_H=\int\sqrt{d\nu_0\,d\nu_1}.\quad}                                      \tag{1}
$$
Forgetting the label separately on every plaquette preserves the lower. In particular the $V\log\beta$ loss on unordered raw matrices in UF264 need not survive changing the observations. The coupling below moves actual link values and agrees on all recorded scalars, including those adjacent to a moved link.

## 2. A finite local derivative

Use the box of tails $B=\{0,1\}^3\times\{0,1,2\}$ in $\mathbb Z^4$. Take the 96 free links $(x,i)$ with $x\in B$ and $0\le i<4$. Let $\mathcal F$ contain every elementary face touching any free link, including faces extending outside $B$. There are 276. For each pair $i<j$ the possible bases are $B\cup(B-e_i)\cup(B-e_j)$, with $e_i$ the unit vector. Let $d_{pe}$ be the signed oriented incidence of edge $e$ in face $p$. For vectors $a_e\in\mathbb R^3$ on **all** links of these faces put $f_p=\sum_e d_{pe}a_e$. The derivative of $|f_p|^2/2$ in the free variables satisfies
$$
 J_{p,(e,k)}=d_{pe} f_{p,k},\qquad
                \operatorname{rank}J=276\quad\text{off a proper algebraic set}.       \tag{2}
$$

Here is a finite certificate. Order the faces by $(x,i,j)$ and the columns by $(x,i,k)$ lexicographically with $k=0,1,2$. Put
$$
 n(x)=\sum_{j=0}^3 5^{3-j}(x_j+1),\qquad
 a_{(x,i),k}=(12n(x)+3i+k+1)^{1007}\pmod{1009}.
$$
In the resulting matrix delete zero-based columns
$269,271,272,273,274,275,281,283,284,285,286,287$.
The determinant in the prime field is 104 by elimination in [the certificate](flow264.py). Thus the real polynomial minor is nonzero. For comparison a box with all four lengths two gives rank 189 of 192 in this test. At a flat linearization with only two nonzero color components the third columns vanish and rank is at most 192 even on the larger patch.

On one ordinary circle put an origin at $(M-2,v)$ for each spatial site $v$. Translate the box and faces by this vector. The free tails are at times $M-2,M-1$, with the three temporal seam faces based at $(M-1,v)$ in the list. All incident links lie in the closed strip from $M-3$ to $M$ in the lift. The last row represents row zero. In the folded geometry the seam uses the other initial row. All free links are still on the source sheet. In either gluing the same face slots contain every occurrence of these free variables. In particular an initial spatial link used on the other side of a seam is never free.

Write $J_v$ for the derivative of this face list of $H_p$ in the free variables, using the three orthonormal imaginary quaternion directions for left multiplication scaled by $\beta^{-1/2}$. Singular values are unchanged by vertex gauges since they rotate each triple of columns orthogonally. In local frames $U_e=\exp(a_e/\sqrt\beta)$ with bounded $a_e$, $J_v$ tends uniformly to (2) as $\beta\to\infty$. Indeed for unit quaternions $H_p=\beta|1-U_p|^2/2$ and $\sqrt\beta(U_p-1)=f_p+O(\beta^{-1/2})$, also after differentiation in those scaled directions. The same expansion holds after a bounded additional left increment $\xi_e/\sqrt\beta$ with $a_e$ replaced by $a_e+\xi_e$ in the limit.

## 3. Simultaneous regularity and matching the initial rows

For some absolute $\kappa>0,A_0,C$ on one circle we have
$$
 \Pr\left\{\min_v\sqrt{\lambda_{\min}(J_vJ_v^t)}\ge\kappa,\
    H_p\le A_0\text{ on the strip }[M-3,M]\right\}\ge e^{-CV}.                 \tag{3}
$$

First bound every $H_p$ by a sufficiently large constant $A$ on the larger closed strip $[M-4,M+1]$. The event in a single closed spatial unit cube times this strip has probability at least $1/2$ by the individual face moment of ST227 (2) and a union bound on a fixed number of faces. Its dissemination over the spatial torus has probability at least $2^{-V}$. To see the direction of the chessboard estimate, let $p_S$ be the probability with the event required on a set $S$ of cubes. The full event has positive probability by a neighborhood of the identity. Maximize $\log p_S-(|S|/V)\log p_{\rm full}$, minimizing disagreeing neighbor pairs among maximizers. At a disagreement cut between the cubes and on the opposite parallel plane. Conditional on the plane links the halves are independent reflections. Cauchy bounds the score by the average of the two reflected scores, with each closed cube event retained in its own half. Both doubles would maximize but on average have fewer disagreements. Hence the maximum is zero. Use one occupied cube to get the bound. This only reflects the three spatial directions.

From any such starting field independently perturb every link contained in $[M-3,M]$ by left multiplication by $\exp(\xi_e/\sqrt\beta)$ with $\xi_e$ uniform in the unit three-ball. Every face changed had its original bound in the larger strip. Chord distances give a fixed new bound $A_0$ and total action change at most $CV$. For each patch the probability, over the perturbations, of smallest row singular value below $\kappa$ can be made arbitrarily small uniformly in the starting field, for small enough fixed $\kappa$ and all sufficiently large $\beta$. In detail, enclose the patch in the rectangular vertex box extending its tail ranges by one on both ends in each coordinate, unwrapped locally. All its faces have the bound. Gauge a coordinate tree in this finite box to the identity. Each remaining link is within $O(\beta^{-1/2})$ of the identity, since sorting its tree paths uses a bounded number of elementary squares, each contributing chord at most $\sqrt{2A/\beta}$ even under conjugation. This frame is chosen before perturbation. The noises stay independent isotropic balls in it. Along any proposed failures with $\kappa\downarrow0,\ \beta\to\infty$ extract bounded exponential coordinates converging to $a$. Every link of every incident face was perturbed. The limiting derivative at $a+\xi$ thus has full row rank almost surely by (2) and absolute continuity. Uniform convergence on bounded coordinates and dominated convergence contradict the failures.

Each failed patch event depends on the noises of its incident links, with at most a fixed number $D_0$ of overlapping other events. Choose the failure bound at most $u(1-u)^{D_0}$ for a fixed $0<u<1$. The Erdős–Lovász local lemma gives probability at least $(1-u)^V$ of avoiding all failures conditional on the starting field. For the exact hypotheses see Robin Moser and Gábor Tardos, [Theorem 1.1](https://arxiv.org/pdf/0903.0544#page=1). Here each event is independent of the entire collection of nonneighbors. Induct on the size of any conditioning list of successes. The conditional failure probability is bounded by the unconditional failure probability divided by the conditional probability of the neighboring successes given the nonneighboring ones. The latter is at least $(1-u)^{D_0}$ by the shorter-list estimates applied successively. This gives conditional failure at most $u$ and the product lower by the chain rule. Finally each fixed perturbation preserves product Haar. The density at the starting field is at most $e^{CV}$ times the density at its image. Integrating and averaging the perturbations proves (3).

Fix the following tree at each initial row. Use all nonwrapping direction-1 links, the nonwrapping direction-2 links at first coordinate zero, and the nonwrapping direction-3 links at first two coordinates zero. The two trees form a forest in either geometry. Set their links to identity. For each law separately, the change of variables along a rooted tree trades its links for the vertex gauges with root fixed. Successive Haar invariance gives product Haar on these gauges and on the remaining transformed links. Integrate away the gauges since the action and records are invariant. Thus each normalizer is unchanged. The remaining coordinate spaces agree, and (3) is unchanged in the gauge-fixed ordinary law.

For a small constant $\delta>0$ quantize the initial row in a maximal $\rho$-separated chord net on the unit three-sphere, $\rho=\delta/(2\sqrt\beta)$, using nearest points with fixed tie breaking. On (3) the number of codes is at most $e^{C_\delta V}\beta^{9/2}$. In the ordering of [JC254 §2](join254.md), the $V-1$ tree links are fixed. Only three seeds remain free, one wrapping link in each direction at the corresponding coordinate origin of the transverse section. Propagate the third-direction links along the second direction on the first plane, then the second-direction wraps along the third. Propagate both transverse directions through the planes along the first axis, then the first-direction wraps along a transverse tree. At each new edge three known links of a square predict its net point within $4\rho+\sqrt{2A_0/\beta}$. Three-dimensional packing gives a bounded number of choices depending on $\delta$ per edge, while each seed costs $O(\rho^{-3})$. Rounding is relative to the three known net points at that step.

By Cauchy on the code subprobabilities, two independent ordinary circles both satisfy (3) and have identical codes with probability at least $e^{-C_\delta V}\beta^{-9/2}$. Denote this event by $G$. On $G$ corresponding initial spatial links are within $\delta/\sqrt\beta$ of each other.

## 4. Moving along the trace constraints

For $0\le a\le1$ define a face array $H^a$ on the common coordinates. In each closing face only, replace its terminal spatial link $X$ by the point $X(a)$ on the short constant-speed geodesic from $X$ to the corresponding link $X'$ on the other initial row. Other occurrences of initial spatial links stay fixed. For example the face based at $(M-1,v)$ in direction $j$ has product
$$
 U_0(M-1,v)\,X_j(a,v)\,U_0(M-1,v+e_j)^{-1}\,U_j(M-1,v)^{-1}
$$
on its source sheet. Thus $H^0,H^1$ are the actual two arrays. The explicit partial derivative $\partial_a H^a$ vanishes outside the seam. Neither initial row moves under the flow of field variables below.

For a seam slot $p$ use the patch whose spatial origin is its base site, on the same sheet. Let $J_p(a)$ be the current restriction of the derivative of $H^a$ to that patch's face list and scaled free frames. In this paragraph $e_p$ denotes the coordinate unit of the face list at $p$. Extend vectors in each patch's free frames by zero. In the scaled frames take the velocity
$$
 b(a,U)=-\sum_{p\ {\rm seam}}(\partial_a H_p^a)(U)\,
    J_p(a)^t\big[J_p(a)J_p(a)^t\big]^{-1}e_p,\qquad
 \frac{d}{da}H^a(U(a))=0.                                                  \tag{4}
$$
Indeed the derivative of the full array on each extended right-inverse column is exactly the unit at that slot. Every other affected face is accounted for in the matrix and receives zero. This proves the last identity even with overlapping patches.

Start at $U(0)\in G$. Work until a patch's smallest row singular value would reach $\kappa/2$. All patch actions remain bounded by $A_0$ by (4). For a face of bounded action the scaled first derivatives are bounded by differentiating $\beta|1-U_p|^2/2$. Second scaled derivatives are bounded since two such differentiations cost $O(\beta^{-1})$ before multiplying by $\beta$. The speed of $X(a)$ is $O(\delta/\sqrt\beta)$, hence $\partial_a H_p^a$ and its first scaled derivatives in the moving variables are $O(\delta)$. Each local right inverse and its first scaled derivatives are bounded by the singular value bound and the fixed matrix sizes. A free variable occurs in only a bounded number of summands. Thus the velocity and its first scaled derivatives **per moving coordinate** are $O(\delta)$. In particular $J_p(a)-J_p(0)$ has norm $O(\delta)$ throughout, using also its explicit $a$ derivative. Choose $\delta$ small once so this change is below $\kappa/4$. The stopping value cannot be reached. Compactness and local smoothness give the flow up to $a=1$ on an open neighborhood of the starting set.

Write $\Phi$ for the time-one map of (4). It is injective by backward uniqueness. The invariant frames have zero Haar divergence, so the divergence of the velocity is the sum of directional derivatives of its coefficients along the corresponding scaled frames. There are $O(V)$ moving coordinates, giving absolute divergence at most $CV$. Integrating gives Haar Jacobian at least $e^{-CV}$. No choice of net cells is differentiated.

Let $\mu_0,\mu_1$ be the two gauge-fixed path laws. The actions coincide exactly at matched points. By change of variables, for every measurable $E\subset G$,
$$
               \mu_1(\Phi E)\ \ge\ P^{-1}e^{-CV}\mu_0(E).
$$
In particular $\nu_0,\nu_1$ both dominate $e^{-CV}$ times the pushforward of $\mu_0|_G$ by $H^0$. This proves (1). Taking $E=G$ gives $-\log P\le CV+(9/2)\log\beta$. The volume term is still present.

## 5. An upper when the labels remain visible

Given the open-block estimates of [SJ262 §§2–3](signed262.md), on $s=2M\ge\beta^4$ and sufficiently large $\beta$,
$$
                     D_H\le A_H\le e^{-cV}.                                \tag{5}
$$
Use the labels to read the last row of sheet zero and the first row of sheet one. These are independent in law 0 and adjacent in law 1. For precision about the aspect ratio we detail the specialization of SJ262 to lag one.

At spatial site $z$ use
$$
 f_z=\exp(-\beta|\operatorname{Im}U_{23}(z)|^2/2)-(1+v)^{-3/2}.
$$
The squared imaginary quaternion norm is $1-(\operatorname{Tr}U_{23}/2)^2$, so the trace suffices. In the infinite unit Gaussian curl of SJ262 §2 let $v$ be the one-color variance of the $23$ face and $c_1$ its covariance at lag one. The Fourier multiplier is $(u_2+u_3)/\sum_{i=0}^3 u_i$ with $u_i=4\sin^2(k_i/2)$. Thus $v=1/2$ by symmetry. Its lag-one coefficient is positive after integration since at fixed spatial $A=\sum_{i=1}^3 u_i>0$ it is $(u_2+u_3)\rho/\sqrt{A(A+4)}$, $\rho+\rho^{-1}=2+A$, $0<\rho<1$. With three independent colors the Gaussian single mean is zero and the adjacent product mean is
$$
 d_*=\big((1+v)^2-c_1^2\big)^{-3/2}-(1+v)^{-3}>0.
$$

Use $N\asymp V$ spatial centers inside the spatial blocks of SJ262 with margin $K+3$ and fixed positive spacing, the same locations in both laws. Write $B(x,y)=\sum_z f_z(x)f_z(y)$ for adjacent rows of period $n=2M$. At period $n=M$ use a single row with $F(x)=\sum_z c_z f_z(x)$, $|c_z|\le1$ arbitrary and deterministic. For any fixed $\epsilon>0$, choosing $K$ large and then $\beta$ large, for $|t|\le1$ the respective circle bounds are
$$
 \log E_{2M} e^{tB}\le td_*N+Ct^2N+\epsilon N,\qquad
 \log E_M e^{tF}\le Ct^2N+\epsilon N ,
$$
where $C$ is independent of $\epsilon$. Set $D(x,y)=T(x,y)e^{tB(x,y)}$ for the first estimate and use $D=T^{1/2} e^{tF}T^{1/2}$ for the second, with the exponential a multiplication operator. Each $D$ is self-adjoint. Hölder at the even period gives
$$
       \frac{\operatorname{Tr}(D T^{n-1})}{Q_n}
                      \le \left(\frac{\operatorname{Tr}D^n}{Q_n}\right)^{1/n}.
$$
At lag one the numerator on the right repeats the mark at every step on the same circle. There is no pressure correction.

Use SJ262 (7) on this repeated torus with $\ell=\lfloor\beta^{1/40}\rfloor$, cutting all four directions into intervals of lengths in $[\ell,2\ell]$. Both choices of $n$ are at least $\beta^4/2$ and the spatial side is at least $\beta^4$. Only these lower bounds for the tiling are needed here. Omitting marks within distance $K+3$ of time boundaries costs $O((K+3)nN/\ell)$. The Gaussian replacement and denominator comparison there cost $O(nV(\beta^{-0.11}+\ell^{-1}\log\beta))+o(nN)$ in the upper log moment. These errors are $o(nN)$ at fixed $K$. The interior covariance comparison changes Gaussian means per mark by $O(K^{-4})$. The centered Gaussian log moment is at most $Ct^2nN$ by the rotation estimate there, since each coordinate enters a bounded number of bounded marks with bounded derivatives in the scaled curls and the Gaussian projection has norm one. This also works with all the fixed $c_z$. Divide by $n$ for the displayed bounds. Thus we use the block argument at unit scale without imposing the aspect of SJ262's separate four-run comparison.

Under law 0 condition on the second row and use $c_z=f_z(y)$ in the second estimate. Under law 1 use the first estimate at negative tilt. Taking a sufficiently small fixed tilt magnitude, then $\epsilon$ small, the event $B\ge d_*N/2$ has probability at most $e^{-cN}$ in law 0 and its complement has that bound in law 1. Cauchy on the two events proves (5). This needs the cross-sheet pairing at the boundary.

## 6. Controls and scope

Erasing the labels in (5) requires a new argument. At each independent spatial site use a sign transfer $K(u,v)=(1+r u v)/2$, $0<r<1$. For two separate circles, at the first time the signs agree swap the tails strictly after that time, closing with interchanged successors. This bijection preserves weights and all unordered pairs on the event of at least one agreement. The separate-circle probability of no agreement at a site is
$$
      \frac{((1+r^2)/2)^M+r^M}{(1+r^M)^2}
$$
by the eigenvalues of the entrywise square of $K$. Interchanging closures decreases the normalizer. Thus the unordered overlap is at least one minus $V$ times this probability, tending to one at $s=2M$ for fixed $r$. Yet the labeled boundary signs have correlation zero in law 0 and $(r+r^{2M-1})/(1+r^{2M})\ge r$ in law 1. Testing the mean product across independent sites has exponentially small errors.

Even for an exact scalar coupling the loss $CV$ allows hidden slow levels. Tensor with an unobserved independent sign with ratio $r=e^{-g/m}$, $m$ inverse spacing. The observed laws are unchanged while $P$ is multiplied by $(1+r^{2M})/(1+r^M)^2$. At fixed positive $M/m$ this approaches $1/2$ as $g\downarrow0$. For fixed $g>0$ it tends to one as the physical duration grows. Its centered norm ratio at an additional $h$ steps is $r^h$ after any wait. The massless even Gaussian of [OR263 §5](orbit263.md) can likewise be appended without changing the observed laws and fails that purity test.

**Decision.** The trace-preserving local motion removes the extensive $\log\beta$ factor. The labeled comparison still pays order $V$ on the [UV235](outside235.md) tuning at the physical aspect under §5. For unordered scalar records the size below this order remains open. Retain the opposite-row comparison after integrating the histories for the actual OR263 target. These bounds neither supply the required physical heat estimate nor establish matching, vacuum uniqueness or the mass gap.

**Search and checks.** Default-code and open-PR searches for “Wilson plaquette trace submersion”, “plaquette Jacobian local curl rank” and “Wilson closing trace matching” returned no matches. Targeted literature search on local plaquette-trace Jacobians and weak-coupling torus matching did not identify this argument. The local lemma is used only on independent added noise conditional on a field. [The runner](flow264.py) tests the rank, the affected slots including wraps in both gluings and the sign bijection. It does not verify the analytic inputs.
