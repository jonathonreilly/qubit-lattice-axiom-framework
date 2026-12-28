# GI242. Reversal cancellation in the Wilson bond inverse

28 December 2026 UTC. Use [PB241 §§1–3,7](pin241.md) and [GB241 §1](bond241.md) on the stationary open temporal-gauge path of the supplied four-dimensional isotropic pure Wilson SU(2) model. In particular the end rows are free with the actual Perron factors, $s$ is even and at least eight, $\beta\ge4$, and $f$ is a centered real invariant eigenunit with $0<r=e^{-E}<1$. Use $C_r=r/(1-r^2)$, $v=\nabla g$, $q=E_\pi|v|^2$ and $\|F\|_{-1}^2=\langle F,A^{-1}F\rangle$. The row weights $W_i$ are $w_i=i(N-i)$ inside and $N$ on both ends. The source coefficients $c_i$ still vanish on both ends.

## 1. How much the actual inverse must pay

Put $\rho=(1+38/(35\beta))^{-1/2}$. There is an improvement of PB241 (1) on an eigenunit,
$$
  VJ\ge \frac{C_r V^2}{\beta S}
  \frac{1+19/(140\beta)}{(3+\rho)/4+N/(2S)}.                     \tag{1}
$$
In particular for $\beta\asymp\log m$, $N=1+\lfloor m/\sqrt\beta\rfloor$ and $0<E\le1/m$,
$$
  2\beta J\ge 1+\frac{6/35+o(1)}{\beta}.
$$
Thus even the weaker upper $J\le(2\beta-1/3)^{-1}$ on the slowest eigenunit if in this band would exclude the whole band eventually. The upper is open.

In the same regime, impose only the one-row budget
$\beta q/C_r\le1+(0.105+o(1))/\beta$ from GB241 §2. Then
$$
                  \|R\|_{-1}^2/V\ge 0.08/\beta^2                \tag{2}
$$
eventually. This lower keeps the actual source in the inverse. It is uniform over the stated units and sides for a uniform remainder in the row budget.

To prove (1) use the Gaussian interpolant $u$ of PB241 §3 and write $p=\partial_Wu$, $M=\partial_W^2u$ at the bond midpoint $W=(X+Y)/2$. Let $L=E|p|^2$, $T=E|(I-\Pi_X)p|^2$ and $d(X)=E[\Pi_X p\mid X]$. By conditional independence of the two neighbors of an interior row the exact energy of $U=\sum u$ is
$$
  D(U)=S(L-T+\|d\|^2)/2+N(L-T)/2.
$$
The scalar $u$ is invariant under common spatial gauges by the Gaussian convolution and the invariance of the posterior input. Hence $d$ is equivariant and tangent. The two-vertex bound of GB241 (1) applies to $d$ since its rotation proof uses just these properties. Symmetry gives
$$
    2\|d\|^2=E[(d(X)+d(Y))\cdot p]
       \le \sqrt{2(1+\rho)\|d\|^2 L}.
$$

There is a separate cost in the Gaussian second degree. For each link $e$ with $p_e\ne0$ freeze $b=p_e/|p_e|$ and put $a=W_e\bar b$. Rotate the two incident vertices simultaneously on both rows as in GB241, with half-speed generators $j/2,-\bar b j b/2$. Choose an imaginary orthonormal basis $j$ starting parallel to $\operatorname{Im}a$ when nonzero. The three derivatives of $p_e$ are $j p_e$ by equivariance. They are orthogonal. The squared norms of the three input derivatives of $W$ are bounded by
$$
              7/2,\quad 5/2+(\operatorname{Re}a)^2,\quad
                         5/2+(\operatorname{Re}a)^2 .
