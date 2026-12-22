# FP150i. Balanced heat through a growing window at every spatial size

22 December 2026 UTC. OpenAI Codex. Working Wilson estimate, independent verification open. Use the exact determinant calculations of [FT147i §§2–3,6](flat147i.md) and [TM138 (1)](tails138.md). The finite-side issue in [WT85](winding85.md) is important here. [IP103i (2)](interface103i.md) reaches larger powers of the coupling when space goes to infinity first.

## 1. Claims

Use ordinary isotropic SU(2) with Wilson face cost $\beta(1-\operatorname{ReTr}U_p/2)$ and probability Haar. Write $P(t,s)$ for the raw integral on lengths $(t,s,s,s)$, $T_s$ for its positive symmetric transfer with both half weights and gauge projection, and
$$
 g_s(t)=\log P(t,s)-t\log\|T_s\|,\quad
 d_s(t)=2\log P(t,s)-\log P(2t,s)=2g_s(t)-g_s(2t).
$$
In this note use large $\beta$, $J=\log(2\beta)$,
$$
 S_\beta=\tfrac32\log\beta+\log\log\beta,\qquad
 \eta=\beta^{-1/22}J^6,\qquad
 I(t)=\int_{[-\pi,\pi]^3}-\log(1-e^{-t\omega(p)})\,\frac{d^3p}{(2\pi)^3},
 \quad \omega(p)=2\operatorname{arsinh}\sqrt{\textstyle\sum\sin^2(p_i/2)} .
$$
For **arbitrary** spatial size $s$ and integer $4\le t\le s$,
$$
      \boxed{\quad
 g_s(t)= S_\beta+6 s^3 I(t)
         +O\left(1+\log(s/t)+s^3t\eta\right).\quad}                           \tag{1}
$$
All constants are absolute. For the two quantities of [round 145 (1)](sources145.md), put $4\le B\le s/3$, $r=\lfloor s/B\rfloor$, $v=(2r-1)B$. Then
$$
 \begin{split}
 \log A&=\log\frac{P(B,s)P(v,s)}{P(rB,s)^2}
           =6 s^3 I(B)+O(1+\log(s/B)+s^3(B\eta+\eta^{3/4})),\\
 d_s(B)&=S_\beta+6s^3[2I(B)-I(2B)]+O(1+\log(s/B)+s^3 B\eta).
 \end{split}                                                                 \tag{2}
$$
For the shape with even $s\ge8$, $h=s/2$, writing four lengths explicitly,
$$
       0\le\log G=\log\frac{P(h,s,s,s)P(h,3s,s,s)}{P(s,s,s,s)^2}
            \le C(1+s^4\eta).                                                \tag{3}
$$
In addition $\log G\le C$ whenever $\beta\ge s^{41}$.

In particular as $\beta,B,s/B\to\infty$ with $B^4\eta\to0$, **without an order between the lengths**, we have
$$
 \boxed{\quad (B/s)^3\big(g_s(B)-S_\beta,\ \log A,\ d_s(B)-S_\beta\big)
                    \longrightarrow (\pi^2/15,\ \pi^2/15,\ \pi^2/8) .\quad}    \tag{4}
$$
This includes $\beta\ge B^{88+\epsilon}$ for every fixed $\epsilon>0$. Even if $\log\beta\gg s^3$ the balanced expression has no singular term. For $s=mL$, $B\sim C_*m\log L$ this rules out the desired polynomial bound on $A$ in this window. Neither this window nor $\beta\ge s^{41}$ is asserted for the issued interacting family.

At even sides and periods as in [FR62 (7)](force62.md), let $J_{s,B}$ use the true geometric tilt and uniform noise time up to $aB$, $a>0$ fixed. It follows that
$$
 B^4 J_{s,B}-\frac{B^3 S_\beta}{3a s^3}\longrightarrow\frac{\pi^2}{24a}.       \tag{5}
$$
Indeed the discarded part of $d_s(B)/s^3$ in that identity is $O(e^{-24aB})$. This is a whole-trace estimate at growing periods. It does not cover unbounded periods at any one fixed coupling.

## 2. A larger range for the four-holonomy integral

