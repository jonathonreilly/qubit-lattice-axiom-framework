# FO148i. A finite pressure comparison at the issued coupling

22 December 2026 UTC. OpenAI Codex. Working argument. No independent check. Use [LY148i](layer148i.md)'s Wilson normalization throughout. Section 2 is a finite inequality for the original transfer. Section 3 takes the unverified selection, locality and normalized comparison hypotheses of [PN144 §§1–3](wp144a.md), [GL143i](gaussian143i.md), [MS143i §1](signal143i.md) and [BI146i §2](bits146i.md). Section 4 specifies an additional input for one range of sizes. No margin above the one-loop slope is imposed.

## 1. Two alternatives

For every $\epsilon>0$ one can choose **one** issued November run and constants $\alpha,c,\delta>0$ with $\alpha<\epsilon$. Take its sufficiently late prescribed periods $L=L_p$, mesh $1/m=1/m_N$, $s=mL$, and actual $\beta=\beta(N,p)$ throughout each comparison. Let $\mathcal Z_s$ be the raw partition integral of the $s^4$ cube, $\lambda_S$ the ordinary Perron value on the spatial cube of side $S$ and $p_\infty$ the bulk log partition per site. Write
$$
 Q_s=\log\mathcal Z_s-s^4p_\infty,\qquad
 q_{s,S}=\log\mathcal Z_s-s^4 S^{-3}\log\lambda_S .
$$
All limits defining pressures here are taken at fixed bare coefficient. There is a dichotomy on each issued pair.

1. Either $Q_s>\delta L^4$, in which case
$$
                  G_{s/2}(s)>\delta L^4/15,                        \tag{1}
$$
2. or on **every** spatial cube of integer side $S\ge s$, for **all** $B\ge2$,
$$
 \begin{aligned}
 \operatorname{rank} P_0\mathbf1_{[\alpha/m,\epsilon/m]}(E_S)
          &\ge c(S/m)^3,\qquad E_S=-\log R_S,\\
 G^0_B(S)&\ge c(S/m)^3 e^{-\epsilon B/m},\\
 a_\beta(B)&\ge c m^{-3} e^{-\epsilon B/m}.
 \end{aligned}                                                       \tag{2}
$$
In this second case the single bounded magnetic reading has squared spectral weight at least $c$ in that band on each stationary cylinder and on **every** translation-invariant Wilson Gibbs law with the axial reflection and transfer hypotheses of MS143i §2. The reading may depend on the issued pair. It is the same local formula at every larger side and in these infinite-volume laws.

For the first two lines of (2) and the cylinder reading at a particular $S$ it suffices that $q_{s,S}\le\delta L^4$. Thus on the reference side only $G_s(s)$ is needed. This price can be far greater than the desired log heat upper. No hypothesis $G_s(s)\to0$ is used. The last line of (2) gives both crossed bounds of LY148i (2) on every side $S>B\ge4$, possibly **smaller** than the reference side, and its force bound (8) where applicable. These assertions concern the same coupling throughout. They do not require an issued history on the changed geometry.

## 2. Repeat an entire stationary layer, then shorten the spatial sides

Use $s$ even, $h=s/2$ and an arbitrary integer $S\ge s$. Put $M=\lfloor S/s\rfloor$, $g=S-Ms$. We give the comparison for $b=1,2$ independent copies. It applies to either a one-copy short-lag product or a two-copy product at the same time. All products below are ordinary real observables of the fine links.

In an open spatial $h$-cell take a list of $n$ marks strictly inside. They are supported in a time slab of integral width $w$, time even about its midpoint and bounded. Sum them on that slab to give $H$. Choose an even $d\ge2$ with $dw\le h$ and fit $d$ consecutive copies in the first time half-cell, translating the start if necessary. Use reflections in the four midplanes to make sixteen images of this entire pattern within an $s^4$ cube. Reflection inverts reversed links. Denote the resulting sum by $Y$. In the larger spatial cube place $M$ full cells of width $s$ on each axis, leaving $g$ empty steps on each. Let $H_*$ be the sum on one time slab, over all $M^3$ cells with their eight spatial images each. For any real $z$,
$$
 \boxed{\displaystyle
  2d\,\log\mathbb E_{\rm stat,S}^{\otimes b}e^{zH_*}
       \le M^3\left(\log\mathbb E_{s^4}^{\otimes b} e^{zY}
                         + b (S/(Ms))^3 q_{s,S}\right).}           \tag{3}
$$
In particular the surplus is charged per **four-dimensional** cell when averaged over the observed sites and repetitions. The coefficient $(S/(Ms))^3$ is less than eight. No divisibility of the larger side is required.

