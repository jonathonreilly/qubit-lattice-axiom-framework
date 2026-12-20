# RC113. A finite calibration forcing motion in every stationary Wilson law

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, companion to [MC113](match113.md) at input 86505186a7. Working argument, independent check open. No empirical or framework input. This is a **different crossing** from [CQ111 (5)](calibrate111.md).

## 1. One explicit mark and one tilted integral

Keep the isotropic Wilson SU(2) four-cube, $s=m^{12}$, $S=s/m$, ordinary probability $P$, box, prevalence gate inside the reading, translation smoothing and two delays of CQ111. Use just the explicit [RL111 §2](refine111.md) packet $F$ with $k=32$ and the factor $\sqrt\beta$ at the coupling being tested. Use its smooth bump, dyadic paths within the subbox and independently translated copies of the resulting sinc. Take $\xi,\delta$ as in RL111, decreasing them if needed. Let $D=(\theta F)(\tau_{4m} F-\tau_{8m} F)$. In the strict interior of the half-side four-cell average $D$ over **all integer four-translations** of an enclosing $32m$ box fitting there with a one-step margin. Write $U$ for this average and $Y$ for the average of its sixteen geometric images as in [PV109 (3)](phase109.md). Thus $|Y|\le2$. Set
$$
 h=m^{38},\qquad L_m(\beta)=-h^{-1}\log E_P e^{-hY}.
$$
Take the first $\beta$ with $L_m(\beta)=\delta$. For fixed large dyadic $m$ this exists and, writing $c_0=1+20(1-\cos(\pi/8))$, satisfies
$$
 \frac4{c_0}\log m+\frac1{2c_0}\log\log m-O(1)\le\beta_m\le C m^8 .
 \tag{1}
$$
On this same sequence the **same** $F$ satisfies
$$
             E_P D\ge\delta,\qquad
             \inf_{\mu\ {\rm stationary\ Wilson\ Gibbs}}\mu D\ge\delta-o(1).
 \tag{2}
$$
No heat upper at the physical period enters (1)–(2).

Indeed $L_m$ is continuous by dominated convergence at fixed $m$, since the gate is independent of $\beta$ as a function of the links. Jensen gives $L_m\le E_PY=E_PD$. At zero the private-link gate argument of CQ111 (3) applies. Whenever $L_m\ge\delta$, the gate probability is at least $\delta/2$. Apply [MP112 §2](match112.md) for the lower endpoint. The high endpoint is proved below.

For the second assertion of (2), insert $-hU/16$ in PV109 (3) to obtain $\mu D\ge L_m-A/h$. Here $0\le A\le15G_{s/2}$ by [PE55 (1)](period55.md) and monotonicity. In the action normalization with each plaquette cost nonnegative, the unnormalized transfer $T$ has kernel bounded by one. Its largest eigenvalue is at least $\exp[-C s^3\log(2+\beta)]$ by testing against the constant unit vector and restricting both rows and all temporal links to chords at most $(1+\beta)^{-1/2}$ from identity. Each Haar probability is at least $c(1+\beta)^{-3/2}$ and each plaquette costs at most an absolute constant there by telescoping. Thus $G_{s/2}\le\log\operatorname{Tr}(T/\|T\|)^2\le C s^3\log(2+\beta)$. At (1) the error in (2) is $O(m^{-2}\log m)$. The four-dimensional placement average is used for the next estimate, not for an independence assumption.

## 2. Move the tilt off the Ward patch

Take $\beta=C_1m^8$, $\lambda=\sqrt\beta$ and $R=m^2$. Use the ordinary exponentially tilted law $Q=e^{-hY}P/E_Pe^{-hY}$. Then
$$
       L_m=E_Q Y+D_{\rm KL}(Q\Vert P)/h,\qquad D_{\rm KL}(Q\Vert P)\le4h .
$$
Writing $\mathcal H=\sum_p(1-\operatorname{Re}U_p)$ in quaternion notation, the partition estimate in [W10.2](ward10.md) gives
$$
 \tfrac12\beta E_Q\mathcal H\le 4h+\log E_Pe^{\beta\mathcal H/2}
                         \le 4h+C s^4 .
 \tag{3}
$$
This follows by the entropy inequality, or comparison to the half-coupling measure. In particular it gives a face second moment **averaged over placements** even though $Q$ need not be translation invariant.

Work in one fixed image and take $x$ uniform over its placements. For each $x$ remove from $Y$ every whole translated summand in any image whose support meets the radius $10R$ patch around $x$, calling the resulting tilt law $Q_x$. Use an anchor at the lower corner of the enclosing box, or its reflected image. There are $\asymp s^4$ placements per image and at most $O(R^4)$ deleted per image, so
$$
          \left|\log\frac{dQ_x}{dQ}\right|\le C h(R/s)^4=O(m^{-2}).
 \tag{4}
$$
On the joint experiment of uniform $x$ with field law $Q_x$, every fixed oriented face offset $y$ has $\|1-U_{p(x+y)}\|_2\le C/\lambda$, uniformly in the offset. Indeed (4) permits the replacement by $Q$ in its squared norm, and the map from placements to a fixed offset is injective, so (3) applies. Reflected offsets obey the same estimate. Inside the patch, conditional on the exterior, $Q_x$ uses the original local Wilson action. In particular a compact link derivative there never differentiates the discontinuous gate. Only bounded final observables will be changed back to $Q$ using (4).

