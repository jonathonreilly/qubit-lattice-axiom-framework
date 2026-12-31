# SB320. A common stationary Wilson law on separated windows from short bridges

31 December 2026 UTC. Working comparison and [exact controls](bridges320.py). Use the finite transfer and short pins of [SL319 §§1–4](labels319.md) and compare [MC319 §§1–3](marks319.md), [IP292 §1](pins292.md) and [PC312 §§2–4](positive312.md). This is a same-family argument. It requires exact **short** Wilson bridge laws. It gives an absolute bound for arbitrary joint marks, even across unbounded unobserved waits. The test for a physical margin and the interacting match remain open.

## 1. The path law

Take isotropic pure four-dimensional Wilson SU(2) on the periodic spatial cube of side $s\ge4$ with probability Haar, positive-face cost $\beta(1-\operatorname{Tr}U_p/2)$ at finite $\beta>0$, both spatial half weights and integrated time links. Use the actual normalized transfer $R=T/\|T\|$ on the whole invariant space, extended by zero elsewhere. Denote its positive unit vacuum by $\Omega$, its first excited level by $\rho_1$ and $\operatorname{Tr}R^j$ by $Z_j$. For even $l\ge2$ and even $b>4l$ write
$$
 p=b/2,\qquad A=R^{2l},\quad H=R^{p-2l},\quad S=R^p,\quad g=1-\rho_1^p .
$$
At a fixed list of rows $t_i$ with positive weights $\alpha_i$, take columns $a_i=\sqrt{\alpha_i}R^l(\cdot,t_i)$, column map $F$, $B=FF^*$ and
$$
 D=F^*HF,\qquad D_{ij}=\sqrt{\alpha_i\alpha_j}\,R^p(t_i,t_j),
 \qquad C=D/\|D\| .
$$
The common normalization of the $T^p$ entries cancels in $C$. Use the positive unit top $u$ of $C$. Generate a two-sided stationary label chain with masses $u_i^2$ and transitions $C_{ij}u_j/u_i$.

* Given the labels, independently on each edge $ij$ draw a true Wilson bridge of length $p$ between $t_i,t_j$. Keep **only** the middle connector of length $p-2l$, including both bounding rows and all links of the connector. Discard both length-$l$ ends.
* Between the last row of one connector and the first row of the next, fill the $2l$ steps with an independent true conditional Wilson bridge given these two rows. Use the conditional law with all interior links. The artificial label pins are never exposed as physical rows.

This defines one probability law invariant by $p$ time steps. A uniform common integer shift modulo $p$ makes it stationary by one step as well. For $J$ separated observed runs containing $N$ connectors in all, include the fillings within each run. The number $k$ of entirely unobserved connectors between two runs can be arbitrary. Crop each run to any smaller window. For a random shift take $N$ large enough for all the covers. A window of $L$ consecutive steps can be covered by at most $\lceil L/p\rceil+2$ connectors.

Use $\epsilon=\|B-A\|_{\rm HS}\le g/4$. For every bounded measurable complex function $f$ on these windows with $|f|\le1$, the reconstructed law and the true stationary cylinder satisfy
$$
 \boxed{\quad
 |\widehat E f-E f|
 \ \le\ (1+\epsilon)^N\!
 \left[3N\epsilon+12(J-1)\epsilon\sqrt{Z_b}/g+14\epsilon/g\right].
 \quad}                                                           \tag{1}
$$
This holds simultaneously over the functions, the positions and the omitted durations. It includes products and functions of several observed windows which need not factorize. The bound is in absolute variation. A rare conditional ratio may need much greater accuracy.

**Optional validation table.** Instead of computing $D$ for the chain one may take $C=M/\|M\|$ with $M$ the entrywise root of the symmetrized population or empirical pair table of SL319 (9). Still use the same exact conditional bridges in both steps. Take
$$
 \epsilon=\|B-A\|_{\rm HS}+\|\sqrt{Z_b}M-D\|_{\rm HS}\le g/4 .
