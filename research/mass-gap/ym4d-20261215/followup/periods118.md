# PR118. A comparison through rectangular periods

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, periods118. Working argument, same family only. No empirical inputs or framework axioms. Use [OR117 §§4,7](outside117.md), [OA64 §2](outside64.md), [MX46 §1](mixcritic46.md), and, only in §5, [SC116](signed116.md) and [the OR117 supplement](outside117plus.md). No independent or formal verification.

## 1. Statement

Use Haar probability, the isotropic periodic SU(2) Wilson weight with cost $A_p=\beta(1-\operatorname{ReTr}(U_p)/2)$ and $0<\beta<\infty$. Write $\mathcal Z(L)$ for the unnormalized partition on a period lattice $L$, listing side lengths for rectangles. Let $O$ be the ordinary cube of side $s\ge64$, $16\mid s$, in dimension $d=3,4$. Put
$$
 W_3=(s/2,s/2,4s),\qquad W_4=(s/2,s/4,4s,2s),\qquad
 K_d=\mathcal Z(W_d)/\mathcal Z(O).
$$
In both dimensions take $f_{ij}=A_{ij}$ on the indicated square. In dimension three one may instead take **any** common real measurable radial mark bounded by one on the square. With $\chi$ the variance of the translated sum divided by volume,
$$
 \boxed{\quad\chi_O(f_{13}-f_{23})\le C K_d,\qquad
 1\le K_d\le \exp(C_d\log\operatorname{Tr}R_b^{b/2}),\quad b=s/4 .\quad}       \tag{1}
$$
Here $R_b$ is the genuine coordinate transfer on the $(d-1)$-dimensional slice of side $b$ with Perron eigenvalue one, including both spatial halves and all temporal integrations. Constants do not depend on the side, mark or coupling. For action one obtains in particular
$$
 \chi_O(A_{13})\le C K_d+C\chi_O\left(\sum_{i<j} A_{ij}\right).
$$
Indeed all pairs sharing an index are related by permutations, and a disjoint pair can be joined by two such differences. As in OR117 (7) the last term has bounded average on dyadic log-coupling windows at fixed side. There is no estimate here of $K_d$ by an absolute constant. This replaces the volume times odd-sector test for these insertions by a different sufficient input. If all ratios above stay bounded, the odd projection need not have vanishing relative weight for the argument to work.

We use unnormalized structure factors
$$
 [f;k]_L=\mathcal Z(L)\,|\Lambda_L|^{-1} E_L\left|\sum_c e^{ik\cdot c} f(c)\right|^2
$$
at reciprocal momenta on the torus $\Lambda_L$, with actual face centers $c$. Constant shifts of a given mark have no effect at nonzero momenta. Center $f$ by the ordinary cube mean throughout. This is a uniformly bounded shift even for $A$ by OA64 (2), valid on even rectangles in either dimension by its same coordinate reflection proof. That proof can use the worst case of five other staples at the varied link. Arbitrary orientations of the same radial mark have equal means on $O$.

## 2. A local contact bound

We first prove on every ordinary rectangle used below, of side lengths divisible by four, that
$$
                   E \exp((1+1/20)A_p)\le C .                      \tag{2}
$$
Disseminate the insertion onto all parallel squares whose coordinates perpendicular to the face have a prescribed parity in each such direction. There are $N=|\Lambda|/2^{d-2}$ copies. Explicitly, in an in-plane axis a marked step is self-adjoint by reflection because the trace is real and unchanged on reversing the path. In a perpendicular axis use a two-step slab with the marked slice in the middle, also self-adjoint. The copies already made in other axes remain symmetric under the next reflection. For marked slab $B$, empty one-step transfer $D$, slab width $w$ and length $nw$, trace Hölder gives
$$
 |\operatorname{Tr} B D^{w(n-1)}|\le
 (\operatorname{Tr} B^n)^{1/n}(\operatorname{Tr}D^{nw})^{1-1/n}
$$
since $n$ is even. After normalization, iterating in the axes bounds the original moment by the $N$th root of the disseminated moment. All marks are bounded at fixed cutoff.

