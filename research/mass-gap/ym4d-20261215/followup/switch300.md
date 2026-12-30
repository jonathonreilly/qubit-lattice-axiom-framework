# HS300. Exchanging two Wilson paths by a shared harmonic extension

30 December 2026 UTC. Working argument on the rectangle input [PR176i (1)](perimeter176i.md) at power eight and [SG296 §§1–3](shift296.md). [Finite checks](switch300.py). Same-family examination only. No independent verification or empirical input.

## 1. A lower bound on the slowest surviving direction

Use the ordinary four-dimensional isotropic pure SU(2) Wilson action, probability Haar, $\beta|1-U_p|^2/2=\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, periodic spatial side $s$, volume $V=s^3$. Take stationary time first. Write $P$ for the true Perron transform on vertex invariants of [GB296](glue296.md), $\pi=\Omega^2\,dX$ for the row law, $\rho_1$ for the norm on the whole centered space. With $L$ the least dyadic integer at least $\sqrt\beta$, for sufficiently large $\beta$ and even $s\ge128L$,
$$
             \boxed{\quad 1-\rho_1\ge \exp(-C V\beta^{-1/12}).\quad}       \tag{1}
$$
The constant is absolute on the cited inputs. This replaces $CV$ in SG296 by $o_\beta(V)$, uniformly in these sides. The exponent is still extensive at each fixed cutoff. No product lower on a large set of endpoints is used.

Use two independent length-$k$ paths. Keep both starts, exchange the two terminal readings and modify the interiors by Haar translations fixed by the starts. A common solution of the *linear* lattice boundary problem cancels every interior quadratic term in the **sum** of the two changes in Wilson action. The error is estimated on the original paths weighted by the square of their starting signal difference. This weight is essential even for a single level of tiny stationary visibility.

## 2. The open path and the rare-state estimates

As in GB296 write $S$ for the spatial action. In an open temporal gauge the unprojected transfer has kernel
$$
 T_0(X,Y)=e^{-S(X)/2-S(Y)/2-\beta |X-Y|^2/2}.
$$
Here $X,Y$ are the arrays of positive oriented unit quaternions, with Euclidean squared norms summed over links. The physical transfer is $T_0\Pi$, where $\Pi$ averages vertex gauges. Simultaneous gauge invariance, strict positivity and compactness give $T_0$ the same positive unit top $\Omega$ and top eigenvalue $\lambda$ as $T_0\Pi$. The exponential dot product gives positive semidefiniteness by its power series. Thus $P_0=\Omega^{-1}(T_0/\lambda)\Omega$ is a reversible positive contraction and agrees with $P$ on invariant inputs. In particular the free path density is
$$
  \lambda^{-k}\Omega(X_0)\Omega(X_k)\prod_{t<k}T_0(X_t,X_{t+1}).
$$
The open-frame interpretation follows also by changing vertex variables successively using the integrated temporal links. No time holonomy is suppressed in a closed trace.

It suffices to treat a real centered unit $f$ with spectrum in $P\ge1-\beta^{-6}$. Choose the continuous, pointwise invariant representative from this finite spectral subspace, since the frames below depend on the starts. On the rest the one-step loss already dominates (1) by the side assumption. Denote by $E$ expectation on a stationary unprojected path, and by $E_f$ its reweighting by $f(X_0)^2$. Use $1\le k\le\beta^{1/4}$ for the next estimates. They also apply with $f$ replaced by $1$.

* For every link $e$, $1\le t\le k$ and $2\le p\le4$,
$$
        E_f|X_{t,e}-X_{0,e}|^p\le C(t/\beta)^{p/2}.                  \tag{2}
$$
Indeed for a real coordinate $F(X)$ of the link and any real $a$,
$\|e^{aF}T_0e^{-aF}\|\le\lambda e^{a^2/(2\beta)}$. Complete the square in the crossing Gaussian as in [GB296 §1](glue296.md). Translating one Gaussian feature family by $a/\beta$ in that coordinate leaves its within-family Gram unchanged. The cross Gram has norm at most $\lambda$ by Cauchy, with the same half weights. Taking powers gives
$$
 E[|f(X_0)f(X_t)|e^{a(F(X_t)-F(X_0))}]\le e^{ta^2/(2\beta)} .
