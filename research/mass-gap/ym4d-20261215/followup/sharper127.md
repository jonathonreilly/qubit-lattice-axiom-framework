# SH127. A shorter polynomial for rare returns

21 December 2026 UTC. Working argument on [PR127 §§1–3](period127.md), with its original Wilson law, phase, fixed-window limit, event classes and positive buffers. Independent verification open. The sweep time is a number of redraws in the stationary phase.

Assume the common escape lower (3) there, $0<c\le1$, $n=\lceil am^2\rceil$, $a>0$. Put $\rho=\sqrt{1-c^2}$. For **any** order of the eight colors set $b=12$. If the first and last colors of the forward pass both update spatial links, one can take $b=10$ for the escape test using that order. Then on the same rare summand,
$$
 \boxed{\quad H|_{\mathcal H_{\rm r}}\ \ge\
 \frac1{b\sqrt a}\sup_{z>0}
 \frac{-\log[1-(1-\rho)\tanh^2 z]}{z} .\quad}                     \tag{1}
$$
For instance $z=\operatorname{arcosh}\sqrt3$ keeps exactly PR127's $\lambda(c)$ and replaces $96$ in its denominator by $b\operatorname{arcosh}\sqrt3$. The supremum is finite since the numerator is bounded by $2\log\cosh z\le2z$. For $c<1$ it is attained in the interior since the ratio tends to zero at both ends. For $c=1$ the supremum equals two by sending $z$ to infinity. This is an optimization within the displayed family.

## A chord at the upper end

For fixed $z>0$ and $n\ge2$ put $t=1/n$, $k=\lceil z\sqrt n/2\rceil$. Let $C_k(\cos\theta)=\cos(k\theta)$. Use
$$
 P(x)=\frac{C_k(2x/(1-t)-1)}{C_k((1+t)/(1-t))}.
$$
Then $P(1)=1$ and
$$
 \boxed{\qquad 1-P(x)^2\ge \tanh^2 z\,(1-x^n),\qquad 0\le x\le1 .\qquad}       \tag{2}
$$
Indeed $C_k(\cosh u)=\cosh(ku)$ by the same polynomial recurrence. The denominator is at least $\cosh z$ since
$\operatorname{arcosh}((1+t)/(1-t))=2\operatorname{artanh}\sqrt t\ge 2\sqrt t$.
For $x\le1-t$ the numerator has modulus at most one. For $1-t\le x\le1$, $P^2$ is convex. All roots of $C_k$ lie strictly below one, so on this interval its transformed square is a positive constant times a product of nonnegative increasing convex factors. The chord from $1-t$ to $1$ thus gives
$$
 1-P(x)^2\ge \tanh^2 z\,(1-x)/t\ge \tanh^2 z\,(1-x^n).
$$
For $n=1$ use $P(x)=x$. Only the squared deficit and $P(1)=1$ enter the iteration. The polynomial may change sign.

## Count just the layers that can move the time support

Use PR127's positive symmetric sweep $T$. Its individual color projections are conditional expectations. On a cylinder we may instead condition off just the updated links in that cylinder, since the link conditionals of a common color are independent given the remaining colors. This finite projection fixes every past test while those updated links lie strictly in the future. A temporal link's incident plaquettes use only the two times of its endpoints. Its update cannot enlarge the interval of time coordinates of the support. A spatial update can enlarge the interval by one layer in each direction. There are twelve spatial color steps per palindrome. Thus all powers through $k$ cost at most $12k$ layers at the lower time endpoint. If the two stated end colors are spatial, the middle projection repeats in every palindrome, and the outer projection repeats at each join. By idempotence this saves $2k-1$ spatial steps at power $k$. Each spatial extent still costs at most $16k$ layers.

For a rare shell representative $f$ use PR127's level-set comparison at any $0<c'<c$ and (2) on the sweep spectrum in $[0,1]$. This gives
$$
 \|P(T)f\|_2^2\le
 [1-(1-\sqrt{1-(c')^2})\tanh^2 z]\,\|f\|_2^2 .
$$
First translate by any fixed physical $\tau>bz\sqrt a/2$. There is room for the shell and all the powers while keeping the initial positive buffer, since $(bk+1)/m\to bz\sqrt a/2$. Every term preserves the translated reflected vector, hence so does their polynomial by $P(1)=1$. The full support enlargement is still bounded in physical units. Soft threshold back to the rare summand as in PR127. After each fixed number $j$ of repetitions take the common refinement, then $c'\uparrow c$. For an original raw unit the squared norm at time $j\tau$ is at most $[1-(1-\rho)\tanh^2 z]^j$. Send $j$ to infinity, use the spectral theorem and density, then decrease $\tau$ to its threshold. This proves (1) for each fixed $z$ before optimizing. No varying-degree polynomial is applied directly to a limiting physical vector.

The argument also works for PR127's moving height cutoff under its additional hypotheses. No escape estimate, upper on neutral heat or interacting continuum identification follows from (2). [Finite checks](sharper127.py) use rational polynomial evaluations, count the repeated colors and test the optimization numerically.
