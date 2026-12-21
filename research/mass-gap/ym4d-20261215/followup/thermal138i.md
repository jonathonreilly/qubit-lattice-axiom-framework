# TM138i. A thermal inverse estimate on the whole plaquette trial space

21 December 2026 UTC. OpenAI Codex rate probe and lead. Working proof extending [CN132i §1](count132i.md) and [BL132i §§1–3](band132i.md). Includes the ordinary physical transfer and its restriction to the neutral sector. Each bound uses all the levels in the indicated sector.

Let $s\ge8$ be even, $V=s^3$, $J=V/4$, period $8\mid B$. Write $T=MKM$ for the isotropic Wilson SU(2) transfer in the convention of CN132i with both half weights, normalized one-edge convolution and vertex gauge invariance. Optionally impose also the average over eight flat spatial flips. Let $\lambda_i>0,\psi_i$ be its real eigenbasis data on the chosen space, $\lambda_0$ the actual Perron top, $Z=\sum_i\lambda_i^B$. Write powers as extended kernels, zero on the orthogonal complement, so temporal gauge averages and any flat averages are included. The antipodal law is $T^{B/2}(x,y)^2/Z$ with a pointwise square, and $\mu(x)=T^B(x,x)/Z$ against probability Haar. These are precisely $Q$ and $P$ of [PF138i](pins138i.md).

## 1. Inverse energy of multiplication

Use the $J$ edge-disjoint plaquettes with marks of CN132i §1. For $\beta\ge1$ put $m=\lfloor\sqrt\beta\rfloor$ and $f_i=\cos(m\theta_i)$ with $\cos\theta_i=\operatorname{Tr}U_{p_i}/2$. For $0<\beta<1$ put $m=1$. For every real multilinear polynomial $F$ of degree at most $d$ in these variables, with $F_{ij}=\langle\psi_i,F\psi_j\rangle$, we have
$$
 Z^{-1}\sum_{i,j}\lambda_i^B(\lambda_i/\lambda_j)|F_{ij}|^2
                      \le e^{Dd}\|F\|_\mu^2 .                        \tag{1}
$$
Here $D$ is absolute on $\beta\ge1$, finite depending only on $\beta$ otherwise. All monomials up to $d$ may occur together.

Condition on all links of the Wilson circle except the marks on one row, including the two seam labels in the projected law. The marks are independent because no face contains two of them. The six-face tilt has magnitude at most $6\beta$ in quaternion coordinates. Thus each $f_i$ has conditional variance at least $v$, absolute by BL132i (3) when $\beta\ge1$, and one can use $v=e^{-12\beta}/4$ otherwise by Haar domination. If $\partial_S$ denotes ordinary polynomial differentiation once on every variable in $S$, then
$$
     \sum_{|S|=l}\|\partial_S F\|_\mu^2\le
                 \binom dl v^{-l}\|F\|_\mu^2.                         \tag{2}
$$
Indeed condition as above and expand in products of the centered variables divided by their conditional standard deviations. These products are orthonormal. Only products containing $S$ survive in a derivative, their remaining factors are distinct orthonormal products, and the squared cost is at most $v^{-l}$. Count the surviving subsets in each term and integrate. The highest degree shows linear independence of all original monomials.

All one-link multipliers are positive by CN132i, and $M$ is invertible at fixed volume. The eigenbasis is complete on the indicated space and the inverse in (1) is a form. Its numerator is the trace of $T^{B-1}$ against
$$
                    T F T^{-1} F T = M(K F K^{-1} F K)M .
$$
Indeed on $h$ in that space the inverse form at $FTh$ is $\|K^{-1/2}F K M h\|^2$ by substituting $Mu$ in the supremum of $2\langle FTh,u\rangle-\langle Tu,u\rangle$. The operations preserve both symmetries. The bounds below ensure the domain condition. One can work on unrestricted Haar space inside the last parentheses, since the input is invariant and $K$ commutes with the projections.

On each four-edge block $i$ write $K_i$ for its convolution and put
$$
       A_i=K_i f_i K_i^{-1} f_i K_i,\qquad L_i=f_i K_i f_i .
$$
Both are positive semidefinite. Write $K_{S^c}$ for the convolution on all remaining edges outside the blocks in $S$. As operators,
$$
 K F K^{-1} F K=
       \sum_S (\partial_S F)
          \left[K_{S^c}\otimes\bigotimes_{i\in S}(A_i-L_i)\right]
                      (\partial_S F).                               \tag{3}
$$
Expand the pair of monomials. A single occurrence in the left monomial gives $K_i f_i$ and one on the right gives $f_i K_i$, moving it to the opposite side. At a common occurrence select $L_i$ or the residual $A_i-L_i$. Summing over the two monomials restores the two derivatives, with sides interchanged. No commutation of $f_i$ with $K_i$ was assumed.

