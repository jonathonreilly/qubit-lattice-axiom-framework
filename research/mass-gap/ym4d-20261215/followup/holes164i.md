# HD164i. Joint information in separated boxes and a bound at every rarity

22 December 2026 UTC. OpenAI Codex. Working proof using [RD164i (1)–(3)](radial164i.md), [RT163i (4)](return163i.md) and the actual Wilson filling. For §3 also use the whole-row input of [BX163i §§1–2](box163i.md). Independent checks open.

## 1. Holes in a separator

Use the stationary four-dimensional SU(2) Wilson laws of [MI163i §1](middle163i.md) with $m\ge\beta^{1/2-e}$ eventually for each fixed $e>0$. This includes any growing last crossing at the levels of [LS160i §5](signal160i.md). Let $h_-,h_+$ be nonnegative invariant endpoint factors, each of raw second norm at most one, $c_0=\mu(h_-h_+)>0$, $Q=h_-h_+\mu/c_0$. No fixed lower bound on $c_0$ is needed with the prefactor below.

Between these endpoints, with time clearances at least $c m$ to each, put any finite number of deterministic vertex-disjoint enlarged cubes with radii $R_i$. Both number and locations may vary with the cutoff. Let $Y_i$ be their tangential boundaries and $X_i$ the **complete closed cubes** of radii $r_i$ at the same centers. Use
$$
  \lceil\beta^{1/5}\rceil\le r_i,\quad
  D_0 r_i\le R_i\le\beta^{1/2-\eta},\qquad
  L=\sum_i (r_i/R_i)^{8-\epsilon}
$$
for fixed $0<\epsilon<1$, $0<\eta<1/40$ and $D_0$ from RD. Write $X=(X_i)_i$, $\nu=\bigotimes_i\mu_{X_i}$. Take $V$ to be **any** observation of the entire exterior of the enlarged cubes, up to and including their tangential boundaries. In particular $V$ may retain the two endpoints and all the pins together. Then
$$
 \boxed{\quad
 c_0\left[D(Q_{X,V}\Vert\nu\otimes Q_V)
          +D(Q_{X,V}\Vert\mu_X\otimes Q_V)\right]\le C L .
 \quad}                                                           \tag{1}
$$
Here $\mu_X$ is the true joint law. This bounds both the information between the selected cubes and the distant data under the tilt and the divergence of their joint marginal from the ordinary one. For the ordinary law take both factors one. There is no product hypothesis on the pins. There is no limited alphabet or list of moments on the cubes.

For endpoint events of common mass $p$ take their indicators divided by $\sqrt p$. Let $S$ be the tangential separator of [RT (5)](return163i.md) and $B$ its portion on the union of the $X_i$, for instance a family of disks on the middle face. Then
$$
 \int D(Q(dS_{\rm rest}\mid B)\Vert\mu(dS_{\rm rest}\mid B))\,dQ_B
              \ge \log(c_0/p)-C L/c_0 .                            \tag{2}
$$
Indeed $D(Q_B\Vert\mu_B)\le C L/c_0$ by (1), so use RT's lower bound on the entire separator and the chain rule. Equation (1) also controls $I_Q(B;V)$ even with all distant data given jointly. It does not bound the same conditional comparison with the **intervening annuli revealed**. Nor have we estimated $D(Q_{X,V}\Vert\mu_{X,V})$ for an arbitrary $V$.

## 2. Pin laws and the true joint reference

Write $k_i(x_i,y_i)$ for the ordinary likelihood against the two marginals as in RD. Given the entire exterior the $X_i$ have independent ordinary fillings with respective densities $k_i(\cdot,Y_i)$ against $\mu_{X_i}$ under both laws. Indeed the endpoint factors are exterior, and no Wilson face meets the free links of two distinct interiors. This is finite-set conditioning and also works for mixtures.

On **each** $Y_i$ and $X_i$, $c_0Q$ satisfies RD (2) uniformly. Apply RT (4) with endpoint factors $(1+h_\pm)/2$, which have norms at most one and pairing at least $1/4$. Their normalized law dominates $c_0 Q/4$. Take a single enclosing box of the size in RT for the specified marginal, with spare clearance. This argument works for whole-row factors by bounded invariant cylinder approximation in raw second norm, with convergence of the products in first norm. Thus RD (3) and addition of conditional divergences give
$$
 c_0\int \sum_i D(k_i(\cdot,Y_i)\mu_{X_i}\Vert\mu_{X_i})\,dQ
                          \le C L .
$$
This proves the first term of (1) by restriction. In particular it bounds $c_0 I_Q(X;V)$ and $c_0 D(Q_X\Vert\nu)$.

For the second use Jensen on the **ordinary joint** mixing law of $Y=(Y_i)_i$:
$$
 -\log\frac{d\mu_X}{d\nu}(x)
   =-\log E_{\mu_Y}\prod_i k_i(x_i,Y_i)
   \le\sum_i D(\mu_{Y_i}\Vert k_i(x_i,\cdot)\mu_{Y_i}) .
$$
The log cap of RD makes this integrable at every fixed cutoff. Integrate against $c_0Q_X$ and apply the exchanged reverse part of RD (3) to each term. Add the result to the first divergence of (1), using the density chain rule. The two directions of RD serve different purposes here.

## 3. A squared-distance test on an entire endpoint

