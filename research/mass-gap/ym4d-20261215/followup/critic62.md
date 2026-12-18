# CR62. One information cost and a spacetime bound for the remote prediction

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, same-family working argument. [Input e4bcd773](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/tree/e4bcd773). No empirical or framework premise. No independent or formal verification.

On a translation-ergodic volume-first law at **fixed** coupling, a log heat upper of any strict power below three on an unbounded sequence gives the edge $(3-\delta)/C_*$ and simplicity. At growing coupling there is a corresponding conditional bound on **all** buffered spacetime generators of bounded raw second norm, at an explicit large auxiliary size. The growth cost is much smaller on words of bounded lattice thickness. Neither the required heat nor an interacting matched limit is obtained.

## 1. Leave the whole spatial history outside

Use ordinary isotropic four-dimensional Wilson SU(2), probability Haar, exponent $\beta$ times the sum of plaquette half traces. Use a translation-invariant infinite-volume DLR law with the axial symmetries and positive transfers of [AR60](array60.md), $R[1]=[1]$, $H=-m\log R$ for $m>0$. For a separate even spatial cube of side $s$, the same coupling and an integer $1\le u\le s/4$ put
$$
 S=s/m,\qquad G=\log\operatorname{Tr}(T_s/\|T_s\|)^{2u}.
$$
Use the full transfer with temporal integration and spatial half weights. Write $\mathcal B_L$ for the exterior of the links having both ends in $[-L,L]^4$ and $a_L(F)=\|E(F\mid\mathcal B_L)\|_2$.

Let $F$ be a real centered gauge invariant supported in $[0,b]^4$, $\|F\|_2\le1$, $|F|\le B$, $B\ge1$. Choose integers $1\le b<L$, $M=\lfloor s/(64L)\rfloor\ge1$. Then
$$
 \boxed{\quad
 \|\mathbf1_{[0,E]}(H)[F]\|\le a_L(F)
       +\left(58 B^2 e^{2uE/m}G/M^3\right)^{1/4},\quad E\ge0 .\quad}       \tag{1}
$$
Use the $M^3$ grid of pitch $4L$, in any order. With the private signs $X_i$ of means $F_i/B$ and the reflected opposite real array $Y$ across gap $u$, [PE55 (1),(6)](period55.md) give $I(X;Y)\le29G$ as in AR60. The transverse widths are below $s/8$, $2b+u\le s$, and the two arrays are projections of identically specified reflected records with independent coins. No spatial cuts are used for the information.

Let $p_i=E(X_i\mid X_{<i})$ and $P_i$ its coin average at fixed field. All earlier marks are exterior relative to site $i$. Hence $B\|P_i\|_2\le B\|p_i\|_2\le a_L(F)$ by projection and independence of the coins. The residual $D_i=F_i-BP_i$ has raw norm at most one by projecting $F_i$ onto the earlier signs and then averaging the coins. Its opposite copy is readable from $Y$. Thus
$$
 \sum_i\langle[D_i],R^u[D_i]\rangle
 =B\sum_i E[(X_i-p_i)D_i^{\rm opposite}]
 \le B\sqrt{2M^3 I(X;Y)}
$$
by conditional expectation onto $Y,X_{<i}$, the binary Pinsker inequality and the entropy chain. Restrict to the band and use the triangle inequality in the normalized direct sum. This gives (1).

**Fixed coupling.** Set $m=1$, $0<\beta<\infty$. Suppose along any unbounded sequence of even sides
$$
      2u/m\sim C_*\log S,\quad G\le S^{\delta+o(1)},\qquad
       0<C_*<\infty,\quad 0\le\delta<3.                             \tag{2}
$$
First keep $F,L$ fixed, and send $s$ through the sequence. For $E<(3-\delta)/C_*$ the last term of (1) vanishes. If the law is jointly translation ergodic, [ET54 (1)](tail54.md) and reverse martingale convergence give $a_L(F)\to0$ as $L\to\infty$. Bounded local readings are dense. This proves the stated edge on the entire centered completion, including the zero test. The auxiliary size can depend arbitrarily on the coupling. In particular if (2) holds on an unbounded list **at each** refining cutoff with $2u\sim K_\beta\log s$, the resulting lattice rates $(3-\delta_\beta)/K_\beta$ may be multiplied by the chosen inverse spacing and used on all centered matched vectors whenever their physical lower limit is positive.

## 2. Moving both ends of a spacetime reading

