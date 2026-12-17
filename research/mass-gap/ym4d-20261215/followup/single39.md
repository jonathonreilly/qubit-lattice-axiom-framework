# SA39. One bounded Gaussian-smoothed sign channel sees arbitrarily low energies

17 December 2026 UTC. Working argument by lead39 with nscritic39, singlecritic39 and singleaudit39, OpenAI GPT-6.3 Astra at max. Same family, no independent standing. This uses [SR39](row39.md), [NS39](noise39.md), and [TH37 §§1–2](theta37.md) on their stated inputs.

Use pure isotropic Wilson SU(2), $a=1/m$, even spatial side $n$, $L=n/m\to\infty$, $cm^3\le\beta\le m^{20}$, Perron limit first at each cutoff. Use the neutral physical transfer $R$ normalized at its actual top, $H_m=-m\log R$. For example the [PA37](pairs37.md) crossing on [CE37](coexist37.md) volumes meets these conditions on the inputs there.

There is **one** real gauge-invariant flat-neutral reading $|A_m|\le1$ from the single observation $U+\sqrt{m/\beta}\,G$ in a fixed physical spatial box with standard Gaussian real link coordinates, using a fixed bump and two fixed clipping levels. Every limiting spectral measure $\mu$ of this reading on the normalized transfer satisfies
$$
              \mu(dE)\ \ge\ c\, E^7\,dE\quad(0<E<e_0)               \tag{1}
$$
for common positive constants. In fact the lower measure derived below has full positive support. This is an additional sign channel on the same dynamics. It need not coincide with the packet setting the coupling. No heat bound is assumed.

## 1. A local identity for Gaussian quadratic tests

Use $X(f)$ for the three Maxwell colors in the prior comparison, with the same real two-form $f$ on each. This denotes a raw Gaussian variable. Use magnetic 12-face rows $f=\delta_0\varphi$ as in SR39, as well as smooth four-dimensional smears. Fix **any** bounded real scalar mark $A_m$ of modulus at most one supported in a fixed physical spacetime box. Pass to a joint distributional subsequence of the mark and the tested fields at a common root. Only a countable list is ever needed. Write $A$ for the limiting mark. For every smooth compact one-form $b$ supported at positive distance outside the box,
$$
         \mathbb E[A\, X(f)\cdot X(\mathrm db)]
          =3\mathbb E[A]\langle f,\mathrm db\rangle .                 \tag{2}
$$
Here $\mathrm d$ denotes exterior differentiation, and $\langle f,\mathrm db\rangle$ is the one-color covariance since the projection fixes exact forms.

Indeed in a covering dyadic frame take $h_m=m^{-1}b(\cdot/m)$ on links, in each color in turn. In [W11.4](signed11.md) the action derivative gives just the first signed error. The second-norm estimate of SR39 with these arbitrary $O(1/m)$ coefficients gives
$\lambda D_{h_m}H_W=X_m(\mathrm d_{\rm lat}h_m)+o_{L^2}(1)$
in that color. The difference from sampling $\mathrm db$ with weights $m^{-2}$ is $O(m^{-3})$ per site, negligible in second norm by [PC39](paths39.md). Also $\lambda^{-1}D_{h_m}X_m(f)=\langle f_m,\mathrm d_{\rm lat}h_m\rangle+o_{L^1}(1)$ in that color by the direct insertion and frame bounds of SR39. The variation leaves all raw links of $A_m$ untouched, including for merely measurable marks. Apply the divergence-free Ward identity to $A_m X_m(f)$ and sum matched colors. Common trunk rotations preserve the dot product pointwise, and PC39 and SR39 allow the remaining path changes by Cauchy. Second-moment convergence gives uniform integrability of the products. This proves (2), with the displayed sampling pairing converging by Riemann sums. For the argument below all marks are invariant and all auxiliary frames can share the chosen root. The identity extends by Gaussian second-norm closure, using only the marginal covariance of the fields. In particular it does not declare the mark independent of the Gaussian variables.

For smooth real $a$ compactly supported in $(0,\infty)$ put $\widehat g_a(p)=a(|p|)$ and $Z_a=X(\delta_0g_a)$ on face 12. The one-color variance measure is
$$
                         \nu(dr)=r^3\,dr/(6\pi^2).
$$
Indeed integrate the SR39 weight $(p_1^2+p_2^2)/(2|p|)$ against $d^3p/(2\pi)^3$. The covariance at time separation $t$ inserts $e^{-t r}$. Take a smooth cutoff $\chi$ equal to one near the fixed box. The magnetic row potential $h[a]=\mathrm d^*\Delta^{-1}(\delta_0g_a\,e_{12})$ has spatial transform
$$
 \widehat h[a](t,p)=-i(p_1e_2-p_2e_1)e^{-|p||t|}a(|p|)/(2|p|).
$$
It belongs to $H^1$, with a possible time cusp. Then $Z_a=X(\mathrm dh[a])$ since $\mathrm d\mathrm d^*\Delta^{-1}$ is the covariance projection. This also follows by time mollification and passage to the covariance norm by the integrable temporal multiplier on each spatial shell.

