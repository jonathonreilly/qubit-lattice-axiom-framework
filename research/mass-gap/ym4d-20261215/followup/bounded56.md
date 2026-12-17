# BS56. A bounded two-copy test on a vanishing fraction of Wilson links

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lead56 and signcrit56. Same-family argument and hostile reading. No independent or formal verification, empirical premise or framework input. [Prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round56.md) · [GA30](activation30.md) · [HD54](hard54.md) · [SW56](wall56.md) · [TT56](tensor56.md) · [OP56](operator56.md) · [ST56](stationary56.md).

## 1. What to measure

Use the genuine periodic pure isotropic 4D Wilson SU(2) law with probability Haar, half trace and temporal links retained in the path integral. Use the usual symmetric transfer $T=T_n$, $R=T/\|T\|$, $Z_t=\operatorname{Tr}T^t$, $x_t=\operatorname{Tr}R^t-1$. On one thermal circle of period
$$
                 M=L_1+d_1+L_2+d_2,\qquad d_1,d_2\ge1,
$$
read two ordered wall records $w,z$ on the two segments of lengths $L_1,L_2$ separated by the indicated gaps. Each record retains all wall links in [SW56 §1](wall56.md) throughout its segment including both spatial ends. The grids may have different spacings and shifts. Use its hypotheses at period $M$ for each record with the respective choice of endpoint estimate from SW56, [WG56](wallgauge56.md), [WA56](wallalt56.md) or [WS56](wallstrip56.md). Write $K_i$ for its number of boxes, $u_i<1$ for its bias bound, $\xi_i$ for its exception price per box, $\omega_i=2\operatorname{atanh}u_i$,
$$
      a_*=(K_1\omega_1+K_2\omega_2)/2,\qquad
      b_*=K_1\xi_1+K_2\xi_2.
$$
Let $P(w,z)$ be the **normalized ordinary thermal joint density** against wall Haar. Draw two independent circles and flip a fair sign. For the negative sign interchange just the displayed $z$ records. Write
$$
 P_+=P(w,z)P(w',z'),\qquad P_-=P(w,z')P(w',z),\qquad
 F=\frac{P_+-P_-}{P_++P_-}.
$$
Our test is the mean square of the conditional sign under the displayed experiment,
$$
 \mathcal D=\tfrac12\int\frac{(P_+-P_-)^2}{P_++P_-},\qquad
                         0\le\mathcal D\le1 .                         \tag{1}
$$
It uses no observed cut row, external endpoint, reference set of packets, unknown Perron function or choice of a low-dimensional state. The only inputs to the observation are the four sparse records. One sign assigns both **whole** records. Independent per-edge signs would change the law.

Separate gauge orbits of the two records suffice. Arbitrary vertex gauge changes on their two graphs extend independently to the torus since the segments are disjoint. Thus the joint density is separately invariant. On each graph set a deterministic spanning forest to identity by triangular Haar changes. The remaining transports up to common conjugation in each component suffice. Concretely one may retain their single, double and triple half traces. The single traces give the scalar parts, the doubles determine all inner products of the imaginary parts, and the triples then determine their oriented triple products by quaternion multiplication. A Gram equality gives an isometry on the span, with orientation fixed in full rank by these determinants. In lower rank choose the extension to have determinant one. Such rotations are precisely simultaneous quaternion conjugations. This does not justify forgetting the orientation of time. Independent random grid shifts may also be included as disclosed labels by integrating each occurrence in the cyclic proof once against its prior.

For $p_M=Z_{2M}/Z_M^2$ we obtain
$$
 \begin{aligned}
 1-\mathcal D &\le e^{2a_*}p_M+2 b_* ,\\
 1-\mathcal D &\le e^{a_*}/(1+x_M)+ b_* ,\\
 \mathcal D &\le 4(x_{2d_1}+x_{2d_2}).
 \end{aligned}                                                       \tag{2}
$$
In particular, if $\mathcal D+b_*<1$,
$$
       \boxed{\qquad \log\operatorname{Tr}R^M
            \le a_*-\log(1-\mathcal D-b_*) .\qquad}                   \tag{3}
$$
The calculation uses only a single-event thermal price per box. The multiple marked-block estimate in [OP56 §3](operator56.md) is essential for its operator comparison but unnecessary here.

