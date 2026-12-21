# CP142. One long orientation and six equal sums on the Wilson cube

21 December 2026 UTC. Working proof, same-lineage checks only. Use pure isotropic four-dimensional SU(2) Wilson theory, probability Haar, face cost $\beta(1-\operatorname{ReTr} U_p/2)$ at $0<\beta<\infty$. Every transfer includes both spatial half weights, temporal link integration and vertex projection.

Fix integers $k\ge 1$, $t\ge4$, $M=kt\ge1024$, $n=2M$. For a variable side $l$ write $C_l$ for the **raw** Wilson partition on $l\times n^3$ averaging the eight electric twists with one specified **long** axis $i$ as time. Use $A=C_n$ and write $B_M$ for the average at $l=M$ with the short axis as time. The desired quantity is [the two-orientation defect](orientation141.md) $r=B_M C_M/A-1$.

## 1. Test and bounds

Only one orientation at the shorter side $t$ is needed in the two-copy test. Put
$$
 S=\frac{C_{2t}}{C_t^2},\qquad \rho=\frac1{2S}.
$$
For the actual Wilson integrals $0<S\le1$. If $k\ge4$ and $S>1/2$, put $D_*=S^{-1}-1$. Then
$$
 0\le r\le (1+D_*^k)(1+D_*^k+7\rho^k)-1.                 \tag{1}
$$
A sharper alternative for $k\ge3$ and $0\le d<1$ is
$$
 S\ge \frac{4(4+d^2)}{(4+d)^2}\quad\Longrightarrow\quad
                      r\le d^k/4 .                                  \tag{2}
$$
In particular each row suffices for $r\le1/316$. The aspect changes with the row.

| $k$ | $n/t$ | Sufficient $S$ | $d$ for (2) |
|---|---|---|---|
| 3 | 6 | .906 | .232 |
| 4 | 8 | .876 | 1/3 |
| 6 | 12 | .843 | .482 |
| 8 | 16 | .828 | .578 |
| 24 | 48 | .690 | use (1) |
| 32 | 64 | .637 | use (1) |
| 64 | 128 | .564 | use (1) |

For the target $r\le1/108$, at $k=4$ it suffices that $S\ge .852$ by (2) with $d=.437$. At $k=32$ it suffices that $S\ge .616$ by (1).

A fixed margin over $1/2$ suffices for a sufficiently large **fixed** $k$ if it holds at the resulting geometry. No monotonicity in the aspect or comparison of the difficulty of the different rows is assumed. The physical upper remains open.

## 2. One list at three periods

Use [CR141 §§1–2](critic141.md) and [the orientation proof §§1–2](orientation141.md). Read the variable side as time 0. Write $T_b$ for the transfer in the magnetic background $b\in\mathbb F_2^3$, using the spatial pair complementary to each bit, $P_q$ for the electric character projection, $\lambda=\|T_0\|$, and $Z_b(q;l)=\operatorname{Tr} P_q(T_b/\lambda)^l$. Deleting incident twists in other readings gives $\|T_b\|\le\lambda$. The crossing kernel and equal magnetic multipliers give operator positivity. Keep this same ordinary divisor for all four magnetic blocks.

Put $I=\{b:b_i=0\}$. Take all $t$th powers $y_j$ of normalized transfer eigenvalues in the sectors $b,q\in I$, ordered decreasingly with multiplicity and padded by zeros. The ordinary neutral Perron one is first. In the short reading two of the three electric bits along $i$ in the long reading give precisely these four magnetic choices. Averaging the third gives the even projection on the $i$-flip. Thus
$$
 m_p=\sum_j y_j^p=4C_{pt}/\lambda^{pt},\qquad m_{2k}=4(1+a),
 \qquad 1+a=Z_0(0;2M)=A/\lambda^{2M}.
$$
The last equality uses the cube. Write $1+h=Z_0(0;M)$, $1+c=m_k/4$. Then
$$
 r=\frac{(1+h)(1+c)}{1+a}-1,\qquad h,c\ge a\ge0,\qquad
 S=4m_2/m_1^2\le4/m_1\le1.                                       \tag{3}
$$
Here $0\le y_j\le1$. In particular $m_1\ge4$ and $y_8\le m_1/8\le\rho$.

## 3. Six sums and the cost of the eighth level

At $l=n$ put $F(b,q)=Z_b(q;n)$ on $I\times I$, and $L=F(0,0)=1+a$. There is more than just the sum $4L$ at this period. Write $J$ for interchange of the two transverse bits in $I$. For $v=(b,q)$,
$$
 F(v)=\tfrac14\sum_{w=(d,p)\in I\times I}
               (-1)^{q\cdot Jd+p\cdot Jb} F(w).                      \tag{4}
