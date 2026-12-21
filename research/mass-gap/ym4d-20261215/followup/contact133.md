# CF133. A Wilson vacuum estimate from losses between separated observations

21 December 2026 UTC. Same-family working argument. Use ordinary pure isotropic four-dimensional Wilson SU(2), probability Haar and plaquette cost $\beta(1-\operatorname{ReTr} U_p/2)$. Fix a stationary jointly translation-ergodic phase as in [MP112 §§1,4](match112.md) at each finite positive coupling. Import the axial site and bond reflection tests, axial symmetries, the [MA53 (2)](match53.md) cone for every ordered pair and the absence of a centered invariant at **each fixed cutoff** from [MA63 (2)](match63.md). The last input is applied with a possibly enormous finite raw norm before any refinement. These hypotheses need independent verification. Use the actual normalized axial transfers of this probability law, with time transports integrated and both spatial half weights in finite transfer notation. No empirical input.

## 1. A finite estimate with no raw norm on the right

Use an even lattice width $w\ge2$, an integer $b\ge1$, and $L=w+2b$. Let $F$ be a centered complex gauge-invariant reading in $[0,w]^4$ of finite raw second norm. Put $J_i=\tau_{we_i}\theta_i$ for the reflection in the middle of the box across axis $i$, acting linearly on readings. In the reflected space for that axis write $R_i$ for its positive unit-step contraction and set

$$
 v_i^+=[\tau_{be_i}F]_i,\qquad
 v_i^-=[\tau_{be_i}J_iF]_i,\qquad
 D_i^\pm=\langle v_i^\pm,(1-R_i^L)v_i^\pm\rangle .
 \tag{1}
$$

For example $D_i^+$ is the difference of $\langle J_i F,\tau_{Le_i} F\rangle_{\rm raw}$ and $\langle J_i F,\tau_{2Le_i} F\rangle_{\rm raw}$. The two gaps between boxes are $2b$ and $2b+L$. Both are strictly positive. No translation with overlapping interiors is used in the data.

Select **any** $d=2$ or $3$ spatial axes $I$ and put

$$
 A=D_0^++D_0^-+\sum_{i\in I}\sqrt{D_i^+D_i^-},\qquad e=-\log R_0 .
$$

With an absolute constant $C$, for every $h\ge0$ and integer $n\ge0$,

$$
 \boxed{\begin{aligned}
 \|1_{[0,h]}(e)v_0^+\|^2 &\le C A\min(1,(Lh)^{d-1}),\\
 \langle v_0^+,R_0^n v_0^+\rangle &\le C A (1+n/L)^{1-d}.
 \end{aligned}}
 \tag{2}
$$

In particular at $n=0$ the losses control the entire squared norm. The same holds for $v_0^-$ by replacing $F$ by $J_0 F$. Uniform bounds on the separated returns themselves are sufficient, though (2) only charges the losses. There is no parity restriction on $F$. At $d=3$ this retains the power of MA63 (2).

## 2. A signed test with positive spectral response

For the normalized Haar measure $dq$ on the angle circle take even continuous tent functions $u,v$ of integral one, on $|q|\in[\pi/2,2\pi/3]$ and $|q|\in[5\pi/6,\pi]$, respectively. Each is linear on each half interval, zero at the endpoints and outside, with height 12. Write $g=u-v=\sum_{n\in\mathbb Z}a_n e^{inq}$. Its Fourier series is absolutely convergent by piecewise linearity, $a_{-n}=a_n\in\mathbb R$, and $a_0=0$. For $0\le\lambda\le1$ define

$$
 H(\lambda)=\sum_{n\ge1} a_n\lambda^{n-1},\qquad
 \frac{\sqrt3-1}{32}(1-\lambda)
       \le H(\lambda)\le 2(1-\lambda).
 \tag{3}
$$

Indeed for $\lambda<1$ sum the series as the integral of $g(q)$ times
$f_\lambda(\cos q)$ with $f_\lambda(x)=(x-\lambda)/(1-2\lambda x+\lambda^2)$. On the first tent $x\ge-1/2$, on the second $x\le-\sqrt3/2$, and throughout $-1\le x\le0$. The derivative is $(1-\lambda^2)/(1-2\lambda x+\lambda^2)^2$ with denominator between 1 and 16. Integrate the pairwise difference against the two probability tents to get (3). Continuity gives $\lambda=1$, also directly from $g(0)=a_0=0$.

