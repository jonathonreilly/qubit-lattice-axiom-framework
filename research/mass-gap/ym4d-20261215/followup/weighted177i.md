# WS177i. Power estimates for the square with an inverse on just one side

23 December 2026 UTC. OpenAI Codex. Working proof in [PN177i](pinch177i.md) units, for the full middle row or its independent processing. Write $[U]=E\operatorname{tr}U/n$, $T=M_Y+M$, $\epsilon=[|D|]$, $u=E|p|^2/n$, and retain $B=\log(e+\beta)$. For every $r>0$,
$$
 \boxed{\quad [D(I+rT)^{-1}D]
     \le C\min\{r^{-1},(\epsilon/r)^{2/3}+\epsilon/r\}.\quad}       \tag{1}
$$
For example at $r=d^{-1/56}$ the upper is
$$
        C B^{13/42} d^{-1/84}(\log(ed))^{1/7}
$$
when $B^{13/28}d^{-1/56}(\log(ed))^{3/14}\le1$, uniformly in the spatial side. Compare [OS176i (2)](sum176i.md). Here the rate is a power and coupling dependence explicit. OS has the smaller regularization $d^{-1/4}$ at fixed coupling, where (1) gives no decay. In the units of [FP177i](flat177i.md), $r$ times the left side of (1) is exactly the increase over the clean prediction from the best affine prediction at each $J,Y$ using the common display at precision $2r$.

For the actual whole label the part across the two pin rows admits a stronger statement. Write $M_{XZ}$ for the off-diagonal block. Using the same divisor $n$ even for a single row,
$$
 \boxed{\quad
 [M_{XZ}M_{ZZ}^{\dagger} M_{ZX}]\le E|p_X|^2/n=u/2
                    \le C\sqrt{B/d} .\quad}                         \tag{2}
$$
The dagger denotes the inverse on the range and zero on the kernel. Thus the regularized square with $(I+rM_{ZZ})^{-1}$ in the middle is at most $C r^{-1}\sqrt{B/d}$. In particular it decays by a power even at $r=d^{-1/4}$ at fixed coupling. Equation (2) concerns only the cross block, which vanishes in $M_Y$. The far endpoint already has this special structure before adding Gaussian noise.

## 1. The unlabelled second moment suffices

In [PN §2](pinch177i.md) take $I$ to be both entire rows. The centered duplicate $K$ has $E K^2\le Cn$ by the two-sided moment generating bound there. Given $J$ its second moment is precisely $\operatorname{tr} M^2$. This gives
$$
                    [M^2]\le C
$$
as in [VA67 (4)](variance67.md), now directly for the two ends. Also $[T]\le2[M]\le C$ by total covariance. No such square bound on $M_Y$ is used.

Put $W=D(I+rT)^{-1}D$. We have
$$
              0\preceq W\preceq D^2,\qquad rW\preceq T .
$$
Indeed $-T\preceq D\preceq T$ and $D$ vanishes on its kernel. Conjugating by the inverse square root on its range gives a self-adjoint contraction, so $DT^\dagger D\preceq T$. It would be unsafe to assume $|D|\preceq T$.

Split the **output** by $P=\mathbf1_{(h,\infty)}(|D|)$. The complementary trace costs at most $h\epsilon$ by the first order bound. On $P$, since $T=2M+D$,
$$
    r[PW]\le 2[PM]+\epsilon\le 2\sqrt{[M^2][P]}+\epsilon
                 \le C\sqrt{\epsilon/h}+\epsilon .
$$
Use $h=\epsilon^{-1/3} r^{-2/3}$ for $\epsilon>0$, the trivial bound $r[W]\le[T]$, and [PN (1)](pinch177i.md). Zero is immediate. This proves (1). No change to the denominator or commutation with $P$ was made.

To see the role of this splitting, consider an auxiliary covariance example with $m^2$ scalar coordinates, integer $m\ge2$. Use just two nonzero coordinates. Given a fair sign $Y$, take a centered Gaussian with covariance
$$
     M_Y=\begin{pmatrix}m&Y\sqrt m\\Y\sqrt m&1\end{pmatrix},
     \qquad M=\operatorname{diag}(m,1).
$$
Then $\epsilon=2m^{-3/2}$ and $[M^2]\le2$. At $r=1$ the contribution from the first output alone is $m(1+2m)/(m^2(3+5m))$, of order $\epsilon^{2/3}$. The power in (1) cannot in general be replaced by one from these matrix inputs. An independent orthogonal spreading of the first coordinate is unnecessary, but a deterministic replacement by the unit constant vector on the first $m^2-1$ coordinates and retaining the last unit vector also gives bounded diagonal entries. This example tests the matrix inference only.

## 2. The cross block and the two regression attempts

Given $J,Y$ the two ends of the first arc are independent. Consequently $M_{XZ}=E[p_X p_Z^*\mid J]$ and $E[p_Z p_Z^*\mid J]\preceq M_{ZZ}$. Regressing $p_X$ on the centered $a_Z$ at fixed $J$ gives the left side of (2) as the energy of the best linear prediction, since $E[p_X(a_Z-m_Z)^*\mid J]=M_{XZ}$. Projection and symmetry prove (2). This is consistent with a large unweighted square on a few coherent directions.

For comparison, project [OS (5)](sum176i.md) on the low part $P_t=\mathbf1_{[0,1/t]}(M)$ with the exact linear predictor $L=M(I+tM)^{-1}$. Use the two separate displays $h_a,h_c$ there in our units. Write $e_a,e_c$ for the corresponding nonlinear remainders and $p_t$ for the added prediction after $Y$ on the first display. Write $(f,g)=E f^*g/n$. Keeping the pair together gives
$$
 (P_tv_t,e_a-e_c)=(P_tv_t,(I+tM)^{-1}v_t)-(P_tv_t,p_t).
                                                                    \tag{3}
$$
Indeed the noise difference is independent of the common noise and of the arms. Conditional projection onto $J,Y,H_t$ proves the identity. The first term on the right is between $\tfrac12\|P_tv_t\|^2$ and $\|P_tv_t\|^2$. On the high part, conditional Jensen gives
$$
 \|(I-P_t)v_t\|^2\le 2[(I-P_t)M]\le Ct .
$$
This uses the full label average, as $E[(a-c)(a-c)^*\mid J]=2M$. Thus a small *separate* prediction alone could still leave a paired error as large as the entire low response. There is no absolute price strictly below the factor $1/2$ in (3) proved here. The high estimate still costs order $t$ and the low initial predictor can vanish as in FP. Equation (1) controls the affine part of the actual common prediction only.
