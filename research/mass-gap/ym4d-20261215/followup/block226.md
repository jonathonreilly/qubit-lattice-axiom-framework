# BI226. Charging the full row prediction at the scale of the action

27 December 2026 UTC. Same-family working deduction from [GT226 (1)](gram226.md), [QL221 (6)](likelihood221.md), and the ordinary-cut premises of [PS222b](physical222b.md). Use the same translation-invariant Wilson SU(2) Gibbs law for all expectations. On a spatial local limit take stationary time first. Put $F=h_B-Eh_B$, the magnetic sublist of [PS224 (1)](physical224.md) at a site, including the factor $\beta/24$. A fixed real linear combination of finitely many spatial face actions also works in §§1–2. Write $P$ for the whole-row positive Markov contraction, $\nu_F$ for the spectral law, and
$$
 q_*(u)=\liminf_{s\to\infty}s^{-3}I(X_0|_{[1,s]^3};X_u|_{[1,s]^3}),\qquad u\ge1.
$$
Restrictions retain links by starting sites. A liminf over sides divisible by eight is unchanged by monotonicity of the unnormalized information and rounding sides down. Constants are independent of $\beta\ge2$, the waiting time and the averaging length. Information is in nats.

## 1. Trade time resolution for admissible coefficients

For any integer $b\ge1$ put $Y_k=P^{u+kb}(I-P^b)F$, $k\ge0$. Then
$$
 \boxed{\quad
 q_*(u)\ge c\sum_{k\ge0} E\min(Y_k^2/b,|Y_k|).
 \quad}                                                         \tag{1}
$$
In particular for $b\ge C\beta$, since $\|Y_k\|_\infty\le C\beta$,
$$
 q_*(u)\ge {c\over b}\sum_{k\ge0}\|Y_k\|_2^2
       ={c\over b}\int z^{2u}\frac{1-z^b}{1+z^b}\,d\nu_F(z).       \tag{2}
$$
The atom at one drops out. The cost is comparable to $1-z$ for $b(1-z)\le1$. This removes the $\beta^{-2}$ penalty of [PS222b (2)](physical222b.md) throughout the slow range at every wait, at the cost of reduced sensitivity to faster components.

**Proof.** Take $K$ consecutive blocks of length $b$ on the earlier arm, $D_{i,k}=F_i(X_{-kb})-F_i(X_{-(k+1)b})$ at spatial translate $i$. Use $Y_{i,k}^{(n)}=E[D_{i,k}\mid X_u\text{ on a side-}n\text{ patch at }i]$ before taking the row limit. Use all centers with the patch and the fixed support inside the comparison cube. There are $s^3+O_n(s^2)$ of them. Let
$$
   z_{i,k}=\lambda\,\operatorname{sign}(Y_{i,k}^{(n)})
                   \min(|Y_{i,k}^{(n)}|/b,1).
$$
Under the product of subprobabilities in QL221 (6), hold the later arm fixed. The earlier arm has the two $\sqrt p$ ends of unit second norm, the actual Perron divisor, and no repeated conditioning. Telescope each $D$ through its own block. GT226 (1) gives an integral at most one for the exponential of
$$
          \sum_{i,k} z_{i,k}D_{i,k}-C b\sum_{i,k}z_{i,k}^2 .
$$
The later arm has mass at most one. Use the entropy inequality with the true joint law, whose log-density cost against this product is at most $i_{s,u}+C_\beta(u+2Kb)s^2$ by QL221 (6). Conditional expectation changes $D$ into $Y^{(n)}$ in the linear term. For fixed $0<\lambda\le\min(c_{\rm tilt},1/(2C))$ the expected gain dominates $\lambda/2$ times the expected minimum in (1) per position. Divide by $s^3$ and send $s$ to infinity at fixed $\beta,u,b,K,n$, then $n$ to infinity by conditional projection, and $K$ to infinity last. The identification of the whole predictor uses the ordinary row identity as in PS222b §2. Sum the squares geometrically to obtain (2).

A pointwise uniform bound for conditional predictions was used only in (2). The multiplication of block length by the squared coefficient in (1) is necessary in this proof. Applying the small-coefficient estimate directly to $Y_k$ would not be justified.

## 2. Return at the same divisor

