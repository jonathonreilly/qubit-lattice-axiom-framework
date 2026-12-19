# PR75. Pointwise force and one-site prediction on the true plane

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on the supplied Wilson action. No framework axiom, empirical input, independent check or standing claim.

Use the stationary setup of [PL75](plane75.md) and the ordinary plane reflection identity [two-slab][two] (708). More explicitly the two time halves, reflected to face the same way, are conditionally independent with identical law given the **entire** intervening row $X$. This input is used for the original infinite law, never presumed on a finite window of that law. The estimates below bound each prediction error at a prescribed noise level, without integrating over that level.

For the three spatial links at the origin let $F_0$ be their full force as in (895), with the unit-sphere normalization. Let $Y(t)$ be the whole plane under independent heat for duration $t$, and put $b_0=E(F_0\mid X)$. At every finite coupling
$$
 \boxed{0\le M(t)\le E|b_0-E(b_0\mid Y(t))|^2
                         \le C\beta^2 t\quad(\beta t\le c).}       \tag{1}
$$
Here $M$ is the remote force gain in (895), and $C,c>0$ are absolute. For the independent site selection in (1073), omit the origin and reveal each other triple with probability $p$. Denote the mask and the readings by $\mathcal O_p$, the missing triple at the origin by $W$, and the remainder of the exact spatial plane by $X_{\ne0}$. Then for every $0\le p\le1$
$$
 \boxed{0\le g(p)\le I(W;X_{\ne0}\mid\mathcal O_p)
                   \le C_\beta(1-p).}                            \tag{2}
$$
Here $g$ uses the time tail in [PL75 (5)](plane75.md). The bound holds also with the full relative exterior tail in place of the time tail. For these two comparisons use (1070), which puts both fields inside the plane off the missing site at each fixed mask. The last inequality in (2) does not require the relative tail identification. In fact
$$
 \sum_{i\ne0} I(W;X_i\mid X_{\ne0,i})\le C_\beta                  \tag{3}
$$
where $X_i$ in (3) denotes a spatial triple at base $i$ in the same plane, and the conditioning omits both bases. The constants in (2)–(3) may grow exponentially with $\beta$. These bounds do not give a uniform spatial tail rate in (3).

## 1. A cross term that tests a prediction from the noisy cube alone

Take $j=1$ in PL75. Use $P$ for the true strip of side $L$ and $Q$ for its comparison with the two true square-root end weights. Write $x$ for its central row, $A,C$ for the two outer halves including the temporal links, with the negative side reflected. Let $\ell(x,A)$ be the log of the one-step Wilson weight, with half the central spatial weight. The reference has density proportional to $e^{\ell(x,A)+\ell(x,C)}$ times end factors. Given $x$ its two halves are independent and identically distributed.

Choose $S$ as the sum over all central links of $(\Delta_i Q)/Q$, or over all central triples of $(\Pi_i Q)/Q-1$ with $\Pi_i$ integrating the triple. Under $Q$ form
$$
 K=S-E(S\mid x,A)-E(S\mid x,C)+E(S\mid x).
$$
The generator estimate [NS75 (2)](noise75.md), Jensen and Hölder give
$\log E_Q e^{\lambda K}\le C V b^2\lambda^2$ for $|\lambda|b\le c_0$ in the heat case and for all $\lambda$ for replacement. Here $V=L^3$, $b=\beta$ or $e^{36\beta}-1$. Use the triple coloring from PL75. Compare the double centering in [VA67 (4)](variance67.md).

Let $P_t$ change only the central row of $P$ by the corresponding independent noise, with replacement probability $\epsilon=1-e^{-t}$ and hidden flags. PL75 §1 gives $D(P_t\Vert Q)\le C_\beta L^2+CV b^2t^2$. For fixed $t>0$ use entropy duality with $\lambda$ an absolute small multiple of $t$. Thus
$$
   \limsup_{L\to\infty} V^{-1} E_{P_t} K\le C b^2 t               \tag{4}
$$
for $bt\le c$ in the heat case, and at every finite $t$ for replacement. At $t=0$ use fixed admissible $\lambda>0$, increase $L$, then send $\lambda$ to zero. The case $\beta=0$ is trivial.

For the heat choice put $a_i(x,A)=\nabla_i\ell(x,A)$ and $m_i(x)=E_Q(a_i\mid x)$. In $S$ the separate half Laplacians and squares depend on at most one half, so
$$
       K=2\sum_i (a_i(x,A)-m_i(x))\cdot(a_i(x,C)-m_i(x)).
$$
For the jump choice replace $x_i$ at a base by $z\in{\rm SU}(2)^3$ and put
$$
 a_{i,z}(x,A)=\exp(\ell(x^{i\to z},A)-\ell(x,A)),\qquad
 m_{i,z}(x)=E_Q(a_{i,z}\mid x).
$$
Since the joint change is the product of the two half ratios, exactly
$$
       K=\sum_i\int(a_{i,z}(x,A)-m_{i,z}(x))
                    (a_{i,z}(x,C)-m_{i,z}(x))\,dz
$$
with product probability Haar. Under $P_t$, condition first on the full clean $X$ and the noisy central cube $y$. The two halves are still iid given these variables by (708) and independence of the noise. Hence each product in the last two formulas averages to the squared distance of
$$
                       E_\eta[a_i(y,A)\mid X,y]
                         \quad\text{from}\quad m_i(y)             \tag{5}
