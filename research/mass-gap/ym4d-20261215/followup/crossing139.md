# CC139. The value of the motion at a passing finite crossing

21 December 2026 UTC. Same-family working argument at 160433eaf. Use isotropic four-dimensional pure Wilson SU(2), probability Haar and face cost $\beta h_p=\beta(1-\operatorname{ReTr} U_p/2)$. All transfers include the two spatial half weights, time-link integration, gauge projection and each box's own Perron divisor. No empirical input or independent verification.

## 1. Two distinct thresholds

Take the exact first finite crossing $\beta=\beta_m^{\rm per}$ of [CQ111 (5)](calibrate111.md) at dyadic $m$, $s=m^{12}$, fixed $\delta,\epsilon,\xi$ as there. Use **the same** gate, smoothing, admissible real functions $f$, $|f|\le1$, and contrasts $D(F)=(\Theta F)(\tau_{4m}F-\tau_{8m}F)$. Write $P$ for the ordinary four-cube law. Assume along an infinite subsequence the hypotheses of [AP138 §1](application138.md) including a passing neutral test at these couplings, $n=O(m)$, and its conclusions on [NF138](match138.md) and [FX138](flux138.md). The passing test is open. Then for the unique translation-invariant Gibbs law $\mu=\mu_\beta$ and some $c>0$ independent of $m$,
$$
 d=(2-\epsilon)\delta,\qquad
 q_m(\mu):=\sup_f \mu D(F)=d+O(e^{-c m^{11}}).                     \tag{1}
$$
The same holds with $P$ in the supremum. Every sequence of $o(1)$-maximizers of CQ111 (5) has both mean contrasts tending to $d$. With [MP112 §1](match112.md)'s existence of eligible phases near this crossing, for some fixed $a>0$ eventually
$$
       \beta_m^{\rm ph}\le \beta_m^{\rm per}(1-a/m^4).             \tag{2}
$$
In particular equality of the two selected couplings is excluded on these inputs. The relative separation guaranteed here tends to zero. We make no inference that the continuum limits differ.

## 2. Concentration on the growing array

Let $w=32m$, $J=\lfloor s/(2w)\rfloor$. Use exactly the sixteen spatial arrays of [PV109 §3](phase109.md) in CQ111 §2, with $J^3$ placements per image. Write $Y(F)$ for their overall average. We claim for every fixed $t>0$,
$$
 \sup_f P\{|Y(F)-\mu D(F)|>t\}\le C_t e^{-c_t J}.                \tag{3}
$$
First take one column of $J$ placements in one image. Under $\mu$ its law can be computed in a stationary cylinder with the column direction as time, in the spatial limit at **fixed** $m$. Indeed uniqueness implies the coordinate and reflection symmetries of $\mu$. NF138 (1) and its neutral estimates give convergence in TV on every fixed window along the growing dyadic cylinders, including the whole column at this fixed $m$.

In one such cylinder let $B$ be the contrast in its stride of width $w$, centered by its stationary cylinder mean, so $|B|\le4$. Use the stride insertion $K_h$ of $e^{hB}$ for real $h$. The marks are strictly inside their strides. The insertion preserves the neutral subspace since the contractible support sees each simultaneous flat flip as a vertex gauge, with time links changed in the integral too. Write $R$ for the normalized transfer in that direction and $\Omega$ for its unit Perron vector. Then $K_0=R^w$, and on the neutral space orthogonal to $\Omega$ the unmarked norm is at most $e^{-w/D}\le r<1$ with $D=O(m)$ from the passing test, uniformly for the large cylinders. The charged norm could be arbitrarily near one.

Put $l=1-r$. For $|h|\le l/16$, pointwise kernel domination gives $\|K_h-K_0\|\le e^{4|h|}-1\le8|h|$. Also $|\langle\Omega,K_h\Omega\rangle-1|\le16h^2$ by centering and the exponential remainder. The matrix of upper bounds on the block norms for $\Omega\oplus\Omega^\perp$ within the neutral space is
$$
      \begin{pmatrix}1+16h^2&8|h|\\8|h|&1-l/2\end{pmatrix}.
