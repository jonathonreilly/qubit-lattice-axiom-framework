lead: anthropic/claude-fable-5-2 laptop subagent
Started Sat Nov 28 19:12:40 UTC 2026. Author only, checked by no one.

# FINISH row 1741: ladder LANGEVIN, rungs LV2b and LV4

## 0. Plan (written first; steps are added below as they are done)

1. Read library/ladders/README.md, LANGEVIN.md, row 1709 (gap-largen-build-astra62.md), row 1732 (gap-largen-lv2-fable.md).
2. LV2b: push the exact certificate below lambda > 96 with forms of radius R = 0, 1, 2. State the smallest lambda and the exact inequality for each.
3. LV4: design the blocked form. State what the block map must preserve. Prove the first lemma.
4. Track U(1) and SU(2) in each step.
5. Ladder update. RESULT line.

## Progress log

- Step 1 done (19:20Z): read ladders/README.md, ladders/LANGEVIN.md, row 1709 in full, row 1732 in full.
- Working plan for LV2b: (a) the form $Q=E$ (form radius 0, certificate radius 1): replace the bound $T\le 24E$ behind $\lambda>96$ by a frustration bound; (b) test if $\sup T/E=16$ (open item LV3a of row 1732) with an exact SU(2) example; (c) the radius-1 form $E+\eta C$.
- Working plan for LV4: a block tower with a polynomial joint law; pass from the pointwise criterion (6) to the $L^2$ gap; two-scale lemma.
- Step 2 done (LV2b): sections 2 and 3 below. Exact script c1.py: all defects empty.
- Step 3 done (LV4): sections 4 to 7. Steps 4 and 5 done: twins in 2.3 and 7, Ladder update in 9.

## 1. Result in brief

Notation is that of rows 1709 and 1732. $\tau=\operatorname{Tr}/N$, $|A|^2=\tau(A^*A)$, $E=\sum_e|v_e|^2$, $T=\sum_pD_v^2\operatorname{Re}\tau(h_p)$, so that $\mathcal G_NE=-E+\frac4\lambda T$ exactly at every $N\ge2$.

**LV2b (not closed below $\lambda=256/3$).**

1. **PROVED, exact check.** $T\le\frac{64}3E$ for every field, tangent, rank and volume, by an explicit identity with 41 squares per site (Theorem F). So $Q=E$ satisfies (6) for every $\lambda>256/3\approx85.33$, with $a=b=1$, $\delta=1-\frac{256}{3\lambda}$, $D(q)=0$, $N_0=2$. The earlier window was $\lambda>96$.
2. **PROVED (row 1709).** $Q=E$ fails for $\lambda\le64$. **GUESSED, float evidence only:** $\sup T/E=16$ on SU(2), so the sharp window of $Q=E$ is $\lambda>64$. The missing exact inequality is $T\le16E$ for non-commuting fields (open).
3. Form radius 0: the invariant forms are $cE-\beta D_+$ and their non-symmetric variants (section 2.0). For $Q=E$ items 1 and 2 are the answer: reached $256/3$, limit $64$. With $D_+$: **ARGUED** two-point necessary condition $\lambda>56$; no certificate.
4. Form radius 1, $Q_\eta=E+\eta C$ (the one-link curvature weight): **PROVED** exact value of $\mathcal G_NC$ at two points, which gives the necessary condition $\lambda>128/3$ for this family. No certificate below $256/3$ was built: crude bounds on the drift terms reach only about $84.9$ (ARGUED, not claimed).
5. Form radius 2 (weights $\operatorname{Re}\tau(v^*h_\gamma v)$ by L-shaped three-plaquette loops): **ARGUED** two-point necessary condition $\lambda>640/17\approx37.6$; for this kind of weight with loops of any length the two-point limit is $\lambda>32$. No certificate.

**LV4 (design made, first lemma proved; the rung is not closed).**

6. **PROVED — Lemma G.** A Poincaré inequality for the Wilson law with a constant $\gamma$ uniform in $M,N$ gives the clustering target with $m=\gamma/(c_1+\gamma)$, for every $M\ge3$. The locality comes from Lemma 2 of row 1709. Consequence: (6) is needed only as a source of an $L^2$ gap. A form of any range, on any enlarged (blocked) system whose fine marginal is the Wilson law, is enough.
7. **Design.** A block tower with a Wilson-type kernel on straight path products. Its joint law is polynomial, has the exact Wilson marginal, is linear in each link, and keeps the gauge and centre symmetries. **PROVED:** the one-link comparison (18) of row 1709 holds verbatim for the joint law and for every fluctuation law, at every kernel strength and block size. For the blocked law alone the higher harmonics are exactly a conditional variance of the block force (Lemma H).
8. **PROVED — Lemma T (first lemma, two-scale).** If the fluctuation laws have Poincaré constant $\gamma_f$ uniformly in the background, and the blocked law has constant $\gamma'$, then the fine law has constant $\ge(1/\gamma_f+a^2L/(\gamma'\gamma_f^2))^{-1}$. With (6) for the blocked law ($Q'=E$ at the effective strong coupling number $\Lambda'<1$) and Lemma G this gives clustering of the original law (Theorem B).
9. **PROVED — a limit of the design.** A soft kernel ($a<1/2$) makes the blocked law strongly coupled for free, but then the bound never exceeds $\gamma_f$ and the fluctuation law is the original law with a weak source. The content is in the uniform fluctuation gap with stiff kernels. This is the large-field problem in Langevin form. It is open.

## 2. LV2b, form $Q=E$: the frustration certificate

### 2.0 Radius 0: which forms exist

**PROVED (pointwise sense).** Let a form be valid at $\lambda$: $aE\le Q\le bE$ and $\mathcal G_NQ\le-\delta'E$ at every point. The set of valid forms is convex and invariant under gauge transformations, because the generator commutes with them. So the gauge average of a valid form is valid. Let the density $q$ have radius 0: its letters are those of the four links $(0,i)$. A gauge transformation at the head of $(0,i)$ touches only this one of the four links. Its average leaves only the combinations $w_i=U_{(0,i)}v_{(0,i)}U_{(0,i)}^*$, which all sit at the site 0. The average at the site 0 leaves the traces $\operatorname{Re}\tau(w_i^*w_j)$ ($\tau(w_i)=0$). So the invariant forms of radius 0 are

$$Q=\sum_x\sum_{i,j}C_{ij}\operatorname{Re}\tau(w_{x,i+}^*w_{x,j+}),\qquad C\ \text{real symmetric and positive}.$$

With the symmetry under permutations of the axes this is the two-parameter family $cE-\beta D_+$, $D_+=\sum_x|\sum_iw_{x,i+}|^2$, $0\le D_+\le4E$.

