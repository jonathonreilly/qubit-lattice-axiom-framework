# DS56. Exponential concentration of a resampled Wilson line

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lead56. Same-family challenge by critic56. [Prior scope and temporal force](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round56.md) · [SC55 §1](star55.md) · [LR55 §1](line55.md). Working argument, no independent review, formal verification, framework axiom or empirical input.

## 1. Every specified set of times

On a four-dimensional isotropic pure Wilson SU(2) slab use half trace, probability Haar, spatial torus of side $n\ge4$, inverse coupling $\beta\ge2$ and arbitrary pinned **spatial** rows including the ends. Keep all temporal links. For one specified spatial edge followed in time, let $E$ be everything except its free values. Sample $E$ from the actual pinned slab, then take two independent draws of the line given $E$. Write $d_i=|u_i-u'_i|$ for unit quaternion chord distance. Put
$$
             c=1/(24\cdot4096^2),\qquad \lambda=c/144 .
$$
For every prescribed set $I$ of free times,
$$
       \boxed{\quad {\bf E}\exp\left(\lambda\beta\sum_{i\in I}d_i^2\right)
                     \le e^{2|I|}. \quad}                                  \tag{1}
$$
This removes the field cutoff in LR55 (1)–(2). It gives an exponential price for a persistent split without choosing a random site. It does not assert (1) for each $E$.

## 2. A finite rotation when spatial staples nearly cancel

Write $A_i$ for the sum of the four spatial staples. In 32 consecutive free times the event $|A_i|\le1/100$ throughout has probability at most
$$
                      (6/5)^{192}\exp(-42\beta/25).                         \tag{2}
$$
This holds with everything fixed except the 32 line links and four parallel spatial shifts at **alternate** times, 64 more links. No two of the 64 share a plaquette. Each shares just one with a line link. Transport frames at the two vertices by the temporal columns, fixed in this calculation. Thus temporal scores of the line segment are dot products in a common frame, with pinned rows represented in the same frame.

First left multiply the 32 values by the same Haar quaternion $q$. This leaves the 31 internal temporal scores unchanged. The two boundary scores cost at most two in mean since their new values have mean zero. The spatial score costs at most $32/100$ in mean on the event. Scores are sums of half traces before multiplication by $\beta$.

Take the coordinate of each shifted link to be its unit staple $f$ for the line, an isometry of Haar. After the first move its terms are $(b+z)\cdot f$, where $|b|\le5$ is fixed and $z=q u_i$. With original links fixed, $z$ has mean zero and covariance $I_4/4$. With $z$ as pole move $f$ toward $z$ through angle $\sin\theta/6$, $\theta=\arccos(f\cdot z)$. The gain is at least
$$
        \frac16(b+z)\cdot P_{f^\perp}z-\frac1{12}|P_{f^\perp}z|^2 .
$$
Indeed initial velocity is $P_{f^\perp}z/6$ on the unit time geodesic and the absolute second derivative of this score is at most $6|P_{f^\perp}z|^2/36$. This gives at least $1/16$ in mean per shift. No independence across shifts enters. The total mean gain is at least $64/16-2-32/100=42/25$.

