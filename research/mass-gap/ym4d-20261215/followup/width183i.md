# WD183i. How much survives every strip up to the last row?

23 December 2026 UTC. OpenAI Codex. Working proof on [FT183i (1)](fourth183i.md), with the pure isotropic SU(2) Wilson integral and duplicate experiment of [SL183i §1](loss183i.md). Independent verification pending. No assumption on any physical scale.

## 1. Profile of the actual conditional divergence

Let $n=2j$, $1\le k=o(n)$, $i=j\pm k$, $c=n-i$, $N=3s^3$. Erase the prefixes on both $i$-arms through the common initial row $x$, leaving both tips at distance $h$ and the common terminal row $z$. Include **all** widths $0\le h\le i$. At $h=i$ only $z$ is retained. Let $D_i$ be the full pin cost, $d_i(h)$ its conditional part, $d_i(0)=0$. These are nats. With $s\to\infty$ first on even sides, then $n\to\infty$, $n^{57}\log^9(2\beta)=o(\beta)$, or uniformly on the divisible sides of FT, we obtain
$$
   \boxed{\quad
     \frac{n^5}{s^3 k^2}d_i(h)=F(\min(h/n,1/2))+o(1),\qquad
     \frac{d_i(i)}{D_i}\longrightarrow\frac{15}{16}.
   \quad}                                                           \tag{1}
$$
The $o(1)$ allows an inner spatial upper limit of the absolute error. For $0\le t\le1/2$ the function is
$$
 F(t)=\frac3{\pi^2}\int_0^\infty
    \frac{x^4}{2\sinh^2(x/2)}
   \left(\coth(x/2)\tanh(tx)
            -\frac{\tanh^2(tx)}{2\sinh^2(x/2)}\right)dx .             \tag{2}
$$
It is continuous, strictly increasing and strictly concave. Indeed differentiate the quadratic in $\tanh(tx)$, whose derivative stays positive through $\tanh(x/2)$ at every $x>0$. The integrable domination follows by setting $t=1/2$. Also $F'(0)=8\pi^2$ by [SL §2](loss183i.md). At $h=o(n)$ use the **relative** estimate of [MV183i (1)](move183i.md) with FT. In particular $d_i(h)/D_i\sim5h/n$ for $1\le h=o(n)$.

The terminal row by itself thus accounts for $1/16$ of the full divergence at either sign. By translation the initial row alone would have the same cost. The proof computes the exterior and the conditional costs separately from below. It does not infer the law of the tips by treating the ordinary arms as unconditionally independent.

## 2. The scalar calculation

First let $h/n\to t$ strictly between zero and $1/2$, $l=i-h$. Use the grid of [RP183i](pins183i.md) at FT's $L$, $V=L^3$. Work in one real, aligned Gaussian mode of frequency $\omega$, using $A'_r,B_r$ of RP. Denote the two tips by $u,v$. Put
$$
    q=2A'_h,\quad D=A'_c-A'_i,\quad B=B_c-B_i,\quad q'=q+D,\quad
    m=B_h(u+v)/q.
$$
Here $m$ denotes a conditional mean. The Gaussian reference is the ordinary $2i$ circle. The change multiplies its density by the ordinary $n$ pin density divided by the $2i$ pin density. Apart from a constant this is the exponential of $-D(x^2+z^2)/2+B xz$. Thus given the exterior the two laws of $x$ are Gaussians with means $m$ and $m'=(qm+Bz)/q'$ and precisions $q$ and $q'$ respectively. All intervening fillings given these rows have identical conditionals.

