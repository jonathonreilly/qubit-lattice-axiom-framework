# JS289. Compare a common shift with two fresh shifts on ordinary Wilson circles

30 December 2026 UTC. Working proof using [OR263 §1](orbit263.md), [OC288](orbit288.md) and the two-copy projection in [PM216 §§1–2](pair216.md). [Rational checks](joint289.py). Same-lineage review only. No physical measurement enters.

## 1. A squared sum per momentum and electric label

Use ordinary isotropic pure four-dimensional SU(2) Wilson theory with probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, integrated temporal links, both spatial half actions and vertex projection. On a spatial cube of side $n=4t=2M$ with $t$ even, set $R=T/\|T\|$, $L=R^{t/2}$, $Z=\operatorname{Tr}L^2$. Take $G=(\mathbb Z/n)^3\times\mathbb F_2^3$ acting by translations and electric flips as in [AH288 §2](heat288.md), $N=8n^3$. Actions commute on gauge-invariant functions even when cut representatives differ by vertex gauges.

Sum the weights $y=r^t$ of all levels with multiplicity in each joint character $j$ to obtain $h_j$. Include the vacuum. Put
$$
 h_0=1+a,\quad C=\operatorname{Tr}_0 R^{2t},\quad
 B=\sum_{j\ne0}h_j^2,\quad S=h_0^2+B .
$$
Here $0$ means both zero momentum and zero electric charge. Then
$$
 \boxed{\quad 8C+22h_0^2\ge27 S
 \quad\Longrightarrow\quad
 \operatorname{Tr}R^M-1\le1/9 .\quad}                                  \tag{1}
$$
Indeed $C/h_0^2\ge5/8$. This purity is at most $1/h_0$ and at most $(1+a^2)/(1+a)^2$. Together these give $a\le1/3$. Hence
$$
 27B\le3-10a+3a^2,\qquad
 \operatorname{Tr}R^M-1\le a^2+B\le1/9+(10/27)a(3a-1).
$$

For large $M$, with $\beta$ fixed in every size comparison, OR263 gives $\|R_s^{w+h}v\|\le e^{-ch/M}\|R_s^w v\|$ for every integer $s\ge2M$, all integer waits $w\ge0$ and increments $h\ge0$ and every $v\perp\Omega_s$ on the ordinary row, for absolute $c>0$. No visibility assumption occurs. At $M/m\to A_0\in(0,\infty)$ take stationary time and then spatial volume at each cutoff. On a common matched completion with constants, converging means and translated Grams on a total buffered family, center finite combinations and take $h=\lfloor mT_0\rfloor$ for fixed $T_0>0$ before refinement. By density and strong continuity this gives simplicity and edge $\ge c/A_0$ there. Existence, totality and interacting identification are separate, open inputs.

## 2. Weakening the comparison in OC288 §2

For that specific prior, exclude the vacuum and write $b_s$ for the sum over nonzero singleton labels and $b_o=\sum d^2 y$ over the other nonzero labels. Set $b=b_s+b_o$. On each non-singleton orbit of size $l$, all $h_j$ coincide, $l\ge3$ and $l d^4\ge3/4$. Its contribution to $B$ is $(l d^2 h_j)^2/(l d^4)$. Consequently
$$
 B\le b_s^2+4b_o^2/3,\qquad
 \operatorname{Tr}(D^4 R^{2t})-C\le b_s^2+b_o^2/3 .
$$
Passage in OC288 implies $a+b\le1/3$ by the purity bounds applied to its filtered list. It also gives
$$
 3-10a+8(C-1)-5a^2
 \ge 10(1+a)b-3b_s^2+10b_sb_o+7b_o^2/3 .
$$
The left side is at most three, so $10b_o+7b_o^2/3\le3$ and $b_o<.29$. Subtracting $27(b_s^2+4b_o^2/3)$ from the right side leaves
$$
 10 b_s(1+a-3b_s)+10b_sb_o+b_o[10(1+a)-101 b_o/3]\ge0 .
$$
This proves (1)'s premise. It uses no comparison at another size.

On the positive uniform reset walk on $(\mathbb Z/n)^3$ with trivial electric action, set every nonconstant $t$-power equal to $d_*/\sqrt{n^3-1}$ with $0<d_*\le1/3$. Use its positive reset root as the step. Then $h_0=C=1$, $B=d_*^2$, and (1) passes, including equality at $1/3$. The OC288 weighted excited sum is at least $(81/625)d_*\sqrt{n^3-1}$ and diverges. Taking $d_*$ just above $1/3$ shows that the coefficient 27 on $B$ in $8C-5h_0^2\ge27B$ cannot be reduced on this class while keeping the conclusion. No strictness within the Wilson family is asserted.

## 3. A bounded reading on the original two circles

Take two independent ordinary periodic circles of length $t$. Their ordered opposite pairs $(x_i,y_i)$ have independent densities $L(x_i,y_i)^2/Z$ against Haar. Write $l=\prod_i L(x_i,y_i)$ and propose $v=\prod_i L(x_i,g_i y_{\pi(i)})$. Given the endpoints and transformations, count a success with probability $v/(l+v)$. Write $b_*=S/Z^2$, $u=h_0/Z$, $c_*=C/Z^2$. The means of **twice** the success indicator are

| Choice | Permutation | Transformations | Mean |
|---|---|---|---:|
| shared | identity | one uniform $g$ on both terminals | $b_*$ |
| separate | identity | two independent uniform elements | $u^2$ |
| crossed | swap | two independent uniform elements | $c_*$ |

