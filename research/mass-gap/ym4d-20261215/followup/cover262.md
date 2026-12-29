# SC262. A surface error for a translated thermal partition and a Wilson lower on its loss

29 December 2026 UTC. Working proof on [HC262](half262.md), [RT218 §7](tensor218.md), [HD210b (1)](density210b.md) and [CR62 §1](critic62.md). [Checks](cover262.py). No choice of phase or empirical input in the finite inequalities.

## 1. Cyclic orders on a common cover

Use the same ordinary isotropic Wilson SU(2) model, probability Haar, $\beta(1-\operatorname{Tr}U_p/2)$, integrated temporal links, both spatial half weights and actual Perron root in every orientation. On a spatial cube of side $s$ even let
$$
 R=T/\|T\|,\quad G_B=\log\operatorname{Tr}R^B,\quad
 d_g(B)=\frac{\operatorname{Tr}U_g R^B}{\operatorname{Tr} R^B},
 \qquad L_g(B)=-\log d_g(B)
$$
for a spatial translation $U_g$. Take even $B\ge4$. Positivity of the integral and the triangle inequality give $0<d_g\le1$. The following **two-sided** bound is useful even when the shift loss is extensive. For $q\mid s$, $2\le q\le s/2$, $\gcd(a,q)=1$, $g=(as/q,0,0)$,
$$
 \boxed{\quad |L_g(B)-(G_B-G_{qB}/q)|\le 6\beta qBs^2 .\quad}          \tag{1}
$$
Use periods $(B,as/q),(0,s)$ in the active plane. The rectangular cover with sides $qB,s$ has index $q$. Read the quotient in the other axis using integers $a'a=1\bmod q$. Its time is $h=s/q$, its spatial box has sides $qB,s,s$, and its closure translates by $a'B$ in the first of these. With primes for this reading, division by the $q$th root of the same cover partition gives exactly
$$
 L_g(B)=G_B-G_{qB}/q-\log d'_{a'B}(h)-G'_h+G'_{qh}/q.
$$
Indeed the two closing kernels are permutations on the actual Haar coordinates. No unknown pressure per site is dropped.

Let $D=6\beta qBs^2$. The crossed kernel is $w(x)C(x,y)w(y)$ with the spatial half weight $w$ invariant under translation and $e^{-D}\le C\le1$. Translating on just the last bond gives $d'\ge e^{-D}$. Also $G'_h\le G'_2\le D$ by the [SW259 §2](sweep259.md) test with $w$ since $h\ge2$. Both $-\log d'$ and $G'_h-G'_{qh}/q$ are in $[0,D]$. Subtract them to prove (1). For $q=2$ this gives the two-sided comparison with **half** the ordinary purity cost. It also gives the exact fixed-period thermodynamic rate $h_\beta(B)=2\limsup_s L_{(s/2,0,0)}(B)/s^3$ of [FR62 (5)](force62.md).

## 2. How far the actual Wilson shift is from passing

For every sufficiently large $\beta$, put $r=\lfloor\beta^{1/6}\rfloor$, $s\ge10r$, and $\psi=r^{-3}\exp(-C_1 B/r)$. The positive constants below are absolute on the inputs of HD210b. For **any** spatial $g$, with $R_g$ its maximum cyclic coordinate distance and $D_*=C_2\beta B/\psi$ sufficiently large,
$$
 \begin{array}{ll}
 d_g\le \exp(-c s^3\psi),&R_g\ge D_*,\\
 1-d_g\ge c\min\{1,(R_g/D_*)^2\},& s\ge8D_* .
 \end{array}                                                       \tag{2}
$$
In particular (1) and HD210b immediately give a volume lower on $L_g$ for the stated cyclic shifts when $qD_*\le s$. This statement is about the **marginalized** opposite rows, including both whole half arcs.

For the general first line, improve the one strip in [RT218 (13)](tensor218.md) by retaining a positive fraction of the volume. Along an axis attaining $R_g$ put $w=\lfloor R_g/4\rfloor$. Take a maximal set of disjoint pairs of width-$w$ slabs $A_i,A_i+g$ spanning both transverse axes, leaving at least one plane between chosen intervals, also within each pair. A chosen start rules out at most $4(2w+1)$ other starts by the four choices of overlapping or adjacent intervals. Hence the number $k$ satisfies $kw\ge c_0s$ and $k\le s/(2w)$. Degenerate small $w$ is excluded by the threshold.

Cut all these strips free as in RT218. The cost of the cut for either closure is at most $C\beta Bks^2$ in log partition. The untouched intervals and unused edges need no internal factorization. In the shifted contraction the full output of one member of each pair is identified with the input of its mate. The $k$ intermediate variables are disjoint. Perform **all** those integrations first. This leaves $k$ copies of $A^{2B}$ for the identical open strip transfer $A$ and the unchanged complementary operator at power $B$, closed by one permutation. Drop that permutation by trace norm. The unshifted contraction has $2k$ independent open strips. By RT218's periodic tiling comparison at $B,2B$,
$$
 \log d_g\le C\beta Bks^2-\frac{kw}{s}(2G_B-G_{2B})
          \le C'\beta Bs^3/R_g-c_0 G_B .
$$
In the last term one can use the actual $G_B$ before substituting [HD210b](density210b.md)'s $G_B\ge c_1s^3\psi$. This proves the first line. For $0<R_g<D_*$ choose $j=\lceil D_*/R_g\rceil$. Then $R_{jg}=jR_g$ without wrap because $s\ge8D_*$. On **each** character $|1-z^j|\le j|1-z|$. Square and average over the positive thermal list. This gives $1-d_{jg}\le j^2(1-d_g)$ and proves the second line, since $s^3\psi$ is bounded below. This use of powers costs $j^2$ and keeps time unchanged. It does not license an extensive exponent for small shifts.

