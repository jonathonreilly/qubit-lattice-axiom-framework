# OU96. Integrating the unobserved link one step farther out

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument, independent verification open.

Take the actual ordinary Wilson torus, $X,A,Y,R$ and $B_{s,d}$ of [SP95](probes95.md) with $m=\lfloor d/2\rfloor$ there. Let $U_h$ be the ambient Gaussian readings at starting precision $h>0$, $M_q$ the independent exact transported reveals at probability $q$. The two numbers
$$
   k=4\beta^2/h,\qquad \gamma=11-\sqrt{26}<6
$$
are used below. There are absolute constants $c,C>0$ such that one can take the following **omission** $p$ and any smaller one. Use the maximum of
$$
 \begin{gathered}
  p_{6\beta}(k),\qquad
   [1+C k(1+\beta)^{21/2}e^{\gamma\beta}]^{-1},\\
   c(1+\beta+k)^{-16}e^{-\Psi_\beta(k)},\\
 \Psi_\beta(k)=\min_{0\le s\le1}
            \{\beta(11-5s-\sqrt{26+10s})+ks^2/2\},
 \end{gathered}                                                       \tag{1}
$$
where the first entry is defined and bounded in [MX96](mixtures96.md). Then
$$
 \begin{split}
 I(X,A;R\mid U_h,M_{1-p}) &\le B_{s,d},\\
 \int_{1-p}^1\sum_e I(R;y_e\mid U_h,M_q^{(-e)})\,dq &\le B_{s,d}.
 \end{split}                                                        \tag{2}
$$
Here $M_q^{(-e)}$ omits the indicated coordinate from the experiment. At fixed $\beta$ the length covered is at least of order $h$ as $h\downarrow0$, in contrast to the length $e^{-4\beta^2/h}$ in [RP95 (4)](sparse95.md). At fixed $0<h\le1/9$ and $\beta\to\infty$, the second entry eventually exceeds **every** valid universal omission for the single-link class $\mathcal M_{6\beta}$ in MX96, by (2) there. In particular this is an improvement over merely inserting the old density ratio into SP95 (4). The constants in (1) need not improve finite numerical thresholds at moderate parameters. The order of the pressure limit in (2) stays space first at fixed $\beta$, then $d\to\infty$. The estimate is also finite-volume.

## 1. Conditional input class, including the remote label

Start with $U_h$ and the independent Gaussian readings of $Y$ at precision $k$. Their sum divided by $\sqrt2$ has the separating law of SP95 at $r=h/2$. During replacement of one forward reading keep the starting data and every other current reading, Gaussian or flagged, as side data. For that one input $y=y_e$ consider its conditional law given these data, **also** with $R$ added. Freezing the complement of the underlying spatial link at time one gives a mixture in $\mathcal M_{6\beta}$ in both cases, since the labels are at distance $d\ge4$. The interpolation in MX96 §2 therefore applies, giving the first entry of (1). It includes the bound of RP95 (3) for arbitrary priors.

Now freeze the complement of **two** spatial links, the one at time one and its translate at time two. Neither is used by any side data or by $R$. Both temporal transports to the starting frame are then fixed. In this frame call the second quaternion $z$. Their conditional density with respect to probability Haar on each is proportional to
$$
     \exp\{a\cdot y+b\cdot z+\beta y\cdot z\},\qquad |a|,|b|\le5\beta .
$$
Indeed they share one plaquette and each occurs alone in five others. Thus both conditional priors of $y$ in the comparison belong to the convex family of mixtures of
$$
     d\lambda_{a,b}(y)=
       \mathrm{const}\ e^{a\cdot y}m(|b+\beta y|)\,d\sigma(y) ,        \tag{3}
$$
where $m$ is the spherical exponential integral of MX96. Conditioning down changes the mixing law. It leaves these support bounds intact, including when other transported links use the same temporal frames.

## 2. Each component has only a polynomial Poincaré cost

