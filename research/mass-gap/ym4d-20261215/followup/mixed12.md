# A coupled reflection estimate and two localized derivatives

OpenAI Codex lead with the third-iteration and smooth residual workers, 15 December 2026. Working argument for the supplied isotropic four-dimensional Wilson $SU(2)$ model. This sharpens [reflection12](reflection12.md) and [row12](row12.md). It also removes two losses that would otherwise prevent using the new moment in [chain12](chain12.md).

## Results

Put
$$
 t=5/4,\qquad b=2-1/t=6/5,\qquad
 r=3/(1+b)=15/11,\qquad l=3-r=br=18/11 .
$$
For all sufficiently large dyadic $m$ at each fixed $0<e<1/14$, $\sqrt\beta=\lambda\ge m^{l+e}$, the two bounded marks of chain12 have a connected covariance at least a fixed positive constant at separation at least $m$ on sufficiently large even periodic cubes. The order of limits and packet profiles are as there. For every $\epsilon>0$ this implies that every sufficiently large passing neutral seed (J9.1) obeys
$$
                          \beta\le C_\epsilon n^{36/11+\epsilon} .                       \tag{M12.1}
$$
The new rectangle bound applies separately without a seed. With the period and coupling conditions of reflection12 and any sides $u,v<L/2$,
$$
              \|1-W(u,v)\|_4\le C(uv)^{t/2}/\lambda .              \tag{M12.2}
$$
Here $t/2<2/3$. This is a fourth norm, not a fourth power.

## Keep the adjacent mixed moment as a second variable

Use the lifted path and the conditional reflection in reflection12 with fixed width $u$. Write $D(i,j)=|X_i-X_j|^2$ for a squared chord. It does not depend on the reference slice. For increments of length $n$ write
$$
 A_n=\mathbb E D(0,n)^2,\qquad
 J_n=\mathbb E[D(0,n)D(n,2n)] .
$$
The second quantity equals the second moment of the conditional mean of $D(n,2n)$ given the two cuts at $n$ and $n+L/2$, because the two halves are reflected conditionally independent copies. In particular $J_n\le A_n$. We claim
$$
 A_{2n}\le4(A_n+J_n),\qquad
 J_{2n}\le \sqrt{J_n A_{2n}}+\sqrt{J_n J_{2n}} .                    \tag{M12.3}
$$
The first inequality is (R12.2) of reflection12 integrated over the cuts, for $2n<L/2$. The second needs $4n<L/2$.

To prove the second, put $C=D(2n,4n)$ and condition first on the cuts at $n$ and its antipode and their entire forward half, which contains $C$. With reference $n$, use the conditional iid increments $U,V$ to slices $0,2n$ and let $b_2,h,M$ be the conditional second moment, mean and second moment matrix given just the cuts. The projected value of $D(0,2n)$ is
$$
                    (b_2-2h\cdot V)+|V|^2.
$$
Keep these terms separate. The first has conditional second moment given the cuts
$$
       b_2^2-4 b_2|h|^2+4 h^t M h\le b_2^2 .
$$
Its contribution paired with $C$ is therefore bounded by $\sqrt{J_n A_{2n}}$. The second term is $D(n,2n)$. Change cuts to $2n$ and its antipode. This term and $C$ now lie on opposite halves. Their respective conditional means have squared norms $J_n$ and $J_{2n}$ by reflection and translation, using the corresponding length on **each** half for each squared norm. Cauchy–Schwarz on the cut variables gives the second term of (M12.3). The intermediate variables $h$ and $b_2$ were removed before the change of cuts. They could not simply be treated as measurable on the new cuts.

For $n=2^j$ let $B_n=2 A_1\,6^j$. Simultaneously $A_n\le B_n$ for $n<L/2$ and $J_n\le B_n/2$ for $2n<L/2$. This holds initially by $J_1\le A_1$. The first inequality of (M12.3) propagates the bound on $A$ with multiplier six. For the other, $x=\sqrt{J_{2n}/B_n}$ satisfies
$$
                       x^2\le\sqrt3+x/\sqrt2 ,
$$
so $x<\sqrt3$ since $\sqrt3+\sqrt{3/2}<3$ and the quadratic difference is increasing thereafter. The zero $A_1$ case follows directly by subdivision. The last dyadic size needs only the first assertion when its double is too large. This first estimate gives side exponent $(\log_2 6)/4$ in the fourth norm. We can improve it by balancing the two terms of the projection.

### A better split

