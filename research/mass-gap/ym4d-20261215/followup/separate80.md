# SE80. Which information survives fixing the starting exterior?

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof using [UP80 (2)](posterior80.md), [BE80 (6)](boundary80.md) and [two-slab][two] (708), (710), (721)–(724), (737). For the order-two statement use BE80 (1)–(2) as well. No independent check yet.

## 1. The split

Use BE80 at any fixed finite positive coupling in any translation-invariant Wilson state. Write $x=X_{0,D}$, $b=X_{0,D^c}$, $Y=X_{j,\mathrm{all}}$ and $y=X_{j,D}$. Entropies of finite link lists are relative to probability Haar. Write
$$
 h=\lim_L H(x)/V,\quad c_L=H(x\mid b)/V,\quad
 s=\lim_j J_\eta(j),\quad h_{\rm e}=h-s=\sup_L c_L=\lim_L c_L
$$
by (737). For every $L\ge4$ and integer $j\ge1$ we have the surface estimates
$$
 \boxed{\begin{split}
  I(b;y\mid x)+I(b;x\mid y)+I(x;Y\mid b,y)&\le C\beta j L^2,\\
  \left|V^{-1} I(x;Y\mid b)-
             [J_\eta(j)-s-(h_{\rm e}-c_L)]\right|&\le C\beta j/L .
 \end{split}}                                                     \tag{1}
$$
The second line holds also with $y$ in place of $Y$. Consequences include
$$
 \begin{split}
   0\le h_{\rm e}-c_L&\le\inf_{j\ge1}\{J_\eta(j)-s+C\beta j/L\},\\
   \lim_L V^{-1}I(x;Y\mid b)&=J_\eta(j)-s\qquad(j\text{ fixed}).
 \end{split}                                                       \tag{2}
$$
The same conclusions hold for the finite remote reading. Thus for the **same** conditional two-cube experiment, the limiting mean Shannon rate and mean order-two rate are respectively
$$
                         J_\eta(j)-s,\qquad a(2j).
$$
The second uses BE80 and averages the divergence after conditioning. Along any $j\to\infty$, $j=o(L)$ these two limits become $0$ and $s_*=\max_\eta s$ by (1), BE80 and the pressure cut estimate. This remains true if the state is not maximizing. It has a different meaning from the vanishing difference in the unconditioned full-plane experiment of RI79 in a maximizing state.

## 2. Forward and reverse costs at a finite cut

Let $p(dx,dy,db)=q_{j,b}(x,y)dx\,dy\,\mu(db)$ and let $q$ be the $(x,y)$ marginal density. Introduce the subprobability
$$
        Q(dx,dy,db)=f_b(x)P^j(x,y)r_b(y)\,dx\,dy\,\mu(db),
            \qquad r_b(y)=(M^j f_y)(b).
$$
Its mass is at most one by contraction of $P^j,M^j$ on the respective factors and $\|f\|_2=1$. By BE80 (6) we have $D(p\Vert Q)\le jB$ with $B=C\beta L^2$. This step requires only the elementary iterated cut comparison. Put $q^*(x,y)=\sqrt{\pi(x)\pi(y)}P^j(x,y)$, also a subprobability. Direct expansion gives
$$
 \begin{split}
 D(p\Vert Q)=D(q\Vert q^*)+
      \tfrac12\{ I(b;y\mid x)+I(b;x\mid y)\}
          +\tfrac12 D(p_{b,y}\Vert r_b(y)^2\,d\mu\,dy).             \tag{3}
 \end{split}
$$
Indeed adding $b$ in the numerator with reference $\mu$ contributes $I(b;x,y)$. The first amplitude relative to $\sqrt{\pi(x)}$ subtracts half of $I(b;x)$, and the second subtracts half of $I(b;y)$ less half the displayed divergence. The last reference has mass at most one by the exterior contraction. This proves the two bounds involving $b$ directly. The two conditional informations enter with the **same sign**.

To include all of $Y$, write $c$ for its exterior. In the unprojected comparison the reference on $(x,b,y,c)$ is
$$
        f_b(x)P^j(x,y)f_c(y)\,dx\,dy\,\mu(db)M^j(b,dc).
$$
This uses the positive kernel inherited by compression of $T$, with no density requirement on the two exteriors. Its mass is at most one. The true law is between $e^{\pm jB}$ times this reference by (2) of UP80. Given $(b,y)$ the reference factors between $x$ and $c$. Conditional divergence therefore bounds $I(x;c\mid b,y)$ by $jB$, by first disintegrating over $(b,y)$ and using nonnegativity of the marginal cost. This proves the first line of (1).

## 3. A tiling argument without an entropy convergence speed

Put $e_L(j)=V^{-1}E\log P^j(x,y)$. The identity
$$
            I(x;y)=V e_L(j)+H(x)+D(q\Vert q^*)
$$
uses stationarity. The $D$ term is between zero and $jB$ by (3). Hence $e_L(j)\to J_\eta(j)-h$ for fixed $j$.

In fact $|e_L(j)-(J_\eta(j)-h)|\le C\beta j/L$. Tile a torus of side $kL$ with $k^3$ cubes. In its single-step kernel replace exactly the wrap plaquettes needed for separate periodic transfers on the tiles. This changes the log integrand by at most $C\beta k^3L^2$ uniformly in the links including both endpoints. Integration preserves the ratios. The norm has the same log comparison by testing on nonnegative functions and using the tensor product norm. Normalize and iterate for $j$ steps, then take the log and the expectation on the actual large cube pair. By stationarity every small pair has the law used in $e_L(j)$. Thus $|e_{kL}(j)-e_L(j)|\le C\beta j/L$ and one can send $k$ to infinity with $j,L$ held fixed.

Finally
$$
    I(x;y\mid b)=I(x;y)-I(x;b)+I(x;b\mid y)
          =V(e_L(j)+c_L)+D(q\Vert q^*)+I(x;b\mid y).
$$
Use the bounds just proved and then add the remote exterior cost. This proves (1). The sign of $h_{\rm e}-c_L$ gives (2) and the finite upper $I(x;Y\mid b)/V\le J_\eta(j)-s+C\beta j/L$ without knowing the speed of approach to the erasure entropy. No exchange of a decreasing intersection with an infinite conditioning list is needed.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