For $k\in\mathbb Z^I$ embedded in the spatial lattice form

$$
 c(k)=\sum_{n\in\mathbb Z} a_n
     \langle J_0 F,\tau_{L(ne_0+k)} F\rangle_{\rm raw}.
 \tag{4}
$$

The missing $n=0$ removes the possibly divergent contact. For $n>0$ the pairing is
$\langle v_0^+,R_0^{(n-1)L}U_0(Lk)v_0^+\rangle$, with $U_i$ tangential translation in axis $i$'s reflected space. For $n<0$ apply the linear unitary $J_0$ to both raw slots. This replaces $v_0^+$ by $v_0^-$ and $n$ by $|n|$, keeping $k$ fixed. Thus $c(k)$ is the Fourier coefficient of the positive measure on the $d$ coarse spatial angles $p$,

$$
 \gamma(dp)=\int H(\lambda)
       \big(\nu_++\nu_-\big)(d\lambda,dp),\qquad
 c(0)\le2(D_0^++D_0^-),
 \tag{5}
$$

where $\nu_\pm$ are joint spectral measures of $R_0^L$ and $U_0(Le_j)$, $j\in I$, on $v_0^\pm$. No unknown equal-time covariance enters (5).

## 3. Exponential summability after changing the transfer direction

Given $k\ne0$ choose $i\in I$ with $|k_i|=\|k\|_\infty$. First let $k_i>0$. The same sum (4) in direction $i$ is exactly

$$
 \left\langle [\tau_{be_i}J_iJ_0 F]_i,\quad
 R_i^{(k_i-1)L}U_i(L(k-k_i e_i))\,g(U_i(Le_0))\,v_i^+\right\rangle .
$$

Here $g$ on a unitary is evaluated on its spectral angle. This equality follows term by term by moving the $J_i$ reflection across the first gap. The first vector is the tangential $J_0$ image of $v_i^-$, with the same $R_i$ spectral measure by axial symmetry. For $k_i<0$ first apply $J_i$ in both raw slots. The first vector then becomes the tangential $J_0$ image of $v_i^+$ and the second becomes $v_i^-$. The time shift is unchanged.

If $q$ is the angle of $U_i(Le_0)$, MA53 gives
$|\sin(q/2)|\le L\sinh((-\log R_i)/2)\le\sinh((-L\log R_i)/2)$
on the joint spectrum. Consequently on the support of $g$, $R_i^L\le\rho=2-\sqrt3$, also valid on the transfer null space. The squared norm of the projection of either vector to this spectral region is at most its corresponding loss divided by $1-\rho$. Tangential reflections preserve the losses. Thus

$$
 |c(k)|\le \frac{12}{1-\rho}\sqrt{D_i^+D_i^-}\,
             \rho^{\|k\|_\infty-1}\quad(k\ne0),
 \qquad 0\le \gamma(dp)\le C A\,dp ,
 \tag{6}
$$

where $dp$ is probability Haar. The density bound follows by absolutely summing the Fourier series using (5). The number of indices at radius $r\ge1$ is $(2r+1)^d-(2r-1)^d$. All exchanges take place at one cutoff.

On $s/2<Le\le s\le1$, the cone applied in time gives $|p_j|\le Cs$ in every selected spatial angle. By (3), $H(e^{-Le})\ge c s$. Thus (5)–(6) give squared mass at most $CA s^{d-1}$ on that shell. Sum over $s=Lh, Lh/2,\ldots$ for $0<Lh\le1$. The exact atom $e=0$ is absent by centering and MA63 (2) at the fixed cutoff. Above $Le=1$ the squared mass is bounded by $D_0^+/(1-e^{-1})$. This proves the first part of (2), including the total mass bound. For $n>0$ integrate the distribution function against $n e^{-nh}dh$ and use the total mass bound as well. This proves the second part.


## 4. Enlarging the matched system

