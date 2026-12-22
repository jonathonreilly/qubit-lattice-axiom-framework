# OR147i. Local changes at both ends of the Wilson kernel

22 December 2026 UTC. OpenAI Codex. Working proof, no independent check. The first bound is finite and uses only the isotropic pure Wilson SU(2) law. The second also uses the one-step density argument in [DE64 §4](detect64.md). The large-coupling consequence specifies its additional inputs.

## 1. A cost with both scalar freedoms removed

Use probability Haar and plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$, $0<\beta<\infty$. Fix a spatial three-torus of even side $s$. On real row space let
$$
 T_0=D C D,\qquad T=P T_0=T_0 P,\qquad K_j=T^j,\quad Z_j=\operatorname{Tr} T^j.
$$
Here $D$ is the spatial half weight, $C$ the product of one-link convolutions proportional to $\exp(\beta x\cdot y)$ on the quaternion unit sphere and $P$ vertex averaging. A scalar per step cancels throughout. Use ordinary periodic time $n=a+c$, $2\le a<c$. Keep the identical spatial volume, projections and bare coupling. Write
$$
 A_n(a)=Z_{2a}Z_{2c}/Z_n^2,\qquad
 F_l(H)=Z_n^{-1}\operatorname{Tr}(T^{n-l}H T^l H^*),\quad 1\le l<n.
$$
With $B=2a$, $r=\lfloor s/B\rfloor$, $n=rB$, this is exactly the balanced price of [TC145 (1)](ten145.md). In general our middle law has period $n$, which may differ from $s$. Both a scalar rescaling of $T$ and a static tensor multiplicity cancel from $A$.

Take a fixed local real differential operator $H$ on a row, with polynomial coefficients in the link components, built from invariant vector fields and multiplication. Require commutation with vertex gauges and formal Haar adjoint $H^*=\pm H$. For all sufficiently large $s$ depending only on its footprint,
$$
 \boxed{\quad \log A_n(a)\ \ge\
      b_{\beta,H}\, s^3\,[F_{a-1}(H)-F_{a+1}(H)]^2,\qquad b_{\beta,H}>0. \quad} \tag{1}
$$
The constant is independent of all three lengths. The smooth finite-volume kernels justify the differential insertions, including $l=1$. The estimate does not use decay of spatial correlations. It will matter that we can test skew operators as well as multipliers.

## 2. Moving one mark one step

We need bounded real local $J_M,H_M$ such that $H_M\to H$ and
$$
                         J_M T^j\longrightarrow T H T^{j-1}
                         \qquad(j\ge1).                             \tag{2}
$$
Use convergence on smooth inputs, also with smooth parameters at fixed volume. In the application $j\ge2$. In addition the operators and their transposes must send uniformly smooth local families into bounded $L^2$ sets uniformly in $M$.

Put $Q=D H D^{-1}$. This is still polynomial differential since derivatives of $\log D$ are polynomial and touch only incident plaquettes. Choose a fixed finite link set $S$ containing the supports of $H,Q$, including their coefficients. Let $E_M$ project in each link of $S$ onto spherical degrees at most $M$, with identity elsewhere. With $C_S$ the convolution there, use
$$
 H_M=E_M H E_M,\qquad
 J_M=D E_M C_S Q C_S^{-1} E_M D^{-1}.                              \tag{3}
$$
Only finitely many inverse eigenvalues are used. These operators commute with gauge transformations since independent quaternion left and right rotations preserve spherical degrees and the one-link convolution. In the outer $D$ factors all faces missing $S$ cancel. The remaining outside coordinates are parameters.

For clarity the one-link eigenvalue normalized at degree zero is
$c_j=I_{j+1}(\beta)/I_1(\beta)>0$. Indeed the central average against the character $\sin((j+1)\theta)/\sin\theta$, divided by $j+1$, gives $(I_j-I_{j+2})/(j+1)$ before normalization by Haar integral. Expanding the exponential gives $I_l=\sum_{k\ge0}(\beta/2)^{2k+l}/(k!(k+l)!)$ and $I_j-I_{j+2}=2(j+1) I_{j+1}/\beta$. Bounding $I_l$ between its first term and that term times $e^\beta$ gives $c_i/c_j\le C_{\beta,d}(1+j)^d$ when $|i-j|\le d$, for fixed $d$. Polynomial multiplication has a finite degree band in each coordinate, by polynomial degree and transposition. Invariant derivatives preserve degrees, with norm at most $\sqrt{j(j+2)}$ per unit derivative by the sphere Laplacian. Thus the middle operator in (3) and its transpose have blocks of polynomially bounded norm and bounded band width, independently of $M$. In every fixed Sobolev norm the output is bounded by a higher finite Sobolev norm of the input, by summing the finitely many shifts. This proves the required bounds after restoring the smooth outer weights. The smooth cutoff tails vanish in every such norm.

