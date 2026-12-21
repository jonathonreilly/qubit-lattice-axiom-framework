# PI147i. Relative heat from noisy observations on opposite sides of a full row

21 December 2026 UTC. OpenAI Codex, single writer. Working argument on the stated blocking and selection inputs, independent check open. The finite inequality below only needs the ordinary Wilson transfer. No identification of the observations with continuum fields.

## 1. Claim

Keep the ordinary four-dimensional isotropic SU(2) Wilson measure, probability Haar and face cost $\beta(1-\operatorname{ReTr}U_p/2)$. The spatial side is $s=mL$, with $4\mid s$, on [PN144 §1](wp144a.md)'s November family. At its actual $\beta(N,p)$ use the ordinary transfer $R$ including both spatial half weights, temporal link integration and gauge projection, divided by this cube's Perron value. Write $G_b=\log\operatorname{Tr}R^b$ and $G_b^0$ for the corresponding neutral log trace. The common spatial cube and coupling stay fixed in every comparison.

For each $\epsilon>0$ one can choose **one** such run and constants $c>0,M<\infty$ so that on every sufficiently late prescribed period and sufficiently fine mesh, simultaneously for integer $2\le B\le s-Mm$,
$$
 \boxed{\quad G_B-G_s\ \ge\ c L^3 e^{-\epsilon B/m},
 \qquad G_B^0-G_s^0\ \ge\ c L^3 e^{-\epsilon B/m}-\log8 .\quad}       \tag{1}
$$
Take the mesh limit first. This rules out the polynomial **ratio** of [TH145 (1)](theta145.md) on an entire preassigned logarithmic window $B/m\le C_*\log L$ on a suitable run, by choosing $\epsilon C_*<3$. The multiplicity of a time-independent tensor factor cancels. [BI146i (1)](bits146i.md) bounds the absolute log trace. [SL146i (1)](slots146i.md) bounds two costs jointly. Here there is no shape cost. An affine slope in log heat still matters, so (1) by itself does not decide [TC145 (1)](ten145.md). There is no limit in the reference bar within the selected run.

## 2. Price of predicting a block

Use only the ordinary length-$s$ circle and let $X_l$ be the complete spatial row. For integers $1\le a<j\le s/2$ put
$$
 Q_a(j)=I(X_a;X_j\mid X_0),\qquad
                 Q_a(j)\le G_{2(j-a)}-G_s .                       \tag{2}
$$
Indeed use the stationary Perron transition density $p_l$ against its invariant probability $\pi$ and set $b_l=E_s\log p_l(X_0,X_l)$ for $1\le l<s$. The rows have strictly positive continuous kernels at the finite cutoff. A segment of length $d<s$ has density $p_{s-d}(X_0,X_d)e^{-G_s}$ against its stationary path, by cyclic gluing. Its divergence $b_{s-d}-G_s$ increases with $d$. In particular $b_l$ decreases with $l$. The mean divergence of the law of $X_a$ given $X_0,X_j$ from the stationary transition out of $X_0$ is $b_{j-a}-b_j$ by the bridge formula. This pays for $Q_a(j)$ by the chain rule. Set $l=j-a$. Since $j\le s-l$,
$$
 Q_a(j)\le b_l-b_{s-l}
   =G_{2l}-G_s-D\left(e^{-G_s}p_l p_{s-l}\,\pi^2
                            \,\Vert\,e^{-G_{2l}}p_l^2\,\pi^2\right).
$$
Both products in this divergence are pointwise. This adapts [EX47 §1](external47.md) to variable block lengths on one ordinary circle.

Fix a list of $n$ noisy signs $S^+$ made on the positive half $[0,a]$, and make the reflected list $S^-$ on $[-a,0]$, with fresh randomization. Use signs with independent coins given the links, and a common ordering. Use the **same** functions
$$
 p_i(x,u)=E(S_i^+\mid X_0=x,S^+_{<i}=u),\qquad
 U_i^\pm=S_i^\pm-p_i(X_0,S^\pm_{<i}),\qquad O_i=U_i^+-U_i^- .
