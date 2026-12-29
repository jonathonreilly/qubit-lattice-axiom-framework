# TP260. A positive expansion for the paired three-cut integral

29 December 2026 UTC. Use the ordinary isotropic SU(2) Wilson law, probability Haar and $b,h,s,F,Y,P,Q$ of [PS259](seam259.md). The argument concerns the exact normalized interpolation. The counterexample below changes the spatial measure. [Checks](paired260.py).

## 1. Two partial traces of the same thermal operator

Write $g$ for the magnetic half weight and $C_t(x,y)=\exp[-tb\sum_e(1-x_e\cdot y_e)]$ in quaternion coordinates. Factor the two **raw** Gram kernels $C_{1-z},C_z$ by real unit vectors $a_x,b_x$ respectively. The exponential tensor series supplies these vectors including at the endpoints. Put
$$
 W f=\lambda^{-1/2}\int g(x)f(x)a_x\otimes b_x\,dx,\qquad
 U=W\Pi,\qquad R=T/\lambda=U^*U,\qquad \rho=UR^{h-1}U^*.
$$
Indeed $W^*W=gC_1g/\lambda$ commutes with the spatial gauge projection $\Pi$ by simultaneous gauge invariance. Averaging one row gives exactly the integrated transfer $T$ with both spatial half weights. Here $\lambda=\|T\|$, and the nonzero eigenvalues of $\rho$ are $x_i=r_i^h$ with multiplicity, $r_i$ the eigenvalues of $R$. Keep the unnormalized trace $1+u_h$. Denote the two feature spaces by $A,B$. Then
$$
\begin{aligned}
 H_z=e^{F(z)}/\lambda^{4h}&=\operatorname{Tr}\rho[(\operatorname{Tr}_B\rho^2)\otimes(\operatorname{Tr}_A\rho)],\\
 H_{1-z}&=\operatorname{Tr}\rho[(\operatorname{Tr}_B\rho)\otimes(\operatorname{Tr}_A\rho^2)] . \tag{1}
\end{aligned}
$$

To prove this, contract the unchanged edge $3\to4$ into a single run. The lengths become $h,h,2h$, with $P=(23)$ and $Q=(12)$. Each outgoing temporal field on the three other cuts can be absorbed into its own last row by a change of spatial gauge. The interior kernel $R^{l-1}$ on a run of length $l$ is separately invariant at either end and $g$ is invariant. This absorbs **one shared field** in both terms of its interpolation, leaving $C_{1-z}$ on the $P$ pairs and $C_z$ on the $Q$ pairs. No projection of either factor separately is allowed. Each run now contributes $WR^{l-1}W^*=UR^{l-1}U^*$ including one remaining half weight per end and a divisor $\lambda$ for its last step. The long run contributes $\rho^2$. Contract feature indices using the two transpositions. Run 1 supplies the reduced operator on $B$, run 3 the reduced operator on $A$, and run 2 pairs them, proving the first line. Exchange the feature spaces for the second. At zero these give $(\operatorname{Tr}\rho^3)(\operatorname{Tr}\rho)$ and $(\operatorname{Tr}\rho^2)^2$ as required by [SW259 (1)](sweep259.md).

For positive eigenvalues write $M_i$ for the real coefficient matrix of an orthonormal lifted eigenvector $Uf_i/\sqrt{r_i}$, and put
$$
 \tau_i=\|M_i\|_6^2=(\operatorname{Tr}(M_iM_i^*)^3)^{1/3},\quad
 w_i=x_i\tau_i/\tau_0,\qquad L=\sum_i w_i .
$$
The norms are Schatten norms. In particular $0<\tau_i\le1$. With $D_{ijk}=\|M_j^* M_i M_k^*\|_2^2$,
$$
 H_z=\sum_{ijk}x_i x_j^2 x_k D_{ijk},\qquad
 H_{1-z}=\sum_{ijk}x_i x_j x_k^2 D_{ijk},\qquad
 0\le D_{ijk}\le\tau_i\tau_j\tau_k . \tag{2}