**Scope of this row.** Sections 2.1 to 2.3 treat $Q=E$ ($\beta=0$). It is the only form for which a certificate was built.

**ARGUED (hand computation, no machine check) — the term $D_+$.** For $\beta<0$ the alternating mode of row 1709 has $D_+=0$ and is a minimizer of $Q/E$; by Lemma B of row 1732 such a form fails for $\lambda\le64$. For $\beta>0$, $Q=E-\beta D_+$: at point A (section 3.1) $D_+=0$ and the noise gives $\mathcal G_0D_+=2\sum|Y_{f,a}\sum_iw_i|^2=E$, so $\mathcal G_0Q=(\frac{64}\lambda-1-\beta)E$. At the identity field with the constant tangent $v_{x,i}=X$: $D_+=4E$, $\mathcal G_0D_+=-7E$, $\mathcal G_0Q=-(1-7\beta)E$. So $\beta<1/7$ and the two points give the necessary condition $\lambda>56$. A radius-0 form can thus pass below $64$ only by this small amount at these two points, and no certificate was built. The same mechanism (subtract a square that is zero at the dangerous point; the noise makes it grow) is the natural next search direction at radius 1: the site and parallel squares of (F1) are zero at point A.

### 2.1 Statement

Site-local variables. At a site $x$ there are eight link ends. For an outgoing link $e=(x,i)$ put $w_{i+}=U_ev_eU_e^*$. For an incoming link $e=(x-\hat\imath,i)$ put $w_{i-}=-v_e$. Both are skew, trace-zero, and $|w|=|v_e|$. Two ends at $x$ in different directions are the two links of exactly one plaquette corner. There are 24 corners at each site.

For a plaquette $p$ and one of its four corners, at site $y$, let $h$ be the holonomy of $p$ based at $y$ in the positive orientation, let $s$ be the link by which the loop leaves $y$ and $t$ the link by which it arrives. Put

$$P=w_s-h\,w_t,\qquad B=(1+h)\,w_t .$$

Each link of $p$ is the arriving link at exactly one corner. Let $\Pi_1,\Pi_2$ be the two parallel-pair elements of (S1) of row 1732: $\Pi_1=A_1h^*+A_3$, $\Pi_2=A_2h^*+A_4$.

**PROVED — Theorem F.** In every tracial $*$-algebra with unitaries $U_e$ and skew $v_e$ (in particular for $SU(N)$, every $N\ge2$, and for U(1)), on every torus of side $M\ge3$,

$$\frac{64}3E-T=\frac13\Big\{\sum_x\Big[\Big|\sum_{s}w_s\Big|^2+\sum_{i=1}^4|w_{i+}-w_{i-}|^2\Big]+\sum_p\Big[\frac12\sum_{\text{corners}}|2P-B|^2+3|\Pi_1|^2+3|\Pi_2|^2\Big]\Big\}. \tag{F1}$$

Hence $T\le\frac{64}3E$ and

$$-\mathcal G_NE-\Big(1-\frac{256}{3\lambda}\Big)E=\frac4{3\lambda}\{\dots\}\succeq0 . \tag{F2}$$

There are $5+6\cdot(4+2)=41$ squares per site. All have radius 1. $\mathcal G_NE$ has no $N^{-2}$ term, so (F2) is (6) with $q=e_0$, $a=b=1$, $\delta=1-\frac{256}{3\lambda}$, $D(q)=0$, $N_0=2$, for every $\lambda>256/3$.

*Proof.* Four identities. Script c1.py checks each one coefficient by coefficient in the free $*$-algebra (rules: $UU^{-1}=1$, cyclic trace, $v^*=-v$). Script c2.py checks (F1) as a whole at one random rational point of a $3^4$ torus.

(I1) One plaquette: $4\sum_{e\in p}|v_e|^2-D_v^2\operatorname{Re}\tau(h_p)=\frac12\sum_{\rm corners}|B|^2+\sum_{\rm corners}|P|^2+|\Pi_1|^2+|\Pi_2|^2$. This is (S1) of row 1732 written in the corner variables.

(I2) One corner: $3|P|^2+\frac32|B|^2-|w_s+w_t|^2=\frac12|2P-B|^2$. (Here $w_s+w_t=P+B$.)

(I3) Thus $3\big[4\sum_{e\in p}|v_e|^2-D_v^2\operatorname{Re}\tau(h_p)\big]=\sum_{\rm corners}|w_s+w_t|^2+\frac12\sum_{\rm corners}|2P-B|^2+3|\Pi_1|^2+3|\Pi_2|^2$.

(I4) One site, eight vectors in a real inner-product space: $\sum_{24\ \text{non-collinear pairs}}|w_s+w_t|^2=4\sum_s|w_s|^2+|\sum_sw_s|^2+\sum_i|w_{i+}-w_{i-}|^2$.

Sum (I3) over the plaquettes. Each link is in six plaquettes, so the left side is $3(24E-T)$. Each corner of each plaquette is one non-collinear pair at one site, so the first sum on the right is the left side of (I4) summed over $x$. Each link has two ends, so $\sum_x\sum_s|w_s|^2=2E$ and $4\cdot2E=8E$. Then $3(24E-T)-8E$ is the bracket of (F1). $\square$

**Reading.** The bound $24E$ needs all four transported tangents of each plaquette equal and $h=-1$ on their support. Three links at one site cannot have $w_1=-w_2$, $w_2=-w_3$, $w_3=-w_1$. The term $B$ measures how far $h$ is from $-1$ on the tangent, and $P$ is the corner square of (S1). (I2) is the triangle inequality $|w_s+w_t|\le|P|+|B|$ as a square. For commuting fields with $h=-1$ the terms $P+B$ are exact and the bound improves to $16E$; the factor 3 of (I2) is the loss.

**PROVED — the bound of this method is sharp for its relaxation.** Put $x=\sum_{p,e}|B|^2/E$ (so $x=12-C/E$, section 3). (I1) and (I4) with the optimal weight in (I2) give $T/E\le F(x)=24-\frac x2-(\sqrt8-\sqrt x)_+^2$. The maximum of $F$ is $64/3$, at $x=32/9$. So no other weight in (I2) improves $64/3$. An improvement must couple different corners.

### 2.2 Is $\sup T/E=16$? (item LV3a of row 1732)

**PROVED (row 1709).** $T=16E$ at the alternating mode on the field with all plaquettes $-1$. So $Q=E$ fails for $\lambda\le64$.

