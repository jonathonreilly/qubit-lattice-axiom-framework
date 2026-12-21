# PW132i. A power bound at every Wilson coupling

21 December 2026 UTC. OpenAI Codex, working proof pending independent verification. Keep the pure isotropic four-dimensional SU(2) Wilson setting and notation of [CT132i §§1–2](corner132i.md), including its proof of the fourth norm. Replace **all** of its strip surgery and iteration downstream of (3). For an absolute $C$ and every finite $\beta>0$, integer $n\ge4$,
$$
              \boxed{\quad A(n)\le C\beta n^{-1/11},
                 \qquad a_\beta(n)\le C\beta n^{-1/11}.\quad}       \tag{1}
$$
The first bound is uniform in both spectator periods at least four. The second takes spatial volume first. This is an estimate on the actual normalized log trace per spatial site. It still permits a massless $n^{-3}$ law.

## 1. Two copies with the boundary identified

Let $K_{x,y}$ be the integral on an open rectangle of lengths $x,y\ge4$ times the two periodic spectators. Use the four side lists, half weights and corner omissions of CT132i §2, with $x$ along $u$, $y$ along $t$. Define
$$
 P(x,y)= B^{-1}\log\|K_{x,y}\|_{L^2(\text{all four sides})}^2-2xy f .
$$
This scalar is symmetric in $x,y$. For integers $x\ge z\ge4$,
$$
              P(x,y)\le P(z,y)+(x-z)A(2y).                         \tag{2}
$$

Indeed in the squared integral identify all four side arguments of two rectangles and integrate once. Reflect the second rectangle in the $t$ coordinate. At any interior $u$ the two $t$ intervals now make an ordinary circle of length $2y$. At the two joining lines the links in the $u$ and spectator directions are identified, and the half weights on retained plaquettes in the lines add to one. Away from the two ends this is exactly the unnormalized Wilson cylinder. At each end the two copies share the same original $t$ links, with the reflected orientation on the second arc, and the corresponding interior spectator links. Corner omissions affect only this end and the first step next to it. Integrate that end and the step, leaving a function $b_y$ of the full $2y$ row one unit inside. This includes half the tangential weights of the new row. It is bounded at fixed sizes, since the end lists are integrated only once, with probability Haar, and the integrand is bounded. Both ends give the same function by $u$ reflection. In particular the possibly singular identification of the outer data is made **before** treating an end as an $L^2$ vector. We have exactly
$$
                \|K_{x,y}\|_2^2=\langle b_y,T_{2y}^{x-2}b_y\rangle .
$$
Normalized powers decrease as quadratic forms. Subtracting the bulk gives (2), with no cost at either moving end.

Use (2) once in each direction to shrink a square by one. Since $P(4,4)\le C\beta$ by bounded incidence and the bound on $|f|$, this yields
$$
 \begin{aligned}
 P(y,y)&\le C\beta+\sum_{j=5}^y[A(2j)+A(2j-2)]
             \le C\beta+2\sum_{j=4}^y A(2j),\\
 P(x,y)&\le (x-y) A(2y)+C\beta+2\sum_{j=4}^y A(2j)\qquad(x\ge y).
 \end{aligned}                                                       \tag{3}
$$

## 2. A closing strip with its sides kept

Write $n=L+r$, $L\ge r\ge8$, $r$ even. In the $u$ cylinder for $e^{LF_n}$ with its two unit top vectors, split at $t=0,L,L+r/2$ into an $L$ square and two rectangles of height $r/2$. Omit the spectator links at the ends of each cut and all their incident plaquettes, integrating those links out of the top vectors. This costs at most $C\beta B$ in log and decreases the vector norms by conditional Cauchy. The cylinder integral now contracts the three indicated kernels, with ordinary tangential links shared at each cut. No other link is duplicated. Denote the square lists by $a,b,c,d$ as in CT132i. At the right and left ends of the strip the **remaining** short side lists are $i=(i_1,i_2)$ and $j=(j_1,j_2)$ respectively, with product Haar. The two vectors become $v_i(b)$ and $v_j(d)$ with $\int\|v_i\|_2^2\,di\le1$. No independence between a long and short list in a vector is required.

For fixed $i,j$ write $H_{ij}(a,c)$ for the strip kernel, joining the two rectangles at the middle list. It maps row space to row space. Put
$$
                  D_{ij}(a,c)=\int K_{L,L}(a,b,c,d)v_i(b)v_j(d)\,db\,dd.
$$
Then
$$
            \|D_{ij}\|_4\le e^{B f L^2+C\beta B}\|v_i\|_2\|v_j\|_2.  \tag{4}
