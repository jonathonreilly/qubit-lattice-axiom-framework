# MR307. Removing the cumulative rotation on a Wilson ladder

31 December 2026 UTC. Working argument on [RL307](critic307.md), [QS306](score306.md), [TA305](arms305.md), [W10](ward10.md) and their named inputs. [Exact tests](midpoint307.py). Same-family critique in a separate context. No independent or formal verification.

## 1. The stronger estimate

Use RL307's stationary pure isotropic four-dimensional SU(2) Wilson cylinder, probability Haar, both spatial half actions, integrated time links, and division by the actual Perron value before conjugating to the row Markov operator $P$. Keep the time links for the Gibbs rule. Take $L=\lfloor\beta^{1/5}\rfloor$, $d=64L$, $s\ge 200L+2n$, $\beta$ sufficiently large. Observe the entire open ladder $B$ of $n\ge1$ unit faces on row zero. Start with the two rails revealed, then ask for all rungs in any order selected using the preceding answers and independent randomness. Write $\Delta_j$ for the resulting conditional prediction increments of a unit $v$ on the **whole** row at time $-M$, $M\ge d$. No interleaved source questions. Then
$$
 \boxed{\quad
   E\sum_j|\Delta_j|^2
   \ \le\ \sup_{\substack{E F(B)=0\\\|F(B)\|_2=1}}\|P^d F(B)\|_2^2
   \ \le\ C n\beta^{-3/5} .
 \quad}                                                               \tag{1}
$$
The first inequality uses orthogonality and duality as in RL307. This covers any $v=P^u f/\|P^u f\|_2$ with a positive denominator and any integer $u\ge0$. It removes RL307's $n^2/\beta$ term, giving vanishing cost up to $n=o(\beta^{3/5})$. The gain does not require a small total rotation along the ladder.

We prove the weighted exterior estimate of TA305 (1) with right side $C n\beta^{-3/5}$ and RL307's exterior. Work with $n\le\beta^{3/5}$ since squared Hellinger distance is at most two. All fixed moment estimates below allow the unnormalized weight $w=g(X_{-d})h(X_d)$ for arbitrary nonnegative stationary row units. Constants at a fixed moment order can change between bounds.

## 2. A triangular change on one common observation

Write $T_b,B_b$ for the upper and lower links pointing right, $R_b$ for downward rungs, $G_b=T_0\cdots T_{b-1}$, $0\le b<n$ with the terminal $G_n,R_n$ included. Define
$$
 Q_b=G_b R_b B_b R_{b+1}^{-1} G_{b+1}^{-1}=q_b+u_b,\qquad Z_b=\sqrt\beta\,u_b.
$$
The upper rail and rungs are the tree. The private $B_b$ are the chord variables. In unit quaternions let $W(Q)$ be the principal square root on $q>1/2$, continued smoothly and conjugation-equivariantly everywhere with bounded derivatives. For example use $\exp(\psi(q)u)$, cutting the smooth near-identity coefficient $\arccos(q)/(2\sqrt{1-q^2})$ to zero below $1/4$. Set
$$
 H_0=1,\quad H_{b+1}=H_b W(Q_b),\qquad
 S_b=H_b Q_b H_b^{-1},\qquad Y_b=\sqrt\beta\,\operatorname{Im} S_b .
$$
The transform is triangular and invertible on the full quaternions since $H_{b+1}=W(S_b)H_b$. It preserves product Haar by successive conjugations. The link of the new transport is $W(R_b B_b R_{b+1}^{-1}T_b^{-1})T_b$, halfway from the upper link to the lower one transported by the rungs on the positive chart. Their ordered product up to $b$ (excluding $b$) is $H_bG_b$.

In particular, a single bare ladder link has bounded first derivative on **every** $H_b$, uniformly in $n$. In the last product each bare link occurs in at most two factors, and $G_b^{-1}$ adds at most one traversal. The per-face bounds $\|1-Q_b\|_p\le C_p/\sqrt\beta$ of RL307 give
$$
        \|H_b-H_j\|_p\le C_p|b-j|/\sqrt\beta.                         \tag{2}
