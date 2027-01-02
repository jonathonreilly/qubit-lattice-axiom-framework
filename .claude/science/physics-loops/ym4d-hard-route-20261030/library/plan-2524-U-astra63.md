# Row 2530 • Two constant gauge legs on a labelled product

**Expert prompt • Carlo Becchi, my choice of expert. I wrote this prompt.**

> Derive the Ward identity for the full labelled product in a constant flat background. Track every contact term and both cutoff boundaries. A one-insertion argument misses collisions, and a basis count cannot rule out a gauge-breaking remainder. Test the first possible obstruction on a noninvariant control, then prove cancellation for the specified kernels or exhibit the first surviving tensor.

**ARGUED • Choice of question.** Keep U. For the long goal I would require a nontrivial continuum theory of gauge-invariant observables, reconstruction with positive metric and a strictly positive gap above the vacuum on the physical space, with the Yang–Mills short-distance identification. I see no defect requiring a change of the existence and gap question. The narrower question here tests a necessary identification in one proposed route. A zero in a gauge-fixed coefficient would supply no positivity or gap estimate. No owner resource is needed to attempt this test.

**Predeclared falsifier.** Try a constant connection in one colour direction first, with the same polarization on both legs. Compare the whole differentiated product with the gauge-transported product, keeping endpoint terms. A nonzero limit on admissible data in the fixed scheme after all required subtractions would refute the proposed zero. A nonzero diagram, an unmatched finite-cutoff boundary, or a noninvariant input will not count. Use the local square of a component of the potential as the control, with its obvious nonzero second derivative. Check whether diagonal testing suffices before using it for a positive conclusion.

**PROVED on paper • answer and route.** Yes, at every finite order including three. The tensor is \(O((1+s+|y|)^L e^{-2s})\) at the long end. The key is to separate powers of the reference scale while the regulator is still present (§3). This rules out a finite breaking of the cutoff Batalin–Vilkovisky identity. One ghost-momentum derivative then reads the desired tensor directly (§5, equation (12)). Sections 6–7 give the exterior bound and a test for any putative obstruction. Sections 8–11 are a separate extension to all finite output weights under the stated basis and lift premises. The finite Lean record is at the end.

## 1. Test, scope and conventions

**CHECKED by the author against the staged definitions.** LANE is the supplied local copy at tip `5f602db41`. S and C mean LANE/library/plan-2514-S-plus-astra63.md and its -check.md. P is library/next-plan-2524-astra63.md, in particular 166–182. N is _releases/OpenAI-YM-20261104/lean/YangMills, R0 its parent, M is R0/YM/MS, Gph is M/Graphical. Lean paths below omit the extension. Labels govern through the next label. PROVED means a written mathematical argument in this report, relative to the specified inputs. The finite checks are separate.

**PROVED • cheap tests.** Write \(u\) for the formal coupling and \(X\) for a unit real colour. In the proposed test substitute \(\alpha_\mu+\lambda v_\mu X\). The extra curvature is \(u\lambda(v_\mu[X,\alpha_\nu]-v_\nu[X,\alpha_\mu])\), since the two constant slots commute. A covariant derivative adds \(u\lambda v_\mu\operatorname{ad}_X\). Already at \(u^3\lambda^2\) one can spend two powers on background attachments and one on a fluctuation interaction. Replacing only the quadratic propagator by its shifted inverse and the marks by linear covariant curls would discard that interaction. For instance the product of the \(u\lambda\) changes at two jets times the ordinary cubic bulk term has exactly these powers. There is no inference that this individual contribution survives integration. Thus the free-background argument stops before the desired test.

For an invariant colour tensor the diagonal tests really would suffice. Any alternating invariant real bilinear form is represented by a skew endomorphism \(T\) commuting with all adjoint generators. Then \(\operatorname{ad}_{TX}=T\operatorname{ad}_X\) is both skew and symmetric, hence zero. The centre is zero. Apply this to real and imaginary alternating parts for each fixed pair of axes. Symmetry under joint leg exchange now gives separate symmetry and two polarizations suffice. Below I use a stronger test with the two colours and axes independent.

Take instead the auxiliary non-gauge-invariant mark \(\tfrac12 A_\mu\cdot A_\mu\) at the origin, with **fixed** \(\mu\). It even preserves global colour. At order zero every close removes two slots, so its two-leg answer is the literal \(\delta_{\alpha\mu}\delta_{\beta\mu}\delta^{ab}\) at every upper length, giving 1 on the unit diagonal. Its free variation contains \(A_\mu\cdot\partial_\mu c\). The nonzero response with one gauge slot at momentum zero and a ghost of momentum \(q\) is \(i q_\mu\) on matching colours and axis. There is no ghost or antifield leg on which an odd close could act. This is the defect to exclude for the actual input. Multiplying the control by \(u^3\) shifts the same test to order three, outside the prescribed input class. Neither control is a counterexample.

**CITED • precise imports.** S:29–71,79–104,106–181,183–239,245–310,316–425 and C:353–405,415–438, also C:55–69, are used at C's HOLD scope. In particular I use the established smooth continued Gaussian calculus, pure locality, regularity and scale rule, and the separated connected histories and estimates, including C's depth B for part of the sign/label comparison and for the mixed case. I use no OPE determination or conclusions of S:637–798. I take the declared price, basis and typed lift interfaces for the public names as premises. I did not replay the release or certify its dependencies.

* \(D=4+2z,\ r=e^s\). Physical axes come first in each \(4+2m\) test space. Conserve momentum on bulk kernels, strip their one total delta and leave marked momenta unrestricted. Use the full complex-dimensional Gaussian rule, with \(e^{-2zy}(2\pi)^{-D}\) per free momentum including joins of marked sides. The pole prescription is minus the strictly negative Laurent part of the whole preparation with open boundary at all levels, at the unit scales. There is no new loop factor for the interiors of stops. First take the regular value at \(z=0\) at each finite \(s,y\), then the long limit. The proof varies \(y\) before specializing back to any prescribed real \(y\), including \((\gamma_E-\log(4\pi))/2\). No box size enters.
* The species \(A,c,K,c^*\) have dimensions \(1,1,2,2\), parities \(0,1,1,0\) and ghost numbers \(0,1,-1,-2\). Use the compact matrix data with nonabelian simple real Lie algebra of N/Geometry:16–45, N/MatrixGauge:10–17, with colour product \(-\Re\operatorname{tr}(XY)/\dim_{\rm rep}\), adjoint conjugation and matrix commutator (M/../Gauge/Colors:41–76,114–164). The argument applies to every such group and uses the full group for global invariance. It makes no comparison across global forms.
* The actual vertices are M/Motif/{Receipt:13–22,Channel:10–13,Beat:18–20,Pulp:10–24}, M/Mach/{Land:10–15,Pick:10–13,Mark:13–27,Plate:18–21}, M/Lifting/Brand:11–18. The public prescription is N/PerturbativeMatching/GraphCoefficients:19–33,43–49, M/../FVA2/{Position/Table:50–63,Position/Echo:18–27,Position/Browse:49–62,Press/Deck:26–57}, M/Theater/{DataK:12–13,25–36,Horizon:18–29,65–70}. In particular the Booked span is at all couplings and test levels. Each generator is a product of ordered covariant jets of curvature contracted by an invariant colour array (the group average in saint). This suffices for the cancellation. For public coordinate interpretation I use the supplied basis and invoice evaluation on the actual films. No replacement of a lifted mark by an on-shell-equivalent one inside a forest is allowed.

## 2. The two operators at the moving upper length

**PROVED.** Use graded symmetric Taylor coefficients in derivative normalization. Equivalently write formal polynomials with anticommuting odd variables and use left derivatives. If \(L\) is a pair operator, write
\[
  L(U,V)=L(UV)-(LU)V-(-1)^{|L||U|}U(LV).
\]
In this notation a cross operator on two connected kernels joins them by one line. In a single kernel it closes a pair. For a line \(l^{ij}(q)\) the convention is \(\tfrac12\sum l^{ij}(q)D_{j,-q}D_{i,q}\), with both orders included and momentum integrated when free. Thus \(L(\phi_i(q)\phi_j(-q))\) on a single pair gives the full multiplier. On two even factors moving the second chosen leg across the rest of the first contributes precisely the crossing sign in Gph/Lines:17–35. These conventions also define the extensions to odd kernels used below.

Put \(P_q=q^2\), \(M_{ij}(q)=P_q\delta_{ij}-q_iq_j\), \(b=2r^4 e^{-r^2P_q}\), \(l=(1+r^2P_q)e^{-r^2P_q}\). Suppress the common colour identity. Use the even shell operator \(J\) and an odd operator \(\Delta\) with the following **full** pairs, first momentum \(q\):
\[
 \begin{array}{ll}
 J^{A_i A_j}=b M_{ij},&
 J^{cK_i}=J^{K_i c}=b\, i_{\mathbb C}P_q q_i,\\
 \Delta^{A_i K_j}=\Delta^{K_j A_i}=l\delta_{ij},&
 \Delta^{c c^*}=\Delta^{c^* c}=-l .
 \end{array}                                                    \tag{1}
\]
Here \(i_{\mathbb C}=\sqrt{-1}\), also written \(i\) in formulas without index ambiguity. Unlisted entries vanish. The odd derivation \(Q\) is given on fields by
\[
 QA=\partial c,\quad Qc=0,\quad QK=-M A,\quad Qc^*=-\partial\cdot K,
 \qquad \partial_\mu= i q_\mu .
\]
These choices can be read off from M/{City/Lines:11–17,Landau:41–75}, Gph/Lines:17–45. I will derive the identities needed from them. The propagator remains unchanged. The auxiliary operator \(\Delta\) uses exactly the same free integration weight as \(J\). Write \(D_s=Q+\Delta_s\), a dot for \(\partial_s\) at fixed momenta. Then
\[
              \dot D_s=[J_s,D_s],\qquad D_s^2=0 .                \tag{2}
\]
First, constant coefficient derivatives supercommute. The commutator with a linear derivation is settled on pairs, since terms acting on unpaired variables cancel by the graded Leibniz rule. On \(A_i(q)K_j(-q)\), \(JQ\) gives
\(-b(P_q q_i q_j+(M^2)_{ij})=-bP_q^2\delta_{ij}\)
using \(M^2=P_q M\) by multiplication. On \(c(q)c^*(-q)\), it gives \(+bP_q^2\), since \(Q\) differentiating the second factor has a minus sign. These and graded reversals exhaust the support and agree with \(\dot l=-bP_q^2\) and \(-\dot l\). Also \(Q^2=0\) by \(Mq=0\), and \(\Delta^2=0\) by odd constant differentiation. For \(Q\Delta+\Delta Q\), the two terms on \(A_i(q)c^*(-q)\) give \(-i q_i l+i q_i l\), and on \(K_i(q)K_j(-q)\) they give \(-lM_{ij}+lM_{ji}\). All other entries vanish up to reversals. This proves (2).