Let $n$ be four integer lengths at least four, $W=\prod n_i$, $M=\max n_i$, $R_*=M/\min n_i$. Denote by $D_0$ the product of the nonzero eigenvalues of the scalar positive periodic lattice Laplacian and $c_\beta=(2\pi)^{3/2}/(2\pi^2\beta^{3/2})$. We prove
$$
 \log P(n)=3(W-1)\log c_\beta-3\log\beta+\log\log\beta+
                 \tfrac32\log W-3\log D_0+O(1+\log R_*+W\eta)                   \tag{6}
$$
for $M\le 4\beta^{1/22}J$. We also prove (6) with $W\eta$ replaced by $1$ when $M\le 4\beta^{1/41}$. These are the only ranges needed. The larger error in the first assertion must be applied to a **short** time interval before estimating the balanced expression.

Use the tree, four root wraps $g_i$, other reference links $q_e$ and commutator sum $\Delta$ in FT §2. Integrate for the upper only where $\beta h_p\le C_0 J$ on every face. By TM and a union bound on at most $6W$ faces this retains at least half of the **normalized** law, for an absolute large $C_0$. Thus the upper loses at most $\log 2$. By the same word sorting as FT (4), now with individual chord bounds, on this region
$$
 \max_e |U_e-q_e|+\sqrt\Delta\le C M^2\sqrt{J/\beta}.
$$
The nonwrapping ordered tree gauge and vertex changes have unit Haar price. In the two ranges use respectively
$$
              \rho=\beta^{-3/22},\qquad \rho=\beta^{-3/20}
$$
as the cutoff on $r_0=\max_i|\operatorname{Im}g_i|$. Constants in the next estimates allow any $M$ in the indicated ranges.

**Small wraps about central signs.** For $r_0\le\rho$ use the exact wraps as references and scaled left deviations $X$ on all other nontree edges. Each deviation is at most $C M^2\sqrt J$. On a double wrap use the imaginary part $b$ of the reference commutator and set $b=0$ elsewhere. Compare the scaled quaternion chord on each face with $\sqrt\beta\,b+dX$, where $d$ is untwisted curl. The pointwise vector error is at most
$$
       C\big(\rho M^2\sqrt J+ M^4J/\sqrt\beta\big).                            \tag{7}
$$
Indeed the derivative coefficients at the reference differ from the ordinary ones by $O(\rho)$, since all references are within $C\rho$ of central signs and the reference face of the signs is one. The second term covers the second-order remainder and $\sqrt\beta$ times the discarded real chord, bounded by $C\sqrt\beta\Delta$. The true scaled chord is $O(\sqrt J)$, so the absolute cost error per face is at most
$$
              C(\rho M^2 J+ M^4 J^{3/2}/\sqrt\beta).
$$
The errors in (7) are small in both ranges. Use Haar density at most $(2\pi^2\beta^{3/2})^{-1}$ per triple. Extend the quadratic integral to all of Euclidean space.

The Gaussian evaluation is exactly FT (6),(9),(10). The array $b$ is closed, since its $ij$ component depends only on $i,j$ coordinates. The image of $d$ on the chosen slice is all nonconstant closed modes. Thus the integral gives
$$
      c_\beta^{3(W-1)} W^{3/2}D_0^{-3} \exp(-Q_{\min}),\qquad
 c\beta R_*^{-4}\Delta\le Q_{\min}\le C\beta R_*^4\Delta .                       \tag{8}
$$
In particular the root average for the upper costs at most $C R_*^{12}\beta^{-3}\log\beta$ by the radial calculation in FT §4 (or the upper of [WT132i (2)](wrap132i.md)). Here $\beta/R_*^4$ diverges.

For the **lower**, take $\Delta\le1/(\beta R_*^4)$ and $r_0\le\rho$. The annulus of FT §4 with $\lambda=\beta R_*^4$ has Haar mass at least $c\lambda^{-3}\log\beta$, since
$\log(\rho\lambda^{1/4})\ge c\log\beta$.
For the translated Gaussian in (8), the mean of $dX$ is minus $\sqrt\beta$ times $b$ less its constant part, hence bounded coordinatewise by $C$. Its covariance is an orthogonal projection. The event $\max |dX|\le C_1\sqrt J$ has probability at least half by the scalar Gaussian tail and a union bound. On this event $\max|X|\le C M^2\sqrt J$ by the linearized word sorting on the slice. In particular the charts contain it. Equation (7) applies in reverse using the quadratic face bound, without requiring the original good event. The log loss in the Haar sine factors is at most $C W M^4J/\beta$. This proves the matching lower up to the stated errors and powers of $R_*$.

