# LR55. When two conditional Wilson lines can separate

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lead55. Same-family working proof. [Prior scope](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round55.md) · [SC55](star55.md) · [AG26](aligned26.md). No empirical input, independent or formal verification. The test here concerns separated **replicas** and does not bound the conditional spectral gap of a line.

## 1. What two draws can disagree on

Use the original four-dimensional isotropic Wilson SU(2) law of SC55, half trace, probability Haar, $\beta\ge2$, all temporal links retained. Pin arbitrary spatial end rows. Consider one spatial link followed in time. Leave every other link fixed in a conditional redraw of this line, including all the temporal links and its end values. Draw two copies independently from this conditional law, **with a common exterior drawn from the true pinned slab**. Equivalently keep the actual line and take a fresh conditional sample. Each full configuration has the original slab marginal. The two full configurations are not independent.

At a free time on the line write $u,u'$ for the two link values. Write $f_i$, $1\le i\le4$, for the four spatial staples at that link, in coordinates where the action uses the inner products $u\cdot f_i$, and $A=\sum_{i=1}^4 f_i$. These four variables belong entirely to the common exterior. Set
$$
 0<\eta\le2,\quad \zeta>0,\quad
 t=\min(\eta^2/64,\eta\zeta/16),\quad
 c=\min(I(1/2),t^2/24),\quad p=\min(1,2^{3/2}e^{-\beta c})
