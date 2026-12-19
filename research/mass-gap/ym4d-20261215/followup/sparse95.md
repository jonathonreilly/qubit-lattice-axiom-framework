# RP95. Sharper probe probabilities and no clean readings of the starting row

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent verification open.

Take the ordinary Wilson circle, $X,A,R,x_e,y_e,U$ and independent probes of [SP95](probes95.md). Write $B_{s,d}$ for the upper bound there with $m=\lfloor d/2\rfloor$. Two improvements follow, one retaining the same heat channel and one for independent ambient Gaussian observations.

1. For unit-sphere heat put $L_e=(1-e^{-4t_e})/2$. On any link with $36\beta^2 L_e\le1$ one may replace SP95 (1) by
$$
                \frac{p_e}{1-p_e}\log\frac{1}{1-q_e}
                                      \ \ge\ 56\beta^2 L_e .        \tag{1}
$$
Thus at short heat with $72\beta^2 t\le1$, one may take $p=q=\min(1,\sqrt{112}\,\beta\sqrt t)$, or $p=1/2$ and $q=1-e^{-112\beta^2 t}$. If the first choice reaches one use the second for a nontrivial prescription. For all heat times one may also take the product of the two **negative log omission probabilities** at least $4\beta^2$, interpreting this as $\log(1/(1-p_e))\log(1/(1-q_e))\ge4\beta^2$.
2. Observe $X$ solely by independent ambient readings $\sqrt{h_e} x_e+N_e$ with $h_e>0$, standard quaternion normals in four real coordinates. Give **no exact starting links**. Reveal each transported $y_e$ with independent probability
$$
                         q_e=1-\exp(-4\beta^2/h_e).                \tag{2}
$$
Then SP95 (2)–(3) hold for these data, calling the ambient readings $U$ and the independent transported reveals $M$. In particular on the actual torus, for any finite precisions, the information in that single extra list given the readings is within $B_{s,d}$ of all the hidden distant information $I(X;R\mid U)$. The constant in the probability rule does not deteriorate exponentially in $\beta$. This is a different measurement from round heat.

Both results apply link by link in a common experiment, including exact starting links with no probes. The bounds do not assert that the extra data have low information given the first observations.

## 1. Uniform local perturbation

The following argument keeps the log-Sobolev convention of SP95. Let $\mu$ have constant $L$ on the sphere, $d\nu=e^W d\mu$ normalized, $\|\nabla W\|_\infty\le b$ and $Lb^2\le1$. Then $\nu$ has constant at most $14 L$. We give details to track the coupling dependence.

By the base inequality applied to $\exp(rW/2)$,
$$
              \log E_\mu e^{r(W-E_\mu W)}\le L b^2 r^2/2 .
$$
Indeed integrate the derivative of $r^{-1}\log E e^{rW}$ from zero, or apply it to $-W$ for negative $r$. Hence $-E_\mu W\le Lb^2/2$ and $\log E_\nu e^{-2W}=\log E_\mu e^{-W}\le Lb^2$. Apply the base inequality to $f e^{W/2}$, using $|a+b'|^2\le2|a|^2+2|b'|^2$ in the gradient, and then use the entropy inequality for $-2W$ against the density proportional to $f^2$ under $\nu$. This gives
$$
 \begin{split}
 \operatorname{Ent}_\nu f^2
 &\le 4L E_\nu|\nabla f|^2+Lb^2 E_\nu f^2-E_\nu f^2W\\
 &\le 4L E_\nu|\nabla f|^2+\tfrac32 Lb^2 E_\nu f^2
                                  +\tfrac12\operatorname{Ent}_\nu f^2 .
 \end{split}
$$
For the variance choose $a$ making $(f-a)e^{W/2}$ centered under $\mu$. The base Poincaré inequality with constant $L$ follows by expansion at one. It gives
$$
          E_\nu(f-a)^2\le2L E_\nu|\nabla f|^2
                                  +(Lb^2/2)E_\nu(f-a)^2.
