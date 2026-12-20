# CR97c. What the restricted Wilson bridge can miss

20 December 2026 UTC. Same-provider working argument from the branch at
18996ad551f28bc908628a6925c0d64f74cc857c. Independent verification open.

Use the ordinary four-dimensional isotropic pure SU(2) Wilson transfer of
[TG97b](thermal97b.md) at finite cutoff and spatial volume. Write
$R=T/\|T\|$, with orthonormal eigenvectors $v_i$ on the nonzero spectrum,
$1=r_0>r_1\ge\cdots>0$ and $v_0=\psi>0$. Fix an even period $B\ge4$.
Put $K=R^{B/2}$, $Z=Z_B=\operatorname{Tr}R^B$,
$\mu(x)=R^B(x,x)/Z$, $p=\mu(G)>0$, $P=1_G$, $S=pZ$.
Here $\mu$ denotes both the density relative to probability Haar and the
resulting measure. Only symmetry, positive semidefiniteness, strict kernel
positivity and the displayed transfer and trace assumptions enter the
operator arguments. The finite examples below test those assumptions.
They do not realize the Wilson interaction.

## 1. All slow levels, counting multiplicity

The opposite row at a fixed start $x$ has density
$f_x(y)=K(x,y)^2/R^B(x,x)$. Leave that row unrestricted. Put
$$
 C=\frac{K P K}{S}
   =E_{x\sim\mu(\cdot\mid G)}|\sqrt{f_x}\rangle\langle\sqrt{f_x}|,
 \qquad d=1-\langle\sqrt\mu,C\sqrt\mu\rangle,\qquad
 D=1-\operatorname{Tr} C^2 .
$$
Then $d$ is precisely the defect in TG97b. There is a bounded reading for
$D$ with no marginal density in its formula. Take two independent circles
each conditioned to start in $G$, with opposite pairs $(x,y),(u,v)$.
As in [L29 §1](lift29.md) put
$$
 W=\frac{K(x,v)K(u,y)}{K(x,y)K(u,v)},\qquad
 1-D=E\frac{2W}{1+W^2}.                                           \tag{1}
$$
Indeed swapping $y,v$ preserves both restrictions. It multiplies the
joint density by $W^2$ and replaces $W$ by its inverse. Averaging the
bounded reading before and after the swap gives $E W$. Integrating the
four kernels gives $\operatorname{Tr}C^2$. This still requires exact
marginalized half-arcs or controlled approximations.

Assume now the capture used in [TG97b](thermal97b.md) and
[TW97b §8.3](improved97b.md), namely $\|Pv_i\|^2\ge1-\epsilon$
for every $r_i\ge1/2$, including the vacuum, with $\epsilon<1/2$.
For either $x=d$ or $x=D$,
$$
 \sum_{i>0,\ r_i\ge1/2} r_i^B
 \le \frac{x}{(1-2\epsilon)(1-x)},\qquad
 Z_{B+t}-1\le \frac{x}{(1-2\epsilon)(1-x)}
       +2^{-t}\left(\frac{1}{p(1-x)}-1\right)                    \tag{2}
$$
for every integer $t\ge0$. The sum needs no separation or bound on the
number of eigenvalues.

To prove this put $m_i=\|Pv_i\|^2$, $\rho=m_0$, $b=r_1^B$ (zero for
rank one). The operator $C$ has trace one. Hence $1-x\le\|C\|$ for either
reading. Also $S\|C\|=\|P R^B P\|\le1$. For every unit vector supported
on $G$, the squared vacuum component is at most $\rho$. Its $R^B$
quadratic form is therefore at most $\rho+(1-\rho)b$. Thus
$$
 Sx\ge S-S\|C\|
 \ge\sum_{i>0}m_i r_i^B-(1-\rho)b
 \ge(1-2\epsilon)\sum_{i>0,\ r_i\ge1/2} r_i^B                       \tag{3}
$$
when $r_1\ge1/2$. If $r_1<1/2$ the final sum vanishes and the comparison
with $Sx$ is immediate. Use $S\le1/(1-x)$ and charge the remaining
levels at the later period by $2^{-t}(Z-1)$ to get (2).
More generally, if a separate input gives
$\sum_{i>0}(1-m_i)r_i^B\le\delta(Z-1)$, then the same argument gives
$(1-\delta-\epsilon)(Z-1)\le Sx$ at the original period.

For $a\downarrow0$, $aB\to\infty$, $p$ bounded below, fixed
$\epsilon<1/2$, and $x=O(e^{-g aB})$ with $g>0$, choose
$t=\lceil g aB/\log 2\rceil$. This is $o(B)$ and the **full** excited
heat at $B+t$ is $O(e^{-g aB})$. Rounding up to an even period preserves
the upper bound. This implication gives no Wilson estimate on $x$.

## 2. A same-period bound without capture

For the specified marginal reference in $d$, even without a hypothesis
on any $m_i$,
$$
 \sqrt Z\ \le\ \frac{1}{1-d}
    +\frac{\sqrt{(1-p)d/p}}{(1-d)^2}.                            \tag{4}
$$
In particular the heat excess is $O(d+\sqrt{(1-p)d})$ for $p$ bounded
below and $d$ small.

