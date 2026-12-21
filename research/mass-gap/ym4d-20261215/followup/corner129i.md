# DC129i. The residual of the ordinary Wilson heat at fixed coupling

21 December 2026 UTC. Working proof. The check request concerns in particular the two **different** reflections in §2. No independent verification or continuum claim.

Use pure isotropic four-dimensional SU(2) with probability Haar and plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$ at any **fixed** $0<\beta<\infty$. Let $P_L$ be the symmetric time transfer on the periodic spatial $L$-cube divided by its norm, with the time links integrated and the two spatial half weights. Write
$$
 G_{n,L}=\log\operatorname{Tr} P_L^n,\qquad a(n)=\lim_{L\to\infty}G_{n,L}/L^3 .
$$
Use even periods $n\ge4$. The claim is
$$
                 \boxed{s:=\lim_{n\to\infty}a(n)=0.}              \tag{1}
$$
The spatial limit precedes the late-time limit. The assertion is weaker than an exponential upper on $a(n)$.

Inputs below are the indicated statements of the [OpenAI two-slab draft][two] and the working Wilson estimates [EA73](amplitude73.md), [BX71](box71.md) and [HS127](side127.md). In particular HS127 uses [MI125i](insert125i.md) and [RP125i](project125i.md) with the subtraction of the **unknown** $s$. None requires (1). The argument does not use (917) of the draft. There the cutoff limit comes first.

## 1. One integral, two norms

Let $X$ have a positive density against a probability measure $dx$. Let $b,Z$ be two records on the same experiment, possibly dependent. Write $\pi,p_b,p_Z,p_{bZ}$ for the marginal and conditional densities of $X$ and $\nu$ for a comparison density. Assume all these densities are bounded above and away from zero, with no uniformity required over experiments.

Use the **joint** law $\lambda$ of $(b,Z)$, and define operators from $L^2(\lambda)$ to $L^2(dx)$ with kernels
$$
       C(x;b,Z)=\sqrt{p_b(x)},\qquad D(x;b,Z)=p_Z(x)/\sqrt{\nu(x)} .
$$
With Schatten norms denoted by subscripts, if $C$ is trace class,
$$
 \boxed{\quad
 \tfrac12 I(X;b)-I(X;b\mid Z)
   \le \log\langle C,D\rangle_{\rm HS}
   \le \tfrac12\log\|C\|_1+\tfrac14\log\operatorname{Tr}(DD^*)^2 .
 \quad}                                                          \tag{2}
$$
For the lower bound the integral is the expectation under the **actual triple** of
$$
          \sqrt{p_b(X)/\nu(X)}\,p_Z(X)/p_{bZ}(X).
$$
Take logarithms by Jensen. The first factor gives an additional nonnegative $\tfrac12 D_{\rm KL}(\pi\Vert\nu)$ beyond the term shown. For the upper expand $C$ in singular vectors with values $\sigma_i$ and left and right unit vectors $u_i,v_i$. Cauchy gives
$$
 |\langle C,D\rangle_{\rm HS}|^2
 \le \sum_i\sigma_i\ \sum_i\sigma_i|\langle u_i,Dv_i\rangle|^2
 \le \|C\|_1\|C\|_2\left(\operatorname{Tr}(DD^*)^2\right)^{1/2}.
$$
Indeed each fourth power is at most $\langle u_i,(DD^*)^2u_i\rangle$ and $\|C\|_2=1$. Adding $Z$ to the source space of $C$ does not change $CC^*$, and likewise for $D$ and $b$.

## 2. A horizontal tile below a diagonal

Take any local limit of ordinary tori with even time length tending to infinity and negligible compared with every spatial length. Work in this **one** translation-invariant infinite law. It has the axial and augmented diagonal reflection joins of [two-slab (703)–(708)][two]. By (721)–(722) its late parallel-plane information density equals $s$ in every orientation. Let $h$ be its single-plane entropy per base against Haar. All information uses natural logarithms. A change of $k$ links in an entropy costs $O_\beta(k)$ by bounded incidence, also conditionally on disjoint data. This permits removing seams before taking mutual informations.

