# A whole family of winding Wilson readings is exponentially cheap

26 December 2026 UTC. Use the exact four-dimensional isotropic SU(2) Wilson law, wall schedule, prefix weighting and notation of [SW205b](walls205b.md). All claims are at finite volume until the final comparison. There are no data inputs.

## 1. An estimate before the wall field is filled

Start the schedule with **all temporal lines over spatial wall sites**, in any order, reading one line at a time. A spatial wall site has at least one coordinate in the first or last layer of a spatial interval. Its complete time line is therefore available. At each site read the first $B-1$ temporal links in forward order, then the remaining temporal link, always with the repeated record on the second lift. Read all bits of each link before the next one.

For $B\ge C(1+\beta)$, uniformly over previous line records, every partition used on a single link, and every positive probability prefix,
$$
  \rho_j=0\quad\text{off the closing links},\qquad
  |\rho_j|\le C e^{-cB/(1+\beta)}\quad\text{on the closing links}.       \tag{1}
$$
In particular this **entire stage** costs at most
$$
    C V b^{-1}(1+\log(1/h))e^{-cB/(1+\beta)}
$$
in the sum of absolute correlations and in the absolute log comparison, using the indicated bit depth. It is negligible per site for the physical exponential test at all sufficiently large fixed cutoffs with logarithmic running. The exponent is stronger than needed there. This is a uniform bound for arbitrary neighboring time-line records even though consecutive lines have plaquettes in common.

## 2. Two integrations

On the next two length-$B$ paths at the new site write $U_1,\ldots,U_B$ for the original temporal links of either path. Use independent Haar gauge transformations on its internal vertices, leaving endpoints fixed. The paths share their endpoints and have disjoint interiors. No earlier line display meets an internal vertex. The full law of the transformed links is Wilson by gauge invariance. Conditional on the original field, the transformed first $B-1$ links on each path are independent probability Haar by successive changes of variables at the internal vertices, jointly across the two paths. Call them $T_i$. Their product times the last transformed link must be the original path product, so the closing link equals
$$
           (T_1\cdots T_{B-1})^{-1} U_1\cdots U_B.                  \tag{2}
$$
This proves the zero claim including partial bits. The two lists of $T_i$ can be conditioned on arbitrary individual cells independently of the original field.

Now freeze all original links **except** the temporal links of this new site, including both paths. No plaquette contains two such links. Each is conditionally independent with density proportional to $\exp(t u\cdot u_*)$ on the unit quaternions, $0\le t\le6\beta$, by the six staples. Earlier lines only restrict frozen variables. After also fixing the two lists of $T_i$, (2) gives independent closing links with two possibly different densities. Each density differs from one in supremum by at most
$$
                         \delta=C e^{-cB/(1+\beta)}.                \tag{3}
$$
This assertion concerns its density relative to Haar. The bounds are uniform in all the frozen values.

Here are details of (3). Left shifts reduce each step to a central density and can be moved through the other central factors. In the SU(2) representation of dimension $n+1$ the central Fourier scalar is $I_{n+1}(t)/I_1(t)$ for $n\ge0$, where $I_k=\pi^{-1}\int_0^\pi e^{t\cos\theta}\cos(k\theta)d\theta$. Use the character $\sin((n+1)\theta)/\sin\theta$, Haar angle density $2\sin^2\theta/\pi$ and integration by parts. At zero the nonconstant scalars vanish. For $k\ge1$, $I_{k+1}/I_k$ is the mean of $x$ with density proportional to $e^{tx}(1-x^2)^{k-1/2}$ on $(-1,1)$. For example expansion and the beta integral give
$$
 I_k(t)=\sum_{j\ge0}\frac{(t/2)^{k+2j}}{j!(k+j)!}
 =\frac{(t/2)^k}{\sqrt\pi\,\Gamma(k+1/2)}
            \int_{-1}^1 e^{tx}(1-x^2)^{k-1/2}\,dx .
$$
Differentiate $t^{-k} I_k$. The mean is nonnegative and decreases in $k$ since given $|x|=z$ the mean is $z\tanh(tz)$ increasing in $z$ and the next weight multiplies by $1-z^2$. For $k=1$ the mean deficit from one is at least $c/(1+t)$. For $t\ge1$ put $w=t(1-x)$ and retain $1/2\le w\le1$ in the numerator with weight $e^{-w}\sqrt{w(2-w/t)}$, bounding the denominator by the integrable envelope. Compactness handles $0\le t\le1$. Multiply these ratios over $k=1,\ldots,n$, then multiply over all steps. Fourier inversion costs at most
$$
           \sum_{n\ge1}(n+1)^2 e^{-cn B/(1+\beta)}
$$
by the character bound, proving (3). Absolute convergence and density of matrix coefficients justify inversion.

## 3. Conditioning and the remaining problem

Increase $C$ in the length requirement so $\delta<1/4$. After conditioning each closing link on a common cell, the two links are still independent **given** the frozen data of §2, whose distribution is reweighted. If a subcell occupies Haar fraction $u$, each conditional probability differs from $u$ by at most $2\delta\min(u,1-u)/(1-\delta)$, by applying the density ratio bound also to the complement. Each probability and its complement are comparable to $u,1-u$ respectively. The unconditional covariance is the covariance of these two conditional probabilities under that same reweighted law. Cauchy bounds its absolute value by $C\delta^2\min(u,1-u)^2$. Divide by $p(1-p)$ to obtain (1), including rare prefixes. The log cost follows from [SW205b (2)](walls205b.md) with the uniform smallness above, and at most $6V/b$ spatial wall sites. No independent resampling of the shared environment is allowed.

**Decision.** Omit these readings from the target (4) in SW205b. The remaining spatial and short temporal readings still have to achieve that target in aggregate. Reading spatial links incident to the internal vertices in advance would invalidate the free gauge integration, and an arbitrary raw prefix can pin the original temporal steps. This prevents iterating the argument without a new estimate. Try to control those correlations after conditioning on the line records by averaging over the residual gauges common to each line. The proof does not separate the two phases on its own. In particular $B/(1+\beta)$ can be small on the distinct massless power diagonal. The decisive test is still the full sum there.

[Checks](lines205b.py) exercise the scalar ratios, Fourier tail, conditional covariance and rare-cell normalization.
