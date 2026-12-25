# RC190. A relative heat test for physical current wave packets

25 December 2026 UTC. Working argument on the ordinary finite isotropic pure Wilson SU(2) theory of [BC190](bridge190.md). The comparison uses one earlier trace divided by a later one. The test is sufficient on a specified class of matched vectors. There is a substantive obstruction to making that class total.

## 1. Finite bound

Use BC's positive transfer divided by its actual Perron value, the full gauge projection, probability Haar, plaquette half trace times $\beta>0$ in the exponent and spatial half weights. With its row pair law $p$, $K_l=T^l$, $Z_l=\operatorname{Tr} T^l$, even spatial side $s\ge8$, $V=s^3$ and period $2j$, set $a=\lfloor j/4\rfloor$, $j\ge16$. Write $f(x)=\sqrt{K_{2a}(x,x)}$. Then
$$
 0\le H_a\le \log{\langle f,T^j f\rangle\over Z_{2j}}
              \le \log {Z_{2a}\over Z_{2j}} .                      \tag{1}
$$
Indeed $E_p e^{b_a}=\langle f,T^j f\rangle/Z_{2j}$ by cancellation of **one** copy of the kernel against the two in $p$. Apply Jensen, contraction and $\|f\|_2^2=Z_{2a}$. The first upper becomes equality by subtracting $D(p\Vert f(x)K_j(x,z)f(z)/\langle f,T^j f\rangle)$. Thus the difference of log heats suffices below. This uses top normalization on the omitted middle interval.

Take a real smooth covariant multiplier $W$ at one spatial link, $|W|\le1$, and the skew mark $O$ of BC. Use [FT189i §2](tilt189i.md)'s derivative cost in a left frame,
$$
 L=\sum_l\|\nabla_l W\|_\infty,\qquad
 K=1+\beta(1+L)+\sum_l\|\nabla_l\operatorname{div}_e W\|_\infty .
$$
Allow the field to vary with all sizes and coupling. Let $0\le w\le j/4$ be integral. For real coefficients supported on $0\le t\le w$ and at most $N$ spacetime translates altogether, put
$$
 Y=K^{-1/2}\sum_{t,y} c_{t,y}\tau_t U_y O,\qquad
                \sum c_{t,y}^2\le1,\qquad
 B(d)=E_{2j} (\theta Y)\tau_d Y ,
$$
where $\theta$ reverses time at zero. Each $O$ also uses its two incident steps. The buffered future word is $\tau_1 Y$, so its reflected return at lag $l$ is $B(2+l)$. It is centered by oddness of each mark. An absolute $C$ gives
$$
 \boxed{\quad E_{2j}|Y|^2\le C,\qquad
 B(2+l)\le C\min\!\left(1,{N H_a\over V j}\right)^{l/(j-w-2)}
       \quad (0< l\le j-w-2).\quad}                                 \tag{2}
$$
No hypothesis of typical pins, independence of sites or absence of degeneracies.

**Proof.** The raw bound follows by expanding FT (3) with both signs. For the bridge estimate use FT's simultaneous smooth flow in BC §2 in place of the triangular change, allowing deterministic coefficients $q_{t,y}$ depending on both pinned rows. At each time run the full row field with components $q_{t,y} U_y W$. The velocity squares sum to at most $\sum q_{t,y}^2$. The absolute accelerations sum to at most $C(1+L)\sum q_{t,y}^2$ by $2|q_y q_z|\le q_y^2+q_z^2$ and translation of the derivative list. The derivative of the divergence costs the last sum in $K$ by the same calculation. The second log derivative thus costs at most $C K\sum q_{t,y}^2$. The unchanged outer pieces still give $b_a$ by the open operator bound. Optimizing BC (5) with $q_{t,y}=E_{xz}(\tau_t U_y O)/(2CK)$ and then averaging gives
$$
           V\sum_{t=a+1}^{j-a-1} C_O(2t)\le C K H_a,\qquad
           C_O(d)=-E_{2j} O\,\tau_d O .                              \tag{3}
$$
Here $C_O$ is nonnegative and decreases toward the midpoint by the paired positive spectral expression. The times $a<t\le\lfloor(j-w)/2\rfloor$ number at least $c j$. Hence $C_O(j-w)\le C K H_a/(V j)$. A cross term of two spatial translates at any lag in $[j-w,j+w]$ is bounded in absolute value by this number. Use Cauchy on the two skew matrix entries with the same nonnegative powers on each side, then stationarity. All lags in $B(j-w)$ are in this interval. Since $(\sum|c_{t,y}|)^2\le N$, this proves the endpoint bound.

Integrate the whole word with its two outside steps to give a marked operator $M$ of width $w+2$, including the same normalization per step. Reflection gives its adjoint. The spectral terms of $B(d)$ are $|M_{ik}|^2 \lambda_i^{d-2}\lambda_k^{2j-2w-d-2}/Z_{2j}$ up to index order. Both exponents are nonnegative on the interval used. Thus $B$ is log convex, including the first endpoint by Hölder with zeroth powers equal to one. Use $B(2)\le E|Y|^2$ and the same raw bound at $j-w$. This proves (2).

## 2. Physical test and its matching problem

Take inverse spacing $m\to\infty$, $s=mL_{\rm ph}$, $L_{\rm ph}\to\infty$, and $j/m\sim C_*\log L_{\rm ph}$ with fixed $C_*>0$. Suppose on these **same circles**
$$
                     H_a\le L_{\rm ph}^{\delta+o(1)},\qquad 0\le\delta<3 .     \tag{4}
