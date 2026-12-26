# RS201. Independent signs in every row with a shared time of renewal

26 December 2026 UTC. Adverse control for [BC201 (2)–(4)](bridge201.md) and [EF201 (3)](outside201.md). This is an abstract positive transfer with translation symmetry, finite-cutoff simple vacuum, arbitrarily many independent readings in one row and a match of spacetime products. There is no Wilson locality, continuum spatial continuity or coordinate-swap symmetry. The example does not challenge the conditional implications in those notes. It tests inferring their hypotheses from the heat saving and equal-time independence, even with vanishing cross readings at unequal times.

## 1. The normalized transfer

Let $k\to\infty$ through factorials, $m=k$, $L=k\,2^{k^9}$ and $s=mL$. A row of one layer consists of $N=s^3$ signs on the spatial torus with uniform probability. Let $P$ average over all rows and $P_\Gamma$ average **multiplication of the row** by a uniform sign pattern of lattice period $k^2$ in each spatial direction. The subgroup $\Gamma$ has size $D=2^{k^6}$ since $k^2$ divides $s$. Put $Q=2^N/D$. The commuting orthogonal projections satisfy $PP_\Gamma=P$. Take
$$
 H_\mu=\mu(1-P_\Gamma)+\epsilon(1-P),\qquad \epsilon=L^{-2}.
$$
At physical time $t>0$ the transition is
$$
 e^{-t H_\mu}
   = e^{-\epsilon t}[e^{-\mu t}I+(1-e^{-\mu t})P_\Gamma]
     +(1-e^{-\epsilon t})P.                                       \tag{1}
$$
The entries are strictly positive, the top is simple and the constant has eigenvalue one. Use either one layer at $\mu=1$ or $k$ independent layers of rates $\mu_j=1/j$, $1\le j\le k$. Write $r=1$ or $k$ for the layer count. Use $R=\bigotimes_{j=1}^r e^{-H_{\mu_j}/m}$ and $H=-m\log R$. Spatial translations preserve this law.

Each layer has heat trace
$$
 Q e^{-\epsilon t}\left[1+(D-1)e^{-\mu t}+(e^{\epsilon t}-1)/Q\right].
$$
Indeed the three energies $0,\epsilon,\mu+\epsilon$ have ranks $1,Q-1,Q(D-1)$. Take $T\sim C\log L$ for any $C>0$ and $\tau/T$ tending to a constant greater than one, rounded to mesh. In the one-sided entropy $J$ of [TA200 §1](thermal200.md) the affine part of log heat cancels. The log bracket and its first derivative are both $O(D e^{-T/k}+1/Q)$ on $[T,\tau]$ since $\epsilon\tau\to0$. Hence
$$
                  0\le J\le O(k(1+\tau)(D e^{-T/k}+1/Q))=o(1).
$$
Here $T/k$ is of order $k^8$ while $\log D$ is of order $k^6$. No small trace assumption is made.

## 2. The two-copy cost at any selected period

Every time slice of an ordinary thermal circle has the uniform row law since the diagonal of its transition is constant. Take $n=L^3$ coordinate signs on the step-$m$ grid in a fixed layer $j$. These commuting row multipliers are independent at any one time. Cross readings between distinct sites vanish at **all** pairs of times by invariance under multiplication of the entire path by an arbitrary fixed sign configuration.

Uniformly for periods $u\sim C\log L$, including the common selected period of BC201, the Gibbs probability that every layer has energy $\epsilon$ tends to one. Indeed the complementary probability is at most $O(k(D e^{-u/k}+1/Q))$ by (1) and the ranks. Multiplication by one coordinate sign sends every $\Gamma$-invariant function into its orthogonal complement, since the character on that coordinate is nontrivial on $\Gamma$. Thus on the indicated tensor subspace the whole input energy is $r\epsilon$ and the whole output energy is $r\epsilon+\mu_j$. This uses an isometry and needs no change of weights within an energy bin.

Choose a filter $0\le g\le1$ supported inside $(e,E)$ with $0<e<\mu_j<E$ and $g(\mu_j)=1$. At width $b=0$ in BC201 (1), the accepted input measure of any one sign gives mass $1-o(1)$ to $r\epsilon$. For **every** bin width and origin, the bin $I_*$ containing that energy has
$$
          1\ \ge\ w^2\ \ge\ \mathcal C_\Delta
             \ \ge\ \mu(I_*)^2\ \longrightarrow\ 1.               \tag{2}