The inverse operation exchanges $l,v$ and preserves both Haar and the prior, as in OC288 (1). Thus the integrated doubled success equals $\int lv/Z^2$ averaged over the prior. Write $z_g=\operatorname{Tr}R^t U_g$. In the first row this is $E_g z_g^2/Z^2=S/Z^2$, by character orthogonality and $h_j=h_{-j}$ from reality. In the other rows the two averages insert the invariant projector $P_0$ on each terminal, closing to two traces or one. The comparison is therefore
$$
  \frac{11u^2+4c_*}{15}\ \ge\ \frac9{10} b_* .                       \tag{2}
$$
Independent uniform shifts in the first row as well would lose $B$ entirely.

There is a second realization. With $H(x,y)=E_g\prod_i L(x_i,g y_i)$, the square $H(x,y)^2$ integrates to $S$, since $H$ is $L\otimes L$ projected onto diagonal invariants. Sample this density divided by $S$, requiring two independent common shifts before Wilson weighting. Replace $l,v$ by $H(x,y), H(x,(g_i y_{\pi(i)})_i)$ with fresh independent terminal shifts and swap probability $4/15$. The same calculation gives success $(11h_0^2+4C)/(30S)$, requiring at least $9/20$. These roots are coupled, unlike the ordinary roots in (2).

## 4. How many independent roots?

In (2) one can use $O(\sqrt N)$ ordinary circles at fixed resolution relative to $b_*$, with $O(N)$ pair trials. In fact
$$
 1/N\le b_*\le u,\qquad u^2\le b_*,\qquad c_*\le u^2 .
$$
The first lower is Cauchy. Since $z_g\ge0$ by the positive kernel, Fourier inversion gives $h_j\le h_0$. For one root put $F_g=L(x,gy)/L(x,y)$ in the real Hilbert space with uniform group measure. Then
$$
 EF_g=z_g/Z,\quad E(F_g F_h)=z_{g-h}/Z,\quad
 \|EF\|^2=b_*,\quad \|E(F\otimes F)\|_{\rm op}=u .
$$
This uses invariance of Haar and character diagonalization with the uniform normalization. Conditional on one root the expected doubled success is at most twice the conditional mean of $v/l$. For the shared row this latter mean is $\langle F,EF\rangle$, with second moment at most $ub_*$. For the separate row it is $u\langle F,1\rangle$, of second moment $u^3$. For the crossed row it is $(R^{3t/2}P_0)(x,y)/(Z L(x,y))$ by integrating the other root, of second moment $\operatorname{Tr}(R^{3t}P_0)/Z^3\le u^3$. Thus in all rows the conditional doubled mean has second moment at most $4 b_*^{3/2}$.

For each row average the doubled indicators on all unordered pairs of $k\ge2$ independent ordinary circles, with fresh shifts and fresh decisions on every pair. Identical pairs have second moment at most $2 b_*$. Distinct pairs sharing one root have covariance at most $4 b_*^{3/2}$, and disjoint pairs are independent. Counting the $2(k-2)$ neighbors of each pair gives variance at most
$$
 \frac{4 b_*}{k(k-1)}+\frac{16 b_*^{3/2}}{k}.                         \tag{3}
$$
For example $k=\lceil 256\sqrt N/\epsilon^2\rceil$, $0<\epsilon\le1$, suffices by Chebyshev and a union bound to put all three errors within $\epsilon b_*$ with probability at least $3/4$. The comparison (2) then has error at most $1.9\epsilon b_*$. This is a scale of error, not a decision at equality. Reusing one transformation or one decision across pairs invalidates the covariance proof. Ideal rejection costs at most $[k+3\binom k2]\exp(12\beta t n^3)$ expected Haar proposals by [AH288 §4](heat288.md), holding the transformations fixed on assignment retries. No practical cost is claimed.

## 5. Discrimination

* A single arbitrarily rare reset bit on the trivial label with $t$-power $z$ passes precisely for $z\le1/3$. A fair bit exchanged by a nontrivial order-two character has $B=z^2$ and the same threshold. Both static and collapsing versions fail. Independent terminal averaging alone misses the second bit.
* For the zero-deleted free massless scalar with even total occupation and trivial electric action, use $p=e^{-\pi}>1/24$, $q=e^{-\pi\sqrt2}>1/88$. The lattice dispersion is at most $2\pi|k|/n$. Opposite pairs at lengths $1,\sqrt2$ give $a\ge3p+6q>17/88$. For each $k=\pm e_i$, the four pairs $(\pm e_j,k\mp e_j)$, $j\ne i$, give $h_k\ge4\sqrt{pq}$, hence $B\ge96pq>1/22$ for large $n$. On $17/88\le a\le1/3$ one has $3-10a+3a^2<27/22$. This contradicts (1)'s premise, which already forces $a\le1/3$.

The single-copy character calculation follows Leonardo Giusti and Harvey B. Meyer, [§II (1)–(6)](https://arxiv.org/pdf/1011.2727#page=2). No continuum or thermodynamic claim from that paper enters. [PM216](pair216.md) uses the translation collision at a logarithmic period and a rank estimate. Here two independent projections and a swap price the entire collision at a fixed aspect. The source comparison and replication question continue [SF288](sources288.md).

**Decision.** Prefer (2) over the OC288 §2 sufficient test. Bound the variation of the actual shifted trace $z_g$ around its mean and the crossed deficit within the trivial character, retaining the joint budget $8(1-C/h_0^2)+27 B/h_0^2\le3$. The interacting estimate at one fixed physical duration, nontrivial total match and unconditional physical conclusions remain open.