## 2. Switch the assignments before taking the root

Let $Q$ be the integral operator with **pointwise** kernel $\sqrt{P(w,z)}$, so $\|Q\|_2^2=1$ for the Hilbert–Schmidt norm. The Hellinger affinity of the two assignments is
$$
    A=\int\sqrt{P_+P_-}=\operatorname{Tr}(QQ^*)^2,\qquad
       1-A\le\mathcal D\le 2(1-A).
$$
Use $1\le(\sqrt{p}+\sqrt{q})^2/(p+q)\le2$. Also $A\le\|Q\|^2$ in operator norm by summing squared singular values.

Call a record good if every corresponding box kernel has absolute log cross ratios at most its $\omega_i$. At fixed records let $B_w,B_z$ be the raw segment kernels, including all spatial half weights at their ends and integrating all unretained interior links. Their arguments are the unretained spatial end variables. The remaining wall rows are prescribed by the record. The box factors multiply. Thus on good records, swapping the outgoing ends of two occurrences of $B_w$ costs at most $\exp(K_1\omega_1)$ in their product, also with separate incoming ends. The same holds at $z$ with index 2. This is simultaneous in all endpoints. The gap kernels $T^{d_i}$ use whole spatial rows with the corresponding wall coordinates inserted, so every end half weight is counted exactly twice as a half.

Write $Q_g$ for the restriction to good rows and good columns. For each integer $r\ge2$,
$$
         \operatorname{Tr}(Q_g Q_g^*)^r
                     \le e^{r a_*}\frac{Z_{rM}}{Z_M^r}.              \tag{4}
$$
Indeed, in its cyclic integral, $w_{r+1}=w_1$, consider the product **under** the square root
$$
           \prod_{i=1}^r P(w_i,z_i)P(w_{i+1},z_i) .
$$
Expand the $2r$ ordinary circle densities using separate hidden endpoints and separate gap kernels in every factor. Each retained record occurs twice. At **all** $2r$ records switch the outgoing endpoints between the two occurrences of the same segment kernel, leaving all gap factors fixed. By the preceding inequalities the original product integral is bounded by $e^{2r a_*}$ times this switched integral.

Follow the directed arcs. Entering $w_i$ on the occurrence paired with $z_{i-1}$ now leads to $z_i$, where the switch leads to $w_{i+1}$. The other incoming occurrence at $w_i$ leads to $z_{i-1}$ and then to $w_{i-1}$. Thus the switched factors give **two** directed long circles, one in each cyclic order of the records, each of period $rM$. They have independent hidden variables conditional on these records. The product still has denominator $Z_M^{2r}$. Take the square root and integrate by Cauchy. Each long raw weight integrates over its records to at most $Z_{rM}$, proving (4). The use of separate completions of a common label is essential. The two long circles are not independent after averaging the shared records.

At $r=2$ the discarded contribution to the affinity is at most $2b_*$ by Cauchy, since seeing a bad record under either assignment costs at most $2b_*$. This gives (2)'s first line. For its second line take $r$-th roots in (4) and then $r\to\infty$ at **fixed** $M,n,\beta$. Both sides converge by compactness and finite trace powers. We get
$$
              \|Q_g\|^2\le e^{a_*}\|T\|^M/Z_M .
$$
Removing bad rows and columns costs at most $b_*$ in **squared** norm. Split off the bad output rows orthogonally and bound their squared norm by their squared Hilbert–Schmidt norm. In the remainder do the same on the adjoint for bad columns. The sum of removed squared Hilbert–Schmidt norms is at most $b_*$. This proves (3). No passage from small typical bridge angles to an unweighted supremum is used.

## 3. A reverse estimate at the gap lengths

For the proof alone draw the two complete segments independently with the genuine stationary laws with Perron boundary factors $\psi>0$, $\int\psi^2=1$. For successive endpoints $X,Y$ and $U,V$ the full two-segment thermal law has density relative to this product
$$
      ab/t,\qquad a=\frac{R^{d_1}(Y,U)}{\psi(Y)\psi(U)},\qquad
      b=\frac{R^{d_2}(V,X)}{\psi(V)\psi(X)},\qquad
      t=\operatorname{Tr}R^M.
