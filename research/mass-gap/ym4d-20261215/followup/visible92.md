# VS92. Avoiding an exponentially rare intact patch at arbitrarily late times

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent verification open. Uses [CU92](currents92.md), [ME92](mesh92.md), [RT70 §1](rate70.md), the full-box annulus estimate in [MF70 §2](field70.md) extending [PL70 §4](plane70.md), and [H17.3](heat17.md).

Use the torus of CU92 with $n=4d$, $V=l^3$. Independently erase each link with probability $1/36$, disclosing holes. Read $r$ consecutive steps starting at zero and another $r$ starting at $d$, including the $r+1$ spatial rows and intervening transports of each, in the two respective records $B,C$. For every $\delta>0$, sufficiently large dyadic $m$, $\beta\ge m^{12}$, $1\le r\le m$ and $l,d\ge C_\delta m$,
$$
      \boxed{\qquad I(B;C)/V\ \ge\
                     c_\delta r^2 m^{-5} e^{-\delta d/m} .\qquad}    \tag{1}
$$
The prefactor no longer contains the probability of seeing all links of a growing patch. The longer comparison length of CU92 (3) remains important for excluding faster eventual rates. Here the length is shorter and the prefactor is polynomial. One can take $d$ arbitrarily large after choosing $\beta,m$.

## 1. The raw input in this shorter range

Use $H,O,M,B_{am}$ of CU92 §3 and RT70 §1, $\lambda=\sqrt\beta\ge m^6$. We need
$$
                 |\sqrt m\, E O_0 B_{am}|\ge c a^{-9}              \tag{2}
$$
for fixed $a\ge4$ a multiple of four, taking sufficiently large fixed margins depending on $a$ and then large $m$. The length restriction of PL70 (1) does not cover this range. Here are details of the extension, specifying which earlier estimate is needed.

Use the characteristic equation of RT70 (4) on the same time-last grid and cut Green lift at fixed enlargement $K$. The source $q$ is one of the magnetic arrays or the **multiplied** electric array in that formula. Its first norm is $O(m^2)$ and the two cut potentials $h,l'$ (curl adjoint and curl applied to the convolution) are supported in the lift and bounded by $C_K\log(2m)/m$. This follows by summing the first difference kernel over each marked layer. The scalar identity is
$$
                 q=d_{\rm c}h+d_{\rm c}^*l'+\psi*q .
$$
For the last term use exactly the full-box estimate of MF70 §2, first bullet, in the geometry of PL70 §4. For weights of size $O_K(m^{-2})$ on this lift the first norm of the transported face sum is at most an absolute constant times the counting second norm plus $o_K(1)$. The annulus weights here have counting second norm $O(K^{-2})$, since $\psi$ has size $O((Km)^{-4})$ on $O((Km)^4)$ sites. This input uses only the deterministic weights and orientations. No electric phase or estimate for a derivative of an electric source is needed.

For the local terms one can use crude estimates. All comparisons of two paths of length $O_K(m)$ at adjacent sites, closed by a bounded terminal word, cost $O_K(m^2/\lambda)$ in second norm by rectangular sorting and H17.3. In pairing $d_{\rm c}h$ with the transported scaled faces, rotate each signed incidence to the frame at its link, using that bound times the bounded second norm of the face. The aligned sum gives the action derivative with field $a_h$ as in RT70 (4). Any Haar divergence from differentiating its transport costs at most $O_K(m/\lambda)$ per unit coefficient, even counting the path absolutely. For $d_{\rm c}^*l'$ do the same at each elementary cube. The product of the six coherently based oriented boundary faces in the cube order is identity by edge cancellation. The linearized sum of scaled imaginary parts therefore costs $O(1/\lambda)$ in first norm by the product remainder and the second moments. Altogether the first-norm cost before pairing with any phase is at most
$$
             C_K m^4\,{\log(2m)\over m}\,{m^2\over\lambda}=o_K(1).
$$
In differentiating a magnetic combination $U(f)$ along $a_h$ the principal aligned term is $\langle d_{\rm c}h,f\rangle$. The differentiated face has an additional error $O(1/\lambda)$ from replacing its unscaled word by identity. The same alignment bound and differentiating up to $O_K(m)$ transport links give total error at most $C_K m^2(\log(2m)/m)(m^2+m+1)/\lambda$ in first norm. On the source differences the Green function is uncut, so the principal term is the projected pairing in RT70.

This gives both estimates in RT70 (4) at these shorter lengths. In particular the magnetic characteristic equation first gives the phase mean for a pair of unit colors $\xi,\eta$ as $\exp[-v-(\xi\cdot\eta)c(a)]$ to arbitrary accuracy. Adjoining the multiplied electric source paired with $\xi$ multiplies this by $i(\xi\cdot\eta)k_*(a)$ to that accuracy, by the lattice multiplier calculation in RT70 §1. Integrating with the extra $i$ gives (2) by its shifted Poisson bound. Fix $a$ before the accuracy. This use of the annular estimate and of the earlier lattice pairing remains subject to their independent checks.

## 2. A row field that can be evaluated when needed

