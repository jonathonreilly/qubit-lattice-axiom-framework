# PT215. A positive range truncation on the physical boxes

27 December 2026 UTC. Keep [SR215](sparse215.md)'s isotropic Wilson SU(2) model and spatial grid. At the expense of smaller wall bins, the absolute heat can be tested on a **finite positive tensor contraction** with explicitly bounded time memory and no unknown stationary endpoint factors. A uniform upper for this contraction is open. Positivity here is entrywise.

## 1. The correction cost after fixing every label

First take an ordinary time circle with $p\ge4$ grid steps, each $R$ bonds. Write $N$ for the number of spatial boxes, $N\le(s/R)^3$. Assign each face to its incident closed four-cells with equal fractions summing to one. Given all wall values $z$, integrate the private links of each cell $i$ with the corresponding fractions of the true action. Write $F_i(z)$ for this strictly positive integral. Their product gives the whole weight after the private integrations. A wall link occurs just once in the remaining product Haar integral, even along an intersection.

Fix a number $a\ge1$. Use wall bins of diameter
$$
 d=c e^{-a}/((1+\beta)R^3)
$$
with a sufficiently small absolute $c$ and one fixed representative of each bin. The cost in [SR215 (1)](sparse215.md) is now $O((a+\log(2+\beta R))/R)$ per site. At fixed labels $\sigma$, let $z^*$ consist of the representatives. Under the **reference** law take $z$ independently from Haar restricted and normalized on each specified bin. Uniformly in the labels,
$$
 |\log F_i(z)-\log F_i(z^*)|\le u=C\beta d R^3,\quad
 F_i(z)=e^{-2u}F_i(z^*)\,[1+H_i(z)],\quad
         0<H_i(z)\le e^{3u}-1=:\delta .                            \tag{1}
$$
Only $O(R^3)$ wall occurrences of links in plaquettes can change, each costing at most $\beta d$ by the unit quaternion norm. Integrate the pointwise comparison at fixed private variables. The shift by $2u$ ensures strict positivity for $\beta>0$.

Expand the product of the brackets. Join two cells if they share a wall link. For every connected nonempty set $C$ of active cells the weight is
$$
           w_C(\sigma)=E_{\rm ref}\prod_{i\in C} H_i,\qquad
                   0<w_C(\sigma)\le\delta^{|C|}.                  \tag{2}
$$
Components not adjacent in this graph have independent inputs under the reference. Thus the exact label weight is the product of its bin masses and the base factors in (1), times the sum over mutually nonadjacent, disjoint components of the products of (2), including the empty choice. This construction uses one common value of each shared wall link. The bound is pointwise even on unlikely label arrays. The cell graph has bounded degree. Take $c$ sufficiently small that $K\delta\le e^{-a}/2$, where $K^l$ bounds the number of connected $l$-sets through a cell by the spanning-tree count in [LT215](letters215.md).

## 2. Normalization and memory cost

Drop just the components larger than $k\ge1$ and let $Z_{p,k}$ be the resulting partition sum, $Z_p$ the true one. Then
$$
         0\le \log Z_p-\log Z_{p,k}\le C N p e^{-a(k+1)} .          \tag{3}
