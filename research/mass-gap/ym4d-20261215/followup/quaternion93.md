# QP93. All four coordinates from a common Gaussian reading

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof on 780a7c58b. Independent verification open.

Use the ordinary four-dimensional isotropic SU(2) Wilson torus, probability Haar, log weight $\beta$ times each plaquette half trace, $0<\beta<\infty$ fixed, even spatial side $s\ge8$, time period $4d$, $d\ge2$. Use both opposite pins $J=(X,Z)$ at times $0,2d$, $n=6s^3$ pin links. Given $J$ the two open arcs $A,C$ are iid in reflected coordinates. In each temporal plaquette meeting a pin write the half trace as $x_i\cdot q_i$ in real quaternion coordinates with $x_i$ the pin link and $q_i$ the transported adjacent link on $A$. Thus $q$ uses no pin links. The half force $a$ in invariant orthonormal frames is the gradient in $J$ of the sum of the temporal log weights on that side plus half the spatial log weights at the pins. In particular
$$
      a=b(J)+L(J)q,\qquad L_i(J)v=\beta((e_k x_i)\cdot v)_{k=1}^3
$$
with the three imaginary units $e_k$. Use $c$ for the reflected half force, $m=E[a\mid J]$, $\Sigma=\operatorname{Cov}(a\mid J)$. Norms below are squared by summing **all** real components or matrix entries, taking expectation and dividing by $n$. All comparisons are uniform in both sizes.

Allow a record $G$ of the first open arc with independent randomization, its rule independent of $J$ when the raw arc is fixed. Choose a deterministic set $I$ of pin links and put
$$
        b_0=|I^c|/n,\qquad \delta=I(q_I;G\mid J)/n .
$$
This information need only be finite on the retained list. Independently add a full reading $H_t=\sqrt t\,q+\xi$ with standard real Gaussian noise. For all $t\ge0$,
$$
 \boxed{\quad M(t):=\|E[q\mid J,G,H_t]-E[q\mid J]\|^2
                      \le C_\beta(t+\sqrt\delta+b_0).\quad}        \tag{1}
$$
The same upper, changing the constant, holds for the transport gain from just $G$ and $Y_t=\sqrt t\,a+\xi'$ with standard force noise. In particular
$$
 \boxed{\quad
   \|\operatorname{Cov}(q\mid J)\|^2\le C_\beta,\qquad
   \int_0^t\|\operatorname{Cov}(q,a\mid J,G,Y_r)\|^2\,dr
                                  \le C_\beta(t+\sqrt\delta+b_0).\quad} \tag{2}
$$
In the integral the covariance is squared **before** averaging the reading. These estimates include correlations between the two ends of one arc.

## 1. What the duplicate costs

At fixed $J,G$ write $\pi$ for the conditional transport law and $v=q-E[q\mid J,G]$. Subtract the corresponding shift from $H_t$ and call its output density $p$ against Lebesgue measure, with $\phi$ standard Gaussian. Given this same output $h$ draw two transports independently from the posterior. Denote the resulting pair law by $P$. The joint density of the pair and $h$ against $\pi\otimes\pi\otimes\phi$ is
$$
 \exp\{\sqrt t\,h\cdot(v+v')-t(|v|^2+|v'|^2)/2\}\,\phi(h)/p(h).
