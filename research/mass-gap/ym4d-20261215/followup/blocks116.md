# TC116. A single projected display through many time layers

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working extension of [AC116](affine116.md) and [SE116](external116.md) on the same normalized isotropic Wilson SU(2) circle. No empirical or framework input or independent review. The bound below removes the need to observe all time coordinates of the intervening strips, even at the smaller precision. The physical upper on the remaining coordinates is open.

## 1. Preserve one temporal average per block

Keep the two complete target rows, lag $u$, parameters $m,S=s/m,V=s^3,b=\log m$ and cap $2\le n\le S^3$ of AC116. Use $u=d$ or $T/2$ and
$$
 H=K(b+\sqrt{\beta b}+\beta b^2/u^2),\qquad
 L=\max(1,\lfloor\sqrt{\beta/H}\rfloor),\qquad N=\lceil J b\rceil.
$$
For any fixed error exponent $B>0$, choose $J$ large then $K$ sufficiently large as below. Each strip now has $w=2NL+3\le u/4$ spatial layers for sufficiently large $m$. Keep the two end layers and the middle layer as singleton blocks. On either side of the middle layer put $N$ consecutive blocks of length $L$ between that layer and the corresponding end layer. Read the intervening temporal columns exactly as in AC116. Fix their realized values and transport every spatial link along the columns into the frame of the middle layer, writing $U_{t,e}$ for the resulting quaternion. This is a fixed vertex gauge change given the columns and it fixes all target and middle vertices. Temporal links within the strips become identity. Outer interactions are transformed as well.

For each block $I$ and spatial link position $e$ observe only
$$
                     Q_{I,e}=|I|^{-1/2}\sum_{t\in I} U_{t,e} .       \tag{1}
$$
Use observations $\lambda_i(h) Q_i+B^i_{\lambda_i(h)}$ with independent four-dimensional Brownian noises. Take precision $h$ on the two singleton middle layers, $H(h-l)_+/(H-l)$ elsewhere, $0\le l\le c_0$ of SE116. The number of displayed quaternions is $6V(2N+3)$ in place of $6Vw$. Each displayed coordinate is an orthogonal projection in the time index. Its norm can reach $\sqrt L$. Omitting this factor from a sampling cost or from the link precision would be an error.

Let $L_h$ be the row log likelihood given the columns and **all** displays through $h$. Use the actual conditional means $x_i,y_i,z_i$ of SE116 for the contrasts of $Q_i$, always including this common record. With $W_n^u$ the raw deficit, put
$$
 \mathcal I_n^u(l)=\int_l^H\sum_i \lambda_i'(h)
 E e^{-L_h/n}\left(x_i\cdot y_i-\frac{1-1/n}{2}|z_i|^2\right)dh .
$$
For each fixed $\eta>0$, let $D=C_\eta V l^4\beta^{-3+\eta}$. The full Wilson bounds are
$$
 \boxed{\qquad
  - (2D)^{1-1/n} n^{1/n}
      \ \le\ W_n^u-\mathcal I_n^u(l)
      \ \le\ 2D+O_B(m^{-B}).
 \qquad}                                                        \tag{2}
$$
In particular $l=0$ needs no patch comparison in this step. The high endpoint still uses the single-plaquette tail of LR114i on the ordinary circle. At $\beta/b\to\infty$, $L\to\infty$. No orthogonal temporal differences inside any block are separately observed. A large width does not multiply the low-end error.

