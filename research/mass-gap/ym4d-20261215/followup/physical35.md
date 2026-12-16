# PH35. Common pressure cancellation and Fisher zeros at a physical period

16 December 2026 UTC. Same-family exploratory argument for ordinary isotropic SU(2) Wilson theory. Write $b$ for the entire time period ($2u$ in [GA30](activation30.md)), $n\ge6$ even for the spatial side, $b\ge4$ even and $V=n^3b$. With probability Haar let $F_b(z)=\int\exp(z\sum_p \operatorname{Re}U_p)$, where the real part is half the fundamental trace. Write $X_b=\log\operatorname{Tr}\mathcal R^b$ for the true Perron-normalized gauge-invariant transfer at $\beta>0$. The bound below also majorizes the flat-neutral log heat. It removes the common analytic bulk. The surviving cost involves **distinct** zeros with unequal orders in $F_b^2$ and $F_{2b}$. We derive upper and lower estimates on that cost, including a range where dropping it fails for Wilson itself.

## 1. Finite inequality

Take $\alpha>0$, $\rho=\tanh(\alpha\beta/2)<s<1$, $r=\rho/s$ and
$$
 f(w)=\alpha^{-1}\log\frac{1+sw}{1-sw},\qquad
 B=\alpha^{-1}\left(\log\frac{1+s}{1-s}+\pi/2\right).
$$
The unit disk maps injectively inside $|z|\le B$, $|\operatorname{Im}z|<\pi/(2\alpha)$, with $f(0)=0$, $f(r)=\beta$. For each distinct $\zeta$ in this image with $2\operatorname{ord}_\zeta F_b\ne\operatorname{ord}_\zeta F_{2b}$ put $v=f^{-1}(\zeta)$ and define
$$
 P(w)=\prod_v\frac{w-v}{1-\bar v w},\qquad G(x)=-\log|P(x)|.
$$
This is a finite product and has no real zeros in the disk. For $0<\epsilon<1$,
$$
 X_b\ \le\ \frac{C V B}{\epsilon}
 \exp\left(\sup_{0<x\le r}\{G(x)+(1-\epsilon)4b\log x\}\right).                 \tag{1}
$$
The constant is absolute. One may instead use $C V B\,r^{4b}\exp(\max_{[0,r]}G)$.

**Proof.** On the real axis,
$$
 X_b\le H(\beta):=2\log F_b(\beta)-\log F_{2b}(\beta)=2X_b-X_{2b}\le 2X_b.
$$
Near zero the analytic germ satisfies
$$
 H(z)=6n^3(z/4)^{4b}+O_{n,b}(z^{4b+1}).                           \tag{2}
$$
In fact the spatial half-weight $M_z$ multiplies the two sides of the temporal convolution $C_z$. On gauge invariants its expansion is
$C_z=c(z)P_0+(z/4)^4P_\square+O_{\rm HS}(z^5)$,
where $c(0)=1$, $P_0$ projects to constants and $P_\square$ to the $3n^3$ fundamental spatial plaquette characters. This follows from [CT20 §1](continuous20.md) before flat restriction. A nontrivial edge label $l$ costs at least order $l$ by the character series, and a nonempty invariant support has no leaf. Any cycle has at least four edges, with only elementary circuits at length four. Every such circuit at order four uses the fundamental multiplier $z/4+O(z^2)$ on each edge. The kernel Taylor series converges in Hilbert-Schmidt norm at fixed box by bounded action.

The simple spectral projection of $M_z C_z M_z$ near 1 differs by $O(z^4)$ from that of $c(z) M_zP_0 M_z$, by the resolvent identity on a fixed separating circle. Compressing by the complementary spectral projection on **both** sides therefore makes the rank-one term $O_{\rm HS}(z^8)$. The residual starts with $(z/4)^4P_\square$. Its $b$th power has trace $3n^3(z/4)^{4b}+O_{n,b}(z^{4b+1})$, by Hilbert-Schmidt multiplication. The isolated eigenvalue raised to $b$ and $2b$ cancels in the log difference. This proves (2) without uniform control of its Taylor remainder.

Put $D=(H\circ f)'$ using logarithmic derivatives, which are meromorphic with simple poles. We claim
$$
 |P(w)D(w)|\le C V B/(1-|w|).                                    \tag{3}
$$
For either partition $F$, $F(0)=1$ and $\log|F(z)|\le12V|z|$. Jensen on radius $6B$ gives at most $CVB$ zeros with multiplicity inside $3B$. On a zero-avoiding circle of radius $R\in(2B,3B)$ divide out its interior zeros by the radius-$R$ Blaschke factors with multiplicity. The analytic log of the quotient has real part at most $12VR$ and real part at zero at least zero. Its derivative is $O(V)$ on $|z|\le B$, by the Poisson formula applied to the nonnegative harmonic deficit and its mean at zero. The reflected denominator of each factor costs at most $1/(R-B)$ in the logarithmic derivative. Consequently there
$$
 H'(z)=O(V)+\sum_{|\zeta|<R}\frac{2\operatorname{ord}_\zeta F_b-\operatorname{ord}_\zeta F_{2b}}{z-\zeta},
