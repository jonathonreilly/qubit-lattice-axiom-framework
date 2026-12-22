# PE173i. Wilson endpoint rates and positive neutral spectral weight

22 December 2026 UTC. OpenAI Codex. Working proof using [JM173i](adapt173i.md) and [LM173i](motion173i.md), pending independent verification. No stopped estimates, running hypothesis or framework inputs. Here $J$ is a length. Use $\mathcal J$ for the per-link variance in [ST172i](star172i.md).

## 1. Ordinary tori

Take the pure isotropic Wilson law with $\beta$ sufficiently large, $J$ dyadic,
$$
           \sqrt\beta\le J\le\beta^p,\qquad p=1/2+1/3000 ,
$$
even spatial side $s$ and period $n=2j$, both at least $64J$. Let $1\le k\le j/2$ be integral, $a=j-k$, $b=j+k$, $u=\min(k/J,1)$, $N=3s^3$. Write $m_l(x,z)=\nabla_x\log K_l(x,z)$ for the ordinary symmetric Wilson transfer power with both half weights, in the unit sphere metric on each link. Per-step normalizations cancel. With $x=X_0,z=X_a,y=X_j$ on the actual $n$ circle,
$$
 \boxed{\begin{aligned}
 \mathcal J/\beta
    &=\frac{E|m_a(x,z)-m_j(x,y)|^2}{N\beta}
       \ \ge c J^{-4}u e^{-Cn/J},\\
 w/\beta
    &=\frac{E|m_a(x,z)-m_b(x,z)|^2}{N\beta}
       \ \ge c J^{-4}u^2 e^{-Cn/J}.
 \end{aligned}}                                                       \tag{1}
$$
In particular in the exact endpoint problem [FL64 (3)](flow64.md), $n=2B=4d$, $k=d$, $j(0)=2\mathcal J$. Choose $J$ the dyadic floor of $\beta^p$. Any exponential upper $j(0)\le \exp(-(\gamma_\beta-o(1))B)$ on any joint sequence $s,B\to\infty$ at each such fixed coupling must satisfy
$$
              \gamma_\beta\le C\beta^{-p}.                            \tag{2}
$$
Indeed all prefactors in (1) are fixed before this limit. A strictly positive lower limit of $m_\beta\gamma_\beta$ therefore requires $m_\beta\ge c\beta^p$ eventually. This is a necessary condition on the inverse spacing. It supplies no positive decay exponent. The much longer scales in [RT172i](returns172i.md) require extra inputs.

## 2. The short signal with the new divergence

Use the three divergence-free initial fields $D_\alpha$ of JM. Write $F$ for either $\cos\sqrt{1+|q|^2}$ or $\sin\sqrt{1+|q|^2}$,
$$
 f=F(Q),\quad b_\alpha=(\partial_\alpha F)(Q),\quad
 V=\sum b_\alpha D_\alpha,\quad d=\operatorname{div}V=\sum D_\alpha b_\alpha,
 \quad H=V+d/2 .
$$
Here $Q$ is the one-row loop vector of LM. The coefficient vector is denoted $\mathbf b$ below to distinguish it from the long length. Thus $|d|+|V f|\le C$, $H^*=-H$ on smooth test functions by Haar integration, and color contraction gives gauge invariance. The scalar $f$ is also invariant under spatial center flips since its words are contractible.

There is a choice with $E V f\ge c_0>0$. Indeed take the score vectors $s_+,s_-$ with height $J$ in JM (1). For $w_0(q)=q/\sqrt{1+|q|^2}$ integration by parts gives
$$
 E[w_0(Q)\cdot(s_++s_-)]=E\sum D_\alpha w_{0,\alpha}(Q)
              = E\operatorname{div}_{q} w_0(Q)+o(1).
$$
The last equality uses LM (2). The divergence is nonnegative and at least one on $|Q|\le1$. Thus $E|w_0(Q)|^2$ is bounded below by JM and Cauchy. The sum of the squared gradients of the two choices is $|w_0|^2$. Choose the larger in expectation and use LM (2) again. Also $E|f_l-f_0|^2\le Cl/J$ for $f_l=f(X_l)$ by LM (1).

Write $Z_n=\operatorname{Tr}K_n$ and put
$$
 C(l)=Z_n^{-1}\operatorname{Tr}(K_{n-l} H K_l f),\qquad
 L(l)=Z_n^{-1}\operatorname{Tr}(K_{n-l} H K_l H^*) .