Now put the same family of enlarged cubes in a slab of time width $B$, with no bound on transverse diameter. Read $X$ or any part of it in an endpoint record. Only the observed portion must belong to the record. Take the artificial transition $K_t$ of [CR60 §2](critic60.md) on the full reflected records at time gap $t\ge b_0m$, $b_0>0$. For any centered real gauge-invariant reading $h$ of that portion of raw second norm at most one and every integer $j\ge1$,
$$
 \boxed{\qquad
   0\le\langle h,K_t^j h\rangle
            \le C\left(L+\frac{B}{t+1}\right).
 \qquad}                                                          \tag{3}
$$
For a raw unit on the portion supported on an event of ordinary probability $p$ add $p$ to this bound. In particular this bounds return at **every** $p>0$. For a centered spectral unit of the full chain at levels at least $q_*>0$, the squared second norm of its conditional expectation given the portion is bounded by the right side of (3) divided by $q_*$, by duality as in [PL163i §1](plane163i.md). Projection preserves invariance by vertex averaging.

Use the full-row Markov and isometry statement of BX, at fixed coupling. The positive contraction on row functions is denoted by $R$ and the whole spatial row at time $s$ by $U_s$. It suffices to bound one step by the form order on the **full** space. Translate the earliest observed time to zero and drop unused front clearance by positivity. Define
$$
      a=E_\mu[h\mid U_0],\qquad x=\langle a,R^t a\rangle .
$$
This is the one-step upper after translation. Assume $B\le t/4$ and $x>0$, else (3) is immediate with a large enough constant. Let $-d$ be the front boundary of the enclosing slab, $0\le d\le B$. Put
$$
 v=R^{t-d}a,\qquad v_-=v(U_{-d}),\quad v_+=v(U_{B-d}) .
$$
By joining across the front row, $E_\mu[h v_-]=x$. The row at $-d$ belongs to the exterior including its tangential links. Conditional there on the **entire exterior of the cubes**, write $P_Y$ for the product filling on $X$ from §2. Set
$$
                 F(Y)=\int(\sqrt{dP_Y}-\sqrt{d\mu_X})^2\le 2
$$
with a common dominating measure. By centering, factoring the difference of the two densities into the difference and sum of their square roots, and two Cauchy inequalities,
$$
 x^2\le E_\mu[v_-^2 F]\,
        2 E_\mu\!\left[\int h^2\,dP_Y+\int h^2\,d\mu_X\right]
                    \le4 E_\mu[v_-^2 F].                            \tag{4}
$$
In particular a square root of the entropy bound has **not** been taken in estimating the squared pairing.

Put $u=\lfloor t/4\rfloor$ and $w=R^{t-d-u}a/\sqrt{x}$, of norm at most one since $2(t-d-u)\ge t$. Joining on both sides and taking absolute values gives
$$
 |E_\mu[v_-v_+F]|\le x E_\mu[|w(U_{-d-u})|\,|w(U_{B-d+u})|F]
                    \le C x L .
$$
Indeed squared Hellinger distance is at most the directed entropy by Jensen and $-\log z\ge1-z$. Use the second term of (1) with $V$ the entire exterior, where the conditional law of $X$ is exactly $P_Y$. If the absolute pairing vanishes the bound is automatic. This step uses a bound uniform down to zero pairing.

Finally
$$
 E_\mu[(v_- -v_+)^2]
    =2\langle a,R^{2(t-d)}(I-R^B)a\rangle
    \le C x B/(t+1)
$$
by $z^{t-2d}(1-z^B)\le B/(t-2d+1)$ on $[0,1]$. With $y^2=E_\mu[v_-^2 F]$, split off the mixed term and apply Cauchy with $F\le2$. This gives $y^2\le C x L+C y\sqrt{xB/(t+1)}$, hence $y^2\le C'x(L+B/(t+1))$. Use (4) and divide by $x$. Separate the squared mean for a supported reading. This proves (3) without a truncation of $h$ or a factor depending on its supremum.

## 4. Range and limits

For example take $\epsilon=1/10$, $\eta=1/100$, $r_i=\lceil\beta^{2/5}\rceil$, $R_i=\lfloor\beta^{49/100}\rfloor$ and at most $\beta^{7/10}$ boxes. Then $L=O(\beta^{-11/1000})$. The centered bound vanishes if the enlarged boxes fit and $B=o(m)$, even for an arbitrary joint decision on the arrays. Equation (1) has no such span requirement between the endpoints. The placement proviso matters.

For any fixed number $k$ of boxes of radii $\le\beta^\gamma$ with $\gamma<1/2$ one can drop mutual separation in these vanishing conclusions. Choose fixed exponents strictly between $\max(\gamma,1/5)$ and $1/2-\eta$ for sufficiently small $\eta$. Take more than $\binom{k}{2}$ disjoint exponent intervals $[a,b]$ there separated by fixed gaps. For large $\beta$ some interval has no pair of centers at sup distance in $[\beta^a/4,4\beta^b]$. Smaller distances then give equivalence classes by the triangle inequality. Around one center per class take radii $\lceil\beta^a\rceil,\lfloor\beta^b\rfloor$. These cover the observations with disjoint enlargements and $L=o(1)$. Their extra time extent is $o(m)$. Keep the time and exterior requirements for the resulting family.

A collection of disks densely covering a whole face does not admit the required disjoint enlargements with small $L$. Nor does (3) give decay for an arbitrary reading of duration comparable to the gap. [BX §3](box163i.md) explains the danger of omitting the change of prediction time. The unrestricted CR60 test, existence of the proposed crossing, physical heat and continuum claims remain open.