$$
where the remainder is analytic. Use one radius for both functions.

Write $d=1-|w|$. Then $|f'(w)|\le C B/d$. For each nonzero residue the transformed pole obeys $|P(w) f'(w)/(f(w)-\zeta)|\le C/d$. Indeed on $|h|\le d/16$ the ratio $f'(w+h)/f'(w)$ differs from one by less than $1/4$, directly from its two linear denominator factors. If $|f(w)-\zeta|<d|f'(w)|/32$, Rouché on this circle gives a preimage $v$ with $|v-w|\le2|f(w)-\zeta|/|f'(w)|$. The corresponding factor of $P$ has modulus at most $|v-w|/d$. Otherwise the estimate holds without this factor. This proves (3), counting multiplicities only in its prefactor.

Set $N=4b$. By (2) the analytic function $PD$ vanishes through degree $N-2$. On $|w|\le 1-1/N$, division by $w^{N-1}$ and the maximum principle give $|PD|\le CVB N |w|^{N-1}$. Integrate on $[0,r]$, reserving $N x^{\epsilon N-1}$ for the integral, or the full $N x^{N-1}$ for the alternative. If $r>1-1/N$, the trivial $H(\beta)\le24V\beta$ proves both bounds by enlarging $C$.

### Subtracting nearly coincident zeros

For a quantitative comparison we can first subtract nearby zeros in pairs. Regard the signed orders above as unit charges at $v$ in the disk. Pair any positive and negative charges $v_+,v_-$, allowing repetitions up to their multiplicities. Use only pairs whose joining segment misses both $0$ and $r$. On it put $m=\min|v|>0$, $d_*=\min|v-r|>0$ and $\ell=|v_+-v_-|$. Leave all other charges in $P_*$, using each remaining location once, and set $G_*=-\log|P_*|$. Then
$$
 X_b\le C r^N\left[e^{\max_{[0,r]}G_*}\left(VB+
 N\sum_{\rm pairs}\ell m^{-N}\right)
 +\sum_{\rm pairs}\ell m^{-N}/d_*\right].                          \tag{1a}
$$
The last distance is to the endpoint only. The time-dependent weight on a pair is $(r/m)^N$, which can be very costly for zeros well before the endpoint.

Indeed subtract from $D$ the signed pairs of $R_v(w)=(w/v)^{N-1}/(w-v)$. The remainder still vanishes through degree $N-2$. For each removed charge the function
$f'(w)/(f(w)-f(v))-1/(w-v)$ is bounded by $C/(1-|w|)$. For $|w-v|<(1-|w|)/16$ expand the local derivative ratio from the proof of (3), with error $O(|w-v|/(1-|w|))$. Outside that ball the same Rouché argument bounds both fractions. The additional polynomial $1/(w-v)-R_v(w)=-\sum_{j=1}^{N-1} w^{j-1}/v^j$ costs at most $N^2\ell m^{-N}$ **per pair** by differentiation in $v$. Apply (3)'s argument to the remainder with $P_*$, adding this polynomial bound before using the maximum principle. Integration gives the first bracketed term in (1a). For the removed terms the real integral of $R_v$ from 0 to $r$ equals
$$
 \log|1-r/v|+\operatorname{Re}\sum_{j=1}^{N-1}(r/v)^j/j.
$$
Its directional derivative is the real part of $r^N\,dv/[v^N(v-r)]$. Integrating along the joining segment proves the last term. This formula only uses real parts and hence needs no logarithm branch along the segment.

## 2. What the real Wilson estimates give

Suppose $\beta\to\infty$, $\min(n,b)\ge (2\beta)^{21/80}$ and use the separate mean-action input [CP34 (6)](period34-common.md). For $y\in[\beta/2,\beta]$, $0<t\le y/4$, the **total** multiplicity in $|z-y|\le t$ for the two partitions satisfies
$$
 N_y(t)\le CV\left[t^2/\beta^2+t\,\log^C(2\beta)\,\beta^{-41/20}\right].         \tag{4}
$$
Indeed for $p=(\log F)/\text{volume}$ the real expansion gives
$p'(q)=6-9/(2q)-d_0/q^2+O(\log^C(2\beta)\beta^{-41/20})$ on $[y-2t,y+2t]$ with CP34's common coefficient $d_0$. Subtract the affine tangent at $y$ in the log. Positivity bounds the complex log modulus by the real log at the real part. Integration of the derivative estimate therefore bounds the centered log modulus on the radius-$2t$ circle by the right side of (4). Apply Jensen at $y$. This also excludes any zero at distances for which that bound is less than one.