$$
For $0<l<J$ the exact forward identity is
$$
       C(l)=E\{ f_l(d/2-\mathbf b\cdot s_+)
                      +\sum b_\alpha\,\mathcal D_{+,\alpha} f_l\} .   \tag{3}
$$
Use the JM extension of height $J$, with coefficients $b_\alpha$ evaluated at zero. Differentiation of the first arc in its starting row gives the action derivative there. For **every** other varied link on that side, including the temporal links and those beyond $l$, integrate by parts on the whole circle. This supplies its action derivative, its Haar divergence and the derivative on the observation. The coefficients at zero are constant for those derivatives. The changed temporal gauge does not affect the radial derivative by LM §1.

Replace $f_l$ by $f_0$ in the first term at cost $C\sqrt{l/J}$. It now equals $-E V f/2$ by reflection and the full score identity. In the second term use the same temporal frame for the two rows, LM (1)–(2) and the bounded Hessian of $F$. This gives $E V f+O(\sqrt{l/J}+l/J)+o(1)$. Thus for some fixed small dyadic $\delta$, $l_0=\delta J$,
$$
                   C(l_0)\ge c,\qquad L(l_0)\ge c^2,\qquad
                   L(l_0/2)\le C .                                   \tag{4}
$$
For the middle bound use spectral Cauchy and $|f|\le1$. For the last, insert the two derivatives of the kernel at the ends of the **same** length-$l_0/2$ arc. Extend inward using the shorter, self-contained JM slabs of height $l_0/16$. The two derivatives insert the product of $d/2-\mathbf b\cdot s$ at the two ends, since no varied links, coefficients or affected faces meet across strips. This follows by interior integration by parts as above, with no action on the opposite insertion. Use JM (1) on the original circle and Cauchy. In the transfer eigenbasis $L(t)$ is the positive sum with weights $\lambda_i^{n-t}\lambda_j^t|H_{ij}|^2/Z_n$. The differentiated kernels are smooth and Hilbert–Schmidt at positive integer lengths, so splitting powers justifies these pairings as in [ED152i §4](shift152i.md). Symmetry follows by skewness. Extrapolating the log-convex secant in (4) gives
$$
                      L(a)=L(b)\ge c e^{-Cn/J}.                       \tag{5}
$$

## 3. Force comparison

For $r=\min(k,J)$ and $i=a,j$ put
$$
 p_{i,\alpha}=D_{\alpha,x}\log K_i(x,X_i),\quad
 P_i=(H_x K_i)(x,X_i)/K_i(x,X_i),\qquad
 Y=(H_z K_r)(z,X_{a+r})/K_r(z,X_{a+r}).
$$
Projecting the JM negative half score from the start of the $r$-arc onto its endpoints gives the corresponding $D_\alpha\log K_r$. When coefficients read beyond $r$, condition also on the exterior. With the endpoints fixed the interior still has its ordinary bridge law, and integrating its derivatives, including those of temporal links, gives zero with the divergence included. The starting motion only reads its own row. The same proof works on any longer arc with height $J$ fitting inside. Consequently
$$
       E Y^2\le C/u,\qquad E p_{a,\alpha}^2\le C .
$$
Use the ordinary transfer identities [NP171i (3)](near171i.md),
$$
                      E P_a Y=-L(a),\qquad E P_j Y=L(b).
$$
In the first product the derivatives are on opposite arcs and the one at $z$ moves to the first by skewness. In the second one can replace $P_j$ by the first-step mark on the backward half from $x$ because $a+r\le j$. Both derivatives then lie on the same $b$-arc. These identities use only row kernels after the projection. The $d/2$ cancels in $P_a-P_j$, so Cauchy and (5) give one direction with
$$
 A=E(p_{a,\alpha}-p_{j,\alpha})^2\ge c u e^{-Cn/J}.
$$
Write $D=D_\alpha$, $p_a=p_{a,\alpha}$, $q=D_x\log K_b(x,z)$. Projecting the outgoing first-step mark from distance $a$ to $j$ at fixed $x$ gives $p_{j,\alpha}$. The product of the two incident first-step marks has expectation both $E p_a q$ and $E p_{j,\alpha}^2$ by conditioning at the two cuts. Therefore $E p_a(p_a-q)=A$, giving $E(p_a-q)^2\ge c A^2$. In each translated box $|D|^2\le CJ/\beta$. Summing over at least $cN/J^3$ disjoint boxes gives (1).