$$
Indeed at fixed $b$ average the electric bit $e_i$ in the raw twist table divided by $\lambda^n$, leaving the other electric bits $u\in I$. The result is $\sum_q(-1)^{q\cdot u}F(b,q)$. Interchanging 0 and $i$ on the cube keeps the averaged bit and interchanges $(u,b)$ with $(Jb,Ju)$. Fourier inversion in $u$ gives (4). No continuum duality is used.

Write $\chi(v,w)$ for the sign in (4). Number vectors by $4b+q$ using the binary integers $0,1,2,3$ for each pair of bits in the same order. Consider the six sets
$$
\begin{array}{lll}
 (1,8,11,13,15)&(1,9,10,12,14)&(2,4,7,14,15)\\
 (2,5,6,12,13)&(3,4,6,10,11)&(3,5,7,8,9).
\end{array}
$$
Each nonzero vector occurs twice. Within a set $Q$, distinct vectors have $\chi=-1$ by substitution. Its five vectors and their ten pair sums therefore exhaust the fifteen nonzero vectors. Indeed any four of the five are independent since their binary pairing matrix has zero diagonal and ones off the diagonal, and squares to the identity. For $w$ zero, in $Q$, or a pair sum, $\sum_{v\in Q}\chi(v,w)$ is respectively $5,-3,1$. Thus on summing (4) over $Q$ and writing $H=\sum_{v\in Q}F(v)$ we have $4H=5L-3H+(3L-H)$. In particular
$$
                  \sum_{v\in Q}F(v)=L=1+a
                  \qquad\text{for all six sets}.                      \tag{5}
$$
As a first consequence $a\le\sum_{j>7} y_j^{2k}$. Otherwise at least two of the first seven levels would belong to the origin, and at least two to each of the six sets by the cap of one per level. The remaining five places could supply only ten incidences.

For the stronger estimate put $m_1=4+z$, $u=Z_0(0;t)-1$ and $v_*=z-u$. The sum of the $y_j$ outside the ordinary neutral list is $3+v_*$. Its $2k$th moment is $3+3a$, so $v_*\ge0$. For $S>1/2$ we have $z\le4D_*<4$, $a\le z/4<1$. In each of the six sets the sum at $t$ is at least $1+a^{1/(2k)}$ by (5). Indeed a list in $[0,1]$ summing to $1+x$ with $0\le x<1$ has $2k$th moment at most $1+x^{2k}$ by the power bound in §5, and larger sums already suffice. Summing with the actual double incidence gives $v_*\ge3a^{1/(2k)}$. Hence every neutral excitation at $t$ is at most $\min(u,v_*/3)$, and
$$
             h\le u\min(u,v_*/3)^{k-1}\le (z/4)^k\le D_*^k
                   \qquad (k\ge4).                                 \tag{6}
$$
For $u\le z/4$ use $u^k$. On $[z/4,z]$ the derivative of $u(z-u)^{k-1}$ is $(z-u)^{k-2}(z-ku)\le0$. The restriction $k\ge4$ matters in this step. Section 5 uses a different bound for $k=3$.

## 4. The two charge alternatives

Use the singleton inequalities of [CR142 §1](critic142.md) at $t$. For clarity, the ordinary charges $Z_0(q;t)$ with $q\ne0$ are each bounded by the common singleton sum $X$ (the value for one singleton). The complementary charges $Z_q(q;t)$ are each bounded by their common singleton value $U$. For the second assertion convolve the six-bit twist table with $(-1)^{e\cdot b}/8$. Electric Fourier inversion replaces $Z_b(q;t)$ by $Z_{b+q}(q;t)$ in every reading since the sign is permutation invariant. The singleton comparison in either table pairs electric choices differing at one bit. With that bit absent each term dominates its partner by deleting the incident flip in the corresponding crossed reading, using nonnegative Fourier coefficients. Thus the inequality needs no entrywise positivity of the transformed table.

The ordinary block in $m_1$ contributes at least $4X$ since the two-bit value is at least $2X-Z_0(0;t)$ by the sign inequality under positive electric twist weights. Each of the two singleton magnetic blocks in $I$ contributes at least $2U$, since its neutral Fourier coefficient dominates that character by positivity of the original integrals. Hence $4X+4U\le m_1$, giving $\min(X,U)\le\rho$.

Choose the ordinary or the complementary sum accordingly. Each of its seven nonzero charges now costs at most $\rho^k$ at period $M$, by powering all entries. Both raw sums dominate $C_M$ in the long reading by their unit neutral coefficient [CR141 (2)](critic141.md). Consequently $c\le h+7\rho^k$. This proves (1) by (3) and (6).