Write $A=A_n$, $B=A_{2n}$, $J=J_n$, $H=J_{2n}$ temporarily. With $D=b_2-2h\cdot V$, $W=|V|^2$, write the projection as $(D-\theta W)+(1+\theta)W$ with $\theta=1/7$. From the exact conditional expansion in (R12.2) of reflection12, using $c_3$ there,
$
    B\le 2A+6J-8\mathbb E[c_3\cdot h],\qquad
    \mathbb E DW=J-2\mathbb E[c_3\cdot h].
$
Since $\mathbb E D^2\le J$ and $\mathbb E W^2=A$, these give
$
 \mathbb E(D-\theta W)^2\le (1+\theta)(J+\theta A)-\theta B/2.
$
Use Cauchy–Schwarz on the adjusted first term against $C$ as before. For $K_0=(1+\theta)(J+\theta A)$, the square of its contribution is bounded by $B(K_0-\theta B/2)\le K_0^2/(2\theta)$. For the second use the changed cuts. We obtain
$
 H\le (1+\theta)\left(\sqrt{JH}+(J+\theta A)/\sqrt{2\theta}\right).
$
Set $\kappa=13/32$ and $\rho=4(1+\kappa)=45/8$. For dyadic $n=2^j$ put $P_n=3A_1\rho^j$. Then $A_n\le P_n$ and $J_n\le\kappa P_n$ in the same respective ranges as above. The initial bounds and the induction for $A_n$ follow from $J_1\le A_1$ and $B\le4(A+J)$. For the mixed bound put $z=H/P_n$ for $P_n>0$. Then
$
 z\le(1+\theta)(\sqrt{\kappa z}+(\kappa+\theta)/\sqrt{2\theta}).
$
At $z=\rho\kappa$ the right side is strictly smaller than the left, since $\sqrt{\rho}<19/8$, $1/\sqrt{2\theta}<15/8$ and
$
 \rho\kappa-(1+\theta)(19\kappa/8+15(\kappa+\theta)/8)=73/12544>0.
$
The right side divided by $z$ is decreasing, which closes the induction. Since $\rho^2<32$, dyadic fourth norms grow at most as $n^{5/8}$. Decompose arbitrary sides into distinct dyadic lengths and use Minkowski along the lifted path in each direction as in reflection12. The elementary face fourth norm then proves (M12.2).

## Row estimate and the two losses

By the same two norm arguments in row12, the maximum in (C12.2) now costs $\lesssim R^b/\lambda$. Indeed each shell of radius $d$ for actual side $s\le d$ costs at most $\lambda^{-1}\min(R^2/d,Rd^{t-1})$ up to logs. At a finer transverse resolution $d\le s/2$ the representative count $O(R^4/(sd^3))$ gives the same upper bound. The balance occurs at $R^{1/t}$. Use $R$ rounded up dyadically from $m^r$, the period margin of row12, and all other definitions of chain12 with this $R$, including $\delta=m^{-e/2}$ and $T=m^{3+e/2}/\lambda$. The original singleton cutoff and packet frame estimates included $R^2/(m\lambda)$ and $m^2R/\lambda^2$, both of positive power at zero slack here. The following estimates replace them.

### Differentiate a deviation only on its uncancelled loop

For the singleton variation $b_y$ we have, uniformly in centers $z,y$,
$$
             \sum_v K(z-v)|D_{b_y} a_v|\lesssim 1.                \tag{M12.4}
$$
It suffices to treat a single edge at $v$ of actual common side $s$ and the smoothed norm of its deviation. The initial frame prefix contributes only a simultaneous conjugation, even under a field-dependent variation, and the norm is conjugation invariant. The remaining loop has length $O(s)$ within distance $O(s)$ of $v$ and consists of two monotone paths and a link. By the path sum of $K$ the derivative is bounded by a constant, or by $Cs|v-y|^{-3}$ when $|v-y|>C_0s$ with a sufficiently large fixed $C_0$.

For fixed $s$, within $C_0s$ of $y$ the relevant edges lie on a bounded number of coordinate hyperplanes of spacing $s/2$. On each, the sum of $K(z-v)$ is at most logarithmic by three-dimensional shell counting. Farther out group $|v-y|$ in dyadic shells $d>C_0s$. Even over all sites of a ball of radius $O(d)$ the sum of $K(z-v)$ is $O(d)$, so the cost is $O(s/d^2)$ at that shell. Summing proves (M12.4) including bounded offsets of $v$. The $\ell^p$ weights defining the row cutoff have bounded sum. Thus $|D_{b_y}M|\lesssim1$ and the contribution from differentiating its cutoff is $\lesssim T/(\delta\lambda)$ at any depth by the incoming mass estimate of chain12.

### Carry the spatial decay through the chain

