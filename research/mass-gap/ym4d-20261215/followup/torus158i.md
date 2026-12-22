# CT158i. The absolute Wilson integral including the logarithmic coefficient

22 December 2026 UTC. OpenAI Codex. Working proof, independent review open. This concerns ordinary periodic isotropic SU(2). The growth restriction below is substantial. It gives no interacting continuum construction.

## 1. Statement

Use probability Haar and the weight $\exp(-\beta\sum_p(1-\operatorname{ReTr}U_p/2))$, one orientation per face. Write $P(n)$ for the integral, $n_i\ge4$ for the four integer sides, $V=\prod n_i$, $N=\max n_i$, $R=N/\min n_i$, $J=\log\beta$. Set
$$
 c_\beta=\frac{(2\pi/\beta)^{3/2}}{2\pi^2},\qquad
 D=\prod_{k\ne0}4\sum_i\sin^2(\pi k_i/n_i),\qquad
 M(n)=c_\beta^{3(V-1)} V^{3/2}D^{-3}\beta^{-3}J .
$$
Here and below the product is on the finite Fourier torus. For every fixed $\epsilon>0$, as $\beta\to\infty$ with $\beta\ge N^{8+\epsilon}$,
$$
 \boxed{\quad P(n)/M(n)\longrightarrow 1/(8\pi^2)
                   \quad\text{uniformly at bounded }R.\quad}          \tag{1}
$$
If $R\le J^4$ then $c\le P(n)/M(n)\le C R^4$ for sufficiently large $\beta$ (threshold depending on $\epsilon$). This includes fixed sides. Compare [FT147i (1)](flat147i.md) and [FP150i (3)](pressure150i.md). The determinant and four-vector logarithm there motivate the calculation. We will keep the four constant link directions as variables throughout. This avoids matching two large but cutoff-dependent contributions at a singular orbit.

All norms of arrays use counting measure. Identify SU(2) with the unit quaternions. Use
$$
 F_{ij}(x)=U_i(x)U_j(x+i)-U_j(x)U_i(x+j),\quad i<j,
 \qquad H=\tfrac{\beta}{2}\|F\|_2^2 .
$$
Put $E=N^2\sqrt{J/\beta}$. In §§2–5 assume $R\le J^4$. In the estimates $C_R$ denotes a bound by an absolute fixed polynomial in $R$ which may change between uses. In particular $C_R J^k N^2 E=o(1)$ for each fixed $k$. We specify the final aspect dependence separately.

## 2. Obtaining the coordinates

We may discard $\|F\|_2>K E$ at relative cost $o(1)$ for large absolute $K$. Indeed the cap of radius $\beta^{-1/2}$ at each link gives $P\ge\exp(-C V J)$ by Haar volume and the triangle inequality. Use the exponential on the discarded set. Independently flipping the signs of all wraps in each direction preserves every face and changes the sign of just that direction's axis holonomy at the origin. Work with positive real parts on all four axes and multiply by 16. Ties have measure zero.

Let $d$ be the forward gradient, and on one-forms also write $d$ for the ordinary curl. We use the map
$$
 U_i(x)=g_x e^{Y_i(x)}q_i g_{x+i}^{-1},\quad
 q_i=\exp(a_i/n_i),\quad g_0=1,\quad
 d^*Y=0,\quad \sum_xY_i(x)=0 .                                      \tag{2}
$$
Here $d^*$ in the constraint is the adjoint of the gradient, $a_i,Y_i$ are imaginary quaternions, $|a_i|<b=\pi/2+1/10$. Denote the space of allowed $Y$ by $S$. The following details ensure coverage, multiplicity and uniformity in dimension.