$$
All temporal links inside the observations can be kept. In the reference product,
$E(a-1)^2=x_{2d_1}$ and $E(b-1)^2=x_{2d_2}$ by the two independent one-row marginals in each pair. There is no assertion that $a,b$ are independent.
Since $\sqrt{ab}$ lies between $a,b$,
$$
 E(\sqrt{ab/t}-1)^2
 =\frac{E(\sqrt{ab}-1)^2-(\sqrt t-1)^2}{\sqrt t}
 \le x_{2d_1}+x_{2d_2}.
$$
Restricting to the wall records increases the affinity by conditional Cauchy. The two square roots of the resulting reference marginals are unit test vectors for $Q$. Thus $1-\|Q\|\le(x_{2d_1}+x_{2d_2})/2$. Use $A\ge\|Q\|^4$ to get (2)'s last line.

For $n=2M$, $d_i=d$, $q=2d\ge3$, the other shape can be compared by [HD54 (2)](hard54.md). With $u=t=q$, stretch each spatial side from $2q$ to $2M$, discarding its favorable subtractions. Thus
$$
 \mathcal D\le8\left\{
    \left[1+x_q(\text{spatial side }2q)\right]^{[(2M-q)/q]^3}-1\right\}.       \tag{5}
$$
At $L_1+L_2=o(M)$ the exponent tends to one. Small heat at the **single** period $M$ alone gives no free estimate at a shorter time if fast multiplicities grow.

## 4. A second, simpler sufficient observation and its cost

For bounded tests, $\mathcal D\le\mathrm{TV}(P_+,P_-)\le 4\mathrm{TV}(P,P_w\otimes P_z)$. In the second inequality compare both assignments with four independent marginals and telescope. In the other direction marginalization gives $\mathrm{TV}(P,P_w\otimes P_z)\le\mathrm{TV}(P_+,P_-)\le\sqrt{\mathcal D}$ by Cauchy. Here $\mathrm{TV}$ is half of the first-norm distance. Thus ordinary thermal total variation suffices at the price of a possible square in a reverse rate. Testing a few local functions does not upper-bound this variation.

Two fresh posterior assignment signs at fixed displayed records have expected product $F^2$. Copying one sign gives one. The original randomized assignment itself can serve as one of the two signs if hidden data are not reused to draw the other. For $0<\varepsilon,\delta<1/2$, $0<B\le1$, the thresholded telescoping proof of [TT56 §3](tensor56.md), now with agreement multiplier identically one and $g=F$, gives error $\varepsilon\max(B,\mathcal D)$ with failure probability $\delta$ at expected cost
$$
             O\!\left(\frac{\log^3(4/(\varepsilon B))}
                                  {\delta\varepsilon^2 B}\right)
$$
in outer experiments plus fresh sign draws. Conditional generation is still expensive. Given the displayed records, propose the fair assignment and Haar on the two missing sets of links, accepting with the original product weight $e^{-\beta\sum h_p}$. There are $12Mn^3$ plaquette terms in the two circles, hence at most $e^{24\beta M n^3}$ mean proposals per such exact draw. The accepted sign has the required posterior by the identical Haar factors for either assignment. Fresh independent outer circles have the analogous bound. These are oracle costs and an inefficient exact realization, not a claim of feasible precision at weak coupling.

## 5. Physical test and ways it fails

Take $M=2mj$, $n=2M$, $aj\le D_0$, $m\to\infty$. For instance let $\log j\asymp\beta$, $m$ grow polynomially in $\beta$, $b_i\asymp\beta^{1/4-\varepsilon}$ on compatible multiples, $0<\varepsilon<1/4$. Choose equal lengths $L$ of sufficiently large constant times
$$
         b^2\log(2+\beta b)+b^{10}\log(2+\beta b)/\beta+
                          b(m+\log n)
$$
for equal spacings $b$. By WS56 choose the constant so $a_*+b_*\le e^{-2\alpha m}$ for any prescribed fixed $\alpha>0$ eventually. This is a family of finite tests, not a prediction of the physical scaling. Take $d=mj-L$. The observed fraction of all circle links is $O((L+1)/(bM))$, vanishing even relative to the full time length.

