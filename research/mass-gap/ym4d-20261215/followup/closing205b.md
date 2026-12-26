# CL205b. Closing the signed heat through ten and a thermal upper through fourteen

26 December 2026 UTC. OpenAI Codex, same-lineage working proof. Use the isotropic four-dimensional pure Wilson SU(2) transfer of [round 204](sources204.md), probability Haar, both spatial half weights, integrated temporal links and all physical sectors. No empirical or framework input. Sections 1–6 interpolate the three-period signed log. Sections 7–11 estimate part of a four-period upper. No independent verification or continuum conclusion. [CY204 §§3–6](cyclic204.md) at 14dbc0c25 uses the doubled pressure and finds the surviving trace square for the three-period log. The calculation below obtains that term by differentiating the closing piece and controls it by observing the endpoints.

## 1. All selections

Take even spatial side $s\ge12$, $V=s^3$, $n\ge2$, $\beta$ large and $b=\log^3(2\beta)/\beta^2$. In the notation of [OE204 §1](ordered204.md), allow labels $e_i\in\{4,6,8,10\}$ without an anchor. Let $B_{J,e}$ extract those powers on $J$ and evaluate the other marks at one. For $A_{J,e}$ replace those evaluations by $D_i^{(12)}=E_i-\sum_e L_{i,e}$. For $l=|J|\ge1$ we obtain
$$
 |\mathbb E B_{J,e}|\le CV(Cb)^l,\qquad
 \sum_{|J|\ge k,e}|\mathbb E A_{J,e}|\le CVe^{-k},\qquad
 K=\sum_{|J|<k,e}\mathbb E A_{J,e}+O(Ve^{-k}),\quad
 k=\lceil A n b\rceil .                                           \tag{1}
$$
Here $A$ is sufficiently large. Indeed a decorated superset of size $l$ occurs at most $2^l$ times in the inversion and there are $4^l\binom nl$ such supersets. This gives a geometric tail. The unspecified marks in the last sum now all have the real twelfth derivative remainder with weight $(1-t)^{11}/11!$. The bound is uniform in lengths, hence covers overlapping windows at $n\sim C_*m\log L$ and $s=mL$. The error per site saves $AC_*mb+o(1)$ powers of $L$ in the volume-first order. The retained signed sum is open.

## 2. Features and sampling

Through degree ten the logarithm of the normalized temporal kernel of [HM204 §2](harmonics204.md) is
$$
 \Phi(x)^t M(z)\Phi(y),\qquad
 M(z)=\sum_{e=4,6,8,10} z^e W_e,\qquad
 d=\dim\Phi\le CV,\quad \|W_e\|\le C .
$$
Use [IE204 (1)–(2)](isolated204.md) through eight. At ten the subtraction is exactly the product of the fourth and sixth coefficients of the kernel. Every disconnected contribution consists of a square and a vertex-disjoint six-cycle by [GM204 (5)](gaussian204.md) and the degree-four minimum per component. Gauge integration factors there. The subtraction cancels it once. The rest consists of connected projected kernels or intersecting products on at most ten links. Use separate translates and finite real bases as in IE. All coordinates are bounded and $\sum_j|\Phi_j(x)-\Phi_j(1)|\le CP(x)$ for the spatial action without coupling. Indeed a spanning tree leaves cycles of length at most ten, contractible here. Each remaining holonomy has squared distance to identity controlled by nearby plaquette actions by sorting steps. Invariance under conjugation kills the first differential at identity. Bounded multiplicity finishes the bound.

For each nonempty subset $S$ break its intervals and take the resulting pieces in cyclic order. A piece $i$ ends just before cut $i$ and starts after the preceding cut, numbering only the cuts of $S$. Independently on each piece use the length-specific Gaussian endpoint fields of [round 204 §2](sources204.md) on this list, with its floor. Conditional on them let the prior be the normalized open piece. Write $\Psi$ for both endpoint lists with $\Phi(1)$ subtracted, counted separately even on one row. The prior satisfies
$$
 \|\mathbb E\operatorname{Cov}_{\rm prior}(\Psi)\|\le C b.
