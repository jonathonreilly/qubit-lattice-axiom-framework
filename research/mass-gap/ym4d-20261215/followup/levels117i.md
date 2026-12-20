# All transfer levels and all multiple periods from one pair of messages

20 December 2026 UTC. OpenAI Codex. Working proof using [the two-row amplitude estimate](amplitude117i.md) ac1ae7e, independent verification open. Same finite Wilson law, with no omitted links unless specified. Write $\lambda_j$ for the eigenvalues of the normalized transfer $R$, starting at $\lambda_0=1$, in decreasing order including multiplicities. Use the two **single rows** at separation $d$ on the circle of period $2d$. Use the same code at both ends. Put $B=L(P)$ for the matrix of square roots of joint string probabilities from that estimate and $s_j$ for its singular values, padding by zeros. This is a matrix of probabilities after taking roots entry by entry, with $\sum s_j^2=1$. Set $G_t=\log\operatorname{Tr}R^t$.

Take $\eta=\theta/V$ with $0<\theta\le1$. With at most $C[V\log(2V/\theta)+\log(2+\beta)]$ bits per row, one can arrange
$$
 \boxed{\begin{split}
 \sup_j |e^{G_{2d}/2}s_j-\lambda_j^d|&\le C\theta,\\
 \sum_j|s_j^2-e^{-G_{2d}}\lambda_j^{2d}|&\le C\theta,\\
 \left|\log\sum_j(s_j/s_0)^{2k}-G_{2kd}\right|&\le Ck\theta
                                     \qquad(k=1,2,\ldots).
 \end{split}}                                                       \tag{1}
$$
The last line holds simultaneously for every indicated period with the same code. It also holds with the error increased to $Ck(\theta+r+u\log(2+\beta))$ for the omissions of the amplitude estimate. The first two lines use no omissions. The first controls the error even relative to the small **top** singular value before normalizing. In particular $|s_j/s_0-\lambda_j^d|\le C\theta$ since $s_0\ge e^{-G_{2d}/2}$ by data processing. The result is about levels and weights. It identifies neither continuum vectors nor the rate at which excited levels decay.

## 1. Even moments

Write $H=e^{-G_{2d}/2}R^d$. For every $p=2k$ the tilted kernel in the amplitude note satisfies
$$
        \|H_\alpha\|_{p}\le e^{C\sum_p\alpha_p}\|H\|_{p},           \tag{2}
$$
where the index in the sum ranges over faces and the norm is Schatten. This is exactly the finite trace comparison before taking the root limit there. It also holds at infinity.

Here is a useful converse on taking cells. Partition both variables of a square-integrable kernel $K$. The array $D$ of Hilbert–Schmidt norms of its blocks satisfies
$$
                         \|K\|_{2k}\le\|D\|_{2k}.
$$
Indeed expand $\operatorname{Tr}(KK^*)^k$ over the alternating cell indices. A term is bounded in absolute value by the product of the Hilbert–Schmidt norms around the cycle, by trace Hölder and monotonicity in the exponent. Sum and take roots. This works for any separate finite readings with randomization. First embed isometrically on each side by adjoining the output and multiplying by the square root of the output probability conditional on the input. Now group by output. Equivalently take an enlarged input with the independent random seed. Thus every stage of the observation increases these even norms weakly.

For the upper on the full cell array apply (4) of the amplitude note. A nonnegative entrywise majorant controls every even Schatten norm, by the same cycle expansion. Projection onto the normalized indicators cannot increase those norms. Use (2) and then the weighted multiplication in §3 of that note for omissions, costing squared operator norm of the merging map. For overflow the discarded rows and columns in the comparison cost at most $\eta e^{-G_{2d}/2}$ in Hilbert–Schmidt norm. This is at most $\eta\|H\|_{2k}$ for every $k$. For the last channel use the square-root Gram bound there. Hence simultaneously for $p=2k,\infty$,
$$
      0\le\log\|B\|_p-\log\|H\|_p
                 \le C(\theta+r+u\log(2+\beta)).                  \tag{3}
$$
Subtract the infinity comparison from the finite one and multiply by $2k$. This proves the period assertion. An estimate of the total mass in the second line of (1) alone could lose an exponential in $G_{2d}$ in this step.

## 2. From root mean square to mean on a cell

Use no omissions from now on. Work on the tree-fixed row as in the amplitude note. Let $P_0$ denote the orthogonal projection onto cell constants and write $M$ for the matrix of $P_0 H P_0$ in normalized indicators. $H$ is positive semidefinite and has nonnegative kernel. Let $D$ be the full cell array of root probabilities. For $p=2,\infty$ we have
$$
                    \|D-M\|_p\le C\theta\,\|H\|_p .               \tag{4}
