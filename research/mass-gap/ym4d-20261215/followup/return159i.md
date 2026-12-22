# RP159i. Relative probabilities and all rare returns below the fourth-root power

22 December 2026 UTC. OpenAI Codex. Working argument on the supplied model. The main inputs are [CV159i (1)](change159i.md), [AX158i §4](extend158i.md) and, only for the last probability range, [ER157i (1)](extreme157i.md). The law need not be a periodic limit.

## 1. Result

Take a translation-invariant infinite-volume Gibbs state $\mu$ for the pure isotropic four-dimensional SU(2) Wilson specification of CV. Assume symmetry and reflection positivity for gauge invariants in each axis through every vertex layer. The probability comparisons use only these properties. For returns also assume the positive normalized time transfer of [MA57 §1](match57.md) and the hypotheses of ER. As there, assume the symmetries and positivity on bounded local invariant functions. If given on continuous ones, approximate in the finite marginal second norms by continuous functions and average the vertex gauges. Use $\nu$ of CV with independent Haar gauges. Let $A>0$, $0<\eta<1/4$ be fixed. Throughout take
$$
                     1\le m\le\beta^{1/4-\eta}.                       \tag{1}
$$

For every fixed $0<a<1$ and **every** event $E$ of all links in a box of widths $\le Am$, for all large $\beta$,
$$
 \begin{aligned}
 \mu(E)&\le (1+o(1))\nu(E)^a+e^{-\beta^{1-2\eta}},\\
 \nu(E)&\le C_{a,A,\eta}\mu(E)^a+e^{-\beta^{1-2\eta}} .                \tag{2}
 \end{aligned}
$$
The errors are uniform in the event. In particular the log probabilities have ratio tending to one when either negative logarithm diverges and is $o(\beta^{1-2\eta})$. Indeed compare in both directions and take $a\uparrow1$ after the sequence limit. Total variation tends to zero by the first inequality alone, applying it also to complements and using uniform convergence of $x^a$ to $x$ on $[0,1]$. The explicit additive rate in [FR158i](record158i.md) has different hypotheses.

For a gauge-invariant event of the complete future box of these widths put $p=\mu(E)>0$ and $p_d$ its joint probability with its time reflection across $d$ empty steps, as in ER. At large $m,\beta$ satisfying (1), there are $c>0,C<\infty$ independent of $m,\beta,p$ such that
$$
                      p_m/p\le C p^c,\qquad 0<p\le1 .                \tag{3}
$$
In particular at **every fixed** artificial lag $j\ge1$ the number $c_j$ of [CR60 (2)](critic60.md) is zero on sequences in (1). No last crossing is assumed.

## 2. Replicate the event before shortening the torus

First let $E$ be invariant. Choose the CV geometry with $n=\lceil (A+4)m\rceil$. Put $E$ at the center of the first cell, leaving all boundary planes free. Write $E^{(l)}$ for the intersection of all reflected copies on $l^4$ cells, alternating along each axis. On the infinite state, reflection positivity gives $\mu(H\cap\theta H)\ge\mu(H)^2$ for an invariant event on one side. Double the growing rectangle at its end planes. Reflection reverses the order of the old cells as well as their orientations, giving exactly the alternating pattern. Thus
$$
                         \mu(E^{(l)})\ge\mu(E)^{l^4}
