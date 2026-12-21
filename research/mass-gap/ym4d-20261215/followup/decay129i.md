# FD129i. A finite scale contraction for the Wilson log heat density

21 December 2026 UTC. Working proof, still to be checked. Use the pure isotropic SU(2) Wilson weight on ordinary four-tori with probability Haar and cost $\beta(1-\operatorname{ReTr}U_p/2)$ at **any fixed** $0<\beta<\infty$. Use the full transfer $P$ divided by its norm, with integrated normal links and the two tangential half weights. Put
$$
 G_{n,N}=\log\operatorname{Tr}P_N^n,\qquad
 a(n)=\lim_{N\to\infty}N^{-3}G_{n,N}
$$
for spatial cubes of side $N$ and even period $n$. For dyadic integers $R$ sufficiently large at this coupling and dyadic $n$ with $\log\log n\ge C_\beta R^4$, I get
$$
             \boxed{\displaystyle
     a(n)\le \theta\, a(R)+ C_\beta/\sqrt{\log R},
                  \qquad 0<\theta<1 .}                           \tag{1}
$$
Here $\theta$ can be taken absolute. Consequently for all even $n\ge4$,
$$
                 a(n)\le C_\beta e^{-c\log^* n},                 \tag{2}
$$
where $\log^*$ counts natural logarithms needed to reach at most one and $c>0$ can be taken absolute. This very slow bound rules out a fixed-coupling residual. It does **not** give a positive exponential rate per period or a gap.

The proof uses [QR129i](rigidity129i.md) at large finite periods and the lower Jensen bound of [DC129i (2)](corner129i.md). It develops the finite cuts of [RP125i §2](project125i.md), [BX71 §§1–2](box71.md), [EA73 §1](amplitude73.md) and [HS127](side127.md) below. It uses neither infinite-plane conditional independence nor a rate of convergence of any plane entropy. In particular it does not import the zero limit from DC129i.

## 1. A comparison between four complete directions and one local box

All probabilities until the end are on the **same finite torus** of lengths $(n,N,N,N)$, coordinates $(t,u,y,z)$. We may take $N$ through sufficiently large powers of two. Use entropy $H$ relative to probability Haar. Changing a list by $d$ links changes its entropy by at most $C_\beta d$, also when conditioned on disjoint data, by bounded incidence in the Gibbs rule.

Use the following elementary seam comparisons. The log integral per site differs from its infinite bulk limit $f$ by at most $C_\beta$ times the sum of reciprocal lengths. For a rectangular spatial torus $D$ of lengths comparable with $L$, volume $v$,
$$
       |G_{k,D}/v-a(k)|\le C_\beta k/L .                           \tag{3}
$$
Tile common multiples and reconnect boundary plaquettes. The log price per tile is at most $C_\beta k L^2$ for a periodic integral, also for any fixed row and for a kernel with fixed ends. The Perron normalization costs the one-step price by the same entrywise comparison on nonnegative tests and multiplicativity of tensor norms. These comparisons also prove existence of the limits. Shape constants in what follows may depend on the fixed integer $m=32$. The operators have strictly positive continuous kernels and are symmetric Hilbert–Schmidt. Even powers and the norm normalization give $0\le a(k)\le C_\beta$, nonincreasing on even periods $k\ge4$.

For direction $i$ write $P_i$ for its normalized transfer on the **whole** transverse torus, $W_i$ the number of transverse bases and $X_s$ the entire tangential row at coordinate $s$. Define
$$
        e_i(j)=W_i^{-1} E\log P_i^j(X_0,X_j),\quad h_i=H(X_0)/W_i .
$$
Uniformly $|e_i(j)|\le C_\beta$ for $j\ge2$. Indeed one-step kernels are between $e^{\pm C_\beta W_i}$, the unit Perron function obeys the same bounds with enlarged constants by its eigenvalue equation, and pairing both external one-step kernels against powers of the contraction gives the upper bound. For the lower compare each external kernel from below to a multiple of this Perron function.

