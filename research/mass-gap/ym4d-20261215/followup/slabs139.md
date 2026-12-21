# VS139. Local Wilson signs after the spatial limit

21 December 2026 UTC. Working argument, same family, independent checks open. Use [LS139 (2)](localsigns139.md) on ordinary tori and the phase assumptions below. The statements are local in infinite volume. There is no assumption that a projected heat test passes.

## 1. Joint moments in a reflected Gibbs law

At fixed $0<\beta<\infty$ take **any** translation-invariant Gibbs probability $\mu$ of ordinary pure isotropic four-dimensional SU(2) Wilson theory, probability Haar and cost $\beta h_p=\beta(1-\operatorname{ReTr}U_p/2)$ per face. Require symmetry and reflection positivity across integer coordinate hyperplanes on the closed halves for gauge-invariant cylinders. Use the usual positive time translation on the reflected completion as in [MA63 §1](match63.md), with adjacent-bond reflection positivity when needed for that positivity. These are inputs, for example on the eligible phases in [MP112 §1](match112.md). Neither ergodicity nor uniqueness is used.

For every finite set $F$ of distinct faces,
$$
   E_\mu\exp(u\beta H_F)\le (1-u)^{-2|F|},\qquad
   H_F=\sum_{p\in F}h_p,\qquad 0\le u<1 .                           \tag{1}
$$
Enclose $F$ strictly inside a fixed integer cube with at least two layers to spare. Reflect across one outer wall. For the positive exponential $G$ of the current sum, reflected Cauchy against one gives $(\mu G)^2\le\mu(G\,\Theta G)$. This doubles the side in that direction, keeping the copies disjoint. Double successively in all four axes, and repeat $j$ rounds. There are $16^j$ copies on a cube of side $2^j l$ for original side $l$. Compare the expectation there with the ordinary periodic law by conditioning its links in the Gibbs law. Index links by initial vertices of the enlarged cube with the top layer excluded. Changing the boundary to periodic alters only $O((2^j l)^3)$ face terms, each bounded by $2\beta$, also paying for the normalizer. Every repeated mark avoids the wrap. Thus the multiplicative cost is at most $\exp(C\beta(2^j l)^3)$, uniformly in exterior data. Apply LS139 (2) on the ordinary torus with $16^j|F|$ faces, take the $16^j$-th root and send $j$ to infinity. The comparison is taken at **fixed** $F,l,\beta$. No product approximation of the copies enters.

## 2. A bound on both ends of a slab

Let $[f]$ be the reflected vector of a bounded gauge-invariant future cylinder with links in the closed time half $[0,\infty)$, with $\langle[f],[g]\rangle=E_\mu[(\Theta\bar f)g]$. Here $\Theta$ acts on the geometry, reversing oriented links as needed. The positive one-step translation is $R$. For any bounded complex gauge-invariant $B$ on the closed slab $[0,b]$ of integer width $b\ge1$ and finite spatial support put
$$
       T_B[f]=[B\,\tau_b f],\qquad B^\leftarrow=\tau_b\Theta\bar B .
$$
This definition permits readings on both cut rows and all intervening time links. Translation and reflection give $\langle[f],T_B[g]\rangle=\langle T_{B^\leftarrow}[f],[g]\rangle$ first on representatives. Therefore the shift with insertion sends null vectors to null vectors, and the analogous reversed shift does too. Products concatenate the insertions, with any common row variables **identified**. There is no conditional independence assumption on the cuts.

On the bounded cylinder domain set $P=T_{B^\leftarrow}T_B$ and $m_j=\langle[f],P^j[f]\rangle$. These are nonnegative, using a squared norm for even $j$ and one further $T_B$ in that norm for odd $j$. By symmetry and Cauchy, $m_j^2\le m_0 m_{2j}$. For powers of two $n$ this gives
$$
   \|T_B[f]\|^2=m_1\le m_0^{1-1/n} m_n^{1/n}.                       \tag{2}