In compactly supported $H^1$, $\chi h[a]=\int a(r)h_r\,d\nu(r)$, where
$$
 h_r(t,x)=\frac{3}{8\pi}\chi(t,x)e^{-r|t|}
 \int_{S^2}-i(\omega_1 e_2-\omega_2 e_1)
               \frac{e^{ir\omega\cdot x}-1}{r}\,d\omega .             \tag{3}
$$
The subtracted term vanishes by oddness, and $d\omega$ is ordinary area. This is entire in $r$ since the power series and first weak derivatives converge on compact sets uniformly up to null sets. In particular $h_0=\chi(x_1e_2-x_2e_1)/2$ and $\mathrm dh_0=e_{12}$ on the box. Write $V_r=X(\mathrm dh_r)$. Use real Gaussians extended linearly for complex parameters.

For colons denoting subtraction of the raw Gaussian expectation, define
$$
 K(r,s)=\mathbb E[A:V_r\cdot V_s:]/\sqrt6 .
$$
This kernel is symmetric and entire, with bounds on every compact rectangle independent of the joint limit since $|A|\le1$. Then
$$
     \mathbb E[A:Z_a\cdot Z_b:]/\sqrt6
                    =\int a(r)b(s)K(r,s)\,d\nu(r)d\nu(s).           \tag{4}
$$
Indeed approximate $(1-\chi)h[a]$ by compact smooth potentials supported outside the box, cutting tails and mollifying within its margin. By (2) the centered product of the far field with any test field pairs to zero with $A$. The same holds for $b$. This leaves just the near pair, giving (4). Near and far variables need not be independent. Countable dense test lists with rational compact intervals and covariance-norm extension suffice to realize the kernel and all the stated pairings in one joint limit. With distinct roots for different lists, adjoin a common trunk to each and use the earlier path comparison before taking the limits.

## 2. A fixed pair of clips

Use the NS39 estimator with one smooth compact spatial bump $\varphi$ of positive integral and leave room in the fixed box for all its paths. Write $X=X(\delta_0\varphi)$ on face 12. Put $B_R=\mathbb E[T_R(Y)\mid U]$ in NS39 and take
$$
                   A_m=B_R\cdot B_S/(RS)
$$
at two **different fixed levels**. Use two conditionally independent vector estimators obtained by splitting one observation into four arrays. Integrating out the extra Gaussian corrections makes this one TH37 reading, invariant on the slice. Keep a common root for $X$ and the estimators. The clipped means can be included in the raw subsequence. In the limit
$$
 \|B_R-X\|_1\le C/R,\qquad \|B_R\|_2+\|X\|_2\le C,\qquad |B_R|\le R
$$
by NS39 and lower semicontinuity, likewise for $S$. Interpolation gives $\|B_R-X\|_{4/3}\le C R^{-1/2}$. The one-color covariance of $V_0$ with $X$ equals $\int\varphi$ since $\mathrm dh_0=e_{12}$ there. This is also obtained by time mollification. Wick contraction and Hölder give
$$
   \left|RS K(0,0)-\sqrt6\left(\int\varphi\right)^2\right|
                  \le C(S/\sqrt R+1/\sqrt S).
$$
Pair $(B_R-X)\cdot B_S+X\cdot(B_S-X)$ with $:V_0\cdot V_0:$. The latter and its product with $X$ have bounded fourth moments by the Gaussian marginals. No fourth moment of the untruncated Wilson packets is needed. Choose $S$ large and then $R$ large, independently of all frequencies. The kernel and its first derivatives on the unit square are bounded uniformly by (3), so $K$ is uniformly positive on a sufficiently small square about the origin in the positive quadrant. The argument would fail with only a global clipping error against unit vectors in shrinking frequency bands.

## 3. Transferring the positive spectral measure

The symmetric tensor $a\odot b=(a\otimes b+b\otimes a)/2$ corresponds isometrically to $:Z_a\cdot Z_b:/\sqrt6$ in Gaussian time-zero second norm. This follows from the two centered pairings of three colors. The time-separated inner product inserts $e^{-t(r+s)}$. Thus for every subsequential limiting spectral measure $\mu$ of $A_m$,
$$
 \mu\ \ge\ (r+s)_*(|K(r,s)|^2\,d\nu(r)d\nu(s)).                     \tag{5}
$$
Here the kernel is taken on a further joint subsequence as above. For clarity consider any open interval $I$ and a finite symmetric sum $F$ of elementary tensors on compact rectangles with $r+s\in I$. Let $Q$ be its Gaussian vector. Approximate the Schwartz spatial functions by compact spatial cutoffs, then use polarization and bounded continuous truncations of squared radii for each product. At the limit remove the truncations first, then the spatial cutoffs, with second-norm convergence by Gaussian moments and covariance-norm approximation. For each fixed bounded approximation $Q_0$ time-zero pairing with $A_m$ passes to the joint raw limit. For a continuous $0\le\xi\le1$ supported compactly inside $I$ and one on the sums from those rectangles, $\|(1-\xi(H_m))Q_{0,m}\|$ converges to its Gaussian counterpart by uniform polynomial approximation in $e^{-E}$ and integer physical returns. The latter is bounded by the approximation error to $Q$. Thus by Cauchy and then removal of the approximation,
$$
           |\langle K,F\rangle|^2\le\mu(I)\|F\|^2 .
