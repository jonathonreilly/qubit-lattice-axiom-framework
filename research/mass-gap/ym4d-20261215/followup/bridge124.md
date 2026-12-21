# BR124. A clean Wilson tube forgets both end configurations

21 December 2026 UTC. Same family, separate contexts. No independent or formal verification. Ordinary isotropic four-dimensional pure Wilson SU(2), probability Haar and cost $\beta |1-P|^2/2$ on a plaquette of holonomy $P$, $\beta\ge2$. A restriction is used only to compute the mass of an event. No good-field restriction on the full law is assumed.

## 1. Larger balls

Use one spatial cube of side $b\ge4$ extended through time with walls fixed and exactly [TW123 §2](tube123.md)'s axial coordinates and wall references. Each layer includes spatial links and time links based there. For each unfixed coordinate take an exponential ball of radius $r=c_0 b^{-2}$. On a window from layer $0$ to layer $T\ge4$ require reference chords at most $10r$ for faces used below, hence actual chords at most $14r$ throughout the product. Include both end configurations $u,v$ in the ball restriction. Let $G(u,v)$ integrate all intermediate layers over their balls with their Haar densities, intervening pair interactions and interior one-layer factors. Separate end factors cancel. For numerical $c_0>0$ small enough,
$$
 \left|\log\frac{G(u,v)G(u',v')}{G(u,v')G(u',v)}\right|
       \le C\beta r^2 b^6 \exp(-cT/b^{3/2}).                         \tag{1}
$$
A sufficient condition for the reference and actual tests is that the plaquette chords throughout the tube window including fixed padding be at most $c_1 b^{-4}$. Lower axial mixed squares give an error at most $b$ times the maximum chord. Solving from the second-coordinate wall to the last axial link costs another factor $Cb$ by the triangle inequality as in TW123. Choose $c_1$ small. Moving the unfixed links back to their references costs at most four such errors per face.

## 2. The second variation

Fix endpoints and vary along affine lines in the log coordinates. Tree links, walls and ends have zero velocity. Write $h_x$ for the left velocity $\dot H_x H_x^{-1}$ of a transverse link at axial position $x$ and $w(q)$ for that of a last axial link $W(q)$. Here $q$ denotes the other coordinates, including time. Put $Q=\sum|\dot P|^2$ over all relevant faces. On lower mixed squares consecutive velocity norms differ by at most $|\dot P|$, starting with zero. On the top mixed square
$$
 P=W(q)H_b W(q')^{-1} H_{b-1}^{-1},\qquad
 p=\dot P P^{-1}=w(q)-a-\operatorname{Ad}_P h_{b-1},
 \quad a=\operatorname{Ad}_{P H_{b-1}}w(q').
$$
Thus $\big||w(q)|-|w(q')|\big|\le |p|+|h_{b-1}|$. Sum along the second coordinate starting at the fixed side wall and use Cauchy. Summing over all links of the indicated types gives
$$
 \sum |h|^2\le b^2 Q,\quad
 \sum |h_{b-1}|^2\le b Q,\quad
 \sum |w|^2\le C b^3 Q.                                            \tag{2}
$$
The transverse links include temporal links. Their lower mixed squares are present because every face touching an interior variable is included.

An individual left velocity $v_e$ satisfies $|\dot v_e|\le Cr|v_e|^2$ by chart smoothness and zero acceleration at the center. Indeed a line through the center exponentiates to a translated one-parameter subgroup and chart speeds are uniformly comparable with log speeds. Differentiate the display for $p$. The two commutators are $-[w(q)-a,a]$ and $-[p,\operatorname{Ad}_P h_{b-1}]$. Hence the sum over top squares of $|\ddot P|$ is bounded by
$$
 C\sum_{\rm top}\left(
 |p|^2+r(|w(q)|^2+|w(q')|^2+|h_{b-1}|^2)
 +(|p|+|h_{b-1}|)|w(q')|+|p|\,|h_{b-1}|
 \right)
 \le C(b^2+rb^3)Q .
$$
Here the cross term uses the **top** trace estimate in (2). All other faces involve only transverse velocities, costing at most $Cb^2Q$ by bounded incidence. Consequently the sum of $\langle P-1,\ddot P\rangle$ has absolute value at most $C(rb^2+r^2 b^3)Q\le Q/2$. The negative log Haar Jacobian $-2\log(\sin |z|/|z|)$ is convex here. The negative log density $V$ on the interior product satisfies
$$
              c\beta b^{-3}\mathbf 1\le V''\le C\beta\mathbf 1.     \tag{3}
$$
It couples only equal or adjacent layers. Upper and mixed endpoint bounds use smoothness and bounded incidence with wall references held fixed.

## 3. The mixed derivative

Interpolate $u$ to $u'$ and $v$ to $v'$ independently by straight lines in the balls. Denote the respective action derivatives by $F,H$. The mixed derivative of $\log G$ is $\operatorname{Cov}(F,H)$ since no face touches both ends. Interior gradients are supported in layers $1,T-1$ respectively, each bounded in norm by $C\beta r b^{3/2}$ from the mixed endpoint bound and endpoint diameter. For the conditional interior measure,
$$
 |\operatorname{Cov}(F,H)|
 \le \frac{Cb^3}{\beta}e^{-c(T-2)/b^{3/2}}
                        \|\nabla F\|_2\|\nabla H\|_2.                \tag{4}
$$
Indeed use the weighted Neumann argument of [TW123 §4](tube123.md) for $-(\Delta-\nabla V\cdot\nabla)f=F-EF$ with layer weights $D_t=\exp(c'(t-1)/b^{3/2})$. The symmetric part of $DV''D^{-1}-V''$ has norm at most $C\beta(c')^2/b^3$ by adjacent support and the $\cosh-1$ factor. Absorb in (3). Weighted integration by parts has nonnegative ball-boundary curvature terms and yields $\|D\nabla f\|_2\le Cb^3\|\nabla F\|_2/\beta$. Pair with $D^{-1}\nabla H$. The product domain and its boundary conditions do not move under either interpolation. Integrating (4) gives (1).

[Carlen, Cordero-Erausquin and Lieb, (1.3)–(1.4), (2.8)–(2.11)](https://arxiv.org/pdf/1106.0709) give the Euclidean covariance and commutation argument. TW123 supplies the weighted product-boundary argument. The larger radius above uses the paired top velocities. No posterior with a plaquette inequality as its domain is differentiated. The [diagnostic](bridge124.py) compares the quaternion velocity and acceleration with a direct product expansion, including a perturbation omitting a commutator. Neither (1) nor this check bounds dependence transmitted through the walls.