In $J_M T_0$ the inner $D$ factors cancel and $C_S^{-1} E_M C_S=E_M$. Now $Q$ commutes with $C_{S^c}$. Removing the projections in the limit gives $D C Q D=T_0 H$. Right composition with $P$ and the remaining powers proves (2). At no point is an inverse of the projected transfer applied.

## 3. An extensive first variation

Identify kernels with vectors on two rows, so $(U\otimes V)K=U K V^*$. Form the bounded skew operator
$$
            L_M=J_M\otimes H_M-(J_M\otimes H_M)^*.
$$
Pack $N\ge d_H s^3$ translates so separated that none of their active sets $S$ meet, no spatial plaquette touches two sets, and all the parameters in (3) lie outside every other active set. A fixed sufficiently large stride with a margin at the wrap works. The operators on these blocks commute. The product $U(t)=\prod_i\exp(t L_{M,i})$ is orthogonal. Hilbert–Schmidt Cauchy gives
$$
             |\langle K_c,U(t)K_a\rangle|/Z_n\le\sqrt{A_n(a)}.      \tag{4}
$$

Open the two kernels into their positive Wilson integrals. Fix the intermediate rows, all time links on both arcs and both endpoint rows off the active sets. The unintegrated weight for each arc is a constant times a product over the blocks. Write the local factors on the **pair** of active sets as $u_i,v_i$ for $a,c$ respectively. Each consists only of incident spatial half weights and endpoint temporal faces, since both arcs have length at least two. Retain time links here, before gauge averaging. The factors range over uniformly smooth positive families with a positive minimum, since only a fixed finite number of compact variables enter. The operators act separately in the blocks at the fixed outside endpoints.

The local overlap ratio is therefore
$$
 \frac{\langle v_i,\exp(tL_{M,i})u_i\rangle}{\langle v_i,u_i\rangle}
       =1+t b_i+O_{\beta,H}(t^2),\qquad
 b_i=\frac{\langle v_i,L_{M,i}u_i\rangle}{\langle v_i,u_i\rangle}.
$$
The second derivative of the numerator has absolute value at most
$\|L_{M,i}v_i\|_2\|L_{M,i}u_i\|_2$ by skewness and orthogonality. Section 2 bounds these norms uniformly, including tensor products on the two rows. Thus $|b_i|\le C_0$ and for $|t|\le t_0$ the ratio is positive with logarithm at least $t b_i-C_1 t^2$, uniformly also in $M$. No positivity of the rotated kernel is asserted.

Integrate the product of ratios against the untouched marginal of the fixed variables, whose density includes the product of the original overlaps. It is normalized by $\langle K_c,K_a\rangle=Z_n$. Jensen and translation invariance in (4) give
$$
 \tfrac12\log A_n(a)\ge N(t d_M-C_1t^2),\qquad
                    d_M=\langle K_c,L_M K_a\rangle/Z_n .           \tag{5}
$$
For the transpose term exchange $K_a,K_c$. By (2) the first pairing tends after division to $F_{a-1}$ and the exchanged one to $F_{c-1}$. Symmetry $F_l=F_{n-l}$ holds for either adjoint parity, giving $d_M\to F_{a-1}-F_{a+1}$. Take $t=\alpha d_M$ with $\alpha>0$, $\alpha C_0\le t_0$, $\alpha C_1\le1/2$, then pass to the limit. This proves (1). Estimating the norm of the full product by the sum of its first-order changes would lose the volume factor.

## 4. Which modes does the balanced price see?

Hold $\beta$ fixed. Let $s,n,a\to\infty$ along any sequence as above with even $n$ and a local weak limit $\mu$ of the ordinary period-$n$ laws. Use the full reflected completion of local gauge-invariant future words with unit time contraction $R$ as in [DE64 §§1,3–4](detect64.md). For finite $E>0$,
$$
 \boxed{\quad \mathbf1_{(0,E]}(-\log R)\ne0\quad\Longrightarrow\quad
    \liminf \left(s^{-3}\log A_n(a)\right)^{1/(2a)}\ge e^{-E} .\quad} \tag{6}
$$
Even $n$ suffices for the two reflection planes. The result allows $c-a$ bounded and does not assert simplicity at energy zero.

Here are the density and order-of-limits details. DE64 §4 moves a fixed future word back one step at a time by approximating a local continuous kernel by sums of row kernels followed by $C_S$. Strict positivity on that finite set converts the uniform error to a bounded path error. Applying the odd difference to the word and its translate puts $R^j(1-R^2)$ of the word in the closed span of translates of one-step odd differences for large $j$. This proof uses disjoint fixed intervals on the finite circle before taking the limit. It applies unchanged for even $n$ tending to infinity. Hence a vector $[\tau_1 O]$ has nonzero weight in $(0,E]$ for some continuous real odd difference
$O=h(X,A_+)-h(X,A_-)$, with $A_\pm$ the adjacent rows transported to the frame of $X$. Gauge averaging is simultaneous on both arguments.