Use the ME92 reconstruction at the central magnetic bump in each cell, keeping the vector before taking its length. Use a smaller square of radius $\lfloor m/3\rfloor$ and planes $|x_3|\le m/6$, so the entire construction avoids the shifted active links at first coordinate $m/2+O(m/16)$. The support of the bump with its $O(k)$ collar still fits inside the central quarter of each square. Here $k=\lceil K_1\log m\rceil$ with a sufficiently large constant. In the full coordinate tree gauge used only for comparison, and writing the observed vector in that frame at its root, the proof of ME92 (4)–(5) gives vector error tending to zero in probability. Put zero on failure.

For each active first-direction link $e$ at $x$ with odd second coordinate use the following success event $A_e$ on **flags only**.

1. The magnetic construction succeeds. All edges of the outgoing step faces incident to $e$ are present, including $e$. Require also the edge from $x$ to $y=x+e_2$ open, where $e_2$ is the positive second coordinate vector.
2. From $y$ there is an observed path to the magnetic root of length at most $Cmk^3$ using no active link, inside this cell of the starting spatial row. Choose a shortest such path, with ties decided from the geometry.

Uniformly in $e$ we have $\pi_e=\Pr(A_e)\ge c>0$. To see this work in the $13$ plane at the **even** second coordinate of $y$, in a square of radius $m$. All its links are inactive. Use the same crossing grid as in ME92 §1. An open arm from $y$ out to $10k+3$ in that plane meets the grid. Failure of the arm costs at most the dual circuit sum in ME92 §2. To join this grid to the magnetic one at height $x_3=0$, choose $\lfloor k\rfloor$ sites on their common first-coordinate line with $|x_1|\le m/32$, spaced by $30k$ or more. At each require an arm of that length in **both** planes, where the required displacement is $10k+3$. This costs at most twice the same failure bound by a union bound. Across sites the local arm events are independent. With probability $1-o(1)$ some site works and all required grids exist. The two arms there meet the respective grids within $O(k^2)$ steps. The distance then follows from the crossing lengths and the bridges in ME92. The remaining list of incident faces and the connector requires at most 17 links. A union bound for their failure, the one arm failure at $y$ and the $o(1)$ failures gives the claim.

Apply $\nabla\Phi$ to the observed vector, transport the result back along this path and the connector to $x$, and multiply by $\sqrt m\,w_e\mathbf1_{A_e}/\pi_e$. Use zero on failure. Denote this row field by $\widehat H$. For fixed flags it reads **values** only on inactive spatial links, although some flags concern active or temporal links. The weighted outgoing score $\widehat S^+$ is observable by the first success requirement. Its field norm is absolutely bounded by $m\sum_e w_e^2\le C$ in squared norm up to a constant, since $\nabla\Phi$ is bounded. Lists of disjoint padded cells work simultaneously.

Let $\bar H=E_{\rm mask}\widehat H$ as a function of the raw field. It depends only on the starting row's inactive links. We have
$$
                      E|\bar H-H|^2=o(1).                          \tag{3}
$$
Indeed subtract $\mathbf1_{A_e}H_e/\pi_e$ before taking the mask mean, which removes the effect of failed links exactly. In the full tree gauge any chosen path on success differs from identity by $O(m^2 k^3/\lambda)$ in second norm, uniformly for fixed flags, by the edge bound in ME92 §3. The original transports satisfy the same bound. The vector error just proved, boundedness, continuity with bounded derivative and rotation equivariance of $\nabla\Phi$ give a vanishing second moment for the difference of the transported gradients on success, uniformly per edge. Sum with $m w_e^2$ and use Jensen. No independence of success and reconstruction error has been used.

## 3. Why the error need not beat an exponentially small covariance

For a bounded inactive-link field $D$ on one row, the outgoing score satisfies
$$
                       E(S_D^+)^2\le C E|D|^2 .
$$
Use the single-row unitary substitution of CU92 (1) and differentiate the **partition ratio** twice at displacement zero, where it attains its maximum of one. The negative step log second derivative is bounded above by $C|D|^2$. Use the incoming analogue and Cauchy for $O_D$. For $D=\bar H-H$, the skew insertion and variance argument of CU92 §3 now give
$$
 0\le -E O_{D,0} O_{D,2am}\le C E|D|^2/m .
$$
Reflection at $am$ bounds $|\sqrt m\,E O_{D,0}B_{am}|$ by $C(E|D|^2)^{1/2}$. Thus (2) holds for the **averaged** field $\bar H$ with half the constant for large $m$. The secant argument applies afresh to that field, yielding $-E O_{\bar H,0} O_{\bar H,t}\ge c a^{-18}m^{-1} e^{-c_a t/m}$ throughout $2am\le t\le2d$ with $c_a\to0$.

Finally fix all flags. Both lists of observable outgoing scores obey CU92 (1) with a common constant. Apply its entropy argument to their cross moments, then average the **squares** over the flags. Jensen bounds each below by the square of the averaged cross moment. The average itself is exactly the cross moment for $\bar H$ on each side by independence of the two groups of flags and linearity of the score. This uses no independence within a group. That moment is a quarter of the corresponding odd pair by substitution. Keep matching spatial cells and all $r^2$ time pairs, choosing $a$ sufficiently large for the prescribed $\delta$ before taking size thresholds. Their lags are between $d-m+1$ and $d+m-1$. This proves (1).

At $r=m$, $d$ a sufficiently large fixed multiple of $m$, the lower is of order $m^{-3}$. At $r=1$ the power at that spacing is weaker than in ME92. The period and margin conditions differ, and (1) also reaches lags arbitrarily larger than $m$. The proof gives no control of an upper at these late times.