## 5. Shorter aspect

For entries in $[0,1]$ summing to $j+x$ with $j$ integral and $0\le x\le1$, their $p$th powers sum to at most $j+x^p$ for $p\ge1$. Transfer mass to the larger of two fractional entries until one reaches a boundary and take limits of finite truncations. Under (2), (3) gives $m_1=4+z<5$. The power bound at two gives $S\le4(4+z^2)/(4+z)^2$, decreasing up to $z=1$. Hence $z\le d$.

Let $u=Z_0(0;t)-1$ and $v=z-u$. After removing the entire ordinary neutral list the remaining first and $2k$th moments are $3+v$ and $3+3a$. In particular $v\ge0$, $3a\le v^{2k}$ and the remaining $k$th moment is at most $3+v^k$. Each ordinary neutral excitation at $t$ is at most both $u$ and $v$, the latter because its $2k$th power is at most $a$. Therefore
$$
 h\le u\min(u,v)^{k-1},\qquad 4c\le h+v^k,\qquad
 4r\le (5+h+v^k)h+v^k\le 6h+v^k\le z^k .
$$
For the middle inequality use $h+v^k\le u^k+v^k\le1$. For the last, the binomial terms in $(u+v)^k-v^k$ pay at least $(2^k-1)u\min(u,v)^{k-1}$. This proves (2) without the charge alternative.

## 6. Independent draws and adverse examples

For even $t$, propose $b\in I$ uniformly, one independent uniform $i$-flip bit per half arc, and all links by probability Haar. Weight by the full Wilson integrand before normalization. The two antipodal rows have density $K_b(x,y)^2/(4C_t)$ **jointly** with $b$, against counting measure and two Haar rows, where $K_b$ is the even $i$-projection times $T_b^{t/2}$. The product of two independent prior projections gives the same projection. Draw two independent copies including the backgrounds.

Return zero for unequal backgrounds. For equal $b$ hold the four rows, and draw one fresh assignment of the two end rows as in [CP140 §2](common140p.md), with probabilities proportional to
$$
 l=K_b(x_1,y_1)K_b(x_2,y_2),\qquad w=K_b(x_1,y_2)K_b(x_2,y_1).
$$
Return eight for the crossed assignment and zero otherwise. Interchanging the two $y$ rows replaces the numerator $8l^2 w/(l+w)$ by $8w^2 l/(l+w)$. Averaging gives $4lw$. Integrating and summing over $b$ gives $4\cdot4C_{2t}/(4C_t)^2=S$. Conditional assignment uses first powers. A fair proposal with two independent half-arc interiors, temporal links and prior bits, accepted with their product of Wilson half weights at fixed $b$, realizes it. Hold the four rows and common accepted background on each retry. With $J_*=12\beta t n^3$, the expected total cost is at most $3e^{J_*}$ proposals per trial. Hoeffding gives absolute accuracy $v_*>0$ except with probability $\eta$ using $\lceil32\log(2/\eta)/v_*^2\rceil$ independent trials. None of this asserts practical cost or a uniform inference from sampled data.

A sharp caution is the abstract list with four identical blocks, each an even neutral transfer with powers $1,x$ at $t$ and all other characters absent. Take $P+r_0(I-P)$ on two states for $P$ a positive rank-one orthogonal projection and $r_0^t=x\in(0,1)$. The full twist table at each period is constant across all six bits, and the four sectors in (4) are $q=0$. Then
$$
 S=(1+x^2)/(1+x)^2,\qquad r=(1+x^k)^2/(1+x^{2k})-1.
$$
As $x\to1$ the purity tends to $1/2$ from above while $r\to1$. The stationary probability of the second state can tend to zero independently. Identifying the two background draws would multiply the mean by four even here. Thus there is no uniform improvement to $1/2$ in these spectral data, and a fixed margin at the specified aspect matters. With one fixed positive physical energy and sufficiently long fixed physical $t/m$ the same control passes. With $m$ independent such modes it fails as $m\to\infty$ despite the gap. In the parity-even massless scalar without the zero oscillator, the 21 two-boson levels from the six unit momenta each have $ME\le2\pi$, giving $h\ge21e^{-2\pi}>1/316$. Equation (3) alone rules out passage for any comparison satisfying that lower, as for a single neutral level with $ME\to0$. These are controls, without a claim of a Wilson realization.

## 7. Physical order and decision

At the actual first finite crossing of [CQ111 (5)](calibrate111.md) take fixed $k$, even $t$, $kt/m\to T_*>0$ finite on dyadic $m$. A passing row eventually gives the [orientation implication](orientation141.md), hence on [AP138](application138.md)'s motion, coupling and matching inputs, space first and then the common strictly buffered completion, relative centered norm at most $e^{-T/(100T_*)}$ after every previous wait. This gives a simple vacuum there, subject to those inputs. No identification or totality on the intended interacting theory is proved.

