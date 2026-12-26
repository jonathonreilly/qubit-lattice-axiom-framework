# MT192. A finite label at every Wilson link, keeping the conditional information

26 December 2026 UTC. Working estimate on the original [IP191](offset191.md) circles. This is the independent-digit construction discussed in the [reading record](reading-openai.md) applied to **all** links at once. The cost of disclosing the continuous parts, including every temporal link, can be made smaller than any inverse power. The remaining finite labels can still transmit a massless signal. No physical rate or matched construction is assumed.

## 1. The bound

Use the ordinary pure isotropic four-dimensional SU(2) action with probability Haar, exponent $\beta$ times the sum of real plaquette half traces, spatial side $s$ even at least 8 and time $2j\ge32$. Write $M=8js^3$ for the number of links, $N=3s^3$ for a spatial row and $B=1+6\beta$. Take the pin $P=X_0$, $Y=X_r$, $Z=X_{r+g}$ at distinct times as in IP191. On the row law of the actual transfer (both spatial halves, temporal integration, gauge projection and its own Perron divisor),
$$
 Q=I(Y;Z\mid P)=(b_g-b_{r+g})-(b_{2j-r}-b_{2j}).
$$
We estimate this difference directly.

Choose an integer $D\ge1$. Use one positive cubature $(a_k,\omega_k)$ on unit quaternions exact on real polynomials through degree $D$, with $K\le C(D+1)^3$ nodes, weights summing to one. For **independent Haar** tags $t_e$, define a finite tensor contraction with one common index $k_e$ at all occurrences of link $e$. Give its joint table weights
$$
          \prod_e\omega_{k_e}\ \prod_p\exp\big(\beta\,\operatorname{Re}U_p\big),
          \qquad U_e=t_e a_{k_e}.
$$
Reverse by inversion of the entire $U_e$. Normalize the table by its own sum at this tag array. Write $Q(t)$ for the conditional information of its two label rows given its pin row. With an absolute constant $C_0$ put
$$
 \epsilon=C_0 B^{3/2}\exp\{-D\,\operatorname{arsinh}(D/B)
                                      +\sqrt{B^2+D^2}-B\}.
$$
Then, in nats,
$$
 \boxed{\quad
 \left|Q-\int Q(t)\,\prod_e dt_e\right|
 \le M\epsilon^2+N\log K\,\min(1,\sqrt{M/2}\,\epsilon).
 \quad}                                                            \tag{1}
$$
In particular **all cuts on the same circle** have the stated absolute accuracy using the same random tensors. This concerns integrals, not a simultaneous high-probability assertion at one tag array. For any fixed $A>0$ accuracy $(BM)^{-A}$ follows with
$$
 q=\log(eBM),\qquad
 D=\lceil C_A(\sqrt{B q}+q/\log(e+q/B))\rceil.                       \tag{2}
$$
Indeed the positive rate in the exponential is $\int_0^D\operatorname{arsinh}(u/B)\,du$, bounded below by $(D/2)\operatorname{arsinh}(D/(2B))$. Split at $q=B$ to get an arbitrarily large multiple of $q$ by increasing $C_A$. In the range $\beta=O(\log M)$ this uses $O_A((1+\log M)^3)$ choices per link, with constants also depending on the running bound. For any running use (2). There is no comparison of an unnormalized lattice partition with an exponentially small survival probability.

## 2. How to disclose the tags

Such cubature follows by taking the vector of restricted monomials, using $x_4^2=1-x_1^2-x_2^2-x_3^2$ to reduce to $O((D+1)^3)$ coordinates. The Haar average lies in the convex hull of the compact image. Affine dependence removes redundant points until at most one more than the dimension remains.

On the **original** Wilson sample, independently draw $k_e$ with law $\omega$ and disclose $t_e=U_e a_{k_e}^{-1}$. One new private index per link suffices. Given all other links, the density of the remaining link against Haar is
$$
      f(x)=\exp(\kappa v\cdot x)/Z(\kappa),\qquad
      0\le\kappa\le 6\beta,\quad |v|=1,
$$
since the six incident faces are linear in its four coordinates. A cap of radius $(1+\kappa)^{-1/2}$ gives $Z(\kappa)\ge c e^\kappa/(1+\kappa)^{3/2}$. For independent Poisson variables of means $\kappa/2$, let $S$ be their difference. The Chebyshev expansion of $\exp(\kappa(u-1))$ is $E T_{|S|}(u)$ on $[-1,1]$, from the characteristic function at $\arccos u$. Truncation at $D$ costs at most $\Pr(|S|>D)$. Exponential Markov at $\operatorname{arsinh}(D/B)$ gives twice the exponential in (1)'s definition of $\epsilon$. Right multiplication by a fixed quaternion is orthogonal, as is left multiplication. Cubature and the uniform approximation therefore give
$$
              \left|\sum_k\omega_k f(t a_k)-1\right|\le\epsilon       \tag{3}
$$
uniformly in **every** configuration of other links and $t$. This also holds for any mixture of the conditional densities. Thus given any data made from the other links with independent coins, this tag has divergence to Haar at most $\epsilon^2$, by $\log u\le u-1$. No estimate of $f$ from below is required.

