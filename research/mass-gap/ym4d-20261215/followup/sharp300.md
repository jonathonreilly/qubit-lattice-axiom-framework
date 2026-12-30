# SH300. Sharpening the harmonic exchange on the same two Wilson paths

30 December 2026 UTC. [Finite checks](sharp300.py) with [the switch helpers](switch300.py). Working argument on [HS300 §§1–4, (8)](switch300.md) and [PR176i (1)](perimeter176i.md) at order eight. No independent verification or empirical premise.

Take the same ordinary four-dimensional Wilson SU(2) transfer and all spatial sizes in HS300. With $V=s^3$, on its full centered complement,
$$
              \boxed{\quad 1-\rho_1\ge \exp(-CV\beta^{-1/5}).\quad}       \tag{1}
$$
All constants are uniform in the stated sides at sufficiently large $\beta$. The exponent still grows linearly in volume at fixed cutoff.

## 1. The terminal rectangle and the fourth moments

Fix $k=\lfloor\beta^{1/5}\rfloor$, $r=\lceil\sqrt k\rceil$. Keep HS300's real centered unit $f$ in $P\ge1-\beta^{-6}$, two independent temporal-gauge paths, initial frames carried unchanged along the paths, and weight $w=|f(X_0)-f(Y_0)|^2/2$. Put
$$
 [Z]_p=\left(V^{-1}E_w\sum |Z|^p\right)^{1/p},\qquad
       \ell=(1+\log\beta)^5,\quad b=(1+\log\beta)^6 .
$$
The sum is over sites, positive links or faces as appropriate. Constants absorb bounded multiplicities. We will use
$$
 [1-x_j]_2\le C\sqrt{(1+j)/\beta},\qquad
 [1-x_j]_4\le C(\ell+\sqrt j)/\sqrt\beta,\qquad
 [x_{j+1}-x_j]_4\le C/\sqrt\beta .                                  \tag{2}
$$
The estimates hold for $y$ as well. A spatial plaquette chord has fourth norm $\le C/\sqrt\beta$ in either path. For a straight run $W$ of $r$ positive spatial edges,
$$
                \|W(x_k)-W(x_0)\|_{L^4(w)}
                        \le C\sqrt{k/\beta}.                         \tag{3}
$$

Use $w\le f(X_0)^2+f(Y_0)^2$. For a mark bounded by 16 on the first path through $j\le k$, replacing $f(X_0)^2$ by $f(X_0) f(X_j)$ costs at most $16\sqrt{2j\beta^{-6}}=O(\beta^{-2})$ by HS300 §2. The second path's weight gives the ordinary expectation. The chord in (3) is unchanged by any time-constant vertex frame, since both open products have the same two endpoint rotations.

To bound the signed matrix element for (3), insert the fourth power of this chord in the open $k$-step kernel, divide by the true Perron power and project at both ends to vertex invariants. Call this symmetric kernel $Q$. In $\operatorname{Tr}Q^{2n}$ adjacent segments have independent gauge integrations. Restoring the time links closes each chord by its temporal rails, giving exactly the ordinary torus with these rectangle marks and Perron divisor. Split the marks into even and odd intervals by Cauchy. Within either group the thickened rectangles in PR176i are vertex-disjoint including at wrap, with both unused axes spatial. All extents obey the period margins as $n$ grows at fixed parameters. Thus
$$
 \operatorname{Tr} Q^{2n}\le \operatorname{Tr}R^{2nk}
                                  (C\sqrt{k/\beta})^{8n},
 \qquad R=T_0\Pi/\lambda .
$$
Take $2n$-th roots and then $n\to\infty$ to bound $\|Q\|$. This proves (3). For a fourth power of a spatial face chord at time $j$ or a one-edge chord over the bond starting at $j$, replace $f(X_0)^2$ by $f(X_j)^2$ at cost $\le32\sqrt{2j\beta^{-6}}$. Now use stationarity and [SG296 (3)](shift296.md) with an elementary square or HS300 (2) at duration one. This proves the face and single-bond estimates also with the unit vacuum.

