# CR135. The cost of fixing all sign counts before seeing signs

21 December 2026 UTC. Working argument at 63af7932c on the observation model of [ST134 §4](stopped134.md) and [AL134](alarms134.md). The controls below are binary product transfers. No Wilson estimate or independent verification.

## 1. A lower bound with free proposals

Observe one ordinary pair of antipodal rows, with $N$ binary sites in each row. At each of the realized prefixes supply the exact proposal distribution $q_i=(f_i+h_i)/2$ for free. The forecasts $f_i,h_i$ with and without the first row are hidden. Given these observations, choose the numbers $k_i$ of posterior signs to request at the sites. Allow arbitrary joint randomization. Fix the counts **before** seeing any signs. Within these budgets even the next site and either proposed bit $u$ can be chosen using earlier signs. Each response is an independent fresh draw conditional on the query and history, with mean
$$
 a_i(u)=(f_i(u)-h_i(u))/(2q_i(u)).
$$
The underlying transfer and evaluations at other histories are unavailable. Write $v_i=\sum_u q_i(u)a_i(u)^2$, $C=E[1\wedge\sum_i v_i]$ and $S=E[1-\prod_i(1-v_i)]$, with expectation on that transfer's ordinary pair.

Either of the following guarantees, uniformly over the product transfers in §2, forces
$$
 \boxed{\quad \sup_{\text{null transfers}} E\sum_i k_i
                            \ \gtrsim\ N\log^2 N .\quad}             \tag{1}
$$

* An alarm obeys [AL134 (1)](alarms134.md) at $\epsilon=10^{-5}$.
* A real report has expectation $S$ and uniformly bounded second moment.

The implicit constant in the second case may depend on that bound. Thus for fixed tolerance the order in AL134 (3) is sharp for budgets fixed this way. The same lower bound applies to an estimator conditionally unbiased for the product loss at the given history with the stated second moment. If early stopping is allowed, (1) charges the **allocated** counts. It places no such bound on the number actually consumed after stopping, or on adaptive reallocation.

## 2. Hidden sites on ordinary histories

Independently over sites use the pair law
$$
 P(X=x,Y=y)=h(x)f_x(y),\qquad h=\operatorname{Bernoulli}(p),
 \qquad f_x=(1-d)h+d\,\delta_x .
$$
Here $1/4\le p\le 3/4$ and $0\le d\le1/2$. This is symmetric, strictly positive and has determinant $d p(1-p)\ge0$. The matrix $K$ of entrywise square roots therefore also has nonnegative determinant and is positive semidefinite. For any fixed period $n$ divisible by four the spectral power $K^{2/n}$ has positive entries by linear interpolation of this increasing power on its two distinct eigenvalues. Normalize by the Perron top and tensor over sites. The normalized kernel square at the antipodes gives the claimed product law since $\sum_{x,y}K(x,y)^2=1$ on each factor. All these forecasts are independent of the preceding second-row bits.

At the null set $d=0$ everywhere and draw the hidden $p$'s independently uniformly on $[1/4,3/4]$. For the alternative choose a uniform subset $I$ of $r$ sites, with $r$ a power of two through $N^{1/5}$. At each site of $I$ take $d=1/(2\sqrt r)$ and draw $p$ independently uniformly on $[1/3,2/3]$. Elsewhere use the null. These priors randomize the test instance once, outside the history and query experiment.

For an active site abbreviate $h_x=h(x)$ and $q_x=q(x)=h_x+d(1-h_x)/2$ at the observed $X=x$. Then
$$
 |a(u)|\le d,\qquad
 v=\frac{d^2(1-h_x)^2}{4 q_x(1-q_x)}\ge d^2/9 .
$$
Indeed at $u=x$ use $q_x\ge h_x\ge1/3$ and at the other bit the magnitude is $d/(2-d)$. Every alternative therefore has $C\ge1/36$ and $S\ge1-e^{-1/36}$. The null values vanish. Both guarantees in §1 give a constant separation in total variation of the full transcript laws under the two priors, uniformly in $r$. For the report $W$ use
$$
 |E_P W-E_Q W|^2\le 2\|P-Q\|_{\rm TV}(E_P W^2+E_Q W^2),
