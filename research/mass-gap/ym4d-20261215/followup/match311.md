# FM311. Scalar Wilson pairs at fixed physical separations recover a nonstatic signed column

31 December 2026 UTC. Conditional on [UV235 §§1–3](outside235.md), [SF309 §§1–3](six309.md) and [TC310 §6](twocut310.md), with their enlarged lists and unselected stationary Wilson SU(2) law. Same-family working proof with [finite algebra tests](match311.py). No empirical input or independent verification.

## 1. The fixed-distance test

Keep the same logarithmic tuning, probability Haar, isotropic four-dimensional cost $\beta(1-\operatorname{Tr}U_p/2)$ and positive-time completion. Use stationary time with both spatial halves, time links integrated and the true Perron divisor, then the local spatial limit at fixed cutoff, then the common depth subsequence. Use **physical** time throughout. Let $S,D$ be the equal and signed six-face marks in TC310 §6, with spatial center zero. Thus $S=\sum_A Y_A/\sqrt6$ and $D=\sum_A(-1)^{1_{0\in A}}Y_A/\sqrt6$ in terms of the normalized SF309 face readings. Put
$$
 \delta=1/j,\quad \ell=\ell_j,\quad b=\ell(1-\delta)/2,\quad u=\ell\delta,
 \quad Q(t,v)=[S(t)S(t+v)-\mathbb E S(t)S(t+v)] .
$$
Use a common time radius $r\le u/8$ and deterministic sup bound $B\ge j^4$ for both marks at the fixed stage. Enforce this radius when choosing $k_j$ in UV235, for example $k_j\ge16j(d_j+2)$. Here $d_j$ denotes its support bound. Enlarge the scale delay further to $m_{i_j}\ge j^6 k_j(1+\log B)$, possible because the sup bound from UV235 and SF309 is known after choosing $k_j$ and before choosing the run. Thus $\log B=o(1/\ell)$. This last request is used for the long translation, cost and comparison controls below.

Fix a physical time $a>0$, independent of $j$. Write $\Delta=1-e^{-aH}$, $g=\min(b-r,u-2r)$ and for large $j$ take
$$
 d=\left\lceil {a\log(4B^2j^4)\over g\log(4/3)}\right\rceil,\qquad
 p_d(x)=x^d\sum_{k=0}^{d-1}{d+k-1\choose k}(1-x)^k
        =\sum_{l=d}^{2d-1}c_l x^l,\qquad h=a/d .
$$
Define two vectors using only distances bounded away from zero,
$$
 W=\delta^4\Delta\sum_{l,m}c_lc_m Q(b+lh,u+mh),\qquad
 Z=\Delta\sum_l c_l[D(\ell/2+lh)] .
$$
Expanding $\Delta$ translates a whole positive-time word by another $a$. Every insertion is at least $a$ from the plane and the two on one side are separated by at least $a$. They all lie before $6a$ for large $j$. On the common matched subspace,
$$
 \|W-\tfrac23 Z\|=O(j^{-2}),\qquad
 \|Z\|\longrightarrow1,\qquad
 \|Z-[D(\ell/2)]\|\le j^{-4}.                                \tag{1}