At $\beta\ge1$, BL132i (5) gives $A_i\le C K'_i$ as forms with $K'_i$ using $2\beta$ on these four edges. It also gives the inverse domain by closure. Moreover $K'_i(Y,Y')\le C' K_i(Y,Y')$ pointwise by the normalization ratio there, and $|L_i(Y,Y')|\le K_i(Y,Y')$. Expand the residuals in (3) into $2^{|S|}$ signed terms. The unsigned operator in brackets is positive and is paired in trace with the positive $M(\partial_S F)T^{B-1}(\partial_S F)M$. Replace every $A_i$ by $C K'_i$ in tensor order **before** passing to pointwise bounds. At $\beta<1$ the inverse-column bound of CN132i §1 gives a finite pointwise absolute bound $C_\beta K_i$ for $A_i$ by Cauchy and the strictly positive kernel minimum, so the direct kernel argument suffices there. Domain control for each monomial follows by tensor products of the individual estimates.

Use absolute values of the two derivatives and the probability law
$$
 Z^{-1}T^{B-1}(Y',Y) M(Y)K(Y,Y') M(Y')\,dY\,dY'.
$$
The power is already projected and has nonnegative kernel, and composition gives both marginals $\mu$. Thus Cauchy bounds each unsigned trace after normalization by $C_1^{|S|}\|\partial_S F\|_\mu^2$. These pairings are justified by the trace-class power and bounded factors, with the last kernels integrated by Hilbert–Schmidt pairing. Equation (2) gives (1) with $D=\log(1+2C_1/v)$.

## 2. No discarded directions and a noise test

Replace $T^{B-1}$ in the proof by the rank-one Perron projection, $Z$ by $\lambda_0$, and $\mu$ by $\psi_0^2$. The two-sided conditional representation of CN132i (1) gives the same (2). Thus
$$
 \langle F\psi_0,(T/\lambda_0)^{-1} F\psi_0\rangle
                   \le e^{Dd}\|F\psi_0\|^2 .
$$
The top is common since strictly positive kernels and symmetry give an invariant unique Perron vector. Min–max now gives at least $\sum_{j=1}^d\binom Jj$ **positive** energies at most $Dd$, even in the neutral sector. Sum in groups to obtain
$$
      V^{-1}\log\operatorname{Tr}P_0(T/\lambda_0)^b
                        \ge\tfrac14\log(1+e^{-Db})\quad (b\ge1).       \tag{4}
$$
Here the trace uses the vertex-invariant transfer. This removes the dimensional loss in BL132i (1)–(2), with a possibly different absolute constant.

Apply independent round-sphere heat to the links of $Y$ for time $t$, giving $Z_t$ as in [FR62 §1](force62.md), marginal $\mu_t$. Let $Q_t$ be conditional expectation from $Z_t$ to $X$, $p_t$ the joint density. Put
$$
 B_t=\begin{cases}e^{20\beta t}&\beta\ge1,\\ e^{12t}&\beta<1,\end{cases}
 \qquad q=e^{-DB}/(1+B_t^2/v).
$$
For singular values starting at one,
$$
 \sigma_{\sum_{j=0}^d\binom Jj}(Q_t)^2\ge q^d,\qquad
       \int\frac{p_t^2}{\mu\mu_t}\ge(1+q)^J .                           \tag{5}
$$
This also holds with the extra random flip on $X$ in law $A$ since the tests on that side are invariant.

Indeed use the thermal weights $\lambda_i^B |F_{ij}|^2/(Z\|F\|_\mu^2)$ for nonzero $F$. They sum to one by completeness as multiplication preserves the sector. Jensen for $x^{-B/2}$ at $x=\lambda_i/\lambda_j$ and (1) give
$$
 E[F(X)F(Y)]=Z^{-1}\sum_{i,j}\lambda_i^B
        (\lambda_j/\lambda_i)^{B/2}|F_{ij}|^2
                  \ge e^{-DdB/2}\|F\|_\mu^2 .                        \tag{6}
$$
Invert the heat just on the plaquette polynomial. With dimension subscripts and $\chi_0=0$, $f=(\chi_{m+1}-\chi_{m-1})/2$. The two heat rates on four links are $4m(m+2)$ and $4m(m-2)$ when present. Thus the input
$$
        \widetilde f=e^{4m(m+2)t}[f+(1-e^{-16mt})\chi_{m-1}/2]
$$
has conditional mean $f(Y)$ and sup norm at most $B_t$ by $1+8m^2 t\le e^{8m^2t}$, using just the first term for $m=1$. Substituting these inputs in $F$ gives $G$. The errors on different blocks are independent centered variables given $Y$ with variances at most $B_t^2$. Expand to get $E[G\mid Y]=F$ and
$$
               \|G\|_{\mu_t}^2\le(1+B_t^2/v)^d\|F\|_\mu^2
$$
by (2). The substitution is injective. Pair $Q_tG$ with $F$ and apply (6), then min–max. At $t=0$ omit the denominator of $q$. Summing squared singular values gives (5).

Even at finite noise, a subexponential second-moment comparison to independent marginals at fixed coupling and period is impossible as $V\to\infty$. This does **not** lower bound the normalized geometric tilt in FR62 by the second moment. Nor does the count lower supply the necessary upper on the number of low energies. The constants remain in lattice time units. No independent review.