$$
Indeed round 204 (2) and the comparison immediately before (3) bound the sum of the two averaged same-end variance matrices by $CbI$. Cauchy bounds the joint matrix by twice this. That argument uses only the coordinate, translate and action bounds just verified.

Draw $t$ uniformly in $[\beta,2\beta]$ and $\eta=t\Psi_*+\sqrt t\,N$, where $\Psi_*$ comes from a fresh prior sample and $N$ is independent standard normal. Add the row log weights $\eta\cdot\Psi-t\|\Psi\|^2/2$ to the prior. The resulting normalized piece is precisely the posterior. Its mean and covariance for $\Psi$ are $m$ and $\Sigma$. The negative log density derivative of the observation at fixed prior and $t$ is $p=\eta/t-m$. Thus
$$
 \mathbb E p_j f=\mathbb E\partial_{\eta_j} f,\qquad
 \|\mathbb E\Sigma\|\le C b,\qquad
 \|\mathbb E\Sigma^2\|\le C b/\beta .                              \tag{2}
$$
The first identity applies to the smooth moment functions below, which have at most polynomial growth with their derivatives at fixed size. The middle inequality follows from total covariance. For the last, use the Gaussian channel variance derivative, compare Ronit Bustin, Miquel Payaró, Daniel Palomar and Shlomo Shamai [eqs. (52)–(55)](https://arxiv.org/pdf/1203.5638#page=13). Here is a proof. Write $Z(t,\eta)$ for the prior expectation of the exponential tilt, $\varphi_t$ for the centered Gaussian density of covariance $tI$. The observation density is $\varphi_t Z$, $m=\nabla\log Z$ and $\nabla m=\Sigma$. Both $Z$ and $Zm$ solve $(\partial_t+\Delta/2)u=0$. Hence
$$
 (\partial_t+\Delta/2)(Z m m^t)= Z\Sigma^2 .
$$
Differentiate the integral against $\varphi_t$, moving its Laplacian by parts. Bounded input in finite dimension justifies this by Gaussian tails. Total covariance gives $-\partial_t\mathbb E_\eta\Sigma=\mathbb E_\eta\Sigma^2$. Integrate and divide by $\beta$.

All auxiliary draws repeat unchanged on the two and three lifts. The latent sample is used only to draw the observation. Independent resampling across lifts or drawing $\eta$ as centered noise would invalidate the proof. For every finite $q\ge1$, each score has $L^q$ norm at most $\|N_1\|_q/\sqrt\beta$ by conditioning the noise, and every observation coordinate costs at most $C\beta+\sqrt{2\beta}\|N_1\|_q$.

## 3. The interpolation and the formula

Let $X_i,Y_i$ be the last and first lists of piece $i$, **centered in that piece alone** after observation. Put $C_i=\langle Y_i X_i^t\rangle$, $\bar C_i=\mathbb E C_i$, and use $p_i$ for the last-end score coordinates. Write $M_i=M(z_i)$. For the corner $S$ add the prior fields, observation tilts and at each cut the difference
$$
 (X_i-p_i/2)^t M_i Y_{i+1}-\Phi(x_i)^t M_i\Phi(y_{i+1}),            \tag{3}
$$
where $x_i,y_{i+1}$ are the two inner rows. This difference consists solely of row terms and a constant. Use the sum of all these additions multiplied by the subset weights of OE (4), zero for the empty set. At a selected corner these weights isolate exactly $S=J$ through degree ten in each marked variable. At all marks one there is no addition. At any zero mark the kernel factors and the repeated row terms cause the signed log to vanish. There are no odd or second powers. Thus contact, the remainder formula and the physical value $K=\log\operatorname{Tr}R^n+\log\operatorname{Tr}R^{3n}-2\log\operatorname{Tr}R^{2n}$ hold with the actual Perron divisor. All per-period scalars cancel. Positivity and compactness give real analyticity locally at finite size. The auxiliary log additions per period and their fixed-order mark derivatives have $L^q$ bounds $C_{q,h} nV\beta$ at every real point of the cube, uniformly in row readings, for derivative order $h$. Indeed the subset weights have absolute derivative sum at most $24^h$ by factoring over intervals. Use (2), the field bounds and the bounded local lists. Differentiated normalized integrals have finite moments at fixed size. This gives no uniform bound on high derivatives of the signed log.

Writing $[e]$ for extraction on the selected cuts, the identity is
$$
 \mathbb E B_{J,e}=[e]\left\{
 \operatorname{Tr}\prod_{i=1}^l(\bar C_i M_i)
 -\tfrac32\mathbb E\operatorname{Tr}\left[\left(\prod_{i=1}^l C_iM_i\right)^2\right]\right\}.                       \tag{4}
$$
Both traversals of the second trace use the **same** matrices. Its all-eight coefficient uses only $W_4$. At ten there are both orders of four and six. By (2), $\|\bar C_i\|\le C b$ and $\mathbb E C_i^t C_i\preceq C bI/\beta$ by taking a diagonal block of $\mathbb E\Sigma^2$. For any fixed labels,
$\mathbb E\|\prod_i C_iW_{a_i}\|_F^2\le d(C b/\beta)^l$
by independence and successive conditioning. Use Frobenius Cauchy on the two traversals and sum at most $2^l$ pairs. This proves the first bound of (1) from (4).

## 4. One or two uses of each crossing

After removing open normalizations the log joins through the required degrees are exactly $u_i(X_i-p_i/2)^t M_iY_{i+1}$, with temporary scalar counters $u_i$. Each selected cut occurs once or twice by contact and degree. Calculations with the $M_i$ below hold for arbitrary fixed real matrices.

A cut occurring once opens the cycle. Differentiating in its counter gives the cross covariance of the intervening chain contracted with that cut matrix. Indeed one copy uses the joint expectation and both longer circles use products of means, with weights $3-4=-1$. For the open chain eliminate its first join $u(X-p/2)^t M Y$ from the left. At zero it separates a single piece and a suffix. For scalar outer readings $A,B$ the first coefficient of the covariance is $\operatorname{Cov}(A,X)M\operatorname{Cov}(Y,B)$. With $Y$ recentered in the suffix the second coefficient is, summing repeated indices,
$$
 \tfrac12 M_{pa} M_{qb}
 \left[\kappa(A,X_p,X_q)-\operatorname{Cov}(A,X_p)p_q^{\rm score}\right]
 \kappa(B,Y_a,Y_b).                                                \tag{5}
$$
Here $\kappa$ denotes joint cumulants. This is the normalized moment expansion [IE204 (5)–(6)](isolated204.md) with the whole half-score on one side. The suffix mean $\nu$ of its first $Y$ changes (5) only by a term containing $\nu_b\operatorname{Cov}(Y_a,B)$. For a single piece $\nu=0$. For a longer suffix the product vanishes modulo cubes by the argument below. Averaging (5) over the first piece gives zero by (2) since the derivative of $\operatorname{Cov}(A,X_p)$ in its outgoing coordinate $q$ is $\kappa(A,X_p,X_q)$. Successive single uses therefore give the first trace in (4).

For precision, on any open chain the mean of its first $Y$ has **no square-free monomial** in the internal counters, including the constant. At first order in the first join the change is its piece covariance with $X$ applied to $M$ times the next suffix mean. This proves the assertion by induction. Any cumulant spanning the chain is divisible by every internal counter by independence at a break. Their product with this mean vanishes modulo cubes. This also applies in the closing calculation.

## 5. Closing all the double uses

Leave the last join out and denote the resulting normalized chain by $P$, with ends $X=X_l,Y=Y_1$. Write $B=M_l$, $\mu=\langle X\rangle_P$, $\nu=\langle Y\rangle_P$, $C=\operatorname{Cov}_P(Y,X)$. In the coefficient of $u_l^2$ the terms relevant modulo cubes of all internal counters are
$$
 -\tfrac32\operatorname{Tr}[(CB)^2]+\mathcal R(P,B),\qquad
 \mathcal R(P,B)=\tfrac12 B_{pa}B_{qb}\left[
 \kappa_P(X_p,X_q,Y_a,Y_b)+(2\mu_q-p_{l,q})\kappa_P(X_p,Y_a,Y_b)
 \right].                                                         \tag{6}
$$
To verify, center both ends in $P$. The coefficient is half the signed variance of the sum of the joins. Variances of the linear terms cancel by $1+3-4=0$. The mixed linear and bilinear covariance survives only on one copy. Its part containing $\nu$ vanishes by §4. The bilinear variance on one copy contributes the fourth cumulant, the product of endpoint variances and $\operatorname{Tr}[(CB)^2]$. For three copies only three products of endpoint variances remain. Two copies give two products and two reverse contractions $\operatorname{Tr}[(CB)^2]$. Thus the net reverse factor is $(1-4)/2$. In the trace square each $C$ needs every internal counter once. Its corresponding coefficient is $C_1 M_1 C_2\cdots M_{l-1} C_l$ by the first variation in §4.

The coefficient of all internal squares in $\mathbb E\mathcal R$ is zero. For one piece this is (2) applied to the third cumulant, since $\mu=0$. For more pieces put $v=u_{l-1}$, $D=M_{l-1}$ and let $P'$ omit the last piece. Put $Z=X_{l-1}$ and $\lambda=\langle Z\rangle_{P'}-p_{l-1}/2$. Integrate the score $p_{l,q}$ by parts. The derivative of the third cumulant gives precisely the fourth cumulant in (6) and one extra contribution from centering the incoming $Y_l$ in the previous join. Its derivative is $-(C_l)_{jq}$. Thus inside the bracket after averaging we have
$$
 v D_{ij}(C_l)_{jq}\kappa_P(X_p,Y_a,Y_b,Z_i)
       +2\mu_q\kappa_P(X_p,Y_a,Y_b).                               \tag{7}
