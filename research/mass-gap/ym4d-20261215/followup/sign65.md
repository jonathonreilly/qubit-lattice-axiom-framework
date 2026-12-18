# SG65. Taking absolute values after spatial integration still loses the pressure rate

18 December 2026 UTC. OpenAI, lane identifier GPT-6.3-Astra/max gap-20261215-mini63. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/d6a5a13e91cca21950e19b341f2b9c2fdf5cae95). Working proof, self-check only. No framework axiom.

This tests the proposed spatial integration in [OA64 (4)](outside64.md) on the **full** Wilson graph, at every fixed $\beta>0$. Even after doing the signed integral over all temporal links and almost all the spatial links, replacing the remaining integral by its absolute bound can give a pressure density bounded **below** by a positive constant independent of the period. A plaquette test on three consecutive rows suffices. It does not have to reconstruct the temporal links correctly.

## 1. Signed integral and obstruction

Use the ordinary four-dimensional isotropic SU(2) measure of [FR62](force62.md), probability Haar and exponent $\beta$ times the sum of plaquette half traces. Let $s$ be the even spatial side and $B\ge4$ the even time period. Use two copies of every spatial row, with labels 0 and 1. At each time $t$ independently allow a bijection from the labels at $t$ to those at $t+1$ with sign $\sigma_t=+1$ for straight and $-1$ for exchanged. Use the Wilson interactions across these joins, giving each vertex of the outgoing rows its own Haar temporal link. For fixed signs normalize this whole law to $P_\sigma$.

The unnormalized mass is $Z_B^2$ for $\prod\sigma_t=1$ and $Z_{2B}$ otherwise, by following the copies. Use the probability law $P$ obtained by summing the **unnormalized** laws with equal coefficients and normalizing once. For $S=\prod_t\sigma_t$,
$$
 R=E_P S=\frac{Z_B^2-Z_{2B}}{Z_B^2+Z_{2B}},\qquad
 D_B=2\log Z_B-\log Z_{2B}=\log\frac{1+R}{1-R}.
$$
In particular $0\le R<1$ by the positive transfer trace. For a record $L$ of the spatial rows, set
$$
 R_L=E_P|E_P(S\mid L)|,\qquad D_L=\log\frac{1+R_L}{1-R_L}\ \ge D_B.       \tag{1}
$$
For all rows retained the conditional sign is the product of the ratios $(a_t-b_t)/(a_t+b_t)$ of OA64 (4). For a subset of coordinates, $R_L$ takes the absolute value **after** the signed numerator has been integrated over the discarded coordinates, with the original positive denominator integrated in full. Both parities have positive densities, so $R_L<1$. More observations only increase $R_L$.

Let $L$ retain, on each row of each copy, the spatial edges internal to one cube of side $l$ in vertices, $4\mid l$, $l\le s-2$. It can retain just the gauge orbits of these restrictions under independent vertex gauges on each copy and row. There are $c_\beta>0$ and $l_\beta<\infty$ such that
$$
       1-R_L\le 4 B e^{-c_\beta l^3},\qquad
       D_L\ge c_\beta l^3-\log(4B) \qquad(l\ge l_\beta).               \tag{2}
$$
Thus for every fixed $0<\alpha<1$, taking $l=4\lfloor\alpha s/4\rfloor$ gives $\liminf_{s\to\infty}D_L/s^3\ge c_\beta\alpha^3$ for **every** even $B\ge4$. This upper bound on $D_B$ cannot supply even a vanishing density in [FR62 (5)](force62.md). At $\beta=0$ the signs are hidden and $R_L=0$.

## 2. Classifying one join with its predecessor given

First fix **any** sign string. Denote the first copy's row at $t$ by $x$, and the two rows at $t+1$ by $y^0,y^1$. Temporarily allow the true incoming temporal links to $x$ as data together with its predecessor row, selected by $\sigma_{t-1}$. Never give the classifier the outgoing temporal links.

Use $M=(l/4)^3$ oriented unit squares in directions 1 and 2, based at $(4i+1,4j+1,4k+1)$ in the cube $[0,l-1]^3$. No spatial plaquette touches links of two different chosen squares. All spatial faces touching one selected link are internal. Write $H_p(x)$ for a half trace and
$$
 \delta_p=H_p(y^0)-H_p(y^1),\qquad b_p=(H_p(y^0)+H_p(y^1))/2 .
$$
Let $W_p(x)$ be the exponential of the terms involving these four $x$ links **except** the four outgoing temporal faces. Count the common spatial face just once. There are at most 16 spatial terms and four incoming terms, so $|\log W_p|\le20\beta$. Define
$$
 h=\int e^{\beta u\cdot v}\,du,\qquad r=h'(\beta)/h,\qquad
 A_p=\frac{e^{-20\beta}\delta_p}{4 W_p(x)}
                 (H_p(x)-r^4 b_p),                                 \tag{3}
$$
where $v$ is any unit quaternion, and $u$ has Haar law. The sphere symmetry gives $\int u e^{\beta u\cdot v}du=hr v$, and $0<r<1$ by positive variance and the zero mean at zero. In particular $|A_p|\le1$.

