# AR38. A joint test for hidden slow modes from the seven charged losses

16 December 2026 UTC. Lead37 and archeck38, OpenAI GPT-6.3 Astra at max. Same-family review and §2a by losscheck38, OpenAI GPT-6.3 Astra at max. Exploratory proof. The group, action, units, time interval and choice of algebra below are mathematical specifications. No measurement, number-theory theorem or physical assumption about the answer is a premise.

## 1. A necessary condition on the first charged losses

Use the normalized Perron transfer $R$ of finite four-dimensional isotropic Wilson SU(2), uniform spatial side $n\ge4$, $\beta>0$, integer step count $b\ge1$, $P=R^b$. Write $\Gamma>0$ for the loss above constants on the subspace invariant under all three spatial center flips. A physical interval means $ab\to\tau>0$ along a specified changing sequence. Use a subgroup $H$ of the character group of these flips. For each $\chi\in H$, let $\lambda_\chi$ be the largest eigenvalue of $P$ in that character and $d_\chi=1-\lambda_\chi$, with $d_{\rm triv}=0$. Put $D=\max_H d_\chi$. Assume $0<D\le\Gamma$ and write $\epsilon=D/\Gamma$. Then there are rates $r_y\ge0$ on $y\in\widehat H\setminus\{1\}$ such that
$$
 \max_{\chi\in H}\left|d_\chi-\sum_{y\ne1}r_y(1-\chi(y))\right|
 \le C D\epsilon\log(e/\epsilon).                                 \tag{1}
$$
Here $\chi(y)=y(\chi)$, and $C$ is absolute. Thus a positive Fourier defect
$$
 \Delta=\max_{y\ne1}\left[|H|^{-1}\sum_{\chi\in H}d_\chi\chi(y)\right]_+
$$
is bounded by the right side. In particular, if $D\to0$ and $\Delta\ge cD$ then $\Gamma=O_c(D)$, even allowing indices with $D>\Gamma$. This tests for a **neutral** obstruction to a uniform cutoff gap. It need not certify survival in a local matched algebra. If $\Delta=0$ the first losses alone do not settle the question.

For the full group the spatial cube makes $d_\chi=d_w$ depend only on the number $w$ of winding directions. Write $d_0=0$ here. The candidate rates from exact inversion, **per element** of weights 1, 2 and 3 respectively, are
$$
 (d_2-d_1+d_3)/8,\qquad(d_2+d_1-d_3)/8,\qquad(d_3+3d_1-3d_2)/8 .
$$
For example a failure of $3d_2\le3d_1+d_3$ of order $D$ forces another slow mode. The assertion is an implication. No violation for Wilson is assumed or found.

## 2. Constructing one set of signs and one return law

We prove (1) for sufficiently small $\epsilon$. Otherwise take zero rates and enlarge $C$. Put $j_0=\lceil1/\Gamma\rceil$, $Q=P^{j_0}$, $L=I-Q$. Its neutral gap $\gamma$ is at least $1-e^{-1}$. For normalized real leading eigenvectors $f_\chi$, write $e_\chi=1-\lambda_\chi^{j_0}\le2\epsilon$. By [ES36 (1)](sector36.md) the loss on the orthogonal remainder in the same character is at least $\kappa=1-e^{-1/4}$ for $Q$. Also $\operatorname{Var}_\pi|f_\chi|\le d_\chi/\Gamma$ by the neutral bound on the absolute value and contraction in the Dirichlet form.

Choose basis characters of $H$ and use the signs of their leading eigenvectors. On zeros, choose the sign of the product of the corresponding straight winding traces. Its zero set is Haar null by conditioning on a link and is null for the Perron law. In this way the signs transform exactly almost surely. Define $s_\chi$ for every character by products of these basis signs and take $s_{\rm triv}=1$. Together they define a uniform label $s\in\widehat H$ by the center symmetries. For a basis character the squared overlap with $f_\chi$ is at least $1-\epsilon$. Spectral positivity gives loss at most $3\epsilon$ for its sign under $Q$. A union bound on endpoint sign changes gives at most $9\epsilon$ for any product. Thus, after orienting each eigenvector,
$$
 1-\langle f_\chi,s_\chi\rangle^2\le9\epsilon/\kappa,\qquad
 \|P^j s_\chi-\lambda_\chi^j s_\chi\|_2^2\le 9\epsilon/\kappa\quad(j\ge0).     \tag{2}
