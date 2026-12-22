# ER171i. Erase one color on one of the two observed rows

22 December 2026 UTC. OpenAI Codex. Working proof on the ordinary Wilson law. No framework input. Independent checks open. Related comparisons are [FL64 (1)–(3)](flow64.md) for different pins and [PC170i (1)–(2)](curvature170i.md) for the whole two-row divergence. We will use a conditional part of that divergence. It keeps even the two neighboring rows and all temporal links fixed.

## 1. Laws and losses

Use isotropic pure Wilson SU(2) with cost $\beta(1-\operatorname{ReTr}U_p/2)$ per positive face, probability Haar, $\beta>0$, even spatial side $s\ge8$, $N=3s^3$. Use $K_i=(T/\|T\|)^i$ as a kernel, $G_i=\log\operatorname{Tr} K_i$, with both spatial half weights and integration over temporal links in the symmetric transfer $T$. Take integers $a,b\ge2$ with $n=a+b$ even. In two complete spatial rows $x,z$ put
$$
 A=K_a(x,z),\qquad B=K_b(x,z),\qquad Q=e^{-G_n}AB,\qquad
 w=N^{-1}E_Q|m_a-m_b|^2,\quad m_i=\nabla_x\log K_i(x,z).
$$
Products are pointwise. Use the round unit sphere metric on each link. Realize $Q$ by the endpoints of the $a$-arc in the ordinary period $n$ law. Now **duplicate the observed arc**. Given $x,z$, independently draw two ordinary length-$a$ bridges, including their temporal links. Write $P$ for the ordinary $2a$ circle with opposite pins $x,z$ and $\widehat Q$ for the duplicate experiment. With $g,g'$ the two arc integrands, $\int g=A=\int g'$ at given pins,
$$
  dP=e^{-G_{2a}}g g'\,d\omega,\qquad
  \frac{d\widehat Q}{dP}=e^{G_{2a}-G_n}\frac{B}{A}=:R .
$$
Here $\omega$ is product Haar. The second bridge in $\widehat Q$ has length $a$ even when $b\ne a$.

Color a spatial link by its direction and parity of the sum of its transverse coordinates. There are six colors of equal size and no spatial face meets two links of one color. For one color $C$ at $x$ let $\mathcal F_C$ contain **everything except those links**, in the duplicate experiment. Define, in nats,
$$
 \eta_{a|b}=N^{-1} E_{\widehat Q}\log(R/E_P[R\mid\mathcal F_C]).
$$
The choice of color is immaterial by translations and permutations. This is the mean divergence of the two conditional laws of $x_C$ divided by $N$. In particular $P(\cdot\mid\mathcal F_C)$ is a product of one-link Wilson conditionals. The numerator law need not factor.

For the ordinary period $u$ let $P_u[0,l]$ be the full path marginal over $l$ steps including its endpoints. Put
$$
 D_l=D_{\rm KL}(P_n[0,l]\Vert P_{2a}[0,l]),\quad 0\le l\le a,\qquad
 h_{a|b}=(D_a-D_{a-1})/N.