To prove it take the normalized $b$-copy transfer with top vector $\Omega$. Let $W$ carry $e^{zH_*}$ through one slab, with its ordinary Perron divisor to width $w$. Symmetry makes $W$ self-adjoint. The half-period operator $K$ has $W^d$ between two unmarked paddings with widths summing to $h-dw$. Bounded kernels at this cutoff justify the traces. Then
$$
 (\mathbb E_{\rm stat,S}^{\otimes b}e^{zH_*})^{2d}
       \le|\langle\Omega,K\Omega\rangle|^2
       \le\operatorname{Tr}KK^* .
$$
Use Jensen on the even power and the Perron equations, then Hilbert–Schmidt Cauchy. The last trace is the raw marked integral of sizes $s,S,S,S$ divided by $\lambda_S^{bs}$. This folds time even when the two paddings differ.

Shorten one still-long spatial coordinate at a time. In that orientation the raw marked integral is
$$
 \operatorname{Tr}[(V V^*)^M T^g]
      \le (\operatorname{Tr}V V^*)^M\,\|T\|^g,                     \tag{4}
$$
where $V$ carries the first half-cell including all marks in that half, $T$ is the **unmarked** raw $b$-copy transfer in this direction. Tangential links are the cut variables, with half plaquette weights on each side. Strict support leaves cut and leftover steps unmarked. The neighboring half is the reflected kernel. The positive trace-class operator $VV^*$ need not commute with $T$. Use $0\le T^g\le\|T\|^g I$ and sum its partner's eigenvalue powers. The shortened trace preserves all patterns in other directions. If $A$ is the transverse volume at this step, $\log\|T\|\le b A s^{-4}\log\mathcal Z_s$. Indeed raw log partition per site decreases separately in every length by the power-list norm inequality, and each transverse length is at least $s$. Take the long root in the active direction.

After the three steps the large raw log integral is therefore at most
$$
 M^3 \log\mathbb E_{s^4}^{\otimes b}e^{zY}
        + b\,s S^3 s^{-4}\log\mathcal Z_s.
$$
The leftover volumes telescope since each step replaces $S$ by $Ms+g$. Subtract $bs\log\lambda_S$ to obtain (3). Monotonicity and the ordinary tiling limit give $0\le q_{s,S}\le Q_s$. For $s$ divisible by four, [PE55 (1)](period55.md) gives
$$
 Q_s=G_s(s)+s(\log\lambda_s-s^3p_\infty)
       \le G_s(s)+14G_{s/2}(s)\le15G_{s/2}(s),                    \tag{5}
$$
proving (1). The temporal scalar and the scalar for the leftover spatial steps are both necessary in this derivation.

## 3. Application at the physical spacing

Use the first-stage data of PN144. Take $c_0>4(J_0+7)+4$ integral. As in BI146i (2), $f$ subtracts the one-face Gaussian mean from the fine conditional mean of $\exp(-\bar\beta|\operatorname{Im} U_{12}|^2)$ at the matched output. Use a grid of step $m$ in the first spatial half-cell with margin $(c_0+2)m$. Thus $n\asymp L^3$. Use the following choices of marks in (3).

* With $b=1$ take $f_i(0) f_i(jm)$ on width $w=(j+2c_0)m$, at $j=k/2,k,2k$ for the large even $k$ of LY148i. These marks are time even about the midpoint. Put $\mu_j$ equal to the centered two-reading Gaussian product expectation in [PI147i (5)](pin147i.md) on this history.
* With $b=2$ take $f_i^{(1)}f_i^{(2)}$ on width $2c_0m$ and set $\mu_*=0$.

In each case place the first slab starting at a multiple of $m$, with at least one coarse step to spare at each end of the half-cell train. Use the largest even $d$ fitting with those margins. For all large $L$, $dn\asymp_k L^4$. Let $\mu$ denote the appropriate reference mean. For each fixed $|z|\le 1/16$,
$$
 \log\mathbb E_{s^4}^{\otimes b}
       \exp[z(Y-16dn\mu)]\le L^4(C_k z^2+o_z(1)).                  \tag{6}
$$
To see this first use Hölder on the sixteen images. All have the same law under the fine cube, so only the first pattern with coefficient $16z$ is needed. This avoids any assumption about a reflected plaquette anchor on the grid. The two disjoint time neighborhoods for a single product, or the two independent copies, give the conditional mean of the corresponding output product. Apply exponential Jensen given the fine links. No simultaneous independence over spatial centers or repetitions is needed. Use [GL143i §§3–5](gaussian143i.md) with the rectangular tiles in [PN144 §3](wp144a.md) and the deterministic mask calculation of [HV144 (5)](heat144.md). For one copy the fixed-offset product is a bounded Lipschitz stencil with uniformly bounded overlap at this fixed $k$. Its Gaussian mean on the mask differs in sum by $o(L^4)$ from $dn\mu_j$, since the covariance comparison sums absolute entry errors. For two copies the centered Gaussian expectation is zero and the paired-tile estimate applies. The errors go to zero as the requested lower threshold on the reference bar increases, uniformly at $L\ge\lceil\log^5\bar\beta\rceil^2$. The finite coefficients and the reference symbol may vary with the issued history.

