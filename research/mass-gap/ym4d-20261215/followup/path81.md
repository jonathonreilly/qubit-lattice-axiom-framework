# FP81. One bridge force has an exponential moment over the entire heat path

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof in the exact finite experiments of [FR62 §1](force62.md), [CI62 §1](circle62.md), [AP75 §1](alternate75.md) and [CP75 §1](period75.md). Compare the different Gaussian path of [PE62 §1](period62.md). Independent check open.

## 1. One intervening row versus both

Use the ordinary periodic pure SU(2) Wilson transfer in Perron units $R$, even spatial side $s\ge8$, $N=3s^3$, even short period $B=2d\ge4$, $K=R^d$, $G_l=\log\operatorname{Tr}R^l$. Write
$$
 \delta=G_B-G_{2B},\qquad D_B=2G_B-G_{2B},\qquad
 d_x=R^B(x,x),\qquad f_x(y)=K(x,y)/\sqrt{d_x}.
$$
Take the ordinary **long** circle of period $2B$ at every $d$ steps, in order $x,y,z,w$. Given $x,z$ the two intervening rows $y,w$ are independent with common density $u=f_x f_z/h$, where
$$
 h=h(x,z)=\int f_x f_z,\qquad
 q(x,z)=e^{-G_{2B}}R^B(x,z)^2=e^{-G_{2B}}d_x d_z h^2
$$
is the density of the two fixed pins. These are the AP75 formulas. Run product heat with generator the sum of the unit sphere Laplacians from $y$ and $w$ independently. Keep $x,z$ exact. Let $a_t,b_t,u_t$ be the heat evolutions of $f_x^2,f_z^2,u$. On the first noisy path $Y_t$ put
$$
 \begin{split}
 v_t&=\tfrac14|\nabla\log(a_t/b_t)|^2,\qquad
 r_t=\left|\nabla\log\frac{\sqrt{a_t b_t}}{u_t}\right|^2,\\
 H_y&=\int_0^\infty v_t(Y_t)\,dt,\qquad
 J_y=\int_0^\infty r_t(Y_t)\,dt .
 \end{split}
$$
Use $H_w,J_w$ on the second path. The gradients are over a full spatial row. By the Haar substitution of FR62 and CI62 they are differences of posterior Wilson forces. The first compares **two short circles**, pinned differently. The second compares their mean force with the long bridge force. In particular $v_t+r_t$ is the average of the two squared differences from the long prediction. All expectations below use ordinary long samples and independent heat paths, with no change of the sampled law.

At every finite geometry and $0<\beta<\infty$,
$$
 \boxed{\begin{aligned}
 E e^{H_y}&\le e^\delta, &
 E\exp\big((H_y+H_w)/2+(J_y+J_w)/4\big)&\le e^\delta,\\
 E\exp(H_y+H_w)&=e^{D_B}, &
 E\exp\big((H_y+J_y+H_w+J_w)/4\big)&\le e^\delta .
 \end{aligned}}                                                    \tag{1}
$$
The last inequality is included to display the control of the **integrated squared error in the noisy-period experiment with the alternating exact pins**. In particular the probability that this sum of integrals exceeds $4(\delta+u_0)$ is at most $e^{-u_0}$. These are path tails over every duration including intermediate noise. They strengthen a first-moment estimate for these ordinary samples. They do not assert that the geometric tilt of FR62 can be discarded.

## 2. Heat evolution of a product

For any positive smooth initial probability densities $a,b$ on a finite product of spheres, start $u=\sqrt{ab}/h$ where $h=\int\sqrt{ab}$. Allow heat on any common subset, with the other entries unchanged. In the following identity use gradients on the heated entries. For $0\le\lambda\le1$, any bounded test $F$, and any finite $T$,
$$
 E_u\left[F(Y_T)\exp\int_0^T
      (\lambda v_t+\lambda(1-\lambda)r_t)(Y_t)\,dt\right]
  =\int F\, u_T^{1-\lambda}(\sqrt{a_T b_T}/h)^\lambda .           \tag{2}
$$
In fact the density on the right starts at $u$. Write its log as a convex combination of the three logs with weights $1-\lambda,\lambda/2,\lambda/2$ and subtract $\lambda\log h$. Applying $\partial_t-\Delta$ to the density and dividing by it gives the weighted variance of the three scores, precisely the displayed potential. For the expectation formula, expand the exponential into time-ordered integrals and use the heat transitions successively between multiplications by the potential. On a compact finite interval all densities are bounded above and away from zero and the potential is bounded. The resulting series converges by the exponential series, and iteration of Duhamel's formula for the density gives the same series by symmetry of the heat kernel. This proves (2) including the constants and the time direction.