For each selected face use the unit cube extending one step in a fixed perpendicular direction. The other five faces are unselected. Telescoping the holonomy around the other five faces after parallel transport, or cancelling the interior edges of that disk, bounds the selected chord by the sum of the other five chords. Each other face serves at most two selected ones. Thus the sum $H$ of selected costs is at most ten times the remaining sum $J$. Consequently $J-H/20\ge(H+J)/22$. The disseminated moment is at most $\mathcal Z(\beta/22)/\mathcal Z(\beta)$ on the same rectangle. Integrating the expected total cost in $d\log\beta$ and using OA64 (2) bounds its logarithm by $C|\Lambda|$, proving (2).

Consider a coordinate cut across a layer of plaquettes of the specified orientation containing the transfer axis. In temporal gauge for this step, the crossing factor on each transverse link is convolution by $k(g)=e^{-A(g)}$, followed by the common vertex projection. Multiplication by the positive spatial halves is retained. Write $\chi_j$ for the dimension-$j$ character, $j\ge1$, and
$$
 c_j(h)=\int k h\,\chi_j/j,\qquad c_j(1)=c_1(1)r_j(\beta),\qquad
 r_j(x)=I_j(x)/I_1(x),\qquad h_j=c_j(h)/c_j(1).
$$
The coefficient formula follows by integrating $\sin(j\theta)\sin\theta$ against $e^{x\cos\theta}$, giving $c_j(1)=2e^{-\beta}I_j(\beta)/\beta$. The Peter–Weyl indices of all links in this layer have a joint probability under the ordinary trace. Indeed between the two convolution square roots the inserted product of link isotypic projections is positive, commutes with the gauge projection, and summing gives the empty layer. Sandwich by the spatial halves and trace against the remaining positive power. Write $p_j$ for the marginal on one link. We claim
$$
       \sum_j p_j\big(|f_j|^2+|(f^2)_j|\big)\le C .                \tag{3}
$$

Remove just that plaquette weight. If $d_j$ is the expectation of $\chi_j/j$ in this hole law, then
$$
 p_j=j^2 c_j(1)d_j\, E e^{A_p},\qquad
 |d_j|\le r_j((2d-3)\beta)^4 .
$$
The first identity is the character expansion of the projected crossing and the ratio of the two partition sums. For the second, condition in the hole law on all links except the four boundary links. No remaining elementary square contains two of those links. Each link independently has a shifted central density proportional to $\exp(\kappa\cos\theta)$ with $0\le\kappa\le(2d-3)\beta$ by the quaternion staple sum. In a unitary irreducible representation its mean has operator norm $r_j(\kappa)$, also for inverses. Multiply the four means. Monotonicity follows from the adjacent ratios below.

For completeness set $u_n=I_n/I_{n-1}$ for integer $n\ge2$. The Bessel series and recurrence give $u_n'=1-(2n-1)u_n/x-u_n^2$, with $u_n\sim x/(2n)$ at zero. It stays below the increasing positive root of that right side by first contact, so is increasing. Also $u_n^{-1}=2n/x+u_{n+1}$, and the upper root for $u_{n+1}$ is below $e^{-\operatorname{arsinh}(n/x)}$. Thus
$$
 e^{-\operatorname{arsinh}(n/x)}\le u_n(x)
 \le e^{-\operatorname{arsinh}((n-1/2)/x)} .
$$
In particular $r_j(C\beta)\le C'\exp[-c'\min(j^2/\beta,j)]$ for fixed $C$ at $\beta\ge1$, by summing over the upper half of the indices. In dimension three we also have
$$
 r_j(3\beta)^4/r_j(\beta)\le C'\exp[-c'\min(j^2/\beta,j)] .
$$
Indeed concavity of $\operatorname{arsinh}$ on the positive real axis bounds $4\operatorname{arsinh}((n-1/2)/(3\beta))$ below by $\frac43(1-1/(2n))\operatorname{arsinh}(n/\beta)$, giving a fixed surplus for every $n\ge3$.

Now $c_1(1)\le C\beta^{-3/2}$ and $|c_j(f)|+|c_j(f^2)|\le C c_1(1)$ by the Haar integral, including the action. These estimates, (2) and the first decay bound handle $(f^2)_j$ in (3). For $|f_j|^2$ use the ratio bound in dimension three. In dimension four for the uncentered action,
$$
 (A)_j=-\beta\partial_\beta\log c_j(1)
       =1+\beta-j-\beta u_{j+1}(\beta).