For $\alpha$ in a fixed compact subinterval of $(0,\infty)$ and $B=O(\beta)$, (4) implies
$$
 \sup_{\beta/2\le f(x)\le\beta} G(x)\le C V/\beta^2.                       \tag{5}
$$
In fact replacing $x,v$ by $sx,sv$ decreases their pseudohyperbolic distance by Schwarz-Pick. Each cost at $y=f(x)$ is at most $-\log|\tanh(\alpha(y-\zeta)/2)|$. This is $O(1+\log(1/|y-\zeta|))$ within distance one, and $O(e^{-c|y-\zeta|})$ beyond, using the strip. Integrate $N_y(t)/t$ up to one, sum unit shells to $y/4$, and use the global $O(VB)$ count farther away. The bound (5) is still extensive.

**A Wilson obstruction to widening the strip.** Under [SW30.1](shift30.md) and its spatial size condition, fix $0<\sigma<1/4$ and suppose $b\beta^{-\sigma}/\log(V\beta)\to\infty$. Choose $\alpha=\sigma\log\beta/\beta$ and $s=(1+\rho)/2$. The number of **distinct unmatched** zeros inside $f(\mathbb D)$ is at least
$$
 c_\sigma\, b\beta^{-\sigma}/\log(V\beta).                            \tag{6}
$$
To see this, take a dyadic $m\asymp\beta^q$ with $\sigma<q<1/4$. SW30 gives even a neutral mode of energy at most $2/m$ in lattice units using $I=(1,2)$. Thus $X_b\ge \tfrac12 e^{-2b/m}$. Now $B=O_\sigma(\beta)$ and $-\log r\asymp\beta^{-\sigma}$. The alternative to (1) forces $\max G\ge c b\beta^{-\sigma}$. Each term costs at most $C_\sigma\log(V\beta)$, since neither partition can vanish at $|\operatorname{Im}z|<1/(12V)$ by positivity of the real part of every integrand, and the pointwise bound in the proof of (5) is at most $-\log\tan(\alpha/(24V))$ here. Indeed $|\tanh(x+i y)|\ge |\tan y|$ for $|y|<\pi/4$. This proves (6) even at exponentially long times. It does not require a matched continuum or imply a comparable count in a strip of fixed width.

## 3. Physical periods and controls

To make the scale explicit, assume $\log(1/a)/\beta\to c>0$, $L=na=a^{-h+o(1)}$ with $0<h<\infty$ and $ab\sim A\log L$. Take $\alpha=\log(1/a)/\beta$, $\epsilon=1/\log L$, $s=1-\epsilon(1-\rho)$. Then $B=O(\beta)$, $4b\log r=-(8A+o(1))\log L$. Hence $\max G\le(\Gamma+o(1))\log L$ would give
$$
 X_b\le L^{3+4/h+\Gamma-8A+o(1)}.                                 \tag{7}
$$
For exponent below one this supplies GA30.5, with $\delta$ the maximum of that exponent and zero. For $e=3+4/h+\Gamma-8A<0$ it even gives $\liminf E_1\ge-e/A$ on the entire gauge-invariant cutoff vacuum complement, since $e^{-ab E_1}\le e^{X_b}-1$. This covers vectors changing with cutoff. Such a bound would still require a matched construction. Formula (1) tolerates a larger cost earlier along the path. Conversely if along the chosen sequence a gauge-invariant cutoff vector has nonzero spectral weight orthogonal to the vacuum below physical energy $E$, then $X_b\ge L^{-AE+o(1)}/2$ by one eigenvalue, forcing $\max G/\log L\ge 8A-3-4/h-AE-o(1)$. This tests overstrong zero exclusions even in a massive limit. For any fixed $0<\alpha<c$ one obtains the stronger lower count $\gtrsim b e^{-\alpha\beta}/\log(V\beta)$ on distinct unmatched zeros by the proof of (6), with $s=(1+\rho)/2$. Indeed $\log X_b\ge -O(\log L)$ while $be^{-\alpha\beta}\gg\log(V\beta)$.

**At the actual MC35 tuning.** Take [MC35 (9)–(12)](matching35.md) on its stated inputs, with $n$ even of order $m^{1+h}$, $h>1$, $a=1/m$, and $b\ge8m$ even with $b=O(m\log m)$. No assumption that $\log(1/a)/\beta$ has a positive limit is necessary. Put $\alpha=\kappa\log m/\beta_m$ for fixed $0<\kappa<1$, and $s=(1+\rho)/2$. Then **on this calibrated Wilson sequence**
$$
 \#\{\text{distinct unmatched zeros in } f(\mathbb D)\}
 \ \gtrsim_{\kappa,h,q}\ b\,m^{-\kappa}/\log m .                 \tag{8}
