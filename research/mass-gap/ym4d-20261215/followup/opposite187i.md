# OP187i. An opposite-row update sees positive physical energies

23 December 2026 UTC. OpenAI Codex. Working arguments. The local spectral conclusion uses [DE64 §§3–4](detect64.md) for the span and the passage to a limit. The finite bounds below need neither that span nor a weak-coupling approximation.

## 1. Observable and results

Use the ordinary isotropic pure Wilson SU(2) torus, probability Haar and exponent $\beta$ times the sum of plaquette half traces. Fix $0<\beta<\infty$, even spatial side $s\ge8$, time $n=4R=2j$, $R\ge2$, $N=3s^3$. On spatial rows take the symmetric transfer
$$
 T=D C G D,\qquad C(y,x)=\prod_e\exp(\beta y_e\cdot x_e),
 \qquad K_l=T^l,\qquad Z=\operatorname{Tr}T^n .
$$
$D$ contains the spatial half weights, the dot product is in four real coordinates and $G$ averages the vertex gauge rotations. This retains the temporal integration. $C$ commutes with $G$ and is positive by tensor expansion. Put $x=X_0$, $z=X_j$. Use unit round metrics, left coordinates and
$$
 m_l(x,y)=\nabla_x\log K_l(x,y),\qquad
 P_l=\beta^{-1/2}(m_l(x,X_l)-E[m_l(x,X_l)\mid x]),\qquad V=P_R-P_j .
$$
For $1\le l<n$ these are predictions from $x,X_l$ of the forward centered force $U$ of [GP186i](gauge186i.md), by differentiating the forward arc. The starting spatial half weight drops out. At fixed $x$ the predictions are a reverse martingale in the remaining arc, hence the centering term before division is common. Use $\|Y\|_*^2=E|Y|^2/(3N)$. The clean endpoint is $6\beta\|V\|_*^2$ by [FL64 (3)](flow64.md).

Let $Q_f$ condition on **all** links except one spatial link $f$ at $z$. For a spatial link $e$ at $x$ let
$$
 d_{ef}=E|(I-Q_f)m_{j,e}|^2=\beta E|(I-Q_f)V_e|^2,\qquad
 D_L=\max_{e,f:\ {\rm dist}({\rm base}(e),{\rm base}(f))\le L} d_{ef}.
$$
Use spatial graph distance only. Define $B$ as in [SW186i §1](window186i.md), either $I-\frac18\sum_c Q_c$ or $I-S^*S$ for a fixed order $S$ of the eight projections $Q_c$ refreshing the free links of colour $c$ given the rest, with $x$ frozen. Colours use direction and transverse parity. Then
$$
     D_L\le C\beta\langle V,BV\rangle_*\le C\beta\|V\|_*^2.           \tag{1}
$$
Indeed $\|(I-Q_f)g\|\le\|(I-Q_c)g\|$ for its colour, and $\sum_c\|(I-Q_c)g\|^2\le64\langle g,Bg\rangle$. For the ordered version bound each residual by the sum of up to eight successive projection increments whose squared norms telescope. Before averaging over the starting link, translate the pair to all sites, retaining its orientations. This proves (1) even when the ordered scan breaks translation symmetry.

We obtain two bounds.

* Uniformly over the sizes, $D_0\ge c_\beta\exp(-C_\beta n)$. Here one can use the **same** link at the two times.
* On any sequence $s,j\to\infty$ with a local weak limit as in DE64, any positive spectral mass in $(0,E]$ of the local reflected transfer energy implies, for some fixed finite $L$,
$$
                      \liminf D_L^{1/j}\ge e^{-2E}.                 \tag{2}
$$
Thus even a bound on these fixed pairs with common exponential rate detects the positive edge, with the factor two in (2). No maximum over a growing spatial volume of displacements is necessary. The first assertion alone does not say that a preselected pair detects every state. A second invariant, continuation in the coupling and continuum matching are outside (2).

## 2. A contact with the full score

Let $W$ be a smooth row field, $d=\operatorname{div} W$ in Haar and $H=W\cdot\nabla+d/2$, so $H^*=-H$ on smooth functions. Define
$$
 p_l=\frac{H_xK_l(x,X_l)}{K_l(x,X_l)},\qquad
 L(t)=Z^{-1}\operatorname{Tr}(T^{n-t} H T^t H^*).