Take spatial volume first at every cutoff as in MP112, then one common free refinement at inverse spacing $m\to\infty$. Use (1) with $L/m\le W$ and $b/m$ bounded below by a positive constant. Allow every such centered family with $\sup_m A_m<\infty$, even if the raw second norms grow without bound. Use as generators $v_0^+$ **with an additional forward shift** of $\ell_m\ge a m$ steps, $a>0$, in a fixed physical window. This extra shift spends part of a physical buffer. Include 1, allow spatial translates and test each required product as a whole. The support, loss and buffer bounds may vary between generators. An equivalent choice uses ordinary joint subsequences on prescribed countable systems. On this system

$$
 \|1_{[K,\infty)}(-m\log R_0) R_0^{\ell_m}v_0^+\|^2
       \le C A_m e^{-2aK},\qquad
 \langle v,e^{-TH}v\rangle
       \le C(\sup_m A_m)(1+T/W)^{1-d}
 \tag{7}
$$

for every centered limiting generator $v$ and physical $T\ge0$. The first inequality is spectral calculus and (2). On compact physical energies MA53 controls all three one-step spatial angles by $O(K/m)$, also if $d=2$. Thus the rounded physical shifts have vanishing rounding error on these bands, and the first inequality removes the tails. Passing the translated reflected Grams to the common limit, quotienting and completing gives the strongly continuous spatial group and positive self-adjoint contraction semigroup $e^{-TH}$ exactly as in MA63 §4. The second inequality is (2) after refinement. Each such generator is perpendicular to the kernel by sending $T$ to infinity, hence so is the closed centered span. The vacuum is simple on the whole enlarged completion. These estimates concern absolute norms, including for any additional diverging waits before refinement. They do not allow division by a vanishing late norm.

All earlier raw-bounded buffered families are included by splitting their buffer, translating their support into the box and using raw contraction in every orientation. On the selected calibration of MP112 (1), its centered bounded witness still has return at physical time four exceeding that at eight by at least $\delta/2$, on MP112's hypotheses. Thus the system is nontrivial there. No identification of the interacting fields or of arbitrary sectors outside this completed span follows.

**Conditional edge with a raw growth budget.** If [SP132 (1)–(5)](single132.md) holds on its inputs at the same couplings and $t=n_m/m$, impose additionally $\log(1+\|F_m\|_{\rm raw})=o(t)$ on each generator. Then SP132 (2) holds on this enlarged system too. Indeed for $0<E<\liminf_m(-\log a_{\beta_m}(n_m))/t$ choose $\eta>0$ with $E+3\eta$ strictly below this limit. Use $R=\lfloor e^{\eta t}\rfloor$ and apply SP132 (5) to the raw unit rescaling, then multiply back. Both terms there are exponentially small in $t$ before rescaling since $\beta_m w^4=o(t)$ for $w=O(m)$. The same is true afterwards. The forward shifts contract. Fixed-time limits and (7) therefore exclude every band strictly below the threshold by continuous spectral approximation, then density. Without that raw budget the present proof of simplicity still works. The positive logarithmic heat rate itself remains open.

## 4a. What happens to hidden invariants of a mixture

For this extension drop joint ergodicity but keep the full reflection and cone inputs on a stationary Wilson law. Let $\Pi$ be conditional expectation onto its joint translation-invariant sigma field, and $P_0=1_{\{0\}}(-\log R_0)$. For two local future readings $X,Y$ with finite raw second norms at a fixed cutoff,

$$
 \langle [X],P_0[Y]\rangle
             =\langle\Pi X,\Pi Y\rangle_{\rm raw}.
 \tag{8}
$$

Indeed $\theta_0$ preserves the joint invariant space and acts there as the identity on invariant gauge readings. As in [MA54](match54.md), approximate each such vector by local gauge readings and translate the approximants into the future, preserving their error. Reflection positivity gives a nonnegative form for the linear unitary involution $\theta_0$ on this space, which rules out its negative eigenspace. Now average $\langle\theta_0 X,\tau_zY\rangle_{\rm raw}$ over $z\in\{0,\ldots,J-1\}^4$ with **unit** strides. The raw mean ergodic limit gives the right side of (8). The reflected expression averages powers of $R_0$ and the three commuting spatial shifts. At $R_0=1$ every one-step spatial momentum is zero by MA53. This gives the left side. No decomposition of the phase space into a countable list is needed.

