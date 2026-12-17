# OP56. The entire normalized Wilson transfer on a sparse record

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lead56, with the same-family hostile read and the unoriented wall test also obtained by spectralcrit56. Working proof, no independent or formal standing. [Prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round56.md) · [SW56](wall56.md) · [WG56](wallgauge56.md) · [WA56](wallalt56.md). No framework axioms or empirical premises.

## 1. A norm estimate with no heat prefactor

Take the actual isotropic four-dimensional Wilson SU(2) transfer $T=T_n$ with probability Haar, half trace, temporal integrations, action constants retained and symmetric spatial half weights. Write $R=T/\|T\|$. Use [SW56 §1](wall56.md)'s spatial geometry and $K=(n/b)^3$ boxes. Fix a block length $H=L+2$ with $6\log\beta\le 2H n^3$. Use any of the following pairs $(u,\xi)$ with $u<1$.

* Under SW56 §1 use its $u_L$ and $\xi=e^{-L}$. The improvement [WG56 (1)](wallgauge56.md) permits $u=e^{-L}+\exp(-L\exp(-580000000\,b^5))$.
* Under [WA56 §§1–5](wallalt56.md), $\beta\ge C b^4\log(2+\beta b)$ and $L\ge C b^8\log(2+\beta b)$, take $u=\xi=e^{-cL/b}$ with a sufficiently small absolute $c>0$. There is no need to impose SW56's additional $L\ge4s$ in this case. One may also use the shorter length in [WS56 (1)](wallstrip56.md) at the same coupling condition.

Set $\omega=2\operatorname{atanh}u$ and $\eta=1-e^{-2K\omega}+K\xi$. There is a compact self-adjoint operator $B$, constructed below by integrating through **only the walls** between two end features, with strictly positive kernel, such that
$$
 \boxed{\quad \|T^H-B\|_p\le\eta\|T^H\|_p,\qquad p=2,4,6,\ldots,\infty.\quad} \tag{1}
$$
These are Schatten norms, with operator norm at infinity. In particular
$$
        \left\|R^H-\frac{B}{\|B\|}\right\|\le2\eta .                    \tag{2}
$$
The same **one** $B$ works for every $p$. The case $p=\infty$ does not require small raw heat on any of these tori. The kernel comparison is pointwise. $B$ need not be positive semidefinite.

## 2. A lower product kernel

