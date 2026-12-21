# PC135. The sign cost of the two-circle purity test

21 December 2026 UTC. Same-family working proof on [CR135](critic135.md), [AD135](adaptive135.md) and [RM135](methods135.md). This is an observation bound on binary product transfers. It does not constrain direct Wilson integration.

## 1. The observation and the guarantee

Use $N$ binary sites per row with the strictly positive joint masses $F(x,y)=h(x)f_x(y)$ of CR135 §2 at each site. Thus $h=\operatorname{Bernoulli}(p)$, $f_x=(1-d)h+d\delta_x$ with unknown site parameters $1/4\le p\le3/4$ and $0\le d\le1/2$. Use the ordinary antipodal realizations given there at any fixed period $n\ge8$ divisible by four. In the swap experiment RM135 (4) draw the two first rows $X_1,X_2$ independently from their marginal. Supply the whole proposed path with the **exact** mixture distributions at all its prefixes. At a site with $X_1=x_1,X_2=x_2$, these distributions for both rows are
$$
 q=(f_{x_1}+f_{x_2})/2=(1-d)h+d(\delta_{x_1}+\delta_{x_2})/2 .
$$
Conditional on the first rows the proposed bits are independent with these laws. At either row and either chosen bit $u$ of that site allow requests for fresh signs of mean $\pm(f_{x_1}(u)-f_{x_2}(u))/(2q(u))$, using opposite signs on the two rows. No other access to the parameters, transfer or further histories is supplied.

Let $D=1-Z_{2n}/Z_n^2$ use the full product transfer at its own Perron normalization. Suppose for every instance the real report $Y$ satisfies
$$
                 E Y=D,\qquad E Y^2\le 2D+\eta,\qquad 0<\eta\le1.
$$
Then uniformly in $\eta$ and for all sufficiently large $N$,
$$
 \boxed{\quad \inf_{\text{adaptive procedures}}\ \sup_{\text{instances}}
                  E\,\#\text{signs}\ \asymp\ N\log(N/\eta).\quad}    \tag{1}
$$
For the upper use RM135 §§1–2 and its swap identity with one report per binary site in each second row, $L=2N$. No chart or field oracle is needed here.

## 2. Hidden sites that cross the purity threshold

On one site let $K$ be the matrix of entrywise square roots of $F$. Its squared eigenvalues sum to one. By the antipodal normalization the purity is $\operatorname{Tr}K^4$ and
$$
 1-\operatorname{Tr}K^4=2(\det K)^2,\qquad
 \det K=\frac{d p(1-p)}{\sqrt{F_{00}F_{11}}+\sqrt{F_{01}F_{10}}}
                \ge 2d p(1-p).
$$
The denominator is at most $1/2$ by the arithmetic mean bound. Thus the deficit is at least $9d^2/32$. Purities multiply.

Use the null prior of CR135 §2. At scale $r$ a power of two through $N^{1/5}$ choose **four times** as many sites, a uniform subset of size $4r$, and there use $d=1/(4\sqrt r)$ and the same independent uniform priors on $[1/3,2/3]$. The null has $D=0$. Every alternative has
$$
              D\ge 1-e^{-9/128}\ge9/137>88/2025.                  \tag{2}
$$
Hence the two priors give constant transcript separation by CR135 §2 and the moment bound. The same separation is required of any alarm distinguishing zero deficit from deficit at least $9/137$ with a fixed positive margin in probability.

Here are the changes needed to use both lower bounds. At fixed $x_1,x_2$, $q(1)=(1-d)p+d(x_1+x_2)/2$ stays in $[1/4,3/4]$. Relative to the null prior, the initial likelihood ratio on its image is
$$
            \frac{3 h(x_1)h(x_2)}{2(1-d) q(x_1)q(x_2)}\le2.
$$
For equal bits the common probability increases, and for unequal bits moving toward $1/2$ increases the product. Both proposed rows have identical conditional laws under the two priors once $q$ is given. Every sign bias has absolute value at most $2d=1/(2\sqrt r)$ since $q(u)\ge1/4$. Count all requests to either row at one site together.

Consequently the light-site likelihood product in CR135 §3 is bounded by $(4N^{1/4})^{|I\cap J|}$ with intersection of two $4r$-sets. The exponent in the squared distance bound is at most $64N^{-7/20}$. The heavy-site union bound uses $4r/N$ in place of $r/N$ and still has error $O(r^2/\sqrt N)$. This proves $\Omega(N\log^2 N)$ allocated signs if all counts are fixed before signs. With adaptive counts keep the truncation at $r$ signs per site. The initial and truncated overlap estimates of AD135 §1 cost $O(r/\sqrt N)$ in variation for $4r$ and $4r-1$ sites. The single-site block estimate AD135 (3) is unchanged since the bias bound is unchanged. Its union bound again uses $4r/N$, so AD135 (4) and the same dyadic sum give $\Omega(N\log N)$ actual signs. Both lower bounds hold already in expectation under the common null prior.

## 3. Small null second moment

Use AD135 §3's smooth prior $w$ on $[1/4,3/4]$, conditioning it to $[1/4+d,3/4-d]$ under a dense alternative of strength $d=1/(4\sqrt N)$ on every site. Then $D\ge c=1-e^{-9/512}>0$ on each alternative. The event $Y\ge c/2$ has probability at most $4\eta/c^2$ under the null and at least $c^2/12$ under the alternative. Indeed the expectation on this event under the alternative is at least $c/2$ and the second moment at most three.

The initial entropy comparison still costs $O(1)$. In AD135 §3 replace the affine map by $q(1)=(1-d)p+d(x_1+x_2)/2$, its Jacobian by $1-d$ and the bit probability ratio by $h(x_1)h(x_2)/(q(x_1)q(x_2))=1+O(d)$. The displacement is at most $d$, the image has distance at least $d/2$ from both outer endpoints for $d\le1/4$, and outside it the distance to the nearer endpoint is at most $2d$. Thus $|L-1|\le C d/\tau$ with the same distance $\tau$ as there. The proposed bits cancel conditionally. Each subsequent sign costs at most $4d^2$ in relative entropy because $q(u)\ge1/4$. The binary event and the same stopped entropy comparison imply
$$
    (c^2/12)\log(1/\eta)-O(1)\le4d^2 E_{\rm alt}\,\#\text{signs}.
$$
Together with §2 this proves (1). The lower bounds price one proposed path and its signs. They do not bound the number of fields needed by another observation scheme or show that the Wilson purity is high.

[Exact controls](purity-extension.py) compare the normalized purity and proposal law, suppressing a Jacobian or substituting a single source forecast as adverse tests.