Let \(B\) denote the **renormalized connected bulk interaction**, starting in order one, and \(U\) one renormalized marked kernel at the origin. For the moment take the pure germs at all levels. Then
\[
 \dot B=JB+\tfrac12J(B,B),\qquad
 \dot U=JU+J(B,U).                                               \tag{3}
\]
Indeed the strip difference in S:196–229 differentiates one last edge with regular children. The root counterterm has zero derivative. A close gives \(J\) on the full child sum. At a merge, the two positive bulk orders are ordered with fee \(1/2\), while a bulk side and a marked side come just once, bulk first. This follows directly from Gph/{Diagram:17–42,Enumeration:11–26,Ladder:13–22,Block:16–36}. Padding the close ladders loses nothing as each close reduces rank by two, no counterterm increases rank and the available ranks at order \(n\) are at most \(2+2n\) in the bulk and \(h+2n\) with one mark of height \(h\). Bulk children are only sampled on conservation. A bulk bridge uses no free integral, its momentum being fixed by its other slots. A vacuum constant has no slot and drops out of both kinds of cross operator.

Define
\[
 \mathcal W=D_s B+\tfrac12\Delta(B,B),\quad
 \mathcal D U=D_sU+\Delta(B,U),\quad
 \mathcal L U=JU+J(B,U).                                       \tag{4}
\]
For the bulk, \(\dot{\mathcal W}=\mathcal L\mathcal W\). When \(\mathcal W=0\),
\[
  \mathcal D^2=0,\qquad
  (\partial_s-\mathcal L)\mathcal D=\mathcal D(\partial_s-\mathcal L).
                                                                    \tag{5}
\]
To see this, use the product rule twice. In the formal exponential notation,
\[
 (\partial_s-J)e^B=0,\quad D_se^B=e^B\mathcal W,\quad
 e^{-B}D_s(e^B U)=\mathcal W U+\mathcal D U,\quad
 e^{-B}(\partial_s-J)(e^B U)=(\partial_s-\mathcal L)U .
\]
A pair either hits one factor, two different bulk factors with the unordered fee, or the displayed \(U\) and one bulk factor with no fee. This proves the formulas also for odd \(U\), since all bulk factors are even. Apply (2) first to the exponential and then to its product with \(U\).

Here exponential notation is an identity of coefficients with component labels. One can perform all differentiations on abstract copies of factors, cancel untouched copies by the binomial identity and keep the connected operations before imposing momentum constraints. For two operations on distinct endpoint slots, each unordered choice of the two pairs occurs in the two orders with the supercommutation sign. If they connect the same two components, either edge can be the first bridge. The second close then supplies the remaining free momentum. More generally for the surviving connected terms take the bulk conservation constraints once per bulk factor, with one redundancy removed if all factors are bulk. The bridge eliminations have unit pivots, so changing the elimination order uses translations and unimodular linear changes of free variables. This procedure never multiplies a stripped vacuum delta by itself. It also proves the exponential identities with an additional commuting square-zero label on an even marked kernel. No infinite-volume functional measure is being used.

### Why the operator proof is valid on these germs

**PROVED.** There are two points to verify for (2)–(5) before specializing the regulator.

1. At a fixed positive length, allow a pair with multiplier \(l\) times the indicated constant arrays as well as the usual shell. On a bridge all contractions use finite tensor operations on the given test space. For an axis outside that space a term with one such open vector and otherwise old data is zero by reflection in the extra axis. On a close use the Gaussian rule with the extra trace for the \(AK\) diagonal just as for an \(AA\) diagonal. In detail, orient the complement momentum along a fresh axis, \(q=(x,t,0)\) at level \(m+1\). In the trace sum at that level add \(2(z-m-1)\) times the common unused diagonal at level \(m+2\) for each vector-vector contraction. This counts the continuation of all the unsampled entries. There is no correction on scalar-scalar. For \(l\) the same radial formula S:153–181 (H) applies. The integrated \(x\)-function is even in \(t\), by simultaneous fresh reflection, including when one or both slots are antifields. Derivatives of the new multiplier on a compact strip in \(s\) are bounded by a polynomial times \(\exp[-c(|x|^2+t^2)]\) with \(c>0\). Child growth with any fixed derivatives is polynomial. Thus on \(|t|\le1\) each pruning \(\mathcal D_{\rm rad} f=\int_0^1 f''(v t)\,dv\) costs at most two further derivatives, and above 1 it is \(t^{-1}\partial_t\), retaining Gaussian decay. The weight \(t^{2z+1}\) is integrable at zero near \(z=0\). Holomorphy and smooth polynomial bounds therefore pass to the new close **on the full regular child**. They also pass with meromorphic scalar factors cleared. This proves the required assertion without presuming the new trace of a pole tensor separately regular. On \(m=z=0\) one pruning integrates to the negative boundary value at 0, the prefactor cancels that sign and the two auxiliary diagonals cancel there, leaving the ordinary physical Fourier integral.
2. For the interchange identities use the page expansion. At fixed child length ratios, with all scalar Laurent coefficients kept as scalars, the tensor Gaussian rule applies to one or two additional operators. To verify this, the complement radial monomials \(t^{2j}e^{-a t^2}\) with \(a\ge c\) are obtained by \(j\) negative \(a\)-derivatives of the zeroth Gaussian in (H), which gives \((2\pi)^{-D}(\pi/a)^{z-m}\) before the \(y\) factor. All unsampled tensor contractions are polynomial identities in the trace parameter after removing the common Gaussian scalars. They hold by ordinary index algebra in every sufficiently large integer test dimension extended by an even number of axes, hence in \(D\). This argument keeps the scalar coefficients fixed. It does **not** deduce analytic continuation of a general function from its integer values. The scalar determinants and exponents agree directly by square completion and the unit Jacobians. Every free operation costs one scale factor \(e^{-2zy}\) in either order. To pass through the child parameter functionals (S:106–181), use their Taylor remainder representation (F),(G). Its stripped mixed derivatives have polynomial bounds in the entering momenta. The extra lines are at positive lengths. In free coordinates chosen by taking a spanning tree of the new edges for the forced constraints (or a forest rooted at the unintegrated marks), the free edges themselves give a Gaussian in every new integration variable. Derivatives of the other, forced Gaussians cost at most polynomials. Equivalently a different routing gives a positive definite loop matrix, with the mean at most linear in the old momenta. This supplies absolute bounds for the remainders, their jets and the radial prunings as in part 1. The same bounds hold on compact strips for a length derivative, using (3) for a differentiated child. Fubini after clearing and then uniqueness of the germ give the same contraction in either order. In particular a zero germ at **all** levels on the proper locus remains zero under the next close. On conserved bulk words the entering arguments of each close are conserved for the whole radial evaluation.

No zero-length \(\Delta\) self-contraction has been used. At physical level the same operator algebra on smooth polynomially bounded kernels only needs the ordinary Gaussian bounds.

## 3. The pure Ward identities survive exactly the given subtraction

**PROVED.** I claim, as germs at every level and all finite \(s,y\),
\[
                 \mathcal W=0,\qquad \mathcal D U=0              \tag{6}
\]
for each of the invariant marks. First handle the bulk, then use (5) for a single mark. In either case the defect \(Z\) satisfies \(\dot Z=\mathcal L Z\). Work in increasing coupling order and within one order in decreasing rank, simultaneously for all words, momenta on the specified locus and levels. The ranks of \(Z\) are bounded since (4) uses only finitely many products at that order. A close needs rank two higher and a bulk bridge uses a lower order of \(Z\). Thus the entry under consideration is independent of \(s\) at fixed physical (unscaled test) momenta. For the bulk there is no order-zero term, and for a mark no order-zero bridge with \(B\). This is an induction of germs, so the conclusion precedes the limit in \(z\).

Here is the effect of keeping the reference scale. Write \(H=4\) for bulk or \(H=h\) for the mark, \(d\) for output dimension. By (K)–(M) of S:196–229 and (1),(4) the defect has a finite expansion
\[
 Z(s,y;p)=\sum_{\ell\ge0} e^{-2z\ell y}
           r^{d-H-1-2z\ell}Z_\ell(z;rp).                        \tag{7}
\]
The coefficients are meromorphic with smooth momentum dependence at zero. A \(Q\) substitution of a slot of dimension \(a\) by one of dimension \(a'\) costs \(a+1-a'\) momentum powers. A \(\Delta\) pair has endpoint dimensions summing to three, multiplier of scale degree zero, with \(r^{-D}\) and one new page unit on a close. A bulk-mark or bulk-bulk cross term adds three endpoint units and subtracts four for the bulk, with no free integration. This proves the exponents including the shift by one. The integer \(\ell\) counts remaining free integrals only.

