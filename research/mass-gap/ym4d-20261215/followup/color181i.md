# CH181i. How much of the erased information appears at small noise?

23 December 2026 UTC. OpenAI Codex. Working argument for the actual Wilson law. Use [TE181i §1](ends181i.md) with even $n$ and $\beta>0$. This uses [PO52 §§2–3](posterior52.md)'s one-link estimates in a different experiment. Compare the square of the clean force in [IN176i (1)](initial176i.md). The bounds here are linear in a conditional **divergence**, which can itself be small.

## 1. Two noise scales

Heat only the first row $x$ of the two pins by independent round unit sphere heat with deterministic times $t_e\ge0$ and generator $\Delta$ per link. For $i=a,b$ write
$$
 H_i(t)=N^{-1}\{D_i-D_{\rm KL}(Q_t\Vert (P_i)_t)\},
 \qquad u_r(t)=N^{-1}\sum_e\frac{r t_e}{1+r t_e}.
$$
The reference in this formula is the pin marginal. Use $\eta_i$ for conditional erasure on one of the six colors in the **full** duplicate experiment. Then for absolute positive constants
$$
 \boxed{\begin{aligned}
 H_i(t)&\ge c\,u_1(t)\eta_i ,\\
 H_i(t)&\ge c\,u_\beta(t)(\eta_i-Ce^{-c'\beta})_+ ,\\
 \eta_i&\le C\min\{w,\ w/\beta+e^{-c'\beta}\}.
 \end{aligned}}                                                       \tag{1}
$$
Thus the factor $e^{12\beta}$ of [ER171i (4)](erase171i.md) can be dropped. The second lower has an error *inside* the noise factor. Neither bound requires a finite spatial aspect. The first bound and $\eta_i\le Cw$ also hold on odd circles.

Lift both clean pin laws by the **same** two reference bridges. This preserves divergence. Retain all data except the starting links of one color, heating only those links. This output can simulate the pin display with all requested times by heating the other starting links and forgetting the extra data. Hence its entropy loss is a lower bound for $NH_i$. Given the retained exterior the clean reference is $\prod_{e\in C}\nu_e$, with $\nu_e(dx)\propto e^{h_e\cdot x}dx$ on the three-sphere, $|h_e|\le6\beta$. The changed law need not be a product.

Order the active links. Let $q_e$ be the changed one-link law given the exterior and the **clean** preceding links. Put $d_e=D(q_e\Vert\nu_e)$. For the output chain rule, conditioning on the heated past mixes the heated versions of these laws, with the reference unchanged by the past. Convexity gives
$$
 NH_i(t)\ge \sum_{e\in C} E\{d_e-D(q_e P_{t_e}\Vert\nu_e P_{t_e})\},
 \qquad \sum_{e\in C}E d_e=N\eta_i,                                  \tag{2}
$$
with $P_t$ now the single-link heat operator and expectation over the changed inputs. In particular no sum of leave-one-out costs is substituted for the chain rule.

## 2. One sphere, two estimates

Use the convention $\operatorname{Ent}_\nu(f^2)\le A\nu|\nabla f|^2$. If this holds, then for any $q\ll\nu$ of finite divergence,
$$
 D(q\Vert\nu)-D(qP_t\Vert\nu P_t)
             \ge \frac{4t}{A+4t}D(q\Vert\nu).                        \tag{3}
$$
Indeed $\nu P_v$ has constant at most $A+4v$. Split the entropy into the entropy under $\nu$ of $P_v f^2$ and the mean heat-kernel entropy. For the first use $|\nabla\sqrt{P_v f^2}|^2\le P_v|\nabla f|^2$. For the second differentiate $P_{v-r}[(P_r f^2)\log(P_r f^2)]$ from $0$ to $v$. The negative derivative is bounded by $4P_v|\nabla f|^2$ by the same gradient inequality. The inequality follows by realizing the heat as averaging over right translations, which are isometries, then Cauchy. Positive regularization handles zeros. At $v>0$ the divergence derivative is minus relative Fisher by both heat equations. Test the entropy inequality on the square root density ratio, integrate from positive times and use data processing at zero. This also works for a cap-supported reference.

PO52 §2 gives $A\le C$ uniformly in the field, by splitting off the radial entropy. Consequently (3) bounds each summand of (2) below by $c\,t_e/(1+t_e)$ times $E d_e$. Average over uniform orders. Translations preserving the transverse parity are transitive within the color, so each mean cost is $6\eta_i$. The best color has at least the overall mean noise factor. This proves the first inequality of (1).

A field-uniform improvement to $A\le C/(1+|h|)$ on the whole sphere would be false. With $h\cdot x=k x_1$, $k>0$, take $f=e^{-k x_1}$. Then $\nu f^2=1$, $\operatorname{Ent}_\nu(f^2)=2k\nu x_1$ and $\nu|\nabla f|^2=k^2\nu(1-x_1^2)=3k\nu x_1$ by reflection and integration by parts. The ratio is $2/3$ even for arbitrarily large $k$. Thus a bound of order $k t$ at zero on the lost fraction for arbitrary such pairs would also fail, by differentiation. These tilted inputs need not be Wilson prefixes.

## 3. Paying for exceptions under the changed law

Take $\beta\ge1$. Call a field strong if $k=|h_e|\ge4\beta$. For strong fields flag the clean link according to membership of the closed cap $F$ of angle $\pi/3$ around $h_e/k$. For fixed prefix reveal the flag even after heating. The loss without the flag is at least the mean of the losses with the flag, since the clean divergence already includes it. On $F$ the conditional reference has $A\le C/\beta$ by PO52 §3. In normal coordinates the convex ball has potential $-k\cos r-2\log(\sin r/r)$ of Hessian at least $k/2$, and the map out is 1-Lipschitz. Use (3) on that part only.

Here are the costs to restore $d_e$. The log density ratio of $q_e$ to $\nu_e$ oscillates by at most $4\beta$. In the ratio of the two pin kernels the common spatial half weight cancels. Varying one starting link changes each remaining log integral by at most $2\beta$, by its single temporal face. Integrating later links with their product reference preserves the ratio bound. Thus $d_e\le4\beta$ and even the divergence conditional on the complement of the cap is at most $4\beta$. For strong fields $\nu_e(F^c)\le C e^{-c\beta}$ by comparison to the cap of half the angle, and $\nu_e(F^c)\ge c e^{-12\beta}$ by Haar comparison. The flag divergence is at most $Ce^{-c\beta}+C\beta q_e(F^c)$ by dropping the nonpositive input log probabilities. Consequently the mean cost omitted per link is bounded by
$$
 C e^{-c\beta}+C\beta\Pr_{\widehat Q_i}
              \{k<4\beta\ \text{or}\ (k\ge4\beta,\ x_e\notin F)\}.
$$
Every incident face has the ordinary period-$n$ marginal under $\widehat Q_i$, since either arm with its pins does. The event requires some one of six half traces below $3/4$, since otherwise $h_e\cdot x_e\ge 9\beta/2$ and $k\le6\beta$. Thus PO52 §3's reflection estimate bounds the probability by $Ce^{-c\beta}$ on these even tori. This uses the changed **average**, with no assertion of a small conditional probability on a selected prefix.

Substitute in (2), average orders and choose the best color as before. For $\beta<1$ absorb the bounded costs in the error. Finally for uniform times $T$, $H_i'(0)=w$ by the two forward heat equations on smooth positive pin laws. This proves all of (1).

## 4. Consequence for both force integrals

At $n=4d$, $a=d$, $b=3d$, $B=2d$, use [CI62](circle62.md)'s clean four pins $U$ and independent pairs $P$. Their first pair has laws $Q,P_a$. With noise only on row $x$,
$$
 \boxed{\quad
 \frac{2G_B-G_{2B}-D(U_t^x\Vert P_t^x)}N\ \ge\ H_a(t).
 \quad}                                                            \tag{4}
$$
Indeed in the chain rule past the first pair the reference second pair is independent. Its expected divergence can only decrease on heating the conditioning data. For uniform $T$, the left side is bounded above by **each** of $4\int_0^T j_{\rm CI}$ and $\int_0^T d_{\rm FR}$, by [NL173i §1](noise173i.md). The proof there of this direction is algebraic at every $\beta>0$.

Under TE (1)'s positive local band premise on these periods, let $T>0$ vary arbitrarily, even with the spatial volume. Then
$$
 \liminf\left[
 \frac{1+T}{T}\min\left\{4\int_0^T j_{\rm CI}(v)\,dv,\
                         \int_0^T d_{\rm FR}(v)\,dv\right\}
                    \right]^{1/B}\ge e^{-E}.                         \tag{5}
$$
Use the first lower of (1) in (4) and $B=2a$. Even if $T$ is exponentially small, no approximation to the derivative is used in (5). For unequal times with $u_1(t)>0$ the same conclusion holds for the left side of (4) divided by $u_1(t)$. The argument gives no rate upper, no fraction of the entire divergence in one color, and no pointwise lower at a specified positive noise time. Independent checks requested.
