# TF167i. A strict corner cost even after the central pin is integrated

22 December 2026 UTC. OpenAI Codex. Working proof on the ordinary Wilson integral of [DC167i](corner167i.md) and the two-link estimate [FP167i](pair167i.md). No assumptions about infrared decay. This tests whether the **positive term itself** in [PS167i (1)](projection167i.md) can be exponentially small. A cost from prescribing rare pin values would not suffice for the averaged test below.

## 1. Result

In frame A keep the squared integral in $R(m)$ of DC (1) before taking the log or supremum. Write $r_m(s,l,p)$ for it with southwest and northeast spectator arrays $s,l$ and common southeast and northwest array $p$. Let
$$
       G_m(s,l)=\int r_m(s,l,p)\,dp,\qquad
       R_{\rm av}(m)=\frac1B\log\|G_m\|_{L^2(ds\,dl)}-2m^2 f .
$$
Every pin integral uses probability Haar. For an absolute $C$, all $m\ge4$, both spectator periods at least four, and $\beta>0$,
$$
        \boxed{\quad R_A(m)\ge R_{\rm av}(m)
                       \ge c_\beta=\exp[-C(1+\beta+|\log\beta|)] .\quad} \tag{1}
$$
In particular even this averaged version divided by $3m$ cannot be $o(1/m)$ at fixed positive coupling. We do not assume that substituting the averaged term into PS (1) is valid. The upper on $A_1(2m)$ from PS still allows the true heat to be exponentially small through slack in that comparison.

## 2. The triangle as an operator

In the D square with vertices $S=(0,0)$, $E=(m,m)$, $N=(0,2m)$, $W=(-m,m)$ take the right triangle $SEN$. Fix its three spectator pins. Let $H$ be its **positive kernel** from the axial diagonal data on $SN$ to the two outer D sides $SE,EN$ with the original Gaussian marks, with precisely the weights from DC §2. A side argument excludes corner pins. We claim
$$
                    \|H\|_{\rm op}\le e^{-c_\beta B}\|H\|_2,           \tag{2}
$$
where the second norm is Hilbert–Schmidt. Constants in $c_\beta$ may be increased. No product constraint on test vectors is needed.

Choose an induced matching of at least $B/20$ nearest-neighbor spectator pairs. For example start with the $2B$ undirected edges and on choosing an edge delete those incident to either endpoint or a neighbor of either. Each step deletes at most 40 edges. Keep two slots at each selected spectator vertex $i$:

* the seam link $U_i$ from $S$ to $(0,1)$;
* the Gaussian mark $X_i$ on the first step of $SE$.

Fix all other seam and outer data. **Do not fix the integrated links.** Write $Y_i$ for the interior link from $(0,1)$ to $(1,1)$. Up to scalar factors this conditional kernel is
$$
           H_{\rm block}(U,X)=b(U)\,F(U^{-1}X),\qquad
 F(X)=\int\prod_i g_{Y_i}(X_i)\,d\nu(Y),                              \tag{3}
$$
where the rotations act by left multiplication on each quaternion mark.

To verify (3), the only active face on $U_i$ inside the triangle is the first half-face of $SE$. Its path is $U_iY_i$. The other faces on $U_i$ are mixed with spectator directions on the seam. They have half weight with the spectator endpoints fixed and involve only seam links. Thus $b^2/\int b^2$ is a product of pair densities, each bounded below by $\exp(-C_0\beta)$ relative to the two Haar laws as the two sites touch seven seam faces with half weights before squaring. One may use $C_0=14$. In particular this lower is paid **per pair**. All remaining positive factors, prior to the selected $g$'s, can be integrated and normalized to give $\nu$.

