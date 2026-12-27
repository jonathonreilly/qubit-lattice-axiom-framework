# CL216. Microscopic heat and a shorter contact test

27 December 2026 UTC. Keep the isotropic four-dimensional Wilson SU(2) transfer $T$ of [AH216](adhesion216.md), including both half weights and the temporal integration against probability Haar. Let $V=s^3$ for integer spatial side $s\ge3$ and $G_b=\log\operatorname{Tr}[(T/\|T\|)^b]$. For every $\beta\ge1$ and integer $b\ge1$,
$$
                        G_b\le G_1\le C_0 V+\tfrac92\log\beta .       \tag{1}
$$
Consequently [AH216 (4)](adhesion216.md) holds for all sufficiently large $\beta,s$ at every integer period
$$
                        B\ge C(1+\log\beta/V).                         \tag{2}
$$
Here all constants are absolute. In particular any two adjacent complete rows on this ordinary circle have affinity at most $e^{-cV}$ against every product probability. The binned version retains AH216's diameter requirement. The sufficient period in (2) is bounded when $\log\beta\le V$.

## The one-step heat, including the three winding directions

Write $p$ for Haar mass of the identity ball of chord radius $\beta^{-1/2}$ and $z$ for the one-face integral of $e^{-\beta h}$. Both are comparable to $\beta^{-3/2}$ by the three-dimensional radial Haar density near the identity and a Gaussian tail. On a spatial spanning tree fix all links to identity, transporting the remaining $2V+1$ by the gauges determined from that tree. Given the tree variables, those transformed links are still independent Haar. Take the trial unit vector proportional to the indicator that all transformed links lie in the ball. For two such rows separately gauged, the time transports are again integrated against product Haar. Retain those lying within the same radius of the transport at one root, of mass $p^{V-1}$. Every face has bounded cost by the chord triangle inequality. The Rayleigh quotient gives $\|T\|\ge e^{-C V}p^{(2V+1)+(V-1)}$.

In $\operatorname{Tr}T$ retain just the temporal faces on a spatial spanning tree. Integrating the time transports from the leaves gives $z^{V-1}$ regardless of spatial links. In addition one can retain $(d-1)(s^d-1)$ spatial faces on a $d$-torus with integral exactly the corresponding power of $z$. For $d=1$ take none. At the wrap from first coordinate $s-1$ to zero retain the crossing faces along a spanning tree of the transverse torus. First integrate the wrapping first-direction links from the leaves, yielding $s^{d-1}-1$ factors. On each nonwrapping step retain all faces containing direction one. Integrate transverse links from layer $s-1$ down through layer 1, obtaining $(d-1)(s-1)s^{d-1}$ factors. At each elimination the link occurs once in its sole remaining selected face. On layer zero retain the recursively selected transverse faces, giving the claimed count. All dropped weights were at most one. Taking $d=3$ gives $\operatorname{Tr}T\le z^{3(V-1)}$, proving (1) by positivity and monotonicity of the normalized heat.

Compare Paulo A. Faria da Veiga and Michael O'Carroll, [proof of Theorem 1, p. 33](https://arxiv.org/pdf/2205.07376#page=33). Their finite hypercubic stability upper integrates successive horizontal planes for free boundaries, then drops additional periodic terms. Here the transverse wrap trees are retained to avoid a surface times $\log\beta$ cost, and the lower is for the actual one-step Perron root.

## Consequences and limits

To apply AH216 §3, its factorized three-bond subprobability costs at most $\exp(-c_1 V)$ in affinity against an arbitrary product, on the joint face input [TM138 (1)](tails138.md). Cauchy on the remaining $B-3$ bonds costs at most $\exp((G_{B-3}-G_B)/2)$. For $B\ge4$, convexity in the period gives
$$
             G_{B-3}-G_B\le 3(G_1-G_B)/(B-1)\le 3G_1/(B-1).
$$
Take $C$ in (2) large enough that this last expression is at most $c_1V$. This proves the shorter-period assertion and gives the same obstruction to low ordinary rank at fixed total entrywise error below one.

AH216's stationary lower now gives $2cV\le G_2\le C_0V+\tfrac92\log\beta$ at sufficiently large side and coupling. Thus this contact scale really is extensive when $\log\beta=O(V)$. The upper (1) alone allows all massless and hidden-state controls of AH216 §4. It does not justify an extensive lower at a growing period. Keep [AH216 (2)](adhesion216.md) at the separated windows as the open test. [Exact finite checks](close216.py) verify the elimination orders, wrap counts and log convexity comparison in sample cases.