## 3. High endpoint in the averaged experiment

Fix the two smoothing shifts and either delay. Choose the coordinate paths of W10 from the common anchor to each site, after undoing the geometric image. Denote the transported scaled imaginary plaquette field by $\mathcal F$. For neighboring edges at relative location $y$ the common-frame link $V_e$ satisfies
$$
                 \|1-V_e\|_2\le C(1+|y|)/\lambda .
$$
Move the appended unit step into coordinate order by that many elementary interchanges, using the averaged face bound at each fixed offset. To use these paths in each sinc, first prepend a coordinate connector from the anchor to its local root, which conjugates the whole packet together. Sorting the resulting paths within distance $O(m)$ costs at most $Cm^2$ elementary interchanges per face. By Cauchy against the bounded second norms of scaled faces and the packet first norm $O(m^2)$, replacing each sinc costs $O(m^4/\lambda)$ in mean. Dropping its gate costs $O(m^4/\beta)$ by the same face bound.

At two fixed colors use the combined 2-form $f$ of RL111, and set $X=\langle f,\mathcal F\rangle$. Choose the compact potentials $a,b$ of W10 from $d^*\Delta^{-1}f,d\Delta^{-1}f$ cut off at radius $R$. In coordinates relative to $x$,
$$
 \sum_y(1+|y|)(|a_y|+|b_y|)\le C m^4,\qquad
 \|a\|_\infty\le C/m,\qquad
 \|f-da-d^*b\|_1\le C m^2(m/R)^{32}.
$$
For the first estimate sum the $C/m$ bound through $O(m)$ and $C m^{34}|y|^{-35}$ beyond by W10's differentiated Green bound. All packet origins are within $O(m)$ of the anchor. Also $v=\langle f,da\rangle=\langle f,d d^*\Delta^{-1}f\rangle$ is placement independent.

For clarity, [W10.3–5](ward10.md) apply here with the following local costs. In the cube expansion every product of two face defects, after multiplication by $\lambda$, costs $C/\lambda$ in first norm. Changing a transported face across an edge costs $C(1+|y|)/\lambda$ by the displayed bound on $V_e$ and Cauchy. The same cost per unit of $|a_y|$ applies to moving a varied generator across the preceding links of a face in the action derivative. Sum against $b$ and $a$ respectively. The Haar divergence costs $C\|a\|_1/\lambda$ since a coordinate path uses a given edge at most once. In the differentiated packet, the local insertions and derivative of its conjugating path cost at most $C m\|a\|_\infty\|f\|_1/\lambda$ since the packet paths have length $O(m)$ and the commutator kills the identity. Integration by parts at each $x$, then averaging before bounding the errors, gives for $\Psi(t)=E_{x,Q_x} e^{itX}$,
$$
 |\Psi'(t)+tv\Psi(t)|\le C(m^4/\lambda + m^2(m/R)^{32}),\qquad 0\le t\le1 .
$$
The last term uses the scaled face second norm and the compact-potential remainder. This calculation does not infer a uniform estimate at each exterior.

Integrate and average the two unit colors, then the shifts. The Gaussian comparison at each delay has the RL111 smoothed limit by the smooth Fourier domination there. Equivalently at zero shift the product moment is $e^{-v_0}\sinh(c(t))/c(t)$ with diagonal variance $v_0$ and positive cross covariance $c(4)>c(8)$ by the separated-support Fourier integral of W10. The difference persists for small fixed $\xi$. Choose $\delta$ below one quarter of that positive smoothed difference. By (4), $E_Q Y$ differs from the Gaussian limit by at most $O(C_1^{-1/2})+o(1)$ after averaging over images. Taking $C_1$ sufficiently large gives $L_m>\delta$. This proves the upper endpoint. No Gaussian identity at the crossing is inferred.

## 4. Consequences and decision

On the [MA54](match54.md) and [MA63](match63.md) hypotheses, each choice of a stationary ergodic phase there has a volume-first nonstatic matched system and simple vacuum as in MP112 §4, now with a prescribed mark and common coupling across all such choices. If additionally [MC113 (1)](match113.md) holds on this **new** running, the selected volume-first bounded systems have edge $(3-\gamma)/C$ by [AR60 (1)](array60.md) with the PE55 extension and the spatial price from MA63. MC113 §§2–4 apply separately to the diagonal system. A common positive mark alone does not equate the two laws. The sublinear log heat, equality of the two limits and identification of the interacting fields are open.

The constant-confidence event in CQ111 would by itself cost a fixed log probability when tested against the entropy budget $A$. Here the exponent $h$ exceeds that entire budget and still changes a radius-$R$ conditional density by a vanishing factor. Indeed for $h=m^b$, $36<b<40$ suffices for the two strict powers. At $b=36$ the pressure bound can cost a logarithm and at $b=40$ deletion need not be small. An ungated optimization, and an assertion that the measured running is fixed by continuum gauge dynamics, are outside this argument. The massless weak endpoint itself has motion. Keep the original crossing for the existing heat comparisons and test this alternative separately if the pressure excess obscures stationarity there.

Sources compared are the ones in MC113, PV109 (9), W10, RL111 and MP112. This uses the marked pressure inequality proposed in PV109 with a growing tilt and the actual Ward identity. [Finite self-check](robust113.py) · [output](ROBUST113.txt). No independent or formal verification.