$$
Indeed at fixed $\sigma$ and fixed retained components the sum over deleted components costs at most $\prod_{|C|>k}(1+w_C)$ by forgetting incompatibilities. Bound its log by the connected-set sum, then average with the original base and retained factors. This is the positive truncation step of Zongchen Chen, Andreas Galanis, Leslie Ann Goldberg, Will Perkins, James Stewart and Eric Vigoda, [§5.2, Lemma 26, (10)–(12)](https://arxiv.org/pdf/1901.06653). Their bounded-degree polymer result assumes exponential weights with a rate threshold in the degree and colors. We proved the needed bound directly at each fixed wall array. No mixing result for an unconditional spin sampler is used.

At fixed $s,R,k,\beta$, $Z_{p,k}$ is the trace of a fixed nonnegative finite matrix $G_k^p$ for $p>4k+12$. One layer stores the wall labels based in that time cell, assigning shared time-plane links to the later layer, and an active bit for each four-cell. Require that no connected $(k+1)$-set be active. This rule is equivalent to the cutoff by growing a connected subset from one site. Recognize each complete component of size at most $k$ together with its immediate inactive neighbors, assigning (2) once to its first layer, with a fixed spatial order for ties. A recognized pattern spans at most $k+3$ consecutive layers including its wall values, since adjacency advances by at most one layer. Each small connected set on the circle lifts uniquely up to a period once a root lift is fixed, as any cycle of length at most $k+1$ cannot wind. Assign all finite-range factors by translation in lifted time. A shift register on successive layers with these factors on a transition gives the trace, one closed walk with specified origin per allowed labeled word with that origin. Restrict to extendible states. Inserting sufficiently many empty layers of active bits connects any legal words, since deleting active cells cannot violate the size constraint and the remaining weights are positive. The constant empty word has a loop. Hence the transfer is primitive.

Use the true one-bond Perron root $\Lambda$ and $\lambda_k=\rho(G_k)$. Send the number of grid steps to infinity in (3) **at fixed truncation and fixed spatial side**. This bounds $R\log\Lambda-\log\lambda_k$ between zero and $C N e^{-a(k+1)}$. Subtract the two pressures at the desired period to obtain
$$
 \boxed{\quad
   |\log\operatorname{Tr}P^{pR}
        -\log\operatorname{Tr}(G_k/\lambda_k)^p|
       \le C N p e^{-a(k+1)} .\quad}                               \tag{4}
$$
The absolute bound costs just one copy of the error since both differences before subtraction lie in the same interval. The register matrix need not be symmetric. Its centered powers must not be assumed positive.

For integer $R=m$, $L=s/m$, $p\sim C_*\log L$ and $\beta\asymp\log m$, take $a=\log m$, $k=\max(1,\lceil (J+4)\log L/a\rceil)$ with any fixed $J>0$. The period condition holds for every sufficiently large $m$ and then all sufficiently large $L$. The log error is $O(L^{-J})$. The fraction of time occupied by the memory goes to zero in the iterated limit. The bits per site are $O(\log m/m)$. One correction bit per cell is included. No estimate of the cost of computing the cell integrals is asserted. At this aspect prove an upper $\operatorname{Tr}(G_k/\lambda_k)^p\le1+L^{-\gamma+o(1)}$ with fixed $0<\gamma<J$. A single hidden state with physical energy $L^{-2}$ defeats this target by (4). Dropping the corrections in (1) outright gives only an extensive bound at each fixed cutoff. The model with just the representatives is not certified by this comparison.

## 3. The other positive truncation

For LT215 one can likewise forbid connected **marked face** components larger than $k$. At each fixed true configuration use the unmarked product as base. Each extra face has relative factor $R_p/L_p\le\delta_0/(1-\delta_0)$ with $\delta_0$ from LT215 (1). Thus the same deletion proof gives log error $C s^3 b e^{-a(k+1)}$ at period $b$ lattice steps, increasing the absolute constant in the degree threshold if needed. Integrate the retained terms by the good-link rule there, erasing the bad links and integrating each continuous component exactly. One can attach dummy grid labels with unit total weight on erased links. All factors, including the existence of a larger component, are decided within $O(k+1)$ time layers by the adjacency rule in LT215. A component integral is strictly positive since each high factor is positive off a Haar-null set of its private continuous arguments. All other factors are positive. Empty layers again separate any two legal words. This gives the same normalized bound by taking larger periods at the fixed cutoff, for $b>C'(k+1)$ with an absolute constant. This alternative keeps the full spacetime array of grid values but uses no assumed stationary factors.

**Decision.** Prefer the sparse version for the ordinary pressure test. It permits control of every correction location after the wall labels are specified. The surviving interacting face weights can still encode an arbitrarily long correlation. [Finite checks](positive215.py) test deletion and pressure normalization. The first diagnostic mixed floating-point division into the empty term and failed the exact sum assertion. Rational division throughout corrected that implementation. No calibrated upper or independent verification is claimed.