Conversely on [RC141 (5)](rate141c.md)'s positive lower rate input every fixed row eventually passes at sufficiently long fixed physical time. Start from its passing seed with one of the unit-coefficient sums and use [CR141 §2](critic141.md) to get exponentially small excess at time $t$ on side $2t$ as $t/m$ increases, uniformly after refinement. Enlarge all three sides to $2kt$ at the same time $t$ by CR141 (5) with $x=t$, at factor at most $(2k-1)^3$ on log heat. This sum dominates $C_t/\lambda^t$ after normalization, and $S\ge 16/m_1^2$ by $m_2\ge m_{2k}$. Thus the required fixed thresholds follow. The order and the fixed aspect matter. No lower bound on $S$ that reaches a row has been established on the crossing itself. By [MC141](motion141c.md) and (2), $S$ cannot even tend to one at every sufficiently long fixed physical time for $k\ge3$.

**Decision.** Try $C_{2t}/C_t^2\ge .876$ at $n=8t$, with the long orientation only. [The local replacement (1)](precision141.md) applies to both integrals with this choice of time and its zero spatial-period indicator. A fixed strict margin absorbs the relative approximation error. The period is shorter than in the two-orientation test at the same final side. The proof gains tolerance by using the same spectrum at all powers. Replicating data from an unrelated size would destroy (4).

## 8. Sources and replay

[Exact controls](period142.py) check each of the six incidence and sign sums in §3, construct invariant and perturbed tables, remove a tail position, and check the assignment law and the rational thresholds. Run `python3 -B -W error period142.py`. The control with two modes in each of four blocks fails when one starts the tail at the ninth term. For the twist convention compare Philippe de Forcrand and Lorenz von Smekal, [equations (3)–(6), p. 2](https://arxiv.org/pdf/hep-lat/0107018#page=2), with two colors and zero vacuum angle. For the support product bound compare Aline Bonami and Saifallah Ghobber, [equation (3) and discussion, p. 2](https://arxiv.org/pdf/1003.5060#page=2). That bound on (4) would force only four occupied sectors. It would allow arbitrarily many levels in one of them. Section 3 uses the cap **per level** and charges the thermal mass outside the first seven. Targeted main and open-PR searches for crossed purity and Wilson magnetic transfer, including the broader references #10131 and #10172, and searches on twist free energies and finite Fourier uncertainty supplied no further estimate used here.

Following [the Alpöge reading](reading-alpoge.md) and [JP141 §6](period141.md), I revisited Levent Alpöge's [original outline with Claude](https://alpo.ge/remark.pdf), p. 1, p. 3 n. 4 and p. 4 items 8–10, 12 and 14–16. The proposed chain length of order $\sqrt X$ seeks multiplicity. The seesaw identifying a common Bessel period still leaves norm, level, divisibility and additional averaging costs. Selected checks in the [November mirror][nov] follow.

* Under Formalism/ThetaLiftIndependence, Statement.lean 232–276 requires subspace preservation under adjoints for composition and matching block dimensions for the determinant product. ThetaOrbitSums/ChainScalar.lean 10–30 proves the adjoint membership by induction.
* Under Development/AbelianVarietyTheory/Proofs, TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 starts from a tower and three rung laws and alternates steps to an even terminal index. DecoratedLatticeProofs/SeeSawPeriodsLinearRelationsDoubleStep.lean 93–150 uses the common subgroup intersection, union of finite supports, Haar and invariance inputs and a weighted vanishing hypothesis at each argument.

The December Alpöge–Anonymous–Claude release is separate. See Andrew Sutherland's [source inventory](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). In the [December mirror][dec], M29208.lean 18–39 and 45–58 define the nonnegative shares, the displaced finite comparison and the prime-ideal normalization. M71675.lean 18–48 retains separate metric and weighted costs. M56340.lean 18–30 and 284–328 uses five inputs for the square-scale comparison, then weights individual bounds by the nonnegative shares. M62381.lean 21–87 uses $0<\delta<1/2$, bounds the log cost and fits the split prime to the range at $\lceil\sqrt x\rceil$. M98999.lean 12–62 uses $0<\delta\le1/2$, bounds each share by one and splits at the supplied cutoff before bounding the removed tail. The Wilson proof above uses a different common period, the exact cube at $2kt$, and pays for the entire removed tail there before returning to $kt$. It imports no arithmetic lifting, cancellation or divisibility theorem. These were selected source inspections. Neither archive comparison nor Lean replay was performed here.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P
