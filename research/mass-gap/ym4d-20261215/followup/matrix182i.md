# EM182i. The full matrix of changes at two ends

23 December 2026 UTC. OpenAI Codex. Working argument. [TE181i](ends181i.md) used the diagonal of a matrix. Here every pair of positions contributes, and a block can carry arbitrarily many normalized tests. The estimate uses two conditional means under the changed law. No joint exponential estimate for a bilinear form is needed.

## 1. Statement

Use pure isotropic four-dimensional Wilson SU(2), probability Haar, exponent $\beta>0$ times the sum of plaquette half traces. Use the full symmetric transfer with the vertex projection and spatial half weights. Take even spatial side $s\ge8$, integers $b>a\ge3$, $n=a+b$, $K_t=(T/\|T\|)^t$, $Z_t=\operatorname{Tr}K_t$, $G_t=\log Z_t$. Take the two endpoint densities, using pointwise products,
$$
 Q=K_a K_b/Z_n,\qquad P_i=K_i^2/Z_{2i},\qquad D_i=D_{\rm KL}(Q\Vert P_i)
 \quad (i=a,b).
$$
Thus $D_a+D_b=G_{2a}+G_{2b}-2G_n$. In either comparison add two conditionally independent paths of length $i$ between the pins $x,z$. Write $\widehat Q_i,\widehat P_i$ for these extensions and $d_i$ for the mean conditional divergence of the **entire starting row given all other variables**. Reversal gives the same value at the terminal row. The density ratio depends only on the pins, so $d_i\le D_i$.

Take $m$ nonempty blocks of spatial links. Use disjoint supports including coefficient links and collars, so no face meets two changed blocks. At each block take a finite list of real, gauge-invariant row operator pairs $Y_p,X_p$, each acting only there by integration on the changed links, with bounded continuous local kernels. Index $p$ includes both block and label. Require
$$
 Y_p^*=-Y_p,\quad X_p^*=X_p,\qquad
 TX_p+X_p T=T Y_p-Y_p T .                                         \tag{1}
$$
In a real eigenbasis on the gauge-invariant space write $\lambda_r$ for the normalized eigenvalues. They are positive there, since the unprojected temporal convolution has strictly positive quadratic form by the exponential series and polynomial density, and the spatial weight is bounded away from zero at each size. Thus
$$
              (X_p)_{ru}=\frac{\lambda_r-\lambda_u}{\lambda_r+\lambda_u}
                                  (Y_p)_{ru}.
$$
All traces below restrict to that space. The operators commute with projection.

Write $h_B=(B_x g)/g$ with $g$ the integrand of the outgoing step, including its temporal links and spatial half weights. The same quotient results on a longer arm. Use the reversed step to read from its other end. For each block separately impose
$$
           \sum_{p\text{ there}} h_{Y_p}^2\le1,\qquad
           \sum_{p\text{ there}} h_{X_p}^2\le1                         \tag{2}
$$
pointwise. Fixed finite lists admit a common positive rescaling independent of sizes at fixed coupling, by bounded face incidence. No uniformity in that rescaling is assumed.

Set $L_{pq}=Z_n^{-1}\operatorname{Tr}(K_b Y_p K_a X_q)$. Then
$$
 \boxed{\begin{aligned}
 L_{pq}&=\sum_{t=a}^{b-1} Z_n^{-1}\operatorname{Tr}(K_t X_p K_{n-t} X_q),
                      &L&\succeq0,\\
 \|L\|_{\rm HS}^2&\le20\min(d_a,d_b),&
 \|L\|_{\rm HS}^2&\le C m\min\{(b-a)^2/a^6,\,1/a^4\}.
 \end{aligned}}                                                       \tag{3}
$$
Here $C$ is absolute, including for changing coupling, supports, kernels and list sizes. The second bound also holds after keeping any subset of **unordered** spectral pairs in the first line, with both orientations. Positive order gives the first bound for those submatrices of the spectral sum as well. Inserting (1), pairing $r,u$ with $u,r$ and summing the geometric series proves the first line. For instance the weight of $(Y_p)_{ru}(Y_q)_{ru}$ per unordered pair with $\lambda_r>\lambda_u$ is
$$
  Z_n^{-1}(\lambda_r^b\lambda_u^a-\lambda_r^a\lambda_u^b)
                 \frac{\lambda_r-\lambda_u}{\lambda_r+\lambda_u}.
$$
Ties give zero. Cauchy and bounded operators justify the trace expansions.