$$
Here $\mu(I_*)$ denotes the accepted measure in BC201 (2), distinct from the rate $\mu_j$. Both copies use the ordinary normalized Gibbs law. For $\Delta<e$ the sum of absolute net flows over bins in EF201 (3) is $(2+o(1))n$ when $g=|\chi|^2$. All dominant inputs travel to one distinct bin and the rest cost $o(n)$ in total flow. Choosing any fixed $j$ with $C/j<3$ in the layered example allows $CE<3$. Thus the small heat test passes with $\delta=0$ and the required coincidence bound at $\kappa=0$ fails. One layer gives the corresponding control at $C<3$.

## 3. What actually matches

Use the same circles for all fixed bounded functions of finitely many signs at fixed rational spatial positions, fixed layers and fixed physical times, including products. Positions are eventually on the mesh, and times can be rounded. To see convergence of their joint laws, realize (1) by two independent Poisson clocks for multiplying by a uniform pattern and for a full refresh. Any history containing a full refresh has transition $P$ after averaging the draws at its clock times. Thus its aggregate trace contribution is at most one against a trace of order $Q$ per layer. Its conditional probability on the circle vanishes even after summing over the layers.

With no full refresh, on a coset of $\Gamma$ the transition is $e^{-\mu t}I+(1-e^{-\mu t})P_\Gamma$. Closing a path observed for fixed duration $t$ multiplies its stationary density by
$$
        \frac{1+e^{-\mu(u-t)}(D\,1_{\{x_t=x_0\}}-1)}
             {1+(D-1)e^{-\mu u}}
            =1+O(D e^{-\mu(u-t)}).
$$
The correction vanishes uniformly even summed over the layers. The initial full row is uniform. In every fixed physical box all sites eventually have distinct residues since the physical period is $k$. Each pattern draw therefore renews all observed sites with independent fresh signs. Its time is shared by the entire layer.

The limiting stationary law on rational positions and the indicated layers has those common renewal times, independent between layers. Its future and past are independent given the boundary row and related by time reversal. Thus the reflected space of the stated family is the closure of the boundary sign polynomials by conditional expectation. Indeed a fixed future word conditions to a function of its finite set of boundary signs. The boundary signs and all their finite products are already in the family. Products of distinct signs form an orthonormal basis. The energy of a product is the sum of the rates of the layers represented at least once. The resulting diagonal semigroup is strongly continuous by finite approximation. For instance, two distinct signs in one layer have product return $e^{-\mu_j t}$ at separation $t$, instead of the independent-clock value $e^{-2\mu_j t}$.

The vacuum is simple on this completion. One layer has edge one. The countable-layer limit is gapless, even on the bounded reading $\sum_{j\ge1}2^{-j}\sigma_j(0)$ with squared weights $4^{-j}$ at $1/j$. At any fixed positive increment its norm ratio after waiting tends to one. For any positive threshold the weight above it is exponentially suppressed relative to a fixed nonzero weight strictly below it, and then the threshold can be sent to zero. Compare the late-wait distinction of [round 197](sources197.md). The limit at fixed times comes first.

A larger completion admitting the **moving** sign of layer $j=k$ would contain another zero state. Its mean is zero, squared norm one and return tends to one at every fixed separation by the same bridge estimate. The fixed-layer products are total only for their specified completion. The model also lacks spatial regularity, as distinct signs remain orthogonal at arbitrarily small separations. No identification with a continuum gauge theory follows.

## 4. Checks and scope

[GT200 §3](outside200.md) uses marks sharing a bit and [TA200 §4](thermal200.md) repeats a single excitation. Equation (2) persists with distinct orthogonal readings and a joint spacetime-product limit. Martin R. Evans, Satya N. Majumdar and Grégory Schehr, [§5.1 (5.1), p. 38](https://arxiv.org/pdf/1910.07993#page=38), split Poisson renewal according to the last reset and no reset. Here the redraw is uniform on a coset or the whole space, and the circle is weighted by its actual return probability. The computation follows directly from the two projections in (1). Main code and open PR searches for renewal time heat, Poisson reset lattice and thermal orthogonal signs returned no matching argument.

[Finite checks](reset201.py) use a small period-two sign group, compare the trace and two-arm return to the character expansion, count the pair probability with two origins and test late waits on a finite truncation. Working examples only, same lineage, no independent verification.
