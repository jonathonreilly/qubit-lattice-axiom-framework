# AP80. From a change of plane links to the unconditioned exterior test

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof using [MH80](holes80.md), [QR54 §1](exterior54.md), [PW78 §§1–2](power78.md), [TR78 (5)](trace78.md) and their stated inputs. The off-plane estimate below uses a single inversion of a product convolution. Independent verification pending.

## 1. Claims

Consider the infinite stationary isotropic Wilson law at $\beta\ge1$. Let $X$ be the whole tangential plane at zero, $A_i$ the internal spatial links of the vertex cube $[-b,b]^3$ at time $i$, $b\ge1$, $N$ their number per layer. Let $U$ consist of $A_1$ and all time links from zero to one at vertices of this cube. Use the full four-dimensional exterior $Y_R$ from MH80 with $R\ge64(b+1)$ and the joint translation invariants $\mathcal I$. For any $0<\alpha<1/4$,
$$
 \boxed{\begin{split}
  I(U;Y_R\mid X)&\le C_\alpha e^{C_\alpha \beta N}R^{-\alpha},\\
  I(A_0;Y_R\mid\mathcal I)&\le C_\alpha e^{C_\alpha \beta N}R^{-\alpha/3}.
 \end{split}}                                                      \tag{1}
$$
In particular the power in the spatial reading of PW78 (1) can be any fixed value below $1/12$. The second estimate also holds with the mean squared density error relative to the phase marginal on the left. Both bounds have an exponential volume cost. We do not claim this power for a general four-dimensional patch.

## 2. Invert just one step

Use $S=A_0$ in MH80, with current value $u$. Write $v$ for the time links in $U$ and $y$ for the next internal links parallel transported back along $v$. With orientations chosen from the base, the time plaquette half traces are $u_i\cdot y_i$ in quaternion coordinates. Let
$$
     C(z,y)=\exp(\beta\textstyle\sum_i z_i\cdot y_i)
$$
and use $C$ also for its integral operator with product probability Haar. Write $W(y)$ for the exponential of the spatial plaquette score on the internal faces. Given $X,Y_R$ the law of $(v,y)$ is independent Haar on $v$ times the law of $y$. Indeed the gauges on the vertices at time one preserve $X,Y_R,y$, and act by independent right translations on $v$. The same holds given $X$ alone.

Let $\Delta(y)$ be the conditional density of $y$ given $X,Y_R$ minus that given $X$. The change of the positive half action at $S$ is a ratio of the half spatial weights on the central plane times $C(z,y)/C(u,y)$. Thus with $g(y)=\Delta(y)/C(u,y)$,
$$
             E\|C g\|_2^2\le e^{C_0\beta N}V_+
                    \le e^{C_1\beta N} R^{-1/2}.                  \tag{2}
$$
Indeed the spatial ratio and its reciprocal are bounded by $e^{C_0\beta N}$ with an absolute constant. For the last inequality use MH80 (5)–(7) directly including both terms in (6), absorbing powers of $N,\beta$ into the exponential.

Set $w=g/W$. For $0<r<1$,
$$
              \|C^{-r} w\|_2\le e^{C_r\beta N}.                     \tag{3}
$$
To check this, condition on all links except the internal spatial links on the next row, keeping $v$ fixed. Rotate the internal links by the corresponding vertex gauges. The normalized density in $y$ is proportional to
$$
           W(y) C(u,y)\exp(\textstyle\sum_i h_i\cdot y_i),
                      \qquad |h_i|\le5\beta .
$$
A spatial square touching the rectangle in two edges is wholly internal. Every other incident plaquette apart from the lower crossing uses only one of the active links. This proves the linear-field assertion including the other time neighbor. The normalizing factors and reciprocals are bounded by $e^{C_0\beta N}$. Both densities in $\Delta$ are mixtures of these forms, since none of the conditioned data in either list requires an active link. Apply QR54 (2)–(3) to the remaining product fields. For mixtures, first apply the inverse on finite spectral projections with the same uniform bound, then increase the projections. This proves (3) in the actual infinite conditional laws.