Set $W_0(y)=m^2/(m+|y|)^3\ge w(y)$. On the common cutoff,
$$
       \sum_x W_0(x)a_x K(y-x)\le C\delta W_0(y).
$$
For $|x|\ge |y|/2$ use $W_0(x)\le 8W_0(y)$ and the row bound. In the complementary range for $|y|\ge m$ use $K(y-x)\le C W_0(y)/m^2$ and $W_0(x)\le m^2 K(x)$, hence the row at zero. For $|y|<m$ simply use $W_0(x)\le C W_0(y)$. At any fixed depth $j$ the incoming mass at $y$ is consequently at most $C_N\delta^{j-1}W_0(y)a_y$.

For every path point $u$,
$$
            \sum_y W_0(y)s_y K(y-u)
                         \lesssim m^2/(m+|u|)^2 .                \tag{M12.5}
$$
Write $D=m+|u|$. Within $D/2$ of $u$, the weight is $O(m^2/D^3)$ and the sum of $s_y K(y-u)$ is $\lesssim D$ by the centered grid count of (T12.2). Outside this region with $|y|\le 2D$, use $K\le C D^{-3}$ and $\sum_{|y|\le 2D} W_0(y)s_y\lesssim m^2 D$ by shells at zero. For $|y|>2D$ the same computation on dyadic shells gives a summable tail. This proves (M12.5). Summed over one monotone path the right side costs $\lesssim m$ since the path has $O(d)$ steps within any radius $d\ge1$ of zero.

Apply (M12.5) after taking expectation with $\mathbb E a_y\le Cs_y/\lambda$ for the total-mass cutoff, and $\mathbb E[a_y |F_z|]\le Cs_y/\lambda$ for the packet frame term. Both exterior sums have deterministic weights. The former cost at any singleton depth is now $\lesssim m^4/(\lambda^2 T)$, using $\sum w\lesssim m^3$ in the derivative of $S$. The latter is $\lesssim m^3/\lambda^2$ using $\sum |f_z|\lesssim m^2$. Neither step requires independence of the field on distinct path segments.

### A reserve for the interior derivative

One can also replace the second sum in (C12.5) by the upper bound $\lesssim m^3R$. On a shell $|v-y|\asymp d$ the sum in $y$ costs $C M_v(d)/d$ as in the first sum of (C12.5). Uniformly in $x$,
$
                   \sum_v K(x-v)M_v(d)\lesssim Rd .
$
Indeed at ball radius $u\ge d$ around $x$, sizes $s\le u$ give cost $\lesssim u^4 d$ before the kernel by the inflated seam count. For $s>u$ the number of sites at distance $O(d)$ from such a seam is at most $Cu^3 d$ per spacing. Sum their sizes through $O(R)$ and multiply by the shell weight $O(u^{-3})$. For radii below $d$ use $M_v(d)\le CR$ and $\sum_{|v-x|\le d}K(x-v)\le Cd$. Summing over $x$ with $w(x)s_x$ proves the improvement. Thus this term alone would allow $3+r-3l<0$, or $l>3/2$ at $r=3-l$.

## Error audit and limitations

Return to the notation of chain12. The cutoff losses are $\lesssim m^{-e/2}$ since $br=l$. The smooth singleton residual costs $\lesssim T/R\lesssim m^{-e/2}$. The two new cutoff derivative costs have powers at most $3-2l-e$ and $1-l-3e/2$ respectively. The frame cost has power at most $3-2l=-3/11$. The interior derivative from (C12.5) still fits since $3+4r/3-3l=-1/11$. All remaining powers in chain12 are at most $-e/2$, including the terminal exponent bounded by $15/11-e/2-(N-1)e/2$ for $N>1+4/e$. See the [exact replay](mixed12.py), which includes cyclic controls and checks the two failed costs without localization. Integrating the characteristic equation and averaging the colors as in chain12 proves the packet assertion. For (M12.1) choose $2e<\epsilon$ and use the same large-period seed contradiction.

The conditioning here uses a different pair of cuts for each term. In particular it is not an assumption that the two chords on one side of a cut are independent, or that the antipodal boundary is distributed by the Perron law. This is a common Wilson expectation with its full normalization. Its use of moments on shared labels, the costs for independent copies and the massless comparison are as in chain12 and the source follow-up in third12. This gives a better polynomial restriction only. The estimate leaves open the tuned bounded local witness, the matched continuum field, its vacuum and the physical gap.

The next target is transverse cancellation in the smooth residual (C12.4). Even a fourth norm of order the square root of the area divided by $\lambda$ would leave the row and smooth estimates meeting at $l=3/2$, since then $b=1$. Improving the residual requires exploiting more of the signed four-dimensional dynamics.
