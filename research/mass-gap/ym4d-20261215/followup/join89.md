# HS89. Retaining the leading mutual information under heat

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof after [GS89](subtract89.md) d3f9be068. Independent verification open.

Use the finite ordinary Wilson circle, frame convention, sizes, fixed coupling, norms and approximations in GS89 §1. In this calculation we need no Gaussian estimate (2) there. Heat all links of $J=(X,Z)$ to $O=(U,V)$ for time $0<t\le1$ by the sphere Laplacian. As in [TZ88 §1](tangent88.md), $P$ now denotes the law of $(O,A,C)$, $R$ retains its two one-arc marginals and makes the arcs independent at fixed $O$. All comparisons to $Q$ identify the displayed coordinates with the clean coordinates. Let
$$
 z=\|m-E[m\mid O]\|^2,\quad
 \sigma=\|\Sigma\|^2,\quad \mathcal E=e+B^{30}t^{1/4}.
$$
Here $e$ is the GS89 sum of the value and derivative errors of $u=g-v$ and the scalar $(\Gamma,\Sigma)$. We obtain
$$
 \boxed{\ \left|z/(2t)-\|Dm\|^2\right|\le C_\beta\mathcal E,\qquad
      \frac{I_P(A;C\mid O)}{nt^2}\ge 2\sigma-C_\beta\mathcal E.\ }   \tag{1}
$$
Both statements keep the true two arcs. The first has **squared** approximation cost. In particular we can improve the modulus in JP88. The factor $B^{30}$ is a loose counting bound.

## 1. Small sets at the noisy pins

We record the estimates used below. In calculations with the original experiment write a bar for prediction given $O$. Replacing the pin input of any smooth component with at most $B$ pin variables and bounded first derivatives by $O$ costs $O_\beta(B\sqrt t)$ in scalar second norm by the single-link heat displacement. For a product of a first-arc and a second-arc test at the original $J$, the change of expectation on going from the actual to the independent join is the expected conditional covariance given $O$ of their two means at $J$. The corresponding assertion for tests evaluated at $O$ has their means given $J,O$ instead. This follows by conditioning first at the clean pins.

For the first-arc functions $a_i$, $(Da)_{ij}$ and any product of two force components, the predictions given $J$ have small variation given $O$. More precisely, write $b_w=E[w\mid J]$ and bound $\|b_w-\overline{b_w}\|$ in scalar second norm. For a force component the bound is $C_\beta\sqrt t$ by [JP88 §2](joint88.md), including its crude estimate, and spatial symmetry. It is also $C_\beta\sqrt t$ for each fixed frame derivative of a force component. Only the temporal transport requires proof.

Indeed take two independent copies of $J$ given $O$. Fix the other links of each, the displays off a chosen link $i$, and the two left rotations from the clean link to its display. Vary the common displayed link $x$. The conditional density of $x$ relative to Haar is bounded above and below by constants depending only on $\beta$. In the joint density the pin factors are the two clean pin densities at the inverse rotations times $x$, divided by the displayed pin density, with heat factors constant. Each of those three densities has bounded single-link log derivatives by heat commutation and bounded complete scores. After rotating into the $x$ frame, compare the two predictions of the unit temporal transports. The tangential difference is a difference of the gradients of log exponential integrals as in [RC76 §§1–2](recovery76.md). Remove the half spatial term of each force. Its difference costs $O_\beta(\sqrt t)$ in second norm by bounded incidence and the heat displacements in the two copies. Changing frames has this cost too. Apply the normal derivative inequality there, valid for *any* two probability mixing measures by the proof of (4)–(5), and the bounded density comparison just proved. Integrate back and undo the rotations. This gives the assertion, since the temporal term and all its fixed derivatives are linear in the same transport with smooth on-link coefficients.