$$
The ten other incident links cost at most $1/4$ each and the chosen derivative is $(ja+aj)b/2$. Test the adjoint of the output block $M_{e,*}$ on each of the three orthonormal output directions $j b$. By Cauchy, each squared norm is at least $|p_e|^2$ divided by its respective bound above. Summing, using $1/(5/2+x)\ge2/5-4x/25$ and $E\sum_e(W_e\cdot p_e)^2\le T$, gives
$$
            E\|M\|_{\rm HS}^2\ge(38/35)L-(8/25)T .
$$
PB241 (4)–(5) now imply
$(1+19/(140\beta))L\le\beta/C_r+T/(25\beta)$.
Inserting this into $D(U)$ leaves a nonpositive coefficient on $T$ for $N\ge2$. Since $\langle H,U\rangle=V$, this proves (1).

By PB241 (3), $C_r V/S\ge[2(1+(\cosh E-1)Q/S)]^{-1}$, with $(\cosh E-1)Q/S\le (1/10+o(1))/\beta$. Also
$$
 c_i=\frac{\sinh E}{\cosh E-1}
  \left(1-\frac{\cosh(E(i-N/2))}{\cosh(EN/2)}\right),
$$
by the Dirichlet recurrence. Factoring the difference of coshes into two sinhes shows $c_i/w_i=E(1+O((NE)^2))$ uniformly in the interior. Its variance under weights $w_i/S$ is $O(E^2(NE)^4)$. Hence $\sum c_i^2/w_i=(V^2/S)(1+O(\beta^{-2}))$. Subtracting the row in PB241 (9) from (1) gives (2) since $(19/70-0.105)/2>0.08$.

## 2. An upper for the part fluctuating under a vertex parity

Fix either parity of spatial vertices. Let $P_*$ condition on the orbits of that parity acting independently on **every row including both ends**, in the true path law. It differs from the fixed-pin conditioning in [PB240](bridge240.md). Write
$$
 R_\pm=\sum_{i=0}^{N-1} a_i^\pm ( e(X_i,X_{i+1})\pm e(X_{i+1},X_i) ),
 \qquad a_i^\pm=(c_i\pm c_{i+1})/2 .
$$
Thus $R=R_++R_-$. The following bounds on the logarithmic schedule use only a stationary **pair** integral $Q_\pm^*$ defined below. Write $K$ for absolute constants.
$$
\boxed{\begin{aligned}
  \|(I-P_*)R_+\|_{-1}^2/V &\le K\beta Q_+^*/C_r,\\
  \|(I-P_*)R_-\|_{-1}^2/V &\le
          K\beta^2 Q_-^* \log(2N)/(C_r N^2),\qquad
             Q_\pm^*\le K q .
\end{aligned}}                                                    \tag{3}
$$
In particular if $\beta q/C_r$ stays bounded, the second term costs $O(\beta\log(2N)/N^2)$, smaller than any fixed inverse power of $\beta$. Reversal removes a factor $\beta$ from the first estimate compared with propagating arbitrary increments. This concerns a component in the **full** inverse. No restriction is imposed on its trial functions.

Use PB240 §1's disjoint outward stars, with each row represented by $g x$ on a star, $x_1=1$, $g\in SU(2)$. Inverting incoming links is an orthogonal change also on their gradient vectors. Write $x,y$ for consecutive representative rows and suppress the star index. Put
$$
 \kappa Q=\sum_{l=1}^6 y_l\bar x_l,\quad |Q|=1,\quad
 t=\beta\kappa,\quad h=\bar g_i g_{i+1} Q,\quad O=\operatorname{Ad} Q ,
$$
taking $Q=1$ at $\kappa=0$ and $\kappa\ge0$. The reduced row chain is stationary and reversible Markov. Indeed the one-end factors are gauge invariant and each temporal star contributes $\exp(t\operatorname{Re}h)$, whose integral over the second rotation is independent of the first. Conditional on the representative path the initial rotations are independent Haar and all $h$ are independent with law $\nu_t\propto e^{t\operatorname{Re}h}dh$. This product holds because both ends are free. All expectations of pairs below use the resulting normalized representative chain.