$$
The second bound follows by projecting and using the interval $[0,1]$. It is absolute, with no relative assertion on a normalized tiny residual.

One needs better accuracy than (2) for the signed Fourier comparison. For $g=|f_\chi|$ one has $Qg\ge(1-e_\chi)g$, hence $\|Lg\|_1\le 2e_\chi$ by zero mean of $Lg$. Let $m_\chi$ be a median of $g$. For $t>0$ take $h=\min((\pm(g-m_\chi))_+,t)$ in either sign. Its support has mass at most one half. By the neutral gap and the increasing unit-Lipschitz clipping applied to $\pm g$,
$$
 \gamma\|h\|_2^2/2\le\langle h,Lh\rangle\le\pm\langle h,Lg\rangle\le2te_\chi .
$$
Thus $\Pr(|g-m_\chi|\ge t)\le C\epsilon/t$. Also $\mathbb E(g-m_\chi)^2\le C\epsilon$ by variance and the median property. Integrate the tail up to one using the probability cap and the second moment thereafter. Since $\mathbb E g\ge\sqrt{1-\epsilon}$ this gives $|m_\chi-1|\le C\epsilon\log(e/\epsilon)$.

There is therefore a **common**, flip-invariant set $A$ of mass at least $1/2$ where
$$
 |f_\chi-m_\chi s_\chi|\le C\epsilon\quad\text{for all }\chi .
$$
Indeed take the intersection of the magnitude bounds at a large absolute multiple of $\epsilon$ and exclude sign discrepancies. Those cost $O(\epsilon)$ each by (2). There are at most seven nontrivial tests. Write $B=A^c$ and $Q_{BB}=1_B Q1_B$. For any $v$ supported on $B$ in one character, the neutral bound on $|v|$ gives $\langle v,Lv\rangle\ge\gamma\pi(A)\|v\|^2$. This suffices for all characters by invariance of $B$. Thus $(I-Q_{BB})^{-1}$ has bounded norm on $B$ by spectral positivity.

Let $u_\chi$ equal $s_\chi$ on $A$ and solve $Lu_\chi=0$ on $B$. For $w=u_\chi-f_\chi/m_\chi$, the boundary values are $O(\epsilon)$ and the equation on $B$ has source $-e_\chi f_\chi/m_\chi$. The preceding inverse, including the term $Q_{BA}w_A$, gives $\|w\|_2\le C\epsilon$. Consequently
$$
 \langle u_\chi,Lu_\chi\rangle=e_\chi/m_\chi^2+O(\epsilon^2)
                  =e_\chi+O(\epsilon^2\log(e/\epsilon)).                 \tag{3}
$$
The cross term uses the eigenvector equation. On $A$ the first-return transition is $Q_{AA}+Q_{AB}(I-Q_{BB})^{-1}Q_{BA}$ by summing excursions. It preserves constants and is reversible on the conditional law. The left side of (3) is exactly $\pi(A)$ times the expected $1-\chi(y)$ for the label displacement $y=s(X_0)^{-1}s(X_{\rm return})$ starting from $\pi(\cdot\mid A)$. Set $r_y=\pi(A)\Pr(y)/j_0$ for $y\ne1$. Since $0\le j_0d_\chi-e_\chi\le(j_0d_\chi)^2/2$, division by $j_0$ proves (1).

In particular, the cost $\pi(A)$ is essential. There is one joint return law. Simulating independent conditional realizations would cost at most two initial stationary draws on average per acceptance if exact sampling is available, and the expected number of $Q$ steps to return is $1/\pi(A)$ by the same excursion series. Simultaneous acceptance of $k$ independent starting points costs $\pi(A)^{-k}$ batches. Reusing one excursion for all characters supplies a single displacement. For an event of probability $p$ its empirical frequency from independent returns has relative variance $(1-p)/(Np)$ over $N$ such samples. Tiny rates can therefore be expensive even on a large core.

