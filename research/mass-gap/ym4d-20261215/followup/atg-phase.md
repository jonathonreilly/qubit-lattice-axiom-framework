# An arithmetic bound for the two readings of a shifted torus

**Result.** In the sparse residue step (1673)–(1676) one can replace the two support bounds $p/128$ by strictly fewer than half the **nonzero** residues on each side. For symmetric allowed sets and primes $p\equiv3\pmod4$ one can allow strictly more than half. The latter threshold depends on the prime. Both boundaries below are sharp for the stated Fourier approximation problem. This improves a sufficient intermediate test and leaves the physical estimate open.

The tensor proposal was tested against the primary manuscript [OpenAI, *Arithmetic tensor geometry*, Part IV, especially “Choosing the trace multiplier”](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5151-L5414). That discussion separates control at different embeddings from the common denominator cost. Here a scalar integer built from all the conjugate differences suffices. The proof needs no tensor approximation theorem. The [December Wilson notebook](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md) already used a product of conjugates of a single difference in Lemmas 497 and 787. Using many differences together lets the exceptional sets be much larger.

## The arithmetic step

Let $p\ge5$ be prime, $N=p-1$, $\zeta=\exp(2\pi i/p)$. All indices in sums below are modulo $p$. Let $m_b$ be nonnegative integers with $\sum_b m_b\le r$, $r\ge1$. On the nonzero indices define
$$
 f(l)=\sum_b m_b\zeta^{b/l},\qquad H(a)=\sum_{l\ne0}f(l)\zeta^{-al}.
$$
Suppose that for a set $T$ of nonzero frequencies
$$
       |H(a)-H(a')|\le\delta\quad(a,a'\in T).                 \tag{A1}
$$
In particular an approximation to $f$ with uniform error $\eta$ by ordinary characters outside $T$ gives $\delta=2N\eta$. The difference test eliminates the missing term at $l=0$. All conjugates of $H(a)$ have absolute value at most $Nr$. Indeed the automorphism $\zeta\mapsto\zeta^u$ maps $H(a)$ to $H(u^2 a)$ by changing $l$ to $ul$ in the sum. Put $L=2Nr$.

**All primes.** If $|T|>N/2$, fewer than $N/2$ distinct nonzero $b$ occur, and $\delta<L^{-3}$, all $m_b$ with $b\ne0$ vanish.

At least one of the two square classes contains more than half its indices in $T$. Its $H$ values form a single Galois orbit, with each distinct value repeated equally often. Let $h$ be the number of distinct values. If $h\ge2$, more than half of these $h$ distinct algebraic integers lie in the cluster (A1). The product of the differences over all **ordered distinct** values is a nonzero rational integer, since it is integral and Galois invariant. At least a quarter of its factors have modulus at most $\delta$, by counting ordered pairs among $\lfloor h/2\rfloor+1$ values. The others are at most $L$. This gives modulus less than one. Therefore $H$ is constant on the whole class.

Set $f(0)$ equal to the negative of that constant. In the ordinary Fourier expansion of the extension at most $N/2$ nonzero frequencies remain. On $l\ne0$ we now have a linear relation among the constant, at most $N/2$ ordinary nonconstant columns and fewer than $N/2$ inverse nonconstant columns. These at most $N$ columns are independent by the Vandermonde argument of Lemma 490. In that argument the only size requirement is the total number of columns. Thus the nonconstant inverse coefficients vanish.

**Symmetric case.** Suppose $p\equiv3\pmod4$, $T=-T$, and at least one opposite pair $b,-b\ne0$ is missing from the inverse support. If the multiplicities are not symmetric, first replace $m_b$ by $m_b+m_{-b}$. This replaces $H(a)$ by $H(a)+H(-a)$, and doubles $r$, $L$ and $\delta$ in the test below. Vanishing after this replacement implies the desired original vanishing by nonnegativity. Write $d$ for the least prime divisor of $N/2$ and $q=|T|$. It suffices that
$$
 q>N/d,\qquad
 \delta<L^{-\gamma},\qquad
 \gamma=\frac{N(N-1)}{q(q-N/d)}.                              \tag{A2}
$$
Now $H(-a)=H(a)$. Since $-1$ is a nonsquare, the Galois action together with sign is transitive on all nonzero indices. The number of distinct values divides $N/2$ by equal multiplicities on one square class. If greater than one, each value occurs at most $N/d$ times among all $N$ indices. Take the product over all ordered pairs of indices with unequal values, including repetitions. Again this is a nonzero rational integer. At least $q(q-N/d)$ factors are small, among at most $N(N-1)$ factors. This contradicts (A2). Thus $H$ is constant on the nonzero indices. Extending at zero as above makes $f$ constant on the nonzero indices. Inverting the inverse-character expansion shows that all nonzero multiplicities are equal. The missing pair makes their common value zero.