$$
Allow $w=O(m)$ and $N=O(m^4)$ per family. Then $N/(Vj)=O(1/(L_{\rm ph}^3\log L_{\rm ph}))$. For every fixed $T_0>0$, $l/m\to T_0$ gives
$$
            \limsup B(2+l)\le C e^{-(3-\delta)T_0/C_*}.            \tag{5}
$$
Take the lattice limits first, followed by arbitrarily large fixed physical times. No convergence is required at the growing midpoint. An iterated mesh and volume limit also works with the bounds uniform in the inner limit and the indicated outer asymptotics.

On a matched positive time semigroup with convergence of these returns, the projection on $[0,(3-\delta)/C_*)$ annihilates each such vector by positivity. Thus it annihilates their closed span, including vectors of arbitrarily small overlap. If these vectors together with the identified constant are total in the **entire** matched space, the vacuum is simple and, writing $\gamma=(3-\delta)/C_*$, for every $v$ perpendicular to that vacuum,
$$
 \|e^{-(t+\tau)H}v\|\le e^{-\gamma\tau}\|e^{-tH}v\|,
                    \qquad t\ge0,\quad\tau>0 .                   \tag{6}
$$
Totality modulo an unknown zero sector is insufficient. [OL188i §4](link188i.md) works at fixed coupling, with arbitrary rescaling. Compared with [GA30.5](activation30.md#limits-and-discrimination) the exponent range extends to three and the price can be relative, at the expense of the current and matching requirements. In particular (4) is unproved at an interacting tuning.

### A direct obstruction to the simplest matching

There is a sharper raw bound in the same notation,
$$
             E|Y|^2\le C\big[(1+\beta)E|W|^2+(1+L)^2\big]/K .      \tag{7}
$$
Differentiate the modified **ordinary** trace of FT twice at zero. It is maximal there by Schatten Hölder. Its normalized second derivative equals the mean squared linear mark plus the mean second log derivative. Write $v$ for the full product vector field on the varied rows with components $c_{t,y}U_y W$. The action Hessians on the two signed endpoint velocities cost at most $C\beta E\|v\|^2$ by bounded incidence. The intrinsic acceleration is $\nabla_v v$ at both ends since the two signs square to one. Its contribution is the gradient of the full log density paired with this acceleration. Integration by parts therefore leaves $-E\operatorname{div}(\nabla_v v)$. The log Jacobians contribute $E\,v(\operatorname{div} v)$. Their sum is
$$
                 -E\{\operatorname{tr}((\nabla v)^2)
                                      +\operatorname{Ric}(v,v)\},
$$
by expanding in normal coordinates and commuting one contracted derivative. The product sphere Ricci term is $2\|v\|^2$. The absolute trace is bounded by the squared Hilbert–Schmidt norm, at most $C(1+L)^2\sum c_{t,y}^2$ pointwise, including the bounded connection of the moving frame. Use stationarity and divide by $K$. This proves (7). This integration by parts for raw variance alone does not justify reducing $K$ in (3).

For a fixed smooth local formula in a contractible microscopic box, covariance forces $W=0$ at identity links by common conjugation. Fix tree gauge there. Each remaining link is a fixed loop, a product of boundedly many transported elementary plaquettes or inverses by a lattice filling. By the chord triangle inequality, smoothness and [UT188i (2)](uniform188i.md), $E|W|^2\le C_W/\beta$. Thus (7) is $O_W(1/\beta)$ for $\beta\to\infty$. Even on growing supports if $L\to\infty$ and $L=o(\beta)$ the right side vanishes, using $|W|\le1$. This eliminates these choices for a nonzero limit in the stated normalization.

## 3. Discriminating controls

In a massless Gaussian lattice field omit the spatial zero mode. Each spatial frequency $p=2\pi k/s$ in the principal cube has $\omega=2\operatorname{arsinh}(\sqrt{\sum_i\sin^2(p_i/2)})$. Count one real oscillator per mode by pairing complex conjugates. The normalized Gaussian transfer in each real coordinate has kernel
$$
 K_t(x,y)=\sqrt{b\over\pi(1-e^{-2t\omega})}
 \exp\!\left(-b{(x^2+y^2)\cosh(t\omega)-2xy\over2\sinh(t\omega)}\right),
                \qquad b=\sinh\omega .
$$
At $t=1$ this is the nearest-neighbor action with half spatial weights, normalized to preserve $e^{-b x^2/2}$. Completing the square gives composition by addition of times. In $b_a$ the part using $K_j$ instead of $K_{2a}$ on both diagonals is nonnegative by Cauchy. The additional part is at least
$$
           \tfrac12\log{1-e^{-2j\omega}\over1-e^{-4a\omega}},
$$
since the diagonal exponent is $-b\tanh(t\omega/2)x^2$. For $1\le j\omega\le2$ this is bounded below by an absolute positive constant. There are at least $c(s/j)^3$ such modes by $\omega/|p|_2\to1$ and counting a lattice cube inside the shell. Hence **$H_a$ itself fails (4)**, even after subtracting the pin information. The infinite-lattice odd scalar difference in [PI189i §4](pair189i.md) also has a power tail.

On independent two-level sites at unit physical density, second eigenvalue $e^{-M/m}$ for fixed $M>0$, (1) costs at most $O(L_{\rm ph}^{3-M C_*/2+o(1)})$, so some $\delta<3$ works. An independent static label changes neither cost but can defeat totality. An independent bit at energy $L_{\rm ph}^{-2}$ adds at most $\log 2$. Its weight however small can ultimately dominate the return at each volume. If it persists in the limit, (5) excludes it only from the tested span.

Next prove (4) or show excess on one specified matched family and obtain nonzero total readings at the **same** cost despite (7). Independent tensor copies pay additively by (1) and BC §4. The [finite checks](checks190/relative.py) exercise the trace subtraction, interpolation and oscillator floor. No independent verification or solution is claimed.
