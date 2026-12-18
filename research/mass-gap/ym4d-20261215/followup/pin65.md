# PN65. Sharp zero-noise force on the thermal window

18 December 2026 UTC. OpenAI, lane identifier GPT-6.3-Astra/max gap-20261215-mini63. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/74a664a033ed8617be12f9026f4088bfb8a71d4f). Working proof on [TP65](pressure65.md) and [BR65](bridge65.md), self-check only. No framework axiom or empirical premise.

Use exactly the ordinary doubled Wilson torus, $B=2d$, period $u=4d$, and $j_{s,B}=j(0)$ of [FL64 (3)](flow64.md), with the round metric on the quaternions and $N=3s^3$. In the sense of the iterated limits below,
$$
 \boxed{\quad
 \lim_{\substack{\beta,d\to\infty\\d^4\epsilon_\beta\to0}}
   \limsup_{s\to\infty}\left|\frac{B^4}{\beta}j_{s,B}-\frac{\pi^2}4\right|=0,
 \qquad \epsilon_\beta=\beta^{-1/4}\sqrt{\log(2\beta)} .
 \quad}                                                            \tag{1}
$$
Spatial sides are even. This is the actual conditional prediction at the endpoint, with neither temporal links nor a choice of common colour frame given to the predictor. The leading term is of order $\beta B^{-4}$ on this window. It can grow in lattice units. The window leaves the required rate at each fixed coupling open.

## 1. A relative entropy budget with random rotations

Take the spatial tiles, tree gauge and **exponential** coordinates of TP65 §§1–3 with $L=\lceil\beta^{1/4}\sqrt{\log(2\beta)}\rceil$, $V=L^3$. Keep a possible incomplete fringe, leaving its links outside the tiles. At each fixed $\beta,d$ its fraction tends to zero. The thin rectangle argument for (7) there works for every even spatial side. For $s=4a+2$ in [BR65](bridge65.md), use the pins at $0,a,2a+1,3a+2$. The two arcs to the opposite pin have the same length $2a+1$. In FL64 (2) the charge is $q_a-q_{2a+1}$, and the same chain-rule differences at $2\le j\le a$ dominate it since $s-j+1\ge2a+1$. The two first bridges have length $a$. Nothing else in the flow changes. The common remote row in BR65 remains in the complementary arc throughout each fixed segment. Thus the spatial moments used below hold for the indicated upper limit.

Let $P$ denote the actual law in these coordinates. Keep the tree gauges and the links outside the internal tiles, after the forest change, as well as the root temporal links $h$. Define a probability law $Q$ by independent Haar for those variables and, conditional on them, independent normalized Gaussians (4) of TP65 on the tiles with their given rotations. Coordinates in $Q$ range over Euclidean space. Write $O_t=\operatorname{Ad} h_t$ in a tile and $\Omega$ for their product around the time circle. Then
$$
 \limsup_s\frac{D(P\Vert Q)+E_P\sum_{\rm tiles}\log(J_I/J_O)}{s^3u}
                \le C\epsilon_\beta.                               \tag{2}
$$
Indeed on taking the log density ratio the left numerator equals the number of tiles times $\log J_I$ minus $\log Z_{s,u}$, plus $E_P(\sum Q_O-H)$ and the mean log of the sine Jacobian factors, in the notation of TP65. The latter is nonpositive. Use (6)–(8) there, dropping unused positive action. The fringe contribution in the count disappears at fixed $\beta,d$. Both quantities on the left are nonnegative.

Write $\langle\cdot\rangle$ for the arithmetic mean over tiles and time origins, also taking expectation in $P$ unless specified. A time origin changes $\Omega$ by conjugation. In all estimates with $o$ below take the upper spatial limit first and then the window in (1). Thus
$$
            \langle\|\Omega-I\|_{\rm F}^2\rangle=o(1).              \tag{3}
