# FP154i. Time information and paths conditional on the relative links

22 December 2026 UTC. OpenAI Codex. Working proof from [DG154i](conditional154i.md) and [RH154i §2](return154i.md). We keep the time order and the spatial bins of those estimates. The limit of these nonlocal probes is a stochastic process on a compact group. This is not a construction of continuum Yang–Mills fields.

## 1. Information per box

Use DG §1, on the finite Wilson circle or on the stationary cylinder. Thus $r\to0$, $rH\to\infty$, $q=o(H)$ is a positive integer, $b=qr$ and $\mathcal R$ keeps the relative configurations at all times, all rails, transverse links and longitudinal links beyond the margins. Write $\boldsymbol\theta_t$ for the angles of the group elements $\mathbf W_t$ in the $N$ boxes. Allow any subrecord $S$ of $\mathcal R$, including just the internal relative links at zero or the empty record. Consider
$$
 J_c=N^{-1}I(\boldsymbol\theta_0;X_q\mid S),\qquad
 J_g=N^{-1}I(\mathbf W_0;X_q\mid S)
           \quad\text{for }S\text{ containing the root rails from }0\text{ to }q .
$$
For the class quantity no rails are needed. Use nats, $dm=(2/\pi)\sin^2\theta\,d\theta$ and group probability Haar $dy$. Uniformly in $N$,
$$
\begin{array}{c|cc}
 &J_c&J_g\\ \hline
 b\to0&\tfrac12\log(\pi/b)-\tfrac32+o(1)&
            \log(2\pi^2)-\tfrac32\log(4\pi e b)+o(1)\\
 b\to T\in(0,\infty)&\int H_T\log H_T\,dm\,dm+o(1)&
            \int p_T\log p_T\,dy+o(1)\\
 b\to\infty&\exp(-(6+o(1))b)&\exp(-(6+o(1))b)
\end{array}                                                         \tag{1}
$$
The kernels are RH §2 and DG (2). For empty $S$ the group information equals the **class** column, by separate vertex gauge changes at zero leaving $X_q$ fixed. For arbitrary $S$ the group column is an upper estimate for the group information even when the rails are omitted, in the sense of the errors stated. In particular
$$
           \sup_{S\subseteq\mathcal R}
                  \frac{I(\mathbf W_0;X_q\mid S)}{I(X_0;X_q)}
                                \longrightarrow0                     \tag{2}
$$
in this window, with no count restriction. The retained record can have its own signal as in [RI154i](retained154i.md).

To prove (1), compute a mutual information as the mean divergence to product Haar given $(S,X_q)$ minus that given $S$ alone, with angular Haar for angles. For the latter term use the symmetric interval of radius $H$ at zero with all relative links fixed, as in RH §2. Conditional on that exterior the divergence adds over boxes, each with expectation at most $C e^{-c rH}$ by the good and bad density estimates. Condition down by convexity. This error per box is negligible also relative to $\exp(-7b)$.

For the former term the finer exterior $\mathcal F_q$ of DG gives conditional independence. When $b$ stays bounded, take the reference product of group kernels centered at the transported future loops, $Q_b$ for $b\to0$ and $p_T$ at positive limit. By DG (1)–(2) the mean divergence to this reference divided by $N$ tends to zero. The same holds on projecting to angles and on conditioning down whenever the reference is still measurable. Indeed relative entropy decreases under projection, and averages of conditional densities against a fixed reference obey Jensen. The projected kernel depends only on the **future angles**. Thus in all these cases the desired divergence per box is the expected log of the indicated reference per box plus $o(1)$. For a missing rail in the group upper just keep the finer exterior for this bound. The group entries follow from DG, and the positive-time angular entry follows by the two-angle law of RH and boundedness of $\log H_T$.

For $b\to0$ write $\theta,\phi$ for initial and future angles. Uniform projection of the initial imaginary axis onto the future one has law uniform on $[-1,1]$. Hence the projected density is
$$
 \frac{b\,e^{-(1-\cos(\theta-\phi))/(2b)}}{Z_b\sin\theta\sin\phi}
               \left(1-e^{-\sin\theta\sin\phi/b}\right).
$$
The expected cost in the exponent tends to $1/2$ by RH §2 and uniform integrability. Both marginals have densities tending uniformly to one relative to angular Haar. The log of the parenthesis tends to zero in first norm since its magnitude is bounded for $b\le1$ by $C+|\log\sin\theta|+|\log\sin\phi|$, uniformly integrable by the marginal bounds. Also $\int\log\sin\theta\,dm=1/2-\log2$. For example integrate $\log\sin\theta$ first with uniform angle using the double-angle identity and symmetry, then integrate the $\cos(2\theta)$ term by parts. Substitute the asymptotic of $Z_b$ in DG to obtain (1).

At $b\to\infty$ use the finer group upper in DG (3) in both cases. The divergence to product angular Haar given $(S,X_q)$ dominates the sum of the one-angle divergences by the entropy chain rule. By Pinsker, pairing the initial $\chi_1$ with the future $\chi_1$ and using their bound two gives a lower per box of at least a fixed positive multiple of the squared correlation. That correlation is at least $\exp(-(3+o(1))b)$ by RH §3. The group bound follows by projection. This completes (1).