Sections 2 and 3 preceding removal of the atom give (2) on replacing $[0,h]$ by $(0,h]$ and $v_0^+$ by $(1-P_0)v_0^+$. For refinement require bounded $A_m$ and bounded $\|\Pi_m F_m\|_{\rm raw}$ for each generator of §4. The latter is automatic if the actual forward reflected norm is bounded, by (8). Translation does not change $\Pi_m F_m$. Then the kernel of the limiting generator is isometric to the closed span of 1 and the classes of these $\Pi_m F_m$ in the raw Hilbert ultraproduct. More explicitly, if $x,y$ are the limiting vectors of the two families, including their extra shifts, then

$$
 \langle x,1_{\{0\}}(H)y\rangle
     =\lim_\omega \langle\Pi_m F_m,\Pi_m G_m\rangle_{\rm raw}.
 \tag{9}
$$

To see this, take the cutoff limit of the pairing at fixed time $T$ first. The contribution off the exact atom is bounded by the geometric mean of the two off-atom estimates (7), by Cauchy using half the wait on each input. It vanishes as $T\to\infty$. This proves (9), and projected generators span the kernel by density. Consequently simplicity on this system is equivalent to vanishing limiting phase variance for each centered generator. No extra invariant arises from a band shrinking onto zero. The actual phase variances on arbitrary mixtures are not estimated here.

## 4b. A sufficient distributional match away from contact

Suppose $w/m\to W_0$ and $b/m\to B>0$. For each selected axis $i$ including time, and each $X=F,J_iF$, form the reflected pair distribution in physical translation coordinates

$$
 \mathcal C_{m,i,X}
 =m^{-4}\sum_{n\in\mathbb Z,\ k\in\mathbb Z^3}
      \langle J_i X,\tau_{ne_i+k}X\rangle_{\rm raw}\,
      \delta_{(n/m,k/m)}
 \tag{10}
$$

with $k$ tangential to $i$. Distributional convergence in a neighborhood of $(W_0+5B/4,0)$ suffices for boundedness of the corresponding return in (1). In particular convergence solely on such **strictly separated** patches, tested on each whole word, suffices for (7) and simplicity on the selected phases. This uses no values or subtractions where the words overlap.

In fact pick a smooth nonnegative probability bump $a$ supported inside $(W_0+B,W_0+3B/2)$ and a real compactly supported smooth tangential function $f$ as in [SM97a (2)](smear97a.md) with $\widehat f(P)\ge c e^{-\epsilon |P|_1}$ and $12\epsilon<B/4$. Their product can be supported inside the given patch. SM97a obtains the latter function by a scaled compactly supported autocorrelation, using a product of the transforms of independent truncated exponential readings at dyadically shrinking scales. One uniform upper on $\mathcal C_{m,i,X}(a\otimes f)$ suffices.

Indeed for large $m$ every sampled $n$ exceeds $w$. In the joint spectral measure of $[X]_i$ with $E=-m\log R_i$ and principal one-step tangential angles $p$, the test multiplier is

$$
 \left(m^{-1}\sum_n a(n/m)e^{-(n-w)E/m}\right)
     \sum_{\ell\in\mathbb Z^3}\widehat f\big(m(2\pi\ell-p)\big)
       \ \ge\ c' e^{-2bE/m}.
 \tag{11}
$$

Poisson summation gives the second factor, all aliases are nonnegative and the principal one is at least $c e^{-12\epsilon E}$ since $m|p_j|\le4E$ by MA53 as in SM97a §2. The sampled time weights have sum tending to one after division by $m$, and $2b-(n-w)\ge Bm/3$ eventually on their support. At infinite energy both sides vanish. Integrating (11) bounds precisely $\|[\tau_{be_i}X]_i\|^2$. Thus the information required for (7) can come entirely from separated Euclidean distributions, even for a divergent contact renormalization. The actual distributional convergence of proposed interacting Wilson fields remains open.

## 5. Controls and distinctions

**Actual Wilson contact.** Use the one-link example of [SM97a §5](smear97a.md). For an edge of one plaquette let $Y$ be that plaquette's half trace and $Z$ the unit raw normalization of $Y-E(Y\mid\text{all links except that edge})$. This is a local gauge-invariant reading by the finite Gibbs rule. The one-link density is everywhere positive at finite coupling and the half trace is nonconstant in that link, so the normalization exists. Every reflected norm of $Z$ across a strictly positive gap is zero because the other slot omits the chosen edge. In an enclosing cube one may therefore add any finite multiple of $Z$ to the calibrated witness without changing a single vector or loss in (1), while the raw norm grows arbitrarily fast.

