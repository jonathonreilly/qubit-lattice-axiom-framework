# SE257. A twist selects between full contraction and seven slow electric sectors

29 December 2026 UTC. Same-family working proof on [CP142 §§2–3](period142.md), [PU142 (3)](purity142.md), [CR142 §1](critic142.md), [DP256](drift256.md) and [TH44](theta44.md). [Finite checks](seed257.py) cover the constants, the incidence argument and spectral controls. No independent or formal verification.

## 1. Statement

Use isotropic four-dimensional pure SU(2) Wilson theory, probability Haar, face action $\beta(1-\operatorname{Tr}U_p/2)$, $0<\beta<\infty$ fixed throughout each comparison. Use the full ordinary transfer with both spatial half actions, integrated time links and gauge projection. Normalize every transfer on the same spatial box by the **ordinary** Perron value $\lambda$. Take integers $k\ge49$, $t\ge4$, $M=kt$ sufficiently large for DP256 and $n=2M$. Let $C_l$ be the raw partition on $l\times n^3$ averaged over the eight electric twists with a fixed long axis as time. At $n^4$ put $q_*=W_{\{01\}}/W_\varnothing$ for an elementary twist. Write $Z_b(q;l)$ for the magnetic $b$, electric $q$ sector trace in ordinary Perron units in the short reading. Define

$$
 O=\sum_q Z_0(q;M),\qquad A=\sum_b Z_b(0;M),\qquad
 d=1/256,\quad z=d^{1/k},\quad B=.03126 .
$$

Then the one long-orientation test
$$
              S=C_{2t}/C_t^2\ge (1+z^2)/(1+z)^2                    \tag{1}
$$
forces exactly one of
$$
 \begin{array}{ll}
 O-1\le B,\quad q_*>.998, &\text{or}\\
 A-1\le B,\quad q_*<.008 .&
 \end{array}                                                        \tag{2}
$$
In the first case ordinary purity at period $M$ is at least $(1+B)^{-2}>481/512$. The second case gives the seven slow ordinary electric sectors of TH44 on all sufficiently large even cubes. The short ratio in (1) is measurable by CP142 §6 for even $t$. Neither Wilson reading has been bounded on the interacting physical tuning.

## 2. How much of each list can survive

Suppress one spatial bit $i$, the chosen long axis. Number the remaining two-bit magnetic and electric labels by $0,1,2,3$ and the sectors by $4b+q$. At period $pt$ denote the sector sums as follows, using spatial symmetry.

| index | 0 | 1,2 | 4,8 | 3 | 12 | 5,10 | 6,9 | 7,11 | 13,14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|
| sum | $o_p$ | $X_p$ | $Y_p$ | $V_p$ | $Z_p$ | $U_p$ | $L_p$ | $J_p$ | $K_p$ | $H_p$ |

Each paired entry denotes either sector separately. The letter $Z_p$ here is for index 12 only. All sums are powers of the **same** corresponding lists $y$ at time $t$. By CP142 (3), $0\le y\le1$, and summing with multiplicities,
$$
 m_p=\sum y^p=4C_{pt}/\lambda^{pt},\qquad m_1\le4/S<8 .
$$
By PU142 (2)–(3), $h=o_k-1\le d$, since the upper $\chi$ there is at most $z$. The singleton comparison of CR142 and magnetic deletion of CR141 §1 give
$$
 O-1\le h+7X_k,\qquad A-1\le h+7Y_k .                               \tag{3}
$$
For the second inequality keep one nonzero magnetic component $j$. At fixed electric bits other than $j$, average the $j$-bit. In the crossed $j$-reading this projects to even parity, permitting deletion of the two other magnetic signs incident to $j$. Then average the other electric bits. This bounds every nonzero $Z_b(0;M)$ by a singleton.

Retain each $y>1/2$ in the sixteen sectors. A quadratic bound gives a useful count. With $f(y)=y(3/2-y)$,
$$
             \sum f(y)=3m_1/2-m_2<3m_1/2-m_1^2/8\le9/2.
$$
Here $m_2=S m_1^2/4$. Each retained entry contributes at least $1/2$, so at most eight **entries** are retained. The discarded sum at $pt$ is at most $e_p=8\cdot2^{1-p}$. Set $e=e_k<10^{-12}$. Suppose $X_k,Y_k>d$, since otherwise (3) suffices. Each of the four singleton sectors has at least one retained entry. At $p=5$, powering with exponent $5/k\le1$ gives
$$
              X_5+Y_5\ge2 d^{5/k}\ge2 d^{5/49}>1+1/8.
