# GP206b. An extensive negative contribution from grouped signs on Wilson walls

26 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261226-206b. Same-family working argument. The common-sign construction was also identified by the lead. Use the exact pure isotropic four-dimensional SU(2) Wilson action of [SW205b](walls205b.md), including all temporal integrations, both spatial halves, probability Haar and actual Perron normalization. Here the display uses **joint readings** on a bounded number of spatial links, followed by binary sign readings. A point comparison and a finite version with period-dependent precision are given separately. No empirical inputs.

## 1. Result

Use $s=mL$, $V=s^3$, $B\sim C_*m\log L$ even, $b=\lceil m\log(2m)\rceil$ and $\beta\asymp\log m$, with $L$ unbounded at each sufficiently large fixed $m$. Choose an integer $d$ so that $\liminf d\beta/(2\log m)>1$. Partition each spatial axis into intervals of lengths in $[b,2b]$. The triples of their first-layer coordinates give at least $V/(8b^3)$ spatial vertices, pairwise at periodic graph distance at least $b$. Form $n$ disjoint groups of $d$ of these vertices, discarding fewer than $d$. For large $L$, $n\ge V/(16db^3)$.

Display **every** wall link as in SW205b, but on the six spatial edges incident to each of the $d$ vertices of one group at a given time keep only their $6d$-tuple modulo simultaneous multiplication by $-1$. This leaves one binary sign per group and time. The joint reading includes the relative signs within the tuple. Let $Y_{\rm pair}$ denote the integral of the square root of the $2B$ density evaluated at this repeated display. Full resolution gives $Y_{\rm full}=Z_B$. For point displays put $\mathcal L=2\log(Y_{\rm full}/Y_{\rm pair})$. There are constants independent of $V,B$ such that
$$
  -\mathcal L/V\ \ge\ \frac{c}{db^3}
       \exp[-C_d B(\beta^{6/(VB)}e^{-d\beta/2}+e^{-6d\beta})].       \tag{1}
$$
In particular the sum of absolute values of the log increments when resolving the signs cannot have any fixed positive physical exponential rate per volume. This is true for every logarithmic running with the stated choice of $d$. The **signed** telescoping test survives this example. The large loss has the favorable sign. One must not discard such losses if the remaining terms are large.

## 2. Point identity and the seam

At each time all faces touching a selected spatial star are on the walls by [SS206b §1](sign206b.md). No face touches two selected stars, since their vertices have distance at least $b\ge8$. A spatial face has two incident star edges or none. Thus the undisplayed interior integrals and all spatial faces are independent of the remaining signs. A temporal face containing a star edge uses the same edge at two consecutive times. For any measurable representatives of the paired coordinates define
$$
 J_{at}=\beta\sum_{p\in D(a,t)}\operatorname{Tr}\widetilde U_p/2,
 \qquad \tau_a=\prod_{t=0}^{B-1}\tanh J_{at}.
$$
Here $D(a,t)$ consists of the $6d$ such temporal faces going from $t$ to $t+1$ in group $a$, using ordinary periodic closure at $B$. The tilde indicates the fixed representatives. Haar measure disintegrates into the quotient measure and independent fair signs. Each $J_{at}$ multiplies $\sigma_{at}\sigma_{a,t+1}$ in the log weight. Changing representatives leaves $\tau_a$ invariant. On a true short-circle sample, one may therefore use its own signs to compute the magnitude and product.

Averaging the exponentials over the signs in one period gives
$$
       \prod_t\cosh J_{at}\,(1+\tau_a)
$$
per group. Expand each exponential as a cosh times $1+\sigma_{at}\sigma_{a,t+1}\tanh J_{at}$. Only the empty and full selections use every sign evenly. On the doubled circle the two lifts have independent *prior* signs and repeated couplings, including the two crossings of the seam. The analogous factor is $\prod_t\cosh^2 J_{at}\,(1+\tau_a^2)$. All other factors square because the continuous wall values are fixed and the interiors factor blockwise. Thus for a common positive measure $dM$ including all coshes once,
$$
       Z_B=\int\prod_a(1+\tau_a)\,dM,\qquad
       Y_{\rm pair}=\int\prod_a\sqrt{1+\tau_a^2}\,dM.               \tag{2}
$$
There is no positivity assumption on the couplings and no neglect of antiperiodic sign histories.

For a given group multiply by $-1$ the $d$ temporal links starting at its selected vertices at one fixed time. Each such link lies precisely in the six temporal faces of that vertex, all in $D(a,t)$. No such face uses two flipped links. The map preserves the wall Haar measure, every other face, the coshes, and the interior integrals. It negates $\tau_a$ and leaves all other products unchanged. Use representatives depending just on each spatial tuple, or use representative invariance. The involutions for different groups commute. Averaging the first formula of (2) under them gives $Z_B=\int dM$, also after inserting any function of the squares into both integrals. In particular, if $E_B$ denotes the **ordinary Wilson expectation** on the short circle,
$$
 \frac{Y_{\rm pair}}{Z_B}=E_B\prod_a\sqrt{1+\tau_a^2},\qquad
       -\mathcal L\ge\sum_a E_B\log(1+\tau_a^2)
             \ge\tfrac12\sum_a E_B\tau_a^2.                      \tag{3}