$$
In particular $\langle Z,W\rangle\to2/3$. The connected scalar four-point function also gives
$$
 \delta^8\sum_{l,m,l',m'}c_lc_mc_{l'}c_{m'}
       \Delta_t\Delta_{t'}\kappa_4(t,v;t',v')\longrightarrow4/9 .      \tag{2}
$$
Here the four times are $-t-v,-t,t',t'+v'$, each $\Delta_t$ subtracts the value at $t+a$ and the arguments after differencing are $t=b+lh,v=u+mh,t'=b+l'h,v'=u+m'h$. Thus at every sufficiently large **fixed** stage one of these fixed-distance double differences has magnitude at least $1/(4\delta^8 8^{4d})$. Time-independent contributions disappear. This is a signal on the unselected matched scalar family. No bare or native stress tensor has been identified.

## 2. Two separate delays with the same polynomial

For $0\le x\le1$, $p_d(x)$ is the probability of at least $d$ successes in $2d-1$ independent Bernoulli trials, by stopping at the $d$th success. Thus $0\le p_d\le1$, $p_d(1)=1$ and $\sum |c_l|\le8^d$ by expanding and using $\sum_{k<d}{d+k-1\choose k}={2d-1\choose d}$. At $x\ge3/4$ the failure probability is at most $3^{d-1}(1-2x/3)^{2d-1}\le(3/4)^d$ by the generating function at $1/3$. At $x<3/4$ use $x^{g/h}\le(3/4)^{g/h}$. For $g\le a$ this gives
$$
       \sup_{E\ge0} e^{-g E}|1-p_d(e^{-h E})|
           \le(3/4)^{gd/a}\le (4B^2j^4)^{-1}.                        \tag{3}
$$

At fixed cutoff work first on finite stationary cylinders. In stationary row coordinates a marked slab has operator $M$ with matrix elements $\mathbb E[\overline{f(X_0)}S\,z(X_{2r})]$ against endpoint functions $f,z$ at the two ends of its support slab. Its norm is at most $B$ by stationarity and Cauchy. For the uncentered pair the row vector is
$$
       R_{b-r} M R_{u-2r} M1
$$
where $R_s$ is the ordinary normalized transfer over physical length $s$. This follows by conditioning on the full rows including the two slab boundaries. Use integer mesh lengths, rounding the increment $h$ once and taking multiples, with rounded support margins tending to the stated ones. The sum with $c_l c_m$ inserts $p_d(R_h)$ in **both** gaps. Each is a contraction. Telescoping one at a time costs at most $2B^2$ times (3) in norm, up to a vanishing rounding error. Indeed the same estimate applies to cutoff powers with the actual ratio of integer gap to increment, including a zero transfer eigenvalue. There is no commutation of $M$ and the transfer. Centering is orthogonal subtraction of the constant vector and $\Delta$ is a contraction. For the single signed mark there is just one gap and one factor $B$.

At fixed cutoff the cylinder inequalities pass to local limits in the finite reflected Grams, using the fixed infinite-law constants for the marks and subtracting each pair mean. All lists here are finite at fixed $j$. UV235 §3 gives convergence of strictly ordered point words with these translations by the buffered approximation. Rounding $a$ as $d$ increments has the same limit. Thus
$$
 \|W-\delta^4\Delta Q(b,u)\|\le j^{-4}.
$$
The single-mark estimate gives $\|Z-\Delta V\|\le1/(4Bj^4)$ for $V=[D(\ell/2)]$. TC310 (6) gives the first estimate in (1). In fact **discarding the full zero-energy component costs little on this column**. Put $L=\lfloor\min(j^6,2a/\ell)\rfloor\ge c_a j^6$ by the scale delay. From the actual moments before inversion in SF309 §3,
$$
 \|e^{-aH}V\|^2\le \langle V,e^{-L\ell H}V\rangle
       =(1+L)^{-8}+O(16^{-j^6})=O_a(j^{-48}).
$$
This proves the remaining assertions in (1), using $\|V\|\to1$. It does not rule out other zero-energy directions.

## 3. Subtract all disconnected contractions

In $\|W\|^2$ the pairing on each individual side cancels by centering. For the remaining two pairings write $C(s)=\mathbb E S(0)S(s)$. At separations $s\ge2b$ it is the Laplace transform at $s-2b$ of the positive energy measure on $[S(b)]$ by time evenness. Its mass $C(2b)$ is bounded by the enlarged TC310 list. Before inserting coefficients the two products are
$$
 C(t+t')C(t+t'+v+v'),\qquad C(t+t'+v)C(t+t'+v').
$$
Use independent integration variables $E,F$ for the two factors and write $p(E)=p_d(e^{-h E})$. After summation and differencing the common multiplier is
$$
 (1-e^{-a(E+F)})^2p(E+F)^2 .
$$
The two further multipliers are $e^{-2uF}p(F)^2$ and $e^{-u(E+F)}p(E)p(F)$, respectively. All lie in $[0,1]$. Consequently the two subtractions together cost at most $2\delta^8 C(2b)^2$. This proves (2) from (1) even though bounding the coefficients absolutely first could lose the entire signal.

### A common tuple independent of the stage

There is even a dense set of **single physical tuples** $(t,v,t',v')\in(a,3a)^4$ at which both
$$
 \Delta_t\Delta_{t'}\kappa_4(t,v;t',v'),\qquad
 \Delta_t\Delta_{t'}\mathbb E[S(-t-v)S(-t)D(t')]
$$
are nonzero simultaneously at **every** sufficiently large stage. There is no claimed uniform lower at such a tuple.

Indeed both are real analytic on that box separately for each fixed large $j$. To justify this without assuming analytic continuum fields, on the finite stationary cylinders use the ordered slabs as in §2. Each empty gap of physical length $z$ is represented by the power $R^{m_N z}$ of the one-step normalized transfer, now for complex $z$ with positive real part, assigning zero at the zero eigenvalue. All gaps are affine in the four coordinates after subtracting the two support radii and possibly adding $a$. Products of expectations are treated termwise. These functions are holomorphic and locally uniformly bounded by constants depending on $B$ alone on the tube with real parts in the box. Indeed the powers are contractions there and their first derivatives in $z$ cost at most $1/(e\operatorname{Re}z)$ by spectral calculus. Thus on compact real subboxes replacing rounded gaps by these powers costs $o(1)$ as $N$ grows, uniformly in cylinder size. Choose the spatial cylinders sufficiently large at each depth for an increasing finite list dense in the real box, after taking stationary time. The usual Cauchy estimates and diagonal compactness give a locally uniform holomorphic subsequential limit. It agrees with the prescribed real moments on the dense list and hence everywhere by the buffered continuity of UV235 §3. This argument leaves the chosen real matched law unchanged.

Equations (1)–(2) exhibit a nonzero value for each function at each sufficiently large $j$, since the grid arguments lie inside the box and $D$ is centered. Each nonvanishing set is therefore open dense, by uniqueness of real analytic continuation on this connected box. Their countable intersection is dense by the nested closed ball argument. This use of analytic continuation concerns only time gaps with strictly ordered disjoint supports.

## 4. What can cross to a candidate theory

The fixed-distance scalar pairs alone approximate $V$ by $3W/2$ with norm error $O(j^{-2})$. On $I=[1,2]$ for $\ell H$ this includes a projected norm bounded below independently of $j$ by SF309. For a candidate translation-invariant closed field space in the **same** Hilbert space, a sufficient test is that every double-time placement of $Q$ used in $W$, including its translate by $a$, has distance at most $\eta_j$ to that space. The extra error for $3W/2$ is at most $3\delta^4 8^{2d}\eta_j$. This can be tested by mixed reflected Grams at fixed distances, with no assumption that the candidate span is well conditioned. It only tests overlap with this column.

An exponential cost is intrinsic to this displacement. A centered pair column starting at time at least $a$ has projected norm on $I$ at most $B^2 e^{-(a-r)/\ell}$ by the empty initial gap and raw contraction at the near face. Thus any combination of such columns retaining a fixed positive norm there needs absolute coefficient sum at least $c B^{-2}e^{(a-r)/\ell}$. One cannot pass from qualitative accuracy as $j$ grows to identification by (1).

A centered Gaussian scalar hierarchy fails (2). But the time-axis Wick controls of TC310 pass (1)–(2), even with a changed bottom of the one-leg energy measure. To see this directly, take eighteen independent centered squares with the face signs of TC310, replacing each signed edge at physical separation $s$ by
$$
 \sigma_A\ell^4 s^{-4} e^{-\mu s}
    =\sigma_A \ell^4\int_0^\infty y^3 e^{-s(y+\mu)}dy/6,
                  \qquad \mu\ge0\text{ fixed}.
$$
These are separated moment controls only. At $\mu=0$ they give the massless free curvature calculation. After centering, in each Gram of the short pair and single column every pairing crosses the plane and uses at most one internal edge per pair. Each internal $\delta^{-4}$ is paid by the pair's $\delta^4$. All other factors are bounded in absolute integral. The edge modification then costs $O(\mu\ell)$ in the Grams, so to compare even the $O(j^{-4})$ squared error in (1) we use $\ell\le j^{-6}$ from the scale delay. Every translated empty gap contributes $p_d$ evaluated at the exponential of minus $h$ times the sum of energies crossing it. For an empty cut with no edges this is one. Otherwise spend half the gap on (3), with $g$ replaced by $g/2$, losing at most $O(B^{-1}j^{-2})$ per insertion in the Grams. The other half leaves the same absolute integral bounds up to a constant. Here $B\ge j^4$ makes this $O(j^{-6})$. A translation by $a$ across the plane costs $O((\ell/a)^4)$ from at least one crossing edge. For the final single-column error in (1) use (3) on the gap from $\ell/4$ to $\ell/2$, since $g\le\ell/4$ and the norm at $\ell/4$ is at most $16$. The remaining translated norm at $a+\ell/2$ is $O_a(\ell^4)$. These estimates use the positive-time Wick space on the line. To see positivity, sort the pairings by internal contractions on each side. The remaining reflected legs form symmetric tensor inner products of the one-leg Laplace kernels after the time-reflection signs, with the positive density displayed above. Each square has two identical signs and is even under reflection. This shows why a scalar cumulant and the signed return alone do not select interaction or a low-energy threshold.

An independent frozen sign adjoined to the matched construction leaves every tested reading unchanged while adding a second orthogonal copy of the invariant space. Tiny positive spectator energies likewise escape. None of these controls asserts Wilson realizability.

**Decision.** Keep the mixed Gram of the signed reading and scalar pairs at fixed physical distances, including the differences in (1). Discard tests based only on pointwise small additive errors with no control of the extrapolation cost. Establishing a native interacting identification, totality, unselected simplicity and a physical lower edge still requires separate estimates.

**Sources.** Compared UV235 §3, SF309 §§2–4 and TC310 §6. Main code and open PR queries for Wilson Reeh Schlieder, Wilson positive-time analytic continuation and Wilson scalar time extrapolation returned no matches. M. R. R. Hoole, Arthur Jaffe and Christian D. Jäkel, [Quantization Domains, Theorems 1–2, especially (7)–(8)](https://arxiv.org/pdf/1304.6138v2#page=6), continue matrix elements from ordered open time strips after heat regularization. Their field and domain hypotheses are not invoked. Here the two independently delayed slab transfers give a finite polynomial comparison on the chosen Wilson family, including its cost.
