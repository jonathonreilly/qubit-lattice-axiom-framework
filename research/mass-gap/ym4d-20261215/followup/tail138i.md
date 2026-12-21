# HX138i. The signed first omitted term

21 December 2026 UTC. Same-family OpenAI Codex contour probe and lead. Working argument, using [BC138i](band138i.md) and the degree-six classification in [DP138i §2](dispersion138i.md). In the notation and domain of BC138i, $H_N$ the direct sum over momenta,
$$
 V^{-1}\left(\log\operatorname{Tr}R^n-u^{4n}\operatorname{Tr}H_N^n\right)
              =22u^{6n}+O(n C^n |u|^{6n+2}).                         \tag{1}
$$
This tests the sign and multiplicity at fixed $n$. The remainder does not guarantee a sign at arbitrarily late $n$. We give a determinant derivation that can see states absent from the two-point function. The number 22 can also be compared with the six-link contribution in strong-coupling thermodynamics. No state count from a gas model is imposed.

## 1. A trace difference

Use $A=R-|\psi\rangle\langle\psi|$ and $D(z)=I+\sum_{j\ge1}D_j z^j$ from BC138i (3). At each fixed $N$ and real small $u$ we have
$$
 b_n=-n[z^n]\log\det D(z)=\operatorname{Tr}A^n-\operatorname{Tr}(QRQ)^n. \tag{2}
$$
Indeed on the centered space factor $\det(I-zA)$ into the determinant on $Q$ and that of its Schur complement on $B$. First compress to $B$ and a finite subspace increasing to $Q$. The coefficients of the log determinant of $I-zA$ are $-\operatorname{Tr}A^n/n$ by diagonalization. Pass coefficientwise by trace-norm convergence, using the fixed-volume factorial bound in BC138i §3. The finite matrix inverse coefficients also converge by multiplication.

At fixed volume $QRQ=u^6 P_6+O_N(u^7)$ in trace norm. The compressed constant and plaquette terms are of higher order by BC138i §3, and $Q(0)$ is the identity on $P_6$. There are six planar simple six-cycles per site from the oriented choice of long and short axes of a rectangle. Every nonplanar one uses both signs of each axis once, so lies on one unit cube. The omitted two vertices have opposite parity. Each of four antipodal pairs leaves a six-cycle. Each of twelve adjacent pairs leaves a six-cycle with one chord, which cannot be used since the other four vertices have degree two and force all six edges. Thus $\operatorname{rank}P_6=22V$. Equations (2) and $\log\operatorname{Tr}R^n=\operatorname{Tr}A^n+O_{N,n}(u^{8n})$ give coefficient 22 for the difference with $b_n$, divided by $V$.

On a common small complex disk the difference divided by $V$ is bounded by $Cn C_1^n$, by BC138i (2) and the uniformly convergent series for $\operatorname{Tr}\log D(z)$ on a fixed small $z$ circle. The functions are even in $u$ by the spatial signs of DP138i §1, acting on every time slice, including in $C_j$. Remove $22u^{6n}$ and divide by $u^{6n+2}$ on a smaller fixed circle. The maximum principle gives the error in (1) for the comparison to $b_n$.

## 2. The small contour

To compare (2) directly with BC138i's matrix, put $E_j=u^{-4j}D_j$, $S(y)=yD(1/(u^4 y))$. By BC138i (4), $\|E_j\|_b\le C^j |u|^{2j+2}$ for $j\ge2$. The Laurent series on $|y|\ge r=L|u|^2$ with large absolute $L$ gives
$$
                 S(y)=(y-1)I+O(|u|),\qquad S'(y)=I+O(|u|^2).
$$
Thus $S^{-1}$ is bounded in this annulus outside $|y-1|<1/3$.

Inside the band circle factor $S(y)=U(y)(yI-X)$, with
$$
 X=-E_1-\sum_{j\ge2}E_j X^{1-j},\qquad
 U(y)=I-\sum_{j\ge2}E_j\sum_{a=0}^{j-2} y^{-1-a}X^{a+1-j}.
$$
The first equation is contractive on $\|X-I\|_b\le1/5$ since the inverse powers have Lipschitz constants at most $(j-1)(5/4)^j$ there. The second gives $U=I+O(u^6)$ and multiplication telescopes, with the indicated order of factors. In the contour moments of BC138i (5), $Z_1=XZ_0$ since $(yI-X)S(y)^{-1}=U(y)^{-1}$ is analytic inside. So $H_N$ is similar to $X$.

The coefficient $b_n/u^{4n}$ equals the integral of $y^n\operatorname{Tr}(S^{-1}S')$ over a large positive circle divided by $2\pi i$, by expansion at infinity. The extra derivative of $3V\log y$ has zero contribution since $n>0$. Deform to the band circle and $|y|=r$. The first gives $\operatorname{Tr}X^n$ by the determinant factorization. The second costs at most $CV r^{n+1}$ by the norm estimates. Multiplication by $u^{4n}/V$ puts it inside the remainder of (1). This derivation tests the low-band subtraction separately from the logarithm of the full pressure.

No independent verification or bound at large $\beta$. A count of planar and two-face perimeters alone misses the four cycles with antipodal omissions per cube.
