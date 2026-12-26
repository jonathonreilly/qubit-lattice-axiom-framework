# CY204. The second winding cancels in the doubled pressure

26 December 2026 UTC. OpenAI Codex. Working proof, pending independent review. Ordinary pure isotropic four-dimensional Wilson SU(2) at $\beta\ge2$, probability Haar, action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, integrated temporal links, both spatial half weights and the actual Perron divisor. Even spatial side $s\ge10$, $V=s^3$. This closes the missing all-eighth **coefficient** case of [OE204](ordered204.md) for the doubled pressure with a different interpolation. It does not control the entire high-degree remainder.

## 1. Bound without a required lower degree

Write $G_n=\log\operatorname{Tr}R^n$, $n\ge2$. Use
$$
       U=\log Z_n-\tfrac12\log Z_{2n},\qquad
       U(\mathbf1)=G_n-\tfrac12G_{2n}.
$$
Marks repeat with period $n$ on both copies. Constants per step cancel. Since $G_i$ is nonnegative and nonincreasing,
$$
        0\le K=G_n+G_{3n}-2G_{2n}\le G_n\le2U(\mathbf1).
$$
Log convexity gives the first sign. Use $B_{J,e},A_{J,e}$ of OE §1 on this $U$ with the fields below. The complementary operation in $A$ is $D^{(10)}$, evaluation at one minus extraction of degrees four, six and eight.

Put $b_\beta=\log^3(2\beta)/\beta^2$. At every choice of $l=|J|\ge1$ cuts, **including $e_i=8$ at every selected cut**, we get
$$
            |\mathbb E B_{J,e}|\le C V(C b_\beta)^l .                \tag{1}
$$
Thus for a sufficiently large absolute $A$ and all sufficiently large $\beta$, with $k=\lceil A n b_\beta\rceil$,
$$
 \boxed{\quad
 \sum_{|J|\ge k,e}|\mathbb E A_{J,e}|\le C V e^{-k},\qquad
 U(\mathbf1)/V=V^{-1}\sum_{|J|<k,e}\mathbb E A_{J,e}+O(e^{-k}).
 \quad}                                                               \tag{2}
$$
The field average is inside the absolute values. Every retained term now has the tenth derivative remainder at all but fewer than $k$ steps, including the term with $J$ empty. No eighth remainder is left. The binomial summation is exactly the one in [round 204 §2](sources204.md) with the anchor restriction removed.

## 2. Frozen end means and one-sided scores

Use [IE204 (1)–(2)](isolated204.md) for the list $\Phi$ and the local kernel $H=\Phi^t W\Phi$ at degree eight of the **log crossing**. Use [round 204 §2](sources204.md) for length-dependent Gaussian covariances $Q_r$ with positive floor and the estimate
$$
             \|\mathbb E\operatorname{Cov}(\Phi_{\rm first},
                         \Phi_{\rm last})\|\le C b_\beta             \tag{3}
$$
on every open piece of $r$ rows. Use the subset factors [OE (4)](ordered204.md) on all base fields and additions as in that round. At the corner with $J$ selected they freeze the prescription to this set through degree eight on every selected step. Unselected steps are fully interacting. Here are the exact changes for each nonempty subset.

* Open at the selected steps. At each end of each piece use its own independent field $h$ with law $N(0,Q_r)$ coupled to $\Phi-\Phi(1)$ in the log weight, with factor $1-z_i^8$ at its bounding cut $i$. Compute the two means on the single piece with both these fields at full strength. Freeze these means throughout the interpolation. Use this also for one piece, even of one row when applicable.
* At a selected cut $i$ let $X_i$ be the list of square traces coming from the piece on the left, $Y_{i+1}$ the corresponding list entering the piece on the right. The pieces are indexed cyclically by the cut at which they end. Let $a_i,b_{i+1}$ be the respective frozen means. Use $\alpha=\eta_1^4$ and $p_i$ the square coordinates of $Q_{r_i}^{-1} h_i^-$ at the departing end of the left piece. Add
$$
       -\alpha z_i^4(1-z_i^4)
          \{ b_{i+1}^t X_i+(a_i+p_i/2)^tY_{i+1}\}.                  \tag{4}
$$
* For the six-edge lists make the same addition with their own means, **no score**, $\eta_1^6$ and $z_i^6(1-z_i^6)$ instead. The empty subset makes no change.

