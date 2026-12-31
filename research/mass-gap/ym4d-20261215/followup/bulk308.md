# BR308. One pressure lower bound at every temperature of a fine cutoff

31 December 2026 UTC. Same-family working corollary on [RA308 (2)–(4)](rect308.md) and the pressure observable of [FR62 (5)](force62.md). [Controls](bulk308.py). Keep the RA308 Wilson normalization, unselected volume-first law, positivity and bounded positive-buffer matching assumptions. Use ordinary even sides and periods throughout. Set
$$
 D_m(s,B)=\log\frac{Z(B,s,s,s)^2}{Z(2B,s,s,s)}
   =2G_s(B)-G_s(2B),\qquad
 h_m(B)=\limsup_{s\to\infty}s^{-3}D_m(s,B).
$$
The subscript labels one cutoff and tuning. Both integrals use the same coupling. Bulk and Perron terms cancel in the ratio. In particular $G_s(B)\le D_m(s,B)\le2G_s(B)$.

Use only the following compact input at large **fixed** physical sizes. For integer $K\ge2$ suppose
$$
 \liminf_{K\to\infty}\frac{\log^3 K}{K^3}
       \limsup_{m\to\infty} D_m(2mK,mK)=0 .                           \tag{1}
$$
Take even $K$. There is no given rate of convergence in $m$ and no restriction on a period to be used on infinite space.

If a bounded local matched generator with fixed positive buffer has nonzero limiting mass in $(0,E)$, then for some $c_E>0$ and all sufficiently large $m$,
$$
               m^3 h_m(B)\ge c_E e^{-BE/m}
               \quad\text{for every even }B\ge4.                     \tag{2}
$$
In particular its generator cannot see a positive energy strictly below
$$
 \limsup_{t\to\infty}
  \frac{-\log\big(\liminf_{m\to\infty}m^3 h_m(2\lceil mt/2\rceil)\big)}{t}.
                                                                         \tag{3}
$$
Use $-\log0=+\infty$. One may instead take the limsup of $-(m/B_m)\log(m^3h_m(B_m))$ along any even $B_m/m\to\infty$. These are ordinary matched limits on the same sequence throughout. A common dense matched span extends the exclusion above the whole kernel by continuity of spectral projections.

## Proof

Fix the rescaled generator $F$ of RA308 and $f=F-\tau_{m e_0}F$. The positive limiting mass on a closed subinterval of $(0,E)$ gives
$\|1_{[0,E]}(H_m)[f]\|\ge a>0$
eventually. Indeed use a continuous cutoff supported strictly inside $(0,E)$ against the buffered measures, then remove the contraction from the fixed buffer and use the nonvanishing multiplier there. This uses only fixed-delay convergence.

Choose a pitch coefficient $L$ independent of $K,m$ **after** $a$ and the word are fixed. For each large even $K$ take $D=\lceil L\log K\rceil$, $b=mK$, $n=\lfloor K/(2D)\rfloor$ and the RA308 base of $n^3$ signs of pitch $mD$, which fits inside the $b$-cube. We need $\eta_{m,K}$, the largest squared prediction mean there, sufficiently small in the iterated order.

Here are the constants behind this use of [TT62 §§3–4](tensor62.md), as in [TL125 §4](lifts125.md). Choose $b_0>0$ with $4e^{-b_0}<a^2/32$, then a constant $H_0>W$ larger than the physical duration $W$ of the word and with the two differenced returns at $H_0$ below $e^{-2b_0}/4$. This is possible by the elementary difference bound in RA308. Stop the halving of TT62 at $r_J\in[H_0,2H_0)$. The initial polynomial log cost is $O(1+n^2)$ because the earlier signs on the same first-coordinate plane number at most $n^2$. For each fixed large $K$ this cost divided by $mD$ vanishes as $m\to\infty$. Thus the TT62 interpolation and propagation errors vanish on the final verticals, with (7) there giving an exponential error in $mH_0$. Their remaining height is at least $cD$ with absolute $c>0$. At zero the horizontal contribution in log modulus is at most
$$
 C(1+n^2+b_0)\exp[-c' D/(W+2H_0)] .
$$
This tends to zero with $K$ for sufficiently large fixed $L$. Thus $\limsup_K\limsup_m\eta_{m,K}\le a^2/32$. The same proof works for the unreversed and reversed words with their common duration. No dependence on the number of copies subsequently made on the large side enters this step.

Choose one sufficiently large **fixed** $K$ in (1). Since $n\asymp_L K/\log K$ and $A(2b)\le15D_m(2b,b)$ by PE55, the first term on the right of RA308 (4) is at most $a/2$ for all sufficiently large $m$. Keep this $K,D,n$ fixed. At any such $m$ and any even $B\ge4$, use RA308 with $u=B/2$ and let $s\to\infty$ first. Its finite proof only needs $2u\le s/2$, $2u+w\le s$ and array fit, all eventual at the given $m,B$. As $k=\lfloor s/(64b)\rfloor$, $N=(nk)^3$, it gives
$$
 (a/2)^4\le58(64K/n)^3 e^{BE/m}m^3 h_m(B).
$$
This proves (2) with one constant for all these periods. In particular taking the inner lower limit at fixed $t$ and then sending $t\to\infty$ proves (3). Clipping extends the spectral conclusion to uniformly integrable raw squares.

## What the order changes

[FR62 (5)–(6)](force62.md) addresses a rate at each fixed coupling. In (3) the continuum limit can precede the long-time rate. For positive scalar controls take $m^3 h_m(B)=e^{-gB/m}+m^{-1}(1+B/m)^{-3}$ with $g>0$. Each fixed-cutoff exponential rate vanishes while (3) gives $g$. A massless term $(1+B/m)^{-3}$ with coefficient one instead gives zero. The factor $m^3$ in (2) cannot simply be omitted when testing a continuum thermal density. The finite-size hypothesis is separate. Abstract spectra with $\lceil e^{m^4}\rceil$ levels of lattice energy $1/s^2$ at side $s$ can cost zero per spatial site in the thermodynamic limit at fixed $m$ yet violate (1) at every fixed $K$. These controls impose no Wilson law.

**Decision.** Test the same doubled-period ratio on fixed physical boxes and in the thermodynamic limit. A verified exponential upper on the latter at fixed physical temperatures followed by low temperature could suffice even if no such exponential rate holds at any individual cutoff. Neither upper, the nontrivial interacting total match, vacuum simplicity nor uniform loss on vanishing cutoff states is proved. The search record of RA308 and FR62 applies. A targeted search of main and open PRs for Wilson Gibbs physical bulk pressure and continuum temperature returned no matches.
