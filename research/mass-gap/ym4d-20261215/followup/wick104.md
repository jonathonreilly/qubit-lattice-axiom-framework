# WC104. A nonzero ordered limit of the bare Wilson cell action on a short scaling

20 December 2026 UTC. Working proof, same family, independent review open. Pure four-dimensional isotropic Wilson SU(2), probability Haar and weight $\exp(-\beta H)$ with $H=\sum_p h_p$, $h_p=1-\operatorname{Re}U_p$ and half trace. No empirical input.

## 1. Statement

Let $\lambda=\sqrt\beta\to\infty$. Take any stationary Wilson Gibbs states with [XC70 (2)–(3)](cross70.md), including its one-crossing positivity input. For inverse spacing and the **same cell action** as [MC104](match104.md) take
$$
         m\to\infty,\qquad m=o(\beta^{1/12}),\qquad
         F_x=\frac\beta4\sum_{p\subset x}(h_p-E h_p),
         \qquad A_x=m^4 F_x.                                        \tag{1}
$$
The sum uses the 24 two-faces of the unit four-cube. For every fixed ordered list the point expectations of $A$ converge uniformly on compact sets of strictly ordered configurations to the separated Wick moments of
$$
        \frac12\sum_{a=1}^3\sum_{\mu<\nu} :\mathcal F_{\mu\nu}^a(x)^2: ,
       \qquad {\rm Cov}(\mathcal F^a,\mathcal F^d)
           =\delta_{ad}\,d d^*(-\partial^2)^{-1}                    \tag{2}
$$
on continuum two-forms. Only distinct-point contractions on the right are asserted. In particular the limiting centered return at positive time separation $t$ and zero spatial displacement is
$$
                           \frac{9}{\pi^4 t^8}.                     \tag{3}
$$
On [MC100 §1](matching100.md)'s phases the resulting ordered completion is nontrivial with simple vacuum and **no positive edge**. This is within the already excluded magnetic range of [GX71](gibbs71.md). It uses the bare cell itself with no auxiliary smearing, moving-stage choice, susceptibility expansion or Gaussian input for plane readings. The short-distance obstruction [MC104 (11)](match104.md) concerns a different normalization at much larger $m$. Neither result identifies the intended continuum theory.

## 2. Joint adjoints with a common root

Use the compact-potential method of [W10 (W10.2)–(W10.5)](ward10.md) and the local adjoint of [MC104 §3](match104.md). Here all potentials use **one** coordinate frame to permit repeated differentiations. We give the needed estimates. Constants can depend on the fixed order, moment exponent, and compact ordered region. Put $R=\lfloor\lambda^{1/4}\rfloor$. Translate the first marked point to the origin. All marked faces are within $O(m)=o(R)$ of it. Use coordinate paths in fixed signed order from the origin to all starts involved, with rotations $T_x$ transporting back to zero. Each such path has at most four runs. For face and color $i=(p,a)$ write
$$
        X_i=\lambda e_a\cdot T_{x_p}\operatorname{Im} U_p .
$$
Below $L_e$ denotes the raw invariant derivative on a positive link by left multiplication, with the color included in $e$ when a single component is used. All estimates in random norms hold at each fixed finite order $q\ge1$, increasing the order in Hölder freely. Indeed XC70 (2) gives
$$
             \||1-U_p|\|_q\le C_q/\lambda .
$$
A coordinate path followed by a neighboring step differs from the new path by $O(R)$ face swaps. Rotations about any two coordinate paths joined by bounded neighboring corrections therefore have the corresponding $O_q(R/\lambda)$ discrepancy for a change of one endpoint by boundedly many steps. Comparing two differently ordered paths across the box instead costs $O_q(R^2/\lambda)$ by sorting. Here and below $O_q$ is an $L^q$ bound.

For $G=\Delta^{-1}$ on lattice two-forms componentwise, put
$$
        g_i=\chi_p d^*G\delta_p,\qquad l_i=\chi_p dG\delta_p ,
        \qquad \chi_p(x)=\chi((x-x_p)/R).
$$
Here $\delta_p$ is uncolored and $\chi$ smooth, one through radius one and zero past two. The coboundary convention and Green differences are those of W10. With $s=1+|x-x_p|_\infty$ these coefficients cost $Cs^{-3}$, and their first differences $Cs^{-4}$. In particular their $\ell^1$ norms cost $CR$, their $\ell^2$ norms are bounded and the absolute sum of $g_i$ on **any** coordinate path is bounded by a constant, by summing $(1+|n|)^{-3}$ along each run. Put
$$
 v_i(e)=g_i(e) T_{x_e}^t e_a,\quad
 D_i=\lambda^{-1}\sum_e v_i(e)L_e,\quad
 Y_i=D_i^*1,\quad B_i=X_i-Y_i.                                     \tag{4}