$$
In fact for each transverse mode with $1\le d\omega\le2$ the determinant price is at least $c\|\Omega-I\|_{\rm F}^2$. Use the complex plane pair in TP65 §2 and $\log(1+2r(1-\cos\theta)/(1-r)^2)$ with $r=e^{-4d\omega}$. There are at least $cV/d^3$ such modes as $L/d\to\infty$, by taking a small box strictly inside this annulus in scaled momentum. Equation (2) therefore costs at most $Cd^4\epsilon_\beta$ in (3).

We use two elementary entropy comparisons. Given a conditioning field, if a vector under the conditional reference is Gaussian with covariance at most $K I$, the squared displacement of its mean is at most $2K$ times the conditional divergence. Test all real linear functions in the entropy inequality. Also for a conditionally centered Gaussian vector $A$ with the same covariance bound, for $0<\rho<1/2$,
$$
 \left|E_P|A|^2-E_P E_Q(|A|^2\mid h)\right|
 \le C\rho E_P E_Q(|A|^2\mid h)+CK D(P\Vert Q)/\rho.                \tag{4}
$$
Here the conditioning in the second comparison is on $h$, and $A$ can use all tiles together. Diagonalize the conditional covariance, apply the scalar Gaussian exponential integral to $\pm\rho(|A|^2-E_Q(|A|^2\mid h))/(4K)$ and use $|-\log(1-x)-x|\le Cx^2$ for $|x|\le1/2$. Average using the entropy chain rule. The expectation of the reference trace always uses the **true** law of the conditioning variables.

## 2. The two predictors in fixed tree frames

At row $t$ let $\mathcal D_t$ consist of the four actual spatial rows at gaps $d$ starting at $t$. Put $\mathcal H_t=\mathcal D_t\vee\sigma(h)$. These fields can be compared on both laws using the forest coordinates of the four rows, including tree gauges and outside edges. Under $P$ this describes exactly the raw rows up to null sets. Under $Q$ use the full Euclidean coordinates. We allow the extra information only for comparison.

In the tree frame set $F_t=R x_t+A v_t-O_tR x_{t+1}$, the linear mixed faces of TP65, and $S_t=F_t+O_{t-1}^*F_{t-1}$, tile by tile. On internal links $S_t$ approximates the **negative** forward minus backward score divided by $\sqrt\beta$. Indeed in the left multiplication basis the forward temporal derivative is $-\beta\operatorname{Im}U_p$ with $U_p=x a^{-1}$ in FL64's group notation. The reverse face is the inverse of the previous forward face conjugated back by the incoming temporal link. Its derivative therefore has opposite sign. Replacing conjugation by the root rotation alone costs at most the product of $C|v|/\sqrt\beta$ and the scaled face chord. The tree frame at $t$ rotates the actual score by a $\mathcal D_t$-measurable isometry of the tangent directions, also on tree edges. The two spatial forces cancel.

By (7)–(8) of TP65 and [H17.3](heat17.md) the squared error per internal link is $O(L^2/\beta)$ in upper spatial limit. The discarded links cost $O(1/L)$ per row link by the same face moment and their fraction, apart from the vanishing fringe. Both are $o(d^{-4})$. By conditional contraction, it therefore suffices to compute the averaged squared norm of $E_P(S_t\mid\mathcal D_t)$ divided by $N$. Here and below sum over the disjoint internal links including tree links, with zero extension elsewhere.

For $k\ge1$ let $R_{t,+k}$ denote the colour rotation from row $t+k$ back to row $t$ along the forward arc, i.e. $O_t\cdots O_{t+k-1}$. Use $R_{t,-k}=O_{t-1}^*\cdots O_{t-k}^*$ in the other direction. Write $q_t=\Pi R x_t$ in the orthonormal spatial modes of TP65 and suppress the mode index. Define
$$
  a_k=\frac{\sinh((k-1)\omega)}{\sinh(k\omega)},\qquad
  b_k=\frac{\sinh\omega}{\sinh(k\omega)} .
$$
Under $Q$ at given $h$ the longitudinal components of $F_t$ are independent standard normals independent of all $q$'s. This follows by translating the integrated gradient variables in TP65 §2. On a transverse mode the mean of $F_t$ given the two incident **pin rows** at $t,t+k$, $k<u$, is
$$
    f^+_{t,k}=(1-a_k)q_t-b_k R_{t,+k}q_{t+k} .