$$
Indeed (9) in MC35 gives $c_{4m}=q/4$ on a vacuum-orthogonal vector of norm at most one. Thus $X_b\ge\tfrac12(q/4)^{b/(4m)}$ by a single mode, including when MC35 (12) becomes vacuous. Here $B=O_{\kappa}(\beta_m)$, $\log(VB)=O(\log m)$ by (11) there and $-\log r\asymp m^{-\kappa}$. The alternative after (1) forces $\max G\gtrsim b m^{-\kappa}$. Each charge costs at most $O(\log m)$ by the strip test used in (6) since $\alpha/V\to0$ and $1/\alpha$ is at most polynomial. Taking a bridge of length $\lceil\log m\rceil$ permits these strips to have width bounded below, whereas the lower bound on coupling from a very slowly growing bridge would not ensure this. At $\kappa=1$ the logarithmic orders compete, and (8) is not asserted there. At the critical choice $\alpha=\log m/\beta_m$, $s=1-(1-\rho)/\log L$, $ab\sim A\log L$, the same proof of (7) works since $B$ grows at most like $m^4\log^4 m$. Use the actual $\gamma=\limsup\log(2+\beta_m)/\log m\le4$ and replace $4/h$ by $(4+\gamma)/h$ in the exponent. Thus the upper and lower tests can both be applied on one calibration, without fixing an asymptotic beta function. This tests the zero omission at the very tuning where physical survival has been arranged. The critical width and the heat upper bound remain open.

The coefficient 8 is sharp for this general transfer argument. Give a symmetric two-state transfer the constant and alternating eigenvectors, with eigenvalues $\cosh^4(\alpha z/2)$ and $\sinh^4(\alpha z/2)$. The real kernel is strictly positive, cycle partitions are entire of exponential type, the contact order is $4b$ and there are no zeros inside the indicated strip. For $K$ independent copies the log heat at the above scale is $K L^{-8A+o(1)}$. For instance fix $\alpha=1/2$, $a=e^{-\beta/2}$ and $K=3n^3$. Then $2K(\alpha/2)^{4b}=6n^3/4^{4b}$ even matches the coefficient of (2), and the exponential type $2\alpha Kb=3V$ for the period-$b$ partition is within the volume bound. A proposed increase $8\mapsto8+\eta$ at the same volume prefactor would fail when $A\eta>1/h$. Replacing $\alpha$ in the transfer by $2\alpha$ makes the excited physical energy tend to zero and the heat per copy tend to $\log 2$. Its zeros at $|\operatorname{Im}z|=\pi/(4\alpha)$ enter the wider test strip. One such hidden copy leaves GA30.5 intact but can add a vacuum direction. With $K\asymp L^3$ the same modes violate GA30.5, as does the massless Bose control in GA30. These controls are outside the Wilson model.

**Open estimate.** At the critical width the real-law zero count (5) is far too large for (7). The missing input is to control the weighted signed displacement in (1a) together with the remaining charges, or to bound the cost in (1) directly. No matched construction, uniqueness or physical edge is established.

## Search and verification

The branch search used CT20 §1, [CT21 §5](continuous21.md) on anisotropic series cancellation, SW30, GA30 and CP34. Default-branch searches for “normalized heat Perron”, “Perron finite-size pressure”, “winding cluster expansion” and “subtracted thermal pressure”, and open PRs for “Yang Mills thermal pressure”, returned no matching item. No novelty claim. David Gamarnik, [Correlation Decay and the Absence of Zeros Property](https://arxiv.org/pdf/2011.04915), pp. 1–3, discusses Alexander Barvinok's interpolation and the self-reducible graph setting. Here the logarithmic **derivative** allows simple poles and the transfer gives the contact order. Yannick Meurice, Alexei Bazavov, Bernd Berg, Daping Du, Alan Denbleyker, Yuzhi Liu, Donald Sinclair, Judah Unmuth-Yockey and Haiyuan Zou, [Fisher zeros and conformality](https://arxiv.org/pdf/1210.6969), §2 and Fig. 2, discuss finite-size scaling and mixed-action numerical zeros. We import no zero locations. Hao Shen, [Anisotropic lattice Yang–Mills](https://arxiv.org/pdf/2611.39042), Theorem 1.2 and §5, uses planar integration and replica switching. The theorem allows unrestricted couplings on disjoint pairs of directions and requires small couplings on the others. The small mixed-coupling hypothesis excludes this isotropic path. See also the separate [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) source records on multiplicity and common normalization. No arithmetic inference enters. [Finite diagnostic](physical35.py) tests the contact and pole accounting. Same model family only, pending independent review.