$$
by Cauchy with the absolute difference of the measures. Total variation here is the supremum over events.

It is essential to account for the information in the exact proposals. Under the null the observed $q(1)$ is uniform on $[1/4,3/4]$, with pair density $2q(x)q(y)$ including this coordinate. Under the active prior $q(1)=(1-d/2)p+(d/2)x$ lies in that same interval. Its joint density with $x,y$ is $3h(x)f_x(y)/(1-d/2)$ on the corresponding image and zero outside. Hence the initial likelihood ratio $L_i$ for one active site is at most four, using $h(x)\le q(x)$ and $f_x(y)\le2q(y)$. Given the type and initial observations the parameter is determined. At a known common marginal $h$, by contrast, the exact proposals alone would reveal $f$.

## 3. What a single scale costs

For two independent uniform $r$-subsets $I,J$ and $b\ge1$,
$$
 E b^{|I\cap J|}\le\exp((b-1)r^2/N).                               \tag{2}
$$
Expand the product of $1+(b-1)1_{i\in J}$ over $i\in I$. A fixed $j$-subset is included with probability at most $(r/N)^j$.

Call a site heavy when $k_i\ge r\log N$ and let $H$ be this random set. First modify the alternative to answer at all heavy sites by independent fair signs, leaving the initial observations and counts untouched. For two possible active sets, the product of their transcript likelihood ratios under the null has expectation at most
$$
                 [4(1+d^2)^{r\log N}]^{|I\cap J|}.
$$
Indeed the initial product has expectation at most $4^{|I\cap J|}$ by independence and $E_0 L_i=1$. Conditional on the initial observations and budget randomization, the next sign $\sigma$ contributes factors $1+\sigma a$ under each active hypothesis using that light site. The expected product of the factors is one unless both are active there, when it is at most $1+d^2$. Divide the running product by $1+d^2$ for each such joint query to obtain a nonnegative supermartingale. At most $r\log N$ joint queries per intersection site occur. This proves the bound even with proposal choices depending on earlier answers.

Since $4(1+d^2)^{r\log N}\le4N^{1/4}$, (2) bounds the modified mixture's squared likelihood distance $E_0(L-1)^2$ by
$$
                     \exp(4 N^{-7/20})-1=o(1).
$$
It follows by Cauchy that its total variation from the null tends to zero.

Couple the two alternatives until a heavy active site is queried. For the initial data let $L_{-i}$ denote the likelihood ratio averaged over uniform subsets of size $r-1$ off site $i$. Again by (2),
$$
 E_0(L_{-i}-1)^2\le\exp(3(r-1)^2/(N-1))-1=O(r^2/N).
$$
Under the unmodified alternative the chance of any heavy active site is at most
$$
 \frac rN\sum_i E_0[1_{i\in H}L_i L_{-i}]
 \le \frac{4r}{N} E_0|H|+O(r^2/\sqrt N) .
$$
This is a union bound under the true prior followed by $L_i\le4$ and Cauchy. In particular the counts need not be independent of the observed pair or proposals. The error vanishes uniformly over these $r$. Constant separation thus requires $E_0|H|\gtrsim N/r$ at every scale.

Finally the **same** null prior and procedure occur at every scale. At each site $\sum_{r:\,r\log N\le k_i} r\log N\le2k_i$ by dyadic summation. Summing the necessary budgets over the order $\log N$ scales gives (1), even in mean under that single null prior.

[Exact controls](critic135.py) test the likelihood with its Jacobian, subset overlap, adaptive choice of proposed bits and the dyadic budget count. The argument prices hidden forecasts on one ordinary history. It gives no lower bound for an implementation with access to Wilson staples, unrestricted conditional fields or additional histories.