$$
Then
$$
 \boxed{\quad 0\le\eta_{a|b}\le h_{a|b}\le D_a/N,\qquad
 D_a+D'_b=G_{2a}+G_{2b}-2G_n .\quad}                              \tag{1}
$$
The prime exchanges $a,b$ everywhere. Indeed the first whole arc has the indicated path laws under $\widehat Q,P$, and the extra bridge costs zero. The retained variables in $\mathcal F_C$ include the first $a-1$ steps from $z$ toward $x$. Use the chain rule and projection. For the last identity the two endpoint log ratios are opposite up to their constants. Zero-length paths are single rows.

## 2. A signed force and the exact endpoint

In the ordinary $n$ circle start at $x=X_0$ and let $u$ be the starting score of the step towards $X_1$, keeping the next row and temporal links fixed. The starting log weight, up to constants, is
$$
 f(x)=\tfrac\beta2\sum_{p\ {\rm spatial}}\operatorname{ReTr}U_p(x)/2
              +\beta\sum_e x_e\cdot y_e,\qquad u=\nabla f,
$$
where $y$ is the next row transported back into the starting frame. Set
$M_i=N^{-1}E|E(u\mid X_0,X_i)|^2$ for $1\le i<n$.
These are decreasing in $i$ in the weak sense, by the chain property with $X_0$ fixed. The conditional mean is $m_i$ at the indicated pins. The two incident scores in the original $n$ circle have mean inner product $NM_{n/2}$ by conditioning on opposite rows. Conditioning instead on $x,z$ gives $E_Q m_a\cdot m_b=NM_{n/2}$. Thus
$$
 J_{a|b}:=N^{-1}E_Q m_a\cdot(m_a-m_b)=M_a-M_{n/2},\quad
 w=J_{a|b}+J_{b|a}.
$$
In particular the longer arc contributes with the **negative** sign when $a<b$. For an absolute constant,
$$
 \boxed{\quad |J_{a|b}|\le C_0\beta\sqrt{\eta_{a|b}},\qquad
 0\le w\le J_{a|b}\quad(a\le b).\quad}                            \tag{2}
$$
At $n=4d$, $a=d$, $b=3d$, this is the very endpoint
$$
 \boxed{\quad j(0)=2J_{d|3d}\le 2C_0\beta\sqrt{\eta_{d|3d}}.\quad}   \tag{3}
$$
Indeed given $X_0,X_{2d}$, the two predictions at distances $d$ in the two directions are independent with the same conditional mean. Their squared difference per link is [FL64 (3)](flow64.md). The same-terminal square $w$ is not this difference.

**Proof of (2).** In the duplicate experiment let $u,u'$ be the starting scores of $g,g'$. On the color only, at fixed $\mathcal F_C$, move $x_e$ to $\exp_{x_e}(r u_e)$ along a sphere geodesic. This is a product map since no spatial face couples two active links. For $|r|\le c/\beta$ each factor is a diffeomorphism with
$$
 \log\operatorname{Jac}\ \ge r\operatorname{div}_C u_C-C_1 r^2\beta^2 |C|
$$
for the product. In fact $f$ on a moving link is linear in its quaternion with coefficient of norm at most $3\beta$. The sphere exponential is smooth, the derivative of the map is uniformly close to identity in parallel frames at small $|r|\beta$, and the factor has degree one by homotopy. Taylor's theorem for the log determinant in $r\beta$ on the compact unit sphere and bounded coefficient ball gives the stated uniform error. The conditional reference log density is the sum of the two starting weights, with Hessian bounded below by $-6\beta I$ on these coordinates. Hence its change plus the log Jacobian is bounded below by
$$
 r\{\operatorname{div}_C u_C+ u_C\cdot(u_C+u'_C)\}
        - C_2 r^2(\beta^2|C|+\beta |u_C|^2).
$$
The exponential of the exact change has conditional reference mean one by substitution. Use the conditional entropy inequality and then average under $\widehat Q$. Integration by parts with the extra score $\nabla_x\log R=m_b-m_a$ gives first-order expectation $NJ_{a|b}/6$, using conditional bridge independence and symmetry. Also $E_{\widehat Q}|u|^2\le 9\beta N$. Indeed the first arm is an ordinary period $n$ marginal. Integration by parts there subtracts the nonnegative incident cross term $NM_{n/2}$ from $-E\operatorname{div}u\le9\beta N$ since the sphere Laplacian on a linear function is minus three times that function. Thus
$$
 \eta_{a|b}\ge rJ_{a|b}/6-C_3 r^2\beta^2 .
$$
Both signs are allowed. Since $|J_{a|b}|\le9\beta$, take $r=c'J_{a|b}/\beta^2$ for sufficiently small absolute $c'>0$. This proves (2).

## 3. Upper by the gradient, and a direct linear bound

There is also a volume-independent converse with a coupling loss,
$$
 \boxed{\qquad \eta_{a|b}\le e^{12\beta}w/24 .\qquad}              \tag{4}
$$
For Haar on the unit three-sphere, $\operatorname{Ent}(f)\le\frac14\int|\nabla f|^2/f$ for positive smooth $f$, with $\operatorname{Ent}(f)=\int f\log f-(\int f)\log\int f$. For example run heat with generator $\Delta$. The entropy derivative is minus the displayed Fisher integral, whose derivative by Bochner and integration by parts is minus twice the integral against the heated density of the squared log Hessian plus $2|\nabla\log f_t|^2$ inside the same integral. Use convergence to the mean. For one Wilson conditional, the density ratio of maximum to minimum is at most $e^{12\beta}$. Compare entropy via the infimum over $c>0$ of the integral of $f\log(f/c)-f+c$, then compare the gradient integral back. This costs the ratio once. The product inequality follows by the entropy chain rule and Cauchy for gradients of averages. Apply it to $R/E_P(R\mid\mathcal F_C)$ conditionally. Its active score is $(m_b-m_a)_C$. The mean active square is $Nw/6$, proving (4). The exponential coupling loss makes (4) a fixed-coupling comparison.

For a different linear estimate, use a left invariant unit frame on each sphere. Order **all** starting links arbitrarily. Let $\mathcal H_e$ reveal both bridge interiors, all temporal links, $z$ and the earlier starting links, and let $v_e$ be the three frame components of $(m_b-m_a)_e$. Then
$$
 \boxed{\quad N^{-1}\sum_e E_{\widehat Q}|E_{\widehat Q}(v_e\mid\mathcal H_e)|^2
                      \le C_4\beta\, h_{a|b} .\quad}                \tag{5}
$$
For a bounded frame velocity $b_e$ measurable on the prefix, translate each link by its right exponential with velocity $b_e$ computed on the original prefix. This triangular map preserves product Haar by successive integration from the end. Given the interiors and $z$, the full starting row has reference log Hessian bounded below by $-C\beta I$ by bounded incidence on all six-face stars. The exponential of the reference log change has mean one. Its lower Taylor bound is the reference derivative against $b$ minus $C\beta\sum|b_e|^2$. Under the tilt the first term averages to $-E_{\widehat Q}\sum b_e\cdot v_e$ by integration by parts in each own link with all other links fixed. Use $b_e=-E_{\widehat Q}(v_e\mid\mathcal H_e)/(2C\beta)$. The cost of erasing the entire starting row is at most $Nh_{a|b}$ by the projection in (1). No differentiability in earlier variables is required. This argument also holds restricted to $C$, revealing all other links first, with $\eta_{a|b}$ in place of $h_{a|b}$. It does not allow a predictor to see its own link.

Equations (1)–(5) concern exact observations at finite volume. In particular (3) gains a conditional cost over a bare pressure bound, without establishing how much is lost under erasure. The older [PS83 (2)](past83.md) and FL64 still apply with their different information costs. No exponential upper is inferred.
