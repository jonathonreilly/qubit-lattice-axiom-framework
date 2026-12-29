# CO260. A finite row patch can miss the whole prediction despite a uniform physical gap

29 December 2026 UTC. Same-family working argument. [Finite checks](obstruction260.py). The counterexample is a six-state hidden Markov chain. It tests an inference suggested by the Wilson problem, without realizing the Wilson interaction or its space-time symmetries.

## 1. The step at issue

On a stationary finite Wilson cylinder an interval reading $F$ at positive time can be projected to $h=E[F\mid Y]$ on the entire row $Y$ at time zero. Reflected norm is the second norm of $h$, by independence of the halves given $Y$. The row function has raw second norm at most that of $F$. Even for a local $F$, using a theorem for **local** row functions would require an argument such as
$$
 \lim_{L\to\infty}\limsup_{m\to\infty}\limsup_{s\to\infty}
 \sup_{\|F\|_2\le1}
 \|h-E[F\mid Y_{[-Lm,Lm]^3}]\|_2=0                                  \tag{1}
$$
at fixed physical support and buffer, with $m$ the inverse spacing and $s$ the spatial side. In (1) one may instead ask for the error after a further fixed positive-time contraction. That weaker statement may suffice. The simple argument that the spatial transfer has a gap, so its conditional prediction is local, fails already in one spatial direction.

## 2. The two lifts of a residue

Use a stationary chain $X_i$ on $\mathbb Z/6$, with uniform law and lazy walk $P$ of step probabilities $1/4,1/2,1/4$ at $-1,0,1$. Observe $X_i\bmod 3$ at every site, and independently reveal $X_i$ instead with probability $a>0$, tagging which type of report was made. Let $Q_r$ be conditional expectation given the reports on $[-r,r]$, and $Q_\infty$ that given the entire line. Put $f(x)=\sqrt2\cos(\pi x/3)$, of mean zero and norm one.

A single disclosure in the window determines $X_0$, since consecutive residues give the unique allowed step. With no disclosure, translation of the whole trajectory by three preserves its probability and the observed data and negates $f$. Thus
$$
 \|Q_\infty f(X_0)-Q_r f(X_0)\|_2^2=(1-a)^{2r+1}.                    \tag{2}
$$
Indeed the infinite line contains a disclosure almost surely, independently of the signal. The lazy walk has spectrum $1,3/4,3/4,1/4,1/4,0$ by its six Fourier characters. Its gap is fixed even as $a$ decreases to zero.

## 3. Strict positivity and a fixed physical rate

For integers $m\ge2$ take $a=m^{-2}$, $\delta=m^{-5}$ and
$$
 K_m=(1-\delta)((1-1/m)I+P/m)+\delta\Pi ,
$$
where $\Pi$ redraws uniformly. Independently at each site replace the report with probability $\delta$ by a uniform draw from the nine tagged symbols. All transitions and emissions are strictly positive. $K_m$ is reversible and positive definite. Its largest nonconstant eigenvalue is $\lambda_m=(1-\delta)(1-1/(4m))$ with eigenfunction $f$, so $-m\log\lambda_m\to1/4$. In particular the centered norm ratio over a further $t$ steps is at most $\lambda_m^t$ after **any** earlier wait with nonzero denominator, with equality on $f$. The trace of any positive integer power is at most six.

For $r=\lfloor Lm\rfloor$ with $L$ fixed, adjoining the independent disclosure flags before replacement can only increase the prediction norm. On the event of no disclosure the symmetry by three still holds, even with report noise. Conditional Jensen on the remaining event gives
$$
 \|Q_r f(X_0)\|_2^2\le 1-(1-a)^{2r+1}\le (2r+1)a .
$$
For $b=m^3$, use the old decoder on $[-b,b]$, with output zero on missing disclosures or inconsistencies. It is correct if there is an original disclosure, no report replacement and no redraw in the $2b$ steps. The square of any error is at most eight. Optimality of conditional expectation therefore gives
$$
 \|f(X_0)-Q_\infty f(X_0)\|_2^2\le
 8\big((1-a)^{2b+1}+(4b+1)\delta\big)=o(1).
$$
Consequently the analogue of (1) for this single bounded $f$ has limit **one**. The conclusion also holds taking ordinary periodic line lengths to infinity first. For fixed $m$ both estimates use just finite windows and the full report contains the larger one.

These estimates even leave a nonzero error if the residual is projected back to functions of the central signal state and then evolved by $K_m^{\lfloor mT\rfloor}$. Indeed before evolution that projection differs from $f$ by $o(1)$ in second norm, so the resulting norm tends to $e^{-T/4}$ for fixed $T>0$. This last evolution is on the hidden chain. It is not a Wilson time transfer.

**Decision.** Do not infer (1) from unconditional mixing, finite heat and pointwise positivity. Test the Wilson posterior after the additional buffer, retaining the full conditioning. This example neither disproves the Wilson estimate nor excludes another proof of separability for the larger space of [MC239](match239.md).

**Comparison.** Read Ramon van Handel, [The stability of conditional Markov processes and Markov chains in random environments](https://projecteuclid.org/journals/annals-of-probability/volume-37/issue-5/The-stability-of-conditional-Markov-processes-and-Markov-chains-in/10.1214/08-AOP448.pdf), Theorem 4.2 and §4.4. Its exchange of tail operations for a fixed model under the stated assumptions is a different order from the uniform question (1). No filtering theorem is needed for (2). Compared [MA62 §5](match62.md) on directed slab exits and [SG194 §2](sg194.md) on whole-row prediction. Default-branch code searches on Wilson conditional filters and six-cycle posteriors gave no matches. Open-PR results included the open-gate project and broader consolidations. No novelty claim.