$$
These traces use positive integer powers on the differentiated factors, with the endpoint $L(0)=\|H T^{n/2}\|_{\rm HS}^2/Z$. They are log convex at $0,\ldots,j$. For clarity, in the positive eigenbasis of $T$ each term at $t>0$ is $\lambda_i^{n-t}\lambda_k^t|H_{ik}|^2/Z$. At zero also include the projection of $H$ applied to the first eigenvector of the pair onto the null space. The expansions follow by differentiating a smoothing factor at each occurrence, or by pairing the two continuous differentiated kernels and using Parseval. Hölder gives the claim, including the possible extra nonnegative term at zero.

Move row $z$ by $W(z)$ and optionally move links strictly inside a slab of radius $h\le R$ around $j$, keeping both bounding spatial rows fixed. Temporal links between these rows are allowed. Let $\sigma$ be the log density derivative **plus** Haar divergence of this full field. Velocities may read beyond the slab. Interior derivatives integrate to zero with their divergence given $x,z$, even with this dependence. The two arcs then give
$$
 E(\sigma\mid x,z)=2H_z K_j(x,z)/K_j(x,z),\qquad
 E[(p_a-p_j)\sigma]=2L(j)\quad (1\le a<n,\ |a-j|\ge h).             \tag{3}
$$
Indeed $E p_a\sigma=0$ by integration by parts on the moving variables. The joint density of $x,z$ is $K_j^2/Z$, and the integral of $(H_x K_j)(H_z K_j)$ is $\operatorname{Tr}((H K_j)^2)=-Z L(j)$. In particular the subtraction of the more distant prediction is essential.

## 3. Nonvanishing at every coupling

Take $f_0$ the half trace of a spatial elementary square with set of links $A$, and $W=\nabla_e f_0$ moving just one of these links. Then $|W|^2=1-f_0^2$, $d=-3f_0$ by linearity in the unit quaternion. $H$ commutes with $G$. For every $k\ge1$, $|\nabla_e\log K_k|\le3\beta$ by the one temporal and four half spatial contributions. Consequently $L(0)\le C_\beta$. We prove
$$
                  L(2)=\|T H T^{j-1}\|_{\rm HS}^2/Z\ge c_\beta.      \tag{4}
$$
The equality uses skewness and cyclicity. Put $F(x,z)=K_{j-1}(x,z)$ and $u=H_x F/F$. Uniformly $|u|\le C_\beta$, and $u\ge1/2$ on an open set $O$ of the four links where $f_0$ is sufficiently close to $-1$. At fixed other variables $D(x)F(x,z)$ has maximum to minimum ratio in $x_A$ at most a finite $M_\beta$ by bounded incidence.

Choose a real bounded continuous function $g(y_A)$ such that $b=C_A g$ uniformly approximates a nonnegative continuous bump supported in $O$ with Haar integral one. The required density follows directly. A finite signed measure annihilating the range has zero quadratic form against $C_A$. Expansion in powers of the dot products with positive coefficients gives zero for every polynomial moment, hence zero measure by polynomial density. Take uniform error below $1/(4M_\beta(1+C_\beta))$. It follows that
$$
  \int b(x_A)D(x)F(x,z)u(x,z)\,dx_A
       \ge \tfrac14\min_{x_A}D(x)F(x,z).
$$
Factor $D(y)=D_{\rm hit}(y)D_{\rm rest}(y_{A^c})$ according to whether the face touches $A$. $D_{\rm hit}^{\pm1}$ and $C_A$ are bounded in terms of $\beta$ alone. Since $D H F$ is invariant, $T H F$ uses just $D C D$ on $H F$. Integrate the last inequality against $D_{\rm rest}(y)C_{A^c}(y,x)$ in $x_{A^c}$. This gives
$$
 \int g(y_A)\frac{(T H F)(y,z)}{D_{\rm hit}(y)}\,dy_A
                    \ge c_\beta\sup_{y_A}(T F)(y,z).
$$
Cauchy and integration in the other variables prove (4). In particular there is no volume factor from dividing by a whole row weight.

Log convexity between $0,2,j$ gives $L(j)\ge c_\beta e^{-C_\beta n}$. Use just the one opposite link in (3), so $Q_e\sigma=0$ at that end and $|\sigma|\le6\beta+3$. With $a=R$ we have $p_R-p_j=\sqrt\beta W(x)\cdot V$. Cauchy after applying $I-Q_e$ proves the first assertion. This proof incurs uncontrolled coupling dependence in the bump inversion.