$$
The first two identities expand (1). The last uses Hölder with three exponents six. Finite traces give absolute convergence. Both sides are at least $D_{000}=\tau_0^3$. Pair $(j,k)$ with $(k,j)$ before bounding their difference and use $|D_{ijk}-D_{ikj}|\le\tau_i\tau_j\tau_k$. Thus
$$
 \left|\int_z^{1-z} E_vY\,dv\right|
 \le\log\!\left(1+L\sum_{j<k} w_jw_k |x_j-x_k|\right)
 \le \log(1+L(L^2-1)/2). \tag{3}
$$
For $0\le z\le1/2$ the integral equals $\int_z^{1/2}(E_vY+E_{1-v}Y)\,dv$. The first bound keeps near-degeneracies. The second uses $w_0=1$. The exact ratio is the ratio of the means of $x_j,x_k$ under a common law proportional to $x_i x_j x_k D_{ijk}$. At either endpoint $\tau_i=1$ for all $i$. At intermediate points using the heat in place of $L$ loses the effect of conditioning.

## 2. Reversal can grow when the entire excited heat vanishes

Here is a strictly positive finite transfer using the same raw split at every $z$. It has trivial gauge projection and a different spatial half weight and support. For an integer $N$ let $h=2N^2$, $p=89/100$, $c=2^{-100}$ and $z=1/100$. Use counting measure, which can be changed to uniform probability by a common rescaling. On a bit let
$$
 C=\begin{pmatrix}1&c\\c&1\end{pmatrix},\quad v=(2,1)^\top/\sqrt{5+4c},
 \quad g_i^2=v_i/(Cv)_i,\qquad T_0=g C g
$$
with diagonal $g$. The unit Perron vector is $g^{-1}v$ of eigenvalue one since $v^\top Cv=1$. Write $q<1$ for the second eigenvalue.

Take $N$ bits and one extra state $*$. On the bit strings use the product weights and kernel, $g_*^2=p^{N/h}$, $C(*,*)=1$ and
$$
                   C(*,x)=2^{-N}\prod_{j=1}^N C(0,x_j).
$$
Use entrywise powers for the split. These are genuine chord kernels. At $b=50\log 2$ use opposite unit quaternions on each bit, together with $N$ extra coordinates fixed on the bit strings. At $*$ all bits are zero and each extra coordinate has scalar product $49/50$ with its old value. The resulting $T=g C g$ is strictly positive entrywise and PSD.

Let $D=T_0^{\otimes N}\oplus p^{N/h}$. The off-block column has norm at most $2^{-N}$ because $\sum_i g_i^2 C(i,0)^2\le1$ by $(T_0^2)_{00}\le (T_0)_{00}$. Therefore $\|T-D\|_1\le2^{1-N}$ and $\lambda=1+O(2^{-N})$. Telescoping powers costs $O(h2^{-N})$ in trace norm up to $4h$. Since $\operatorname{Tr}D^h=(1+q^h)^N+p^N$, the full $u_h$ tends to zero and $p_h\to1$. The maximal centered ratio after $h$ more steps is at most $u_h$ after **any** previous wait with a nonzero survivor.

Work without the common divisor in (1). Use $\widetilde W=\sqrt\lambda W$. For $l=h,2h$ the operator $\widetilde W T^{l-1}\widetilde W^*$ differs in trace norm from
$$
                   P_0^{\otimes N}+p^{Nl/h}P_1^{\otimes N}
$$
by $O(h2^{-N})+O(Nq^{h-1})$. Here $P_0$ projects onto $\phi_0=\sum_i v_i a_i\otimes b_i$ with the ordinary extra coordinate attached, $P_1$ onto the split feature $\phi_1$ of the one-site special state. Indeed replace $T$ by $D$ and discard the excited bit terms, using $\|\widetilde W\|^2=\lambda$. This approximation treats both powers separately and needs no orthogonality of the two displayed vectors. The error stays $O(h2^{-N}+Nq^{h-1})$ in each scalar contraction by trace-norm continuity of partial traces and bounded trace norms.