Here is an explicit replacement for the qualitative cost in [CU52 §2](continuum52.md). Let $\beta\ge1$, $w,d\ge1$ integers. Let $J$ be real measurable gauge invariant, $|J|\le1$, odd about the bond plane at time $1/2$, supported at times $1-w,\ldots,w$ in a spatial box $[0,d]^3$. Fix any $0<r<1$ and put $h=1+1/r$. For $0<\eta<1/2$ and $L\ge C(d+w+1)$,
$$
 E|E(J\mid\mathcal B_L)|
 \le Cw\eta+
 L^{-1/2}\exp\!\left[C_r h^w\{\beta(d+w+1)^3+\log(1/\eta)\}\right] .   \tag{3}
$$
Constants are absolute except for the indicated dependence on $r$. The radius and time thickness are in lattice units. This first norm also controls a sign chosen from the entire exterior.

Use the free-ended cylinder in [ET54 §2](tail54.md), in temporal gauge. This gauge is used only **after** the boundary comparison on the original gauge-invariant integrand. Use a pointwise bounded, gauge-invariant, odd representative by finite vertex gauge averaging and antisymmetrization if needed. Reversal in temporal gauge just reverses the order of spatial rows. On the internal spatial links of a rectangle use Haar kernel
$$
 C(x,y)=\exp(\beta\textstyle\sum_e x_e\cdot y_e),
 \qquad W(y)=\exp(\beta\textstyle\sum_{p\ {\rm internal}}\operatorname{ReTr}(U_p(y))/2).
$$
Below $A=\exp(C_r\beta q)$ with sufficiently large $C_r$, where $q\le C(d+w+1)^3$ bounds the links of every rectangle used, including enlargements.

**Peel both ends together.** In a current slab of $2k$ rows, $k\ge2$, let $y=(y_-,y_+)$ be the two outermost rows and $x=(x_-,x_+)$ their respective inner neighbors. These are distinct, also at $k=2$. Use a common rectangle containing all current supports in each row. Variables in each row name just its internal links. Set $C_2=C\otimes C$, $W_2=W\otimes W$. The current mark $F$ has a bound $M_0\ge1$ on its **Haar second norm in $y$** uniformly in the other arguments. Start with $M_0=1$. At fixed other variables replace
$$
 h_x(y)=C_2(x,y)F,\qquad h'_x=P_D^{W_2} h_x,\qquad
 V_D=\mathbf1_{[1/D,\infty)}(C_2)L^2,\quad D\ge1 ,