$$
Use components in the sums. All derivatives have finite support. The Gibbs rule gives $E[Y_i f]=E[D_i f]$ on smooth local functions, with
$$
        Y_i=\lambda\sum_e v_i(e)L_e H-\lambda^{-1}\sum_e L_e v_i(e).
$$
Every incident face is kept. Let $\Pi_{ij}$ be the lattice matrix entry of $dd^*G$ between the two marked faces times their color delta. The diagonal equals $1/2$.

We first establish
$$
                       \|B_i\|_q\le C_q(R^{-3/2}+R^2/\lambda).       \tag{5}
$$
In the common frame let $X$ denote the entire array of scaled imaginary face vectors. As in W10, $\|(dX)_c\|_q\le C_q R/\lambda$. Indeed the two sequences reversing three steps have equal products of three transported faces. Linearization costs $O_q(\lambda^{-2})$ before scaling and the mismatch of neighboring frames costs $O_q(R/\lambda^2)$ against an unscaled face deviation. Likewise $\lambda L_e H$ rotated to the common frame equals $(d^*X)_e$ up to $O_q(R/\lambda)$ by transporting the generator along the short insertion prefix. The divergence term in (4) costs $O(R/\lambda)$ since one specified link derivative of each path rotation is bounded. Therefore
$$
       B_i=\langle\delta_p-dg_i-d^*l_i, X^a\rangle+O_q(R^2/\lambda).
$$
The remaining coefficients are supported in the annulus of radius comparable to $R$ and bounded by $CR^{-4}$ by the product rule and the full Hodge identity.

For each face orientation read one of its two axes as time. Replace the paths to those faces by the straight time trunk from the origin then coordinate paths within their own lower spatial row. This costs $O_q(R^2/\lambda)$ by sorting and the bounded total absolute weight. In temporal gauge on one crossing the vector in the new frame, up to sign and a common rotation for that row, is
$$
          \sum_e w_e\operatorname{Ad}_{P_e(x)} Z_e,\quad
          Z_e=\lambda\operatorname{Im}(x_e y_e^{-1}).
$$
Here $x,y$ are the lower and upper rows, $P_e$ the spatial prefix to the lower tail, and $|w_e|\le C R^{-4}$ on $O(R^3)$ links. This identity uses the first coordinate of the plaquette as time, or the inverse orientation. Take the norm of the vector to remove the common trunk rotation. Apply XC70 (3) to its three components, raising $q$ to $2j$ with $j$ odd if needed. The array norm is $O(R^{-5/2})$. Replacing lower prefixes by upper ones costs $O_q(R/\lambda)$ per rotation by telescoping the $O(R)$ crossing chords, hence $O_q(1/\lambda)$ for the weighted row by Hölder. Summing the resulting $O_q(R^{-5/2}+1/\lambda)$ over $O(R)$ rows proves (5). No independence or high-moment summation across time rows is required.

## 3. Derivatives of the errors

Uniformly over the marked faces, including repetitions, we claim
$$
 \begin{aligned}
   D_i X_j &= \Pi_{ij}+O_q(R/\lambda),\\
   D_i Y_j &= \Pi_{ij}+O_q(R/\lambda+R^{-4}),\\
   \|D_{i_1}\cdots D_{i_k} X_j\|_q+
   \|D_{i_1}\cdots D_{i_k} Y_j\|_q
                   &\le C_{q,k}\lambda^{1-k}\qquad(k\ge2).            \tag{6}
 \end{aligned}
$$
For the first line the color insertion in the marked face costs its signed flat incidence up to $O_q(R/\lambda)$ from the neighboring frame errors and the final holonomy. The moving frame term costs $O_q(1/\lambda)$ by the path sum of $g_i$. The uncut central kernel applies since all marks are within $o(R)$ of one another.

We record the derivative bookkeeping. Write $\mathcal D_i=\lambda D_i$. Arbitrary fixed iterated $\mathcal D$ derivatives of a coordinate transport are bounded deterministically, uniformly in the path. For a proof, differentiate the product by inserting generators at single links. The sum of their coefficient bounds along that path is bounded. Subsequent derivatives can hit a previous coefficient, whose only variable part is another coordinate transport, or insert on the original path again. Induct on the derivative order, using the same absolute path sum for the new path. Equivalently, each application chooses one of a bounded number of paths in the term then a link there with weight $|g_i|$. The same holds for a transport already differentiated once by one specified raw $L_e$, since that insertion splits a path into at most two parts and occurs at most once. Derivatives of $v_j(e)$ thus retain the factor $|g_j(e)|$. For $L_e H$ one or more $\mathcal D$ derivatives cost at most
$$
             C_k\sum_{e'\sim e}|g_{i_k}(e')|