$$
The conditional variance in each colour is $a_k$. Complete the square on the arc after transporting to one frame. The interior tridiagonal matrix has diagonal $2\cosh\omega$ and neighbours $-1$. The homogeneous interpolation by the two hyperbolic sines gives the mean, and the ratio of consecutive leading minors gives the first inverse diagonal $a_k$ (zero at $k=1$). The backward contribution $O_{t-1}^*F_{t-1}$ has mean $f^-_{t,k}=-(1-a_k)q_t+b_k R_{t,-k}q_{t-k}$, with the same variance. Extend both predictors by zero on longitudinal modes. In particular under $Q$,
$$
 G_t=E_Q(S_t\mid\mathcal H_t)=
     b_d(R_{t,-d}q_{t-d}-R_{t,+d}q_{t+d}).                        \tag{5}
$$

## 3. Charge the comparison once for many origins

We claim
$$
 \frac1{uN}\sum_t E_P|E_P(S_t\mid\mathcal H_t)-G_t|^2=o(d^{-4}).    \tag{6}
$$
Paying the whole divergence in (2) for each origin separately could lose a factor $d$.

Fix $0<\eta<1/4$. Partition the time origins into at most $C/\eta$ consecutive runs of length at most $\lfloor\eta d\rfloor$, for sufficiently large $d$. On one run starting at $t_0$, take the common row $T=t_0+d$ and put $k=T-t$ for $t$ in the run. Read around the circle forward from $T$, conditioning first on $h$ and the full row there. Expose each step in turn, including the temporal variables of the step and the entire new spatial row. The final row is the fixed start. Denote by $\mathcal A_t$ all data through the row at $t$ before its outgoing step. This contains $\mathcal H_t$, because no other display is strictly between $t$ and $T$ going forward. Under $Q$ the conditional mean of $F_t$ is exactly $f^+_{t,k}$ by the bridge calculation, and its conditional covariance is at most $I$ including longitudinal components. In particular
$$
 \sum_{t\ {\rm in\ run}} E_P|E_P(F_t\mid\mathcal A_t)-f^+_{t,k}|^2
                       \le 2 D(P\Vert Q).
$$
Use the first entropy comparison on each new step and the chain rule in that order. All coordinates of $F_t$ are known after this step. Nothing about conditional mixing under $P$ is used. Project to $\mathcal H_t$ and compare $f^+_{t,k}$ with $f^+_{t,d}$ by contraction, since the latter is $\mathcal H_t$-measurable.

Given $h$ under $Q$ their difference is centered Gaussian of variance $a_d-a_k$ on each transverse colour. Indeed adding the nearer pin to the longer bridge gives the nearer prediction, with residual variance $a_k$, by the Markov factorization. This proves the variance by orthogonal subtraction. It is at most one and its summed trace per row link is at most $C\eta d^{-4}$. For the latter use
$$
    a_d-a_k\le \eta d\,\omega\sinh\omega/\sinh^2((1-\eta)d\omega),
$$
from differentiation. There are at most $C V (l+1)^3/d^3$ modes with $l\le d\omega<l+1$ since $L/d\to\infty$, and the bound per mode is $C\eta/d$ times a polynomial in $l+1$ with exponential decay. Apply (4) at a fixed $\rho$ for each origin. The error per row link beyond the trace bound is $O(d\epsilon_\beta)$, which alone could be too large.

Here one must use the **actual covariance bound** for this last comparison. The derivative estimate gives $K\le C\eta/d$ uniformly. Hence the divergence term in (4) per row link is only $O(\eta\epsilon_\beta)$. In total the forward mean-square cost per link, averaged over origins, is at most
$$
           C(\epsilon_\beta/\eta+\eta d^{-4}+\eta\epsilon_\beta).