**A rough representative.** First choose a translated origin and set the tree of coordinate-ordered nonwrapping paths to identity. The four axis loops there are $h_i$. The reference with identity interior and wraps $h_i$ differs from each tree-gauged link by at most the sum of face chords on a fixed list of at most $C N^2$ faces, translated along with the origin. To obtain the list, move the added final step back through later coordinate runs, one unit square per interchange. On wrapping this produces the full run of length $n_i$ which is moved past earlier runs to the axis. Reversals cancel. The same assertion for $|h_ih_j-h_jh_i|$ uses the period rectangle. Conjugations preserve chord lengths. By Cauchy and averaging the translated square of each bound is at most $C N^4\|F\|_2^2/V$. Thus one translation gives total link error in $\ell^2$ at most $C N^2 E$ and all commutators at most $C_R E$, by averaging the sum of the squared link errors plus $V$ times the squared commutators. Moving any axis to this origin changes its real part by at most $C N^2 K E=o(1)$ by rectangular strips. Hence $a_i=\log h_i$ has length $\le\pi/2+o(1)$. The identity
$|h_i h_j-h_j h_i|=2|\operatorname{Im}h_i\times\operatorname{Im}h_j|$
gives $|a_i\times a_j|\le C_R E$.

The constant links $q_i$ have the very same axis loops and each face chord at most $C_R E/N^2$. Apply the same lists to their tree representative. Undoing its tree change now puts the original field within $C_R N^2E$ in $\ell^2$ of constant links. This construction requires no smooth global choice of the starting gauge.

**The local inverse.** Use vertex variations $\phi$ of mean zero with norm $\|d\phi\|_2$, constant variations with the norm of the corresponding constant left tangent $B_i=\delta q_i q_i^{-1}$ on the entire torus and $S$ with its Euclidean norm. At $Y=0$ the link derivative, in left increments $\delta U\,U^{-1}$ and up to a vertex conjugation, is
$$
       -D_q\phi+B+Y',\qquad
 (D_q\phi)_i(x)=\operatorname{Ad}_{q_i}\phi(x+i)-\phi(x).
$$
On each nonzero frequency $p_i=2\pi k_i/n_i$, put $u_i=e^{ip_i}-1$. Then $\|D_q(p)\|\le C_R|u|$ and
$\operatorname{Re} d(p)^*D_q(p)\ge c|u|^2 I$
in quadratic forms. Indeed in each direction diagonalize the individual rotation, of eigenphases $\alpha=0,\pm2|a_i|/n_i$. For $p_i\ne0$ in least absolute representatives the real ratio is
$\cos(\alpha/2)\sin((p_i+\alpha)/2)/\sin(p_i/2)$,
bounded below by a positive constant since $|\alpha|\le 2b/n_i<2\pi/n_i$. This uses no simultaneous diagonalization. Projecting onto gradients and their complement thus gives an inverse bounded by $C_R$.

Here are the dimension bounds for using this derivative. Fourier Cauchy gives
$$
 \|\phi\|_\infty\le(V^{-1}\textstyle\sum_{p\ne0}|u|^{-2})^{1/2}
                   \|d\phi\|_2\le C_R\|d\phi\|_2,\qquad
 \|\phi\|_2\le C N\|d\phi\|_2 .                                       \tag{3}
$$
The sum is at most $C N^4$ by shells. In an input ball of radius $\eta$ about the constant field, use $g=e^\phi$, $q'_i=e^{B_i}q_i$, and output coordinates $\log(U_i q_i^{-1})$. The derivative differs from the displayed linear map by at most $C_R\eta$ in operator norm. In detail each output is the log of
$e^{\phi_x}e^{Y_i}e^{B_i}e^{-\operatorname{Ad}_{q_i}\phi_{x+i}}$.
Use arguments $\phi_x,Y_i,B_i,(D_q\phi)_i$. The function vanishes when the last three vanish. Its first derivative in $\phi_x$ is bounded by a constant times the sum of their lengths, while differences of the other derivatives from those at zero are bounded by the sum of all four lengths. Use (3) in the first slot and $\ell^2$ bounds in the other three, with the sup norm bounded by the same norms. The derivatives used here are bounded on a fixed small ball of the finite-dimensional log and exponential maps. Also $n_i|B_i|\le C_R\eta$. For small enough $\eta$ inverse-polynomial in $R$, iteration with the inverse linear map is a contraction on that ball for output norm $\le\eta/(2\|L^{-1}\|)$ with $L$ the linear map. This proves local existence and uniqueness, with input size at most $C_R$ times the output size. A constant conjugation of the resulting $q',Y$ absorbs the value of the full gauge at vertex zero. Thus (2) exists initially with $\|Y\|_2\le C_R N^2 E$.

