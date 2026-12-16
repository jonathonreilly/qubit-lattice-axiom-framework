# DA33. Summed Ward divergence and a quadratic action estimate

16 December 2026 UTC. Working derivation for the ordinary isotropic SU(2) Wilson law. Same-family, conditional on the unseeded inputs specified below. Let $\lambda=\sqrt\beta$, $J=\log(2\lambda)$, and let $\lesssim$ permit absolute constants and fixed powers of $J$. Take $R$ the dyadic ceiling of $\lambda^{5/8}$ and even periods at least $1024R$, including the stationary infinite-time cylinder by taking the time limit last at each fixed spatial cutoff. The action is $\beta H$ with $H=\sum_p(1-\operatorname{Re} U_p)$. All expectations use its one normalized law and probability Haar.

Write $B_p=\beta(1-\operatorname{Re} U_p)$, and $P=dd^*\Delta^{-1}$ on infinite-lattice real two-forms. In the conventions of [QW21](matching21.md), [M19](match19.md) and [its refinement](refine19.md), we obtain
$$
 |\mathbb E B_p-3/4|\lesssim\lambda^{-5/4},\qquad
 \left|\operatorname{Cov}(B_p,B_j)-\tfrac32 P_{pj}^2\right|
 \lesssim\lambda^{-5/4},\quad |p-j|_\infty\le R/8.              \tag{DA33.1}
$$
The displacement is in a common lift and either orientation may be used. A second consequence is an estimate on the **actual** conditional mean of an action insertion given its exterior. No pressure saturation or choice of a matched coupling enters (DA33.1).

Use the elementary moment, sorting, cube and annulus arguments of [W10](ward10.md), [W11](signed11.md), [M12](mixed12.md), [V14](plaquette14.md), [H17](heat17.md), [N17](norm17.md) and [TS33 §2](tensors33.md). In particular V14.3 is needed at $R$, and the proof of TS33's first planar fourth-moment estimate at $u$ the dyadic ceiling of $\sqrt\lambda$. These estimates are used on embedded ordinary patches as in [L30 §3](lift30.md) and V14 §2. All rectangles for the reflections are shorter than half the relevant periods. We do not rotate unequal periods as a symmetry. No corresponding input on a center-projected measure is assumed.

### The fourth moment used here

The reader found the following sharpening of the two-cut recurrence [M12](mixed12.md). For a rectangle with sides $l_1,l_2$ strictly below the corresponding half-periods,
$$
 \|1-W(l_1,l_2)\|_4 \le C(l_1 l_2)^{11/18}/\lambda .               \tag{DA33.R}
$$
We include the proof because the fractional gain matters. Fix the first length. Write $A=A_n$ for the fourth chord moment at second length $n$ and $J_0=J_n$ for the mixed moment of adjacent squared chords of length $n$, as in M12. Write $B=A_{2n}$ and $H_0=J_{2n}$, initially with $4n$ less than the second half-period. Use the conditional iid increments $U,V$ in [R12](reflection12.md) from the two halves at the cuts through $n$ and its antipode. The conditional second moment and mean are $b_2,h$. Set
$$
 D=b_2-2h\cdot V,\qquad W_0=|V|^2,\qquad r=\mathbb E[D W_0].
$$
Then $\mathbb E D^2\le J_0$, $\mathbb E W_0^2=A$. Indeed the conditional correction in $\mathbb E D^2$ is at most $-4b_2|h|^2+4b_2|h|^2$. The exact R12.2 expansion with $c_3=\mathbb E[|V|^2 V\mid\text{cuts}]$ gives
$$
 B\le 2A+6J_0-8\mathbb E[c_3\cdot h]=2A+2J_0+4r .
