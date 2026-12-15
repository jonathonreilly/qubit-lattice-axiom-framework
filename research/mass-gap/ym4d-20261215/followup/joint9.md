# From one neutral box to a uniform neutral spectral gap

OpenAI Codex lead with the coupling and neutral workers, 15 December 2026. A conditional estimate for the supplied four-dimensional isotropic Wilson $SU(2)$ action. It combines the seed extension (P9.6) in [plateau9](plateau9.md) with a simultaneous version of [the pinned notebook, §50, Lemmas 140–141 and Theorem 142](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L7040). The latter propagates a finite exceptional rank for ordinary traces. Here the sector of interest has **rank one** after propagation, even though the auxiliary trace has many exceptional levels. The auxiliary sum and simultaneous step are given below. No physical seed has been proved.

## Statement

Write $R_B$ for the one-step positive transfer divided by its top eigenvalue on a spatial rectangle $B$, with periodic boundary conditions. Let $\Pi$ be the projection onto states invariant under all three flat center flips, and $\Omega_B$ the unit Perron vector. Set $\theta(t;B)=\operatorname{Tr}(\Pi R_B^t)-1$.

There exist absolute $\eta,c>0$ and $n_0$ such that, at **any fixed** $0<\beta<\infty$, if integers $n\ge n_0$, $4\le u\le\eta n$ satisfy
$$
                        \theta(u;n^3)\le 1/4,                         \tag{J9.1}
$$
then at that same coupling, **every integer** $L\ge n$ satisfies
$$
 \| R_{L^3}(\Pi-|\Omega_{L^3}\rangle\langle\Omega_{L^3}|)\|
        \le e^{-c/n},\qquad
           \theta(L;L^3)\le e^{-cL/n}.                             \tag{J9.2}
$$
This includes nonmultiples of $n$. The short aspect required may be extraordinarily small. For a sufficient seed involving no top eigenvalue, take $W_0$ the raw time-neutral partition sum on the seed cube. It suffices that $W_0(2u)/W_0(u)^2\ge4/5$. Indeed the ratio is the sum of squares of the neutral eigenvalue weights at $u$ normalized to probabilities, hence at most their largest probability $1/(1+\theta)$. This is a collision probability for **independent** samples. Repeating a single draw has collision probability one regardless of the seed.

## Four orientations at common lengths

Label the axes $0,1,2,3$. For direction $i$ let $W_i$ be the raw sum averaged over the eight electric twists in transfer direction $i$. Each bit changes the sign of the half trace on a seam of plaquettes of type $ij$ at the intersection of two coordinate cuts, leaving the action's constant term unchanged. Use probability Haar throughout. Let $W$ be the ordinary sum. In its own direction $W_i$ is the trace with the flat-sign projector. Every twisted integral is positive and at most $W$ by the time spectral expansion with a commuting involution. Thus
$$
           W/8\le W_i\le W,\qquad
           W_* =4\sum_{i=0}^3 W_i,\qquad
           W_0\le W_*\le16W\le128 W_0.
$$
The factor four is essential to this integer-multiplicity construction. The sum $W_*$ is invariant under all permutations of the four lengths.

In **any** direction $j$, $W_*$ is a trace of powers of one positive operator, depending only on the other lengths. Its direct summands are as follows.

* $4W_j$ contributes four copies of the ordinary neutral spectrum.
* For each $i\ne j$, the four choices of bits on pairs $ik$ with $k\ne i,j$ give four transfers with fixed tangential signs. For each choice, the bit on $ij$ averages the trace with and without a flip of the $i$-links in a cut. It selects the even subspace for that flip. Each resulting restricted spectrum contributes **one** copy to $4W_i$, since $4\cdot2/8=1$.

Indeed the signed tangential action is repeated on every $j$-layer and gives positive multiplication factors on the two sides of the usual positive crossing operator. That operator is positive by the exponential inner-product expansion and the commuting gauge average. The flat flip commutes with the tangential weights and crossing, and insertion on the closing step changes precisely the specified mixed plaquettes, as in [twisted8](twisted8.md). The transfer kernels are bounded on compact spaces and the powers used are trace class. Zero eigenvalues can be omitted. Projection never depends on the length in the transfer direction. The top eigenvalue for $W_*$ equals the ordinary top by taking long roots of the partition inequalities. It occurs at least seven times. Each $W_i$ in any direction is represented by a sublist of this same spectrum with coefficients between zero and one. When the direction is $i$ use one of the four copies. In other directions use weights $1/4$ on the indicated summands. We will use integer multiplicities for $W_0$ **only in direction zero**. Treating the crossed weights as unweighted levels would change the polynomial below.

## Two defects

In original time use $S=*$ or $0$ with ranks $r_*=r=256$ and $r_0=1$. Let $p_i$ be the respective decreasing list of eigenvalues divided by the common top, including multiplicity. For $a=r_S$ put
$$
 M_S(t)=\sum_i p_i^t,\quad U_S(t)=\sum_{i>a}p_i^t,\quad
 D_S(t)=e_{a+1}((p_i^t)_i),
