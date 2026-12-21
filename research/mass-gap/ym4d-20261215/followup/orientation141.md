# A projected Wilson test from two orientations and complementary fluxes

21 December 2026. Working proof on [FX138 §1](flux138.md), [CP140 §2](common140p.md) and [the signed twist sum](critic141.md). The estimates through (5) below are finite-volume Wilson inequalities. No running, continuum identification or phase assumption enters them. Independent verification remains open.

## 1. One measured quantity

Use the pure isotropic four-dimensional SU(2) Wilson theory, probability Haar and cost $\beta(1-\operatorname{ReTr}U_p/2)$ per face, $0<\beta<\infty$. Every physical transfer includes both spatial half weights, all temporal integrations and gauge projection. Fix an integer $M\ge64$, $n=2M$. Write $B$ for the raw partition on $M\times n^3$ averaging the eight electric twists with the short direction as time, and $C$ for the raw average on the same torus with one long direction as time. Let $A$ be the analogous sum on $n^4$. The short-orientation antipodal purity is $S=A/B^2$ when $M$ is even. Define
$$
                    r=\frac{BC}{A}-1=\frac{C/B}{S}-1.                \tag{1}
$$
The ratio requires both normalizers. No sum over magnetic backgrounds needs to be measured. On the positive Wilson measure, use CP140's independent copies of the **mixed** circle and one conditional swap $U'$ given two short labels. The label is chosen before weighting. With $p=B/(B+C)$ the expectation of
$$
               (1+d)\,1_{BB}U'-\tfrac12\,1_{\text{unlike}}
$$
is exactly $p^2 S(d-r)$. Thus the test $r\le d$ uses only the smaller geometry. The range length for $d\le1/316$ is below 3. For accuracy $v$ on the mean and failure probability $\xi$, $\lceil9\log(2/\xi)/(2v^2)\rceil$ independent trials suffice by Hoeffding. Each costs at most $3\exp(12\beta Mn^3)$ proposals in expectation under CP140's exact Haar implementation. Shared fields or shared outer labels would alter the mean. Estimating a mean numerically cannot certify a uniform bound on the running.

Write $R_0$ for the ordinary transfer on $n^3$ divided by its ordinary Perron value $\lambda$. For each $b\in\mathbb F_2^3$ change the sign of the spatial trace term on the magnetic seam dual to each index in $b$ and keep **the same divisor**. Thus $b_i$ marks the spatial pair complementary to $i$. Denote this operator by $R_b$, with commuting projections $P_q$ onto the eight characters of spatial cut flips. Put
$$
  Z_b(q)=\operatorname{Tr}P_qR_b^M,\quad
  O=\sum_q Z_0(q),\qquad D=\sum_b Z_b(b).
$$
Both $O$ and $D$ include the same entire physical neutral trace. Whether or not the charged heat is small, we obtain
$$
 \boxed{\quad 0\le r\le1/316\quad\Longrightarrow\quad
       \min(O,D)-1\le \frac{7r}{1-8r} .\quad}                     \tag{2}
$$
This is an estimate for two full positive spectral sums with unit ground coefficient in every orientation. It removes the requirement that one know in advance which charged alternative holds. We first prove it, including the all-odd sector absent from the simplest crossed difference.

## 2. Crossed moments for the same operator

For a twist on any set of coordinate pairs, choose direction $i$ as time. The signs incident to $i$ are a commuting unitary insertion at closure. Deleting all of them increases the integral by positivity of the transfer with the remaining magnetic signs. One can first project onto an even **or odd** character of one of the cut flips and then delete the other incident signs, since the projector commutes. Repeated deletions and long roots give $\|R_b\|\le1$ for every $b$. All these transfers are positive semidefinite by the ordinary crossing kernel and the equal magnetic multipliers. Ordinary untwisted temporal closure in background $b$ has value $W_b=\sum_q Z_b(q)$. Since every electric twist integral is positive, $Z_b(0)\ge Z_b(q)\ge0$ and $Z_b(q)\le W_b/2$ for $q\ne0$. In particular $W_b\le O$.

Two further consequences will be used. If $e_i$ denotes a bit vector, then
$$
 \sum_{q:q_i=1}Z_b(q)\le\sum_{q:q_i=1} Z_{b_i e_i}(q).
                                                                    \tag{3}