Independence of \(s\) holds for every \(y\). At any sufficiently small positive real \(z\ne0\), the powers of \(e^{-2zy}\) separate the finitely many pages. Equivalently use a finite Vandermonde system at consecutive \(y\)'s over the field of meromorphic germs. Hence each page in (7) is separately constant in \(s\). For \(\ell>0\) the unit coefficient would have to be smooth homogeneous of degree \(H+1-d+2z\ell\) in \(p\). This is impossible for a nonzero function at small generic real \(z\). Restrict to a ray and differentiate past that noninteger degree at zero, or use continuity for negative degree. At \(p=0\) the scaling equation itself suffices. The bulk conservation plane is linear. To be precise about germs, the page expressions on a fixed order have a common punctured disc by the pure bounds and part 1 above, with \(r>0\) changing only dilations and entire factors. Equalities of germs for each fixed dilation hold there by analytic identity. Vanishing on the small real interval gives vanishing as a germ.

For \(\ell=0\) take \(r\downarrow0\) at fixed external momenta **in this page only**. After replacing each stopped subtree by its local Laurent polynomial there are no freely integrated lines. Every remaining ordinary edge has forced momentum, and a factor \(O(r_e^4)\) on its own log integral, so terms containing such an edge go to zero. To see this without any assumption about nested poles, a zero-page close is possible only as a root counterterm or inside a stop. Every exposed merge at that page uses two zero pages. Flatten the residual tree in absolute lengths and use \(\int_0^r r_e^4\,dr_e/r_e=r^4/4\) per edge as an upper bound apart from fixed polynomials. The only surviving inputs are therefore literals plus whole-root pole polynomials. A \(\Delta\) close has positive page. An exposed \(\Delta\) bridge tends to the unsmoothed cross bracket, denoted \((\, ,\, )_0\), since \(l\to1\).

Let \(V\) be the original bulk interaction, \(I\) the original marked family. Write \(C_B,C_I\) for the sums of the root counterterms. The only potential constants are
\[
 \begin{split}
 Q(V+C_B)+\tfrac12(V+C_B,V+C_B)_0,\\
 Q(I+C_I)+(V+C_B,I+C_I)_0.                                   \tag{8}
 \end{split}
\]
Every term involving a counterterm is a **strict** pole polynomial. This assertion uses the open tensor prescription essentially. In (8) a contraction across two factors uses at most one index per side, so a fresh outside vector component vanishes by reflection on each side. There is no free circuit giving \(4+2z\). The \(Q\) substitution uses just exterior momentum and indices. At fixed level all these operations are \(z\)-independent on the Laurent coefficients. This would be false as a general assertion about a self-trace. As \(Z\) is holomorphic by §2 and all positive pages vanished, the whole strict pole part must vanish. This leaves exactly the two classical expressions.

**PROVED • classical part, with signs.** Use an integrated free quadratic expression
\(T=-\tfrac14(dA)^2+K\cdot\partial c\).
Then \((T,-)_0=Q\). In left derivatives the \(K,A\) cross terms have plus sign, the \(c^*,c\) ones minus sign. For example the \(c\)-derivative of the integrated \(K\cdot\partial c\) is \(+\partial\cdot K\) by the odd crossing and integration by parts. The \(A\)-derivative of the quadratic gauge term is \(-MA\). These are polynomial identities on the conserved bulk locus. Define the derivation \(s_g\) on \(A,c\) by
\[
 s_g A=\partial c+u[A,c],\qquad s_g c=-u[c,c]/2
\]
and hold sources fixed. In exactly the given conventions,
\[
 T+V=-\tfrac14 F^2+K\cdot s_g A-c^*\cdot s_g c,\qquad F=dA+u[A,A]
\]
where the nonlinear component is \(u[A_\mu,A_\nu]\). In particular the scalar source term is positive in \(V\). For any even action of this displayed source form, half its cross bracket with itself is \(s_g\) applied to the action with sources held fixed, by the two left-derivative signs. With \(D_\mu^g=\partial_\mu+u\,\mathrm{ad}_{A_\mu}\),
\(s_g^2 A=D^g(-u[c,c]/2)+u[D^gc,c]=0\), and \(s_g^2 c=0\) by graded Jacobi. Also \(s_g F_{\mu\nu}=[D_\mu^g,D_\nu^g]c=u[F_{\mu\nu},c]\). Thus \(s_g F^2=0\) by invariance of the colour metric. The same bracket at \(u=0\) is zero, proving \(QV+(V,V)_0/2=0\).

If \(s_g Y=u[Y,c]\) for an even jet, then \(s_g D_\mu^gY=u[D_\mu^gY,c]\) by Leibniz and cancellation of the two terms containing \(D_\mu^g c\). Thus **the undifferentiated ghost at the mark** generates a common infinitesimal colour rotation on all factors, even for jets restricted to the first four axes. Invariance annihilates it. The identity \(QI+(V,I)_0=s_g I=0\) holds at arbitrary incoming momenta with no integration by parts at the mark. This completes the induction proving (6). In particular there was no assumption of a renormalized Ward identity and no finite restoring counterterm.

## 4. A Ward identity for a product at distinct points

**PROVED.** From here on work at \(z=m=0\), always on full regular kernels at finite length. Write \(K_S\) for the connected block on a nonempty set of names with the translation restored. The restoring factor is \(\exp(i x_{\min S}\cdot\sum p)\). The sum over partitions of the products of \(K_S\) is the requested \(F_a\), with convolution in \(u\). One has
\[
                \dot F_a=\mathcal L F_a,\qquad
                \mathcal D F_a=0.                               \tag{9}
\]

For a connected block, differentiation of the largest length gives \(\mathcal L K_S\) plus \(J(K_V,K_{S\setminus V})\) for each unordered split into two marked sides. For a singleton use (3). For larger sets this follows from the separated integral and its last-edge decomposition (S:316–369). In a marked split the independent joining momentum takes opposite signs on the two factors, so restoration converts the relative phase to the product of the two restored phases. Bulk conservation and a close preserve the net. For the product over partitions a marked split corresponds to choosing two distinct factors in the finer partition. Both orientations combine to a full cross operation by graded symmetry, even for \(cK\) since its momentum sign reverses as well. The same-factor choices give \(J\) inside factors. The bulk operation differentiates one factor and its momentum is forced by the bulk slots only. This proves the first identity in (9) by the product rule, with all normalizations.

By (5) the second left side satisfies the same linear evolution. It suffices to show its short boundary is zero for every fixed momentum word. Indeed increasing order and decreasing rank again make each defect entry constant in \(s\) after preceding entries vanish. Any partition containing a mixed block is rapidly small as \(s\to-\infty\), even after \(Q,\Delta\) or a bulk cross term. More explicitly S:338–369 gives arbitrary positive powers of \(r\) at polynomial cost in momenta and derivatives on separated compacta. In a free contraction set \(q=X/r\), paying at most fixed inverse powers of \(r\) and polynomial costs integrable against the Gaussian. Other blocks have at most fixed power and log costs by the pure scale rule or the mixed estimate. In the all-singleton partition the same-factor and bulk terms vanish by (6), which commutes with restoring a single translation. Only the \(\Delta\) cross terms between two different marks remain. In the same variable \(X\) they have phase \(\exp(i(x_i-x_j)\cdot X/r)\). After stripping translations, the pure estimates (P) give at most a fixed power loss independent of the number of \(X\)-derivatives, because the entering normalized momenta are \(\pm X\) and \(rp\). Integrating by parts along the separation gains a power of \(r\) each time, and the Gaussian removes boundary terms. This proves rapid decay and (9). It is precisely here that a coincident-product claim would fail to follow.

## 5. The direct tensor theorem

**PROVED.** For every fixed order \(n\ge0\), finite real \(y\), nonempty finite labelled cluster of the stated invariant films and mutually distinct points, the answer is
\[
 \boxed{\displaystyle
   \lim_{s\to\infty}F_{a,n}(s,y; (A_\mu^b,0),(A_\nu^e,0))=0 .}    \tag{10}
\]
There is no restriction on total grade parity. Here is the quantitative argument, first with saving three and then with saving four. It gives the existence of the limit directly.

Write \(F=F_a\). On a word of dimension \(d\) let a bound of exponent \(\gamma\) mean at \(s\ge0\)
\[
 |\partial_P^\alpha F_n(s,y;e^{-s}P)|
 \le C (1+s+|y|)^b (1+|P|)^b e^{\gamma s}.                       \tag{11}
\]
Allow any fixed derivative, any fixed number of position derivatives and compact separated sets. Constants and powers may depend on these choices, the order and the word. At \(s=0\) this holds by S:106–181,196–229,338–369, with a polynomial in \(y\) because each uncollapsed free integral contributes \(e^{-2zy}\) and the total pole order is bounded before summing. For the same reason one may interpolate the bounds at a finite set of \(y\)'s. Bulk has exponent \(d-4\) by (P). The bounds commute with finite order extraction. All operations preserve global colour and ghost number in \(F\). A one-leg invariant covector would give, by the metric, a central element after differentiating the one-parameter conjugations. Thus rank one is identically zero. The rank at fixed order is bounded by \(\sum h_i+2n\), by counting slots and at least one connecting edge per bulk vertex in a marked component.

