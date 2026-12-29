# JP262. Joint half translations on the ordinary Wilson rectangles

29 December 2026 UTC. Working argument on [HC262](half262.md) and [DP256 (1)](drift256.md), with [exact controls](parity262.py). Same model family. No sector selection, continuum symmetry or empirical input.

## 1. A weaker set of sufficient bounds

Use the isotropic SU(2) action and full normalized row transfer $R$ of HC262 at one common coupling. Take $M=8t$ and $B_i=((2M)^i,(2t)^{3-i})$. At time $t$, let $p_i$ be the probability of odd momentum index along **one** long axis of $B_i$. All long axes give the same probability. It suffices to have
$$
 P_{B_0}(t)\ge 569/1089,\qquad
 p_1\le 19/100,\quad p_2\le 13/50,\quad p_3\le13/40.                \tag{1}
$$
Then $u_{B_3}(M)\le (13/20)^8<1/31$, hence HC262's full late-wait conclusion for large $t$ given DP256. Put $x=13/20$, $\eta=x^8$. At the base the purity is at least $(1+x^2)/(1+x)^2>1/2$. Its upper bounds by the largest weight and by the sum of the squares of that weight and its complement give $u_{B_0}(t)\le x$. Thus $u_{B_0}(M)\le\eta$.

## 2. A constraint on every nonzero joint label

On $B_i$ at time $t$ split the ordinary spectrum by the $i$ commuting half translations on long axes. Write $v\in\{0,1\}^i$ for their momentum parities, $m_v$ for the sum of $r^t$ on that label, $Z=\sum m_v$, $\pi_v=m_v/Z$, and $P=P_{B_i}(t)$. Here $r$ ranges over eigenvalues of $R$ with multiplicities. An individual weight in label $v$ occurs at least $2^{|v|}$ times, with $|v|$ the number of ones. Indeed refine the list by ordinary spatial momenta. Independent reflections of the odd axes preserve the Wilson action, integrated links and spatial half weights and reverse precisely the corresponding momentum components. The self-inverse indices $0,M$ are even. The reflected momenta are therefore distinct. In particular for $a=2,8$,
$$
              \sum_{v\ {\rm fixed}} (r^t)^a
                 \le 2^{-(a-1)|v|}m_v^a .                            \tag{2}
$$
The sum is over levels with the indicated label. This follows by bounding each weight by $m_v/2^{|v|}$ before taking the remaining power.