$$
We will use this only against summable spatial coefficients.

## 3. Compute the long rotation before correcting it

For the downward-first face $j$, let $J_j$ be its signed boundary and $h_j=\chi_L\Delta^{-1}J_j$, with a smooth translated scalar cutoff equal to one to radius $L$, vanishing beyond $2L$ and even about the face center in each coordinate, evaluated at edge midpoints. The bounded shifts in cutoff centers preserve QS306 (3) by the same support, derivative and moment bounds. Write
$$
 t_b=h_j(T_b),\quad r_b=h_j(R_b),\quad h_j(B_b)=-t_b,\quad
 c_b=\langle J_b,h_j\rangle=r_b-r_{b+1}-2t_b,\quad
 C_b=C_{jb}=\langle J_b,\Delta^{-1}J_j\rangle .
$$
Reflection of the transverse coordinate across the midline interchanges the rail coefficients with a minus sign. By the inverse-cube first Green difference and inverse-fourth-power second differences of W10 and the cutoff product rule, with $D_b=1+|b-j|$,
$$
 |r_b|+|r_{b+1}|+|t_b|\le C D_b^{-3},\quad
 |C_b|+|c_b|\le C D_b^{-4},\quad
 \sum_b|C_b-c_b|\le C L^{-3}.                                       \tag{3}
$$
Indeed the boundary pairing takes differences of the potential at opposite parallel edges. The cutoff leaves this pairing unchanged inside $L-O(1)$. As in RL307, $C\ge I/16$ as a matrix.

For a fixed imaginary coordinate unit $i$, drive the RL307 tree field by $v_j=\operatorname{Ad}_{H_j^{-1}}i$ instead of $i$. Denote it by $D$ and the action by $\mathcal S$. Its scalar force is the linear combination with coefficients $v_j$, so
$$
   \|D\mathcal S-Y_j^i\|_p\le C_p\beta^{-3/10},\qquad
   |\operatorname{div}D|\le C/\sqrt\beta.                            \tag{4}
$$
Only the three coefficients can add divergence, and they depend just on the ladder, where the first norm of $h_j$ is bounded by (3). Using the two insertions of RL307 §3 with $\alpha=\sum_{k<b}t_k+r_b-t_b$ and $\gamma=\sum_{k\le b}t_k+r_{b+1}$ gives
$$
 D Z_b=c_b q_b v_j+
       \left(r_0+r_{b+1}-\sum_{k<b}c_k\right)v_j\times u_b.           \tag{5}
$$
The last sum can have a nonzero limit along a long tail. Treating these as independent errors at every later site produces the old loss.

On the positive chart prescribe the derivative in **new** coordinates to be
$$
               \dot Y_b=C_b i+r_0\,i\times Y_b/\sqrt\beta .            \tag{6}
$$
The second term is a common infinitesimal rotation of every output. Its integral against test derivatives is exactly zero given the exterior, including with the radial cut below. Indeed the target root gauge is free and acts on every $S_b$ by the same conjugation. This use of a single symmetry would fail for separate, independently chosen rotations of the outputs.

To pull (6) back, first differentiate using $\dot Y_k=C_k i$ alone. Define $\Gamma_b=\sqrt\beta H_b^{-1}\dot H_b$ for this part. With $z_k=Y_k/\sqrt\beta$ and $W_+(z)=W(\sqrt{1-|z|^2}+z)$, direct differentiation of $H_{k+1}=W(S_k)H_k$ gives
$$
 2\Gamma_b=\sum_{k<b} C_k\operatorname{Ad}_{H_{k+1}^{-1}}
                   \big[2(\partial_i W_+)(z_k)W_+(z_k)^{-1}\big].