$$
where $i_k$ is the innermost derivative acting on $L_e H$, and the finite neighbors lie on incident plaquettes. This follows by retaining its first factor even when later derivatives hit that coefficient. With zero derivatives $\|L_e H\|_q\le C_q/\lambda$ from the first insertion formula. Thus for $Y_j$ each term with some derivative on $L_e H$ uses a bounded neighboring $\ell^2$ pairing of the two weights. Terms with none use $CR/\lambda$ before the prefactor $\lambda$ in (4). The divergence uses $CR$ before its prefactor $\lambda^{-1}$. Restoring $\lambda^{-k}$ proves the third line for $Y_j$, and the same path bound applied directly to the marked face gives it for $X_j$.

At first order the derivative on $L_e H$ in $Y_j$ gives the transported Hessian contraction. The other terms just bounded cost $O_q(R/\lambda)$. Each neighboring Hessian entry in the common frame differs from flat by $O_q(R/\lambda)$ as in MC104 (4), also when the two raw derivatives do not commute. The bounded neighboring sum gives
$$
 D_iY_j=\delta_{a_i a_j}\langle dg_i,dg_j\rangle+O_q(R/\lambda).
$$
The uncut gradients pair to the projection entry. Cutting changes the inner product by $O(R^{-4})$, since wherever a gradient changes, **both** are at distances at least $cR$ from their corresponding marks and have square tails of order $R^{-4}$. This proves (6).

For a single face put $H'_p=\lambda^2 h_p^2$. The same argument gives
$$
              \|D_{i_1}\cdots D_{i_k} H'_p\|_q
                  \le C_{q,k}\lambda^{\,2-\max(4,k)},\qquad k\ge0.   \tag{7}
$$
Indeed a factor $h_p$ with zero or one derivative costs $O_q(\lambda^{-2})$ and with $k\ge2$ costs $O_q(\lambda^{-k})$. We keep (7) because a single additive error in a product of many rescaled fields would be too large.

## 4. Every fixed ordered product

Use the exact identity
$$
        \lambda^2 h_p=\tfrac12\sum_{a=1}^3 X_{p,a}^2+\tfrac12 H'_p.
$$
Center first at $3/4$ per face, so each square on the right is replaced by $X_i^2-\Pi_{ii}$. Consider the expectation of a product choosing one such square or one $H'_p$ from each cell. Distinct cells in this calculation have separation at least $c m$ for a fixed compact ordered region. Each choice begins with two labels. We show that after multiplying by $m^2$ per label only the Gaussian pairings between distinct cells survive, up to $o(1)$.

Open a square by replacing its first $X_i$ by $B_i+Y_i$, moving the $Y_i$ by (4) as a derivative on all remaining factors. When it hits its own second $X_i$, combine that term with the subtraction to leave $D_i X_i-\Pi_{ii}$. Otherwise the second $X_i$ remains a single factor. If a derivative hits another unopened square, the result is $2X_j D_i X_j$ with that square now open. Process single factors by the same rule without a subtraction. When contracting different cells split $D_i X_j=\Pi_{ij}+(D_i X_j-\Pi_{ij})$. A derivative can also hit any error factor already present. In this case attach its label to that factor and keep the derivative in its actual order. There is at most one remaining single factor from each open cell. This recursion terminates since each step decreases the number of unprocessed labels.

The resulting factors and their sizes after multiplication by $m^2$ per attached label are as follows, at every fixed finite moment order.

* A constant $\Pi_{ij}$ between distinct cells is $O(1)$ after scaling by $m^4$, by the two Green differences.
* An undifferentiated $B_i$ costs $O_q(m^2(R^{-3/2}+R^2/\lambda))=o(1)$. A $D_j B_i$ or $D_j X_i-\Pi_{ji}$ costs $O_q(m^4(R^{-4}+R/\lambda))=o(1)$.
* For a total $k\ge2$ derivatives on $B_i$ or $X_i$ there are $k+1$ labels, with cost $O_q(m^{2(k+1)}\lambda^{1-k})=o(1)$. The largest condition is $m^6/\lambda\to0$ at $k=2$.
* For $H'_p$ with $k$ derivatives there are $k+2$ labels. The cost is $O_q(m^{2(k+2)}\lambda^{2-\max(4,k)})=o(1)$ by (7), the largest condition at $k=4$.

These bounds use $R\asymp\lambda^{1/4}$ and $m=o(\lambda^{1/6})$. Every product containing an error tends to zero by Hölder. The number of terms depends only on the fixed list. The remaining constant contractions count exactly all pairings with no within-cell pair, since the two choices for hitting an unopened different square are the two labeled choices of partner. The one-cell expectation after scaling tends to zero as well. Consequently replacing $3/4$ by the actual face expectation preserves every asserted limit, by expansion over subsets using the same bounds. This avoids any hypothesis on a rate for the Wilson mean.