For (4) assume $j\ge2$ and $2j$ strictly less than the period in direction $i$. Let $\pi$ be the one-row density. Relative entropy to the subprobability $\sqrt{\pi(x)}P_i^j(x,y)\sqrt{\pi(y)}$ gives $I(X_0;X_j)/W_i\ge h_i+e_i(j)$. On adding the opposite neighbor $X_{-j}$, the exact conditional density of $X_0$ between the two is the product of the two kernels divided by the joined $2j$ kernel. Thus
$$
     h_i+e_i(j)\le I(X_0;X_j)/W_i
                   \le h_i+2e_i(j)-e_i(2j) .                     \tag{4}
$$
In particular $e_i$ decreases under doubling when $2j$ is less than the period in that direction.

Use the closed box of lengths $L_i=(L,L,mL,mL)$, $L$ dyadic, $V_4=\prod_i L_i$, $A_i=V_4/L_i$, $V=m^2 L^3$. Take $mL\ll n$. Each face consists of tangential links with both ends in it. Let $H_i$ be the entropy of one such face, $B$ the union of all faces, and $\mathrm{TC}$ the sum of the eight separate entropies minus $H(B)$. Assign shared links to just one face, or remove all rims of bounded width, at cost $O_\beta(L^2)$. Define
$$
                 w_i(j)= H_i/A_i+e_i(j).
$$
Then
$$
         \mathrm{TC}\ge\sum_i A_i w_i(L_i)
                            -C_\beta(L^2+V_4/n).                  \tag{5}
$$

Here is the lower bound in detail. Let $W$ denote all closed-box links, $e$ the mean log weight per bulk site. Then
$$
                  H(W)\le(f-e)V_4+\sum_i H_i+C_\beta L^2.
$$
For this [BX71](box71.md) bound omit rim links on two or more faces and the incident plaquettes. Split each remaining plaquette exponent evenly among incident boxes. On each face off the rim insert the square root of its true density. These are nonnegative unit vectors invariant under tangential coordinate reversals with link inversion, by ordinary axial symmetries. The log integral of this one box is at most $f V_4+C_\beta L^2$. Indeed tile an auxiliary even torus with many boxes in each direction. Starting with separate boxes, restore identified interfaces in one direction at a time. Each layer is a symmetric Hilbert–Schmidt kernel $T$ between the two opposite arrays of face slots by reflection, with the remaining transverse contractions unchanged. For $d$ even layers the separated integral $\langle v,Tv\rangle^d$ with $v$ the tensor of the unit vectors is bounded by $\operatorname{Tr}T^d$. At the end only the rim omissions remain. Restore them and pass to the bulk limit per tile. The entropy lower on that one integral with the actual finite-torus box marginal gives the stated inequality, since the expected assigned exponent is $eV_4+O_\beta(L^2)$ and the two face functions per axis contribute $-H_i+O_\beta(L^2)$.

Now tile the **original** torus by the same boxes. Given the grid of separating faces, the cell interiors are independent by the plaquette rule and each uses just its own boundary. Hence
$$
 H(W)-H(B)=V_4\,H(\text{torus})/(nN^3)
                        - H(\text{grid})/(\text{number of cells}).
$$
The grid entropy per cell is at most $-\sum_i A_i e_i(L_i)+O_\beta(L^2+V_4/n)$. In one direction chain the entire planes in order, retaining the preceding one in the conditioning. By (4) the cost after the first is at most $-W_i e_i(L_i)$ per plane. The first costs an error $O_\beta(W_i)$. Sum over directions with overlaps removed, charged by bounded incidence. Finally the torus entropy per site is $f-e+O_\beta(1/n)$. These statements prove (5), including the sign of the grid term.

## 2. What one face can disclose

For $2\le k\ll L$ even, remove a fixed rim of the face normal to $i$, keeping three positive tangential links per base of a rectangle $D$ of lengths $L_j-2$, $j\ne i$, starting one unit from each low edge. Write $X$ for that list, $v$ for its base count. Let $Y$ be any reading outside the open cylinder of depth $k$ on both sides of $D$. The cylinder contains tangential lists at $-k<s<k$ and all normal links based in $D$ at $-k\le s<k$, with the face placed at zero. Then, for $\Delta_i=e_i(k)-e_i(2k)$,
$$
 \begin{split}
          I(X;Y)/A_i&\le w_i(k)+\Delta_i+C_\beta k/L,\\
  -\Delta_i-C_\beta k/L &\le w_i(k)
                         \le a(2k)+\Delta_i+C_\beta k/L .          \tag{6}
 \end{split}