**ARGUED.** The first-order change of $T$ on the top eigenspace under any change of the field is zero. *Reason.* With $U_e=z_e\exp(sc_e)$ the first-order term is a cubic form $K(v,v,c)$ that is invariant under the translations by two lattice units. The top eigenspace of the abelian curl form (eigenvalue 16) has momentum $(\pi,\pi,\pi,\pi)$ only, so $K(v,v,c)$ reads only the zero-momentum part of $c$. For a constant $c$ the direction is a gauge direction to first order ($dc=0$), and gauge directions leave $T$ invariant on an eigenvector: $2\cdot16\langle v,[\phi,v]\rangle=0$. Also $\operatorname{Re}\tau(F(\sum A)^2)=0$ for skew $F$. (The step for a constant $c$ is supported only by the float run x1.py below.) So a value above 16, if there is one, is a second-order effect.

**GUESSED — float evidence, never a proof.** x1.py: SU(2), $U_{x,i}=z_{x,i}g_i$, $v_{x,i}=\epsilon_xb_i$, random ascent in 24 parameters, 12 starts: best values $15.9998$ to $15.999996$, all below 16. x2.py: SU(2), general fields of period 2 (192 link parameters, 192 tangent parameters), alternating ascent (top eigenvector of the curvature form, then local link moves), 9 starts with initial spreads $0.3$, $1$, $3$: final values $15.99877$ to $15.99941$, all below 16. So on this class $\sup T/E=16$ and $Q=E$ would work for every $\lambda>64$. Blocks of rank above 2 and fields of longer period were not explored.

**Open exact inequality.** $T\le16E$ for all unitary fields. In the corner variables it is: $\sum_p[\frac12\sum|B|^2+\sum|P|^2+|\Pi_1|^2+|\Pi_2|^2]\ge8E$. It is false site by site (take $h=+1$ on same-sign pairs and $h=-1$ on opposite-sign pairs at one site: the site sum is $16<32$), so a proof must use that one plaquette has one holonomy at its four corners.

### 2.3 Twins

- **U(1).** (F1) holds (it is an identity in every tracial algebra) but is not sharp: $T\le16E$ there by the lattice Laplacian. The U(1) generator has no term $-E$. So $Q=E$ certifies nothing for U(1) at any coupling. The result does not pass to U(1).
- **SU(2).** (F2) is exact at $N=2$ ($D(q)=0$). The SU(2) Wilson law with density $\exp[\beta\sum_p\frac12\operatorname{Re}\operatorname{Tr}U_p]$ has $\beta=8/\lambda$. So for $\beta<3/32$: $\mathcal G_2E\le-(1-\frac{32\beta}3)E$, Poincaré constant $\ge\frac12(1-\frac{32\beta}3)$, and clustering by Theorem 4 of row 1709 or by Lemma G below. This is a strong-coupling window only.

## 3. LV2b, forms of radius 1 and 2

### 3.1 The radius-1 family $Q_\eta=E+\eta C$

Put $c_{pe}=-2\operatorname{Re}\tau(v_e^*h_{p,e}v_e)=|(1-h_{p,e})v_e|^2-2|v_e|^2$ and $C=\sum_{p,e\in p}c_{pe}$. Then $|C|\le12E$ and

$$Q_\eta=E+\eta C=\sum_e\tau\big(v_e^*(1-2\eta K_e)v_e\big),\qquad K_e=\tfrac12\sum_{p\ni e}(h_{p,e}+h_{p,e}^*),$$

a matrix (colour-plane) weight by the one-link curvature operator $K_e$ of row 1709. It is positive for $12\eta<1$. Also $\sum_{p,e}|B|^2=12E-C$, so (I1) reads $T=18E+\frac C2-\sum_p[\sum|P|^2+|\Pi_1|^2+|\Pi_2|^2]$. Thus $C$ is the part of the curvature that a radius-1 weight can read.

**PROVED — the generator on one term.** With $h=h_{p,e}$, $v=v_e$, $\epsilon=N^{-2}$,

$$\mathcal G_Nc_{pe}=-\big(\tfrac92-4\epsilon\big)c_{pe}+|v|^2\operatorname{Re}\tau(h)+2\operatorname{Re}\tau\big(h\{D_vb_e,v\}\big)+2\operatorname{Re}\tau(b_eh\,vv)+\sum_{f\in p,\,f\ne e}2\operatorname{Re}\tau\big(h[b_f]\,vv\big). \tag{R1}$$

Here $h[b_f]$ is $h$ with $b_f$ inserted after $U_f$ (with $-b_f$ before $U_f^*$).

*Proof.* The three other links each occur once in $h$; by (3) of row 1709 each gives $-(1-\epsilon)c$. On the link $e$ the fields $Y_{e,a}$ act on $U_e$ and on both letters $v$. With $g=\tau(hvv)$: the pair $UU$ gives $-(1-\epsilon)g$; each letter $v$ gives $-g/2$; the pairs $U$–$v$ give $\tau(hvv)-\tau(vv)\tau(h)$; the pair $v$–$v$ gives $\frac12[\tau(hvv)+\tau(vv)\tau(h)]$. The sum is $(-\frac12+\epsilon)g-\frac12\tau(vv)\tau(h)$. The fibre term $-v/2$ gives $-c$. The term $[v,b_e]$ and the drift on $U_e$ combine to $b_eh$. $\square$ For one link ($h=U$) the part without the coupling is $-\frac32\tau(Uvv)-\frac12\tau(U)\tau(vv)$. This agrees with the engine output for $\mathcal G_0\tau(vUv)$ printed in row 1732, section 9.

**PROVED — two test points ($N\to\infty$, leading generator).**

Point A. Two-colour block with all lower plaquettes $-1$ and the alternating mode of row 1709; upper block the identity. Then $c_{pe}=2|v_e|^2$, $C=12E$, $b$ is scalar on the block, $D_vb_e=\frac{32}\lambda v_e$, $\operatorname{Re}\tau(h)\to1$. By (R1): $\mathcal G_0C=(\frac{768}\lambda-48)E$ and $\mathcal G_0E=(\frac{64}\lambda-1)E$. So

$$\mathcal G_0Q_\eta=\Big[\frac{64}\lambda(1+12\eta)-(1+48\eta)\Big]E .$$

Point B. All links the identity, any tangent. Then $c_{pe}=-2|v_e|^2$, $b=0$, and (R1) gives $\mathcal G_0C=60E+\frac{48}\lambda|dv|^2$ with $|dv|^2=\sum_p|(dv)_p|^2$. So

$$\mathcal G_0Q_\eta=-(1-60\eta)E-\frac4\lambda(1-12\eta)|dv|^2 .$$

On a curl-free tangent B needs $\eta<1/60$. Then A needs $\lambda>64\frac{1+12\eta}{1+48\eta}>64\cdot\frac{6/5}{9/5}=\frac{128}3$.

