# MH218. The hidden-edge control on a prescribed polynomial trajectory

27 December 2026 UTC. Working consequence of [MC218 (8)](match218.md) and the continuum polynomial constructions of [SC217](scattering217.md) and [HG217](hidden217.md). The older construction selected the coupling after fixing a cutoff and required a microscopic limit input. Here the couplings may be fixed in advance, for instance $\beta_m=m^{128}$ at every mesh. A varying stencil still matters. This does not reach logarithmic running.

## 1. A second mesh inside the mark

Use actual stationary isotropic four-dimensional Wilson SU(2) cylinders, infinite time then spatial volume then refinement. Fix **any** function of even $m$ with $\beta_m\ge m^{128}$, any edge $\mu>0$, any $\eta_n,\alpha_n\downarrow0$ positive, $0<\delta_n<\mu$ tending to zero and finite positive integer waits $U_n\uparrow\infty$. The conclusions of HG217 §5, including (8)–(10), hold along increasing even $m_n$ on this function, with the following modified marks. No microscopic matching assumption beyond the working Wilson estimate MC218 is needed. Mesh thresholds, stencil coefficients and the subsequence can depend on the requested accuracies and horizons.

Write $h,Q,h_B$ as in MC218. Use a fixed polynomial $F$ for a moment and for $0<\epsilon<1$ put $k=\lfloor\epsilon m\rfloor$,
$$
   L_{\epsilon,m}=\epsilon^{-2}\sum_{i=0}^3
                       (\tau_i^k+\tau_i^{-k}-2),\qquad
   G_{F,\epsilon,m}=F(L_{\epsilon,m})\,m^8 Qh,\qquad B_m=m^4 h_B .
$$
The mark $G$ is a real hypercubic scalar. The original unit-mesh $Q$ removes its mean on every side. Its radius is at most $3+k\deg F$. For fixed $F$ first choose $\epsilon$ so small that the shifted letters remain strictly separated at every geometry being tested. At fixed $\epsilon$ the coefficients of the finite linear combination of $m^8Qh$ translates are bounded **independently of $m$**. Therefore MC218 (8) applies termwise to all its prescribed ordered products and magnetic tests. In particular small Wilson errors need not be multiplied by $m^{2\deg F}$.

In the resulting continuum Wick moments let $\epsilon\downarrow0$. The sum of second differences converges to the four-coordinate Laplacian applied to the slot in question, including for any fixed power. Indeed each divided second difference averages its second derivative on a segment with the unit-mass triangular weight. Iterate the formula on the several slots. The separated kernels have continuous derivatives of every fixed order, uniformly on compact strictly ordered sets, by the integrable exponential bounds of SC217 §1. Thus the limiting two-, three- and four-point values are exactly those of SC217 (4), (5), §4 with vertex factor $F(s_\pm)$ multiplying the quartic. The argument uses the order of choices just described. It makes no uniform derivative assertion as the degree increases.

## 2. Choosing all finite tests without changing the coupling

For completeness, choose the fixed polynomials from HG217 §5, $F=n^{-1}+A_n^2+P_n^2$, possibly after passage to a farther polynomial subsequence. There $A_n$ approximates a continuous cutoff vanishing up to $\mu^2$ and positive above in the weighted norm with weight $e^{-\sqrt{s}/n}$ on $s\ge0$. The $P_n$ vanish in that norm but their negative-argument size can be prescribed arbitrarily large on the integral test of SC217 (1). The two free lines have $s_+=2rl(1-z)\le(r+l)^2$. The limiting time-two normalized measure therefore has edge $\mu$, with positive mass in every interval just above it. On the middle magnetic test $s_-=-2rl(1-z)$ and the positive cap lower of SC217 (5) diverges. The same choice makes the squared two-letter reflected norm diverge by the monotone-root and two-crossing estimate of SC217 §4 and HG217 §5. These are the continuum inputs used here, with their sign and growth conditions. No adelic comparison is being assumed.

Let $R$ be the unit time-two limiting filtered return and $d_n=R(2+2U_n)>0$. Choose integers $D_n,T_n$ so
$$
   4e^{-\delta_n D_n}\le\alpha_n d_n,\qquad
   [16\log(1+T_n/2)+\log 2]/T_n<\eta_n .
$$
At stage $n$ include filtered returns at $2,2+D_n,2+2U_n$, unfiltered $m^8Qh$ returns at $2,2+T_n$, the magnetic norm and triangle at SC217 (6), and the reflected four-point test at times $\pm1,\pm2$. Include the compact two-point ranges $1/n\le T\le n$, $|x|\le n$. First take the polynomial index sufficiently far that the normalized continuum filtered returns at the extra fixed times have relative errors below $1/20$ and the two divergent tests exceed $n$ after normalization. Then choose $\epsilon_n$ small enough for the same returns to within an additional $1/20$, compact absolute error at most $1/n$ and divergent tests still larger than $n/2$. Require $\epsilon_n(1+\deg F)\le1/(10n)$. Finally use MC218 on all sufficiently large even $m$ and all sufficiently large sides at each such $m$, keeping the errors so that for the normalized reflected vector $v$ of $G_{F,\epsilon_n,m}$ at buffer $m$,
$$
 \langle v,P^{D_n m}v\rangle\le 2e^{-\mu D_n},\qquad
 \langle v,P^{2U_n m}v\rangle\ge d_n/2,\qquad
 \frac{C_Q((2+T_n)m)}{C_Q(2m)}\ge\tfrac12(1+T_n/2)^{-16}.
$$
Here $P$ is the true normalized transfer and $C_Q$ the unfiltered covariance. All denominators converge to strictly positive values in the stagewise comparisons. Compact errors may be increased by $1/n$ and divergent tests reduced to $n/4$. The line lower uses the magnetic matrix element exactly as in SC217 (6), now with the new radius. Pick an increasing even $m_n$ in these tails. Each fixed finite raw moment norm can be kept subexponential in $m_n$ by a diagonal choice, since MC218 (3) at a fixed radius bounds the moment of $h$ uniformly, and at fixed stage the remaining price is a fixed constant times $m^8$. This argument also permits a stagewise constant choice of coefficients and $\epsilon$ on the intervals $m_n\le m<m_{n+1}$.

Thus the true second energy is at most $\eta_n$ by the last ratio. For the entire centered energy band $[0,\mu-\delta_n]$ let $\Pi$ be its projection. The first filtered bound gives $\|\Pi v\|^2\le2e^{-\delta_n D_n}$. Contraction and the second bound give
$$
 \sup_{0\le j\le U_n m_n}
 \frac{\|\Pi P^j v\|^2}{\|P^j v\|^2}\le\alpha_n .
$$
The one-letter conclusion concerns the reflected completion at fixed physical separations. No limit of normalized vectors at unbounded prior waits has been interchanged with these comparisons.

**Decision.** The same polynomial trajectory supports MC218's fixed mark with all separated products and a simple massless scalar vacuum, and the varying mark with any prescribed apparent threshold and failure already at length two. One cannot dismiss the separation merely by fixing a large power for the running in advance. The variable radius and wrong scaling are still essential limitations of this example. At logarithmic running test the actual normalized incoming-state estimate separately. The full transfer detects the slow band, and [NZ218](neutral218.md) implies its local massless returns also defeat a cutoff-uniform neutral rate. Independent verification and total interacting identification remain open.
