# LC317. Logarithmic degree on every link of the Wilson collar

31 December 2026 UTC. Same-lineage working argument with [exact checks](critic317.py). Compare [PS237](polynomial237.md) and [WM238](match238.md). The proof here trades positivity of the final map for lower degree. [PC317](positive317.md) restores positivity at the same order. No independent verification or empirical premise.

## 1. Scope

Use isotropic four-dimensional pure Wilson SU(2), probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face. Fix $a>0$, $M>0$, $C_0<\infty$. Let $\beta\ge a\log m$ and $2\le r\le C_0m$. In any infinite Wilson DLR law, a common linear map $V$ takes gauge-invariant readings $f$ in the cube $B_r$ to gauge-invariant polynomials on a collar of **constant lattice width** around its surface. Each link has degree at most $C\beta$. For large $m$,
$$
 \boxed{\quad \|V f\|_2\le\|f\|_2,\qquad
  |\langle g,V f-f\rangle|\le m^{-M}\|g\|_2\|f\|_2 .\quad}          \tag{1}
$$
The norms are raw. The second estimate is for arbitrary $g$ outside the enlarged cube, and also for joint translation invariants in any stationary DLR law. Constants and the width may depend on $a,M,C_0$, independent of the law and readings. The local argument works on a torus with the enlarged cube and margin embedded. There is no sup-norm claim for $V$.

At logarithmic running this retains all raw units with $O(\log m)$ degree on **every** link. PS237 has order $\log^2 m$ for its positive map, and WM238 restricts the nontrivial representations on a prescribed subset. Our construction allows the constant representation on every link. In particular it gives no lower threshold on the degree needed by general polynomials. By PS237 §1 the outputs belong to the span of normalized fundamental traces of single walks with $O(\beta)$ traversals per edge. Use the connected thick collar, adding the joining tree's two traversals per edge. The entire sum and its true Gram matter.

## 2. A one-link polynomial minorant

For a single new link $u$ and oriented staple sum $A$ of length at most six, the exact conditional density is
$$
 q(u,A)=e^{\beta u\cdot A}/Z(\beta |A|),\qquad
 Z(z)=\int_{S^3}e^{z u_0}\,du .
$$
Fix $\kappa=1/50$. Two ingredients hold uniformly at large $\beta$.

* For a specified link in an ordinary region with one free neighboring link sharing exactly one square, the conditional chance that $|A|<\kappa$ is at most $C e^{-c\beta}$ after integrating those **two** links, with arbitrary remaining data.
* There is a gauge-covariant polynomial update density $q'$ of degree $O(\beta)$ in each involved link, with $0\le q'\le q$ everywhere and $q'\ge(1-C e^{-c\beta})q$ on $|A|\ge\kappa$.

For the first assertion use the adjacent-pair observation of this round. Absorb the held edges of the common face by real orthogonal changes of the two unit quaternions, using Haar invariance. The exponent apart from a constant is $\beta h$ with
$$
 h(u,v)=u\cdot v+D\cdot u+E\cdot v,\qquad |D|,|E|\le5.
$$
On $|D+v|<\kappa$ this is at most $|E|+\kappa$. Choosing $u'$ perpendicular to both $D,E$ and $v'$ parallel to $E+u'$ gives $\sqrt{1+|E|^2}\ge |E|+1/11$. A fixed cap about this pair still has a strict margin by the uniform Lipschitz bound, giving the claim by integration. No boundary energy estimate is needed.

For the second put $t=|A|^2/36$, $\alpha=\kappa^2/36$. On $[\alpha/4,1]$ approximate $Z(6\beta\sqrt t)^{-1/2}$ to absolute error $e^{-10\beta}$ by a real polynomial $P$ of degree $C\beta$. Here is a uniform justification. For $z=x+iy$, $x\ge1$, the real density proportional to $e^{xu_0}$ has $E_x(1-u_0)\le C/x$. Indeed in $h=x(1-u_0)$ the density is proportional to $e^{-h}\sqrt h\sqrt{2-h/x}$ on $[0,2x]$. Bound the first moment numerator by integration to infinity and the normalizer below on $[1/4,1/2]$. Thus
$$
 |e^{-iy} Z(x+iy)/Z(x)-1|\le C |y|/x .