Let $A_u=\int_{[0,1)} z^{2u}d\nu_F(z)>0$. Take $b=\lceil C\beta\rceil$ in (2) and write $p_u$ for the probability $z^{2u}d\nu_F(z)/A_u$ off one. Then
$$
 E_{p_u}(1-z^b)\le C' b q_*(u)/A_u,\qquad
 {A_{u+j}\over A_u}\ge
 \big(1-C' b q_*(u)/A_u\big)_+^{2j/b},\qquad 2j\ge b .            \tag{3}
$$
This is Jensen on $z^b$. For $\beta_m\asymp\log m$, a bound $m q_*(u)/A_u\le K$ at any waits $u=u(m)$ therefore gives a positive lower at $j=\lceil Tm\rceil$ for each fixed $T>0$. It costs no extra power of $\beta_m$ and requires the same law and actual centered return in the denominator. This is a lower on survival. A uniform **upper** below one on the slowest survival is still required. For example, if $m q_*(u)/A_u$ tended to zero along some late waits, (3) would force survival tending to one for those normalized states at any fixed physical increment. Their presence in a total matched limit would still require an argument.

## 3. A lower with no coupling prefactor

On the magnetic comparison inputs of [PS224 §6](physical224.md#6-products-physical-scale-and-checks) and [PS224b](physical224b.md), let $R=\lfloor\beta^{4/15}\rfloor$. Then for large $\beta$ and **all** integer $u\ge1$,
$$
          q_*(u)\ge c R^{-9}\exp(-Cu/R).                            \tag{4}
$$
Choose $b=\lfloor c_*R\rfloor$ with $c_*>0$ fixed sufficiently small. For $j=1,2$ the moments
$$
       M_j=\int z^{2jb}(1-z^b)^2\,d\nu_F(z)
$$
are comparable to $R^{-8}$ by positive second differences of the leading magnetic return, evaluated through $6b$. The free coefficient is strictly positive and the relative comparison errors can be made small at those finitely many lags by choosing $c_*$ small first. The atom at one cancels. By monotonicity for $u\le b$, and Jensen under the probability proportional to $z^{2b}(1-z^b)^2d\nu_F$ for $u\ge2b$ (use $M_2/M_1$), we obtain
$$
        \|Y_0\|_2^2=\int z^{2u}(1-z^b)^2d\nu_F
                    \ge cR^{-8}e^{-Cu/R} .
$$
For $b<u<2b$ use $M_2$. The exponential moment of the point action and conditional Jensen give $E e^{c|Y_0|}\le C$ uniformly. Thus the part of its squared norm where $|Y_0|> b$ costs at most $C e^{-c b}$. For $u\le c' R^2$, with $c'$ small, this is less than half the last lower for large $R$. The first term of (1) proves (4) there. At larger waits the same term is at least $c\|Y_0\|^2/\beta$ by the deterministic range. Since $\log(\beta/R)=o(R)$ and $u/R\ge c'R$, the lost factor $R/\beta$ is absorbed by increasing the absolute exponent constant. A fixed additive error would not survive arbitrarily late waits.

The rate $1/R$ is still in lattice units. At logarithmic running $R\ll m$, so (4) allows a physical mass and does not supply it. At $m=o(R)$ the separate ordered-scalar conclusions of PS224b concern a different tuning. Neither route identifies a nontrivial total interacting construction here.

## 4. Avoiding the full row identity for the spectral lower

There is a version with different inputs. Assume translation and time reflection invariance, the positive reflected transfer on local words, the Wilson DLR specification, and
$$
   \lim_{n\to\infty}\limsup_s s^{-3}\log\operatorname{Tr}T_s^n=0     \tag{5}
$$
at **fixed** coupling, as in [QL221 §3](likelihood221.md) with its [SH170i input](heat170i.md). Then the spectral lower (2), with the integral in place of the conditional formula, and (3)–(4) with their extra premises still follow. This proof need not identify the entire row as a Markov state. It uses no rate in (5).

Fix $w=Kb,u,n$. Let $A$ be the side-$s$ earlier arm $[-w,0]$, $X$ its initial row, $Y$ the side-$s$ row at $u$, $Z$ the one at $-w-n$. Enlarge the observer to $\mathcal B$ consisting of the whole row at $u$ and the exterior of a finite box symmetric about that row and large enough to contain the side-$s$ strip $[-w-n,u]$ and its time reflection strictly inside. Conditional on this information the two open halves inside the larger box are independent by DLR. Their conditional means need not be equal at each exterior. For a difference $D$ of §1 and its reflection $\theta D$ in the row at $u$,
$$
 E|E[D\mid\mathcal B]|^2\ \ge\ E[D\,\theta D] .
$$
Use conditional independence and Cauchy, since the two conditional means have the same second norm by reflection of the **law**. The right hand side is exactly the moment $\int z^{2(u+kb)}(1-z^b)^2d\nu_F$ by the reflected transfer.

Write $\mu_A$ for the earlier comparison arm with $\sqrt p$ ends in QL221 (6). Then
$$
 D(\nu_{A,\mathcal B}\Vert\mu_A\otimes\nu_{\mathcal B})
 \le i_{s,u}+i_{s,n}+C_\beta(w+u+n)s^2 .                           \tag{6}
$$
Indeed the marginal divergence of $A$ against $\mu_A$ is a surface term by the path comparison of QL221 (5). Replacing the comparison begun at $p$ by the two square roots has mean log cost zero by equality of the two actual endpoint laws. For $I(A;\mathcal B)$ add $Y,Z$ first. Conditional on them, the remaining observation belongs to the exterior information of the **smaller** open strip between $Z,Y$. The conditional law of the interior given that exterior differs in log density from the periodic spatial bridge by at most $C_\beta(w+u+n)s^2$ since only seam faces change and normalization at most doubles the cost. Hold the tangential endpoint links fixed, keeping crossing temporal links inside. Projection to $A$ and the conditional divergence inequality therefore bound $I(A;\mathcal B\mid Y,Z)$ by this cost. Finally
$$
 I(A;Y,Z)\le I(A;Y)+I(A,Y;Z).
$$
The first term costs at most $i_{s,u}$ plus a surface term by QL221 (6) or the path comparison cut at time zero. In the second term $X$ belongs to $A$. Its information with $Z$ is $i_{s,n}$. Conditional on $X$, the additional cost is bounded by the divergence against the periodic Perron path begun at $Z$ with density $p$, because that comparison makes past and future conditionally independent at $X$. This proves (6) by the divergence chain rule.

Use the clipped coefficients of §1 with conditional means given $\mathcal B$. Their patch dependence need not be local. Against the product reference they are fixed on the observer side. The per-site lower now uses the common reflected second moment and the same uniform tail or range bounds at every retained position. Take the side limit first with $w,u,n$ fixed, then $n\to\infty$ by QL221 (4) and (5) above, finally $K\to\infty$ in (2). There is no exchange of an entropy-density limit with refinement.

## 5. Failure tests and decision

The massless Gaussian comparison in [GT226 §4](gram226.md) has full row information per volume equal to the integral of $-\tfrac12\log(1-e^{-2u\omega(p)})$ in normalized momentum measure. It is of order $u^{-3}$ since $\omega(p)\asymp|p|$ near zero and the rescaled majorant $-\log(1-e^{-c|x|})$ is integrable in three dimensions. The point coordinate has weight $(2\sinh\omega)^{-1}$ in canonical units. For each fixed $b$ the integral divided by $b$ in (2) is also of order $u^{-3}$ since the factor $(1-e^{-b\omega})/b$ cancels the leading singularity. This massless comparison passes the lower and still has late fixed-increment fraction tending to zero. With a positive mass, the ratio of full information at $u+h$ to that at $u$ is at most $e^{-2h\inf\omega}$ by the positive log series. A tensor factor carrying one unchanging sign costs at most $\log 2$ total extra information. It disappears per unit volume and can change the vacuum.

[Finite geometric and adverse-sign tests](gram226.py). [Source comparisons](reading226.md). No independent or formal verification. **Decision** keep (3) for a match on the same law. The estimate changes the prefactor and the resolution of the necessary information cost, without improving the exponential rate in lattice units. At logarithmic running target the actual fractional loss of [EC225 (6)](entropy225.md) and the scalar count in [VT226](tower226.md). A claim of contraction from (1)–(4) alone is defeated by the massless control.
