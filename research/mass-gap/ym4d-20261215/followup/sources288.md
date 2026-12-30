# SF288. A common permutation sign, and its cost under conditioning

30 December 2026 UTC. Follow-up to [the tensor reading](reading-openai.md), [the separate lifting reading](reading-alpoge.md), [AS283](assign283.md) and [RC287](sources287.md). Working derivation with [exact checks](sources288.py). No arithmetic premise or independent verification.

## 1. Two copies of one label

In [FD288 §1](fifth288.md) let $p$ be the entire normalized list and use its five independent circles. At the held tuple take two independent first-power assignments of probabilities $q_\pi$. The second moment of the conditional sign is a different reading under the following change of measure. Set $U=E R$. Then
$$
 U=120 h_5(p),\qquad E_{\rm sym}\theta^2=\frac{e_5(p)}{h_5(p)},\qquad
 dP_{\rm sym}=(R/U)dP .                                               \tag{1}
$$
Here $h_5$ is complete homogeneous of degree five. Indeed symmetrize the terminal labels in the integral of $R$. This replaces the squared determinant in FD288 by the squared permanent. The positive cycle sum equals $120 h_5(p)$ since a fixed multiset of indices of multiplicities $m_j$ has $120/\prod m_j!$ orderings, each preserved by $\prod m_j!$ permutations. Under the tilted law the product of the two signs has the mean in (1). To sample it exactly given kernel access, accept with probability $R/120$ before the two assignments, at most 120 expected sets of five independent roots since $R\ge1$. Each accepted root of the underlying ordinary proposal still pays the cost of FD288 §3. Reusing a single assignment gives one identically.

With $z_0=16/25$ the following **single conditional sign** test suffices for the neutral conclusion in FD288:
$$
 E_{\rm sym}\theta^2<
       \frac{z_0(1+z_0)}{56+35z_0+20z_0^2+10z_0^3+4z_0^4+z_0^5}.        \tag{2}
$$
Indeed at $4x\ge z_0$ use FD288's lower on $e_5$. Under the cap $1/(4+z_0)$ the largest possible $h_5$ is at the four full entries and the remainder. Moving mass to the larger entry increases every power sum, hence every positive cycle term. The displayed denominator is $h_5(1,1,1,1,z_0)$. At two slots with the ordinary [AH288](heat288.md) kernel the corresponding comparison is exact, $E_{\rm sym}\theta^2=(1-S_D)/(1+S_D)\le3/13$. The massless and hidden slow controls in FD288 and AH288 fail the respective tests. The gapped bit passes for sufficiently small fixed positive retention.

## 2. The full-length alternative

A separate estimate uses the independent periodic roots of [OC288](orbit288.md). Use $L=T^t$, $B=LD^2$ with either shift prior there, $Z=\operatorname{Tr}L$, and independent single rows $x,y$ of density $L(x,x)/Z$. Write $A(x)=B(x,x)/L(x,x)$. Then
$$
 V=\frac{B(x,x)B(y,y)-B(x,y)^2}{L(x,x)L(y,y)}\in[0,1],\quad
 EV=(EA)^2(1-S_D),\quad \operatorname{Var}V\le EV.                    \tag{3}
$$
Indeed $0\preceq B\preceq L$ with continuous kernels and the two-point Gram bound gives both inequalities. Integration gives the identity. Even before averaging, for independent transformations $g,h$ of prior $D^2$ the alternate odds $L(x,gy)L(y,hx)/(L(x,x)L(y,y))$ are at most one by diagonal invariance and Cauchy. This trades off full-length integrations for bounded odds. Exact marginalized kernels are still needed for (3).

The single-threshold strategy of OC288 (1a) has a sharp limitation. At $0<a\le1$, inversion gives $EU\ge2a\Pr(U\ge a)/(1+a^2)$ for those crossed half-arc odds by grouping inverse partners as there. The bound is sharp on a pair $a,1/a$ of masses proportional to $1,a^2$. To prove $EU\ge5/8$ from this alone requires $a\ge(8-\sqrt{39})/5>1/9$ and passing probability at least $5/8$. The fair bit of OC288 puts $81/200$ at $1/9$ and passes the actual purity test. It defeats **all** such choices at once. Retire this threshold as a necessary test and keep the joint comparison with the identity branch.

## 3. Exact source scope

* OpenAI, [Euclidean 48–103](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L48-L103) distinguishes a common triangle bit from three independent edge bits. [Arithmetic 6991–7060](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7060) gives the Gaussian cut formula on abelian subgroup supports. Equality of the two signs is the diagonal binary code with cut rank two. The unbiased character product instead uses both sign outcomes with their true conditional weights. This difference survives at every cost of replication in (1).
* [Adelic 391–452](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L391-L452) subtracts a global product inequality from the sum of local norm charges. [Simultaneous 993–1061](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L993-L1061) uses perspective convexity and one scale-one law to pass to first-order loss by monotone convergence for integral tensors. No compatible number-field model or height and divisibility bounds for these real Wilson entries are supplied.
* Continued [Dedekind 5940–6114](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5940-L6114). The height argument bounds the product of binomials by Vandermonde. At differentiability a common shift of facet intercepts uses the same near-optimal sectors for either sign of the shift, fixing the total share. At a decrease of the envelope the proof selects the minimizing clause after lowering and the maximizing facet before it. It needs local tag certificates on neighborhoods of the active sets. In FD288 (4) one common first crossing on a fixed tuple partitions the costs before using fresh batches. Separate unrestricted activations at every precision would not justify its variance sum. No local tag theorem is transferred.
* Separately, Levent Alpöge's [original outline](https://alpo.ge/remark.pdf#page=4), pp. 1, 3 n. 4 and 4 items 8–10, 12, 14–16, proposes order $\sqrt X$ iterated definite unitary theta lifts for multiplicity and a common Bessel period via seesaw. Norm, level, divisibility and Hecke averaging remain substantive. A common Wilson period gives no unconditional independence of assignments.
* December Alpöge–Anonymous–Claude [source inventory](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). In the unofficial mirror see [M40988](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L1-L33) on all finite sets versus a selected cutoff, [M29208](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L1-L71) on Frobenius shares and displacement, [M56340](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L316-L371) on nonnegative share multiplication and dropping the shares only in upper budgets before the scale comparison. Dropping $R$ from FD288 is safe for a lower, unsafe for the sought upper. No archive comparison, Lean replay or arithmetic scale input here.

**Decision.** Prefer OC288 for the full ordinary target, with both alternatives. Keep (2) for the signed route. Neither physical estimate nor an interacting total match is established.