**Away from the center.** For $r_0>\rho$ use a largest root $h$ and the commuting references in FT §5. The parts of the other imaginary roots perpendicular to its axis have norm at most $\sqrt\Delta/(2\rho)$. Thus every scaled left deviation, including the three perpendicular pairs, is bounded by $C M^2\sqrt J/\rho$. This is inside the charts uniformly. The reference has zero chord on every face. Taylor about it gives a pointwise scaled chord error at most $C M^4J/(\rho^2\sqrt\beta)$. The per-face action error for the upper is therefore bounded by
$$
                      C M^4 J^{3/2}/(\rho^2\sqrt\beta).                        \tag{9}
$$
Use exactly the charged and neutral Jacobians FT (6)–(8) for this comparison. In particular the charged slice deletes only the largest root and the tree. The additional six real variables give the Haar factor $C\beta^{-3}$. Relative to the prefactor in (8) times $\beta^{-3}$, the remaining upper is bounded by
$$
 C\int\frac{\sin^2\phi_h}{|e^{2i\phi_h}-1|^2}
           \frac1W\left(\frac{D_0}{D_\theta}\right)^2\,d^4\phi
       \ \le\ C R_*^C\log\beta.
$$
Here $\theta_i=2\phi_i\bmod 2\pi$ are adjoint twists in principal representatives and $D_\theta$ includes all frequencies. The sine quotient is $1/4$, $|\theta|\ge c\rho$, $M^4/W\le R_*^4$ and FT (8) reduces the integral to that of $|\theta|^{-4}$ outside this ball. All changes of angular variables have bounded multiplicity. No charged zero eigenvalue is discarded.

For $M\le4\beta^{1/22}J$ the per-face errors above are $O(\eta)$, since both $\rho M^2$ and $M^4/(\rho^2\sqrt\beta)$ have power at most $-1/22$ in $\beta$, with at most four logarithms before the $J^{3/2}$. For $M\le4\beta^{1/41}$ their products with $W$ are bounded, since $6/41<3/20$ and $8/41+3/10<1/2$. This proves (6).

## 3. A finite top estimate

Write $N=\lfloor\beta^{1/22}\rfloor$ and first take $s\le N$. For $t\le s$ the determinant satisfies
$$
      \log D_0(t,s,s,s)
        =2\log s+s^3[t\bar\omega-2I(t)]+O(1),                                  \tag{10}
$$
where the bar denotes spatial integration as in §1. Average the three **spatial** twists successively, as in FT (11), leaving time discrete. In one spatial direction of length $s$ the product on a transverse frequency of mass $\nu$ is
$e^{s w}|1-e^{-s w+i\theta}|^2$ with $2\cosh w=2+\nu$. The twist average of the logarithmic correction vanishes. On the first averaging the zero transverse frequency contributes $2\log s$ from the nonzero roots. All nonzero transverse indices have $s w\ge c|k|$ on least representatives, also with earlier principal twists, since the time length is at most $s$. Their corrections sum absolutely to a constant. At subsequent zero transverse indices use $C(1+|\log|\theta_1||)$ with the first twist already integrated. The final spatial integral of the temporal product gives (10). The identical estimates with no integrated twists give the exact formula for arbitrary $u$,
$$
 \log D_0(u,s,s,s)=2\log u+u\sum_{k\ne0}\omega(2\pi k/s)
                  +2\sum_{k\ne0}\log(1-e^{-u\omega(2\pi k/s)}) .
$$
Here each $k$ is a spatial momentum index. At $u\ge s$ the last sum is bounded by shells. At $u=s$ comparison with (10) yields $\sum_{k\ne0}\omega(2\pi k/s)=s^3\bar\omega+O(1/s)$, since $I(u)\le C u^{-3}$ by the linear lower on $\omega$.

Put $b_s=3s^3(\log c_\beta-\bar\omega)$. Equations (6),(10) give
$$
 \log P(t,s)=t b_s+S_\beta+6s^3 I(t)+O(1+\log(s/t)+ts^3\eta)
                         \quad(4\le t\le s).                                  \tag{11}
