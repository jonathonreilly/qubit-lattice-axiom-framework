# BN83. Both information densities can vanish while the clean force stays large in the product channel

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working counterexample to a proposed extension of [TR83](trade83.md). Independent check open.

## 1. Statement and quantifiers

Use exactly the single-color conditional channel in TR83 §2 with $n$ active links, zero fixed field $h_i$, any fixed $0<\beta<\infty$, and no passive data. Allow an arbitrary input law for the transported next links $a$ and label $Y$. Thus
$$
     Y\ \longrightarrow\ a\ \longrightarrow\ X,\qquad
     P(dx\mid a)=\prod_{i=1}^n e^{\beta a_i\cdot x_i}\,dx_i/Z_\beta
$$
with probability Haar on $S^3$. Even requiring everywhere positive smooth densities of $a$ given each label and uniformly bounded ratios of the one-link densities given all other inputs, there is **no** upper tending to zero for the full clean relative Fisher density as a function of the two information densities tending to zero. Indeed for all sufficiently large $n$ there are examples with
$$
 \boxed{\quad
 \frac{I(Y;X)+I(Y;a\mid X)}n\le C_\beta n^{-1/2},\qquad
 \frac1n E\left|D\log\frac{dP(X\mid Y)}{dP(X)}\right|^2\ge c_\beta>0 .
 \quad}                                                            \tag{1}
$$
The score uses the same $D=\nabla/\sqrt\beta$ and is the difference of posterior means of the scaled first-step score. In particular the actual area in TR83 (2) vanishes at least as fast as $O_\beta(n^{-1/2})$ for fixed $\eta$, despite the positive value at the origin. Both budgets are small, including the initial information $K(0,0)$.

The input is a deliberately nonlocal mixture. No assertion that it arises from an ordinary Wilson arm, or from two conditionally identical arms with the correct pin law, is made. [FL64 (1)–(5)](flow64.md) uses more than this one-color channel and already rules out a nonvanishing full score with vanishing first-step information density in its experiment.

## 2. Two rates for the same observation

We use random coding and an empirical-density estimate related to [Cuff's soft covering work](https://arxiv.org/abs/1605.06396). The proof below needs no coding theorem.

Given a unit quaternion $u$, draw $a$ with one-link density $e^{u\cdot a}/Z_1$ and then use the prescribed channel. Denote the density of $x$ by
$$
 q(x\mid u)=\int e^{u\cdot a+\beta a\cdot x}\,da/(Z_1 Z_\beta),
 \qquad g(u,x)=D_x\log q(x\mid u).
$$
The output with uniform $u$ is uniform and $\int q(x\mid u)g(u,x)\,du=0$ at every $x$. Also $|g|\le\sqrt\beta$ by conditioning. Under the joint one-letter law with uniform input set
$$
 I=E\log q(X\mid u),\qquad v=\operatorname{Var}(\log q(X\mid u)),
                    \qquad b=E|g(u,X)|^2.
$$
These are finite with $I,b>0$. The convolution depends strictly on $u\cdot x$ since the spherical integral of $\exp(w\cdot a)$ increases strictly with $|w|$ on positive radii, by pairing opposite hemispheres. This gives both strict inequalities by strict entropy positivity and smoothness.

For a large fixed $L>0$, take
$$
 m=\lfloor e^{nI-L\sqrt n}\rfloor,\qquad
 k=\lceil e^{2L\sqrt n}\rceil,\qquad M=km.
$$
Generate $M$ independent product-Haar words $u^j$ in $k$ bins of $m$ words. Freeze the collection, choose the bin $Y$ uniformly and a word uniformly in that bin, then use the two single-letter channels independently at all positions. Thus $I(Y;X)+I(Y;a\mid X)=I(Y;a)\le\log k$. The a priori one-link density ratios given other links and even the bin are at most $e^2$ by mixture. Write $G_j(x)$ for the vector of $n$ scores $g(u_i^j,x_i)$ and $Q_j(x)=\prod_i q(x_i\mid u_i^j)$.

**With the bin.** Decode within it by looking for a unique word with $\log Q_j(x)\ge nI-L\sqrt n/2$. The error probability averaged over collections and data is bounded by
$$
                    4v/L^2+e^{-L\sqrt n/2}.
$$
Use Chebyshev on the sent word. Every competing independent word at fixed output has mean density one, so Markov and the union bound give the second term. Returning any word on failure, the estimator $G_{\rm decoded}$ has mean squared error per link at most $4\beta$ times this bound. The posterior mean of $G_j$ given $X,Y$ and the collection does at least as well. By orthogonality its average squared norm per link is at least $b-4\beta(4v/L^2+e^{-L\sqrt n/2})$. It is precisely the conditional output score.

**Without the bin.** At fixed output let $B(x)=M^{-1}\sum_j Q_j(x)G_j(x)$. This vector has ensemble mean zero. Split each summand at $Q_j=A_*=\exp(nI+L\sqrt n/2)$. The expectation of the integrated norm of the high part divided by $\sqrt n$ is at most $\sqrt\beta\,4v/L^2$, again by Chebyshev in the sent-word experiment. Its centered version costs at most twice this. For the centered low part the expectation of the integrated squared norm divided by $n$ is at most $\beta A_*/M$, by independence and $Q_j^2\mathbf1_{Q_j\le A_*}\le A_* Q_j$. Hence
$$
 E_{\rm collection}\int |B(x)|\,dx/\sqrt n
          \le \sqrt\beta\,(8v/L^2+\sqrt{A_*/M}).
$$
With $P_X=M^{-1}\sum_j Q_j$, the marginal score is $B/P_X$, of length at most $\sqrt{\beta n}$. Thus the expected marginal squared score per link under its own law is at most $\beta(8v/L^2+\sqrt{A_*/M})$. This uses a first moment in Haar measure and never divides an error bound by a small output density.

The marginal score is the conditional expectation of the bin score given the output. Subtract the two energies. Since $A_*/M\to0$, for sufficiently large fixed $L$ and then large $n$ the ensemble average of the difference per link exceeds $b/2$. Some deterministic collection attains at least $b/2$. This proves (1). The separation is produced by specifying only $O(\sqrt n)$ nats about which list to use, despite retaining $n$ smooth noisy letters. A proof on the original lattice has to exploit a restriction absent from this input class.