For a uniform hidden translation shared over $n$ independent ordinary circle pairs of period $B$, maximum likelihood therefore recovers it exactly with error $\le\zeta$ for
$$
           n\ge C D_*^2\log(2/\zeta),\qquad s\ge8D_*,\quad 0<\zeta<1.    \tag{3}
$$
Indeed each competing shift has error bounded by $d_g^n$ by the opposite-row affinity of RT218. Sum the second estimate in (2) over distances $1\le j<D_*$, at most $C j^2$ candidates each, to obtain $C'\exp(-cn/D_*^2)$ when $n\ge D_*^2$. The rest cost $s^3 e^{-cns^3\psi}$, absorbed by increasing $C$ since $D_*^2\psi$ is bounded below. No factor $\log s$ is needed. For a single pair the probability of a displacement at least $D_*$ is already at most $s^3 e^{-cs^3\psi}$. The estimator assumes exact marginalized kernels. Independent hidden shifts on each pair would define a different problem. These results concern recovery of a classical shift, not a physical degeneracy or a rank estimate.

At $\beta\asymp\log m$ and $s\asymp m$ the loss in (2) is at least $s^{3-\alpha+o(1)}$ up to $B\le (\alpha/C_1)r\log s$, any fixed $0<\alpha<1$, for the half translation. Indeed $D_*\le s^{\alpha+o(1)}$. This exceeds the logarithmic window in RT218 for these couplings. It still has **vanishing physical duration**. At fixed positive $B/m$ the estimate is inconclusive. One cannot establish HC262 by paying the unintegrated price at the shorter duration.

## 3. A physical test which allows exponential distinguishability

Fix one cutoff $m$ and coupling $\beta$, then take even $s\to\infty$, $L=s/m$ and $B\sim C_* m\log L$ even. Suppose on an unbounded subsequence at **each** refining cutoff, with common $C_*>0$, $\delta<3$, that
$$
             L_{(s/2,0,0)}(B)\le L^{\delta+o(1)} .                      \tag{4}
$$
This compares just one ordinary opposite pair to the translate of one member. It need not have order-one affinity. Since $G_B-G_{2B}/2\ge G_B/2$, (1) implies $G_B\le L^{\max(2,\delta)+o(1)}$. The area error is harmless in this order. By [CR62 (1)–(2)](critic62.md), on **every** translation-invariant volume-first DLR law with its axial hypotheses and [ET54 (1)](tail54.md), the whole reflected local completion has no physical energy in
$$
                  (0,(3-\max(2,\delta))/C_*).                        \tag{5}
$$
Indeed use the difference $F-\tau_{e_0}F$ of each bounded local future mark and its next time translate. Freeze the mark, its normalization and an exterior radius before taking the spatial limit in CR62 (1). The heat contribution vanishes below the endpoint in (5). Reverse martingale convergence and ET54 remove the exterior prediction as the radius grows, since the tail equals the invariants and the difference has zero invariant projection. The difference represents $(1-R)[F]$ in the volume-first reflected space. The multiplier is nonzero at **every** positive finite energy. No uniform radius or overlap is required. Density proves (5). If the law is jointly translation ergodic, apply the same argument to centered marks themselves to exclude also a second zero-energy sector.

At fixed cutoff this gives norm factor $\le e^{-\gamma h/m}$ on the orthogonal complement of the whole invariant space, after any wait, for $\gamma=(3-\max(2,\delta))/C_*$ and any integer $h\ge0$. On a total match with constants, convergent means and translated positive-time Grams, pass the inequality on $(1-R^{\lfloor mT\rfloor})[F]$ for fixed physical $T>0$ to get (5) there, without assuming the vacuum projection commutes with the limit. For ergodic laws pass it on centered vectors. A finite extra static label with trivial translations cancels from $d$ identically. Thus (4) alone does **not** give an unselected vacuum. [HC262 (2)](half262.md) addresses that stronger problem.

For the even, zero-mode-deleted massless Gaussian control of [DP256 §4](drift256.md), use geometric oscillator parameters $q_j=\exp(-B E_j)$ with $E_j\le2\pi |j|/s$. In each parity class of $j_1$ there are $\gtrsim(s/B)^3$ distinct real oscillators with $0<|j|\le s/(10B)$ by counting a subcube and keeping one of each conjugate pair. Both products $a_\pm$ of $(1-q_j)/(1+q_j)$ over the odd and even classes, respectively, are $\le e^{-c(s/B)^3}$. Conditioning on total even occupation gives
$$
             d=(a_-+a_+)/(1+a_-a_+).
$$
Hence (4) fails for every fixed cutoff and $\delta<3$, without presuming the crossed Wilson identity survives the projection. Conversely independent identical reset bits at all sites with excited ratio $e^{-g/m}$, $g>0$, give $d=[(1+x^2)/(1+x)^2]^{s^3/2}$, $x=e^{-gB/m}$, by the permutation into pairs. They pass (4) for suitable $\delta<3$. Neither control is used to infer a Wilson law.

**Decision.** For unselected contraction retain HC262. For the positive spectrum, target (4) on the logarithmic schedule with spatial volume taken first. The lower (2) rules out premature shifts as a proxy. The area comparison leaves a whole power between the error and the massless refusal of (4). A uniform upper at the required period, an interacting total match, unselected simplicity and the general-group result remain open. Same-family exploratory evidence only.