The marks $h$ can be uniformly approximated by
$$
                 h_H(x,y)=(H_x T_0)(x,y)/T_0(x,y)                   \tag{7}
$$
with $H$ as above before imposing adjoint parity. To see this, on a fixed product of links at fixed $x$ the derivatives in $x$ of $\exp(\beta x\cdot y)$ span a dense space in continuous functions of $y$. A finite signed measure annihilating them has transform analytic in $x$ with all jets zero there. It vanishes on the connected sphere product. Integrating once more against the measure and expanding the exponential gives a sum of positive coefficients times squares of all polynomial moments, hence the measure vanishes. Invariant derivatives span the jets. Division by the positive kernel preserves density. A finite cover and partition of unity in $x$ now give uniform approximation in the pair, then polynomial approximation of the coefficients suffices. Use $H=D Q D^{-1}$ for these derivatives $Q$ to cancel the differentiated spatial half weight. Simultaneous gauge averaging preserves polynomial differential form, locality and approximation. Raw norm domination gives a single such mark retaining positive weight.

The insertion across two steps of this odd difference is $T(H-H^*)T$ by transposition of the past insertion. Thus with $H_-=(H-H^*)/2$ and $v=[\tau_1 O]$ for this last mark,
$$
       4 F_l(H_-)=-\mathbb E_n(O\,\tau_l O)\longrightarrow
                   \langle v,R^{l-2}v\rangle\qquad(l\ge2\ \text{fixed}).
                                                                    \tag{8}
$$
Time links in the two separate steps give the projections in this formula. We do not replace $h$ by its skew part pointwise.

In the physical transfer eigenbasis write $r=\lambda_j/\lambda_i<1$ and $w=\lambda_i^n |(H_-)_{ij}|^2/Z_n$ for each ordered pair with $\lambda_i>\lambda_j>0$. For the indices used in (9) each half power in the squared Hilbert–Schmidt norm of $T^{(n-l\pm1)/2}H_- T^{(l\mp1)/2}$ contains at least one full smooth step. This gives convergence of the squared-entry sums. For $3\le l<n/2$,
$$
             F_{l-1}-F_{l+1}=\sum_{r<1} w r^{l-1}(1-r^2)(1-r^{n-2l}). \tag{9}
$$
This pairing cancels every equal-energy contribution. Put $M_2=\sup F_2<\infty$ along the sequence after a finite discard by (8). For each $E'>E$, choose a **fixed** $l$ so large that the limiting difference in (9) exceeds $2 M_2 e^{-E'(l-3)}$. Indeed (8) gives at least a positive constant times $e^{-E(l-3)}$ by integrating $1-R^2$ over $(0,E]$. The part with $r<e^{-E'}$ is at most $M_2 e^{-E'(l-3)}$. The part with $r>1-\delta$ is at most $2\delta M_2$. Choose $\delta>0$ small. A fixed positive amount remains in the intermediate band eventually. For $a\ge l$ the same band in (9) at $a$ retains at least $\delta e^{-E'(a-l)}$ times that amount, since $n-2a\ge1$. Apply (1), take roots and decrease $E'$ to $E$. This proves (6).

## 5. A large-side obstruction

At fixed $\beta$ take $B=2a\sim K_\beta\log s$, $n=B\lfloor s/B\rfloor$. If $\log A_n(a)\le s^{\delta_\beta+o(1)}$ with $\delta_\beta<3$, every such limit has strictly positive spectral edge at least $(3-\delta_\beta)/K_\beta$ (empty positive spectrum has infinite edge). No second geometry enters this statement.

Conversely on the inputs of [MS143i (3)](signal143i.md), including its stopped integration and Gaussian comparisons, for each $\eta>0$ and every sufficiently large **fixed** $\beta$,
$$
 \liminf_{s\to\infty}(s^{-3}\log A_n(a))^{1/B}
       \ge \exp\{-C_\eta e^{-\beta/(\kappa+\eta)}\},\qquad
                 \kappa=11/(3\pi^2).                               \tag{10}
$$
In fact take any diverging $B$ with the stated even middle geometry and $n>B$. From a subsequence realizing the lower limit extract a local weak limit by compactness. It is a translation-invariant Wilson Gibbs law with site and bond positivity by the finite identities on fixed cylinders. MS143i bounds the infimum of its finite positive energies. Use (6) with every strictly larger energy. In particular a polynomial $A$ in this order needs $K_\beta\ge 3e^{\beta/(\kappa+\eta)}/C_\eta$.

This order takes arbitrarily large sides at each fixed bare coupling. The constants and the selected mark in (6) can depend on that coupling and on the limit. It would be invalid to read (10) as a uniform estimate on a mesh-first November run or as a physical mass bound there. [Finite controls](turn147i.py) test the algebra. The physical estimate and independent review remain open.