$$
The crossed deletion comparison CR142 (3) gives at all periods
$$
               \min(U_p,L_p)\ge X_p+Y_p-o_p .                        \tag{4}
$$
At least one of the four sectors for $U,L$ has no retained entry, since otherwise the four singletons and the Perron entry would bring the count to nine. If only the Perron entry were retained at index zero, all entries of the selected mixed sector and every index-zero excitation would satisfy $y^5\le f(y)/16$. Together their $f$-budget is below $9/2-5/2=2$ after the four singletons and Perron entry. This gives $o_5+\min(U_5,L_5)<1+1/8$, contradicting (4). Hence at least two are retained at index zero.

At $p=2k$, CP142 (5), using sets one, two and five, gives
$$
 o=X+Y+J+K+H=X+L+U+Z+K=V+Y+L+U+J .                                \tag{5}
$$
In particular $L+U+Z=Y+J+H$ and $V+L+U=X+K+H$. Both $X,Y$ here exceed $(d-e)^2/8$ by Cauchy on their retained entries at $M$. Each of the two left sides therefore needs a retained entry, since $3e_{2k}<(d-e)^2/8$. Either $L$ or $U$ takes two slots by symmetry, or both $V$ and $Z$ take one each. This exhausts the available eight. Thus each of $X,Y$ has exactly one retained entry per sector, index zero exactly two, $J,K,H$ none, and at least one of $U,L$ none.

Write $x,y$ for the two singleton retained values at $M$, $w$ for the extra retained neutral value at $M$. Then $w\le d$. By (4) at $M$ and (5) at $2M$,
$$
 x+y\le1+w+2e,\qquad x^2+y^2\ge1+w^2-5e .                           \tag{6}
$$
Assume $x\le y$ by interchanging the variables in (6). Thus $x\le .503$ and
$$
 1+w^2-5e\le x^2+(1+w+2e-x)^2
       \le 1+w^2-2(x-w)(1-x)+5e .
$$
This gives $x\le w+11e$. Restoring discarded mass gives $\min(X_k,Y_k)\le d+12e$. Thus by (3),
$$
                         \min(O,A)-1\le 8d+84e<B.                    \tag{7}
$$

## 3. Choosing the ordinary conclusion

If $O-1\le B$, the full excitation at $2M$ is at most $B^2$ by powering. The Perron state has sign one in the twisted trace, so $q_*\ge(1-B^2)/(1+B^2)>.998$. The ordinary $M$-purity is at least $O^{-2}$. If $A-1\le B$, read the same twist in a transverse direction at $n^4$. Its neutral magnetic contribution is at most $B^2$. The full magnetic trace is at most eight times the neutral one by positivity of all original integrals and electric Fourier inversion. Thus $q_*\le8B^2<.008$. This proves (2). The assumptions on $q_*$ can be separated from the power test in (1).