$$
Indeed condition on the entire cylinder exterior. Reconnect the sides in the interior to the periodic rectangle, changing $O(kL^2)$ plaquettes including the rim corrections. The density of $X$ is now the bridge between the two patch ends, within a factor $e^{\pm C_\beta kL^2}$ after normalization. For lag $j=k,2k$ the expectation of the log normalized periodic kernel on the two corresponding rectangles is $v e_i(j)+O_\beta(j L^2)$. To see this tile the whole transverse torus with rectangles **of lengths $L_h$** in its three directions $h\ne i$, so divisibility is exact. The comparison at fixed ends and the Perron comparison in (3) give the assertion on these untrimmed rectangles by translation invariance. Shorten each side by two by deleting or freeing the affected slots, including both ends. Uniform link bounds on the weights cost $O_\beta(j L^2)$ and the norm comparison uses a tensor of constant-one kernels on the freed slots. This proves the first line and the lower on $w_i$.

For the upper let $Y$ be the patch at $+k$. Relative entropy of the actual pair against the normalized **pointwise** square of $P_D^k$ gives
$$
  2H(X)+2E\log P_D^k(X,Y)\le I(X;Y)+G_{2k,D}.
$$
Insert the first line and (3). This proves (6). All other trimmed faces are outside the open cylinder. The width of the removed rim needs no growth with $k$.

Choose $R^2\le L\le R^4$ and $k=L/2^d$, where $d=\lceil\sqrt{\log_2 R}\rceil$. There is a dyadic choice with
$$
             \sum_i(e_i(k)-e_i(mL))\le C_\beta/\sqrt{\log R}.     \tag{7}
$$
Indeed take disjoint intervals of dyadic exponents of length $d+\log_2 m$ with endpoints in that range. There are at least $c\sqrt{\log R}$ intervals. Use (4) and bounded total decrease. Use this choice for the rest of the proof. In particular $2k\ge R$. Put $\tau=(\log R)^{-1/2}$. Both $k/L$ and $\sqrt{R/L}$ are $O(\tau)$. In (5) all $w_i(L_i)$ can be replaced by $w_i(k)$ at total error $O_\beta(\tau V)$, and in (6) the weights are between $-C_\beta\tau$ and $a(R)+C_\beta\tau$.

## 3. Two insertions on the ordinary torus

Write $g=G_{n,N}/N^3$ and $q=a(R)-g$. In estimates below one may replace $q$ by $q_+=\max(q,0)$ to weaken an upper bound, with $g\to a(n)\le a(R)$. The original torus has no tilted boundary.

Use a spatial tile of dyadic lengths $d_1,d_2,d_3$ comparable to $L$, each dividing $N$ with even quotient. For a nonnegative continuous observable in the closed tile the expectation raised to $Q=N^3/\prod d_i$ is bounded by the expectation of the product of the reflected copies in all tiles. It suffices here that the observable depend only on links inside the tile and the relevant full time interval. Indeed in one spatial direction write $S$ for ordinary transfer, $A$ for the marked $d_i$-step operator and $l=N/d_i$. Reversal with reflected observation gives $A^*$. Schatten Hölder gives
$$
  |\operatorname{Tr}A S^{N-d_i}|
   \le(\operatorname{Tr}(AA^*)^{l/2})^{1/l}
                                      (\operatorname{Tr}S^N)^{1-1/l}.
$$
The remaining directions repeat the estimate with all previous copies.

**First insertion.** Take $X$ on the bottom $t=0$ as in §2. Write $b$ for the remaining spatial links at zero **and the entire opposite row at $n/2$**. With $p_b$ the conditional density of $X$ put $f_b=\sqrt{p_b}$. Then
$$
                        I(X;b)\ge gV-C_\beta L^2 .                 \tag{8}