On each star define the real $b_0^\pm$ and imaginary $b^\pm$ by the linear identity in $h=(s,u)$,
$$
 b_0^\pm s+b^\pm\cdot u
 =\sum_{l=1}^6\big[\langle v_l(x),h\bar Q y_l\rangle
                \pm\langle x_l,h\bar Q v_l(y)\rangle\big].
$$
Here $v_l$ uses the entire representative row. Define
$$
 Q_\pm^*=\beta^2 E_{x,y}\sum_{\rm stars}
        \left(\frac{|b^\pm|^2}{(1+t)^2}
                +\frac{|b_0^\pm|^2}{(1+t)^3}\right).
$$
By equivariance of $v$ and of the transition mean, all subtracted one-row terms in the scores are fixed by the representatives. The residual of each signed bond after $P_*$ is exactly the sum over stars of
$\beta[b_0^\pm(s-E_{\nu_t}s)+b^\pm\cdot u]$.
Under reversal $h$ becomes $Q\bar h\bar Q$. In particular
$$
                     b^+(y,x)=-O b^+(x,y).                        \tag{4}
$$

**Small $\kappa$ can be removed in this pair integral.** Put $T_x=\sum_{l=1}^6|v_l(x)|^2$ per star. Then
$$
 Q_\pm^*\le K e^{-c\beta}q+
        K E_{x,y}\sum_{\rm stars}(T_x+T_y)(6-\kappa) .             \tag{5}
$$
In particular this proves the last bound in (3). For any fixed small absolute $\delta>0$, on $\kappa\ge\delta$ subtract $x_l$ from $\bar Q y_l$ in the first pairing, and subtract $\bar Q y_l$ from $x_l$ in the second. The subtractions vanish in the respective sums by tangency for the real coefficient and orthogonality of the gradient of the invariant $g$ to star gauge directions for the imaginary coefficients. Now $\sum_l|x_l-\bar Q y_l|^2=2(6-\kappa)$.

For the other event, return to the actual pair before choosing representatives. Both $T_x,T_y$ are invariant under all site gauges, and $\kappa$ is independent of rotations at this star in either row. Insert independent Haar rotations on the second row at its center and one neighbor before the temporal tilt as in GB241. At frozen original rows their density is proportional to
$\exp\{\beta[d\cdot(a+z)+b\cdot z]\}$ on two unit three-spheres, where $|a|,|b|\le5$ and $\kappa=|a+z|$. Indeed the shared link pairs the two rotations by an orthogonal transformation absorbed into the variable $z$, and the remaining incident links are linear in just one rotation each. All other factors are unchanged. If $|a+z|\le1/100$, move $z$ round a great circle through angle $1/10$ in a tangent direction of nonnegative dot product with $b$, then choose $d$ aligned with the new sum. The gain in the exponent divided by $\beta$ is at least
$2\sin(1/20)-2/100-5(1-\cos(1/10))>1/20$.
The exponent divided by $\beta$ has bounded Lipschitz constant, so a fixed product cap about a maximum bounds this event's conditional probability by $K e^{-c\beta}$. Integrate with the true two-rotation normalizer, taking $\delta=1/100$. The elementary bound $|b^\pm|^2+|b_0^\pm|^2\le K(T_x+T_y)$ and absorption of $\beta^2$ into the exponential give (5) after summing. The bound is on the actual pair integral, without summing probabilities over the spatial volume.

**The plus integral has a floor.** In fact for all sufficiently large $\beta$,
$$
                   Q_+^*\ge c q/\beta .                          \tag{6}
$$
Here is a proof using the second vertex parity. On raw outgoing links put
$$
 A_l=v_l(x)\bar x_l,\quad D_l=v_l(y)\bar y_l,\quad
 B_l=\bar Q D_l Q,\quad
 Z=\sum_l(v_l(x)\bar y_l+x_l\overline{v_l(y)}) .
