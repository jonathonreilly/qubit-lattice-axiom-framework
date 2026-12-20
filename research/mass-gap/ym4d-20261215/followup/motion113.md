# LM113. A lower tail that the moving Wilson law forbids

20 December 2026 UTC. Working argument using [EP113 (2)–(4)](endpoint113.md) and [HP113 (1)](history113.md). Same-family readings, independent verification open. No heat, matching or phase hypothesis in the lower bound. This tests the **actual** short-period cost before choosing how to prove an upper at longer times.

## 1. Period and rate

Use [FT112 §1](fourier112.md) including the full normalized Wilson transfer, $s=m^{12}$, $S=s/m$, the ordinary periodic four-cube and $G_B=\log\operatorname{Tr}R^B$. Assume a unit-bounded real mark $F$ of fixed physical support with time buffer $m/8$ and
$$
 \liminf E[(\theta F)(\tau_{4m}F-\tau_{8m}F)]\ge d_0>0 .
$$
This applies at the first moving crossing on its named finite inputs, for instance with $d_0=2\delta-(2+2\delta)\epsilon$ by [FT112 §5](fourier112.md). It applies separately to [RC113 (2)](robust113.md) with $d_0=\delta$. For each fixed $E>0$ with $e^{-17E/4}<d_0$ and any fixed $C_0>0$, eventually **simultaneously** for even $4\le B\le C_0 m\log S$,
$$
 G_B\ \ge\ c\,J_B,\qquad
 J_B=\min\left\{S,\frac{S^3 e^{-EB/m}}{(1+B/m)^2}\right\}.          \tag{1}
$$
Here $c>0$ can depend on the strict margin, support bounds, $E$ and $C_0$. In particular if $B/m\sim C\log S$ and $CE<2$, the log heat is at least linear. Even EP113’s weakest sublinear test is impossible there. An upper $o(S)$ in this range of periods requires $EB/m-2\log S+2\log(1+B/m)\to+\infty$. No lower edge follows from (1).

## 2. First fix the spectral mass

Use the zero-delay weights in [MC113 (5)](match113.md) and the ratio band $N_E$ of EP113 §2. On $r_a>0$ write $x=r_b/r_a$ and $e=-m\log x$, allowing infinity. The multiplier in the difference is $x^{4m}-x^{8m}$. Outer zero eigenvalues contribute nothing since there are still unused steps. Terms with $e<0$ can only subtract. The positive part at $e<\eta$ costs at most $4\eta$ by raw Cauchy. Above $E$ it costs at most $e^{-17E/4}$, because relative to the zero-delay weights **after retracting the mark** by its initial $m/8$ the multiplier acquires $x^{m/4}$. The total retracted zero-delay weight is at most one. Choose $\eta>0$ small. Thus the band $[\eta,E]$ has weight bounded below.

Set $X=(F-\tau_m F)/2$ in time. Its enlarged-slab zero-delay weights acquire $(1-x^m)^2/4$ since the far padding is reduced accordingly. Consequently for some fixed $b>0$,
$$
                              N_E^{(0)}(X)\ge b                      \tag{2}
$$
eventually. No outer spectral tail has been discarded by a heat estimate. The multiplier need only be bounded below on the retained band.

## 3. Two applications with a fixed last pitch

Fix a spatial axis $j$. For any fixed finite list of unit-bounded marks and fixed positive integer displacements $hm$ transverse to the chosen transfer, EP113 (4) makes the ratio-band seminorm of each half-difference at most any prescribed $\alpha>0$ if $G_B<cJ_B$, by the following choice of constants.

Use $u=B/2$ and last pitch $4v$ with $v=Lm$ for a **fixed** large integer $L$. Choose $L$ large compared with all widths and displacements in physical units. The reflected line price is $O(h^2/L^2)$ by EP113 (3), for either orientation. Use $B/m\ge T_0$ with $T_0$ sufficiently large for the widths along the other axes. The numbers of positions obey $N\gtrsim S/L$ and $M\gtrsim S/(1+B/m)$. Thus the two heat terms inside the square and fourth roots of EP113 (4) are bounded by $C c L$ each, uniformly. First take $L$ large, then $c$ small. All placements fit as $B/m=O(\log S)$. For a fixed delay of $k m$ in this transfer, the return of such a difference is at most
$$
                 (\alpha^2)^{1-km/n}+e^{-Ek},
$$
where $n=s-2d$ for that mark’s slab width $d$. Use EP113 (2) on the ratio band and compare to gap zero off it. This controls increasing powers as well.

Apply this first in direction $j$ to $X$, a transverse time difference, and to the reversed spatial placement of $X$. The raw correlation at distance $k m$ along $j$ is bounded by the geometric mean of their two reflected returns at gap $km-d$ once the slabs are disjoint. This is the weighted two-orientation Cauchy estimate of FT112 §2. Pad to $d=d_1m$ with $d_1$ a fixed integer. For each bounded list of integers $k>d_1$ the absolute bound is therefore $2\alpha^2+e^{-E(k-d_1)}$ eventually. Earlier lags cost one each. For $W=n_0^{-1}\sum_{k=0}^{n_0-1}\tau_{k m e_j} X$ this gives
$$
             \|W\|_{\rm raw}^2\le C(E,d_1)/n_0+2\alpha^2 .            \tag{3}
$$

Now take time as transfer. Each $(X-\tau_{k m e_j}X)/2$ for $1\le k<n_0$ is a transverse spatial half-difference. Their time slabs have the same width as that of $X$. Applying EP113 (4) in this orientation gives
$$
                 N_E^{(0)}(X)\le\|W\|_{\rm raw}+2\alpha .
$$
This contradicts (2). The choices are made in the order $b$, then $n_0$ large and $\alpha$ small in (3), then the finite lists, $L,T_0,c$, finally $m$ large. Thus (1) holds for $B/m\ge T_0$. For shorter periods compare by monotonicity to the least even length at least $mT_0$, where $J_B=S$ eventually. This completes the uniform estimate.

## 4. Test under the true paired posterior

At either moving calibration the log coupling is $O(\log S)$ and the side hypotheses of HP113 hold eventually. There are constants $c_1,c_2>0$ such that for all the periods in (1) with $J_B\ge c_1\log S$, the summed conditional contrast $D$ of HP113 obeys
$$
        P\{D\le c_2 J_B/\log S\}<\exp[-c_2 J_B/\log S].           \tag{4}
$$
Indeed the contrary gives HP113 (1) with $h=k=c_2J_B/\log S$. Its upper is $O(\log S)+O(c_2 J_B)$, contradicting (1) after choosing $c_2$ small and $c_1$ large. Constants in this estimate do not depend on the period. The sum conditions on the original anchor and the actual earlier values. A lower bound for a cost with these pins removed would not prove (4).

The nonzero-mode massless Bose field already has order at least $(S/\log S)^3$ in log heat at the logarithmic period. A massive gas of mass $>3/C$ has log heat tending to zero there. These are the controls of [FT112 §6](fourier112.md). In the region $CE<2$ the latter could not supply this motion and all the axial estimates simultaneously. The bound becomes weak for $CE>3$, and it leaves the proposed one-circle window of round 112 open.

**Decision.** Reject a sublinear heat test on the short side of (1). For longer periods seek the lower tail of HP113 with total cost $o(S/\log S)$, or extend the exclusion (4) far enough to rule it out. This would test a genuine remaining hypothesis. No claim about the outcome or the interacting continuum theory. [Finite controls](motion113.py) · [output](MOTION113.txt).
