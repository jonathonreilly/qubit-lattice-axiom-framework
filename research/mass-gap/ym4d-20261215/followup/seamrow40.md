# SP40+. A third integration on a single row

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, mvcheck40. Conditional addendum to [SP40](seamphase40.md), using [OS40 §1, (5)](oneside40.md) for the centered discrepancy. Same Wilson law, normalization, paths, periods, exterior, order of limits and earlier inputs as in SP40. No independence or formal verification.

In SP40 (1) replace $60/53$ by $9/8$. In its first-crossing upper bound (2) replace $120/53$ by $9/4$. In particular both ratios of [SF40 §5](suffix40.md) still tend to one after arbitrary diverging physical waits in the new high-coupling range. The corresponding question at the first crossing remains open.

It suffices to treat $m^{9/8+\epsilon}\le\lambda=\sqrt\beta\le m^{8/7}$. Replace SP40 (3)'s scales by
$$
 \begin{aligned}
 R&\asymp\lambda^{7/10},\qquad u\asymp\sqrt\lambda,\qquad
 d\asymp m^{3/8},\qquad L\asymp m^{5/8},\\
 g(s)&=\sqrt s+s^2 m^{-27/20},\qquad
 b=m^{13/20}/\lambda,\qquad B=m^{7/8}/\lambda,\qquad H=m^3/\lambda^2 .
 \end{aligned}
$$
Here $g,b$ are from [MV40](margin40.md) for near-second norms and $B$ from [SR40](surface40.md) for order $O(\log m)$. Denote the latter scaled perimeter bound at side $r$ by $G(r)=\sqrt r+r^2/\lambda$. Take $w=\lambda^{7/10}$ in OS40 §1 and its small prefactor for $R$. Summing its local shell bounds **including the real errors** outside the core and retaining its original annulus gives, in SP40 §3,
$$
              \|V^x_\alpha\|_2\lesssim e_s=\lambda^{-2/5}+\ell_s^{-1}.
                                                                  \tag{1}
$$
Use a dyadic boundary between whole shells. The centered avoidance of the support within $\kappa\ell_s$ is unchanged. Here $\lambda/R^2\asymp\lambda^{-2/5}$ and the local $\lambda^{-1/2}$ error is smaller. No comparison between different periods is used.

## Check the bulk powers

In SP40 (6) the local transport error now uses $G(t_{xy})/\lambda$. Still $\sum_y K_R(y-x)G(t_{xy})\lesssim R$ since $G(t)\lesssim t$ through $CR$ and the seam count bounds the weighted sum of $t$. Beyond the suffix cutoff $m^{1/2}$ sum $r^{-2}G(r)$ over dyadic shells, giving $\lesssim m^{-3/4}+\lambda^{-1}$. The other estimates through SP40 §2 are unchanged. In particular $H m^{-3/4}=o(1)$.

In SP40 §3 keep $\ell_s\asymp A\min(L,\max(d,s))$. Every such core is below $\lambda^{2/3}$ even after fixed enlargements. Thus the estimates on the inner words at $z$ still use $\sqrt{t_{xz}}$. Scaled prefix gradients cost at most $\sqrt m/\lambda$ times their original word bounds. For the outer seam use $g(s)/s\lesssim s^{-1/2}+m^{-7/20}$ and $g(s)/\sqrt s\lesssim m^{3/20}$. The following costs correspond to the indicated estimates of SP40, **before** multiplying by $H$.

| Estimate | Bound up to logs |
|---|---|
| (7) and near contraction | $(d+\sqrt L+L m^{-7/20})/\lambda +m^{-2}(d^2+\sqrt d\, L)$ |
| (8) | $m^{-2}u(d^{5/4}+L^{3/4}m^{3/20})$ |
| (9) | $\lambda^{-2/5}(L^{-1/2}+m^{-7/20})$ |
| (10) | $d^{-2}+ L\lambda^{-7/5}$ |
| (11) | $m^{-2}\sqrt\lambda(1+L\lambda^{-2/5})(1+L^2/\lambda)$ |