$$
For the mixed moment, project the chord squared from $0$ to $2n$ onto the forward half including the cuts. It becomes $D+W_0$. Pair $D-W_0/4$ by Cauchy with the next squared chord from $2n$ to $4n$. For the remaining $5W_0/4$ change cuts to $2n$ and its antipode. The two conditional means then have squared norms $J_0$ and $H_0$ by reflection on each length and translation, exactly as in M12.3. Thus
$$
 H_0\le \tfrac54\sqrt{J_0H_0}+\sqrt{B(J_0-r/2+A/16)}
 \le H_0/4+25J_0/16+B/8+2J_0-r+A/8 .
$$
Multiply through by eight and add $B$ after collecting the terms in $H_0$. Inserting the bound on $2B$ cancels $r$.
$$
 B+6H_0\le 5A+(65/2)J_0\le (65/12)(A+6J_0).
$$
Start from $A_1+6J_1\le 7A_1$. A last doubling where only $2n$ fits uses $B\le4(A+J_0)$ by R12.2. Thus the dyadic fourth norm grows at most like $n^{11/18}$ since $(65/12)^9<2^{22}$. Partition a general length into distinct dyadic lengths, add chord norms by Minkowski, then repeat in the first axis and use H17.3. All conditional laws in the argument use the original two cuts for their own direction. The mixed terms before and after the cut change cannot be treated as independent.

Boundary loops and tree discrepancy loops at scale $l$ inherit the fourth norm $\lesssim l^{11/9}/\lambda$ by sorting, since powers $11/18$ of the segment lengths on each geometric path sum to $O(l^{11/18})$. This replaces the $5/4$ square-side power in the TS33 planar calculation. The eighth norm costs $\lesssim l^{1+11/18}/\lambda$ by interpolation with the elementary-swap bound at order $16J$, losing only a log factor on these polynomial scales. The scaled product error at a square merge is therefore $\lesssim l^{29/9}/\lambda$, summable over the four-child recursion.

## 1. Price the whole vector field

Let $X_i$ denote the three invariant unit derivatives at each link, with the index ranging over all links and colors. Use one common convention, $X_i U_e=\xi_i U_e$ on its own link. For a smooth real field of coefficients $a=(a_i)$ let
$$
 \delta a=\lambda^{-1}\sum_i X_i^*a_i,\qquad
 X_i^*=-X_i+\beta X_i H
$$
in the actual measure. Then
$$
 \|\delta a\|_2^2\le C\mathbb E\left[\sum_i |a_i|^2+
            \lambda^{-2}\sum_{i,j}|X_i a_j|^2\right].             \tag{DA33.2}
$$
Indeed move one adjoint onto the second factor and commute $X_i$ through $X_j^*$. The exact expression is
$$
 \mathbb E\sum_{i,j}\left[
 a_i a_j X_i X_j H+
 \lambda^{-2}\big((X_j a_i)(X_i a_j)-a_i[X_i,X_j]a_j\big)\right].
$$
Each row and column of the second derivative of $H$ has bounded absolute sum, since only incident faces contribute. Lie brackets are bounded linear combinations on a single link. Two Cauchy inequalities prove (DA33.2). The estimate is an upper bound for a divergence. It requires no positive lower Hessian and implies no Poincaré inequality.

## 2. The residual and the two trees

Take the outer tree $G$ of QW21, side $64R$, with the deterministic offset $-\lfloor64R/3\rfloor$ from the chosen face $p$ in each coordinate. Put $F_x=\lambda\operatorname{Im}(G_x U_x G_x^{-1})$ for a face based at $x$, suppressing orientations. In one unit color $\xi$ use the outer singleton test with cutoff $R$,
$$
 X=\xi\cdot F_p,\quad Y=\lambda D_{h\xi}H,\quad A=X-Y,\quad
 \mathcal L=D_{h\xi}/\lambda,\quad h=\chi_R d^*\Delta^{-1}\delta_p .
