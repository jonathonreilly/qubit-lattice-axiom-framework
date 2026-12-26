# SZ204. An uncancelled zero in the signed Wilson heat

26 December 2026 UTC. OpenAI Codex. Working proof on [FC204 (1)](caps204.md), 2305161f9. No independent check. Isotropic four-dimensional pure Wilson SU(2) with both spatial half weights, probability Haar, integrated temporal links. This is a failure of a particular expansion for the **actual** interacting tori at every fixed $\beta>0$. It makes no assertion about zeros in the Wilson coupling.

## 1. The expansion being tested

Use $T,\lambda,R,u,v_j,V$ from FC. Instead of grading each temporal face by its harmonic degree as in [TL103 §§3,5,7](tensor103.md), first sum everything within an occupied step. In the one-step normalization of FC the constant harmonic of every temporal face together gives $P_0=|u\rangle\langle u|$. The remaining terms give $T-P_0$, with all the spatial weights already included. Mark their sum by a single fugacity $z$. This is an exact grouping of the **transfer before taking the log**. A product in the formal log counts occupied steps with multiplicities. Changing the position of that grouping changes the series.

Allow a unit vector $v$, $P=|v\rangle\langle v|$, blocks of $d\ge1$ steps, $S=R^d$, and **any** relative positive normalization $\sigma$, even volume dependent. Put
$$
 B(z)=(1-z)P+\sigma z S,\qquad
 F_k(z)=\operatorname{Tr}B(z)^k,\qquad H_k=\operatorname{Tr}S^k .
$$
For $k\ge2$ these are finite since $R$ is Hilbert–Schmidt. We test
$$
 U_n(z)=\log F_n(z)+\log F_{3n}(z)-2\log F_{2n}(z) .                \tag{1}
$$
Each log starts at zero. At $z=1$ the real answer is exactly the signed heat $K$ of [TA200 §1](thermal200.md) at step lengths $dn,2dn,3dn$, independent of $v,\sigma$. Positivity gives continuation on the real interval. The raw grouping above is $v=u,d=1,\sigma=\lambda$. Perron normalization uses $\sigma=1$. A free end run in for $j$ steps on each side of a break uses $v=v_j$.

**Claim.** Write $\epsilon=\langle v,Sv\rangle$, $r=H_n^{-1/n}\le1$. For $n\to\infty$ and $n^2\epsilon\to0$, (1) has a genuine logarithmic singularity at
$$
 z_*=\frac{w_*}{\sigma+w_*},\qquad
 w_*=r\exp\left(\frac{i\pi+O(n^2\epsilon)}n\right).                  \tag{2}
$$
In particular its Taylor radius at the origin is strictly below one for **every** $\sigma>0$ at sufficiently large sizes. For $\sigma=1$ it is at most $1/2+o(1)$. These statements also hold for $2\log F_n-\log F_{2n}$. The hypothesis holds for all fixed depths $j$ and even $j\le c\log\log V$ at fixed coupling when $n$ grows at most polynomially in $V$, by FC and $S\le R$. The length $d$ need not be bounded. This includes $d=1,n\sim Cm\log L,s=mL$ at each fixed inverse spacing $m$. For the raw grouping the radius is at most $\exp(-c_\beta V)$ for some $c_\beta>0$ there.

## 2. No cancellation by the middle period

Work in $w=\sigma z/(1-z)$, and write $Q_k(w)=\operatorname{Tr}(P+w S)^k$. The factor $(1-z)^k$ cancels exactly from (1). At a mixed binary word with $l$ runs of $S$ on the circle its trace with the scalar $w$ removed is
$\prod_{\alpha=1}^l\langle v,S^{d_\alpha}v\rangle\le\epsilon^l$
for run lengths $d_\alpha\ge1$. This uses projection at every break and $0\le S\le I$. The $2l$ transitions and a starting letter determine the word. Thus
$$
 |Q_k(w)-1-H_k w^k|
 \le 2\max(1,|w|^k)\sum_{l\ge1}\binom{k}{2l}\epsilon^l
 \le C k^2\epsilon\max(1,|w|^k)                                    \tag{3}
