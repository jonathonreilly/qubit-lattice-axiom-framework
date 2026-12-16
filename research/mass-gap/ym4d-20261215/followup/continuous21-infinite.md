# Infinite spatial-lattice continuous-time cylinder reconstruction in the small interval

16 December 2026, r21 OpenAI Codex continuous-transfer worker, same-lineage working argument. This uses [continuous21](continuous21.md) (CT21) and [continuous21-hamiltonian](continuous21-hamiltonian.md) (CH21), with their exact anisotropic intervals. It constructs an infinite **spatial lattice, continuous time** positive Euclidean cylinder law in the limit of even periodic spatial boxes, and a nontrivial OS cylinder sector with unique vacuum and spectral gap. This is not a spatial continuum, not an isotropic weak-coupling matching theorem, and not a uniqueness theorem among arbitrary infinite-volume boundary conditions or operator sectors.

## CI21.1: source insertion on the exact independent base

Work with the fixed-cutoff anisotropic path measure of CT21.3 at time period \(mL\). The independent base includes every endpoint and bridge seed. Let \(O\) be any bounded complex function of a finite set of those independent variables; the intended examples are products of bounded continuous functions of finitely many link coordinates at prescribed microscopic times. In this case each link-time coordinate reads at most three base variables (its block's two endpoints and one seed). Write \(J\) for the set of factor indices which use any variable read by \(O\); its size is at most ten times the number of such variables. In particular that size is independent of the block length \(L\) if the list of link-time coordinates is fixed. Write
\[
 Z_O(z)=\mathbb E_{\rm base}O\prod_{i\in I}(1+z f_i),\qquad
 Z(z)=Z_I(z),\quad E_O(z)=Z_O(z)/Z(z).
\]
All constants and factors are as in CT21.3--5, and the zero-free result applies for \(|z|\le2\).

For each selected support of factors, take \(B\) to be the union of precisely those graph connected components that meet \(J\). Remaining components have disjoint base variables from both \(O\) and \(B\); their indices are outside \(J\cup\mathcal N[B]\). Conversely each such remaining selection appended to \(B\) yields the unique original selection. Hence the numerator has the exact expansion
\[
 Z_O(z)=\sum_{\substack{B\subset I:\\
                {\rm each\ component\ of}\ B\ {\rm meets}\ J}}
 z^{|B|}\,\mathbb E_{\rm base}\big[O\prod_{i\in B} f_i\big]\,
 Z_{I\setminus(J\cup\mathcal N[B])}(z).
 \tag{CI21.1}
\]
The empty \(B\) term is \((\mathbb E_{\rm base}O)Z_{I\setminus J}\). By CT21.4 the deletion ratio differs from 1 not only by at most \(\delta=1/(2D)\), but by the actual numerical summation bound
\[
 q=\frac{2e\epsilon_0}{1-2e\epsilon_0 D^2}<\delta.
\]
Indeed the proof used the weaker \(\delta\) in its induction, and concluded this stronger bound simultaneously for all subdomains. Hence the quotient of the smaller partition by \(Z_I\) in CI21.1 is bounded in modulus by \((1-q)^{-|J|}e^{|B|}\). The sum over nonempty connected supports containing a specified root, weighted by \((2e\epsilon_0)^{|C|}\), is at most \(q\), by precisely the rooted count in CT21.4. Each component of \(B\) has a distinct representative root in \(J\) (choose an arbitrary fixed index order). Relax all compatibility constraints to obtain total weight at most \((1+q)^{|J|}\), including empty \(B\). Thus
\[
 |E_O(z)|\le\|O\|_\infty \left(\frac{1+q}{1-q}\right)^{|J|}=:C_J\|O\|_\infty,\qquad |z|\le2.
 \tag{CI21.2}
\]
Moreover the \(B=\varnothing\) quotient differs from 1 by at most \((1-q)^{-|J|}-1\), by telescoping products of inverses of deletion ratios. The nonempty \(B\) sum costs at most \((1-q)^{-|J|}[(1+q)^{|J|}-1]\|O\|_\infty\). Therefore
\[
 |E_O(z)-\mathbb E_{\rm base}O|\le (C_J-1)\|O\|_\infty .
 \tag{CI21.3}
\]
These bounds are complex analytic source estimates on the actual reweighted measure. They require neither independence of the actual interacting law nor a new smallness condition depending on the support of \(O\); only \(C_J\) depends on that finite support.

## CI21.2: uniform spatial and temporal finite-size cancellation

Introduce formal separate variables \(z_i\) and one source \(w\) multiplying \(O\) with factor \(1+w O\). The derivative at \(w=0\) of the formal log partition is \(E_O(\{z_i\})\). A monomial with positive degree in \(w\) and a factor support disconnected from the source in the extended dependency graph has coefficient zero, by the same setting-to-zero and factorization argument as CT21.5. A coefficient of total degree \(k\) in \(z_i\), linear in \(w\), thus reads only factors at graph distance at most \(k\) of the fixed source neighbors \(J\). Repeated factor indices are allowed and cost their full multiplicities. Identical rooted neighborhoods, with identical base moments, produce exactly identical coefficients. From CI21.2 and Cauchy, if the local neighborhoods of two periodic geometries agree through degree \(k_0-1\), then
\[
 |E_O(1)-E'_O(1)|
 \le 4 C_J\|O\|_\infty\, 2^{-k_0}.
 \tag{CI21.4}
\]
This is actual finite-period expectation, not the expansion around an interacting Gibbs law assumed independent. More explicitly the individual tail is bounded by \(C_J\|O\|\sum_{k\ge k_0}2^{-k}\), giving the factor four.

For a fixed finite collection of spatial links in a coordinate cube of radius \(R\) centered away from the periodic seam, every edge in the factor dependency graph changes spatial coordinate by at most two and coarse time by at most one. The \(k\)-neighborhood of \(J\), including all variables used there, therefore lies in a spatial cube of radius \(R+2k+4\). For two spatial even sides \(n,n'\) this neighborhood is identical without aliasing if \(R+2k+4<\min(n,n')/2\); one can use any smaller integer \(k_0\) satisfying the inequality. Time labels of a fixed bounded list of rescaled times \(s_a\) in microscopic slices \(\lfloor\beta s_a\rfloor\) are in a bounded block range because \(L\ge A\beta\). For common \(\beta,L\), they use exactly the same relative position inside each block in both geometries. Choose common time period \(mL\) large enough that these finite time labels and their \(k_0\)-neighborhood do not alias. This is possible for every \(k_0\) above. Base measures, factors and moments on the identified neighborhoods are then literally identical. The constant \(C_J\) has a uniform upper bound from the fixed list length, independent of \(n,n',m,\beta\).

Send \(m\to\infty\) at each fixed \(n,n',\beta\). Strict positive compact transfer and its Perron limit imply convergence of the finite-circle expectations of local time-slice products to the actual stationary Perron expectation: with ordered times, the complement arc is \(T_\beta^{mL-\text{span}}\), whose normalized powers tend in trace norm to its rank-one top projection by summability of the trace eigenvalues. Inserting bounded multiplication marks and fixed other powers justifies the limit. Thus for any product of bounded continuous local marks at finitely many times \(s_a\) the corresponding stationary expectations on the two boxes differ by the right side of CI21.4. In particular the bound holds for time-correlation products of gauge-invariant neutral marks, since the unique full Perron vector and their action belong to the restricted space.

Now send \(\beta\to\infty\) at each fixed spatial box separately, using the same \(\kappa\) and the anisotropic choices of CH21.1. Each lag of the rounded microscopic times divided by \(\beta\) tends to the actual time lag. For strictly separated times, CH21.2 and CH21.5 give norm convergence of each intervening normalized power to \(e^{-t(H-E_0)}\). Equal-time multiplication factors combine directly. The top projections converge in norm: choose a fixed positive rescaled power, use CH21.2 and the isolated limiting simple top (CH21.6), and the standard isolated spectral projection by a resolvent contour. Therefore the finite product expectation converges to the Hamiltonian stationary Euclidean reading
\[
 \langle\Omega_n, O_1 e^{-(s_2-s_1)(H_n-E_{0,n})}O_2
      \cdots e^{-(s_a-s_{a-1})(H_n-E_{0,n})} O_a\Omega_n\rangle .
 \tag{CI21.5}
\]
No uniformity in the convergence at this fixed-cutoff step is asserted or needed. CI21.4 was independent of \(\beta\), and so holds after these limits. It implies Cauchy convergence as \(n,n'\to\infty\) for each fixed product. The bound is uniform in times in a compact interval because the source size bound depends only on the number of link-time coordinates and one can choose the temporal probe arbitrarily long. As CI21.5 is continuous in all its times (use strong continuity, combining coalescing multiplication marks), the limit of these products is continuous as well, uniformly approximated by finite spatial-box functions on compact time sets. This handles shifts by every real time and the strong-continuity question below.

Positivity and consistency of the limiting cylinder distributions follow from the finite-cutoff positive path measure and convergence of products of continuous local coordinate functions; linear combinations of products are dense in continuous functions on any finite product of compact group coordinate spaces. Riesz representation gives the finite-coordinate probability measures, and Kolmogorov consistency gives at least the cylinder measure on the product index space (countable rational times suffice; the moment functions have the stated continuous extension to all real times). No claim of continuous sample paths at infinite volume is needed. Translation invariance and time stationarity pass from the periodic stationary laws. This is a thermodynamic construction at fixed spatial lattice spacing in the anisotropic interval, not a construction with variable spatial resolution.

## CI21.3: reflection-positive cylinder sector and nontriviality

Use the pre-Hilbert space of finite linear combinations of products \(F\) of bounded continuous gauge-invariant neutral spatial multiplication marks at nonnegative times. The reflection form of the limit cylinder law is \(\langle F,G\rangle=\mu(\overline{\Theta F}G)\), where \(\Theta\) reverses the signs of times. It is positive: at finite spatial box it is the inner product of the corresponding vectors \(\psi_{F,n}\) from CI21.5. For a product at times \(0\le s_1\le\cdots\le s_a\), the vector is \(e^{-s_1 H'_n}O_1e^{-(s_2-s_1)H'_n}O_2\cdots O_a\Omega_n\), with \(H'_n=H_n-E_{0,n}\). Reverse the first product and take adjoints to check the reflected moment; extend linearly. Pass these finite forms to the limit by CI21.4--5. Quotient the null space and complete.

Time translation by \(s\ge0\) on these vectors at finite cutoff is \(e^{-sH'_n}\); hence it is a symmetric positive contraction in the limit and descends to the quotient. It obeys the semigroup law by time shift. The continuity of the limiting product moments established above gives \(\|T_sF-F\|^2\to0\) as \(s\downarrow0\) for each cylinder \(F\), and contractivity extends this to strong continuity on the completion. Therefore it is a selfadjoint contraction semigroup \(e^{-sH_{\rm OS}}\) with \(H_{\rm OS}\ge0\). The constant vector \(1=\Omega\) has norm one and is invariant. At finite cutoff, CH21.6 gives uniform gap \(g=(\log2)/(2A)\) above the unique vacuum on this sector. For each \(F\),
\[
 \|T_s(F-\mu(F)1)\|^2
         \le e^{-2gs}\|F-\mu(F)1\|^2
\]
by passing the finite-cutoff inequality (centering by its own finite expectation, which converges). Thus the orthogonal complement of \(1\) in this OS completion has spectral lower edge at least \(g\), and the invariant vacuum is unique **on this generated cylinder sector**. No conclusion about charged, boundary, nonlocal or other infinite-volume sectors not obtained by these marks is asserted.

The complement is nonzero. At time zero, take \(O\) to be the fundamental SU(2) trace of one elementary spatial plaquette (flat-sign neutral), or the degree-two even character of that plaquette for SO(3). Its independent-base law is that of a character under one Haar group variable, since the four endpoint links at time zero are independent with probability Haar and the product of independent Haar group elements remains Haar. Thus \(\mathbb E_{\rm base}O=0\), \(\mathbb E_{\rm base}|O|^2=1\), and \(\|O\|_\infty\le3\). The source reads four base endpoints, so \(|J|\le40\). With \(q\) above, \(b=((1+q)/(1-q))^{40}-1<10^{-3}\). CI21.3 bounds the magnitude of the actual mean by \(3b\) and the difference of its second moment from 1 by \(9b\), uniformly in box, \(\beta\), and period. Pass first to the stationary, then continuous-time, then spatial volume limits. The variance is at least \(1-9b-9b^2>0\), the squared OS norm of the centered equal-time cylinder. This proves nontriviality and uniqueness/gap within the constructed infinite lattice observable sector, with no local-witness matching assumption.

## Controls and remaining obligations

The wrapping-bit control of CT21 has source \(x_0x_r\): its numerator has contributions from the two arcs, and extending a local coefficient comparison beyond a torus-wrapping distance is false. The exactly computed two-track seed model and bit-chain controls in [continuous21](continuous21.py) address the base-versus-actual measure distinction. A massless even oscillator fails the uniform energy premise used in transferring the centered semigroup inequality; continuity and reflection positivity alone would permit a gapless limit. The [finite diagnostic](continuous21-infinite.py) checks the small source constants, exact source expectation on a weighted bit circle, cancellation before wrapping and failure after wrapping, and the centered contraction versus massless limit. Same-lineage only; no independent or formal proof certification.

OpenAI and Alpöge source methods remain separate, with exact reading pins/mirror caveats in the prior records and [continuous21](continuous21.md). The new source cancellation is an explicitly rooted, weighted finite-period calculation and the genuine Perron limit is taken first. It is not arithmetic tensor comparison or theta lifting. Independent base seeds do not turn actual interacting path observations into independent replications. The same local construction does not control arbitrary boundary conditions; its gap and unique vacuum refer to this generated neutral cylinder law (not the full general-group theory). The interval has bounded bare anisotropy product as explicitly demonstrated in CH21; it cannot be treated as the requested matched isotropic spatial continuum. Next: a different reference/renormalization mechanism that yields comparable local coefficient and temporal wrapping costs while spatial stiffness increases toward the isotropic weak-coupling point, or an independent nontrivial spatial continuum construction with a rigorously controlled lower edge.