$$
The symbol $X$ here is a scalar reading, distinct from the invariant derivatives $X_i$ above. Set $K(y)=(1+|y|_\infty)^{-3}$. In a fixed neighborhood of $x$ let $s_x$ be the largest required common dyadic side, as in W11, enlarging it for all bounded local words used there. For $r\le C R$ around $p$, $s_x\le C r$ at distances at most $r$, $r\ge1$, by the offset. At spacing $l$ at most $C(r^4/l+r^3)$ such sites are near seams. Consequently for $a>1$,
$$
 \sum_{|x-p|\le r}s_x^a\lesssim r^{3+a},\qquad
 \sum_{|x-p|\le C R} K(x-p)s_x^a\lesssim R^a.                     \tag{DA33.3}
$$
The same bounds hold for $a=1$ with an extra logarithm included. Neighborhoods and these sums are taken within the patch where the local words exist.

By W11.4 before expectation and V14.3, the second norm of $A$ is bounded by
$$
 C J^C(R^{-1}+\sqrt R/\lambda+R/\lambda^2)
       +\left\|\sum_x w_x\, b_x\cdot F_x\right\|_2,             \tag{DA33.4}
$$
where there may be a bounded sum of terms for each $x$, $|w_x|\le C K(x-p)$ on a radius $O(R)$ set. The real-part errors in the cube expansion have second norm $O(\lambda^{-2})$ per unit weight by H17.3. The two coefficient types are
$$
 b_x=(\operatorname{Ad}_V-I)c,\qquad
 b_x=\operatorname{Ad}_V(c\times\operatorname{Im} U),
$$
up to signs. Here $c$ is a deterministic unit vector, $V$ a short product of outer framed links, and $U$ a short product of rooted faces, possibly conjugated by such words. At the identity $b_x=0$. In particular
$$
 \|b_x\|_2\lesssim s_x/\lambda,\quad
 \|b_x\|_4\lesssim s_x^{11/9}/\lambda                              \tag{DA33.5}
$$
by W10.6, (DA33.R) and geometric path sorting. The unscaled gradient in all invariant link directions satisfies
$$
 |\nabla b_x|_{\rm HS}\le C\sqrt{s_x}+C\sqrt R\,\Delta_x .
                                                                    \tag{DA33.6}
$$
Here $\Delta_x$ is the sum of deviations of the finitely many framed links and faces from identity in these words. Indeed internal suffixes after the shared prefix contain $O(s_x)$ links with bounded multiplicities. A derivative on the common prefix conjugates all words, and a commutator with a unit quaternion is bounded by twice its deviation. There are $O(R)$ links on that prefix. The random variable $\Delta_x$ obeys the two bounds in (DA33.5).

For each $x$ separately choose an inner singleton tree $P^x$ with the same offset convention relative to $x$ at scale $u$, of side $64u$. Denote the face in that tree by $F^x_x$. Rotate $b_x$ into this frame, giving
$$
 c_x=\operatorname{Ad}_{P^x_x G_x^{-1}} b_x,\qquad
 b_x\cdot F_x=c_x\cdot F^x_x .
$$
No random rotation is discarded. In its own tree write each inner color as $F^x_{x,\alpha}=Y^x_\alpha+A^x_\alpha$ with the same construction at cutoff $u$. We need
$$
 \|A^x_\alpha\|_4\lesssim u^{-7/9}+u^{11/9}/\lambda
                         \lesssim \lambda^{-7/18}.                \tag{DA33.7}
$$
Use the first planar bound and the transport calculation of TS33 §2 at scale $u$ with the exponents from (DA33.R). Explicitly the annular residual has size $O(u^{-4})$ and differences $O(u^{-5})$. For dyadic squares of side $l\le u$ the fourth norm of the scaled field sum is $\lesssim l^{11/9}+l^{29/9}/\lambda$ there. Multiply by $O(lu^{-5})$ for each of $O(u^4/l^2)$ squares at that scale and sum. The transport term uses (DA33.5) in the inner tree, interpolated from the fourth norm and boundedness to order $4/(1-1/J)$, with an elementary scaled face in order $4J$. Its weighted sum costs $\lesssim u^{11/9}/\lambda$ by (DA33.3). The real errors are smaller. This step uses a separate norm for each inner tree and no independence.