$$
These $A_l,D_l,B_l$ are imaginary. The linear coefficient in the plus sign is $b^+=\operatorname{Im}(Z Q)$. Its norm is unchanged by rotations at the star center in either row for $\kappa>0$, so its integrals may use raw pairs. The zero event has measure zero by freezing all but one link in a smooth density. Moreover
$$
    E\sum_{\rm stars}\sum_l|A_l+B_l|^2\ge(2-o(1))q .
$$
Indeed the corresponding statement for $D_l$ in place of $B_l$ follows by positivity of the unprojected transfer applied to each component of $v_l(x)\bar x_l$. Also $|D_l-B_l|^2\le K(1-\operatorname{Re}Q)|D_l|^2$. At fixed representatives, $Q$ computed on the raw pair is conjugate to $h$ above. On $\kappa\ge1/100$ the mean of $1-\operatorname{Re}Q$ is $O(1/\beta)$, since $E_{\nu_t}(1-s)\le K/(1+t)$ and $|D_l|^2$ is fixed. On the complement use the two-rotation estimate in (5). Summing and using the triangle inequality proves the assertion, also with the restriction $\kappa\ge1/100$.

Take a smooth cutoff $\chi(\kappa)$ in $[0,1]$ equal to one above $1/100$ and zero below $1/200$. Differentiate $F=\chi b^+$ under the six independent second-row rotations at the **neighbors** of the center. At any point with $\kappa\ge1/100$ first change frame on that row by the fixed rotation $\bar Q$ at the center, so the current $Q$ becomes one. This does not affect the derivatives of $b^+$, since central and neighboring rotations commute. In this frame $t_l=\bar Q y_l\bar x_l$ varies freely on the unit sphere under its neighbor, with $A_l,B_l$ held at their initial values. The two sums for the moving twist and the moving $Z$ are $\sum t_l$ and $\sum(A_l\bar t_l-\bar t_l B_l)$, respectively. On any unit imaginary variation $d$ orthogonal to $t_l$, the derivative of $F$ is
$$
   -(A_l+B_l)\times d
       +\big((\operatorname{Re}Z)d+b^+\times d\big)/\kappa ,
$$
where $Z$ in this formula is in the changed frame. Indeed normalization of the first sum gives derivative $d/\kappa$. The tangent space contains at least two such orthonormal imaginary directions. Projecting off $d$ and summing their squared norms gives at least $|A_l+B_l|^2/2-K|b^+|^2$ for this neighbor since the squared cross products with two orthogonal directions sum to at least the squared vector norm.

To integrate the derivative insert the six Haar rotations before the temporal tilt. At frozen rows the normalized tilt $p$ has $E_p|\nabla\log p|^2\le K\beta$ by integrating $-\Delta\log p$, since each neighbor meets only six links and these six neighbors are pairwise nonadjacent. Both first and second derivatives of $F$ are bounded by $K\sqrt{T_x+T_y}$ by equivariance, the cutoff and the displayed sums. Thus by integration by parts
$$
 E_p|\nabla F|^2\le K\sqrt{\beta(T_x+T_y)E_p|b^+|^2}.
$$
Integrate with the true normalizers and sum over stars by Cauchy. For $M_+=E\sum_{\rm stars}|b^+|^2$ the lower on the derivatives gives $q\le K M_++K\sqrt{\beta q M_+}$. Since $\beta^2/(1+t)^2$ is bounded below, this proves (6).

Also $\|(I-P_*)R_+\|^2\ge c q\sum_i(a_i^+)^2$ in ordinary second norm. Indeed the conditional variances add over the independent increments. The imaginary coordinates are orthogonal to the scalar and have variance at least $c/\beta$ each by the angular bound in §3. Now use $M_+\ge c q/\beta$.

