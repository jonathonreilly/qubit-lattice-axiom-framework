# HT203. Subtracting the score on the three thermal laws

Working transfer of [HS203 (2)–(4)](outside203.md) to [TA200 §1](thermal200.md), same Wilson conventions. Fix inverse spacing $m$, spatial side $s=mL$, and periods $a=mT$, $b=m\tau$, $d=2b-a$ in lattice steps with $b/a$ bounded above. Assume the sides and these periods even, $s\ge a\to\infty$. At fixed $\beta$ the required lower size thresholds may depend on $\beta$. Write $E_{r,p}$ for the ordinary law at coupling $0<r\le\beta$ and period $p$ on this spatial side. Write $K=G(T)+G(2\tau-T)-2G(\tau)$ for the normalized log heats at $\beta$. The actual Perron terms cancel.

There is a single gauge-invariant scalar $f_{r,R}(x)$ on a box of radius $R+O(1)$, the same translated function at all three periods, such that for $R=\lfloor a/8\rfloor$,
$$
 0\le J\le K=
 s^3\int_0^\beta
 [2b E_{r,b} f_{r,R}(0)-a E_{r,a}f_{r,R}(0)-d E_{r,d}f_{r,R}(0)]
             \frac{dr}{r}
 +O\left(C_\beta s^3 a\exp[-c_0 a/(1+\beta)^{1/4}]\right).          \tag{1}
$$
Moreover, uniformly at large $r$ and all sufficiently large sides (depending on $r$),
$$
 E_{r,p}|f_{r,R}(0)|\le C(\log r)/\sqrt r
                   + C_r\exp[-c_0 a/(1+r)^{1/4}] .                  \tag{2}
$$
Here (2) uses [SQ160i §5](pressure160i.md)'s uniform finite-torus pressure approximation and the single-face exponential bound. For $r\le1$ there is a deterministic bound $C r$. The absolute exponential in (1) concerns the omitted paths alone.

**Proof.** Use the HS203 operators with coupling $r$ on the entire periodic torus of volume $V=s^3p$, all links varied, all vertex colors admitted. For $r\ge1$ choose $\lambda=r^{-1/2}$ and below one choose $\lambda=r^{-1}$. Let $C$ be the differential of the face holonomies in left coordinates, thus $Cw$ has entries $(\delta P_p)P_p^{-1}$ as imaginary quaternions for variations $\delta U_e=w_eU_e$. Its entries are signed rotations. With $Y_p=\sqrt r\operatorname{Im}P_p$, $F/\sqrt r=C^tY$ exactly by differentiating the scalar part. Put $z=AC^tY$, $A=(L+\lambda I)^{-1}$ and $D_0=L-C^tC-GG^t$. Then $-\Delta\le D_0\le\Delta$ with the same type of chord diagonal as HS203 (2), by the same three-links-flat gauge on each face. Since $|\operatorname{Im}P|^2=2h-h^2$, completing the square gives
$$
  2(S-B)=r\sum_p h_p^2+\|Y-Cz\|^2+\lambda|z|^2+
                |G^tz|^2+z^tD_0z .
$$
Use the trace identity of HS203, with $Q_i=-A L_i z/\sqrt r$, to obtain
$$
 2(\operatorname{tr}M-9V/2)
  =-\lambda\operatorname{tr}A
    +\operatorname{tr}(I-G^t A G)
    +\operatorname{tr}\big(A(H+GG^t-L)\big)+\operatorname{tr}Q .    \tag{3}
$$
The second trace reads the $3V$ vertex variables and the first the $12V$ link variables. Define $f_r(x)$ by distributing the two right sides, divided by two, by base site, adding $(9/2)(1-\min(r,1))$ at each site. For $z^t D_0z$ distribute the local signed face forms by face base, each bounded by a constant times its chord times the sum of touched $|z_e|^2$. For $\operatorname{tr}(A(H+GG^t-L))$ use the same local matrix decomposition of $H+GG^t-L$ before multiplying by $A$. This keeps signed entries of each face together. Group all three colors at each base in the trace terms, including the vertex and $Q$ terms. A fixed gauge rotation conjugates these blocks and leaves their traces invariant. Haar integration by parts gives
$$
 E S/V=(9/2)\min(r,1)+E f_r(0).
$$
For $r\le1$ combine the constant and vertex diagonal terms in (3) to cancel the constant term of $\lambda A=I-LA$. Since the row sums in absolute value of $A$ are $O(r)$ all remaining terms are $O(r)$.

