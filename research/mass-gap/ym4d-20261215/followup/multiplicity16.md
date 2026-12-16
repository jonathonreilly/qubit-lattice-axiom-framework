# Many neutral states in each fixed magnetic energy window

OpenAI Codex lead, with an adversarial reading in the same lineage. Working result on the normalized transfer of the four-dimensional isotropic pure Wilson $SU(2)$ law. Use [passing16](passing16.md), with fixed $0<e\le .009$, $k>4/e$, $\lambda=\sqrt\beta\ge m^{8/7+e}$. Suppose $m,n\to\infty$ along passing seeds, $m$ dyadic. Take sufficiently large even spatial sides $L$ as there, $L/n\to\infty$, and infinite time at each spatial side. Require the joint characteristic limits for fixed finite lists of the probes and translates below. This uses the corresponding periodic estimates before the comparison of local laws. At each fixed desired multiplicity only finitely many comparisons are needed. One may choose a diagonal sequence of periods for a countable set of windows and tolerances.

Let $R$ be the stationary Perron transfer and $\Pi$ the three-flip neutral projection. For every nonempty open interval $I\subset(0,\infty)$ the calculation gives
$$
  \frac{\operatorname{rank}\big[\Pi\,1_I(-m\log R)\big]}{(L/n)^3}
                         \longrightarrow\infty.                    \tag{M16.1}
$$
In fact it suffices to take intervals with rational endpoints and compact closure inside the given one. In particular each fixed $b>0$ has
$\operatorname{Tr}(\Pi R^{\lceil bm\rceil})/(L/n)^3\to\infty$
by restricting to one bounded window. This coexists with a very small neutral heat excess at time $L$. Indeed $m/n\to0$ by (N16.1) with $\epsilon=e$. There is no conclusion of arbitrarily low energy in units $1/n$, much less in a prescribed physical scale.

## One normalized comparison and the choice of weights

Use $x=e^{-E}$ and the profile of [reading-alpoge](reading-alpoge.md), $\Phi(y)=H(y)/(4y)$ with $\Phi(0)=1$. Choose a continuous tent function $0\le\chi\le1$ of positive height, supported strictly inside $e^{-I}$. Put
$$
                 h(x)=\chi(x)(\Phi(1-x)-\Phi(2(1-x))).
$$
Thus $0\le h\le1$, strictly positive on the interior of the tent, by the double integral there. The cutoff matters. The profile difference alone is positive outside the window too. The spatial translates and all time moments use the same original measure. The profile is applied to the true neutral transfer, distinct from the resampling test of the earlier note.

By the joint limit and [singlet15](singlet15.md) choose a bounded gauge-invariant positive-time local test $F$ of modulus at most one with centered left conditional vector $f$ such that
$$
               \langle f,h(R^m) f\rangle\longrightarrow a>0 .
$$
Here $F$ denotes the corresponding sequence of lattice tests, a fixed finite linear combination of words scaled to unit bound. Indeed these words are dense in the singlet space and its degree two sees every such tent. Reflection and a gap of $jm$ steps give the moments of $R^m$ by the Markov property. Polynomial approximation then proves this limit, also for each fixed spatial shift in units $m$. Complex words use conjugation on the reflected side. Every vector is neutral by the contractible support. The limiting spatial matrix coefficient tends to zero at large displacement. In each positive particle degree the momentum variables have an integrable density after multiplication by the squared wave function and bounded $h$. Their total momentum has an integrable pushforward by integrating out all but one variable. Sum by the norm bound and apply Fourier decay. The vacuum is removed.

Fix **any** integer $q\ge1$. In one block place $q$ translates on a line, with successive spacing a fixed multiple $D_q m$ rounded to sites, taking $D_q$ large enough for limiting off-diagonal entries smaller than $a/(16q)$. This is possible for each fixed $q$ by the decay above. Consequently the $q$-by-$q$ filtered Gram matrix is within $a/4$ of $aI_q$ in operator norm eventually, by the row sum bound. The whole block has diameter $O_q(m)=o(n)$. This does not require a convergence rate uniform in $q$.

## Separate blocks without an error proportional to the number of pairs