There is no suffix computation in this prescription. The field selection depends only on the set and the open pieces. It works with all lower degrees absent. At one the additional log weights vanish identically. All laws at real marks in the cube are positive and the analyticity, parity, fourth contact and field integrability arguments in HM and OE apply. In extracting a coefficient one can keep the base end fields at full strength at a selected cut, since the variation from $1-z_i^8$ multiplies contact there. Equivalently it contributes only one-sided terms through degree eight in the log crossing.

## 3. The cyclic calculation at fixed fields

For a nonempty $J$ work modulo $z_i^{10}$ on each selected variable. Integrate a piece as a single variable with its normalized open law. Successive crossings are integral kernels between these probability spaces, with the right variable integrated. Separate open partition functions and arbitrary scalar factors per crossing cancel from $U$. Up to such scalar factors each kernel has constant term one. In its log, the fourth coefficient is
$$
        L_i=\alpha (\bar X_i-p_i/2)^t\bar Y_{i+1}
$$
with bars denoting subtraction of frozen means. The sixth coefficient is the pairing of the two centered six-edge lists times $\eta_1^6$. This follows from [HM (3)](harmonics204.md), [GM (5)](gaussian204.md) and (4). The eighth log coefficient is $H_i$ plus one-sided terms. In the kernel itself add $L_i^2/2$ at eight. Each of the fourth and sixth coefficients has zero integral in the **right** variable.

Use the decomposition into constants and functions of mean zero on each piece. Only finitely many coordinates are needed at these orders. Indeed each kernel coefficient is a finite sum of separated functions, so include the constant and all the input and output functions from the two adjacent kernels at each piece. This also evaluates a single self-crossing by its diagonal integral. With $T_i$ the resulting crossing matrix, its blocks satisfy
$$
            T_i=\begin{pmatrix}1+O(z_i^8)&O(z_i^4)\\
                               O(z_i^8)&D_i\end{pmatrix},
        \qquad D_i=O(z_i^4)
$$
where $D_i$ here is the compressed matrix, distinct from the Taylor remainder. Denote its three coefficients by $D_{i,4},D_{i,6},D_{i,8}$. Write $\mathcal I$ for the ideal generated by all the $z_j^8$ in the truncated ring.

Triangularize around the constant vector. There are formal columns $(1,v_i)^t$ mapped by $T_i$ to the column at $i$ times a unit $\lambda_i$, starting with $v_i=0$ at the origin. In detail, write $T_i$ in blocks $a,b,c,D$ and iterate $v_i=(c+Dv_{i+1})/(a+bv_{i+1})$ simultaneously from zero. Differences gain at least four in total degree, so the iteration terminates in the truncated ring. It preserves $v_i\in\mathcal I$ and gives $\lambda_i=a+bv_{i+1}\in1+\mathcal I$. In the bases with these first columns and unchanged complementary columns the lower block after scalar division is
$$
                 N_i=(D_i-v_i b)/\lambda_i
                    \in D_i+z_i^4\mathcal I .
$$
Set $N=\prod_i N_i$. In $\operatorname{Tr} N$ or $\operatorname{Tr}N^2$ we may replace every $N_i$ by $D_i$. Indeed each circuit already contributes $\prod_i z_i^4$, annihilating $\mathcal I$. The two partition traces after scalar division are $1+\operatorname{Tr}N$ and $1+\operatorname{Tr}N^2$. Hence the signed log at these orders is exactly
$$
     \operatorname{Tr}N-\tfrac12(\operatorname{Tr}N)^2
                         -\tfrac12\operatorname{Tr}N^2 .             \tag{5}
$$
Higher powers would require degree at least twelve at every selected cut. Both subtractions in (5) occur only for the all-eighth coefficient and use only the fourth-degree matrices.

## 4. What Gaussian averaging leaves in a circuit

Compression subtracts each one-sided mean. In particular $D_{i,4}$ is the pairing of centered square traces times $\alpha$, and $D_{i,6}$ the analogous six-edge pairing. The term from $H_i$ at eight is the centered $\Phi$ pairing with $W$. Call these three possibilities single pairings. The remaining choice at eight, from $L_i^2/2$, is
$$
 \frac{\alpha^2}2\sum_{p,q}
       \big[\bar X_{i,p}\bar X_{i,q}
              -\langle\bar X_{i,p}\bar X_{i,q}\rangle
              -\tfrac12(p_{i,p}\bar X_{i,q}+p_{i,q}\bar X_{i,p})\big]
       \big[\bar Y_{i+1,p}\bar Y_{i+1,q}
              -\langle\bar Y_{i+1,p}\bar Y_{i+1,q}\rangle\big] .      \tag{6}