If on the chosen sequence $\mathcal D\le e^{-2\alpha m+o(m)}$, (3) gives $x_M\le e^{-2\alpha m+o(m)}$. At finite $M\ge1024$ the first line of (2) already gives the [HD54 §3](hard54.md) seed when $e^{-2a_*}(1-\mathcal D-2b_*)\ge1937/2025$. Under the enlargement and matching hypotheses of [PB55 §5](pinned55.md), volume first at fixed coupling and then cutoff removal on one total strongly continuous matched system give a simple vacuum and norm loss at least $1-e^{-\tau\alpha/D_0}$ for each physical increment $\tau>0$, also after arbitrary waits. The wall upper and nontrivial physical matching are open.

With vanishing wall prices the massless comparison oscillator of lattice frequency $1/n$ forces $\mathcal D\ge e^{-1/2}-o(1)$ by (3), since $1+x_M\ge1/(1-e^{-1/2})$. The purity test gives the still larger $1-\tanh(1/4)-o(1)$. One bit at stride energy $g_m\downarrow0$ forces $\mathcal D+b_*\ge1-e^{a_*}/(1+e^{-2mg_m})$. Even when $m g_m\to\infty$, errors negligible relative to this heat still rule out a fixed exponential rate. An exactly static bit costs at least $1/2-o(1)$. These implications use the claimed comparison prices on the example. One can realize the complete-record test outside Wilson by keeping a full row at each of the two locations, with conditionally rank-one intervening cuts. For $M$ even, opposite rows have $Q=T^{M/2}/\sqrt{Z_M}$ for an entry-positive symmetric positive semidefinite transfer, hence $A=p_M$ exactly. A fixed positive stride energy with bounded multiplicity passes exponentially. Many fast modes with growing multiplicity test the need to price the entire heat.

### Rare positive control

Outside Wilson use the reversible bit with half-period step $K=tI+(1-t){\bf1}\pi^\top$, $\pi=(1-\epsilon,\epsilon)$, $0<t<1$. The complete opposite rows have $P_{uv}=K_{uv}K_{vu}/(1+t^2)$. Write $A_0=P_{00}P_{11}$ and $B_0=P_{01}P_{10}$. Only the four choices with distinct inputs and outputs contribute, giving
$
      \mathcal D=2(A_0-B_0)^2/(A_0+B_0)
             \longrightarrow 2t^2/(1+t^2)^2
$
as $\epsilon\downarrow0$. This tends to $1/2$ as $t\uparrow1$. If instead the displayed density is the stationary pair $\pi_u K_{uv}$, the same bounded test is at most $2\epsilon$ by the probability of distinct inputs. The ordinary thermal normalization in (1) prevents this false pass. [ST56](stationary56.md)'s stationary test uses singular values and the unbounded squared density ratio for this reason.

### Sharpness of the switching cost

In an abstract $d$-state model let $T=\Pi+r(I-\Pi)$, $\Pi$ projection on constants with uniform measure, and $r=(s/(d+s))^{1/L_1}$ for $s>0$. Keep a constant first record. Its conditional kernel $T^{L_1}$ in counting coordinates is $({\bf1}{\bf1}^\top+sI)/(d+s)$ with absolute log cross ratios at most $2\log(1+s)$. In a second segment of length two keep the middle state. Its kernel at fixed record is rank one, with log cross ratios zero. Use fixed positive gaps. The observations are independent, $\mathcal D=0$, but the heat tends to $d(1+s)/(d+s)$ as $L_1\to\infty$ and then to $1+s$ as $d\to\infty$. This saturates (3)'s $a_*$ cost with unequal records and no exceptions. A universal improvement to a quadratic error in these log diameters is impossible on these premises alone.

## 6. Source scope

The word and simultaneous-comparison readings in [TT56 §5](tensor56.md) motivated retaining one set of labels through each cycle before taking powers. The shared-period and multiplicity costs in [PE56 §5](period56.md) motivated the two common observations with fresh conditional completions. The proof above is an integral switching argument for the actual Wilson action. It uses no assumption about an arithmetic theorem or an efficient sampler.

[Diagnostics](bounded56.py) · [output](BOUNDED56.txt). The next obligation is an upper on the **bounded posterior assignment** in (1), preserving the possibility of an exceptionally small tail. Further thinning alone supplies none.