$$
This comparison requires no symmetry of the marked insertion. By the triangle inequality on each output block its norm is bounded by the top eigenvalue of the displayed nonnegative matrix, at most $1+(16+128/l)h^2$ by the diagonal separation $l/2$. Thus the exponential moment of the centered column sum is at most $e^{C Jh^2}$ by the matrix element of $K_h^J$. Send the cylinder side to infinity and use both signs of a sufficiently small fixed $h$ with $C|h|<t/2$ to get a tail at most $2 e^{-|h|tJ/2}$ under $\mu$.

The proof of AP138 §1 **before** the boundary-density step gives TV $O(e^{-c m^{11}})$ on the entire open half-cell for $P$ versus $\mu$. The same applies to each reflected image. A union bound over $16J^2$ columns proves (3). Neither the images nor the columns need be independent.

Use CQ111's function $\Phi$, constant zero up to $\delta$, affine up to $2\delta$ and constant one thereafter. By (3) and Lipschitz continuity,
$$
  \sup_f |E_P\Phi(Y(F))-\Phi(\mu D(F))|=o(1).
$$
As $\sup_f E_P\Phi(Y(F))=1-\epsilon$ exactly, continuity and monotonicity of $\Phi$ give $q_m(\mu)\to d$, also $\mu D(F)\to d$ for every sequence of approximate optimizers of that expectation. On $|\mu D(F)-d|\le\epsilon\delta/4$, replace $\Phi(Y)$ by its affine formula except on an event of probability $O(e^{-cJ})$ by (3) with $t=\epsilon\delta/2$. Even the extrapolated affine formula is bounded on $[-2,2]$ with $\delta$ fixed. By symmetry $E_P Y=E_P D(F)=\mu D(F)+O(e^{-cJ})$ uniformly. Thus the comparison with $\Phi(\mu D(F))$ on this interval has exponentially small error. Choose optimizers within $e^{-J}$ of each supremum separately. Both lie in that interval eventually, giving (1) by the affine slope $1/\delta$. This use of a uniform bound for each $f$ needs no simultaneous concentration event over the function class.

## 3. Varying the coupling on a smaller box

Choose an even dyadic multiple $N=2^j n$ in $[Km,2Km)$, where $K$ is large fixed, exceeding the bound on $n/m$. Use NF138 (1) with $L=N$, centering the contrast in the open half-cell $C$. For inverse coupling $b$ denote its reflected image mixture on gauge orbits by $Q_b$, the raw projected partition by $Z_b^0$, the ordinary bulk log partition per site by $p(b)$ and set
$$
             A(b)=\log Z_b^0-N^4p(b).
$$
Here $Z_b^0$ averages the eight unnormalized seam integrals. At $b=\beta$, $A(\beta)$ and $\theta(N/2)$ are bounded by $C_1e^{-c_1 K}$ from the dyadic estimates of NF138 and AP138. In particular $\|\mu_C-Q_\beta\|_{\rm TV}\le\sqrt{A(\beta)/2}$ on orbits. At other couplings the **unconditional** entropy comparison in NF138 (1) still holds with each translation-invariant Gibbs law at that coupling.

For $\beta/2\le b\le\beta$,
$$
 |A(b)-A(\beta)|+\|Q_b-Q_\beta\|_{\rm TV}
          \le C_2 N^4(\beta-b)/\beta .                             \tag{4}
