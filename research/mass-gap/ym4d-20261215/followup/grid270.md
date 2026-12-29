# NG270. Normalizing a short independent grid still loses the Wilson slow space

29 December 2026 UTC. Same-family working estimate in [TR270 §§1,5](spin270.md) with [RC270 §2](roots270.md), [EX270 §2](swap270.md) and their ordinary isotropic SU(2) Wilson conventions. [Rational controls](grid270.py). No ST227 input. Use $8\mid s$, $V=s^3$, $s,\beta$ sufficiently large and $\log\beta\le V$.

In the Gram space of TR270 let $h_x$ be the feature of the normalized one-step kernel $R=T/\lambda$, $A=JJ^*$, $P_\rho=1_{[\rho,1]}(A)$. For $N$ independent draws from the product proposal $\nu_0$ of TR270 (5) form
$$
             B=\sum_{i=1}^N b_i |h_{X_i}\rangle\langle h_{X_i}|,
 \qquad \widehat P_{\rho'}=1_{[\rho',1]}(B/\|B\|).
$$
Allow **arbitrary** nonnegative finite weights, even after seeing every draw, with at least one positive. For an absolute $c>0$ with probability at least $1-Ne^{-cV}$, simultaneously in the weights and $0<\rho,\rho'\le1$,
$$
           \boxed{\quad\|P_\rho\widehat P_{\rho'}\|^2
                             \le \frac{Ne^{-cV}}{\rho\rho'} .\quad}        \tag{1}
$$
Thus a subexponential number of these draws fails on the empirical Perron unit even after division by the empirical norm. This compares directions in the natural common Gram space. It need not imply failure of an eigenvalue ratio. The deterministic cubature RC270 is not a collection of independent draws from this proposal.

## 1. The spatial action at sampled rows

For each **fixed** $H$ one has $\nu_0\{S(x)\le HV\}\le e^{-c_H V}$ at sufficiently large $s,\beta$. Indeed every vertical triangular multiplier is independent and diffuse at a small fixed radius $\delta/\sqrt\beta$ by the one-face density bound $C\beta^{3/2}$, inversion preserving chord distance. Use all residues in EX270 §2, with $L$ chosen after $H$, then $K$ large and even. Each window has all $K$ increments diffuse. Within one residue freeze all but the assigned increments, and process the assigned columns upwards as in TR270 §3. The other three edges of each terminal square are unaffected. The product estimate of TR270 §2 gives conditional miss probability at least $1/96$ at each window. The same exponential bound for few misses, followed by a union over the fixed $K$ residues, proves the claim. Using just one residue here would lose a factor of order $K$ in the total action.

## 2. The diagonal ratio

Write $T(x,y)=e^{-(S(x)+S(y))/2}H(x,y)$ with $H(x,y)=\int e^{-U}\,dg$ integrating the time transports. For each transport assignment compare $x$ to the transported $y$. Each spatial face chord is at most the corresponding chord at $y$ plus the four crossing chords. Squaring with factors two and eight and counting four incidences per link gives
$$
                   S(x)\le 2S(y)+32U .
$$
Keep half of $U$ for the temporal tree integral in RC270 §3. Thus
$$
 H(x,y)\le e^{-S(x)/64+S(y)/32}(C\beta^{-3/2})^{V-1},\qquad
 H(x,x)\ge e^{-CV}\beta^{-3V/2},
$$
the latter by taking every transport within $\beta^{-1/2}$ of identity. Consequently
$$
 \frac{R^2(x,x)}{R(x,x)}
  =\frac{\int e^{-S(y)}H(x,y)^2\,dy}{\lambda H(x,x)}
  \le e^{CV-S(x)/32}\beta^6 .                                        \tag{2}
$$
Use (2) of RC270 at $15/16$ and its trial lower for $\lambda$. The net power is $-3(V-1)+3V/2+9V/2-3(2V-2)/2=6$. The left side equals $\langle h_x,A h_x\rangle/\|h_x\|^2$. Choose the action threshold constant in §1 large enough to make (2) exponentially small beyond it.

Except with probability $Ne^{-cV}$ all sampled points pass this high-action threshold. On that event $\|P_\rho h_{X_i}\|^2\le e^{-cV}\|h_{X_i}\|^2/\rho$. Since $b_i\|h_{X_i}\|^2\le\|B\|$ for every $i$, sum the projected contributions and use $\rho'\widehat P_{\rho'}\le B/\|B\|$ to get (1). No probabilistic independence of the chosen weights was used.

**Decision.** Changing positive weights after an insufficient independent sample does not restore the physical directions. Seek proposals correlating the missing horizontal constraints before sampling. The bound also holds when the actual vacuum has a gap above it. A decoupled bit with eigenratio $e^{-1/m^2}$ leaves (2) no larger since its diagonal ratio is at most one, yet survives every fixed physical wait in the limit. A ratio $e^{-g/m}$ instead gives a gap $g$ on that bit. The decisive full Wilson heat and continuum identification remain open.