The last two sums use $d\lesssim\lambda^{2/5}$ and $u_s\asymp c_0\min(\ell_s,\sqrt\lambda)$. At $\lambda=m^{9/8}$ the exponents after multiplication by $H$ are respectively $0,-11/160,-1/80,0,-31/80$ for these rows. They decrease strictly as the power of $\lambda$ increases. The real cube average in SP40 §5 is unchanged.

## The box and the row

Use the same PC39 (3) calculation as SP40 §4 on a full box and on one coordinate row. For the full-box square replace $B mR^2/\lambda^2$ of SP40 (12) by $b mR^2/\lambda^2$ in the reversed product. Indeed the inner derivatives have a bounded path insertion times the original difference coefficient in second norm, hence scaled Hilbert–Schmidt norm $\lesssim b\sqrt m R/\lambda$. Pair with the full gradient by Cauchy. The one-link bracket costs $\lesssim b\sqrt m R^2/\lambda^2$ by the same norms. The derivative pair independent of the output edges still uses [H37 (10)](heat37.md). Keep $B$ in the frozen-face error and in the transported curl. Thus the bound on the square is
$$
 \lesssim m/\lambda^2+b m R^2/\lambda^2+B^2 R^2/\lambda+
                  B^2(1+R G(R)/\lambda)^2=o(1).
$$
For the row square retain the SP40 proof with curl $B(m^{-1/2}+G(R)/\lambda)$ before squaring. This gives $o(m^{-1})$ since $G(R)\lesssim\lambda^{2/5}$. The product corrections on both supports are unchanged, using $\sum_r r^{-2}G(r)\lesssim1$ on dyadic shells and the same trunk count.

In the full box split at $j\asymp m^{7/16}$. The SP40 estimates from (14) onward become
$$
 \lesssim (m^2 b/\lambda)(j^{-1}+\lambda^{-2/5}+j/\lambda)
         +m^2(1+bj)/\lambda^2+j^{5/4}/\sqrt\lambda=o(1).
$$
Here (1) applies with $j$ in place of $\ell_s$, and all local upper bounds on $t_{xz}$ in this third integration have $r\lesssim j$.

On the row, SP40 (13) alone would fail. Split at $h\asymp m^{1/4}$ and apply a third integration to $cU$ **on that row**. The $c(V+E)$ term costs $\lesssim (m B/\lambda)(h^{-1}+\lambda^{-2/5}+h/\lambda)$ in second norm by interpolation. For the near $U$ term use the centered singleton at $z$ with radius $u$, as in SF40 §4. The coefficient $c$ is bounded. The singleton residual times the inner word costs $\lesssim\sqrt{t_{xz}}/\lambda$ in second norm by interpolation against the logarithmic moments of the word. The directional derivative of the word after contraction against the same color, and all derivatives of the rotation factors including $c$, give the same bound after division by $\lambda$ by SF40's product calculation. Summing in $z$ costs $\lesssim h/\lambda$ per $x$. For the divergence, the absolute inner weights and scaled gradient bounds are majorized in spatial second norm by
$$
     \big\|m^{-2}1_{\rm row}*(K_{Ch}(\cdot)\sqrt{1+|\cdot|})\big\|_2
                         \lesssim m^{-1/2}h^{3/2}
$$
on the embedded box, by $t_{xz}\lesssim1+|z-x|$ and Young. Apply [DA33.2](divergence33.md) after convolution with $K_u$. Restoring the overall $1/\lambda$ gives
$$
              \lesssim m h/\lambda^2+m^{-1/2}h^{3/2}/\sqrt\lambda
                       =o(m^{-1/2}).
$$
This also holds for the preceding exterior cost. The row argument with the absolute constant, the characteristic equation and the spectral and continuity consequences now follow from SP40 §§4–5.

**Limits and check.** See the [exact powers](seamrow40.py) and [log](SEAMROW40.txt). The opposing $H d/\lambda$ and $H/d^2$ meet at the lower power. Improving the latter requires cancellation in the small-seam exterior score or a different split. The one-shell input is the local result in OS40 only. Source search and limitations as in SP40. No pressure assumption, empirical input or conclusion on a general continuum gap.