Combining (3) and (6), dividing by $2d\cdot 8M^3 n$, yields
$$
 \frac{\log\mathbb E_{\rm stat,S}^{\otimes b}
      \exp[z(H_*-8M^3 n\mu)]}{8M^3 n}
             \le C'_k(z^2+q_{s,S}/L^4)+o_z(1).                    \tag{7}
$$
All single terms of the first test have identical expectations by spatial reflection and translation on the stationary cylinder. Jensen for both signs of $z$ bounds their absolute error from $\mu_j$ by $C'_k(|z|+\delta/|z|)+o_z(1)/|z|$. With two copies (7) already gives the needed centered product moment. All marks of the extended list are neutral by contractibility.

First choose $k$ and the noise amplitude $\tau$ for [LY148i §§2–3](layer148i.md), increasing its moment constant to the one in (7). Choose a fixed small $|z|$ for the single-copy tolerances and use $z=\tau^2$ in the two-copy test. Now choose $\delta$ small enough for both errors and finally request a large enough fixed reference bar by PN144 §1. All choices preceding the bar can depend on the first-stage data. This supplies exactly the finite tolerances in LY148i (3)–(5), so (6)–(7) **there** prove (2) by taking $S\to\infty$ for the last line. Taking a better bar after fixing the run is unnecessary.

For the infinite-law assertion apply [PV109 (3)](phase109.md) directly to the first pattern's centered sum with coefficient $z$. It gives
$$
 16dn z\,(\mathbb E_{\rm Gibbs} f(0) f(jm)-\mu_j)
                  \le Q_s+ L^4(C_k z^2+o_z(1)).
$$
Only stationarity and the conditional Gibbs rule are needed at this step. Both signs again give the three single-reading comparisons with a possible further fixed decrease in $\delta$. Place the mark at time $c_0m$ and apply the single-vector band argument of LY148i (6) in the reflected Hilbert space. Its positive lower endpoint excludes every invariant vector from the counted weight. The proof supplies no lower bound for the norm of the projection onto the reconstructed continuum field algebra.

## 4. A regime where the second alternative is forced

On the additional hypotheses of [UF137 (7)](tensor137.md), (2) holds unconditionally with respect to the pressure test whenever
$$
                       L\ge C_* m^{103/41}                          \tag{8}
$$
on the selected run, with sufficiently large fixed $C_*$. Indeed the history band bounds $\beta(N,p)\le2(\bar\beta+\kappa\log m)$ by [History 70, 209, 226–231][history], [Schedule 92, 108][scale] and [Family 38–45][family]. The side is divisible by four. Thus (5) gives
$$
 Q_s/L^4\le C\,[1+\log(1+\beta)+(mL)^{103/36}]/L^4 .
$$
The power term is $C m^{103/36}L^{-41/36}$. Take $C_*$ sufficiently large after selecting the run. All inputs for UF137's exponent, including its separate finite-spectator and short-period estimates, are retained. Without them elementary tiling gives $Q_s\le C\beta s^3$ by counting changed plaquettes, sufficient when $L\ge C'\beta m^3$.

In particular at each fixed sufficiently fine mesh take **any** cluster value $\beta_N^*$ of the issued couplings as $p\to\infty$. Then for every integer $B\ge2$,
$$
                  a_{\beta_N^*}(B)\ge c m^{-3}e^{-\epsilon B/m}.   \tag{9}
$$
No UF137 is needed for (9). Use the elementary estimate and continuity of $a_\beta(B)$ at fixed $B$. Each raw log partition changes by at most $12|\Delta\beta|$ per lattice site, by the six face costs, and the same holds for long roots per spatial site. Hence the difference in $a_\beta(B)$ is at most $24 B|\Delta\beta|$. Take this limit at **each** integer $B$ before letting $B$ grow. This upper bound on possible thermal decay rates uses a different order from the November reconstruction.

The remaining exceptional case in (1) is large **absolute** heat. There is no inference here from an affine-canceling ratio alone to (5). Neither (8) nor (9) interchanges the mesh and period limits. In particular the required mesh-first upper on a fixed nontrivial family with a run-dependent rate remains open.

[history]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/History.lean#L195-L231
[scale]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Lattice/Scale.lean#L92-L108
[family]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Source/Construction.lean#L24-L45

## 5. Controls

[fold148i.py](fold148i.py) uses the two-dimensional ferromagnetic two-spin-state model. It computes the stationary expectation along time, the marked partition integral across space and a direct sum over all $2^{16}$ configurations at side four. In two dimensions the exponent of $M$ and of $S/(Ms)$ in (3) is one. Both inequalities held in 80 cases with even and odd larger sides, including remainders. Removing the pressure term failed in 28 cases. This tests normalization and the direction of comparison. It supplies no evidence about the size of Wilson pressure.
