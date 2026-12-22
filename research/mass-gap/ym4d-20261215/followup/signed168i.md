# SV168i. Size of the signed difference and of a single tilted purity

22 December 2026 UTC. OpenAI Codex. Working argument on the Wilson transfers and period changes of [SD167i](difference167i.md). The weak-coupling calculation uses the prior [SQ160i (1)](pressure160i.md) asymptotic as an explicit input, **only on axial tori**. There is no expansion assumption on a tilted partition.

## 1. Statement

Use axes $A$ and tilted frame $D$ of [DC167i](corner167i.md), time and the first spatial axis active. Fix the two remaining lengths $l\le N$ with $B=lN$. Write $Z_h$ for the actual partition in frame $h$,
$$
 D_h(x;y)=2\log Z_h(x,y)-\log Z_h(2x,y),\qquad
 C_h(x)=B^{-1}\big[\log Z_h(x,x)-\tfrac14\log Z_h(2x,2x)\big].
$$
Thus $D_h$ is minus log purity at the indicated period and width. Put $d=2m$, $m\ge4$, $V_m=C_D(d)/4$. This is the **signed** quantity after removing both positive corner costs of SD. For every $0<\beta<\infty$ and all spectator lengths at least four,
$$
 \begin{aligned}
 0\le D_D(d;d)&\le D_A(d;2d),\\
 D_A(2d;2d)\le D_D(d;2d)&\le D_A(d;4d)+\tfrac12 D_A(2d;4d),\\
                 16 B V_m&=2 D_D(d;d)+D_D(d;2d).                    \tag{1}
 \end{aligned}
$$
In particular there is a lower test on **one** of the two purities. No pin estimate is used.

For fixed $\epsilon>0$, as $m\to\infty$, $\beta\ge m^{2+\epsilon}$ and **all** $N\ge l\ge m$, put $J=\log\beta$. On the stated SQ input,
$$
       \boxed{\quad V_m\asymp_\epsilon
          B^{-1}D_D(2m;4m)\asymp_\epsilon \frac{J}{B}+\frac1{m^2} .\quad}   \tag{2}
$$
The constants are positive and uniform, including across $B\sim m^2 J$. Sending the two spectator lengths to infinity first leaves order $m^{-2}$. A bound $o(m^{-2})$ throughout this weak window would fail on the actual signed difference with the indicated order of limits. The window changes $\beta$ with $m$. It does not test an arbitrarily late tail at a fixed coupling.

## 2. The two shifts

Use the period-basis calculations of SD (4), **without dividing by area**. A translation on the closing row is unitary. The trace with the insertion is a positive integral and is at most the ordinary positive trace. Thus
$$
 Z_D(d,d)\le Z_A(d,2d),\qquad
 Z_A(2d,2d)\le Z_D(d,2d)\le Z_A(d,4d).
$$
For the last inequality replace $(-2d,2d)$ by $(0,4d)$ using twice $(d,d)$ and drop the shift by $d$. Also
$$
 Z_A(4d,4d)^{1/2}\le Z_D(2d,4d)^{1/2}\le Z_D(2d,2d)\le Z_A(2d,4d)
$$
by the same shifts and positive transfer. Inserting the bounds gives (1), using exchange of axes in the last identity.

More precisely define
$$
 x_d=\log[Z_A(d,2d)/Z_D(d,d)],\qquad
 y_d=\log[Z_D(d,2d)/Z_A(2d,2d)].
$$
Both are nonnegative and
$$
 \begin{aligned}
 D_D(d;d)&=D_A(d;2d)-2x_d-y_d,\\
 D_D(d;2d)&=D_A(2d;2d)+2y_d+x_{2d}.                                 \tag{3}
 \end{aligned}
$$
In $16BV_m$ the two occurrences of $y_d$ cancel. Each $x_d,y_d$ is $-\log(1-2p_-)$ where $p_-$ is the Gibbs weight of the odd subspace under the translation by half the circle on the corresponding unshifted transfer. This follows by resolving the unitary involution into its two eigenprojections. The translations in the last upper of the first display of this section have order four instead.

## 3. Axial purities including the crossover coefficient

For fixed positive integers $i,j$, set $r=l/m$, $S=\tfrac32 J+\log J$, and define
$$
 F_{ij}(r)=\frac3{\pi^2}
   \sum_{\substack{u,v,k\in\mathbb Z\\ (u,v)\ne(0,0)}}
            \frac1{[(iu)^2+(jv)^2+(rk)^2]^2} .
$$
Use $k=0$ alone at $r=\infty$. In the regime of (2),
$$
 D_A(im;jm)
 =S+2ij\frac{B}{m^2}\big[F_{ij}(r)-F_{2i,j}(r)\big]
      +o_\epsilon(J+B/m^2).                                         \tag{4}
$$
The error is uniform for any fixed finite list of $i,j$. The difference is bounded above by the absolutely convergent sum at $r=1$ and bounded below just by $u=1,v=k=0$. Thus (1) proves (2). For example the axial signed pressure at equal sides satisfies, after sending both spectators to infinity first,
$$
 m^2 C_A(m)\longrightarrow
          \frac{45}{16\pi^2}\sum_{(u,v)\ne(0,0)}(u^2+v^2)^{-2}.        \tag{5}