In the first case [DP256 (1)](drift256.md) gives a single loss rate $c/M$ on the full centered space of every larger cube. In the second case the all-positive partition $W^+=\sum_F W_F/8$ of TH44 has the same DP256 proof. In every orientation it is a positive sum with unit multiplicities over magnetic neutral lists, with all ratios at most one and the ordinary Perron one present, by CR141 §1. The pressure secants and powering therefore apply word for word, keeping the **same** partition on every rectangle. This gives the neutral rate $c/M$. At DP256's first small side $14j\le C M$ with excess below $10^{-5}$ at time $8j$, enlarge to $s=16j$ at that time. CR141 (5) with $x=t=8j$ costs $(4/3)^3$ on log heat, so TH44 (1) has left side at most $2(4/3)^3\,10^{-5}<1/4096$. Its conclusion gives
$$
 0\le-\log r_{\ell,q}\le s^{-1}\exp[-c'(\ell/s)^2]
$$
for each of the seven ordinary nonzero character tops on all even cubes $\ell\ge C's$. These charged vectors survive a further $b$ steps with ratio $r_{\ell,q}^b$ after every prior wait. In particular at fixed coupling the first and second cases cannot occur at two different successful sizes, since their large-cube conclusions conflict.

If $M/m\to T_*\in(0,\infty)$ with spacing $1/m$, case one yields full norm ratio at most $\exp(-c\lfloor mT\rfloor/M)$ on all nonzero centered survivors over physical $T>0$. Under convergence of stationary positive-time Grams and means on a total bounded match including constants, the same estimate in the limit gives a simple vacuum and edge at least $c/T_*$. In case two, at $\ell/M\to\infty$ the seven charged rates in physical units go to zero. They need not survive a local neutral match. No construction or interacting identification follows from either case.

**Changing the aspect along a coupling interval.** Let $\mathcal U$ be the union over admissible $k,t$ of the open sets of couplings where (1) is strict. The choice in (2) is locally constant on $\mathcal U$. Indeed each finite $S,q_*$ is continuous by strict positivity and compact integration. The separation in (2) fixes the choice locally at a successful test, and the incompatibility above makes it independent of the successful geometry. Thus the component adjoining zero uses the first case throughout, since all twists and $S$ tend to one at zero. Reaching the second case from there would require an intervening coupling at which no admissible geometry passes strictly. No monotonicity, connectedness of $\mathcal U$ or uniform control of the successful scale is assumed.

## 4. Discrimination

In abstract spectral data take the raw six-bit tables in common units to be $W_p(F)=1+8d^{p/k}1_{F=\varnothing}$. All twists are positive. In every orientation the origin has powers $1,d^{p/k}$, the seven nonzero electric sectors at zero magnetic background have one $d^{p/k}$ each, and every nonzero magnetic background has just a neutral one. Thus all the power and crossing identities used in §2 hold, (1) is an equality, and $\min(O,A)-1=8d$. This tests the leading coefficient. Interchanging the two coefficients gives $W_p(F)=d^{p/k}+8\,1_{F=\varnothing}$ with the same $S$ and seven extra static charges. The latter is a limiting control with a multiple ordinary top. Neither table is asserted to be an actual Wilson law.

The constant twist table $W_p(F)=1+v^{p/k}$ has four identical visible neutral blocks. At $v=e^{-ET_*}$ with $E>0$ it passes at sufficiently large fixed $T_*$. As $E\to0$ at fixed $T_*$ it fails (1), even when one stationary atom has arbitrarily small mass. Indeed on a two-point space with those probabilities use $P+v^{1/k}(1-P)$ at period $t$, where $P$ is projection onto constants. The even massless scalar of DP256 §4 with trivial twists fails since $21e^{-2\pi}>d$. On the actual ordinary Wilson law in [DW136 (1)](critic136.md), the seven charged trials force failure of case one. Therefore any passing (1) there would imply case two, on the stated DW136 inputs. This is a cutoff obstruction and gives no exclusion at logarithmic running.

**Decision.** Test the long-neutral purity at this aspect and a single elementary twist on the same Wilson tuning. A twist in $[.008,.998]$ refutes (1). A lower bound above $.008$ selects ordinary contraction if (1) holds. The very large aspect can make (1) costly. Neither Wilson estimate, matching, independent review nor the general-group problem is closed.

## 5. Sources and limit of the comparison

The branch search through round 256 located the signed alternative in PU142, the four-large-power split in CR142 and the positive closure consequence in TH44. Targeted default-branch and open-PR searches included Wilson magnetic neutral twist, Wilson purity projected charge and Wilson twist phase alternative. No estimate of (1) on the requested tuning was identified. The large-cube rate in §3 imports DP256 and TH44 as working arguments.

For the twist convention see Lorenz von Smekal with Philippe de Forcrand, [§2](https://arxiv.org/pdf/hep-lat/0209149#page=1), on the three-bit Fourier transform of temporal twists at fixed magnetic flux. No thermal data enter. The initial reading of Lluís Eriksson, [Theorem 2.1, (2)–(4) and proof](https://airr.science/papers/ARR-2026-2AEFVB7NTX8XVA1F/ARR-2026-2AEFVB7NTX8XVA1F-v1.pdf#page=3), reports a commuting boundary flip and a split of the positive trace into character sectors. That source was unavailable on a second read, so we rely only on the following direct identity. In the hypercubic SU(2) one-bit specialization, if the ratio of twisted to ordinary partitions is $q_*$, the odd to even trace ratio is exactly $(1-q_*)/(1+q_*)$. Indeed the traces are half the difference and half the sum. This relation needs a bound on the twist to decide a regime. The multi-bit calculation above uses the six equal sums at a second length and *joint* positivity (4) before choosing a twist regime.

Tatsuhiro Misumi, [§II C](https://arxiv.org/pdf/2612.00849#page=8), [§V C, (79)](https://arxiv.org/pdf/2612.00849#page=26), fixes $N\ge2$ sites along both compact directions with one unit of magnetic flux and sufficiently small bare coupling. The scope says “No estimate uniform as $N\to\infty$ is claimed.” In (79) clustering bounds every moment of the positive spectral measure by $c_F e^{-\mu_* n}$. Restriction to $[t_0,1]$, $t_0>e^{-\mu_*}$, then kills that interval on the dense vacuum-subtracted local family. This last argument would apply given such clustering on a matched total space here. Increasing all three spatial sides in the ordinary transfer still requires an input. No compactified gap or outside certification is imported.