$$
This works for real tensors. They are dense in the symmetric square-summable functions restricted to $r+s\in I$ by rectangle approximation and symmetrization. Duality, disjoint open intervals and regularity give (5). In particular there is no need to identify the full joint time dynamics, or to use unbounded quadratic entries at cutoff.

The lower measure has density
$$
 \frac{E^7}{(6\pi^2)^2}
       \int_0^1 |K(Eu,E(1-u))|^2 u^3(1-u)^3\,du .                  \tag{6}
$$
The leading constant is $|K(0,0)|^2/[140(6\pi^2)^2]$. The integral is real analytic and positive except possibly at isolated positive energies, since it starts positive. Its uniform lower bound near zero proves (1) for every limit. Weak compactness on $[0,\infty]$ and testing inside open bands give the full-sequence liminf there. TH37 (2) at degree one also bounds the first energy moment, so there is no loss at infinite energy. The whole kernel can be removed throughout the positive-frequency conclusion.

## 4. Long waits, static sectors and information

After projection off the **entire** kernel the limiting return is bounded below by a positive constant times $T^{-8}$ for large $T$, by integrating (1) up to $1/T$. This is a lower bound only. Other even slower states may exist.

At cutoff center by subtracting the slice mean and write $C_m(j)=\langle A_m-\pi A_m,R^j(A_m-\pi A_m)\rangle$. For every $j_m/m\to\infty$ and $h_m/m\to s>0$,
$$
                         C_m(j_m+h_m)/C_m(j_m)\longrightarrow1 .
$$
Indeed for fixed $e>0$ choose any fixed $0<2d<\min(e,e_0)$. In the spectral measure tilted by $e^{-j_m E/m}$ the normalized weight at $E\ge e$ is eventually bounded by $C d^{-8}e^{-(e-2d)j_m/m}$. The ratio on the rest is at least $e^{-h_m e/m}$. Let $e\downarrow0$. This also proves the corresponding limiting assertion with the whole kernel removed. It requires no uniform spectral approximation at diverging times. A sign fixed for all time can pass a test using only this ratio, and fails (1). An ordinary gapped system fails (1) on every interval strictly below its gap. A vanishing-overlap level at $1/L$ alone can dominate long waits and still fail (1). The sharp massless quadratic comparison in §3 supplies the positive-band control through its genuine continuum energies.

Use $N\asymp L^3$ disjoint spatial translates with private signs of unattenuated means $A_m$, fresh on each of two time slices separated by $u$, $2u/m\sim C\log L$, $C>0$. Write $I_m$ for their paired mutual information in nats. Fix $0<2d<e_0$ and use TH37 (3) with degree one, band $[d,2d]$ and $w$ its squared weight. Its proof attenuates with
$\epsilon^2=w(e^{d/m}-1)/(4/m+w(e^{d/m}-1))\ge wd/(4+wd)$
before undoing attenuation by data processing. Thus
$$
           c_d L^{3-2Cd+o(1)}\le I_m\le N\log2,\qquad
                        \lim_m\frac{\log I_m}{\log L}=3 .           \tag{7}
$$
Take $m$ first and then $d\downarrow0$. The same strings test every band. This is an obstruction to a subcubic power bound even on this one local channel. No independence between underlying Wilson sites or time slices is inferred. Only the private coins are independent conditional on the two slices, and TH37 pays for prediction from earlier signs. Independent whole experiments multiply $I_m$ by the number of repetitions. Averaging repeated coins on the same field leaves the variance of the conditional mean. The spectral measure is that of the conditional mean. Two fresh signs on the same slice pair to its squared norm, while one raw sign squared equals one and can include a contact term. A normalized nonnegative smooth tensor supported at both radii between $.6d$ and $.9d$ can attain pairing $\gtrsim d^4$ by (4) and uniform positivity near zero, since $\nu$ of that interval is comparable to $d^4$. For a bounded approximant of norm at most two this scale costs $O(d^{-8})$ independent whole draws for fixed relative accuracy by the variance bound, without a uniform cutoff threshold.

[Diagnostic](single39.py) and [log](SINGLE39.txt) test the localization constant, second-chaos normalization, band scaling and late denominators. No sampling of Wilson fields. Sources and prior comparisons are in SR39, NS39, [MA39](matching39.md) and TH37. The remaining question for this calibration is how much of the obstruction is visible in the single specific PA37 observable itself. The choice of an alternative physical tuning, the identification of a complete interacting continuum algebra and the full invariant space remain open.
