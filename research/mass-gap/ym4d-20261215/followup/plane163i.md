# PL163i. Arbitrary second norms and all probabilities on a dense coordinate plane

22 December 2026 UTC. OpenAI Codex. Working argument from [MI163i](middle163i.md), [RT163i](return163i.md), [VS139 §2](slabs139.md) and the axial and swap reflection assumptions of [MA57 §1](match57.md). These include [MA53 (2)](match53.md) for each ordered time and spatial pair, used for planes parallel to time. No independent verification. Use the same stationary four-dimensional Wilson SU(2) laws as there.

## 1. Which endpoint tests

Fix $0<\eta<1/40$. Use the reflected record setting of MA57 and [CR60](critic60.md). In a full endpoint record select **all tangential links of any one coordinate plane in a subbox**. This is a three-dimensional set of links. One axis coordinate is fixed, and the axis can be time or space. Take arbitrary gauge-invariant functions on these links. There is no bound on the raw amplitude, complexity or number of links beyond the indicated geometry. Write $K_t$ for the artificial transition of the **full record** reflected at time gap $t$, including all unobserved links. Then the following hold at every integer artificial lag $j\ge1$.

* At a scale $m$ as in MI §1 (in particular any growing last crossing), take subbox widths at most $A\beta^{1/2-\eta}$ and $t\ge b m$ for fixed $A,b>0$. Uniformly over centered plane readings of raw second norm at most one, for every $0<s<2\eta/5$,
$$
              0\le\langle f,K_t^j f\rangle\le C_s\beta^{-s}.        \tag{1}
$$
Thus every event there of ordinary probability $p>0$ has conditional return bounded by $p+C_s\beta^{-s}$, including the extreme tail. A unit eigenvector of the full transition at any centered eigenvalue $\ge q_*>0$ has conditional expectation on the plane of second norm $\le (C_s\beta^{-s}/q_*)^{1/2}$. The same holds for unit vectors in that spectral band.
* At $m\to\infty$, $m\le\beta^{1/2-\eta}$ take widths $\le Am$ and $t\ge b m$. For every plane event of mass $p>0$ the conditional return satisfies
$$
          \frac{\langle 1_E,K_t^j1_E\rangle}{p}
                 \le C p^\delta+C\exp(-c m)             \tag{2}
$$
for fixed $c,\delta>0$. In particular the small-event coefficient vanishes for these readings at **all** rarities. Arbitrary unit readings supported on plane events of vanishing probability have vanishing pairing if the readings themselves are on that plane. The full-volume assertion of RT (2) at these widths has a probability floor.

Use the form order $0\le K_t^j\le K_t$, which does not require the plane subspace to be preserved. The band assertion follows by duality with centered plane readings and the spectral inequality $q_*1_{[q_*,1]}(K_t)\le K_t$ on the centered space. For events in (1) apply the centered estimate to $(1_E-p)/\sqrt p$ and add $p$. It remains to bound $j=1$. By moving the box to time zero and using monotonicity we may omit unused time clearance at the front of the record.

## 2. Why zero thickness helps

First take the plane normal to the transfer axis. For a tangential event $E$ on its initial row let $P_E[g]=[1_E g]$. This is an orthogonal projection in the reflected Hilbert space. Multiplication is symmetric on representatives by reflection fixing these links and is idempotent, hence contractive by Cauchy, also on null vectors. The map of a raw word on this row into that Hilbert space is isometric. Consequently for a unit reading $f$ supported there on $E$,
$$
                 \|R^u[f]\|^2\le\|R^u P_E R^u\| .                    \tag{3}
$$
Indeed the right side is the squared norm of $R^u P_E$. This uses positivity of the projection, a property absent for general observations through a time slab.