$$
A sufficiently small fixed Bernstein ellipse around the indicated $t$ interval has $6\beta\sqrt t$ in $x\ge1,\ C|y|/x\le1/2$ for all large $\beta$. The analytic inverse square root there is bounded by $\sqrt 2$ since $Z(x)\ge1$. After affine rescaling and substitution $(w+w^{-1})/2$ the Laurent coefficients at $\pm k$ are bounded by $\sqrt 2\rho^{-k}$ for a fixed $\rho>1$. Pair and truncate as in PS237. The resulting polynomial also satisfies $|P|\le e^{C_1\beta}$ on all of $[0,1]$ by the Chebyshev recurrence on a fixed extended interval.

Multiply $P^2$ by the binomial probability polynomial
$$
                   \Pr\{\operatorname{Bin}(n,t)\ge n\alpha/2\}.
$$
With $n=\lceil C_2\beta\rceil$, this is at most $e^{-(2C_1+10)\beta}$ below $\alpha/4$ and at least $1-e^{-10\beta}$ above $\alpha$ for sufficiently large $C_2$. For example the exponential moments at $\log2$ and $-\log2$ give the two strict exponents. Since $e^{-6\beta}\le Z(6\beta\sqrt t)^{-1}\le1$, the product everywhere is at most $1+O(e^{-7\beta})$ times the desired reciprocal, with the corresponding lower above $\alpha$. Multiply by the Taylor approximation to $e^{\beta u\cdot A}$ of relative error $e^{-5\beta}$ from PS237 §1 and scale down by $1+e^{-3\beta}$. This proves the second assertion. All local arguments and squared lengths are gauge invariant under the simultaneous change of old and new links.

## 3. A signed correction that contracts in the true second norm

Fix a link and $k$ nested cubes centered at its initial vertex, with radii $r_i=2+6(i-1)$, $1\le i\le k$. The integer $k$ will stay fixed. On level $i$ apply, in **operator order**, the exact filling of the interior off the tangential surface, then the PS237 surface sweep. Thus if $U_i$ is the conditional expectation integrating the interior and $Q_i$ the Markov operator of the sweep, the resulting operator is $P_i=Q_i U_i$. The rightmost operator acts first on the reading. Put $S_i=Q'_i U_i$ using $q'$ in place of every conditional update of that sweep. Both act locally, reading at most one extra layer for the staples. The exact $P_i$ is Markov and preserves the law, and $S_i$ is positive and dominated by $P_i$ on nonnegative functions.

In this section write $P=P_i$, $S=S_i$. Let $H$ be conditional expectation integrating all interior links off the surface of radius $r_i+3$, holding that surface and the exterior. Then
$$
 HP=PH=H,\qquad H(P-S)1\le p,\qquad p=e^{-c_0\beta} .            \tag{2}
$$
Indeed the operations preserve the conditional Gibbs law given this larger boundary and exterior. In the exact sweep telescope the missed mass as a sum of single update deficits, bounding the other factors by their exact versions. Before each such update the conditional law is still Gibbs on the larger cube. Section 2 applies since the needed adjacent link and its incident squares fit. This costs $C_k e^{-c\beta}$ in total. Use $c_0=c/2$ independent of $k$ at sufficiently large $\beta$ depending on $k$.

A plain sum of the first success and the earlier failure averaged anew can preserve the integral and **increase** the norm. On a bit of mass $p$ take $P=I$, $S$ multiplication by the indicator of the ordinary atom, $H$ averaging. Then $S+H(P-S)$ sends the constant to a vector of squared norm $1+p(1-p)$. A fixed loss per link at this exponent would not suffice.

Set $\delta=16\sqrt p\le1/2$ and
$$
 L=(1-\delta)S,\qquad B=P-L,\qquad e=(1-\delta)(P-S)1.
$$
Write $M_e$ for multiplication by $e$. Given any contraction $W=HW=WH$ define
$$
             A=L+M_e W+W B-W M_e W .                              \tag{3}
$$
Then $A$ contracts, and for every $g=Hg$,
$$
                 \|(I-A)^*g\|\le 20\sqrt p\,\|(I-W)^*g\| .         \tag{4}
$$
These are raw Hilbert space estimates, without self-adjointness of $W$ or a positivity claim for $A$.

To prove them write $J=I-H$, $D=I_H-W|_H$ on the range of $H$, $E=H M_e H$ there. Then $0\le E\le pI_H$, $B H=(\delta+M_e)H$ since exterior factors pull through. Also
$$
 \|J B H\|,\ \|H B J\|\le\sqrt p,\qquad \|J L J\|\le1-\delta .
