# CP85. An inverse-aspect bound on the residual profile

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. OpenAI same-family exploratory residual calculation. Working argument pending independent review.

Use exactly the fixed-coupling Wilson law, diagonal joining and finite cuts of [ZP72](profile72.md). In this note $s$ means its residual, not the spatial side of CT85. For any subsequential profile of mutual information per site between parallel records of width $w$ at separation $tw$, in the ZP72 proportions,
$$
           \boxed{\quad F(t)\le s\min(1,4096/t)\quad(t\ge1).\quad}   \tag{1}
$$
The power improves $\log_2(3/2)$ there. Constants are uniform in the two fixed positive spectator proportions. The convergence to the profile is still taken first.

## 1. A directed copy estimate

The method comes from [Matveev and Romashchenko](https://arxiv.org/abs/2512.02767) and [Csirmaz, Construction 1 and Theorem 8](https://arxiv.org/pdf/2607.16773#page=4) on stability of Ingleton inequalities. Here is the finite form used here. Given four finite variables $x,y,a,b$, put $M=I(x;y)$ and $E=I(a;x\mid y)+I(a;y\mid x)$. For every integer $k\ge1$,
$$
 I(x;a)\le I(x;a\mid y)+I(x;a\mid b)+I(y;b)
                      +M/k+(k-1)E/2.                              \tag{2}
$$
Let $z_i$ be a list of $i$ fresh draws from the conditional law of $a$ given $x,y$, independent of each other and of $a,b$ given that pair. Then
$$
 \begin{aligned}
 I(z_i;y\mid x)+I(z_i;x\mid y)&\le i E,\\
 I(z_i;a\mid b)&\le I(x;a\mid b)+I(z_i;y\mid x),\\
 I(z_i;a)-I(z_i;a\mid b)&\le I(z_i;b)\le I(y;b)+I(z_i;x\mid y),\\
 I(x;a\mid z_i)&\le I(x;a\mid y)+I(x;y\mid z_i)-I(x;y\mid z_{i+1}).
 \end{aligned}
$$
The first uses subadditivity of the copy entropies and conditional independence. In the second, add $x$ on the left and bound the remainder by $I(z_i;y,a,b\mid x)$. In the third add $y$ and then $x$ in the corresponding remainder. For the fourth, exchange $a$ with the next copy in the last term and use $I(x;a\mid y,z_i)\le I(x;a\mid y)$ by conditional independence. Add the bounds in $I(x;a)\le I(z_i;a)+I(x;a\mid z_i)$ and average over $0\le i<k$ to telescope. This proves (2). Use increasing generating finite partitions for the records below, exactly as in ZP72 §1. Only ordinary pair and triple informations enter (2).

## 2. Diagonal experiments

Take $u\ge4$, integer $m\le u/2$, $m\ge1$. For every $j=0,\ldots,m-1$ use ZP72 §2 with $A,B,C$ at times $0,b_0,2b_0$, $b_0=\lfloor uw\rfloor$, and $D$ at $b_0+(j+1)w$ in the third copy. Set $(x,y,a,b)=(B,D,A,C)$. After division by record volume, $I(x;a)$ tends to $F(u)$. By [MC71 (1)](cuts71.md) in the two ordinary triples, the first term on the right of (2) and $E$ both tend after normalization to $F(u)-F(u+j+1)$, the second term to $F(u)-F(2u)$, and $M$ has upper limit at most $s$. The remaining pair $D,C$ has the vertical and horizontal realization of ZP72. Its sum over the $m$ placements divided by volume has upper limit at most $F(u-m)$ by coplanarity and the finite cut there. Thus
$$
 F(2u)\le\frac{k+1}2[F(u)-F(u+m)]+F(u-m)/m+s/k .                  \tag{3}
$$
Both integers are fixed throughout each size limit.

Use $m=16,\ k=\lfloor u/256\rfloor$ for $u\ge256$. Convexity bounds the bracket by $2m F(u/2)/u$. Since $(k+1)m/u+1/m\le3/16$ and $1/k\le512/u$, this gives
$$
          F(2u)\le(3/16)F(u/2)+512s/u .
$$
For $tF(t)$ the factor-four recursion has multiplier $3/4$ and additive term $1024s$. Below $512$ use $F\le s$. This proves (1), including $s=0$.

For example [NP73 (6)](nested73.md) now costs at most $4096sT^2/l$ for an empty gap $l\ge T$. In [BP72 §3](bridge72.md) take $b=d/m$ and $v=d m^{-\theta}$ up to rounding. The two single-end bounds together give at most $16384s\,v^2/(bd)$ after normalizing by $bL^2$ in the size limit, hence disappearance for any $1/2<\theta<1$. This does not bound the corresponding conditional increment after revealing nearer strips. In particular the spatial-first large-time residual still uses the other end $t\downarrow0$ of the profile.