In the first regime (3) is bounded by $p+C_{s'}\beta^{-s'}$ for $u\ge b m/3$ and any $s'<2\eta/5$ by MI (1). Place the row in the middle of its slab, taking the padding from the two buffers. For a centered raw unit $f$ on the whole disk, clip by retaining $f1_{\{|f|\le H\}}$. Its reflected vector after $R^u$ differs from its mean times the vacuum by at most $C H\beta^{-s'}$, by applying MI (1) to the normalized bounded part with the vacuum on the other side. Its mean is at most $1/H$ by centering and the raw second norm. On the discarded part apply (3) with $p\le H^{-2}$. Taking $H=\beta^{s'/2}$ gives
$$
                          \|R^u[f]\|^2\le C_{s'}\beta^{-s'} .
$$
This proves (1) in the normal case by taking $u=\lfloor t/2\rfloor$ and using positivity.

For the second regime it suffices to take $\beta^{1/5}\le m\le\beta^{1/2-\eta}$, since below this [SR161i §1](return161i.md) applies for all probabilities. For $p\ge e^{-\beta^{1-\eta}}$ take RT (2). For $p<e^{-\beta^{1-\eta}}$ we claim
$$
                \|R^u P_E R^u\|\le \exp(-\beta^{1-3\eta/2})
                    \qquad (u\ge L),\qquad L=\lceil (A+4)m\rceil . \tag{4}
$$
Use a grid of step $2L$ in the proof of MI (4), putting the event on the central plane. Choose the comparison side $M=2L K'$ with $K'$ dyadic of order $(\log\beta)^6$, large enough to hold a single occupied patch with logarithmic cell padding. Specifically take $K$ least dyadic at least $J=\log\beta$, $K'/K$ least dyadic at least $10 J^5$, $\ell=2L K'/K$. Use LC with $n=2L$ and $\ell$ as just given. Replacing its ceiling by a length between $10J^5 n$ and $20J^5 n$ leaves all estimates unchanged. Translate the patch to the position of one selected mark on the torus. The $K'^4$-mark intersection there has probability at most the **single** mark probability, bounded by $C\nu(E)^{9/10}+e^{-\beta^{1-\eta/2}}$ by LC with smaller margin. By RT (1) on the same padding $\nu(E)\le C p^{9/10}+e^{-\beta^{1-\eta/2}}$. The $K'^4$th root and pressure price $e^{CJ/K'^4}$ preserve the asserted exponent. This proves (4) at $u=L$ and hence beyond. No independence of adjacent cells of width $2L$ is used. For $u<L$ use log convexity of $\|R^u[f]\|^2$ in $u$, interpolating with the raw bound one. This covers (2) in the normal case, with room in the power.

## 3. Turn the plane

Let the plane have normal $i$ spatial relative to time 0. For the same raw reading $f$ write
$$
   F_t(k)=\langle[f],R^t V_i^k [f]\rangle
           =\int_{E<\infty} e^{-t E}e^{ikp_i}\,d\nu_f(E,p_i)
                    \qquad(t>0)
$$
using time reflection on the left reading. The measure has mass at most one and $p_i$ is the principal momentum angle. The right side continues to real $k$. MA53 (2) gives $|p_i|\le C E$ for every finite energy, using the trivial bound $\pi$ for $E\ge1$. Thus
$$
                |F_t^{(r)}(k)|\le (C r/t)^r\qquad (r\ge1) .         \tag{5}
$$
At positive integer $k$ use transfer in direction $i$ instead. The two readings, one translated and time-reflected, now lie on two single rows perpendicular to $i$ at distance $k$. Neither is reversed by $i$-reflection on its own plane. The widths of each separately are unchanged, as are the probabilities and raw norms. Therefore
$$
 |F_t(k)|\le
     \|R_i^{\lfloor k/2\rfloor}[f_{\rm left}]_i\|\,
     \|R_i^{\lfloor k/2\rfloor}[f_{\rm right}]_i\|                  \tag{6}
$$
by reflection Cauchy and contraction, independently of the tangential displacement. The normal estimates of §2 apply to both. We explain how to get back to $k=0$. Using (6) at a single fixed fraction of $t$ would leave a fixed displacement error.

In the first regime choose $s<s'<2\eta/5$ and let $d>0$ be small enough that $s'<2(\eta-d)/5$. We need the normal estimate at scale $m'=\lceil m\beta^{-d}\rceil$. The premise $m'\ge\beta^{1/2-e}$ for every $e>0$ may fail. Instead in MI §2 choose $a,h$ with $s'<2a$, $a<h$, $4a+h<\eta-d$. The proof of MI §4 needs only that $N\ell/m'$ decays with a fixed power, which now follows from the original premise for $m$. All estimates of MI §§2–3 are unchanged with box size $\beta^{1/2-\eta}$. This proves the normal estimate at buffers comparable to $m'$ directly. Take a fixed integer $r>s/d$ and interpolate at the $r$ nodes $k=j m'$, $1\le j\le r$. All node values have modulus $\le C\beta^{-s'}$ by (6). The weights at zero are fixed, and the error is $O_r((m'/t)^r)$ by (5) and the divided-difference bound. This proves (1).

For the extreme probabilities of the second regime use (6) at $k\ge 2L$ with (4). Fix $t_0=\lceil Tm\rceil$ with $T$ sufficiently large depending on $A,b$. Write $S=\beta^{1-3\eta/2}$. The interval of displacements comparable to $L$ has only $O(L)$ integer nodes. We retain an exponential in $L$ here, even though the bound at each node is $e^{-S}$. Take $r=L$ nodes $k=2L,\ldots,3L-1$. The sum of absolute Lagrange weights at zero is at most $C^L$ by the factorial formula. The error by (5) is at most $2(3C L^2/t_0)^L/L!\le 2(C' L/t_0)^L$ using real and imaginary parts. Taking $T$ large gives $|F_{t_0}(0)|\le e^{-c L}$ since $S/L\to\infty$. Interpolation in time with the raw bound at zero gives $\langle f,K_t f\rangle\le C e^{-c_b m}$ for $t\ge bm$. This is the extreme-tail estimate used for tilted planes.

For the remaining assertion on rare supports apply the double layer integral in CR60 §2 to functions of the plane. Every level set is again a plane event. For a unit reading supported there on probability $p$, take $z=\min(1,C p^\delta+C e^{-c m})$. The joint tail bound $\min(F(t),z\sqrt{F(t)F(u)})$ for $0<u<t$ in CR's notation gives the pairing upper $z(1-\log z)$, tending to zero. This argument uses only the compression of the one-step form, followed by the full form order on iterates.

## 4. Limitation

For a positive-width record the insertion of an event is generally neither a projection nor symmetric in its two boundary rows. Even the two-state stationary chain with independent fair rows has the insertion of the first-row event equal to a diagonal projection times the averaging matrix. Its square is half itself. In particular (3) has no direct extension by interpreting this insertion as a projection. A cubical separator contains several different faces. A bound for the conditional expectation on each face separately does not control the conditional expectation on the joint array, as in the last test of [the controls](check163i.py). Neither the unrestricted CR60 estimate nor the existence of a continuum gap follows.
