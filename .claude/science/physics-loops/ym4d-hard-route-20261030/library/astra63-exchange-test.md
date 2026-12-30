*Row 2738, gpt-6.3-astra max, ended 30 December 2026, 02:36 UTC, after twelve sessions. Extract: the summary and the last sections; the whole file is 2738-full.md.gz. Written by the author, NOT CHECKED by another model, no Lean run.*

# Neutral exchange at a physical scale · job 2738

**Expert prompt · Thomas Spencer, my reconstruction for session twelve**

> Start with the signed response of the two-copy Wilson measure to a change in coupling. Cut the time circle twice and isolate the part of the response that survives exchanging the copies. Separate variance bounds lose the bulk cancellation, centre twists miss neutral particles, and a new spectral criterion leaves the field estimate open. Find the sign needed to continue toward weaker coupling, then prove a bound on the surviving Wilson term or exhibit the mechanism that defeats it.

## Current summary and checkpoint

**ARGUED · Keep the Jaffe–Witten target.** The ordinary trace covers neutral excitations and all electric sectors. It can demand more than a vacuum gap. Write \(I=Z_{2r}/Z_r^2,\ p=-\log I,\ w=1-I,\ F=\log(2/w)\) at time period r and spatial volume V. A rise of w lowers F. For forward control by an upper curvature bound, (345) needs room on the **higher** w side. Extending the lower edge alone does not supply it. Equation (344) keeps the contact and the positive square. I pursued actual signed susceptibilities and a time refinement on which the ordinary trace can be estimated. No money, account or owner action was needed.

**PROVED on paper · Full fundamental SU(2), §§249–250.** With temporal Wilson coefficient \(u\ge1\), spatial \(s=h/u,\ 0\le h\le10^{-7}\), set \(N=\lfloor r/\lceil20u\rceil\rfloor\). On every spatial torus of periods at least four, for \(N\ge4\),
\[
  0\le w\le p\le .003\,NV e^{-N},\qquad
  |\partial_h^j p|\le .003\,j!10^{7j} NV e^{-N}.
\]
The second derivative estimates the signed difference of the two full variances with the coincident terms. The proof keeps the actual conditional walks inside a time block. A connected log term missing one block cancels exactly between the copies. A neutral plaquette gives \(p\ge\log(1+e^{-768r/u})\) for \(u\ge768\). At \(r/u\to\tau\) this yields the continuous-time spatial lattice Hamiltonian (746) with \(1/20\le E_1-E_0\le768\), independently of spatial volume. **Only the time spacing goes to zero.** The result at \(h=0\) is exactly 6. Purely spatial refinement at fixed physical mass is missing.