**Refinement.** Write $F^0=F(q)$ and $L_qY$ for the derivative of $F(e^Y q)$ at zero. The derivative has zero mean. Its symbol is obtained by subtracting the two terms
$$
 (Y_i+e^{ip_i}\operatorname{Ad}_{q_i}Y_j)\,q_iq_j,\qquad
 (Y_j+e^{ip_j}\operatorname{Ad}_{q_j}Y_i)\,q_jq_i .
$$
The nonlinear error in $\ell^2$ is at most $C\||Y|^2\|_2$, where the square is pointwise on links. For $Y\in S$ this is at most $C_R\|dY\|_2\|Y\|_2$ by (3) since ordinary curl has singular value $|u|$ on $S$. Also $\|L_qY\|_2\le C_R\|dY\|_2$ by the symbol. Initially $\|dY\|_2\le C\|Y\|_2=o(1)$, so $\|F^0\|_2\le C_R N^2 E$ and
$$
 \max_{i<j}|a_i\times a_j|\le C_R\|F^0\|_2 .                          \tag{4}
$$
This follows directly from the sines in the constant commutators and $\sqrt V/(n_i n_j)\ge R^{-2}$. Projection onto the axis of a longest $a_i$ gives a commuting tuple $a^c$ within $C_R\|F^0\|_2^{1/2}$, taking zero if all vanish. Indeed each discarded length is at most both the longest length and the cross bound divided by that length.

At a commuting tuple, in one simultaneous color the symbol is wedge by $w_i=e^{i(p_i+\alpha_i)}-1$ followed by face isometries. On $u^\perp$ its least singular value is at least $|u^*w|/|u|\ge c|u|$ by the preceding real-part estimate. The normalized symbol $L_q(p)/|u|$ and its first two derivatives in $a$ are bounded by $C_R$, since every differentiated link costs $O(1/\min n_i)$. Thus the lower bound persists, with $c/2$, along the short segment from $a^c$ to $a$. Orthogonality of $F^0$ and $L_qY$, and absorption of the nonlinear error, now give
$$
              \|F^0\|_2+\|dY\|_2\le C_R K E .                        \tag{5}
$$

**Multiplicity.** Use the region $|a_i|<b$, $\|F^0\|_2\le C_R K E$, $\|dY\|_2\le C_R K E$, with fixed polynomial bounds enlarged to include (5). Each axis product of $e^Yq$ differs from $e^{a_i}$ by at most $C N\|Y\|_\infty\le C_R N E$. If two representations give the same field then their $a$'s differ by at most $C_R N E$ by the pinned origin and Lipschitz inversion of the exponential on this ball. Along the tree the connecting gauge $h$, with $h_0=1$, is within $C_R N E$ of identity by transport of the two fields. Write $h_x=e^{\phi_x}k$ with $\phi$ of zero mean. To see this, solve $V^{-1}\sum_x\log(h_x e^{-\xi})=0$ near zero by adding this mean to $\xi$ in the iteration. Its derivative after addition is $O(\max|h_x-1|+|\xi|)$, so $k=e^\xi$ is equally close. Absorb $k$ by conjugation. The resulting $\|d\phi\|_2$ is $O(C_R N^2 E)$: each difference is bounded by a constant times the two $Y$ lengths, the difference of the constant links and $|h_x-1|/\min n_i$ by the gauge equation and smoothness of log. Sum in $\ell^2$, using $\|Y\|_2\le C_R N E$. The constant tangent norm for the difference of the backgrounds is also $O(C_R N^2 E)$. Both representations are therefore in the same inverse ball just proved, based at the first constant field. This forces $\phi=0$, and pinning gives $k=1$. The map is one-to-one there. In particular the positive sector contains the full indicated small-field region for $|a_i|\le1$ and is contained in the region with $|a_i|<b$ up to the discarded measure.