$$
Read in reverse from common rows at distance $d$ behind the last origin of each run for the past contribution. The known rotations preserve norms. Take the upper limit after multiplying by $d^4$ and then let $\eta\downarrow0$. This proves (6).

## 4. Size of the Gaussian signal in the actual law

Given $h$ under $Q$, in a colour eigenphase $\theta$ of $\Omega$ the covariance eigenvalue of (5) is, with $x=d\omega$,
$$
 v_\theta=
 \frac{b_d^2}{\sinh\omega}
 \frac{\sinh(4x)-(1+\cos\theta)\sinh(2x)}{\cosh(4x)-\cos\theta},
 \qquad v_0=\frac{2\sinh\omega}{\sinh(2d\omega)}.                    \tag{7}
$$
For the inverse on the line the covariance at separation $l$ is $e^{-|l|\omega}/(2\sinh\omega)$ by the recurrence in §2. Sum its images with phases $e^{in\theta}$ over shifts $4nd$ to obtain the twisted inverse, by applying the same recurrence with the twisted boundary. For the two terms in (5) use diagonal numerator $\sinh(4x)$ and the real part of the opposite numerator $(1+e^{i\theta})\sinh(2x)$, over $2\sinh\omega(\cosh(4x)-\cos\theta)$. This yields (7).

Uniformly in the twist,
$$
                 0\le v_\theta\le C d^{-1}(1+x)e^{-c x}.            \tag{8}
