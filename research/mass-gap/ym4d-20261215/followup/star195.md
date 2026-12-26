# ST195. Two unstable directions even with a positive six-face sum

26 December 2026 UTC. Working argument on ordinary four-dimensional SU(2) Wilson tori with all periods at least four, unit quaternion metric and unscaled action $V=\sum_p(1-\operatorname{Re}U_p)$. For a positive link $e$, let $J_e$ consist of $e$ and all other links on its six faces, a total of nineteen. Write $S_e=\sum_{p\ni e}\operatorname{Re}U_p$, so the diagonal Hessian block is $S_e I_3$. At **every** configuration,
$$
 S_e\le6/5\quad\Longrightarrow\quad
 \lambda_2\big((\operatorname{Hess}V)_{J_e,J_e}\big)\le-3/610 .    \tag{1}
$$
The eigenvalues are ordered upwards with multiplicities. This also applies when the norm of the six-staple sum is at most $6/5$, since $S_e$ is its component along the link. All nineteen links must be varied.

## 1. A trial space on the actual faces

Orient each incident face to start with $e$ traversed positively. Let its holonomy be $a+v$ with $v$ imaginary, $a^2+|v|^2=1$. Along simultaneous link geodesics the varying product is
$$
   \exp(s X_0)\exp(s X_1)\exp(s X_2)\exp(s X_3)(a+v).
$$
Here $X_0=u$ is the common velocity of the center in the left multiplication convention. Each other velocity is transported by the preceding product at $s=0$, first reversing by negative adjoint transport for a backwards link. These changes of frame are orthogonal. Differentiating the face cost twice at zero gives
$$
  a\sum_i |X_i|^2+
      2\sum_{i<j}(aX_i+v\times X_i)\cdot X_j .
$$
In particular every mixed block has norm at most one.

On this face choose all three other velocities parallel to
$w=a u+v\times u$. Give the opposite link velocity $-c_o w$ and the two perpendicular links velocity $-c_s w$. Coefficients may depend on this face. The eighteen other links are distinct, so this specifies a linear trial vector $z(u)$ without conflicts. All other velocities vanish.

On faces outside the six, each of the eighteen links costs at most five times its squared norm in diagonal terms. The only remaining mixed terms join perpendicular neighbors at the same endpoint of $e$ in distinct transverse axes. Indeed the six opposite links are parallel and no two are unit translates, and each meets the varying perpendicular links only on its own central face. At either endpoint a perpendicular neighbor has four partners, the two signs of each of two other axes. Opposite-end parallel partners on the same side are already on their central face. Thus $2|X||Y|\le |X|^2+|Y|^2$ pays at most four additional squared norms per perpendicular neighbor. The period restriction prevents identifications and extra adjacencies.

Keeping the exact central faces, the cross products between the three parallel trial velocities on each of them vanish. Therefore
$$
 \operatorname{Hess}V(z,z)\le S_e|u|^2+
  \sum_{p\ni e}|w_p|^2
  \left[5c_o^2+18c_s^2+a_p(c_o+2c_s)^2-2(c_o+2c_s)\right].
$$
Set $b=1/5+2/9=19/45$ and $(c_o,c_s)=(1/5,1/9)/(1+b a_p)$ on each face. The bracket is $-1/(b^{-1}+a_p)$, and
$$
  |u|^2\le |z(u)|^2\le
  \big[1+6((9/26)^2+2(5/26)^2)\big]|u|^2 < 3|u|^2
$$
for $u\ne0$. Since $|w|^2=|u|^2-(v\cdot u)^2$, the subtracted matrix is
$$
   B=\sum_{p\ni e}\frac{I-v_p v_p^T}{b^{-1}+a_p}.
$$

## 2. The second direction

Write $B=hI-C$, with $C\ge0$ the sum of the weighted outer products. Its second largest eigenvalue is at least $h-\operatorname{tr}(C)/2$ since the middle eigenvalue of $C$ is at most half its trace. Thus on a two-plane the subtracted quotient is at least
$$
 \frac12\sum_{p\ni e} f(a_p)\ge 3f(S_e/6),
 \qquad f(x)=\frac{1+x^2}{b^{-1}+x}.
$$
Indeed $f(x)=x-b^{-1}+(1+b^{-2})/(b^{-1}+x)$ is convex with $f'<1$ on $[-1,1]$. Hence $3 f(S/6)-S$ decreases and at $S=6/5$ is $9/610$. The image of this two-plane under $z$ has Rayleigh quotient at most $-3/610$ whenever $S_e\le6/5$. This proves (1).

With the probability Wilson law proportional to $e^{-\beta V}$, [NP194 (1)](patch194.md) now gives, for every sufficiently large $\beta$ and every one-form $y$ in the full classical Hodge band through $c\beta$,
$$
    E\sum_e {\bf1}_{S_e\le6/5}|y_e|^2
                \le C e^{-c'\sqrt\beta}\|y\|^2 .
$$
Use its fixed threshold $3/610$, prescribed nineteen-link sets, and keep just the anchor components. Constants are absolute, also for independent products with a joint band. For any **one fixed** star, [HC195 (1)](columns195.md) with $k=2$ similarly gives a conditional scalar lower $c\beta\|g\|^2$ on functions supported on $S_e\le6/5$ at large $\beta$ with all nineteen variables free. Freezing some of those links removes trial directions. In particular this is compatible with [CW195](critic195.md). Neither the nearly flat modes nor arbitrary single-line events are excluded.

[Finite checks](star195.py) differentiate raw plaquette products on genuine periodic fields and test both the trial comparison and the second eigenvalue, including a wrong transport sign. Main and open PR searches for SU2 Wilson star Hessian and Wilson plaquette Schur complement found no matching construction. The search on lattice saddles found numerical work on [cooling by Margarita García Pérez and Pierre van Baal](https://arxiv.org/abs/hep-lat/9403026). No inference from a numerical saddle is used. No independent or formal verification.
