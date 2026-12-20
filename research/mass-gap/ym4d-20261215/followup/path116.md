# WP116. A capped path estimate retaining the original three-row cut

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, weighted. Same-family working proof, independent and formal checks open. Continue [WT115](weighted115.md), [QT115](quantile115.md), [OM114](midpoint114.md), [WH114](heat114.md) and [WA115](area115.md). No framework or empirical premise. Both upper bounds at the physical calibration and an interacting construction remain open.

## 1. Result

Use the original isotropic pure Wilson SU(2) law, Haar probability and plaquette cost $\beta(1-\operatorname{ReTr} U_p/2)$, $\beta>0$, spatial side $s\ge8$ even and $4\mid T$, $T\ge8$. Write $K_a=R^a$ for the symmetric transfer with both magnetic halves, all temporal integrations and division by its actual Perron value. Use $Z_T=\operatorname{Tr}R^T$ and marginal $\eta(x)=K_T(x,x)/Z_T$ of the **ordinary** circle. At $1\le d\le T/4$ let $L_d$ be the raw row pair log density ratio to $\eta\otimes\eta$ and $A_n=E\min(n,(L_d)_+)$, $n\ge T$. Set $H=2+A_n$.

There is one gauge-invariant unit-vector map $f$ of one spatial row with
$$
 \operatorname{Var}f(X_0)\ge 1-1/Z_T,\qquad
 E\|f(X_h)-f(X_0)\|^2\le 64 hH/T,\qquad 2\le h\le T-2,\ h\ {\rm even}.       \tag{1}
$$
It is a square root of a true conditional density, with a lag chosen from $d+1,\ldots,T-d$. This uses the capped loss, even if ordinary information divided by $T$ diverges. It does **not** assert a cap bound on $D$ of OM114 at its prescribed lag.

In particular the original area implication OM114 (3) holds with this $H$, including all its repeated readings at stride two. With $\mathcal P_k$ as there, a version that gives the strict WT115 late affinity margin directly is
$$
 \boxed{\quad 1\le k\le T/(2^{18}H),\qquad Z_T\ge5/4
       \quad\Longrightarrow\quad
 \mathcal P_k(1/256)\le 1000\sqrt{\frac{\beta H}{kT}}.\quad}                 \tag{2}
$$
If the area strictly exceeds this upper at one permitted $k$, then
$$
 W_2(T/2)\le 2(1-Z_T^{-3/2})<2\left[1-(4/5)^{3/2}\right]<2-\sqrt 2.
$$
This uses WT115 §2 and data processing for the noisy code. In the opposite direction WT115 (3) still needs the stated mesh control. By WT115 (2), one may enlarge $H$ to $C(1+W_n(d))$ with the actual joint-prefix weight on the two rows. The short-period alternative $T\sim m^{3/2}$ and $n=S^3$ has $n\ge T$ on CQ111. The admissible window can still be empty. In particular a strict subcubic early power by itself does not guarantee $H=o(T)$.

## 2. A reference path and its full prefix

On the true circle read the path $X_0,\ldots,X_M$ for $M=T-d$. Denote its law by $P$. Introduce a comparison probability $Q$ on this same row path with density against product Haar
$$
    c^{-1}\sqrt{\eta(X_0)}\prod_{i=0}^{M-1}R(X_i,X_{i+1})\sqrt{\eta(X_M)},
    \qquad c=\langle\sqrt\eta,R^M\sqrt\eta\rangle\in(0,1].
$$
The true density uses the same product of transfer factors times $K_d(X_M,X_0)/Z_T$. No time-dependent approximation is made to $P$. Under $Q$ the transition given all preceding rows depends on the current row only, since the terminal factor is fixed. Explicitly, with $u_j=R^j\sqrt\eta$, the transition at $i$ is
$$
 Q_i(x,dy)=R(x,y)u_{M-i-1}(y)\,dy/u_{M-i}(x).