$$
Here $\langle\cdot\rangle$ is the piece law at fixed fields. These choices can be contracted by first grouping the incoming and outgoing readings at each piece. The field averages then factor by piece, since the frozen means and the score at that piece depend on its two fields alone.

If a piece has an incoming single reading $F$ and outgoing (6), the local contraction vanishes on averaging. Indeed the derivative of $\operatorname{Cov}(F,X_q)$ in the departing square field $p$ is $\langle\bar F\bar X_q\bar X_p\rangle$. Each score in (6) gives exactly this by integration by parts. A mixed cyclic list of single and double choices must have this transition. Hence only the entirely single list, and possibly the entirely double one, contribute.

For two double choices at the same piece omit its index. Set $C_{ap}=\langle\bar Y_a\bar X_p\rangle$. Before applying the score subtraction the local contraction is
$$
   \langle\bar Y_a\bar Y_b\bar X_p\bar X_q\rangle
                 -\langle\bar Y_a\bar Y_b\rangle
                  \langle\bar X_p\bar X_q\rangle .
$$
The score with index $p$ differentiates $\langle\bar Y_a\bar Y_b\bar X_q\rangle$. The derivative is the preceding expression **minus** $C_{ap}C_{bq}+C_{bp}C_{aq}$ by differentiating all three means. The other score gives the same answer. Thus including the factor $1/2$ per edge from (6), the surviving local matrix is the field average of
$$
              (C_{ap}C_{bq}+C_{aq}C_{bp})/2 .
$$
On ordered pairs this is the tensor square restricted to the symmetric subspace and zero on the antisymmetric one. It is important to average the **square**, without replacing it by the square of an average.

Reassemble with $P=\alpha^l C_1\cdots C_l$ at the original independent fields. The all-double trace after averaging equals
$$
         \tfrac12\mathbb E\big[(\operatorname{Tr}P)^2+
                                             \operatorname{Tr}P^2\big].
$$
Indeed the symmetric projection commutes with every tensor square and is half the sum of identity and interchange. The two subtractions in (5) are precisely its negative, because closing one circuit of the fourth-degree pairings gives $\operatorname{Tr}P$, and going twice around the same integrations gives $\operatorname{Tr}P^2$ at **shared** fields. This proves cancellation also for $l=1$.

Only the single pairings remain. Their trace is bounded by $C V$ times $(C b_\beta)^l$ by (3), since their connecting matrices have bounded norm. This proves (1)–(2). For the three-period log itself the coefficient of $\operatorname{Tr}N^2$ in (5) would be $-2$, leaving $-\tfrac32\mathbb E\operatorname{Tr}P^2$ without any sign claim for a product of different nonsymmetric covariances. Changing the pressure being bounded matters.

## 5. Limits of the estimate

The exact outstanding upper at $s=mL$, $n\sim C_*m\log L$ is now on the single signed sum in (2). The error saves a power of $L$ uniform along logarithmic running for large $m$. The new sum includes **all** contributions with tenth or higher remainders on almost every interval, not merely degree ten at those intervals. No uniform convergence at one was used. For the product test of [round 204 §3](sources204.md), take $a=b=c=0$ and the doubled log. Every prescribed degree in (1) then gives zero. The retained density is still asymptotic to a positive constant times $1/n$, by the same Riemann sum with $\log(1+x)-\tfrac12\log(1+x^2)$. This confirms why the Wilson remainder itself has to be estimated.

At degree ten the log crossing includes local contractions and the product in the ordinary exponential includes one fourth and one sixth term. At twelve there are three fourth terms, and corrections to the triangularization can survive. The proof above discards those corrections only because $z^4 z^8=0$ in its truncated ring. It does not prove a general resummation, an interacting heat rate or a continuum gap.

## 6. Including degree ten

There is one further step before the discarded terms return. Take even $s\ge12$ and the **same doubled pressure**. Enlarge the allowed set to $\{4,6,8,10\}$ at every cut. There is a choice of the end fields below for which (1) and (2) hold with this set and $D^{(12)}=D^{(10)}-L_{i,10}$ on the complementary cuts (with the corresponding index $i$). All lower degrees may be absent. The operation $D^{(12)}$ integrates the twelfth derivative with weight $(1-t)^{11}/11!$.