**Consequence.** No form $E+\eta C$ satisfies (6) for $\lambda\le128/3\approx42.7$. The family can at best move the window from $64$ (the limit of $Q=E$) to $128/3$.

**ARGUED — why no certificate was built.** A certificate for $Q_\eta$ needs the last three terms of (R1) with their exact structure. With the norm bounds $\|b_f\|\le24/\lambda$ and $\sum_e|D_vb_e||v_e|\le\frac{48}\lambda E$ they sum to at most $\frac{2304}\lambda E$. Together with $T/E\le F(x)$ this gives a window near $\lambda>84.9$ at $\eta\lambda\approx0.18$. The gain over $256/3$ is not worth an exact statement. A real gain needs an SDP over the squares of radius 1 with the exact $\mathcal G_0C$. No SDP solver is on this machine (no numpy).

### 3.2 Radius 2

**ARGUED (hand computation, no machine check).** Replace the plaquette by an edge-simple loop $\gamma$ of perimeter $s$ through $e$, with $n$ loops per link, $Q=E+\eta\sum c^{(\gamma)}$. Formula (R1) holds with $\frac92$ replaced by $s+\frac12$. At point A the lower holonomy of $\gamma$ is $(-1)^{\text{area}}$.

- Odd area (the plaquette, $s=4$; the L-shaped loop round three plaquettes, $s=8$, radius 2; the $3\times1$ rectangle, $s=8$, radius 3). At A: $\mathcal G_0c=(\frac{128}\lambda-2s)|v|^2$. At B: $\mathcal G_0c=(2s+2)|v|^2$ on curl-free tangents. So B needs $n\eta(2s+2)<1$ and A needs $\frac{64}\lambda<\frac{1+2n\eta s}{1+2n\eta}<\frac{2s+1}{s+2}$. For $s=4$ this is $\lambda>128/3$. For $s=8$: $\lambda>640/17\approx37.6$. For $s\to\infty$: $\lambda>32$. A mixture of loop types does not beat the best single type (the condition is linear-fractional in the weights).
- Even area (the $2\times1$ rectangle, the six-link loop round two faces of a cube). The lower holonomy at A is $+1$, the same as at the identity field B. The sign of such a weight cannot separate A from B. It can enter only with the other sign, and then fields with flux $-1$ through the loop limit it. Not computed.

So weights of the kind $\operatorname{Re}\tau(v^*h_\gamma v)$ cannot reach $\lambda\le32$ at any radius, and at radius 2 not $\lambda\le640/17$. Row 1709 reaches $[1,2]$ at point A only with products $(1-h_\gamma)(1-h_\sigma)$ and perimeters $2^{10}$ to $2^{36}$, and those forms fail at other points. No radius-2 certificate was built here.

### 3.3 Table for LV2b

| form radius | form | smallest $\lambda$ certified | exact inequality | limit known |
|---|---|---|---|---|
| 0 | $E$ | $\lambda>256/3$ | (F1), (F2): 41 squares per site, checked exactly | fails for $\lambda\le64$; $64$ GUESSED sharp |
| 0 | $E-\beta D_+$ | none below $256/3$ | ARGUED two-point condition | fails for $\lambda\le56$ |
| 1 | $E+\eta C$ | none below $256/3$ | (R1) at points A, B (necessary only) | fails for $\lambda\le128/3$ |
| 2 | $E+\eta\sum c^{(\gamma)}$, $\gamma$ the L-shaped three-plaquette loop | none | ARGUED two-point condition | fails for $\lambda\le640/17$ |

## 4. LV4, step 1: the criterion that a blocked form can use

Corollary C2 of row 1732 says that a local form for (6) has radius $R\ge(L_c-5)/2$. Two facts make (6) hard to block. It is a pointwise (sup-norm) statement, so it cannot drop a set of fields of small probability. And Theorem 4 of row 1709 uses the locality of the form itself. Lemma G removes the second fact and shows what a blocked form must give: an $L^2$ gap.

**PROVED — Lemma G ($L^2$ gap plus Lemma 2 gives clustering).** Fix $\lambda>0$, $N\ge2$, $M\ge3$. Let the Wilson law $\mu$ satisfy the Poincaré inequality $\operatorname{Var}_\mu(G)\le\gamma^{-1}\mu|\nabla G|^2$ for all smooth $G$ (Riemannian gradient, metric of row 1709). Then for all smooth $F,H$ with link supports $A,B$ and every $T\ge0$, $\rho\ge0$,

$$|\operatorname{Cov}_\mu(F,H)|\le L(F)L(H)\Big[e^{-\rho\,d(A,B)}\,2\!\int_0^Te^{2c_\rho t}dt+\gamma^{-1}e^{-2\gamma T}\Big]. \tag{G1}$$

If $c_1=48e/\lambda-\frac12>0$ (true for $\lambda<96e$), the choice $\rho=1$, $T=d(A,B)/[2(c_1+\gamma)]$ gives

$$|\operatorname{Cov}_\mu(F,H)|\le\Big(\frac1{c_1}+\frac1\gamma\Big)L(F)L(H)\exp\Big[-\frac{\gamma}{c_1+\gamma}\,d(A,B)\Big]. \tag{G2}$$

*Proof.* $\mu$ is invariant, so $\mu(FH)=\mu(P_T(FH))$ and

$$\operatorname{Cov}_\mu(F,H)=\mu\big[P_T(FH)-P_TF\cdot P_TH\big]+\operatorname{Cov}_\mu(P_TF,P_TH).$$

The first bracket at a field $U$ is the covariance of $F,H$ in the law $P_T(U,\cdot)$. By (4) of row 1709 its absolute value is at most $L(F)L(H)e^{-\rho d(A,B)}2\int_0^Te^{2c_\rho t}dt$, for every $U$. For the second term, $\frac d{dt}\operatorname{Var}_\mu(P_tF)=-2\mu|\nabla P_tF|^2\le-2\gamma\operatorname{Var}_\mu(P_tF)$, so $\operatorname{Var}_\mu(P_TF)\le e^{-2\gamma T}\operatorname{Var}_\mu(F)\le e^{-2\gamma T}\gamma^{-1}L(F)^2$, since $|\nabla F|^2\le\sum_el_e(F)^2\le L(F)^2$. Use Cauchy–Schwarz. In (G2) both exponents are $-\gamma d/(c_1+\gamma)$. $\square$

No restriction $M>M_*$ is needed and no gauge invariance. The rate has the form of (7) of row 1709 with $\kappa$ replaced by $\gamma$.