The part of (DA33.4) involving $A^x_\alpha$ now costs at most
$$
 C J^C R^{11/9}\lambda^{-1}\lambda^{-7/18}
          \lesssim\lambda^{-5/8}                              \tag{DA33.8}
$$
by two fourth norms. The score part requires an estimate after summing.

## 3. The summed score and its derivative

Write $D^x_\alpha$ for the inner singleton vector field, with invariant coefficients $d^x_{\alpha,i}$, and $\mathcal L^x_\alpha=D^x_\alpha/\lambda$. Thus its coefficient at a link with tail $y$ is the scalar potential there times $\operatorname{Ad}_{(P_y^x)^{-1}} e_\alpha$. The Haar divergence vanishes for this tree. Put
$$
 a_i=\sum_{x,\alpha}w_x c_{x,\alpha}d^x_{\alpha,i}.
$$
The exact product rule is
$$
 \sum_{x,\alpha} w_x c_{x,\alpha}Y^x_\alpha
       =\delta a+\sum_{x,\alpha} w_x\mathcal L^x_\alpha c_{x,\alpha}.
                                                                    \tag{DA33.9}
$$
In particular replacing a fixed color by a field-dependent color without differentiating it would not justify this equality.

For a link at $y$ we have $|d^x_{\alpha,i}|\le C K(y-x)$ on its support and $|\nabla d^x_{\alpha,i}|\le C\sqrt u K(y-x)$ by path length. Differentiating the rotation in $c_x$ costs at most $C\sqrt R |b_x|$ in gradient norm. Using (DA33.5–6) and $R\le\lambda$, we get
$$
 \|a_i\|_2+\lambda^{-1}\||\nabla a_i|\|_2
   \lesssim\lambda^{-1}\sum_x K(x-p)s_x K(y-x).
$$
Take the last kernel truncated at $O(u)$, as allowed by the inner support, and the first at $O(R)$. Young's inequality with exponents $4/3,4/3,2$ gives, by (DA33.2),
$$
 \|\delta a\|_2\lesssim R^{1/4}/\lambda .                         \tag{DA33.10}
$$
Indeed the second kernel's $4/3$ norm costs only a logarithm, and the first weighted kernel has $4/3$ power sum $\lesssim\sum_{r\ {\rm dyadic}\le C R}r^{-4}r^{3+4/3}\lesssim R^{1/3}$ by (DA33.3). Lifts to the cover are legitimate for these supports. The estimate is for a **single** divergence of a sum. Bounding each score separately by its absolute size would lose the convolution.

Here is the matched-color check for the final term in (DA33.9). Fix $x,\alpha$ and abbreviate
$$
 D=D^x_\alpha,\qquad
 \eta_y=\operatorname{Ad}_{G_y(P_y^x)^{-1}} e_\alpha,\qquad
 c_{x,\alpha}=b_x\cdot\eta_x.