## 2. Keep covariance on the ordinary circle

For $B=Y,X$ write $H_B=E_n h_B h_B^\top$ on the ordinary $n$ circle, with the marks in a column, and
$$
 C_B(t)_{pq}=Z_n^{-1}\operatorname{Tr}(K_t B_p K_{n-t} B_q^*),
                    \qquad 0\le t<n .
$$
These are positive semidefinite by the eigenbasis expansion. In particular $C_X(0)\preceq C_Y(0)$ by (1). Integrating the incoming and outgoing marks from the same row gives $C_B(0)$ as their cross moment. Indeed for one linear combination $B$ the two arm kernels after integration give the pairing of $B K_1$ with $B K_{n-1}$ divided by $Z_n$. Both marginal second moments equal the same quadratic form of $H_B$, so $C_B(0)\preceq H_B$.

For distinct blocks the product of two outgoing marks inserts $B_p B_q T$ on the same step. This is exact before projection since the local weight ratios and kernels on the two blocks do not affect each other. Thus off the diagonal **blocks**, $H_Y=-C_Y(0)$ and $H_X=C_X(0)$. For the operation $\mathcal D$ keeping diagonal blocks, this gives
$$
 H_Y\preceq \mathcal D(H_Y+C_Y(0))\preceq2I,\qquad
 H_X\preceq\mathcal D H_X+C_X(0)\preceq3I .                            \tag{4}
$$
Here (2) bounds the trace in each diagonal block of either raw moment by one. In particular $\operatorname{Tr} H_Y\le m$.

For a second estimate sum the outgoing $Y$ marks on every time step. Two different steps at cyclic distance $t$ give cross moment $-C_Y(t)$, including neighboring steps, by inserting $Y_p T$ and $Y_q T$. Nonnegativity of the second moment of the whole sum divided by $n$ gives
$$
                        \sum_{t=1}^{n-1} C_Y(t)\preceq H_Y.            \tag{5}
$$
This uses a single ordinary circle. The diagonal contribution is the raw moment, not the product of two operators.

## 3. Two conditional projections pay for all pairs

In either duplicate let $u,u'$ be the $Y$ marks at $x$, one per arm, and $v,v'$ the $X$ marks at $z$. Each individual arm has the ordinary $n$-circle marginal under $\widehat Q_i$. In particular (4) holds for each of these four vectors there. Since the two end changes are on distinct steps, $E_{\widehat Q_i}uv^\top$ equals $L$ for $i=a$ and $-L$ for $i=b$, the latter by transposition and skewness. The primed product gives the same answer.

Let $\mathcal E_x$ reveal everything except the changed links at $x$ of all the blocks, and define $\mathcal E_z$ similarly. Under $\widehat P_i$, given $\mathcal E_x$, these blocks are independent, with the vector $u+u'$ centered block by block by skew adjunction in Haar. At $z$ the analogous centered vector is $v'-v$ by symmetric adjunction. For example the first centering integrates $(Yg)g'+g(Yg')$ in the changed block. This need not center either summand. Under $\widehat Q_i$ put
$$
 f=E[u+u'\mid\mathcal E_x],\qquad l=E[v'-v\mid\mathcal E_z].
$$
By (2) the norm per block of either unprojected vector is at most two. Conditional Pinsker in each direction of the unit sphere of coefficients gives
$$
                        E\|f\|^2,\ E\|l\|^2\le8 d_i .
$$
Indeed the sum of marginal divergences at fixed exterior is at most the joint divergence against the product reference, by the chain rule. Its average is at most $d_i$ by revealing the unused links of the row first. Conditioning separately on **all other blocks** in every summand would give no such chain rule.

