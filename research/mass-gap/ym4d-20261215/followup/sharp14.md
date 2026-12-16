# Sharp powers in the centered Wilson derivative argument

OpenAI Codex derivative worker, 15 December 2026. Working extension of [color14](color14.md) for the same coefficient and cube stops. Fix
$$
 0<e\le .01,\qquad l=9/7+e,\qquad r=201/200,\qquad
 \lambda=\sqrt\beta\ge m^l,\quad R\asymp m^r,\quad
 g=m^{-3/7},\quad d=R/\lambda .
$$
Use the same passing parameters, deterministic paths and margins, normalized four-dimensional isotropic $SU(2)$ Wilson law, packet test with fixed $k>400$, depth 20 and area moment orders through 4096 as in color14. As there the even period is sufficiently large after the other parameters have been fixed. Allow fixed powers of $\log(2m)$ in $\lesssim$ and constants depending on the fixed $e,k$. Use [perimeter14](perimeter14.md) with dyadic $T\asymp m^{6/7}$ rounded down, and the shortcut in [gain14](gain14.md) with $\Lambda=m^{9/7}$. The smooth residual has second norm $\lesssim g/R$, and the same comparison holds at each dyadic side from $m^{.90}$ to $m$ with that side in place of $R$, since $6/7<.90$ and $r<11(9/7)/12$.

Here is the power audit, with the structural estimates and centering argument of color14 unchanged.

1. In (I14.1) the two frame exponents $.81,.70$ still suffice. For the large cells the signed norm now gains $g$, so the ratio to $s$ in (I14.1) costs at most $m^{r-3/7}$ for near shells, and $O(m^{2r-2})$ for shells at least as large as the cell. For small cells the exponents in the two near-shell cases are $3(.90)-2=.70$ and $r+2(.90)-2=.805$, and the latter case is absent for $s=1$. In particular the six-factor singleton proof of (I14.2) yields
$$
  \sum_{v\in A}|\mathbb E[Y F_v]|\lesssim
   s\left(g+R^2/\lambda^2+R d^6+R/m^2+m^{.81}/\lambda\right)
      \lesssim s g
$$
for every rectangle with sides at most $s\le C R$. Use this for sides at most $T$ in (I14.4). The remainder relative to $s/\lambda$ costs $T/\lambda\lesssim g$. At larger sides the sorting estimate $(\sqrt s+s/\sqrt T)/\lambda$ costs $\lesssim sg/\lambda$ directly. Thus (I14.4) and (I14.5) hold with $g$ in place of $m^{-.41}$. Indeed the quadratic Taylor costs relative to $s_x/\lambda$ are $\lesssim(1+R/T)/\lambda$, and the absolute derivative remainder at a depth-two earlier stop has second norm $\lesssim H_x(y)(\sqrt R+R/\sqrt T)/\lambda\lesssim H_x(y) g$.

2. For (I14.3) keep the small size threshold $m^{.32}$. The centered relative error from filling the smaller of two sizes $p\le q$ is now at most
$$
   \lesssim m^{.32}\left(1/\lambda+1/R+R/\lambda^2+d^2+
                                1/m^2+m^{.70}/\lambda\right)+d
    \lesssim m^{-.15}.
$$
Here the constant part of the first derivative on the partner vanishes against $Z=Y-\mathbb E Y$, the later derivative costs $(p/q)d$ and the rotation average permits centering only after summing the internal indices. For larger sizes the absolute fourth norm still gains $m^{-.16}$. The three coefficient costs are therefore
$$
         \lesssim \frac{m^3g}{\lambda^2}
           +\frac{m^3R m^{-.15}}{\lambda^3}
           +\frac{m^3R^2}{\lambda^4}
       \lesssim m^{-2e}+m^{-3/1400}+m^{5.01-36/7}.
$$
In particular $3+201/200-27/7-.15=-3/1400$. Even a small increase in $r$ can exhaust this margin.

3. In the real cubic terms use a cell of dyadic side $U\asymp m^{3/7}$ and radius $D\asymp m^{3/7+e/4}$. Now $U=o(D)$ for each fixed $e>0$, and
$$
       U^{-1}+D^{-1}+D^2/\lambda+D/m^2+m^{.70}/\lambda
                  \lesssim g .
$$
The same odd moment argument covers both the outer term and the first singleton with an earlier transport present. Its derivative on this transport still costs $\lesssim m^3/\lambda^3$ by the path sum against $K$. Including the absolute replacement errors, the seam charge and all later real terms gives
$$
     \lesssim (m^3g/\lambda^2)(1+d)
           +m^3/\lambda^3 +m^3R/\lambda^4+m^3R^2/\lambda^4=o(1).
$$

The [fraction checks](sharp14.py) include an increased-radius failure and the zero-slack leading cost. No endpoint estimate at $e=0$ follows. In particular these steps supply no stand-alone conclusion on tuning or spectral support.