**Disintegration and signs.** At the initial parameter the exact temporal list is independent of the target pair and both middle layers by the rooted-forest argument of AC116. Up to $l$ only middle links have nonzero speed almost everywhere. Inactive coordinates need not be independent of the temporal data. Thus $I((A,C');Y_l)\le D$ by SE116 (3), with the temporal list included in $Y_l$. For the middle interval the likelihood of each observed block at precision $\lambda$ contains the factor
$$
                    \exp(Y\cdot Q-\lambda |Q|^2/2).
$$
The quadratic factor is no longer constant. Differentiating the exponential before taking a conditional log gives the same innovation differential as SE116 §2, since its quadratic variation cancels this drift for each fixed $Q$. All signals are bounded at fixed cutoff. Hence the integral is exactly $W_n(l)-W_n(H)$, using conditional deficits averaged over displays. SE116 (2) and marginal Hölder still give $W_n(0)-W_n(l)\le 2D$.

For the other direction let $p$ be the initial joint density, $q$ the product, and $f_{ac},f_a,f_c,f$ the display densities at $l$ given both targets, either target or neither. Put $t=1/n$. Under $f_{ac}$ the increment of $L$ is $\Delta=\log(f_{ac}f/(f_a f_c))$. Thus
$$
 n(1-E_{f_{ac}} e^{-t\Delta})\le
 B_{ac}:=\min\{n,\,D_{\rm KL}(f_{ac}\Vert f_a)+D_{\rm KL}(f_{ac}\Vert f_c)\}
$$
by Jensen and dropping $-D_{\rm KL}(f_{ac}\Vert f)$. The integral of $B_{ac}$ under $p$ is at most $2D$ by the entropy chain. Hölder against the **original** density $p^{1-t}q^t$ gives the lower error in (2), since $W_n(H)\ge0$. This argument keeps possible increases in the deficit, such as the parity example of SE116 §5.

## 2. The discarded temporal differences

At $h=H$, write $D_{I,e}$ for the observed vector divided by $H\sqrt{|I|}$. It equals the true block average plus a Gaussian of covariance $(H|I|)^{-1}I_4$. Let $n_{I,e}$ be its unit direction. As in AC116, with joint failure probability $O_B(m^{-2B-90})$ all Gaussian errors have length $\le C_B\sqrt{b/(H|I|)}$, and all internal face chord lengths are $\le C_B\sqrt{b/\beta}$. The latter includes **temporal** plaquettes. In our frames their chord lengths are $|U_{t,e}-U_{t+1,e}|$. For $|I|>1$ every link in a block is therefore within $C_B L\sqrt{b/\beta}\le C_B\sqrt{b/H}$ of its true block average. The same comparison is exact on a singleton. Consequently on this event
$$
  ||D_{I,e}|-1|\le\delta,\qquad
  \angle(U_{t,e},n_{I,e})\le\delta,\quad
      \delta=K_0\sqrt{b/H}\le1/10
$$
for $K_0$ sufficiently large, then $K$ sufficiently large. Reject bad lengths and use caps around these same directions on **every** link. At fixed display the domains are products of balls as in AC116. All times within a block use the same tangent coordinates at each spatial edge.

Use the affine change AC116 (3) on spatial faces. On temporal faces apply it to the chord $U_{t,e}-U_{t+1,e}$ itself with affine term given by its Taylor polynomial in the two ball coordinates at zero. Its squared length gives exactly the Wilson cost after multiplying by $\beta/2$. The derivative estimates for the remainder are unchanged. Retain half of the positive square of the derivative of the affine term in that proof (decrease $\kappa$, enlarge $C_*$ and apply Young with a smaller coefficient). Thus for a variation $v$, represented by ambient tangent vectors, the internal action Hessian pays at least
$$
 \frac{\beta}{2}\sum_{t,e}|v_{t,e}-v_{t+1,e}|^2
 -C\beta(\sqrt{b/\beta}+\delta^2)\sum_{t,e}|v_{t,e}|^2 .            \tag{3}
$$
End layers are fixed and have variation zero. As in AC116 the additional thinning weight is at most one and equals one on the joint good event. Only averaged rejection is used.

The negative log display density, up to a constant, is
$H\sum_{I,e}|Q_{I,e}-\sqrt{|I|}D_{I,e}|^2/2$. Its Hessian on the ball product is bounded below by
$$
 H\sum_{I,e}|I|\,|\overline v_{I,e}|^2-C H\delta\sum_{t,e}|v_{t,e}|^2,
$$
where the bar averages in the block. Indeed projection of the first differential onto the fixed tangent space gives precisely the mean term. The residual in each summand is bounded by $C\delta\sqrt{|I|}$ throughout the caps, while the second differential costs $C\sum_{t\in I}|v_{t,e}|^2/\sqrt{|I|}$. For $|I|>1$ use
$$
 \sum_{t\in I}|v_t-\overline v_I|^2
     \le |I|^2 \sum_{t,t+1\in I}|v_{t+1}-v_t|^2,\qquad H L^2\le\beta ,
$$
by telescoping and Cauchy. For singletons there is no fluctuation term. The Haar correction is bounded per link. Combining with (3) and increasing $K$ proves a Hessian lower $c H I$ for the accepted density's negative log, uniformly in the capped end data. In particular the positive temporal square was needed even though no temporal difference was displayed.

Use the weighted Neumann argument of AC116 §3 with $\gamma=c_1\min(1,\sqrt{H/\beta})$. The extra Hessian blocks between distinct links from the display have norm $\le C H/|I|$ and occur only at the same edge position in the same block. The added symmetrization error has row sum at most
$$
       C H \max_{|j|\le L}[\cosh(\gamma j)-1]\le C' H c_1^2 .
$$
This is absorbed along with the one-step error for small enough $c_1$. The end layers are singletons, so there is no additional mixed derivative at either boundary. The log cross ratio is at most $C\beta^2 V H^{-1}e^{-\gamma(w-4)}$ in absolute value. Since $L\min(1,\sqrt{H/\beta})\ge1/2$, choosing $J$ first sufficiently large gives $O_B(m^{-B})$. The conditional acceptance comparison of AC116 and $n\le m^{33}$ finish the high endpoint and (2).

## 3. Cost and falsification

For a whole draw, $\sum_i|Q_i|^2\le6Vw$ by Cauchy. Thus the two independent batches in AC116 §4 cost the same ideal count and retain the same second moment estimate with $M=6Vw$. For the conditional Haar rejection bound replace $2\sum|Y_e|$ in that exponent by $2\sum_i\sqrt{|I_i|}|Y_i|+\frac12\sum_i\lambda_i |I_i|$. Independent full replicas multiply the affinity moments, but computing two means on a shared posterior requires fresh randomizations at exactly the same displayed values. A free copy of a recorded label supplies no such draw.

For $l$ giving $D=o(1)$ at the midpoint, (2) now makes a strict bound on the projected integral necessary as well as sufficient for the strict raw margin. At the early lag choose $D=O(S^\rho)$ with $\rho<3$. The factor $n^{1/n}$ is bounded, so any strict subcubic upper passes both ways with the larger of the two exponents. For $l=0$ the error is arbitrarily polynomially small. The massless nonzero oscillator product has early deficit $\gtrsim (S/\log S)^3$ by SE116 §5, hence cannot satisfy the two endpoint estimates together with such a middle upper. For an independent hidden direction orthogonal to all the block means, take even $L$ and add opposite values in consecutive times of the long blocks, zero on the singleton layers, in an auxiliary coordinate outside Wilson. The averages lose it exactly. A fair static sign passed to both targets in this way leaves the residual half-period deficit $2-\sqrt2$ even at infinite precision. It violates the temporal square or the confining comparison above. The projection without the dynamics has no guarantee on that direction.

**Next.** In (2) bound the signed conditional response of the normalized block sums at the original law. Test cancellation with the negative square before taking absolute values. In particular do not assign to a block the cost of $L$ independent posterior draws or the variance of one of its entries. A surviving signal missed by this display with a non-negligible terminal deficit would contradict the stated Wilson argument. The high-end proof uses positivity of the temporal Hessian in the conditional chart, without a claim of that curvature throughout the middle interval.

[Finite algebra](blocks116.py) on Python 3 enumerates ternary vectors through length eight. It checks the block projection, the kinetic inequality, a rational bound for acceptance and the independent-copy distinction. Output was `TC116 projection, kinetic, acceptance and replica controls pass`. It does not test continuum scaling.