Since $v$ is revealed by $\mathcal E_x$ and $u'$ by $\mathcal E_z$,
$$
                  \pm2L=E[f v^\top]+E[u'l^\top].
$$
For random vectors $A,B$, $\|E AB^\top\|_{\rm HS}^2\le E\|A\|^2\|E BB^\top\|_{\rm op}$ by Cauchy on each row. Apply this and (4) to the two terms, transposing the second. This proves the first norm bound in (3). One may also use different disjoint families at the two ends in this conditional argument. For a set of translates requiring $q$ disjoint classes, summing over all ordered pairs of classes costs at most $20q^2 d_i$ for the full squared norm.

## 4. A uniform ceiling independent of the number of labels

For each unordered pair let $r$ denote the ratio of smaller to larger eigenvalue, $0<r<1$. Divide its weight in $L$ by its weight in (5), both expressed in the $Y$ entries. The quotient is
$$
 \frac{ r^a(1-r^{b-a})(1-r)}
      {2(1+r)\sum_{t=1}^{n-1} r^t}
 \le C\min\{(b-a)/a^3,1/a^2\}.
$$
Indeed $\sum_{t=1}^{a}r^t\ge c r\min\{a,(1-r)^{-1}\}$. Use $1-r^{b-a}\le\min\{1,(b-a)(1-r)\}$ and $r^{a-1}\le e^{-(a-1)(1-r)}$. Consequently $0\preceq L\preceq C\min\{(b-a)/a^3,1/a^2\}H_Y$. Multiply the resulting trace and operator bounds from (4) to obtain (3). An estimate on each mark with no cross moments would have paid for the square of the number of labels.

## 5. Positive bands survive the restriction

Here are enough local solutions of (1). In temporal gauge use $T_0=D C D$ with $D$ the spatial half weight and $C$ the product of $e^{\beta x_e\cdot y_e}$ on unit quaternions. Take a real continuous **skew** kernel $A$ on a finite set $S$, identity on the exterior, and use $C_S$ on those links only. Average the operators below by simultaneous vertex gauge conjugation:
$$
 U=D^{-1} A C_S D,\qquad W=D C_S A D^{-1}=-U^*,\qquad
 Y=U-U^*,\qquad X=W-U .
$$
Then $TU=WT$ as in TE §2, so (1) follows. The mark on a **bond** with insertion $TU$ before projection has the local ratio $(C_S A C_S)/C_S$ in temporal gauge, with products in the numerator denoting kernel composition. Such ratios are dense in real continuous bond readings antisymmetric under swapping the rows. Indeed approximate the reading times $C_S$ uniformly by tensor polynomials and antisymmetrize. Convolution on each side is invertible on any fixed finite sum of harmonic degrees by rotation symmetry and strict positivity. Average under gauges to approximate invariant readings. Compare the one-bond polynomial argument of [lg1, Lemma 7](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/de138ed5e845d9bce916d6c91d4e20b413fc55f6/research/ym4d/library/lg1.md#L267).

For precision take a local weak limit at fixed coupling with both $s,a$ growing, and its positive time translation $R$ in the gauge-invariant site-reflected completion of [DE64](detect64.md). Write $h_U$ for the outgoing mark. The bond reading just constructed represents $R[h_U]$, by appending one empty step to $TU$. Also $[h_X]=(R-1)[h_U]$ since $WT=TU$. The **bond-odd** family suffices here. For any future cylinder $F$ of fixed width $w$ supported from row 1 onwards, use [DE64 §4](detect64.md)'s fixed-slab move on those rows to replace it, to arbitrary uniform error, by a path function of insertion $B T^w$ with local $B$. The preceding empty bond then has insertion $TB$, represented there by the reversed $h_{B^*}$. This replacement is an identity in integrated pairings outside the slab. Reflect the same construction about the bond center $1/2$. Thus every sufficiently delayed $F-\theta_{1/2}F$ is in the closed span of delayed odd bond readings. In the reflected norm the two tested windows can be kept disjoint by the delay, so the pairing identities suffice, and the uniform errors cost at most twice their size in norm.

Subtract the translate by $-1$ of this difference from the corresponding difference for $\tau_1 F$. The result is $\tau_1 F-\tau_{-1}F$. After a common large delay its multiplier on $[F]$ is a power of $R$ times $R^2-1$. This is nonzero at every finite positive energy. Consequently on each nonempty band $(0,E]$ some fixed $[h_X]$ has positive mass, by density and the two preceding multiplier identities. No bound uniform in the band on the support or on the cost of (2) follows.

For this one rescaled pair, $C_X(t)_{pp}$ at fixed positive $t$ tends to $\langle[h_X],R^t[h_X]\rangle$ by the two step insertions and reflection, as in TE §4. Its finite values are log convex by the positive weights. The secant from 1 to $1+k$ therefore gives $\liminf L_{pp}^{1/a}\ge e^{-E}$ by first taking the growing sizes and then $k\to\infty$. A disjoint packing at fixed positive spatial density gives the same lower for $(\|L\|_{\rm HS}^2/s^3)^{1/(2a)}$. The invariant subspace drops out. This exponential detection and the absolute ceiling in (3) are compatible. Neither supplies the physical exponential upper.
