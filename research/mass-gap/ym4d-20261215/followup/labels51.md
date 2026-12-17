# LB51. Even the tilted path pays extensive entropy for small orbit cells

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, pressurecritic51 with lead51. Same-family working proof. This strengthens [BP51 §4](bridge51.md) at zero noise. It is a bound for an actual path charge if using the **label entropy** as an upper estimate. The sharper mutual information in [HS51 (3)](static51.md) is not bounded below by this argument.

## 1. Setting and bound

Use the actual four-dimensional isotropic pure Wilson SU(2) law, probability Haar, half trace, stationary time first, even spatial side $n$, $N_0=3n^3$ spatial links, $\beta\ge1$. Use $\tau=0$ in HS51. At either occurrence of $W_0$ on any short edge let $\sigma$ be its marginal under the expanded path with **any** nonnegative integrable reweighting of the integer slices and the independent endpoint $Y$ only, normalized to positive unit mass. This covers the exact Perron and orbit-normalized HS51 tilted path and the untilted case of weight one. It does not allow a tilt by the intermediate Gaussian noise.

For large $n$ and absolute $\delta,c>0$, uniformly in those parameters and every center $w$,
$$
       \boxed{\qquad
       \sigma\{\operatorname{dist}_{\rm orbit}(W_0,w)
                   \le\delta\sqrt{N_0}\}\le e^{-cN_0}.
       \qquad}                                                       \tag{1}
$$
Here the orbit is under common vertex gauges, flat signs and spatial translations with Euclidean product norm. Thus any discrete randomized label of $W_0$ with each value supported in such a ball costs at least $c N_0$ nats of entropy under this very tilt. The formula includes any number of transfer steps. It concerns one indicated occurrence, without an assertion of conditional independence across the path after fixing all labels.

## 2. The actual and private slices

In (1) of HS51, condition on all integer slices. The variable $W_1$ in the chosen edge has law
$$
              W_1=\sqrt\beta(X_{\rm left}+X_{\rm right})+G
$$
for standard independent normal coordinates. Indeed the stationary joint law of the two ends with $W_1$ agrees with that of the original pair with its Gaussian observation, by conditional iid. The integer-slice reweighting leaves this conditional law unchanged.

At the occurrence next to $X_{\rm left}$ condition also on $W_1$. Then $W_0=\sqrt\beta(X_{\rm left}+\widehat X)$ with private slice $\widehat X$ having density proportional to
$$
             h_0(x)e^{\sqrt\beta W_1\cdot x}
$$
against product Haar. This follows by the same cancellation in the unweighted pair on the left part of the expanded path. In particular $\widehat X$ is not fixed at $X_{\rm right}$. The other occurrence is treated with sides reversed.

For precision write the raw transfer as $M(x)e^{\beta x\cdot z} M(z)$ up to a scalar, $M^2$ the full spatial Wilson weight, Perron function $\phi$ and $h_0=M\phi$. Its eigen-equation gives
$$
          h_0(x)\propto M(x)^2
                         \int e^{\beta x\cdot z} h_0(z)\,dz .
$$
Introduce this one extra slice $z$ in the private conditional law. Given $z$ and all but selected links of $\widehat X$, where no elementary spatial face contains two selected links, the selected links are independent. A selected link $x_e$ has density proportional to $\exp(a_e\cdot x_e)$ with
$$
                 |a_e|\le 5\beta+\sqrt\beta |W_{1,e}|.
$$
There are four spatial staples and the new slice interaction. No uniform bound on a global derivative of the Perron function is needed.

## 3. Square tests

Use $J=\lfloor n/4\rfloor^3$ elementary $1,2$ squares rooted on the grid of multiples $4j$, $0\le j<\lfloor n/4\rfloor$ on each axis. The cyclic gaps are at least four. Even choosing an arbitrary edge in each square, no two selected edges share an elementary face. For fixed $C$ large, call a square regular when $|W_{1,e}|\le C\sqrt\beta$ for all four links. Given the integer slices, the failures on the squares are independent with probabilities at most $4\Pr\{|G_4|>C-2\}$ where $G_4$ is a standard four-coordinate Gaussian. Thus at least $3J/4$ squares are regular except with probability $\le e^{-cJ}$ by a subset bound.

Condition on the integer slices and $W_1$ now. Fix the translation of the proposed center. Choose one edge per regular square by the following rule **before** conditioning on the remaining private links. Test whether all four entries of $W_0$ can be within absolute error $\epsilon$ of the transformed center for a sufficiently small fixed $\epsilon$. The following necessary tests each have conditional probability at most $C'\epsilon$ given the extra slice and the nonselected links, for every value of those variables.

* If a center length is below $\sqrt\beta/2$, select such an edge. With $x'$ the fixed actual link on that side, the norm $|x+x'|$ for the private link $x$ must be in an interval of length $2\epsilon/\sqrt\beta$, below $3/4$. Write this norm as $2\sin(\theta/2)$ for $\theta$ the spherical distance of $x$ from $-x'$. Its derivative is bounded below on the required interval. The two-sphere cap estimate in BP51 §4 applied directly on $S^3$ gives density of this angle at most $C\sqrt{1+|a_e|}\le C'\sqrt\beta$.
* Otherwise select a fixed edge of the square. All four actual lengths must exceed $\sqrt\beta/4$. The conjugacy angle of the product of normalized entries must match within $C\epsilon/\sqrt\beta$ by telescoping, since common gauges conjugate the product and flat signs cancel. If any of the other three entries is too short the event is impossible. Otherwise use the normalized change of variable and two-sphere estimate of BP51 §4 with lower cutoff $1/4$, now with $|a_e|\le(5+C)\beta$. This gives the asserted probability.

In the given orbit ball at most $\delta^2 N_0/\epsilon^2$ disjoint squares can have one or more large errors. Choose $\delta$ so small that this is at most $J/4$. Thus at least $J/2$ regular squares pass, outside the preceding exception. The conditional price is bounded by
$$
                   n^3 2^J (C'\epsilon)^{J/2},
$$
using the translation count, subsets and conditional independence of the selected links. Choose $\epsilon$ small first. Since $J\asymp N_0$ this proves (1).

**Adverse interpretation.** A label made by a fine partition can have tiny information about $Y$ despite large entropy. In the reference experiment $Y$ is independent and the information is exactly zero. The tilted conditional information after the true mass weighting is still the relevant cost. A useful next estimate would demonstrate a saving on that term while retaining the component inequality in HS51. Neither (1) nor the positive-edge pressure test establishes such a saving. See [checks](labels51.py) and [output](LABELS51.txt). No field simulation, continuum claim or independent verification.