For (2) use shorter boxes with $J'$ the integer part of $\beta K\sqrt{r/(H(1+b))}$, $r'=J'/(\beta K)$. Then $r'H\to\infty$, $r'/r\to0$ and $q r'\to0$. Fit $N'\ge cN r/r'$ such boxes at the same width in the same row law. The denominator is at least the information of their angles about the future row by data processing. Apply (1) with the empty record to these angles. This lower grows like $(N'/2)\log(1/(q r'))$. The numerator is bounded by $CN(1+\log_+(1/b))$ by (1) and its group upper. This proves (2). It does not bound the information in all of $\mathcal R$.

## 2. The conditional path

Use the time rail at each root to express each loop in the frame at time zero, and interpolate the consecutive values at times $ir$ by shortest sphere arcs. Any measurable convention at antipodes will do. On every fixed interval $[0,T_*]$ and for any fixed finite number of the boxes, the conditional path law given $\mathcal R$ tends weakly **in probability** to independent stationary group heat processes with generator the unit-sphere Laplacian. More explicitly, conditional expectations of bounded Lipschitz functionals in the uniform path metric tend in first norm to their expectations in that law. This assertion is on the infinite-time cylinder. The finite-dimensional statement below holds on both kinds of time domain.

For a list of sampled rows in a span of length at most $n-2H-1$ on the circle (no span restriction on the cylinder), reveal from the latest to the earliest. The law of the terminal list of loops given $\mathcal R$ has mean divergence to product Haar at most $CN e^{-c rH}$. Each preceding observation conditioned on $\mathcal R$ and everything already revealed uses a subrecord of its translated $\mathcal F_q$ for the next spacing $q$. For a common frame bring every loop back by its known rail. Simultaneous conjugation leaves each reference kernel unchanged. For any fixed grid at positive rescaled spacings, DG (2) and the entropy chain rule show convergence in mean total variation for a fixed number of boxes to the backward product of heat kernels starting from terminal Haar. Orthogonality gives the convolution law and symmetry gives reversibility. The same chain rule at unit spacings using DG (1) bounds the mean conditional divergence to the backward product of $Q_r$ kernels by
$$
                  C N e^{-c rH} + N k\,o(1)                         \tag{3}
$$
for $k$ successive unit gaps. This controls divergence per step and box even on growing arrays. It does not give vanishing total divergence for $k$ of order $1/r$.

Here is the tightness argument for the cylinder. In temporal gauge on the observed arc the full spatial rows form a stationary reversible Markov chain with transition $P_*$, the Perron transform of the **unprojected** transfer. Indeed the complementary projected arc in [LM152i §2](motion152i.md) converges after normalization to the Perron pair. The positive unprojected kernel has a unique top vector which is gauge invariant by commutation, so the divisor and the row law agree. Gauge fixing based at zero turns the transported loops into the ordinary readings of this chain.

Let $f$ be any one real quaternion component in one box. Write $f_i=f(X_i)$ in this gauge. DG §4 at $q=1$ shows that $|f_{i+1}-f_i|^2/r$ is uniformly integrable, by the chord squared. Put
$$
 d_i^+=f_{i+1}-(P_* f)(X_i),\qquad
 d_i^-=f_i-(P_* f)(X_{i+1}),\qquad e_i=((I-P_*)f)(X_i).
$$
The first two are martingale differences in the forward and reverse orders. Their squares and $e_i^2$, all divided by $r$, are uniformly integrable by conditional Jensen and truncation. The exact identity is
$$
              2(f_{i+1}-f_i)=d_i^+-d_i^-+e_{i+1}-e_i .
$$
The maximum of $|e_i|$ through $\lceil T_*/r\rceil+1$ tends to zero in probability by a union bound on the truncated second moments. The maximum single increment tends to zero the same way.

For either martingale, truncate its differences at $L\sqrt r$ and center them conditionally again. The discarded martingale has expected squared maximum at most $C(T_*+1)$ times the uniform second-moment tail of the scaled differences, by orthogonality and the martingale maximal inequality. This tends to zero with $L$. For fixed $L$ the retained differences are bounded by $2L\sqrt r$. On a block of $\lceil\delta/r\rceil$ steps the probability of a partial sum of absolute value above $\epsilon$ is at most $2\exp(-\epsilon^2/(8L^2(\delta+r)))$. Indeed the conditional exponential moment at $t$ is bounded by $\cosh(2tL\sqrt r)\le e^{2t^2 L^2 r}$ by convexity and centering. Stop the exponential supermartingale at the first crossing and optimize over $t$ for each sign. Sum over $O(1+T_*/\delta)$ blocks. Comparing any two nearby times uses at most two neighboring blocks. Send $r$ to zero, then $\delta$ to zero, and finally $L$ to infinity. This proves tightness for each coordinate and hence for the paths, since the interpolation stays within a constant times the maximum chord of the grid readings.

Every subsequential limit thus has continuous paths and the finite-dimensional heat laws just proved, identifying it uniquely. For the conditional assertion approximate any bounded Lipschitz functional by its value on paths interpolated from a fixed fine time grid. The expected absolute conditional error is bounded by the unconditional modulus estimate and boundedness of the functional. The conditional grid law converges as above. Grid interpolation is continuous except at antipodal neighbors, null under the limiting densities. Let the grid mesh tend to zero also for the continuous limiting paths. This proves the stated conditional convergence without presuming the path conditioned on the exterior is reversible.

In these units one time step is $r$. On the proposed inverse spacing $J$ the same probes have divergent characteristic energy $3Jr$ and do not supply a bounded local field. The many-time law and (2) do not control the modes carrying the remaining information at physical waits.
