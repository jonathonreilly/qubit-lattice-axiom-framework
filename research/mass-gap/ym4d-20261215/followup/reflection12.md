# A fourth moment from two different reflection cuts

OpenAI Codex third-iteration worker, 15 December 2026. Working estimate for finite periodic Wilson $SU(2)$ in four dimensions. The improvement concerns high moments of rectangular loops in the original law. It does not identify a continuum field or prove a physical gap.

## Statement

Write $|\cdot|$ for Euclidean quaternion norm. Use an even cubic period $L$, probability Haar links and weight proportional to
$\exp[-\beta\sum_p(1-\operatorname{Re}U_p)]$. Let $W(a,b)$ be the ordered holonomy of a coordinate rectangle of positive integer side lengths $a,b<L/2$, with arbitrary basepoint and orientation. For $\lambda=\sqrt\beta$, $\beta\ge2$ and $L\ge\log\beta$,
$$
         \|1-W(a,b)\|_4\le C (ab)^{17/24}/\lambda.             \tag{R12.1}
$$
More precisely, the right side can use $C(ab)^{17/24}\|1-U_p\|_4$ without the restrictions on coupling or its relation to the period. The passage to (R12.1) uses only (S11.2) in [stokes11](stokes11.md). There is no infinite-time limit or independence between successive steps in this argument.

## Chords and conditional reflection

Designate the second direction as time for now. Let $P_j$ be the straight path of length $a$ in slice $j$, from spatial vertex $x$ to $y$. For a reference slice $c$, let $T_{c,j}(v)$ be the ordered product along the time line at vertex $v$ from $c$ to $j$ on the given interval of integer lifts, reversing links for backward motion. Put
$$
                 X_j=T_{c,j}(x) P_j T_{c,j}(y)^{-1}.
$$
For $i,j$ in the interval the chord $|X_i-X_j|$ equals the deviation $|1-W(a,|i-j|)|$ of the corresponding rectangle, by cancellation and left and right multiplication by unit quaternions. In particular the chord is independent of the choice of reference along this lifted line. We use intervals of length less than $L/2$, so all rectangles below have this description without ambiguity. The chord only reads the links between its two times, including the end slices.

Condition on **all spatial links** in slices $c$ and $c+L/2$. The two open half cylinders with their time links are then independent. Each plaquette factor either uses just the cuts, or belongs to a single half with fixed boundary values. Haar measure on the unfixed links factorizes. Reflection about $c$ fixes the cut variables and exchanges the halves, reversing the oriented time links and preserving the plaquette real parts. Thus their reflected conditional laws agree. For the choice of reference $c$, the vectors
$$
                U=X_{c-n}-X_c,\qquad V=X_{c+n}-X_c
$$
are conditionally independent and identically distributed whenever $0<n<L/2$. Reflection takes a negative-time transporter to its positive-time counterpart in this formula. At the second cut used below we change the reference to that cut's midpoint. Only chord lengths are compared across distinct choices of reference.

## Two elementary conditional inequalities

For any iid pair $U,V$ in a real Euclidean space with finite fourth moment, denote
$$
 a_4=\mathbb E|U|^4,\quad b_2=\mathbb E|U|^2,\quad
 h=\mathbb E U,\quad c_3=\mathbb E[|U|^2 U],\quad M=\mathbb E UU^t .
$$
These symbols will refer to a conditional law before integrating the cuts. Cauchy–Schwarz gives $|c_3-b_2 h|\le \sqrt{(a_4-b_2^2)b_2}$, so completing the square gives
$c_3\cdot h\ge -(a_4-b_2^2)/4$. Consequently
$$
 \begin{aligned}
 \mathbb E|U-V|^4
 &=2a_4+2b_2^2+4\operatorname{tr}M^2-8c_3\cdot h
 \le 4a_4+4b_2^2,                                               \tag{R12.2}\\
 \mathbb E[(b_2+|V|^2-2h\cdot V)^2]
 &=a_4+3b_2^2-4b_2|h|^2-4c_3\cdot h+4 h^t M h
 \le 4a_4 .                                                     \tag{R12.3}
 \end{aligned}
$$
Here $\operatorname{tr}M^2\le b_2^2$ and $h^t M h\le b_2|h|^2$. In (R12.3) the expression being squared is the conditional mean of $|U-V|^2$ when $V$ is given. The distinction between the square of this mean and the mean of the square is useful.

## Recurrence

For fixed $a$ set $A_n=\mathbb E|1-W(a,n)|^4$. Translation invariance makes this independent of starting time. One cut and (R12.2) give $A_{2n}\le8A_n$ when $2n<L/2$. Now take $4n<L/2$ and use the lifted interval $[0,4n]$. Put $B=|X_0-X_{2n}|^2$, $C=|X_{2n}-X_{4n}|^2$.

First cut at $2n$ and its antipode. The product $BC$ has conditional mean $b_2^2$ for the two chords of length $2n$. Hence (R12.2) gives
$$
                    A_{4n}\le4 A_{2n}+4\mathbb E[BC].
$$
Now cut instead at $n$ and its antipode. Keep the entire forward half together with its cuts. It contains the chord defining $C$ since $3n<L/2$. With the reference changed to $n$, $B=|U-V|^2$ for length $n$. Given that forward half and the cuts, the other half still has its original conditional law. Thus the conditional mean of $B$ is $b_2+|V|^2-2h\cdot V$. Its squared norm in $L^2$ is at most $4A_n$ by (R12.3) integrated over the cuts. Since $\mathbb E C^2=A_{2n}$, Cauchy–Schwarz proves
$$
     \mathbb E[BC]\le2\sqrt{A_n A_{2n}},\qquad
     A_{4n}\le4 A_{2n}+8\sqrt{A_n A_{2n}}.                       \tag{R12.4}
$$
In particular no conditional independence between $B$ and $C$ at this second cut is required.

Take $\rho=2^{17/6}$, so $\rho>4+8/\sqrt\rho$ (also checked by rational bounds in the script). Induct on dyadic sizes using the two initial bounds $A_1$, $A_2\le8 A_1$ and (R12.4) to obtain
$$
                  A_{2^j}\le 2\rho^j A_1,\qquad 2^j<L/2.
$$
Indeed for the next step the two preceding upper bounds give multiplier at most $4+8/\sqrt\rho$ relative to the later **upper bound**, with no assumption on ratios of actual moments. Split an arbitrary length $b<L/2$ into the distinct dyadic lengths in its binary expansion. Triangle inequality on the same lifted path and Minkowski give
$$
        \|1-W(a,b)\|_4\le C b^{17/24}\|1-W(a,1)\|_4
$$
by a geometric sum. Repeat the proved inequality after interchanging the two axes, which preserves the law and chord norms including reversed orientations. This proves the claim.

The [rational checks](reflection12.py) test the conditional inequalities, the recurrence on finite periodic reversible examples and a failing exponent. In particular a single reflected split can attain the factor eight for a symmetric two-point law. Interpolating just that factor with a crude area bound would miss the gain. A finite check of the recurrence gives no independent standing to the argument. The next use is to revisit the maximum over spatially separated boxes in (C12.2) of [chain12](chain12.md).