For the initial fourth moment use the frames of [SG296 §§2–3](shift296.md). The bad local normalizations have probability $O(\beta^{-2}(1+\log\beta)^{16})$ per endpoint before weakening in its §2. Thus by its (4) a locally normalized edge error has fourth moment $O(\beta^{-2}(1+\log\beta)^{16})$. The same bound holds for the fourth moment of the conditional standard deviation $\sigma$ of the unnormalized Gaussian edge error $D'$ by bounded overlap and the bump slopes. Given the field, regress $D'$ on the Gaussian denominator vector $A$ at the first endpoint. The component variance of $A$ lies between one and an absolute constant. The regression matrix has norm $O(\sigma)$ by Cauchy, and the independent residual has component deviations $O(\sigma)$. Bound the normalized error by $\min(2,2|D'|/|A|)$. In dimension four, splitting the radial integral at $|A|=\sigma$ gives fourth moment at most $C\sigma^4(1+\log^+(1/\sigma))$, taken as zero at zero. Split again at $\sigma=\beta^{-1}$ when averaging over fields. This argument applies with the vacuum and with $f$. Together with HS300 (2)–(4) it gives (2).

## 2. The signed terminal pairing

Use HS300's $a_j=\operatorname{Im}(x_j-y_j)$ and $h_j=H_j a_0$. Then
$$
              \boxed{\ \beta|E_w\langle h_{k-1},a_k\rangle|
                              \le C V/k.\ }                           \tag{4}
$$
The expectation is taken before the absolute value.

Let $S$ denote the scalar spatial convolution given by composing the length-$r$ forward and backward uniform averages in each of the three axes. Then $[S a_k]_2\le C/\sqrt\beta$. Indeed, for component $i$, apply the forward average in direction $i$ first. The imaginary part of the straight product differs from the sum of the imaginary coordinates by at most $(\sum|1-x_e|)^2$, by telescoping once and bounding each earlier partial product chord by the sum of its link chords. The initial product chord costs $Cr/\sqrt\beta$ in averaged second norm by the triangle inequality. Its change costs $C\sqrt{k/\beta}$ by (3). Therefore
$$
 [S a_k]_2\le C\left(\frac{1+\sqrt k/r}{\sqrt\beta}
                        +\frac{r(\ell^2+k)}{\beta}\right)\le C/\sqrt\beta .
$$
Additional averages contract these norms even if the frame choice breaks translation invariance. Since $\|H_{k-1}\|_{2\to2}\le1/k$, this part has the claimed cost.

Write $\nabla$ for the vertex difference (tail minus head). At spatial frequency $p$ let $z^2=\sum_i|1-e^{ip_i}|^2$ and write $P_L$ for the gradient projection, zero at zero. Then $D=d^*d=z^2(I-P_L)$ by HS300 §3. Since $0\le1-\widehat S\le C\min(1,r^2 z^2)$ by averaging $1-\cos$ of the shift phase, on the transverse part
$$
 \|H_{k-1}(I-S)(I-P_L)\|_{2\to2}\le Cr^2/k^3 .
$$
Indeed $\omega\asymp z$ and $\sinh\omega/\sinh(k\omega)\le Ck^{-1}e^{-ckz}$ there. Use $[a_k]_2\le C\sqrt{k/\beta}$. For the longitudinal term write $P_L(I-S)a_0=\nabla\phi$ with zero-mean $\phi$. Then $[\phi]_2\le Cr[a_0]_2$ by dividing the bound on $1-\widehat S$ by $z$. Pairing $\nabla\phi$ with $a_0$ costs at most $CV/\beta$ before multiplying by $\beta/k$.

For the change from $a_0$ to $a_k$, write $U=x_j$, $W=x_{j+1}$. Condition on both histories through $j$ and the initial frame choices. Weight $w$ only uses the starts. The conditional density in $W$ is a vertex-invariant weight times $\exp(\beta\sum_e U_e\cdot W_e)$. Change variables at the vertices of $W$ by $\exp(t\phi_v)$, differentiating only the smooth crossing. With conditional expectation $E_j$,
$$
      0=E_j\sum_{e=vu}(U_e-W_e)\cdot(\phi_v W_e-W_e\phi_u).
$$
Here $W_e$ is orthogonal to its tangent. Replacing the copies of $W_e$ inside the tangent by one costs at most $\sum (|\phi_v|+|\phi_u|)|U_e-W_e||1-W_e|$. Hölder with orders $2,4,4$ bounds the expected error by $CVr(\ell+\sqrt k)/\beta^{3/2}$. Sum over both chains and $k$ steps, then multiply by the longitudinal factor $\beta/k$. This costs $CVr(\ell+\sqrt k)/\sqrt\beta=O(V/k)$, proving (4). The high longitudinal frequencies require the conditional gauge identity even though they have the same scalar harmonic multiplier as the zero frequency.

## 3. Expand only what changed

Keep both actual spatial half weights and all temporal crossings as in HS300 §4. The spatial endpoints cancel. For one of the other faces let $F$ denote its original quaternion chord vector $U_p-1$, and $L$ the linearized oriented sum of imaginary links. On a temporal face one can instead use the difference of its two spatial links for $F$, with the corresponding difference of imaginary parts for $L$. Compare the original $y$ path to the new $x'$ path and the original $x$ path to the new $y'$ path. Write $c$ for the corresponding signed curl of $h_j$ or signed time difference $h_{j+1}-h_j$. Let $A$ sum the original link chords to one on the face and $B$ sum the absolute values of the shifts there. For temporal faces between zero and one include both paths' initial link chords in $A$. Put $E_0=0$ away from this first crossing, and there take $E_0$ to be the sum of both initial squared chords on its link.

The new chord $F'$ satisfies, globally,
$$
 |F-L|\le C A^2,\qquad F'=F+c+E',\qquad
 |E'|\le C\{B(A+B)+E_0\}.                                           \tag{5}
$$
Indeed each translated link changes by its imaginary shift up to error $C|h|(|1-U|+|h|)$ by the exponential remainder. Conjugation for an inverted link reverses the linear shift. Telescope the product, replacing the factors on either side of each change by one at cost bounded by the sum of their chords. At row zero the actual new link on the first path is $x_0$ and $x_0-y_0-h_0=\operatorname{Re}(x_0-y_0)$ is bounded by half the sum of the initial squared chords. The other sign has the same bound. The first inequality follows by the same telescoping before any change.

The absolute error in the **difference** of the squared chords, relative to $2L\cdot c+|c|^2$, is therefore at most
$$
              C\{A^2|c|+(|F|+|c|)|E'|+|E'|^2\}.                     \tag{6}
$$
There is no pure cubic cost in $A$. To sum, group the spatial faces at row $j$ and the time faces starting there, using $0\le j<k$ and omitting spatial faces at zero. Put $u_j=\ell+\sqrt{j+1}$. By (2) and HS300 (5),
$$
 [F]_4\le C/\sqrt\beta,\qquad [A]_4\le C u_j/\sqrt\beta,\qquad
 [B]_2\le C/\sqrt\beta,\qquad [B]_4\le C b/\sqrt\beta,\qquad
 [c]_2\le C/((j+1)\sqrt\beta).
$$
For the second norm of $B$ use $0\le H_j\le I$. For $c$, on eigenvalue $z^2$ of $D$ one has
$$
 z H_j+|H_{j+1}-H_j|\le C/(j+1).
$$
Indeed if $k\omega\le1$ use $z\lesssim1/k$ and the difference of the two hyperbolic sines bounded by $C\omega$ before division. Otherwise both terms are bounded by $C\omega e^{-j\omega}$ on this bounded spectral interval, by the exponential formulas. This treats $z=0$ by continuity.

By (5), $[E']_2\le C b(u_j+b)/\beta$. When pairing with $F$ keep **one shift in second norm**, so that
$$
 V^{-1}E_w\sum |F||E'|
     \le C\beta^{-3/2}\{u_j+b+1_{\{j=0\}}\ell^2\}.
$$
This uses Hölder of orders $4,2,4$ on $F B(A+B)$, and orders $2,2$ on $F E_0$. Hence for the total action change $J$ from HS300,
$$
\begin{split}
 \frac{E_w|J-\beta\langle h_{k-1},a_k\rangle|}{V}
 &\le C\sum_{j<k}
 \left\{\frac{u_j^2+b(u_j+b)}{(j+1)\sqrt\beta}
 +\frac{u_j+b+1_{\{j=0\}}\ell^2}{\sqrt\beta}
 +\frac{b^2(u_j+b)^2}{\beta}\right\}\\
 &\le C k^{3/2}/\sqrt\beta\le C/k .                                 \tag{7}
\end{split}
$$
The second line uses $k=\lfloor\beta^{1/5}\rfloor$, so all fixed logarithmic powers multiplying the lower powers of $k$ are absorbed. Equations (4) and (7) give $E_wJ\le CV/k$ without discarding any rare starts. Applying HS300 (8) and $1-r_0^k\le k(1-r_0)$ for each spectral ratio $r_0$ yields (1), absorbing $2k$ by the lower size assumption and treating the rest of the spectrum as in HS300 §2.

## 4. Source tests and scope

[Piotr Miłoś and Ron Peled, pp. 4–5, (1.8)–(1.11)](https://arxiv.org/pdf/1404.5895#page=4) treat the preliminary smooth two-dimensional scalar example by two opposite height displacements. The geometric mean cancels the first variation under a bounded second derivative, then Cauchy and the fixed origin transfer density estimates to shifted events. For the paired Wilson shift, omitting one path leaves the linear pairing. Even keeping both, applying a second-derivative upper to each shift separately would charge the full spatial derivative of the shifts. HS300 (6) needs the mixed term and both endpoint prescriptions. The hard-constraint algorithm of that paper is a different argument.

[Arianna Giunti, Chenlin Gu and Jean-Christophe Mourrat, arXiv PDF pp. 14–15, Proposition 3.8, (3.23)–(3.27)](https://arxiv.org/pdf/2011.06366#page=15) use a conditional Poisson equation and telescope locally averaged gradients in a Poisson particle system. The comparison in §2 here uses just one scale. The price of dividing by the discrete gradient is $r$ after removing the averaged part. Without this removal the price would grow like $s$ at its first frequency. Neither particle-law regularity nor a scalar continuous symmetry is assumed of Wilson. Main and open PR searches for Wilson replica rotation, Wilson Mermin Wagner transfer and Yang Mills nodal domain transfer found no matching argument. The comparisons above import no theorem.

For every centered unit after any prior wait and renormalization, (1) gives squared loss at least
$$
             1-(1-e^{-CV\beta^{-1/5}})^{2M}
$$
over $M$ more steps. On logarithmic running at $M/m\to A>0$, $s\ge2M$, this still tends to zero as a guarantee. For the sign controls in HS300 an extra level with loss $e^{-V\beta^{-1/6}}$ violates (1) eventually but fits HS300 (1). A level with loss $e^{-V/\sqrt\beta}$ still fits here and defeats physical contraction at every prior wait. The gapped signs and nonzero free massless Bose control both remain compatible. The next question is whether the exchange can be localized to the part carrying the signal without paying every spectator. The signed mean for a full exchange on a product already excludes such an inference from the present estimates. No nontrivial total interacting match, simple limiting vacuum or positive physical edge is proved.