$$
Use instead the comparison with the same product transport law and with Gaussian mean $\sqrt t(v+v')$ at fixed pair. Subtract the log likelihood of that Gaussian and discard the reading. This gives
$$
  D(P\Vert\pi\otimes\pi)\le t E_P(v\cdot v')-D(p\Vert\phi).
$$
The pair product expectation is the squared change in mean from adding the reading, averaged conditionally. Thus $I(q;q'\mid J,G)\le nt M(t)$ by nested projection, with the information now taken in the averaged experiment. Both single marginals with $J,G$ are unchanged. In particular
$$
 I(q_I;q'_I\mid J)\le I(q_I;G\mid J)+I(q;q'\mid J,G)
                               \le n(\delta+tM(t)).                \tag{3}
$$
No copy of a continuously shared rim has been charged to the information on the left.

## 2. What the duplicate detects

In the original Wilson law put $K=(a_I-m_I)\cdot(c_I-m_I)$. For all real $\lambda$,
$$
                  \log E\exp(\lambda K)\le C_\beta n\lambda^2 .
$$
Indeed take the sum on $I$ of the one-link Laplacian ratios of the full density. Each summand is bounded by $C_\beta$, centered given the other links by Haar integration and local. Color the links with a bounded number of colors so that no plaquette uses two of the same color. Within a color the summands are independent conditional on the complement. The bounded centered exponential estimate and Hölder give the claim for the sum. Center separately in each arc given $J$ as in [GP88 (5)](gaussian88.md). Only $2K$ remains from the score square. Jensen and Hölder give the displayed estimate. With (3) the entropy inequality optimized over positive $\lambda$ yields
$$
  \|E[a_I\mid J,G,H_t]-m_I\|^2
      = E_{\rm pair} K/n\le C_\beta\sqrt{\delta+tM(t)} .           \tag{4}
$$
Here use $q'_I$ for the transports in $c_I$ under the pair. Under the product reference given $J$, this same statistic has exactly the original Wilson distribution.

For clarity, the conversion to a full quaternion in (4) is made **before** any use of the tangent reading $Y_t$. Fix the other pins, $G,H_t$ and vary $x_i$ for $i\in I$. Removing the temporal factor at this link gives the two forward integrals $F(x)=\int e^{\beta x\cdot y}\mu(dy)$ and $B(x)=\int e^{\beta x\cdot y}\nu(dy)$ with probability mixing measures independent of $x$. One uses the record and full reading, the other neither. This representation follows by disintegration under the deleted law even for a deterministic disclosure. The likelihood of $H_t$ at fixed transport uses no pin. The conditional density of $x$ is proportional to $FB$ times the spatial weight, with upper and lower bounds depending only on $\beta$. The change of force is $\nabla_{\rm tan}\log(F/B)$. The radial change of $\beta$ times the transport mean is $\partial_n\log(F/B)$ using the same integrals on the ball.

By [RC76 §§1–2](recovery76.md), the integrated radial square is controlled by $C_\beta$ times the integrated tangent square. Indeed $F-B$ has zero sphere integral, $F/B$ has mean one under the normalized $B$ weight and both factors and their first derivatives are bounded, with positive lower bounds for the factors. Sphere Poincaré therefore bounds the squared boundary $H^1$ norm of $F-B$ by the tangent cost. For $w=F-B$ one has $\Delta w=\beta^2 w$ in the ball. Integrating the divergence of $2(x\cdot\nabla w)\nabla w-x(|\nabla w|^2+\beta^2 w^2)$ bounds its normal derivative square by that same boundary norm times $C_\beta$. The quotient rule finishes the conversion. This argument uses just a single link at a time.

Summing, and bounding the omitted changes by two per unit quaternion, gives $M(t)\le C_\beta\sqrt{\delta+t M(t)}+4b_0$. Absorption proves (1). At fixed pins a force reading at $t$ can be made from a full reading at $\beta^2 t$ by block orthogonal projection and a known shift. Projection of predictions proves the assertion for $Y_t$ without a pin-dependent likelihood in the conversion step.

## 3. Consequences for derivative estimates

For a target $q$ and drift $a$ the increase of the squared prediction norm between precisions zero and $t$ given $J,G$ equals the integral in (2). Indeed for the equivalent path $r a+W_r$ in independent Brownian noise the conditional prediction has differential equal to the posterior cross covariance times the innovation increment, by differentiating the Gaussian likelihood as in GP88 §1. The path endpoint is sufficient and the innovation has unit bracket. This proves the integral bound. Taking drift $q$ itself and no record, $I$ the whole list, gives the first bound by division by $t$ and continuity at zero at each finite size.

For later use let $0<x\le1/4$, $\delta\le C_\beta x^2$, $b_0\le C_\beta x^2$. There is a precision in $[x,2x]$ with
$$
           \|\operatorname{Cov}(q,a\mid J,G,Y_r)\|^2\le C_\beta .
$$
It can be selected simultaneously with any fixed finite number of nonnegative bounds holding in the mean on this interval, at a constant loss by Markov's inequality. This removes the need for a second, weaker channel to handle varying tangent frames. For the walls in [IT89 §3](iterate89.md) take $I$ to omit transports within four bases of a wall. The omitted fraction is $O(x^8)$, and the terminal price and the rim price for the retained transports give $\delta\le C_\beta x^4$ there by data processing to the unshared first steps. No assertion of (1) for arbitrary pin-dependent disclosure rules is needed.