$$
Here $p_i(x,u)$ denotes a prediction, distinct from the transition density above. One can choose gauge-invariant versions by averaging at the pin for invariant readings. Translate the entire experiment and the prediction functions to each new center, using fresh coins. For $2a<t\le s/2$, put
$$
 C(t)=-\frac1n\sum_i E_s O_i(0)O_i(t),\qquad
 \frac{n C(t)^2}{128}\ \le\ Q_a(t-a)\ \le\ G_{2(t-2a)}-G_s .        \tag{3}
$$
In fact let $D$ include the whole translated slab $[t-a,t+a]$ with its coins. Conditional on $X_0$ the chain is open. Cutting first at $a$ and then at $t-a$ gives $I(S^+;D\mid X_0)\le Q_a(t-a)$. Reverse time for $S^-$ and use $s-t-a\ge t-a$ and the decrease of $Q_a$ along this open chain. Internal temporal links do not change screening by full spatial rows. Conditional Pinsker for each sign gives
$$
       \sum_i E_s |E_s(U_i^\pm\mid X_0,S^\pm_{<i},D)|^2
                      \le 2Q_a(t-a).
$$
Pair with the corresponding $O_i(t)$ of modulus at most four and apply Cauchy to the sum, separately for the two signs. This gives (3). Using both prefixes at once would require another prediction.

Integrate out the coins within each slab. Its residual difference mark is odd under reflection about its center. The marked transfer $M_i$ of width $2a$ is therefore skew adjoint. With $r_b$ the eigenvalues of $R$,
$$
 C(t)=\frac{e^{-G_s}}n\sum_{i,b,d}|(M_i)_{bd}|^2
                 r_b^{s-t-2a}r_d^{t-2a}.                          \tag{4}
$$
This is positive when a positive term survives and log convex by Hölder. In particular one may extrapolate a short signal on this very cube. No extrapolation of an error in the blocking law is required.

## 3. Bounding prediction without an absolute heat ceiling

Use [PN144 §§1–3](wp144a.md)'s issued history, locality of [RB143i §4](blocking143i.md), [GL143i §§1–5](gaussian143i.md) with the rectangular tiles of PN144 and [MS143i (1)–(2)](signal143i.md). These inputs are unverified. Fix the first-stage data. The large-bar estimates below are uniform for the indicated histories at $L\ge\lceil\log^5\bar\beta\rceil^2$, for each finite set of offsets. Take an integer $c_0>4(J_0+7)+4$. At all $n=L^3$ spatial grid centers take the conditional mean on the fine links of the level-zero spatial face reading
$X=\exp(-\bar\beta|\operatorname{Im}U_{12}|^2)$.
Subtract its Gaussian mean $\mu=(1+2u_0)^{-3/2}$ for the output symbol. Denote the result by $f_i$. It has modulus at most one, is time even and fits strictly inside the slab of radius $c_0m$. At fixed integral $l>2c_0$,
$$
 \frac1n\sum_i E_s f_i(0) f_i(lm)=b(l)+o_l(1),\qquad
 b(l)=\lambda_* l^{-8}+O(l^{-9}),\qquad
          \lambda_*=\frac6{\pi^4(1+2u_0)^5}\ge\lambda_{\min}>0.     \tag{5}
$$
Here $b(l)$ is the centered Gaussian product in MS143i, with the same symbol at all lags on this cube. The asymptotic constants are uniform for the fixed stage. Disjoint time neighborhoods give the product identity under blocking.

Choose a large fixed integer $R_0>c_0$, put $r=R_0m$, $a=r+c_0m$. Use sign means $\tau f_i(\pm r)$, $0<\tau<1$. Put $V=n^{-1}\sum_i E_s p_i^2$ for either list. With $U$ the uniform sign law and $W=(X_0,X_{s/2})$, the crucial estimate is
$$
 \begin{split}
 nV/2
 &\le E_s D(\mathcal L(S^+\mid X_0)\Vert U)
 \le E_s D(\mathcal L(S^+\mid W)\Vert U)\\
 &\le \log E_s\prod_i(1+\tau^2 f_i(r) f_i(-r))
 \le n[\tau^2 b(2R_0)+C_{R_0}\tau^4+o(1)] .                   \tag{6}
 \end{split}