With all entries of **one** intervening row heated, the three densities tend uniformly to one. Take $F=1$ and increase $T$ to infinity, using monotone convergence. Thus
$$
 E\{\exp(\lambda H_y+\lambda(1-\lambda)J_y)\mid x,z\}=h^{-\lambda}.
                                                                    \tag{3}
$$
In particular at $\lambda=1$ the conditional moment is $1/h$. At $\lambda=1/2$ multiply (3) on the two independent paths. The relevant two averages are
$$
 \begin{split}
 E_q(1/h)&=e^{-G_{2B}}\langle \sqrt{d_\cdot},R^B\sqrt{d_\cdot}\rangle
                                    \le e^{G_B-G_{2B}},\\
 E_q(1/h^2)&=e^{-G_{2B}}\left(\int d_x\,dx\right)^2=e^{D_B}.
 \end{split}                                                       \tag{4}
$$
The first uses the contraction, the second the entire normalization. These prove (1).

For the same $s,\beta$, sum the log moments in the first line of (1) separately on periods $B,2B,4B,\ldots$. Each sum is at most $G_B$ by telescoping. At fixed coupling the spatial-first limit of $\delta/N$ tends to zero at large $B$ by the pressure argument of CP75. Thus the unweighted path tail above any positive threshold times $N$ is exponentially small in $N$ at all sufficiently large fixed periods. This assertion uses no vanishing of the residual heat.

## 3. Which pin pairs pay for the full moment

Let $\mu_B(x)=d_x e^{-G_B}$. When weighting the paths by $\exp(H_y+H_w-D_B)$ the two pins have **exactly** the independent law $\mu_B\otimes\mu_B$, by (3)–(4). With $F$ retained in (2), at a finite time the weight with both integrals truncated at that time and normalized gives exactly the four-row tilt of FR62 at that time. Indeed $h^2$ in $q$ cancels the two denominators. Thus the weighting statement at infinity describes the terminal value of the same experiment.

Quantitatively, for $u_0\ge0$,
$$
 \begin{split}
 q\{-\log h\ge u_0\}&\le e^{\delta-u_0},\\
 (\mu_B\otimes\mu_B)\{-\log h\le u_0\}&\le e^{u_0-G_B}.           \tag{5}
 \end{split}
$$
The second follows from $E_{\mu_B\otimes\mu_B}h\le e^{-G_B}$ by the same contraction. In particular at $u_0=D_B/2$ both errors are bounded by $e^{-G_{2B}/2}$. A positive residual would put essentially all the weight of the full exponential moment on a set exponentially unlikely under the unweighted pin law. Even in that case the first moments of the two **separate exponentials** each have vanishing log per link in the iterated limit. Conditional independence does not suffice to multiply their unconditional bounds.

## 4. Four noisy rows

For CI62 heat **all four** rows. In (2) now take $a=P_0$ the short pairing, $b=P'_0$ the switched pairing, $u=U_0$ the ordinary long law and $h=e^{-D_B}$. Use $A_T=\int\sqrt{P_T P'_T}$. Write $I_T$ for the integral to $T$ of
$$
 \tfrac12\big(|\nabla\log(U_t/P_t)|^2+|\nabla\log(U_t/P'_t)|^2\big)
$$
along the four noisy rows started on $U_0$. This is $v_t+r_t$ in (2) for this new experiment. Then
$$
 \boxed{\quad
  E e^{I_T/4}\le (A_T/A_0)^{1/2},\qquad
  \log E e^{I_T/4}\le CN\big[(\beta T)^2+\beta T(\sqrt\xi+\xi)\big]
             \quad(\beta T\le c),
 \quad}                                                            \tag{6}
$$
where $\xi=(G_B+G_{3B}-2G_{2B})/N$. Use (2) at $\lambda=1/2$ and Cauchy on the terminal integral, then CP75 §1's bound on the four-row affinity change. By symmetry $E I_T=4N\int_0^T j_{\rm CI}(t)\,dt$. The exponent in (6) controls large values along a heat trajectory, beyond that mean. It holds for every finite $T$ in its first form. At infinity that first right side is $e^{D_B/2}$, with no cancellation of the residual as in (1). We have no small bound at intermediate noise for all four rows, no physical exponential decay of $\delta$ and no upper on $D_B$ from (5).