## 3. The two determinants

Use Euclidean measures in the indicated real subspaces. Let $j(a,Y)$ be the absolute volume of the differential of (2), in left link increments, with the following input conventions. Use mean-zero vertex increments with the **ordinary** Euclidean measure, $S$ with its induced measure and constant left tangents measured in the orthonormal constant link basis. Vertex increments are taken in the frame before applying $g$. Replacing pinned increments by their mean-zero parts multiplies volume by $V^{-3/2}$: for each color, projection from the pinned hyperplane to the mean-zero hyperplane has determinant in modulus $1/\sqrt V$ by their unit normals. The omitted constant vertex action is simultaneous conjugation of $Y$ and $q$ and lies exactly in their tangent columns. Passing from $da$ to constant tangents multiplies by
$$
 V^3 H_0(a),\qquad H_0(a)=\prod_i\left(\frac{\sin(|a_i|/n_i)}{|a_i|/n_i}\right)^2 ,
$$
since $\prod_i(\sqrt V/n_i)=V$. This sinc factor follows from polar coordinates on the unit three-sphere. The unnormalized vertex integrations contribute $(2\pi^2)^{V-1}$ against the link normalization $(2\pi^2)^{-4V}$. Thus after the gauge integrations and before the sign factor the measure in this chart is
$$
        (2\pi^2)^{-3V-1} V^{3/2} H_0(a) j(a,Y)\,da\,dY .             \tag{6}
$$

In (5) and its enlarged region,
$$
      |\log(j(a,Y)/j(a,0))|\le C_R N^4\|Y\|_\infty .                 \tag{7}
$$
For this relative bound normalize the vertex columns by $|u|^{-1}$ per mode, so the zero-field inverse is bounded as in §2. The differential changes by a matrix of norm $\le C_R N\|Y\|_\infty$ and Hilbert–Schmidt norm $\le C_R N^2\|Y\|_\infty$. Indeed in link increments the vertex columns change by $(I-\operatorname{Ad}_{e^{Y_i}})\operatorname{Ad}_{q_i}$ on the shifted vertex, and the other columns change by pointwise $O(|Y_i|)$ in the adjoint or exponential derivative. Use $\sum_{p\ne0}|u|^{-2}\le C N^4$ for the first columns. The operator error is $o(1)$ by (3), (5). Multiply by the inverse and bound the trace norm by the Hilbert–Schmidt norm times the square root of the dimension, then integrate the log determinant derivative. This proves (7) and nonsingularity.

Write $\mathcal J(L_q)=\sqrt{\det_S L_q^*L_q}$. The combination remaining after Gaussian integration is
$$
             K(a)=D^3\,j(a,0)/\mathcal J(L_q).
$$
At a commuting tuple let $a_i=t_i e$ with a common unit $e$, $\theta_i=2t_i$, and
$\mu_\theta(k)=4\sum_i\sin^2((2\pi k_i+\theta_i)/(2n_i))$. Then
$$
        K(a)=\left(D\Big/\prod_{k\ne0}\mu_\theta(k)\right)^2 .       \tag{8}
$$
Indeed for each color and nonzero frequency the vertex column projected off $S$ has length $|u^*w|/|u|$. The three singular values of wedge by $w$ on $u^\perp$ are $|w|,|w|,|u^*w|/|u|$, by projection onto $w^\perp$. The quotient is $|w|^{-2}$. Complexification counts all frequencies for the real determinant, with twists $0,\theta,-\theta$. The constant columns have volume one. This also checks $K(0)=1$.

On the segment in §2 the Hessian of $\log K$ is bounded by $C_R N^2$. In the normalized vertex and curl matrices, first derivatives have norm $\le C_R/(N|u|)$ in each frequency block and second derivatives $\le C_R/(N^2|u|^2)$. Apply the two derivatives of log determinant to the Gram matrices of these blocks, whose inverses are bounded by $C_R$, and sum. At $a^c$ the first derivative in the discarded directions vanishes by invariance under a simultaneous half-turn around the chosen axis. Equations (4)–(5) therefore give
$$
          |\log K(a)-\log K(a^c)|\le C_R N^2 E=o(1).                 \tag{9}