$$
For the first bound use $H(e^2)\le H e\le p$. For the second discard $\delta P$ since $HPJ=0$. Cauchy for the nonnegative kernel $H(P-S)$ costs its mass at most $p$ in the squared bound, and its integral on $|f|^2$ is at most $\|f\|^2$. Domination by $P$ gives the last estimate. In the $H,J$ decomposition (3) is
$$
 A=\begin{pmatrix}
 (1-\delta)I_H+\delta W|_H-D E D & -D H B J\\
 -J B H D & J L J
 \end{pmatrix} .
$$
In particular the first block row proves (4) using $\|D\|\le2$.

For $x,y$ in the first space set $Y=(1-\delta)I_H+\delta W|_H$. Then
$$
 \|x\|^2+\|y\|^2-2\Re\langle y,Yx\rangle
 \ \ge\ \frac{\delta}{4}\big(\|Dx\|^2+\|D^* y\|^2\big).
$$
Indeed the identity contributes $(1-\delta)\|x-y\|^2$, and the contraction contributes at least $\delta$ times the average of $\|Wx-y\|^2,\|W^* y-x\|^2$. Use the triangle inequality. For second components $u,v$, the diagonal block $JLJ$ leaves $\delta(\|u\|^2+\|v\|^2)$. The remaining three blocks cost altogether at most
$$
 (p+\sqrt p)(\|Dx\|^2+\|D^*y\|^2)+\sqrt p(\|u\|^2+\|v\|^2)
$$
in twice the real pairing. The displayed margins absorb this cost, proving contraction by duality.

## 4. Iteration and degree

Start at level $k$ with $W=0$. Recursively define $A_i$ by (3) using $W=A_{i+1}$ at the preceding levels. At each level $W=HW=WH$. Indeed each larger operator takes its input through a filling that integrates every link strictly inside the intermediate surface of radius $r_i+3$. This gives $WH=W$ by conditional nesting. Its output depends only on the next surface and one neighboring layer or farther links, giving $HW=W$. More explicitly, at its own level $A_i U_i=A_i$ since $L U_i=L$, $B U_i=B$ and $W U_i=W$. In $M_e W$ the multiplier depends only on the surface and its adjacent layers. The terms beginning with $W$ on the left have output outside the smaller cube. This proves the assertions inductively. The outermost zero operator needs no further cube. For any $g$ held outside radius $r_k+3$, (4) now gives
$$
         \|A_1\|\le1,\qquad \|(I-A_1)^*g\|\le(20\sqrt p)^k\|g\| . \tag{5}
$$

Here is the polynomial bookkeeping. For each monomial in a local input one can allow an arbitrary coefficient function of a specified set of unresolved links. A level-$i$ operator removes from this set all internal links of its cube **including** its tangential surface. Each old variable's previous degree bound on the resolved links increases by at most $C_k\beta$, and only within radius $r_k+1$. This is an algebraic statement about finite sums of functions on the remaining unresolved links times polynomials in all other variables. Integrals of coefficients exist for local square-integrable inputs or their slices almost everywhere, since at fixed parameters the finite marginal densities are bounded above and below against Haar. Equivalently start with simple product inputs and pass by conditional integration and finite dimensional closedness for the final polynomial span.

For $L$ the filling creates a possibly nonpolynomial dependence on the surface but **every** such link is then updated. The sweep integral uses the new values as separate variables. All dependence of its kernel on the old links occurs only through the $O_k(1)$ polynomial factors $q'$. Each old outside link in the input is untouched, retaining its old degree contribution. The same reasoning on the constant shows $e=(1-\delta)(1-S1)$ polynomial. For $W B$ the potentially nonpolynomial dependence created by the exact part of $B$ is confined to radius $r_i+1$. All these links are integrated by the next operator $W$, so none of this dependence survives on old links. For $M_e W$ and $W M_e W$ use multiplication by the known polynomial and the induction twice when needed. The degree constant may grow with $k$ but $k$ is fixed. In particular no polynomial approximation of a many-link filling normalizer has been used.

Finally condition the given $f$ on the tangential surface of $B_r$ by filling all internal links off it, as in PS237. This preserves exterior pairings and contracts the raw norm. Apply a local $A_1$ for **each** surface link in a fixed order. Its central link is among the removed variables. Later operations can introduce only polynomial dependence on it. As each link lies in at most $C_k$ enlarged local cubes, the per-link degree after all operations is $O_k(\beta)$, and the output uses only the stated thick collar. All kernels commute with simultaneous gauge changes by invariance of the specification and §2. For general local $L^2$ inputs one can use density of finite sums of products before averaging the surface, then the contractions and closedness of the fixed degree space at each finite cutoff.