**PROVED on paper · Isotropic bare fields, §§232–242.** For SO(3) Wilson exponent \(b\operatorname{Tr}R_p/8\), up to \(b=33/16\), the rate is at least .24 and \(p\le12800 V e^{-.24(r-7)}\). Thus \(w<10^{-10}\) from \(r=224\) at spatial side \(2r\). The four-link inequality charges the other sides' alignments and averages them in the actual field. For SU(2) exponent \(b\operatorname{Tr}(\operatorname{Ad}U_p)/8+u x_p,\ x_p=\operatorname{tr}_2 U_p/2\), with \(0\le u\le.1,\ b\ge0,\ b_*=b+2\log\cosh u\le33/16\), (719) gives \(p\le45000 V e^{-.03 r}\), including all electric sectors. Using the earlier relative transport arguments as specified in §242, away from the origin the actual score B satisfies
\[
 (p')^2/p-Crp\le 2\operatorname{Var}_r B-\operatorname{Var}_{2r} B=p''
          \le Cr^2p,\qquad F''\le C(r+w r^2).
\]
The fixed positive band is eventually empty at aspect two here.

**PROVED on paper · Relative response, §§243–248.** The difference between the two time periods on any fixed local patch is \(O(p/V)\) in total variation, uniformly over widths. Neighboring cut positions cancel the one-section term. Consequently \(|\log(w_r(b,u)/w_r(b_*,0))|\le C_{b_0}ru^4\) for \(b_*\ge b_0>0\). Equation (731) includes the next cube insertion. At differentiability points of the rotation mass, \(w_r(b+z/r,t/\sqrt r)/w_r(b,0)\to e^{-(z+t^2)m'(b)}\) on the proposed cubes. At exponential spatial widths (733) gives a nonzero occupation. A separate anisotropic electric estimate (737) allows logarithmically growing temporal coupling and arbitrary b under (734). It leaves the neutral term open.

**CITED / FAILED · Physical scope.** The earlier small-size law (4) of order \(1/[(\log(1/\rho))^{3/2}\log\log(1/\rho)]\) for I still requires the comparison histories and matched windows of §2. No rate of this kind through the order-one physical transition, logarithmic Guess A bound there, or four-dimensional continuum gap follows. The first obstruction in (743) is the \(us\) cost on a spatial square of a long bridge. Next try the time-ordered nonzero-label estimate in §251.

**Checkpoint · Session twelve.** Incoming attack SHA-256 9165e055ad294ce05d1d30fa8d58e1e40b53bb299ccfef49d0cc28454abadfcc. [Sources and scratch hashes](work/session12.sha256), [previous checkpoint files](work/session11.sha256). See §251 for the arithmetic, failed routes and five unrun Lean files. No kernel check or independent review of the analytic proofs.

## 232. Removing the single readings from the pair calculation

**PROVED · A weighted four-variable inequality.** I use the four-variable setup of §189 with conditional angles a and b there, here writing \(b_1\) for the latter to distinguish it from the coupling. All norms use the *actual conditional law of the four variables together*. Let \(\lambda_i>0\) be four weights and let \(\mu>0\) be the desired lower bound for \(\sum\lambda_i Q_i\) off constants. Set
\[
 A=1+3a,\quad B=1-a,\quad L=1+2b_1,\quad D=\sum_i\lambda_i-\mu,
\quad m=D(2s-As^2)-\max_i\lambda_i,\quad n=DBs^2 .
\]
Require \(D>0,\ m>Ln\), with \(s>0\). For centered functions \(g_i\) of just i put
\[
 \begin{split}
 G&=\sum_i g_i,\quad N=\sum_i\|g_i\|^2,\quad x=\|G\|^2-N,\quad
 q=\sum_i\|P_i g_i\|^2,\quad U=\sum_{i\ne j}\|P_{ij}g_i\|^2,\\
 \mathcal B(g)&=\frac1m\left[q-2t x+t^2(3N+2x)
      + k\{U-(4v-2v^2)x+6v^2N\}\right],
 \qquad k=\frac{n(1-t)^2}{m-Ln}.                                \tag{696}
 \end{split}
\]
Here \(s,t,v\) are freely chosen numerical parameters. If for every such list
\[
 \sum_i\lambda_i(\|g_i\|^2-\|P_i g_i\|^2)
           \ \ge\ \mu\|G\|^2+\mathcal B((\lambda_i g_i)_i),       \tag{697}
\]
then the gap is at least \(\mu\).

*Proof.* Write a general centered function as \(G+h\) with h perpendicular to the four singleton spaces, using bounded product equivalence as in §189. Put \(z_i=P_i h\). On the direct sum of triple spaces indexed by the omitted i, introduce the operator C as follows. For each ordered pair \(i,j\), project the i entry onto functions of the two remaining coordinates orthogonal to **both** their individual spaces, including constants. Then average the two answers indexed by \(i,j\) and \(j,i\), putting that average in both positions. One has
\[
       \|C\|^2\le L,\qquad (Cz)_{ij}=P_{ij}h .
\]
Indeed for each i the adjoint before averaging adds three pair residuals. Two such residuals are centered given their common coordinate. Conditioning there leaves a correlation bounded by \(b_1\) in the triple marginal, so expanding the square costs at most \(1+2b_1\). Averaging in the range is an orthogonal projection. For z the two answers coincide by nesting and orthogonality.

Write \(S=\sum\|z_i\|^2\). On conditioning outside i and j, the pair of triple functions shares the projection \(P_{ij}h\) and the remainders have correlation bounded by a. Thus
\[
 \|\sum z_i\|^2\le A S+B\|Cz\|^2,\qquad
 \|h\|^2\ge 2s S-s^2\|\sum z_i\|^2
\]
by the square of \(h-s\sum z_i\). The h part of the form of \(\sum\lambda_i Q_i-\mu\) therefore dominates \(\langle z,(m-n C^*C)z\rangle\). The pure G part is the left side of (697) minus its first right term. The cross part is \(-2\sum_i\langle P_i(\lambda_i g_i),z_i\rangle\), since h is perpendicular to each \(g_i\).

Now use the notation of (696) for the **weighted** list in this last pairing. One may replace the vector paired with z by \(u_i=P_i g_i-t\sum_{j\ne i}g_j\), since \(z_i\) is perpendicular to each of the retained singleton spaces. Completing the square costs at most
\[
 \langle u,(m-n C^*C)^{-1}u\rangle
 \le \frac{1}{m}\left(\|u\|^2+\frac{n}{m-Ln}\|Cu\|^2\right).
\]
Use the scalar inequality on \([0,L]\). The first norm square is \(q-2t x+t^2(3N+2x)\). For each ordered pair, before symmetrizing, let \(y_{ij}\) be the orthogonal pair residual of \(P_{ij}g_i\). Then \((Cu)_{ij}=(1-t)(y_{ij}+y_{ji})/2\). Consequently
\[
 \|Cu\|^2\le(1-t)^2\sum_{i\ne j}
        \|P_{ij}g_i-v\!\sum_{\ell\notin\{i,j\}}g_\ell\|^2
     =(1-t)^2[U-4v x+v^2(6N+2x)].
\]
The inner products with the retained coordinates sum to \(2x\), because each ordered pair of distinct coordinates occurs twice. This proves (696)–(697). It also explains why one cannot insert the two singleton subtractions after using a norm bound on the unprojected triple space.

## 233. Which side of the square should pay

**PROVED · Local use of a nonconstant loss.** For every square p and side f set \(R_{pf}\) as in (647), now using the incident coefficients divided by their allowed maximum. A missing coefficient counts as zero. For parameters \(d_0,d_1\ge0\) and a scalar h define, on its exterior,
\[
     c_i=1-d_0-\frac{d_1}{3}\sum_{f\in p,\ f\ne i}R_{pf},
       \qquad \lambda_i=2h-c_i,\qquad \mu=h^2 .                 \tag{698}
\]
The omission of i is important. Every link in every staple of i is a neighbor of i. Charging this alignment to its own side was the term priced at one in (647).

Suppose (697) holds. On gradients \(v_i=Q_i f\) the local version of (560) then dominates \(\sum c_i\|v_i\|^2\). Indeed with \(H=\sum Q_i\), apply \(\|(H-h)f\|^2\ge0\) to the centered f and use the weighted scalar gap to obtain \(\|H f\|^2\ge\sum c_i\|Q_i f\|^2\). Conversely this is only used as a sufficient implication. For arbitrary lists take a factor J on the common-projection penalties of the square in (560). On the orthogonal complement of gradients its bound is \(J(2-6a)\) as in §194. The original form has no cross term by intertwining. Subtracting the form with diagonal \(c_i\) introduces a cross block of norm at most \(d_1/6\) because all four \(c_i\) lie in an interval of width at most \(d_1/3\), and a scalar diagonal has no cross block. Thus if \(J(2-6a)>1-d_0\), the vector lower bound is the diagonal \(c_i\) minus
\[
                \epsilon=\frac{(d_1/6)^2}{J(2-6a)-(1-d_0)}        \tag{699}
\]
times the identity, by completing the square. Only neighboring blocks pay for J. The nonneighbor terms needed to average (698) are intact.


## 234. Keeping the price and the prediction in the same integral

**PROVED on paper, using the finite rational comparisons below.** Take the SO(3) Wilson action with independent rotation trace coefficients between zero and \(33/128\), i.e. up through \(b=33/16\). Allow the singleton end factors of §194. On every full square (697) holds with
\[
 \begin{gathered}
 a=.205,\qquad b_1=.099,\qquad (s,t,v)=(.41,.04,.034),\\
     h=.834,\qquad d_0=.138,\qquad d_1=.06 .                     \tag{700}
 \end{gathered}
\]
In fact the proof gives a surplus of .001 times \(\sum\|g_i\|^2\) in (697). A uniform square estimate with the loss obtained by putting every \(R_{pf}=1\) would give \(6(1-.198)-5<0\). The exterior calculation will be essential.

*Character prices.* Use §§190–191 and 214–216 with common maximum \(33/128\), exterior maximum five times that. For easy reproduction here are upper bounds in the notation of (655). \(N'_k\) denotes the second sum in (655), excluding spin one, not the full \(N_k\).
\[
\begin{array}{ccccc}
 C&D&M&M_2&M_3\\
 .290225&.038787&.548404&.218529&.067324\\
 T&V_2&V_3&5r_2\ \text{lower}&m_2\ \text{lower}\\
 4.410&.273198&.054359&.038786&.218528\\
 k&R_k^*&N'_k&\epsilon_k\\
 0&.00051018&.009370&.000233\\
 1&.00003304&.002032&.000016\\
 2&.000002204&.000443
\end{array}
\]
Use lower bounds \(L_1,\ldots,L_4=.849087,.914552,.952536,.973838\) respectively. The six-staple spin-one norm is at most .627. Use the consecutive weights through order 26 in §216, next factorial term with geometric denominator as there. See [caps12.py](work/caps12.py), [output](work/caps12.log). For the bound on the character sums with squared dimensions beyond spin 26, \(d_jm_j\le1\) there by the dimension-weighted tail. For \(j\ge3,\ y=2,3\) retain \(d_j m_j^y\le7M_3^y\). The power mixture in (652)–(653) gives the marginal bounds at all the independently smaller strengths too.

*Three parameters for one exterior.* For the quaternion exponent \((165/32)q^t A q\), A positive semidefinite of trace one, write \(R=(4\operatorname{Tr}A^2-1)/3\). This is precisely the alignment in (698). Indeed \(A\) is \(1/5\) times the sum of the five weighted rank-one projections with weights in \([0,1]\), plus the missing mass times \(1/4\) times identity. Use \(\operatorname{Tr}(U^t V)=4(q_U\cdot q_V)^2-1\) and expand both squares. The padding does not affect the law. Define \(S\) by (654) with .05 instead of .045. For every side we can take a convex combination of the following rows, writing the result \((p_i,s_i,\rho_i)\):
\[
\begin{array}{r|rrr}
 &p_i&s_i&\rho_i\\\hline
0&.360&.634&-.060\\
1&.360&.696&.062\\
2&.360&.725&.168\\
3&.380&.753&.300\\
4&.416&.742&.382\\
5&.458&.723&.520\\
6&.500&.696&.700\\
7&.549&.668&1
\end{array}
\qquad
\begin{cases}
 \mathbb E X_i\in p_i\operatorname{conv}{\rm SO}(3),\\
 \sqrt S\le s_i,\qquad \rho_i\le R_{pi}.
\end{cases}                                                       \tag{701}
\]
The p in the subscript of R indexes the square. The negative entry in the price column is deliberate. The true squared alignment is nonnegative, but a coefficient in the comparison need not be.

Here are the full tests for this assertion and the two conditional angles. In (656) replace \(5^n4^{17-n}\) by \(165^n128^{17-n}\), and take \(Q=1.000009\), using the tail starting at order 18 of the exponential at \(165/32\). For each sorted degree-20 index use the \(p,f_0\) of §216 with this Q. Compute also
\[
 r_*=(4\sum_i Z_{ii}/Z-1)/3,
\]
where \(Z_{ii}\) is the same mass coefficient using \(H(r-2e_i)\) in place of \(H(r)\). Consequently mixing the \(r_*\)'s with the weights of §216 gives **exactly** R, since the coefficient polynomial for the mass has simply been multiplied by the quadratic and homogenized. Take the maximum y of the middle coordinate in (701) subject to first coordinate at least p and last coordinate at most \(r_*\). To compute it, enumerate single rows, intersections of a segment with either constraint at equality, and intersections of triples with both constraints at equality. These suffice by linearity on the probability simplex with two extra half-spaces. The log below gives a witness for every tuple.

For \(\ell_k,n_k\) of §216 use the new prices above, i.e.
\[
 \ell_k=1-C M^k(A'+Q-1)+.038786(.218528)^k B'/Q-\epsilon_k,\quad
 n_k=C M^k f_0+N'_k,
\]
where \(A',B'\) are the mass averages of \(R_1(n),R_2(n)\) in that coefficient. Test (657) with
\[
\begin{array}{cccl}
 \theta&X&Y&H\\
 .46&C&D&.1942\ell_0-.09 n_0-.002251\\
 .44&C M&D M_2&.099(\ell_1-n_1)-.000146\\
 .41&1&.05&1.41(y-.3525).
\end{array}                                                       \tag{702}
\]
[Integer and rational tests](work/mom12.py) using the moment and matrix routines in [block11](work/block11.py) and [exact11](work/exact11.py) give 11016 positive pivots, 2592 matrices, zero failures ([log](work/mom12.log)). In the log, a single index names a row. Three numbers indicate two row indices and the binding column, numbered from zero. Four give three row indices and the flag 4 for both constraints. Thus mixing as in §216 gives (701) by \(1.41(s_i-.3525)\le s_i^2\) and the convex upper cap on the rotation mean. This last step uses **one center parameter** .41 in the third row throughout, so the quadratic forms of centered products really do mix. For the two angles use \(T R_0^*\le.002251,\ T R_1^*\le.000146\). The calculation of §217 now has \(Y=.1942-.09s'\) with \(s'\) the geometric mean of the two \(N_0\)'s. The comparison \(Y^2+.205s'Y\le .205^2 L_2\) follows by negative discriminant. This gives a by (651). For the second angle (702) gives \(W_1\le.099(L^{(i)}-N_1)\), with (652)'s updated \(L^{(i)}\le1\), so (649) gives \(b_1\).

## 235. Paying for the three other sides

**PROVED · Completion of (700).** Denote by \(Q_i^*\) the bound on the squared prediction of an i reading from the other three links. Use \(U_i^*\) for the sum of its three squared prediction bounds from two links. Thus \(q\le\sum Q_i^*\|g_i\|^2,\ U\le\sum U_i^*\|g_i\|^2\) in (696). These bounds are (661)–(662) with the following precise changes. Use \(p_i,s_i\) from (701) in place of \(m_i,s_i\), .05 in place of .045, the prices in §234, and
\[
  e=(.784,.844)_k,\qquad J=(.0371+.41w,\ .0392+.37w)_k .
\]
Use \(\sqrt{T/3}\) in place of 1.191 and .549 in place of M in the \(3M^y\) tail. Indeed \(e(1+3CM^4+N'_2)\le L_{1+k}\), and for \(J=x+y'w\) we have \(12ex\ge(1-y')^2,\ x\ge(.5-y')(.549)^{3-k}\). The proof of §217 applies unchanged, including the separated pair of observations. Use the following correlation bound on two singleton functions when the remaining k and l are integrated:
\[
          X_{ij}=\frac{1.055}{L_3}
            (C p_k p_l s_i s_j+1.02 T R_2^*).                    \tag{703}
\]
In fact \(D M_2^2\le.05 C(.360)^2\), \(.753^2+.634^2\le2.04(.753)(.634)\), and \(1.055^2 L_4\ge1+1.055(3CM^4+N'_2)\). Use (651) as for (660), bounding the marked means in the original spin weights by the uniform cap M. More explicitly, when changing the spin-one weight in (651), take the smaller of each \(p_k,p_l\) and M for that purpose, then increase to the displayed prices after applying (651).

Write \(r_i=\max(0,\rho_i)\), \(z=\sum r_i,\ O_i=z-r_i\). It suffices to prove (697) for \(\lambda_i=.806+.02 O_i\), because increases of the weights in the resulting **scalar gap** are harmless. Use the following lower bound instead of m in (696):
\[
 D_0=4(.806)-h^2+.06 z,\quad
 m_*=D_0(2s-(1+3a)s^2)-.806-.02z,\quad
 n=D_0(1-a)s^2,\quad g=m_*-(1+2b_1)n .
\]
It is legitimate to make this replacement already in the square completion on z in §232 (the triple vector there). Here \(m_*>g>0\) and \(k=n(1-t)^2/g\). The three needed coefficient comparisons are
\[
\begin{split}
 \lambda_i^2/m_* &\le A_i=1.119+.031O_i,\\
 k\lambda_i^2/m_* &\le K_i=1.979+.065O_i,\\
 0\le h^2-\{2t-2t^2+k(4v-2v^2)\}\lambda_i\lambda_j/m_*
                   &\le .3465-.01(r_k+r_l).                     \tag{704}
\end{split}
\]
In the last line k in the subscript labels a remaining side. To verify the first two, \(1/m_*, n/(m_*g)\) decrease in z, by differentiating these ratios of linear factors. Use \(z=O_i\). For the last, \(n/g\) increases. Holding the two unmarked coordinates fixed, \(\lambda_i\lambda_j/m_*\) increases with either marked coordinate since \(.02m_*(0)>.866m_*'\). Set the two marked coordinates to zero for the upper bound. For the lower use \(m_*(0), k(4)\) and both weights at most .866. After clearing positive denominators the three upper tests are polynomials of degrees 2,3,3 on \([0,3],[0,3],[0,2]\). Their Bernstein coefficients in billionths rounded down are respectively
\[
 (389209,712278,1037547),\quad
 (135146,242663,332833,400739),\quad
 (125172,190645,263139,343215).
\]
Here the cleared multipliers are \(m_*,m_*g,m_*g\), in order. The sign check uses the nonnegative Bernstein basis on each interval.

From (696)–(697), it now suffices that the following symmetric matrix be nonpositive on nonnegative vectors:
\[
\begin{split}
 H_{ii}&=h^2-\lambda_i+\lambda_i Q_i^*
                +A_i(Q_i^*+3t^2)+K_i(U_i^*+6v^2),\\
 H_{ij}&=[.3465-.01(r_k+r_l)]X_{ij}\quad(i\ne j).               \tag{705}
\end{split}
\]
In fact the cross coefficient on actual correlations is nonnegative by (704), so testing on \(\|g_i\|\) is sufficient. We may reduce every \(r_i\) to \(\rho_i\), including negative values. The off-diagonal entries only increase. In the diagonal the derivative in \(O_i\) is
\(-.02+.02 Q_i^*+.031(Q_i^*+3t^2)+.065(U_i^*+6v^2)<0\).
For example \(Q_i^*,U_i^*<.1\) follows from their positive formulas at \(p_i=.549,s_i=.753\) simultaneously (or the vertex check below).

*Interpolation.* Draw one row of (701) on each side independently with the mixture probabilities already obtained. The expectations of the diagonal entries in (705) dominate those at the means. For i this uses convexity in \(s_i\). For any other index the prediction bounds are convex nondecreasing in its first coordinate with the other variables fixed, by the supremum formula following (662). Its last coordinate is nondecreasing along the row list just as the first is, so for the product with any of the three positive affine multipliers use the nonnegative covariance of ordered lists. Iterate one side at a time. In an off-diagonal entry the only loss is from \(-.01\) times the covariance of the first and last coordinates of either unmarked side. This covariance is at most \(1.06(.189)/4\), by Schwarz and the variance bounds from the two ranges. Thus the loss per row in the four by four matrix is at most
\[
      3\cdot 2(.01)\frac{1.06(.189)}4
                \frac{.549(1.055)C(.753)^2}{L_3}<.00031 .
\]
This accounts for the sign of the nonconvex term.

For each of the 330 multisets of four rows of (701), \(-H-(.00031+.001)1\) has four positive leading pivots. See [square12.py](work/square12.py) and [results](work/square12.log). The predictions are rounded upward at the radical, at the top eigenvalue, and at the final division, with mesh \(10^{-10}\). The two-by-two determinant at the rounded eigenvalue is checked as well. Permuting the sides just permutes the matrix since the prediction price already covers separated observations. Averaging proves (705) with the asserted extra margin, hence (700).


## 236. Leaving four links of the exterior free

**PROVED · A product of two adjacent free rotations.** Given all other links, suppose two free sides occur in exactly one common square, with all other incident interactions as in §234. Let Y be their product in order along the square, allowing the intervening fixed rotations of that square. Then, with \(|A|=(\operatorname{Tr} A^t A/3)^{1/2}\) on three by three matrices,
\[
                      |\mathbb E Y|\le .42 .                     \tag{706}
\]
An individual free side has mean of norm at most .627 by §234. These are uniform conditional bounds. The use of the Frobenius norm will let us condition a second time at a neighboring staple.

*Proof.* Absorb the other side matrices so the common tilt is \(\exp(t\operatorname{Tr}Y)\), \(0\le t\le33/128\). Write plain expectations here for the independent exterior laws before this last tilt. Write \(M_Y=\mathbb E Y\), \(z=M^2\), and \(c=3r_1(t)\in[0,C]\). Then \(M_Y\in z\operatorname{conv}{\rm SO}(3)\), and all higher spin means have norm at most \(m_j^2\). Normalize the tilt by its Haar integral. Its expectation is at least \(1+c\operatorname{Tr}M_Y-.009370\). The main terms of the numerator of the tilted mean are
\[
              M_Y+c\left[I/3+
                 ((\operatorname{Tr}M_Y)I-M_Y^t)/2\right].         \tag{707}
\]
Indeed in \(Y\operatorname{Tr}Y\) trace the second factor of \(Y\otimes Y\). The scalar projection gives \(I/3\), and the antisymmetric projection gives the displayed linear term. The latter follows by contracting the two alternating tensors in the map from vectors to antisymmetric matrices. The projection onto spin two costs at most \(5M_2^2/3\) in operator norm before multiplying by c. In general the partial trace over spin j of a block on spin v in \(1\otimes j\) costs at most \(d_v/3\) times its norm, by inserting the two projections and using Schwarz as in (592). Thus all terms left out cost at most
\[
 C\,5M_2^2/3+D(3z+5M_2^2+7M_3^2)/3+.025864 M_2^2<.04.
\]
For the last term use \(\sum_{j\ge3}d_j^2 r_j\le.025864\) by the same character calculation and \(m_v\le m_2\) at \(v\ge2\) by §190. Operator norm bounds the normalized Frobenius norm used here.

It remains to bound the norm of (707) plus .04 by .42 times the mass lower bound. By convexity first in c and then in \(M_Y\) take \(c=0,C\), \(M_Y=zR\) for a rotation R. Put \(x=\operatorname{Tr}R\). The squared norm is
\[
       z^2+2cz(x/9+zx/3)
                +c^2(1/9+2zx/9+z^2(3+x^2)/12).
\]
Use \(\operatorname{Tr} R^2=x^2-2x\). At zero the comparison is immediate. At C, subtract this from \([.42(1+Czx-.009370)-.04]^2\), whose inner expression is positive. In \(x\in[-1,3]\) the degree-two Bernstein coefficients of the difference exceed .05537, .02263 and .00123 respectively. This proves (706). All fixed end rotations can be removed from the answer by the norm invariance.

**PROVED · Two staples meeting at the same far end.** In a conditional chain of up to four links, each interacting only with its neighbors along the chain and all other interactions singleton staples, the heat-bath gap is at least .59. Indeed expanding the square of the sum of the \(Q_i\)'s, a neighboring pair can cost at most \(a=.205\) times the sum of the two squared residual norms by the two-projection proof of (560), with the common range nonnegative. Nonneighbors commute with nonnegative product. Each link has degree at most two. This gives \(H^2\ge(1-2a)H\) and constants as the kernel. In particular any two single-variable readings have correlation at most .41 in absolute value, also on subchains after pinning links. For centered unit readings with correlation \(r\ge0\), their sum has variance \(2+2r\) but Dirichlet form at most \(2(1-r^2)\), by predicting each reading from the other. Reverse one sign when needed.

For the two middle variables \(X,Y\) the marginal correlation is at most .25, including after the outer variables K and L are integrated. To see this, if \(Z\) is independent of Y given X, the conditional correlation of X and Y given Z is at most u and the correlation of X and Z is at most v, their X,Y marginal correlation is at most \(u/\sqrt{1-v^2}\). For a centered unit reading f of Y put \(g=\mathbb E[f\mid X]\). Conditioning on Z gives
\(\|g\|^2\le u^2+(1-u^2)\|\mathbb E[g\mid Z]\|^2\)
by the Markov property and total variance. Use \(v^2\|g\|^2\) in the last term. First remove K with L fixed, then remove L, interchanging X and Y for the second application. Use \(v=.41\) twice, starting at \(u=.205\), since \(.205/(1-.41^2)<.25\). If the middle bond is absent take zero.

Let \(A_1,A_2\) be the two rotation products on the pairs \(K,X\) and \(Y,L\), in either orientation along their own face, with fixed rotations. The leaves are independent given the middle two variables. The two conditional means given the respective middle variables have norm at most .627 pointwise and unconditional means of norm at most .42, by (706) with the other pair fixed. Apply the marginal correlation estimate to the nine coordinates and Schwarz, using arithmetic means on both the means and the standard deviations. This gives
\[
  \mathbb E\,\operatorname{Tr}(A_1^t A_2)/3
       \le .42^2+.25(.627^2-.42^2)=.23058225.                    \tag{708}
\]
If one product is fixed, use .42 instead. None of these steps requires controlling the whole star of a lattice vertex given its exterior.

## 237. The full inverse on the torus and at the two ends

**PROVED · Charging (708).** Keep (700), using J equal to 1.22 on neighboring common-projection penalties. Use 1 on all nonneighbors. In (699) the error is less than .0013. On the ordinary four-torus the resulting M of (560) satisfies
\[
                       M\ge .020776\,1.                            \tag{709}
\]
On the strip of length \(d\ge3\) with the endpoint gauge of §194, the lower bound is .0058 everywhere and .020776 on the diagonal contributions of links whose midpoint time lies strictly between 2 and \(d-2\). That is, the form dominates the sum of the respective constants times the squared component norms. These bounds use neither a lower bound on any strength nor a pinning assumption on arbitrary subsets of links.

*Geometry.* For each full p with side e and \(f\ne e\), expand \(R_{pf}\) as in §211, with the new normalization. The five diagonal terms cost \(1/5\). Each of the ten unordered crosses has coefficient \(2/25\) times the two strength fractions and has reading \(W=\operatorname{Tr}(A_1^t A_2)/3\). For each of the two contributing staples of f leave its opposite link and **one further link** free. When f meets e choose the end of f away from e for that further link. When f is parallel to e use opposite ends of f for the two staples, assigning them in any deterministic order. For a singleton staple on a fixed end of the strip leave neither link free and use the fixed rotation. There is at most one singleton for f.

Here is an explicit incidence check. Orient e along the unit step u. In the meeting case write f as a step v from an endpoint H of e. Each additional full staple uses a step w transverse to v, excluding the step along e toward its other endpoint. The two links left free are the translate of f by w and the w link at \(H+v\). Neither is in a square with e. For example when w is the outward continuation along e, that last parallel link has a different longitudinal interval. For different w the translated f links are nonneighbors, since two different neighbors in the transverse grid cannot be adjacent on these periods. Neither meets the w link of the other staple. The only possible cross interaction is between the w links at \(H+v\), and they have at most one common square. In the parallel case f is the translate of e by a transverse v. The two other steps are transverse to u and different from \(-v\). The opposite links are translates by \(v+w\), two steps without reversal. The further links start at different ends of f and are transverse. They cannot be opposite links of one face since the steps are distinct, nor can they meet each other or the other translated link. None is a neighbor of e. This proves the chain description, including on periods four. In the gauged strip any nonsingleton face used in this description has its four variables free.

*Conditional cost for a function of the entire field.* For \(-1/3\le W\le1\) of conditional mean at most u and a real arbitrary reading v on the free chain, the reciprocal chord argument of §211 gives
\[
 \mathbb E W v^2\le c\mathbb E v^2+26\operatorname{Var}v
 \quad\text{if}\quad 26(c-u)\ge(1-c)(c+1/3).
\]
Indeed interpolate \(1/(26+c-W)\) at the two ends and use Schwarz against its reciprocal. Take \(c=.248\) in (708) and .437 if one staple is fixed. Both pass. Apply this to \(v_e\) in (560) on each exterior fiber. The variance costs at most \(1/.59\) times the sum of the corresponding \(Q_k\) costs. Thus the direct price of \(R_{pf}\) is
\[
 .2+.8(.248)=.3984,\qquad
 .3984+(8/25)(.437-.248)=.45888
\]
respectively. The latter counts four crosses with the singleton.

At fixed e each free k can occur at most twelve times in the chain costs. For parallel k transverse to e in its displacement, at most two nonreversing transverse paths of length two reach it, also at period four. If it is parallel but has the outward longitudinal interval, it can only be a further link at the far end of a meeting f, determined by its displacement and the end. For perpendicular k there are at most three roles. As the translate of a meeting f, the sign of f is fixed by the longitudinal interval of k along its own axis, and the transverse position of k can be adjacent to at most one of the adjacent endpoints of e. As the further link for a meeting f, its end at the coordinate of e along k determines \(H+v\), hence H and v from the u coordinate and transverse displacement. As the further link for a parallel f, the analogous end determines the translate v of e. Each role identifies the staple, and it has at most four partners. This proves the count. Thus the price for the ordered nonneighbor norms is at most
\[
                  .02(2/25)\,12(26/.59)<1 .                     \tag{710}
\]
For these nonneighbors the corresponding term in (560) is exactly \(\|Q_k v_e\|^2\) after canceling the mixed pairing, since \(Q_k,Q_e\) commute and \(Q_e v_e=v_e\). The averaging therefore works also for vectors concentrated on unusually coherent exteriors.

Sum (699) as in (561). In the torus each link pays six losses at most \(.138+.06(.3984)+.0013\), which proves (709). In the strip a spatial link on the first or last interior slice has only five full squares and can pay .45888 throughout. At every other link, in each full square at most two of the three other sides can have a singleton among their other interactions. In a spatial square all sides have the same time. In a temporal square just the spatial sides can have such a singleton. Hence use \((.3984+2(.45888))/3=.43872<.44\) and \(1-6(.138+.06(.44)+.0013)=.0058\). Outside the two boundary layers the ordinary torus price applies. This proves the asserted vector bounds. See [path12.py](work/path12.py), [output](work/path12.log). That file also checks the more expensive J equal to two, which suffices at a lower time exponent.

## 238. A stronger estimate on the ordinary experiment

**PROVED on paper · SO(3) Wilson, all periods at least four.** With \(V\) the spatial volume and r the time period,
\[
 \boxed{\quad 0\le b\le33/16,\quad
      \lambda_1/\lambda_0\le e^{-.24},\qquad
      0\le w_r\le p_r\le12800\,V e^{-.24(r-7)} .\quad}            \tag{711}
\]
In particular \(w_r<10^{-10}\) on spatial cubes of side \(2r\) from \(r=224\). The absolute bound on p holds also for independent face strengths in \([0,33/128]\), repeated on the second strip. This improves both the interval and the rate at its right end. It was not necessary to assume the affine scalar estimate in (648).

*Proof.* The mixed blocks on neighbors in the modified (560) cost at most \(\max(.22,.205)=.22\) by the orthogonal block calculation of §194. By (563) the time weighting at rate .24 costs less than \(.020776-.001\), and that at .12 costs less than \(.0058-.001\). This gives the vacuum eigenvalue assertion by §181 with the former rate on the unpinned torus. All directions on the strip admit .12. For the full exchange use a time weight of log slope .24 on \([3,d-3]\), constant on each of the remaining end intervals, or constant everywhere for \(d\le6\). Every changed pair has both midpoint times strictly between 2 and \(d-2\). Thus all changed rows can use the larger reserve of (709), and the unchanged rows have no weighting loss. The conjugated inverse has norm at most 1000. The two scores use only the spatial links in the first and last interior slice. As in (599), with \(d=r-1\), their mixed log derivative is bounded by
\[
                1000(33/64)^2 e^{-.24(r-7)}\|u\|_2\|v\|_2 .
\]
Integrate in the exact exchange rectangle (567). The length product costs at most \(48V\). For the numerical threshold use \(.24(224-7)>52,\ e>8/3\), and \(12800\cdot448^3\,10^{10}(3/8)^{52}<1\), with decreasing majorant thereafter. The [time calculation](work/strip12.log) uses the rational cosh caps of (563).

**PROVED using earlier paper lemmas · The signed insertion in this interval.** The uniform absolute estimate in (583) holds with exponent .24. Indeed (709) gives the covariance used for (584) on every periodic torus, independently in each direction, with each face varied over the larger cube. The interpolation of §186 uses just this and the absolute rejoining bound. In particular for the actual Wilson score \(B=\sum\operatorname{Tr}U_p/8\),
\[
  |p'_r|\le C V(1+r)^{11}e^{-.24r},\qquad
  |2\operatorname{Var}_r B-\operatorname{Var}_{2r}B|
                         \le C V(1+r)^{22}e^{-.24r}.              \tag{712}
\]
The second formula uses the difference **after** rejoining, including the diagonal. It holds on sections growing exponentially with r as well. By (344) even the positive square in \(F''\) is then bounded on \(w\ge w_->0\), by \(C_{w_-}V^2(1+r)^{22}e^{-.48r}\). At aspect two the fixed band is eventually empty. The closer question about the *relative* change still calls for a separate argument.


## 239. Restoring the lift signs, including a conditional redraw

**PROVED on paper.** On SU(2) use the action (676), independently on every face, now in the larger region
\[
 \boxed{\qquad b_p\ge0,\quad |u_p|\le .1,\qquad
              b_p+2\log\cosh u_p\le 33/16 .\qquad}                \tag{713}
\]
For the actual SU(2) conditional redraw of single links, the sum of the residual projections has a positive gap independent of the periods, strengths and, on strips, of **both pinned sections** in the endpoint gauge. The strip assertion uses lengths at least four. Periodic lengths are at least four. I prove this without asking that two pinned spatial sections have compatible signs.

**PROVED · The boundary correction to (679).** In the gauge of §194 for a strip, remove constant terms. The active faces are full squares and one singleton per spatial link at time 1 and at time \(d-1\), d the strip length. Call two active faces adjacent when they share a free link. The sign sum (679) holds with binary closure on the free links only. Signs of the fixed end sections are part of the coefficients. Use the same \(R_p\) for the resulting rotation product, including its fixed factors. For a singleton the product used in its fundamental term includes the prescribed SU(2) end link.

A rooted majorant for **minimal** closed sets in this convention is
\[
    f(z)=4 z^5+4 z^6+48 z^8+2\cdot5^5 z^9/(1-5z).                \tag{714}
\]
Here and below the unpinned torus also satisfies these looser bounds. A closed set without singletons is covered through area eight by the cube argument of §224, embedding an open strip in a larger torus. In a closed set the singleton links at either end form an even graph in that spatial slice, by taking the binary boundary of the ordinary square boundary. Each nonempty such graph has at least four edges. At any intervening half-time plane the crossing faces also form an even graph, now by closure on the free temporal links. If any cross, at least four do. With area at most eight and a singleton this would use all eight, leaving the other end of the crossing layer uncovered. Two nonempty end graphs alone cannot close either.

With a single end graph and no crossing faces, all the remaining faces must be spatial in that same layer at these areas. With one, there are exactly four singletons, giving at most four sets per root (a singleton edge is incident to four spatial squares). Two spatial squares require at least six singletons, with equality only for a shared edge. A specified singleton has at most four choices for the first square and twelve for the second, also covering the count at a specified spatial square. Three spatial squares require at least six end edges since each pair cancels at most two incidences. With four spatial squares the only possibility through area eight would be four end edges. A four-cycle that is a boundary is an elementary square. Indeed the only other possible simple four-cycle on this grid winds once around a period four and has odd intersection with a coordinate cut. Adding the elementary square to the four faces by symmetric difference would give a nonempty closed set of at most five full faces, impossible. This proves all the small counts.

For area \(n\ge9\) grow a minimal set from its root using a deterministic outstanding link until just three faces are missing. There are at most \(5^{n-4}\) choices. Two different three-face completions differ by a nonempty even-sized closed set of area at most six, hence by a full cube. They must be disjoint and the three given faces determine the cube uniquely. At most two completions are possible. These counts prove (714).

*Logarithm.* Use the tree proof of (682) with this f. The same 20 and 21 bounds apply, since the incident count at every free link is at most six. At .1 the majorant through a specified face is at most .000060 and its first size moment at most .000380. Indeed
\[
 .1/(1-41(.000060))<x=.1003,\quad
 f(x)<.000060,\qquad xf'(x)(1+41(.000380))<.000380 .
\]
Separate off the length-five lists. **They use exactly four free links on one full square.** Thus they contribute nothing to mixed blocks between nonneighbors. For the remaining lists we may use
\[
                A=.000020,\qquad D=.000180                      \tag{715}
\]
for the same two bounds. This subtraction is made in the **majorant series**, whose coefficient at order five is exactly four, irrespective of the actual number of five-face sets at a given root. All contributions of larger order, including products involving a length-five piece, are retained.

## 240. A gap first on rotations, then on the full SU(2) field

**PROVED · Rotations.** Use their marginal (679). On any set of at most four free links, the change of the conditional log density from the pure rotation law of adjusted strengths in (713) has oscillation at most
\[
       v_0=24(2A+.1^4/48)+32(.1)^5=.00133 .                      \tag{716}
\]
Indeed use (680), (715) and at most four of the length-five lists per free link. The constants in the exponent cancel in this comparison. The scalar weighted square gap of §234 loses at most a factor \(\eta=e^{-v_0}\), by the infima of squared errors proof of §225 with the positive weights included. In the square of the local generator H now use \(\|(H-\eta h)f\|^2\ge0\) on centered f. The result on gradients has diagonal entries at least \(\eta c_i\). Only a scalar gap is needed at this stage.

The chains of §236 in the new marginal have gap at least \(.59\eta>.588\) by the same comparison. A reading W of range length \(4/3\) changes in mean by at most \((4/3)(e^{v_0}-1)<.0018\). The chord calculation therefore works with \(c=.251,.44\) for the two cases and the same multiplier 26. In (710) use .588. The two direct prices for \(R_{pf}\) become .4008 and .46128. Away from first and last interior spatial links, **at most one** of the three sides can carry the latter price per square, since \(d\ge4\). Use .421 for their average, and .462 on the five-square links.

For clarity, nonneighbor projections need an additional justification here. With \(s_{ek}\) as in §225 and costs from (715), their residual angle \(\alpha_{ek}\) is at most \(1.01s_{ek}\) by the two-link likelihood comparison there. The length-five lists do not enter. Thus the maximum row sum is at most \(l=1.01(24D)\). For \(v_e\in\operatorname{ran} Q_e\),
\[
       \|Q_k v_e\|^2\le\|\Pi_{ek} v_e\|^2+\alpha_{ek}^2\|v_e\|^2 .
\]
Indeed the common range is orthogonal to the angle block in §180. In (560) the available diagonal terms are precisely the common projections in this display, and the mixed pairing after their removal costs at most l in the summed quadratic form. Thus one can use the chain comparison at additional total loss at most \(l+l^2\). Apply (560) to gradients of the **new** marginal. Its lower bound there is at least
\[
    1-6(.138+.06(.421)+v_0)-l-l^2>.007 .                         \tag{717}
\]
The version with five losses at .462 is larger. This proves the rotation redraw gap as in (561), with pins too. All the comparisons through (717) are in [mix12.py](work/mix12.py) and [its log](work/mix12.log).

**PROVED · Signs at fixed rotations.** For each full square the conditional sign law relative to its four independent exterior fields has factor \(1+t\prod_i\sigma_i\), \(|t|\le.1\). The separate means before this factor are at most .5 in absolute value by five exterior terms. In a two-spin product tilted by \(1+zXY\), if the original means are x,y, the absolute correlation is
\[
   |z|\sqrt{\frac{(1-x^2)(1-y^2)}
                    {(1-z^2x^2)(1-z^2y^2)}}\le |z|
\]
by computing the two means and their product moment. This bounds arbitrary centered readings on binary variables. For the prediction of one sign from a list the sufficient statistic is the product of the observed signs. Each integrated sign contributes its exterior mean to z. Thus (587)–(588) apply with \(a=.1,b_1=.05,\ x\le.075,\ q\le.01,\ u\le.0025\) in their notation. Even dropping the favorable square proves gap .88. Summing the local square inequalities on gradients gives a uniform sign gap \(6(.88)-5=.28\), since nonneighbor updates at fixed rotations commute. Singleton fields only enter the exterior means. These estimates tolerate every frustration.

**PROVED · Joining the two redraws.** Write \(\nu_R\) for the sign law at fixed rotations and \(g(R)=\nu_R f\). In these coordinates \(D_e(f)\) denotes the expected conditional variance of changing one whole SU(2) link. The integrated sign variance is at most \(\sum_e D_e(f)/.28\) by the preceding gap and the decrease of expected conditional variance under extra conditioning.

For a replacement \(R^e_z\) by z, set \(W_e=d\nu_{R^e_z}/d\nu_R\) using the fixed measurable lift convention. This is a bounded function of signs at e and its neighbors, with bounded reciprocal, since at most six fundamental terms change. The difference of g is the sum of
\[
  \nu_{R^e_z}\big(f(R^e_z,\sigma)-f(R,\sigma)\big),\qquad
                   \operatorname{Cov}_{\nu_R}(W_e,f).
\]
For the first term integrate its square over R and an independent conditional rotation replacement given the other rotations. It costs at most \(C D_e(f)\). To see this, use Schwarz and compare the old and new sign laws by their bounded ratio. Both the conditional rotation replacement and the full single-link conditional densities have uniform bounds above and below relative to their uniform reference measures, by the six bounded terms. With all exterior SU(2) links fixed, the two choices with the *same* sign have joint density bounded by a constant relative to two independent full conditional draws, since equal-sign restriction on two uniform signs costs a factor two. This proves the claim.

For the second term, at fixed R the map \(a\mapsto\sum_e\int a_e(z)(W_e-1)\,dz\) has norm at most C from the sum of the Haar second-norm spaces to \(L^2(\nu_R)\). Indeed the sign gap bounds its variance by the sum of the variances at individual signs. Each sign appears at most 19 times, each \(W_e\) involves at most 19 signs, and all are bounded. Use Schwarz in those sums and in z. The adjoint estimate and the upper bound on the rotation replacement density therefore charge the sum of the second costs to \(C\operatorname{Var}_{\nu_R} f\). Apply (717) to g and add the conditional variance part. This proves
\[
                \operatorname{Var} f\le C\sum_e D_e(f)           \tag{718}
\]
on the full link field. This argument has no small-rotation assumption and uses no continuity of the lift convention. The conditional redraw in (718) is the original smooth SU(2) one. In the strip the redundant Haar bonds can again be adjoined independently, with gap one on those coordinates.


## 241. Exchange on a two-dimensional set of bare couplings

**PROVED · An absolute rate including electric sectors.** On the whole inhomogeneous region (713), repeating strengths on the long ring,
\[
                   |p_r|\le45000 V e^{-.03r}.                    \tag{719}
\]
At homogeneous nonnegative strengths the full transfer satisfies \(\lambda_1/\lambda_0\le e^{-.03}\) and \(0\le w\le p\), so at aspect two \(w<10^{-10}\) for \(r\ge2000\). For instance the estimate includes \((b,u)=(2.0525,.1)\), since \(2\log\cosh u\le u^2\). This is a mixed action with an adjoint term. In particular the comparison does not give a bound at this value of b on the axis using only fundamental plaquettes.

*Proof.* For the unpinned marginal on rotations return to (682), now with \(v_0=.00045175\) as in §225. The angle of a neighboring pair is at most .207 by the likelihood comparison in §225 applied to .205. For J equal to two, (699) used on the diagonal scaled by \(\eta\) has error at most .00016. The proof of (717) now works for arbitrary vector fields, with price .4008 and with this additional error at every square. Weight by .08 times a coordinate distance. The real neighboring block loss is at most \(X+\sqrt{X^2+48Y^2}\) from (563), with \(X=\cosh(.08)-1,\ Y=\cosh(.04)-1\).

There is an extra saving for the longer interactions. Each connected closed set of n faces uses at most \(n/4\) crossing layers in any given coordinate by the slice argument of §224. Project its support to that circle. It is connected and each occupied unit interval needs crossing faces. The same bound holds for a connected list with repetitions, by summing its sizes. Allow an additional unit for origins or midpoints. Thus .08 times the diameter is at most \(.02n+.08\). With \(l=1.01(24)(.000071)\), the nonneighbor loss after weighting, including the diagonal charge, is at most \(e^{.08}l+l^2\). The remaining lower bound exceeds .01 by the calculation
\[
 1-6(.138+.06(.4008)+.00016+.00045175)
       -l/.92-l^2-X-\sqrt{X^2+48Y^2}>.01 .
\]
This gives inverse norm at most 100, also for smaller weights.

Use the two-seam integral of §226 at .06. Linear weakening of both couplings stays in (713). For the effective log-density derivative at seam A, a one-face term costs at most \(3b/8+|u|\le1\). For lists of n faces the derivative costs one list price per occurrence as in §226. The weighted gradient length squared is at most \(35|\mathcal A|\), since its maximum times its sum per marked face costs at most
\((6+6D)(4+800D)/.94^2<35\) with D equal to .000071. Indeed the weight costs at most \(e^{.06+.015 n}\), and \(n e^{-.005 n}\le200\). The same count gives direct mixed derivative at most \((200D/.94)|\mathcal A|e^{-.06\lfloor r/2\rfloor}\). Summing through the two short and one long integral costs less than \(12(3500+200D/.94)/.94\) times \(V e^{-.03r}\). This proves (719), with [rational comparisons](work/mixedtime12.py) and [log](work/mixedtime12.log). The spectral assertion follows at fixed section by taking roots as in §226. All parameters in the ordinary transfer are nonnegative for that assertion.

**PROVED · Return to local estimates in the full field.** The scalar estimate (718) on strips and tori suffices in place of the weighted vector inverse for the following qualitative bounds. If U is a centered bounded function supported in a ball of radius R, then
\[
 |\mathbb E U Z|
 \le C(1+R)^C\|U\|_\infty
       \left(\sum_k e^{-c(d(k,\operatorname{supp}U)-C R)_+}
                         \mathbb E|Q_k Z|^2\right)^{1/2}.         \tag{720}
\]
For support in a specified finite set one can instead use a polynomial in its size and the distance to that set in the exponential without the \(C R\) enlargement. Here the metric may be the maximum of the coordinate distances. To see this use the decomposition (624) with the true full generator. Integrate \(Q_k e^{-tH}U\) over successive unit intervals and use the restricted-generator expansion there. In the proof of (624) the only inverse input is a scalar gap, now (718). The probability of reaching a specified support from outside an enlargement of radius L during time \(t\le m+1\) is bounded by its size times \(\sum_{j\ge cL}(18(m+1))^j/j!\) by the ordered clocks of §196. Start at \(L=C(m+1)\), with C large, then increase by one at a time, using differences. Thus each piece has second norm at most \(C|\operatorname{supp}U|\|U\|_\infty e^{-c(m+j)}\) at additional radius j by the scalar gap and the sup comparison, and only polynomially many k occur. Pair each piece with \(Q_k Z\) and apply Schwarz, spending half the exponential on the distance. This proves (720). The independent bonds of the gauge construction are isolated vertices. Undoing the gauge to read original links increases supports by a bounded amount. This argument works for bounded measurable readings, including indicators.

In particular the log cross ratios of open kernels have bound \(C V e^{-c l}\) at length l, the value estimate needed in (612). Indeed a derivative at one pinned link leaves an insertion on its adjacent interior link, after the endpoint gauge. Use (720) on the two insertions at opposite ends to bound the mixed derivative by \(C e^{-c(l+d_{\rm sp})}\), taking half the time and half the spatial distance, with bounded offsets. Sum in the spatial indices for the row bound, and integrate the angular paths. This also proves the spatial and time estimates at the beginning of §201 for SU(2), since the angular velocities on either compact group have bounded-length paths and the adjoint and fundamental local derivatives are bounded. None of these assertions conditions the sign expansion on arbitrary interior pins.

## 242. Relative costs and what differentiating a local insertion requires

**CITED / PROVED by substitution in the earlier paper argument.** On any compact part of the homogeneous nonnegative region in (713) with \(b+u\ge b_0>0\), the estimates (579) and (644) hold for the full SU(2) trace with \(m=m_{\rm mix}\ge.03\). The rotation version holds for \(b_0\le b\le33/16\) with \(m=m_{\rm rot}\ge.24\). In (644) take either or both types of face reading, and use the larger of the two absolute coefficient amplitudes per slab. Thus, for example, in any unit homogeneous coupling direction, with its **actual** summed action B at the two periods,
\[
 \begin{split}
 |p'|&\le C r p,\qquad
 (p')^2/p-Crp\le 2\operatorname{Var}_r B-\operatorname{Var}_{2r} B
                                         \le C r^2 p,\\
 |F'|&\le Cr,\qquad  F''\le C(r+w r^2),\qquad |F''|\le C r^2 .    \tag{721}
 \end{split}
\]
At the stated aspect the upper curvature is at most \(Cr\). The two-slab bound is \(C p\) on the signed susceptibility even for coincident slabs. On the restricted positive intervals both \(m\)'s are Lipschitz and semiconcave. Here and below a prime in a unit direction holds that direction fixed for the second derivative.

For precision about the inputs, these conclusions invoke the written lemmas of §§185–186,195–206,208–210. The following are the adjustments for the mixed action.

* The homogeneous transfer is positive by the same two Euclidean features as in §226. The lower trial (689) gives \(p/V\ge c d_*^r\) and the single excitation has ratio bounded below on the indicated compact sets. Apply the periodic enlargement argument of §185 in all axes using (719), or (711) for rotations. For the high derivatives in (583), apply (584) to the original one-face readings by (720). Equivalently at any fixed order use the summable bound from (584) and inward interpolation with a fixed small rate loss. When using two sorts of coefficients simultaneously, there are uniformly bounded inward generating directions. Indeed the allowed nonnegative region is convex with a fixed interior ball. For a vector profile of maximum one, take the profile pointing to the ball center and that profile plus a small constant times the given vector at each face. Their difference supplies the desired profile, and their convex averages still point inward. This also works at the axes by continuity of the finite integrals. Thus the differentiated spatial clipping errors in §§206,210 are exponentially small. No thermodynamic derivative is inferred just from convergence of the values.
* The real bounded generators in §196 now have scalar gaps by (718). For the rotation case use (709) and the strip version there. The local derivatives and inverse single-link densities are uniformly bounded by the six incident terms. The estimates (601)–(603), (608) and (622) use the conditional decay and cross ratio just proved. For (623) use (720) on a single function, and (624) on the specified end as before. A positive power of its small second norm follows by taking the geometric mean with the contraction bound for each restricted generator in the same conditional measure. This suffices for (625)–(629). In particular none of the generators on restricted **balls** in (604) or (627) needs a conditional gap of its own.
* The adjoint and product rules (605)–(617) concern the original local full field, in which single replacement adjoints commute with distant substitutions. Applying them directly to the sign-integrated field would lose this hypothesis. In the two-coordinate coupling case perform the differentiation on the real line in the prescribed direction. Where a derivative of a small error is needed in (605), (627) or (612), first take inward differences as above and then subtract directions. For the linear error in a given score keep that score fixed while changing the law for this interpolation. Norm-ratio and score estimates used there are unchanged. Schedule pulses are then treated by linearity with their insertion times, with the common product rule for the quadratic derivative. Time reflection and the periodic time primitive in §§208–209 require only the self-adjoint base transfer and the real single-face insertions. For the skew cancellation one can take the two sorts separately when splitting into single pulses. The diagonal in (640) and the positive square in (643) both remain. Finally apply §210 with the enlarged finite list of orientations. This gives (721) and the stated profile result.

The differentiability-point conclusions (667)–(668) on the rotation axis extend up to the interior of this new interval by the same substitutions in §§219–222. They use the compressed operator bounds there, not an inference about second derivatives solely from semiconcavity. I do not claim an independent proof review of those previous lemmas. The next relative first-order calculation is given directly because its insertions are **not** confined to single steps of the transfer.


## 243. A local insertion across several time steps

**PROVED on paper · Difference of the actual field laws.** In the same compact mixed or rotation region as §242, let B be **any** measurable reading of absolute value at most one in a spatial ball of radius \(R\le r\) in k consecutive time steps, \(1\le k\le r/4\), including their end sections. The support is identified in the two rings. Then
\[
 \boxed{\qquad
 |\mathbb E_r B-\mathbb E_{2r}B|
               \le C(1+R+k)^C C_1^k\,p_r/V .\qquad}              \tag{722}
\]
The constants are uniform in all spatial periods at least four. In particular the total variation on a fixed patch is controlled by the exchange price **per spatial site**, with a constant depending on the patch. This applies to changes of the sign-summed density for which differentiating one transfer step does not give the right operator. A large temporal diameter is expensive in (722). No positivity of the insertion is needed.

*Proof, the two neighboring cut positions.* Fix the spatial section temporarily. Write P for the vacuum Markov kernel in §198 and \(\pi\) for its stationary law. With the conditional time bonds included, this defines the infinite-time vacuum field, by the ordinary factorization of the symmetric layer kernel. All statements under this law below can equivalently be obtained by sending the outer period N to infinity with the section fixed. Put \(B_j\) equal to the **sum over spatial translates** of B starting at time j, and \(B_j^\circ=B_j-\mathbb E_\infty B_j\). For any real unit eigenfunction f of P with eigenvalue \(\xi\ge d_0>0\), define
\[
    C_n=\sum_{j\in\mathbb Z}
        \mathbb E_\infty[B_j^\circ f(X_0) f(X_n)],\qquad n\ge k .
\]
The constant eigenfunction is allowed here. Use the same definition at \(n=0\). At fixed section f is bounded by the continuous positive transfer kernel. Each sum converges by (720) at fixed n, and equals the limit of the torus covariance with the sum of all the \(B_j\)'s. For this statement truncate at a fixed distance on both sides of the two marks, use (612) for the finite list of remaining moments, and use (720) for a summable tail, with constants allowed to depend on the section and f. We will prove separately that
\[
            |C_n-\xi^n C_0|\le C_{d_0}(1+R+k)^C,                 \tag{723}
\]
independently of section volume and n.

Here the cancellation leading to (722) can already be seen. Replacing n by \(n+1\), every term \(j<0\) acquires just a factor \(\xi\), by integrating the last step, since \(j+k\le n\). Match \(j>n-k\) with \(j+1\) on the larger interval. This gives the same factor by integrating the first step. The \(n-k+1\) inner terms are all
\(\xi^{n-k}\mathbb E_\infty[B_0^\circ f(X_0)f(X_k)]\)
by the two eigenfunction equations. There is exactly one extra inner term on the larger interval. In particular
\[
          C_{k+1}-\xi C_k
              =\xi\,\mathbb E_\infty[B_0^\circ f(X_0)f(X_k)].      \tag{724}
\]
This keeps the terms crossing either edge of the observed word until they cancel. With the two outside pieces estimated separately the bound on the right could contain a large one-section term.

*Proof of (723), local differences.* I give the first-derivative argument, including the volume issue. All polynomial factors below have fixed exponents, independent of the section. Write \(\delta_i\) for Haar replacement minus identity on link i. Bounded one-link conditional densities with bounded reciprocals hold by the bounded local action, also after integrating out the rest. The inequalities needed for unit f as above are
\[
 \sum_i \mathbb E_\pi\int|\delta_i f|^2\le C_{d_0},\qquad
 \sum_i\mathbb E_\pi\int H_i(X,z)|\delta_i f|^2
              \le C_{d_0}(1+L)^C e^{-c' j}.                     \tag{725}
\]
In the second, \(L\ge j\ge1\), \(0\le H_i\le1\) depends on X within radius \(C L\) of i and on its replacement parameter z, and \(\mathbb E_\pi\int H_i\le C(1+L)^C e^{-c j}\) uniformly. Haar integrals in the display are over z.

For the first bound, pin X on an N-ring. Its replacement at i changes the conditional density of all other bonds by a mean-one factor \(W_i\) of bounded size, supported near i in the original variables. Thus \(\delta_i \mathbb E[f(Y)\mid X]\) at the next section Y is the conditional pairing of \(W_i-1\) with \(f(Y)\). The conditional Gram matrix of these readings has bounded absolute row sums by (720), also with z integrated. Its adjoint estimate bounds the sum of squared pairings by \(C\mathbb E[f(Y)^2\mid X]\). Integrate and pass to infinite time, then use \(Pf=\xi f\). The gauge change of §194 is independent of X; the fixed-density ratio and its normalizer may depend on X, which is only a parameter in this covariance estimate.

For the second use a section \(Y_l\) at \(l=\lceil K\log(2+L)\rceil+3\) with K sufficiently large. The same change of density, now using (720) with \(Z=f(Y_l)\), gives pointwise in the replacement parameter
\[
 |\delta_i P^l f(X)|^2\le C\sum_a e^{-c d_{\rm sp}(i,a)}
               \mathbb E[\int|\delta_a f(Y_l)|^2\mid X].
\]
First do this on the conditional ring and then send N to infinity. A conditional variance is at most the Haar replacement cost. The distant section does not involve the removed bonds in the endpoint gauge. As in (622),
\[
 \sup_y \mathbb E[\int H_i(X,z)\,dz\mid Y_l=y]
                        \le C(1+L)^C e^{-c'j}.
\]
For detail, the log density of X given y changes by at most \(C e^{-c l}\) per changed y link, by the mixed endpoint bound following (720), summing its spatial exponential over all X links. This uses the oscillation in X of the log derivative and hence also handles the normalizer. Changing y within radius \((C+2)L\) of i thus costs a bounded multiplicative factor for K large. For more distant changes differentiate the expectation itself, using the covariance with the pinned local score and (720). Integration of the spatial exponential outside that radius costs \(C(1+L)^C e^{-cL}\). Average the comparison in the other y. Multiplying the pointwise difference inequality by the weight, conditioning on \(Y_l\), and using \(\xi^{-2l}\le C_{d_0}(1+L)^{C_{d_0}}\) and the first part of (725) proves the second. This is the first-difference part of §203 with a separately variable patch radius.

*Proof of (723), cancellation of the conditional means.* Put \(U=\sum_{j\bmod N}B_j\), \(H=\sum Q_i\) on the N-torus. With conditional density \(\pi_i\) at i set
\[
  h=\int_0^\infty e^{-tH}(U-\mathbb E U)\,dt,\qquad
  v_i(\omega,z)=\tfrac12\pi_i(z\mid\omega_{\ne i})\delta_i h(\omega).
\]
This converges in second norm by (718) or (709) at each finite size. Pair \(Hh\) against a product of two bounded functions. The conditional two-draw exchange identity at (605) gives exactly the sum of the two terms with \(\sum_i\int v_i\delta_i\) applied to one argument at a time. With \(F=f(X),G=f(Y_n)\), only links in their two sections occur. Write \(\bar v_i(X,z)=\mathbb E[v_i\mid X]\) at the first section, and use the same translated rule at the second. For these conditional-mean terms use \(\mathbb E[G\mid X]\to \xi^n f(X)\) and conversely, uniformly at fixed volume by the kernel ratio proof of (612). With those replacements the sum of the two terms is
\[
           \xi^n\operatorname{Cov}_N(U,f(X)^2).
\]
This term can be large. Remove it by using the centered quantity
\[
       \widehat C_n=C_n-\xi^n C_0,\qquad
       C_0=\sum_j\mathbb E_\infty[B_j^\circ f(X_0)^2].            \tag{726}
\]
The conditional-mean contribution **after subtraction in (726)** tends to zero. No bound for \(C_0\) uniform in V is needed. The left side of (724) is unchanged. Uniform boundedness in N of the norms of the finitely many coefficients at fixed section, needed for these replacements, follows from the next estimates.

For the residual \(c_i=v_i-\bar v_i\) one has
\[
       \limsup_{N\to\infty}
       \left\|\sum_{i\in X}\int c_i\,\delta_i f\,dz\right\|_2
                     \le C_{d_0}(1+R+k)^C .                     \tag{727}
\]
Here is the summation in detail. Split the heat integral for each translate of B into unit times and spatial enlargements as in (720), now before applying \(\delta_i\). Constants in the integral disappear under \(\delta_i\). For interval m and additional enlargement l use \(j=1+m+l,\ L=R+k+j\). The corresponding \(v_{i,j}\) has sup bound \(C(1+L)^C\), support of radius \(C L\) and second norm at most \(C(1+L)^C e^{-c j}\), with z integrated. For the last bound on the first approximant use the decay on centered B under the full evolution and the restriction error. For the later differences use the sup tail. Haar replacement is bounded in integrated second norm. At most \(C(1+L)^C\) sources contribute at i because the translate centers must lie within the support enlargement. The estimate is uniform even if a ball fills a periodic direction.

Divide by the polynomial size. In the conditional variance of the sum at one j, the covariance between two centered coefficients is bounded by their conditional second norms multiplied together and also by \(C\exp[-c(d-C'L)_+]\) using (720) at fixed X. Use the geometric mean of the bounds and the row sum of the exponential. This bounds the squared norm by a polynomial times
\[
        \sum_i\mathbb E_N\int \eta_i(X,z)|\delta_i f|^2 dz,\qquad
        \eta_i=(\mathbb E[|v_{i,j}|^2\mid X])^{1/2}
\]
in the normalized units. These weights have small integrated mean. Replacing the distant X links by fixed values in the conditional integral of the square changes it by at most \(C(1+L)^C e^{-cL}\) by the pinned spatial covariance argument in (725). Add this error before taking the square root to obtain local upper bounds, of the same small mean up to a polynomial and a reduced exponent. Apply (725), comparing N-ring and vacuum marginals by (612). For all sufficiently large N at fixed section the two densities are within a factor two globally, uniformly for **all** these weights. Thus the resulting series of norms is bounded by \(\sum_{j\ge1} C_{d_0}(1+R+k+j)^C e^{-c'j}\). This proves (727). The same proof at \(Y_n\) and Schwarz give (723) in its centered form (726), as required in (724).

## 244. Returning from a low state to the full periodic law

**PROVED · Completion of (722).** First let \(V\le r^5\), with r large. In the trace sum use the eigenvalues \(\xi_i\) of P, including \(\xi_0=1\), and orthonormal eigenfunctions \(f_i\). The exact formula is
\[
   \mathbb E_r B_0-\mathbb E_\infty B_0
       =\frac{\sum_{i>0}\xi_i^{r-k}
            \mathbb E_\infty[B_0^\circ f_i(X_0) f_i(X_k)]}
                         {1+S_r},\qquad S_r=\sum_{i>0}\xi_i^r .    \tag{728}
\]
This follows by closing the k-step insertion with the spectral resolution of the remaining steps. One may first take a finite spectral sum and then use the trace norm convergence, since the insertion kernel is bounded in absolute value by \(2V P^k\) in the vacuum representation. In (728) \(B_0\) still denotes the spatial sum. For \(\xi_i\ge d_0\) use (724), (726)–(727). Their cost is at most \(C_{d_0}(1+R+k)^C d_0^{-k-1} S_r\). For smaller eigenvalues the absolute bound \(2V\) for the matrix element costs at most \(2V d_0^{r/4} S_{\lfloor r/2\rfloor}\). By (711) or (719) the latter S is bounded, and \(S_r\le C p_r\) since the full price is exponentially small here. Choose \(d_0\) so small that \(d_0^{1/4}<d_*\) for the lower population \(p_r\ge c V d_*^r\) of (689). This absorbs the tail. Repeat at \(2r\), where \(p_{2r}\le2p_r\) by the power sums. Subtract and divide by V by translation invariance. This proves the result for polynomial sections without losing a power of r.

For other widths clip each spatial length greater than \(M=\lceil K r\rceil\) to M with K sufficiently large and fixed. The ratio of the two prices per unit volume is bounded above and below by constants. Indeed by permutation of axes their absolute difference is at most \(Cr e^{-c M}\) by summing the period-doubling errors in (711) or (719) to the common one-coordinate pressure limit as in §206. Compare with \(c V d_*^r\) after dividing by volume. Center the patch inside each changed direction and turn off the crossing faces around a common rectangle having buffer at least \(M/4\) there. The local expectation changes by at most \(C(1+r)^C e^{-c'M}\) in either box, by integrating covariance with the weakening faces using (720). The sum over the far planes costs only the exponential tail with polynomial ball counts. At zero those faces leave identical inside laws. Choose K so the error is absorbed by the lower price per unit volume. The clipped section has \(V\le r^5\) eventually. At bounded r use the same lower population and the bound two. This proves (722) on all spatial rectangles.


## 245. A relative fourth- and sixth-order cancellation on the actual mixed trajectory

**PROVED on paper.** On (713) take homogeneous \(b,u\ge0\), and \(b_*:=b+2\log\cosh u\ge b_0>0\). Write \(G=-\log p_r\). For every spatial width and all \(r\ge4\),
\[
 \boxed{\begin{aligned}
 |\partial_u G-2\tanh(u)\,\partial_b G|&\le C_{b_0}\, r u^3,\\
 \left|\log\frac{p_r(b,u)}{p_r(b_*,0)}\right|
       +\left|\log\frac{w_r(b,u)}{w_r(b_*,0)}\right|
                                  &\le C_{b_0}\,r u^4 .
 \end{aligned}}                                                     \tag{729}
\]
The first estimate holds also for F. Thus the single-contact formula at zero in (693) extends to a finite comparison **relative to the entire ordinary population**, even when that population is exponentially small. On cubes this gives
\[
        |m_{\rm mix}(b,u)-m_{\rm rot}(b_*)|\le C_{b_0}u^4 .       \tag{730}
\]
In particular at every interior differentiability point b of the rotation mass,
\(m_{\rm mix}(b,u)=m_{\rm rot}(b)+m_{\rm rot}'(b)u^2+o_b(u^2)\).
A crossing of two excited levels would obstruct inferring such a conclusion just from a finite-volume second derivative at zero.

Here is the local formula including the next terms. In \(\mathcal D H=2\mathbb E_r H_r-\mathbb E_{2r}H_{2r}\) take the **current** law at \((b,u)\). Use \(y_p=x_p^2\) and \(X_c=\prod_{p\subset\partial c}x_p\) on an elementary cube. Both are invariant under independent changes of link lifts. Then, with all derivatives on the two actual coupling coordinates,
\[
 \begin{split}
 (\partial_u-2\tanh u\,\partial_b)p_r
   ={}&\frac{u^3}3\,\mathcal D\sum_p(y_p-y_p^2)\\
      &+u^5\,\mathcal D\left[
           \frac{2}{15}\sum_p(y_p^3-y_p)+6\sum_c X_c\right]
                      + O_{b_0}(r u^7 p_r).                     \tag{731}
 \end{split}
\]
Each of the two displayed signed coefficients is \(O_{b_0}(r p_r)\). The error is also relative. The formula is a statement about the tangent at the current field, not a Taylor series claiming that the two coefficients can be frozen at \(u=0\) in a whole moving window.

*Proof.* First consider \(0<u\le u_1(b_0)\), sufficiently small and fixed independently of volume. In (679) differentiate the sign-summed density at fixed \(b_*\). The single-face log derivative up to a constant is
\[
             x_p^0\tanh(u x_p^0)-y_p\tanh u
      =u^3(y_p-y_p^2)/3+2u^5(y_p^3-y_p)/15+O(u^7)
\]
by the Taylor expansion of the smooth real function on \([-.1,.1]\). The omitted constant is \(\tanh u/4\), which cancels in \(\mathcal D\). A one-face error of size \(O(u^7)\) is a corresponding bounded function of one face, so (722) sums it at cost \(C r u^7 p_r\). Likewise the length-six log lists are exactly the elementary cubes by §224. Their derivatives are \(6u^5 X_c+O(u^7)\), still functions of the same cube, to which (722) applies with \(k=1\). There are no other lists of length below ten on unpinned rings.

Here is a check of the long-list issue. At a root face use absolute majorants for the log lists at .1 as in (682). A length n list with absolute majorant \(v_\Gamma\) has derivative of sup norm at most
\[
              (n/u)(10u)^n v_\Gamma ,
\]
including repeated faces. The product and its derivative are functions of the rotations on that support. Anchor each list by sharing it equally over its distinct supporting faces. For \(n<r/8\) each such list through a root corresponds, with its coefficient and multiplicities, to the identical list in the double through either translated root. Indeed every face of a connected list is within n adjacency steps of the root. Time coordinates can be lifted in this neighborhood without identifying distinct layers or changing any incidence, and connectivity, closure and incompatibility use only these incidences. The spatial periods are unchanged, even if a support wraps in space. The time span is at most \(2n+2\), and in fact at most \(n+1\) by a spanning tree of the connected support. Thus (722) applies with spatial radius at most \(n+2\) and \(k\le r/4\). Charge the exponential and polynomial costs to \(C_2^n\). Summing over the \(6rV\) roots gives an upper bound
\(C r p_r\sum_{n\ge10}n(10C_2u)^n/u\), at most \(C r p_r u^9\) for sufficiently small \(u_1\).

For \(n\ge r/8,\ n\ge10\), do not match the lists. Bound each ring separately only for this tail. The sum per root costs at most \(C u^7 d_*^r\), since \(n-8\ge n/5,\ n\ge r/8\), and we may require \((10u_1)^{1/40}<d_*/2\). For example after extracting \(10^8u^7\) the remaining power is bounded by \(d_*^r 2^{-n/5}\) by decreasing \(u_1\) once more. This is affordable by (689). These estimates prove (731) in the small interval and give the claimed coefficient bounds throughout (713) by (722). For \(u\ge u_1\) use (721) for the first variation, increasing the constant by a fixed factor depending on \(u_1(b_0)\). The endpoint zero follows directly from (693). This proves (731) and the first bound in (729). The constants for the extension away from zero can be large.

Integrate the first bound along \((b_*-2\log\cosh t,t)\), \(0\le t\le u\), staying in (713) and away from the origin. The ratio for w follows because \(d\log(1-e^{-p})/d\log p=p/(e^p-1)\le1\). Divide by r on the proposed cubes and use (579) to obtain (730). If \(b+u^2\le33/16\) one can equally use \(b+u^2\) instead of \(b_*\) in those two value comparisons by (721) and the fourth-order size of the difference. In contrast (695) has an absolute exponential remainder with rate possibly much smaller than the mass.

## 246. The exchange when the added coupling changes with the length

**PROVED on paper.** Write \(m=m_{\rm rot}\), let b be any interior differentiability point, and use spatial cubes of side \(2r\). For fixed real z and \(t\ge0\),
\[
 \boxed{\qquad
   \frac{w_r(b+z/r,t/\sqrt r)}{w_r(b,0)}
       \longrightarrow e^{-(z+t^2)m'(b)} .\qquad}                 \tag{732}
\]
The same holds for p. Convergence is uniform on compact sets with first derivatives in z and t, using the inward derivative at zero. The sign is fixed by the rate of the rotation mass. At b with negative slope a small fundamental addition increases the deficit. At matched \(b_*\) the ratio is within \(\exp(\pm C r u^4)\) even if \(u\sqrt r\) is unbounded.

*Proof.* For any shrinking sequence \(u\to0\), the functions \(G_r(\cdot,u)/r\) converge locally uniformly to m by (729), (579) and continuity. They have a common upper second derivative bound by (721) applied in b to \(G=-\log p\). At points approaching b, their first derivatives therefore tend to \(m'(b)\). Indeed bound a derivative below by the secant to the right minus half the curvature bound times the step, and above by the left secant plus the same error. First fix the step and take the sequence limit, then send the step to zero. This reasoning also proves the uniformity on the indicated compact rescaling by sequential contradiction. Now \(b+z/r+2\log\cosh(t/\sqrt r)=b+(z+t^2)/r+O(r^{-2})\). Use (729) and integrate the b derivative to obtain the log of the p ratio. For the t derivative of G use \(\partial_u G/\sqrt r=2\tanh(t/\sqrt r)\partial_b G/\sqrt r+O(r^{-1})\). For w use (633) and (719) uniformly at this aspect.

**PROVED · Same calculation at a nonzero occupation.** Keep b fixed and choose the integer spatial width \(M_r\) of §222 for \(0<w_*<1\), with \(p_*=-\log(1-w_*)\). Then
\[
   p_r(b+z/r,t/\sqrt r)\longrightarrow p_* e^{-(z+t^2)m'(b)},\qquad
   I_{\rm ex}\longrightarrow\exp[-p_* e^{-(z+t^2)m'(b)}].         \tag{733}
\]
Indeed (729) is independent of the widths. At \(u=0\), §222's density comparison gives the same slope convergence for \(G_r/r\) after adding the b-independent constant \(3\log M_r/r\), uniformly on compact b neighborhoods with these same widths. Apply the preceding proof and \(p_r(b,0)\to p_*\). Here the widths are exponential in time. This is a nonempty-band response, with no claim that such a band is traversed at the proposed fixed aspect. The existence of a positive-measure set of negative slopes in the earlier interval follows from §207. No particular order-one b is thereby certified to have negative slope.

**ARGUED · What is growing.** If the spacing is a and \(\rho=ar\), the growth in ordinary affinity at fixed couplings in the proved region is the exponential decrease of \(1-I_{\rm ex}\) at rate \(m/a\) in physical length. The two-coupling shift in (732) is a finite change of the *actual ordinary* trace. These results do not keep \(m/a\) finite under an independent continuum refinement, and (732) is not an asymptotic-freedom law. A photon that survived in this trace with energy bounded by \(C/r\) would force \(p_r\ge\log(1+e^{-C})\) by one mode, contradicting (711) or (719) at this aspect. The exclusion is paid for by the local field estimates, not by the exchange identity.


## 247. Large temporal Wilson coupling with a nonzero spatial Wilson term

**PROVED on paper · A separate estimate with no upper bound on the temporal coupling.** It is possible to keep the actual temporal Wilson interaction, including its signs, all the way to infinity. The price here is anisotropy. Put the exponent on each face equal to
\[
       b\,\operatorname{Tr}(\operatorname{Ad}U_p)/8+
       \begin{cases} u x_p&\text{temporal},\\ s x_p&\text{spatial},\end{cases}
 \quad b,u\ge0,\quad \eta=1-\tanh u,\quad
       0\le s\le c_0\eta/4,\qquad c_0=10^{-7}.                   \tag{734}
\]
All periods are at least four. For time r and volume V assume for now
\[
                  \eta r\ge16\log(100rV).                          \tag{735}
\]
The constant in (734) is deliberately loose. For each electric parity direction i the ordinary probability and corresponding spectral edge obey
\[
       q_i\le C r V e^{-\eta rL_i/8},\qquad
       \lambda_{{\rm odd},i}/\lambda_0\le e^{-\eta L_i/8}.          \tag{736}
\]
The spectral estimate requires no (735), by taking the long-time limit. At \(L_i=2r,\ b+u\ge b_0>0\), for **any** fixed \(\delta>0\) and \(0\le u\le(1/2-\delta)\log r\), the ordinary and zero-electric-flux curvatures and first derivatives satisfy
\[
       \boxed{\qquad
       |\partial^j(F-F_{\rm n})|
           \le C_{b_0,\delta}e^{-c\eta r^2}\quad(0\le j\le2).
                 \qquad}                                          \tag{737}
\]
Here \(\partial^j\) is any mixed partial in the three bare coefficients. In particular the result includes the **pure fundamental** anisotropic theory at \(b=0\), even when u grows logarithmically in r. It does not include the isotropic large fundamental coupling. We have not imposed any upper bound on b.

**PROVED · Sum the spatial link signs first.** Work at a fixed rotation field with arbitrary lifts. As in (679) take out the coshes, including those on spatial faces. For the remaining sum a selected temporal face has factor bounded by \(1-\eta\), a spatial face by s. A twist reverses some signs. Closure still means even incidence at *all* links. For bookkeeping first impose closure at spatial links only, and decompose the selected set by connectivity **through spatial links only**. Each resulting nonempty component \(\gamma\) meets each spatial link evenly. Two components are incompatible just when they use a common spatial link, also for repetitions. Write \(j_\gamma,k_\gamma\) for its counts of spatial and temporal faces. Its unpaired temporal links form whole time circles at a set of spatial vertices, by boundary of boundary. Call this set its charge in this proof. This intermediate charge is separate from electric flux. It vanishes exactly when the component is closed. A component of nonzero charge has \(k_\gamma\ge r\). After imposing the remaining link constraints the sum of all charges must be zero modulo two.

Here are the absolute prices used for counting, with \(j=j_\gamma,k=k_\gamma\),
\[
       z_\gamma=(c_0\eta)^j e^{-3\eta k/4},\qquad
       a_\gamma=j+\eta k/4,\qquad
       z_\gamma e^{a_\gamma}\le(3c_0\eta)^j e^{-\eta k/2}.
\]
They have the following two different incidence bounds at a given spatial link, with its time specified,
\[
 \begin{split}
 \sum_{\gamma\ {\rm using\ a\ spatial\ face\ there}}z_\gamma e^{a_\gamma}
           &\le384 c_0\eta,\\
 \sum_{\gamma\ {\rm using\ the\ link}}z_\gamma e^{a_\gamma}
           &<.01.                                                 \tag{738}
 \end{split}
\]
The distinction is essential as \(\eta\downarrow0\).

*Counting.* Above a spatial edge of the three-dimensional section, draw the selected temporal faces as unit intervals on the time circle. At every time mark all the selected spatial faces incident to that edge. Parity says the interval indicator can change only at a mark. Given the spatial faces there are at most two interval patterns per marked edge. An unmarked edge with a nonempty pattern has the entire circle and is a component on its own. Thus \(j=0\) costs just \(e^{-\eta r/2}\) at the given link.

For \(j>0\), connect spatial faces at the same edge and time, and at consecutive marked times on an edge when the connecting run of intervals is occupied. This graph is connected by the spatial-link definition of a component. For a run between groups of faces use only one representative pair, joining the others within their groups at cost zero in time. A spanning tree then uses runs of total length at most k. For a specified first spatial face, a rooted ordered tree has at most \(4^{j-1}\) shapes by the depth-first parenthesis word. Each step has at most four parent edges, four next spatial faces at the indicated edge and time, two signs of the time displacement and a sum of nonnegative lengths with price
\(\sum_{h\ge0}e^{-\eta h/4}\le5/\eta\).
The last estimate uses \(e^x\ge1+x\). These data and at most \(2^{4j}\) interval choices recover the component. Counting all the codes only overestimates. Consequently with half the time decay still unused the sum through the specified spatial face is at most
\[
          48 c_0\eta\sum_{m\ge0}(30720c_0)^m
                    \le96 c_0\eta .
\]
There are four such faces through a spatial link. For the second bound in (738) go from the given link on an occupied interval to a first mark, allowing zero displacement. Use the reserved half of the time decay for this distance, which is at most k. This costs at most \(10/\eta\) multiplying the first bound. Add the single unmarked circle. This proves (738) under (735).

**PROVED · Overlaps of intervals.** For every component
\[
       \sum_{\gamma'\ {\rm incompatible\ with}\ \gamma}
                 z_{\gamma'} e^{a_{\gamma'}}\le a_\gamma .         \tag{739}
\]
Indeed on each spatial edge the occupied intervals, with their endpoint sites, together with isolated marks form a union of closed discrete arcs. Two such sets intersect only if one has a mark in the other, except for two full unmarked circles. To check this, start at a common time and move back until one arc begins or a mark is encountered. A beginning must be marked. If no stopping time occurs both circles are full and unmarked. Thus the cost is at most
\[
     4j(.01)+(4j+2k)384 c_0\eta+
                         {\bf1}_{j=0}e^{-\eta r/2}\le j+\eta k/4 .
\]
Here the second term uses the first, smaller bound in (738). Bounding every overlap by the second bound there times the length of the parent would fail as u grows.

## 248. The remaining sign sum and the curvature

**PROVED · Twists at fixed rotations.** Use the gas of components of zero charge alone, with partition N. The same notation with an exclusion subscript means some components are disallowed. Log expansions converge absolutely for all these gases throughout the prices z. Indeed the rooted tree proof of §224 gives a majorant obtained by starting at \(z_\gamma\) and iterating
\[
             B_\gamma\longmapsto z_\gamma
                        \exp\Big(\sum_{\gamma'\not\sim\gamma}B_{\gamma'}\Big)
\]
where the sum is over incompatibilities. By (739) it is at most \(z_\gamma e^{a_\gamma}\). Rooting at an occurrence gives this bound for the absolute log terms containing that component. Thus the total absolute log sum is at most \(3rV\) by (738), and excluding all neighbors of a collection \(\mathcal C\) changes the log by at most \(\sum_{\gamma\in\mathcal C} a_\gamma\). These statements hold for complex activities dominated by z. The log at real strengths is real and the gas is positive by exponentiating its series.

Allow complex changes of magnitudes at most \(c_0\eta/4\) in u and s about (734). Since \(|(\tanh z)'|\le2\) for \(|\operatorname{Im}z|\le .1\), the activities, twisted or untwisted, are bounded by
\(z_\gamma e^{-\eta k_\gamma/8}\). For any subset D of electric flips, the proof of (687) shows that a closed set picking up a minus sign contains at least \(rL\) **temporal** faces, where \(L=\min_{i\in D}L_i\) for nonempty D. In particular every allowed subgas of the zero-charge components satisfies
\[
         |\log N^D_{\rm sub}-\log N_{\rm sub}|
                         \le6rV e^{-\eta rL/8}.                  \tag{740}
\]
Use the retained exponential on one changing component of the log term.

Write \(\Xi\) for the full sign sum after the coshes. Precisely,
\[
        \Xi/N=\sum_{\mathcal C}
                \Big(\prod_{\gamma\in\mathcal C} t_\gamma\Big)
                    N_{\mathcal C}/N ,
\]
where \(t_\gamma\) is the actual product of face factors. The collection consists of compatible nonzero-charge components of total charge zero, and \(N_{\mathcal C}\) excludes their neighbors. The empty term is one. This follows by the unique decomposition through spatial links. The sum of absolute bounds on the other terms is at most
\[
       \exp(3rV e^{-\eta r/8})-1 < 1/10
\]
by (735), (738), and the bound on the exclusion log. Thus the log of this ratio is available by the series at one.

Compare the two such ratios with and without D. If the product over the collection changes sign, its union is closed, so its total k is at least \(rL\). One must retain enough decay both for the area and for summing over collections. The actual temporal factor on the indicated disks is at most
\(1-(1-c_0/2)\eta\le e^{-15\eta/16}\).
Relative to \(e^{-3\eta/4}\) in z one can therefore pay **both** \(\eta/8\) on the union and \(\eta/16\) per temporal face for the count. Use this split henceforth. The exponential of the remaining sum is bounded by \(e^{3/100}\). For the change of \(N_{\mathcal C}/N\) itself, apply (740) twice and integrate the exponential along the straight segment of the two exclusion logs, each of real part at most \(\sum a_\gamma\). The same counting then applies with the output price \(12rV e^{-\eta rL/8}\). Taking the logs of the two ratios in the disk of radius \(1/10\) about one and adding (740) proves
\[
       |\log\Xi^D-\log\Xi|\le C rV e^{-\eta rL/8} .               \tag{741}
\]
All estimates were at a fixed rotation field, with no smooth-lift requirement. Cauchy's integral formula costs at most \(C_j\eta^{-j}\) for derivatives of order j in the two fundamental strengths. The b derivatives of (741)'s log difference vanish before integration.

**PROVED · Return to the real field.** Integrate the real ratio as in (687). This proves (736) including its spectral version since (735) eventually holds at any fixed spatial section and finite u. For fixed derivative order j the corresponding probabilities of nontrivial electric characters satisfy
\[
       |\partial^j q_\chi|
        \le C_j(1+rV)^{j+1}\eta^{-j} e^{-\eta r L_{\min}/8}.        \tag{742}
\]
Indeed the ratio at fixed rotations is the exponential of the log difference. Under (735) its difference from one is bounded by a constant times the right side of (741) on the same complex disks, giving all the required derivative bounds. Its normalized expectation can be differentiated in the **original** real link measure with each derivative on the measure costing \(C_j rV\) per order, by the bounded three scores. A nontrivial character cancels the one. This proves (742). It also applies at time \(2r\) when (735) holds at r.

The lower bound (689) for both populations is uniform under (734) when \(b+u\ge b_0>0\). To see this, in (690) the actual axes now have linear coefficients u or s, so the same derivative bounds hold with \(K=1+b+u\). The noise in (691) uses only the temporal coefficients, unchanged from §228. The spatial potential remains a positive split weight invariant under electric flips and the same separated spatial squares give the conditional variances. Thus the rest of the many-mode proof is unchanged. Now \(\eta\ge e^{-2u}\ge r^{-1+2\delta}\) in (737), so (735) eventually holds. As in (692) the zero-flux probability is at least \(1/8\) and the denominators in F and its derivatives cost at most fixed powers of \(C d^{-r}\). Apply (742) to the two periods in the difference of their logarithms, then the chain rule to the two ordinary prices. Polynomial factors and these linear exponentials are absorbed by \(e^{-\eta r^2/4}\) with room left. Bounded r is covered by (689) and bounded scores. This proves (737). The estimate excludes electric flux as an explanation of a large ordinary curvature on this anisotropic path, including at an actual occupied band. It does not bound the remaining neutral curvature there.


## 249. A full ordinary estimate at arbitrarily fine temporal spacing

**PROVED on paper · An alternative to estimating the lift.** For the **pure fundamental Wilson action** at temporal coupling \(u\ge1\), spatial coupling \(s=h/u,\ 0\le h\le10^{-7}\), there is a stronger route. It keeps the neutral states in the estimate. Put
\[
       M=\lceil20u\rceil,\qquad N=\lfloor r/M\rfloor,\qquad
       \tau=r/u .
\]
Time is measured in units \(1/u\) with the spatial lattice unit left fixed. Uniformly in the spatial periods \(L_i\ge4\) and in \(u\), for \(N\ge4\),
\[
 \boxed{\begin{split}
        0\le w_r\le p_r&\le .003\, N V e^{-N},\\
   |\partial_h^j p_r|&\le .003\, j!\,(10^7)^j N V e^{-N},\\
   \lambda_1/\lambda_0&\le e^{-1/M}.
 \end{split}}                                                      \tag{743}
\]
In particular the second line for \(j=2\) bounds
\[
    2\operatorname{Var}_r\Big(u^{-1}\sum_{\rm spatial} x_p\Big)
       -\operatorname{Var}_{2r}\Big(u^{-1}\sum_{\rm spatial} x_p\Big)
\]
in absolute value. Each sum includes every time. No factor u is lost even at coincident times. For \(u\ge768\) there is also a zero-electric-flux excitation of ratio at least \(e^{-768/u}\). Thus
\[
        \log(1+e^{-768\tau})\le p_r,\qquad
           1/21\le -u\log(\lambda_1/\lambda_0)\le768.              \tag{744}
\]
The time rate stays bounded above as well as below in these units. In particular this is a growth estimate under an **unbounded time refinement**, with no adjustment of the spatial lattice spacing. The upper bound does not require (734) or (735). For large u, \(10^{-7}/u\) is much larger than the allowed s in (734).

*One bond in a long step.* Normalize the temporal weight to \(k_u\) of §110, dropping the scalar which cancels in p. For \(j\ge1\) the ratio \(I_{j+1}(u)/I_j(u)\) is the mean y under the density proportional to \(e^{ux}(1-x^2)^{j-1/2}\) on \([-1,1]\). This follows by expanding the exponential, integrating the even powers by the beta integral and differentiating the logarithm. Integration of the derivative with one more factor of \(1-x^2\) gives
\((2j+1)y=u\mathbb E(1-x^2)\le u(1-y^2)\).
Thus \(0< y\le e^{-\operatorname{arsinh}(3/(2u))}\le e^{-1/u}\) by concavity of the inverse hyperbolic sine on the positive axis and \(\sinh 1<3/2\). The coefficient \(r_n(u)\) of §110 is at most \(e^{-n/u}\). The normalized convolution kernel on a time block of length \(m\ge M\) therefore satisfies
\[
      |k_u^{*m}-1|\le\sum_{n\ge1}(n+1)^2 e^{-20n}
                  \le 4 e^{-20}/(1-4 e^{-20})<10^{-5}.           \tag{745}
\]

*Keep the bridges.* Partition r into N lengths in \([M,2M]\) and repeat the partition on the double. In each block gauge all the time links to identity except those crossing its last step. The latter holonomies \(g_v\) have product Haar measure before the plaquette factors. This is just successive translation in the Haar variables and simultaneous gauge transformation of the spatial links on each internal slice. The transformation fixes both end slices. With x and y the two end sections, the temporal factors for a spatial link e from v to w give a random walk from \(x_e\) to \(g_v y_e g_w^{-1}\), with transition \(k_u\). Include the initial but exclude the last slice in the spatial action of the block. This leaves every spatial square in exactly one block, without changing its trace by the gauge.

Integrate the walk using its endpoint density and its normalized conditional bridge. Thus the reference variables are independent Haar section links at every cut, independent Haar g's in each block, and independent random numbers drawing one conditional bridge for each block and spatial link. Such draws can for example use successive inverse distribution functions in bounded angle coordinates, since the kernels are continuous strictly positive. The independent random numbers enter only the indicated bridge. For every block there are exactly \(6V\) factors of the form \(1+f\),
* \(3V\) endpoint densities with f bounded in (745),
* \(3V\) spatial square factors \(\exp(u^{-1}\sum_{t\ {\rm in\ block}}h_{t,p} x_{t,p})\).

The latter have \(|f|\le10^{-5}\) whenever every complex \(|h_{t,p}|\le2\cdot10^{-7}\), since \(m/u\le42\) and \(e^x\le1/(1-x)\) for \(0\le x<1\). A spatial square factor uses at most eight end links, four g's and four bridge draws. An end link occurs in at most ten factors from the two incident blocks, a g in at most \(6(1+4)=30\) and a draw in at most four. Therefore the graph of overlapping variable sets has at most 512 neighbors per factor, counting itself. Overlap can move by at most one block. This representation retains all electric and gauge constraints in the ordinary integral.

*Log expansion and exact cancellation.* Expand the product of \(1+f\)'s. The polymers are nonempty connected subsets of factors in this graph, of activity the expectation of the product, with incompatibility by equality or adjacency of any constituent factors. Disjoint variable sets are independent. A polymer of size n has absolute activity at most \(10^{-5n}\), and the number through a specified factor is at most \((4\cdot512)^{n-1}\) by rooted ordered spanning trees with choices of children. Inflate activities by \(e^n\). The rooted log argument of §248 with allowance n per polymer works because
\[
    \sum_{n\ge1}(4\cdot512)^{n-1}(9\cdot10^{-5})^n
        <1/8000,\qquad 512/8000<1 .
\]
The second factor of \(e^n\) in the bound pays the allowance. Consequently the absolute log series through a factor, weighted by \(e^{\text{total size}}\) including repetitions, costs at most \(1/8000\).

Any connected log term of total size less than N omits a block. Its block indices lie in an arc of at most \(N-1\) consecutive blocks, including both end sections of that arc as variables. The two end sections are distinct. Such a term on the short ring has exactly two lifts to the long one with identical incompatibilities, coefficients and integrated values. Conversely a connected term of this size on the long ring projects without any new identifications or adjacencies, since the block span is at most \(N-2\). One can count ordered lists with a prescribed first factor in the first polymer to see the multiplicity even for repeated polymers. The cancellation in \(2\log Z_r-\log Z_{2r}\) therefore leaves cost at most \(4(6VN)e^{-N}/8000\). This proves the complex value bound for p, using the analytic log supplied by the series. Cauchy's formula on the disk of radius \(10^{-7}\) about h gives the derivative bound, also for arbitrary spatial score profiles of amplitude at most one repeated on the second ring. Two unrelated profiles follow by polarization. In particular it is the connected difference itself that has the time decay. At real positive couplings apply the one-mode estimate as in §226 at fixed spatial section and send r to infinity. This proves (743).

*Lower rate in the actual vacuum.* Take the infinite-time limit at a fixed section, or work first on arbitrarily long periodic rings. Gauge a window of length \(2M+1\) as above. Condition on its end data, holonomies and all other link walks. On any specified spatial link the conditional walk is the normalized free bridge tilted by at most four spatial plaquettes per step. Its likelihood relative to the bridge is at most \(\exp(8(2M+1)10^{-7}/u)<3/2\) and at least the reciprocal. The central pair of that free bridge, with M steps on each outside interval, has density relative to Haar times the one-step transition between
\((1-10^{-5})^2/(1+10^{-5})\) and \((1+10^{-5})^2/(1-10^{-5})\) by (745). Together the two comparisons give bounds \(1/2,2\).

For the reading X of one fundamental spatial square at the first central time this gives variance at least \(1/8\), by conditioning on one of its links and the Haar variance \(1/4\). For any of the four link increments the expected squared chord distance on unit quaternions is at most \(4(1-r_1(u))\le6/u\). Indeed under the free transition \(1-x\) has a gamma density of shape \(3/2\), rate u, tilted by the decreasing weight \(\sqrt{(2-(1-x))_+}\), so its mean is at most \(3/(2u)\) by the covariance sign for opposite monotonicities. Telescoping the square product by isometries gives \(\mathbb E(X_1-X_0)^2\le96/u\). These two estimates persist in the vacuum law by the simple Perron limit. Thus \(X-\mathbb E X\) in that representation has Rayleigh quotient at least \(1-384/u\ge e^{-768/u}\) for \(u\ge768\). The plaquette is invariant under every electric flip. This proves (744).


## 250. The continuous-time theory to which this applies

**PROVED · Spatial regulator retained.** On the gauge-invariant Haar Hilbert space of a finite spatial section let
\[
 H(h)=H_0-hW,\quad H_0=\frac12\sum_e n_e(n_e+2),
      \qquad W(X)=\sum_{\rm spatial\ squares\ on\ one\ slice}x_p .
\]
Here \(H_0\) is diagonal on the representation labels of §110, with \(n_e\) twice the spin. This is a spatial lattice Hamiltonian. Use its heat traces in the ordinary experiment at time \(\tau\). For every \(0\le h\le10^{-7}\), every section with sides at least four and \(\tau\ge84\),
\[
 \begin{split}
  &\log(1+e^{-768\tau})\le p_H(\tau)
                  \le .003\,e\,(\tau/20)V e^{-\tau/20},\\
  &|\partial_h^j p_H|\le .003\,e\,(\tau/20)V e^{-\tau/20}
                                          j!(10^7)^j,\\
  &1/20\le E_1(H)-E_0(H)\le768 .                                \tag{746}
 \end{split}
\]
The upper bound on the gap holds also for the first excitation in zero electric flux. On \(L_i=2\lceil\tau\rceil\) the exchange tends to one exponentially with time, uniformly through this interval. The constants are intentionally far from sharp.

*Convergence proof.* Fix the section and let \(u\to\infty,\ r/u\to\tau>0\). On the invariant subspace the pure temporal convolution \(Q_u\) has label eigenvalues \(\prod_e r_{n_e}(u)\). For each fixed j the tilt used in §249 gives
\[
          u(1-I_{j+1}/I_j)\longrightarrow j+1/2
\]
with both functions evaluated at u. Indeed \(u(1-x)\) has the gamma weight of shape \(j+1/2\) times \((2-(u(1-x))/u)_+^{j-1/2}\), and dominated convergence applies to its first two integrals. Multiply the j ratios from 1 to n. Then \(Q_u^l\to e^{-tH_0}\) in trace norm when \(l/u\to t>0\), by (745)'s coefficient estimate and multiplicity at most \(\prod_e(n_e+1)^2\). The same assertion holds on the subspace invariant under the three flips.

The normalized trace is \(\operatorname{Tr}(Q_u e^{hW/u})^r\), meaning the trace of the entire power. Expand the second operator as \(1+D_u/u\), with \(D_u=u(e^{hW/u}-1)\to hW\) in norm uniformly on bounded complex h sets. At order k there are \(\binom rk\) terms of ordered insertion times. One of the at most \(k+1\) intervening runs of \(Q_u\) has length at least \(r/(k+1)\). Its trace norm is bounded by
\[
      \left(\sum_{n\ge0}(n+1)^2e^{-n\tau/(2(k+1))}\right)^{3V}
                      \le C_{\tau,V}(k+1)^{9V}
\]
for all sufficiently large u. The other runs have norm one or less. Thus after \(u^{-k}\) the sums are dominated by a fixed polynomial in k times \(C^k/k!\) at this section. For fixed k the sums converge to the ordered-time integrals of the free heat operators interspersed with \(hW\). To see this use step functions on the ordered simplex, with each time interval of length \(1/u\), ignoring coincidence cells of vanishing volume. At interior ordered times every limiting arc has positive length, hence the trace integrands converge. The same norm bound supplies domination. The limiting series gives \(\operatorname{Tr}e^{-\tau H(h)}\), by iterating the integral equation for the heat operator with bounded perturbation \(hW\). Indeed differentiating \(e^{-(\tau-t)H_0} e^{-tH(h)}\) on the domain of \(H_0\) gives the first integral equation, its norm remainder tends to zero by the factorial bound, and the integrated series above converges in trace norm. This proves convergence also of all h derivatives by local uniform complex convergence. For real h take log derivatives at the positive limiting traces. The same proof applies after zero-flux projection. No interchange with an infinite spatial volume is needed.

Choose for example \(r=\lceil\tau u\rceil\). Then \(N\le \tau/20+o(1)\) and \(N\ge\tau/20-1-o(1)\), and eventually \(N\ge4\) for \(\tau\ge84\). This proves the claimed value and derivative estimates with exponent \(1/20\). For the projected price the same upper bound follows before the limit from \(p_{\rm n}\le2\log(1+S_r)\le2p_r\), with a harmless factor two, and the mode in (744) supplies its lower bound. At fixed section the heat trace is finite and the Hamiltonian has compact resolvent by its diagonal free part and bounded potential. As \(\tau\to\infty\) the price tends to the log of ground multiplicity, hence the ground state is simple. For a simple ground state, the limit of \(-\tau^{-1}\log p_H\) is the first energy difference, by bounding p between \(\log(1+S)\) and twice that quantity, with S the sum of relative excited weights. Apply the bounds just obtained. The unique full ground state is invariant under all flips, also seen by convergence of the top spectral value in each invariant space or by the following direct argument. The projected trace is at least \(1/8\) of the ordinary trace at every finite u by averaging the positive flip integrals. Pass to the time-continuous trace and then let time grow. The ground energy must agree. This proves (746).

**PROVED · Normalization check.** At \(h=0\) the exact first energy difference on these sections is 6. A nonempty gauge-invariant label graph cannot have a vertex of degree one because averaging a single nonconstant irreducible representation gives zero. It contains a cycle, which has at least four edges. Each occupied edge contributes at least \(3/2\). A fundamental plaquette has four such labels and zero electric flux. This also explains why an upper time rate with no finite upper control on the gap would be insufficient for this normalization.

**FAILED · Remaining direction of refinement.** The time limit has kept the spatial coupling h extremely small and the spatial mesh fixed. In particular (746) cannot be used to send that mesh to zero at an independently prescribed physical mass. In (745) the long step costs time of order u in lattice units. Its integrated spatial interaction then costs order \(us\) per square. On the isotropic weak-coupling line this diverges. The first smallness failure in this proof is the absolute value of the spatial square factor after keeping a bridge, even before the connected log summation. The estimates on the two broad ends of the coupling range do not meet.


## 251. Checks, failed attempts and continuation

**PROVED · Finite arithmetic by rational computation, no kernel claim.** The finite inequalities for the pure action use [character prices](work/caps12.py), [moments](work/mom12.py), [square](work/square12.py) and [paths](work/path12.py), with [prices](work/caps12.log), [2,592 matrices and 11,016 pivots](work/mom12.log), [330 four-side matrices](work/square12.log) and [chain results](work/path12.log). The time estimate using \(J=1.22\) was calculated separately in [strip12.log](work/strip12.log). The arithmetic in [check12.py](work/check12.py) uses spherical powers, a different harmonic basis and elimination order, and a compression on identical types for the final matrices. Its [output](work/check12.log) agrees. It uses the same chosen convex witnesses from the first calculation and checks their barycentric conditions. This is a different arithmetic path for the main numerical certificates, not an independent analytic proof review. For the sign and time estimates see [mix12.log](work/mix12.log), [mixedtime12.log](work/mixedtime12.log), [blocks12.py](work/blocks12.py) and [blocks12.log](work/blocks12.log).

**FAILED / skipped.** The initial [grid search](work/grid12.log) stopped on a tuple unpacking error. The corrected run is [grid12b.log](work/grid12b.log). At \(b=2.1\) the [unweighted guide](work/dual12.log) spent about .191 on the aligned case, and a [weighted attempt](work/weight12.log) still spent about .174 against \(1/6\). Those are floating guides only. They do not rule out the actual estimate. Lean is unavailable. [Prices12](work/Prices12.lean), [Harmonic12](work/Harmonic12.lean) generated by [witness12.py](work/witness12.py), [Square12](work/Square12.lean), [Paths12](work/Paths12.lean) and [Blocks12](work/Blocks12.lean) are **unrun** finite targets using kernel reduction. Their elaboration, resource requirements and proofs are unverified. They make no formal claim about the analytic arguments. The arithmetic logs are for individual estimates. No project test suite or separate review of the earlier record was run.

**GUESS · Next field estimate.** In the time-continuous proof one need not pay the sup norm of \(W\) on every bridge. At \(h=0\) the exact cost of an intermediate nonconstant gauge-invariant graph over time t is at most \(e^{-6t}\) by §250. An individual insertion changes just the four edge labels of one square by one unit up or down. In the ordered integrals of §250 split off a Haar constant separately on each inactive edge. Price a returning connected set of insertions by the lengths of the intervals of *nonzero* labels, keeping the double-cover cancellation until the last step. The first new obligation is a summable bound per rooted square on the returning graphs after vacuum excursions are factored out, with a rate comparable to 6 at small h. A bound on a free graph alone does not pay for the number of possible returns or for overlaps in time. This is a route to increase the allowed **spatial** coefficient and estimate the surviving signed response, which is the serious limitation in (743). The spatial continuum and the nonempty fixed-aspect band in Guess A are still open.