$$
Using just $\sqrt\eta$ at every step would generally fail to normalize.

For $1\le j<T$ put $g_j(x,z)=\log[K_j(x,z)/\sqrt{K_T(x,x)K_T(z,z)}]$. On the true pair at lag $j$,
$$
 E e^{-g_j}=\langle\sqrt\eta,R^{T-j}\sqrt\eta\rangle\le1,\qquad
 L_j=\log Z_T+g_j+g_{T-j}.
$$
Thus for $\ell=\log(dP/dQ)=g_d(X_M,X_0)+\log c$,
$$
                    E_P\min(n,\ell_+)\le A_n+1.                        \tag{3}
$$
Indeed $E(g_{T-d})_-\le1$ on this same endpoint pair by symmetry, $\log c\le0$ and $\log Z_T\ge0$.

Use squared Hellinger distance $h^2(p,q)=\int(\sqrt p-\sqrt q)^2$ with no half. Let $J$ sum these distances between the conditional laws under $P,Q$ of each successive row given the actual preceding rows, including the initial law. The chain rule for likelihoods gives
$$
                 E_P e^{(J-\ell)/2}\le1.
$$
At each step, conditional expectation of the inverse square root of its likelihood ratio is $1-h^2/2\le e^{-h^2/2}$. Iterate with all intervening predictions retained. Therefore $E_P(J-\ell)_+\le2$. Since $J\le2(M+1)\le2T\le2n$, (3) gives
$$
                          E_P J\le 2A_n+4=2H .                      \tag{4}
$$
All probability laws used here have positive continuous densities at fixed cutoff. This argument handles rare high log costs by bounding the entire conditional change along their paths, without introducing a separate exceptional-history term multiplied by the number of spatial links.

## 3. Removing the reference and choosing the lag

Write $q(x,dy)$ for the actual ordinary conditional of $X_1$ given $X_0=x$ without additional data. Under $P$, given the prefix through $X_i=x$ with $X_0=z$ and $i\ge1$, the next-row law is
$$
           p_a(x,z;dy)=R(x,y)K_{a-1}(y,z)\,dy/K_a(x,z),\qquad a=T-i .
$$
The part of the path already observed is retained in deriving this formula. It cancels because of the exact Wilson path factorization. Given $X_i=x$ the mixture of $p_a$ over $z$ is $q(x,\cdot)$.

For $a=d+1,\ldots,T-1$ put $D_a=E h^2(p_a(X_i,X_0),q(X_i))$. For any family of densities $p$ with mixture $\bar p$, set $b=E\sqrt p$. Then $b\le\sqrt{\bar p}$ pointwise, so
$$
 E h^2(p,\bar p)\le2(1-\|b\|^2)
                   \le 2E h^2(p,r)
$$
for any fixed density $r$. The last step is Hilbert-space variance minimization. Apply at fixed $x$ with $r=Q_i(x,\cdot)$ and integrate. By (4),
$$
                       \sum_{a=d+1}^{T-1} D_a\le4H .               \tag{5}
$$

Let $f_a(x)$ be the square root against Haar of the conditional density of the target $X_0$ given the row $X_i=x$,
$$
                 f_a(x)(z)=
          \sqrt{ K_a(x,z)K_{T-a}(x,z)/K_T(x,x)} .
$$
It has norm one. As in OM114 (2), pointwise Cauchy in $x$ gives
$$
       \|E_\eta f_a\|^2
         \le\langle R^a\sqrt\eta,R^{T-a}\sqrt\eta\rangle/Z_T
         \le1/Z_T.
$$
For $d+1\le a\le T-d$, compare $f_a(X_i)$ and $f_{a-1}(X_{i+1})$ to the **same** square root of the conditional density of $X_0$ given both rows. The mean squared distance of the first to that root equals $D_a$ exactly. Indeed condition first on $X_i$ and compute the squared Hellinger distance between the joint law of $(X_0,X_{i+1})$ there and the product of its two conditional marginals, using either variable first. For the second distance reverse the circle to obtain $D_{T-a+1}$. Hence
$$
 E\|f_a(X_i)-f_{a-1}(X_{i+1})\|^2\le2(D_a+D_{T-a+1}).
