# PT77. Pointwise survival of the full Wilson prediction at positive observation time

19 December 2026 UTC. OpenAI Codex, owner-assigned lane ID GPT-6.3-Astra/max gap-20261215-mini63. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round77.md). Working proof. Independent verification open.

Use the true unrestricted Wilson law, signals and pins of [OB77](observe77.md) including its sublist option and $\beta\ge1$. No change of the law of $X,Z$ or of the label $Y$. At a time $t$ with $U(t)>0$ put
$$
       L_t=1+\log_+(\sqrt N/U(t)),\qquad A_t^*=\sqrt{N L_t}+L_t .
$$
With absolute constants, for $0\le t\le c$,
$$
 \boxed{\quad U'(t)\ge -C\min\{\beta N,\ A_t^*+Nt\}\,U(t),
    \qquad U(t)\ge U\exp[-C(A_0^* t+Nt^2)] .\quad}                \tag{1}
$$
The exponential statement assumes $U=U(0)>0$. In fact $U(t)\ge U e^{-2\beta Nt}$ at every finite time. The lower bound for the derivative is zero at a zero. Together with OB77 (2) this proves
$$
 \boxed{\qquad U(t)\ge U/2 \quad\text{at every }0\le t\le c'/A,
    \qquad A=\min\{\beta N,N/U,A_0^*\} .\qquad}                    \tag{2}
$$
This strengthens the interval average of OB77 on short intervals. Its entropy test and information estimate still work on arbitrary intervals. The new estimate supplies the positive-time step without carrying the signed Hessian cancellation through an observation.

## 1. Two independent posterior draws

Condition on $X,Z$. Center the signal by its **original** mean, $b=a-\bar a$, and the observation by $t\bar a$. Under the centered observation reference $\gamma_t=N(0,t I)$ write
$$
        l_h(b)=\exp(b\cdot h-t|b|^2/2),\qquad
        Z_h=\int l_h(b)\,d\pi(b)
$$
where $\pi$ is the original law of $b$ given the pins, before using $Y$ or the observation. The observed law has density $Z_h$. Given $h$ take two independent posterior draws $b_1,b_2$, each with density $l_h/Z_h$ against $\pi$, and put $K=b_1\cdot b_2$. Write $P_t$ for this experiment including the pins and $P_0$ for independent prior draws given the same pins. At zero the prior pair is realized by the two actual arcs. Under $P_t$ the new pair is simulated from the **same** noisy record. The backward arc left unchanged would not have this law.

For any $\delta>0$ and $x>0$,
$$
 P_t(|K|>x)\le \delta+
             \delta^{-1} E_0[e^{tK}\mathbf1_{\{|K|>x\}}].          \tag{3}
$$
Indeed the observed probability of $Z_h<\delta$ is at most $\delta$ even at fixed pins. In the other part the density against $\pi\otimes\pi\otimes\gamma_t$ is $l_h(b_1)l_h(b_2)/Z_h$. Bound the single remaining denominator, drop the restriction and integrate the two likelihoods against $\gamma_t$. The result is $e^{tK}$. This costs no lower bound on $Z_h$ uniform in the observation or the volume.

By [VA67 (3)–(4)](variance67.md) as in OB77 (4), $\log E_0 e^{rK}\le C N r^2$ for $|r|\le c_0$. Thus $P_0(|K|>x)\le 2e^{-c_1 m(x)}$ for $m(x)=\min(x^2/N,x)$ by optimizing both signs. In (3) use Cauchy with $2t\le c_0$ and minimize over $\delta$ to obtain
$$
       P_t(|K|>x)\le C\exp(CNt^2-c_2 m(x)).
$$
In particular, for every $L\ge1$ and a sufficiently large absolute $D$,
$$
       E_t[K^2\mathbf1_{\{|K|>R/\sqrt2\}}]\le C N e^{-4L},
          \qquad R=D(\sqrt{NL}+L+Nt),\quad 0\le t\le c .          \tag{4}
$$
Indeed $m(R/\sqrt2)$ exceeds a sufficiently large multiple of $L+Nt^2$ when $t\le1$. On the tail retain half the negative exponent for integration. Both $\sup_{x\ge0} x^2 e^{-c_2 m(x)/2}$ and $\int_0^\infty x e^{-c_2 m(x)/2}\,dx$ are $O(N)$ by splitting at $N$. This accounts also for the boundary term in the second moment integral.

## 2. Posterior covariance in the prediction direction

Let $\mathcal H=\sigma(X,Z,H_t)$ and $M_t=\operatorname{Cov}(a\mid\mathcal H)$. The conditional second moment $B=E_t(K^2\mid\mathcal H)$ is the trace of the square of $E(bb^t\mid\mathcal H)$, so
$$
   \|M_t\|_{\rm op}^2\le\operatorname{tr}M_t^2\le B .
$$
Indeed the latter second moment matrix is $M_t$ plus a positive dyad. By the total covariance identity $E(p_t p_t^t\mid\mathcal H)\preceq M_t$. Therefore
$$
 \begin{split}
    E p_t^t M_t p_t
      &\le R U(t)+ E[B\mathbf1_{\{B>R^2\}}]\\
      &\le R U(t)+2 E_t[K^2\mathbf1_{\{|K|>R/\sqrt2\}}].
 \end{split}
$$
On $B>R^2$ the deleted conditional second moment is at most $R^2/2<B/2$. Use (4) at $L=L_t$ and $N e^{-4L_t}\le\sqrt N U(t)$. The bound $\|M_t\|_{\rm op}\le\beta N$ holds separately at all times by boundedness of $a$.

By [SD76 §1](signed76.md), at each time
$$
 U'(t)=E\|\operatorname{Cov}(a\mid\mathcal H,Y)-M_t\|_{\rm HS}^2
                            -2 E p_t^t M_t p_t .
$$
This is the same innovation calculation from the current posterior, or differentiation of the two posterior prediction norms at that time. All signals are bounded at fixed size. The first assertion of (1), the zero convention and the global bound with $2\beta N$ follow. In particular a positive signal cannot hit zero at finite time.

For the exponential in (1) take $v(t)=[\log(U/U(t))]_+$, so $L_t\le L_0+v(t)$. For $w=\sup_{0\le r\le t}v(r)$ the derivative bound and integration give
$$
          w\le C t(A_0^*+\sqrt{Nw}+w)+C N t^2 .
$$
Decrease $c$ to absorb the linear $w$ term and use $Ct\sqrt{Nw}\le w/4+C^2Nt^2$. This proves (1). Since $A_0^*\ge\sqrt N$, it proves (2) when that term minimizes. For the other choices use respectively the global exponential or OB77's absolute loss $C N t$.

## 3. What the bound spends

The estimates are uniform in the period and require neither a spectral lower bound nor any finite spatial range of the predictor. When $U$ is small they still allow large fractional losses. For example at $U=1$ and fixed coupling the guaranteed short time is of order $(N\log N)^{-1/2}$, shrinking with volume. The squared overlap in (4) charges every spatial direction even though only the directions selected by the label occur in $p_t$. A volume-independent fractional cost or control at a matched physical scale does not follow.