This can also violate the raw covariance condition [SM97a (1)](smear97a.md) on the displayed representative. The raw autocovariance of $Z$ has finite support since it vanishes whenever the translated test omits the chosen edge. Its Fourier density is a nonnegative trigonometric polynomial of integral one. SM97a (3)–(4) express $D_m(\psi)$ as the integral against a nonnegative weight strictly positive near zero. Thus $D_m^Z(\psi)>0$ at each cutoff, with no uniform lower needed. In this seminorm choose the multiple large enough that the reverse triangle inequality forces divergence for the sum. SM97a gives **membership in the raw-bounded span** under its condition. Here the estimate does not claim such membership for every family. This example changes a representative only.

**Slow directions.** On the separately gapless Wilson range in [SF97a §§1,5](filters97a.md), use its unit forward-norm families concentrating at energy zero. Here apply the finite estimate (2) with the entire SF97a buffer assigned to $b$, so that $v_0^+$ itself is their unit vector. If a squared mass $q>0$ survives below physical energy $h$ and $Wh\le1$, (2) requires $A_m\ge c q(Wh)^{1-d}$ whenever that mass is present. In particular for the extra static directions of SF97a these losses cannot stay bounded. With $D_0^+\le1$, the backward loss or the spatial products must pay. The forward norm alone would miss the obstruction. A separate independent static bit visible in the phase violates the fixed-cutoff ergodicity used to remove the exact atom. A bit absent from the whole tested algebra escapes all the observations. The estimate makes no assertion of totality for such an extension.

**Sharp power and gapped comparison.** As non-Wilson controls use the centered scalar Gaussian on the four-dimensional lattice with Fourier covariance $((\mu/m)^2+4\sum_{j=0}^3\sin^2(q_j/2))^{-1}$, $\mu\ge0$. For the mark $m\phi_0$, raw norm grows proportionally to $m$, while all positive-gap returns stay bounded as $m\to\infty$. Indeed at lattice lag $N$ the time Fourier coefficient of the covariance at spatial angle $p$ is $e^{-N\epsilon}/(2\sinh\epsilon)$ where $4\sinh^2(\epsilon/2)=(\mu/m)^2+4\sum_{j=1}^3\sin^2(p_j/2)$, by the geometric series. At $N/m\to T>0$ the scaled return converges to

$$
 \int_{\mathbb R^3}\frac{e^{-T\sqrt{\mu^2+|k|^2}}}
 {2\sqrt{\mu^2+|k|^2}}\,\frac{d^3k}{(2\pi)^3}.
$$

After $k=mp$ the integrand is bounded by $C_T e^{-cT|k|}/|k|$ for all sufficiently large $m$. For $\mu>0$ the one-particle threshold is $\mu$. For $\mu=0$ the return is $1/(4\pi^2 T^2)$, saturating the power for $d=3$ at large time. This is why (2) cannot supply an exponential by itself.

**Reading.** Ryan Abbott, Sarah Fields, William I. Jay, Patrick Oare and Matteo Saccardi, [Causal bootstrap, §III A (24)–(26), PDF p. 5](https://arxiv.org/pdf/2605.20509#page=5), use positivity of a spectral measure and a pointwise kernel inequality to certify a bound from exact Euclidean data. Only this weak-duality step is relevant. Here the positive measures are the two in (5), the explicit signed series has the pointwise bound (3), and absolute convergence permits the infinite series. No strong duality, finite reconstruction or statistical model is invoked. The off-axis bound (6) needs the Wilson reflection and cone inputs. Also compared [MA51 §1](match51.md), [MC98](matching98.md), [MS116](matched116.md), [RM130 §2](match130.md), [SC132](match132.md) and [GA30](activation30.md). Targeted main and open PR searches for contact subtraction with Wilson infrared, unbounded raw Wilson and high-angle Wilson transfer returned no matches. No priority claim.

[Finite checks](contact133.py) exercise the filter, signed displacement and the two spectral controls. They certify no continuum asymptotics.