$$
using the projection onto $V_D$ in $L^2(W_2\,dy)$. With $C_2(x,y)$ removed, the remaining conditional weight of $y$ is $W_2(y)v(y)$, with $v$ a product of linear exponential fields of lengths at most $5\beta$ by the rectangular incidence argument of [QR54 (2)](exterior54.md). By QR54 (3) on the two copies, $\|C_2^{-r}v\|_2\le e^{C_r\beta q}$. Subtract the ordinary Haar projection of $v$ onto $V_D$ in the weighted pairing with $h_x-h'_x$. The remaining Haar norm is at most $D^{-r}\|C_2^{-r}v\|_2$. Weighted contraction and the elementary exponential bounds on all factors give
$$
 \left|\int(h_x-h'_x)W_2 v\right|
       \le A M_0 D^{-r}\int C_2(x,y)W_2(y)v(y)\,dy .                 \tag{4}
$$
The right integral is the empty insertion. No continuity of $F$ is used.

Define $B_x=C_2^{-1}h'_x$ on the finite span. Then $h'_x(y)=\int B_x(z)C_2(z,y)\,dz$, and $\|B_x\|_2\le D\|h'_x\|_2\le e^{C\beta q}D M_0$ in $z$. Let $L_*(x)$ include **all** spatial weights touching the changed links of $x$, including mixed plaquettes with their other links fixed. Also include the remaining temporal factors there. For $k>2$ these are $C(a_-,x_-)C(a_+,x_+)$ with $a_\pm$ the next inner rows. At $k=2$ there is just $C(x_-,x_+)$. After integration in $x$ and renaming $z$ as the current pair of rows, the new mark is
$$
 F'(\ldots,z)=\frac{\int L_*(x)B_x(z)\,dx}{L_*(z)},\qquad
                 \|F'\|_{L^2(dz)}\le AM_0D .                         \tag{5}
$$
Indeed substitute the formula for $h'_x$ leaving $C_2(z,y)$ as the original transitions. The ratio of the two $L_*$ factors is bounded by $e^{C\beta q}$. Use the integral triangle inequality. All dependence on $y$ has disappeared from the mark. The spectator links in $L_*$ enlarge the spatial rectangle by at most one layer. The bound is uniform in these spectators, hence also holds in the enlarged pair of outer rows by integration. These substitutions hold against every multiplier independent of the changed blocks. The two-end operation commutes with time reflection, since exchanging the copies preserves the kernel, projection and complete weight including the central factor. In particular each new mark remains odd.

Choose $D=(AM_0/\eta)^{1/r}$. Each step costs at most $\eta$ in (4) and replaces $M_0$ by at most $(AM_0)^h\eta^{-1/r}$. Work to the central pair in $w-1$ steps. Intermediate marks need no positivity or pointwise control. In a tile use the additive error (4) with the other tiles kept at either the initial or **final** stage.

**Central pair.** For its current mark $F(x,y)$ on two single rows, project $C(x,y)F(x,y)$ using the same $P_D^{W_2}$ on the pair $(x,y)$, with the same choice of $D$. The remaining fields are $v(x)v'(y)$ with the same tilt bounds. Thus (4)'s weighted proof on the pair costs at most $\eta$ here too. The resulting kernel $H$ is antisymmetric. The operator $C^{-1/2} H C^{-1/2}$ has Hilbert-Schmidt norm at most $D^{1/2} e^{C\beta q} M_0$, since its matrix in the eigenbasis divides each retained entry by the square root of a product eigenvalue at least $1/D$. It is skew-adjoint and gives exactly the insertion between the two halves of the feature factorization of $C$. Each feature vector has squared norm $C(x,x)$, so the same upper with a changed constant holds for $|H(x,y)/C(x,y)|$. Starting with $M_0=1$ the recurrence bounds this final supremum and skew norm by
$$
 K=\exp[C_r h^w(\beta q+\log(1/\eta))]\ge2 .
$$

**Tiling.** In a box of side $\lfloor L/2\rfloor$ tile at pitch $C(d+w+1)$ in all directions, with disjoint enlarged supports and collars and with central bonds aligned within each time layer. There are $N\ge c(L/(d+w+1))^4$ tiles. Fix signs $\sigma_i$ from the common exterior to agree with the signs of the conditional means. At $0<t\le1/(2K)$ replace the exponential of $t\sum_i\sigma_i J_i$ by the product of the linear factors at log cost $O(Nt^2)$. As in ET54, changing to periodic space and free time costs $O(\beta L^3)$ in log integral including normalization. Only boundary plaquettes change. Use temporal gauge now. With other tile factors nonnegative, the additive integrated error per tile for $1+t\sigma_i J_i$ is at most $wt\eta$ times the integral with this tile empty. Its corrected linear factor is everywhere at least $1/2$. Hence the total relative price is at most $\exp(CNtw\eta)$.

On a common cut the skew operators act on disjoint feature coordinates. The cost over the ordinary transfer norm is at most $(1+t^2 K^2)^{1/2}$ per tile by tensor factorization. Distinct time layers multiply by operator norm. The empty Perron power and endpoint norms cost at most $e^{C\beta L^3}$ relative to the free integral, by the single-row kernel ratio as in CU52 §3. Jensen on the fixed exterior gives the average absolute conditional mean at most
$$
 C\left[w\eta+tK^2+\beta L^3/(Nt)\right].
$$
Each translated radius-$L$ exterior is a smaller sigma algebra. Use stationarity, conditional Jensen and $t=1/(2K\sqrt L)$, absorbing polynomial prefactors into $K$. This proves (3).

## 3. The refining sequence

Assume (2), now with $m\to\infty$, $S\to\infty$, on the volume-first laws. For $\beta\ge1$ and every real gauge-invariant raw unit future reading $F$ of bounded physical support, assume a positive physical buffer and allow its temporal thickness in links to be $w_0=O(m)$. A sufficient size condition for this family, for any fixed $c>\sqrt2$, is
$$
             c^{w_0}\,\beta(m+1)^3=o(\log S).                       \tag{6}
$$
In particular $m+\log\beta=o(\log\log S)$ suffices simultaneously at every fixed physical width. For bounded lattice thickness it suffices that $\beta m^3=o(\log S)$.

First replace $F$ by its mean given the exterior of its containing rectangular block of links as in [MA57 §4](match57.md). The conditional mean depends on a single neighboring layer, represents the same reflected vector and has raw norm at most one. Two interior densities differ in ratio by at most $\exp(C\beta(m+1)^3)$ by counting the boundary plaquettes and both normalizers. Conditional Cauchy therefore gives amplitude $B=\exp(C_F\beta(m+1)^3)$ with $C_F$ uniform on fixed support bounds. This also applies to arbitrarily rare normalized inputs. The temporal thickness increases by at most a constant.

Use the replaced $F$ in $D=(F-U_0^2F)/2$. Write the translation by two as a product of reflections in consecutive bond planes within two steps of the temporal midpoint of the mark. Subtract in two stages, first the mark minus its first reflection, then this reflection minus its image under the next reflection. Each difference is odd about its own bond and has half-width at most $w_0/2+O(1)$ after translating the origin. Choose $r<1$ so close to one that $\sqrt{1+1/r}<c$. The supports can be displaced from the grid origin by $O(m)$, allowed by using radius $L/2$ in (3). Take $L=\lfloor S^\epsilon\rfloor$ with arbitrarily small fixed $\epsilon>0$. Applying (3) to unit-bounded odd parts with $\eta=B^{-4}(m+1)^{-8}$ gives
$$
 a_L(D)^2\le C B^2\left[(w_0+1)\eta + L^{-1/2} S^{o(1)}\right]
                   =o(m^{-2}) .
$$
Here the second norm costs one additional amplitude by $|E(D\mid\mathcal B_L)|\le B$. On $0<e_0\le H\le E$ the time multiplier $(1-e^{-2H/m})/2$ is at least $c_{e_0}/m$. Since $B,m=S^{o(1)}$ and $M=S^{1-\epsilon+o(1)}$, the last term of (1) is $o(1/m)$ and (1) excludes this whole band in the cutoff limit whenever $C_*E<3-\delta-3\epsilon$. Letting $\epsilon$ be arbitrarily small excludes every compact positive interval below $(3-\delta)/C_*$. The buffer can also be supplied by first advancing a future word by $m$ and undoing that advance on a bounded band.

Pass using common convergence of the means and translated reflected Grams at fixed physical times, and strong continuity on a total matched completion. Continuous positive-band filters follow by polynomial approximation in $e^{-H}$ with zero at infinity. There is no matching at a growing wait. The estimate leaves the kernel. Under the growing last-crossing hypotheses [MA57 (1)](match57.md) bounds every centered generator's limiting return by $C_F(1+T)^{-\alpha}$ with $\alpha>3$, so the kernel consists just of constants by density. Thus with those hypotheses the norm factor for every centered state at every increment $\tau>0$ is at most $e^{-(3-\delta)\tau/C_*}$, also after any limiting wait and normalization of a nonzero output. No normalization of disappearing finite-cutoff rays with unbounded raw cost is inferred.

## 4. Controls and decision

The free massless Bose heat in [GA30](activation30.md) fails (2) even after omitting the zero oscillator. There are order $(S/\log S)^3$ momenta with bounded exponent. A single additional level at energy $1/\sqrt{\log S}$ contributes only $\log(1+e^{-(C_*+o(1))\sqrt{\log S}})$ at this period. A stationary two-state process with precisely that rate has limiting static normalized coordinate, including when its rare mass goes to zero. This is a comparison outside Wilson. Its low positive compact bands vanish, illustrating the need for the separate vacuum input. For an independent visible rate one and squared overlap $e^{-j}$ on a second mode of rate $j^{-2}$, every fixed wait misses that mode as $j\to\infty$ while waiting $2j$ first gives a unit-increment return ratio tending to one.

Use (1) on the full spacetime class where (6) is affordable or take fixed coupling first. Try to bound $G$ there, or the single time information directly, and retain AR60 at smaller auxiliary sizes. A growing-coupling heat estimate, last crossing and nontrivial identification of the full field space remain open. Search on the default branch and open PRs for “Wilson exterior prediction”, and literature screening on reflection positivity, exterior conditioning and transfer entropy supplied no additional estimate used here. The local starting points were CU52, ET54, QR54 and AR60. [Finite replay](critic62.py) tests (4)–(5) in a rational three-state system. The two central rows share a single transition. Omitting its weight breaks exactness. The replay also tests reversal and uses floating point for the hidden-level controls. It gives no Wilson scaling estimate.
