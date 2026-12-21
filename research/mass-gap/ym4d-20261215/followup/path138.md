# PH138. Motion of a spatial path in a hidden Wilson state

21 December 2026 UTC. Working proof, independent verification open. We obtain an area estimate for a temporal rectangle uniformly under the **square of a slow row state**. There is no spatial reflection assumption on that state.

## 1. One step under arbitrary equal end weights

Write $X,Y$ for two rows of unit quaternions, $X\cdot Y$ the real scalar product summed over links. For *any* finite nonzero positive measure $\nu$ on a row, use the pair law proportional to
$$
                    e^{\beta X\cdot Y}\nu(dX)\nu(dY).
$$
Let $B(X)$ multiply $a$ distinct link variables in any prescribed order, with optional quaternion conjugations. For $\beta\ge2$, $1\le a\le\sqrt\beta$,
$$
                    E|B(X)-B(Y)|^2\le C a/\beta.                    \tag{1}
$$
Triangle and scalar subgaussian estimates alone give a quadratic dependence on $a$. The constant in (1) is independent of $\nu$, dimension of the remaining row and any rarity of its support.

Put $\Delta=X-Y$, $M=(X+Y)/2$. Conditional on the pair take $G=\sqrt\beta(X+Y)+N$ for independent standard real Gaussian noise in all coordinates. With $Z(g)=\int e^{\sqrt\beta g\cdot X}\nu(dX)$ the density of $G$ is $p(g)\propto e^{-|g|^2/2}Z(g)^2$. Indeed the row norms are constant. Given $G$ the rows are conditionally independent with the common linear tilt. For any fixed real $v$,
$$
                   E e^{v\cdot\Delta}\le e^{|v|^2/(2\beta)}.         \tag{2}
$$
The numerator replaces $Z(g)^2$ by $Z(g+v/\sqrt\beta) Z(g-v/\sqrt\beta)$. Split the Gaussian density into the geometric mean of the two shifted densities times the displayed exponential and apply Cauchy.

For a polynomial vector $c(g)$ of zero divergence differentiation of the tilt gives
$$
 \nabla^2\log p=-I+2\beta\operatorname{Cov}(X\mid G),\qquad
 E(c(G)\cdot\Delta)^2
   \le \beta^{-1} E(|c|^2+\|Dc\|_{\rm HS}^2).                        \tag{3}
$$
In detail, the conditional second moment of the contrast is twice the tilted variance. Integrate $p\,c^t(\nabla^2\log p)c$. The score square enters with a minus sign. Twice integrating the term with $\nabla^2 p$ by parts leaves $\sum_{ij}\partial_i\partial_j(c_i c_j)=\operatorname{Tr}((Dc)^2)$ by zero divergence. The Hilbert–Schmidt square bounds it. The Gaussian tails with a linear exponential tilt justify these integrations at each fixed size.

Extend $B$ by the same real multilinear product off the spheres. For one real component set $c(g)$ equal to its gradient **in the input row**, evaluated at $g/(2\sqrt\beta)$. Each coordinate appears at most linearly, hence $\operatorname{div}_g c=0$. The bounds are
$$
 E|c|^2\le C a(1+1/\beta)^a,\qquad
 E\|Dc\|_{\rm HS}^2\le C(a^2/\beta)(1+1/\beta)^a.
$$
Each differentiation replaces a distinct factor by a unit basis element. Differentiation in $g$ also costs $1/(2\sqrt\beta)$. Given the rows the remaining factors are independent with squared mean norm at most $1+1/\beta$ each. The same independence and multilinearity give $E[c(G)\mid X,Y]=\nabla B_{\rm component}(M)$. Thus by conditional Jensen and (3), for every prefix $B_n$ of $n\le a$ factors,
$$
                 E|L_n|^2\le C n/\beta,\qquad L_n=DB_n(M)[\Delta].   \tag{4}
$$

Here is how to control the nonlinear remainder. In path order put $D_n=B_n(X)-B_n(M)$, $D_0=0$, using the corresponding conjugations on all input factors. Telescope to get exactly
$$
         D_n=\tfrac12 L_n+\tfrac12\sum_{i=1}^n
                    D_{i-1}\Delta_i M_{i+1}\cdots M_n .
$$
Set $d=4(2a\log 2+2\log\beta)/\beta$. Outside an event of probability at most $\beta^{-2}$, $\sum_{i=1}^a|\Delta_i|^2\le d$. Indeed average (2) over $v$ supported on the path with independent $N(0,\beta/2)$ coordinates to obtain $E\exp(\beta\sum_i|\Delta_i|^2/4)\le 2^{2a}$. On this single good event $A$, Cauchy and $|M_i|\le1$ give
$$
 E[1_A|D_n|^2]\le C a/\beta+(d/2)\sum_{i<n}E[1_A|D_i|^2].
