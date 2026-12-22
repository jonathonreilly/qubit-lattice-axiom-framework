# BX163i. Remove the plane restriction at a growing crossing

22 December 2026 UTC. OpenAI Codex. Working argument. This goes beyond [PL163i (1)](plane163i.md) under the entire-row input of [PH70 §1](phase70.md). It uses [MI163i (1)](middle163i.md) and [RT163i](return163i.md). Independent checks open.

Use the ordinary volume-first isotropic four-dimensional Wilson SU(2) laws of [MA57 §1](match57.md). The additional fixed-cutoff input is conditional independence of the two closed time halves given the **whole** spatial row $X_0$. The source is [two-slab at 65a58dd12, (703)–(708)](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/65a58dd12f9765c646245edb9d7faff672a9a409/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md#gluing), ordinary cut with the rigidity argument of PH70 §1. It applies there at fixed finite coupling before taking the scaling limit. In particular the argument for (705) increases finite entering sets to the full plane. Conditional independence given just a finite disk on that plane is not used.

## 1. Absolute bound on the complete subbox, including the extreme tail

Let $m$ satisfy MI §1, including any growing last crossing at the specified levels of [LS160i §5](signal160i.md). Fix $0<\eta<1/40$, $0<s<2\eta/5$ and $A,b_0>0$. Take a subbox of widths at most $A\beta^{1/2-\eta}$ inside a full endpoint record of the artificial chain. Include **all links**, of all orientations and at all times in that subbox. For every centered real gauge-invariant function $f$ of that record portion with raw second norm at most one,
$$
 \boxed{\qquad
    0\le\langle f,K_t^j f\rangle\le C_s\beta^{-s}
                      \quad(t\ge b_0m,\ j\ge1).
 \qquad}                                                          \tag{1}
$$
For an arbitrary real invariant raw unit $h$ on the portion, supported on an invariant event of probability $p$, the upper is $p+C_s\beta^{-s}$. In particular this bounds the conditional return for events of **every** probability $p>0$. For any spectral unit of the full centered $K_t$ on eigenvalues or spectrum at least $q_*>0$, its conditional expectation given the entire subbox has raw second norm at most $C_s^{1/2}\beta^{-s/2}/\sqrt{q_*}$ by the duality in PL §1. A finite number of smaller pieces that fit one such subbox may be read jointly, with no complexity cost.

## 2. The two observations of the same predictor

Write $b$ for the time width of the test box. Move the reading to the front of the record. This only increases its reflected pairing by positivity of the transfer. Let $R$ be the positive time contraction on the invariant Hilbert space. The map $[g]\mapsto E[g\mid X_0]$ is an isometry onto the invariant whole-row space by conditional independence, time symmetry and density of gauge-averaged row cylinders. It identifies $R$ with one-step conditional expectation. In particular for the same real row function $v$ at times 0 and $b$ and a bounded invariant reading $w$ in between, including the two boundary rows,
$$
    E[v(X_0)w\,v(X_b)]=\langle v,T_w v\rangle .
$$
First take row cylinders, then approximate in row second norm, using Cauchy on the joint law. This identification is why an insertion between two normalized states can control a single rare endpoint.

Let real invariant $h$ have raw second norm at most one and vanish outside a box event $E$. Set
$$
   a=E[h\mid X_0],\quad x=\langle a,R^t a\rangle,\quad
   v=R^t a,\quad v_i=v(X_i),\quad u=\lfloor t/2\rfloor .
$$
Cauchy on the original probability space and the row identity give
$$
 \begin{split}
   x^2&=(E[h v_0])^2\le y^2:=E[1_E v_0^2],\\
   y^2&=E[1_E v_0v_b]+E[1_E v_0(v_0-v_b)]\\
      &\le x\,\|R^u T_{1_E} R^u\|
                    +y\sqrt{2\langle a,R^{2t}(I-R^b)a\rangle}.
 \end{split}                                                      \tag{2}
$$
Indeed $v=R^u R^{t-u}a$ and $\|R^{t-u}a\|^2\le x$. The last expression uses stationarity and the full $b$-step correlation of the same row function. This controls the cost of changing its observation time **before any conditioning**. The scalar maximum of $z^t(1-z^b)$ on $[0,1]$ is at most $b/(t+1)$ by the geometric sum. Therefore for $x>0$,
$$
            \sqrt{x}\le y/\sqrt{x}
                 \le \sqrt{\|R^u T_{1_E} R^u\|}
                                      +\sqrt{2 b/(t+1)} .           \tag{3}
$$
No reciprocal $p$ appears. There is no analogous projection identity assumed for this positive-width event.

By MI (1) the insertion norm costs at most $p+C_{s'}\beta^{-s'}$ for any $s<s'<2\eta/5$. Enlarge the slab with spare buffer if necessary. The square root of $b/(t+1)$ costs $o(\beta^{-s'})$ by the scale assumption. This alone gives the supported bound for one step. To obtain the centered estimate take the part of $f$ with $|f|\le H$. By MI (1) with a vacuum on the right its vector after transfer for $u$ steps has norm at most $H^{-1}+C H\beta^{-s'}$, including its mean by centering. For the rest apply (3) at gap $2u$ and $p\le H^{-2}$. Taking $H=\beta^{s'/2}$ and adding the norms proves (1) at $j=1$. Pass to arbitrary artificial lags by $0\le K_t^j\le K_t$. For supported words the centered estimate also gives the result by separating out the squared mean, at most $p$. The projection of a full invariant band vector onto the raw subbox is invariant by the vertex averaging rule.