$$
Indeed the mean total unscaled face cost is $O(N^4/b)$ under the ordinary law by [TM138](tails138.md). Under the projected law use [NP137 (3)](project137.md)'s single-row bound for spatial faces. For a given time face include the actual seam sign in its cost. At its step replace the raw transfer $T$ by $T'$ weakening this face to $b/2$. The marked integral is $\operatorname{Tr}(P_0 T'T^{N-1})$, since the commuting seam may be put at that step. This is at most $\operatorname{Tr}(T'T^{N-1})$ by positivity of both factors on every character, as $T'$ retains positive crossing coefficients, identical half weights and simultaneous flip invariance. The denominator costs at most eight versus the ordinary one. Thus $E_{\rm proj}e^{b h_p/2}\le32$ by TM138, giving the required first moment. This argument also works directly with one seam fixed in location and averaged over labels. Differentiate $\log Z_b^0$ and the normalized projected density, whose derivative in first norm is at most twice the mean total cost. Marginalizing and averaging images contract TV. Integrate the ordinary bound for the per-site log partition on arbitrarily large tori before passing to pressure. These estimates give (4) without differentiability of the bulk pressure.

Take $b=\beta(1-a/m^4)$. For any translation-invariant Gibbs law $\mu'$ at $b$,
$$
 \|\mu'_C-\mu_C\|_{\rm TV}
 \le \sqrt{A(b)/2}+\|Q_b-Q_\beta\|_{\rm TV}+\sqrt{A(\beta)/2}
$$
on gauge orbits. First choose $K$ sufficiently large, then $a>0$ sufficiently small using (4), to make this less than $\delta/16$. A near maximizer in (1) has $\mu'D(F)>\delta$ eventually, since the contrast costs at most four times TV in expectation. This proves (2) on MP112's existence input. We have not continued a seed or assumed monotonicity of the motion.

## 4. An upper bound on the physical edge

On AP138's strictly buffered completion including a CQ111 optimizing sequence, put $g$ equal to the centered lower edge. Its witness has squared norm at most one and contrast $d$, so
$$
       g\le -\tfrac14\log\!\left(\frac{1-\sqrt{1-4d}}2\right).      \tag{5}
$$
There is a sharper bound. Write $z=e^{-4E}$ and
$$
 b_\xi(z)= z^{17/16}(1-z)
       \left(\int_0^1 z^{\xi u/4}\,du\right)^2.
$$
If $z_*$ is the unique root of $b_\xi(z)=d$ in $(0,1/2)$, then $g\le-\log(z_*)/4$. Indeed first perform only the spatial smoothing of $Gf$, and retract the result in time by $\lfloor a' m\rfloor$ with $0<a'<1/8$. It remains strictly buffered with raw norm at most one. Apply the time average to this vector after restoring the shift. At cutoff physical energy $E$ the contrast multiplier is
$$
 z(1-z)e^{-2E\lfloor a'm\rfloor/m}
 \left(\frac{\sum_{k=0}^{\lfloor\xi m\rfloor}e^{-Ek/m}}{1+\lfloor\xi m\rfloor}\right)^2.
$$
On the common completion use fixed forward translations and the Riemann integral. The translated vectors after the positive restored shift have a uniform modulus from $\sup_{E\ge0} E e^{-a'E/2}<\infty$, so the averages pass. Equivalently include these retracted vectors in the same refinement, in which case the estimate applies to the edge of that enlarged completion. For the original completion alone one can use the optimized vector's own positive-energy spectral measure. On every compact energy interval, division by the squared shift and smoothing multiplier recovers a measure of mass at most one, by the cutoff identity and convergence of the optimized vector's fixed-time returns. This convergence tests continuous functions of $e^{-E}$ by polynomial approximation. Exhaust the positive axis and send $a'\uparrow1/8$. Consequently $d\le\sup_{0\le z\le e^{-4g}} b_\xi(z)$. The function increases strictly up to $1/2$ and there exceeds $d$ by CQ111's restrictions on $\xi,\delta$. This proves the assertion. It uses the original gating and time smoothing.

These conclusions sharpen the consequences of a passing test. They do not establish the neutral heat input, identify an interacting continuum field, or prove totality in another theory. [Rational checks](crossing139.py) test the block estimate, clipping and the two scale comparisons. A common static bit would prevent (3) despite identical column marginals. Searches of main code for Wilson calibration concentration and open PRs for Wilson crossing concentration returned no matches. This argument uses the branch sources linked above and elementary exponential moments.