Represent the middle $L$ steps between the first and last ordinary steps of $T^H$. Keep the wall record $w$ on this segment with product Haar $dw$. Denote its reversal by $Jw$, reversing time and inverting temporal links. Use $J$ also on functions. Let $c(w)$ be the product of all wall-only weights, with the same half weights at the ends. Conditional on the wall, a single box has the integrated kernel $A_w(z,z')$ between the two unretained spatial rows of that box. It has the endpoint half weights instead of SW56's initial-only convention. These unary factors cancel from cross ratios. Reversal transposes the kernel.

For each box put $a_w(z)=\int A_w(z,v)\,dv$, $Z_w=\int a_w(z)\,dz$ and let $o_w$ be the supremum of the absolute log cross ratio of $A_w$. Use the replacement
$$
       A^-_w(z,z')= e^{-o_w} a_w(z)a_{Jw}(z')/Z_w .
$$
Integrate the two cross-product inequalities over the two alternate arguments independently. This gives $e^{-2o_w} A_w\le A^-_w\le A_w$. The scalar normalization $Z_w$ is essential. Omitting it does not even preserve rank-one kernels.

Replace every box in this way. More explicitly, for $x$ a whole spatial row let
$$
 F(x,w)=\sqrt{c(w)}\int T(x,(w_0,z))
             \prod_{l=1}^K\frac{e^{-o_{l,w}/2}a_{l,w}(z_l)}{\sqrt{Z_{l,w}}}\,dz,
 \qquad B=FJF^*.                                                       \tag{3}
$$
Here $l$ indexes boxes, $w_0$ is the spatial wall at the initial end, and $dz$ is product probability Haar on all unretained spatial links there. The two extra transfer steps avoid delta kernels at the ends. All factors of $F$ are continuous and strictly positive on compact spaces, hence $F$ is Hilbert–Schmidt. $B(x,y)$ is the integral of $F(x,w)F(y,Jw)$. Thus $0<B(x,y)\le T^H(x,y)$ and $\|B\|\le\|T\|^H$ by testing absolute values. In general the difference need not be positive semidefinite either.

## 3. Many exceptional walls cannot use one price

Take time period $pH$ with $p$ a positive even integer. In each of $r$ specified distinct blocks choose **one** specified box. On its middle segment call that box bad if $o_w>\omega$. We claim
$$
             \Pr_{pH}\{\text{all these boxes bad}\}\le \xi^r .         \tag{4}
$$
There is no independence claim about the walls. Condition on all walls and the actual augmented endpoint pins, in SW56's common axial coordinates. The interiors on the specified arcs are conditionally independent since all their interactions with the rest go through the pins and walls.

For SW56 and WG56, failure requires
$$
        E_{Q_l}\exp[(\beta/12)\mathcal A_l]>\exp(1000 b^3L)
$$
for **every** choice of reference pins, with $\mathcal A_l=\sum_{i=1}^{L-1}(S_i+M_i)$ inside this marked box as in SW56 §3. Multiply the conditional moments and average. The specified faces are distinct even when wall faces are included, because the marked segments are disjoint in time. [RC55 §3](rare55.md) gives an upper $\exp(63(b+1)^3 Lr)$ for the resulting expectation. Markov proves (4).

For WA56 use its $t=\lfloor(L-2)/r_0\rfloor$ windows per segment, $r_0=\lceil C_0b\log(2+\beta b)\rceil$. Write $E_l$ for at least a quarter defective in the marked box. The counting proof of WA56 (7) simultaneously gives
$$
      \Pr_{pH}(\bigcap_l E_l)\le e^{-c_1\beta tr/b^4}.
$$
Indeed choose at least $\lceil t/8\rceil$ separate faces in each marked box by the same parity argument, multiply the numbers of choices, and apply the **one** RC55 moment bound to the union. The exponent $c_1$ can be fixed for all $p,r$. A bad wall forces $Q_l(E_l)>e^{-c_1\beta t/(2b^4)}$ for every choice of reference pins by WA56 §5. Conditional factorization therefore gives (4) on reducing $c$ if necessary.

For the shorter WS56 length, each failure forces at least one witness for **all choices of pins individually**, with the witness type allowed to depend on the pins. It is either the same defective-window probability on the shifted windows, or the conditional moment of some $B_h$ in WS56 §2 above $\exp(1000b^3 q+L/b)$. For any assignment of one witness per marked segment, multiply the conditional expectations of the defect indicators and exponential weights, then average. For each defective segment expand the same union bound over face choices, alongside the specified strip faces on the other segments. All these sets are disjoint in time. RC55 on the union gives a factor at most $\exp(126(b+1)^3 q)$ per strip and $\exp(-c_1\beta t/b^4)$ per defective segment after summing the choices. Divide by the witness thresholds. The total over all assignments is at most
$
       [l e^{-L/b}+\exp(-c_1\beta t/(2b^4))]^r
$
with $l$ as in WS56, proving (4) with a reduced absolute $c$.

Let $D=T^H-B$. Its integral representation is the true block weighted by
$$
       1-\prod_{l=1}^K A^-_{l,w}(z_l,z'_l)/A_{l,w}(z_l,z'_l)
        \ \in\ \left[0,\ 1-e^{-2K\omega}+\sum_{l=1}^K\mathbf1_{\{o_{l,w}>\omega\}}\right].
$$
Here the intervening paths may be restored with their true conditional laws. Multiply this weight around the $p$ blocks, including the closing block, and average under the ordinary Wilson circle of length $pH$. Expand the product of the upper bounds. Each marked block gives **one** box sum, so (4) gives
$$
       \frac{\operatorname{Tr}D^p}{\operatorname{Tr}T^{pH}}
            \le\sum_{r=0}^p {p\choose r}(1-e^{-2K\omega})^{p-r}K^r\xi^r
            =\eta^p .
$$
Self-adjointness and even $p$ give (1). Send $p$ to infinity at fixed cutoff and side by compactness and square summability. The reverse triangle inequality for the norms now gives (2).

An ordinary one-block exception alone would not justify this step. With one Bernoulli label shared by all $p$ blocks, the probability of $r$ marked exceptions can be $\xi$ for every $r$, leaving $\xi^{1/p}\to1$. The specific conditional witness at every bad wall and the simultaneous Wilson face bound are what remove that possibility here.

## 4. A positive test on the wall, and the cost of forgetting order

The Gram kernel $C=F^*F$ on wall records is positive semidefinite and strictly positive pointwise. $C^{1/2}J C^{1/2}$ has the nonzero spectrum of $B$ with multiplicities by polar decomposition, without identifying null spaces. Equivalently use the positive-entry cyclic weights $CJ$, generally nonsymmetric. They give $\operatorname{Tr}B^p=\operatorname{Tr}(CJ)^p$ by cyclicity. The two statements concern different kinds of positivity.

Here is a reversible positive test needing no signed square root. Put $s=\|B\|$, let $\phi$ be its positive unit Perron vector and set $\alpha=F^*\phi$. Existence and simplicity follow by compactness, entrywise strict positivity and testing absolute values, which also excludes a second eigenvalue of modulus $s$. We have $CJ\alpha=s\alpha$. Define
$$
  d\mu(x)=\phi(x)^2dx,\qquad
  d\nu(w)=\alpha(w)\alpha(Jw)dw/s,\qquad
  U f(w)=F^*(\phi f)(w)/\alpha(w).
$$
Both are probabilities. In fact $U$ is conditional expectation under the joint measure with density $\phi(x)F(x,w)\alpha(Jw)/s$. Its marginals follow from $B\phi=s\phi$. Thus $U$ is a contraction and $U^*JU$ is $B/s$ in $\mu$ coordinates. The operator $S=UU^*$ has density $C(w,w')/(\alpha(w)\alpha(w'))$ against $\nu$. Indeed the two factors of $\phi$ in the posterior densities cancel the row marginal when integrating through $x$. An extra numerator $s$ here in a first draft failed the finite test. The row integral is exactly $(CJ\alpha)(w)/(s\alpha(w))=1$. All the wall data can be obtained from $C,J$ by solving for the positive eigenfunction with $\int\alpha J\alpha=s$. This is still a high-dimensional eigenproblem.