$$
for dyadic $l$. This is the direction needed here. Compare [Biskup, Chayes and Nussinov (6.4)–(6.5)](https://arxiv.org/pdf/cond-mat/0309691#page=26) for a periodic spin system.

Compare the left side to the ordinary periodic probability at side $l\ell$ with the same marks. The DLR density comparison in [TP158i §4](tile158i.md) costs at most $e^{C\beta(l\ell)^3}$ regardless of how small the probability is. Indeed compare both integrals to the same free cube, inserting fresh independent Haar wrap variables in the periodic case. Only faces meeting the boundary change and none of the marks do. For the marked **unnormalized** integral use the transfer in each axis in turn. With spectator marks fixed the integral along that axis is $\operatorname{Tr}(W W^*)^{l/2}$ for the marked slab kernel $W$ with spatial half weights. This is an identity for the alternating pattern. The kernel is Hilbert–Schmidt by boundedness at fixed cutoff and the marks lie strictly inside the slab. By monotonicity of the eigenvalue sequence norms, shortening to $K\le l$ cells increases the log per site. If a marked integral vanishes the probability bound follows directly. The unmarked log per site at all sides $\ge M$ differs from that at $M$ by $O(J/M^4)$ by AX §4, since $2M$ still satisfies the required power margin. Take the $l^4$-th root and send $l\to\infty$ at fixed $\beta,m$. This gives
$$
                    \mu(E)\le e^{C J/k}\tau(E^{(K)})^{1/k}.          \tag{4}
$$
There is no boundary term after this limit. By CV (1), the last probability is at most $C_a\nu(E)^{ka}+e^{-\beta^{1-\eta}}$. The infinite independent Gaussian copies give identical probabilities because a reflection reverses and shifts the affected direction and leaves the other independent stationary components reflected. Thus the first inequality of (2) follows, even with error $e^{-\beta^{1-3\eta/2}}$, since $k\asymp J^4$. Using an upper on the expectation of a sum of bounded indicators, in place of the intersection, would lose this conclusion.

## 3. Reverse comparison by conditioning on a surface

We give the detail that distinguishes a small probability from a rare choice of boundary. Enclose the box in a cube of side $n$ as in §2, and center it inside a larger cube of radius $L n$ for a large **fixed** integer $L$. Denote the tangential surface links of the larger cube by $S$. Let $h(S)$ be the conditional probability of $E$ computed by the Wilson filling with these fixed links. It is a measurable gauge-invariant function on the surface, defined by finite positive integrals even for atypical pins. Pure surface plaquettes cancel. Every face meeting a nonsurface interior link lies inside the cube, so this same function applies to the state and to a periodic torus where the cube fits in a patch. Set
$$
                   B=\{h(S)\le 2p\}.
$$
Then $\mu(B)\ge1/2$. Apply §2 with the enlarged fixed width to get $\nu(B)\ge c>0$. Take a **new** CV torus with one occupied patch containing the larger cube. There
$$
       \tau(E\cap B)\le 2p,\qquad
       \nu(E\cap B)\le C_b(2p)^b+e^{-\beta^{1-\eta}}                 \tag{5}
$$
for every fixed $b<1$ in $(0,1)$. This uses CV in the reverse direction. No comparison at a single prescribed pin has been made.

In $\nu$ the whitened off-diagonal covariance of the inner Gaussian links and the Gaussian links on $S$ has Hilbert–Schmidt norm at most $C/L$. To verify this, extend the Green kernel on the two sets by multiplying it in its arguments by cutoffs equal to one on the respective sets. The inner one has width $O(n)$ and difference bound $C/n$. The outer one is supported on a ring between radii $Ln/2$ and $2Ln$, with difference bound $C/(Ln)$. The Green kernel and its first two differences cost at most $C(Ln)^{-2-j}$ at order $j$ by [GF §3](gaussian158i.md). Mixed first differences thus have second norm at most
$$
            C n^2 (Ln)^2 n^{-1}(Ln)^{-1}(Ln)^{-2}=C/L .
$$
The two contractions from gradient norm to whitened restriction norm give the assertion, including for a thin surface. The number of directions and colors is fixed. Apply the linear comparison of CV §2 against the product of these two marginals, choosing $L$ sufficiently large for the power $b$. As the vertex sets are disjoint, independent observation gauges do not change the argument. Consequently
$$
                         \nu(E)\nu(B)\le C_b\nu(E\cap B)^b .
$$
Take $b^2>a$ and combine with (5) to obtain (2) for invariant events. This also works for $p=0$. Finally both laws are invariant under finite vertex gauges, for $\mu$ by the conditional specification. Replace any link indicator by its gauge average and apply the invariant comparisons to its level sets, using concavity. This proves (2) on the entire link array. In particular [OB158i](odd158i.md) prevents the same two uniform power comparisons with vanishing errors on sequences $m^4/\beta\to\infty$.

## 4. All probabilities, with the physical gap between boxes restored

Take a fixed integer $D$ sufficiently large in terms of $A$. At gap $Dm$ the two restricted free fields have cross norm at most $C_A/D^2$ by the calculation in §3 with two cutoffs of size $O_A(m)$ and separation $Dm$. Take $D$ large enough that the joint Gaussian likelihood against the product has bounded tenth moment by CV §2. Hence their joint event has probability at most $C_A\nu(E)^{9/5}$. Use (2) at power $9/10$ on the enclosing box of width $O_{A,D}(m)$ and on the single event. It follows that
$$
                 p_{Dm}\le C p^{729/500}+C e^{-c_0\beta^{1-2\eta}}.  \tag{6}
$$
If $u=-\log p\le\beta^{1-3\eta}$ the error is absorbed. Positive transfer and reflection Cauchy give $p_m\le p^{1-1/D}p_{Dm}^{1/D}$ by the spectral measure, so this range gives (3) with $c=229/(500D)$. Above it use ER (1) since
$$
        m^4+m^3\log\beta=o(\beta^{1-3\eta})
$$
uniformly in (1). Decrease $c$ and enlarge $C$ once. This is the overlap that an additive total variation error misses.

The artificial record operator $K_m$ is positive and contractive, so $K_m^j\le K_m$ in quadratic forms and (3) implies the assertion about $c_j$. For any $2/(1+c)<r<2$ it also gives
$$
                    \|K_m^{1/2}f\|_2\le C_r\|f\|_r .                \tag{7}
$$
Integrate the indicator bound $C^{1/2}p^{(1+c)/2}$ by layer cake, using the smaller of one and $\|f\|_r^r/t^r$ at height $t$ for either sign. This is uniform in (1), with no truncation of the input space. As in [AR157i §3](aspect157i.md) it gives uniform higher moments on every fixed upper band. The centered norm stays below one by a fixed amount. Indeed clip a raw unit vector at height $H$ and recenter. The discarded part costs $O(H^{1-2/r})$ in reflected seminorm at gap $m$ by (7) and no more at larger gaps. For fixed $H$ the clipped centered pairing at a new gap $D'm$ is $O_A(H^2/D'^2)+o(1)$ by (2), the cross estimate and the Gaussian second moment formula of CV §2. Choose $H$ and then $D'$ to make the full pairing below $1/2$ for large $\beta$. Interpolate to $m$.

Neither this last bound nor $c_j=0$ puts an actual last crossing in (1). A last crossing needs a bound at **all later lengths**. In particular (4) required a finite pressure comparison with $M$ larger than the record. The short-scale pressure bound cannot be inserted there at arbitrary physical lengths.
