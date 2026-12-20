# AQ114i. What the existing action coefficient buys for arbitrary bins

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working consequence of [BT114i](bins114i.md) af163a9b6 with the additional, unverified ordinary torus mean estimate [AN34 (1)](scalar34.md) 7bec01986 and its inputs. The unrestricted-coupling argument in BT114i does not use that estimate.

Retain the fixed lists, normalized variable $X$, $V=n^4$, $P,Q,Z$ and sufficiently distant separation of BT114i. Set
$$
        \delta_\beta=\beta^{-1-1/400},\qquad a=n^2\delta_\beta.
$$
For every fixed $p>1$ and **every** running,
$$
          \log\|Z\|_{L^p(Q)}\le C_p(1+a^2).
          \qquad a\to0\ \Longrightarrow\ \|Z-1\|_{L^p(Q)}\to0 .      \tag{1}
$$
Thus at any positive physical separation the maximal correlation for this record tends to zero whenever $n=o(\beta^{401/800})$, including exceptional couplings of TL114i. At $n=O(\beta^{401/800})$ the normalized return still vanishes uniformly on events of mass tending to zero. For $a\to\infty$ it vanishes already at masses $\le\exp(-C a^2)$ with a sufficiently large fixed $C$, by the fourth-moment likelihood and interpolation of BT114i §6. These are estimates on actual normalized probabilities, allowing any bin width.

## 1. Where the mean enters

The input used is $-u p'_L(u)=c+d/u+O(u^{-1-1/400})$ for large even equal-period tori of side $L\ge4096 u^{5/16}$, $c=9/2$, with the same $d$ throughout. Indeed AN34 uses $\lambda=\sqrt u$ and an error $O(\lambda^{-2-1/200})$. Take $L$ large for the entire interval $u/\beta\in[1/2,3/2]$, integrate first and pass to the thermodynamic limit. Secants then give the same bounds for any subgradient of the bulk pressure at $\beta$, including the one giving $e$ by TL114i (3). For $|v|\le1/4$,
$$
       p(\beta(1-v))-p(\beta)-ev
         = c\ell(v)+(d/\beta)v^2/(1-v)+O(\delta_\beta |v|).
$$
Only the explicit smooth part gained a second power. With the local curvature lower TL114i (7), the chessboard upper hence yields uniformly at small $t$
$$
                |M(t)-K(t)|\le o(1)|t|^2+C\delta_\beta|t|.          \tag{2}
$$
The bound includes the two-copy transform. If $a\to0$, at $t=u/\sqrt V$ the log error for fixed $u$ vanishes. For $\sqrt V |t|\to\infty$ the last term in (2) is $o(|t|^2)$ as well. These are precisely the central and intermediate uses of TL114i (2) in BT114i §§2,5,6, so the second claim in (1) follows.

## 2. Larger resolutions

Use the good densities $h,j$ and compact $K_0$ of BT114i §6. The same argument there removes exceptional sublaws at exponentially small $p$-norm cost at every coupling. Write $R=(|x|^2+|x'|^2)^{1/2}$. On the retained set there exist $c_1>0$, $C_1,C_2$ such that eventually
$$
        \frac{j(x,x')^p}{[h(x)h(x')]^{p-1}}
               \le C_1\exp[C_2(1+a^2)-c_1 R^2].                    \tag{3}
$$

First suppose $R/(1+a)\to\infty$. Pass to a subsequence with both scaled arguments converging. If either scaled limit is nonzero, use BT114i §4 directly. If both are zero, the joint upper uses tilts of total size $O(R/\sqrt V)$. The extra error in log from (2) is $O(aR)=o(R^2)$. For each argument of size comparable to $R$, the same holds at the perturbed tilts in BT114i §5. Hence (8) of that note gives the matching marginal lower bound. For an argument $x$ of size $o(R)$, one needs only $\log h(x)\ge-o(R^2)$.

For that last assertion, (2) at $t=\pm e_j/\sqrt V$ for each coordinate vector $e_j$ gives $E e^{\pm X_j}\le e^{C(1+a)}$. In the untilted release of uniform components of BT114i (3)–(5), a set of histories of probability bounded below therefore has $|D|\le C'(1+a)$ by Markov and tightness of the centered uniform sum. As $1+a=o(\sqrt V)$, for every $|x|=o(\sqrt V)$ this gives
$$
                h(x)\ge c_2\exp[-C(1+a^2+|x|^2)] .                \tag{4}
$$
This also holds on a sufficiently small fixed ball in scaled coordinates by BT114i (5). It pays $o(R^2)$ in the stated case. After selecting limits of $|x|/R,|x'|/R$ this exhausts all possibilities. Thus for all sequences with $R/(1+a)\to\infty$ the upper log limit in (3) divided by $R^2$ before bounding is strictly negative by a common amount, using the compact positive quadratic lower for $I$. By contradiction there is a fixed large $B$ for which Gaussian domination holds when $R\ge B(1+a)$ eventually. On the remaining ball apply (4) and the bounded joint good density, increasing $C_2$ to cover $c_1 R^2$. This proves (3). Integrate over both arguments as in BT114i (9) to conclude (1).

For instance by (2) and signed coordinate tilts of size a sufficiently large fixed multiple of $\delta_\beta$ when $a\to\infty$, the probability of $|X|\ge B a$ can be made at most $\exp(-C a^2)$ for any fixed $C$ by increasing $B$. This leaves action values of order at most $a$ in the central normalization on those large exceptional scales. A fixed number of such coordinates cannot resolve a whole Wilson box. No conclusion follows here about general small sets at the last crossing.