$$
Indeed the sum keeps just the odd projector on the $0i$ sign, with the other electric signs absent. Read along $i$ and remove both spatial twists meeting $i$, preserving that projector. Second, write $X,Y,Z$ for the single values $Z_0(q)$ at Hamming weights one, two and three, respectively. Spatial symmetry makes these unambiguous. Then $Y,Z\le X$ by [FX138 (1)](flux138.md), using nonnegative electric differences after deleting one sign in the new time direction.

Define $1+h=B/\lambda^M$, $1+c=C/\lambda^M$ and $1+a=A/\lambda^{2M}$. Thus $h=Z_0(0)-1\ge0$ and $0\le a\le\min(h,h^2)$. Fix any spatial index $i$. Re-read both $C$ and $A$ in the original time direction 0. Of the three signs in their averages, two give the magnetic choices $b_i=0$ and one projects onto $q_i=0$. If $x$ runs over **all** $M$th powers of the eigenvalues of those $R_b$ in those character spaces, counting multiplicity, the two sums give
$$
 \begin{split}
 \sum_{b_i=q_i=0} Z_b(q)&=\sum x=4(1+c),\qquad
                      \sum x^2=4(1+a),\\
         4\Delta&:=4(c-a)=\sum x(1-x)\ge0,\\
         r&=h+\frac{1+h}{1+a}\Delta\ \ge h+\Delta,\qquad c\le r .
 \end{split}                                                        \tag{4}
$$
In particular $r$ charges a small normalized neutral level at its full thermal weight. The change of orientation by itself would not give (4). Doubling exactly the short side produces a four-cube where the choice of projected time no longer matters.

## 3. Keeping or cancelling the charged modes

Suppose $r\le1/316$. There are two copies of the singleton spectrum of $R_0$ in (4). Write $H_b=Z_b(b)$.

**One singleton power $x\ge1/2$.** Then $1-x\le4\Delta$ by the two copies, so $X\ge1-4\Delta$. Also $Y\ge2X-1-h$ by the inequality for two signs $uv\ge u+v-1$ averaged over electric twists with weights proportional to their positive integrals. Thus the residual from nonzero $b$ in each list obeys
$$
 L_i=4(1+c)-(1+h+2X+Y)\le4(c+4\Delta)\le20r,\qquad
                     L_i\le\frac{4\Delta}{1-20r}.
$$
The last bound uses $x\le L_i$ on this residual in (4). Each magnetic term $L_{i,b}=\sum_{q_i=0}Z_b(q)$ there contains both $H_b$ and $Z_b(0)\ge H_b$. In $\sum_i L_i/2$ this pays for every $H_b$ except $b=111$, and singletons are counted twice.

To pay for the triple, for each singleton $b$ erase both twists meeting its index in the $111$ integral to get $W_{111}\le W_b$. For either $i$ with $b_i=0$, $L_{i,b}\ge W_b/2$ by positive electric closure. Hence $H_{111}\le L_{i,b}$. The two occurrences for this singleton in $\sum_i L_i/2$ together have value at least both $2H_b$ and $H_{111}$. After paying $H_b$ they leave at least $H_{111}/2$. Two singletons suffice. Consequently
$$
                        D-1\le h+\frac{6\Delta}{1-20r}.
$$

**Every singleton power $x<1/2$.** Now $X\le4\Delta$ by (4), so $O\le1+29r$. Among the powers in (4) belonging to nonzero $q$ in any background, each is at most $O/2<.55$. Each obeys $x(1-x)\le4r<.013$. Thus each is below $1/2$ and at most $8r$. Set $w=4\Delta/(1-8r)$ and $m_0=2X+Y$. Use the following values up to permutation of the three bits:
$$
 U=Z_{100}(100),\quad V=Z_{110}(110),\quad
 J=Z_{100}(110),\quad K=Z_{100}(111).
$$
For fixed $i$, the terms with $b_i=q_i=0$ charge at least
$$
                      m_0+2U+V+2J\le w
$$
from nonzero $q$, by (4). Use (3) at $i=1$ on the all-odd term, then at $i=2$ in background $100$, to get
$$
 H_{111}\le U+2J+K,\qquad K\le X+2Y+Z\le4m_0/3 .