If $q\ge (1/d+\theta)N$ then $\gamma\le\theta^{-2}$. For $p=2d+1$ with $d$ an odd prime, even $q=4$ works at higher precision. In that special case one can take $\gamma=d$ instead. Pick two indices of $T$ distinct up to sign. One conjugate difference of magnitude at most $\delta$ and its other at most $d-1$ conjugates suffice, since all values lie in the real cyclotomic field of degree $d$. Exact equality for two distinct sign classes forces constancy by the prime orbit size. The file [atg-phase.py](atg-phase.py) certifies the example $p=36893488147419104219>2^{65}$, above the lower prime threshold in §415 for $K=512$.

## From an interval of Wilson heat sums to integers

Use the notation of (1673), writing $v_0=A/p$ and $D$ for its accuracy parameter. Let $T$ be the complement of the ordinary support among nonzero frequencies. In the all-primes case impose the two half-support conditions above. In the symmetric case impose $T=-T$, the missing inverse pair, and $q>N/d$. For $h$ distinct rates among at most $r$ terms it suffices to have
$$
 D\ge C\big[h+(1+\gamma)\log(4pr)\big],                       \tag{A3}
$$
with an absolute $C$, taking $\gamma=3$ in the all-primes case. For each $v\in[v_0,2v_0]$ assume the uniform approximation of (1673) with error $e^{-100D}$ by ordinary characters outside $T$. Then
$$
           \sum_{b_j\ne0}e^{-v\nu_j}\le r e^{-4D}\qquad(v\ge v_0).
$$

Indeed take $m=\lceil32D\rceil$, $z_j=e^{-v_0\nu_j/m}$. By Lemma 496 of the notebook choose a common threshold $c\in[1/2,3/4]$ and a polynomial of degree $<h$ with $z_j^m P(z_j)=1_{z_j>c}$ and coefficient sum at most $2^m e^{C' h}$. Repeated nodes use the same value. Apply the frequency difference test at $v=v_0(1+i/m)$, $0\le i<h$, which belong to the interval by (A3). Combine these tests with the coefficients of $P$. This gives (A1) for the **integer counts of selected terms**, with
$$
 \delta\le 2N e^{-100D}2^m e^{C'h}\le e^{-40D}.
$$
The choice in (A3) absorbs even the doubling in the symmetric argument. Every selected frequency is therefore zero. Each unselected weight is at most $(3/4)^m\le e^{-4D}$. This proves the claim. Only the displayed finite set of time samples is needed for this step. The empty list is immediate.

In (1675), keep all other hypotheses and take each $S_i$ to include zero. One may now require $|S_i\setminus\{0\}|<N/2$ in all directions. Alternatively for $p\equiv3\pmod4$ take $S_i=-S_i$ and $|S_i\setminus\{0\}|\le(1-1/d-\theta)N$ at fixed $\theta>0$. The omissions and common pressure factor in Lemma 788 are unchanged. Apply (A3) since $h\le r$, $p\le C_1r$ and the existing $D\ge C_*r$ absorbs this cost, allowing dependence on $C_1,\theta$. This yields (1676) and the conditional conclusion of Proposition 791 under its original matching assumptions. For a **fixed** prime one can absorb (A2) with any strict slack into constants depending on that prime. In that case (1097) alone also gives a qualitative route by paying up to $p^2$ in energy, since a nonzero residue has a multiple in the missing set.

## Boundary cases and limitations

At half support let the inverse list consist of the nonzero squares, each once. Its sum on $l\ne0$ equals the ordinary sum over the squares because multiplying the square subgroup by $l$ or $l^{-1}$ gives the same coset. For the symmetric boundary take the subgroup $G$ of index $d$ in $\mathbb F_p^*$. It contains $-1$. Put $m_b=1_{b\in G}$. Multiplication of $l$ by $G$ preserves $f$, so $H$ is constant on every coset of $G$. Choose $T$ to be one coset other than $G$ and extend $f$ at zero as above. There is an exact ordinary representation off zero avoiding $T$, with inverse support also avoiding $T$. Here $q=N/d$. These are Fourier examples with unrestricted ordinary coefficients. Neither is asserted to satisfy all the Wilson crossing laws.

The real heat weights themselves have no supplied number field or height bounds. At a single time the argument works for rational weights after multiplying through by a common denominator and charging the resulting integer height in (A1)–(A2). Rounding arbitrary real weights to denominator $B$ can cost order $1/B$ per entry, which becomes order one after clearing denominators. The interval filter avoids that problem. This arithmetic comparison does not bound the Wilson tails, supply missing residues, reduce the later rank cost of Lemma 790, or strengthen the polynomial three-sum test, whose proof already has zero momentum on the leading group.