## 3. Trying the same estimate at comparable width

There is a genuine cost for turning the predictor. For example take $\beta^{1/5}\le m\le\beta^{1/2-\eta}$, full box of widths $\le Am$, $p<e^{-\beta^{1-\eta}}$. Let $g$ be the invariant unbuffered width-$b$ record reading and $a=E[g\mid X_0]$ as above. Take $g$ of raw second norm at most one vanishing off that event. For $t\ge 2L+2$, $L=\lceil (A+4)m\rceil$, the proof of PL (4) still bounds $\|R^u T_{1_E} R^u\|\le e^{-\beta^{1-3\eta/2}}$ by placing the **whole box** in a $2L$ cell, using the spare time before and after. It was only (3) of PL that used the zero thickness. Thus
$$
  \langle a,R^t a\rangle
      \le\left(e^{-\beta^{1-3\eta/2}/2}+\sqrt{2b/(t+1)}\right)^2 .    \tag{4}
$$
In particular even full-volume extreme events lose their pairing when $t/m$ diverges in this window. At fixed aspect (4) leaves a nonvanishing allowance. Spectral interpolation of $C/T$ at time $Tm$ back to time $m$ gives $(C/T)^{1/T}$, which tends to one.

To see the issue with a pure insertion argument, use a stationary two-state row chain outside Wilson. Give state 1 mass $p$, keep the state with probability $\rho^{1/b}$ per step, else redraw, with $0<\rho<1$ fixed. The event $E$ that the row starts at 1 and ends at 0 after $b$ steps has mass $p w$, $w=(1-\rho)(1-p)$. Its insertion is the single matrix entry $w$ from 1 to 0 in row-function convention. The norm is $w\sqrt{p/(1-p)}\to0$, with or without additional buffers. Yet for $g=1_E/\sqrt{pw}$,
$$
    E[g\mid X_0]=\sqrt{w/p}\,1_{\{X_0=1\}},\qquad
    \langle a,R^b a\rangle=w(p+(1-p)\rho)\to(1-\rho)\rho .
$$
The indicator of the starting row itself exposes the label in this example. It fails PL's plane bound. This counterexample concerns the inference from the one small insertion norm at fixed aspect, and cannot refute the Wilson claim.

At a physical crossing the full record has width of order $m$ and the control of MI on its entire insertion is missing as well. Neither (1) nor (4) permits decomposing an arbitrary event into a sum of subbox tests with bounded total cost. The strict CR60 test for the full record, existence of the crossing, physical heat bounds and continuum construction remain open.