$$
Iteration costs at most $(1+d/2)^a\le C$ in the stated range. Outside $A$, $|D_n|\le2$. Exchange the two rows and apply the triangle inequality to obtain (1).

## 2. Insert the actual Wilson action and a prior wait

Use [ST138 §2](stationary138.md)'s full stationary Wilson SU(2) transfer at finite spatial volume with both spatial half weights, probability Haar and the actual Perron division. Let $f$ be any real unit gauge-invariant stationary row vector and $\mathcal E_b=1-\langle f,P^b f\rangle$. Denote by $E_{f^2}$ expectation on the ordinary stationary cylinder tilted by $f(X_0)^2$ alone. Close the given spatial path at times 0 and $b$ using both temporal lines. Let $h_b=1-\operatorname{ReTr}U_{\rm loop}/2$. Then
$$
 \boxed{\qquad
 E_{f^2}h_b\ \le\ C ba/\beta + b\mathcal E_1+\mathcal E_b
                     \ \le\ C ba/\beta+2b\mathcal E_1 .
 \qquad}                                                           \tag{5}
$$
This includes a hidden eigenstate at $\lambda$ with $\mathcal E_1=1-\lambda$. Replacing any nonvanishing $P^j f$ by its unit normalization gives the same bound with its own loss, at arbitrary prior wait. The loss cannot increase, since reweighting the spectral law by $x^{2j}$ decreases the expectation of $1-x$ on $[0,1]$.

For clarity gauge the time links to one on this open time interval. With $w=\psi f$ a Haar-unit row vector let $D_*=T/\rho$ act **before** gauge projection, also on each quaternion component. It is a positive semidefinite contraction by ST138 §2. All temporal integrations are recovered by the changes of spatial variables because the end vectors are invariant and the time lines in the loop transform with the path. Thus
$$
 E[f(X_0)f(X_b)h_b]=\langle w,D_*^b w\rangle
                          -\langle Bw,D_*^b Bw\rangle.              \tag{6}
$$
For $b=1$ the absolute value is bounded by (1) applied to $\nu(dX)=|w(X)|e^{-\beta S(X)/2}dX$ times $\langle |w|,D_*|w|\rangle/2\le1/2$. This uses $h_1=|B(X)-B(Y)|^2/2$ in temporal gauge. For general $b$, $\|Bw\|=1$ and $1-x^b\le b(1-x)$ give
$$
 1-\langle Bw,D_*^b Bw\rangle\le b(\mathcal E_1+C a/\beta).
$$
Time reversal gives equal expectations with either squared endpoint. Hence the correction to (6) is $\frac12 E[(f(X_0)-f(X_b))^2 h_b]\le2\mathcal E_b$. Retaining $-\mathcal E_b$ in (6) yields (5).

## 3. What is and is not controlled

For $\beta\to\infty$, $a\le\sqrt\beta$, $ab=o(\beta)$ and $b\mathcal E_1=o(1)$ the actual path moves by a vanishing second norm in temporal gauge, with constants uniform in the spatial size. No division by the number of links or replication of rare events enters. This does not give (5) for a purely spatial rectangle under $f^2$. Rotating time into space also rotates the unknown squared weight. At $b$ of order the physical inverse spacing $m$ with $\beta\ll m$, even $a=1$ exceeds the useful window. A slow independent sign absent from all tested paths can preserve (5), both for its normalized eigenvector and after waiting, while changing the edge. No fixed physical contraction follows.

The common weight in (1) matters. Opposite point masses at $1,-1$ give squared chord four at a single link for every $\beta$. Repeating one link $a$ times also defeats linear cost. Take equal atoms $\exp(\pm\mathbf i/a)$ and $\beta=a^2$. Under the same-weight pair the unequal probability tends to $1/(1+e^2)$, and the repeated path has squared chord $4\sin^2(1)$ on that event. Distinct factors are what make (3) apply to the path gradient. For the common weight case a product of two independent *pairs* estimates a square of a mean. Reusing one pair estimates its second moment. The pair tilt is an exact identity, with no efficient sampler claimed.

Compare the colored insertion in [W10 (W10.6)](ward10.md), whose exchange of axes uses the original periodic law. For differentiation of a Gaussian tilt compare Alex Dytso, H. Vincent Poor and Shlomo Shamai [Theorem 1, (16)–(19) and Proposition 1](https://arxiv.org/pdf/2104.01883#page=5). Here the row is bounded at each fixed cutoff, and (3) follows by direct differentiation with the squared normalizer. The shared-source issue in ST138 is different here. Independent conditional rows require the **same** Gaussian midpoint. Main and open PR searches for Wilson colored path transfer and Gaussian midpoint returned no inputs. [Rational tests](path138.py) cover the ordered telescoping, the two endpoint corrections and adverse controls. The outstanding target is the upper on the complete stationary record correlation at a physical separation, uniformly over growing physical sides.