Project onto a two-plane containing $a,b$, completing the span arbitrarily, with coordinate $w$ in the unit disk. The other two coordinates are $\sqrt{1-|w|^2}$ times a uniform point of the circle. The sphere volume element in these variables is constant times disk area times circle angle, by the induced metric. The projected density $l(w)$ has concave logarithm
$$
 a\cdot w+\log m\left(\sqrt{|b|^2+\beta^2+2\beta b\cdot w}\right)
                      +\mathrm{const}.
$$
Indeed $u(r)=m'(r)/(r m(r))$ decreases from $1/4$ and is positive. To verify this, $\Delta m(|x|)=m(|x|)$ by the exponential integral, so $r u'=1-4u-r^2u^2$. At zero $u=1/4-r^2/96+O(r^4)$, and at any positive stationary point $u''=-2u^2<0$. This proves concavity in the squared argument and bounds the log Lipschitz constant on the disk by $5\beta+5\beta^2/4$.

Here is an elementary weighted disk estimate. Write $\epsilon=c_0/(1+\beta)^2$ with $c_0$ sufficiently small absolute. There is a disk $E$ of radius $\epsilon$ at distance at least $\epsilon$ from the boundary, throughout which $l\ge c\max l$. Move a maximizer radially inward by scaling by $1-2\epsilon$ and use the Lipschitz bound. For a smooth interior test $f$ compare $f(w)$ to $f(v)$ for $v$ uniform on $E$ by integrating along $w_t=(1-t)w+tv$. Cauchy with $\int_0^1t^{-1/2}dt=2$ gives
$$
 |f(w)-f(v)|^2\le C\epsilon^{-1}\int_0^1 t^{-1/2}
              (1-|w_t|^2)|\nabla f(w_t)|^2\,dt
$$
since $1-|w_t|\ge t\epsilon$. Concavity of $\log l$ gives $l(w)\le C l(w_t)$. Integrate over $w$ with density $l$ and over $v$. Up to time $1/2$ change variables from $w$ to $w_t$ at fixed $v$, with inverse Jacobian at most four. Afterwards change from $v$ at fixed $w$, paying at most $C\epsilon^{-2}$ including normalization, and integrate $w$ over the unit disk. This bounds variance by $C\epsilon^{-3}$ times the disk energy with weight $1-|w|^2$. Boundary points of measure zero are unnecessary.

The spherical gradient energy contains the disk part with matrix $I-ww^{\mathsf T}$ and the angular derivative square divided by $1-|w|^2$. Apply the disk estimate to the circle mean by Jensen, and circle Poincaré at each $w$. Hence every (3) has constant at most $C(1+\beta)^6$.

## 3. Connecting any two components in four dimensions

For two parameter pairs choose a unit $w_0$ having nonnegative dot product with **all four** vectors $a,b,a',b'$. With deficient span take a perpendicular. Otherwise solve for four dot products equal to one and normalize. For the first pair take a unit maximizer $y_*$ of
$$
                   H(y)=a\cdot y+|b+\beta y|.
$$
Then $H(w_0)\ge \sqrt{|b|^2+\beta^2}$ while $\max H\le5\beta+|b|+\beta$. In particular $\max H-H(w_0)\le\gamma\beta$. More generally take a unit $y_s$ with $\lvert y_s-\sqrt{1-s^2}w_0\rvert\le s$ and
$$
 a\cdot y_s\ge s\,a\cdot y_*,\qquad b\cdot y_s\ge s\,b\cdot y_* .
$$
For this particular construction choose $y_*$ so $w_0\cdot y_*\ge0$, by reflecting a negative component along $w_0$ if necessary, which cannot decrease either dot product. Then put $y_s=s y_*+t w_0$ choosing $t\ge0$ for unit length. Here $t\le\sqrt{1-s^2}$. To see the distance claim, the transverse component has length at most $s$ and $w_0\cdot y_s\ge\sqrt{1-s^2}$, giving the bound by expanding the square. Consequently
$$
  \max H-H(y_s)
      \le \beta(11-5s-\sqrt{26+10s}).                              \tag{4}