$$
The same adjacent bounds give $|(A)_j|\le C(1+j^2/\beta)$ at $\beta\ge1$, so the first decay bound again suffices. Each required sum is bounded by Gaussian summation through $j\le\beta$ and geometric summation afterwards with the prefactor $\beta^{-3/2}j^2$. For $0<\beta<1$ the bounded-mark ratio estimate in dimension three uses the same exponent proof starting at $n=3$ with geometric decay. In dimension four the direct formula gives $|(A)_j|\le C(1+j)$ and $r_j(5\beta)$ has uniform geometric decay. This proves (3).

## 3. Two changes of period

First take an ordinary rectangle $L$ with lengths $L_i,L_j$. Write $g=\gcd(L_i,L_j)$, $l=\operatorname{lcm}(L_i,L_j)$. Keep every other period. With $v_\pm=e_i\pm e_j$ define
$$
 D_{ij}L:\quad l v_+,\ (g/2)v_-,
 \qquad E_{i|j}L:\quad (g/2)e_i,\ 2l e_j .
$$
All the marked comparisons through §4 have $8\mid g$. For (4) alone even $g$ suffices with the displayed periods of length at least four. Cutting along $t=x_i-x_j$ the original rectangle has tangential period $l v_+$ and normal period $g$ in $t$, with an integral tangential shift by Bézout. Removing the shift gives $D_{ij}L$. Cutting this new torus in coordinate $i$ gives period $g/2$, tangential period $2l e_j$ and shift $-(g/2)e_j$. Removing it gives $E_{i|j}L$. Thus
$$
           \mathcal Z(L)\le\mathcal Z(D_{ij}L)\le\mathcal Z(E_{i|j}L). \tag{4}
$$
The first cut uses the diagonal wall of OR117 §7, including a feature on each split face and half tangential weights, with the identical construction in dimension four. In particular the two adjacent empty maps are adjoints on identifying each parity of walls by translation by $v_-$. On even lengths the trace is of a positive power times a unitary translation. The same statement for a coordinate cut uses the ordinary positive transfer. The unmarked inequalities follow by removing the unitary in trace absolute value. Every change preserves volume.

**Reflected plane sums.** On either side of the first inequality in (4) take planes of square centers at half-integer or integer $t$ and normalize their sums by the inverse square root of the number of sites per level. For a phase invariant under interchanging $i,j$, allow a mark which is even or odd under that reflection. Write $Q_L(\omega)$ for the unnormalized spectrum of the plane sum with additional factor $e^{i\omega t}$, using the same normalization as $[f;k]_L$. Only reciprocal phases in both geometries occur below. At nonzero separations of the parity realizable by reflecting about an integer wall, the absolute unnormalized plane autocorrelation on $L$ is at most the unsigned reflected norm on $D_{ij}L$. Indeed place the two planes at opposite half-separations using the shortest representative. With the marked half map $A$, the twisted trace is up to the reflection sign $\operatorname{Tr}(A T A^*)$, for the far wall translation $T$. Its modulus is at most $\operatorname{Tr}(AA^*)$. The plane sums include conjugate phases in the two halves. This is exactly the untwisted autocorrelation times the reflection sign. One may translate both planes by the same amount since the common phase cancels. The marks below use at most one step on each side of their center. Even separation two permits the two slabs to meet at a wall.

For $H=f_{13}-f_{23}$ on the ordinary cube take $i=1,j=2$ and no initial phase. Reflection changes sign. Odd separations are the reflected ones. Subtracting the $\pi$ frequency from zero and using the previous bound gives, with $D=D_{12}O$,
$$
 \mathcal Z(O)\chi_O(H)\le Q_O(\pi)+Q_D(\pi)-Q_D(0)
 \le 2\sum_{L=O,D}\sum_{p=13,23}[f_p;(\pi,\pi,0,\ldots)]_L.          \tag{5}
$$
A switch from $-\pi$ to $\pi$ changes at most a constant phase for each individual orientation. In the other applications the mark is even, the centers are integral in $t$, and the phase has equal components $a=\pi/2$ in the two axes. Pairing each frequency with its translate by $\pi$ keeps only even separations. Comparing this pair at $a$ with the pair at zero cancels the contact. Since $|e^{ia t}-1|\le2$ for separations $t$ and the untwisted even autocorrelations are nonnegative, one gets
$$
 Q_L(a)\le Q_L(0)+Q_L(\pi)+
               2\{Q_{D_{ij}L}(0)+Q_{D_{ij}L}(\pi)\}.                \tag{6}