$$
or the version with argument $z$. In this formula the argument of $a_i$ has changed but the conditional law of $A$ uses the **clean** plane. In particular the predictor $m_i$ on the right sees only $y$, with no clean exterior. Nonnegativity allows dropping a fixed spatial rim to avoid the periodic seam of the reference.

## 2. Heat

At the interior links let $\bar a_i(X)=E_\eta(a_i(X,A)\mid X)$. The conditional full force at that link is $2\bar a_i(X)$ by reflection. Each $a_i$ uses a bounded number of central links with first derivatives bounded by $C\beta$ in the common invariant frames. For a single heated link the mean squared chord displacement is $2(1-e^{-3t})\le6t$, and geodesic distance is at most $\pi/2$ times chord distance. Conditional Jensen therefore bounds the squared error of replacing the first entry of (5) by $\bar a_i(X)$ in mean by $C\beta^2 t$. Together with (4) and the squared triangle inequality this bounds the limiting upper mean per site of the squared errors using $2m_i(y)$ for the conditional full forces by $C\beta^2 t$.

Projection on all $Y(t)$ can only reduce each error. By stationarity the optimal error for the three links is the same at every interior base, so the upper bound applies at zero. Finally, by independent noise, $E(F_0\mid Y(t))=E(b_0\mid Y(t))$. Adding noise to the clean plane cannot increase the norm of prediction using the plane and the remote half-space. In the remote limit the latter norm squared at clean data is $E|b_0|^2$ by the zero-noise statement in (895), from (733). Subtract the noisy plane prediction norm squared to obtain (1).

## 3. Erasing triples

Write $\rho_i(z\mid X_{\ne i})$ for the one-triple conditional density on the **unconditional plane law** given its remainder. In the interior we have, for almost every $X,z$,
$$
   E_\eta(a_{i,z}(X,A)\mid X)
        =\sqrt{\rho_i(z\mid X_{\ne i})/\rho_i(X_i\mid X_{\ne i})}.  \tag{6}
$$
Indeed, given all other space-time links the density ratio of the replacement to the current value is the product of the two half ratios by the Gibbs rule. Averaging over those other links conditional on the full plane gives the plane density ratio. To see the cancellation, at fixed $X_{\ne i}$ the conditional law of the remaining off-plane data given $X_i$ reweights their law by the full single-triple conditional density at $X_i$ divided by the plane density there. Multiplication by the ratio cancels that numerator. On the other hand (708) makes the conditional mean of the product the square of that of one half. Positivity gives (6). Under the finite reference $Q$ exactly the same identity gives $m_{i,z}(y)=\sqrt{\rho_i^Q(z\mid y_{\ne i})/\rho_i^Q(y_i\mid y_{\ne i})}$ for its central row marginal.

All ratios and densities here are bounded above and away from zero in terms only of $\beta$, by the touching plaquette count. The first entry of (5) with argument $z$ differs from (6) only when one of a bounded list of central triples is replaced. Its mean squared change is at most $C_\beta\epsilon$, integrated also over $z$. For $0\le\epsilon\le1/2$ use $t\le2\epsilon$ in (4). Normalize each ratio square root as a function of $z$ to have unit $L^2(dz)$ norm. This operation is Lipschitz on the ranges here, since the norms are bounded below. The current-value denominators cancel. The resulting estimators $\sqrt{\rho_i^Q(\cdot\mid y_{\ne i})}$ use **no reading at $i$**. On this bounded density range the divergence is bounded by a constant times squared distance of square roots, by the chi-squared bound. We have proved
$$
 \limsup_L V^{-1}\sum_{i\ {\rm interior}}
 E D_{\rm KL}\big(\rho_i(\cdot\mid X_{\ne i})\Vert
                           \rho_i^Q(\cdot\mid y_{\ne i})\big)
                           \le C_\beta\epsilon .                  \tag{7}
$$

For the prediction experiment at each $i$, use the marked erasures off $i$ to simulate $y_{\ne i}$ by filling the holes with independent Haar. The joint law of $X$ and these readings is precisely the one in (7). The conditional density given the whole marked observation minimizes expected divergence from the clean conditional density among all such estimators, including randomized ones. This follows by splitting the log at that conditional density and using independence of the channel given $X_{\ne i}$. The minimum is $I(X_i;X_{\ne i}\mid\mathcal O_p^{(i)})$, where $\mathcal O_p^{(i)}$ omits site $i$ and $p=1-\epsilon$. Use stationarity and the vanishing rim fraction in (7). The remaining $\epsilon>1/2$ follow from the uniform density bounds. This proves (2).

Finally take any fixed finite list $D'$ of other bases. Reveal all sites off that list except the origin in addition to the marked readings. This only decreases the middle quantity in (2), by writing it as the excess conditional entropy above that given the entire remainder. On the event exactly one $i$ of the list is missing, the excess equals the corresponding term of (3). Thus $\epsilon(1-\epsilon)^{|D'|-1}$ times the sum on the nonempty list is at most $C_\beta\epsilon$. Divide, decrease $\epsilon$ to zero, then exhaust the lattice. This proves (3).

The estimate for the full remainder includes short-range information, which can be nonzero even when the remote tail is trivial. The summability in (3) concerns conditioning on **every** other site. It does not control the sums with an arbitrary positive density of other sites missing, nor show $g(p)=0$ in the interior of the interval.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/cac8fc6829e6a8bf0dc9929aea9c0e37255af07a/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