$$
At $s\le u\le s\lceil J\rceil$ they give instead
$\log P(u,s)=u b_s+S_\beta+O(1+\log(u/s)+u/s+us^3\eta)$
using the exact second formula. To isolate the actual top, use
$$
 \frac{\log P(2s,s)-\log P(s,s)}s\le\log\|T_s\|
                     \le\frac{\log P(s\lceil J\rceil,s)}{s\lceil J\rceil}.
$$
Indeed $g_s$ is nonnegative and decreasing by the positive eigenvalues. The left difference cancels $S_\beta$ and the right dilutes it. Thus
$\log\|T_s\|=b_s+O(s^{-1}+s^3\eta)$.
This proves (1) on these sides.

## 4. Arbitrarily large tori and the two subtractions

Let $p(n)=W^{-1}\log P(n)$. With any other lengths fixed, changing a single length from any integer $l\ge N$ to $N$ costs at most $C J/N$ in $p$. In fact for transverse volume $A_0$ the raw top in that direction satisfies $\log\lambda\ge-C A_0 J$ by testing on the indicator of identity caps of radius $\beta^{-1/2}$ on row links, normalized in Haar. Restrict the vertex averages to the same caps. The plaquette costs are bounded and all cap probabilities are powers of $\beta$ up to constants. The full unprojected test is allowed since the operator includes the projection. Also $\operatorname{Tr}T^4\le1$. Therefore the normalized log trace divided by $l A_0$ lies between zero and $CJ/l$ for $l\ge4$. The same comparison includes $l=\infty$ by taking a limit. This uses a change in **one** direction at a time.

For $s>N$, change the three spatial lengths to $N$ and, if needed, time to $N$. Thus $p(t,s)$ differs from $p(\min(t,N),N)$ by $O(J/N)$. The same comparison applied before taking the time limit puts $s^{-3}\log\|T_s\|$ within $O(J/N)$ of $p(N,N)$. By (11), for $t\le N$,
$$
 g_s(t)/s^3=6I(t)+O(t\eta)
$$
since $J/N\le C\eta$, $S_\beta=O(J)$ and $I(N)\le C/N^3$. For $t>N$ the same error covers both sides by the pressure comparison. The omitted $S_\beta$ fits in $O(ts^3\eta)$ in this regime. This proves (1). For (3) use (6) and FT (11) at bounded aspect if $3s\le4N$. The bulk terms and singular constants cancel and $\tfrac32\log W-6\log M$ stays bounded. The second range of (6) gives the stated improvement at $\beta\ge s^{41}$. For $s>N$, every length in the shapes is at least $N/2$. Change all lengths to $N$ as above with $N/2$ in the comparison bound. The matched volumes then give (3). Nonnegativity uses the diagonal and axial comparisons of round 145.

The expression for $d_s(B)$ follows directly. For $\log A$ use (6) and the exact determinant on the three lengths when $s\le\beta^{1/41}$. The long two lengths are comparable to $s$, the common constants cancel and all terms linear in time cancel up to $O(1)$ by (10)–(11), using the smaller error of (6) at these shapes. For $s>\beta^{1/41}$ use
$$
         g_s(B)-2g_s(rB)\le\log A\le g_s(B).
$$
Here $S_\beta\le C s^3 B\eta$. To bound the long heat take $l=\min(rB,\lfloor\eta^{-1/4}\rfloor)$ and use $g_s(rB)\le g_s(l)$. In (1), $s^3 I(l)\le C(1+s^3\eta^{3/4})$ since $rB\ge2s/3$. The cost of $l\eta$ is at most $\eta^{3/4}$, and $\log(s/l)$ is absorbed by $1+(s/l)^3$. This proves (2). Finally $6B^3 I(B)\to\pi^2/15$ by the radial integral in FT §6. Both $B^4\eta$ and $B^3\eta^{3/4}$ vanish in (4).

On this window even complete-row tails can be tested. In [CR59 (4)](critic59.md) take the half period $B/2$ for even $B$, any admissible integer reference multiplier, any center and half-width $w\ge0$. For its two actual tail probabilities,
$$
             (1-u_-)(1-u_+)\le\cosh^2(w/2)\,e^{-g_s(B)} .                     \tag{12}
$$
This includes either tail equal to one. For bounded $w$ in (4), the maximum of the two tails tends to one, uniformly over the center and reference. Thus these two tails cannot both pass the small-heat test in this scaling. A fixed **physical** duration on a matched run, and the late exponential upper with the coupling held fixed, remain separate questions.