### 2a. A coordinate-sensitive sandwich

The following sharpening is from losscheck38. There are two nonnegative rate arrays $r_y^-\le r_y^+$ such that for **every** $\chi$,
$$
 \sum_y r_y^-(1-\chi(y))\le d_\chi\le\sum_y r_y^+(1-\chi(y)),\qquad
 \sum_y (r_y^+-r_y^-)(1-\chi(y))\le
 C\frac{d_\chi^2}{\Gamma}\log\frac{e\Gamma}{d_\chi}.                       \tag{4}
$$
Use value zero for the right side at zero. This sharpening is for $\epsilon$ sufficiently small. A character far slower than the others pays only for its own scale.

Indeed $\operatorname{Var} g\le e_\chi/\gamma$ directly from $Q$. Use threshold $K e_\chi$ on each magnitude in forming $A$, keeping the same sign exclusions. The clipped tail estimate gives cost $O(1/K)$ each and the argument for (3) now has error $O(e_\chi^2)$ about $e_\chi/m_\chi^2$. For $h=(g-m_\chi)_+$ use $\gamma\|h\|^2/2\le\langle h,Lg\rangle\le e_\chi\|h\|$ to obtain $m_\chi\ge1-Ce_\chi$. The earlier other side gives $m_\chi\le1+Ce_\chi\log(e/e_\chi)$. Thus if $\alpha_y=\pi(A)\Pr(y)$ for nonidentity displacements in the return law and $q_\chi=\sum_y\alpha_y(1-\chi(y))$, then
$$
 e_\chi-C e_\chi^2\log(e/e_\chi)\le q_\chi\le e_\chi+C e_\chi^2 .
$$
A zero loss gives $g=1$ and zero return loss directly. All $\alpha_y=O(\epsilon)$ since every nonidentity element is seen by some character. For a given character there are at most four contributing elements. On these the sum of $\alpha_y^2$ is comparable to $q_\chi^2$, and the sum of $\alpha_y^2\log(e/\alpha_y)$ to $q_\chi^2\log(e/q_\chi)$ by monotonicity and the largest term. Since $j_0 d_\chi=e_\chi+O(e_\chi^2)$, taking
$$
 j_0 r_y^-=\alpha_y-C_1\alpha_y^2,\qquad
 j_0 r_y^+=\alpha_y+C_2\alpha_y^2\log(e/\alpha_y)
$$
with sufficiently large absolute constants proves (4). The lower array remains nonnegative by smallness of $\epsilon$.

## 3. The joint slow limit and its limitations

Suppose $\epsilon\to0$ and pass to a subsequence on which $\ell_\chi=\lim d_\chi/D$ all exist. The stationary labels $s(X_{\lfloor t/D\rfloor})$, with $X$ now sampled every $b$ lattice steps, converge at every fixed finite list of times to the stationary continuous-time random walk on $\widehat H$ with generator
$$
 \mathcal L v(x)=\sum_{y\ne1}\rho_y(v(xy)-v(x)),\qquad
 \rho_y=-|H|^{-1}\sum_\chi\ell_\chi\chi(y)\ge0 .
$$
Indeed (1) gives the signs of the coefficients. For a product of characters at the given times work backwards by the Markov property, replacing each power acting on a single character by its leading scalar in (2). Adjacent signs multiply exactly. The accumulated second-norm error is at most the number of insertions times $3\sqrt{\epsilon/\kappa}$ by contraction. The scalar powers tend to the required exponentials, including at coincident times. Character products determine the joint distribution. No path tightness, irreducibility of this limiting walk, or physical interpretation of the long rescaling is asserted.

As controls, take an exact symmetric sign walk on three bits at a small common rate $h$ and tensor it with an independent neutral two-state chain of energy one or energy $h^{1/2}$. Use unit-time transfers. Both have the identical leading charged data $d_w=1-e^{-2wh}$, both have $D/\Gamma\to0$ as $h\to0$, and only one has a uniform neutral gap. A countable product of neutral energies tending to zero also gives positive spectrum accumulating at zero. Any uniform fixed-increment loss for all neutral directions and every wait fails there. Thus the positive-rate test can reject some proposed gaps, and passing it cannot establish one.