Pick any of the $i$ axes as first. For $s\in\{0,1\}^{i-1}$ retain the closing translation on this axis **and** on the spectator axes selected by $s$. The ordinary double cover has unchanged sides. Reading along the first long axis gives time $M$, short spatial length $2t$ with a shift $t$, and precisely the same spectator shifts. Indeed the extra generator is $(t,M,Ms)$ in the displayed coordinates, in addition to their full periods. Thus HC262 (1) gives
$$
 \frac{\sum_{b,w}(-1)^{b+s\cdot w}m_{b,w}}{\sqrt{Z_{B_i}(2t)}}
 =
 \frac{\sum_{b,w}(-1)^{b+s\cdot w}m'_{b,w}}{\sqrt{Z_{B_{i-1}}(2M)}}.    \tag{3}
$$
On the right the masses are at time $M$, $b$ labels the new short-axis half shift and $w$ labels the $i-1$ long axes. In particular the left side at $s=0$ is at most $1+\eta$ if $u_{B_{i-1}}(M)\le\eta$. Multiplying by $(-1)^{s\cdot w}$ and averaging over all $s$ leaves the difference of the two masses at fixed $w$ in each numerator. The other terms cancel in pairs.

Inductively suppose also that on the previous box **each** nonzero long-axis label at time $t$ had mass at most $387/1000$. This is vacuous at the base. For $w\ne0$, (2) there gives
$$
 |\pi_{0,w}-\pi_{1,w}|
 \le \frac{\sqrt{P}}{\sqrt{Z_{B_{i-1}}(2M)}}(m'_{0,w}+m'_{1,w})
 \le (387/1000)^8/128 < 1/250000.                                    \tag{4}
$$
The short bit is summed out before (2). Every edge between two nonzero labels satisfies (4), since any long axis can be first. Between two nonzero labels turn on the missing ones of the destination before turning off unwanted ones. This takes at most $i$ edges and stays away from zero. For $N=2^{i-1}$, the mean of $\pi_v$ over labels odd in one given direction is $p_i/N$. Therefore
$$
              |\pi_v-p_i/N|\le\epsilon_i\quad(v\ne0),\qquad
              \epsilon_1=0,\quad\epsilon_2=\epsilon_3=1/10000.         \tag{5}
$$
This controls the spread of the nonzero labels. Their common size still needs an estimate.

## 3. Powering the joint masses

Let $p=p_i$, $q$ its cap in (1), $b(y)=1-(2-1/N)y$, $\delta=(2N-1)\epsilon_i$. By (5) the zero probability lies in $[b(p)-\delta,b(p)+\delta]$. Thus
$$
 \frac{m_v}{m_0}\le a_i=\frac{q/N+\epsilon_i}{b(q)-\delta}\quad(v\ne0),
 \qquad
 \frac{1-2p}{\pi_0}\ge\frac{1-2q}{b(q)+\delta}.
$$
The last ratio decreases with its argument before setting $p=q$. All denominators are positive. By (3) at $s=0$, $P\ge (1-2p)^2/(1+\eta)^2$. Subtract the maximum nonzero-label contributions by (2). The purity $P_0$ within label zero obeys
$$
 P_0\ge \left(\frac{1-2q}{(1+\eta)(b(q)+\delta)}\right)^2
                -((3/2)^i-1)a_i^2
       >\frac{1+(649/1000)^2}{(1+649/1000)^2}.                       \tag{6}
$$
For $i=1,2,3$ the middle expressions respectively exceed $5227/10000,5240/10000,5318/10000$ by substitution. The Perron weight belongs to zero. Applying the base purity argument within that label gives $m_0-1\le649/1000$. Each $a_i(1+649/1000)<387/1000$, proving the second inductive bound. Finally
$$
 u_{B_i}(M)\le (649/1000)^8+7(387/1000)^8/128<\eta,
$$
which closes the first bound for the complete spectrum. Using a single parity bit at every step instead works with cap $19/100$ throughout, by the $i=1$ calculation. The larger later caps use all the shifted readings, with no further sampled probabilities.

## 4. One nonzero label and a bounded observation

For even $t$ one may instead test just the all-ones labels, requiring
$$
               \pi_1\le .19,\qquad \pi_{11}\le .1299,\qquad
                    \pi_{111}\le .08115                             \tag{7}
$$
on the successive boxes, with the same base condition. Indeed (5) is available **before** the current cap is used. Multiplying each bound in (7) plus $\epsilon_i$ by $N$ gives (1).

For the opposite rows $(X,Y)$ of an ordinary $t$-circle, let $s$ run over the $2^i$ products of the long half shifts and put $a_s=T^{t/2}(X,U_sY)$. Return
$$
 \frac{(\sum_s (-1)^{s\cdot v}a_s)^2}{2^i\sum_s a_s^2}\ \in[0,1].
$$
The mean is $\pi_v$. Indeed the score is constant on the $Y$ orbit. Average its sampling density over this orbit before integrating. This replaces $a_0^2$ by $2^{-i}\sum_s a_s^2$. The remaining integrated squared sum is the Hilbert–Schmidt norm squared of the character projection of $T^{t/2}$ after division of the sum by $2^i$, with the ordinary trace divisor still present. This operation squares a simultaneous **difference of amplitudes**. No independence between the $2^i$ responses is assumed. Use independent ordinary pairs across trials as in HC262 §3.

The even massless control fails (7) directly. For each nonempty product of the three half shifts on $B_3$, some unit axis has odd character. In the notation of [SC262 §3](cover262.md) the two real unit oscillators on that axis give $a_-\le(\pi/16)^2$, and the six real oscillators at twice a unit give $a_+\le(\pi/8)^6$ since $\tanh u\le u$. Thus every nontrivial translated trace ratio is below $1/20$. Fourier inversion gives $\pi_{111}>(1-7/20)/8>.08115$. No rectangular change of variables for the projected massless model was used.

## 5. Limits and controls

* For the even zero-deleted massless scalar at $B_3$, use both the cosine and sine oscillator pairs at unit momentum along the chosen axis and one spectator. Condition on the remaining occupations and on the total parity within each pair. The two pairs are then independent. In each pair the probability of either parity on the chosen axis is at least $a=1/(1+e^{\pi/4})>1/4$, as in HC262. Their parity sum modulo two takes either value with probability at least $2a(1-a)>3/8>13/40$. The remaining occupations only fix which value is needed.
* A static extra bit with trivial shifts still fails the base. A fixed finite list of excitations with a common positive physical energy lower bound on every box passes at large enough fixed $t/m$. The claim does not cover arbitrary growing degeneracy.
* In the independent reset-pair control of HC262, a swap can have one odd eigenvector at a fixed eigenvalue. Its odd mass need not obey (2). Merely postulating one involution gives no reflection multiplicities. The finite checks compare the two orientations with a spectator shift present and detect deleting it on just one side.

### A local control for all crossed geometries

The preceding inequalities alone cannot force the next cap, even with every shifted reading. Give each site of a four-dimensional torus four bits indexed by the axes. For every positive bond in direction $j$ use the matrix element of the symmetric reset matrix $A$ between the two endpoint bits indexed by $j$, with diagonal $(1+\rho)/2$ and off-diagonal $(1-\rho)/2$, $0<\rho<1$. Simultaneous axis and species permutations preserve the model, as do coordinate reflections. All the ordinary and shifted partition comparisons by reorientation are exact.

In any time reading the spatial species give a rank-one factor, since each row's weight splits between its two neighboring transfers. Its top vector is translation invariant. The remaining transfer is $A^{\otimes V_i}$ for $V_i=8^i V_0$ and $V_0=(2t)^3$. Every nonidentity product of long half shifts consists of $V_i/2$ disjoint swaps on the sites. Hence for $z=\rho^t$,
$$
 Z_{B_i}(t)=(1+z)^{V_i},\qquad
 d_{B_i}(t)=\sqrt{P_{B_i}(t)}
      =\left(\frac{1+z^2}{(1+z)^2}\right)^{V_i/2}.
$$
Here $d$ is for any of those nonidentity shifts, using $\operatorname{Tr}[\operatorname{swap}(A^t\otimes A^t)]=\operatorname{Tr} A^{2t}$. In particular all nonzero joint labels on a given box have exactly equal probability. Set $m=t$, $z=c/V_0$ on the whole comparison. Then $P_{B_0}(t)\to e^{-2c}$, $p_i\to(1-e^{-8^i c})/2$ and $u_{B_i}(M)\to0$. The physical gap is $\log(V_0/c)$, tending to infinity. For $c=1/10,1/50,1/250$ respectively, the base and all preceding caps hold eventually but cap one, two, three respectively fails. Indeed $e^{-a}\ge 1-a$ suffices at all earlier tests, and $e^{-a}\le(1+a)^{-1}$ suffices at each failure. This isolates the missing amplitude estimate even in a local system. The example is a spin model and makes no assertion of a Wilson counterexample.

### The common value can obstruct the test on actual Wilson boxes

Take an even Wilson cube of side $s$ with $4\mid s$, all three half translations and an even time $B\ge4$. In this paragraph allow $s/B$ to vary. With $r,\psi,D_*$ as in [SC262 (2)](cover262.md), suppose $\beta$ is sufficiently large and $s\ge 8D_*$. For **every** parity label $v$ one has
$$
       |\pi_v-1/8|\le (7/8)\exp(-c s^3\psi).                         \tag{8}
$$
Indeed every nonidentity product of the three half shifts has maximum displacement $s/2$. Bound all seven translated traces by SC262 and invert the eight characters **on one thermal law**. In this geometry the first bound of SC262 (2) needs no packing. In SC262 (1) choose one shifted axis as the new time. The other indicated half shifts remain in the crossed closure, so the same single-bond comparison gives the identical $12\beta B s^2$ error since the new spatial half weight is invariant under that entire translation. Apply HD210b as there.

Thus even the actual amplitude score for $111$ approaches $1/8$ and exceeds $.08115$ at $s\asymp m$, $\beta\asymp\log m$ through $B\le(\alpha/C_1)r\log s$, $0<\alpha<1$ fixed, even as **all** nonzero-label differences are exponentially small. This uses fully integrated arcs. It rules out using near equality of labels alone as evidence for their smallness. It makes no assertion that the ratio $s=16B$ of (1) lies in this range, or that this failure persists at a fixed positive physical time. The next estimate must suppress their common value as the time increases to that scale.

**Decision.** Test the common size of the nonzero momentum labels on the UV235 tuning. Equations (3)–(5) constrain their differences even before bounding the current box's odd weight. The base, the odd caps on that tuning, interacting total match, simple vacuum and physical edge remain open.
