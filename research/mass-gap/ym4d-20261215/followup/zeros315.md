# ZF315. A complex coupling test for the slowest Wilson level

31 December 2026 UTC. Working argument following [WT315 §2](wilson315.md), with [checks](zeros315.py). Only the order at zero from the fixed-side calculation is needed. The large-coupling zero exclusion below is **open**. No empirical or independent verification.

## From finite traces to a uniform norm

At periodic spatial side $s\ge5$ use exactly WT315's isotropic Wilson SU(2) transfer. For complex coupling $z$ write $D_j(z)=\operatorname{Tr} T_z^j$ for the **raw** periodic integral. It is entire, $D_j(0)=1$ and $|D_j(z)|\le \exp(12js^3|z|)$ since every positive face costs at most two in absolute action per unit coupling. For real $\beta>0$ write $\rho_s$ for the largest eigenratio off the simple Perron vector.

Let $f$ be bounded and holomorphic on the unit disk with $f(0)=0$, $f(q)=\beta$ for some $0<q<1$. Suppose for an unbounded sequence of even $b$ at this fixed $s,\beta$ that
$$
 D_b(f(w))D_{2b}(f(w))\ne0\qquad (|w|<1).
$$
Then
$$
                         \rho_s\le q^4 .                              \tag{1}
$$
No lower bound on the complex absolute value of either partition function or control of the sequence across sides is required.

Indeed take analytic logs $g_j=\log D_j(f(w))$ vanishing at zero for $j=b,2b$. If $A_j=12js^3\|f\|_\infty$ then $\Re g_j\le A_j$. Apply Schwarz to $g_j/(2A_j-g_j)$ to get $|g_j|\le2A_j t/(1-t)$ on $|w|\le t<1$. The function $G=g_{2b}-2g_b$ vanishes to order at least $4b$ by WT315 (2) applied to one transposition at fixed side and $d=b/2$. The true physical normalization cancels in the ratio, so these are the Taylor coefficients of the raw log combination as well. Divide by $w^{4b}$ and use the maximum principle to obtain
$$
 |G(q)|\le 96bs^3\|f\|_\infty\frac{t}{1-t}(q/t)^{4b},\quad q<t<1 .
$$
On the real axis $G(q)=\log (Z_{2b}/Z_b^2)\le-\log Z_b$, where $Z_j=\operatorname{Tr}(T_\beta/\|T_\beta\|)^j$. Thus $\rho_s^b\le Z_b-1\le e^{|G(q)|}-1$. Take $b$-th roots along the given sequence, then $t\uparrow1$. This proves (1). In particular WT315's small disk of uniform holomorphy for ordinary periodic integrals gives $\rho_s\le(\beta/r_0)^4$ for $0<\beta<r_0$ on **all** sides $s\ge5$ by $f(w)=r_0 w$.

## Physical width and a converse obstruction

For $H,\Delta>0$ put $c=\pi/(4H)$ and use
$$
 f(w)=c^{-1}\operatorname{arctanh}\big(w\tanh(c(\beta+\Delta))\big),\qquad
 q=\tanh(c\beta)/\tanh(c(\beta+\Delta)).
$$
The image lies in $|\Im z|<H$, $|z|\le\beta+\Delta$ by the half-plane logarithm and the positive Taylor coefficients. Only this image needs testing. With inverse spacing $m$, the energy lower from (1) is
$$
 -4m\log q\sim8m(1-e^{-2c\Delta})e^{-2c\beta}
$$
as $\beta\to\infty$ for fixed $H,\Delta$. Thus at $\beta=A\log m+O(1)$, $A>0$, width $H=\pi A/2$ yields a strictly positive uniform physical lower if the hypothesis holds for every sufficiently late cutoff and every sufficiently large spatial side at each cutoff. The conclusion is an operator estimate after every wait, $\|R^{w+h}u\|\le q^{4h}\|R^w u\|$ on every centered vector. Take stationary time, spatial limit, then positive-delay Gram limits on a total match containing constants with strongly continuous translations, then decrease the earlier delay to zero. The lower would persist and give vacuum simplicity there. Neither interacting totality nor the zero hypothesis is established.

Larger fixed width would force all centered matched positive-delay signals to vanish and contradict a nonstatic strongly continuous match. Conversely, whenever $\rho_s>q^4$, **every** sufficiently large even $b$ has a zero of at least one raw trace inside the image. A single failing zero test need not imply a small gap.

For a sharp analytic control take the symmetric two-state Markov transfer with diagonal $(1+\lambda)/2$, off-diagonal $(1-\lambda)/2$ and $\lambda(z)=\tanh(c z)^4$. It is holomorphic on the tested strip, and $1+\lambda(f(w))^j$ is nonzero in the disk for every $j$. The energy rate attains the limiting bound as $\Delta\to\infty$. Replacing $c$ by $c'>c$ at the critical tuning makes the energy tend to zero. On the tested disk either a pole intervenes or the trace test must fail by the same argument on smaller disks containing $q$. More explicitly, zeros solve $\tanh(c'z)=\exp(i\pi/(4j))$ or any other $4j$-th root of minus one. Choose roots tending to $i$ to get zeros approaching $i\pi/(4c')$, strictly inside the tested image at sufficiently large $\beta$. This control is local in complex coupling and makes no claim to be an entire Wilson integral.

**Decision.** Search for zero exclusion only on the mapped disk at critical width, or exhibit Wilson zeros there that persist at long periods. A disk reaching farther than critical may contradict nontrivial matching. Even small-overlap hidden levels force eventual zeros by (1). Keep CT315's real positive method independent.