**PROVED — Corollary G3 (a form of any range, on any enlarged system).** Let $\hat\mu$ be a law on $SU(N)^{\Lambda}\times SU(N)^{\Lambda'}$ ($\Lambda$ the fine links, $\Lambda'$ any finite set of extra links) with a smooth positive density $e^{\Psi}$ and with first marginal $\mu$. Let $\hat{\mathcal G}$ be the lifted generator (1) of row 1709 for $\Psi$ and $\hat E$ the tangent energy of all links. Suppose a smooth function $\hat Q$ on the tangent bundle, quadratic in the tangent, has $a\hat E\le\hat Q\le b\hat E$ and $\hat{\mathcal G}\hat Q\le-2\kappa\hat Q$ at every point. Then $\mu$ has Poincaré constant $\gamma\ge\kappa$, and (G2) holds.

*Proof.* Lemma 1 of row 1709 uses only that $b$ is the left-frame gradient of a smooth log density on a product of copies of $SU(N)$. So (2) holds for $\Psi$. As in the proof of Theorem 4, $\mathbb E\hat Q(U_t,v_t)\le e^{-2\kappa t}\hat Q(U,v)$ and $\sup|\nabla\hat P_tG|\le\sqrt{b/a}\,e^{-\kappa t}\sup|\nabla G|$. The generator is elliptic on a compact manifold. Apply the bound to its first non-constant eigenfunction $\psi$, eigenvalue $-\hat\gamma$: $e^{-\hat\gamma t}\sup|\nabla\psi|\le\sqrt{b/a}\,e^{-\kappa t}\sup|\nabla\psi|$ for all $t$, so $\hat\gamma\ge\kappa$. The Dirichlet form of the generator is $\hat\mu|\nabla G|^2$, so $\hat\mu$ has Poincaré constant $\hat\gamma$. For $G=F(U)$: $\operatorname{Var}_\mu(F)=\operatorname{Var}_{\hat\mu}(F)\le\hat\gamma^{-1}\hat\mu|\nabla F|^2=\hat\gamma^{-1}\mu|\nabla_UF|^2$. $\square$

**Consequences for the ladder.**
- With $\Lambda'$ empty: (6) with $\hat Q$ of any range gives the target. The form does not have to be local. Locality comes from the Wilson dynamics.
- A blocked form is a form $\hat Q$ on a system with extra block links. Its range is free. So Corollary C2 is no obstruction to it by range. Theorem C still applies in this way: a pointwise form on a torus of side $M$ forces $\mathbb E|\tau(P)|^2\le8b^2M/(a\delta N^2)$ on that torus. So a pointwise form can exist only on tori with $M>L_c$. (ARGUED: the proof of Theorem C uses only the gradient contraction.)
- (6) can be replaced by any proof of an $L^2$ gap that is uniform in $M$ and $N$. An $L^2$ gap can be proved through integration by parts in $\mu$ (an integrated $\Gamma_2$ inequality, sums of squares modulo the loop equations). Such a proof can drop the states of Theorem O2 of row 1732, which have probability $e^{-cN}$. (ARGUED. Not done here.)

## 5. LV4, step 2: the block map and what it preserves

### 5.1 The map

Fine torus of side $M=LM'$. Coarse sites $L\mathbb Z^4$. A coarse link $c=(Lx,i)$ has the straight fine path of $L$ links from $Lx$ to $Lx+L\hat\imath$, and $W_c(U)\in SU(N)$ is the ordered product of the fine links on it. For $a>0$ the kernel is

$$k_a(V|U)=\prod_c\frac{\exp[aN\operatorname{Re}\operatorname{Tr}(V_c^*W_c(U))]}{z_a},\qquad z_a=\int_{SU(N)}e^{aN\operatorname{Re}\operatorname{Tr}V}dV .$$

Joint law $\hat\mu(dU,dV)=\mu(dU)\,k_a(V|U)\,dV$, with log density $\Psi(U,V)=\Phi(U)+aN\sum_c\operatorname{Re}\operatorname{Tr}(V_c^*W_c(U))$ up to a constant. The blocked law $\mu'$ is the $V$-marginal, with density $e^{\Phi'(V)}$, $\Phi'=\log\int e^\Psi dU$. The fluctuation law at $V$ is $\hat\mu(dU|V)\propto e^{\Psi(U,V)}dU$. In Wilson units the block loop $V_c^*W_c$ (length $L+1$) has the coefficient $a$ where a plaquette has $2/\lambda$.

A tower repeats the step: levels $k=0,\dots,n$, lattice $L^k\mathbb Z^4$, $V^{(0)}=U$, kernel $k_{a_k}(V^{(k)}|V^{(k-1)})$, $\mu_k$ the law of $V^{(k)}$.

### 5.2 What the map preserves (all PROVED; short proofs)

- **(P1) Exact fine marginal.** $\int k_a(V|U)dV=1$ for every $U$, because $W_c(U)\in SU(N)$ and Haar measure is left-invariant. So the $U$-marginal of $\hat\mu$ is $\mu$. This needs a group-valued block average. A sum of several paths is not unitary, its normaliser depends on $U$, and (P1) or (P4) is lost.
- **(P2) Group-valued block field with the block gauge group and the centre.** $V_c\in SU(N)$; $\Phi'$ is smooth. For $g$ on the coarse sites (extended by $1$), $\Psi(U^g,V^g)=\Psi(U,V)$, so $\Phi'(V^g)=\Phi'(V)$. A centre twist of one slice of fine links multiplies $W_c$ of the crossing coarse links by the same centre element; twist those $V_c$ too. So Lemma 1 of row 1709 holds for $\Phi'$ and for $\Psi$, and the Polyakov argument of Theorem C holds at each level.
- **(P3) First harmonic in every link.** Each term of $\Psi$ contains each link at most once (plaquettes; straight paths are edge-simple; $V_c$ occurs once). So the conditional density of any one link, fine or coarse, given all the others is $\exp[N\operatorname{Re}\operatorname{Tr}(A\,U_\ell)]$ with a staple matrix $A$. For a fine link on a block path $A$ has one more staple, $a\cdot(\text{rest of the block loop})$. Therefore Corollary 15 of row 1709, the bound (18), its path bound, and Theorems 19 and 20 (as statements about one link with a given staple) hold verbatim for the joint law $\hat\mu$ and for every fluctuation law $\hat\mu(\cdot|V)$, at every $\lambda$, $a$, $L$. This is the one-link comparison of row 1709, section 8, and the design keeps it exactly.
- **(P4) Polynomial joint action with rank-free coefficients.** $\Psi/N^2$ is a real linear combination of normalized traces of words with coefficients $2/\lambda$ and $a$. So Lemma 3 of row 1709 ($\mathcal G_N=\mathcal G_0+N^{-2}\mathcal R$) holds for the joint law and (6) for the joint law is again a finite polynomial inequality. The blocked action $\Phi'$ alone is not polynomial.
- **(P5) Bounded coupling between the levels.** For a coarse tangent $w$ of Riemannian length one ($N^2\sum_c|w_c|^2=1$): $D_w\Psi=-aN\sum_c\operatorname{Re}\operatorname{Tr}(w_cV_c^*W_c)$ and $|\nabla_UD_w\Psi|^2\le a^2L$ at every point. *Proof.* A fine link on the path of $c$ in a unit direction $Y$ ($N|Y|=1$) changes $D_w\Psi$ by at most $aN\cdot N|w_c||Y|=aN|w_c|$. There are $L$ links on each path and the paths are disjoint. $\square$