$$
where $e_j$ is elementary symmetric. Write $D=\max(D_*,D_0)$. For each list
$$
 U_S(t)^a/a!\le D_S(t)\le U_S(t) M_S(t)^a/a!,\qquad
 D_S(qt)\le D_S(t)^q,\quad U_S(qt)\le U_S(t)^q \quad(q\ge1).       \tag{J9.3}
$$
For the lower bound hold one top entry, and pick another $a$ ordered distinct indices, with remaining mass at least $U_S$ before each pick. For the upper bound every tuple has a tail index. The power bounds follow by summing nonnegative powers. In particular $\theta\le D_0$. Recall the Newton polynomial $N_0=1$, $jN_j=\sum_{l=1}^j(-1)^{l-1}P_l N_{j-l}$ on power sums $P_l$. It gives $e_j$ by differentiating the product $\prod_i(1+z p_i^t)$ and comparing coefficients. It has weighted degree $j$ when $P_l$ has weight $l$. Absolute summability allows finite truncation and passage to limits.

## A simultaneous enlargement step

Fix two spatial lengths as spectators and write $b$ for the remaining spatial length. We show with absolute $C\ge1$ and all sufficiently large integers $t$, $B\ge4(r+1)t$, that
$$
 D(t;b)\le\epsilon\quad(t\le b\le B)
 \quad\Longrightarrow\quad
 D(2t;b)\le C\epsilon^2\quad(2t\le b\le8B)                     \tag{J9.4}
$$
for $0<\epsilon\le1$. No hypothesis in the other time orientations is imposed on the rank-one defect.

Put $x=2t$. Write $E(y)$ for the ordinary log top with side $y$ and the fixed spectators, $\kappa(y)=E(y)-\ell y\ge0$ nonincreasing as in plateau9. For each $S$ form the inputs
$$
             P_{S,l}(b)=W_S(lx,b)e^{-lbE(x)},\qquad 1\le l\le r_S+1 .
$$
Read in direction $b$. Each is a sum of powers $\xi^b$ with fixed coefficients between zero and one from the auxiliary spectrum at spatial side $lx$. Bases $\xi$ are at most one since $E(lx)\le l E(x)$ by the properties of $\kappa$. Truncate each to the first $r$ **auxiliary** levels, keeping the prescribed coefficients. For $b\ge B/2\ge2rt$ the omitted contribution is at most
$$
                  U_*(2rt;lx)\le(r!)^2\epsilon^2 .
$$
Here $t\le lx\le B$, so the input applies to the auxiliary spectrum with the same spectators by permutation symmetry. This is why the orientation sum was introduced. Applying the input directly to the crossed neutral list would be invalid.

Both input vectors to each Newton polynomial have entries bounded by $r+(r!)^2$. Hence the polynomial errors are at most $C_r\epsilon^2$ by bounded derivatives on this compact box. With exact inputs the result is
$$
 N_{a+1}(P_{S,1},\ldots,P_{S,a+1})=
            e^{(a+1)(x\kappa(b)-b\kappa(x))}D_S(x;b).
$$
On $[B/2,B]$ this is at most $\epsilon^2$ by (J9.3) and $\kappa$ monotonicity. On $[B,8B]$ the reciprocal multiplier is bounded. Indeed
$$
 (B-x)\kappa(x)\le\log M_*(x;B)\le\log(r+(r!)^{2/r})
$$
by $W_*(x,B)\ge e^{B E(x)}$, $\kappa(B)\le\kappa(x)$, and (J9.3) at $t$.

Each truncated polynomial is an exponential sum of at most $m=m(r)$ terms with bases in $[0,1]$, by expanding the fixed polynomial. Use stride $d=\lfloor B/(4m)\rfloor\ge B/(8m)$, taking $B\ge8m$. For a target $B<b\le8B$ the last $m$ values in its residue class up to $B$ are in $[B/2,B]$. The sum there is bounded in absolute value by $(1+C_r)\epsilon^2$. In this progression it satisfies the monic recurrence with roots the bases to power $d$, padding with zeros. The nonleading coefficient absolute sum is at most $2^m$. After at most $64m+1$ steps this still costs only a constant depending on $r$. This works for repeated or arbitrarily close roots. Undo truncation and normalization to prove (J9.4), with the old interval handled directly by powering. All errors are paid before iteration.

## Seed and iteration

Take $A=16(r+1)$. Use (P9.6) with this $A$ and $\delta=1/4$. Thus for all spatial sides in $[n,An]$, $M_0(Ku)\le5/4$ and $M_*(Ku)\le160$. Set $h=n/(Ku)\ge1$, ensured by decreasing $\eta$. Then
$$
  U_*(n)\le160(160/257)^{h-1},\qquad U_0(n)\le(1/4)^h .