Use the positive convolution and $W^{\pm1}\le e^{C_0\beta N}$. With all norms here on Haar,
$$
  e^{-C_0\beta N}\|g\|_2^2
       \le \langle w,g\rangle
       \le \|C^{-r}w\|_2\|C^r g\|_2
       \le e^{C_r\beta N}\|C g\|_2^r\|g\|_2^{1-r}.
$$
The last step is spectral Hölder. Divide for nonzero $g$, square the resulting bound on $\|g\|_2$, and apply Jensen in (2). Restoring $C(u,y)$ costs another exponential. We get
$$
                E\|\Delta\|_2^2
                    \le e^{C_r'\beta N}R^{-r/[2(1+r)]}.
$$
The lower Gibbs bound on the conditional density given $X$ converts this to the first line of (1) by the chi-squared upper bound on divergence, with $v$ costing nothing. Choose $r<1$ so the exponent exceeds the requested $\alpha$.

## 3. Moving the unconditioned test

Choose $\alpha<\gamma<1/4$ in the first bound. On a jointly ergodic component let $\pi$ denote the spatial patch law and $f_i$ the density of $A_i$ given the **same** $Y_R$ relative to $\pi$. By applying §2 at $i+1$ in the two orientations for $0\le i\le R/4$ and reducing the more remote list to $Y_R$, we have
$$
             E\|f_i-f_{i+2}\|_{L^2(\pi)}^2
                     \le e^{C_\gamma \beta N}R^{-\gamma}.          \tag{4}
$$
Use a radius $\lfloor R/2\rfloor$ about the intervening plane and increase the absolute minimum radius by a fixed factor if necessary, covering smaller radii by the trivial density bound. The laws without the extra conditioning coincide by (708). Project to the exterior by Jensen and use the uniform upper and lower density bounds as in PW78 (2).

For $T=\lfloor R^{\gamma/3}\rfloor$ set $\bar f=T^{-1}\sum_{i=0}^{T-1}f_{2i}$. The squared difference from $f_0$ in mean is at most $e^{C_\gamma\beta N} T^2 R^{-\gamma}$ by (4). For each centered unit vector $F\in L^2(\pi)$, the squared coefficient of $\bar f-1$ in mean is at most
$$
 E\left|T^{-1}\textstyle\sum_i F(A_{2i})\right|^2
                       \le C(1+b)/T .
$$
Indeed TR78 (5) bounds each nonzero-lag term by $C(1+|i-k|/(1+b))^{-2}$ after including the patch in a cube of outgoing triples. The diagonal has norm one. This is a bound on one direction at a time.

As in PW78 §2 use the span of constants and polynomials of degree $4\lceil\log R\rceil$ in the quaternion entries divided by the marginal Haar density. The dimension is at most $C_\delta e^{C_\delta N}R^\delta$ for any $\delta>0$ by the binomial bound. The squared approximation error for $\bar f$ in this span is at most $e^{C\beta N}/R$. Indeed condition on the remaining links, Taylor expand the incident action exponential at degree $\lceil\log R\rceil$ in that action, and divide by the bounded-below marginal. With $m=\lceil\log R\rceil$ the remainder before squaring is bounded by $e^{C\beta N}(C\beta N/(m+1))^{m+1}$, which is at most $e^{C'\beta N}/R$ by $\log x\le x-1$. Mixing preserves the bound. Sum the coefficient estimate over an orthonormal basis orthogonal to constants in this finite span. Choose $\delta<(\gamma-\alpha)/3$ to obtain $E\|f_0-1\|_2^2\le C_\alpha e^{C_\alpha\beta N}R^{-\alpha/3}$. This proves (1) by the divergence bound and disintegration over $\mathcal I$ as in PW78. The argument does not put the full-plane image of a local function in a finite box.
