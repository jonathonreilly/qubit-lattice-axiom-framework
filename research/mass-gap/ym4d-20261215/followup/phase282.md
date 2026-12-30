# QP282. One quadratic phase on every Wilson row

30 December 2026 UTC. Use the actual isotropic SU(2) transfer of [PM281](mask281.md), probability Haar, face cost $\beta(1-\operatorname{Tr}U_p/2)$, both spatial half actions and integrated temporal links. Assume the bounds of [SC280 §§1–2](signs280.md) and PM281 §3 with the sharper cap of §4. [Finite controls](phase282.py). Same-family exploratory work. No empirical input or independent check.

## 1. A single amplitude at each adjoint configuration

Let $G=\mathbb F_2^q$, $q=2V+1$, be the chord signs after spatial tree gauge, $F$ its three-dimensional flat kernel, $V=s^3$, $R=T/\|T\|$. Take $s=2M$, $M$ even, $M/m\to A_0\in(0,\infty)$ and $\beta\sim 11\log m/(3\pi^2)$ as in [UV235](outside235.md). One can use either

* $H=G$, $\pi=I$, giving one signed amplitude per adjoint configuration, or
* any complement $H$ of $F$, $\pi:G\to H$ projection along $F$, giving eight amplitudes with the flat group acting on them exactly.

All functions are invariant under common conjugation. Write $U_z$ for the sign action. On a fixed set of $N$ chords put $(-1)^{\eta_e(x)}=\operatorname{sgn}\cos(3\theta_e)$ for $\cos\theta_e=\operatorname{Tr}x_e/2$. Elsewhere use the sign of $\cos\theta_e$. Then $\eta(zx)=\eta(x)+z$ away from null ties. Put $D=|H|$ and $P=D^{-1}\sum_{z\in H}U_z$.

There is a quadratic binary polynomial $q_0$ on $H$ with zero constant term such that, simultaneously for **every** linear $b$ on $H$,
$$
 C_b(x)=(-1)^{(q_0+b)(\pi\eta(x))},\qquad Q_b=C_b P C_b,
$$
as multiplication and composition, satisfy
$$
 \boxed{\quad
 \|D R^{1/2}Q_b R^{1/2}-R\|_j\le\epsilon\|R\|_j,\qquad
 j=M,\infty .\quad}                                                    \tag{1}
$$
Here $\epsilon$ can be $M^{-K}$ for any fixed $K>2$, with
$$
 N=\left\lceil C_K e^\beta (Ve^{-4\beta}+\log M)\right\rceil=o(V).
$$
Using all chords gives $\epsilon\le\exp(-cVe^{-\beta})$. The projection has constant diagonal $1/D$ on each sign fiber. No lift is rejected. The compressed transfer is positive semidefinite but its kernel can have signs. The number of amplitudes counts state variables only. The phase can require global parity computations and the kernel can require exponential work.

## 2. Why a quadratic phase works

Choose a uniform alternating bilinear form $B$ on $H$ by independent strict upper triangular entries in any basis, zero diagonal and reflection. Set $q_0(u)=\sum_{i<j} B_{ij}u_i u_j$. Polarization gives
$$
 DQ_b=\sum_{z\in H}(-1)^{q_0(z)+b(z)} \sigma_{a_z} U_z,
 \qquad a_z=\pi^* B(z,\cdot),\qquad \sigma_a(x)=(-1)^{a\cdot\eta(x)} .
$$
In particular $a_z\cdot z=0$, so every summand is self-adjoint, and zero gives the identity. For every fixed $z\ne0$, $a_z$ is uniform on the annihilator of $\ker\pi+\langle z\rangle$, of codimension at most four in $G^*$. Indeed the linear map from alternating forms to the first row in a basis starting with $z$ is onto all rows with zero first entry. Uniformity survives the invertible basis change.

Let $|a|_N$ count the active entries. The PM281 trace argument, integrating a face-disjoint subset of occurrences on the active chords, gives
$$
 \|R^{1/2}\sigma_{a_z} U_z R^{1/2}\|_j/\|R\|_j
 \le e^{-c e^{-\beta}|a_z|_N} t^{|\delta z|},
 \qquad t=C e^{-\beta}.                                              \tag{2}