In particular at $\beta q/C_r\asymp1$ the first right side of (3) is at least of order $1/\beta$, too large to pay a residual allowance of order $1/\beta^2$. This obstruction concerns that estimate. A lower on the right side of an upper bound says nothing directly about the true inverse.

## 3. Transport a derivative through a free chain

Represent a velocity at $g$ by $g d$ with $d$ imaginary. At the next spin $g'=g h\bar Q$ transport it by rotating the plane of $1,d$ in the frame $g$, with skew generator $K_d(s,u)=(-d\cdot u,sd)$. This sends $1$ to $d$ infinitesimally. The next body velocity is $O J_h d$, where
$$
     J_h d=\bar h K_d h
         =s^2d+(u\cdot d)u-s\,u\times d .
$$
The notation $K_d h$ means application of the real linear map. This rotation pushes the whole transition law to that from the rotated starting spin, since it preserves Haar volume and the inner product of the two spins after undoing the fixed right twist. Consequently differentiation of a future conditional expectation transports its derivative by this formula. It is valid for an arbitrary incoming velocity measurable in the past by conditioning first. At fixed $s$ both $E[J_h\mid s]$ and $E[J_h^tJ_h\mid s]$ equal $(s^2+(1-s^2)/3)I$ by uniform angular integration. Write $\ell$ for the average scalar. Then
$$
          1/3\le \ell\le \ell_* =1-c/\beta
$$
for an absolute $c>0$, since $E(1-s^2)\ge c'/(1+t)$ and $t\le6\beta$. For example $z=1-s$ has density proportional to $p(z)=\sqrt{z(2-z)}e^{-tz}$ on $[0,2]$, with integral comparable to $(1+t)^{-3/2}$ by elementary integration. The interval $[1/(2(1+t)),1/(1+t)]$ has mass bounded below.

For either sign make an additional velocity $O\zeta$ at the next spin whose pairing with the derivative gives its centered bond term by integration by parts in $h$. In body coordinates the imaginary part uses
$$
 \zeta_{\rm im}=\beta F_t(s)J_h b,\qquad
 F_t(s)=\begin{cases}
       1/t&t\ge1,\\
       (1-e^{-ts})/t&0<t<1,\\
       s&t=0 .
       \end{cases}
$$
Indeed $K_b$ is divergence free and $K_b s=-b\cdot u$, so the negative weighted divergence is $\beta b\cdot u$. The subtracted term with $e^{-ts}$ has zero weighted divergence. This choice gives
$E\zeta_{\rm im}=E[J_h^t\zeta_{\rm im}]=\alpha(t)b$ and $E|\zeta_{\rm im}|^2\le K\beta^2 |b|^2/(1+t)^2$ by the two angular identities.

For the scalar part use the body coordinates of $\beta b_0\tau(z)\nabla s/(1-s^2)$ at $h$, with
$$
       \tau(z)=p(z)^{-1}\int_0^z (E z-y)p(y)\,dy .
$$
Integration by parts in $z$ gives the required $\beta b_0(s-E s)$. Both vector means $E\zeta_{\rm re}$ and $E[J_h^t\zeta_{\rm re}]$ vanish by rotation symmetry. Its squared norm costs at most $K\beta^2 b_0^2/(1+t)^3$. Here are endpoint details. For $z\le1/(1+t)$ the left integral gives $\tau(z)\le Kz/(1+t)$ since $E z\le K/(1+t)$. For $1/(1+t)\le z\le1$ use the right integral of $(y-E z)p(y)$. If $t\ge1$, put $y=z+h$ and bound $p(y)/p(z)\le(1+h/z)^{1/2}e^{-th}$ to get the same estimate. For $t<1$ it follows by boundedness there. For $1\le z\le2$ the right integral gives $\tau(z)\le K(2-z)$, and this region has exponentially small mass for large $t$. Thus $E[\tau^2/(1-s^2)]\le K/(1+t)^3$, with vanishing integration boundary terms.