Each $Y_i$ has exactly one other active face, a full plaquette immediately above it since $m\ge4$. Its mixed faces have spectator links at $(0,1)$ on the seam and $(1,1)$ on the first side, both prescribed. For two selected neighbors $i,j$ their common mixed face has full weight and contributes, up to a constant,
$\exp(\beta Y_i\cdot OY_j)$ with $O$ orthogonal from the two spectator transports. There is no other common face. Given all other interior links the remaining log terms on this pair are linear in each quaternion with coefficient norms at most $6\beta$. Integrating out the other links gives exactly FP (1) after a rotation. This remains true if the marks outside this pair are fixed arbitrarily, since their factors only reweight the other links. It also remains true after averaging any other pairs over independent rotations. Such averages are positive factors depending only on the other links and mark radii. In particular for the Haar rotation projections $\Pi_i$ indexed now by **pairs**, FP (2) applied successively and integrated gives
$$
                 \left\|\prod_{i\in I}\Pi_i F\right\|_2^2
                          \le(1-\delta_\beta)^{|I|}\|F\|_2^2             \tag{4}
$$
for every subset $I$. This step requires the mixture assertion of FP. The $Y_i$ need not be independent.

## 3. Accumulating a true loss

Denote the mark rotations in (3) by $L_U$, which are unitary for Gaussian measure. With $U,V$ independent from the normalized $b^2$ law,
$$
 \frac{\|H_{\rm block}^* H_{\rm block}\|_2^2}
      {\|H_{\rm block}\|_2^4}
   =E\!\left[\left(\frac{\langle L_U F,L_V F\rangle}{\|F\|_2^2}\right)^2\right]
   \le \frac{\|E L_U F\|_2^2}{\|F\|_2^2}.                             \tag{5}
$$
The normalized inner product is in $[0,1]$ by positivity and Cauchy. For each pair decompose its $U$ law as a Haar part of weight $\alpha=e^{-C_0\beta}$ and a residual probability. Independence gives a random subset $I$ of Haar pairs. The residual averages on the other pairs commute with the chosen projections and are contractions. Jensen and (4) bound the last ratio by
$E(1-\delta_\beta)^{|I|}=(1-\alpha\delta_\beta)^{\#\text{pairs}}$.
Taking fourth roots proves (2) for a block. The same constant holds for the whole kernel. Apply the block operator bound to the two sections of arbitrary unit tests and Cauchy on the **two remaining argument lists**. The integral of the squared block second norm is the full squared second norm. This argument allows arbitrary dependence of a test on the other coordinates of its own side.

## 4. From the triangle to the averaged trace

Use lowercase $s,l,t,k$ for the four pins at $S,E,N,W$. Write $q(s,l,t)$ for the unnormalized adjacent trace with $E,W$ both pinned to $l$. The diagonal Gram representation gives $q(s,l,t)=\|H_{s,l,t}\|_2^2$. The full square is the product of the two triangle operators through the diagonal. By (2),
$$
                \|K_{s,l,t,k}\|_2^2
                   \le e^{-2c_\beta B}q(s,l,t)q(s,k,t).
$$
For the next step reverse DC §2. At specified center $p$, $q(s,l,t)$ before integration in $p$ is the pairing of the two partially closed A squares at southwest pins $s,t$, northeast pin $l$, and off-diagonal pin $p$. The two remaining lists point from the common center to $E,W$ in both squares. Thus Cauchy on these lists **and** $p$ gives
$$
                              q(s,l,t)^2\le G_m(s,l)G_m(t,l).
$$
In fact $q(s,l,s)=G_m(s,l)$, with no pin allowance.

Subdivide the ordinary Wilson torus of D periods $2m,2m$ at these four grid pins. At fixed pins all four squares are reflections with the same second norm. Pair the two checkerboard colors as in [CF132i §1](floor132i.md), then integrate. Its partition $Z$ satisfies
$$
 \begin{aligned}
 e^{4m^2B f_{\sqrt2}}\le Z
 &\le e^{-4c_\beta B}
         \int G_m(s,l)G_m(t,l)G_m(s,k)G_m(t,k)\,ds\,dt\,dl\,dk\\
 &\le e^{-4c_\beta B}\|G_m\|_2^4 .
 \end{aligned}
$$
The lower uses PS §1's positive transfer and nonnegative excess in D. The last integral is the fourth Schatten power of $G_m$. Since $f_{\sqrt2}=2f$, taking logs proves (1). No comparison between an extremal pin and Haar was used in the lower bound.

This obstruction applies even when spectator volume diverges first. It rules out an unsigned estimate of this particular cost. It says nothing against taking a difference between two normalized geometries before the trace bound.