**First pass.** Induct in increasing \(n\), descending rank at each \(n\), for the bound \(d-3\) on **nonempty** words. In the differentiated equation at fixed momenta, a \(J\) close needs two more slots at the current order. A bulk bridge needs lower orders on the marked side. Each child hit by a line has at least one leg. At normalized momenta the force \(\dot F_n\) has exponent \(d-3\). In fact with endpoint dimensions \(i,j\) and old dimensions \(a+b=d\), the close and bridge respectively give
\[
       d+i+j-3+4-i-j-4,\qquad a+i-4+b+j-3+4-i-j .
\]
The four-dimensional free integration is in unit variables. Remaining shell polynomials times Gaussians control all derivatives and polynomial growth. For a forced momentum only linear substitutions of normalized variables occur. To integrate to time \(s\) evaluate the force at time \(v\in[0,s]\) at the fixed momentum \(e^{-s}P\), hence at normalized argument \(e^{v-s}P\) with the same contraction on each derivative. This proves the required estimate whenever \(d\ge3\), including the exponent zero by allowing one extra polynomial power.

At \(d=2\) only \(AA\) remains by the field list and ghost number. This is the crucial use of (9). Read it on
\[
            A_\mu^b(0),\qquad c^e(e^{-s}Q')
\]
with \(Q'\) a free real four-vector. The \(Q\)-term is **exactly**
\[
       i e^{-s}\sum_\nu Q'_\nu
             F_n(s,y; A_\mu^b(0), A_\nu^e(e^{-s}Q')).             \tag{12}
\]
The only other possible substitution would turn \(K\) into a gauge field and is zero by \(M(0)=0\). There is no bulk conservation restriction on the ghost momentum. The \(\Delta_s\) close has exponent \(2+3-3-4=-2\), using rank four at the current order. The cross term \(\Delta_s(B,F)\) has exponent \(a+i-4+b+j-3=-2\), using \(i+j=3\) and lower orders. Both estimates include one derivative in \(Q'\). Differentiate the identity at \(Q'=0\). It follows that every requested two-leg entry is bounded by a polynomial in \(1+s+|y|\) times \(e^{-s}\). For all positive normalized derivative orders \(k\) use the integrated force estimate just proved, with the factor \(e^{k(v-s)}\) and exponent \(-1\), giving the same \(e^{-s}\) times a polynomial. The fundamental theorem of calculus on the segment from zero gives the undifferentiated bound at arbitrary normalized momenta. This closes the induction, proving (10).

In particular at order three the only bulk-cross contributions have \((n_B,n_F)=(1,2),(2,1),(3,0)\), and the remaining odd close acts on the **interacting order-three** rank-four answer. Its estimate came from the same-order descending induction. This identifies exactly how fluctuation interactions enter without assuming any cancellation at orders zero through two. In order zero the positive bulk sum is empty and the finite descending induction starts unaided. Every earlier MS subtraction is already in \(B,F\). A scalar local output has no slot even after propagation, since \(\mathcal L 1=0\). No earlier weight-two subtraction can survive, order by order. In particular extrapolating an unsubtracted higher-order two-leg limit in the presence of a lower nonzero quadratic output was unnecessary.

### One further power and the absence of a dimension-three remainder

**PROVED.** In (11) we can take \(d-4\) on all nonempty words. Repeat the order induction with this exponent. Ranks at least four integrate as above, and the force on every rank at least two has exponent \(d-4\) once the rank two higher has been treated. The only unresolved low ranks are two and three. For \(d<4\) put \(j=3-d\). At fixed rank the solution through its degree \(j\) in physical momentum equals a polynomial \(L\) plus error of exponent \(d-4\) at normalized momenta. In detail the Taylor coefficient for \(|\alpha|\le j\) is
\[
 \frac{1}{\alpha!}
 \left(\partial_p^\alpha F_n(0,y;0)+
 \int_0^\infty \partial_p^\alpha\dot F_n(v,y;0)\,dv\right).      \tag{13}
\]
The physical derivative costs \(e^{|\alpha|v}\) so this is absolutely convergent. The discrepancy is the negative tail with exponent \(d-4+|\alpha|\). For higher derivatives integrate to \(s\) with the factor \(e^{|\alpha|(v-s)}\). Taylor's formula on the segment, applied also to lower derivatives, now gives the claimed error including every normalized derivative. Formula (10) eliminates the constant on \(AA\). Thus \(L\) has weight three: a linear-in-momenta \(AA\), constant \(Kc\), or constant \(AAA\), with graded symmetries. The assertion about the force for these ranks uses only ranks at least four and earlier orders.

Reading (9) at these ranks gives \(QL=0\) on unrestricted words. Indeed on an output of dimension \(d'\) the close, the lower-order bulk cross and \(Q\) of the error all have exponent \(d'-5\), whereas \(QL\) has exponent \(d'-4\). This separation is valid for each fixed normalized momentum. On \(A(p)c(q)\) first set \(q=0\). The \(Kc\) coefficient must be in \(\ker M(p)\) for every \(p\), whose intersection is zero since for nonzero \(p\) it is the line of \(p\). Next, contracting the linear \(AA\) coefficient into \(q\) gives zero for all \(p,q\). The part linear in \(p\) is then zero since \(q\) is arbitrary. Exchange of the two gauge slots eliminates the other part. On \(AAc\) the contraction of the constant \(AAA\) coefficient with arbitrary ghost momentum likewise implies zero. Thus (13) has no surviving weight-three polynomial. This proves the stronger bound, in particular
\[
       |F_{a,n}(s,y; A_\mu^b(0), A_\nu^e(0))|
            \le C(1+s+|y|)^b e^{-2s}.                            \tag{14}
\]
The letter \(b\) in a bound denotes an exponent independently of any colour label.

For the empty word the force has exponent \(-4\) by the same calculation using only nonempty children, so \(F_n\) tends to a scalar \(m_{a,n}(y,x)\) with error of exponent \(-4\). This is the ordinary separated moment by the finite partition sum and the scalar limits of S:371–418. The difference \(F-m_a\,1\) therefore has exponent \(d-4\) on *all* words. The polynomial dependence on \(y\) and the bounds on compact separated sets pass to \(m_a\) by interpolation and integration. Constants and unit inputs obey the same conclusions.

## 6. What exterior spectators read

**PROVED.** Write \(A_y(a;x)\) for the moment series, \(e=\sum h_i\) for the cluster, \(b\) for an arbitrary fixed spectator tuple at \(\xi\) with \((0,\xi)\) separated, \(\rho=e^{-t}\). The direct consequence at every fixed coefficient \(n\) is
\[
 \boxed{
 [u^n]\{ A_y(a,b;\rho x,\xi)-A_y(a;\rho x) A_y(b;\xi)\}
       =O((1+t)^L\rho^{4-e}) .}                                  \tag{15}
\]
The compacta in \(x,\xi\) are independent compact separated sets as in R0/MSOrdinaryOPE:20–64. The scalar term has Wilson coefficients \([u^j]m_a(y-t,x)\,\mathbf1\). Weights one through three have zero coefficients. In particular the cutoff-two remainder required there is \(O((1+t)^L\rho^{3-e})\), which follows. The proof below works also for successively higher subtractions.

### Inserting spectators into a solution

Let \(K_D\) now denote a restored **connected spectator** block for \(\varnothing\ne D\subset b\). For an initial family \(V=V_\varnothing\) solving \(\dot V=\mathcal L V\), transport it into the spectators by
\[
 \dot V_C=\mathcal L V_C+
     \sum_{\varnothing\ne D\subseteq C} J(K_D,V_{C\setminus D}),\qquad
 V_C(-\infty)=0\quad(C\ne\varnothing).                           \tag{16}
\]
Boundary values are at fixed external momenta. With \(V=F_a\), \(V_C\) sums the partitions of \(a\cup C\) every block of which meets \(a\). To verify, apply the last-edge argument of §4. If both sides of a split meet \(a\), the two resulting factors are counted by a cross term in the \(J\) of the finer partition. Otherwise the one side missing \(a\) is a connected spectator block on a unique nonempty \(D\), giving (16). With spectators present at least one block is mixed across the groups and therefore rapidly small at the short end at fixed separation. For \(V\) a single physical mark the same argument gives its connected block with \(C\). For \(V=1\) all \(V_C,\ C\ne\varnothing\), are zero. At a finite order solutions with bounded rank are unique by induction on \(|C|\), order, then descending rank. Whenever the limits exist define the reading by
\[
        \mathscr R_b[V]=\sum_{C\subseteq b}
            \lim_{s\to\infty} V_C(s;\varnothing)\ A_y(b\setminus C;\xi).
                                                                   \tag{17}
\]
Here and below positions in a subtuple are restricted accordingly. The unused blocks in any partition are exactly the spectator-only partition. Thus (17) gives the full moment for the original cluster or one added mark. It is linear in \(V\).

### Uniform error lemma

For clarity, call a family at the origin of weight \(w\) a solution with the scale form
\[
       V(s,y;e^{-s}P)=e^{(d-w)s}v(s+y,P),                         \tag{18}
\]
where at each order \(v\) is polynomial in the first argument and smooth with polynomial bounds on all momentum derivatives. Assume finite rank support order by order. This holds for the prescribed singleton at the origin by (P), including scalar constants at weight zero. We will also use it for auxiliary solutions. For the restored cluster the shift rule is
\[
 F_{\rho x}(s,y;e^{-s}P)=
        \rho^{d-e} F_x(s+t,y-t;e^{-(s+t)}P).                     \tag{19}
\]
Indeed rescaling lengths by \(\rho\) and momenta by \(1/\rho\) retains every phase, contributes the displayed engineering power and changes each free integral by \(\rho^{-2z}\), absorbed in \(y-t\). Local stops have unchanged height and no internal scale factor. This also follows by counting \(4\) per surviving bulk vertex against \(4\) per line and subtracting \(4\) for each free momentum, of which there are edges minus bulk vertices on a marked block. Multiply over the partition and specialize. At the empty word and long end (19) gives \(A_y(a;\rho x)=\rho^{-e}m_a(y-t,x)\).

Suppose at unit positions a difference
\[
        E= F_x-\sum_\lambda c_\lambda(y,x)V^\lambda
\]
satisfies (11) with exponent \(d-H-1\) on **all** words, through the desired orders. Here \(H\ge0\), the sum is finite at the orders under study, the scalar coefficients are polynomial in \(y\) with the indicated compact bounds (coupling shifts allowed), and \(V^\lambda\) have (18) with \(w_\lambda\ge0\). Replace \(F_x\) by \(F_{\rho x}\) and the coefficients by \(\rho^{w_\lambda-e}c_\lambda(y-t,x)\), calling the new difference \(E^\rho\). By (18)–(19), for \(s\ge-t\) its normalized bound is
\[
   C\,\rho^{H+1-e}(1+|s|+|y|+t+|P|)^L e^{(d-H-1)s}.              \tag{20}
\]
Then \([\mathscr R_b[E^\rho]]_n=O((1+t)^L\rho^{H+1-e})\) at fixed \(y\). Here is the full estimate.

For \(C=\varnothing\), (20) bounds the empty word at infinity, with limit zero. For a first cross join in (16) at \(s\le0\), put its momentum equal to \(X/r\). Strip the spectator anchor translation. A singleton has (18) before translation. A connected multi-site spectator has the arbitrarily rapid bound of S:338–369 even with normalized derivatives by spending more powers for the substitutions. In particular the short power loss apart from the anchor can be taken independent of the number of \(X\)-derivatives. On \(-t\le s\le0\) keep \(E^\rho\) intact and use (20). The frequency of the removed phase in \(X\) is \(\pm\xi_i/r\), \(|\xi_i|\ge c>0\). Repeated application of \(r\,\xi_i\cdot\nabla_X/(\pm i|\xi_i|^2)\) integrates the oscillation by parts. Each integration gains \(r\) against polynomial times Gaussian bounds whose remaining fixed power loss does not grow with the number of integrations. Thus for every \(N>0\) the join is bounded by \(\rho^{H+1-e}e^{Ns}\) times polynomial costs.

On \(s<-t\) expand the difference. For each partition in \(F_{\rho x}\) use (19) at \(s+t<0\), stripping *each* block translation before estimating. The endpoint belongs to one block. The only \(X\)-phase is then at separation \(\xi_i-\rho x_j\), bounded away from zero for large \(t\). The same uniform short powers hold since \(s\le s+t<0\). The comparison terms have separation \(\xi_i\). Extracting \(\rho^{H+1-e}\) costs at most \(e^{-(H+1)s}\) since \(d,w_\lambda\ge0\). Any fixed number of external derivatives on remaining phases costs a fixed power independent of the subsequent integrations by parts. This gives the same arbitrary rapid bound. In both ranges Gaussian decay eliminates surface terms.

On \(s\ge0\) the seed (20) has exponent at most \(d-1\). A spectator block has exponent at most \(d-1\) on nonempty words by S:371–405, with the anchor phases harmless. A free marked join of two such inputs has exponent \(d-2\). A close or forced bulk bridge with the marked saving one has exponent \(d-1\), by the calculation in §5. Induct as in (16). For \(C\ne\varnothing\) the remaining terms either use a smaller nonempty spectator set on the error side, a lower order there, or a higher rank. All preserve the extracted factor. They preserve arbitrary rapid decay at \(s\le0\) since all other losses are at most powers there. For \(s\ge0\) retain the exponent \(d-1\) for the force on every word and the integrated result on nonempty words. In integrating from \(-\infty\), earlier normalized arguments contract by \(e^{v-s}\), and \(d-1\ge0\) on nonempty words. For the empty word the exponent \(-1\) is integrable. This proves existence, the error assertion after (17), and the same estimates with any fixed number of normalized derivatives where used. Rank induction is finite: at each join the ranks add minus two, adding a bulk order \(k\) increases the allowed bound by at most \(2k\), and spectator sets are finite. These arguments also construct (16) for any individual origin solution (18) of positive integer weight, by the same rapid first join and the same long estimate without a small parameter.

Apply the lemma with \(H=3,\ E=F_x-m_a\,1\) by §5. This proves (15), without importing an enlarged or a physical OPE.

## 7. Distinguishing an obstruction from a coordinate change

**PROVED.** In ghost number zero the only possible invariant weight-two Taylor correction is \(\tfrac12 C^{ab}_{\mu\nu}A_\mu^a A_\nu^b\) summed over indices, symmetric under simultaneous exchange. A derivative singleton has no invariant colour. Suppose for the diagnostic that the first nonzero such correction were at order \(j\), with the scalar already removed. Its tensor would be the constant (13) with the Taylor cutoff adjusted to two. To justify this diagnostic independently even without (9), at preceding orders with vanishing constant run the first-pass force induction of §5. At the current order ranks above two satisfy the required bound by that induction, so the \(AA\) force is integrable with exponent \(-1\). Its constant limit exists. Subtract that quadratic at this order with its free self-contraction, leaving error exponent \(d-3\) at rank two by the tail and derivative argument. The free quadratic solution has (18) with \(w=2\): its self-pair has continued common-length power \(2-D\) and no pole at zero, so disappears at infinity. On the empty word after subtraction the force has exponent \(-3\), and the scalar limit is subtracted too. This constructs the comparison through order \(j\) to which (20) applies with \(H=2\). No higher-order continuation of the hypothetical tensor is needed.

Fix \(\mu,\nu\), choose a different axis \(\tau\), and a spectator at \(R e_\tau,\ R>0\), with shell polynomial
\[
        \sum_{a,b}\overline{C^{ab}_{\mu\nu}}F^a_{\tau\mu}F^b_{\tau\nu}
\]
at those fixed axes. It is invariant, and a constant antisymmetric curvature jet is unconstrained by either differential equation. The height-four grade-two representative has no jet derivatives. On zero-order curvature it is exactly this polynomial since the radial linear map on constant two-forms is invertible onto the radial degree-one potentials. The same argument applies to any one log coefficient of \(C\).

In the free contraction one curl kills the longitudinal propagator. The remaining potential off zero is \(G(x)=1/(4\pi^2|x|^2)\) by S:435–451 (C register 26). Thus the covariance of \(A_\alpha^b(0)\) with \(F_{\tau\mu}^a(Re_\tau)\) is \(\delta^{ab}\delta_{\alpha\mu}G'(R)\), with nonzero derivative. Self-pairs disappear by the negative continued powers, and the two cross assignments cancel the quadratic half. The reading is
\[
                 G'(R)^2\sum_{a,b}|C^{ab}_{\mu\nu}|^2 .
\]
At the first order no positive-order spectator correction can multiply an earlier such term. The scalar is fixed already by the vacuum test. A nonzero log polynomial cannot be hidden in the next power remainder. There is no invariant weight-two physical polynomial, since one linear curvature has no fixed colour. This would be a genuine exterior discrepancy for the specified identification. Invertible changes of basis preserve the family of tests. A claim across schemes would additionally require transporting the bulk coupling and the full lifted input and output maps, including evanescent tensors, redundant fields and finite mixings, and showing persistence in the transported separated readings. The control of §1 is visible by this same spectator. No such mismatch occurs on the allowed input.

## 8. Going beyond the test • transporting exact terms

**ARGUED • why continue.** Sections 1–7 answer U independently. The same identity suggests a stronger question directly relevant to its consumer. Can one always perform the local Taylor subtraction with the prescribed physical marks plus terms whose *interacting* exterior readings vanish? Merely throwing out free equations of motion at higher orders would lose their interacting corrections. I give a construction below. It uses the physical-level evolution only after the full-germ proof of (6). In particular no change of MS prescription or of the public lifts is made.

**PROVED • auxiliary solution lemma.** Given a local homogeneous polynomial \(T\) of weight \(w_0\) and rank \(k\) in the four species and their ordinary jets, there is a solution \(H_T\) of \(\dot H_T=\mathcal L H_T\) with (18) of weight \(w_0\), having \(T\) at order zero and top rank \(k\) there. Smaller ranks at order zero are allowed. We need this for invariant odd \(T\) of ghost number \(-1\); the construction preserves these properties. No such polynomial is passed to the November insertion basis.

Use rank bound \(k+2n\), justified since \(B_i\) has rank at most \(2+2i\), a cross pair removes two and a close never raises rank. In increasing order and descending rank, the right side is known. By (1),(18) and the pure scale rule for \(B\) it has the form \(e^{(d-w_0)s} f(s+y,P)\) at normalized arguments. Here \(f\) is a polynomial in \(v=s+y\) with smooth, polynomially bounded momentum derivatives coefficientwise. Indeed all \(P\)-derivatives pass through a unit Gaussian with fixed linear substitutions. The unknown normalized factor \(h\) in (18) must solve
\[
    (\partial_v+P\cdot\nabla_P+d-w_0)h(v,P)=f(v,P)                \tag{21}
\]
by differentiation at fixed unscaled momentum. At the initial top rank the force is zero, so take \(h=T(P)\) by homogeneity. At any other step expand \(f\) at zero through degree \(m=w_0-d\), using no polynomial when \(m<0\). On a monomial of degree \(j\) solve \((\partial_v+j-m)h_j=f_j\) by a polynomial primitive with zero integration constant if \(j=m\), and by the terminating sum of successive negative derivatives divided by successive powers of \(j-m\) otherwise, i.e. \(\sum_{l\ge0}(-1)^l f_j^{(l)}/(j-m)^{l+1}\). For the remainder \(f_>\) take
\[
              h_>(v,P)=\int_0^\infty
                 e^{m\tau} f_>(v-\tau,e^{-\tau}P)\,d\tau .
\]
For \(m\ge0\), derivatives up to \(m\) gain \(e^{-(m+1)\tau}\) by Taylor remainder and chain rule together, and higher ones gain at least as much by the chain rule alone. For \(m<0\) the prefactor already decays. Remaining costs are polynomial in \(\tau,|P|,|v|\). Thus the integral and all derivatives converge, giving the claimed bounds, a polynomial in \(v\), and (21) by the fundamental theorem of calculus along the indicated characteristic. The same construction on a zero-dimensional momentum space uses just the constant coefficient. All choices are linear, commute with slot permutations and preserve colour. This proves the lemma at every finite order.

By (1),(4),(5),
\[
                   X_T=\mathcal D H_T                              \tag{22}
\]
is a solution of weight \(w_0+1\) in (18), with \(\mathcal D X_T=0\). For example an odd close contributes \(d+3-w_0-4\), and a cross with the bulk gives the same exponent. At order zero and rank \(k\) its sole term is \(QT\). There is no term of greater rank at that order. The lower-rank completions in (22) are part of the construction.

**PROVED • exact exterior nullity.** If \(T\) is as above of ghost number \(-1\), then
\[
                         \mathscr R_b[X_T]=0                       \tag{23}
\]
for *all* separated invariant spectators, coefficientwise through all orders. To prove it, use commuting square-zero variables \(\eta_i\) for the spectator names, \(\eta_C=\prod_{i\in C}\eta_i\), and
\(K=\sum_{D\ne\varnothing}\eta_D K_D\). The exponential \(e^K\) has coefficients the full spectator products, so (9) for all spectator subsets gives
\[
 \dot{(B+K)}=J(B+K)+\tfrac12 J(B+K,B+K),\quad
 D_s(B+K)+\tfrac12\Delta(B+K,B+K)=0.
\]
Indeed one may multiply \(e^B\) by \(e^K\) in the coefficient algebra of §2 and divide out the exponential, or expand the product rule on the finite subsets. These operations are now at physical level with free joins whenever both sides are marked. Write \(\mathcal D_K=D_s+\Delta(B+K,-)\). By (5) with this bulk-plus-spectators, applying \(\mathcal D_K\) to \(\sum\eta_C(H_T)_C\) gives a solution of (16) with empty-subset term \(X_T\). For \(C\ne\varnothing\) it has zero short boundary. In fact all terms using nonempty transported subsets are rapidly small by §6, even under another contraction at the current scale. The only other terms are \(\Delta(K_C,H_T)\), rapidly small by the same separated phase integration by parts using (18). In this application \(w_0\ge2\) since negative ghost number requires an antifield. This checks all boundary conditions; uniqueness in (16) proves
\[
                  \sum_C\eta_C(X_T)_C
                    =\mathcal D_K\sum_C\eta_C(H_T)_C .             \tag{24}
\]

At the empty external word \(Q\) gives zero. Every cross term on the right requires a one-leg bulk or spectator kernel, zero by colour. The \(\Delta\) close at empty word is bounded at the long end by a polynomial times \(e^{(3-1-4)s}\), since the input on dimension three has at least saving one by (16),(18) and the integrated estimates in §6. Hence its limit is zero. This proves (23) by (17). The argument allows all lower-order completions of \(H_T\) and \(B\), and shows precisely why a free exact representative may be subtracted **with** the completion (22). In particular the auxiliary choice of a primitive at resonance in (21) is immaterial to this reading.

## 9. Local representatives for the leading equation

**PROVED.** On invariant ghost-number-zero local jet polynomials of weight \(w\) and rank \(k\), with **unrestricted** total momentum, the equation \(QL=0\) implies
\[
                   L=I_0[p]+QT .                                  \tag{25}
\]
Here \(p\) is a homogeneous invariant on the Maxwell curvature shell of weight \(w\) and polynomial degree \(k\); \(I_0[p]\) means the actual order-zero *literal* of that physical input, and \(T\) is invariant with weight \(w-1\), rank \(k\) and ghost number \(-1\). Zero terms require no primitive. The splitting may be chosen complex linear. This claim concerns jets at a point, with total derivatives retained.

To prove it, identify a graded symmetric polynomial kernel with a polynomial in jets by expanding each incoming momentum independently in powers of \(i p\). The Taylor convention accounts for repeated variables, with exterior powers for odd generators. Conversely every such jet monomial gives those derivative coefficients. With one colour suppressed, the linear generator complex is, up to nonzero signs and factors of \(i\), over \(R=\mathbb C[p_1,\dots,p_4]\),
\[
       R \xrightarrow{p} R^4
         \xrightarrow{p^2 I-pp^\top} R^4
         \xrightarrow{p^\top} R ,
        \quad(c^*,K,A,c).                                        \tag{26}
\]
It records *linear observables*, so the middle arrow sends a linear \(K\) probe to a linear \(A\) probe. The first arrow is injective. The middle kernel consists exactly of polynomial multiples of \(p\): over the fraction field this follows immediately and a denominator in lowest terms would have to divide every coordinate. Thus there is no negative cohomology. The last cokernel is the undifferentiated ghost.

Here is a direct identification at \(A\). At derivative order \(l\) a linear functional on homogeneous potential jets of degree \(l\) lies in the last kernel precisely when it vanishes on gradients of homogeneous scalar jets of degree \(l+1\). This follows by substituting \(QA=\partial c\) with all symmetric Taylor coefficients independent. Modding out the image from \(K\) identifies two such functionals if they agree on the free equation \(\partial_\mu(dA)_{\mu\nu}=0\). Indeed the image is the span of the rows of that equation differentiated \(l-2\) times, with no rows for \(l<2\). The annihilator of a kernel of a linear map is its row space, and gradients solve the equation. Any functional on the solution space modulo gradients extends to a functional on all potentials modulo gradients by linear extension. The quotient of solutions by gradients is exactly the shell of homogeneous closed and divergence-free curvature of degree \(l-1\) for \(l\ge1\). For zero curl a primitive is \(x\cdot A(x)/(l+1)\), by differentiation and Euler's identity. Conversely for a closed homogeneous two-form \(f\) of degree \(j=l-1\), set
\[
                 A_b(x)=\sum_a x_a f_{ab}(x)/(j+2).
\]
Its curl is \(f\), since differentiating the two coordinates gives \(2f\) and the remaining difference is \(x\cdot\nabla f=j f\) by closure. Divergence freedom is exactly the free equation. For \(l=0\) the whole potential is a gradient. Tensoring with the colour space proves the identification for all generators.

Split the linear complex into cohomology representatives and pairs \(v,Qv\) by choosing complements to the kernels and images grade by grade. This may be done equivariantly by invariant inner products on the finite-dimensional pieces. Choose the \(A\)-representatives as linear functionals of the curl, extending functions on the shell to closed jets. On the free graded commutative algebra let the odd homotopy send \(Qv\) to \(v\) and kill the other generators, extended as a derivation. Its anticommutator with \(Q\) counts the number of paired generators in a monomial, since the two sides are derivations agreeing on generators. Split any cycle by this count. Dividing the homotopy by each positive count gives an exact primitive there of weight one less and the same rank. The rest is a polynomial on cohomology representatives. At ghost number zero it cannot contain the unpaired ghost since there is no negative class. This establishes the shell-polynomial description, with equivariance under the whole compact group.

**CITED and PROVED • compatibility with the specified section.** N/{FreeFields:20–57,MaxwellReference:15–34,46–58,79–87}, M/../Maxwell/{Shell:18–52,Equation:46–67,Exterior:130–161,218–225} define these shell variables and their radial substitution. At order zero the degree-\(j\) curvature variable is the Taylor coefficient \(\partial^j(dA)/j!\), with diagonal tested on \(x\). The free evaluation in M/../FVA2/Position/{Echo:18–27,60–73,Browse:47–62} takes exactly the radial potential above. Its numerator is \(\sum_a x_a(x\cdot\partial)^j(dA)_{ab}\) and its denominator \((j+2)j!\). The diagonal samples determine the symmetric tensors by polarization. Therefore the order-zero projection of a lifted film to the generator cohomology is exactly its reduceEq polynomial. This uses unrestricted jets before restriction. In particular the literal is itself \(Q\)-closed.

Every invariant polynomial on the shell of fixed weight and degree is available here. One can extend each shell variable linearly to the closed jets and use the radial equivalence, then average the resulting polynomial over the compact colour group without changing the restriction. Real and imaginary parts preserve the bidegree. Equivalently, by M/Theater/{DataK:12–41,Horizon:18–38,65–70} each Daylight basis element is the restriction of its specified film to the shell, preserving height and degree. Thus at bidegree \((w,k)\) only those labels are needed by linear independence and the direct decomposition into bidegrees. They have literal rank \(k\) at order zero. Their vertices for positive orders are fixed by the invoice for the **whole** coupling family. Subtracting \(I_0[p]\) from the cycle therefore gives a cycle with zero class in the split complex. The homotopy proves (25) with this specific representative even if the extensions originally chosen for the linear generators differ. This uses the basis and lift interfaces of §1, with no interacting determination.

## 10. Physical output at any finite horizon

**PROVED.** For any fixed horizon \(h\) and maximal order \(N_*\), there are finite subtractions from \(F_x\) of the following two types:
\[
              u^j U[p_{w,j}],\qquad u^j X_{T_{w,j}},             \tag{27}
\]
where \(w\le h,\ j\le N_*\), \(U[p]\) is the *actual* renormalized physical singleton at the origin, and \(X_T\) is (22) with \(w_0=w-1\) whenever a nonzero primitive occurs. Sum over ranks if needed. Coefficients in \(p,T\) depend polynomially on \(y\) with smooth \(x\)-dependence off diagonals and all the corresponding compact bounds. Regard these coefficients as constant during \(s\)-evolution, multiplying the fixed basis solutions. The residual \(E\) has exponent \(d-h-1\) on every word through order \(N_*\). In particular all prior subtractions, including their higher-order contributions, are present when the next coefficient is read.

Indeed (9), (6) and (22) give
\[
                       \dot E=\mathcal L E,\qquad \mathcal D E=0    \tag{28}
\]
after every step. Rank bounds can be taken uniformly as \(\max(e,h)+2N_*\): a new literal has rank at most its weight, a primitive has rank at most \(w-1\), and a cross with \(B_i\) raises rank by at most \(2i\). At each order \(n\) treat ranks in decreasing order. The force on the rank under consideration has exponent \(d-h-1\) by the same close and bridge computation as §5 with saving \(h+1\). On that rank take the polynomial \(L\) of the current residual by (13) with \(F_n\) replaced by \(E_n\) and \(|\alpha|\le h-d\), zero when \(d>h\). Every such integral converges because its exponent is at most \(-1\). Exactly the derivative and tail argument of §5 gives \(E_n-L\) exponent \(d-h-1\) at this rank. Rank zero uses only the constant coefficient. The initial data at \(s=0\) at each step have the required polynomial bounds by (18) and the original compact estimates. All these operations preserve a uniform finite degree in \(y\) at fixed truncations: one may integrate after interpolation at finitely many points, and position derivatives are dominated on larger separated neighborhoods. The same reasoning gives smoothness at all separated positions.

Crucially every homogeneous weight part of \(L\) is \(Q\)-closed **as an open polynomial**, at this step alone. In (28) the odd close uses an already treated rank, and the odd bulk cross uses an already treated order. They and \(Q(E_n-L)\) have exponent \(d'-h-2\) at output dimension \(d'\) by the dimension computation for (7). At \(e^{-s}P\) the \(Q\) of the weight-\(w\) part has factor \(e^{(d'-w-1)s}\). Divide out the largest remaining exponential and let \(s\to\infty\) at every fixed \(P\), successively. Each coefficient is zero. No on-shell projection was made in obtaining this statement.

Apply (25) at each weight and subtract (27) with \(j=n\). Their order-zero terms at the rank being treated are exactly \(I_0[p]\) and \(QT\): a close on a free singleton removes two slots, and a bulk bridge has positive order. There is no higher rank at that order. Thus no already treated entry is changed, and (28) remains true. This closes both inductions. Choices of splittings in (25) can be fixed once per bidegree. Everything is linear in the input cluster product.

Now (20) applies to these solutions at \(H=h\). By (23), the exact terms have zero reading including the terms that would otherwise appear at later orders. Consequently the physical exterior expansion for these kernels is
\[
 \begin{split}
 [u^n] A_y(a,b;\rho x,\xi)
   ={}&\sum_{w=0}^h \rho^{w-e}\sum_{j=0}^n
          [u^{n-j}] A_y([p_{w,j}(y-t,x)],b;0,\xi)\\
      &+O((1+t)^L\rho^{h+1-e}) .                                 \tag{29}
 \end{split}
\]
Here the brackets in the correlation designate **one physical mark** and the sum at a given weight includes all its polynomial degrees. For an exact solution (18) is used prior to multiplying the \(y-t,x\) coefficients; this is why no hidden translation or reference-scale change enters (23). The rank-two result is stronger than (29) at its own weight because (10) tests the unprojected kernel itself.

## 11. Uniqueness and the actual exterior convention

**PROVED.** I give the free test used for uniqueness rather than assuming a projection theorem. Two facts suffice: the free cross rule on the prescribed films, and that one spectator of sufficiently high finite jet order can detect any given nonzero invariant polynomial.

At order zero the marks have only linear curvature jets as factors. There are no bulk vertices. At a return pair with \(j\) momentum powers on its two endpoints in total, change to unit momentum. The integrated factor is a fixed Gaussian tensor times \(r^{2-D-j}/(2-D-j)\) with the free scale weight, regular at \(z=0\). For a set of such pairs, momenta are independent at the mark and one expands the polynomial into monomials, so the product rule for these integrals holds first in the convergent length half-plane and then by continuation. In the summed ordinary preparation a pure part can only use pairs at a single mark. Induction on pairs gives zero pole on each such part. At the long end these return terms vanish. For a cross pair use (1) integrated in length: after killing the longitudinal term with a curl, the scalar Fourier multiplier between positive lengths \(\epsilon,r\) is
\[
       \int_{\epsilon^2}^{r^2} v |q|^2 e^{-v |q|^2}\,dv .
\]
Its limits give \(1/|q|^2\) as a tempered distribution by domination on Schwartz tests, also after further polynomial multipliers. At separated points the heat Gaussian gives \(G\) and convergence with every derivative as in S:435–451. There is no divergence of a cross term to compensate a vanishing return.

The double curl is closed by commutation of derivatives and divergence free off zero: the right curl of \(G\) has zero divergence in the left vector index and \(\nabla^2 G=0\) there. The same holds on the opposite end. Hence the Taylor responses are already on the shell, including after contraction by a probe on the other end. The radial evaluation in §9 reads their actual coordinates. Differentiating at the second point introduces \((-1)^j\) for its extra \(j\) derivatives, and each end carries its own \(1/j!\). More explicitly the right curl at \(x-y\) is \(\delta_{kb}\partial_l G-\delta_{lb}\partial_k G\), followed by the left curl in \(a,b\). Thus this is exactly the covariance rule of N/FreeFields:58–75, including independence of the auxiliary projection there. Numbered derivative slots cancel the vertex factorials on polynomial expansion, leaving each complete cross pairing once as in N/FreeFields:77–88. This proves the free rule used here.

Fix a nonzero separation \(\xi\). Let \(V\) be a finite direct sum of the curvature Taylor shell spaces through order \(J_0\), complexified. The covariances against *all* ordinary single curvature jet probes at \(\xi\), viewed as response vectors in \(V\) at zero, span \(V\). Indeed suppose a linear probe \(L\) on \(V\) annihilates them. Extend it linearly to raw curvature jets and pull it back through the curl to a polynomial vector symbol \(a(q)\) on a potential leg, one colour at a time. Then \(q\cdot a=0\). The response to each curvature component at variable \(x\ne0\) is real analytic there (derivatives of the rational \(G\)). Every Taylor coefficient at \(\xi\) vanishes. The probes here are ordinary coordinate evaluations on shell jets, which include restrictions of all raw partial derivatives. By connectedness the response vanishes off zero.

As a distribution this response is therefore supported at zero and has polynomial Fourier transform. To recall the short argument, on a compact neighborhood its action on compact tests is bounded by derivatives through some finite order \(m\) by distributional continuity. A test with zero Taylor jet through \(m\) gives zero by multiplying by a shrinking smooth cutoff equal to one near zero: its derivatives through \(m\) after cutoff tend uniformly to zero by Taylor's theorem. Thus the action factors through that jet and is a finite sum of delta derivatives. The Fourier cross formula now implies, up to nonzero constant factors and possible reversal of \(q\),
\[
               q_i a_j-q_j a_i\ \in\ (P_q) \quad\text{for all }i,j .
\]
Indeed the response symbol off zero is the indicated numerator divided by \(P_q\); equality there implies polynomial equality after multiplication.

Here is the divisibility step over \(\mathbb C[q]\). At \(q_1=0\), \(q_2 a_1(0,q')\) is divisible by \(q_2^2+q_3^2+q_4^2\), coprime to \(q_2\). Consequently \(a_1=q_1 f+P_q b_1\) for polynomials \(f,b_1\). The displayed relations and coprimality of \(q_1,P_q\) give \(a_j=q_j f+P_q b_j\) for every \(j\). Transversality yields \(f=-q\cdot b\), so \(a=M b\). This is an equation probe on potentials. It vanishes on every shell jet by the radial potential construction of §9, applied to the finite Taylor sum. Thus \(L=0\), proving the spanning assertion.

In finite dimension finitely many of those probes suffice. For a nonzero homogeneous polynomial of ordinary degree \(k\) on \(V\), some \(k\)-tuple of the response vectors gives a nonzero value of its polarization. Use the product of the corresponding probes as **one** spectator. The free pairing is the polarized value times \(k!\). Average this spectator over the compact group. It is then an allowed invariant polynomial of finite weight bound and the answer is unchanged, since the input is invariant and the pairing equivariant. With two sites only equal ordinary degrees pair, so this detects a selected nonzero degree also in a sum of degrees. Constants are detected by the vacuum. This proof uses no imported free detection or positivity claim.

For each fixed homogeneous input, compare two versions of (29) on any common range of orders and weights. At the first weight where they differ, take the first differing perturbative order there. At horizon equal to this weight, cancel the smaller weights and preceding orders and divide by \(\rho^{w-e}\). The remaining free exterior reading of a polynomial in \(t\) is \(O((1+t)^L e^{-t})\). Hence it vanishes identically. Detection applied coefficientwise gives equality, a contradiction. When comparing a larger construction at a smaller horizon, the omitted higher weights already cost at most the smaller error by their polynomial bounds and the compact bounds on separated spectator readings. Thus the finite constructions are compatible on extension. This proves uniqueness **of the physical polynomials**, without asserting uniqueness of the auxiliary exact completions.

In the notation of R0/MSOrdinaryOPE:20–86, at the reference \(y\) take \(p(w,j,t,x)=p_{w,j}(y-t,x)\) on separated configurations and zero on collisions. The coefficients have finite uniform log degree, since all parameter and Taylor operations above have bounded degree at each fixed order and horizon. They are continuous off diagonals with polynomial bounds on compacta. Equation (29) is precisely the exterior inequality with the given truncation. The empty input uses the unit at weight and order zero and zero elsewhere. For general fields decompose into homogeneous weight components and take the multilinear extension of the sum through the requested horizon at \(t=0\). The grades are intrinsic polynomial grades. Enlarging a common basis cutoff pads the expansion with zeros because the same basis elements appear there and the expansion is unique. A unit insertion acts as 1 since its literal is constant with no positive orders or slots. These facts give multilinearity, the same-input rule and the collision convention. Conversely any valid reader is fixed on homogeneous inputs by the uniqueness just proved, hence on all inputs by multilinearity and the same-input rule. Thus under the explicit basis and lift interfaces this supplies a direct paper derivation of the ordinary exterior determination for the correlation array in the common conventions, including the reference choice of N/PerturbativeMatching/GraphCoefficients:19–33. The proof does not take an interacting determination as input.

## 12. Independent example and checks on the proof

**PROVED • a symmetry test within the admissible class.** At \(0,e_0\) take respectively
\[
       F_{01}\cdot F_{01},\qquad
       F_{01}\cdot[F_{02},F_{03}] .
\]
Here the axes are \(0,1,2,3\). These have heights four and six, grades two and three. The second shell polynomial is nonzero for every group in scope: choose \(Y,Z\) with nonzero bracket and constant two-form components \(F_{02}=Y,\ F_{03}=Z,\ F_{01}=[Y,Z]\). Both polynomials are invariant and the constant two-form shell has no further constraints. At height twice the grade only jets with zero derivatives occur. The radial correspondence on these components is bijective, so no choice of a section through an equation kernel can change the lifted polynomials here. They are finite combinations in the specified basis, with the corresponding covariant curvatures. Their total grade is odd and order three is allowed by slot parity.

For any two exterior axes choose one of \(1,2,3\) missed by both. Reflect that coordinate. The positions and both external gauge components are fixed. The first mark is unchanged and the second negated. The bulk and all the contractions transform covariantly by (1) and the contracted indices in the vertices, treating \(c,c^*\) as scalars. Gaussian completion respects the change on the fixed axes, and the pole projections commute with this fixed linear symmetry. Consequently the component is its own negative at zero external momenta, at **every finite upper length**, by this separate derivation. This is a test with actual invariant inputs. It does not test generic cancellation: replacing the triple by \(F_{01}\cdot[F_{12},F_{20}]\) makes it even under every one of these reflections. For a diagonal exterior component the reflection test then gives no information. Equation (12) still applies to the latter cluster, including order three.

**CHECKED by the author • where the proof could have lost a term.**

* An infinitesimal gauge variation of an interacting marked family must include its coupling-dependent covariant derivatives. This is why §3 uses all-coupling lifts. In the proof for Booked families it is enough to differentiate the averaged product, since averaging the colour array by a right or left translate gives the same array by Haar invariance. The sign of the scalar source uses the negative phase multiplying the negative \(s_g c\). The ordered-pair control below fails when only the sign of the \(cK\) line is reversed.
* At the regulator the proof uses the simultaneous words and levels of the germ, including those needed at a further close. A statement only on the physical four-axis projection could leave an undetected pole in a fresh diagonal. Conversely, setting \(z=0\) before separating (7) collapses all reference exponentials to 1 and the noninteger homogeneity argument fails. Neither move was made.
* The naïve free shift at order three loses a fluctuation interaction (§1). The actual comparison with gauge transport used here is infinitesimal. A local ghost plane wave differentiates to \(i q_\mu\) on a gauge slot and differentiating this family at \(q=0\) tests a constant gauge direction. The exact equation includes the close and bulk terms at the upper boundary. There is no assertion that the finite-length product is strictly unchanged by a background shift.
* For higher weights, testing a free equation-of-motion term against a separated free spectator would give only the lowest-order null test. The step from that to an interacting null is supplied by (21)–(24). Every homogeneous solution used to complete an exact term is auxiliary, and the physical representatives on the right of (29) always use the prescribed lifts. No reconstruction claim rests on those auxiliary kernels.

**CITED • scope of the remaining physical problem.** N/PerturbativeMatching/Correlations:17–71 and N/PerturbativeMatching/OperatorProducts:17–70 compare *measured* correlations and field-valued outputs with finite sums in a running coupling for a common hierarchy and frame. Even (29) is an asymptotic statement in the separation ratio at a fixed formal coefficient. It does not bound the difference of an actual measurement from its perturbative partial sum, its smeared version or its shape derivatives. Establishing such a link to one nontrivial theory is outstanding on the direct route. No result here selects a state, controls all energies, proves a mass, changes a band endpoint, or transfers the comparison to arbitrary schemes. No counterexample was found and no adverse verdict on a line is issued.

## 13. Execution record

**CHECKED by the author.** All supporting files are in `./ym4d-U-2530/`. The output is `./plan-2524-U.md`. No commit, push, posting, account, payment, base replay or numerical experiment. The sandbox-specific local route in the footer was used. The working checkpoint is `checkpoint.md`.

Lean identified version 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. The memory checks immediately before the jobs gave 79 percent free each time (the matching `.memory` files). The commands ran sequentially in the supporting directory.

```sh
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Ward.lean
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Contract.lean
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Reflect.lean
```

Each final invocation exited zero. The 22 theorem declarations have 22 axiom queries. They use kernel reduction and proof terms, including case splitting, simplification and integer arithmetic proofs. No native evaluation or proof holes occur in the sources. What these checks cover follows.

* `Ward.lean` checks the degree, support and low species possibilities, the collection of the reduced ordered-pair coefficient tables, the scale sums, the order-three splits and the integer factor in the quadratic control. It does not derive the tables from the continuum theory.
* `Contract.lean` derives the reduced tables from field replacements on the two ends using opposite momenta and the graded sign. Its tensor products encode \(i^2=-1\), \(q\cdot q=P_q\) and \(M^2=P_q M\) as reduced in §2. The sixth output coordinate counts unsupported nonzero products and must vanish. Reversing the ghost sign breaks the identity on both \(AK\) and \(c c^*\). The other lemmas check the degree, Taylor and rank inequalities. This is a consistency check of the same sign calculation. The independent example uses a different argument.
* `Reflect.lean` checks all axis choices in §12, the insensitivity of the second example and the grade arithmetic. None of the Lean files formalizes the analytic estimates, the Lie and jet arguments, or the full cancellation theorem.

**CHECKED • failures and recovery.** A process-list probe was unavailable. No host identifiers were collected for the record. The first Ward wrapper tried to save the exit code in zsh's read-only `status` after the Lean output had been written. I changed the wrapper variable and reran it. `ward1.log` is byte-identical to `ward.log`. The first Contract attempt had a pattern variable named like a tensor constructor and failed elaboration. The two affected axiom lines in the failed run show Lean's error recovery. I renamed the binder and reran the whole file. The failed run supplies no proof. Its diagnostics are in `contract-error.log`. The optional path for P's local Clay PDF was absent in the staged run folder. The long-goal discussion uses the question supplied by the owner and is labelled ARGUED.

**Failed Contract run only, axiom lines verbatim**

```text
'Contract.derive' depends on axioms: [propext, sorryAx]
'Contract.wrong_ghost' depends on axioms: [propext, sorryAx]
'Contract.q_shift' depends on axioms: [propext, Quot.sound]
'Contract.odd_force' depends on axioms: [propext, Classical.choice, Quot.sound]
'Contract.taylor_cut' depends on axioms: [propext, Classical.choice, Quot.sound]
'Contract.homotopy_decay' depends on axioms: [propext, Classical.choice, Quot.sound]
'Contract.rank_step' depends on axioms: [propext, Quot.sound]
'Contract.short_and_long' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Successful runs, verbatim axiom output from `ward.log`, `contract.log`, and `reflect.log`, respectively**

```text
'Ward.charge_degree' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward.pair_degree' depends on axioms: [propext]
'Ward.changed_support' depends on axioms: [propext]
'Ward.changed_coeff' depends on axioms: [propext]
'Ward.lap_charge' depends on axioms: [propext]
'Ward.low_pairs' depends on axioms: [propext]
'Ward.low_triples' depends on axioms: [propext]
'Ward.scale_table' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward.two_slots' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward.earlier_at_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward.control' does not depend on any axioms
'Contract.derive' depends on axioms: [propext]
'Contract.wrong_ghost' depends on axioms: [propext]
'Contract.q_shift' depends on axioms: [propext, Quot.sound]
'Contract.odd_force' depends on axioms: [propext, Classical.choice, Quot.sound]
'Contract.taylor_cut' depends on axioms: [propext, Classical.choice, Quot.sound]
'Contract.homotopy_decay' depends on axioms: [propext, Classical.choice, Quot.sound]
'Contract.rank_step' depends on axioms: [propext, Quot.sound]
'Contract.short_and_long' depends on axioms: [propext, Classical.choice, Quot.sound]
'Reflect.test' does not depend on any axioms
'Reflect.insensitive' does not depend on any axioms
'Reflect.odd_grade' does not depend on any axioms
```

**ARGUED • review priority.** The most consequential steps for a fresh check are the two-edge interchange at nonzero regulator in §2 and the absence of a free trace in (8). For the extension, check the short boundary in (24) and the rank order in (28). There is no external review of this return included here.

RESULT: PROVED on paper under the stated germ and lift premises that the two-zero-momentum gauge tensor vanishes in the long limit at every finite order for all the specified simple groups, separated clusters and real y, with polynomial times exp(-2s) decay. Weights two and three vanish and the exterior error through weight three is O(poly(t) rho^(4-e)). Sections 8–11 extend the physical exterior determination to every finite horizon in the same formal array. The free-background shortcut fails at order three. One shell wrapper and one Lean elaboration failed and were corrected. All 22 final finite Lean checks pass. The first missing physical step is to control the remainders between measurements of the same nontrivial theory and the converted formal coefficients. Neither identification across arbitrary schemes nor a mass gap is proved.