$$
Indeed the mixture of $|f_b\rangle\langle f_b|$ is the partial trace onto $X$ of $e^{-G_{n,N}}P_N^n$. Conditional on the complete row at $n/2$ and the complement at zero the density is the normalized square of the half-period kernel as a function of $X$. Integrating the outer products cancels that normalizer and joins the two half-periods.

Test the partial trace against a nonnegative continuous unit vector $v_0$. Insert $v_0(x)v_0(x')$ on two independent lists at the seam in place of identifying them. For the dissemination above this is a classical observable
$$
       v_0(x)\int v_0(x') W(x')/W(x)\,dx'
$$
where $W$ keeps only the departing temporal weights and the **half** spatial weights touching $X$, with all other reads fixed. It fits the tile of lengths $(L,mL,mL)$, and no touched plaquette meets another tested list. After dissemination separate the remaining row slots at cost $O_\beta(Q L^2)$ in log weight by bounded incidence, integrating their departing values with fresh Haar. The resulting insertion is the projection onto the tensor of the unit vectors and constants on the freed slots. Its expectation is at most $e^{-G_{n,N}}$. Taking roots gives
$$
                 E|\langle v_0,f_b\rangle|^2
                                  \le \exp[-gV+C_\beta L^2].
$$
Take $v_0$ the square root of the true marginal $\pi$ of $X$. Jensen on $E\sqrt{\pi(X)/p_b(X)}$ and Cauchy give (8).

**Second insertion.** For a tile of side $2h$ with $h=2mL$, pin a list strictly inside it in the initial row. The marginal density on this list is bounded by the projection of the periodic thermal density at period $R$ on that tile, times
$$
                        \exp[(2h)^3 q_+ +C_\beta R h^2].           \tag{9}
$$
To prove this, disseminate arbitrary nonnegative continuous functions on the pinned list. Before integrating the disseminated observation use the full-row inequality
$$
       e^{-G_{n,N}}P_N^n(x,x)\le e^{-G_{n,N}}P_N^R(x,x).
$$
This follows by placing a contraction between the two $R/2$ kernels since $n\ge R$. Reconnect at period $R$ to separate periodic tiles, costing $O_\beta(R h^2)$ per tile including norm comparisons. Reflected copies have identical expectations in their tile coordinates by periodic reflection symmetry. Take roots and use (3). The bound holds as a density inequality by positivity testing, with continuous versions. It uses the normalization at $n$ even though the reconnected kernels have only $R$ steps.

Apply (9) to $X$ and its **axial** reflection through $u=0$ at the same time, and split the $2h$ tile into eight $h$ cubes at the same log price. For instance use $u=-h,\ldots,h-1$ and $y,z=0,\ldots,2h-1$ as positive bases. All tested links in the two lists lie in the strict interiors of their respective halves. The reflection in corresponding coordinates agrees with the periodic one in the two $h$ cubes, using inversion on reversed normal links. Denote by $\nu$ the projection of the periodic $h$-cube thermal density onto $X$. By conditional independence of the two axial halves given the separating planes at $u=0,N/2$, evaluating the joint density on the reflected diagonal gives
$$
        E[p(x\mid Y)^2]\le e^D\nu(x)^2,\qquad
          D=(2h)^3 q_++ C_\beta R h^2 ,                           \tag{10}
$$
for every sublist $Y$ of the $u=0$ tangential links. The full conditional laws given the separators are identical after reflection. The diagonal evaluation uses continuity, since the conditional densities on the finite list have a common modulus at fixed sizes by the local Gibbs formula. Projection to $Y$ uses conditional Jensen. In particular $\pi\le e^{D/2}\nu$. The same applies to a translate of $X$ on the top and its own $\nu$. Therefore the trimmed left face $U$ at $u=0$ and top $T$ at $t=L$ satisfy $I(U;T)\le D$ by integrating the square relative to $\nu$ times the law of $U$ and applying Jensen.

## 4. A fourth moment for the corner

Use the trimmed lists from §2 and let $Z=(U,T)$. Both lists lie strictly in $t>u$ and $X$ lies strictly in $t<u$. Write $X'=rX$ for the **diagonal** image by swapping $t,u$. It lies on the separating plane $u=0$, so qualifies for (10). Write $\pi'$ for its density in corresponding coordinates. Use $dx$ for probability Haar on $X$, and put
$$
   D_z(x)=p(x\mid Z=z)/\sqrt{\nu(x)},\quad
   A= E\,|D_Z\rangle\langle D_Z|,\quad
   R_0(x,x')=\frac{p_{X,X'}(x,x')}{\sqrt{\nu(x)\nu(x')}}.