$$
Only take $\eta_y$ at $x$ and at tails of varied links in the outer paths. A monotone path has at most $O(l)$ links in a ball of radius $l\ge1$, so the sum of $K(y-x)$ along such a path is bounded by an absolute constant. In particular $|D\eta_x|\le C$. For an outer framed link $V_e=G_v U_eG_{v'}^{-1}$ near $x$, $D V_e$ equals
$$
 A_v V_e-V_e A_{v'}+h_e^x\eta_v V_e,\qquad
 A_z=\sum_{f\in{\rm path}_G(z)} h_f^x\eta_{\rm tail(f)} ,
$$
omitting terms with zero coefficient. The shared prefix of the outer paths enters by a commutator of size at most $C|1-V_e|$. In the remaining suffixes and the direct term all tails $y$ are within $C s_x$ of $x$ and share an outer cell of side $O(s_x)$ with $x$. For nonzero coefficients $y$ is also within the inner patch, with $|y-x|\le C u$. By the seam-avoiding inner offset $y,x$ share an inner cell of side $O(s_x)$ as well.

Consequently $\|\eta_y-\eta_x\|_2\lesssim s_x^2/\lambda$. To see this, the relative transport is controlled by the loop comparing the two paths between $x$ and $y$ through their respective common ancestors. Delete both common prefixes. The loop has length $O(s_x)$ and lies in a box of that order. Sorting its unit steps takes $O(s_x^2)$ elementary swaps, each costing $O(1/\lambda)$ in second norm. Conjugations do not affect that cost. The adjoint action is Lipschitz on unit quaternions. This crude bound suffices.

Thus $D V_e$ is a bounded scalar multiple of $\eta_x$ up to second-norm error $\lesssim s_x^2/\lambda$. In this first-order comparison one can set all undifferentiated local links to identity at additional second-norm cost $\lesssim s_x/\lambda$, because the derivative is pointwise bounded. Inverses change the sign at identity. At identity the derivative of either coefficient type in §2 along such variations is perpendicular to $\eta_x$, by the cross product in the second type and the infinitesimal adjoint rotation in the first. This uses the pointwise direction $\eta_x$ and makes no independence claim about it. The other term $b_x\cdot D\eta_x$ costs $O(s_x/\lambda)$ in second norm. We conclude
$$
 \|\mathcal L^x_\alpha c_{x,\alpha}\|_2\lesssim s_x^2/\lambda^2,
 \qquad
 \left\|\sum_{x,\alpha}w_x\mathcal L^x_\alpha c_{x,\alpha}\right\|_2
       \lesssim R^2/\lambda^2.                                   \tag{DA33.11}
$$
This last cost would have been $O(R/\lambda)$ using just a bounded first derivative before division by $\lambda$, too large at the chosen scale.

Combining (DA33.4), (DA33.8), (DA33.10–11) gives $\|A\|_2\lesssim\lambda^{-5/8}$. Apply the exact quadratic identity QW21.1,
$$
 \mathbb E X^2=1/2-a_R+\mathbb E A^2+\mathbb E D_0,\quad
 a_R\le C R^{-4},\quad D_0=\mathcal L(2X-Y)-(1/2-a_R).
$$
Here $\mathbb E|D_0|\lesssim\lambda^{-2}$ by QW21.9–10 and the deterministic offset. Sum over three colors and use $B_p=|F_p|^2/2+B_p^2/(2\beta)$ and the elementary moments. This proves the first part of (DA33.1) separately for every orientation. Moreover for **any** exterior sigma field $\mathcal E$ generated outside the active outer links, the same conditional identity and contraction in first norm give
$$
 \left\|\mathbb E[B_p\mid\mathcal E]-3/4\right\|_1
       \lesssim\lambda^{-5/4}.                                  \tag{DA33.12}
$$
This is averaged in the actual exterior. It gives no supremum over exterior values.

## 4. Two arbitrary action insertions

Work in one common tree of side $64R$, both faces well inside, with cutoff $R$ on each row. Write $i,j$ now for face-color indices, $X_i,Y_i,A_i,\mathcal L_i$ for the respective scalars and $\Sigma_{ij}$ for $P$ times the color identity. All following rows use this one tree. Choose its offset with
$$
 s_i+s_j\lesssim 1,\qquad
 \sum_z(K(z-i)^2+K(z-j)^2)s_z^2\lesssim R .                       \tag{DA33.13}
$$
Indeed average over consecutive offsets over a range $8R$ as in V14.2. A seam of spacing $l$ has probability $O(1/l)$ in each fixed neighborhood. Thus the expected side is logarithmic, the expected squared side is $O(R)$ and $\sum K^2$ is bounded. A single offset works by averaging the sum of the normalized nonnegative costs. This is a deterministic choice before drawing links.

For a same-color pair define the polarized discrepancy
$$
 D_{ij}=\mathcal L_i X_j+\mathcal L_j X_i-\mathcal L_i Y_j
       -(\langle dh_i,\delta_j\rangle+
         \langle dh_j,\delta_i\rangle-\langle dh_i,dh_j\rangle).
$$
The deterministic parentheses equal $\Sigma_{ij}+O(R^{-4})$, since $dh_i$ agrees with $P\delta_i$ near both faces and the two $\ell^2$ tails have size $O(R^{-2})$ each. The same-color variations commute: in a given frame all infinitesimal prefix sums are parallel to that one color, so differentiating a second generator in the original link coordinates gives zero and the onsite bracket vanishes. Alternatively polarize the second variation symmetrically, using $\mathbb E\mathcal L_iY_j=\mathbb E Y_i Y_j$. QW21.9–10 and (DA33.13) imply $\mathbb E|D_{ij}|\lesssim R/\lambda^2$. Indeed every marked insertion error has a quadratic local deviation, and the mixed action Hessian has a product of the two potentials times a quadratic local deviation, bounded by the two squares. These estimates include $i=j$. All $D_{ij}$ are bounded pointwise by a constant by the square summability of the potentials and the same-color cancellation of the prefix. The individual same-color $\mathcal L_i X_j$ differ from $\Sigma_{ij}$ by $O_{\log}(\lambda^{-2})$ in first norm.

The unconditioned mean in §3 applies in any root frame by invariance of the color law and of the face length. Specifically global conjugation gives $\mathbb E X_i^2=\mathbb E|F_i|^2/3$, within $O_{\log}(\lambda^{-5/4})$ of $1/2$. Applying the quadratic identity now in the common tree gives
$$
 \|A_i\|_2+\|A_j\|_2\lesssim\lambda^{-5/8},\qquad
 |\mathbb E X_i X_j-\Sigma_{ij}|\lesssim\lambda^{-5/4}.          \tag{DA33.14}
$$
For the second claim expand $\mathbb E A_i A_j$ and use the polarized identity above and Cauchy. Different colors have zero covariance by global rotation. In particular for the same color $\mathbb E A_i X_j=\mathbb E X_i X_j-\mathbb E\mathcal L_i X_j$ has the improved order $\lambda^{-5/4}$.

We give details of the mixed-color term since the same-color Hessian estimate does not cover it. Write $M_{ij}=\mathcal L_i X_j-\Sigma_{ij}$. In either color configuration it has second norm $\lesssim\lambda^{-1}$, by local link insertion at $j$ and the frame commutator with $F_j$ divided by $\lambda$. In this common tree the path coefficient of that commutator is a deterministic signed sum of $h_i$ over the path to $j$, hence bounded. We claim
$$
 |\mathbb E X_i X_j M_{ij}|\lesssim\lambda^{-5/4}.               \tag{DA33.15}
$$
Expand the four local link words in the direct insertion around identity. Every first-order term is a bounded linear combination of imaginary link deviations, since a real deviation is quadratic. All second and higher order errors have second norm $\lesssim\lambda^{-2}$ by M12.2 and (DA33.13). By the signed unit-swap sorting of N17.3 each imaginary link deviation can be replaced by $\lambda^{-1}$ times a linear combination of $O_{\log}(1)$ rooted elementary faces in the local cell at $j$, with second-norm error $\lesssim\lambda^{-2}$. Every swapped plaquette has all four vertices inside the small common cell of the original edge, even if an enlarged neighborhood would meet its exterior. This calculation uses only the cell suffixes and H17.3, so its local estimate in that cell does not require $R$ to be of order $\sqrt\lambda$. The commutator already has this linear form. Thus it suffices to bound third moments $\mathbb E X_i X_j X_z$ with $z$ in that cell. Apply the single row $i$ to $X_j X_z$. The two constant derivative terms have zero expectation by color symmetry. The derivative errors at $j,z$ have second norms $\lesssim\lambda^{-1}$ by the local cell size and the bounded path sum, and the remaining product with $A_i$ costs $\lesssim\lambda^{-5/8}$ by (DA33.14) and fourth moments. This proves (DA33.15), with room in the powers.

Finally multiply $X_i^2=A_i^2+Y_i(2X_i-Y_i)$ by $X_j^2$ and integrate the score. Subtracting the product of means yields exactly
$$
 \operatorname{Cov}(X_i^2,X_j^2)=
 \operatorname{Cov}(A_i^2+D_{ii},X_j^2)
    +2\mathbb E[(X_i+A_i)X_j(\Sigma_{ij}+M_{ij})].               \tag{DA33.16}
$$
The first covariance is $\lesssim\lambda^{-5/4}$. Use (DA33.14) and the first-norm discrepancy bound, retaining the same orders up to logs when multiplying by $X_j^2$. Indeed $A_i^2$ and $D_{ii}$ have deterministic polynomial bounds, so interpolate the stated first norms with those bounds to order $J/(J-1)$ and use the $2J$ elementary moment. Similarly the second-norm envelope for $M_{ij}$ persists to order $2J/(J-1)$ up to logs. Thus $\mathbb E A_i X_j M_{ij}$ costs $\lesssim\lambda^{-5/8-1}$. Apply (DA33.14–15) to the rest. Only the same-color case has $\Sigma_{ij}\ne0$. This gives $2\Sigma_{ij}^2$ up to the claimed error. Sum over the nine color pairs with factor $1/4$ and convert to the action by H17.3. This proves (DA33.1).

## 5. Scope and next calculation

At equal periods M19.5 now holds with exponent $5/4$ for these cube actions and comparison radius $R/16$, with constants enlarged for the bounded shifts. The argument also works on the indicated rectangles and the stationary cylinder. For example, in the one-plaquette action calculation [V14 §4](plaquette14.md), the error after rescaling the two-point function by a length $l$ to the eighth power tends to zero for $l\to\infty$, $l\le\lambda^{5/32-\kappa}$ for fixed $\kappa>0$. The same Laplace argument then applies to that action mark. There is no corresponding claim here for the sinc mark. The power is still microscopic compared to exponential matching lengths. The massless three-color Gaussian with covariance $P$ gives the leading covariance exactly and has no positive edge.

Next use the mean and cube estimate in an actual stationary, zero-frequency inverse-moment bound. Its cost must include the true cut normalization, and the derivative of the pressure error cannot be taken pointwise. The residual obstacle for arbitrary signed tests is a coherent scalar term. This does not establish any physical tuning, nontrivial limit, unique vacuum or mass gap.

The lead derived the summed divergence and the action covariance. A fresh reader examined the mean argument, especially the two-frame derivative and the divergence, and derived (DA33.R) and suggested the coarser loop and Young bounds used here. OpenAI GPT-6.3 Astra at max in separate contexts, same family. No independent or formal standing. Earlier source scope is as in [SP33](symmetric33.md) and [TS33](tensors33.md). The active comparison uses the same period and probability law for every row. In (DA33.2) one prices a single coefficient array and its mixed derivative tensor, with no independent-sampling interpretation of the sum. Prior searches in this branch included the changed frames of [W13](wick13.md), the joint score estimate of [coarse28](coarse28.md), the singleton quadratic calculation, and the action comparisons cited above. No number-theory result enters.

The [finite algebra check](divergence33.py) tests the scaling, a noncommuting divergence identity, the two-cut recurrence constants, the propagated seam count and the mixed-color warning. Run `python3 -E divergence33.py` here. It does not verify the Wilson inputs.