There are at most $C m^3$ operations. Telescope against a fixed exterior $g$ after each, using (5) and contraction on all preceding inputs. The error is at most $C m^3(20 e^{-c_0\beta/2})^k\|f\|_2\|g\|_2$. Take $k$ fixed with $a c_0 k/2>M+4$. This proves (1). Invariant $g$ are exterior measurable modulo null sets by translating local approximants out of any finite region while keeping their errors. In particular no division by the probability of an invariant event appears.

## 5. What the bound retains

At inverse spacing $m$ take the unselected stationary law of [SH229 §§2–3](shell229.md). Keep both spatial half actions and integrate temporal links with each finite cylinder's true Perron divisor. Take stationary time, then the spatial limit at fixed cutoff, then the depth limit. For boxes of bounded physical width a fixed positive time buffer absorbs the constant lattice enlargement. The reflection of $V f-f$ is exterior. Applying (1) and reflection symmetry gives
$$
   \|[V f]-[f]\|^2\le2m^{-M}\|f\|_2^2,\qquad
   \|\Pi(V f-f)\|_2\le m^{-M}\|f\|_2 ,
$$
where $\Pi$ projects onto the raw translation invariants. For centered $f$ one may center $V f$ as well, by orthogonal projection. This contracts the raw norm and the displayed errors. Likewise prediction on separated exterior pins changes by at most $m^{-M}\|f\|_2$ by duality. Thus the full comparison of [PS237 §§2–3](polynomial237.md) for the static and nonstatic [AP233](pins233.md) suprema applies on this collar, with the fixed additive change in lattice radius and lag. The errors vanish with the depth at each fixed physical box and lag, **before** increasing the physical scale. No selection of a stationary component is required.

In particular this smaller per-link degree still generates the whole stipulated buffered completion, including singular families, by replacing each **whole** reading. On the construction and comparison inputs of [UV235 §§1–3](outside235.md) and [FM311 §§1–3](match311.md), each sufficiently large fixed stage retains the same positive projected column Gram and fixed-distance connected signal in its limiting reflected word pairings. At the cutoff the column error for $p_j$ marks with bound $B_j$ is at most $\sqrt{2p_j} B_j m^{-M/2}$ in operator norm, also after any orthogonal spectral projection. Apply the same argument to each finite linear combination and each complete word, charging its own raw bound at that stage. Separate replacements need not multiply to the replacement of the product. This construction has moving coefficients and gives no identification with a separately prescribed interacting continuum algebra.

For a control, a visible sign of physical energy $\mu>0$ returns $e^{-\mu T}$ on a fixed physical interval after every normalized prior wait. A sign of energy $1/m$ returns $e^{-T/m}$ and violates any uniform positive rate. An unobserved frozen sign adds an invariant even at arbitrarily small positive prior probability when normalized in raw second norm. The return $(1+T)^{-2}$ of the probability density $u e^{-u}\,du$ on positive energies has no atom at zero, yet its return ratio over fixed $T>0$ after waiting $w$ on both sides tends to one as $w\to\infty$. No argument using (1) divides by a vanishing survivor norm. On a general transfer the additive approximation alone would not justify that division. These are controls for inference, not realizations of the Wilson action.

**Sources and decision.** Compare Lloyd N. Trefethen, [Multivariate polynomial approximation in the hypercube, §3 and Lemma 5.1](https://people.maths.ox.ac.uk/trefethen/hypercube_published.pdf#page=3), and András Gilyén, Yuan Su, Guang Hao Low and Nathan Wiebe, [Corollary 66, (62)–(64) and proof](https://arxiv.org/pdf/1806.01838#page=54). The latter local Taylor construction uses a weighted coefficient sum on an enlarged interval and a bounded polynomial cutoff. Section 2 instead verifies the ellipse and a one-sided density comparison directly. The signed correction uses neither a polynomial quantum implementation nor any spectral assumption. Compared PS237 §1, WM238 §§2–5, [NT312](native312.md) and [LS312](eight312.md). The latter two give very short walks with higher polynomial degree. Searches on main and open pull requests for Wilson polynomial sweep, SU(2) weak staple and Wilson spin truncation yielded no corresponding proof in the displayed results. No novelty claim.

Test the full centered mixed Gram on this moving span in the actual marginal norm. For separated products and uniform sup norms use PC317. Neither the strict Wilson upper, vacuum simplicity, interacting field identification nor the physical lower edge follows from this replacement.
