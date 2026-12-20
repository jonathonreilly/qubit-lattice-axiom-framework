# TR114. One circumference for the predictor bound and the final reflection

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, tensor114. Same-family working argument at 26cf3066d. Keep the [TC114](tensor114.md) row information and the [EP113](endpoint113.md) bounded array. No empirical input, framework premise, independent or formal verification.

## 1. Precise exchange of inputs

Take isotropic four-dimensional pure Wilson SU(2), probability Haar, action $\beta(1-\operatorname{ReTr}U_p/2)$ per face. Let $m$ grow dyadically, $s=m^{12}$, $S=s/m$, $B=2d$ with $B/m\sim C\log S$, $0<C<\infty$. At the same coupling and spatial side $s$ keep both spatial halves and temporal integrations in the positive semidefinite transfer $R$ normalized by its actual Perron value. Put $Z_t=\operatorname{Tr}R^t$. Use a second integer circumference $4d\le T\le s/4$. Use each of the four axes as time in turn, always with the other three sides $s$. By isotropy
$$
 I=I(X_0;X_d)\quad\text{on the ordinary circumference }T
$$
is the same in each orientation. Suppose
$$
 Z_T=O(1),\qquad Z_{s/4}\to1,\qquad
 I\le S^{\rho+o(1)},\quad 0\le\rho\le1,\qquad dI/T=o(1).             \tag{1}
$$
The last condition implies $I=o(S)$. If $T=o(s)$, a fixed upper $Z_T\le2-c$ with $c>0$ supplies both trace conditions since $Z_{s/4}-1\le(Z_T-1)^{s/(4T)}$.

For each uniformly bounded buffered local real family $F$ on the original $s^4$ laws, and each transverse half-difference $X=(F-\tau_{wm e_j}F)/2$ at a fixed positive integer $w$, the stationary reflected vector at this spatial side in time direction $i\ne j$ satisfies
$$
 \|\mathbf1_{[0,E]}(-m\log R)V_\pi(X)\|\to0
                            \quad (0<E<(3-\rho)/C).                \tag{2}
$$
Here $V_\pi$ is the ordinary fixed-spatial-volume, infinite-time Perron map. With the other [round 113](sources113-slow.md) inputs this replaces the early heat bound for the unselected bounded buffered edge. The argument does not bound $G_B$ or compare the entropies of the two circumferences by total variation. It uses the long-circle approximation only for bounded prediction losses before the final spectral estimate.

## 2. Comparing predictions

In one axis write $\pi=\psi^2$ for the normalized positive Perron row law and $k_t(x,y)=R^t(x,y)/(\psi(x)\psi(y))$ relative to $\pi$. The stationary path transitions include the actual temporal links. On the $T$ circle the initial row has law $\eta_T(dx)=k_T(x,x)\pi(dx)/Z_T\ge\pi(dx)/Z_T$ by the diagonal ground term. For $1\le a\le d$ the ordinary circle segment conditional on the initial row has likelihood relative to the stationary segment
$$
                    k_{T-a}(X_a,X_0)/k_T(X_0,X_0).
$$
Its relative entropy averaged at $\eta_T$ equals $e_T(a)$ of [TC114 (7)](tensor114.md), since the ground factors cancel in the expectation. Explicitly put $\ell_j=E_T\log R^j(X_0,X_j)$ and $e_T(a)=\ell_{T-a}-\ell_T$. The nonnegativity and convexity there give
$$
                e_T(a)\le a\,e_T(T-d)/(T-d)\le aI/(T-d)=o(1).
$$
Thus the probability obtained by starting the circle's conditional segment at $\pi$ is within $o(1)$ in variation of the stationary segment, by Pinsker and $\pi\le Z_T\eta_T$. It is dominated by $Z_T$ times the ordinary circle segment. At $a=d$ its endpoint information is at most $Z_T I$, by using $\eta_T$ as reference for the output and averaging the conditional relative entropies over $\pi$.

For a slab of width $a\le s/4$ under the ordinary $s^4$ law, its distance in variation to the stationary segment in that axis is $o(1)$, uniformly for the **entire** slab. Indeed the stationary average of any unit-bounded test is the ground entry of its marked transfer $K$. The periodic average is $\operatorname{Tr}(KR^{s-a})/Z_s$. Domination by $R^a$ gives $\|K\|\le1$ and the difference is at most $2(Z_{s/4}-1)$. This comparison also holds for private randomizations.

Two prediction facts will be used for strings of $n\to\infty$ signs, with any preceding side data. Write $p_j^P$ for the next conditional sign mean given the side data and earlier signs under law $P$. At null prefixes give it any value in $[-1,1]$.

1. Suppose $P$ is within $o(1)$ in variation of a probability $W$ dominated by $cQ$, $c$ bounded. Then
$$
              n^{-1}\sum_j E_P|p_j^P-p_j^Q|^2=o(1).
$$
   Indeed normalize the common part of $P,W$, of mass $1-o(1)$. This law has bounded relative entropy against both $P,Q$ by the two density bounds. The entropy chain and binary Pinsker bound the sum under it by $O(1)$ via its own predictors. Replacing it by $P$ costs $o(n)$ because means are bounded.
2. If the joint law of the string and side data is within $o(1)$ in variation of a law with mutual information $J$, then the string-average squared change of predictors from adding the side data is $O(J/n)+o(1)$. Apply the first fact with and without the data, and transfer the bounded average back to the comparison law. There the entropy chain and Pinsker give sum at most $2J$. Both errors are uniform in the size of the side data.