$$
The first bound uses $(p_{257})^{Ku}\le160/257$ in the auxiliary spectrum. By (J9.3) this makes both defects at $n$ at most $e^{-1}/C$ by taking $h$ sufficiently large, i.e. reducing the absolute aspect $\eta$ once more. All choices precede fixing the coupling. The seed time is allowed to be as small as four.

For $T=n,8n,8^2 n,\ldots$, if $D(T)\le\epsilon$ throughout $[T,AT]^3$, enlarge one axis after another by (J9.4). At the three stages $t=T,2T,4T$ and $B=AT$. After each stage the minimum permitted side in every direction can be raised to $2t$. Previously extended upper bounds stay at $8AT$. Thus the new bound on $[8T,8AT]^3$ is $C^{-1}(C\epsilon)^8$. Induction gives $D(T)\le C^{-1}e^{-T/n}$. Choose $T\le L<8T$. Then $\theta(T;L^3)\le D_0(T;L^3)\le e^{-T/n}$. Bound the largest excited neutral weight individually, and separately power the entire tail to $L/T$. This proves (J9.2) with $c=1$ under our choices.

## What this buys and what it costs

Suppose (J9.1) holds at the coupling of arbitrarily fine matched meshes for cofinally many physical periods, with $an\le R<\infty$ for a fixed positive $R$ and the same admissible constants. For actual side $L=P/a$ one obtains both inputs of [neutral8, (Q8.1)](neutral8.md) with $\gamma=1/R$ and $\theta(L;L^3)\le e^{-P/R}$. Thus, **given** the fixed separated returns, the ordinary periodic limits agree with the Perron readings and have exponential connected time decay. With its train and identification assumptions the one-phase and detector implications there apply. No charged gap or separate thermal-tail premise is needed. This step says nothing by itself about existence, nontriviality, the completeness of local states, or uniqueness within a phase. It does not solve the general-group problem.

A particularly important failure test is a massless field with only one light excitation and a finite symmetry. Even if the one-particle state is charged, its square can be neutral. For the scalar oscillator with sign parity the second excitation gives $\theta(u;n^3)\ge e^{-4\pi u/n}$ using [gaussian8](gaussian8.md), excluding the seed at the small aspects used here. Conversely a regular representation with eight exactly degenerate states can pass the neutral test while keeping seven charged states. The [finite diagnostics](joint9.py) also test fractional weights, pressure normalization and the simultaneous recurrence. They do not test the seed in the physical theory.

The next target is a lower bound for $W_0(2u)/W_0(u)^2$ or a direct bound on $\theta(u)$ at one fixed bounded physical size, with all normalizations at the same coupling. Taking $u$ long at fixed spatial volume does not meet the aspect condition. The proof uses large absolute constants, so even an estimate at a moderate aspect need not suffice. Improving that aspect or replacing it by an asymptotic smallness statement is a separate task.

## Relation to the two source lines

The December 15 source check used the original files at the pins in [the OpenAI record](reading-openai.md). We revisited the Euclidean prices theorem in intro.tex 12–118, arithmetic tensor geometry 432–520 (surviving minor and norm cost) and 6991–7084 (Gaussian cuts), adelic comparison 368–459 and simultaneous comparison 683–780 (common restriction laws and local degree weights). For the Dedekind argument we checked 444–512, 2170–2220 and 5813–5876 on hidden digits, the product inequality and the mask for powers. A concrete analogue here is retaining the orientation label until the **same** truncated spectrum controls both calculations. The rank price of the bare support would discard the thermal powers. For instance, with normalized weights $1,z$ the rank stays two for every $z>0$ while the neutral defect is $z$. No compatible arithmetic height or modular divisibility is assumed.

Separately, [Levent Alpöge's original outline](https://alpo.ge/remark.pdf), pp. 1 and 4, items 8–10, 12, 14–16, distinguishes multiplicity from iterated theta lifts, a common period and the additional character averaging. Here the four directions share the actual lengths. We pay four to clear the crossed character denominators and bound the total count by $128M_0$, without claiming any automorphic lift. The auxiliary rank is propagated once across orientations. Independent replication of a trace would multiply its log cost, and declaring different projections on one configuration independent is invalid.

For the separate December Alpöge–Anonymous–Claude release we used [the recorded unofficial mirror](reading-alpoge.md) at e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92, Arithmetic/project-zeros/src/P. We reexamined M40988 w155627/w873176, M29208 w238839/w536640, M71675 hypotheses, M62381 w525077 and M98999 w979540, and followed the assembly M13249 w528948 and w442776. In particular the latter passes the displaced finite bound through w979540 with the share bound before reduction. Truncation and displacement cost separate errors there. Here truncation, extrapolation and undoing the pressure factor are separately bounded. This is a method comparison only. The arithmetic dependencies, archive identity and claimed zeta conclusions remain unaudited. Search also covered open repo PRs for Wilson transport, the pinned §§50–51 and (105), (1050), and literature on twisted Wilson transfer and electric flux. The proof here requires no claim from that search about the physical seed.