$$
Here the joint weak limit is taken after the spectator limit. The factor $15/16$ relative to $F_{11}(\infty)$ comes from doubling both lengths. There is no claim of this coefficient for the tilted square.

## 4. Determinant estimate

Write $w(q)=4\sum_{a=1}^4\sin^2(q_a/2)$ and $b_0=\int\log w(q)\,dq/(2\pi)^4$ on the Brillouin cube. On the integer frequency lattice, for $x\ne0$,
$$
       -\widehat{\log w}(x)=\frac1{\pi^2|x|^4}+O(|x|^{-6}).            \tag{6}
$$
To check the coefficient, subtract
$-\int_1^\infty e^{-t|q|^2}dt/t$ near zero with a smooth cutoff equal to one there and supported inside the cube. Removing the cutoff from this model on $\mathbb R^4$ changes its transform by a rapidly decreasing term. Its negative transform is
$$
 (4\pi)^{-2}\int_1^\infty t^{-3}e^{-|x|^2/(4t)}dt
      =(\pi^2|x|^4)^{-1}\int_0^{|x|^2/4} u e^{-u}du .
$$
The remainder near zero is smooth plus $\log(w(q)/|q|^2)$, whose derivatives of order $a$ are $O_a(|q|^{2-a})$ by Taylor expansion on scaled annuli. Smooth dyadic pieces at radius $s\le1$ have coefficient at most $Cs^6(1+s|x|)^{-8}$ by integration by parts. Summing gives (6).

Suppose first $m\le l\le N\le 2M$, $M=\lceil m J^4\rceil$. Set $V=ijm^2lN$. The scalar primed log determinant obeys
$$
 \log\det{}'\Delta=
 V\left[b_0+\sum_{(u,v,k)\ne0}
        \widehat{\log w}(imu,jmv,lk,0)\right]+2\log N+O_{ij}(1).       \tag{7}
$$
Here $imu$ denotes the integer product $i\,m\,u$. To prove it, average a twist $\theta\in[-\pi,\pi]$ in direction four. The average replaces that momentum sum by its integral times $N$. The resulting function of the first three momenta is continuous, including at zero by integrability of the one-dimensional logarithm. Its Fourier coefficients are absolutely summable by (6), so the rectangular average selects precisely the displayed multiples. For any nonzero triple of transverse frequencies $q'$ put $\omega=2\operatorname{arsinh}(\sqrt{\sum_{a\le3}\sin^2(q_a/2)})$. The product in direction four is $2(\cosh(N\omega)-\cos\theta)$ by factoring into roots of unity. Its log differs from the ordinary one by at most $2/(\cosh(N\omega)-1)$. Since $N\omega$ bounds a constant times the norm of the least integer triple from below, the sum is bounded. At the zero triple the untwisted primed product is $N^2$ and the average of $\log(2-2\cos\theta)$ is zero. This proves (7).

Substitute in SQ (1) with a smaller fixed power margin, possible since $N\le 2M$ and $J^4$ is subpolynomial in $\beta$. The explicit non-volume terms are
$$
 S+\tfrac32\log V-6\log N+O(1)=S+O_{ij}(1+\log(N/m)).
$$
In the volume terms keep the pure spectator frequencies $(u,v)=(0,0)$ exact. With a common $b_{\beta,l}$ independent of $i,j,N$, (6)–(7) give
$$
 \log Z_A(im,jm)=
 V[b_{\beta,l}+m^{-4} F_{ij}(l/m)+O_{ij}(m^{-6})]
            +S+O_{ij}(1+\log(N/m)).                                  \tag{8}
$$
Here $b_{\beta,l}=3\log c_\beta+\kappa/\beta-3b_0-3\sum_{k\ne0}\widehat{\log w}(0,0,lk,0)$, with $c_\beta,\kappa$ from SQ. The error in (6) sums absolutely and uniformly since $l\ge m$. Taking the indicated differences removes $b_{\beta,l}$. This proves (4) in this range because $\log(N/m)=O(\log J)=o(J)$.

## 5. Unbounded spectators

For $l\le M$ and $N\ge M$ use (8) for $N=M,2M$. Per site the term $S$ and the non-volume errors cost $O(J/(m^2 l M))=o(m^{-4})$. The two pressures at fixed $i,j,l$ therefore agree with the same expression through $o(m^{-4})$. Positivity in the last axis extends this error to every $N\ge M$ by [AX158i (4)](extend158i.md). In this range $S=o(B/m^2)$.

For $l,N\ge M$ use the four choices $M,2M$ for these two lengths. The pure spectator sum in $b_{\beta,l}$ is $O(M^{-4})$ by (6). The terms with $k\ne0$ in $F_{ij}(l/m)$ tend uniformly to zero by domination at $r=1$. Thus both spectator lengths can be extended to infinity by the same positive-transfer comparison twice, with $F_{ij}(\infty)$ in place of $F_{ij}(l/m)$ at error $o(m^{-4})$ per site. This proves (4) in all remaining cases, and subtracting the two pressures at $(m,m)$ and $(2m,2m)$ proves (5).

The signed comparison (1) is independent of the short-window hypothesis. The estimates (2),(4),(5) use that hypothesis and do not extrapolate it to logarithmic bare running. Check the half-period shifts, primed zero frequency and uniformity when one spectator alone diverges.