$$
This cancellation avoids a loss of order $\sqrt E$ in the determinant comparison.

Two explicit bounds on (8) suffice. For any $|t_i|\le b$,
$$
             K(a^c)\le C R^4,\qquad
             |\log K(a^c)|\le C_R |t|^2 .                            \tag{10}
$$
For the first, the full heat trace with twist is at most the untwisted one by expanding the exponential of the adjacency matrix in walks with phases. On deleting index zero the trace excess is at most $1-e^{-z\mu_\theta(0)}$ at time $z$. Integrate against $dz/z$ up to $N^2$ to get at most $C+\log(1+N^2\mu_\theta(0))$. Beyond $N^2$ the deleted twisted trace is bounded by $\sum_{k\in\mathbb Z^4\setminus0}\exp(-cz|k|^2/N^2)$ using least absolute representatives and $2b<2\pi$. Its integral is bounded. Use $\log(x/y)=\int_0^\infty(e^{-zy}-e^{-zx})\,dz/z$ and $N^2\mu_\theta(0)\le C R^2$.

For the second bound introduce the twists one direction at a time. At fixed transverse indices other than the all-zero tuple the full product along direction $i$ is
$2(\cosh(n_i\omega)-\cos\theta_i)$ where $2\cosh\omega=2+$ the transverse eigenvalue. This follows by multiplying the two linear factors in $e^{\pm i(2\pi k_i+\theta_i)/n_i}$ over the roots of unity. The log change is at most $C\theta_i^2/(\cosh(c|k_\perp|/R)-1)$, summable with polynomial cost in $R$. At zero transverse index use the product over $k_i\ne0$ directly. Its log is even in $\theta_i$, and the absolute second derivative is bounded by $C\sum_{k_i\ne0}|k_i|^{-2}$ by differentiating the sine eigenvalues with the nonnegative transverse eigenvalue added. This proves (10).

## 4. Uniform integration of the errors

We spell out why the extensive number of coordinates in (6) is harmless in this range. Take $a$ with $\|F^0\|_2\le C_R K E$. By the commuting approximation the same bounds on $L_q$ hold as above. On $S$ take the Gaussian density proportional to $\exp(-\beta\|L_qY\|_2^2/2)$, of dimension $9(V-1)$. Each real link component has variance at most $C_R/\beta$ by the Fourier bound (3) and the lower bound on $L_q$. Thus $X=\sqrt\beta\|Y\|_\infty$ has
$\Pr(X>x)\le C N^4\exp(-x^2/C_R)$.
The Gaussian probability of $\|dY\|_2\le C_R K E$ tends uniformly to one by the squared norm of a standard Gaussian and $V\le N^4$.

On this region the nonlinear error in the face array has norm at most $C N^2\|Y\|_\infty^2$, which is also at most $C_R E$ by (3) and $N^2 E=o(1)$ with polynomial slack. Hence (7) and orthogonality give
$$
 \left|\log\frac{j(a,Y)}{j(a,0)}
           -H+\frac\beta2(\|F^0\|_2^2+\|L_qY\|_2^2)\right|
       \le C_R\left(\frac{N^4}{\sqrt\beta} X +N^2 E X^2\right).
$$
Both coefficients tend to zero even after any fixed log power. The exponential of this upper bound has expectation $1+o(1)$: split at $X=C_R J$ with the polynomial chosen large enough and integrate the displayed Gaussian tail beyond. The same estimates give the matching lower bound on the truncated region. A uniform worst-case substitution for $X$ inside the extensive determinant would lose this conclusion.

It follows from (6) and the Gaussian integral that $P$ is squeezed, up to relative $1+o(1)$, by
$$
 16(2\pi^2)^{-4} c_\beta^{3(V-1)} V^{3/2}D^{-3}
 \int_{\mathcal A} e^{-\beta\|F^0\|_2^2/2} H_0(a) K(a)\,da ,          \tag{11}