$$
In the path integral $m_n$ has $2n$ alternating copies of $B^\leftarrow,B$ and endpoint factors $\Theta\bar f,\tau_{2nb} f$. Bounding the ends by $\|f\|_\infty^2$ and taking roots proves $\|T_B\|\le\|B\|_\infty$ on the entire completion. The bound on $f$ has disappeared. In particular $P$ now extends as $T_B^*T_B$. Positivity of the form of $T_B$ for a sub-event has never been assumed.

Suppose $|B|\le b_0 1_{\mathcal D}$ and
$$
     1_{\mathcal D}\le\sum_{F\in\mathcal W}1_{\{H_F\ge |F|\}},
$$
with finitely many nonempty witnesses, all their faces **off the two cut rows**, meaning no face lies wholly in a cut row. They may contain time links starting or ending on those rows. In the $2n$ slabs the witness face lists from different slabs are disjoint, including for the reversed copies. Sum over one choice in each and use (1) on the whole resulting set. For $\beta>1$ and $u=1-1/\beta$,
$$
 m_n\le\|f\|_\infty^2(b_0\rho)^{2n},\qquad
 \boxed{\quad \|T_B\|\le b_0\rho,\quad
 \rho=\sum_{F\in\mathcal W}(\beta^2 e^{1-\beta})^{|F|}.\quad}      \tag{3}
$$
If the stated witnesses hold only almost surely, use translation and reflection symmetry on the finitely many copies. A single positive crossing weight $B=e^{u\beta H_F}$, for time faces between rows zero and one, similarly gives $\|T_B\|\le(1-u)^{-2|F|}$ for any $0<u<1$.

There is also a weighted version. If $B=G1_{\mathcal D}$ with bounded $G$, apply ordinary Cauchy to the repeated integrand in (2), using the endpoint representatives $|f|$ on both sides of that Cauchy bound. The two squared integrals are the corresponding moments with $|G|^2$ and $1_{\mathcal D}$, respectively. After taking roots,
$$
                  \|T_B\|^2\le \|T_{|G|^2}\|\,\|T_{1_{\mathcal D}}\|.          \tag{4}
$$
The finite factor $\|[|f|]\|^2$ disappears in the roots. One cannot replace $\|T_{|G|^2}\|$ here by $E|G|^2$ from the vacuum matrix element alone.

## 3. A single four-dimensional decision per face

Take a rectangular nonperiodic box $Q$ with its vertices in $[2,b-2]$ in time. Use the adjoint links on $Q$ and one surrounding layer. Given measurable representative lifts, for each face in $Q$ take the four elementary three-cubes incident to it in **four** dimensions. Minimize the total effective cost on the union of their faces over correction bits of even parity on each of the four cubes. Retain only the central bit, rejecting a tie between its two possible values. The four cubes share only the central face. For a fixed central bit the remaining tests separate. On each cube use the individually preferred signs of its other five faces, correcting the parity if necessary at a least absolute half trace. This is a bounded computation regardless of the box size.

Check the assembled correction for even parity on every cube in $Q$. On success it is an exact binary two-cochain since the box is contractible. Choose any link primitive there and use it to correct the lifts. Two choices differ by a vertex sign gauge since the first cohomology also vanishes. This defines $\widehat B$ for any bounded gauge-invariant reading $B$ in $Q$, returning zero on rejection. Changes of representatives translate the correction bits by a coboundary and vertex rotations preserve the effective traces, so the reading is gauge invariant and uses only the adjoint data.

For a wrong central decision or a tie take an optimizer disagreeing there with the actual correction. The latter is feasible on the four cubes. The discrepancy includes one additional face on each cube. The sum of actual costs on all disagreements is at least their number by comparing the two objectives, as changed costs add to two. Thus **some five** among these at most 21 faces have sum at least five. If all central decisions are correct the assembled correction passes and the gauge-invariant reading agrees. Apply (3), using $N_Q$ faces in $Q$, to obtain
$$
         \|T_B-T_{\widehat B}\|
         \le 2\|B\|_\infty N_Q \binom{21}{5}(\beta^2 e^{1-\beta})^5.        \tag{5}