$$
Thus $\operatorname{Var}_\nu f\le4L E_\nu|\nabla f|^2$. Centering costs at most twice this variance in entropy. For a quick verification put $g=f-E_\nu f$, $c=E_\nu f$. For $p>2$ the function $\|c+s g\|_p^2$ has zero first derivative at zero and second derivative at most $2(p-1)\|g\|_p^2$, by differentiation, dropping a nonpositive term and applying Hölder. Handle $c=0$ directly. Hence $\|f\|_p^2\le c^2+(p-1)\|g\|_p^2$. At $p=2$ there is equality. Differentiating from the right gives $\operatorname{Ent}_\nu f^2\le\operatorname{Ent}_\nu g^2+2E_\nu g^2$. Apply the preceding entropy estimate to $g$ to get at most $(8+3\cdot4+2\cdot4)L E_\nu|\nabla f|^2$. This proves the claim.

For each $x_e$ in the replacement order of SP95 §3 the log tilt has gradient at most $6\beta$, since each of six conditional staples contributes at most $\beta$ and a mixture retains this gradient bound on the log by posterior averaging. Thus SP95 (4) applies with $14L_e$ whenever $36\beta^2L_e\le1$.

## 2. A second contraction valid for arbitrary priors

For a unit vector $D$, arbitrary side label $B$ and independent standard normal $N$, the observation $\sqrt h D+N$ satisfies
$$
            I(B;\sqrt h D+N)\le (1-e^{-h})I(B;D).                  \tag{3}
$$
Here is a proof with natural logs. Write $Z_h=hD+\sqrt h N$ and $F(h)=I(B;Z_h)$. For positive $h$ the density conditional on the label and the marginal density both solve the forward heat equation with diffusion coefficient $1/2$ and respective drift fields the conditional means $m_B(z)=E(D\mid B,Z_h=z),m(z)=E(D\mid Z_h=z)$. This follows by differentiating the Gaussian mixture. Their log density ratio has gradient $m_B-m$ by direct differentiation. Differentiate the divergence and integrate by parts. The diffusion contributes minus half the squared difference on average, and the two drifts contribute the full square. Bounded shifts and Gaussian tails justify the differentiation and integration on compact positive $h$ intervals. Therefore
$$
        F'(h)=\tfrac12 E|m_B-m|^2\le I(B;D\mid Z_h)=I(B;D)-F(h),
$$
by the bound twice total variation for the mean difference, then Pinsker. Since $F(h)\le I(D;Z_h)\le h/2$ by comparison with centered Gaussian noise, integrate from zero to prove (3).

Apply (3) to the transported observations of precision $2\beta^2/r_e$ in SP95 §3. For starting heat use the constant from §1 at precision $2r_e$. Feasibility of the two comparisons is exactly the sufficient condition (1). The displayed choices use $L_e\le2t_e$ and $-\log(1-q)\ge q$. Alternatively use (3) on both lists to get the all-time version. For ambient observations start directly with the two independent lists in SP95 §3, using $r_e=h_e/2$ and **no** earlier data on that link. Keep the first list unchanged. Their normalized sum supplies the separator and (3) on the second list gives (2).

## 3. A finite bound for incremental probes

Fix homogeneous ambient precision $h$ and a reveal interval $[q_0,q_1]$ with $q_0\ge 1-e^{-4\beta^2/h}$. Write $M_q^{(-e)}$ for the independent probes except at $e$. Differentiating the finite mask polynomial for $I(R;M_q\mid U)$ and applying (2) gives
$$
          \int_{q_0}^{q_1}\sum_e I(R;y_e\mid U,M_q^{(-e)})\,dq
                     \le B_{s,d}.                                 \tag{4}
$$
Indeed the derivative in one probability is exactly the change on forcing that reveal, and at the lower endpoint at most $B_{s,d}$ information remains available from the whole step. The same argument applies to either reveal list inside the sufficient region for heat, keeping the other list present. This is a weighted dyadically summable bound on increments **above** the stated threshold after dividing by volume, using SP95. The integral from zero up to the threshold is still uncontrolled at the required rate. Smallness of the threshold when $h$ grows does not settle that integral at fixed $h$.
