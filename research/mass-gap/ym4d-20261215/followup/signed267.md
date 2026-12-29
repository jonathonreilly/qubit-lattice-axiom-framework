# SG267. A two-list obstruction to a signed four-axis correction

29 December 2026 UTC. [Rational interval checks](signed267.py). Same-family test of the relaxed drift in [OR263 §§2–4](orbit263.md). This is a failed proof route. The lists are not asserted to be Wilson spectra.

Keep the OR263 constants and potential $\Phi$. The shift through all four axes has **no** spectator derivative. Try
$$
             \Phi_\tau=\Phi+\tau(Y_{1234}-1),\qquad \tau\in\mathbb R .
$$
Even allowing either sign, one cannot use just the pointwise drift upper from (3)–(4) and a single sublevel barrier of this potential to cover all initial cube lists of purity at least $0.7988$. The test here permits exactly the spectator entropy relaxation $H_{J_D}\ge0$. It keeps all active labels and does not use the subsequent Taylor losses.

Use two permutation-symmetric lists of total excited mass $x$ in $n$ equal weights. List A has $(x,n)=(.128,1)$ at the zero label and list B has $(.165,6)$ with two reflected partners on each one-odd label. They meet the reflection multiplicities and have $1/31<x<.175$. Put
$$
 Z=1+x,\quad V=1+x^2/n,\quad w=\sqrt V,\quad
 A=x\log(n/x),\quad B=Ax/n .
$$
Here italic $A,B$ denote the energy sums, not the lists. The numerator of a shifted ratio with $j$ spatial shifts is $h_j=Z$ for the first list and $h_j=1+x(1-2j/3)$ for the second. Thus
$$
 S=(6h_1+4h_2+h_3)/w-11,\quad C=(S-f)_+,\quad
 L_\tau=\Phi_\tau/4=\log(Z/w)+(\epsilon S+gC^2/2+\tau(h_3/w-1))/4 .
$$
Using the active derivatives and saturating each spectator upper gives the following upper for $\dot\Phi_\tau$ in one axis, identical by permutation in all four:
$$
 U_\tau=3\log Z-A/Z+4B/V
 +(\epsilon+gC)\left[\frac{cA+3h_1\log h_1+h_2\log h_2}{w}+(11+S)B/V\right]
 +\tau\frac{dA+h_3 B/V}{w}.
$$
Here $(c,d)=(-7,-1)$ on the first and $(1,1)$ on the second. In fact three shifted spectators have numerator $h_1$ and one has $h_2$. The log cover term cancels the denominator in each spectator bound. The active four-axis numerator differentiates to $dA$ by the full spatial parity.

At $\tau_*=-.023$ the check gives
$$
 U_{\tau_*}^{\rm A},U_{\tau_*}^{\rm B}>.0002,\qquad
 L_{\tau_*}^{\rm B}-L_{\tau_*}^{\rm A}<-.0008 .
$$
The two slopes of $U$ have signs minus and plus respectively, and the slope of this $L$ difference is negative. The first list has $V/Z^2>.7988$. Every admissible barrier must therefore include it. For $\tau\le\tau_*$ its drift upper is positive. For $\tau\ge\tau_*$ the barrier also includes the second list and its drift upper is positive. The code encloses roots by integer squares and logs by the positive odd series with geometric remainder after reduction to $[1,2]$.

This rules out only the stated relaxation at that target. It does **not** rule out $0.8$, OR263's $0.82$, a coupled four-step argument using additional spectral compatibility, or a positive lower on spectator entropies. Even a successful small threshold improvement would require an absolute interacting heat estimate. Deprioritize coefficient tuning in favor of that estimate and the separate matched scalar test [CS267](critic267shell.md).