$$
Using $Z,Y\le X$ gives
$$
 O-1-h\le7m_0/3,\qquad
 D-1-h\le 3U+3V+U+2J+4m_0/3\le3w-5m_0/3.
$$
Their minimum is at most $7w/4$, by splitting at $m_0=3w/4$. As $6/(1-20r)\le7/(1-8r)$ on this range and $h+\Delta\le r$, both cases prove (2).

## 4. What the bound decides

Apply [the unit-coefficient propagation](critic141.md) to whichever of the two sums is smaller on the **initial** cube. Use that same sum at all later sizes. At $M\ge64$ and $r\le1/358$ the excess bound is at most $1/50$. At $M\ge1024$ and $r\le1/316$ it is at most $1/44$. Thus the corresponding positive rates there apply at every larger cubic side, including odd ones, on the entire neutral complement. The stronger $r\le1/550$ still fails even for one neutral parity level at energy at most $4\pi/n$.

For the first finite crossing and [AP138](application138.md)'s other hypotheses take even $M$, $M/m\to T_*>0$ finite, and space first at each coupling. If $r\le1/316$ eventually, the rate at least $1/(100M)$ on all those cubes would give the relative centered contraction $e^{-T/(100 T_*)}$ after any prior wait on the common strictly buffered completion. This includes any initially tiny overlap. It would give a simple vacuum there. The interacting identification and totality remain separate.

There is also an adverse estimate on the actual first finite crossing, without assuming a successful test. Write $G_\delta=-\tfrac14\log((1-\sqrt{1-2\delta})/2)$ using the motion input of AP138. Then
$$
 \liminf_m r_m\ \ge\
 \max_{(j,K)\in\{(316,3.767),(4383,3.14)\}}
 \min\left\{\frac1j,\frac1{8+7\exp(K+G_\delta T_*)}\right\}>0 .       \tag{5}
$$
Indeed fix either pair. If along some subsequence $r_m\le u<1/j$ for a positive constant $u$, (2) gives initial excess at most $d_u=7u/(1-8u)$ in a unit-coefficient sum at each cutoff. This is below $1/44$ or $1/625$, respectively. Keep the initial logarithm $\log(1/d_u)$ in [CR141 §2](critic141.md), with all later costs bounded by the corresponding fixed row. At each cutoff the resulting uniform rate on every larger cube is at least $[\log(1/d_u)-K(1+1/M)]/M$. Take space first and then the fixed-window limit on this subsequence using CR141 §3. The lower edge is at least $[\log(1/d_u)-K]/T_*$, whereas the surviving motion forces the upper $G_\delta$ by AP138 (2). Solve for $u$ and take it down to any putative smaller liminf. Neither letting the interval grow with refinement nor transferring the estimate to a different calibration is justified.

**Decision.** Seek a small positive bound on $BC/A-1$ at sufficiently long **fixed** physical time. Relative errors forced to vanish at every such time conflict with (5). An isolated neutral level of $ME\to0$ fails (1)'s smallness by (4) even with vanishing stationary probability. In the zero-deleted massless scalar the six lowest nonzero momenta give 21 parity-even two-boson states at energy at most $4\pi/n$, so their combined weight alone exceeds $1/316$. The same one-level energy upper without multiplicity would not suffice at that threshold. In a one-massive-level control $h=e^{-ME},a=h^2,c=a$, (1) gives $r=h$, eventually below threshold for large $ME$. Degenerate charged leaders with vanishing magnetic weights model the second possible choice of sum. These scalar controls are not Wilson realizations.

[Exact checks](orientation141.py) cover the cases, counting, doubled spectra, price of the all-odd term, and an adversarial one-length list. See Ofer Aharony, Nathan Seiberg and Yuji Tachikawa, [§6.2, p. 44](https://arxiv.org/pdf/1305.0318#page=44) for Fourier selection of electric charge by magnetic flux and discrete angle on torsion-free cycles. The present calculation uses the finite sign sums directly and makes no continuum duality or identification assumption. Searches of main and open PRs for Wilson transfer heat, crossed pressure and center projection, and a literature search on electric and magnetic twist inequalities supplied no additional seed used here.