$$
The end functions in Haar norm are both $|f|\Omega$. Optimize both signs and integrate the Gaussian tails on the four coordinates. Replacing the weight by $f(X_0)^2$ for the bounded powered chord costs at most $2^p\sqrt{2t\beta^{-6}}$ by Cauchy and $1-r^t\le t(1-r)$, absorbed in (2). This avoids any fourth norm of $f$.
* Choose a random vertex frame $g$ using only the initial row and private randomness, such that
$$
      E_f|1-X_{0,e}^{g}|^3\le C\beta^{-3/2}\quad\text{for every }e.   \tag{3}
$$
Use the very same construction of SG296. Its (3) applies since $1-\beta^{-6}\ge e^{-1/\lceil\sqrt{16L}\rceil}$. The exceptional probability in §2 **before** its last weakening is $O((1+\log\beta)^{16}\beta^{-2})=O(\beta^{-3/2})$. On the other edges use its (4) in third norm and Lipschitz normalization. In §3, condition on the field. For the smoothed Gaussian frame $A_x$ and discrepancy $D=A_x X_{xy}-A_y$ of component variance $\sigma^2$, the conditional third moment of the normalized chord is bounded by
$$
       8(E_Z|D|^{21})^{1/7}(E_Z|A_x|^{-7/2})^{6/7}\le C\sigma^3 .
$$
The real dimension is four, the component variance of $A_x$ is at least one, and no independence of $D,A_x$ is needed. Bounded overlap and the bump derivatives $O(1/L)$ give $E_f\sigma^3\le C\beta^{-3/2}$. The rule for choosing $g$ is the same for every $f$.

