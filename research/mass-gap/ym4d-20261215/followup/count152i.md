# NC152i. Many positive neutral levels from one spatial array

22 December 2026 UTC. OpenAI Codex. Working argument on [LM152i](motion152i.md) and the local variations in [ED152i §§2–3](shift152i.md). Independent check open. This uses neither the balanced conclusion nor a thermal upper.

## 1. Counts

Use the actual Perron-normalized Wilson SU(2) transfer on the spatial cube of side $s$ with the same isotropic action and Haar convention as LM. Let $E=-\log(\lambda/\lambda_0)$ on positive eigenvalues. Count with multiplicity on the gauge-invariant sector invariant also under the three spatial center flips. Take dyadic $J\ge J_0$ for an absolute threshold, $\beta\ge J^2$, $s\ge64J$ and $N=\lfloor s/(16J)\rfloor^3$. There are absolute constants $a,b,c>0$ such that for every integer $1\le k\le N$,
$$
 \begin{aligned}
 \#\{0<E\le bk/J\}&\ge c\exp\{ck\log(eN/k)\},\\
 \#\{ak/J\le E\le bk/J\}&\ge c\exp\{ck\log(eN/k)\}
                                            &&(k\le J).
 \end{aligned}                                                       \tag{1}
$$
For $k=1$ the second lower is in fact $cN$. One of two bounded single-box observations has at least $c$ squared vacuum spectral weight in $[a/J,b/J]$. In particular the first positive neutral energy is at most $C/\sqrt\beta$ for $\beta$ large and $s\ge64\sqrt\beta$. This is an **upper** on the gap in lattice units. The second line of (1) controls the location of the levels more precisely than a low-energy count alone.

## 2. Conditional motion in a positive fraction of boxes

Let $\Omega$ be the positive unit Perron vector. At fixed $s,\beta$ the continuous kernel is strictly positive on the compact row. The extremal eigenfunction can be taken positive by replacing it by its modulus in the variational formula. A sign-changing maximizer would improve strictly and a nonnegative one becomes strictly positive under the kernel. Hence the eigenspace is simple and fixed by all the symmetries. Let $\pi=\Omega^2\,dx$ and $P=(\lambda_0\Omega)^{-1} T\Omega$ in the sense of multiplication conjugacy. On $L^2(\pi)$ this is a positive self-adjoint Markov contraction.

Use its stationary cylinder, retaining the original temporal links with their conditional laws. All bounds for finitely many layers pass from the even circles of LM and ED by sending the period to infinity first, since the normalized complementary power tends in trace norm to the top projection. The interior Gibbs conditional distributions on any finite set of links are unchanged, by writing the finite window density with the two Perron endpoint factors placed outside that set.

Pack $N$ translates of LM at stride $16J$. Choose $f_i$ as in ED §3, the same translated choice of $F$ at every box, now selected on the vacuum law. With $V_i,d_i$ of ED and absolute $u,C>0$,
$$
 |f_i|\le1,\quad |V_i f_i|+|d_i|\le C,\quad
 E V_i f_i\ge u,\qquad E(f_i(X_1)-f_i(X_0))^2\le C/J .              \tag{2}
$$
The choice uses only ED's argument with $w(q)$ at zero. All row functions $f_i$ are neutral.

Condition on the complement $\mathcal E$ of the active direction-1 links in the boxes on $-J<t<J$ (those with nonzero spatial mask). No face contains active links from two boxes. The conditional laws within the boxes therefore factor, including the pairs of observations at times zero and $l$, $1\le l\le J$. The axes used in the entire height-$J$ construction are fixed under this conditioning. For an integer $1\le r\le J$ use those same axes, changing the taper to $(1-|t|/r)_+$. Differentiating the two-sided action at zero gives a vector $S_{i,r}$. Then
$$
                     E|S_{i,r}|^2\le C J/r .                         \tag{3}
$$
Indeed in ED (2) the difference of exponent maps now has second norm at most $C(\epsilon/J)(1/r+\epsilon)$, the support has $O(J^3r)$ faces, and the second variation at zero costs at most
$C\beta J^3r(\epsilon/J)^2(r^{-2}+\epsilon/r+\epsilon^2)\le C J/r$.
The fixed-parameter displacement is still Haar preserving. It is harmless here that some axes use inactive links beyond height $r$. We need the sum of the two scores only.

For either $r=J$ or $r=l$, let $B_{i,r}=b_i(X_0)\cdot S_{i,r}-d_i(X_0)$ with $b_i$ the three coefficients of ED. Conditional integration by parts with the tapered velocity multiplied by $b_i(X_0)$ yields
$$
 E[B_{i,r}\mid\mathcal E]=0,\quad
 E[B_{i,r} f_i(X_0)\mid\mathcal E]=E[V_i f_i\mid\mathcal E],\quad
 E[B_{i,l} f_i(X_l)\mid\mathcal E]=0 .                               \tag{4}