$$
Centering constants in cumulant arguments disappear, and no other join involves this last piece's data. All three cumulants or means below vanish at $v=0$. Their linear coefficients are
$$
 \begin{aligned}
 [v]\mu_q&=\lambda_iD_{ij}(C_l)_{jq},\\
 [v]\kappa_P(X_p,Y_a,Y_b)&=(DC_l)_{ip}\kappa_{P'}(Z_i,Y_a,Y_b),\\
 [v]\kappa_P(X_p,Y_a,Y_b,Z_j)&=(DC_l)_{ip}\kappa_{P'}(Z_i,Y_a,Y_b,Z_j).
 \end{aligned}
$$
Indeed differentiate the mean of $X_p$ at $v=0$ first, then introduce linear sources on the prefix readings, holding the prescribed coefficients fixed. Substitution in (7) gives exactly $\mathbb E\mathcal R(P',DC_lB)$ after extracting $v^2$ and restoring the prefactor of (6). The new matrix is independent of the prefix data. Induction proves the cancellation and (4).

## 6. Failure tests and scope

Dropping the reverse contractions changes (6) even on one centered fair bit with log join $uXY$. Before score averaging its signed quadratic coefficient is $-5/2$, from $\log(1+\tanh u)+\log(1+\tanh^3 u)-2\log(1+\tanh^2 u)$. The fourth cumulant supplies $-1$ of this. The extra derivative in (7) can contribute. For two fair bits at zero fields, unit scalar joins and identical readings at the two ends of each piece, the coefficient of $v^2$ in its first term is the fourth cumulant $-2$ of the first bit.

The coefficient upper alone allows independent two-state sites with step $P+e^{-j/V} z^{12}(I-P)$, $P$ the fair-bit average. All nonempty selected coefficients vanish. At unit marks their signed heat divided by $V/n$ still tends to $\int_0^\infty H(e^{-x})\,dx>0$ for the $H$ of [round 204 §3](sources204.md), by the same Riemann sum. Replacing $j/V$ by a fixed $a>0$ gives the same vanishing coefficients with heat at most $Ve^{-an}$. These comparisons test the deduction only. The next estimate is the signed sum in (1) below $k$, with logarithmic overlapping windows. Three uses at degree twelve require new terms, including the third lift. A nontrivial total match and full vacuum analysis remain separate.

For a finite algebra check use [the accompanying Python script](closing205b.py). A piece has one bit with mean $m$ uniform on $[-1,1]$ under the auxiliary draw. The field $h=\operatorname{arctanh}m$ then has score $2m$. Expand the traces of the two-step matrix and its second and third powers directly with distinct counters. The predicted mixed coefficients are $(\int(1-m^2)\,dm/2)^2=4/9$ and $-\tfrac32(\int(1-m^2)^2\,dm/2)^2=-32/75$, with both off-diagonal ones zero. The product quadrature integrates polynomials through degree eight in each mean exactly. Each counter contributes at most one power of each mean per use, and each occupied spin at most one more from its probability. A term with total order four has at most eight incident spins in total and at most four per piece. The script detects omission of the score and a changed weight on the second copy. This tests algebra only.

## 7. An upper through fourteen, with a different scalar

Here is a separate construction for the first three uses. It addresses the cubic failure in [CY204 §7](cyclic204.md) by changing both the row normalization and the averaging rule. Take even $s\ge16$. Use
$$
 T=\log Z_n-\tfrac14\log Z_{4n},\qquad
 U=F(T),\qquad F(t)=t+\frac{t^2/2+t^3/6}{1+t^4}.
$$
At unit marks $T=G_n-G_{4n}/4$ in the original Perron units. By log convexity and monotonicity,
$$
 0\le K\le G_n\le\tfrac43 T\le\tfrac43 U,\qquad U\le G_n+1 .
$$
Indeed $0\le t^2/2+t^3/6\le 1+t^4$ for $t\ge0$. The important identity is $F(\log(1+x))=x+O(x^4)$.

Use all labels $4,6,8,10,12,14$ and the complementary $D^{(16)}$. There is a signed average $\mathcal E$ of real positive interpolations with total mass one and total variation at most $\exp(2)$ for which
$$
 |\mathcal E B_{J,e}|\le C V^3(C b)^l,\qquad
 \sum_{|J|\ge k,e}|\mathcal E A_{J,e}|\le C V^3 e^{-k},\qquad
 U(\mathbf1)=\sum_{|J|<k,e}\mathcal E A_{J,e}+O(V^3 e^{-k}).       \tag{8}
$$
The count is now $12^l\binom nl$ including inversion. Raise $A$ in $k=\lceil A n b\rceil$ if necessary. The extra $V^2$ after division by $V$ costs six powers of $L$, absorbed once $A C_* m b>6+\gamma$ for the desired $\gamma>0$. This holds on the stated logarithmic refinement with space first. The remaining signed sum uses the sixteenth derivative at all but fewer than $k$ cuts. No power upper on that sum is assumed.

## 8. Keeping the covariance small in each realization

Use $\Phi,M$ through fourteen. To verify locality, give each individual link degree its own mark before integration. For a monomial supported on two or more vertex-disjoint components set all other link marks to zero. Its restricted kernel factors by the independent vertex integrals, so its coefficient in the logarithm is zero. A connected term has at most fourteen links and bounded local harmonic dimension, including products formed in taking the logarithm. Thus the arguments of §2 apply through fourteen, now with $s\ge16$.

On an open piece let $f(g)$ be its log integral with fields $g$ on both ends coupled to $\Psi$. Use an envelope
$$
  f_*(g)=\max_u\{f(g+u)-\|u\|^2/(2a)\},\qquad a=c_0\beta.
$$
Choose $c_0>0$ sufficiently small. Any maximizer has $u=a\nabla f(g+u)$, hence $|u_j|\le C c_0\beta$. Existence follows from linear growth and the penalty. A measurable choice can be obtained by successively taking the first closed subcube meeting the maximum in a fixed dyadic subdivision of the bounding box. At $H=g+u$, using $u+w$ as competitor gives
$$
 f(H+w)-f(H)-w\cdot\nabla f(H)\le\|w\|^2/(2a).                    \tag{9}
$$
In particular the joint endpoint covariance $S_H=\nabla^2 f(H)$ is at most $a^{-1}I$.

Choose $g$ by maximizing $\mathbb E f_*(g)$ over the same translation-invariant Gaussian laws on the two ends as in §2, the ends independent at this stage. Randomly translate the pair $(g,u)$ together to preserve invariance. Compactness and continuity give a maximum. For any competitor $g'$ independent of the pair, compare at $\sqrt{1-\epsilon}\,g+\sqrt\epsilon\,g'$, keeping the old $u$ in the lower bound. The second order Taylor formula gives
$$
 \mathbb E\operatorname{Tr}(\operatorname{Cov}(g')S_H)
       \le\mathbb E\, g\cdot\nabla f(H)\le C V\log^2(2\beta).         \tag{10}
$$
For the first inequality the linear $g'$ term vanishes and the remainder is $o(\epsilon)$ by bounded third derivatives at each finite size. For the second, in the proof of [round 204 (2)](sources204.md) use half of its small action allowance on $g$ and half on $u$. The latter is bounded pointwise by the action comparison and $C c_0\beta$ per coordinate. The Gaussian tails for $g$ are unchanged after reducing its fixed scale constant. Thus the same end action bound holds at $H$, and applying the bound for $g\cdot\Psi$ gives (10). Choosing the translated top projector for the sum of the two averaged diagonal blocks as in GM (3) gives $\|\mathbb E S_H\|\le C b$, by the same-end estimate and Cauchy.

Add independent smooth noise $h$ in all endpoint coordinates, with product density proportional per coordinate to $\exp[-1/(1-(h_j/w)^2)]$ on $|h_j|<w$ and zero elsewhere, where
$w=c_1\sqrt{\beta/(V\log(2\beta))}$. Let $S$ now denote the joint covariance under the final fields $H+h$. We have
$$
               \|S\|\le C/\beta,\qquad \|\mathbb E S\|\le C b.        \tag{11}
$$
Indeed with $D=\Psi-\nabla f(H)$ the Radon–Nikodym factor is bounded by $\exp(h\cdot D)$ by Jensen. For any unit $v$, bound the new variance by the second moment about the old mean. On $h\cdot D\le1$ this costs at most $\exp(1)v^t S_H v$. On its complement use Hölder with exponents $2,4,4$ on $(v\cdot D)^2,\exp(h\cdot D)$ and the indicator. By (9) their norms are at most $C/a$, $\exp(2\|h\|^2/a)$ and $\exp[-a/(8\|h\|^2)]$. Choose $c_1$ small so their product is $O(\beta^{-2})$. This proves (11).

## 9. Real shifts with a signed second moment

Use independent piece data as before, now with §8 fields. Let $\rho$ be the departing noise density from §8, $p=-\nabla\log\rho$ and $S_X$ the last-end covariance. At each outgoing end set
$$
           D=S_X+pp^t/12+\nabla p/6\succeq0 .
$$
The last term is positive by log concavity of the noise. Use a signed shift $\xi$ with mass $1+\delta$ at zero and mass $-\delta$ on a centered Gaussian of covariance $D/\delta$, $\delta=1/n$. Conditional signed mean is zero and second moment $-D$. Choose one branch per base interval with these signed weights, **reuse the branch for every subset containing the interval**, and draw the corresponding noises conditionally, independently by piece at each corner. Thus the full variation is at most $(1+2/n)^n$ and each fixed corner has the required product rule. Every auxiliary variable repeats exactly on all lifts. The laws within each branch have finite moments. The coordinate $L^q$ costs of $p$ and the diagonal of $\nabla p$ are at most $C_q/w$ and $C_q/w^2$ by the bump density. On the Gaussian branch, averaging also over the fields, each coordinate of $\xi$ has $L^q$ cost at most $C_q\sqrt n(\beta^{-1/2}+w^{-1})$. These costs can grow with volume.

At subset $J$ install the §8 fields and write $X_i,Y_i$ centered as before. Put $L_i=X_i-p_i/2+\xi_i$. To the log of the temporal kernel add
$$
 L_i^tM_i Y_{i+1}-\Phi(x_i)^t M_i\Phi(y_{i+1})
      -\log\left\langle\exp(L_i^t M_iY_{i+1})\right\rangle_{i+1}.    \tag{12}
$$
In the last term integrate an independent right piece holding the argument $L_i$ fixed, even for a self-crossing. These are row terms and a scalar. Use the subset weights with powers sixteen. The cut and endpoint properties of §3 hold. Real derivatives at fixed size have finite moments since the normalizing log derivatives are cumulants of bounded readings with coefficients polynomially bounded in the shifts. This assertion includes no volume-uniform derivative bound.

## 10. The third use

Compute at a fixed corner modulo $z_i^{16}$ separately. Equation (12) gives a kernel with right integral one to these orders. In constants and mean-zero functions it is block upper triangular with first diagonal entry one. Call the lower block $N_i$ and $N=\prod_i N_i$. The coefficient matrices have finite rank since all terms through these orders are polynomials in finitely many readings. The partition traces after cancelling the open factors are $1+\operatorname{Tr}N$ and $1+\operatorname{Tr}N^4$. Each $N_i$ starts in degree four, so the latter trace correction vanishes. Consequently $U=\operatorname{Tr}N$ at these orders.

Use the Appell polynomials of the entering list, defined here by
$$
  \frac{\exp(t\cdot Y)}{\langle\exp(t\cdot Y)\rangle}
       =\sum_{r\ge0}\mathcal A_r(Y)[t^{\otimes r}]/r! .
$$
Compare Bao Quoc Ta [Definition 2.1](https://arxiv.org/pdf/1311.4999#page=3) for the generating-function convention. The coefficient of $r$ uses of the crossing pairs the outgoing $L^{\otimes r}$ with the next incoming $\mathcal A_r/r!$ via $M^{\otimes r}$. The outgoing constant part disappears in the compression. At each piece the contraction from $r$ incoming to $k$ outgoing factors uses $\langle\mathcal A_r(Y)L^{\otimes k}\rangle/k!$ with the factorial assigned to the outgoing edge. Since $\langle\mathcal A_r\rangle=0$ for $r>0$, no extra centering is needed.

We claim after averaging that these contractions vanish for $1\le r<k\le3$ and the diagonal is $\mathbb E\,\operatorname{Sym}^r C$ where $C=\langle Y X^t\rangle$ and $\operatorname{Sym}^r$ is restriction of the tensor power to symmetric tensors. To prove it, use outgoing variable $s$ (local to this calculation) and incoming $t$. Let $f(h,t)$ denote the piece log integral as a function of outgoing noise $h$ with extra incoming source $t$ on the raw list, all other fields held fixed. Put $g(h)=f(h,t)-f(h,0)$ and $\partial=s\cdot\nabla_h$. The generating function for the contraction before integration over $h$, keeping positive powers of $t$, is
$$
 \left(1+\frac{\partial\rho}{2\rho}
           +\frac{\partial^2\rho}{12\rho}+O(|s|^3)\right)
                 \{\exp[g(h+s)-g(h)]-1\}.                           \tag{13}
$$
Indeed the first factor is the signed moment generating function of $L$ on the single piece. Its quadratic term is $s^t(S_X+pp^t/4-D)s/2$, exactly the displayed coefficient. The ratio of the joint moment generating function to the product of its marginals gives the exponential difference. All generating functions involving the shift can be read as finite Taylor polynomials before averaging.

Put $d=g(h+s)-g(h)$. After multiplying by the first factor in (13) and integrating against $\rho$, the contributions through cubic from $d,d^2,d^3$ equal respectively the integrals of $\partial g,(\partial g)^2,(\partial g)^3$. For the first, the second-order terms cancel by one integration by parts and at third order the coefficients are $1/6-1/4+1/12=0$. For the second, the cubic correction is the integral of $\partial(\rho(\partial g)^2)/2$, zero. The third needs no correction. The bump vanishes with all derivatives at its boundary. Thus the homogeneous degree $k$ in $s$ after averaging is $\mathbb E(\partial g)^k/k!$. Since $\partial g=t^t C s+O(|t|^2)$ this proves the claim by polarization, including the incoming factorial.

Around the cycle every surviving order must therefore be equal. Independence gives
$$
 \mathcal E B_{J,e}
   =[e]\sum_{r=1}^3\operatorname{Tr}\prod_i
             \left[(\mathbb E\,\operatorname{Sym}^r C_i)
                                      \operatorname{Sym}^r M_i\right].\tag{14}
$$
For $r=1$ the covariance norm after averaging is bounded by $Cb$ from (11). For $r=2,3$ even the pointwise norm of the tensor power is bounded by $(C/\beta)^r\le Cb$. The dimension is at most $d^3$. Every coefficient of a crossing factor has bounded norm by the finite convolution of at most three lists. This proves (8).

## 11. Tests of the third-use rule

For the bit in §6, $p=2m$, $p'=2(1-m^2)$ and $D=4/3-m^2$. Direct series division in the normalized one-step matrix gives the trace through cubic after signed averaging. The expected coefficients from (14) are $1,2/3,8/15,16/35$, the integrals of $(1-m^2)^j$ for $0\le j\le3$. The accompanying script uses a signed three-point rule matching the first two shift moments. Higher moments cannot enter through cubic since a positive entering degree already requires one outgoing power in (13). The finite test detects setting the variance correction to zero. A second test takes two independent bits $x,y$, with incoming reading $2(x+y)-xy$ and outgoing direction $x+2y$. The six local contractions with $1\le r\le k\le3$ are compared to the corresponding powers of their directly computed covariance on the diagonal and zero above it. Each mean has degree at most seven in the integrands, including the spin probabilities. Omitting the mixed product from the squared score fails this test. These bit calculations check signs, without establishing a Wilson estimate by computation.

For the slow comparison of §6 take $z^{16}$. Every selection in (8) is zero, yet $U/V$ has order $1/n$ because $3G_n/4\le T\le U\le G_n+1$. The fixed-energy control gives exponentially small $U/V$ by $F(t)\le C t$ for $t\ge0$. The signed sum below $k$ remains necessary.

### A fourth use on a Wilson row

There is an actual nonzero transition if the first factor in (13) is continued with the Bernoulli coefficient of order three, zero. This choice still cancels the linear difference $d$ at fourth order by parts, since $1/24-1/12+1/24=0$. Only the formal coefficient is needed here. With primes denoting differentiation along the chosen outgoing field direction, the fourth-order term from $d^2$ integrates to
$$
 \int\left\{
  \rho[(g'')^2/4+g'g'''/3]
  +\rho' g'g''/2 +\rho''(g')^2/12\right\}
       =-\tfrac1{12}\int\rho(g'')^2
$$
by moving both derivatives back. Hence the contraction from two incoming to four outgoing factors, evaluated on repeated scalar directions, is $-\mathbb E\kappa(Y,X,X)^2/12$. Here $X$ and $Y$ are the outgoing and incoming scalar readings. The incoming factorial cancels the $1/2$ from the exponential. Powers $d^3,d^4$ start at incoming degree at least three.

Now take a one-row Wilson piece with both directions the same fundamental square trace. Fix all fields other than the chosen outgoing scalar component. As a function of that component the mean trace is real analytic and bounded. Its first derivative is the variance, strictly positive at every finite field by full support and nonconstancy of the trace. Thus its second derivative, the third cumulant, cannot vanish identically on any open interval. The bump density gives a strictly negative contraction. On the bit example with uniform mean, the same expression is $-8/315$. This defeats triangularity for the displayed continuation at degree sixteen. It leaves other choices of moments, cancellations around an entire circuit and the underlying Wilson pressure open.