$$
using $\mathcal A=\{\|F^0\|_2\le C_R K E,\ |a_i|\le 1\}$ below and replacing $1$ with $b$ above. Here $K$ without argument is the large cutoff constant. These bounds use injectivity also for the lower integral, which lies in the positive sector even if some of its fields exceed the original energy cutoff.

## 5. The four-vector integral and the absolute constant

Set $z_i=n_i\operatorname{Im} q_i$, so $dz_i=H_{0,i}(a)\cos(|a_i|/n_i)\,da_i$ for the corresponding factor in §3. Put
$$
 x_i=\beta^{1/4} V^{1/4} z_i/n_i,\quad
 dz=\beta^{-3} dx,\quad
 \beta\|F^0\|_2^2/2= Q(x)=2\sum_{i<j}|x_i\times x_j|^2 .
$$
The Jacobian follows from $\prod n_i=V$ and three colors. The remaining cosines have bounded reciprocals.

We need the leading coefficient, not just the divergence. With Lebesgue measure on four copies of $\mathbb R^3$,
$$
   \int_{\max |x_i|\le T}e^{-Q(x)}dx
        \sim (\pi^6/2)\log T .                                       \tag{12}
$$
Partition according to which vector is longest. In its sector write it as $r e$ with surface measure $d\Omega$ on the unit sphere. The other three have the form $r y_j e+w_j/r$ with $w_j\perp e$. The volume is $dr/r\,d\Omega\,d^3y\,d^6w$. The constraints are $y_j^2+|w_j|^2/r^4\le1$. The exponent is
$$
 2\sum_j |w_j|^2+2\sum_{j<k}|y_jw_k-y_kw_j|^2+
                   2r^{-4}\sum_{j<k}|w_j\times w_k|^2 .
$$
At $r\ge1$ the bounded cube in $y$ and the first Gaussian dominate. As $r\to\infty$ integration over $w$ gives $(\pi/2)^3/(1+|y|^2)^2$ by the eigenvalues $1,1+|y|^2,1+|y|^2$ in each transverse component. The sum over four sectors of $\int_{[-1,1]^3}(1+|y|^2)^{-2}dy$ is $\pi^2$. Indeed radial projection from the four positive faces of the unit four-cube centered at zero with half-side one covers half the unit three-sphere by area, pairing each with its negative. Its surface Jacobian is $(1+|y|^2)^{-2}$ from the tangent Gram matrix. Multiply by $4\pi$ and integrate in $\log r$ to prove (12). The same domination bounds any annulus above radius one by a constant times its log width.

At bounded $R$ the upper box in (11) has $\max|x_i|\le C_R\beta^{1/4}$, and the lower box before the curvature restriction includes $\max|x_i|\le c_R\beta^{1/4}/J$. For $R\le J^4$ we can instead use the inner radius $\beta^{1/4}\exp(-\sqrt J)$, where $a$ tends to zero faster than every inverse log power. There (9)–(10) give $K(a)=1+o(1)$ on the curvature restriction and all cosines tend to one. Deleting the complement of that restriction in the unweighted $e^{-Q}$ integral costs $o(J)$ by extracting $\exp(-c\beta K^2 E^2)$ and integrating $e^{-Q/2}$ with (12) and rescaling. The radial logarithm inside is $J/4+o(J)$. At bounded aspect the outer annulus adds $o(J)$ by (10) and (12). For $R\le J^4$ the whole upper integral in $x$ is at most $C R^4 J$ by the first bound in (10) and the outer radius $C R\beta^{1/4}$. Thus the leading coefficient at bounded aspect is
$$
        \frac{16}{(2\pi^2)^4}\,\frac{\pi^6}{2}\,\frac14
                          =\frac{1}{8\pi^2}.
$$
This proves (1) and the aspect bounds. The log comes from an expanding range of nearly parallel vectors. Removing the constant modes or setting the holonomies exactly equal to central elements changes the answer.