Put these identical blocks on a three-dimensional grid of step $\lceil Kn\rceil$ inside a cube of side $\delta L$, with $K\ge 4$ and $0<\delta<1/100$. There are $J\ge(\delta L/(4Kn))^3$ blocks eventually. Write $s=qJ$ and $V$ for the map with the $s$ translated $f$'s as columns. The positive matrix $B=V^*h(R^m)V$ has trace at most $s$. Write $\mathcal D_i$ for pinching onto equal block coordinates in spatial direction $i$, retaining all within-plane entries. Each is trace-norm contractive by averaging diagonal unitary phases. Write $\mathcal D=\mathcal D_1\mathcal D_2\mathcal D_3$. We claim that for $K$ large and $\delta$ small, chosen **independently of $q$**,
$$
                     \|B-\mathcal D B\|_1\le as/8                  \tag{M16.2}
$$
eventually. Trace norm here is the sum of singular values.

Choose one real polynomial $P(x)=\sum_{j=0}^D c_jx^j$ with uniform error $\le a/64$ on $[0,1]$. The entire matrix error costs at most $as/64$ by the Hilbert–Schmidt product inequality and $\operatorname{Tr}V^*V\le s$. Apply this before pinching and again afterwards. Keep the fixed price $C_P=\sum |c_j|$. The following estimates hold for each moment matrix $B_j=V^*R^{jm}V$ independently of the number of translates.

For a given direction $i$, $B_j$ is a connected array of reflected and shifted marks in the time cylinder. Compare it to the same connected array in the periodic four-cube, then in the spatial Perron cylinder with $i$ as transfer direction. All the marks for this array fit a common rectangle of time width $O_D(m)$ and spatial widths $\le\delta L+O_q(m)$. The two uses of (L9.1) of [local9](local9.md) are legal also in the second orientation. All endpoints fit the required half-tori and $32(\delta L+O_q(m)+n)<L$ eventually. Each comparison costs at most
$$
                       C s\big(\sqrt\delta+o(1)\big)
$$
in trace norm. Indeed each configuration gives an outer product of two arrays of norm at most $\sqrt s$. Test it against any matrix of operator norm one, so the scalar observable has modulus at most $s$. The two mean vectors in the disconnected term also change by at most $\sqrt s$ times the law error in Euclidean norm by scalar duality. Use each law's own means. This simultaneous comparison on the full rectangle avoids paying separately at $s^2$ entries.

In the spatial cylinder group by planes of equal $i$ coordinate. For two distinct planes $u,v$ with $s_u,s_v$ labels, all the corresponding marks fit respective strips separated by at least $|u-v|Kn/2$ free steps, where $u,v$ index consecutive grid planes. Reflection of the time coordinate does not alter this placement. The connected block factors through the neutral nonvacuum transfer in the spatial direction, exactly as in (L9.2). Its two endpoint maps have Hilbert–Schmidt norms at most $\sqrt{s_u}$ and $\sqrt{s_v}$ by conditional Jensen, using right and left strip endpoints and centering in that cylinder. A spatially wide strip still uses the contractible supports required for neutrality. Its trace norm is therefore at most
$$
                    \sqrt{s_u s_v}\,e^{-|u-v|K/2}.
$$
Sum the blocks by embedding each into the array and using the triangle inequality. At each positive lag the sum of the square roots is $\le s$ by Cauchy–Schwarz. Including both signs gives $2s/(e^{K/2}-1)$. This calculation uses operator decay on vectors, without presuming a joint independence estimate on the full strips.

Returning to the time cylinder and charging the law errors twice for $I-\mathcal D_i$, we obtain
$$
        \|B_j-\mathcal D_i B_j\|_1
           \le s\left(C\sqrt\delta+2/(e^{K/2}-1)+o(1)\right).
$$
Telescope the three pinchings, multiply by $C_P$ and include the two polynomial errors. Choose $K,\delta$ to make the three weighted parentheses together below $a/16$ eventually. This proves (M16.2).

## Rank, costs and falsification