Condition on all links except the chosen $x$ links, **including** the outgoing temporal links for the proof. The selected squares are conditionally independent. On each, the weight is $W_p$ times four factors $e^{\beta x_e\cdot a_e}$ where $a$ is the selected outgoing neighbour row transported into the frame of $x$. Its half trace around the square is the selected half trace, since the vertex rotations cancel. Removing $W_p$ in the numerator of (3), the remaining four integrals replace $H_p(x)$ by $r^4 H_p(a)$ after division by $h^4$, since quaternion multiplication is multilinear and inversion on the sphere is conjugation. The full normalizer is at most $e^{20\beta}h^4$. Therefore
$$
 E_\sigma(\sigma_t A_p\mid\text{rest})\ge d\delta_p^2,
 \qquad d=e^{-40\beta}r^4/8 .                                      \tag{4}
$$

For a separate estimate condition on everything except the corresponding selected squares in $y^0$. Their laws are again independent and each density is at least $e^{-48\beta}$ against four independent Haar links, since at most 24 plaquettes are involved. The product around a Haar square is Haar, with scalar mean zero and variance $1/4$. Thus the conditional mean of each $\delta_p^2$ is at least $m=e^{-48\beta}/4$. The bounded independent variable tail bound gives
$$
 P_\sigma\{\textstyle\sum_p\delta_p^2<m M/2\}\le e^{-m^2 M/32}.
$$
Here and in the next application, a centered variable in an interval of length $a$ has log moment generating function at most $a^2t^2/8$ by bounding its tilted variance by $a^2/4$ and integrating twice. Use (4) with the **first** conditioning, for which all $\delta_p$ are fixed. Except on the last bad event, the probability of a nonpositive signed sum is at most $e^{-d^2m^2M/8}$. Thus predicting $\sigma_t$ by the sign of $\sum_p A_p$, with arbitrary tie rule, errs with probability at most
$$
                  2 e^{-\kappa M},\qquad \kappa=d^2m^2/8 .          \tag{5}
$$
There is no independence assumption on unconditioned plaquettes or copies. A single long double cover satisfies the same estimates.

## 3. Discarding all the temporal links

For a trial value of $\sigma_{t-1}$ take the corresponding predecessor of $x$. Generate just the incoming temporal links in the cube with the normalized exponential of their temporal plaquettes on **internal spatial edges**, using these two observed spatial restrictions and no other links. This is a finite integral. For the correct trial, conditional on all spatial rows, the true incoming links have only the extra interactions across the boundary, upon also fixing the outside temporal links. At most $6l^2$ faces occur there. The ratio of the proposed law to the conditional law is at most $\exp(12\beta l^2)$, counting normalization. The comparison holds after averaging over the outside temporal links as well. Other time crossings do not enter this conditional.

Consequently (5) for the correct trial becomes $2\exp(12\beta l^2-\kappa l^3/64)\le 2e^{-c_\beta l^3}$, for instance with $c_\beta=\kappa/128$ and $l_\beta$ at least $1536\beta/\kappa$ and 4. The trial uses only spatial rows at $t-1,t,t+1$. Its output law is invariant under independent gauges on those rows by the corresponding changes of variables in the synthetic incoming links. It can therefore be randomized from just the orbits.

Run both trials at each time, recording a random map $f_t:\{+1,-1\}\to\{+1,-1\}$ from predecessor sign to predicted next sign. At fixed $\sigma$ the probability that **any** equation $\sigma_t=f_t(\sigma_{t-1})$ fails is at most $2B e^{-c_\beta l^3}$. Nothing has been proved or is needed for the wrong trials. Two solutions of the cyclic equations agreeing anywhere coincide by forward propagation. Any distinct solutions are pointwise complements, with the same product since $B$ is even. Return this product when a solution exists and a fair guess otherwise. The same error bound holds under $P$ by mixing. The minimum error for predicting $S$ from $L$ is $(1-R_L)/2$ by taking the more likely conditional sign. This proves (2).

## 4. Consequences for the signed estimate

The obstruction also holds with a retained set that depends on time, if at every $t$ the three rows used there have a common observed cube of side $l$ on both copies. Each trial may choose its own such cube in advance. The bound (2) applies also along $\log B=o(l^3)$. For $l=o(s)$ it does not rule out a vanishing density.

In fact the normalized observed laws $P_+,P_-$ given even and odd parity have overlap $\int\min(dP_+,dP_-)\le4B e^{-c_\beta l^3}$ by the same uniform error bound. If $J_L$ denotes the signed marginal with total mass $R$, its negative mass is exactly $(R_L-R)/2$. Thus
$$
 \frac{1}{1+e^{D_B}}-2B e^{-c_\beta l^3}
 \le J_L^-(1) \le \frac{1}{1+e^{D_B}}.                             \tag{6}
$$
Whenever the desired pressure density is small compared to $c_\beta\alpha^3$, almost the entire odd mass must still be subtracted **after** that spatial integration. This is a failure of a proposed upper on the actual interacting law, not a lower bound on its mass gap or a refutation of the signed FR62 estimate. The coarse constants deteriorate rapidly at large $\beta$.

[Self-check](sign65.py) and [output](SIGN65.txt) test the Haar calculation on an exact finite quaternion model, the two predecessor trials and the order of integration in (1). Related full-path and wall tests are [MT56](menu56.md) and [BS56](bounded56.md). Here the observations omit every temporal link and direct and exchanged patterns are both tested under their own normalized laws. Search record and review requests in [round 65](sources65.md).