$$
Choose the nonnegative unit top, restricting the chain to its positive coordinates. A zero of the top has no incoming mass by symmetry and nonnegativity. This version approximates the law defined by a measured matrix **and fresh exact continuous bridges**. Replacing the bridges by empirical conditional paths has no such uniform guarantee. On a nonatomic row marginal a finite list of observed rows has full empirical mass and zero true mass.

## 2. Proof

Use $t=\|D\|$ in the direct case and $t=\sqrt{Z_b}\|M\|$ with validation. Put
$$
 h=\|B-A\|_{\rm HS},\quad \alpha=\|tC-D\|_{\rm HS},\quad
 \epsilon=h+\alpha,\qquad a=1+h,\qquad P=\Omega\Omega^* .
$$
The nonzero spectrum of $D$ agrees with that of $H^{1/2}BH^{1/2}$ by exchanging factors. The latter is within $h$ of $S=H^{1/2}AH^{1/2}$. Thus $|1-t|\le\epsilon$, $\|F\|^2\le a$, $\|C-D\|\le\epsilon+\alpha$ and on $u^\perp$
$$
 \lambda_{\max}(C|_{u^\perp})\le(1-g+\epsilon)/(1-\epsilon)\le1-g/2 .
$$
Here and below the restriction bound is vacuous on a zero-dimensional complement. Nonnegative symmetric $C$ has operator norm one, even if it has negative eigenvalues.

Set $E_0=FC-SF=F(C-D)+(B-A)HF$. Since $\|tC\|_{\rm HS}\le\sqrt{Z_b}+\epsilon$ in the direct case by the same exchange of factors and $\|tC\|_{\rm HS}=\sqrt{Z_b}$ for the table,
$$
 \|E_0\|\le2\sqrt a\,\epsilon,\qquad
 \|E_0\|_{\rm HS}\le\sqrt a\,\epsilon
      [1+(\sqrt{Z_b}+\epsilon)/(1-\epsilon)] .
$$
For $q=Fu$ we have $1-2\epsilon\le t-\alpha\le\langle q,Hq\rangle\le\|q\|^2\le a$. Also $(I-S)q=E_0 u$. Project off $\Omega$ and use $q\ge0$ to get
$$
 \|q-\Omega\|\le2\epsilon+\sqrt{2}\,\|E_0\|/(g\sqrt{1-2\epsilon})
             \le 7\epsilon/g .                                      \tag{2}
$$

For an omitted wait put $G_k=FC^k F^*-S^k A$. We need a Hilbert–Schmidt estimate to pay for the **entrywise absolute value** when the mark straddles this wait. Telescope $FC^k-S^k F$ and use $\|(I-P)S^j\|\le(1-g)^j$. Then
$$
 \|(I-P)G_k\|_{\rm HS}\le h+\sqrt a\,\|E_0\|_{\rm HS}/g .
$$
Since $E_0^*\Omega=(C-I)F^*\Omega$, the complement of $u$ in $F^*\Omega$ has norm at most $2\|E_0\|/g$. Therefore
$$
 PG_k=P(B-A)+PF(C^k-I)F^*,\qquad
 \|PG_k\|_{\rm HS}\le h+4\sqrt a\,\|E_0\|/g .
$$
In particular, for **every** $k\ge0$,
$$
 \|G_k\|_{\rm HS}\le 12\epsilon\sqrt{Z_b}/g,\qquad
 \|G_0\|_{\rm HS}=h .                                               \tag{3}
$$
For the constant use $a\le5/4$, $g\le1$, $Z_b\ge1$, and $1+(\sqrt{Z_b}+\epsilon)/(1-\epsilon)\le(8/3)\sqrt{Z_b}$. The two pieces are Hilbert–Schmidt orthogonal, with squared constants summing to at most $(1+10/3)^2+11^2<12^2$.