$$
when $k^2\epsilon\le1$. This avoids a factor exponential in the number of blocks.

Set $w=r\exp((i\pi+t)/n)$. On $|t|\le 1/8$ the right side of (3) is $O(n^2\epsilon)$ for all three lengths. At length $n$ the two pure words sum to $1-e^t$, with one simple zero inside that disk and modulus bounded below on its boundary. Rouché gives exactly one zero there, and $|1-e^t|\ge |t|/2$ gives its displacement in (2). At length $2n$ the pure sum is $1+(H_{2n}/H_n^2)e^{2t}$, with real part at least one throughout. Thus $Q_{2n}$ cannot cancel the zero. A coincident $3n$ zero only increases its multiplicity. Equivalently the log derivative has nonzero residue. The coordinate change is regular there because $\operatorname{Re}w_*>0$. Hence $|z_*|<1$ for every positive $\sigma$. For $\sigma=1$ use $r\le1$ and $\arg w_*=o(1)$.

For $v=u,d=1$ in FC units, $m_1=\langle u^2,C u^2\rangle\ge1$, since $C$ fixes constants and is positive semidefinite. Now $m_1=\lambda\langle u,Ru\rangle$. FC (1) at $j=0$ gives $\lambda\ge\exp(c_\beta V)$. Since $|w_*|\le1+o(1)$, this proves the last radius bound with a possible decrease of $c_\beta$.

## 3. The first coefficient and what the test rules out

Independently of root counting, with $D=(I-P)S(I-P)$,
$$
 [z^k]U_n=0\ (0\le k<n),\qquad
 [z^n]U_n=\sigma^n\operatorname{Tr}D^n
      \ \ge\ \sigma^n(1-|\langle v,\Omega\rangle|^2)^n,               \tag{4}
$$
where $\Omega$ is the unit vacuum. For the doubled log the coefficient is twice this. Indeed isolate the simple eigenvalue $\rho(w)$ near one of $P+wS$ by a circle of radius $1/2$ about one, with projection $\Pi(w)$. The resolvent geometric series on this circle gives analytic dependence. The remainder $Y=P+wS-\rho\Pi$ annihilates $\Pi$ on both sides. It starts at zero in Hilbert–Schmidt norm, and $Y'(0)=D$ by differentiating both annihilations and compressing to $P^\perp$ (the derivative of the projection has zero diagonal blocks by idempotence). Thus
$\log Q_k=k\log\rho+\log(1+\rho^{-k}\operatorname{Tr}Y^k)$.
The first term cancels and the second starts in degree $k$, with coefficient $\operatorname{Tr}D^k$. Undo the variable change. The lower bound follows from $S\ge|\Omega\rangle\langle\Omega|$ and the variational principle on the compression. For the raw transfer (4) alone is already exponentially large in $nV$.

By (2) even the signed series after summing at each total occupancy cannot converge at one. An absolutely summable finer expansion that specializes coefficient by coefficient to this series at the same evaluation point is impossible as well. A grading by **total harmonic degree** at each time, without preserving occupation counts across factors of the formal log, need not so specialize. Nor does (2) constrain continuation in the spatial or isotropic couplings of [IN204 §1](inside204b.md). The latter changes each local face weight continuously. Here one removes a whole spatial row of interactions simultaneously.

For a control take $V$ independent two-state factors with Perron-normalized one-body eigenvalues $1,t$, $0<t<1$, and a product end with squared one-body top overlap $p\in(0,1)$. Then $\epsilon=(p+(1-p)t^d)^V$, $H_k=(1+t^{dk})^V$. The obstruction holds with a strictly positive gap. It also holds with $t=e^{-1/s}$ and $d=1$ at logarithmic $n$, where $\epsilon\le e^{-c s^2}$ and the gap vanishes. With the exact vacuum as end and $\sigma=1$, the eigenvalues of $B(z)$ are one and $z$ times the excited values of $S$. For one two-level factor the three polynomials are $1+(zt^d)^k$ and all their zeros lie outside the unit circle. The conclusion depends on the mismatch of the reference. It cannot distinguish those two physical gap behaviors.
