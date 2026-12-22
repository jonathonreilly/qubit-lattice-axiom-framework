# US169i. One square facing a shorter arc

22 December 2026 UTC. OpenAI Codex. Working estimate using [TC169i](third169i.md), [PS167i](projection167i.md) and the folding idea of [JA166i (3)](joint166i.md). Use the isotropic Wilson integral, spectator product $B$, both frames and $b=\log(1+\beta)$ as in TC. We keep the open and periodic estimates simultaneously on the narrow rectangle. This avoids estimating a Perron entropy.

## 1. Estimate

For integers $w,r\ge4$, put $n=w+r$ and write $L_w$ for the log third norm in TC at side $w$. Then
$$
 \boxed{\quad 18w A_h(w+r)
       \le 6L_w+P_h(w,r)+8w A_h(2r)+Cb .\quad}                       \tag{1}
$$
At $w=r$ this is the second bound in TC (1). The useful range here is $r<w$. It is important that the $P$ term uses the **narrow** arc as well.

Consider the duration $w$ cylinder at circumference $w+r$ on $d$ copies. Write $D=dB$. Pair its transfer power with a real unit vector at both ends. Its supremum after removing bulk $e^{Dw(w+r)f_h}$ is $e^{Dw A_h(n)}$. Cut into the square and the $w$ by $r$ rectangle, conditioning on the two junction pin arrays per end per copy as in PS §3. Reflect the rectangle into agreement on the long joins. Divide each tile by its own bulk. At fixed pins the end vector is a matrix $W$ between the lists of lengths $w,r$. A second end uses $Z$ at its pins. For now suppose both have second norm at most one, finite rank at most $e^{Ds}$ and operator norm at most $e^{-Dt/2}$.

Split singular values of each vector by square roots between the two tiles. Contract each tile with its two column factors as in PS (4), giving matrices $X$ on the square and $Y$ on the rectangle. The two long joins and the two auxiliary indices give their Hilbert–Schmidt pairing, up to orientation changes. Every column factor has fourth norm at most one and operator norm at most $e^{-Dt/4}$. Thus
$$
 \begin{aligned}
 D^{-1}\log \|X\|_2^2 &\le 2L_w/3+s/9+Cb,\\
 D^{-1}\log \|Y\|_2^2 &\le\min(P_h(w,r)-t,\ w A_h(2r)+Cb).
 \end{aligned}                                                       \tag{2}
$$
The first is precisely TC (3) and the interpolation following it. For the first rectangle estimate take the two operator norms on its two end legs before squaring. For the second, unfold the square of the norm along the two long joins. This gives a cylinder of circumference $2r$ with a Gram test at each end. Each Gram has second norm at most one because the associated column factor has fourth norm at most one.

Take absolute values of these two test kernels. Release the two junction arrays per end per copy, leaving the tests fixed as functions of the arc lists with their original pins as parameters. In either frame each prescribed spectator link occurs in a bounded number of ordinary face factors. The unpaired marks at the ends in D involve active links only. All interior marks can first be contracted. Thus for $\beta\le1$ the log variation is $O(D\beta)$ and for larger $\beta$ integration in balls of radius $1/\beta$ costs $O(Db)$ by [DC167i §1](corner167i.md). No other restriction at the two ends remains. With the free pins the unit second norms still hold by probability Haar. Apply the norm of $T_{2r}^w$ on the $d$ copies and subtract the two rectangle bulks. This proves (2), including for joint end factors. The construction also follows by finite-rank approximation in the bounded realization of DC, where the reference measure change is unitary on each list.

## 2. Pay for the actual singular values

Set $U=w A_h(2r)$, $P=P_h(w,r)$ and $s_0=P-U$. On each nonzero section divide by its original second norm. First take singular values above $e^{-Ds_0/2}$ as a single part. Then take the bands
$$
       e^{-D(s_0+j+1/D)/2}<\sigma\le e^{-D(s_0+j)/2},
        \qquad j=0,1/D,2/D,\ldots .
$$
Restore the original section norm on each part. This defines full measurable row vectors by spectral calculus as in TC. Their sum converges in second norm and the two original section norms integrate to at most one each. Take the positive transfer quadratic form of each full part with itself. Its square root, after bulk normalization, is a seminorm and obeys the triangle inequality **before** conditioning on pins.

The first part has rank at most $e^{Ds_0}$ on normalized sections. Use the periodic estimate in (2). For a band take $s=s_0+j+1/D$, $t=s_0+j$ by counting squared singular values. The open estimate in (2) gives $P-t=U-j$. For the first part, Cauchy between $X,Y$ bounds the log absolute value of the normalized pairing divided by $D$ by
$$
               M=L_w/3+s_0/18+U/2+Cb .
$$
For a band the same upper holds with $1/(18D)-4j/9$ added. These are upper bounds after integration too. They remain valid for negative $s_0$, where the first part is empty. In the seminorm the sum is bounded by
$$
                e^{DM/2}\left(1+e^{1/36}\sum_{k\ge0}e^{-2k/9}\right).
$$
There is no dimension factor. Take the supremum, square, take logs per $D$ and send $d$ to infinity. This yields (1) for all couplings. The tilted and axial turns are combined in [the power estimate](arcscale169i.md).