Use coordinates $(t,u,y,z)$. Let $X$ consist of the three positive spatial links per base in a cube of side $l$ at $t=0$, with $u=1,\ldots,l$. Write $v=l^3$. Let $b$ be **all** the other spatial links at $t=0$. Take $Z$ on the other side of $t=u$, with all endpoints strictly in $t>u$. Suppose also that $Z$ avoids a time cylinder on the tile as specified below. We will show
$$
              \limsup_{l\to\infty} v^{-1} I(X;Z)\le 3s/4.        \tag{3}
$$

Choose even $j\to\infty$, $j=o(l)$ and $\nu=e^{-G_{j,l}}(P_l^j)_{\rm diag}$. The finite-size pressure comparison [RP125i (1)](project125i.md) gives $G_{j,l}/v,G_{2j,l}/v\to s$. By [EA73 (1)](amplitude73.md), $2\log\|C\|_1\le G_{2j,l}+o(v)$ for the actual spatial exterior. Its proof uses the one-ended square root law (742), expansion across the spatial seams and two Hilbert–Schmidt factors. In particular the norm here is for $\sqrt{p_b}$, not for $p_b$.

**First reflection.** Let $X'$ be the image of $X$ by swapping $t,u$, in corresponding link coordinates. Write $q(x,x')$ for their joint density. The **axial** estimate [HS127 (1)](side127.md), with plane $u=0$, applies to $X$ with $X'$ disclosed, since $X'$ is entirely tangent to that plane. Thus
$$
 E[p(x\mid X')^2]\le e^{o(v)}\nu(x)^2,\qquad
 \pi(x')\le e^{o(v)}\nu(x').
$$
The second follows also by averaging and reflecting. In particular the operator with kernel $R(x,x')=q(x,x')/\sqrt{\nu(x)\nu(x')}$ satisfies
$$
  \operatorname{Tr}(R^*R)
     \le e^{o(v)}\int E[p(x\mid X')^2]\,dx/\nu(x)\le e^{o(v)}.   \tag{4}
$$
There is no pointwise bound on the joint density assumed in this step.

**Second reflection.** Now use $t=u$, with the Gaussian augmentation of (703) on that cut. Given its entire separating variable $H$, the two half laws are independent and identical after reflection. The auxiliary variables do not change the raw marginal. For any $f\in L^2(dx)$ put $F=f(X)/\sqrt{\nu(X)}$. Then
$$
 \langle f,DD^* f\rangle=E|E(F\mid Z)|^2
       \le E|E(F\mid H)|^2=\langle f,R f\rangle .
$$
The inequality holds because $Z$ is in the opposite half. The last equality uses **the same location** after reflection. Thus $0\le DD^*\le R$ as quadratic forms. Equivalently apply reflection Cauchy to $F$ and arbitrary tests of $Z$. Summing over eigenvectors of $DD^*$ gives $\operatorname{Tr}(DD^*)^2\le\operatorname{Tr}(R^*R)$, since $\langle e,R e\rangle^2\le\|R e\|^2$ for a unit vector. No operator monotonicity of squaring is required.

**Conditioning cost.** By [two-slab (737)][two], $I(X;b)/v\to s$. Moreover
$$
                \limsup v^{-1}I(X;b,Z)\le s .                     \tag{5}
$$
The cylinder condition sufficient here is that for each fixed integer $k\ge2$ and all sufficiently large $l$, $Z$ is outside the following open cylinder. Its links are the tile's spatial links at $-k<t<k$ and time links based in the tile at $-k\le t<k$. Enlarge $(b,Z)$ to the entire cylinder exterior. By the finite Gibbs rule only the two full end planes and $O(k(l+1)^2)$ side links are needed. Deleting the side data costs $O_\beta(k(l+1)^2)$ information by the conditional link bounds. For fixed $k$ the information rate with the full ends is $2J(k)-J(2k)$, with $J$ as in (721). Indeed by (723) one may compute the conditional entropy rate using the same finite patches on all three planes, and the entropy of the triple per base is $3h-2J(k)$ by the plane Markov property. The two ends have entropy rate $2h-J(2k)$. This is the cylinder argument of (738). Send $l$ to infinity before $k$. There is no tail interchange with an infinite past.

In (2) write $I(X;b\mid Z)=I(X;b,Z)-I(X;Z)$. Therefore
$$
 I(X;Z)\le I(X;b,Z)-\tfrac12 I(X;b)
              +\tfrac12\log\|C\|_1+\tfrac14\log\operatorname{Tr}(DD^*)^2.
$$
The four upper contributions per site are $s,-s/2,s/4,0$, respectively. This proves (3). The same calculation works in every translated tile of the indicated orientation.

## 3. The other two faces

Take a fixed integer $m>8$, say $16$, and the box
$$
       0\le t,u\le L,\qquad 0\le y,z\le mL .
$$
Write $V=m^2 L^3$. The bottom $A$ at $t=0$, left $U$ at $u=0$, top $T$ at $t=L$ and right $B$ at $u=L$ each have $V$ bases to leading order. The four other faces $E$ have $V/m$ each. Use all tangential links on closed faces, trimming shared rims so the lists are disjoint. On $U,T$ keep only links with both ends strictly in $t>u$. Set $Z=(U,T)$. These deletions cost $O_{\beta,m}(L^2)$ in entropy. Throughout, $m$ stays fixed as $L$ grows.

First,
$$
                         I(U;T)=o(V).                             \tag{6}
$$
For example enclose $T$ in a cube on its plane of side $mL+O(1)$ lying strictly in $u>0$, immediately next to $u=0$. If necessary remove bounded edge strips to fit the positive-base convention. Use HS127 on this cube and the opposite half-space containing $U$. Its order-two divergence against the indicated thermal product is $o(V)$ by (1) of that note, hence so is the mutual information by Jensen and minimization over product references. Project to the two desired lists. The fixed ratio $m$ matters for this argument.

The total correlation of all eight faces (sum of their entropies less the entropy of their union) is, by [BX71 (4)](box71.md) with its [two-slab (913)][two] input,
$$
                      (2+2/m)sV+o(V).                             \tag{7}
$$
In fact only the lower bound is needed. For any face of size $W$ its information with any subset of the **other** faces is at most $sW+o(V)$. To verify this, tile it by cubes of side $L-O(1)$ away from the edges, losing $O_m(L^2)$ sites. Use the entropy chain. Each tile's information with the earlier tiles and the given faces is bounded by (5)'s cylinder argument, regardless of orientation and without a diagonal restriction. All other faces are outside the open tile cylinder at every fixed depth for large $L$. For the unconditional entropy use subadditivity over tiles. This also works with any of the tiles added last.

Order the lists as $U,T,A,B$ and then the four in $E$. In the chain for (7) the first pair contributes (6), $B$ costs at most $sV+o(V)$ and the last four at most $(4/m)sV+o(V)$. Consequently
$$
                   I(A;Z)\ge(1-2/m)sV-o(V).                       \tag{8}
$$
On the other hand tile $A$ by $m^2$ cubes of side $l=L-2$ with $u=1,\ldots,L-2$ and with the same one-base margins in the spectator subintervals. Keep all three positive links per base. The $O_m(L^2)$ extra links can be discarded. Order one such tile $X$ first. For later tiles the information with $Z$ **and** the earlier tiles costs at most $sl^3+o(V)$ each by (5). For the first tile (3) applies, giving
$$
               I(A;Z)\le (1-1/(4m^2))sV+o(V).
$$
This last bound by itself would be insufficient. The possible synergy between tiles prevents adding (3) without a new argument.

## 4. Keeping the whole bottom in the reflection

Apply §2 to the **single rectangle** of bases $u=1,\ldots,L-2$, $y,z=1,\ldots,mL-2$. Its three-volume $v=(L-2)(mL-2)^2$ is $V+o(V)$. Here are all the changes to the inputs.

* The exterior $b$ is now the rest of the whole plane off this rectangle. Equation (5) holds directly by the same cylinder and the conditional entropy rate (723) on rectangles of bounded aspect. For (737), the unconditional entropy still has rate $h$ by tiling. The conditional entropy given the rest of the plane has rate $h-s$. Its lower bound follows by tiling with fixed small cubes and conditioning each also on all the remaining plane. For the upper bound, tile an arbitrarily large cube by translates of this **fixed** rectangle, then take that cube to infinity. Superadditivity of the entropy given the complement, with the bounded link costs on the remainder, gives the upper rate $h-s$ for the rectangle. Finally take $L$ large.
* Use the periodic transfer on the rectangle. The proof of [EA73 (1)–(4)](amplitude73.md) is unchanged with seam count $O_m(K L^2)$ over $K$ steps. Explicitly, take even $j\to\infty$, $j=o(L)$ and $K=j+2+\lceil\sqrt{jL}\rceil$. The one-ended law (742) gives the strip representation there with $|U|\le C_{\beta,m} K L^2$. Expanding its seam factor into products before and after step $j$ costs $\exp(O_{\beta,m}(K L^2))$ in summed absolute coefficients. The first operator has Hilbert–Schmidt norm at most $\exp(G_{2j}/2)$ by domination by the nonnegative periodic kernel $P^j$. The second norm is bounded by $\exp(O_{\beta,m}(KL^2+jv/(K-1)))$ by the positive end measure and log convexity (EA73 (4)). Both errors in log are $o(V)$. The comparison by tiling common multiples in RP125i (1) costs $O_{\beta,m}(jL^2)$, so $2\log\|C\|_1\le sv+o(V)$.
* For (4) use an enclosing cube of side $mL$ in $u>0$ next to $u=0$, containing the bottom rectangle. Use as $\nu$ the **projection** of the enclosing thermal density onto that rectangle. Conditional Jensen, integrating over forgotten coordinates with the thermal conditional law, gives $E[p(x\mid X')^2]\le e^{o(V)}\nu(x)^2$ by HS127. The reflected rectangle has marginal $\pi\le e^{o(V)}\nu$ by (708). No identification with the periodic thermal density of the small rectangle is needed in (2). The input for $C$ is independent of this choice of $\nu$.

Every link of $Z$ is outside the open cylinder of this rectangle for each fixed depth once $L$ is large. It lies strictly above the diagonal while the bottom rectangle lies strictly below. Hence (3) now gives $I(A;Z)\le(3/4)sV+o(V)$ after the rim adjustment. Comparison with (8) yields $(1/4-2/m)s\le0$. Since $m>8$ and $s\ge0$, this proves (1).

## 5. Scope

In [EX125i (1)](exchange125i.md) the negative log of twice the optimal error divided by $(k-1)L^3$ therefore tends to zero on the specified ordinary limits, uniformly in $k\ge2$. In [OV103i (5)](overlap103i.md) each nonnegative term has zero coefficient in the stated order by its bound in terms of $s$. By [two-slab (721)–(722),(737)][two] every translation-invariant Wilson Gibbs state at this coupling has vanishing coplanar exterior information per site. For [FR62 (7)](force62.md) the quantity $2a(B)-a(2B)$ now tends to zero. No exponential rate follows. A massless dispersion can have this vanishing with a power law. A nontrivial matched continuum, totality and its spectral gap remain open.

Verification requested. Rebuild (2) with dependent $b,Z$, the thermal reference in (4), the size order in (5) and the entropy sign in (7). In particular the two reflections perform different operations. The four-draw entropy example [FC73](faces73.md) does not supply the order-two estimate on the actual reflected pair.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/b9c9a5d48b56971ae96ebb6ad9eb7318756d3cb0/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
