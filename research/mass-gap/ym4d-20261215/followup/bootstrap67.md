# BT67. Reach the length of the local spectral obstruction

19 December 2026 UTC. Input b1f5d8342. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent verification open.

Use the finite even Wilson tori of [FT67](finite67.md) and write
$$
       J=\log(2\beta),\qquad m_\beta=\beta^{1/6}J^{-1/3},
       \qquad r=\min(s,p,m_\beta),\qquad L_r=\log(2r).
$$
For large $\beta,p,s$, with $G_p$ the ordinary log heat,
$$
 \boxed{\displaystyle
 \frac{G_p+p(G_p-G_{p+2})}{s^3}
        \le C\left(\frac{L_r}{r^2}+\frac{J L_r^3}{r^3}\right).}       \tag{1}
$$
In the four-row problem use $p=2B=4d$ and [VA67](variance67.md)'s notation. Put $\delta=I(A;Y\mid X,Z)/N$. Then
$$
 \boxed{\displaystyle
 \frac{j(0)}{\beta}+\frac{E[p_{\rm pred}^t\Sigma p_{\rm pred}]}{\beta^2 N}
                       +\delta\le C r^{-4},\qquad
 \frac{j(0)}{\beta}\le C\{\delta^{7/10}+r^{-2}\sqrt\delta\}.}           \tag{2}
$$
Here $p_{\rm pred}$ is the vector called $p$ in VA67. The length $m_\beta$ is now comparable to the scale of the positive band in [LC66](local66.md). That band needs its own larger boxes. These estimates do not give a lower on the size of the lattice gap.

## 1. Use the weaker estimate first

Take a dyadic $R$ comparable up to a sufficiently small absolute factor to $r$, and $L=\log(2R)$. Thus all periods are at least $4096R$ and $\sqrt\beta\ge cR^3 L$. First use FT67 §1 **with its original estimates**, at a smaller dyadic radius $R_0$ comparable to $R/L$. In that argument the only size requirements on the auxiliary radius are room for the paths and $\sqrt\beta\ge c R_0^3\log^{3/2}(2R_0)$, used for the original KL67 prediction estimate. They hold here. In particular, we already have the fourth moment rectangle bound
$$
          \|1-U_{\rm rect}(a,b)\|_4\le C\sqrt{ab/\beta}
                       \quad (1\le a,b\le c_0 R/L^{3/2}).           \tag{3}
$$
No estimate with the improved exponent is used to get (3).

Revisit [WA67 (3)–(4)](ward67.md) on the larger patch of radius $R$. For a smallest common cell of side $a\le c_0 R/L^{3/2}$ one has **fourth** norm $C a/\sqrt\beta$ for $1-V_b$ by (3) and the same sorting of the segments. Keep separate segments until all exchanges are finished. Thus the value cost of a link defect times a scaled face is $C a/\sqrt\beta$ by Hölder. For larger $a$ retain $C a\sqrt L/\sqrt\beta+C R^{-12}$ by truncation. In the scaled starting derivative, the terms involving differentiation of the link have the additional cost $C\sqrt{a/\beta}$ and the product term of WA67 (3) with factor $C\sqrt{R/\beta}$. The direct derivative of a face costs only the second norm of the link defect. Each dyadic scale has probability at most $C/a$. There are $O(L)$ scales in total and only $O(1+\log L)$ large ones. Consequently the grid mean of the bracket in WA67 (4) is now at most
$$
       \frac{C}{\sqrt\beta}\{L+\sqrt L(1+\log L)\}+C R^{-12}
              \le C L/\sqrt\beta+C R^{-12}.                        \tag{4}
$$
The shell value path comparison has no extra sum over scales since the shell weights have bounded absolute sum. Its cost $C R\sqrt L/\sqrt\beta+C R^{-12}$ already suffices. Thus WA67 (2) holds with
$\rho=R^{-2}+R L/\sqrt\beta\le C R^{-2}$.
[LT67](long67.md)'s deterministic Jacobian estimate is unchanged. The same argument applies at every smaller sufficiently large dyadic radius, proving the two force bounds and weighted price in (2) by the optimization there.

