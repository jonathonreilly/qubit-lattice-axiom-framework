# JO96. A volume lower bound against arbitrary joint processing on the true Wilson circle

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument, independent verification open.

Use the ordinary $L=4d$ torus, $s\ge8$ even and $d\ge4$ of [IC94](incident94.md), with $V=s^3$, $X=X_0$, $A=(X_1,v)$ and transported row $Y$. On **every** link give the input experiment $O_e$ of [IV96](inverse96.md), independently given $X,A$. Let $Z$ be any randomized standard Borel output from the whole collection. Denote the one-link reference law by $P_0=K\,d\sigma\,d\sigma/m(\beta)$ and set
$$
    c(O)=\inf_{(x,y)\to O\to W} I_0(x;y\mid W).
$$
For the Gaussian or heat input, even at finite volume,
$$
 \boxed{\quad I(X;A\mid Z)\ \ge\
          \tfrac12 V e^{-20\beta} c(O)-q_{L-1}-q_{L-2} .\quad}     \tag{1}
$$
Here $q_j=I(X_1;X_j\mid X)$ as in IC94, unrelated to reveal probabilities. Each subtracted term is at most $(G_m-G_L)/(d-m)$ at $m=\lfloor d/2\rfloor$. The same left side equals $I(X;Y\mid Z)$, since a gauge change at time one fixing $Y,X$ makes $v$ product Haar independently of them, and $Z$ uses only $X,Y$.

The infimum vanishes **exactly** for the feasible omissions of IV96. In particular if $p>e^{-\beta^2/(2h)}$ for Gaussian precision $h$, or $p>0$ for positive-time heat, no joint processing can drive the left side per site to zero in the spatial-first, long-period limit. This covers volume-dependent channels. Conversely whenever $c(O)=0$, the product of single-link separators attains $I(X;A\mid Z)\le G_{L-1}-G_L$ by the SP95 return replacement. Indeed the replacement relative to the product reference with Haar $v$ has separate positive factors in $X$ and $(Y,v)$, so it preserves separation. This identifies the feasible set for vanishing density, without computing its exact endpoint at fixed $h$. We do **not** obtain a corresponding lower on $I(X,A;R\mid Z)$.

## 1. No loss from the unrestricted output alphabet

Let $T$ be the compact space of probability laws on $(S^3)^2$ with the weak topology. Write $S=P_0((x,y)\in\cdot\mid O)\in T$ for the posterior, and $D=P_0((x,y)\in\cdot\mid W)$. Their joint law has fixed first marginal and obeys $E(S\mid D)=D$ as measures. Conversely any such joint law is realizable by sampling $D$ given $S$ and taking $W=D$. Indeed the posterior given this output is then $D$ by conditioning. These joint laws form a compact set. The constraints integrate
$\phi(D)\int f\,d(S-D)$
to zero for all continuous $\phi,f$, hence are closed. The objective is the expectation of
$D_{\rm KL}(D\Vert D_x\otimes D_y)$,
lower semicontinuous by continuity of the marginal product and the supremum formula for relative entropy over continuous tests on a compact space. Thus a minimum is attained. Zero forces product posteriors almost surely. This also shows feasibility at a limiting omission by weak convergence of the input posterior laws, which are affine mixtures of the blank and reveal posterior laws. Smaller omissions can first be thinned.

An explicit partial lower is available for the Gaussian. With $J_\beta=I_0(x;y)=\beta m'(\beta)/m(\beta)-\log m(\beta)>0$,
$$
               c(O)\ \ge\ (pJ_\beta-h/2)_+ .                      \tag{2}
$$
Indeed $I_0(x;y\mid W)\ge J_\beta-I_0(x;O)$, and revealing first gives $(1-p)J_\beta$ with at most $h/2$ more by comparison to centered normal noise. Strict positivity of $J_\beta$ follows from the nonconstant density with Haar marginals.

Under a prior proportional to $a(x)b(y)P_0$ with the two max-to-min ratios each at most $e^{10\beta}$, every such output costs at least $e^{-20\beta}c(O)$. Thin $x,y$ independently with respective acceptance probabilities $\inf a/a(x)$ and $\inf b/b(y)$. Append the two local coins to their respective variables given $W$, which preserves the conditional information. Condition on both coins by the chain rule, dropping nonnegative terms. Joint acceptance has probability at least $e^{-20\beta}$, restores $P_0$ and keeps the same observation and output channels.

## 2. Recovering a product inside the interacting measure

Put $C=(X_{-1},v_{-1})$ and $D'=(X_2,v_1)$ with the temporal links of their steps to the central pair. First expand
$$
 I(X,C;A,D'\mid Z)=I(X;A\mid Z)
       + I(C;A\mid X,Z)+ I(X,C;D'\mid A,Z).
$$
The last two terms are at most their values without $Z$, since $Z$ is generated from $X,A$ alone. The first of these values is $q_{L-1}$. The second is bounded by
$$
 I(X,C,v;D'\mid X_1)
       = I(X,X_{-1};X_2\mid X_1)
       = I(X_{-1};X_2\mid X_1)=q_{L-2}.
$$
For the first equality integrate the temporal links conditionally on the spatial endpoints. For the next open at $X_1$, where $X_{-1}$ screens $X$ from $X_2$. Translation gives the index. This charges no information about the residual itself.

Now retain links in spatial direction one whose base has even sum of its other two spatial coordinates. There are $V/2$ in the set $S'$. No two retained spatial links occur in the same spatial plaquette in a row, including across a periodic seam. In the enlarged information discard all but
$$
              I(X_{S'};Y_{S'}\mid Z,F),
 \qquad F=(C,D',v,X_{(S')^c},Y_{(S')^c}).
$$
This lower bound is the chain rule with separately conditioned variables from each side. On the right side the change $(X_1,v)\leftrightarrow(Y,v)$ is bijective. Importantly, **before** adding $Z$, conditioning on $F$ gives independent pairs $(x_e,y_e)$, $e\in S'$. The fixed outer rows separate all the other times. The central temporal links are fixed. Of the six plaquettes containing each retained spatial link, one gives $K(x_e,y_e)$ and each of the other five uses that variable alone among retained variables. Their products give precisely the separate tilts of §1, with the stated ratios by the half-trace bounds.

At fixed $F$ order the retained pairs arbitrarily. The chain rule lower bounds the last display by
$$
             \sum_{i\in S'} I(x_i;y_i\mid F,Z,X_{<i},Y_{<i}) .
$$
For example first expand along $X$, then along $Y$, keeping each diagonal term. Under this fixed-$F$ product input, $(Z,X_{<i},Y_{<i})$ can be simulated from $O_i$ by generating all other pairs and readings independently and applying the joint channel. The terms therefore each cost at least $e^{-20\beta}c(O)$, even when the postprocessing uses all inputs together. This proves (1). No claim that the pairs are independent **after** a joint output was made.

## 3. Consequence for the proposed information test

For Gaussian observations, take $p=h/(h+2\beta^2 e^{12\beta})$. For sufficiently small fixed $h$ this is strictly greater than the upper in IV96 (1). Yet by SP95 §3, with $r=h/2$ and its (4) only on the forward list of precision $4\beta^2/h$, one has
$$
 I(X,A;R\mid (O_e)_e)\le B_{s,d}.
$$
Thus, on the same ordinary Wilson tori, the residual conditional information about $R$ in the full step per site goes to zero while the best achievable conditional information between the two sides per site stays strictly positive. This refutes replacing the former task by approximate separation as a necessary step, even at the level of volume orders. It leaves the information **in** the readings and the physical spectral question open.
