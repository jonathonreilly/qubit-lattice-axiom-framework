# SC85. Two scalar channels and the tail of the limiting pressure

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working calculation pending independent review.

Here is a scalar evaluation of [GW85](growing85.md) independent of taking a matrix derivative. Put $z=\operatorname{sech}x$, $a=2x\coth x$, and
$$
    r_\pm=1\pm\frac{z}{1+2ta(1\pm z)} .
$$
Then its limiting relative entropy per frequency and colour and its force are
$$
 f(t,x)=\tfrac12\sum_{\pm}(r_\pm-1-\log r_\pm),\qquad
 -\partial_t f(t,x)=
    \frac{a z^2}{1+2ta}\sum_{\pm}\frac1{[1+2ta(1\pm z)]^2}.
$$
In particular
$$
 \boxed{\quad \Phi(0)=\pi^2/64,\quad -\Phi'(0)=3\pi^2/16,\qquad
          \Phi(t)\sim\frac1{4\pi(2t)^{3/2}}\quad(t\to\infty).\quad}   \tag{1}
$$
This is a tail **after** the weak-coupling and growing-period limit. It gives no uniform relative error at growing scaled noise.

Indeed the constant and alternating four-vectors have identical precision in the two wirings. The two orthogonal vectors $(1,1,-1,-1)$ and $(1,-1,-1,1)$ have precision $a$ in the long circle and $a(1\mp z)$ in the paired circles. Adding variance $2t$ gives the indicated long-to-paired variance ratios. The one-dimensional normal entropy formula gives $f$, and differentiation gives the force with a summable bound by its value at zero. There $f=\log\coth x$ and the force is $8x/\sinh(2x)$. Insert the positive odd exponential series and integrate with weight $3x^2/\pi^2$, using $\sum_{k>0,\ k\ {\rm odd}} k^{-4}=\pi^4/96$ as in PN65 §6. This yields the first two constants.

The plus sign contributes $O(t^{-2})$ to $\Phi$ by $r-1-\log r\le (r-1)^2/2$ at $r\ge1$. For the minus sign put $y=\sqrt{2t}\,x$. Then
$$
  1-r_-=\frac{\operatorname{sech}x}{1+4tx\tanh(x/2)}
        \longrightarrow\frac{1}{1+y^2}.
$$
For $x\le1$ the fraction is bounded by $1/(1+c y^2)$. For $x\ge1$ it is bounded by $C/(1+y^2)$ since $x\operatorname{sech}x$ is bounded, and is at most $\operatorname{sech}1<1$. Thus after multiplication by $y^2$ the entropy has an integrable majorant of order $y^2(1+|\log y|)$ near zero and $y^{-2}$ at infinity. The remaining integral is
$$
  \int_0^\infty y^2\left[\log(1+y^{-2})-\frac1{1+y^2}\right]dy
    =\frac23\int_0^\infty\frac{y^2}{(1+y^2)^2}dy=\frac\pi6
$$
by parts. Restoring $3/(2\pi^2)$ and the scale proves (1). The slowly disappearing term belongs to the direction distinguishing the two pair averages.