$$
The bracket is $i+O(|u_k|)$ and bounded with bounded derivatives on $q_k\ge1/2$. Extend it smoothly as a function of $S_k$ to the full sphere, for example by a cutoff before $q_k=1/4$. This extension still differs from $i$ by $O(|1-Q_k|)$. Equations (2)–(3) imply, uniformly in $b,j$,
$$
        \left\|2\Gamma_b-\left(\sum_{k<b}C_k\right)v_j\right\|_p
             \le C_p\beta^{-1/2}.                                    \tag{7}
$$
The common rotation part of (6) conjugates every $H_b$ and $Q_b$ as well. Hence the desired change of the original vectors is
$$
             \dot Z_b=C_b\operatorname{Ad}_{H_b^{-1}} i
                            +(r_0 i-2\Gamma_b)\times u_b.             \tag{8}
$$

## 4. Error and divergence in the original links

Put $E_b=\dot Z_b-DZ_b$ using the smooth extensions. Subtracting (5) from (8),
$$
 E_b=C_b(\operatorname{Ad}_{H_b^{-1}} i-v_j)+(C_b-c_b q_b)v_j
             + A_b\times u_b,\qquad
 A_b=r_0(i-v_j)-r_{b+1}v_j-2\Gamma_b+\sum_{k<b}c_k v_j .
$$
From (2), $|r_0|j\le C$, (3), (7) and $L^{-3}=O(\beta^{-1/2})$,
$$
 \|A_b\|_p\le C_p(D_b^{-3}+\beta^{-1/2}),\quad
 \|E_b\|_p\le C_p(|C_b-c_b|+D_b^{-3}/\sqrt\beta+1/\beta).             \tag{9}
$$
In particular the persistent rotation is now multiplied by a second small error.

As in RL307 correct only the private link $B_b$ with generator
$\operatorname{Ad}_{(G_bR_b)^{-1}}a_b/\sqrt\beta$, where
$a_b=(q_b I+[\,\cdot\,\times u_b])^{-1}E_b$ on $q_b\ge1/2$, smoothly cut to zero before $1/4$. Call this field $V_b$. Its action term has the second-norm bound of (9) by Hölder with the ordinary scaled six-face force. For the divergence only the unscaled bare $B_b$ derivative matters. Both $H_b$ and $\Gamma_b$ use strictly earlier chords, so this derivative of them vanishes. For $b\ge j$ the same holds for $v_j$. For $b<j$ the derivative of $v_j$ is bounded by §2, and in $A_b$ its coefficient has size at most
$$
 |r_0|+|r_{b+1}|+\sum_{k<b}|c_k|\le C D_b^{-3}.
$$
Therefore the derivative of $E_b$ costs $O_p(D_b^{-3}+\beta^{-1/2})$ by (9) and bounded derivatives of $q_b,u_b$. The inverse with its cutoff has bounded derivatives. This gives
$$
 \|\operatorname{div} V_b\|_2\le C(D_b^{-3}/\sqrt\beta+1/\beta).
$$
All these norms refer to the weighted law, before imposing the common chart cutoff. No independence among the corrections is required. For $\mathcal D_{ji}=D+\sum_b V_b$, summing by triangle gives
$$
 \|\mathcal D_{ji}\mathcal S-\operatorname{div}\mathcal D_{ji}-Y_j^i\|_2
 \le C(\beta^{-3/10}+L^{-3}+\beta^{-1/2}+n/\beta)
 \le C'\beta^{-3/10}.                                                 \tag{10}
$$

Apply [DB305 §5](dense305.md) to $Y$ with multiplier $\chi^2=\prod_b\eta(q_b)^2$. The density is smooth on the positive chart by §2. In the derivative of any test function (6) contributes the covariance row and the common rotation. The latter integrates to zero as explained in §3, **before** applying the square estimate. The cutoff derivatives cost at most $C n/\sqrt\beta$ per field, since each $q_b$ depends just on its own face and the pointwise coefficients are bounded by (3), (5), (7)'s defining sum and compact smooth extensions. Their support and omitted mass have weighted probability $O_N(n\beta^{-N})$ for every fixed $N$. Use (10) summed in square over $3n$ rows, $C^{-1}\le16I$ and the Gaussian variance argument. Map the Gaussian back by the positive chart with fixed fallback and the triangular inverse, then add the independent Haar tree. This proves a weighted squared Hellinger upper $C n\beta^{-3/5}$ against a common reference. Averaging at $w=1$ and using triangle replaces it by the stationary ladder law. TA305 (1)–(2) proves (1).

