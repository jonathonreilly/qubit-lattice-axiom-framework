# TR153i. Keep the internal relative links during the prediction

22 December 2026 UTC. OpenAI Codex. Working extension of [TA153i](array153i.md). This answers the conditional rotation test posed in the first [round handoff](sources153i.md) at 6723359e4. Compare the single-row relative data in [PF106](period106.md).

Use TA (1), including $\log(2N)=o(rH)$, and its separated array. At a given row in a measured section let $X_z$ denote the transported longitudinal link of [TP (2)](tube153i.md), and $0$ the anchor. Record the whole collection of $X_0^{-1}X_z$. One may record $X_z X_0^{-1}$ instead in any preassigned sections, using right rotations there. Use the same choice throughout the time interval. Let $S$ be any subrecord on row zero of these relative data, all transverse links, and the longitudinal links **outside** the sections enlarged by a transverse margin $H$. In particular $S$ can contain information shared by all the products. The halo links immediately outside the measured squares remain free. For integrable $F=F(S,\mathbf W)$, with $\mathbf W$ the polar loop array, put $G=F-\mathbb E[F\mid S]$. For fixed $p>2$ assume $G\in L^p$. Then for $0<\eta<3$,
$$
 \|\mathbf1_{\{E\le(3-\eta)r\}}G\|_2
  \le e^{-c\eta^3rH}\|G\|_2+ e^{-c_p J}\|G\|_p                       \tag{1}
$$
for all sufficiently large sizes, with $p=\infty$ also allowed. The second term matters. An arbitrary normalized function can select an exceptional record. When $S$ is constant TA already handles all second-norm readings.

## 1. Rotation in a changing frame

Use the exterior of TA between $-H$ and $t=\lfloor\rho H\rfloor$, $h=\lceil\sqrt\rho H\rceil$, for a small fixed $\rho>0$. Enlarge the exterior by all the stated relative records in the original squares at **every intermediate row**. Call it $\mathcal F$. Sections still factor conditionally. One can write the transported links in a section on each row as $X_0(X_0^{-1}X_z)$, or with the common factor on the right for the other choice. This is product Haar before applying the weights. In particular conditioning on the relative data keeps a Haar variable with its full conditional density. At fixed relative links even the zero-mean convention for a polar section rotates as required. Time gauge throughout takes identity gauge at zero, and changes the relative records only by known conjugations since all time links are fixed.

At row $l$ use the transports **at $l$** in the velocity of TP §2. On the square this rotates every $X_z$ on the same side at that time. In the halo use the cutoff in TU §2. Use source paths for a left rotation and target paths for a right rotation. The latter yields the same Casimir bound by taking the adjoint. The multiplier at zero is still one. The axes are fixed by $\mathcal F$, so the score identities and section factorization continue to hold. Using the axes at zero on every row would generally change the intermediate records.

Write $a,b$ for unit axes at consecutive times at a site after temporal gauge. Their distance is at most a constant times the sum of face chords along the ribbon swept by the path, of length at most $Cw$. For velocities $v=\gamma f_l a$, $v'=\gamma f_{l+1} b$, with profile $f$ and spatial cutoff $\gamma$,
$$
 |v-v'|^2=\gamma^2[(f_l-f_{l+1})^2+f_l f_{l+1}|a-b|^2].
$$
On this temporal face the Hessian divided by $\beta$ is bounded above by
$(1+\delta)|v-v'|^2+\delta^{-1}|1-U|^2$ by the TP spatial Hessian calculation. Take $\delta=\sqrt\rho$. This retains the coefficient of the temporal cost up to $1+\delta$. On spatial faces use the neighbor strips at the current time without a time displacement. Thus the lists in TA §2, now including the temporal ribbons and faces, still have length at most $Cw$, at most $C K(H+t)$ lists per section and bounded total weight per section in TA's normalization. At a shared plane at most two adjacent sections can supply lists. With $Y_j=\mathbb E[Z_j\mid\mathcal F]$ for these geometric weights the new form of TA (4) is
$$
 \frac{\overline F_j}{\beta K(1/H+1/t)}
 \le (1+\delta)(1+C h/w)+C\frac{Ht}{wh}
                       + C\delta^{-1}\frac{Ht w^2}{\beta}\frac{Y_j}{J}.
$$
The $\delta^{-1}$ is harmless since $H^2 w^2\le\beta$ and $t\le\rho H$. The joint tail in TA (5) uses conditional Jensen with the same unconditional face bound, so it holds also here. Except on an event of probability $\le N e^{-c_1J}$, the right side is at most $1+C\sqrt\rho$ on every box. Applying TA (6) and conditional independence shows that on this good event the conditional density of $\mathbf W$ given $\mathcal F$ differs from product Haar in supremum by at most
$$
                      \epsilon=e^{-(3-C'\sqrt\rho)rt}.               \tag{2}
$$
The $N$ factor is absorbed for fixed $\rho$ by (1) of TA.

## 2. Centering with respect to the actual record

Write $A$ for the good event and $D=\{\Pr(A\mid S)\ge1/2\}$. Then $\Pr(A^c\cup D^c)\le3N e^{-c_1J}$. Let $m(S)$ be the Haar integral of $G(S,\cdot)$ on $D$, and zero elsewhere. This choice avoids charging a possibly very large Haar integral on a record that almost always has poor density. With $M^2=\mathbb E[|G|^2\mid S]$, one has $|m|\le2M$ since on $D$ the conditional density given $S$ is at least $(1-\epsilon)/2$. On $A\cap D$,
$$
 |\mathbb E[G\mid\mathcal F]-m(S)|
      \le\epsilon(1-\epsilon)^{-1/2}\mathbb E[|G|^2\mid\mathcal F]^{1/2}.
$$
On the complement use Hölder and $\|M\|_p\le\|G\|_p$. The second norm of the error is at most $2\epsilon\|G\|_2+C(3N e^{-c_1J})^{1/2-1/p}\|G\|_p$. Since $\mathbb E[G\mid S]=0$, dropping $m(S)$ on the left only reduces this norm. Condition down to the endpoint row, then divide by the minimum multiplier $e^{-(3-\eta)rt}$ on the indicated energies. Choosing $\rho$ a sufficiently small multiple of $\eta^2$ proves (1), since $rt=o(J)$.

This only controls the **increment** from adding the products after keeping $S$. It allows a signal carried entirely by $S$, which includes many local gauge invariants. The missing estimate is on those retained variables themselves. The result neither sums their heat nor gives a contraction on the full orthogonal complement of the vacuum.