$$
In detail $D\ge M$ entrywise by Cauchy. The proof of the amplitude estimate (4) bounds $D$ by compression of $e^{C_0\theta}H_{\theta\gamma}$, where $\gamma$ has face sum bounded by an absolute constant. In fact each affected face has tilt at most $C c^2\eta=C c^2\theta/V$, with $c$ the small mesh constant. Decrease $c$ so $\gamma_p\le1/16$. For the path integral use $e^{\theta z}-1\le\theta(e^z-1)$, $z\ge0$, including $C_0$ in $z$. The difference $D-M$ is dominated entrywise by $C\theta$ times the compression of $H_\gamma$. Apply (2).

## 3. Variation inside the cell space complement

We show
$$
                         \|(1-P_0)R\|\le C\sqrt\theta .            \tag{5}
$$
Use the one-step kernel, cell averaging the first row only. For fixed second row $y$ write $a_A(y),b_A(y)$ for the mean and root mean square of $R(x,y)$ on the first cell $A$, with normalized Haar. The same calculation as for (4) gives
$$
       0\le b_A-a_A\le C\theta\, E_A R_\gamma(\cdot,y),
             \qquad b_A+a_A\le C E_A R_\gamma(\cdot,y).
$$
Here $R_\gamma$ is the **one-step** symmetrically tilted kernel. To ensure symmetry, include also the reflected tilts on the other endpoint, taking a single majorant on each shared temporal plaquette. Its norm is bounded by a constant using (2)'s repeated-circle proof with $d=1$, taking only $2k\ge4$ before going to infinity. All conditional oscillations for the first row still use at most six faces per link. Since the standard deviation is $\sqrt{(b_A-a_A)(b_A+a_A)}$, applying the triangle inequality on each cell to the integral against $f(y)$ bounds its cell standard deviation by $C\sqrt\theta\, E_A(R_\gamma|f|)$. Square, multiply by the cell volume and sum. Conditional averaging contracts second norm, proving (5).

The nonzero spectrum of $M$ equals that of $H^{1/2}P_0 H^{1/2}$. This latter operator is below $H$, and the norm of its deficit equals
$$
          \|(1-P_0)H(1-P_0)\|\le C\theta e^{-G_{2d}/2}
$$
by (5), factoring $R^d=R R^{d-2}R$ with $d\ge2$. The min-max principle bounds every eigenvalue difference on that scale. Their squared differences in the sense $\sum_j(\lambda_j(H)^2-\lambda_j(M)^2)$ telescope to $1-\|M\|_2^2=O(\theta)$ by (4) and $\|D\|_2=1$. For the change from $M$ to $D$, singular value perturbation and (4) give the first two controls of (1). For the second use the Hilbert–Schmidt bound on the Euclidean distance of the singular value lists, followed by Cauchy on the sums of the corresponding values. The bound on lists follows by expanding the squared distance and using the trace inequality $\operatorname{ReTr}(M^*D)\le\sum_j s_j(M)s_j(D)$.

## 4. Keeping the spectrum through coding

Use the same overflow construction, increasing the constants in the bit count. By the tail and $G_{2d}\le C[V+\log(2+\beta)]$ in the amplitude note, take the probability of either overflow at most $\theta^2 e^{-G_{2d}}/100$. With padding, removing the rare rows and columns and then adding the merged ones costs at most $C\theta e^{-G_{2d}/2}$ in Hilbert–Schmidt norm by their squared mass. Call the merged matrix $D_0$.

Take the final square-root channel matrix $L$ with off-diagonal Gram sum at most $\xi=\theta^2 e^{-G_{2d}}/100$ by the same code argument. The stated a priori upper on $G_{2d}$ suffices to choose the code without knowing the desired trace. Then $L$ is within $C\xi$ in operator norm of an isometry $J$ by polar decomposition. Also $0\le B\le L D_0 L^\top$ entrywise. Thus
$$
   \|B-L D_0 L^\top\|_2^2\le \|L D_0 L^\top\|_2^2-\|B\|_2^2
                       \le (1+\xi)^2-1 .
$$
Replacing the two copies of $L$ by $J$ costs $O(\xi)$ in Hilbert–Schmidt norm. This proves both individual and total errors through the last channel. Using just a fixed decoding-error tolerance at this step could erase an entire leading level.

For example the two actual times in [AP118 (1)](packing118.md) need not be integer multiples. Apply the result separately at the two ordinary periods with $\theta=m^{-A}$ for any fixed $A>0$. Under the sizes there this costs $O_A(V\log m)$ bits per row with $O(m^{-A})$ absolute log-trace error and the same uniform error on the vacuum-normalized levels. Both actual bounds in AP118 (1) still need proof. The matrices can be exponentially large in the bit count, and their entries are probabilities in the original interacting law.
