# UT192. Deterministic integration at a larger alphabet

26 December 2026 UTC. Working alternative to [MT192](mask192.md) on the same Wilson circles. Use the link count $M$ and $B=1+6\beta$ as there and $q=\log(eBM)$. For any fixed $A>0$ there is a positive cubature with
$$
 K\le C_A\left[q\min(B,\sqrt{Bq})\right]^3
$$
distinct nodes such that **every** fixed array of independent choices of left rotations of this rule, including all identities, gives
$$
                  |Q(t)-Q|\le (BM)^{-A}.                          \tag{1}
$$
The assertion is simultaneous for all choices of three distinct rows. It trades the smaller MT192 alphabet for direct integration of the entropy. There is no premise that a discretized action has reflection positivity.

## 1. Integrating the nonlinear term

Use $x=(\cos\alpha\cos b,\cos\alpha\sin b,\sin\alpha\cos c,\sin\alpha\sin c)$. Haar has independent uniform angles $b,c$ and density $\sin(2\alpha)$ on $[0,\pi/2]$. For trigonometric modes of maximum coordinate frequency at most $D$, take a positive rule exact on their real and imaginary parts by the finite convex hull argument of MT192. It costs $O((D+1)^3)$ nodes. Combine coincident images. The rule integrates the approximating polynomials in angle variables before merging, and integrates the original functions of $x$ identically after merging.

Take any mixture $f$ of the one-link densities in [HK192](heat192.md) with field lengths at most $B$. We claim one rule gives error at most $\eta=(BM)^{-A-5}$ on both $f$ and $f\log f$. This is uniform under fixed orthogonal transformations of the argument since they rotate the field vectors. Write
$$
 E_v=|v|-v\cdot x,\quad
 W=\int e^{|v|}/Z(|v|)\,d\mu(v)\le C B^{3/2},\qquad
 a=1+\log(W/f(x))\in[1,1+2B].
$$
The cap estimate is as in MT192. Under the posterior $\pi_x(dv)=e^{v\cdot x}d\mu(v)/(Z(|v|)f(x))$, $E_{\pi_x} e^{E_v}=e^{a-1}$.

Vary any one angular argument by a complex $z$, $|z|\le1$, and denote the new point by $x(z)$. The velocity is tangent of length at most one and the complex second derivative is bounded absolutely. The tangential projection of $v$ has squared length at most $2BE_v$. Hence
$$
 |v\cdot(x(z)-x)|\le C(\sqrt{BE_v}|z|+B|z|^2)
                 \le C c(1+E_v/a)\quad\text{if } |z|\le c/\sqrt{Ba}.
$$
For small absolute $c$, Jensen on the power $Cc/a$ of $e^{E_v}$ gives
$$
 |f(x(z))/f(x)-1|
       \le E_{\pi_x}\left(e^{Cc(1+E_v/a)}-1\right)
       \le e^{2Cc}-1<1/2 .
$$
On this disc take the logarithm real at the center. For either $g=f,f\log f$ its modulus after composition with $x(z)$ is bounded by $C W e^{1-a}(a+\log(eB))$. Consequently Cauchy's inequality bounds the order-$k$ pure angular derivatives, uniformly on the full real angular torus, by
$$
 C B^{3/2}(k+\log(eB))\, k!
               \big[C\min(B,\sqrt{Bk})\big]^k,\qquad k\ge4.        \tag{2}
$$
Indeed $e^{-a}a^{k/2}(a+\log(eB))$ is bounded by $(Ck)^{k/2}(k+\log(eB))$, and using $a\le1+2B$ gives the alternative bound.

Integrate by parts $k$ times in a largest frequency coordinate. Summing the absolute Fourier coefficients beyond $D$ costs at most $C D^{3-k}$ times (2), since the shell of maximum frequency $l$ has $O(l^2)$ terms. Choose $k=\lceil C_A q\rceil\ge4$, $D=\lceil C_* k\min(B,\sqrt{Bk})\rceil$ with $C_*$ sufficiently large absolute. The resulting bound is a fixed polynomial in $B,k$ times $2^{-k}$. Increasing $C_A$ gives uniform approximation to $\eta/2$, which proves the cubature claim by positivity.

## 2. Change one reference measure at a time

On any mixed lattice with some link references Haar and the others rotated discrete rules, use the actual Wilson density relative to the product reference. For a subset $S$ let $D_S$ be the divergence of the marginal from its product reference. Its log density has modulus at most $CBM$ by the total action oscillation. Compare two adjacent stages, changing just one Haar reference at $e$ to the rule.

For $e\notin S$, at fixed $S$ values the continuous density of link $e$ conditional on $S$ is a mixture as above. Indeed, first condition on every other link, even when they use discrete measures. The unnormalized marginal changes by a factor equal to the cubature mean of this conditional density, within $\eta$ of one. The total normalizer obeys the same bound. Thus the normalized marginal ratio is $1+O(\eta)$ and $D_S$ changes by at most $CBM\eta$.

For $e\in S$, apply this first to $S\setminus\{e\}$, and use the entropy chain rule. At fixed values of the other observed links let $f$ be the original conditional density of $e$, $L$ the cubature functional and $b=Lf$. The new conditional divergence is
$$
                       L(f\log f)/b-\log b .
$$
It differs from $\int f\log f$ by $O(B\eta)$ since $|b-1|\le\eta$ and $|\log f|\le2B$. Changing the averaging marginal costs the same order. This proves the previous $CBM\eta$ bound for every subset.

Finally $Q=D_{PYZ}+D_P-D_{PY}-D_{PZ}$ on either reference. Sum the four changes over $M$ links, increasing the accuracy exponent by an absolute constant if needed. This proves (1). The estimate makes no comparison between systems in which an occurrence of the same link is given a separate label. The required subcubic information bound for the finite labels and the prediction estimate are still open. No independent check.