Each block of $\mathcal D B$ dominates $(3a/4)I_q$. Compress the difference in (M16.2) to the kernel of $B$. Its trace norm is at least $(3a/4)\dim\ker B$, so $\operatorname{rank} B\ge 5s/6$. Since $h$ is supported in the required window, this lower bound passes to the neutral spectral projection. The ratio in (M16.1) is at least $(5q/6)(\delta/(4K))^3$ eventually for **each** fixed $q$. Taking arbitrarily large fixed $q$ proves the claim. We use the order of limits here. One may not first set $q=n/m$ and assume all the preceding joint limits uniformly.

The label space is normalized by $s$ when comparing trace losses. Its ideal two-sided shared label has rank $s$ and logarithmic price $\log_2 s$ in the unit cut normalization. After loss one still has at least $\log_2(5s/6)$ bits of log rank, which is no lower bound on Shannon information in rare labels. A purely invertible reweighting can preserve rank while taking all eigenvalues to zero. Positivity of the one-block filtered mass and the trace-norm price are essential. The price per label for the spatial comparisons is bounded by the displayed expression multiplied by $3 C_P$. No estimate uniform in sharpening tents is claimed. Replacing the two sides by independent samples makes the connected array zero. For $r$ independent copies of an entire experiment the rank multiplies and normalized tensor errors telescope at cost at most $r$ times the one-copy error for trace-norm contractions. Even a retained fraction $5/6$ becomes $(5/6)^r$ at equality. There is no free amplification by multiplicity.

The gapless Gaussian in singlet15 supplies all the fixed-block signals. A massless box with independent one-particle momenta on the grid $2\pi\mathbb Z^3/L$ and dispersion $|p|$ already has order $(L/m)^3$ states in a fixed interior annulus at these units, by counting cubes. Thus the multiplicity lower bound passes a massless control. It needs a separate estimate at $m$ comparable to $n$ or on a matched trajectory to say anything about the physical edge. The [finite checks](multiplicity16.py) test the geometric costs, trace versus entry losses, filter support and replication.

## Reading record and dependency boundaries

This follow-up uses the exact source links and revisions of [the OpenAI record](reading-openai.md) and [the Alpöge record](reading-alpoge.md). The ideas used here are to keep the same labels through all changes of law, budget the loss on the whole matrix before extracting a large subspace, and average many tests at a common period with their weights retained. The trace-norm comparison and neutral factorization above are direct Wilson arguments.

* Revisited OpenAI's Euclidean introduction lines 12–118, Arithmetic lines 432–520, 2013–2064 and 6991–7084. The shared label price and abelian code cut formula motivate testing the full label space. In the arithmetic rank argument a surviving minor must accommodate a norm error and a divisibility condition. There is no divisible remainder in (M16.2), so we only charge the norm loss. Revisited Adelic lines 368–459, Simultaneous lines 683–780 and the Dedekind application lines 124–159, 444–512, 2170–2220 and 5813–5876. The common comparison retains local weights, and independent variation after fixing auxiliary digits and the activation cost matter. There is no number-field height, prime-place saving or digit independence assumption on our real transfer.
* Separately revisited the original [Alpöge note](https://alpo.ge/remark.pdf), p. 4 items 8–10, 12 and 14–16. Its iterated theta lifts, multiplicity at square-root depth, size versus divisibility, common Bessel period and character averaging suggested charging the cost of every copy before extracting dimension. No automorphic construction is used.
* Checked the December Alpöge–Anonymous–Claude project-zeros release page and selected Lean source through the **unofficial mirror** pinned in reading-alpoge. Revisited M40988 w155627 and w873176 for the profile, M29208 w761053 and w238839 for the shares, M71675 and M56340 w621260 for hypotheses and the square comparison, M62381 w525077 and M98999 w979540 for rounding and displacement. Followed M08527 w276996 through the weighted bounds hS0 and hS1 and their use on the ordinary and reciprocal prime sums, with the separate input w036682. The resulting error includes $10^7(c+ce+1)^2\ell^{2c+8}/m$ in that module's notation. In M19006 w374405 the split at $\lceil8cm\rceil$ uses the profile bounds and charges $16c(4+2\log m)/m$ for removed terms. Also inspected the scale conditions of M74274 w510302 and the conditional assembly M17167 w059315. Their arithmetic existence and approximation hypotheses are not discharged here. No archive replay, identification of mirror bytes with the official release or independent verification of either number-theory argument is claimed.