In this definition replace each appearance of $A$ by its resolvent killed on exiting the common max-norm box of radius $R+O(1)$ about the base site of the term. Equivalently restrict the Neumann series of HS203 (3) to walks staying inside that box. Every occurrence has a starting index within a fixed distance of the base (use symmetry if needed), including both occurrences in the $Q$ trace since $L_i$ is local. This defines the same gauge-invariant function $f_{r,R}$ on the three tori. One may use a fixed margin of ten and take $a$ sufficiently large. The cutoff does not change the measure in the outside expectation.

By domination of color blocks by the simple eight-neighbor walk, the absolute row-sum error from a local starting point is at most $C\lambda^{-1} E q^\sigma$, $q=8/(8+\lambda)$ and $\sigma$ the first exit time. At $r\ge1$ take $\xi=c_1\sqrt\lambda$ for a sufficiently small fixed $c_1>0$. Then $q(3/4+\cosh(\xi)/4)\le1$. The walks $q^n\exp(\pm\xi(X_{n,k}-X_{0,k}))$ are nonnegative supermartingales. Stop at exit up to any finite time, sum over eight directions and pass to the limit to get $E q^\sigma\le8 e^{-\xi R}$. At $r<1$ use $q^\sigma\le q^R\le8r(8/9)^{R-1}$. Thus even the factor $\lambda$ in the trace has an integrable error at zero. All other coefficients are locally bounded at fixed $r$, with $z=O(r^{3/2})$ entrywise at $r\le1$. The pointwise truncation error is bounded by
$C_\beta\min(1,r)\exp[-c_0 a/(1+\beta)^{1/4}]$.
One can also use $r$ in place of $\beta$ here. Differentiate the three **raw** log partitions using $-ES/r$, integrate from zero where the partitions equal one, and cancel every period-affine term. This proves (1).

For (2), the inverse estimates (3) of HS203 hold on these tori for minimum side at least $r^{1/4}$ at large $r$. Indeed the fraction of scalar flat Fourier modes with symbol at most $u\ge\lambda$ is at most $C u^2$ by counting the four coordinate ranges of length $O(\sqrt u)$, including zero. Dyadic summation bounds the two inverse diagonals. The same positive series domination applies. Thus $E|z|^2\le C V$, $E\|Q\|_F^2\le C V(\log r)/r$ by the derivative calculation in HS203. The potentially negative local contributions of $D_0$ cost $O(V\sqrt{\log r/r})$ in total expected absolute value by splitting each chord at $C_1\sqrt{\log r/r}$ and using $|z_e|\le C\sqrt r/\lambda$ on the tail. The local trace terms involving $H+GG^t-L$ cost $O(V/\sqrt r)$ by the chord bound and the entry bounds on $A$. The negative parts of the vertex diagonals of $I-G^t A G$ sum to at most $2\operatorname{tr}(A\Delta)$, since $G^t A G$ has the same nonzero eigenvalues as $A^{1/2}GG^t A^{1/2}\le I+2A^{1/2}\Delta A^{1/2}$. To see the diagonal estimate, take a trace against the coordinate projection onto the negative entries and bound by the trace of the negative spectral part. This gives $E(f_r(0))_-\le C\sqrt{\log r/r}$. For the one-face exponential moment use [UT188i (2)](uniform188i.md) with any axis of that face taken as time. The kernel order and trace comparison there work for each rectangular torus.

Finally SQ160i §5 gives $p_{s,p}(r)=c_1-(9/2)\log r+\kappa/r+O(r^{-2+\eta})$ uniformly for sides sufficiently large, including at $r\pm1$. Both unit secants therefore imply $ES/V=9/2+O(r^{-1+\eta})$. Taking $\eta<1/2$ and adding twice the negative part proves (2) with room.

[Finite checks](heat203.py) test the square and trace on signed matrix data, the walk inequality and the failure of an absolute bound on the separate expectations to see a common constant. They do not test asymptotic cancellation. The power-running comparison in [TA200 (5)](thermal200.md) forces failure of a strict volume saving for $K$ there, on its own hypotheses. This does not move the fixed-cutoff truncation error past a diagonal limit. A passive static factor adds a constant to $G$ and leaves $K$ unchanged. Same-lineage working argument.

**Remaining test.** For $T\sim C_*\log L$ the discarded paths save a strict volume power at each fixed cutoff, with a uniform exponent margin when $\inf m/(1+\beta)^{1/4}>0$. The full heat still needs a strict saving on the signed integral of the residual in (1). Estimating the three expectation values separately loses the entire volume power, even using (2). This isolates the missing comparison at the same scale, without replacing it by a small-loop or pressure hypothesis. No proof of cancellation on this residual, total matching or physical gap.