For example [ER171i (1)–(2)](erase171i.md) now give, for $G_n$ the Perron-normalized log heat,
$$
 \frac{G_{n-2k}+G_{n+2k}-2G_n}{N}
       \ge\eta_{a|b}\ge c J^{-8}u^2 e^{-Cn/J}.                       \tag{6}
$$
The conditional information $I_1/N$ in [MI171i (2)](info171i.md) has the same lower. Equations (1) and [ST172i (1)](star172i.md) give a corresponding lower for the fixed six-face contrast $\Delta_*$ with the factor $c_\beta\beta^2$ in place of the absolute prefactor. No conditional upper on an exceptional pair of pins was used.

## 4. A whole spatial array and a local spectral test

At fixed $\beta,s$ first let the even time period go to infinity. Use the stationary Perron law and positive transfer contraction $P$ of [NC152i §2](count152i.md). All finite-window estimates pass by trace norm convergence of the complementary power. Write $M=\lfloor s/(16J)\rfloor^3$. In the gauge-invariant sector neutral under the three spatial center flips, with $E$ now denoting energy in lattice units, the conclusions [NC (1),(11)](count152i.md) hold in the present range. In particular
$$
 \begin{split}
  \#\{0<E\le B_0 l/J\}&\ge c\exp(c l\log(eM/l))\quad (1\le l\le M),\\
  \#\{A_0/J\le E\le B_0/J\}&\ge c M,\qquad
  g_s^0(t)\ge cM e^{-Ct/J}\quad(t\ge1)
 \end{split}                                                         \tag{7}
$$
for positive absolute constants, counting multiplicities, with $g_s^0$ the neutral log trace in Perron units. One of the two single-box readings has at least $c$ squared vacuum spectral weight in this positive band.

Here are the changes needed for this use of NC. Pack the boxes at stride $16J$ as there. Instead of fixing the transverse links, condition on the exterior $\mathcal E$ of **all** links in disjoint enlarged boxes of spatial side $12J$ through heights $-J$ to $J$, leaving all varied links in the interiors. Include the row words and frame paths in the respective boxes. The fixed root construction has box side $8J+1$ and the stencils need only $O(K)$ more. No face joins two interiors, so their conditional laws factor. In box $i$ put
$$
 B_{i,r}=\mathbf b_i\cdot(s_{+,i,r}+s_{-,i,r})-d_i,\qquad 1\le r\le J .
$$
By JM the unconditional second moment is at most $C J/r$. Conditional integration by parts gives
$$
 E[B_{i,r}\mid\mathcal E]=0,\quad
 E[B_{i,r}f_{i,0}\mid\mathcal E]=E[V_i f_{i,0}\mid\mathcal E],\quad
 E[B_{i,r}f_{i,r}\mid\mathcal E]=0
$$
since the tip row is fixed in the motion. Here $E[\cdot]$ denotes expectation. The interior divergence is essential even though the starting fields still have zero divergence. This proves the full inputs NC (2)–(4), including conditioning of the pair of readings. The proof of NC (5) by conditional Cauchy and Markov, and the tensor and rank estimates of NC §§3–6, use only these inputs, product conditioning, bounded readings and the stationary positive transfer. Thus they apply verbatim with this exterior and give (7).

For the local test alone, pair $B_{i,J}$ with $f_{i,0}-f_{i,J}$ to get $\langle f_i,(1-P^J)f_i\rangle\ge c$. Spectral mass below $A_0/J$ contributes at most $A_0$ to this form. Above $B_0/J$ the one-step bound in §2 gives at most $C/B_0$ for $J\ge B_0$. This directly proves the positive-band weight.

Consequently on any scaling $m\to\infty$, $m=o(\beta^p)$, $s/m\to\infty$ in this order of vacuum construction, take the dyadic floor of $Rm$ at each fixed integer $R\ge1$. Use the original NC below $\sqrt\beta$ and (7) above it. A common subsequence of the two readings at each $R$ retains weight $\ge c$ for at least one of them in each closed physical band $[A_0/R,2B_0/R]$, by weak compactness on compactified energy and the closed-set inequality. One can center or move the insertions inside positive time by a fixed physical distance, changing the lower by at most a constant factor for the latter. Hence a vacuum reconstruction retaining these bounded local two-point functions for all $R$ has no positive gap. Neither retention nor that scaling is required of an arbitrary interacting construction. The simple vacuum of a finite spatial transfer does not prove uniqueness in a continuum limit.