## 4. A logarithm that cannot be dropped in the abstract argument

This control from archeck38 uses only reversible positive transfer, flip symmetry and a neutral gap. On $-N,\ldots,N$ take the continuous-time chain with inward rate two and outward rate one along each available edge, stationary $\pi_i\propto 2^{-|i|}$. Write $L_0$ for its nonnegative generator. The neutral gap is bounded below uniformly. For $i>0$ telescope $v_i-v_0$, with weighted Cauchy giving an upper bound for its square of $C\sum_{j=1}^i2^{(i-j)/2}|v_j-v_{j-1}|^2$. Sum with weights $\pi_i$ and reflect for $i<0$. Now attach two independent fair signs, refreshed at rate one only at the left and right endpoint respectively. With full nonnegative generator $L_*$, use the discrete $P=I-L_*/10$. This is Markov and positive semidefinite by the bounded exit rates and reversibility. The single-character operators of $L_*$ are $L_0$ plus the potential one at the corresponding endpoint. For the double character both endpoint potentials enter.

Write $p=\pi_N$ and $R(z)$ for the inverse of $L_0-z$ on the constants' complement extended by zero on constants. Use matrix entries in function coordinates. With $a(z)=R(z)_{N,N}$ and $c(z)=R(z)_{-N,N}$, these entries and their first derivatives are bounded uniformly for small $z$ since the two endpoints have equal mass. The first eigenvalues $E_1,E_2$ of the one- and two-potential operators are at most $p,2p$ by testing constants. Normalize positive eigenfunctions to mean one. Projecting the eigenvalue equation gives $f=1-R(E)Vf$ for the corresponding potential $V$, and $E=\pi(Vf)$. Symmetry in the two-potential case therefore gives
$$
 E_1=p/(1+a(E_1)),\qquad E_2=2p/(1+a(E_2)+c(E_2)).
$$
For $F_i=\pi[-N,i]$ and edge conductance $C_i=\pi_i q_{i,i+1}$, solving $L_0v=1_{\{N\}}-p$ at mean zero yields $v_{i+1}-v_i=pF_i/C_i$ and
$$
 c(0)=v_{-N}=-p\sum_{i=-N}^{N-1}F_i(1-F_i)/C_i=-\Theta(Np).
$$
Each quotient is bounded above and below by positive constants by geometric summation. Since $a(0)\ge0$, expansion of the two denominators gives $E_2-2E_1=\Theta(Np^2)>0$ for large $N$. The losses divide these values by ten. This violates the jump triangle at order $D^2\log(1/D)$ with neutral gap of order one, ruling out a universal error $O(D^2/\Gamma)$ from these assumptions alone. The control omits the Wilson action.

## 5. Source operation and next test

Read entries 23–26 of the [index](INDEX38.tsv) in the [pinned edition](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14). The two standalone declarations use finite-dimensional complex representations of finite Galois groups over number fields. Euler factors use inertia invariants. Regularization at one uses the invariant dimension. The zero condition in the right half-plane specifies real part one half. In project 14 under src/P/ArtinLFunctions, ArtinHolomorphy/ArtinHolomorphy.lean 7–19 gives the two conditional variants assuming GaloisPrimeEstimateInputs and ArtinLSeriesCondition_7. RegularizedArtinHolomorphy.lean 7–14 there supplies those inputs in the source. Read also ArtinHolomorphy/ArtinConjecture.lean 13–24, GaloisRepresentations/ArtinConjecture.lean 26–62 and 64–89, and ArtinLSeriesFactorization/ExistsDifferentiableExp.lean 24–53 and 87–166. The passages move to a common Galois setting, keep an integral signed character combination, preserve the invariant average and test positivity of the resulting orders using common data. We took the **operation** of recovering positivity for a signed combination from common data. The elementary finite-group proof here must construct its own common return law. No Lean replay or arithmetic result is used.

The direct next test is to bound a signed difference of the three actual leading losses with error small compared with $D$, or to estimate the neutral loss itself. The [finite checks](artin38.py) and [log](ARTIN38.txt) test Fourier inversion, a first-return computation and the logarithmic obstruction.