## 4. Fixed pairs and all local positive energies

Use the real integrated substitutions of [DE64 (2)](detect64.md), with simultaneous gauge averaging. Replacing $x_A$ by $x'_A$ in the forward step makes its marked kernel $J T$, with $J$ a row operator integrating $x'_A$ against a bounded local kernel times $D(x)/D(x')$. This ratio is local and bounded at fixed $\beta,A$. Indeed the substitution in the temporal factor produces exactly the exponential in DE, and the ratio restores the original spatial weight. Gauge averaging preserves the class. Finite sums may use different $A$. The odd difference between forward and backward marks has the two-step insertion $T M T$ with $M=J-J^*$. Each piece after antisymmetrizing has a bounded density $m_A(x,x')=-m_A(x',x)$ in the changed links with the other links identical.

For $K=K_j$ the negative opposite correlation $c(j)$ is $-\operatorname{Tr}(M K M K)/Z$. In the term with sets $A,F$ at the two ends its integral before the minus sign has product $m_A(x,x')m_F(z,z')$ times
$$
      \tfrac12\{K(x',z)K(x,z')-K(x,z)K(x',z')\}.                    \tag{5}
$$
This is the average under interchanging $x_A,x'_A$. Integrate $x,z,x'_A,z'_F$ in probability Haar. By bounded incidence each kernel in braces is within fixed factors of $K(x,z)$. Divide by $K(x,z)^2$ and use the Lipschitz bound for the exponential on a fixed compact interval of log ratios. The absolute value is at most a constant times
$$
              |\ell(x')-\ell(x)|,\qquad
              \ell(x)=\log K(x,z)-\log K(x,z').
$$
Cauchy under the actual two-row law and the two extra Haar draws bounds the square of the correlation by a constant times the corresponding second moments. Conditional on the other links of $x$ and on $z$, the law of $x_A$ is within fixed factors of Haar. Change to Haar, apply the product-sphere Poincaré inequality to the two draws and compare back. This gives a constant times the sum over $e\in A$ of
$$
               E\int |m_{j,e}(x,z)-m_{j,e}(x,z')|^2\,dz'_F .
$$
Telescope the replacements in $F$ one at a time. For each term restore the full torus law, replacing the conditional distribution on $F$ by product Haar at bounded cost, and compare back for the single replaced link. Indeed given the exterior of $F$ its density lies between $e^{\pm12\beta |F|}$, and two independent draws of one link given all others give twice its conditional variance. This proves
$$
                 0\le c(j)\le C_{\rm mark,\beta}\sqrt{D_L}          \tag{6}
$$
for $L$ covering all pairs in the fixed supports. All comparisons use **integrated** substitutions.

By DE64 §§3–4 positive mass in $(0,E]$ gives such a fixed odd word with $\liminf c(j)^{1/j}\ge e^{-E}$. In brief, local future words moved back through finitely many convolution factors are approximated in reflected norm by one-step marks in their odd part. Translates of these odd differences contain translates of $(1-\mathcal R^2)[F]$ for every local future word, with $\mathcal R$ the physical transfer contraction. Use a word with nonzero projection, then the positive log-convex trace for $c(t)$ between $2$, fixed $2+k$ and $j$, taking the size limit before $k\to\infty$. This yields (2).

At fixed spatial side the factor two is sharp for this detector. In [DE64 (6)](detect64.md) notation, let $r$ be the next positive eigenvalue ratio. The same differentiated expansion gives $m_j=\nabla\log\psi(x)+r^j\sum_i\nabla f_i(x)f_i(z)+o(r^j)$ uniformly. Thus $D_L=O(r^{2j})$. For $L=0$ the leading coefficient is positive for at least one link. Otherwise equivalence to Haar for the two endpoint rows and each single replacement at this fixed side makes $\sum_i\nabla_e f_i(x) f_i(z)$ independent of $z_e$ for every $e$. Differentiate in $z_e$ and set $z=x$. The sum of positive outer products then forces every gradient to vanish. Quantitatively the Haar comparisons and continuity give a strictly positive lower multiple of $r^{2j}$ for large $j$. This argument has no uniformity in the side.
