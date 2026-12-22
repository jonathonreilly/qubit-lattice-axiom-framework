# HP155i. Action tails with every power below four

22 December 2026 UTC. OpenAI Codex. Working proof on [HC155i](harmonic155i.md), [RC155i](replica155i.md) and [BG107a (8)](bulk107extra.md). This sharpens the fractional power of the unpinned estimate. The two-path result below applies to whole holes of fixed size. We need no control on the probability of the retained data.

## 1. Uniform estimates

Let $R=\lceil 8\beta^{1/4}\rceil$, $U=\lceil\beta^{1/3}\rceil$, $D=100U$ as in RC. Use the unscaled Wilson face cost and write $H_l$ for its sum inside a closed four-cube of integer radius $l$. For every $0<p<4$ and sufficiently large $\beta$, under arbitrary pins clear of an embedded radius-$12R$ neighborhood of the center,
$$
       \Pr\{H_l>C_p[(l/R)^p+x/\beta]\mid\text{pins}\}
                     \le C_p e^{-c_p x},\quad 1\le l\le R,\quad x\ge0. \tag{1}
$$
This version needs only the ordinary Wilson specification. At fixed $l$ the mean is $O_\epsilon(\beta^{-1+\epsilon})$ for every $\epsilon>0$. We do not assert the endpoint $p=4$.

Here is the resampled version. On the stationary cylinder with $s>300U$, fix an integer $h\ge1$, $16h\mid s$. Delete from row zero every edge in each of any collection of spatial cubes of side $h$ whose lower corners are on a common translated grid of spacing $16h$. Read all other links as $S$. Use the two copies in RC §1, pinned on $A_D$ **only**. At each deleted cube's lower corner
$$
       \Pr\{H_l^B>C_{p,h}[(l/R)^p+x/\beta]\mid A_D\}
                  \le C_{p,h} e^{-c_{p,h}x},
                       \quad 1\le l\le R,\quad x\ge0 .               \tag{2}
$$
The constants do not depend on the number of cubes or the specific mask. This is a single-center tail uniform over centers. It does not assert independence across centers.

## 2. Price of the local defect

On $Q_n$ with outer surface fixed, let $M$ be the minimum action subject also to the retained disk links in the second version. Write $\mathcal D_n=H_n-M$. For (2) use radii $n\equiv8h\bmod 16h$ so every hole meeting the disk is inside with its collar. Condition additionally on all of $A$ and on the exterior of $B$ including its surface. For (1) condition just on the exterior. Uniformly in these data,
$$
 \int e^{-\lambda\beta H_n}\le(C_\lambda\beta^{-3/2})^k,\qquad
 \int e^{-\beta H_n}\ge(c\beta^{-3/2})^{k+u}e^{-\beta M-C n^4}         \tag{3}
$$
for each fixed $0<\lambda<1$. Hence for every fixed $\zeta>0$,
$$
 \Pr\{\mathcal D_n>\zeta H_n+C_\zeta(n^4+n^3\log\beta+x)/\beta\}
                                      \le e^{-c_\zeta x}.            \tag{4}
$$
Write $u\le C n^3$ for the number of disk coordinates integrated, including the whole disk in the ordinary version. Use the RC count $k$ for the others. The lower bound in (3) follows by taking independent caps of radius $\beta^{-1/2}$ around a minimizer in forest gauge. The linear variations sum to zero over the whole action by minimality. Along simultaneous geodesics from that point the second derivative is $O(n^4/\beta)$ by bounded incidence. For the numerator choose $0<\lambda<\min(1/2,\zeta/2)$ fixed and split off $e^{-\lambda\beta H_n}$. Its integral costs at most $(C_\lambda\beta^{-3/2})^k$ by the triangular independent faces of RC §2, conditioning also on the disk in the Haar reference. On the event of (4),
$$
 (1-\lambda)H_n\ge M+(\zeta-\lambda)H_n
                            +C_\zeta(n^4+n^3\log\beta+x)/\beta .
$$
Division proves (4). With a fixed half-coupling split this method would charge half the entire action. The freedom to choose the split will be important.