Put $\Pi=(I+J)/2$ and $P=\Pi S\Pi$. It is a reversible positive semidefinite Markov operator on the orientation-forgotten wall, with the nonzero spectrum of $U^*\Pi U$. A draw uses an independent sample conditional on the common label. Copying the first draw can turn the return into the identity. Since $I-U^*U\ge0$,
$$
 I-U^*\Pi U\ \le\ I-U^*JU\ \le\ 2(I-U^*\Pi U).
$$
Write $\gamma=1-\lambda_2(P)$ with the second eigenvalue on the orthogonal complement of constants. By the variational principle and (2),
$$
      \boxed{\quad \gamma-2\eta\le 1-\lambda_2(R)^H
                          \le 2\gamma+2\eta .\quad}                    \tag{5}
$$
For an infinite-rank compact operator count zero as a possible supremum in the variational principle. The same ordered min-max comparison works at every finite index. No closeness of the two vacuum vectors was assumed.

For any unit vector $v$ in original row Haar space, set $f=v/\phi$. Then
$$
        1-\|\Pi U f\|_\nu^2
                 \le\langle v,(I-R^H)v\rangle+2\eta.                   \tag{6}
$$
This is the full conditional variance loss after forgetting orientation. On a true band of physical energies at most $E_*$ it is at most $1-e^{-aHE_*}+2\eta$ at spacing $a$. The inequality includes every normalized survivor after any wait in that band. For any unit $v$ and any fixed integer $k$ the difference between $R^{kH}v$ and $(B/s)^k v$ has norm at most $2k\eta$ by telescoping. The **input** can already be the normalized result of an arbitrary wait under the true transfer. The bound is not uniform in an unbounded number of approximating steps at fixed error.