$$
To see this, use singular vectors $p_k,q_k$ of the real Hilbert–Schmidt kernel $D_{ij}$. For singular value $s_k$,
$$
 s_k=Q(p_k\otimes v_i,v_j\otimes q_k),\qquad
 s_k^2\le \langle p_k,M_{v_i}p_k\rangle
              \langle Jq_k,M_{Jv_j}Jq_k\rangle,
$$
where $J$ reverses the side with inversion and the second form comes from the half-turn. The adjacent kernels are positive by $Q$. Each orthonormal list of diagonal entries has fourth sum at most the fourth power of the Schatten four-norm, by scalar Jensen in each vector's spectral measure and summation. Square the last inequality, sum and use Cauchy and CT132i (3), with its quadratic scaling in the vector. This proves (4), without any positivity of the opposite-side operator.

Apply Schatten Hölder at fixed $i,j$ to the contraction against $H_{ij}$, then ordinary Cauchy over both side lists. Thus
$$
 e^{LF_n}\le e^{B f L^2+C\beta B}
                   \left(\int\|H_{ij}\|_{4/3}^2\,di\,dj\right)^{1/2}.
$$
The norm inside is a Schatten norm. Its squared mean obeys two different estimates at the adjacent exponents.
$$
 \begin{aligned}
 \int\|H_{ij}\|_2^2\,di\,dj
      &\le e^{C\beta B}\|K_{L,r}\|_2^2,\\
 \int\|H_{ij}\|_1^2\,di\,dj
      &\le \|K_{L,r/2}\|_2^4 .
 \end{aligned}                                                       \tag{5}
$$
On the right all norms are ordinary $L^2$ over the four sides. In the first line restore the two missing midpoint spectator lists and their adjacent weights in the two copies. The missing lists at the outer side midpoints are shared by the two copies, hence inserted only once. All remaining incidences agree, including the shared half weights at the cut inside each copy. Bounded cost over these two vertices gives the comparison. In the second line factor $H_{ij}$ through the middle into the two Hilbert–Schmidt rectangles with fixed short sides. Bound its trace norm by the product of their Hilbert–Schmidt norms. Their squared integrals factor **exactly** because the lists $(i_1,j_1)$ and $(i_2,j_2)$ are disjoint. Removing the midpoint variables in the original positive integral, before the norm estimates, was important here.

Use $\|H\|_{4/3}^2\le\|H\|_1\|H\|_2$ by scalar Hölder on singular values, then Cauchy in (5). Taking logs, the bulk terms cancel. We obtain
$$
            L A(n)\le\tfrac14 P(L,r)+\tfrac12 P(L,r/2)+ C\beta.     \tag{6}
$$
This replaces the $C\beta r$ error in CT132i after multiplication by $L$. The two-copy estimate retains a cost from all shorter scales, including the corners.

## 3. Iteration and its limit

Choose $r$ the largest even integer at most $n/9$. Take $s=1/11$. Assume inductively $A(k)\le D\beta k^{-s}$ for all $4\le k<n$. Since $2r<n$, applying (3) at $y=r,r/2$ gives
$$
 P(L,y)\le C\beta+D\beta(2y)^{-s}
                  \left(L+y\frac{1+s}{1-s}\right).
$$
Here $\sum_{j=4}^y j^{-s}\le y^{1-s}/(1-s)$ by integration. After division by $L$, the coefficient of $D\beta n^{-s}$ on the right of (6) tends to
$$
 \frac{9^s}{4}\left[2+2^{-s}
               +\frac{1+s}{8(1-s)}(1+2^{-s})\right]<1 .
$$
For instance $9^{1/11}<1.222$ and $2^{-1/11}<0.94$ by integer powers. The remaining $C\beta/L$ fits the fixed slack for all sufficiently large $n$ and $D\ge1$ after enlarging the threshold. CT132i (2) covers the finite initial interval by increasing $D$. This proves (1).

For the counting entropy of [DB130 §1](doubling130.md), testing the trace at an even power of order $(\beta/x)^{11/12}$ gives $s_+(x)\le C\beta^{11/12}x^{1/12}$ for $0<x\le\beta$. For the noise interval of [FR62 (1),(7)](force62.md), $\limsup_N J_{N,n}\le C\beta n^{-12/11}/a_0$ at slope $a_0>0$, by $3a_0 n\limsup_N J_{N,n}\le2a_\beta(n)$. Neither reaches the required rate.

In particular (3) and (6) alone allow $A(j)=j^{-3}$ at unit coupling. Take $P(x,y)=0$ as scalar data and a fixed large enough constant in (6). These data even satisfy the one-sided increment inequality (2). They do not describe the Wilson kernels. The short-scale contribution in (3) can survive as a constant at large sizes. For a faster conclusion test whether it cancels against the unused slack in the **same** four-corner contraction, before bounding either one separately.