## 3. Starting the improvement

In the second version fix an odd integer $M_0\ge11$, to be made large depending on $p,h$. Use the radii $n_i=8h M_0^i$. At each of them (3)–(4) refer to the same retained $S$. The outer members of this sequence used below will have size at most $\gamma R$ for a small fixed $\gamma>0$. At any $8h\le n\le R$, RC (1) with $m=n$ and **one center** gives a bound on $H_n^B$ with power $a>0$. To see the cut condition, in every $(b,2b]$ for integer $b\ge8h$ take radii whose distance from $16h\mathbb Z$ exceeds $h$. These have a fixed positive density by counting complete periods and at most $2h+1$ losses on the remainder. Each rim is retained. All missing edges are singletons.

In particular at the largest $n_i\le\gamma R$ the ratio $n_i/R$ lies between $\gamma/M_0$ and $\gamma$. Thus $L$ in RC is bounded in terms of the fixed choices, and
$$
 \Pr\{H_{n_i}^B>C_0\gamma^a+C_{\gamma,M_0}x/\beta\mid A_D\}
                                                     \le e^{-c x}. \tag{5}
$$
Here $C_0$ is independent of $\gamma,M_0$. For $A$ use BG107a (8) with buffer $R$. The same unpinned estimate starts the ordinary case with $h=1$ in the sequence. Consequently, by first choosing $\gamma$ small and then $x\le c_*\beta$ with sufficiently small fixed $c_*$, the two actions at this largest scale are small enough for HC (1) with probability at least $1-Ce^{-cx}$. All smaller concentric actions are then small simultaneously.

## 4. Iteration

Prove (1) first. For (2) use (1) on $A$ with some $p<p'<4$. Square HC (1) with $l=n/M_0$. Choose $M_0$ large so the constant times $M_0^{-4}$ in front of $H_n$ is at most $M_0^{-p}/8$. Then choose the HC error $\xi$ small, and finally $\zeta$ in (4) small enough to absorb the coefficient of $H_n$ from the defect into the same order. This fixes the smallness threshold and minimum radius in HC before choosing $\gamma$ above. For $n$ above that minimum, except on the indicated tails, we obtain with $X\ge0$
$$
 H_{n/M_0}\le \tfrac12 M_0^{-p} H_n
           +C_{p,h}\big[(n/R)^{p'}+X/\beta\big].                   \tag{6}
$$
Indeed $n^4/\beta\le C(n/R)^4$ and $n^3\log\beta/\beta\le C_{p'}(n/R)^{p'}$ uniformly for $1\le n\le R$. The latter follows by checking the endpoints after division. For the second copy the term $H_n^A$ has the required bound from (1) conditional on $A_D$ alone, and (4) still holds there after integrating over $A$ and the second exterior. The deterministic smallness of the two fields follows on the event of §3. There is no assumption of independence across scales.

For a given $l$, start at the smallest member $n_*$ of the sequence at least $l$ and above the HC minimum radius. Thus $n_*\le C_{p,h}l$. At $n=n_*M_0^i$ for $i\ge1$ use $X=x+i$ in (6). The union bound is $C e^{-c x}$ and summing the recursion gives
$$
       H_l\le H_{n_*}\le C_{p,h}\big[(n_*/R)^p+(1+x)/\beta\big].
$$
Use $(n/R)^{p'}\le(n/R)^p$ and the geometric factor $1/2$. The top term uses (5) and $n_{\rm top}\ge\gamma R/M_0$. If $n_*$ exceeds this top radius, use RC directly at $l$ in (2), since $l/R$ is then bounded below for large $\beta$, and BG107a directly in (1). Absorb $1/\beta$ into the power. For $x>c_*\beta$ use RC at the top or at $l$ if larger, or BG107a for the ordinary estimate, absorbing the constant in front of the original fractional power into a larger coefficient of $x/\beta$. This proves both tails.

The argument improves the exponent by using local near-minimality at all inner scales, additional information beyond the scalar recursions of BG107a. It does not give an exponential correlation length or global control of a spectrum. Independent review pending.