Write $H(dz)$ for the positive Wilson path kernel of the connector with total kernel $H$. The conditional law retained on edge $ij$ is precisely $D(dz)_{ij}/D_{ij}$, where $D(dz)=F^*H(dz)F$, by integrating out the two end pieces. The joint connector law is the matrix product with ends $u$, observed factors
$$
 K(dz)_{ij}=C_{ij}D(dz)_{ij}/D_{ij}
$$
and omitted factors $C^k$. This follows by cancellation of the Perron ratios. The matrix of total variations of the entries of $K(dz)-D(dz)$ is $|C-D|$ entrywise. Its operator norm is at most
$$
 \big\||tC-D|\big\|+|1-t|\,\|C\|\le\alpha+\epsilon\le2\epsilon .
$$
We used Hilbert–Schmidt norm on the first term. Replacing the $N$ observed factors by $D(dz)$ therefore costs at most $2N\epsilon a^{N-1}$ in variation, because all surrounding unchanged matrix measures are positive with total operator norms at most $a$.

Multiplication now gives exterior vectors $q$, connector kernels $H(dz)$ and joining kernels $FC^k F^*$, including $k=0$ inside a run. The true stationary law has ends $\Omega$ and joining kernels $R^{2l+kp}=S^k A$. Replace the ends using (2) and the joins using (3). Each absolute kernel difference has operator norm at most its Hilbert–Schmidt norm. Every other factor is nonnegative, with norm at most $a$ for a join, one for $H$, and $\sqrt a$ for either end. This costs at most
$$
 a^N[14\epsilon/g+(N-J)h+12(J-1)\epsilon\sqrt{Z_b}/g] .
$$
The common conditional bridge fillings contract variation since integrating a bounded function against a probability kernel preserves its bound. This proves (1).

## 3. Range and discrimination

For $b=4l+4$ all the bridges have length at most $2l+2$. For the independent period-$l$ pins with weights $Z_l/(rR^l(t_i,t_i))$ in SL319, the RMS of $h$ is at most $Z_l/\sqrt r$. With validation at $n$ independent circles the RMS of $\epsilon$ is at most $4Z_l/\sqrt r+\sqrt{Z_b}r/\sqrt n$ by SL319 (5), (9). The deterministic test in SL319 §4 can bound $h$ without the actual divisor. On the first or third scaling of that section, including the stated SH170i and SH318b hypotheses, write $h_*$ for its scale parameter. Then $\log Z_l=o(h_*)$ and $\log(1/g)=o(h_*)$, and the RMS bounds are at most $\exp(-3h_*+o(h_*))$. Off probability at most $\exp(-4h_*+o(h_*))$, (1) tends to zero even for $N=\exp(o(h_*))$ and unrestricted omitted waits. This covers fixed physical windows as $m$ grows and even cubes $s\ge c_0 m$ grow. No efficiency for obtaining the pins, integrating the short kernels or drawing conditional paths is asserted.

For a reversible two-state sign with nontrivial level $\rho$, retaining every row as a pin with its exact quadrature weight gives $B=A$, $C=R^p$ and zero error. The time correlation of the balanced sign at $\lfloor mT\rfloor$ is $\rho^{\lfloor mT\rfloor}$. For $\rho=e^{-\mu/m}$ with $\mu>0$ it tends to $e^{-\mu T}$, whereas for $\rho=e^{-1/m^2}$ it tends to one and a second invariant survives. A tensor product with an observed factor hides this difference from that factor. Even the full exact bridge law does not imply a lower bound from its **accuracy**. The finite controls test the erased correlations if a filling is sampled independently of its endpoints and a nonzero quadrature error at several waits.

**Decision.** Compare one common set of reflected products and temporal translates under these laws across cutoffs, using stationarity in time first and the spatial limit at fixed cutoff before continuum identification. Physical widths no longer force long input circles. Convergence, a nonzero interacting reflected norm, totality, the absolute seed of [SD311 (1)](drift311.md) or the weaker GA30 estimate with its extra hypotheses, and uniqueness on the actual limit are still required. The bound on omitted waits concerns the joint law before conditioning. It cannot replace the relative loss in SL319 (8) after normalizing a tiny survivor.