## 5. Continuum coefficients and edge

For completeness the two-difference lattice kernel at displacement $z$ is the continuum kernel of (2) plus $O((1+|z|)^{-5})$ at $|z|\ge1$. In the projection symbol replace each $e^{iq_\mu}-1$ by $iq_\mu$ and the denominator by $|q|^2$ near zero. The remainder on frequency annuli of radius $u$ has derivatives of order $j$ bounded by $C_j u^{1-j}$, so Fourier inversion as in W10 costs $C_N u^5(1+u|z|)^{-N}$ per annulus. The smooth periodic complement is rapidly decreasing. For the degree-zero continuum symbol the portion away from zero likewise has rapidly decreasing inverse transform off the origin at infinity, since every directional derivative of order greater than four is integrable there after smooth cutoff. The scalar inverse transform of $|q|^{-2}$ is $1/(4\pi^2|z|^2)$ by heat integration. Thus $m^4\Pi_{ij}$ between distinct scaled centers tends to the entry in (2), allowing bounded lattice offsets. The four translates of each orientation in a cell cancel its averaging factor $1/4$. This proves (2).

On the time axis the continuum projection is diagonal on face types, with entries $+1/(\pi^2 t^4)$ for purely spatial faces and $-1/(\pi^2 t^4)$ for time faces. Indeed its diagonal is $-(\partial_\mu^2+\partial_\nu^2)$ on the scalar kernel and the off-diagonal mixed derivatives vanish there. With 18 color and face choices and two pairings the coefficient is $18\cdot2/4=9$, giving (3).

On the indicated phases, the limiting ordered means and reflected Grams exist by the direct calculation, including arbitrary sequences of mesh placements converging inside the ordered region. Complete the words as in MC100 §4. Its norm continuity, translations and semigroup follow directly from the limiting Grams, so no pointwise supremum growth condition on $\beta$ versus $m$ is needed. Alternatively the fixed ordered Wick contractions show simplicity directly. At large time separation each centered word paired with its reflection requires a cross contraction, which tends to zero. Thus the vacuum projection of each centered word is zero by the spectral theorem and density. A buffered single cell has return $9/[\pi^4(2v+T)^8]$ at delay $T$, $v>0$, hence positive weight arbitrarily close to zero. Vanishing returns at a fixed positive buffer would reverse nontriviality, and uniform exponential decay of this return is incompatible with (3).

**Decision.** This supplies actual Wilson survival for a local scalar with an adverse edge, not a candidate massive construction. At higher inverse spacings the first unbounded error in this proof is a twice-differentiated insertion, charged $m^6/\lambda$ before using the spatial separation of its two incoming derivatives. Seek an improvement by retaining the two distinct Green centers in that term and the four derivatives of (7). The longer scaling, total space and heat comparison of [GA30](activation30.md) remain open.

**Scope.** Compared XC70 §§1–2, W10, [AN34 §§2–3](scalar34.md), [CT34 §6](collar34.md), [OS40 §§1–2](oneside40.md), MC100 §7 and MC104, including the source comparisons there. The same-family derivation uses the one-row angular estimate only, without an all-orders extension of the odd-row sum. The unconditional $L^2$ residual in MC104 (5) alone would not bound arbitrary products at the scaling in (1).

**Finite self-check.** The following Python 3 and SymPy replay compares the surviving labeled recursion to direct multiplication of centered squares of correlated linear functions of two independent standard normals. The direct values through six squares are $0,2,160,172400,44330240,-835139200$. This also checks the endpoint exponents through 40 derivatives. It does not check the Wilson estimates by computation.

```python
from fractions import Fraction as F
from sympy import symbols, Poly, prod, factorial2
from functools import lru_cache
x,y=symbols("x y")
v=[(1,2),(3,-2),(2,4),(-3,4),(2,-5),(7,2)]
dot=lambda i,j:sum(a*b for a,b in zip(v[i],v[j]))
@lru_cache(None)
def pair(labels):
    if not labels:
        return 1
    i=labels[0]
    return sum(dot(i,j)*pair(labels[1:k]+labels[k+1:])
               for k,j in enumerate(labels) if k and i!=j)
for n in range(1,7):
    pol=Poly(prod((v[i][0]*x+v[i][1]*y)**2-dot(i,i) for i in range(n)),x,y)
    raw=sum(c*factorial2(a-1)*factorial2(b-1)
            for (a,b),c in pol.terms() if a%2==b%2==0)
    assert raw==pair(tuple(i for i in range(n) for _ in range(2)))
    print(n,raw)
for k in range(41):
    a=F(2*(k+2),6)+2-max(4,k)
    assert a<=0 and (a==0)==(k==4)
    if k>=2:
        b=F(2*(k+1),6)+1-k
        assert b<=0 and (b==0)==(k==2)
print("terminal exponents")
```
