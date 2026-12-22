# HS167i. Both frames at growing inverse coupling and the actual force window

22 December 2026 UTC. OpenAI Codex. Working estimates in [DP167i](power167i.md) notation. The growing-coupling improvement uses exactly the short axial bounds from [HP162i §§4–5](powers162i.md) on [SQ160i (1)](pressure160i.md)'s inputs. The fixed-coupling bound needs no short-window hypothesis.

## 1. Compare a rotated cylinder to an actual shift

At all finite couplings and fixed spectators,
$$
                        A_{\sqrt2}(n)\le 2 A_1(n) .                   \tag{1}
$$
In D take the two periods $(n,n),(-l,l)$ with $l$ a multiple of $n$. Replace the second by $(0,2l)$, an integer basis change of determinant one. The partition is the ordinary axial trace of $T_{2l}^n$ with a tangential translation by $n$ or its inverse, according to the sign convention for closure. This is the same set of links and faces by [PS §1](projection167i.md). Its absolute value is at most the untwisted trace by positivity of the transfer and unitarity of the translation. Divide log by $Bl$ and send $l$ to infinity. The two bulk subtractions agree since $f_{\sqrt2}=2f_1$. This proves (1) without comparing a twisted ground state to an ordinary ground state.

## 2. Use the small heat at the start

Fix $0<e<1/12$ and sufficiently large $\beta$. Put $M=\lfloor\beta^{1/2-e}\rfloor$, $K=M^3$, $b=\log(1+\beta)$, $b'=b\log(2K)$ and let both spectator lengths be at least $M$. Use HP (2) only for
$$
       A_1(n)\le C_e b\, n^{-3}\quad(4\le n\le M).
$$
This is the sixteen-corner pressure subtraction, before the old arc argument. Use (1) and monotonicity to get for both frames $A_h(n)\le C_e b/K$ at $n\ge M$, hence $\sum_{k=4}^{C_0K}A_h(k)\le C_{e,C_0} b$ for every fixed $C_0$. With the **new** exponent $p$ in DP (1),
$$
          A_h(n)\le C_e b' K^{p-1} n^{-p}\qquad(n\ge K).              \tag{2}
$$

Here are details of restarting the comparison. By PS (3), $P(u,v)\le C_e b$ at bounded aspect and $4\le u,v\le C_0 K$, including when $v>M$ by the sum just obtained. Dependence on fixed aspect and $C_0$ is understood. In DC (2)–(3) use the midpoint split down to bounded lengths as in DC §4. At each of the $O(\log(2K))$ levels the total coefficient on children is at most one and the additive cost at most $C_e b$. Thus $Q_+(m)=\max(Q(m),0)\le C_e b'$ up to $C_0 K$ in both frames.

Take the supremum in DP §2 only at $z=hm/K\ge1$, with denominator $b' W_\epsilon(z)$. It is finite by DC §4. At large $z$ use DP (4), $v=\lfloor m/6\rfloor$, but in the sum keep the actual $H_h(k)/k$ when $\sqrt2 h k<K$. This part costs $O_e(b)$. For the remaining terms the additive cost after substitution is $O_e(b\log(2z))$. The operator on $W_\epsilon$ is now restricted to arguments at least one. Formula DP (5) still holds on each of its three powers with bounded error independent of $K$. Indeed for power $a>0$ the deleted sum costs at most
$$
             C K^{-a}\sum_{k\le K}k^{a-1}=O_a(1).
$$
The power at the larger child is retained. Therefore DP (6) holds with $hm$ replaced by $z$, above an absolute threshold. At bounded $z\ge1$ use the midpoint estimate on $Q_+$. The supremum argument now gives $Q_+(m)\le C_e b' z^{1-p}$ there and above, after $\epsilon\downarrow0$. The first line of DP (4) yields (2) for $n\ge 4K$ with odd arguments covered by monotonicity. The interval starting at $K$ uses the earlier plateau.

On a periodic spatial cube with $q=\min(s,t)\ge K$, $s,t$ even, the normalized log heat divided by $s^3$ is likewise at most $C_e b' K^{p-1}q^{-p}$. For $s\ge t$ this follows from the four-tile estimate in DP §3 and PS (3), using the bounded sum below $K$. Otherwise decrease the period to $s$.

## 3. Space first

For any $\eta>0$,
$$
 \boxed{\quad
 a_\beta(n)\le C_\eta\left[n^{-3}+
         (1+\beta)^{-3(1-p)/2+\eta} n^{-p}\right],\qquad n\ge4 .
 \quad}                                                               \tag{3}
$$
For $n\ge K$ choose $e$ so $3e(1-p)<\eta$ and absorb both logarithms. For $M\le n\le K$ use $b/K\le b K^{p-1}n^{-p}$. For $4\le n<M$ use the short axial $O_e(n^{-3})$ after space first in HP §5. This last input takes the eight spatial corners at lengths $\lceil nb\rceil$ and twice that, with the smaller fixed power margin required in SQ. Bounded couplings use DP directly. Thus $\sup_{\beta>0}a_\beta(n)\le C n^{-p}$. The proof does not identify the correct coupling as a function of physical spacing.

At even period $n$ the [FR62 (1)](force62.md) integrated mean over the entire independent link heat noise interval equals $(2G_n-G_{2n})/(3s^3)$, for the full tilted squared difference $d_{s,n}$ there. Its spatial limit is between $a_\beta(n)/3$ and $2a_\beta(n)/3$. Hence for any fixed $a>0$, the mean $J_{s,n}$ on $[0,an]$ obeys
$$
              \sup_{\beta>0}\limsup_{s\to\infty}J_{s,n}
                        \le C a^{-1} n^{-1-p}.                         \tag{4}
$$
For this bound retain the true tilt at each noise time, use nonnegativity to extend the integral and divide by $an$. In particular the coefficient of the earlier $n^{-1-p_*}$ vanishes also uniformly in coupling after the spatial limit. At fixed coupling this conclusion uses just DP and FR. For the count of positive normalized transfer eigenvalues with energies at most $xs^3$, the limsup of the log count per site is $O(x^{p/(1+p)})$ uniformly after the same limits. Multiply the trace at $n=\lceil x^{-1/(1+p)}\rceil$ by $e^{nxs^3}$ for $x\downarrow0$. No Legendre equality, existence of a count limit or lower estimate on overlaps is needed.

The fixed-coupling exponential in FR (7) remains missing. At logarithmic running in the proposed inverse spacing even (3) permits the logarithm of the heat on a fixed physical cube to grow. A finite collection of light states can be invisible in the thermodynamic count.