## 4. Exact reflection positivity at fixed connector midpoints

Use the **direct** $C=D/\|D\|$ and even $p-2l$, including $b=4l+4$. Keep the phase fixed with time zero at the middle row of a connector. Set $L=R^{(p-2l)/2}$, $t=\|D\|$ and
$$
             X=LBL/t,\qquad \psi=Lq/\sqrt t .
$$
This is a positive semidefinite contraction with nonzero spectrum that of $D/t$. The positive function $\psi$ has norm one since $\|Lq\|^2=u^*Du=t$, and $X\psi=\psi$ since $B H q=F D u=tq$.

These are the transfer and unit vacuum on the midpoint rows. Indeed $K(dz)=D(dz)/t$ in this version. For $n+1$ consecutive connectors the path law therefore has ends $q$, $n+1$ connector factors $H(dz)$, $n$ hole factors $B(x,y)$ times the actual Wilson bridge conditional on $x,y$, and the divisor $t^{n+1}$. Integrating out the two exterior half connectors leaves ends $Lq=\sqrt t\,\psi$. Each midpoint interval now has two half connectors with the filled hole between them. Dividing this interval factor by $t$ gives a path kernel of total kernel $X$, symmetric under time reflection with endpoint exchange and reversal of time links. This uses reversal of the actual Wilson bridge and symmetry of $B$. Thus the two half paths conditional on the row at time zero are independent reflected copies. For any bounded mark $f$ on the nonnegative half and reflection $\theta$ including conjugation,
$$
       \widehat E[(\theta f)f]
          =\int|\psi(x)\widehat E[f\mid x_0=x]|^2\,dx\ge0 .
$$
The map to the vector in this integral intertwines translation by $p$ steps into the future with $X$, by conditioning at the next midpoint. Bounded invariant row marks span densely after multiplying by $\psi$ since $\psi>0$ and division followed by clipping suffices. This is a discrete midpoint statement.

At these cuts (1) also compares the vectors in the **same** Haar space. For a future mark of modulus at most one include row zero among the windows. If the variation bound is $\eta$, then
$$
 \left\|\psi\,\widehat E[f\mid x_0]-\Omega E[f\mid x_0]\right\|_2
                   \le 2\sqrt{\eta}.
$$
Use the square roots of the joint densities of the row and the observed future, in a common product Haar measure. Their squared distance is at most the variation. At each row value use the $2$-Lipschitz map of MC319 §1 on the remaining variables, then integrate. An elementary verification for a real mark is that at unit input $v$ the gradient of $\langle v,fv\rangle/\|v\|$ has squared norm $4\langle v,f^2v\rangle-3\langle v,fv\rangle^2\le4$. Integrate along the segment, splitting at zero, and rotate a complex difference to its real part.

For an arbitrary **same** centered unit input $v$ in the true space, including $R^w v_0/\|R^w v_0\|$ after any wait when defined and $v_0\perp\Omega$, the stronger comparison
$$
 \left|\frac{1-\|X^j v\|^2}{1-\|S^j v\|^2}-1\right|\le 2h/g,\qquad j\ge1
$$
follows from $\|X-S\|\le 2h$ by telescoping $X^{2j}-S^{2j}$ in the quadratic form, putting the true powers on $v$ first. The geometric numerator $(1-(1-g)^{2j})$ cancels the loss lower bound. Small **absolute** error on a marked vector does not license independent renormalizations of two tiny survivors.

### Random shifts need not preserve reflection positivity

Here is an exact control using the three-state example in [the runner](bridges320.py). With counting measure, $x,y\in\{-1,0,1\}$ and $j\ge1$, let
$$
 R^j(x,y)=1/3+\rho^jxy/2,\qquad \rho=1/2,\quad
 \alpha_{\pm1}=1+\delta,\quad\alpha_0=1-2\delta,\quad 0<\delta<1/2 .