$$
with $I$ from SC55 (1). Uniformly in the endpoint rows,
$$
      \Pr\{|u-u'|\ge\eta,\ |A|\ge\zeta\}\le12p.                    \tag{1}
$$
For any $s$ specified distinct interior times, the probability of this event at **all** of them is bounded by
$$
                            12^s p^{s/36}.                                      \tag{2}
$$
These estimates also hold with other spatial rows pinned and their values excluded from the list of times. In particular one can work in any one of the four arcs of [PB55](pinned55.md), conditioning simultaneously on the middle row $X$ and its two neighbors $Y$. Thus the displayed probability upper bounds carry over to the absolute expectation of the event times $|f(X)g(Y)|$ for *arbitrary* unit readings, by Cauchy. Independence of fresh labels across different tests is not implicit in this assertion.

**Forces in both samples.** In either marginal let
$$
       S_e=U_e\cdot H_e,\qquad D_e=H_e-S_e U_e ,
$$
where $H_e$ is the full six-staple field. The last exponential-moment argument in SC55 §1 actually gives $\Pr(S_e\le1/2)\le e^{-\beta I(1/2)}$ with its same seven-link conditioning, since it tilts $S_e$ itself. Also
$$
        \Pr(|D_e|\ge t\mid\text{all other links})
                         \le 2^{3/2}e^{-\beta t^2/24}.                       \tag{3}
$$
In fact $|D_e|^2\le12(|H_e|-S_e)$. The conditional exponential moment of $\beta(|H_e|-S_e)/2$ is $Z(r/2)/Z(r)$ with $r=\beta|H_e|$, $Z(r)=\int_0^2 e^{-rv}\sqrt{v(2-v)}\,dv$. Substitute $v=2w$ in the numerator and compare integrands. This also covers zero field. See §4 for a related single-link estimate.

Take the four parallel neighboring spatial links used to form the four staples as in SC55. For any one of them all of its plaquettes except the shared one are identical in the two samples. This holds also for its two temporal plaquettes, since the spatial line is at another position. In the common isometric coordinate $f_i$ the **difference** of its forces is exactly
$$
                             P_{f_i^\perp}(u-u') .
$$
An isometry taking that neighbor to its staple uses no variable of the resampled line. Consequently unless one of the two central $S_e$ is below $1/2$ or one of ten forces (central and four neighbors, in both samples) exceeds $t$, a separation $|u-u'|\ge\eta$ implies, for $v=(u-u')/|u-u'|$,
$$
  |P_{v^\perp}f_i|\le 2t/\eta,\qquad
  \big|v\cdot A-\sum_i \operatorname{sign}(v\cdot f_i)\big|
                                   \le16t^2/\eta^2 .
$$
But $v\cdot u=|u-u'|/2$ and $v\cdot u'=-|u-u'|/2$. In either sample $|H_e-A|\le2$ by the two temporal staples. Using $H_e=S_e U_e+D_e$ in both samples gives
$$
                  -2+\eta/4-t\le v\cdot A\le 2-\eta/4+t.
$$
Since $t+16t^2/\eta^2<\eta/4$, the four signs must split **two and two**. In particular $|A|\le8\sqrt2\,t/\eta<\zeta$ by approximating each $f_i$ by its signed $v$. This proves (1).

For (2), assign one of the twelve exceptions to each specified time. The commonest exception fixes a **single marginal**, link position relative to the line and type of bound, and occurs at least $s/12$ times. Keep the largest subcollection in one residue modulo three. At that spacing the event fields at other retained times are measurable off the current seven-link set. Indeed the central event at time $k$ involves its own row and temporal crossings to rows $k\pm1$, while all its seven free links are on that row or those crossings. For a neighbor force only the link itself needs to be left free. Apply the conditional probability bounds successively. This yields (2) by summing over assignments. Multiplying the two marginal probabilities as if both exteriors were independent would be invalid.

## 2. A test on an actual proposed obstruction

Deep Bhattacharjee, Ushashi Bhattacharya, James Montgomery Lockwood and Tristan Romanov, [*Explicit lattice Yang–Mills mass gap for every compact simple group reducing the continuum gap to one cube*, v5, Proposition 11.22, pp. 66–67](https://hexagonmath.org/pdf/2610.00341v5#page=66), give a ten-step line obstruction for SU(2) with an exterior chosen in their forest coordinates. They prescribe the four transverse fields, complete a square with a palindromic sequence and use a sign-changing trial across two wells. The energy of any crossing of opposite fourth-coordinate signs is at least $1/1280$ in the completed-square cost, via the simultaneous pairs $\pm e_i/2$ for $i=1,2,3$. They use small balls for the top eigenvalue and then the odd trial. Only the profile and its separated directions enter here. In the displayed ball integral on p. 67 the small-radius coefficient for probability Haar is $2/(3\pi)$, less than the displayed $8/(3\pi^2)$. The weaker bound $\epsilon^3/24$ used for the trial follows for $0\le\epsilon\le1$ from $\sin t\ge2t/\pi$ with coefficient $8/(3\pi^3)$. No conclusion of their gap argument is needed.

For that profile
$$
  (r_0,\ldots,r_9)=(e_1,-e_1,e_2,-e_2,e_3,-e_3,e_3,-e_2,e_2,-e_1)/2,
   \quad A_k=2r_k-r_{k-1}-r_{k+1}
$$
with cyclic indexing. Its transverse field lengths are $2$ and $\sqrt{5/2}$, both bigger than one. The ideal line values $r_k\pm(\sqrt3/2)e_4$ have mutual separation $\sqrt3$. On $s$ such layers in the true raw slab, the two events that the line tracks one or the other profile within $1/4$ at each layer have conditional probabilities $p_+,p_-$ satisfying
$$
 E\big[\mathbf1_{\{\min |A_k|\ge1\}}p_+p_-\big]
                  \le 12^s p^{s/36}\qquad (\eta=\zeta=1).                \tag{4}
$$
The profile is a test of conditional weights under the original Wilson dynamics, not a conclusion on the occurrence of that prescribed exterior in a different gauge. One may choose the two centers of the events measurably from the exterior, in any common frame, provided their separation at each time is at least $\sqrt3$. The bound is on the **average**, by independent conditional draws and (2). In particular the exteriors on which both events have conditional probability at least $a_0>0$ cost at most the right side divided by $a_0^2$ within the displayed field class. A union bound may count all starts, spatial positions and directions by $3n^3$ times the slab length for contiguous runs of a given length. No small probability for a fixed exterior or for a single well in isolation follows. The bound does not resolve traps with tiny conditional weights or a correlation carried by the exterior itself.

## 3. A bound on the remaining small fields in a block

For a cube of $L^4$ sites lying wholly on free time rows, $2\le L\le n-2$, let $H$ be the sum of $1-\operatorname{Re}U_p$ in half trace over the internal plaquettes. This estimate is uniform conditional on **all links other than those with both endpoints inside the cube**:
$$
             E e^{\beta H/2}\le e^{24\beta L^3+26L^4},\qquad
             EH\le 48L^3+52L^4/\beta.                                   \tag{5}
$$
The bound on $L$ keeps the two external layers distinct. A periodic spatial wrapping of the interval of sites itself is harmless.

For the proof use the open-box Wilson probability on just those internal links. There are at most $24(L-1)L^2$ crossing plaquettes containing internal links. Choose a face of the box and then a tangential direction and an edge in it. Each crossing plaquette reads that **one** internal link. The internal marginal of each link under the open law is Haar by gauge invariance. Thus the denominator for the tilt by the external half traces is at least one by Jensen, while the numerator costs at most $e^{24\beta L^3}$.

For the open ratio $Z_{\rm open}(\beta/2)/Z_{\rm open}(\beta)$ gauge a spanning tree. The number of independent nontree variables is $k=3L^4-4L^3+1$. In the recursive axial tree of [H17](heat17.md) without any wraps they can be replaced by $k$ internal plaquettes of independent Haar reference. In each next layer the mixed plaquettes determine the new tangential links successively from the previous layer, with the base box treated recursively. Dropping other plaquettes bounds the numerator by $(3\beta^{-3/2})^k$ as in [RC55 §3](rare55.md). For the denominator keep all nontree links within $1/(3\sqrt\beta)$ of identity. This costs Haar volume at least $(\beta^{-3/2}/324)^k$, and $\beta H\le(16/3)L^4$. Since $16/3+3\log972<26$, this proves (5).

In particular, simultaneously on all such interior cubes of side $L$ inside a four-arc bridge, the bound
$$
                    H\le 48L^3+(52+2t_0)L^4/\beta
$$
fails with probability at most $4jn^3e^{-t_0 L^4}$ for $t_0>0$. A cube containing a stride reading may require the other conditioning. For $L\le j$, assign each cube to one of $X,Y$ with no pinned row in it, so that (5) is valid conditional on that reading. This gives both bounds needed in [SC55 (3)–(4)](star55.md), with $\delta=4jn^3e^{-t_0 L^4}$, for deleting the exceptional cubes before testing the retained correlation. Cubes touching the two outer rows are not included.

For a more direct use of (1), choose a spatial link uniformly among $3L(L-2)^3$ possibilities, with a spatial base in the inner $(L-2)^3$ and any time in the cube, $L\ge3$. One may fix $X,Y$ simultaneously provided the cube lies strictly in one arc. At a center with $|A|<1$ its four spatial actions sum to at least three. Each internal spatial plaquette is counted at most four times. Consequently the chance that a fresh conditional line copy differs by at least $\eta$ at this random link is at most
$$
          12p+\frac{4(48L^3+52L^4/\beta)}{9L(L-2)^3},\qquad \zeta=1.      \tag{6}
$$
For $L$ of order $\beta$ and $\eta$ fixed this is $O(1/\beta)$. The bounds hold with arbitrary common exterior rows of the arc. Each redraw concerns one line only. This is **not** an estimate for a site chosen by the values of a slow eigenvector.

## 4. Why small differences do not prove mixing

A simple vacuum with a zero lower edge can have much smaller differences. Take independent fair signs indexed by $h\ge1$ with continuous-time refresh rates $1/h$. In the infinite product law the finite sign monomials are a complete orthonormal basis with energies $\sum_{h\in A}1/h$. Thus only constants have energy zero. At cutoff integer $b$ use $1\le h\le b^2$ and mesh $a=1/\lceil e^b\rceil$, with exact sampled transitions and a stride of $1/a$ steps. The finite products converge on cylinder functions. The chance that two independent bridges of duration $T\le1$ with the same endpoints at coordinate $h$ disagree at a fixed time, **averaged over stationary endpoints**, is at most $2(1-e^{-T/h})$ by comparison with the initial sign in each copy. Uniform averaging over the $b^2$ sites gives $O(\log b/b^2)$. But the one-stride angle approaches $1/\sqrt2$ at $h=b^2$ by [OF55 §4](outside55.md). In the limit, the squared norm of the bounded reading $\sum_h 2^{-h}\sigma_h$ after wait $w$ is $\sum_h4^{-h} e^{-2w/h}$. Its ratio after a further fixed positive interval tends to one. Any finite initial segment becomes negligible by comparison with the next index. This is a control of the random-site inference only, without the pinned-row uniformity or the Wilson fields.

The cited [v5, Proposition 11.6, p. 54](https://hexagonmath.org/pdf/2610.00341v5#page=54) uses a bound on the second derivative along a left generator of norm one for the negative trace metric, a Haar tilt and independent Gaussian averaging for force moments. Its centered divergence vanishes against tests independent of the link. Here (3) uses the Euclidean unit quaternion tangent norm and the explicit conditional density, and the **change** in a neighboring force between two samples is essential. Default-branch and open PR queries included “conditional Wilson action”, “pinned staple”, “Wilson open boundary”. No files returned. PR returns included [10114](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10114), [10131](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10131), [10133](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10133) and [9868](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/9868). No priority claim.

[Diagnostic](line55.py) · [output](LINE55.txt). Next treat the two-versus-two nearly parallel staple arrangement under both exterior readings, or bound the prediction through the exterior itself. In particular (4) cannot substitute for a bound on all normalized directions in the four-arc angle.