$$
Only the time-zero coefficients add a divergence. The velocity at the tip $l$ vanishes.

For each $l$ there is an event $G_l$ in $\mathcal E$ of probability at least $p>0$ where at least $pN$ sites satisfy simultaneously
$$
 \operatorname{Var}(f_i(X_0)\mid\mathcal E)\ge p,\qquad
 E[(f_i(X_l)-f_i(X_0))^2\mid\mathcal E]\ge p\,l/J .                  \tag{5}
$$
In fact at each site $E[V_i f_i\mid\mathcal E]\ge u/2$ on a set of probability bounded below by (2). Require also conditional squares of $B_{i,J},B_{i,l}$ at most $C_1,C_1 J/l$ respectively. By (2)–(3) and Markov we retain a positive probability on increasing $C_1$. Conditional Cauchy in (4) gives both inequalities. The expected fraction of such sites is bounded below, so a smaller fixed fraction occurs with positive probability. Reduce $p$ throughout. This does not presume a large-deviation estimate for the inactive links.

## 3. Linear rank and one local vector

For a real unit vector $v$ in $N$ dimensions let $f_v=\sum v_i f_i$. Then
$$
             \langle f_v,(1-P^J) f_v\rangle_\pi\ge c_2 .             \tag{6}
$$
Indeed condition as above. The sum $\sum v_i B_{i,J}$ has second norm at most $C$ by conditional centering and independence. Pairing it with $f_v(X_0)-f_v(X_J)$ gives at least $u$ by (2),(4) and the vanishing cross terms. Now use Cauchy and stationarity.

In the sum of (6) over any orthonormal family, the part from $E<a/J$ is at most $aN$, since the total squared norms of all $f_i$ are at most $N$. For $E>b/J$, $1-e^{-JE}\le (1-e^{-E})/(1-e^{-b/J})$. The trace cost there is at most $C N/b$ by (2) for $J\ge b$. Take $a$ small and $b$ large. On the kernel of the map from coefficients to the band projections of $f_v$, (6) thus allows dimension at most $N/2$. Using the full basis instead shows at least $c_2 N/2$ weight inside the band. Translation gives the stated local weight, unchanged by centering.

## 4. A tensor of readings that no small projection captures

The next test uses one Wilson configuration, with a finite auxiliary Euclidean space $D=(\mathbb R^2)^{\otimes N}$. For $k\le N$ take $\theta^2=\eta k/N$ with fixed small $\eta>0$ and set
$$
 \Psi(X)=\bigotimes_{i=1}^N (\cos(\theta f_i(X)),\sin(\theta f_i(X))).
$$
It is a unit vector pointwise. Every component belongs to the same neutral physical row space. On $G_l$, for every orthogonal projection $U$ on $D$ of rank at most $\exp(c_3 k\log(eN/k))$,
$$
           E[\|U\Psi(X_0)\|^2\mid\mathcal E]\le 2 e^{-c_4 k}        \tag{7}
$$
for absolute positive $c_3,c_4$.

Indeed its conditional second-moment matrix is a tensor product by (5)'s conditioning. The two eigenvalues at site $i$ are $1-q_i,q_i$ with $q_i\le1/2$. The smaller is at most $\theta^2$ by testing the second coordinate. The determinant is half the conditional expectation of $\sin^2(\theta(f_i-f'_i))$ for two conditionally independent copies at zero, by expanding a two-by-two determinant. Thus $q_i\ge c_5\theta^2$ at the good sites by (5), taking $2\sqrt\eta\le1$. The spectrum is the probability list of independent Bernoulli variables with those parameters. The count of smaller choices on good sites has mean at least $c_6 k$. Its lower tail below $c_6 k/2$ has probability at most $e^{-c_7 k}$, by applying Markov to the exponential of minus that count and $1-e^{-1}>1/2$. Every other eigenvalue is at most $(\eta k/N)^{c_6 k/2}$. In this basis projection diagonals lie in $[0,1]$ and sum to rank. This proves (7) after choosing $c_3$ small, with no common eigenbasis required across different exterior values.

## 5. Locate the energies

Use vector inner products summed over components. Write $\Psi_t=\Psi(X_t)$. For any two rows
$$
 \langle\Psi_0,\Psi_l\rangle_D=\prod_i\cos(\theta(f_i(X_0)-f_i(X_l))) .
$$
Every factor is positive. Thus by (2) and $1-\prod u_i\le\sum(1-u_i)$ for these factors,
$$
                \langle\Psi,(1-P)\Psi\rangle\le C k/J .              \tag{8}