$$
Both index lists lie inside (5). Summing gives at most $16H$ on $T-2d\ge T/2$ terms. Fix a single $a$ for which the left side is at most $32H/T$. Translation and reversal let one compare $f_a(X_0)$ and $f_a(X_2)$ to $f_{a-1}(X_1)$ at that same price each. This gives a squared difference at most $128H/T$.

Finally the correlation at lag $h$ of a fixed real scalar coordinate is convex by the expansion in OM114 §1, with weights $r_l^{T-h}r_j^h|\langle l|f|j\rangle|^2/Z_T$ in the transfer eigenbasis. Thus the squared difference is concave and zero at zero. First project to finite dimension and then pass by bounded convergence. This proves (1) for the **same map** at all the stated lags.

## 4. The Wilson step and constants

Suppose $Z_T\ge5/4$. Take a real finite-dimensional projection retaining variance at least $19/100$ in (1). Projecting preserves the unit ball and every upper on squared differences. The expected conditional variance of this projected $f(X_0)$ given all other links is bounded by $144H/T$, using $f(X_2)$ as predictor. Apply WH114 (3) to obtain a smooth invariant unit-ball reading $U_f(X_0,M_0)$, where $M_0$ is the mean of the two neighboring rows transported by the actual temporal links to this frame. This uses the exact two incident temporal actions as a Gaussian bridge with the full return weight. The squared approximation error is at most $144H/T$ and $E|\nabla U_f|^2\le1440\beta H/T$.

Let $W$ be the mean of $k$ translates at stride two. Jensen using (1) for translations and the smoothing error gives $E|W-f(X_0)|^2\le576 kH/T$. Each link enters at most two summands, so
$$
                 E|\nabla W|^2\le2880\beta H/(kT),\qquad
                 \operatorname{Var}W\ge 7/50 .                     \tag{6}