$$
Take $l=2,p=6$. The vacuum is constant, $B(x,y)=(1+(1+\delta)a xy)/3$ with $a=3\rho^4/2$, $t=1$ and $q=\Omega$. The connector rows, including both hole endpoints, have probability $1/3$ of state zero. The three interior rows of a four-step hole each have probability
$$
 \sum_{x,y}\frac{B(x,y)}{27 A(x,y)}
 =1/3-\Delta,\qquad \Delta=\frac{4\delta a^2}{27(1-a^2)}>0 .
$$
Indeed the two propagators to and from the zero row both equal $1/3$ and the exterior product gives $1/3$. The six-phase sequence of probabilities consists of three of each kind in contiguous groups. At separation eight, a full unmodified connector lies between the two indicators in every phase. Their conditional covariance given the phase vanishes since the adjacent vectors are even by simultaneous sign symmetry and $R^2$ projects even functions onto constants. Averaging the centered phase means at shift two gives covariance $-\Delta^2/12$. For the centered zero indicator at time four this is a negative reflection form. Keep the midpoint origin for exact positivity, even at arbitrarily small positive $\delta$. Nothing here asserts that a random shift always fails. The optional empirical table does not give the exact midpoint factorization by this argument.

A related obstruction with a continuously shifted Gaussian comb appears in Appendix I.5 of Deep Bhattacharjee, Ushashi Bhattacharya, James Montgomery Lockwood, Tristan Romanov, Ikailo John Sessford and Sanjeevan Singha Roy, [*The Yang–Mills Mass Gap from One Bound at One Scale*, v1](https://www.preprints.org/manuscript/202611.1282/v1), final display and following sign test. There a uniform shift of a stationary lattice sequence of covariance $\lambda^{|k|}$ gives on $(0,1)$ the reflection form $\lambda\int\overline{f(t)}f(1-t)\,dt$ by selecting the sole contributing lag. A test odd about $1/2$ makes it negative. Their continuum shift is a comparison only. The discrete control above uses the filled bridges themselves.

## 5. A smaller charge for long omitted intervals

In both versions of (1), replace the factor $12\sqrt{Z_b}$ by
$$
                 \min(12\sqrt{Z_b},\,26+3\log Z_b).
$$
Only the operator norm of the **entrywise absolute** joining error is needed. Denote this norm by $v(K)=\||K|\|$. It is submultiplicative by kernel composition and bounded by the Hilbert–Schmidt norm. The formula for $E_0$ gives $v(E_0)\le 2\sqrt a\,\epsilon$, since $F$ and $H$ are nonnegative and $v(C-D)\le\epsilon+\alpha$. The $P$ part of $G_k$ already costs at most $11\epsilon/g$. For the rest use
$$
 (I-P)G_k=(S^k-P)(B-A)
     +\sum_{j=0}^{k-1}(S^j-P)E_0 C^{k-1-j} F^*.
$$
Each $S^j-P$ costs at most two by domination by $S^j+P$, using $I+P$ for $j=0$ as a positive operator on absolute input values. For $j\ge1$ it also costs at most $\sqrt{Z_b}(1-g)^{j-1}$ by the excited Hilbert–Schmidt norm. Bound the first $1+\lceil(\log Z_b)/(2g)\rceil$ summands by two each and sum the remaining geometric series. This gives total at most $(5+\log Z_b)/g$ for these factors. Since $C^i$ is nonnegative of norm one, the full error costs at most
$$
          11\epsilon/g+2h+2a\epsilon(5+\log Z_b)/g
           \le (26+3\log Z_b)\epsilon/g .
$$
This improvement applies to the variation bound, with no assertion that the Hilbert–Schmidt norm in (3) itself improves.

## 6. Relative control on every marked event with a different list

The positive quadrature of [PC312 §2](positive312.md), before rounding and with an extra smoothing step, works in the midpoint construction. Use group-valued pins and actual Wilson integrals throughout. Assume
$$
 x=3\beta s^3\longrightarrow\infty,\qquad
 0<h_0\le x,\qquad B_0\ge2\text{ even},\qquad \log Z_{B_0}\le h_0 .
$$
Take $l$ the smallest even integer at least $128xB_0/h_0+2$, $p=2l+2$, $b=2p$. There exists a positive probability list of at most $\lceil e^{4h_0}\rceil+1$ pins for which the direct law at fixed midpoint origin has the following property. Observe $N$ full midpoint intervals in $J$ runs with arbitrary omitted intervals between them. For all sufficiently large $x$ the laws on **all** their links satisfy
$$
 \boxed{\qquad
 \left|\log\frac{d\widehat{\mathbb P}}{d\mathbb P}\right|
   \le (N+J+1)e^{-60x} .
 \qquad}                                                          \tag{4}
$$
Crop the windows and condition both laws on any common positive-probability event in them, however rare, at cost twice the displayed bound. This concerns relative probabilities and nonnegative integrals. No relative bound on a cancelling signed mean follows.

### Choosing the list

Write $P_j=R^j$ for the row kernels. Probability Haar and the Wilson action give $e^{-4x}\le T(u,v)\le1$ because the temporal faces and the two spatial half weights together have cost at most $4x$. Thus $e^{-4x}\le P_1\le e^{4x}$ by testing the constant and using the upper bound. All columns of $P_j$, $j\ge1$, have second norm at most $e^{4x}$ by contraction. Also
$$
 e^{-8x}\le\Omega\le e^{4x},\qquad e^{-16x}\le P_j(u,v)\le e^{8x}\quad(j\ge2).
$$
Indeed $\int\Omega\ge e^{-4x}$ by its unit norm and upper bound. Test the two outer steps against $P_{j-2}$ using $\langle1,P_{j-2}1\rangle\ge(\int\Omega)^2$ and positivity. Also $R-e^{-12x}\Omega\Omega^*$ has nonnegative kernel and maps $\Omega$ to $(1-e^{-12x})\Omega$. Its norm is at most $1-e^{-12x}$ by conjugating by $\Omega$, dividing by $1-e^{-12x}$ and applying conditional Jensen in the stationary law. In particular $g\ge e^{-12x}$.

Set $j=l-1$ and use the passing test
$$
 G=\sum_i\alpha_i P_j(\cdot,t_i)\otimes P_j(\cdot,t_i),\qquad
 \|G-P_{2j}\|_{\rm HS}\le e^{-118x}\|P_{2j}\|_{\rm HS}.               \tag{5}
$$
Replace all $R$ by $T$ to cancel the unknown normalization. The three squared terms use only powers through $4j$, as in SL319 §4. To see existence, let $U$ project to the eigenvalues of $R^{B_0}$ at least $e^{-h_0}$. Its rank is at most $e^{2h_0}$. Integrate all pair products of a real orthonormal basis of its range exactly by a positive probability quadrature on the asserted number of rows. These features are continuous by the nonzero eigenvalue equations. Their mean lies in the compact convex hull of the feature vectors, where affine dependence reduces any combination to at most one more point than the feature dimension (PC312 §2). The projected part $UGU$ equals $UP_{2j}U$.

For $v=P_j(\cdot,t)$,
$$
 \|(I-U)v\|\le e^{4x-(j-1)h_0/B_0}\le e^{-124x}.
$$
Replacing $v\otimes v$ by its projection in both the quadrature and the Haar integral costs at most $4e^{-120x}$ in Hilbert–Schmidt norm. This passes (5) since $\|P_{2j}\|_{\rm HS}\ge1$. The argument does not give an efficient selection algorithm.

### Filling the holes multiplicatively

For any passing list, $4j\ge B_0$ gives $\|G-P_{2j}\|_{\rm HS}\le e^{-117x}$ by $h_0\le x$. Thus $B-A=R(G-P_{2j})R$ has Hilbert–Schmidt norm at most $e^{-117x}$ and pointwise absolute value at most $e^{-109x}$ by the column bound. In §4 we have $L=R$, $t=\|RBR\|$, $X=RBR/t$ and $S=P_p$. Therefore
$$
 |t-1|\le e^{-117x},\qquad
 \|X-S\|\le e^{-116x},\qquad
 \sup_{u,v}|X(u,v)-S(u,v)|\le e^{-107x}.
$$
For the last estimate also test $R(B-A)R$ on the end columns and use $S\le e^{8x}$ in the normalization term.

Project $(I-S)\psi=(X-S)\psi$ off $\Omega$ and use positivity to get $\|\psi-\Omega\|_2\le 2e^{-116x}/g\le e^{-103x}$. The identity $\psi-\Omega=(X-S)\psi+S(\psi-\Omega)$ gives sup error at most $e^{-98x}$. On $\Omega^\perp$ telescoping the powers with true factors on the right costs at most $e^{-116x}/g$ in operator norm. On $\Omega$ insert $\psi$ to pay at most $2\|\psi-\Omega\|_2$. Consequently $\sup_k\|X^k-S^k\|\le e^{-101x}$. For $k\ge2$ compare the two exterior columns and then the middle power at $k-2$. The pointwise absolute error is at most
$$
           3e^{4x}e^{-107x}+2e^{8x}e^{-101x}\le e^{-91x} .
$$
Together with the one-step estimate and the pointwise lower bounds, this gives, uniformly over arguments and $k\ge1$,
$$
 \left|\log\frac{B}{t A}\right|,\quad
 \left|\log\frac{X^k}{P_{kp}}\right|,\quad
 2\left|\log\frac{\psi}{\Omega}\right|\ \le\ e^{-60x}.
$$

Use the filled path factorization of §4. At an observed interval only the hole factor changes, by $B/(tA)$, because the conditional bridge itself is unchanged. Each unobserved run of $k$ intervals costs one ratio $X^k/P_{kp}$, independent of $k$. The two ends cost the two ratios $\psi/\Omega$. Multiplying proves (4). Marginalizing preserves the two likelihood bounds. Conditioning multiplies the density by the inverse ratio of the event probabilities.

For instance, the two expectations of $|f(x_0)-f(x_d)|^2$ agree within the multiplicative bounds of (4) with at most two observed intervals for **every** square-integrable row function and every integer $d\ge1$. This follows by cropping intervals containing the two rows, without shifting the fixed phase. At $d=2w$ half this expectation under the true law is the squared norm lost after $w$ steps of the stationary Markov evolution by self-adjointness. Use the same function in both laws, allowing any supplied true conditional reading after a previous wait. This does not identify the reading obtained by recomputing a long signed conditional average in the other law.

### Closing the path

At integer $k\ge1$, the uniform bound on $X^k/P_{kp}$ applies also on the diagonal. Both traces are the diagonal integrals by the finite column expansion and true kernel gluing. Consequently
$$
 \left|\log\frac{\operatorname{Tr}D^{2k}}{(\operatorname{Tr}D^k)^2}
       -\log\frac{Z_{2kp}}{Z_{kp}^2}\right|\le 3e^{-60x} .
$$
Indeed $X$ has the nonzero spectrum of $D/t$, and $t$ cancels. For $W=D^k/\|D^k\|_{\rm HS}$ the purity $\operatorname{Tr}W^4$ thus tests the true period $2kp$. A lower bound $.79\exp(3e^{-60x})$ suffices at any longer period on the same side, by monotonicity of purity from log convexity of trace. This applies to all integers $k$ since $D$ itself is positive semidefinite.

One can instead join the ends of the filled midpoint process around a circle of $k$ intervals, using the trace of the path kernel and dividing by $\operatorname{Tr} X^k$. This is realized by cyclic labels with product weights from $D$ and the same conditional bridge prescription. For $N$ observed intervals in $J$ cyclic runs, the argument for (4) pays for at most $J$ omitted runs, plus $e^{-60x}$ for the trace normalization. Thus (4) also holds against the **ordinary periodic** law. This requires no vacuum limit on the measured circle.

On SH170i §4 with even $s\ge c_0 m$ and $\beta\asymp\log m$, take $B_0$ even asymptotic to $\beta^{1/4}$, $h_0=s^3\beta^{-1/20}$. The heat premise follows there from $p_*>.215$, and $p=O(\beta^{13/10})=o(m)$. The log list size is $o(s^3)$. The exact bridges, evaluations and special list remain inputs. No finite bit claim is made here. The gain over an absolute path error matters for two laws putting mass $\varepsilon$ on the same rare label with opposite deterministic signs there and agreeing elsewhere. Their unconditional variation is $2\varepsilon$, but conditioning on that label gives variation two. Even exact rare-sector agreement cannot supply an absolute physical margin by itself, as the sign test in §3 shows.

## 7. A relative test at a possibly exceptional complete row

A consequence for [DT320 (2)](diagonal320.md) is useful because a small absolute diagonal error need not resolve a good pin. In §6 set $\xi=e^{-60x}$, $T_0=2kp$, and use $\mathcal D(u)$ for DT320's ratio to distinguish it from the matrix $D$ of §1. With $v(u)_i=\sqrt{\alpha_i}R^{l+1}(u,t_i)$, **simultaneously for all rows and all $k\ge1$**,
$$
 \left|\log\mathcal D(u)-
 \log\left\{\operatorname{tr}(D^{2k})
 \frac{(v(u)^*D^{k-1}v(u))^2}{(v(u)^*D^{2k-1}v(u))^2}\right\}\right|
 \le 5\xi .                                                       \tag{6}
$$
Indeed $X=(LF)(LF)^*/t$ and $D=(LF)^*(LF)$. Hence $X^k(u,u)=v(u)^*D^{k-1}v(u)/t^k$. Use §6 on both diagonals and integrate the doubled one for the trace. The normalizations cancel. One may substitute $T$ for $R$ in both the column evaluations and $D$. Only short integrals, matrix products and the passing list remain. For $T_0\le s/2$ and $s=2t_{\rm phys}$ with $t_{\rm phys}$ even, a log expression in braces below $-\tfrac12\log(.79)-5\xi$ implies the compact purity at $t_{\rm phys}$ by monotonicity.

The ordinary pair law from $X^k$ has pointwise log density within $3\xi$ of the true opposite-row law, and its single-row marginal within $2\xi$ by the doubled diagonal. All prefix marginals inherit those respective bounds by integration. Thus at **any common prefix**, conditional $q,h$ in DT320 (3) cost at most $6\xi$ each and $m$ costs $4\xi$ in log ratio. By $1+I=\int q(v,v)/h(v)\,dv$, $1+J=\int m(v)^2/h(v)\,dv$, the signed log increment changes by at most $26\xi$. For the variance interpretation in both systems take even $k$. This does not compare independently optimized prefixes. One can use (6) directly on the terminal row of a path chosen from the surrogate, incurring no factor for the number of links. The paired control in the runner checks both the normalization and the uniform form of the pin comparison on a biased three-state rule.

**Decision.** Keep the fixed midpoint origin for the positive reflected comparison. For a fixed number of independent replicas the log errors of (4) or (6) add, with the same passing list, by multiplication of the measures or ratios. For a mixture conditional on common random evidence there is no multiplication of independent success probabilities. Seek an absolute upper in (6), or compare the same marked vectors across cutoffs via §4 with a nonzero connected norm and a totality argument. A sequence of surrogates as accurate as (4) can still have a collapsing sign or a massless sector. Accuracy gives no absolute physical edge or limiting vacuum uniqueness.