Write $T$ for all tags, $\nu$ for their actual joint law. Its divergence to product Haar is at most $M\epsilon^2$ by the entropy chain. Haar invariance gives the finite table above as the conditional law of all labels given $T=t$. In particular the conditional information of $Y,Z$ given $P,T$ is $\int Q(t)\,d\nu(t)$ since each row can be recovered from its labels and tags, and conversely for distinct nodes.

Add the tags to the conditioning **one at a time**. A pin tag changes no information. A tag $t_e$ of $Y$ decreases it by $I(t_e;Z\mid P,T_{\rm old})\le\epsilon^2$ by conditional independence given $Y$ and the independent coin. Interchange $Y,Z$ for a tag of $Z$. For any other link the change is
$$
 I(t_e;Z\mid P,T_{\rm old},Y)-I(t_e;Z\mid P,T_{\rm old}).
$$
Both terms belong to $[0,\epsilon^2]$ by (3), since the mean divergence to Haar pays for every additional disclosure of other-link data. This proves the first error in (1). Now $0\le Q(t)\le N\log K$ and Pinsker proves the second. If tagging only the three rows, retain all other integrals in the table, replace $M$ by $3N$ in the error and the first error is one-sided. No prefix is refreshed or dropped. In either version the subtraction in $Q$ is retained.

A tagged table by itself need not have gauge invariance, time reflection or positive transfer. Use **only** (1) to return to IP191 before making any spectral inference. In particular, replacing all occurrences of a link by independently tagged entries is invalid. Even two identical copies of one fair sign masked by independent private fair signs have zero label information when the tags are discarded, but $\log 2$ when the tags are known. Reusing a single masking sign at two sites can instead reveal their product in the tags. The bound (3) for one fresh link given the rest is then unavailable.

## 3. What is saved, and what survives

At $j/m\sim C_*\log L$, $s=mL$, the target is
$$
       \int Q(t)\,\prod dt_e \le L^{\delta+o(1)},\qquad \delta<3.      \tag{4}
$$
The integrand is finite and nonnegative. For any one ordering of each of the two full label rows it is the sum of the pair informations conditional on the pin labels and **both previous lists**, by the chain rule twice. Thus even a bound for almost all individual terms needs a price for the exceptional links. The trivial capacity $N\log K$ does not give (4). Independent tensor replicas with fresh tags multiply the normalization and add the information and the leakage charges. At common fixed tags information adds for conditionally independent tables. One may then sum the separate bounds (1) after averaging. A diagonal repetition of one tag array is singular to independent product Haar. With exact table evaluation, $R$ independent Haar arrays give an unbiased estimate of (4)'s left side $q_*$ with variance at most $N\log K\,q_*/R$. For $q_*>0$, $R\ge N\log K/(\eta u^2 q_*)$ suffices for relative error $u$ with failure at most $\eta$. This does not pay for the finite contractions. The sign list in IP191 still uses one original path, and its prediction and totality conditions remain.

**Massless discrimination after masking.** In the zero-mode-deleted lattice Gaussian field of IP191 §3 use independent real modes in the shell $1\le j\omega\le2$, $r=\lfloor j/4\rfloor$, $g=\lfloor j/2\rfloor$. Normalize each of its three row coordinates to variance one. The conditional information per mode is at least $c>0$ there. The three-coordinate covariance matrices have smallest eigenvalue uniformly positive for large $j$. Indeed the three cyclic oscillator arc lengths times $\omega$ stay in a compact subset of $(0,\infty)$ and each two-end quadratic form from [RC190 §3](relative190.md) has eigenvalues proportional to $\tanh(a/2)$ and $\coth(a/2)$ at scaled length $a$, bounded above and below after normalization.

Write the coordinates as $h k+t$ with integer $k$ and $0\le t<h$. Even given the other two coordinates the tag density relative to uniform differs from one by at most $2\sum_{n\ge1}\exp(-c' n^2/h^2)$ by the Gaussian Fourier coefficients, since the conditional variance is uniformly positive. The same conditioning calculation, before replacing the tag law, leaves at least $c/2$ per mode for fixed small $h$. One may retain the exact pin and truncate the two other integer labels to a finite alphabet with an overflow symbol, losing at most the sum of the two tail entropies by the chain rule. The tails vanish uniformly by the unit Gaussian marginals. Even these finite readings at the actual tags cost $\gtrsim (s/j)^3=L^{3-o(1)}$. This tests the masking mechanism on independent modes, without identifying them with Wilson links. Independent massive bits with a trivial tag pass by [RC190 §3](relative190.md). A static bit has zero conditional cost. [CP192](code192.md) also leaves genuine positive slow states when prediction fails.

Relative to [FR138](finite138.md) the statement covers the actual three-row log information, uniformly even at the conditional step (3), with no coarse reconstruction or phase inputs. It uses more links and random tags. Compare M. Asaduzzaman, Y. Meurice, S. Catterall, G. Can Toga and R. Sakai, [equations (12)–(13), pp. 7–8](https://arxiv.org/pdf/2312.16167#page=7), on quadrature for a two-dimensional gauge tensor. We use no Tucker truncation or numerical error premise. The [diagnostic](mask192.py) checks the conditional comparison and failure under correlated masks. The next step is a subcubic bound for the **label dependence**, including histories completing small cycles. Neither the finite alphabet nor the small continuous disclosure charge gives it. No independent verification.