$$
Only Jensen was used for the first inequality. No independence under the Wilson measure between stars, groups or times is required.

## 3. Simultaneous plaquette bound

For a set $P$ of distinct faces of **one orientation** on the ordinary torus, $W=VB$, $\beta\ge2$ and $H_p=\beta(1-\operatorname{Tr}U_p/2)$, the single-face proof in [CP110 §2](period110.md) gives
$$
    E_B e^{\sum_{p\in P} H_p/2}
       \le [Z_B(\beta/2)/Z_B(\beta)]^{|P|/W}
       \le (C\beta^{6/W})^{|P|}.                                  \tag{4}
$$
For the simultaneous version, along an in-plane axis of length $l$ write the changed partition as the cyclic trace of the $l$ transfers with their respective patterns on the crossed faces. All are positive semidefinite by the tensor expansion of each crossing exponential and the gauge projection, with the unchanged spatial halves. Schatten Hölder bounds the trace by the geometric mean of the partitions repeating each individual pattern throughout that axis. Do this first along both in-plane axes. Along either remaining axis write the slice perturbations as positive bounded multipliers $M_j$ and apply the same estimate to $T^{1/2}M_j T^{1/2}$ for the unperturbed transfer in this axis. Cyclicity gives the claimed replicated partitions. At the end a uniformly chosen original face determines whether every face of this orientation was weakened. Its probability is $|P|/W$. Weakening all other orientations too only increases the integral. This proves the first inequality. For the second use exactly the spanning-tree lower at $\beta$ and the $3W-3$ triangular integrations at $\beta/2$ of [CP110 (2)](period110.md), also detailed in [AS206b §3](abs206b.md). This argument requires no reflection of a single nonuniform background into itself.

At each step for group $a$, if the actual $J_{at}<3d\beta$ then $\sum_{p\in D(a,t)}H_p>3d\beta$. One of the three orientations has deficit greater than $d\beta$ among its $2d$ faces. By (4) and the union bound the bad probability is at most
$$
       3(C\beta^{6/W})^{2d}e^{-d\beta/2}
         \le C_d\beta^{6/W}e^{-d\beta/2}=:\epsilon_d ,
$$
where the last comparison uses $\beta^{6/W}\le2$ on all sufficiently large sizes at any fixed cutoff. Require $J_{at}\ge3d\beta$ on the one step by an indicator before integrating its temporal links. This refers to the actual field. Its restricted transfer $T_g$ is symmetric by step reversal, since the real traces of the indicated temporal plaquettes are unchanged. As in [AS206b §3](abs206b.md), evenness of $B$ and Schatten Hölder give
$$
 \Pr_B(J_{at}\ge3d\beta\text{ for all }t)
   =\frac{\operatorname{Tr}T_g^B}{Z_B}
   \ge\left(\frac{\operatorname{Tr}(T^{B-1}T_g)}{Z_B}\right)^B
   \ge(1-\epsilon_d)^B .
$$
On this event $\tau_a^2\ge\tanh(3d\beta)^{2B}$. Thus (3) gives (1). It suffices to test one group at a time in this last calculation.

## 4. Finite precision and scope

A finite version computes $Y$ by summing square roots of repeated cell masses, with the coarser stage identifying two opposite product cells per group and time. The two lifts need not have the same remaining sign. For cell chord diameter at most $h_B$, both the paired and full log sums differ from their point values by at most $C\beta VB h_B$. Indeed any two wall configurations in the same cells change the log weight by at most this amount at fixed interior, by telescoping the four factors per face. In a paired cell align both configurations by the common signs of their respective tuples, which permutes the summands of the sign average. The same oscillation bound therefore holds for the quotient density, including between arbitrary values in the two copies of a cell and its point diagonal. Each quotient cell has the measure of the two product cells together. Integrate the density over both copies, take its square root and sum. The measure of each cell then occurs once as in the point integral. This proves the error bound for both stages.

For $h_B\le e^{-A B/m}$ with any fixed $A>0$ the normalized error is negligible relative to (1) at all sufficiently large fixed cutoffs as $L\to\infty$. Resolve the $nB$ signs in any order, one bit at a time. Their total doubled log is the difference of these two log sums times two. This version permits finer alphabets as the period increases and joint tuple observations. The elementary oscillation argument does not handle a fixed positive cell width in that order of limits. It does not refute the signed pressure upper, the one-row test of [LP206b](paths206b.md), or a scheme restricted to raw individual cells only. The [finite diagnostic](point206b.py) checks the sign and twist normalization, dependence across groups and asymmetric layer patterns.