## 2. Keep the displacement in the boundary calculation

A blanket path change at cost $C R\sqrt L/\sqrt\beta$ multiplied by the absolute boundary sum $O(L)$ would lose the gain. For the boundary term of [KL67 §1](kernel67.md), compare a grid path from the origin to a spatial site $x$ with the coordinate path to $x$. Write $b=1+|x|_\infty$. If the common cell has side $a$, sorting the paths gives second norm $C a/\sqrt\beta$ for their difference. Indeed the common prefix cancels and $b\le C a$. For each scale the probability is at most $C\min(1,b/a)$ by counting offsets with a separating seam. Also $a\ge b/2$ for distinct sites. Consequently the grid mean of this second norm is at most
$$
                    C b(1+\log_+(R/b))/\sqrt\beta .
$$
The paths agree at the origin. Multiply by a scaled face using the original $\sqrt L$ truncation. The boundary coefficients are bounded by $C b^{-3}$. On each dyadic shell of radius $b$ their sum is bounded by a constant, and the sum of $b(1+\log_+(R/b))$ over the shells is $O(R)$. Thus the error in changing all boundary paths is at most $C R\sqrt L/\sqrt\beta+C L R^{-12}$. Together with (4) this proves the forward half-space calculation to precision $C R^{-2}$ in second norm.

In KL67 §2 the cost $C R L/\sqrt\beta$ of linearizing a step is already acceptable. In §3 the change to corner paths uses bounded absolute row sums, and the chart costs in §4 are smaller. Thus the one-step entropy estimate there is at most $C N R^{-4}$, giving the remaining part of (2).

## 3. Spatial entropy

Use [HT67](heat67.md) with the finite rectangles and variable tile widths of FT67 §2. Take $l$ dyadic comparable up to a small factor to $\min(\beta^{1/8},R/L^{3/2})$ so that the segments for tree angles are covered by (3). The exponential tail at angle one in FT67 §2 still applies. In HT67 (6), changing a coordinate path at displacement $z$ to the path using the coarse links costs
$$
        C (1+|z|+l)\sqrt L/\sqrt\beta+C R^{-12}
$$
in second norm after multiplication by a scaled face, by the second moment sorting argument and truncation. Multiply by the kernel coefficients and sum over dyadic shells as in §2. This costs at most $C(R+l L)\sqrt L/\sqrt\beta+C L R^{-12}\le C R^{-2}$. With (4) and the boundary estimate, HT67 now gives
$$
 \frac{I(X;Z)}{N}\le C\left\{\frac J{l^3}
              +\frac L{R^2}+\frac{l+L(l\log(2l)+\log^3(2l))}{\sqrt\beta}\right\},
$$
where the opposite row $Z$ here is at $p/2$. There is a potential loss of $L^{9/2}$ in $J/l^3$ at small $R$. To remove it, **repeat just the rectangle proof** FT67 §1 at $R$ using the improved half-space calculation from §2 above. Equation (3) of FT67 only needs the second norm error $C R^{-2}$, now established. The two-martingale argument gives (3) here through $R/\sqrt L$. One may therefore take $l$ comparable up to a small fixed factor to $\min(\beta^{1/8},R/L)$. All path and tail bounds just used still hold. The last term in the display is at most $C L/R^2$, and $J\beta^{-3/8}\le C L/R^2$. The affinity and convexity steps of FT67 give (1).

In particular, if $s,B\ge C m_\beta$ then for the four-row experiment
$$
 \frac{G_{B-2}-G_{2B}}{s^3}\le C\beta^{-1/3}J^{5/3},\qquad
 \delta\le C\min\{\beta^{-2/3}J^{4/3},\,\beta^{-1/3}J^{5/3}/B\}.
$$
For the last term take $k=\lfloor d/2\rfloor$ in [PA66 (3)](pair66.md). The heat bound includes the full density. These are upper estimates over a growing range, still consistent with a massless tail. At fixed coupling the required positive rate of the decrease is open.