### 5.3 What the map does not preserve, with its exact size

**PROVED — Lemma H (curvature and harmonics of the blocked action).**
(i) For every coarse tangent $w$: $D_w\Phi'=\mathbb E[D_w\Psi\,|\,V]$ and

$$D_w^2\Phi'(V)=\mathbb E\big[D_w^2\Psi\,\big|\,V\big]+\operatorname{Var}\big(D_w\Psi\,\big|\,V\big),\qquad D_w^2\Psi=aN\sum_c\operatorname{Re}\operatorname{Tr}(w_c^2V_c^*W_c). \tag{H1}$$

(ii) Let $c$ be a coarse link, $v=i(P_+-P_-)$ with orthogonal projections of equal rank fixed by the other coarse links, $k=\operatorname{Tr}(P_++P_-)$, $J=I-2P_+-2P_-=I+2v^2$. Then $\Psi(U,V_cJ)-\Psi(U,V)=2D_v^2\Psi(U,V)$ and

$$\Phi'(V_cJ)-\Phi'(V)=\log\mathbb E\big[e^{2D_v^2\Psi}\,\big|\,V\big]\ \ge\ 2D_v^2\Phi'(V)-2\operatorname{Var}(D_v\Psi\,|\,V). \tag{H2}$$

(iii) For $\alpha>\theta\ge0$, conditional on the other coarse links,

$$\Pr{}_{\mu'}\big\{D_v^2\Phi'\ge\alpha Nk\ \text{and}\ \operatorname{Var}(D_v\Psi|V)\le\theta Nk\big\}\le e^{-2(\alpha-\theta)Nk}. \tag{H3}$$

(iv) If every fluctuation law has Poincaré constant $\ge\gamma_f$, then $\operatorname{Var}(D_v\Psi|V)\le(a^2L/\gamma_f)Nk$ always. So (H3) holds with $\theta=a^2L/\gamma_f$ and no second event.

*Proof.* (i) Differentiate $\log\int e^\Psi dU$ twice. (ii) $\Psi$ is linear in $V_c$: the terms with $V_c$ are $\operatorname{Re}\operatorname{Tr}(YV_c)$, and $\operatorname{Re}\operatorname{Tr}(YV_c(J-I))=2\operatorname{Re}\operatorname{Tr}(YV_cv^2)$. Then use the definition of $\Phi'$, Jensen's inequality and (H1). (iii) $J\in SU(N)$ and right multiplication by $J$ preserves Haar measure on $V_c$. On the event, $e^{\Phi'(V)}\le e^{-2(\alpha-\theta)Nk}e^{\Phi'(V_cJ)}$. Integrate over the event and bound the integral of the translated weight by the conditional partition function. (iv) Poincaré for $D_v\Psi$ and (P5), with $N^2|v|^2=Nk$. $\square$

**Reading.** In the comparison (18) the blocked action loses exactly the conditional variance of the block force. The "higher harmonics" of row 1709, section 8, are this variance. They are controlled by the fluctuation gap: the threshold $\alpha$ moves to $\alpha-a^2L/\gamma_f$.