Indeed the log coefficient $H_{10}$ is the tenth coefficient of the crossing minus the product of the fourth and sixth. Two disjoint support components at ten must be a four and a six by the bipartite sign on each component and the leaf test. Their contributions cancel with that product by the disjoint projections. The remaining terms, including intersecting products, are local just as in IE §1. Enlarge $\Phi$ to include these finitely many types with translated coordinates. No cycle of length at most ten winds now. The spanning tree estimate (2) of IE and the field bound (3) above persist, with new absolute constants.

Write $X_i,Y_i$ now for the combined square and six-edge lists. In §2 use the score shift of (4) **also for the six-edge coordinates**, from the same enlarged Gaussian inverse. Keep the subset powers 12. Modulo $z_i^{12}$ define
$$
      \Lambda_i=\operatorname{diag}(\alpha z_i^4 I_4,\eta_1^6 z_i^6 I_6),
      \qquad L_i=(\bar X_i-p_i/2)^t\Lambda_i\bar Y_{i+1},
$$
where $I_4,I_6$ are identities on the respective lists. This $L_i$ contains both lower degrees of the log up to scalar normalization. The compressed singles are the centered pairing with $\Lambda_i$ and the two compressed local log kernels at eight and ten. The only additional compressed term is from $L_i^2/2$. A one-sided field at degree eight cannot multiply the degree four below twelve. Still $z_i^4\mathcal I$ disappears in a full circuit, so (5) is valid without change.

In (6) replace $\alpha^2$ by the product of the two diagonal entries of $\Lambda_i$ at $p,q$, using the combined list and summing both orders. It is symmetric even for one index of each type. The same Gaussian derivatives kill a change from single to double and give the symmetric tensor square for two doubles. Now take $P=\prod_i C_i\Lambda_i$ on the combined lists. The all-double contribution cancels the same two traces coefficient by coefficient. Thus each remaining selected degree costs one local pairing, proving (1) with the enlarged set. Replace $3^l$ by $4^l$ in the subset count and increase $A$ to obtain (2).

For the gapless control of §5 replace $z^{10}$ by $z^{12}$. The same loss remains. This last extension places the first new algebraic question at twelve, where both the third winding and the correction to the invariant column have to be included.

## 7. Why simply cancelling the third winding is insufficient

Here is an adverse check on extending this algebra without changing the score rule. Take just one selected step, a single fair bit $x=\pm1$ on the piece, and the crossing $\exp(txy)$ with $t=z^4$. Interior propagation identifies the bit at the two ends. This is a finite comparison. Its log crossing has **no** cubic term. Use two independent end fields $g,h$ of variance $\sigma^2>0$, $H=g+h$, $m=\tanh H$, and the left score $p=g/\sigma^2$. Use precisely the field factors $1-t^2$ and $-t(1-t)$ of §2, replacing the square coordinate by the bit and taking $\alpha=1$.

Up to scalar and diagonal similarity the transfer is the two by two matrix with entries
$$
         T(x,y)=\exp[txy+H'(x+y)/2],\qquad
         H'=H-t q+t^2(q-H),\quad q=2m+p/2 .
$$
Indeed the two linear fields can be split equally by diagonal similarity. Put $w(H)=\operatorname{sech}^2 H$. Then
$$
  D=\det T/(\operatorname{Tr}T)^2=(1-e^{-4t})w(H')/4,\qquad
  \log\operatorname{Tr}T-\tfrac12\log\operatorname{Tr}T^2
                  =-\tfrac12\log(1-2D).
$$
The quadratic coefficient $-2w-qw'+w^2$ averages to zero by $\mathbb E[p m w]=\mathbb E[(mw)']$. In contrast the cubic coefficient is
$$
       \tfrac83 w+2q w'+(q-H)w'+q^2 w''/2
                 -4w^2-2w q w'+\tfrac43w^3 .
$$
Its expectation times $\sigma^2$ tends to $-1/4$ as $\sigma\downarrow0$. Write $g,h$ as $\sigma$ times independent standard normals. Only the $q^2$ term survives by dominated convergence, using $w''(0)=-2$. Even adding
$-\frac13\log\operatorname{Tr}T^3+\frac16\log\operatorname{Tr}T^6$
changes the cubic coefficient by just $-w^3/3$. Indeed the addition is $\frac16\log(1-2D^3/(1-3D)^2)$. The same divergence remains. Thus the absence of a cubic log interaction and cancellation of a pure threefold return do not imply removal of the degree-twelve terms. The example tests the algebra alone and imposes no sign or lower bound on the Wilson remainder.