Write $\Xi$ for [TT183i (5)](tips183i.md). In the changed Gaussian the conditional expectation of $-Dx+Bz$ given the exterior is $q(m'-m)$ and its conditional variance is $D^2/q'$. The conditional divergence averaged under the change is
$$
  H_h=\tfrac12(q/q'-1-\log(q/q'))+
             (\Xi-D^2/q')/(2q)
      =\frac{\Xi}{2q}-\tfrac12 g(D/q),\qquad g(y)=y-\log(1+y).         \tag{3}
$$
The exterior divergence is $C-H_h$, with $C=-\tfrac12\log(1-\rho^2)$, $\rho=\sinh(k\omega)/\sinh(j\omega)$, by the chain rule. Both are nonnegative. The exterior likelihood is a function of $u,v,z$ alone. In its changed precision the negatives of the off-diagonal entries are
$$
        B_h^2/q'\quad (u,v),\qquad
        B_l+B_h B/q'\quad (u,z),(v,z).                               \tag{4}
$$
Integrate $x$ by completing the square. In the reference the entries with this sign are $B_{2h}=B_h^2/q$ and $B_l$. In what follows only a fixed annulus $0<d\le n\omega\le b<\infty$ is used in each test. There all three changed coefficients are positive for large $n$ and all precision changes are $O(k/n^2)$. The precisions themselves are comparable to $1/n$. This follows by the length derivatives and $h,l\asymp n$.

## 3. Quadratic tests on the duplicate

In one full cube use the coordinates of [CF183i](frame183i.md), transporting both arms to the starting frame. Each tip is transported along its own arm, the terminal row along either arm. Let $M=V/n^3$, $\epsilon=(e n^3)^{1/2}+M^{-1/2}=o(n^{-2})$ with FT's $e$. For **any** deterministic quadratic of bounded operator norm on $(x,u,v,z)/\sqrt n$ on the fixed annulus, the expected absolute deviation from its mean under the aligned changed Gaussian is $O(M\epsilon)$. Here and below these letters in the tile refer to the transverse records. The estimate also permits spatial matrices mixing the modes.

Here is the cross-arm detail. Given the two raw pins, augment each arm separately by its own independent conditional complementary path on the ordinary $n$ circle. Each augmented path has the ordinary law. Write $u$ and $v$ as their aligned Gaussian bridge means given their own transported pins plus residuals. The coefficients are the bounded hyperbolic interpolation weights $\sinh(l\omega)/\sinh(i\omega)$ and $\sinh(h\omega)/\sinh(i\omega)$. In bilinear sums one may replace either transported $z$ by the same fitted matrix of CF §3 applied to the original terminal record, at expected absolute cost $O(M\epsilon)$ in the scaled variables. Use the expected matrix distance and its uniform bound, multiplying by sums of squared readings on the individual arms, whose absolute deviations are controlled by CF (3). This also allows replacing one transport by the other.

For a residual of the first arm divided by $\sqrt n$, condition on the full raw pins, all roots of its augmented path and the other augmented path. Its conditional distribution under the change only needs the first two of these data by the independent sampling. In the Gaussian comparison at those roots and pins it is centered with covariance bounded by a constant, by the tridiagonal bridge inverse. The mean conditional divergence from this comparison, **summed over full tiles**, is at most $C s^3 e$ by the full CF product comparison, the chain rule and product form of the conditional Gaussian. Thus the per-tile bound is $CVe$ by translation of full cubes, or use the average over full cubes throughout. For its scalar pairing with a vector from the other arm of expected squared norm $O(M)$, test both signs at multiplier $\epsilon$. The expected absolute pairing is bounded by
$$
             (CVe+\log2)/\epsilon+C\epsilon M=O(M\epsilon).
$$
In particular the residual cross term has the required zero Gaussian comparison mean. Apply CF (3) to all remaining single-arm terms. This proves the assertion, including each of the nine entries of any bounded bilinear colour comparison. In the nondivisible case the CF bounds are taken after the spatial upper limit. The argument uses no law of the exterior under the reference conditioned on atypical pin values.

## 4. Exterior lower by a test of three rows

On this annulus take the aligned Gaussian log likelihood ratio of the exterior from §2, including its scalar normalization. In each of the three cross terms use the prescription of RP §3. For a coefficient difference of sign $\sigma$ put $\sigma$ outside the maximum over a common relative rotation weighted by the absolute coefficients. Take separate maxima for each pair. The signs are constant in frequency by (4), since $A'_r,B_r$ both decrease with length. Clip the total per cube to $[-nV,nV]$. This is a statistic of just the three spatial rows.

Under the changed Wilson law its mean differs from the aligned value $\sum_*(C-H_h)$ on the annulus by $O(M\epsilon k/n)$. Indeed the estimate of §3 on the scaled variables gains $k/n$ from the coefficient differences. For a rotation maximum use the nine entries. Their Gaussian mean matrix with absolute weights is a nonnegative scalar times identity since all pair covariances are positive by interpolation from the pins and conditional independence. Thus the aligned rotation maximizes the mean. The maximum is Lipschitz in this matrix and clipping fixes the Gaussian mean of the full statistic.

Under the ordinary Wilson reference the log moment of the exponential of the sum over full tiles is at most $C s^3 e$ up to the vanishing fringe density. To see this, in the reference $2i$ circle the three direct arcs have lengths $2h,l,l$. For a negative addition use the actual rotation along its direct arc for the upper and for a positive addition use the rotation net of RP. The combined direct coefficients stay positive by (4), so the closed-path determinant argument of [TT §1](tips183i.md) bounds the Gaussian integral by its identity value. That normalized moment is one by the choice of likelihood. Off the band there is no insertion. On the band the quadratic perturbation at any chosen rotations is bounded in magnitude by $C(k/n)Q_O$ by the endpoint bound of FT §2. Hence FT's Gaussian concentration estimate, clipping and crossing bounds apply. Entropy duality now gives
$$
       (D_i-d_i(h))/s^3
               \ \ge\ V^{-1}\sum_{*,{\rm band}}(C-H_h)-o(k^2 n^{-5}) . \tag{5}
$$
Use a lower spatial limit here and in (6) below if necessary. We used $e=o(n^{-7})$ and $\epsilon=o(n^{-2})$.

## 5. Conditional lower by a change of the erased links

In the same band consider the Gaussian substitution
$$
        x\mapsto m+r(x-m'),\qquad
        w_0=(r-1)x+(1-1/r)m-Bz/(q r),\qquad r=\sqrt{q'/q}.
$$
Here $w_0$ is the shift, a linear function of norm $O(k/n)$ on the four unscaled readings. Use $z$ transported on arm one. The map sends the changed conditional Gaussian to the reference conditional Gaussian. It is allowed to use the root links inside the erased strip in a change of variables that leaves them fixed.

Use the following modification of MV §§2–4. Let $T_p=\sinh((h-p)\omega)/\sinh(h\omega)$, $0\le p\le h$. Project $w_0$ orthogonally by $P$ onto the subspace of the band where **every** $T_p w$ satisfies the boundary constraints in MV §2. The projection is identical in the three colours and $\operatorname{rank}(I-P)\le C n L^2$. Move both arms by $T_p w$ in the initial frame with $w=P w_0$, lifting to tree coordinates and compensating the temporal links as in MV. Crossing faces and the entire exterior are fixed. The determinant is the single $\det(I+P(r-I))$, positive for large $n$ since $\|r-I\|\le C k/n$. The interior changes are translations once the original start and roots are known. Using the success partition of MV §3 costs at most $\log2$ per cube and preserves its injective substitution on each piece.

In the linear energy the change is exactly
$$
       \langle q(x-m),w\rangle+\tfrac12\langle w,qw\rangle .
$$
Indeed $T_p$ solves the interior recurrence with the actual half potentials, making the linear term an endpoint derivative. The two arms at zero give $2A'_h x-B_h(u+v)$. The quadratic term is the same boundary form at zero tip shifts. The recurrence acts in the band after the initial projection. The second term is bounded by $C(k/n)^2$ times the original full linear energy by the endpoint bound of FT §2. Therefore the same chart and exceptional-set estimates apply. Its mean on the original chart is $O(M k^2/n^2)$ by §3. FT (7) bounds the mean error by $O(Ve)+o(M k^2/n^2)$, with the same Haar and failure costs.

Use §3 for the negative energy change plus log determinant. The quadratic comparison costs $O(M\epsilon k/n)$. In the aligned Gaussian dropping $P$ costs $O(n L^2 k/n)$ in the whole expression. Indeed the scaled covariance is bounded, and the quadratic matrix difference has rank $O(nL^2)$ and norm $O(k/n)$. For the log determinant interpolate from $P$ to identity, using the same rank bound in the trace of the derivative and uniformly bounded inverse. This price is $o(M k^2/n^2)$ since $n^5/L=o(1)$. The unrestricted Gaussian expectation is precisely $\sum_{*,{\rm band}}H_h$ by change of variables in the conditional density of $x$. Applying conditional entropy duality as in MV gives
$$
                    d_i(h)/s^3
                 \ \ge\ V^{-1}\sum_{*,{\rm band}}H_h-o(k^2 n^{-5}).   \tag{6}
$$

## 6. Completing the profile and checking the last row

The full cost $D_i/s^3$ is the trace density of $C$ up to $o(k^2 n^{-5})$ by SL and FT. Thus (5)–(6) leave at most the complementary trace of $C$ on this scale. Exhaust the annuli **after** the scaled limits, using the integrable bound of SL §2. In (3), with $n\omega\to x>0$,
$$
  \frac n k\left|\frac Dq\right|\to
          \frac{x\tanh(tx)}{\sinh^2(x/2)},\qquad
  \frac{n^3}{k^2}\Xi\to\frac{2x^3\coth(x/2)}{\sinh^2(x/2)} .
$$
Use $g(y)\sim y^2/2$ and the radial weight $3x^2 dx/\pi^2$ to obtain (2). This proves (1) at all interior fractions.

For the terminal row compare its ordinary marginal at periods $n$ and $2i$. In one Gaussian mode its variance ratio is
$$
   \lambda=\coth(j\omega)/\coth(i\omega).
$$
Use the corresponding scalar Gaussian log ratio on each mode of a compact annulus. Its changed mean is $\tfrac12 g(\lambda-1)$ per mode up to the summed errors of §4 by CF. The exponential moment upper follows exactly as there. In detail the inserted quadratic changes only the scalar diagonal at $z$, by $O(k/n^2)$ on the band. The twisted one-pin precision is $2A'_{2i}I-B_{2i}(U+U^*)$ for the net rotation $U$. At identity it is smallest and remains positive after the addition. The one-arm bridge constant is independent of $U$, so identity maximizes this Gaussian integral. Use FT §2 for the chart comparison. Since $n|\lambda-1|/k\to2x/\sinh x$, this yields
$$
    \liminf\frac{n^5}{s^3 k^2}(D_i-d_i(i))
       \ \ge\ \frac3{\pi^2}\int_0^\infty\frac{x^4}{\sinh^2 x}\,dx
       =\frac{\pi^2}{10}.
$$
This is also $8\pi^2/5-F(1/2)$ by substitution in (2). Monotonicity of erasure and the interior limits furnish the reverse inequality by approaching $1/2$ from below. The same monotonicity at zero and continuity yield uniformity, for instance by taking subsequences with convergent $h/n$. This proves (1).

**Search and limits.** [Prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round183i.md). Additional lane and plain main searches for retained tips and strip fractions. Compare [ES182i §2](strip182i.md), which uses an auxiliary normalization, and [CP95 §2](profile95.md) on a different display test. The split calculation uses neither its heat channel nor a bound at fixed exterior values. The endpoint fraction here concerns the two periods with $k=o(n)$ in (1). It need not persist at long physical distances. No assertion of spectral simplicity or physical matching follows.