For fixed $q$ the change of variables is invertible and triangular in the line and shifted links. At the second stage $\theta'=\theta-\sin\theta/6$ gives Jacobian
$$
              (1-\cos\theta/6)(\sin\theta'/\sin\theta)^2\ge(5/6)^3
$$
by concavity of sine, with the limiting endpoint values. Integrate the transformed exponential over the event, bound by the full normalizer times $(6/5)^{192}$, then average over $q$ and use Jensen at each input. This proves (2). The fixed exterior in (2) excludes the shifted links.

## 3. A large difference requires a local exception

At a free time $i$ look forward at the next 32 line sites starting with $i$, stopping **before** the next pin if earlier. In one full sample define $W_i$ as follows.

* Set it to 2 if the central radial score $S=u\cdot H$ at any of those times is at most $1/2$, where $H$ is the full six-staple field, or if there are 32 times and the event of (2) holds.
* Otherwise take the maximum tangent force norm $|P_{U^\perp}H_U|$ on the line, its four parallel spatial shifts, and the forward temporal crossing at the initial vertex at these times. Multiply by 4096 and cap at 2.

Then $d_i\le\max(W_i,W'_i)$. To see it, suppose $d_i\ge\eta$, $0<\eta\le2$, and both witnesses are below $\eta$. Put $t=\eta/4096$. As long as a current difference $d\ge\eta/2$, let $v=(u-u')/d$ and $e=1/1024$. By the difference of spatial neighbor forces in LR55, all four spatial staples $f_l$ satisfy $|P_{v^\perp}f_l|\le2t/d\le e$.

If at least three have positive $v$ component then $A\cdot v\ge2-4e^2$. The other sample has $H'\cdot v\le t$ since $S'>0$ and $u'\cdot v=-d/2$. Its temporal part $B'=H'-A$ has norm at most 2 and $B'\cdot v\le -2+4e^2+t$. Thus
$$
             |H'|\le 4e^2+t+4e+2\sqrt{4e^2+t}<1/2 ,
$$
a contradiction. Reversing the samples excludes three negative signs. This keeps the tolerance **linear** in $\eta$. The two-versus-two split gives $|A|\le4\sqrt2 e$ by replacing each staple by its signed pole. Hence $|A|+t<1/100$.

Now the [temporal force calculation](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round56.md) gives $d_{\rm next}\ge d-12t$. In detail the two temporal cosines at this site have sum at least $49/100$ and $|c_+^2-c_-^2|\le2/100$, so each is at least $1/5$. The change of the single affected face in the forward temporal force bounds the difference of imaginary parts of the relative quaternions by $2t$. Their positive scalar parts then differ by at most $10t$. A common transported frame is used in taking this derivative, held fixed at its value at the comparison point. Since $32\cdot12t<\eta/2$, either a pin with zero difference is reached or there are 32 weak times. Both are impossible. This proves the witness assertion.

## 4. Averaging with the actual marginals

For $0<\eta\le2$ and $C=1024+(6/5)^{192}$, in either single sample,
$$
                \Pr(W_i\ge\eta)\le C e^{-c\beta\eta^2}.
$$
The same bound holds conditional on all variables outside the space of rows from $i-1$ through $i+32$ (intersect the slab, place temporal links on their starting row). Indeed the signed version of SC55 (1) in LR55 has $I(1/2)>1/50$ for $\beta\ge2$. There are at most 32 such events and 192 force tests with LR55 (3), plus (2). All required free sets are in the indicated space. The bound implies $\mathbf E\exp(c\beta W_i^2/2)\le1+C$ under the same conditioning by integrating the tail. For times in one residue modulo 36 the spaces are disjoint, and successive conditioning multiplies the upper bounds. Use $d_i^2\le W_i^2+(W'_i)^2$ and Hölder over two marginals and 36 residues. This gives $(1+C)^{|I|/36}\le e^{2|I|}$ in (1), without multiplying the replica probabilities.

All bounds survive pinning the readings of a four-arc bridge and working strictly inside its arcs. They concern a fresh line given the original exterior, with exactly those pins. A cost averaged over this exterior is not yet a uniform estimate after changing the line pins, conditioning on an exceptional well or retaining a common slow exterior. The next test is to carry (1) through such boundary changes and then bound the remaining middle prediction.

## Sources and verification

[Bhattacharjee, Bhattacharya, Lockwood and Romanov, v5, Prop. 11.22, pp. 66–67](https://hexagonmath.org/pdf/2610.00341v5#page=66) prescribe a forest exterior, realize a periodic field by transverse links, complete a ten-step square, price opposite signs and test an odd vector. See LR55 §2 for the profile and small-ball correction. That prescribed-field obstruction does not assume a sampled Wilson exterior. The rotation above needs free transverse variables. Searches included Wilson line Poincaré, weak coupling and conditional correlations. No inference of novelty. [Finite diagnostics](split56.py) · [output](SPLIT56.txt). The adjacent-time defect test initially counted only one conflict. A new shift between two selected times collides on **both** sides, now tested explicitly. Finite checks do not verify the analytic statement or a mass gap.