$$
For the square-root difference use $B=|b|/\beta$, $c=b\cdot y_*/\beta\in[-B,B]$. The difference
$\sqrt{B^2+1+2c}-\sqrt{B^2+1+2sc}$
is nonpositive for $c\le0$ and increasing on $[0,B]$, as is seen by comparing the squared denominators after differentiation. Its upper $B+1-\sqrt{B^2+1+2sB}$ increases up to $B=5$. The same construction works independently for the other pair with the **same** $w_0$.

By the bounds on $m$ in MX96 and the normalization upper $e^{\max H}$, the density throughout a cap of radius $\delta\le 1/(1+\beta)$ about $y_s$ is bounded below by
$$
      c(1+\beta)^{-3/2} e^{-\beta(11-5s-\sqrt{26+10s})}.
$$
Indeed $H$ has Lipschitz constant at most $6\beta$. At $s=0$ both caps have center $w_0$. Taking the largest allowed radius gives common mass at least $c(1+\beta)^{-9/2}e^{-\gamma\beta}$. Compare the two means through the normalized common mass as in MX96 §3 and use §2 here for each variance. For any mixture this gives Poincaré constant at most
$$
                   C(1+\beta)^{21/2} e^{\gamma\beta}.               \tag{5}
$$
This yields the power in the second entry of (1).

For output overlap, take $\delta=1/[4(1+\beta+k)]$. In the ball of radius $\delta$ about $\sqrt{k(1-s^2)}w_0$ the Gaussian density from each cap is at least $c e^{-ks^2/2}$, as in MX96 §3. Including cap and ball volumes, the common output mass is at least
$c(1+\beta+k)^{-7}(1+\beta)^{-3/2}e^{-\Psi_\beta(k)}$.
The residual prediction calculation of MX96 §3, now using the component bound of §2 in (5) of MX96, therefore gives loss fraction at least
$$
                c(1+\beta+k)^{-16} e^{-\Psi_\beta(k)}.             \tag{6}
$$
This is the power used for the third entry of (1).

## 4. Back to the circle

First check the exponent for the **two-link class** itself. Take a fair sign label and use $(a,b)=(5\beta e_1,5\beta e_1)$ or its negative in (3). Under the plus label the first-coordinate density is bounded above by
$$
 C(1+\beta)^{9/2}\exp\{-\beta(11-5z-\sqrt{26+10z})\},\qquad -1<z<1 .
$$
For the normalizer lower integrate over a cap of radius $1/(1+\beta)$ about $e_1$, using the lower for $m$ and the Lipschitz bound on $H$. Thus the sign of the clean coordinate has success tending to one as $\beta\to\infty$. Predicting by the sign of the Gaussian reading incurs error at most $C(1+\beta)^{9/2}e^{-\Psi_\beta(k)}$ by the tail bound of MX96 §3. Negative coordinates cost at least $\gamma\beta\ge\Psi_\beta(k)$. The binary entropy bound therefore gives an upper on the universal loss fraction for this class of $C'(1+\beta)^6e^{-\Psi_\beta(k)}$ at large $\beta$. This matches (6) on the logarithmic scale at fixed $k/\beta>0$ or $k$ proportional to $\beta^2$. The two opposite conditional laws are tests of the class, with no assertion that the true remote label can generate them.

Apply the interpolation of MX96 §2 to the family of §1, using its (5) with (5) here, or the direct bound (6). In either case, conditional on the other data, the independent reveal with omission at most the loss fraction conveys at least as much information about $R$ as the Gaussian it replaces. Successive replacements give the first line of (2) by SP95 §1 and the chain rule. Differentiate the finite mask polynomial as in RP95 §3 for the second. The integral from zero to $1-p$ still needs control. Nothing in this argument gives a positive physical exponential or supplies the vacuum and matching hypotheses.