$$
Indeed the square root of the variance is at least $\sqrt{19/100}-24/512$. Apply the Gaussian projection and threshold argument of WH114 §3. For independent field draws and an independent standard Gaussian vector $g$, $E|g\cdot(W-W')|\ge \sqrt{2/\pi}(7/50)$. The threshold integral of $2p_r(1-p_r)$ for $p_r=P(g\cdot W>r\mid g)$ has this value or greater. The part outside $[-4,4]$ costs at most $4e^{-8}/\sqrt{2\pi}$, and the unbalanced thresholds inside at most $16/256$. The integrand is at most $1/2$. Hence the expected length of balanced thresholds is at least $1/16$. Discard critical levels by Sard and apply coarea as in WH114. This gives (2) since $16\sqrt{2880}<1000$.

Alternatively, with $a_*, M_*,\varepsilon$ the amplitude, response norm and error of WA115, if $H=o(T)$ then
$$
            (1+M_*)\left(\sqrt\beta H/(a_* T)+\sqrt\varepsilon\right)=o(1)
$$
implies $Z_T<5/4$ eventually by (6) at the largest permitted $k$ and WA115 (3). On RL111 this asks for $M_*=o(T/H)$. No estimate of that response at intermediate precisions follows here. When only $Z_T<3/2$ is sought the original constants of OM114 follow immediately from (1) and WH114 §§2–3.

## 5. Controls and decision

* For rank one the true pair is independent and all maps are constant. A symmetric binary transfer with physical energy $S^{-2}$ and $T/m=o(S)$ converges to the uniform equal pair at every relevant lag. Its square-root map has limiting variance $1/2$ and vanishing increments. Its half-period $W_2$ tends to $2-\sqrt 2$. This is compatible with (1), and shows why the additional area or response lower is essential. These transfer controls do not supply the Wilson geometric step.
* For the nonzero free massless oscillators at $2d/m\sim C\log S$, $T\ge4d$, order $(S/\log S)^3$ independent Gaussian pairs have correlation at least $1/(2e)$ by OM114 §3. The affinity to the product for one such pair of correlation $r$ is $(1-r^2)^{1/4}/\sqrt{1-r^2/4}$ by Gaussian integration, uniformly below one. The product affinity is at most $\exp(-c(S/\log S)^3)$. Apply Markov to $e^{-L_d/2}$ to obtain $A_{S^3}\ge c'(S/\log S)^3$ eventually, ruling out a strict early power in that control.

**The two caps may differ.** Use $n=T$ in (1)–(6), independently of $n=S^3$ at the very same lag for the early test. Thus the response route asks only for $A_T/T\to0$ and $M_*=o(T/(2+A_T))$ on RL111. Here $A_T/T\to0$ is exactly $(L_d)_+/T\to0$ in probability. One may use the same code with two different exponents in WT115. No second period is required.

The improvement over the uncapped midpoint criterion can be strict even for strictly positive finite symmetric PSD transfers. Use $T\sim m^{3/2}$, $S=m^{11}$ and $1\le d\le T/4$. Put $N=T^3$, $p=1/T$ and $B=\Pi+e^{-1/T}(I-\Pi)$ on two fair signs with $\Pi$ uniform averaging. Begin with the direct sum of a singleton of value one and $\alpha B^{\otimes N}$ where
$$
             \alpha^T(1+e^{-1})^N=p/(1-p).
$$
The ordinary circle lies in the second summand with probability $p$. There it is a product of $N$ genuine sign circles. Thus $A_T\le-\log(1-p)+pT=O(1)$. The ordinary information is the binary entropy of $p$ plus $pN$ times the one-sign information. At lag $j$ the sign correlation is
$$
              r_j=(e^{-j/T}+e^{-(T-j)/T})/(1+e^{-1}),
$$
bounded below absolutely. Hence $I_d\asymp T^2$. On that summand $L_d\le\log(1/p)+N\log2$ by uniform sign marginals. Therefore $A_{S^3}\asymp T^2$ too, using $T^3=o(S^3)$ and $E(L_d)_-\le 1$.

For the midpoint $D=I(X_0;X_{T/2+1}\mid X_2)$ of OM114 the conditioning row already identifies the summand. In one sign write $X=X_0,Y=X_2,Z=X_{T/2+1}$. The event $X\ne Y$ has probability $(1-r_2)/2\asymp 1/T$. On this event the two equal arcs from $X,Y$ to $Z$ in the complementary bridge make the conditional sign $Z$ uniform given $X,Y$, whereas given just $Y$ its mean is $r_{T/2-1}Y$. Its divergence on the event is $-\tfrac12\log(1-r_{T/2-1}^2)$, bounded below away from zero. Thus $D\ge c pN/T=cT$. OM114's $H$ from that $D$ has no admissible window, while (2) with $n=T$ allows $k$ of order $T$. The early $A_{S^3}$ still has a strict subcubic power.

The direct sum has $Z_T\to 1$. One may also tensor it with the independent collapsing sign of physical energy $S^{-2}$. This changes $A_T$ by at most an additional constant in the upper bound and preserves all orders just stated by additivity of ordinary and conditional information and the sign log-density upper $\log2$. Now $Z_T\to2$ and raw half-period affinity tends to $1/\sqrt2$, since the singleton contributes $(1-p)^{3/2}\to1$ to the direct sum affinity. Finally add $\epsilon\mathbf1\mathbf1^t$ to the transfer and renormalize by its top. For each fixed finite size choose $\epsilon>0$ sufficiently small that all displayed costs, affinity and trace change by $o(1)$ along the sequence, by continuity. Capped expectations extend at vanishing joint cells by the bound $n$ times that cell's probability. This gives the stated strictly positive examples. Neither example supplies a Wilson curvature or area estimate.

For the same $T$ and the same actual coupling, seek (2)'s strict reverse inequality for some window, or the intermediate WA115 response bound against the capped $H$. Prefer the original OM114 value if its midpoint information can be bounded more sharply, especially when the new $k$ range is empty. The full weighted early estimate, late margin, nontrivial interacting identification and entire physical complement gap remain open. The only load-bearing geometric inputs here are the indicated Wilson arguments. Main code search for Wilson posterior row, open PR search for Wilson entropy and web search for Wilson SU(2) conditional distribution information decay returned no matching estimate in the material found. No external result was imported from this search.


[Exact checks](path116.py) enumerate three binary circles with the true nonstationary marginal and compare both orders of the conditional affinities. Python 3 output was `WP116 exact path, reversal, conditional affinity and margin checks pass`. Algebra only.

## 6. Whole weighted bit lists at every intermediate lag

A version of (5) works at growing conditional-history caps. Let $b\ge 2$, $n\ge T$, and for densities $p,q$ put
$$
 D_b(p,q)= b\big(1-\int p^{1-1/b}q^{1/b}\big).
$$
Then
$$
 \boxed{\quad\sum_{a=d+1}^{T-1} E D_b(p_a(X_i,X_0),q(X_i))
       \le 2(e+bT/n)(A_n+2),\qquad 2\le b\le n.\quad}                  \tag{7}
$$
At $b=2$ the integrand is precisely the squared Hellinger distance of (5), with a less favorable constant. For $n=S^3$ this gives a loss bound at the much larger conditional cap $b=S^3/T$ **simultaneously** for all lags in the sum. The sum has no extra factor of $T$ at this choice.

Use the reference path $P,Q$ of §2 and let $\ell_{\le i}$ be the prefix log likelihood. For predictions $P_i,Q_i$ of the next row,
$$
 \sum_{i=1}^{M-1} E_P e^{-\ell_{\le i}/n} D_n(P_i,Q_i)
             \le D_n(P,Q)\le A_n+1 .
$$
This is the exact telescoping of WT115 (1) for general rows, dropping two nonnegative terms, followed by (3). The function $b(1-e^{-x/b})$ increases with $b$ for every real $x$, so $D_b\le D_n$. For $\ell_{\le i}\le n$ one may thus charge $D_b$ at price $e$. For the other histories,
$$
 nP(\ell_{\le i}>n)\le E_P\min(n,(\ell_{\le i})_+)
 \le E_P\min(n,\ell_+)+E_P(\ell_{\le i}-\ell)_+\le A_n+2.
$$
Indeed $E_P e^{\ell_{\le i}-\ell}=1$ by conditioning on the prefix. Use $0\le D_b\le b$ on that event. This proves (7) before mixture replacement, without the outside factor two.

For the replacement at fixed $X_i$, put $t=1/b$, $r=1/(1-t)$, $p=P_i$ with random target, $q=E p$ and $g=E p^{1-t}\le q^{1-t}$. Then
$$
 \int g q^t\ge\int g^r=\|g\|_r^r,\qquad
 \int g Q_i^t\le\|g\|_r\le1.
$$
Consequently $E D_b(p,q)\le r E D_b(p,Q_i)$ and $r\le2$ as needed.

The left of (7) still bounds the corresponding sum after applying separate private channels to the target and next row, retaining the actual middle row. Indeed each summand is conditional $D_b$ of their joint against their conditional marginal product, and Hölder gives data processing. Thus on **each** coded pair one may use the whole positive WT115 (1) sum with both real prefixes and conditioning also on $X_i$. The loss at all such intermediate predictions is paid by the early two-row cap. This is not an upper on that early cap, nor an instruction to replace the original weights by those of independently sampled histories.