$$
The first two inequalities are the chain rule with binary Pinsker and convexity. Given $W$, the two halves are iid in reflected order. For each conditional sign law $P$, use $D(P\Vert U)\le\log\sum_z 2^n P(z)^2$. Take Jensen over $W$, realize the square on the two halves of **one** ordinary cube, then sum sign by sign given the links. This proves the third inequality. The far pin is absent from the actual predictor and from (4). Conditioning on the center alone does not make the halves independent.

For the last inequality bound the product by the exponential with parameter $h=\tau^2$ on the sum of the products. Let $W_h$ be the self-adjoint transfer marked by that exponential on the whole slab of width $2a$. Put $p=2\lfloor s/(4a)\rfloor$, $g=s-2ap$. The one-slab log moment is at most $1/p$ times the log moment with $p$ consecutive translates and gap $g$ on the same cube. Indeed
$$
  \operatorname{Tr} W_h R^{s-2a}
   \le(\operatorname{Tr} W_h^p R^g)^{1/p}
            (\operatorname{Tr}R^s)^{1-1/p}
$$
by even-power Jensen on each diagonal in the transfer basis and Hölder, as in [AR146i (4)](arc146i.md). The repeated sum is the conditional expectation given all fine links of the corresponding sum of centered output products. Each **individual pair** uses disjoint blocking neighborhoods. Pairs may overlap one another. Apply conditional Jensen to the exponential. In GL143i use the deterministic mask of these $pn$ pairs. Omitted stencils cost $o(L^4)$ at fixed $R_0$. Bounded overlap gives a Lipschitz norm $O_{R_0}(q^2)$ per tile of sides $q,q+1$, and the absolute covariance error sum at offset $2R_0$ gives Gaussian mean $pn\,b(2R_0)+o(L^4)$. The same bad-tile and lower normalizer bounds apply as the inserted function has modulus at most one per center. Thus the repeated log moment is at most $hpn\,b(2R_0)+O_{R_0}(h^2 L^4)+o(L^4)$. Divide by $pn\asymp_{R_0}L^4$. This is the required control of the full central row in the role of [HD66 (5)](drop66.md).

## 4. Order of choices and propagation

Write $t_l=2r+lm$. Without the predicted terms the quantity in (3) is
$$
       \tau^2[b(l)-2b(l+2R_0)+b(l+4R_0)+o(1)] .
$$
The absolute cost of replacing the two odd marks by their residuals is at most $8\tau\sqrt V+4V$ by Cauchy. Indeed integrate the coins separately before multiplying, so the norm of the raw difference of the means is at most $2\tau$ and that of the averaged prediction difference at most $2\sqrt V$, in the mean square over sites and fields.

Choose an even $k>4c_0$ large enough that the errors $O(l^{-9})$ at $l=k/2,k$ are below one percent of the corresponding leading terms and $20\log 2/k\le\epsilon$. Then take $R_0$ sufficiently large that all shifted terms at these two lags are negligible and $b(2R_0)$ is arbitrarily small compared to $k^{-16}$. Only now choose $\tau$ small in (6), then request a sufficiently large fixed bar by PN144. For instance require the shifted and comparison errors inside the brackets together to be at most $.05\lambda_{\min}k^{-8}$, and $8\sqrt{V/\tau^2}+4V/\tau^2\le .05\lambda_{\min}k^{-8}$. This is possible in that order. Hence
$$
          C(t_k)\ge .8\tau^2\lambda_*k^{-8},
              \qquad C(t_{k/2})\le 300\tau^2\lambda_*k^{-8}.
$$
The ratio is at least $2^{-10}$. For every $t_k\le t\le s/2$, (4) gives
$$
 C(t)\ge .8\tau^2\lambda_{\min} k^{-8}
             \exp[-20(\log2)(t-t_k)/(km)] .                        \tag{7}
$$
Take $M=4(R_0+c_0)+2$ and $t=\max(t_k,2a+\lceil B/2\rceil)$. For sufficiently late periods this lies in the stated range and $0\le t-t_k\le B/2$. Use (3), (7) and monotonicity of $G$ to get (1). The neutral assertion follows by averaging the eight nonnegative twisted integrals at $B$ and restricting at $s$. This proves a lower on a difference of log traces and the intermediate conditional information for these same pairs. It leaves a run-dependent late upper and the interacting mass gap open.

[Finite controls](pin147i.py) test the sign collision, a pin that cannot be dropped, the information price, skew transfer and propagation.