$$
This replaces $(\pi,0)$ by $(a,a)$ or $(-a,-a)$ modulo $2\pi$. In (6) the square either lies in the plane of axes $i,j$ or uses neither axis. No estimate of a contact by a reflected norm was used.

**Coordinate cut, slice insertion.** Suppose the square omits the transfer axis. Take the cut in $i$ from $D_{ij}L$ to the rectangle $L'=E_{i|j}L$. If the transverse phase is fixed by the shift and the longitudinal frequency is reciprocal for $g/2$, then
$$
                [f;k]_{D_{ij}L}\le 2[f;k]_{L'} .                    \tag{7}
$$
Use a simultaneous eigenbasis for the ordinary empty transfer and the shift. The slice multiplication with transverse Fourier weights commutes with the shift. Average the two longitudinal frequencies $\omega$ and $-\omega$ first. Split the contact with half weight at both endpoints $0,N$, $N=g/2$. These endpoints give the same total because the slice multiplier commutes with its adjoint and the shift. For each matrix entry between eigenvalues $v,w\ge0$ the real scalar after pairing the longitudinal phases at frequency $\omega$ is
$$
 \tfrac12(v^N+w^N)+\sum_{r=1}^{N-1} v^{N-r} w^r\cos(r\omega)
 =\frac{(v^2-w^2)(v^N-w^N)}{2(v^2+w^2-2vw\cos\omega)}\ge0 ,
$$
using the finite geometric series or the left side at a singularity. The shift eigenphase multiplies this nonnegative scalar times the squared modulus of the matrix entry. Remove the phases by triangle inequality. Both shifted spectra are nonnegative and the ordinary rectangle has equal spectra at opposite longitudinal frequencies by coordinate reflection. At $\pi$ no factor is needed. The trace at each separation is absolutely convergent by the bounded slice multiplier and the positive trace power. In particular the proof never infers positivity of an individual shifted matrix element.

**Coordinate cut, crossing insertion.** Now the square contains $i$, and the longitudinal frequency stays a fixed distance away from zero. Write $C_0'$ for the mean squared norm under the ordinary rectangle of the sum across one layer with transverse weights of modulus one, normalized by the square root of the layer size. Then
$$
             [f;k]_{D_{ij}L}\le C\,\mathcal Z(L') (1+C_0') .         \tag{8}
$$
For separations $r=1,\ldots,N-1$ the unnormalized autocorrelation is a sum with weights $v^{N-r-1}w^{r-1}|B_{vw}|^2$, each multiplied by one shift eigenphase. Here $B$ is the single marked step, and the opposite-frequency insertion is its adjoint by reflection. The finite geometric sequence for each entry is monotone in $r$, including zero eigenvalues by continuity. Abel summation against the longitudinal phase costs a constant times the two endpoints. The two untwisted endpoint sums are bounded by $\mathcal Z(L')C_0'$ by ordinary Cauchy.

For the same-layer term write $z_e$ for the normalized transverse weights, $\sum|z_e|^2=1$, and use the joint projected layer of §2. For a list of its link indices $j_e$ the scalar multiplier is
$$
        \left|\sum_e z_e f_{j_e}\right|^2+
           \sum_e |z_e|^2\{(f^2)_{j_e}-f_{j_e}^2\}.
$$
Indeed distinct plaquettes cross distinct transverse links. Coincident plaquettes carry the product before taking a Fourier coefficient. The second term has absolute expectation at most $C$ by (3). The first is nonnegative with expectation at most $C_0'+C$ in the ordinary trace. In the shifted trace each joint projection has unnormalized absolute weight at most its ordinary weight. To see this, the projected step $P$ is positive, and for the empty transfer $D_0$ insert the commuting shift against $D_0^{(N-1)/2}P D_0^{(N-1)/2}$. This comparison holds even if the shift moves the index list. These bounds justify absolute summation. The identification by Fourier expansion can first be made with heat-kernel smoothing of each marked convolution and then by the limit, using the same absolute majorants and convergence in $L^2$ on the compact group. This proves (8).

## 4. Accounting for the frequencies

By exchange of the first two axes it suffices in (5) to control $p=13$. The contribution on $D$ is bounded by (7) with the cut along 2, passing to $(2s,s/2,s,\ldots)$. The slab shift acts trivially on the transverse plane mark. Thus we start from either that rectangle or $O$, with momentum $(\pi,\pi,0,\ldots)$.

In dimension four apply (6) to axes 2 and 4. The $13$ square is a slice in either coordinate. On diagonal terms apply (7) with cut along 2 to keep the two new high momenta. In both dimensions now apply (6) to axes 1 and 3. This square is invariant under their exchange and spans one step on each side of its center in the diagonal variable. On the shifted terms use (8) along 1. All $g$ used are $s$ or $s/2$, so $g/2$ is a multiple of four. Consequently all phases are reciprocal, with trivial multiplier on the shifts for (7) and (8). The same holds on diagonal walls since equal phase components multiply the integral tangential shift by a phase of one in these geometries.

On an ordinary rectangle a single oriented square has structure factor nondecreasing in the cosine of each momentum separately, by OR117 §4. Indeed the noncontact powers in each transfer direction have exponents $N-r,r$ or $N-r-1,r-1$. After pairing the real parts, the derivative of the latter cosine sum with the common scale removed is $(1-q^2)(1-q^N)/(1-2q\cos\omega+q^2)^2$ for $q$ the lesser eigenvalue divided by the greater. Equal levels give the zero-frequency spike and a constant. A single square is invariant under the coordinate reflection, justifying this pairing. Thus a high component of magnitude $\pi/2$ or $\pi$ costs at most a constant times its full average. The ordinary spectra left after (6) have all components high. In (8), $C_0'$ is the full average over coordinate 1 by Parseval and all remaining components are high. Averaging successively and using the single-square second moment bounds each ordinary contribution by $C\mathcal Z$ of its own rectangle.

Finally the rectangle lengths reached in dimension three, ignoring permutations, are
$$
          (s,s,s),\quad(s/2,s,2s),\quad(s/2,s/2,4s).
$$
All are bounded in partition by the last by (4), splitting first $(s,s)$ and then $(s,2s)$. In dimension four the longest path first splits $(s,s)$ on axes 2 and 1, then $(s/2,s)$ on 2 and 4, then $(2s,s)$ on 1 and 3. It ends at $W_4$. Paths starting from $O$ without the first split end at $(s/2,s/2,2s,2s)$ or earlier, dominated by splitting $(s/2,2s)$. Paths with the first split but omitting a later one can complete it because the two later pairs are disjoint. This proves the susceptibility and lower ratio assertions of (1).

For the last inequality of (1) write $p$ for log partition per site. With $b=s/4$ put $p_*=p(b/2,b,\ldots,b)$ and $p_b=p(b,\ldots,b)$. Monotonicity in lengths bounds $p(W_d)\le p_b$ and
$$
 0\le p_*-p_b\le 2 b^{-d}\log\operatorname{Tr}R_b^{b/2}.
$$
Extending any one side from $b$ to $s$ with all others already $\ge b$ increases the deficit from $p_*$ by at most a factor $2-b/s$, by convexity in reciprocal length and the comparison at $b/2$ as in MX46 §1. Indeed the function at inverse length $x$ is a multiple of $x\log\sum_i\lambda_i^{1/x}$, convex by Hölder. Iterate and multiply by $s^d$. One can use $C_d=2\cdot 7^d$. The pressure estimate does not invoke a mass gap.

## 5. The restricted signed cost

Return to the three-dimensional row and the two identical single-square crossings of OR117 (11), including its assumptions on $B,\beta$, retained displacements and $B\varepsilon$. Write $\Sigma h=\sum_{i<j}h_{ij}$ for the sum over the three orientations. Use the same radial feature on the trace coordinate for each orientation. Write $R_2$ for the bounded Hilbert-valued residual in OR117 §2 after removing $U,Z$ from $F_P$ by the two actual Gaussian moments. This notation for the residual is unrelated to the Perron transfer in (1). Put
$$
 \mathcal M=\sup_{\|v\|=1}\chi(\Sigma\langle v,R_2\rangle).
$$
Then
$$
 \boxed{\;\sum_r f(r)\le C e^{-c' B}+
 B q^B\left[-c\chi(\Sigma U)+C\chi(\Sigma Z)+C K_3+
 C B\min\{V\varepsilon^6,\varepsilon^3(\mathcal M+K_3)\}\right].\;}        \tag{9}
$$
In this display $f(r)$ is the signed pressure increment of DC115. In particular one can test just the isotropic sum of each scalar and the isotropic residual, with no explicit volume factor if the second option is used.

For a common scalar mark $h$ the permutation covariance of the three translated sums gives exactly
$$
       \chi(h_{13})=\chi(\Sigma h)/9+\chi(h_{13}-h_{23})/3.
$$
Use (1) after rescaling. For the residual overlap, repeat OR117 §3 at order three. The near squared sum costs $C$ by (3) of OR117 at both ends. In the far sum replace the first centered residual by its centered exterior conditional mean at $R_*$. Its squared second norm is at most $C\varepsilon^3$. Parseval and the real-direction bound of SC116 §4 give a total cost at most this times $\sup_{\|v\|=1}\chi(\langle v,R_2\rangle)\le C(\mathcal M+K_3)$. If there is no far shell the near bound suffices. This and the old two-end estimate give
$$
 \chi(J)\le C(1+\varepsilon\chi(U)+\varepsilon^2\chi(Z)
                 +\min\{V\varepsilon^6,\varepsilon^3(\mathcal M+K_3)\}).
$$
The second copy in the underlying squared-covariance computation is an independent **whole** Wilson row. There is no independence of positions on one row. Now use the OR117 supplement with its negative term and quadratic remainder at the same $q^B$, absorb the two indicated small coefficients, and apply the exact permutation decomposition. This proves (9). The isotropic residual can still diverge with volume. A small relative coefficient for $\chi(\Sigma Z)$ against $\chi(\Sigma U)$ remains to be proved.

## 6. What survives averaging

All period changes used the same unnormalized field integral at the cut in question. Multiplying normalized estimates instead would require one partition quotient per change. An exact representation of the cost for a length exchange $(x,y)\mapsto(2x,y/2)$ is
$$
 \log\frac{\mathcal Z(2x,y/2)}{\mathcal Z(x,y)}
   =D_y(x,y/2)-D_x(x,y/2),\qquad
 D_i(L)=2\log\operatorname{Tr}R_i^{L_i}-\log\operatorname{Tr}R_i^{2L_i}.
$$
Here $R_i$ includes the **other lengths of $L$** in its definition and is normalized by its own Perron value. This follows by adding and subtracting $2\log\mathcal Z(x,y/2)$. Thus in dimension four $\log K_4$ is a sum of three signed differences on the common intermediate rectangles of §4, with a common base for each pair. No extra multiplicity enters the log pressure. The cancellations could be substantial. The right side of (1) via the smaller cube discards them.

**A gapped and a gapless comparison.** Outside Wilson, use a real Gaussian scalar on the four-torus with action half the sum of squared forward differences plus $\mu^2$ times half the sum of field squares, $\mu>0$. In coordinate transfer the Perron-normalized trace on a spatial cube of side $n$ is
$$
 \prod_{j\in(\mathbb Z/n)^3}(1-e^{-t\omega_j})^{-1},
 \qquad \cosh\omega_j=1+\tfrac12\left(\mu^2+
                           4\sum_i\sin^2(\pi j_i/n)\right).
$$
To verify this, orthogonally diagonalize the real spatial Laplacian. In each coordinate the time determinant at period $t$ is the product of $2\cosh\omega-2\cos(2\pi k/t)$, equal by factoring the roots of unity to $e^{t\omega}(1-e^{-t\omega})^2$. Taking the inverse square root and dividing by the $t$th power of the large-time root gives the formula, also obtained by a positive Gaussian transfer with half potentials.

Use physical spacing $1/m$, $s=m^{12}$ for dyadic $m$, $S=s/m$, comparing $\mu=1/m$ and $\mu=1/s$ separately with the same $\mu$ throughout each set of shapes. The physical edges tend respectively to one and zero. In both cases $\log\operatorname{Tr}R_{s/4}^{s/8}=O(1)$ since $(s/8)\omega_j\ge c(1+|j|)$ using least representatives. The secant bound in (1) therefore admits both. At $t/m\sim C_*\log S$, the second case has $\log\operatorname{Tr}R_s^t\ge c(S/\log S)^3$ from the modes $|j|\le c' S/\log S$. In the first case, using $\omega_j\ge c(m^{-1}+|j|/s)$ gives a vanishing log heat for sufficiently large $C_*$. A further independent two-state factor with one positive physical energy $S^{-2}$ increases any of the normalized log heats by at most $\log 2$. Its centered unit eigenvector has norm ratio $e^{-h/S^2}$ over a fixed physical increment $h$ after every wait. This last modification tests a hidden survivor for trace-only arguments. It makes no assertion about a local four-dimensional law. The early allowance of [GA30.5](activation30.md) still needs actual control, and vacuum uniqueness, survivor coverage and nontrivial matching remain separate obligations.

**Source record.** Main search for Wilson diagonal susceptibility returned no code match. Open Wilson PRs included #10131, and the earlier comparisons in OR117 concern #10133 and #10114. Searched for reflection positivity, chessboard estimates in Wilson theory, and adjacent Bessel ratio bounds. See Marek Biskup, [Reflection Positivity and Phase Transitions, Theorem 5.8](https://www.math.ucla.edu/~biskup/PDFs/private/2008-2010/Biskup-LNM08.pdf#page=50) and Kurt Hornik and Bettina Grün, [Amos-type bounds for modified Bessel function ratios](https://pmc.ncbi.nlm.nih.gov/articles/PMC4047631/), including the discussion of Javier Segura's upper bound. The forms needed here are derived in §2.

Levent Alpöge's [remark](https://alpo.ge/remark.pdf) p. 1, p. 3 n. 4 and p. 4 items 8–10, 12, 14–16 describes an outline with iterated theta lifts for multiplicity, a common Bessel period across characters and separate costs and divisibility. Reopened the unofficial November mirror at dfb571ff830b527224f1af09b00c7cccfc3b7ab3. The [descent theorem, lines 15–16](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IteratedThetaUnfoldingOfWeilDatumDescent.lean#L15-L16) combines the double step and the rank-zero interchange. [Ascent, lines 15–41](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/BesselPeriodAscentOfTowerRungs.lean#L15-L41) assumes the tower and three rung inputs, iterates by two and uses evenness at the top. [The period relation, lines 82–149](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean#L82-L149) keeps two consecutive scalars at lines 90–108 and 132–141, with local finiteness, decay of both forms and finite interchange. Here it is important to pair the two actual pressure charges before switching axes. The tilt gives no arithmetic divisibility or guarantee of nonvanishing against the last surviving mode.

The **distinct** [December distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros verification page](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) concern Alpöge, an anonymous collaborator and Claude. Reopened the following files in [the unofficial December mirror at e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). M40988 lines 12–28 gives the integrated profile, M29208 lines 18–39 and 50–58 nonnegative allocations, cutoffs and displacements. M56340 lines 311–335 uses the singleton estimate and multiplies by a **nonnegative** allocation before summing. M62381 lines 21–45 uses strict slack below one half. M98999 lines 45–60 and 81–109 pays separate tail and scale errors. M71675 lines 18–48 imposes simultaneous size, approximation and prime ideal conditions. Here the positive joint projections in (3) permit the allocation, while a signed shifted trace alone does not. The change from the torus to its rectangle has its own cost (4), even though the volumes agree. No arithmetic hypotheses are assumed, no archive comparison or Lean replay was made, and these locations do not verify either proof chain.

**Next.** On the original Wilson law estimate the signed exchanges of this section. Bounded shape cost would suffice for the orientation comparison even with a macroscopic odd fraction. For (9) compare the two isotropic sums and the residual. Their low-frequency signed cost, the fixed-coupling spatial limit, longer periods beyond $B\varepsilon$ small, and the unrestricted four-dimensional heat remain open.

Run [periods118.py](periods118.py) with Python 3. Exact finite checks of dissemination counts, shifts, the trigonometric weights, the contact correction, common-base quotients and finite Bessel coefficients gave `PR118 periods, projection, same-base ratio and Bessel checks pass` and `two contact corrections 15/64 -7/2`. The latter use a polynomial central weight $1+x/2$, $x=\operatorname{ReTr}(g)/2$, illustrating that removing the contact correction need not be a one-sided bound. These checks do not test the full analytic argument.

## 7. Two positive costs at the physical early period

There is also a direct application to the **unrestricted four-dimensional** transfer at long physical time. Use ordinary periodic sides $(r,s,s,s)$ with $r$ even, $8\le 2r\le s$. For now let $2r\mid s$. Form three periods of equal volume, keeping the last two spatial lengths $s$. In the first two coordinates use
$$
 L=(2r,s),\quad D=\langle s(e_0+e_1),r(e_0-e_1)\rangle,\quad
 E=(r,2s).
$$
Let $w_D$ be the normalized trace of the diagonal wall shift by $r(e_0+e_1)$ in the empty diagonal trace on $D$. Let $w_E$ be the normalized trace of the shift by $-re_1$ in the ordinary time trace on $E$. Reverse shifts give the same real trace. By the cuts in (4) and their actual positive field integrals,
$$
 w_D=\mathcal Z(L)/\mathcal Z(D),\qquad w_E=\mathcal Z(D)/\mathcal Z(E),
 \quad 0<w_D,w_E\le1.
$$
Equivalently these are averages of cosines over the nonnegative spectral weights of the two translations, each commuting with its own empty power. Write $h_r=\log\operatorname{Tr}R_s^r$ on the original spatial cube. Then
$$
 \boxed{\quad
 0\le 2h_r-h_{2r}+\log w_D+\log w_E
 \le C r s^2\log(2+\beta).\quad}                                   \tag{10}
$$
In fact the middle expression is the rotated doubling cost $D_1(r,s,s,s)$ of §6. To bound this directly, take two independent ordinary circles of period $s$ viewed in coordinate 1. At one layer bin all transverse links into cells of diameter at most $1/(1+\beta)$, using at most $(C(1+\beta))^{C r s^2}$ bins by a cubical grid in the quaternion embedding. The probability that the two complete layer labels agree is at least the reciprocal bin count by Cauchy. Rewire the incoming crossing of each circle to the marked layer of the other. This identifies the integration variables with those of a single circle of length $2s$ by a permutation. Keep the actual temporal integration links with the incoming edges. Spatial action sums do not change and each mixed plaquette changes cost by at most a constant on the agreement event since just the final transverse link changes. Dropping the restriction after the permutation gives $\mathcal Z(E)\ge e^{-C r s^2\log(2+\beta)}\mathcal Z(r,s,s,s)^2$. Positivity of the transfer gives the opposite inequality without the exponential. This proves (10) without any angular independence assumption.

For arbitrary even $r$ in this range put $x=2r\lceil s/(2r)\rceil$. Use the same definitions of $w_D,w_E$ with only the first spatial length changed to $x$, including the tangential period $x$ in $D$. Then
$$
 \left|2h_r-h_{2r}+\frac{s}{x}(\log w_D+\log w_E)\right|
                    \le C r s^2\log(2+\beta).                       \tag{11}
$$
Indeed at time width $u=r,2r$ and transverse sizes $s,s$, let $F(v)$ be log partition on spatial length $v$ along coordinate 1. Subtract $v$ times the log Perron eigenvalue of that cut. The remainder is nonnegative, decreasing in $v$, and at most $C u s^2\log(2+\beta)$ at $v=s$ by the same bin argument since the log heat is at most its doubling cost. Thus $|F(s)-(s/x)F(x)|$ costs at most that amount. Apply this comparison twice and (10) on the modified box. This retains the original normalization on the left.

At fixed coupling and fixed $r$ the error per spatial site vanishes. At $s=m^{12}$, $S=s/m$, $r/m\sim C_*\log S$, $\log(2+\beta)=m^{o(1)}$, it is at most $S^{25/11+o(1)}$ **in total**. Thus a subcubic power bound on the original log heat is equivalent to one on each of $-\log w_D,-\log w_E$, allowing the exponent to increase to $25/11$ if needed, since $h_r\le 2h_r-h_{2r}\le2h_r$. This precision does not suffice for the stricter sublinear GA30.5 or the late vacuum test. Neither shift bound has been obtained. Even a lower bound on the weight of each low translation frequency would need to account for cancellation against the other cosines. For a two-point spectral allocation on phases $1,-1$ with weights $(1\pm e^{-n})/2$, the zero phase has weight at least half but the shift cost is $n$. In these geometries both shift orders are even. This allocation tests the inference from a single Fourier sector alone, outside the Wilson specification.