The variation of $(Dm)_{ij}$ costs $O_\beta(t^{1/4})$. Use the same paired representation now at link $j$. Differentiate the difference of the two $m_i$ with both frames varied by the common displayed rotation. In the resulting derivatives the directions differ from the fixed frame by rotations with second norm distance $O(\sqrt t)$ from identity. The second individual derivatives of $m_i$ are bounded uniformly by differentiating the conditional density, and the conditional density of $x$ has bounded score. Integration by parts on $x$ therefore bounds the first derivative square by a constant times the second norm of the original difference. This proves the estimate. Since $\Sigma=Dm-E[Da\mid J]$, it holds for the means of $a_i a_j$ as well. It holds also for the means of $(Da)_{ij}a_k$ by the same differentiation of the mean of $(Da)_{ij}$ and subtraction of the direct second derivative and product of means. These arguments only use a fixed number of scalar entries at a time, with no assertion about summing over arbitrary pairs.

We use two more elementary facts.

1. For a hidden block given its deterministic exterior, any bounded entry centered in that block at the pins has displayed prediction $O_\beta(B^4 t)$ if it has bounded first two individual pin derivatives and the same pin support bound. In particular this holds for $a-b$ evaluated at $O$. To see it, condition on $O$ and the exterior. The posterior on $J$ is the product inverse heat law times the original pin density conditional on the exterior, renormalized. Its single-link log tilt derivatives are bounded by conditioning the complete force. Each imaginary displacement has conditional mean $O_\beta(t)$ by a one-link Taylor estimate under the tilt, and squared chord moment $O_\beta(t)$. Taylor expand the hidden conditional mean of the displayed test as a function of the *clean* pins at the displayed pins. Its derivatives obey the same bounds by local differentiation of the block integral. This argument also holds given both exteriors and any previously revealed **other** blocks on the two arcs. For clarity, at the level of products of two imaginary displacements in scalar directions $j,k$ the conditional expectation is $2t\delta_{jk}+O_\beta(t^{3/2})$. Condition on all but their one or two links. Use the product heat covariance $(1-e^{-8t})/4$, zero means before tilting, the bounded ratio and bounded derivatives there, and third chord moments $O(t^{3/2})$. Replacing the geodesic increment by the imaginary displacement costs a quadratic remainder uniformly by compactness.
2. Put $L_O=E[L\mid O]$ using the clean block matrix of GS89. Then
$$
             \sigma-C_\beta\mathcal E\le\|L_O\|^2\le\sigma.         \tag{2}
$$
Indeed $\|\Gamma_*\|^2\le e$ and $\|Dm-Dv\|^2\le 2\|Du\|^2+2\|\Gamma\|^2$ by conditional differentiation. Predict $L$ by $Dv(O)-E[Da\mid O]$. The squared error is at most $C_\beta(e+B^3 t)$ by the preceding entry estimates and the support and derivative bounds on $v$. Use $\|L\|^2\ge\sigma-2e$ and orthogonality. This avoids a square root loss from estimating the two norms separately.

## 2. A lower bound on the cost of joining independently

