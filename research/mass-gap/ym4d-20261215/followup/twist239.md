# PB239b. A single pair of end rows defeats every short nonnegative profile

28 December 2026 UTC. In [PB239](bridge239.md)'s true conditional law put $N=n+1$, $N\ge512$, $\beta\ge4$. For arbitrary positive weights $v_1,\ldots,v_{N-1}$ put
$$
 S_v=\sum v_i,\qquad Q_v=\sum v_i^2,\qquad
 P_v=\tfrac12\sum_{i=0}^{N-1}(v_{i+1}-v_i)^2,\quad v_0=v_N=0.
$$
Denote the infimum of the weighted bridge gap over all pins by $\gamma(v)$. Repeating (3) there with $Q_v-R_1=P_v$, where $R_1$ is the lag-one overlap, gives
$$
 4\beta\sinh^2(E/2)\ge \frac{S_v\gamma(v)-(2\beta-1/25)P_v}{Q_v}. \tag{1}
$$
For **every** spatial side as in PB239, at $512\le N\le\beta$,
$$
              \frac{S_v\gamma(v)}{P_v}\le 512^2 N .              \tag{2}
$$
In fact one and the same pin pair suffices for all profiles. Thus $N=o(\beta)$ cannot work through this test. Zero interior weights give zero Rayleigh infimum on the entire space and cannot repair it by the same argument. This concerns the uniform pinned test, not the physical gap.

## 1. A twisted temporal-gauge path

At a single vertex apply the site gauge $-I$ and denote its action on a row by $G$. It negates exactly the six incident quaternions. In the auxiliary temporal-gauge law of length $N$ integrate rows $0,\ldots,N-1$ with $x_N=Gx_0$. Write $\nu$ for this probability, $Z_-$ for its partition and $Z_+$ for the untwisted one. The spatial action is unchanged by any such site gauge. Then
$$
               Z_-/Z_+\ge e^{-3\pi^2\beta/N}.                   \tag{3}
$$
Indeed transform the untwisted sequence by the gauge $\exp(\pm i\pi j/N)$ at that vertex on row $j$, for a fixed imaginary unit quaternion $i$. Each sign gives a Haar-preserving change of variables to the twisted path. On every incident link the average over the signs of the new temporal pairing is its old value times $\cos(\pi/N)$, for either endpoint convention. Jensen therefore costs at most $6\beta N(1-\cos(\pi/N))$ in log partition.

Write $a_j$ for any one incident link. For $0\le i<j<N$, $\ell=j-i$ and $t\in\mathbb R^4$,
$$
 E_\nu e^{t\cdot(a_j-a_i)}
 \le \exp\left(3\pi^2\beta/N+|t|^2\ell/(2\beta)\right).           \tag{4}
$$
Translate the temporal arguments $x_k$ by row vectors $h_k$ supported on this link, starting at $\ell t/(2\beta)$ and changing by $-t/\beta$ at each bond from $i$ through $j-1$, constant on all other bonds. Thus $h_N=Gh_0$. Keep the Haar and spatial factors unchanged. Expand the square. The shifted integral equals
$Z_-E_\nu e^{t\cdot(a_j-a_i)-|t|^2\ell/(2\beta)}$.

This integral is bounded by $Z_+$. In ambient Lebesgue space take the normalized Gaussian translates $\phi_x(z)\propto e^{-\beta|z-x|^2}$, so their inner products equal $e^{-\beta|x-y|^2/2}$. The positive trace-class operators
$$
 H_h=\int |\phi_{x+h}\rangle\langle\phi_{x+h}|\,e^{-V(x)}dx
$$
are all unitary translates of $H_0$. The shifted integral is $\operatorname{Tr}(H_{h_0}\cdots H_{h_{N-1}}U_G)$, with $U_G\phi_x=\phi_{Gx}$. Schatten Hölder bounds it by $\|H_0\|_N^N=Z_+$. This proves (4) using (3). Integrating $t$ as a normal of covariance $\beta I_4/(2\ell)$ and taking logarithms by Jensen gives
$$
 E_\nu|a_j-a_i|^2\le 4\ell\left(3\pi^2/N+\log(4)/\beta\right).      \tag{5}
$$
The four-component Gaussian integral on the right costs exactly four before taking the logarithm.

## 2. One witness for every profile

Take the block $I=\{i:|i-N/2|\le N/512\}$ of $k\ge N/512$ internal rows and $F=\sum_{i\in I}a_i$. By (5), when $N\le\beta$, every pair of rows in this block has mean squared difference less than one. Thus $E_\nu|F|^2\ge k^2/2$. Conditional on $x_0=x$, the law is exactly PB239's bridge from $x$ to $Gx$. Reversal followed by $G$ preserves this law and negates $F$, so its conditional mean is zero **at every pin**. There exists $x$ retaining at least the stated second moment. Fix it before choosing $v$. The sum of the four coordinate energies of $F$ is $3\sum_{i\in I}v_i$, since each projection onto a tangent space has trace three. Hence at these pins the weighted Rayleigh infimum is at most $6S_v/k^2$. The same conclusion with twice the constant holds in an open neighborhood of the pair by continuity of the variance, with no uniform lower on the probability of that neighborhood.

For $w_i=i(N-i)$ use summation by parts and Cauchy to obtain $S_v^2\le P_v P_w=P_v N(N^2-1)/6$. This proves (2). In particular for the parabolic weights, the sharper bound from the central maximum is $\gamma(w)\le(3/2)N^2/k\le768N$. For even $N$ of any size the single middle row itself always gives $\gamma(w)\le 3N^2/4$, by the same symmetry. Even a positive linear combination of the right sides in (1) at short lengths, normalized by the total weight of the inequalities, cannot pass. It is crucial that (2) uses all functions on the auxiliary pinned law. $F$ need not descend to an invariant physical row.

For $d$ independent twists the log cost of (3) is at most $3d\pi^2\beta/N$. Independent fresh twisted paths give a bounded test $|F|^2/k^2\in[0,1]$, so $8\log(1/\eta)$ independent exact paths rounded up suffice to see an average above $1/4$ except with probability $\eta$ by Hoeffding. This does not select the good cap by a finite certificate or estimate an infimum. Conditioning all replicas on one common cap can retain dependence through their conditional second moments.

## 3. Sources and decision

Jürg Fröhlich, Barry Simon and Thomas Spencer, [Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking](https://math.caltech.edu/SimonPapers/65.pdf), §2, Theorem 2.1, (2.1), (2.4) and Lemma 2.4 use periodic nearest-neighbor vector pairings and positive definite kernels after shifting the argument. Our twisted single-row proof uses the actual spatial Wilson density and pays the normalization in (3). Compared [KB190](critic190.md), [CL190](collar190.md) and [TP212c](tensor212c.md). Searches on main and open PRs for Wilson temporal gauge antiperiodic, Gaussian domination twist, parabolic bridge and pinned chain returned no matching claim.

**Decision.** Retire optimization of the temporal weights alone at $N=o(\beta)$. Test the long scale (2) of PB239, which satisfies $N/\beta\to\infty$ on logarithmic tuning. If bad pins persist, retain the actual joint distribution and the derivative cost of dependence on the pins in (3) there. No lower on that law, unique unselected vacuum, nontrivial matching or physical edge follows. [Exact finite checks](twist239.py) test the boundary signs, count and profile inequalities. Same-lineage working argument only.