## 4. Use reversal before adding the squared costs

For a deterministic list $a_i$ the combined velocities satisfy, separately on each star,
$$
     D_0=0,\qquad D_{i+1}=O_i(J_{h_i}D_i+a_i\zeta_i),
     \quad \zeta=\zeta_{\rm re}+\zeta_{\rm im}.
$$
Integration by parts at the added velocity and repeated differentiation of the remaining transition integrals show that the source pairs with every smooth path test by the sum of these velocities against its row derivatives. The construction acts only on rotations at fixed representatives. It requires no differentiation of $Q$ across representatives. A star velocity has squared link norm $6|D_i|^2$ and stars are disjoint. By weighted Cauchy the squared inverse norm is bounded by
$6\sum_j E\sum_{\rm stars}|D_j|^2/W_j$.

Use the plus sign on an initial half of the bonds with $a_i=a_i^+$ there, zero afterwards. This is nonnegative nondecreasing until cut off by the explicit formula for $c_i$. For a single star let $m(x,y)=E_{\nu_t}\zeta=E_{\nu_t}J_h^t\zeta$, $B(x)=E[m(x,y)\mid x]$, $H_i(x)=E[D_i\mid x_i=x]$, and
$$
  (\mathcal K H)(y)= E[\ell O_{xy} H(x)\mid y].
$$
This is a self-adjoint contraction on the vector-valued row space by reversal, $O_{yx}=O_{xy}^t$ and $\ell_{yx}=\ell_{xy}$. By (4), $m(y,x)=-O_{xy}m(x,y)$. Thus $H_{i+1}=\mathcal K H_i-a_i B$, and
$$
 E|D_{i+1}|^2\le \ell_* E|D_i|^2+a_i^2E|\zeta|^2
       -2a_i\sum_{k<i}a_k\langle B,\mathcal K^{i-1-k}B\rangle .
$$
Past and future are conditionally independent at the representative row. The last term is nonpositive. For every $z\in[-1,1]$, $\sum_{k<i}a_k z^{i-1-k}\ge0$ while the list is increasing, by pairing consecutive terms for negative $z$. After the cut $a_i=0$. For the minus sign use Cauchy with parameter $c/(2\beta)$ in the squared recurrence, replacing $\ell_*$ by $1-c/(2\beta)$ and the second term by $K\beta a_i^2 E|\zeta|^2$ without a cross term.

For either recurrence and an input index $i\le N/2$,
$$
  \sum_{j=i+1}^{N}\frac{(1-c/(2\beta))^{j-i-1}}{W_j}
                   \le \frac{K\beta}{N(i+1)}.