## 5. Full heat and the order of limits

For even $p\ge2$ let $x=\operatorname{Tr}R^{pH}-1$ and $y=\operatorname{Tr}(CJ/s)^p-1$. Then
$$
      \left|x^{1/p}-\frac{s}{\|T\|^H}y^{1/p}\right|
                     \le\eta(1+x)^{1/p}.                             \tag{7}
$$
Indeed the distance in Schatten norm to rank at most one is the norm of the singular-value tail. Dropping the top gives the upper, and restricting to the kernel of any competitor costs at most one dimension so interlacing gives the lower. Distance to a fixed set is 1-Lipschitz. Apply (1) to this distance. In particular $x^{1/p}\le(y^{1/p}+\eta)/(1-\eta)$ if $\eta<1$. This tests **all** multiplicities, including the almost invisible ones.

Take $H=j$, $p=2m\to\infty$, $M=2mj$, $n=2M$, $aj\le D_0$. For example at $\log j\asymp\beta\to\infty$ one may take $b\asymp\beta^{1/4-\varepsilon}$, $0<\varepsilon<1/4$ on compatible multiples and $m$ of polynomial growth in $\beta$. Then $\eta$ is smaller than $e^{-A m}$ for any fixed $A$ by WA56. This is a test sequence, not an assertion of bare running or matching. Any upper $\limsup y^{1/(2m)}\le e^{-h}<1$ therefore transfers to $x$ with the same rate. By [HD54 (1)](hard54.md), [PE55](period55.md) and [PB55 §5](pinned55.md), under their hypotheses take volume first at fixed coupling and then the same matched total family with strongly continuous translations. The resulting vacuum would be simple with norm loss at least $1-e^{-h\tau/D_0}$ for every physical increment $\tau>0$ on the whole vacuum complement, including after arbitrary waits. Neither the wall upper nor that construction is proved. In particular (5) on a single side alone cannot substitute for the volume argument. The factor $K$ in $\eta$ grows at fixed $H,b$ as the side grows.

## 6. What fails

For a single bit with stride energy $g>0$, $x^{1/p}=e^{-g}$, whereas for $g\to0$ it tends to one even if $pg\to\infty$. A massless comparison oscillator of frequency $1/n$ has stride eigenvalue $e^{-1/(4m)}$ and $x\ge(e^{1/2}-1)^{-1}$ on these sides. A static bit keeps $x\ge1$. Consequently the latter cases cannot satisfy a strict asymptotic margin in (7) at $\eta\to0$, and force $\gamma\to0$ in (5). Outside Wilson, an arbitrary slow factor on the retained record is consistent with exact rank-one interiors. The record still needs a genuine loss estimate.

Replacing $(CJ/s)^p$ in (7) by $P^p$ could impose a large spurious cost even with perfect mixing. On $d$ equiprobable row labels take the wall to be two independent uniform labels $(i,j)$, $J$ their interchange, $U f(i,j)=t f(i)+(1-t)E f$ with $0<t<1$. Here $U^*JU$ is projection onto constants but $U^*\Pi U$ has eigenvalue $t^2/2$ with multiplicity $d-1$ on the centered space. Thus the excess heat of $P$ can grow at $d\gg(2/t^2)^p$. Keep the order for the trace. For a norm estimate alone the unoriented test (5) loses at most a factor two in the deficit, besides the displayed errors.

[Diagnostics](operator56.py) · [output](OPERATOR56.txt). Finite models test the two inequalities, true versus copied labels, multiplicities, and a shared exceptional sector. The norm proof uses ordinary thermal probabilities with many disjoint marked blocks, independently integrated boundaries in (3), and only then the large-power limit. No sampling algorithm with a uniform cost is asserted.