## 3. The transverse comparisons take place in their own axes

Rescale so $|F|\le1$. With $v=\lceil mL\rceil$ set
$$
 L=\min\{\log S,\sqrt{S/(1+I)}\},\qquad
 M=\lfloor s/(64d)\rfloor,\qquad N=\lfloor s/(64v)\rfloor.
$$
In time axis $i$ make an array of the $M^2N$ spatial translates $X_z$ of $X$, using pitch $4d$ in the first two transverse coordinates and $4v$ along $j$, ordered lexicographically with $j$ last. All marks fit in one $O(m)$ time slab. Draw independent signs $L_z$ of means $X_z$ given the field. Denote the full predictors using the entire preceding list by $p_z$, and the predictors given just the earlier signs on the same line by $l_z$.

First work under the ordinary $s^4$ law. In each transverse split, plane versus earlier planes or line versus earlier lines inside one plane, the two records together fit in width $<s/4$ along the splitting axis, with gap at least $d$. By §2 their joint law is within $o(1)$ in variation of the stationary law in **this splitting axis**. Under the latter law, condition on the two boundary rows of a length $d$ interval in this gap. Records on either side are generated by separate stationary channels from those rows, by the two-sided Markov property. Replace the stationarily drawn boundary pair by the endpoint comparison of §2, retaining the two channels. The resulting joint law is within $o(1)$ of the actual records and has information at most $Z_T I$ by data processing. The records on either side may extend far beyond $T$ in this axis.

Apply the second prediction fact separately to every plane (length $MN$) with the earlier planes as side data, then to each line (length $N$) with earlier lines of its plane as side data. The mean squared change from $p_z$ to $l_z$ is $O(I/N)+o(1)=o(1)$. Here $LI/S\to0$. For the line predictor use $E l_z^2=E[X_z l_z]$. At the site plane $v$ before the current mark in direction $j$, earlier signs lie in the other half. Average their predictor over the coins and use reflection Cauchy. Its reflected norm is at most $(E l_z^2)^{1/2}$. The squared reflected norm of $X_z$ is at most
$$
 (wm)^2\{(2v)^{-2}+(s-2a-2v)^{-2}\}=o(1)
$$
by [EP113 (3)](endpoint113.md), where $a$ includes the displacement in the slab width in direction $j$. Consequently the average of $E p_z^2$ tends to zero.

Now use the stationary law in time direction $i$. For the **whole array** its sign law is close to the $s^4$ one by §2. It is also within $o(1)$ of a probability dominated by $Z_T$ times the time-$T$ sign law, since the time width is $O(m)\le d$. Apply the first prediction fact twice using the stationary law as $P$, after transferring the bounded average of the $s^4$ predictors to this law. Thus the actual $T$-circle predictors $p_z^T$ satisfy
$$
                 (M^2N)^{-1}\sum_z E_\pi|p_z^T|^2=o(1).             \tag{3}
$$
The expectation includes sign coins. No joint closeness of the two **periodic** laws was assumed.

## 4. Reflect on the actual shorter circle

Let $P_z^T$ be the coin average of $p_z^T$ given the field, and $D_z=X_z-P_z^T$. With $n=M^2N$, put a reflected array opposite across gap $d$ on the ordinary circumference $T$. Its other gap is at least $d$ eventually. Denote its field record by $Y$, including every reflected mark, so the reflected $D_z^{\rm opp}$ are functions of $Y$. [TC114 (7)](tensor114.md) gives $I(L;Y)\le2 I$ for the sign array. Thus
$$
 \sum_z c_d^{(T)}(D_z)
   =\sum_z E_T[(L_z-p_z^T)D_z^{\rm opp}]
   \le 2\sqrt{2n I(L;Y)}\le4\sqrt{nI}.
$$
Here $c_d^{(T)}$ is the periodic reflected return. Condition on $Y$ and earlier signs, then use $|D_z^{\rm opp}|\le2$, binary Pinsker and Cauchy. The $T$ predictors and the actual $T$ law are essential in this step.

In the positive expansion for a slab of common time width $b=O(m)$, with $r_a$ the eigenvalues of $R$, one has
$$
 c_d^{(T)}(D_z)=Z_T^{-1}\sum_{a,j}|(K_{D_z})_{ja}|^2 r_j^d r_a^{T-2b-d}
 \ge Z_T^{-1} e^{-dE/m}\|\mathbf1_{[0,E]}(-m\log R)V_\pi(D_z)\|^2
$$
by retaining the ground outer index. The stationary reflected norm of $P_z^T$ is at most its stationary raw norm. By (3), Jensen, translation invariance and the triangle inequality in the normalized direct sum, the left side of (2) is therefore bounded by
$$
              o(1)+2\sqrt{Z_T}\,(e^{2dE/m} I/n)^{1/4}.
$$
As $n\gtrsim(S/\log S)^3$, this vanishes in the stated range. No variation error is multiplied by the growing exponential.

The late trace comparison identifies all fixed-delay products with the original $s^4$ laws. Use $w$ a fixed sufficiently large dyadic integer and invert the difference multiplier outside the raw strip of [CR113 §5](critic113.md), controlling the strip at zero delay as there. The remaining bounded buffered conclusion and matching then use [FT112 §5](fourier112.md) as in the round 113 handoff. This substitution does not extend the predictor proof to arbitrary growing amplitudes. The information upper, late estimate and interacting identification remain open.

[OM114 (1)–(4)](midpoint114.md) supplies a common-period sufficient test. [Finite comparison controls](midpoint114.py) · [output](MIDPOINT114.txt).