Work on $L^2(\mu)$ with kernel
$H(x,y)=K(x,y)/(\sqrt Z\sqrt{\mu(x)\mu(y)})$.
The rows have norm one. Multiplication by $\sqrt\mu$ conjugates $H$ to
$K/\sqrt Z$, so $H\ge0$ and $\sqrt Z H^2\le H$. Write
$\alpha=H1$, $h=1_G/p$, $A=\langle h,H1\rangle$. Since
$0\le\alpha\le1$ and $\int h\alpha^2\,d\mu=1-d$, we have $A\ge1-d$.
Subtract the row mean $\alpha(x)$ when testing against $h-1$ and use
Cauchy twice. This gives
$$
 \sqrt Z A^2\le\sqrt Z\|Hh\|^2\le\langle h,Hh\rangle
 \le A+\|h-1\|\int h\sqrt{1-\alpha^2}\,d\mu
 \le A+\sqrt{(1-p)d/p}.
$$
Division yields (4). For $p=1$ the direct bound $Z\le1/(1-d)$ is
stronger.

**Sharp loss.** On three atoms with counting measure take $G$ to be the
first atom, $\psi=(\sqrt\rho,\sqrt{q/2},\sqrt{q/2})$, $q=1-\rho$,
$v=(0,1,-1)/\sqrt2$ and $R=\psi\psi^*+r vv^*$, $0<r<q$.
The kernel is strictly positive and the operator is positive semidefinite.
For $\rho=.995$ and $r=1/400$ the only level at least $1/2$ is the
vacuum, and $\mu_j(G)\ge.99$ at every $j\ge4$. With $e=r^B$,
$$
 Z=1+e,\qquad p=\rho/(1+e),\qquad D=0,\qquad
 d=\frac{\rho(\sqrt{q+e}-\sqrt q)^2}{1+e}
   \sim\frac{\rho e^2}{4q}.
$$
Indeed the sole retained row has $f_x=\psi^2$ whereas the marginal
puts mass $(q+e)/(1+e)$ on the two other atoms. Thus
$(\sqrt Z-1)/\sqrt{(1-p)d/p}\to1$. This gives the leading coefficient
in (4) and rules out a uniform same-period linear estimate from these
capture assumptions alone. The swap reading by itself can miss the
entire fast excess. The example also works with a nonatomic reference
by independently refreshing a label within each atom.

## 3. Hidden and dispersive controls

* With $G$ all rows the first bound in (2) holds with the full excited
  sum and $\epsilon=0$. On two uniform states let $R$ refresh to stationarity
  with probability $1-r$ and otherwise hold. With $w=r^B$ one gets
  $Z=1+w$, $d=w/(1+w)$, $D=2w/(1+w)^2$. Thus the coefficient of $d$
  for the full set is exact. With $r=e^{-a m}$ and period
  $aB\sim C_*\log L$, a fixed $m>0$ gives $d\sim e^{-maB}$. With
  $m=L^{-2}$ the defects tend to $1/2$ even though $\log Z\le\log 2$.
  Changing the stationary mass of the rare label to $\eta\to0$ leaves
  the spectrum and $D$ unchanged. Its thermal mass is
  $[\eta+(1-\eta)w]/(1+w)$, so this slow mode defeats a vacuum-only
  choice of the retained set. A centered bounded indicator can have
  squared vacuum norm $\eta(1-\eta)$ tending to zero.
* For the nonzero free Bose modes in [GA30](activation30.md), write
  $\tau=aB\sim C_*\log L$. In the massless case every
  $0<\|j\|_\infty\le L/(12\tau)$ has $\tau |2\pi j/L|<1$, so
  $\log Z\ge c(L/\tau)^3$. For mass $m>0$ and $m C_*>3$, choose
  $0<\gamma<m$ with $(m-\gamma)C_*>3$. The bound
  $\sqrt{m^2+|k|^2}\ge m-\gamma+c_\gamma |k|$ follows by taking
  $c_\gamma>0$ small. Summing the geometric tails gives
  $\log Z\le C e^{-(m-\gamma)\tau}(1+L/\tau)^3=o(1)$.
  These are spectral comparisons. For any realization satisfying the
  transfer hypotheses with $p$ bounded below, $1-x\le1/(pZ)$ forces
  both defects toward one in the massless case. Neither a bounded log
  heat nor the spatial differences of GA30 alone exclude an extra
  static sector in a limit.

[Finite diagnostics](critic97c.py) and [output](CRITIC97C.txt) use rational arithmetic to compare
the swap enumeration with operator purity, check the half threshold,
and approach the sharp coefficient using rational row norms. They do
not estimate Wilson integrals. Searches on the default branch and open
PRs for Wilson swap affinity, thermal purity and normalized bridge
affinity returned no matching results in those searches. The branch
proofs read include TG97b, TW97b, GA30, [PE97a §1](period97a.md) and
L29. For the general swap identity see Artur K. Ekert, Carolina Moura
Alves, Daniel K. L. Oi, Michał Horodecki, Paweł Horodecki and L. C. Kwek,
[Direct estimations of linear and non-linear functionals of a quantum
state, p. 2, (2)](https://arxiv.org/pdf/quant-ph/0203016#page=2).
In a product basis the swap trace contracts the entries $A_{ij}B_{ji}$.
Equation (1) uses independently conditioned classical circles and L29's
likelihood identity. No quantum sampling assumption enters.