Carry this frame unchanged along the path. Use $x_t=X_t^g$ and analogously $y_t=Y_t^{g'}$ for the second path with an independent frame. On the product law let
$$
      w=\tfrac12|f(X_0)-f(Y_0)|^2,\qquad E_w=E[w\,\cdot].
$$
It has mean one and is bounded by $f(X_0)^2+f(Y_0)^2$. By (2)–(3) and chord invariance under the fixed frames,
$$
 E_w\sum_e(|1-x_{t,e}|^3+|1-y_{t,e}|^3)
       \le C V((1+t)/\beta)^{3/2}.                                 \tag{4}
$$

## 3. One common field of shifts

Let $d$ be the periodic spatial coboundary from real link fields to plaquettes, acting on each of three colors, $D=d^*d$. Set $a_t=\operatorname{Im}(x_t-y_t)$. Let $h_t=H_t a_0$ solve
$$
 h_0=a_0,\quad h_k=0,\qquad (2+D)h_t=h_{t-1}+h_{t+1}\quad(0<t<k).
$$
In an eigenvalue $z$ of $D$ the multiplier is $\sinh((k-t)\omega)/\sinh(k\omega)$, $2\cosh\omega=2+z$, with value $1-t/k$ at zero. Hence
$$
      \|H_{k-1}\|_{2\to2}\le 1/k,\qquad
      \sup_t\|H_t\|_{p\to p}\le C\log(2+k)\quad (1\le p\le\infty).     \tag{5}
$$
The first estimate uses $\sinh(k\omega)\ge k\sinh\omega$. For the second let $\Delta$ be the nonnegative scalar spatial lattice Laplacian acting componentwise. In Fourier variables, with forward difference symbol $\xi$, the curl square has matrix $|\xi|^2 I-\xi\xi^*$, so $D^2=\Delta D$. Thus
$$
              e^{-rD}=I-\int_0^r D e^{-u\Delta}\,du .
$$
Every entry of $D$ is a bounded sum of twofold differences. A first difference of the scalar heat kernel has first norm at most $C(1+u)^{-1/2}$. Indeed each coordinate displacement is the difference of two independent Poisson variables of mean $u$. Shifting one Poisson by one changes its mass function by first norm $E|N/u-1|\le u^{-1/2}$, also at most two, and convolution and projection to the torus contract this norm. Split heat at $u/2$ for the two differences. This gives $\|e^{-rD}\|_{p\to p}\le C\log(2+r)$ by convolution. Now $H_t=E_t[1_{\{J_\tau=0\}}e^{-\tau D}]$ for the walk $J$ jumping at rate one to **each** neighbor of the integer interval, stopped on reaching $0,k$. Conditioning on the first jump gives the displayed equation. Since $E_t\tau=t(k-t)/2$, Jensen proves (5). In particular (4) at zero controls all shifts in third mean, without any volume-dependent maximum.

## 4. The exact change of variables

Conditional on the two starts and the frame randomness, leave row zero fixed. For $1\le t\le k$ make the linkwise change
$$
             x'_t=\exp(h_t)y_t,\qquad y'_t=\exp(-h_t)x_t .
$$
Here the exponential is quaternionic on imaginary three-vectors. Return both outputs to their respective original frames. This map $\mathcal S$ is an involution preserving the underlying conditional product Haar measures. It exchanges the last rows up to gauges. Thus the products of the two terminal Perron factors and the two terminal spatial halves are unchanged, as are the common powers of $\lambda$. The start weight $w$ is unchanged. If $J$ denotes **new minus old** total Wilson action of the two paths, the density at the image is the old density times $e^{-J}$, including under $E_w$. In particular $E_w e^{-J}=1$.

Let $Q(u)$ be the sum of the squared time differences of a link field $u$ plus $\sum_{0<t<k}|d u_t|^2$, with pairing $Q(u,v)$ by polarization. The quadratic approximation to the two paths uses $\operatorname{Im} x,\operatorname{Im} y$ before the switch and $\operatorname{Im}y+h,\operatorname{Im}x-h$ after it. These prescriptions agree with the unchanged starts at time zero. The change at quadratic order, including the coefficient of the action, is exactly
$$
        \beta Q(h,h-a)=\beta\langle H_{k-1}a_0,a_k\rangle.             \tag{6}
$$
Indeed the interior rows vanish by the recurrence, $h-a$ vanishes at zero, and at the last row the pairing is $\langle-h_{k-1},-a_k\rangle$. Spatial end terms cancel. Omitting one of the two paths or choosing different fields for their translations loses this identity.

For a spatial face, the difference between its chord vector $U_p-1$ and the oriented sum of the four imaginary link vectors is at most $C b^2$ where $b$ is the sum of the four link chords to one. Expand the product, using $1-\operatorname{Re}x=|1-x|^2/2$. The analogous estimate for a temporal difference uses the two link chords. After translation, include the corresponding $|h|$ in $b$ and add the indicated signed shifts in the linear part, by $|\exp h-1-h|\le C|h|^2$. For $b\ge1$ one can bound the chord by two and the linear part by $C b$. The error in each squared chord is therefore bounded everywhere by $C b^3$. Each link belongs to boundedly many faces. By (4)–(5),
$$
 \begin{split}
 E_w|J-\beta\langle H_{k-1}a_0,a_k\rangle|
   &\le C\beta E_w\sum_{t,e}
           (|1-x_{t,e}|^3+|1-y_{t,e}|^3+|h_{t,e}|^3)\\
   &\le C V\beta^{-1/2}(k^{5/2}+k\log^3(2+k)),\\
 E_w J &\le C V (k^{-1/2}+k^{5/2}/\sqrt\beta).
                                                                    \tag{7}
 \end{split}
$$
The last line uses Cauchy with $E_w|a_0|^2\le C V/\beta$ and $E_w|a_k|^2\le C kV/\beta$ in (6). No bound on the largest link or restriction to an all-good box is made.

## 5. From the signed mean to a spectral bound

Set $A=f(X_0)-f(Y_0)$, $B=f(X_k)-f(Y_k)$ and $q=e^{-J}$. By independence, centering, stationarity and the exchange,
$$
 \begin{split}
 4(1-\langle f,P^k f\rangle)
     &=E(A-B)^2
       =\tfrac12 E[(A-B)^2+q(A+B)^2]\\
     &\ge 2 E[A^2 q/(1+q)] .
 \end{split}
$$
Minimize the integrand in $B$ for the inequality. Cauchy with $E_w(1+q)=2$ and Jensen give
$$
        1-\langle f,P^k f\rangle\ge E_w\frac{q}{1+q}
              \ge\tfrac12(E_w\sqrt q)^2\ge\tfrac12 e^{-E_w J}.      \tag{8}
$$
Thus (7) only needs an **upper on the signed mean**, including the terminal pairing. Set $k=\lfloor\beta^{1/6}\rfloor$ and use $1-r^k\le k(1-r)$. The factor $2k$ is absorbed by enlarging $C$ since $V\ge 128^3\beta^{3/2}$. Orthogonal spectral splitting proves (1) on the whole complement, including complex readings. In particular every nonzero normalized centered survivor after any integer wait has squared loss at least
$$
             1-(1-e^{-CV\beta^{-1/12}})^{2M}
$$
over $M$ further steps. No lower bound on a particular packet overlap enters.

## 6. Replication and discrimination

A pair here means **independent starts and paths** before weighting. Given the starts there is one common shift at each row, fully determined by $a_0$. For independent replications the product weight has mean one and the expected change of log density adds exactly, costing at most the number of pairs times (7). Reusing one path throughout would invalidate this factorization. Even identical copies of the whole pair carry only the original likelihood on the diagonal. Taking both starts identical gives $w=0$. There is no claim of efficient sampling under the rare-state tilt.

A gapped product distinguishes the mechanism from a product lower on all endpoint pairs. For $V$ independent fair sign chains of ratio $e^{-g/m}$, $g>0$, $M/m\to A>0$, the worst survival in norm tends to $e^{-g A}$. A full exchange of terminal signs of two paths, after integrating out the interiors, still pays a positive mean log-density cost per independent spectator sign. With $r=e^{-g M/m}$ it is $2r\operatorname{arctanh} r$, since each unchanged pair has mean product $r$ and each crossed pair has mean zero. Use the first sign for $f$, so $w$ does not affect any other sign. A bounded exchange cost is not necessary for a physical gap. The lower in (1) excludes a hidden sign with $1-r_{\rm step}=e^{-V}$ as $\beta\to\infty$. It permits $1-r_{\rm step}=e^{-V/\sqrt\beta}$ regardless of its stationary mass. That sign fails fixed physical interval loss on logarithmic running. These are comparison chains, not additional Wilson states.

The nonzero free massless Bose control has lowest one-step energy of order $1/s$, also compatible with (1), and violates [GA30.5](activation30.md#limits-and-discrimination) by its many low modes. On [UV235 §1](outside235.md) with $\beta/\log m\to11/(3\pi^2)$ the guaranteed loss still vanishes for $M/m\to A>0$ on $s\ge2M$, and in the spatial limit first at fixed cutoff. No physical lower, simple limiting vacuum, total nontrivial interacting construction or general-group claim follows.

**Decision.** Keep the harmonic exchange as an improvement on the worst finite-volume barrier. Test the signed terminal pairing in (6) by separating gauge gradients from low spatial frequencies, and expand only the *change* of the nonabelian chords. For the physical target, a full exchange of all spectator labels can be wasteful even at fixed aspect. Seek an exchange of only the part needed to reverse the signal, or bound the ordinary heat by [OR263 (1)](orbit263.md). A uniform bound on $E_w J$ at duration $M$ for all centered units in $P^M\ge1/2$ would suffice by (8). No such bound is established.