Reveal the common deterministic exteriors on both sides first. By the chain rule
$$
 I_P(A;C\mid O)\ge
    \sum_D I_P(A_D;C_D\mid O,G,G_C,(A_{D'},C_{D'})_{D'<D})
$$
in any fixed order of the hidden blocks. Indeed discard the cross terms with the two exteriors and then at each step discard the information between one current block and the rest of the other side conditional on its current block. Given the conditioning list for one summand use the block part $K_D$ of $K_*=(a-b)\cdot(c-b_C)$, evaluated at $O$. Use $2tK_D$ as a test of the joint law against the product of its conditional marginals.

For the joint expectation at given $J$ the two factors are independent, with conditional means zero at $J=O$. The derivatives of the means in the clean pins with displayed arguments held fixed are $V_D$ and $V_{C,D}$ there, by differentiating the block weights. The displacement estimates in §1 therefore give for the joint mean
$$
            2t\operatorname{tr}(V_D V_{C,D})(O)
                       +O_\beta(B^8 t^{3/2}).
$$
Under the product of the marginals the mean is $O_\beta(B^9 t^2)$ by §1, and the second moment is $\operatorname{tr}(V_D V_{C,D})(O)+O_\beta(B^6\sqrt t)$ by the same expansion of individual entries. The third cumulant at any tilt is bounded by $C_\beta B^3$, since $|K_D|\le C_\beta B$. The entropy inequality gives a lower bound $2t^2\operatorname{tr}(V_D V_{C,D})(O)-C_\beta B^{10}t^{5/2}$ per block. Drop blocks with no random force and sum at most $3n$ others. In the true expectation replace $O$ by $J$ in the coefficient by the displacement bound, then use the iid arcs at $J$. The normalized trace gives $\|L\|^2$. This proves the second part of (1).

Let $S=\operatorname{div}F+|F|^2$, the full pin Laplacian ratio. For scalar extensive fields use $\langle S,H\rangle=E_Q SH/n$. By TZ88 (4) and its derivative proof,
$$
 D(R\Vert Q)/n=D(P\Vert Q)/n-I_P(A;C\mid O)/n
 \le t^2\{\langle S,S\rangle/2-2\sigma+C_\beta\mathcal E\}.       \tag{3}
$$
Indeed $E_{P_w} S/n=w\langle S,S\rangle+O_\beta(w^2)$ by applying the Laplacian twice to the local sum and integrating by parts at zero. Drop the negative relative Fisher term and integrate.

## 3. The test in the opposite direction

Let $p_a=E[a(O,A)\mid J,O]$, $z_a=\|p_a-\overline{p_a}\|^2$. Then
$$
 \begin{split}
 z_a &= z+2t(\sigma-\|Dm\|^2)+O_\beta(t^{3/2}),\\
 (E_P-E_R)S/n&=2z_a,\\
 (E_P-E_R)H/n&=z_a-2t\sigma+O_\beta(t\mathcal E).                 \tag{4}
 \end{split}
$$
The first and last follow from [QR88 (5)](rate88.md) on the two ends as in JP88 §2. For the first take both components equal to $a$, with $B_a=E[Da\mid J]=Dm-\Sigma$. For the last replace the first component by $g$, with $B_g=Dm-\Gamma$. The change in the coefficient of $2t$ is $(B_g-B_a,B_a-Dm)=-\sigma+(\Gamma,\Sigma)$. The plane-only $v$ drops out. For the middle identity only $2a\cdot c$ changes.

Use velocity $w=F-4u$ and weighted divergence $Z_0=S-4H$. Flow the pins for time $t$. Add to the log density change and log Jacobian the conditional tilt **$-2t K_*$** at the moved point with its $Q$ conditional log normalizer subtracted, given moved pins and both exteriors. As in GS89 the exponential integrates to one. By the entropy inequality,
$$
 \begin{split}
 D(R\Vert Q)/n\ \ge\ &
   t E_R(Z_0-2K_*)/n + t^2 E_R\big\{
       w\cdot D Z_0/2-2 w\cdot D K_*
                    -2\operatorname{tr}(V V_C)\big\}/n
                              -C_\beta B^{10}t^3.                 \tag{5}
 \end{split}
$$
For the remainder use the block cumulant and flow bounds of GS89 §3. Adding $F$ to the velocity only adds bounded local entries and derivatives. We justify all replacements of $R$ in (5).

* $E_R K_*/n=O_\beta(B^8t^2)$ by §1 and conditional independence at $O$. Also $E_R\operatorname{tr}(V V_C)/n=\|L_O\|^2+O_\beta(B^5\sqrt t)$ by the same independence and replacement of inputs in the entries.
* In $E_R w\cdot D Z_0/n$ one may return to $Q$ with error $C_\beta B^8 t^{1/4}$. To verify this expand $D(\operatorname{div}w+F\cdot w)$ and multiply by $w$. The second-arc factors in mixed terms are entries of $c$, its first two derivatives, products of two entries of $c$, or products of a first derivative with an entry. Terms with all three factors in the second arc already have the correct one-arc marginal after returning the pins to $J$. The means of the listed factors at $J$ have the variation bounds in §1. The first-arc factors can be arbitrary bounded entries of the tests and their first two derivatives. For the input replacement in a mixed product under $R$, attach a separate clean pin draw to each arc conditional on that arc and $O$, independently between arcs. Use the conditional covariance estimate in §1 for each resulting product. There are at most $C B^3$ terms per output. Thus the coefficient is $-\langle Z_0,Z_0\rangle$ up to that error by integration by parts.
* For $E_R w\cdot D K_*/n$ first return the inputs in the products to $J$ as in §1. Under the independent join the new factors on the two arcs are now predicted separately given $O$. The predictions of $a-b,c-b_C$ vanish. Those of $D(a-b),D(c-b_C)$ are $-L_O$ by the formula for $Db$. The prediction of $(a-b)a^\top$ is $L_O$, and that of $(a-b)u^\top$ is $E[\Gamma-\Gamma_*\mid O]$ by nested projection. Thus the result is
$$
 -2\|L_O\|^2+4(L_O,E[\Gamma-\Gamma_*\mid O])+O_\beta(B^6\sqrt t)
                    =-2\sigma+O_\beta(\mathcal E).
$$
For the last equality, $(L,\Gamma-\Gamma_*)\le e$. Subtract the inner product of the two prediction errors, of sizes at most $C_\beta\sqrt{\mathcal E}$ by (2) and $\sqrt e$ by the covariance order. This use of the same two records is essential.

For the heat expansion of $Z_0$ use the BX88 predictors with bounded individual pin derivatives through order five. This follows by the identical finite-order quotient argument of BX88 §§1,3. Five derivatives of the hidden likelihood involve at most a fixed number of observation coordinates with uniformly bounded moments after noise averaging. For the plane quotient one commutes five derivatives and uses the complete Gibbs density ratios for those specified directions. Thus two Laplacians acting on $\operatorname{div}u$ are allowed.

Finally $E_P Z_0/n=t\langle S,Z_0\rangle+O_\beta(B^6t^2)$ by heat expansion and $E_Q Z_0=0$. Also $\langle H,H\rangle\le C_\beta e$ by the weighted divergence bound of CT88. Since
$\langle S,Z_0\rangle-\langle Z_0,Z_0\rangle/2=\langle S,S\rangle/2-8\langle H,H\rangle$,
substitution of (4) in (5) gives
$$
 D(R\Vert Q)/n\ \ge\
 t^2\{\langle S,S\rangle/2-6\sigma-C_\beta\mathcal E\}+2t z_a .
$$
Comparison with (3) yields $z_a\le 2t\sigma+C_\beta t\mathcal E$.

For the lower bound on $z$, differentiate the heat quotient as in [JP88 (8)](joint88.md). At each $0<w'\le t$ the derivative matrix of the displayed prediction is the prediction of $Dm$ plus twice the posterior covariance of $m$. The symmetric part of the former is bounded below by $-C_\beta I$ from $Dm=E[Da\mid J]+\Sigma$. The latter covariance has normalized trace at most $C_\beta w'$ by the crude bound. Predicting $Dm$ by $Dv$ at the display gives squared error at most $C_\beta(e+B^3w')$. Hence the integrated derivative square divided by $t$, which is $z/(2t)$, is at least $\|Dm\|^2-C_\beta\mathcal E$. Together with (4) this proves (1). The same comparison, retaining the covariance square, gives
$$
 \frac1t\int_0^t\left(\|\operatorname{Cov}(m\mid O_{w'})\|^2+
   \|D E[m\mid O_{w'}]-Dm(J)\|^2\right)dw'\le C_\beta\mathcal E.   \tag{6}
$$

This calculation starts with conditionally iid clean arcs. At a positive noise time those arcs carry the information just bounded below. Restarting (1) at such a time without charging for it is unjustified.
