# RS267. The slowest Wilson level and normalized heat after a rare local outcome

29 December 2026 UTC. Working consequence of [RP267 (1)](extra267.md) and its inputs. Same model family. [Finite checks](extra267b.py).

In RP267's setup impose $M/m\ge c_*>0$ eventually, with no upper restriction. Use $F,E,a,\epsilon$ there. Let
$$
 D=R^M,\qquad D'=FDF^*,\qquad R=T/\|T\|,\qquad
 Z=\operatorname{Tr}D,\qquad Z'=\operatorname{Tr}D'/\|D'\|.
$$
Assume $a/\epsilon^2\to\infty$. Write $\lambda_i,\lambda'_i$ for the decreasing eigenvalues of $D,D'$ with multiplicities and trailing zeros as needed, indexed from zero. Then
$$
 \boxed{\quad \left|\log Z'-\log Z\right|
 +\sup_{i\ge0}\left|\lambda'_i/\lambda'_0-\lambda_i\right|
 \le C\epsilon/\sqrt a .\quad}                                         \tag{1}
$$
This compares the actual first excited ratio at period $M$ even if its eigenvector is locally invisible. The error is additive in that ratio. It does not resolve an arbitrarily smaller deficit from one.

**Spectrum.** In RP267 (1)'s band statement set the auxiliary parameter to $m'=\lfloor\sqrt m\rfloor$ and $b=1$. Its only running condition $\beta\asymp\log m'$ still holds. No change is made to the physical tuning, time interval or side. With $H=\mathbf 1_{[e^{-1/m'},1]}(R)$, $D_H=HDH$, $D_0=D-D_H$, put $\eta=e^{-M/m'}$ and $\delta=C(\sqrt a\epsilon+\epsilon^2)$. Since $(B/m')^{1/4}=o(\epsilon)$, the bound for all unit vectors gives
$$
       (a-\delta)H\le HEH\le(a+\delta)H,\qquad \|D_0\|\le\eta .
$$
The nonzero eigenvalues of $FD_HF^*$ are those of $D_H^{1/2} E D_H^{1/2}$. Sandwich the latter between $(a\pm\delta)D_H$ and use min–max. Adding $FD_0F^*$ costs at most $\eta$ in each eigenvalue. Since $0\le D-D_H\le\eta I$, we get
$$
   (a-\delta)\lambda_i-\eta\le\lambda'_i\le (a+\delta)\lambda_i+\eta .
$$
In particular $\lambda'_0=a+O(\delta+\eta)>0$ and $\eta=o(\epsilon^2)$. This yields the spectral part of (1).

**Trace.** The full one-cut estimate of RP267 (1) on the $M$ circle gives
$$
       |\operatorname{Tr}D'-aZ|\le\delta Z .
$$
This applies before any energy restriction. Explicitly the omitted trace satisfies
$$
 \big|\operatorname{Tr}(FD_0F^*)-a\operatorname{Tr}D_0\big|
     \le \delta Z+\delta\operatorname{Tr}D_H\le2\delta Z ,                \tag{2}
$$
by subtracting the band estimate from the full estimate. The tail may itself be large. Its signed error is small on the scale $aZ$. Dividing the full trace by $\lambda'_0$ proves (1). In particular the relative comparison requires $a\gg\epsilon^2$, whereas the purity comparison in RP267 (2) uses $a\gg\epsilon$ and the separate full two-cut estimate. We infer no trace upper from a small discarded norm.

**Control.** For even $n\to\infty$ let $D$ have one entry one and $n^2$ entries $1/n$. Let $E$ have entry $a=1/4$ at the top and entries $2a$ and zero on equal halves of the tail. Take $F=\sqrt E$. The discarded operator norm goes to zero, the discarded trace is $n$, and the full one-cut equality $\operatorname{Tr}D'=a\operatorname{Tr}D$ holds. But $\operatorname{Tr}(D')^2=3a^2$ versus $\operatorname{Tr}D^2=2$, so the relative purity changes by $3/2$. Making every tail entry of $E$ equal to $2a$ also destroys the one-cut equality. These are spectral controls, without Wilson locality.

**Decision.** At $s=2M$ on [UV235](outside235.md), a strict limiting upper below $10/9$ on $Z'$ for one such filter at fixed $M/m\to A_0>0$ suffices for the **original** ordinary heat test [OR263 (1)](orbit263.md). No locality or crossed pressure identity is assumed for $D'$. At [GA30.5](activation30.md)'s longer time, (1) also transfers its log allowance on the same sequence but leaves the zero-space issue. A static bit doubles both heats and leaves both one-cut success probabilities unchanged. The absolute heat estimate, unselected simplicity and the total interacting match remain open.