## 5. Even with both complete winding rails disclosed first

Consider two parallel periodic rails one step apart. Specify $K$ disjoint stretches of adjacent rungs, containing $n_a+1$ rungs each, $n_a\ge1$, with gaps of $g_a$ longitudinal edges between consecutive stretches cyclically. Set $N=\sum_a n_a$. Suppose $s\ge200L+2\max n_a$, $g_a\ge 20L$ and $k_a=\lceil g_a/19\rceil\ge25\beta$. Disclose **all** links of both winding rails first, then the indicated rungs in any adaptive order. For the same source units and lags,
$$
 E\sum_{\rm indicated\ rungs}|\Delta_j|^2
              \le C\left(N\beta^{-3/5}+\sum_{a=1}^K e^{-2k_a/(5\beta)}\right). \tag{11}
$$
Indeed this sum is at most the full variance explained by the combined reading. To bound that variance change the order, disclosing all the open ladders first. Their conditional interiors are independent given the exterior of their disjoint tubes since no face meets internal edges of two tubes. The individual weighted estimates of §4 apply to each kernel, as the extra exterior conditioning leaves it unchanged. Multiply conditional affinities, average against the same $w$, then compare with the true joint marginal at $w=1$. Applying TA305 once costs $C N\beta^{-3/5}$. Next disclose each rail gap from one end, charging only its last edge by [LB306 (1)](bridges306.md). Even on the second rail the gap's internal vertices have no further disclosed incidences. There are two such charges per gap. This proves (11), without treating a reordering as preservation of an individual increment.

For inverse spacing $m\to\infty$, $\beta\asymp\log m$, $M/m\to A>0$, $s\ge2M$, the cost vanishes if $N=o(\beta^{3/5})$ and every $k_a\ge12\beta\log s$. In particular a small patch may lie across a spatial seam. This is a stationary mean over the disclosed values, with no division by a possibly small probability for the source. Arbitrary **specified** values of the two rails are a different question.

## 6. What the comparisons rule out

On the alternating sign ladder of RL307 §5 any odd $n$ in this range assigns the full squared interval retention to the last rung, even for a rare label. Taking the whole rail pair periodic with the sign label supported just on the patch leaves that calculation unchanged. Thus (11) excludes this mechanism, for fixed positive energy too. It cannot exclude a degree of freedom reintroduced only at a later observation. Tensor the Wilson chain with an invisible label refreshed at ratio $e^{-E/m}$ per step. Every upper in (1) and (11) persists by conditioning the initial unit on its Wilson row, but the centered label retains $e^{-EM/m}$ of its norm at every normalized wait. The full interval test distinguishes fixed $E>0$ from $E=2\pi m/s$ with $s/m\to\infty$ and $E=0$. These controls lack the pure Wilson specification. For the nonzero modes of the free massless Bose field the lowest mode gives the same failure, and the independent oscillator sum for the log heat at physical period $C_*\log(s/m)$ is at least a constant times $((s/m)/\log(s/m))^3$ by [GA30](activation30.md#limits-and-discrimination).

**Decision.** The rotation of a long prefix can be handled without paying separately for each pair. Keep the combined observation when its order may change. Next control the force error in (4) or the length cost in (10). For a second neighboring strip the middle rail is shared and the two preferred transports no longer coincide. Estimate the resulting strip-to-strip rotation on the actual surviving square. Filling all gaps, the whole physical interval bound, GA30.5, a nontrivial total interacting match and unselected vacuum simplicity remain open.