$$
This compares simultaneous source and sink insertions in the sense that $|\langle x,(T_B-T_{\widehat B})y\rangle|$ is bounded by (5) for **any** two unit reflected states. Both may be arbitrarily rare normalized survivors of previous waits. The error is absolute. The unbounded-mark case is not claimed from a raw second norm alone. For a box of bounded physical dimensions and bounded marks at [CQ111 (5)](calibrate111.md), the estimate is $m^{4-20/c_0+o(1)}=o(1)$ or smaller, using [MP112 (2)](match112.md). The same bound holds on the distinct phase calibration on those inputs. Products of unit-supremum slab insertions pay the sum of their errors by telescoping.

There is a simultaneous measure formulation. For unit vectors $x,y$, the functional $B\mapsto\langle x,T_B y\rangle$ on bounded Borel functions of the gauge orbit in $Q$ is a countably additive complex measure of total variation at most one. Indeed bounded representatives give genuine measures by integration. Approximating the two vectors gives a Cauchy sequence in the variation norm by (2). The adjoint decision, omitting rejected records, likewise gives a measure. By (5) the variation norm of the difference is bounded by the right side with $\|B\|_\infty=1$. For nonnegative representatives and $\langle x,R^b y\rangle\ge r>0$ division by the exact mass costs at most $1/r$. No positivity for arbitrary unit vectors or uniform lower bound on this mass is asserted.

## 4. A row estimate on every slow state

At time zero multiplication by a bounded invariant function $g$ is bounded by $\|g\|_\infty$ on the reflected space. Apply reflection positivity with the row factor $\sqrt{\|g\|_\infty^2-|g|^2}$ to see this, including descent to the quotient. Write $W=e^{u\beta H_F}$ for spatial faces in that row and also for its multiplication operator. In powers of $W^{1/2}R W^{1/2}$, each common row gets **one** $W$, with half weights at the ends. On a bounded representative $f$ the $n$th moment is at most $\|f\|_\infty^2(1-u)^{-2(n+1)|F|}$ by (1). Thus by the spectral theorem on a dense family,
$$
    \|R^{1/2} W R^{1/2}\|=\|W^{1/2}R W^{1/2}\|\le (1-u)^{-2|F|}.     \tag{6}
$$
If $D$ is a time-zero indicator covered by the witnesses of (3) on that row, then $\|R^{1/2}D R^{1/2}\|\le\rho$. For any unit $x$ in the spectral interval $[r,1]$ with $r>0$, $\langle x,Dx\rangle\le\rho/r$, by writing $x=R^{1/2}y$, $\|y\|^2\le1/r$. Every prior wait and subsequent normalization preserve this interval. Also $\|R^jD\|\le\sqrt\rho$ for every integer $j\ge1$. Here the witnesses may for instance come from a finite patch of the spatial rule of LS139 §4, with its spatial sizes three or four, and only those centers are charged.

All operator bounds are at fixed cutoff after the spatial limit and pass to common limits of the relevant matrix elements. They do not compare two separately renormalized histories through unbounded waits, or condition uniformly on arbitrary boundary links. In particular (5) recovers a lifted reading from projective data, without showing that the projective data themselves decorrelate. A visible static sector would survive that step. No unconditional physical gap, totality for all raw words, or interacting identification follows.

[Exact controls](slabs139.py) test the four-cube rule, reflection counting, a nonpositive sub-event shift and the need to keep a weighted insertion norm. Searches of main code for Wilson adjoint slab reflection positivity and replicated plaquette moment, and open PRs for Wilson adjoint slab, returned no matches. The proof uses the stated Gibbs and reflection inputs and the ordinary torus moment of LS139. Compare [FD126](match126.md) for a different reconstruction with remote pins and conditional weights.