$$
Other phases have modulus one. This uses the ordinary twisted integral after taking absolute values of conditional expectations, with SC280 applied only after that step. The same bound holds at infinity by taking even powers to infinity at fixed cutoff. There is no change of form between time slices. For $z\ne0$ the expected first factor is at most
$$
 16\left((1+e^{-c e^{-\beta}})/2\right)^N\le16e^{-c' N e^{-\beta}},
$$
by conditioning the uniform binary law on at most four equations. Sum (2) over all nonzero $z$ and use the full SC280 cycle bound, including the flats. The expectation of the sum is at most
$$
 128\exp(C'Ve^{-4\beta}-c' N e^{-\beta}).
$$
Choose one form achieving at most this value. Triangle proves (1). All signs from $b$ disappeared in this upper. The projection in the full case need not commute with $F$. Its level comparison includes the ordinary charged levels but does not identify their labels on the compressed space. In the complement case $C_b$ commutes with every flat and so does $Q_b$.

A low-rank version is also possible at polynomial accuracy. Choose even $d=O_K(Ve^{-4\beta}+\log M)$ sufficiently large and a uniform $d$-row binary map $L$ on $H$. The expected sum of $t^{|\delta z|}$ on nonzero $z\in\ker L$ is at most $8\cdot 2^{-d}\exp(C'Ve^{-4\beta})$. Simultaneously every nonzero combination of rows of $L\pi$ has weight at least $N/4$ on the active set with failure probability at most $8\cdot2^d e^{-N/8}$, by conditioning on the annihilator of $\ker\pi$. Enlarge constants and use Markov to secure both properties. Take $q_0(u)=\sum_{i\le d/2}(Lu)_{2i-1}(Lu)_{2i}$. Its polar form is nondegenerate on the $d$ outputs, so outside the kernel $a_z$ is such a nonzero combination. The same sum bound follows from (2). Thus this variant computes $d$ checks internally without retaining their values or conditioning on their joint outcome.

## 3. Normalization and a positive alternative

Put $S=Q_b T Q_b/\|Q_b T Q_b\|$. By swapping an operator and its adjoint in their product, min–max and (1),
$$
 \left|\log\frac{\operatorname{Tr} S^M}{\operatorname{Tr}R^M}\right|
 \le 4M\epsilon,\qquad
 \sup_i|\lambda_i(S)-\lambda_i(R)|\le 2\epsilon/(1-\epsilon).
                                                                         \tag{3}
$$
Indeed the nonzero eigenvalues before separate normalization agree up to the factor $D/\|T\|$ with those of the sandwiched compression. Apply (1) separately to the two norms and divide. For every $v$ in the $[\lambda,1]$ band of $R$, $\lambda>0$, applying (1) to $R^{-1/2}v$ gives
$$
 |D\|Q_b v\|^2-\|v\|^2|\le(\epsilon/\lambda)\|v\|^2 .
$$
This includes any normalized survivor in that band after arbitrarily long waits. No uniform approximation of arbitrarily high powers by an additive one-step error is asserted.

For any flat-character projector $\Pi$ the one-amplitude version still permits testing that sector with $Q_b T\Pi Q_b$. Indeed sandwich (1) by $\Pi$ and exchange factors, using commutation of $R$ with $\Pi$. The ordered eigenvalues of $Q_b T\Pi Q_b/\|Q_b T Q_b\|$ differ from those of $R\Pi$ by at most $2\epsilon/(1-\epsilon)$. This uses the common ordinary divisor and does not split the one-amplitude space into literal flat characters.

A positive variant with one amplitude follows already from PM281 if a rare restriction is acceptable. Take the low-rank construction with $H=G$ and put $H_0=\ker L$. For a fixed $d$-bit value $u$, take
$$
 \widetilde Q_u=1_{\{L\eta=u\}} |H_0|^{-1}\sum_{z\in H_0} U_z ,
 \qquad \widetilde D=2^q.
$$
This is an orthogonal projection since the factors commute. At each adjoint configuration the permitted lifts form one $H_0$-orbit. Orthogonality gives
$$
 \widetilde D\,\widetilde Q_u
   =\sum_{z\in H_0}\sum_{w\in\mathbb F_2^d}(-1)^{w\cdot u}
                          \sigma_{L^*w}U_z .
$$
For $w=0$ the nonidentity terms are small by the kernel sum. For the remaining terms use (2) and the minimum active weight, at total cost at most $(1+\epsilon/2)2^d\exp(-cNe^{-\beta}/4)$ after making the kernel sum $\le\epsilon/2$. Increase $C_K$ as needed. This proves (1) and (3) for every $u$ with the modified $Q,D$. The mask accepts $2^{-d}$ of the signs per adjoint and loses literal flat equivariance. The construction differs from PM281 by retaining a single coset instead of its eight translates.

The change of phase has a cost even in an exact replay. At one adjoint row there are $D$ terms in each signed amplitude in the orbit basis. The squared amplitude includes cross terms between **different** lifts. Forcing the two lifts to agree replaces $DQ_b$ by its diagonal, the identity, and therefore cannot check (1). At $M$ steps a cycle convolution uses $M$ copies of the same projected kernel with periodic pairing. A single closed path cannot be reused as independent replicas. The factor $M$ in (3) charges this power before any statistical inference.

## 4. A necessary polar rank for the simultaneous estimate

Suppose (1) at infinity holds for every $b$ for some $q_0$ with polar form $B$ of rank $r$. Put $K_0=\ker B$ inside $H$. On $K_0$ the restriction of $q_0$ is linear. Average the expansion in §2 over all linear $b$ extending that restriction. The result is $\sum_{z\in K_0} U_z$ since precisely those $z$ have $a_z=0$, and the other coefficients vanish on averaging. Test the sandwich on the positive unit Perron vector $\Omega$ to get
$$
 1+\epsilon\ge\sum_{z\in K_0}\langle\Omega,U_z\Omega\rangle
 \ge 2^{-r}(1+e^{-5.37\beta})^{cV}.                                   \tag{4}
$$
Indeed use the single-seam packing from [PM281 (4)](mask281.md), itself using [OB281 §4](obstruction281.md). The $n\ge cV$ packed signs are independent modulo flats by disjoint coboundaries. Project them by $\pi$ into $H$, preserving their overlaps since flats fix $\Omega$. Imposing $K_0$ on their span costs at most $r$ equations. Every packed subset of size $l$ gives overlap at least $y^l$, $y=e^{-5.37\beta}$, by the same Haar-preserving changes and Jensen before sending the temporal length to infinity at fixed cutoff. On expanding the equations into dual characters, each term in the enumerator is $(1+y)^{n-j}(1-y)^j$ for some $j$ and thus nonnegative. The trivial term gives (4) after division by the number of characters. All other Perron overlaps in the sum are nonnegative.

Thus vanishing uniform error forces $r\ge cV\log_2(1+e^{-5.37\beta})-o(1)$, growing faster than $m$ at this tuning. Eliminating the stored signs has a real cost in the phase. This necessity is for all linear offsets before separate norm division. It does not apply to one selected offset or to the separately normalized heat.

### Positive weights and rarity

A similar loss is necessary for a whole family of positive compressions, even with strictly positive weights. Keep $H=G$ and any surjective syndrome $L:G\to\mathbb F_2^d$ with
$$
 \Delta=\sum_{w\ne0} e^{-c e^{-\beta}|L^*w|_N}=o(1)
$$
using the constant from the single-seam phase estimate of PM281 §4. This includes the well-spread $L$ above. Take any $f\ge0$ on the syndrome with uniform square mean one. Write $A(x)=f(L\eta(x))$, $Q=A P A$ with $P$ the average over $G$. This is an orthogonal projection of rank one per adjoint since $P A^2 P=P$. Let $\mu$ be the uniform mean of $f$. If the operator estimate (1) holds with vanishing error for this $Q$ and $D=2^q$, then
$$
        1+\epsilon\ge (1-\Delta)\mu^2(1+e^{-5.37\beta})^{c_0 V}.           \tag{5}
$$
Here $c_0>0$ is a packing constant. Indeed the multiplier on $U_z$ in $DQ$ is $f(u)f(u+Lz)$ at $u=L\eta$. This nonnegative function has every Fourier coefficient bounded in absolute value by its constant coefficient $\rho(Lz)$, where $\rho(v)=E_u f(u)f(u+v)$. The single-seam PM281 argument gives a Perron overlap at least $(1-\Delta)\rho(Lz)\langle\Omega,U_z\Omega\rangle$. This uses the phase estimate relative to the positive overlap before replacing the latter by any upper bound. Every overlap is nonnegative. Sum just the packed subsets of §4 with weight $y^{|S|}$. By orthogonality $\rho(v)=\sum_w\widehat f(w)^2(-1)^{w\cdot v}$. Each signed packed sum is nonnegative by the same product formula as for (4). The trivial frequency gives (5).

Consequently the projection's normalized squared amplitude on each fiber puts at least $1-\mu$ of its mass on the set $f>1$ of Haar proportion at most $\mu$, since $f^2\le f$ off that set. Thus the cost of positivity here persists for arbitrary nonnegative syndrome weights without an exact rejection rule. This conclusion uses the fixed form of $A$ and the attenuation hypothesis. It does not assert rarity for general positive kernels or after changing the scalar normalization.

## 5. Tests and decision

For a perturbation take $q_0=b=0$ and $H=G$. Every flat fixes the positive Perron unit, so the seven nonidentity flats alone force error at least seven in (1) at infinity, by nonnegativity of the other overlaps. For comparison, tensoring the compressed and original transfers with a retained independent factor preserves (1) and multiplies both heats by the same heat. A bit of ratio $e^{-1/m^2}$ gives $2-o(1)$ even with tiny stationary visibility. A static doublet gives two. The even massless Gaussian of [OR263 §5](orbit263.md) gives excited heat above $1/9$. A fixed positive physical energy contributes $e^{-\mu A_0}$ at the limit. Thus a strict upper below $10/9$ at some sufficiently large fixed $A_0$ would still discriminate these cases and imply [OR263 (1)](orbit263.md) for the original transfer.

**Decision.** Test this upper on the one-amplitude kernel or keep the complement if exact flat labels are needed. The construction escapes the common linear character obstruction by changing the signs within each orbit. It does not determine the bias after normalizing a fixed linear character, or prove the physical heat upper, simple vacuum, total interacting match or gap.

**Source.** The phase is the binary graph-state construction. See M. Hein, W. Dür, J. Eisert, R. Raussendorf, M. Van den Nest and H.-J. Briegel, [Entanglement in Graph States and its Applications, p. 31](https://arxiv.org/pdf/quant-ph/0602096#page=31) on the quadratic Boolean representation. We use only the explicit polarization above. Main and open-PR search for Wilson quadratic phase gave no matching comparison. The Wilson attenuation and normalization come from PM281 and SC280.