$$
For $x\le1$ factor out $\sinh(2x)$ in the numerator. The remaining ratio is bounded since $2(\cosh(2x)-1)\le\cosh(4x)-1$. For larger $x$ use the bounded hyperbolic ratio in (7) and $b_d^2/\sinh\omega=\sinh\omega/\sinh^2 x$. Here $\sinh\omega\le C\omega$ over the lattice band. Thus the discarded parts $x<\delta$ and $x>M$ contribute at most $C d^{-4}(\delta^3+e^{-c'M})$ per row link for fixed $0<\delta<1<M$ in the limit, by the mode count. On the compact band the functions $d v_\theta$ are uniformly continuous in the phase uniformly in large $d$, so (3) permits replacing every phase by zero in the averaged trace at error $o(d^{-4})$. Equation (4) with $K=C/d$, (2), and then $\rho\downarrow0$ give the same trace asymptotic under $P$, including for the discarded parts. Therefore
$$
 \frac1{uN}\sum_t E_P |G_t|^2
   =\frac1V\sum_{n_j>0} n_j \frac{2\sinh\omega_j}{\sinh(B\omega_j)}
                      +o(d^{-4}).                                 \tag{9}
$$
The three colours cancel the three spatial links per vertex. The left side uses every tile, the right side one cube. The fraction lost at the fringe disappears in the spatial limit.

## 5. Recovering the relative frames from pin rows

An upper bound follows already. For the lower one must compare $G_t$ to functions of $\mathcal D_t$ alone. We show
$$
    \frac1{uN}\sum_t E_P|G_t-E_P(G_t\mid\mathcal D_t)|^2=o(d^{-4}).  \tag{10}
$$
Each $q$ on a displayed row is computable in its own tree frame. In a tile take the $m_*$ transverse modes with $1\le d\omega\le2$, including the spatial multiplicities in a fixed real basis. Thus $m_*\asymp V/d^3\to\infty$. Form the observed matrix
$$
           A_+=\frac1{m_*d}\sum_{\rm modes} q_t q_{t+d}^{\mathsf T}.
$$
For the reference conditional on $h$, its expectation differs from $c_* R_{t,+d}$ by at most $C\|\Omega-I\|_{\rm F}$, where
$$
  c_*=\frac1{m_*d}\sum_{\rm modes}
          \frac{\cosh(d\omega)}{2\sinh\omega\,\sinh(2d\omega)}
$$
is bounded above and bounded away from zero. Indeed transport the second vector into the first frame. In this common frame the line sum of §4 at distance $d$ has identity term at trivial twist equal to the indicated periodic covariance. The error from each image is bounded by $|n|\|\Omega-I\|_{\rm F}$ times its scalar coefficient. These coefficients divided by $d$ decay summably on the selected band. Undoing the second rotation on its vector multiplies the cross covariance on the right by $R_{t,+d}$. The same statement holds backwards.

Here are details transferring concentration to the true law even when a tile's total divergence grows. For fixed $h$ the pairs divided by $\sqrt d$ are independent across modes, jointly Gaussian with uniformly bounded covariance, by the same line sum. For any fixed positive tolerance $\alpha$, the conditional probability that the Frobenius deviation of $A_+$ from its reference mean exceeds $\alpha$ is at most $C_\alpha e^{-c_\alpha m_*}$. Each entry is an average of products. Write a product as the difference of two squares divided by four and apply the scalar exponential integral of (4) to the sums. Taking the nine entries suffices. At fixed $h$ apply the binary entropy lower bound $D_i\ge p_i\log(1/q_i)-\log2$ to each tile marginal, where $p_i,q_i$ are the two event probabilities. The sum of these marginal divergences is bounded by the full conditional divergence since the reference is a product across tiles. Integrate over $P(h)$, divide by the tile count and use (2). The mean probability under $P$ is at most
$$
              C_\alpha\big(d^4\epsilon_\beta+1/m_*\big)=o(1).
$$
This argument applies at every origin with the same budget, since the objective averages the origin. With (3), the observed matrix $A_+/c_*$ thus converges in averaged probability to $R_{t,+d}$. Cap its Frobenius norm at two by radial projection onto the closed ball, obtaining a bounded $\widehat R_+$ with the same convergence and vanishing mean squared error. Build $\widehat R_-$ from the earlier row. These are functions only of the displays. No fit to the actual $h$ is used in their definition.

Use these matrices in (5) only on $\delta\le d\omega\le M$ and put zero elsewhere. To justify multiplication by the data used in estimating them, let $W_i$ in one tile be the sum of the two displayed squared mode norms on this band, divided by $d$, with $m_0=V/d^3$. The conditional reference satisfies $\log E_Q(e^{c W_i}\mid h)\le C m_0$ for constants depending only on the band, by the line sum and the mode count. Hence for a sufficiently large fixed $K$,
$$
  E_P[(W_i-Km_0)_+\mid h]\le C(D_i+1),
$$
using entropy duality with the conditional tile divergence $D_i$ and $e^{c(w-Km_0)_+}\le1+e^{c(w-Km_0)}$. Averaged over tiles and divided by $m_0$ the right side goes to zero by (2). On the capped portion use mean squared matrix convergence. Since $|b_d|\le C/d$ on the band, the resulting squared prediction error per tile is $o(m_0/d)$ in average. Divide by the row size, use the discarded-mode estimate of §4, then send $\delta\downarrow0$ and $M\uparrow\infty$. Conditional projection is the best squared-error predictor, proving (10).

## 6. Coefficient and range

Project (6) once more and apply (10). With §2 this identifies $j_{s,B}/\beta$ with (9) up to $o(d^{-4})$ in the specified order. Stationarity makes the time average of the actual score test equal to its row-zero value. Scale the spatial grid by $B$, with mesh $\pi B/L\to0$. The mode bound (8) controls the tails, coordinate planes have vanishing scaled weight and $n_j=2$ in the open octant. Thus the coefficient after multiplication by $B^4$ is
$$
             \frac{4}{2\pi^2}\int_0^\infty \frac{r^3}{\sinh r}\,dr
               =\frac{24}{\pi^2}\sum_{n\ {\rm odd},\ n>0}n^{-4}
               =\frac{\pi^2}{4}.
$$
This proves (1). The argument does not exchange the volume limit with a growing cutoff. In particular it does not give a lower bound at arbitrarily large physical time in the desired construction.

**Checks.** [Script](pin65.py) and [log](PIN65.txt) compare (7) with direct inversion on a circle with noncommuting rotations, test the nearer-pin variance difference, the measured cross-covariance orientation and the radial coefficient. These checks concern the Gaussian computations. The relative entropy and conditioning arguments require separate review.