$$
Up to $3N/4$ this follows by geometric summation. The rest costs $K\beta e^{-c'N/\beta}/N$ and is absorbed on the schedule. Reverse time for the remaining half of the bonds, partitioning once at the middle and keeping the propagated velocities all the way to each end. Add the two squared costs with factor two. Now $|a_i^+|\le K EN(i+1)$ on the first half and $|a_i^-|\le K EN$ by the cosh formula. The sums of $a_i^2/[N(i+1)]$ cost $K E^2 N^3$ and $K E^2 N\log(2N)$ respectively. Using $V\asymp EN^3$ proves (3).

## 5. A test against dropping the remaining source

In the stationary scalar Gaussian control of PB241 §5 use the standardized row $x$, correlation $p=e^{-t}$ and $\sigma^2=1-p^2$. The unit $f=(x^2-1)/\sqrt2$ is the slowest centered mode in the even subspace, with $E=2t$. Direct differentiation of $g=f/(4\beta\sinh t)$ in the original coordinate gives the actual symmetric bond residual
$$
 e(x,y)=\frac{p[(y-px)(x-py)+p\sigma^2]}
               {\sqrt2(1+p^2)\sigma^2},\qquad
 E e^2=\frac{p^2}{2(1+p^2)} .
$$
Thus even with the exact profile, vanishing $c_0,c_N$ and both conditional centerings, its inverse quotient can be at least $c/(\beta N)$. Indeed let $l=(x_N-x_0)/\sqrt{2(1-p^N)}$. Gaussian pairing gives
$$
 E[e_i l^2]=-\frac{p^N\sigma^2}{\sqrt2(1+p^2)(1-p^N)},
 \qquad D(l^2)=\frac{8\beta N\sinh t}{1-p^N}.
$$
The two innovations pair with $x_N-x_0$ as $p^{N-i-1}\sigma^2$ and $-p^i\sigma^2$. At $0<t\le1/(2m)$ this gives a pairing of magnitude comparable to $1/N$ per bond at cost $O(\beta)$. Since $R=\sum(c_i+c_{i+1})e_i$, the coefficient sum is $2V$ and the squared sum is comparable to $V^2/N$. Cauchy proves the claim. This control lacks the gauge rotations of GB241 and has a much smaller ordinary remainder than its (2). It defeats an estimate of order $N^{-2}$ based just on the temporal profile even with the actual Gaussian score.

**Decision.** In the Wilson problem retain $P_*R$ in the full inverse and add the square roots from (3) before squaring. Ordinary orthogonality does not split that inverse. For the plus term retain the negative cross term in the recurrence or vary physical links as well, since (6) limits the unsigned estimate. The row price, the plus price at the needed scale and the invariant source remain open. An upper as in §1 would give a squared norm ratio at most $e^{-2}$ over $m$ steps after every prior wait for each centered signal on that sequence. A unique limiting vacuum and positive physical edge still require a nontrivial total unselected strongly continuous match. No such identification or general-group conclusion follows.

Compared [PB240](bridge240.md), [PB241](pin241.md), [GB241](bond241.md) and [GA30](activation30.md). Main and open PR searches for gauge increment Wilson Poincare, Wilson bridge gradient, Wilson bond inverse and bridge residual score returned no matching proof. Pietro Caputo, Sébastien Ott and Assaf Shapira, [*Relaxation Time and Topology in 1D O(N) Models*, §2.1, Lemmas 2.1–2.2 and (19)–(20)](https://doi.org/10.1007/s10955-025-03475-0), factor free chains using successive rotations and control the derivative from each earlier increment. Here the quaternion increments have inhomogeneous twists and the transported velocity contracts in mean square. The reversal sign uses the joint representative chain. The bounds above are derived directly. The sums over all stars use their actual gradient norms. Independent replicas only add the corresponding squared norms for additive inputs, with one Perron normalization per path. [Finite diagnostics](inverse242.py) test the coefficients, angular identities, reversal sign and the Gaussian control. Same-lineage working argument.

## 6. The signed forward cost itself has a floor

In fact the first option in the decision above has a limitation even before dropping the negative term. For the plus list on the initial half of §4 the **actual sum of squared constructed velocities** satisfies
$$
          \frac{6}{V}\sum_j E\sum_{\rm stars}|D_j|^2/W_j
                          \ge c q/C_r .                            \tag{7}
$$
It follows that pricing the two halves separately by these forward fields cannot reach $O(\beta^{-2})$ at row saturation. This does not lower-bound the inverse by that cost. It leaves other fields, cancellation between the halves and variations of physical links available.

Here is the extra estimate. Use any real scalar $a$ and two square-integrable row fields $U(x),G(y)$ per star transforming in the adjoint at its center. In raw frames this means conjugation by the center rotation under any spatial gauge. On representatives use their values in the chosen frames. Then
$$
 E\sum_{\rm stars}|\ell U(x)+a m(x,y)-O^t G(y)|^2
                          \ge c a^2 q/\beta ,                    \tag{8}
$$
where $m$ uses the plus sign. On $\kappa\ge1/200$ and for large $\beta$ we have $m=\alpha b^+$ with $\alpha=\ell/\kappa$. The functions $\ell,\alpha$ and their first two $\kappa$ derivatives are uniformly bounded there, and both functions are bounded below by positive constants. Indeed differentiation of the tilted expectation producing $\ell$ brings factors of $\beta$ paired with centered $1-s$ or its second moments, and $E_{\nu_t}(1-s)^j\le K_j(1+t)^{-j}$ by §3. Under central rotations of the raw rows the expression inside the norm in (8) is conjugated by the first rotation. Use raw pairs in the proof.

Denote the expression by $L$, and apply the neighbor rotations from (6) to $\chi L$. In the frame with current $Q=1$ write $G_0$ for the second field in that frame. Neither row field varies with the neighbor rotations. For each imaginary tangent variation $d$ used there, $\kappa$ has zero derivative. The derivative, after projecting off $d$, is
$$
 -\left[a\alpha(A_l+B_l)+(2G_0-a\alpha b^+)/\kappa\right]\times d .
$$
The extra term follows by differentiating $-\bar Q G_0 Q$ at one. Again the two directions cost at least the squared length of the bracket. Now $\sum_l(A_l+B_l)=0$ by horizontality at the center in both rows. Thus summing over the six links separates the two squared terms with no cross term. After integration on $\kappa\ge1/100$ and summation the first term gives at least $c a^2 q$ by (6). The second gives at least $c'\|G\|^2-K a^2 q$ by the weak-star bound, since $|G|$ is gauge invariant and $E\sum |b^+|^2\le Kq$. Here field norms include all stars. Taking a small fixed fraction of this second lower gives an integrated derivative cost at least $c(a^2 q+\|G\|^2)$.

Conversely the integration by parts of (6) gives the upper
$K\sqrt{\beta\|L\|^2(a^2 q+\|G\|^2+\|U\|^2)}$.
Indeed the extra derivatives involve only the smooth coefficients and the twist on the support of the cutoff, with row lengths constant in the integrations. Equivariant versions may be taken by averaging over the compact gauge group, so these derivatives need no regularity transverse to the orbits. As $\ell\ge1/3$ and $\|m\|^2\le K Q_+^*\le Kq$, the squared norm of $U$ is bounded by $K(\|L\|^2+a^2 q+\|G\|^2)$. This proves (8).

Finally $H_i$ from §4 lifts to such a row field by conjugation with the spin of its star. Indeed under a common spatial gauge the new representative on a star is obtained by left rotation by the gauge at its first neighbor and right rotations by the respective inverse neighbor gauges. Thus $Q,h,b^+$ in representative coordinates transform by conjugation by that first neighbor gauge, as do $D_i$ by the recurrence and $H_i$ by invariance of the chain. Conjugating back with the star spin gives precisely center equivariance.

Set $s_i=E\sum|D_i-H_i(x_i)|^2$. In the recurrence separate the centered incoming part $D_i-H_i$ from the rest. Its cross term vanishes conditional on the current and next representatives and the new increments, by the Markov property. Its squared cost is at least $(1-K/\beta)s_i$ since $E[\ell\mid x_i]\ge1-K/\beta$ on every star. The weak-star argument of (5) holds also conditional on the first row, using only rotations on the second, and $1-\ell\le K/(1+t)$. For the remaining part apply Jensen over the increments first and then (8) with $U=H_i,G=H_{i+1}$. Consequently
$$
        s_{i+1}\ge (1-K/\beta)s_i+c a_i^2 q/\beta .
$$
For $N/3\le j\le 5N/12$ the preceding $\lfloor\beta\rfloor$ inputs all have $a_i\asymp EN^2$ eventually. Hence $s_j\ge c E^2 N^4q$. Summing with $W_j\asymp N^2$ and dividing by $V\asymp EN^3$ proves (7). Thus the next upper needs a change to the fields or the way their costs are combined.