Let $d_{ijk}=\operatorname{Tr} P_i[(\operatorname{Tr}_B P_j)\otimes(\operatorname{Tr}_A P_k)]$, $i,j,k\in\{0,1\}$. Up to that error the two contractions in (1) are
$$
         \sum_{ijk}(p^{i+2j+k}d_{ijk})^N,\qquad
         \sum_{ijk}(p^{i+j+2k}d_{ijk})^N . \tag{4}
$$
Put $a=2^{-99},\,b'=1/2$ for the bit feature overlaps and $t=2^{-1/50}$ for the squared extra-coordinate overlap in $B$. Set
$$
 d=\frac{4(1-a^2)(1-b'^2)}{(5+4c)^2},\qquad
 B_*=\frac{4+b'^2+4c}{5+4c}.
$$
The reduced bit state on $B$ has trace one, determinant $d$ and expectation $B_*$ at $b_0$. Hence
$$
 d_{000}=1-3d,\quad d_{111}=1,\quad
 d_{001}=t(B_*-d),\quad d_{110}=t B_* .
$$
For $d_{001}$ use the reduced bit state squared and its quadratic identity. If $i\ne j$, the extra coordinate on $A$ costs $2^{-198/100}<.26$. This covers the other four terms. Since $.986<t<1$, all bases in the first sum are below $.651$ while the $110$ base in the second exceeds $.66$. In particular
$$
 \log(H_z/H_{1-z})\le -N\log(.66/.651)+O(1),\qquad
 \log(H_0/H_1)= -\log p_h\longrightarrow0 . \tag{5}
$$
The paired integral from $0$ to $z$ thus tends to $-\infty$, with a compensating positive part. Even a vanishing full excited heat supplies neither a uniform absolute bound on the paired integral over subintervals nor a sign for the integrand in this class. The same bit transfer without the extra state has only the first term of (4) up to the indicated error. The spatial constraint in (5) couples all bits, so this is no counterexample to a Wilson-specific bound.

## 3. Limits and price

Independent systems multiply the true $H$ and $p_h$ and, in product eigenbases, $L$. Reusing a field fails to generate those products. Equations (1)–(3) count no samples. PS259 (2) applied on a subinterval of length $\ell$ gives variance at most $2\ell B/n+(\ell B)^2/n^2$ for the integral with $n$ independent stratified draws by rescaling. Estimating the two reflected intervals separately requires independent samples for the stated variance addition. For $r$ independent copies replace $B$ by $rB$ when estimating the total log.

For a single two-state positive symmetric transfer with normalized eigenvalues $1,e^{-g/m}$, $h/m\to A>0$, the centered norm ratio after any wait tends to $e^{-Ag}$. Letting $g\downarrow0$ gives $p_h\to1$ with no physical loss, regardless of the stationary mass of the second state. A static tensor factor also leaves the endpoint comparison unchanged. Signs with $g_j=2\pi|j|/\mathcal L$ for $0<|j|_\infty\le\mathcal L$ add at least order $(\mathcal L/\log\mathcal L)^3$ to log heat at $h/m\sim C_*\log\mathcal L$ by restricting to a smaller cube, failing [GA30.5](activation30.md). Thus keep the sweep in SW259. Neither the Wilson endpoint bound on [UV235](outside235.md), vacuum uniqueness nor an interacting total match follows.

**Sources and decision.** GitHub inputs pinned at 2f1c465369530965e46566176fae67e8a1571480. [SP255 (4)](seampair255.md) treats two runs with independently projected factors. [JC254 (1)](join254.md) treats the cost of two raw closures. Compare Matthew B. Hastings, Iván González, Ann B. Kallin and Roger G. Melko, [equations (3)–(5)](https://arxiv.org/pdf/1001.2335#page=2), swapping one subsystem of two copies. The three-run split and estimates here are derived directly. Targeted main and open-PR searches for Wilson thermal replica positivity, Wilson modular replica swap, three-cycle overlap seam and transfer operator Hellinger antipodal returned no matches. Seek a Wilson-specific estimate of the weighted list in (3), retaining the endpoint layers and the full sweep. Same-family working argument only.