$$

First take $k\le J$ and $l=\lfloor J/k\rfloor$. On $G_l$ the conditional mean of the product is at most $\exp(-c_8 k l/J)$ by conditional independence, (5) and the quadratic lower on $1-\cos$. Since $kl/J\ge1/2$,
$$
       E[1_{G_l}\langle\Psi_0,\Psi_0-\Psi_l\rangle_D]\ge c_9>0 .
$$
For any projection in (7), replacing the first vector by $(1-U)\Psi_0$ costs at most $2\sqrt{2}e^{-c_4 k/2}$. Consequently for $k$ exceeding an absolute threshold, Cauchy and stationarity give
$$
       \langle (1-U)\Psi,(1-P^l)(1-U)\Psi\rangle\ge c_{10}>0.        \tag{9}
$$
Here the indicator was used only to lower bound the norm of the projected **difference**, using orthogonality in $D$. No conditional transfer law is used in (9).

Take $U$ onto the span in $D$ of the coefficient vectors of $\Psi$ along the physical eigenstates in $[ak/J,bk/J]$. Its rank is at most the number of such states. The left side of (9) now costs at most $a$ below the band, since $l\le J/k$. Above it the cost is bounded by $C(k/J)/(1-e^{-bk/J})$ from (8). This is small for $k/J$ sufficiently **small**, on increasing $b$. More precisely it is at most $C(1/b+k/J)$. Choose a fixed $\kappa>0$ small and $b$ large. For $k\le\kappa J$ this contradicts (9) if the rank meets (7). For $\kappa J<k\le J$ use the count at $k'=\lfloor\kappa J\rfloor$, decreasing $a$ and the exponent constant by fixed factors, since $k'\ge\kappa k/2$ for large $J$. The bounded list of small $k$ is covered by §3 on decreasing $a,c$ again. This proves the second line of (1).

For $J<k\le N$ a separate estimate retains the first line. Let $g(x)=\Pr(G_1\mid X_0=x)$, so $0\le g\le1$ and $E g\ge p$. Jensen under the density $g(X_0)/E g$, using $\log\cos u\ge-Cu^2$ for $|u|\le1$, gives
$$
 E[g(X_0)\langle\Psi_0,\Psi_1\rangle_D]\ge p\,e^{-C_{11} k/J}.        \tag{10}
$$
The mean square changes in the exponent use (2) and $g\le1$. For a projection as in (7), replacing the first vector by $(1-U)\Psi_0$ costs at most $\sqrt{2} e^{-c_4 k/2}$, since the relevant second moment with $g$ equals that with $1_{G_1}$. For $J$ sufficiently large and $k>J$ this cost is less than half the right side. Using $g$ **as a row function** allows conditioning the second vector on the first row. Therefore
$$
                 \|(1-U)P\Psi\|\ge (p/2)e^{-C_{11} k/J}.
$$
Now take $U$ to include all coefficient vectors up to energy $bk/J$, including zero. The left side is at most $e^{-bk/J}$. Choosing $b$ sufficiently large gives a contradiction if the rank meets (7). Subtract the one vacuum, reducing constants in (1). This argument gives no positive lower endpoint of order $k/J$ for $k>J$.

## 6. Two consequences

Let $g_s^0(B)$ denote the **neutral** normalized log trace. For any real $B\ge1$,
$$
                   g_s^0(B)\ge c N e^{-C B/J}.                     \tag{11}
$$
Indeed take $k=\lfloor N e^{-D(1+B/J)}\rfloor$ when the unrounded quantity exceeds a large absolute constant. Use the first line of (1) and subtract $bkB/J$ from the log count, with $D$ sufficiently large. Otherwise §3 gives $\log(1+cN e^{-bB/J})$, which dominates a constant times $N e^{-D(1+B/J)}$ in this range by increasing $D$ if necessary. The count bound at $k>J$ is useful precisely because one can let volume grow first.

Finally take inverse spacing $m\to\infty$, $s/m\to\infty$, $\beta/m^2\to\infty$. For each fixed integer $R\ge1$ take the dyadic floor of $Rm$ for $J$. After subselection one of the two bounded observations at each $R$ has vacuum mass at least a common $c>0$ in the **closed** physical band $[a/R,2b/R]$. This persists under weak subsequential limits of these spectral measures, by compactifying energy at infinity and testing closed sets. Equivalently one may use their moments in $e^{-E_{\rm phys}}$ with integer physical lags for integral $m$. A common subsequence suffices for this countable list. Each support has bounded physical radius for its own $R$. A vacuum reconstruction retaining all these two-point functions cannot have a positive gap. Retention in an intended continuum algebra has not been proved, and these parameters are not identified with the interacting run of [round 145](sources145.md).
