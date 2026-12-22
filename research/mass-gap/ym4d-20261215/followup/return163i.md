# RT163i. What remains of rare return after localizing the change

22 December 2026 UTC. OpenAI Codex. Working proof using [LC163i](local163i.md), [MI163i](middle163i.md), [RP159i §§2–3](return159i.md), [SR161i §§2–5](return161i.md), [AR160i](area160i.md) and [SX161i](sharp161i.md). Verification pending. Use MI §1's stationary Wilson SU(2) laws and $0<\eta<1/40$. There are two different scales in this note.

## 1. Complete records before a possible crossing

For $m\to\infty$, $m\le\beta^{1/2-\eta}$, let $\mu$ also denote the ordinary law on a fixed finite list of records of widths $O(m)$, within a box of width $O(m)$, with mutual distances at least $c m$, $c>0$. Write $\nu$ for **one common** infinite free field with the separate local nonlinear observations of LC (1) and independent Haar vertex gauges. Use prescribed paddings of order $m$ small compared with the separating distances. For $m<\beta^{1/5}$ one can use the linear experiment of RP instead. For arbitrary Borel sets $A$ on all these links and any fixed $0<a<1$,
$$
 \begin{split}
   \mu(A)&\le(1+o(1))\nu(A)^a+e^{-\beta^{1-\eta}},\\
   \nu(A)&\le C_a\mu(A)^a+e^{-\beta^{1-\eta}} .                     \tag{1}
 \end{split}
$$
In particular this gives log equivalence when either negative log diverges and is at most $\beta^{1-\eta}$, by using (1) with a smaller margin before taking $a$ up to one. In this application take the same experiment on both sides of the change of margin.

Here is the transfer to the ordinary law. For $m<\beta^{1/5}$ apply RP (2) with sufficiently small margin. Else first use invariant tests. Take $n$ a sufficiently large fixed multiple of $m$ and use the logarithmic geometry of LC §1 at margin $\eta/2$. Double and shorten as in RP (4) with the pressure subtraction of SR §3. Equivalently use the finite-array proof of MI (4) for one marked cell with LC's logarithmic parameters. This costs $e^{CJ/K^4}$ times the $K^4$th root of the periodic probability of simultaneous occurrence. By LC (2) the independent cells on the right have probability $\nu(A)^{K^4}$ for that event, with reflections carrying the cutoffs, and taking the root of the additive error preserves the stated margin. This proves the first inequality.

For the reverse add an enclosing tangential surface at radius $Dm$ for a sufficiently large fixed $D$. The Wilson filling inside, with its specified pins, gives $A$ conditional probability at most $2\mu(A)$ on a surface event $B$ of mass at least $1/2$. This holds also for that filling on a larger comparison torus. Use LC with one occupied patch, enlarged by a fixed factor, and $B$ as a separate record. Keep the **same** cutoffs for $A$ and use a collar of width, say, $m/10$ at $B$. The first inequality on $B$ gives $\nu(B)$ bounded below. On the torus $A\cap B$ has probability at most $2\mu(A)$, so LC gives $\nu(A\cap B)\le C_b(2\mu(A))^b+e^{-\beta^{1-\eta/2}}$ for any fixed $b<1$. The free field inputs on the two padded regions have whitened cross matrix of Hilbert–Schmidt norm $O(1/D)$ by the two cutoffs in RP §3. The outer cutoff may extend another $Dm/4$. Thus $\nu(A)\nu(B)\le C_b\nu(A\cap B)^b$ by increasing $D$ before the cutoff limit. This applies since (1) of LC acts separately on the two padded lists. Take $b^2>a$. For noninvariant tests average over vertex gauges and integrate invariant level sets, using concavity. This proves (1). The argument works as well for a single box including **every interior link**. The change kept in LC is needed there.

Take two full reflected boxes of width $\lfloor Am\rfloor$ at time separation $t\ge b_0m$ between nearest rows, for fixed $b_0,A>0$. For each invariant event of mass $p$ and every integer $j\ge1$ the stationary artificial record transition $K_t$ satisfies
$$
 \boxed{\qquad
 \frac{\langle1_E,K_t^j 1_E\rangle}{p}
         \le C p^\delta\qquad
          (e^{-\beta^{1-\eta}}\le p\le1)
 \qquad}                                                          \tag{2}
$$
for a fixed $\delta>0$. Indeed take distant gap $t_0=\lceil Dm\rceil$. Use (1) with a smaller margin, separately and jointly. The two padded free boxes have whitened cross norm in Hilbert–Schmidt at most $C_A/D^2$ by RP §4, giving a bounded tenth likelihood moment for large fixed $D$. With both comparison powers $9/10$ the joint Wilson mass is at most $C p^{729/500}+C e^{-c\beta^{1-\eta/2}}$, hence $\le C' p^{7/5}$ here. Reflection and positive transfer interpolate with the zero-gap bound $p$ by the scalar spectral measure. Larger gaps use monotonicity. Finally $0\le K_t^j\le K_t$ as forms, proving (2). In particular the upper on $p$ need never be sent to zero before the coupling changes.