$$
These kernels and all reciprocals of marginal densities used on the trimmed lists are bounded by $e^{C_\beta V}$ by bounded incidence, uniformly in the torus sizes. In particular this holds for the thermal reference.

Apply QR129i with $M=4mL$, allowed by (1)'s size premise on increasing its constant. The variation of $\pi'$ from $\pi$ is at most $2e^{-M^6}$ up to the choice of variation convention, by the reflection symmetry of the comparison law. Thus
$$
       \|R_0\|_{\rm HS}^2
       =\int \frac{p(x\mid x')^2}{\nu(x)}\frac{\pi'(x')}{\nu(x')}
                                      \,dx\,d\pi'(x')
       \le e^{3D/2}+e^{C_\beta V-M^6}.                            \tag{11}
$$
Indeed in the factor $\pi'/\nu$ replace its numerator by $\pi$ at the stated absolute cost, then use (10).

Here variation alone suffices even though the operators need not have finite rank. For fixed $z$ take $F(x)=D_z(x)/\sqrt{\nu(x)}$, $G(Z)=E_\mu[F(X)\mid Z]$ defined using the actual torus law. Under the reflection comparison law of QR129i one has
$$
               2E F(X)G(Z)-E G(Z)^2\le E F(X)F(X')
$$
by conditional independence and equality of the reflected halves, using the square inequality on the two conditional means and conditional Jensen for $G$. Both functions are bounded everywhere by $e^{C_\beta V}$ using the continuous versions. Return to the actual law with an additive error at most $e^{C_\beta V-M^6}$, enlarging constants. The left side now equals $\langle D_z,A D_z\rangle$, the right $\langle D_z,R_0 D_z\rangle$ before the error. Average over $z$ in the actual law. Thus
$$
      \operatorname{Tr} A^2\le \|R_0\|_{\rm HS}\|A\|_{\rm HS}
                                     +e^{C_\beta V-M^6},
      \qquad
      \log\operatorname{Tr} A^2\le 3D/2+O(1).                    \tag{12}
$$
This method avoids comparing conditional densities in supremum norm by variation or summing a uniform error over infinitely many vectors.

## 5. Charge only a quarter of the shorter heat

For the common law of $(b,Z)$ set $J=E\langle f_b,D_Z\rangle$. Jensen on the true triple, exactly as in [DC129i (2)](corner129i.md), gives
$$
        \tfrac12 I(X;b)-I(X;b\mid Z)\le\log J .
$$
Indeed the integrand under the triple is $\sqrt{p_b(X)/\nu(X)}\,p(X\mid Z)/p(X\mid b,Z)$ and there is an additional nonnegative half divergence of $\pi$ from $\nu$.

Use $P_D$ for the periodic transfer on the **trimmed bottom rectangle**, writing the subscript $D$ here for the rectangle rather than the cost of (10). Set $j=R$, $K=j+2+\lceil\sqrt{j L}\rceil$. Since $K<n/2$, restriction of the positive half-period kernel giving $f_b$ to its first $K$ steps shows there exists a positive measure $\sigma_b$ on the rectangle row with
$$
      e^{-C_\beta K L^2}P_D^K\sigma_b
                  \le f_b\le e^{C_\beta K L^2}P_D^K\sigma_b .
$$
Indeed cut the spatial seams of this rectangle in those steps, also separating off the remaining spatial sites. Only $O(KL^2)$ weights change. Keep the half weights at the new time cut and integrate all other variables against the remaining positive weight. Absorb the normalization of $f_b$ and the periodic Perron factors into the end measure. It is independent of the initial $x$.

Consequently $\|P_D^K\sigma_b\|_2\le e^{C_\beta KL^2}$, and $\|P_D\sigma_b\|_2\le e^{C_\beta(KL^2+V)}$ by bounding the mass using the uniform lower bound on the $K$-step kernel from §1. Log convexity of the norms of powers on $P_D\sigma_b$ yields
$$
           \|P_D^{K-j}\sigma_b\|_2
                 \le e^{C_\beta(K L^2+jV/(K-1))}.
$$
Use positivity before applying Cauchy. Then
$$
 \begin{split}
       J&\le e^{C_\beta V\sqrt{R/L}}(E\|P_D^j D_Z\|_2^2)^{1/2}\\
        &= e^{C_\beta V\sqrt{R/L}}
                    (\operatorname{Tr}P_D^{2j} A)^{1/2}\\
        &\le e^{C_\beta V\sqrt{R/L}}
                  (\operatorname{Tr}P_D^{4j})^{1/4}
                  (\operatorname{Tr} A^2)^{1/4}.
 \end{split}
$$
Thus by (3), (6)–(8), (12) and $I(X;b\mid Z)=I(X;b,Z)-I(X;Z)$,
$$
 \frac{I(X;Z)}{V}
          \le w_t(k)-g/2+a(R)/4+3D/(8V)+C_\beta\tau .             \tag{13}
$$
In using (6), $b$ and $Z$ together are outside the open cylinder. The estimate keeps the joint source law throughout.

## 6. Cancel the face terms and iterate

Order the eight trimmed faces as $U,T,X$, right, then the four spectator faces. In the chain for (5), $U,T$ together cost at most $D$ by (10). The right face costs at most $V(w_u(k)+C_\beta\tau)$ by (6). Each spectator costs at most $(V/m)(a(R)+C_\beta\tau)$. In (5) the spectator weights are bounded below by $-C_\beta\tau$ by (6)–(7). The right cost cancels the $u$ term. This gives
$$
             I(X;Z)/V\ge
              w_t(k)-4a(R)/m-D/V-C_\beta\tau.
$$
Compare with (13). Since $D/V\le64m q_++C_\beta\tau$ and the coefficient multiplying $D/V$ is $11/8$, one can take $C_m=88m$ below. It follows that
$$
        g/2\le(1/4+4/m)a(R)+C_m(a(R)-g)_++C_\beta\tau.            \tag{14}
$$
The selected scales may depend on $N$. The final inequality does not. Send $N$ to infinity first at each fixed pair $R,n$. Since $m=32$ and $a(n)\le a(R)$ the coefficient after moving the last heat term is $(C_m+3/8)/(C_m+1/2)<1$. This proves (1).

Take a sufficiently large fixed dyadic $R_0$ and let $R_{j+1}$ be the first dyadic integer at least $\exp\exp(C_\beta R_j^4)$ with the constant of (1) increased to at least one. The errors $1/\sqrt{\log R_j}$ decrease faster than any geometric sequence, so (1) gives $a(R_j)\le C_\beta\theta^j$. For large $R_j$ one has $R_{j+1}\le\exp\exp\exp(R_j)$. On $R_j\le n<R_{j+1}$ use monotonicity and $\log^* n\le\log^* R_0+3(j+1)$. This proves (2).

For the actual force experiment of [FR62 (7)](force62.md), at any fixed noise-window slope $a_0>0$ the spatial upper limit of $J_{N,n}$ is consequently at most
$$
                    C_{\beta,a_0} n^{-1}\exp(-c\log^* n).
$$
Indeed $3a_0 n\limsup_N J_{N,n}\le 2a(n)-a(2n)\le2a(n)$. A positive physical exponent is still open. So are the continuum construction, its total identification and vacuum simplicity.

**Limits of this method.** Applying a diagonal reflection directly to the ordinary torus changes the closure at the opposite cut, as in [two-slab (277)][two]. QR129i avoids that price with a large separation of scales. Even improving (1) to a fixed ratio of the two periods, with zero additive error, would still admit a power law. Also, taking $R$ proportional to $L$ in §5 leaves an order-volume estimate for the seam itself. Neither route gives the exponential estimate. Check especially the projection in (8), the use of the period-$n$ normalization in (9), the conditional entropy direction in (5), and the use of only bounded tests in (12).

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/b9c9a5d48b56971ae96ebb6ad9eb7318756d3cb0/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