**Definition (effective strong coupling number).** $\Lambda'=\sup_{V,w\ne0}\frac{2}{N^2}D_w^2\Phi'(V)/E(w)$. Then $\mathcal G'_NE=-E+\frac2{N^2}D_w^2\Phi'\le-(1-\Lambda')E$ exactly, with no $N^{-2}$ remainder. "(6) for the blocked law with $Q'=E$" is $\Lambda'<1$. For the Wilson law itself $\Lambda=\frac4\lambda\sup T/E\in[\frac{64}\lambda,\frac{256}{3\lambda}]$ (section 2). By (H1) and (P5),

$$\frac2{N^2}D_w^2\Phi'=2a\,\mathbb E\Big[\sum_c\operatorname{Re}\tau(w_c^2V_c^*W_c)\Big|V\Big]+\frac2{N^2}\operatorname{Var}(D_w\Psi|V),\qquad\Lambda'\le2a+\frac{2a^2L}{\gamma_f}. \tag{H4}$$

## 6. LV4, step 3: the first lemma (two scales) and the conditional theorem

**PROVED — Lemma T (two-scale Poincaré).** Let $\nu$ be any law on $SU(N)^\Lambda$ with a smooth positive density, $k_a$ the kernel of 5.1, $\hat\nu=\nu\otimes k_a$, $\nu'$ its $V$-marginal. Suppose that for every $V$ the conditional law $\hat\nu(\cdot|V)$ has Poincaré constant $\ge\gamma_f$, and $\nu'$ has Poincaré constant $\ge\gamma'$. Then $\nu$ has Poincaré constant

$$\gamma\ \ge\ \Big(\frac1{\gamma_f}+\frac{a^2L}{\gamma'\gamma_f^2}\Big)^{-1}. \tag{T1}$$

*Proof.* Let $F$ be smooth on the fine field and $\bar F(V)=\mathbb E[F|V]$. By (P1), $\operatorname{Var}_\nu(F)=\operatorname{Var}_{\hat\nu}(F)=\mathbb E\operatorname{Var}(F|V)+\operatorname{Var}_{\nu'}(\bar F)$. First term: $\operatorname{Var}(F|V)\le\gamma_f^{-1}\mathbb E[|\nabla_UF|^2|V]$. Second term: $\operatorname{Var}_{\nu'}(\bar F)\le\gamma'^{-1}\nu'|\nabla_V\bar F|^2$. For a coarse tangent $w$ of length one, $D_w\bar F=\operatorname{Cov}(F,D_w\Psi|V)$, because $F$ does not depend on $V$. By Cauchy–Schwarz, the conditional Poincaré inequality twice, and (P5),

$$(D_w\bar F)^2\le\operatorname{Var}(F|V)\operatorname{Var}(D_w\Psi|V)\le\frac{1}{\gamma_f}\mathbb E[|\nabla_UF|^2|V]\cdot\frac{a^2L}{\gamma_f}.$$

Take the supremum over $w$ and integrate. $\square$

**PROVED, conditional — Theorem B (blocked form to clustering).** Fix $\lambda>0$, $N\ge2$, $L\ge2$, $n\ge1$, $M=L^nM'$, and a tower with $a_k\le a$. Suppose
- **(B1)** for $k=1,\dots,n$ and every $V^{(k)}$, the law of $V^{(k-1)}$ given $V^{(k)}$ has Poincaré constant $\ge\gamma_f>0$;
- **(B2)** the top law $\mu_n$ satisfies (6) in the pointwise form: a smooth $Q'$ with $a'E\le Q'\le b'E$ and $\mathcal G^{(n)}_NQ'\le-2\kappa'Q'$. For $Q'=E$ this is $\Lambda_n<1$ with $\kappa'=(1-\Lambda_n)/2$.

Then the Wilson law at this $\lambda,N,M$ has Poincaré constant $\gamma_*$ with

$$\frac1{\gamma_*}=\frac1{\gamma_f}\sum_{j=0}^{n-1}\theta^j+\frac{\theta^n}{\kappa'},\qquad\theta=\frac{a^2L}{\gamma_f^2},$$

and $|\operatorname{Cov}_\mu(F,H)|\le(\frac1{c_1}+\frac1{\gamma_*})L(F)L(H)\exp[-\frac{\gamma_*}{c_1+\gamma_*}d(A,B)]$ for all smooth $F,H$. If $\gamma_f,\kappa',a,L,n$ do not depend on $M'$ and $N\ge N_0$, this is the target of row 1709 at $\lambda$.

*Proof.* (B2) gives $\gamma(\mu_n)\ge\kappa'$ by the eigenfunction step of Corollary G3. Lemma T for $\nu=\mu_{k-1}$ gives $1/\gamma(\mu_{k-1})\le1/\gamma_f+(\theta)/\gamma(\mu_k)$; the right side decreases in $\gamma_f$ and increases in $a_k$. Iterate from $k=n$ to $k=1$. Then Lemma G. $\square$

The rate $\gamma_*/(c_1+\gamma_*)$ is of order $\theta^{-n}$, a power of the top scale $L^n$. It is not the sharp physical rate, but it is positive and uniform, which is what the target asks.

**PROVED — a limit of the design (soft kernels give nothing).** Let $n=1$ and use $Q'=E$ with the bound (H4). Put $x=a^2L/\gamma_f$. (B2) needs $2a+2x<1$, and then (T1) gives

$$\gamma\ \ge\ \gamma_f\,\frac{1-2a-2x}{1-2a}\ \le\ \gamma_f .$$

For $a\to0$ the top law is Haar and (B2) is free, but the fluctuation law tends to $\mu$ itself. So with a soft kernel the theorem returns less than it is given. **ARGUED:** a useful tower has stiff kernels ($a_k$ of order one or larger) below the top level. Then (H4) is useless, and $\Lambda_n<1$ must come from the first term of (H4) being negative on typical backgrounds. In the Gaussian picture ($W$ with prior precision $s$, kernel precision $a$) (H1) gives $-a+a^2/(a+s)=-as/(a+s)<0$: a blocked action that is nearly flat when $s$ is small, that is, at effective strong coupling. The corrections are positive at rough $V$.

**GUESSED — where the route can fail.** (B1) asks for a fluctuation gap uniform in the background $V$. For a rough $V$ the fine field cannot follow the block field, the conditional law can have several wells, and its gap can be very small. This is the large-field problem. The $L^2$ form allows a weaker input than (6): a gap on a set of backgrounds of probability $1-p$ gives a weak Poincaré inequality and clustering up to an error of order $p$. A proof at fixed $N$ needs more. Not done here.

**What the block map must preserve, in one list.** (P1) the exact fine marginal; (P2) group-valued block links with block gauge and centre symmetry; (P3) each link at most once in each term of the joint action (the one-link comparison); (P4) a polynomial joint action with rank-free coefficients; (P5) the bound $a^2L$ on the coupling of levels. What the scheme must then supply: (B1) and (B2). The loss of the first harmonic in the blocked action is exactly $\operatorname{Var}(D_v\Psi|V)\le a^2LNk/\gamma_f$ (Lemma H).

## 7. Twins for LV4

- **U(1).** Lemma G holds for the U(1) Wilson law (Lemma 2 of row 1709 without the $-\frac12$). Lemma T and (H1) hold for every compact group. So the chain "gaps of the fluctuation laws and of the top law give clustering" is true for U(1) too. It must be, and it proves nothing false: for U(1) at weak coupling the hypotheses fail (the top law of any finite tower is still massless). What reads the group is (B2) with $Q'=E$: for $SU(N)$ the Ricci term $-E$ makes $\Lambda'<1$ possible, and a soft top kernel gives it. For U(1) the generator has no $-E$, $\mathcal G'E=2D_w^2\Phi'$, and a periodic function has $D^2\Phi'\ge0$ somewhere, so $Q'=E$ fails at every coupling and every kernel. (H2) and (H3) need a balanced plane and have no U(1) form (row 1709, section 8).
- **SU(2).** Lemmas G, H, T and Theorem B hold at $N=2$ with no change. They use no expansion in $1/N$. In (H3), $k=2$, $J=-I$, and the bound $e^{-4(\alpha-\theta)}$ is weak. Section 2 gives the base of Theorem B at $N=2$: $\Lambda<1$ for $\beta<3/32$.

## 8. Code and exact output

Scripts are in `/private/tmp/claude-501/largen-lv4/`, run with `python3 -I` (fractions only for c1.py; sympy and numpy are not installed). They are scratch files outside the repo. They are not a Lean check.

**c1.py (exact).** Free $*$-algebra of one plaquette. Core definitions:

```python
# rules: U U^-1 = 1, trace cyclicity, v^* = -v, Re tau(W) = Re tau(W^*)
# h(t) = Ua e^{t va} Ub e^{t vb} e^{-t vc} Uc^-1 e^{-t vd} Ud^-1 ; D2 = Re tau of its second derivative
w_a_x  = Ua*va*ua;  w_d_x  = Ud*vd*ud            # corner x      : leaves along a, arrives along d
w_b_xi = Ub*vb*ub;  w_a_xi = va*Fr(-1)           # corner x+i    : leaves along b, arrives along a
w_c_xij= vc*Fr(-1); w_b_xij= vb*Fr(-1)           # corner x+i+j  : leaves along c, arrives along b
w_d_xj = vd*Fr(-1); w_c_xj = Uc*vc*uc            # corner x+j    : leaves along d, arrives along c
h_x=Ua*Ub*uc*ud; h_xi=Ub*uc*ud*Ua; h_xij=uc*ud*Ua*Ub; h_xj=ud*Ua*Ub*uc
corners=[(w_a_x,w_d_x,h_x),(w_b_xi,w_a_xi,h_xi),(w_c_xij,w_b_xij,h_xij),(w_d_xj,w_c_xj,h_xj)]
Pc=[ws-h*wt for ws,wt,h in corners]; Bc=[(ONE+h)*wt for ws,wt,h in corners]
hinv=Ud*Uc*ub*ua; A1=hinv*w_a_x*h_x; C=uc*ud; Ci=Ud*Uc
A2=Ci*vb*C; A3=Ci*(vc*Fr(-1))*C; A4=w_d_x*Fr(-1); par=[A1*hinv+A3, A2*hinv+A4]
lhs=comb((4,Ev),(-1,D2))
rhs=comb(*[(Fr(1,2),sq(x)) for x in Bc],*[(1,sq(x)) for x in Pc],*[(1,sq(x)) for x in par])
```

Output (an empty dictionary is a zero defect):

```
(I1) 4 sum|v|^2 - D^2 Re tau(h) = 1/2 sum|B_c|^2 + sum|P_c|^2 + |par1|^2 + |par2|^2 ; defect: {}
(I2) corner 0 defect: {}
(I2) corner 1 defect: {}
(I2) corner 2 defect: {}
(I2) corner 3 defect: {}
(I3) 3[4 sum|v|^2 - D^2 Re tau(h)] - sum_c|w_s+w_t|^2 - 1/2 sum_c|2P_c-B_c|^2 - 3|par|^2 ; defect: {}
|w|^2 = |v|^2 checks: {} {}
(I4) sum_{24 non-collinear pairs}|w_s+w_t|^2 = 4 sum|w_s|^2 + |sum w_s|^2 + sum_i|w_i+ - w_i-|^2 ; defect: {}
number of non-collinear pairs: 24
```

**c2.py (exact, end to end).** A $3^4$ torus, a random field of exact $U(2)$ matrices with Gaussian-rational entries (Cayley transforms), random rational skew trace-zero tangents. It computes $E$, $T$ and the 41 squares per site from their definitions and prints

```
T/E = -0.19999630620844966
(F1) defect (64/3)E - T - S/3 = 0
```

(the float is only a display; the defect is an exact rational zero). This checks the assembly of (I3) and (I4) into (F1) at one point.

**x1.py, x2.py (floats; exploration only, they prove nothing).** x1.py: `abelian check 16.0`; 12 starts, final values between 15.999767 and 15.999996. x2.py (seed, initial spread, 60 rounds): 15.999157, 15.998914, 15.998924, 15.999161, 15.998986, 15.999186, 15.9989, 15.999414, 15.998768.

**Not done.** No Lean check. No other-provider check. Sections 4 to 6 are hand proofs of inequalities; they have no finite identity to check by machine, and no machine check was run for them. (R1) has a hand proof and one comparison with the one-link engine output of row 1732. The combination of (I3) and (I4) into (F1) (the count of links, corners and ends) is by hand, with the exact check c2.py at one random rational point. $T\le16E$ is not proved. No SDP search was run. (B1) and (B2) are not proved for any stiff kernel.

## 9. Ladder update

Proposed changes to `library/ladders/LANGEVIN.md` (the lead decides):

| Rung | Statement | Status after this row | Gate |
|---|---|---|---|
| LV2b | Exact certificate below $\lambda>96$ with radius 0, 1, 2 | **not closed below $256/3$.** $Q=E$: PROVED for $\lambda>256/3$ by (F1), 41 squares per site, exact check (unchecked by others); fails for $\lambda\le64$. Radius 0 with $D_+$: necessary $\lambda>56$ (ARGUED), no certificate. Radius 1 ($E+\eta C$): necessary $\lambda>128/3$, no certificate. Radius 2: necessary $\lambda>640/17$ (ARGUED), no certificate | other-provider check of (F1); Lean kernel on c1.py identities |
| LV2b-i (new) | $T\le16E$ for all unitary fields (then $Q=E$ is sharp at $\lambda>64$) | open; float evidence on SU(2) fields of period 2; false site by site | one proof lane, or an exact counterexample at rank above 2 |
| LV2b-ii (new) | SDP for $E+\eta C$ with the exact (R1), squares of radius 1 | open; needs an SDP solver (none on the laptop) and exact rounding | exact $LDL^{\mathsf T}$ |
| LV4a (new) | Lemma G and Corollary G3: an $L^2$ gap uniform in $M,N$ gives the target; a form of any range on any enlarged system is enough | PROVED (unchecked), row 1741 | other-provider check; it changes the statement of LV2 (no locality of $Q$ needed) |
| LV4b (new) | Block tower of 5.1; (P1)–(P5); Lemma H; Lemma T; Theorem B | PROVED conditional on (B1), (B2) (unchecked), row 1741 | other-provider check |
| LV4c (new) | (B1): fluctuation gap uniform in the background for a stiff kernel. First instance: one step, $L=2$, one coupling; or a rough background with a small gap | open; GUESSED to fail uniformly, then a good-set version is needed | one proof lane |
| LV4d (new) | (B2): $\Lambda_n<1$ for a stiff tower at effective strong coupling, through the sign of the first term of (H4) | open | after LV4c |
| LV4 | Blocked form | design made, first lemma proved; **not closed** | LV4c |

Reroute advice. (1) Check Lemma G first. It is short and it frees LV2 from the radius bound of Corollary C2 as far as range is concerned. (2) The pointwise criterion still fails at rare states; the $L^2$ gap is the right target for a blocked proof. (3) LV4c is the crux of the blocked route. It is the large-field problem and is not smaller than before.

RESULT: LV2b not closed below 256/3; LV4 designed, first lemma proved, not closed. PROVED (author only, unchecked): (i) T <= (64/3)E by an exact 41-squares-per-site identity (machine-checked), so Q=E certifies (6) for lambda > 256/3 (was 96); Q=E fails at lambda <= 64; sup T/E = 16 is GUESSED (SU(2) floats). Radius-1 family E+eta*C needs lambda > 128/3; no certificate built for radius 1 or 2. (ii) Lemma G: an L2 gap uniform in M,N plus Lemma 2 gives clustering; a form of any range on any enlarged system suffices. (iii) Block tower with polynomial, first-harmonic joint law; two-scale Lemma T; Theorem B: uniform fluctuation gaps plus blocked (6) at effective strong coupling give clustering. Higher harmonics equal a conditional variance. Open crux: fluctuation gap uniform in the background (large fields). No Lean or other-provider check.