For comparison, in the range $m\le\beta^{1/3-e}$, fixed $e>0$, SR gives this with **all** $p>0$. At larger scales the upper $p\exp(U)$ from SX can still be combined with (2), where
$$
 U=C_{\epsilon,A,b_0}\beta^\epsilon
            (m^3\beta^{-1/3}+m^2\beta^{1/3}+\beta).
$$
For $m=\lfloor\beta^{2/5}\rfloor$, the middle term before the loss has power $17/15$. Thus the two estimates allow a band of unresolved rarities. The log cost $C_D m^3$ of AR (2) would have power $6/5$ there. Neither estimate absorbs the additive error. Any growing last crossing at the stated levels lies outside (2)'s size range by LS160i §5.

## 2. At a growing last crossing, even for the extreme tail

Now take $m$ as in MI §1, including a proposed growing last crossing. Put $l=\lceil\beta^{1/2-\eta}\rceil$ and let $B$ be the whole link array in a cube of width $O(l)$ with time clearances $\ge c m$ to invariant endpoint factors $h_\pm$ as in MI (2). Suppose $c_0\ge c_*>0$ uniformly. Let $z=dQ_B/d\mu_B$. Then for any fixed $r\ge1$ and $0<s<2\eta/5$,
$$
      0\le D(Q_B\Vert\mu_B)\le E_{Q_B}|\log z|,\qquad
                E_{Q_B}|\log z|^r\le C_{r,s,c_*}\beta^{-s}.         \tag{3}
$$
We may also use any restriction of the box. This estimate concerns the two-ended law, even when the endpoints are much rarer than the floor in (2).

First, for each $0<a<1$ and every event $A$ on $B$,
$$
          Q_B(A)\le C_{a,c_*}\mu_B(A)^a+e^{-\beta^{1-\eta}} .        \tag{4}
$$
For invariant events use MI (4) with LC's **logarithmic** grid, $n$ a large multiple of $l$, and margin $\eta/4$. Fit the full cell inside the two time clearances since $l\log^5\beta=o(m)$. The insertion of $1_A$ between the normalized vectors costs at most its operator norm divided by $c_*$. LC (2) and taking the root bound this by $C\nu(A)^b+C e^{-c'\beta^{1-\eta/2}}$ for any fixed $b<1$. Apply (1)'s reverse comparison with margin $\eta/2$ and powers sufficiently close to one. Average gauges to obtain (4) as before.

Next the DLR bound AR (1) at twice the enclosing radius gives $z\le\exp(C(l^3+\beta))$ almost surely, since both tilts are outside and both marginals are mixtures of the same pinned kernels. This step caps the cost of the entire exception, independent of how large $m$ or $-\log p$ may be. Apply (4) at $a=1/2$ to $\{\log z>t\}$ of ordinary probability $\le e^{-t}$. Its tilted probability is at most $C e^{-t/2}+e^{-\beta^{1-\eta}}$. The negative tail under $Q_B$ is at most $e^{-t}$. Both tails are also bounded by $C\|Q_B-\mu_B\|_{\rm TV}/\min(t,1)$ by integrating $|z-1|$ there. Use MI (2) at $s<s'<2\eta/5$. In the layer integral up to $L\log\beta$ these latter bounds capped by one cost $O(\beta^{-s'}(1+\log\beta)^{r+1})$. Above this use the exponential tails with $L$ large and the polynomial cap for the positive tail exception. This proves (3). The argument did not estimate the reverse entropy.

## 3. Where the information must still be

For endpoint events of equal probability $p$, take the factors to be indicators divided by $\sqrt p$. Between them enclose the earlier endpoint in a finite rectangle whose last time face is halfway across the gap and whose other sides are far enough to contain that endpoint strictly inside. Let $S$ be its full tangential boundary and $B\subset S$ the spatial disk of radius $l$ on the middle face, enlarging the rectangle transversely as needed. Then
$$
 \int D\big(Q(dS_{\rm rest}\mid B)\Vert\mu(dS_{\rm rest}\mid B)\big)\,dQ_B
                       \ \ge\ \log(c_0/p)-C_{s,c_*}\beta^{-s}.       \tag{5}
$$
Indeed the two event indicators are conditionally independent given $S$ by the finite Gibbs filling, including for a mixture of states. If their conditional expectations are $g,h$, then $z_S=gh/(p c_0)$, so $E_\mu\sqrt{z_S}\le\sqrt{p/c_0}$ by Cauchy. Jensen under $Q_S$ gives $D(Q_S\Vert\mu_S)\ge\log(c_0/p)$. Use the entropy chain rule and (3). For a normalized nonnegative bin supported on probability $p$ the same reasoning uses its first norm $\le\sqrt p$ and its actual pairing $c_0$.

Thus even after observing a dense mesoscopic part of an actual separator, nearly the entire required divergent entropy is still in the conditional law on the rest if such a pair survives. Neither the chain rule nor subadditivity gives an upper by adding the separate marginal costs of the pieces. The other faces need not even be between the endpoints. No existence of the proposed crossing, strict [CR60 (2)](critic60.md) bound on complete records there, or physical spectral edge is established.
