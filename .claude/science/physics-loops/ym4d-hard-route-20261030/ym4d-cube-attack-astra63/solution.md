FINISH row 2470 · OpenAI gpt-6.3-astra · persistent reasoning effort (Codex persistent mode, as launched) · not an audit

# The three-temperature cube test for four-dimensional SU(2)

The target is (2567) on the matched trajectory of the unrefereed draft in `src/build.md`. The accompanying `reduction-check.md` is also unrefereed. I take the reduction as input for this task and do not certify the construction or the reduction.

## 1. Conventions and inputs

**CHECKED by the row 2470 author.** The three files listed in `src/SHA256SUMS` passed `shasum -a 256 -c`. The digest of `src/build.md` is `2ce0ef6088afe1bac6b57c647e949bfb5bfea3f6a06f8f60eac8e6c7f39f77d8`. This is an integrity check only.

**CITED (unrefereed).** Throughout, “matched” means one common ordinary limit in the sense of `src/build.md` lines 18024–18026 and 39676–39700. The test is lines 39816–39831, with \(s/8>Q\) and bulk subtraction as in (2554), consistent with `reduction-check.md` lines 9–12, 47–49, 130–133. I use the following inputs, conditional on the hypotheses there. All new PROVED claims about the matched object are deductions **conditional on the cited inputs**. No external Lean construction or witness re-selection is certified here.

* \(F\) is the **sum**. Its symmetric log density is \(p_4\), and \(p_j\) denotes the excess log density with \(j\) periods retained. The densities are nonnegative, nonincreasing in any period, with the stated limits on opening periods, \(p_0=0\). Write \(V=L_1L_2L_3\). Then
  \[
  F(t;\mathbf L)=e^{t Vp_3(\mathbf L)}M(t;\mathbf L),\qquad
  M(t;\mathbf L)=\sum_i e^{-t E_i(\mathbf L)},\qquad 0=E_1\le E_2\le\cdots.
  \]
  Unit weights include all multiplicities. A missing position is \(+\infty\) in energies. See `src/build.md` lines 39676–39700. The log is separately convex.
* For fixed \(B,C\), write \(k(y)=yBC[p_3(y,B,C)-p_2(B,C)]\). For \(v<y\le z\) above threshold set \(A_i(y)=E_i(y,B,C)+k(v)-k(y)\). The comparison I need is
  \[
  A_i(z)\ge\frac{y-v}{z-v}A_i(y).
  \tag{1}
  \]
  See `src/build.md` lines 16716–16748, 39695–39700. In particular this is a comparison of the same ordered index. No continuation of arbitrarily chosen eigenvectors is used.

**PROVED (units).** In an argument about one side \(s\) take \(s\) as length unit, replacing \(F(\boldsymbol \ell)\) by \(F(s\boldsymbol\ell)\), \(p_j\) by \(s^4p_j(s\,\cdot)\), and \(E_i\) by \(s E_i(s\,\cdot)\). All the preceding comparisons retain their form by substitution. The lower threshold becomes \(Q/s\). I restore the units in statements about physical lengths.

## 2. An estimate from a single side

**PROVED.** Fix \(0<v<1\), in particular \(v=1/8\). Let \(vs>Q\), and write \(M_s(t)=M(ts;s^3)\). Put
\[
 R_s=\frac{M_s(v)^2}{M_s(2v)},\qquad
 D_v(s)=R_s-\frac{M_s(v)M_s(2v)}{M_s(3v)} .
\]
The linear bulk factors cancel separately. There are \(c_v,C_v>0\) such that
\[
 \boxed{\quad D_v(s)\le c_v\quad\Longrightarrow\quad
 s^4p_3(s,s,s)\le C_v \sqrt{D_v(s)}.\quad}                     \tag{2}
\]
There is no condition at any other size. In particular, large multiplicity does not require a smaller tolerance in (2).

**Proof.** Work in the units of §1. Write \(\delta=D_v(s)\), \(x_i=e^{-vE_i(1^3)}\), \(m_j=\sum x_i^j\), \(a=m_2/m_3\ge1\). The identity used in `src/build.md` lines 39500–39514 follows here by expanding the square,
\[
 \delta=\frac{m_1}{m_2}\sum_i x_i(1-a x_i)^2 .
\]
Since \(x_1=1\), \(a\le1+\sqrt\delta\). For \(\delta\) sufficiently small let \(r=\#\{x_i>1/2\}\). This is finite and positive. On the complement \(1-ax_i\) is bounded below by a positive constant, while on this set of \(r\) positions \(|1-ax_i|\le\sqrt{2\delta}\). Thus
\[
 \max_{i\le r} E_i(1^3)\le C_v\sqrt\delta,\qquad
 \sum_{i>r}e^{-v E_i(1^3)}\le C\delta,\qquad m_1\le r+C\delta .
 \tag{3}
\]
Here and below the constants may increase.

The mechanism is to subtract the **initial cube ground density** \(c=p_3(1,1,1)\) everywhere. Put
\[
 Y_i(\mathbf L)=V[c-p_3(\mathbf L)]+E_i(\mathbf L),\qquad
 F_c(t;\mathbf L)=e^{-ctV}F(t;\mathbf L)=\sum_i e^{-tY_i(\mathbf L)} .
\]
On \(\mathbf L\ge(1,1,1)\), every \(Y_i\ge0\). Thus a loss of weight among the first \(r\) terms can be compensated only by the tail, even on changing the choice of time.

Choose \(b>1\) depending only on \(v\), sufficiently close to 1 that, for \(\lambda=(1-v)/(b-v)\),
\[
 \lambda^3>v,\qquad \gamma=b^2(1-\lambda^3)<1 .
\]
Such a choice exists by continuity at 1. For \(1\le B,C\le b\), put \(d=BC[c-p_2(B,C)]\ge0\). Since \(Y_i(y,B,C)=A_i(y)+yd-k(v)\), (1) gives, for \(1\le z\le b\), with \(\ell=(1-v)/(z-v)\),
\[
 Y_i(z,B,C)\ge
 \ell Y_i(1,B,C)-(1-\ell)[k(v)-d]+(z-1)d .
\]
Moreover
\[
 k(v)-d\le k(v)-vd
 \le\log F_c(1;v,B,C)
 =vBC[p_4(v,1,B,C)-c]\le b^2\log m_1.
\]
The middle inequality keeps the leading term of the crossed sum, and the last uses monotonicity of the density and \(v[p_4(v,1,1,1)-c]=\log m_1\). After at most three changes, starting at \(1^3\), this proves
\[
 Y_i(\mathbf L)\ge\lambda^3 E_i(1^3)-\gamma\log m_1
 \quad(1\le L_j\le b).
\]
Indeed the exact coefficient before \(E_i\) is the product of the \(\ell\)'s and the cost is at most \(b^2\) times one minus that product. Consequently at any \(t\ge1\)
\[
 \frac1r\sum_{i>r}e^{-tY_i(\mathbf L)}
 \le \frac{m_1^\gamma}{r}(C\delta)^{\lambda^3/v}
 \le C_v\delta .                                                \tag{4}
\]
Use nonnegativity to decrease \(t\) to 1 before applying the bound. The power of the sum bounds the sum of the powers since \(\lambda^3/v>1\). This is where one can pay for the \(\log m_1\) in level motion without any rank loss.

For \(P(\mathbf L)=r^{-1}\sum_{i\le r}(1-e^{-Y_i(\mathbf L)})\), (3) gives \(P(1^3)\le C_v\sqrt\delta\). Exchange the new length \(z\) with time 1. On the old side the first \(r\) terms have average at least \(1-zP(1,B,C)\), by \(1-u^z\le z(1-u)\) for \(0\le u\le1,\ z\ge1\). On the new side (4) bounds everything after the first \(r\). Hence
\[
 P(z,B,C)\le z P(1,B,C)+ C_v\delta .
\]
Three changes give \(P(\mathbf L)\le C_v\sqrt\delta\) throughout the box. At \((b,b,b)\) all \(Y_i\ge b^3(c-p_3(b,b,b))\), so
\[
 c-p_3(b,b,b)\le C_v\sqrt\delta.                                \tag{5}
\]

For completeness, a density drop controls the remaining pressure with a constant depending on \(b\). With some periods fixed and any others already opened, write \(f(y)\) for the density when one period varies. The function \(y f(y)\) is convex, by the time reading and passage to the opened limits. Thus \(u\mapsto f(1/u)\) is convex for \(u>0\), by taking the perspective of that convex function, and extends by the limiting value at zero. Explicitly, the chord inequality at \(u=\theta u_1+(1-\theta)u_2\) follows by using weights \(\theta u_1/u,(1-\theta)u_2/u\) in the inequality for \(y f(y)\). Comparing slopes on \([0,1/b]\) and \([1/b,1]\) gives
\[
 f(b)-f(\infty)\le [f(1)-f(b)]/(b-1).
\]
Starting at \(p_3(b,b,b)\), open the lengths one at a time. At each step \(f(1)\le c\), so the difference from \(c\) increases by at most a factor \(1+1/(b-1)\). The final density is zero. Apply (5) and restore \(s\), proving (2). \(\square\)

**PROVED (immediate obstruction).** In physical units \(s^4p_1(s)\le s^4p_3(s^3)\), by opening two periods. In particular
\[
 D_v(s)\ \ge\ c'_v\min\{1,[s^4p_3(s^3)]^2\}
           \ \ge\ c'_v\min\{1,[s^4p_1(s)]^2\} .                 \tag{6}
\]
If the premise of (2) fails use the constant alternative, otherwise square (2). This gives a one-size lower bound in the direction of a failure test. It does not provide the required upper bound.


## 3. How little control of the excited list is needed for the cube inequality

**PROVED.** For one matched representative, suppose that for some \(0<w<1\)
\[
 \limsup_{s\to\infty}M_s(w)<\infty,\qquad
 sE_{r+1}(s^3)\longrightarrow\infty                              \tag{7}
\]
with *any* fixed finite \(r\ge1\). Then \(D_v(s)\to0\) for every fixed \(v>0\), including \(1/8\). Neither a limit of any of the first \(r\) energies nor a uniform lower bound on \(E_{r+1}\) is assumed. In particular, it suffices that the heat tail after \(r\) at one fixed \(w\in(0,1)\) tend to zero. The last implication holds because the tail dominates the \((r+1)\)-st term and the first \(r\) terms are bounded by one.

**Proof, compact bounds.** Put \(G(s)=\log F(s;s^3)\) and \(W(s)=s^4p_3(s^3)\). In variables rescaled by \(s\) the difference \(p_4(w,1,1,1)-p_4(1,1,1)\) is at most \(w^{-1}\log M_s(w)\). This follows by canceling the common \(p_3\). The reciprocal convexity argument at the end of §2, now opening all four periods starting at 1 and using \(w\) for the shorter period, gives
\[
 G(s)\le (1-w)^{-4}w^{-1}\log M_s(w).
\]
Indeed with reference \(p_4(w,1,1,1)\) the difference from that reference grows by a factor at most \(1/(1-w)\) per opening. Consequently \(G\) is bounded on a tail. On every compact set of positive shapes all the rescaled \(\log F\) are bounded for large \(s\). For this, decrease all periods in the density to their common lower bound and then multiply by the actual volume. The same argument bounds each rescaled leading exponent \(V p_3\) on compact sets, since opening the fourth period only reduces density.

**Proof, two auxiliary aspect ratios.** For each fixed \(l\ge1\) the rescaled \((r+1)\)-st energy on \((l,1,1)\) tends to infinity. Apply (1) from 1 to \(l\) with lower reference \(1/2\), using the compact bounds on the additive terms. For any fixed \(a>0\) the entire tail there at time \(a\) tends to zero, by factoring out the \((r+1)\)-st heat weight at \(a/2\) and using the compact bound at \(a/2\). This also works at \(l=1\).

Still in rescaled variables, \(k(y)=y[p_3(y,1,1)-p_2(1,1)]\) is nonnegative, convex and nonincreasing. Indeed it is convex by taking an opened limit of log sums and subtracting a linear function, and \(k(y)/y\to0\) as \(y\to\infty\), so it has no strictly positive secant slope. For \(0<a<1\), symmetry gives
\[
 l k(1)\le l k(a)\le \log F(l;a,1,1)
             = a l p_3(l,1,1)+\log M(a;l,1,1).
\]
The second inequality keeps the leading term and uses \(p_2\ge0\). For fixed \(l,a\) take the upper limit as \(s\to\infty\). The right side is bounded by \(a C_l+\log r\), where \(C_l\) does not depend on \(a\). Send \(a\downarrow0\) first and then \(l\to\infty\). Thus \(k(1)\to0\). On opening each of the three unit spatial periods in turn, the first drop is \(k(1)\). To bound the entire drop, use reference \(p_3(1,1,1)\), start at \((2,2,2)\), and use the argument of (5). For clarity, the drop to \((2,2,2)\) also tends to zero. The same proof of \(k(1)\to0\) works with either or both fixed spectators replaced by 2. Indeed (1) in up to three directions transfers the diverging energy to \((l,B,C)\), \(B,C\in\{1,2\}\), with bounded additive terms at each fixed \(l\). Each of the three changes from 1 to 2 costs at most the corresponding drop from 1 to infinity. This proves \(W(s)\to0\) in original units.

**Proof, exclusion of repeated rank changes.** Let \(U(s)=e^{G(s)}\), \(x_i=e^{-sE_i(s^3)}\) and \(m=\sum_i x_i\). Then \(U-m=o(1)\). By symmetry of the partial derivatives on the diagonal (regularity in `src/build.md` lines 39693–39695),
\[
 \frac{s}{4}U'(s)=W(s)U(s)-e^{W(s)}\sum_i x_i\log(1/x_i).
 \tag{8}
\]
For a vanishing weight take the summand to be zero. Indeed the derivative is four times the partial derivative in time, which can be computed using the earlier heat bound. Moreover
\[
 \sum_i x_i\log(1/x_i)\ \ge\ \sum_i x_i(1-x_i)\
 \ge \tfrac12\,\operatorname{dist}(m,\mathbb Z).
\]
Round each \(x_i\) to the closer endpoint of \([0,1]\) to see the second bound. Thus whenever \(U\) lies a fixed positive distance from the integers, its derivative in log size is strictly negative and bounded away from zero for all sufficiently large sizes. The bounded function \(U\ge1\) must converge to an integer \(r_*\). Distinct lower and upper limits would force arbitrarily late upward crossings of a noninteger between them, and a noninteger limit is excluded by integrating the derivative. This uses the diagonal idea from the two-axis argument in `src/build.md` lines 37950–37973.

For \(0<a<1\), increase the last three sides of \((as)^4\) from \(as\) to \(s\) successively. At each step the increase of \(\log F\) is at most added volume times \(p_3((as)^3)\), by the leading term and decrease of the remaining log heat sum. Hence
\[
 \log M_s(1)\le\log M_s(a)\le G(as)+(a^{-3}-1)W(as).
\]
For \(a>1\), use \(M_s(a)\le M_s(1)\) and increase the three shorter spatial sides of \((as,s,s,s)\) to \(as\), giving
\[
 G(as)\le \log M_s(a)+a^4 W(s).
\]
It follows that \(M_s(a)\to r_*\) for every \(a>0\). Substitution proves the claim. \(\square\)

**PROVED (subsequential form).** In the two-aspect argument the compact bound can hold on the full tail while the divergence of the rescaled energy holds only on a sequence. It still gives \(W\to0\) along that sequence. Convergence of the rank in §3 uses the full tail.


## 4. A finite sufficient test on the same three partition sums

**CITED (unrefereed).** I use a separate short-period Wilson result from the draft. `src/build.md` lines 17243–17250 (Theorem 499, (1050), with the conclusion at 17100–17122) asserts the following. For fixed \(B_0\ge2\), at sufficiently large lattice \(L\), \(M(u;L^3)\le B_0,\ L/u\ge C_{\rm W} B_0^2,\ u\ge3\) give (428) for \(r=\lceil16B_0\rceil\) at some \(n\in[L,C(B_0)L]\). Here \(M\) is ground-normalized and lengths in this citation are in lattice steps. This input uses reciprocal Wilson translations and integer spectral counts. I need only the tail estimate in the proof of Theorem 142, `src/build.md` lines 7099–7120, with notation at 7024–7048. I do not infer the partition-sum test from an infinite-volume local mass gap.

**PROVED given the citations.** On a common matched representative, the existence of *one* real \(L>u>Q\) with
\[
 M(u;L^3)<B_0,\qquad L/u>C_{\rm W} B_0^2,\qquad B_0\ge2
 \tag{9}
\]
implies \(D_v(s)\to0\) for every fixed \(v>0\).

**Proof.** The strict inequalities return to the approximating meshes, with rounding and on the same diagonal realizing the representative. This is the ordered convergence in `src/build.md` lines 18024–18026 and 39692–39695. Use the cited (1050) at those meshes, with the integer lengths tending to infinity. It gives starting sizes \(n\) whose physical lengths have a common finite upper bound \(L'\). For \(t_j=8^j n\) the proof at lines 7112–7120 gives
\[
 U_r(t_j;\mathbf L_{\rm lat})\le C_r e^{-c_r t_j/n}
   \qquad(t_j\le L_{{\rm lat},i}\le16(r+1)t_j)
\]
in lattice units, with \(c_r>0\). This bound is for the whole tail in the excitation normalization. For a sufficiently large fixed physical side \(s\), take grid side \(S\to s\) in physical units. In step units choose \(j\) by \(t_j\le S/2<t_{j+1}\). Thus \(S<16t_j\), and the heat tail at time \(S/2\) on the cube of side \(S\) is at most \(C_r e^{-c_r S/(16n)}\) by monotonicity, rounding time up if needed. In the limit this is bounded by \(C_r e^{-c_r s/(16L')}\). For this upper bound one can pass just finite partial sums and then increase their number. The constants are common to all fixed \(s\). This proves (7) with \(w=1/2\), giving the assertion. \(\square\)

**PROVED given the citations (single-side test).** At \(v=1/8\) there is an absolute \(\delta_0>0\) such that
\[
 \boxed{\qquad \text{at some } s>8Q,\quad
         R_s^{12}D(s)\le\delta_0
         \quad\Longrightarrow\quad D(s')\longrightarrow0
                         \quad(s'\to\infty).\qquad}              \tag{10}
\]
In particular, a failure of (2567) on the tail would require \(D(s)>\delta_0/R_s^{12}\) at **every** admissible side. The exponent here is a sufficient cost, with no optimality claim.

**Proof.** We have \(1\le M_s(v)\le R_s\) since \(m_2\le m_1\). Set \(B_0=e R_s\), choose \(H=K R_s^2\) with a fixed \(K>\max(1,C_{\rm W}e^2)\), and take \(L=Hs,\ u=s\). Starting at the \(s\)-cube, the three spatial enlargements cost at most \((H^3-1)W(s)\) in \(\log F\) as in §3. By (2)
\[
 \log M(s;(Hs)^3)
 \le\log R_s+H^3 W(s)
 \le\log R_s+K^3 C_v R_s^6 \sqrt{D(s)}.
\]
Taking \(\delta_0\) sufficiently small gives (9) with both inequalities strict. \(\square\)

**ARGUED (limitation).** In (10) the test is at a single side with no prespecified cap on \(R_s\). The tolerance becomes more stringent with \(R_s\). Neither (2) nor (10) proves that even one such side exists on the matched SU(2) trajectory.


## 5. Extending a single spectral test to nearby shapes with no rank cost

**PROVED (two-axis lemma).** Use the units of §1, fix the other two spatial periods \(B,C\), and let
\[
 f(x,y)=e^{-c_0 xyBC}F(x;y,B,C)
       =\sum_i e^{x\alpha_i(y)},\qquad
 \alpha_i(y)=k(y)+yd-E_i(y,B,C),\qquad d=BC[p_2(B,C)-c_0].
\]
The number \(c_0\) can have either sign. In particular \(f(x,y)=f(y,x)\). Fix \(0<a<u<1\) above the rescaled lower threshold and \(1<\rho<u/a\). For finite \(r\ge1\) write
\[
 Q(y)=\sum_{i\le r}\alpha_i(y)^2,\qquad
 T(t,y)=\sum_{i>r}e^{t\alpha_i(y)} .
\]
Suppose that for some small \(\Delta>0\)
\[
 Q(1)\le\Delta,\qquad T(a,1)\le\Delta .                         \tag{11}
\]
There are \(h>0,\ C_*<\infty\), and a smallness threshold in (11), depending only on \(a,u,\rho\), such that
\[
 \boxed{\quad Q(y)\le C_*\Delta,\qquad
      T(u,y)\le C_*\Delta^\rho \qquad (|y-1|\le h).\quad}          \tag{12}
\]
In particular the exponents are centered at the **same density**, and there is no cost even logarithmic in \(r\). An arbitrary linear term in the trace is allowed. The mechanism is a comparison of powers on opposite sides of 1 followed by extrapolation of a normalized positive second difference. The interval used in the proof is allowed to become arbitrarily thin.

**Proof, the first exit.** Take \(0<h_0<\min(1/4,1-u)\) and set
\[
 J(y)=\sum_i e^{\alpha_i(y)}\alpha_i(y)^2.
\]
Terms at missing indices are zero. The sum is continuous on \(|y-1|\le h_0\) by the ordered continuity and the earlier-time bound on a compact set. Explicitly the negative tail with its polynomial factor is bounded by a constant times an earlier exponential there, with a uniformly vanishing remainder by taking yet another earlier time for the trace bound. Also \(J(1)\le C\Delta\), using (11). Fix a small numerical \(\eta>0\). On any interval \([1-H,1+H]\), \(0<H\le h_0\), on which \(J\le\eta\), all the first \(r\) exponents have modulus at most \(C\sqrt\eta\), and the remaining ones are below \(-1\). Indeed no continuous weight \(e^{\alpha_i(y)}\) can cross \(e^{-1}\), and the separation holds initially. On the upper side of that weight threshold the bound follows directly from \(J\le\eta\).

Let \(v_0=1-H\). Since \(k\ge0\) is decreasing and \(\alpha_1(y)=k(y)+yd\),
\[
 d\le\alpha_1(1),\qquad
 H d\ge\alpha_1(1)-\alpha_1(v_0).
\]
Consequently \(H|d|\le C\sqrt\eta\). In the notation (1),
\[
 -\alpha_i(y)=A_i(y)-\alpha_1(v_0)-(y-v_0)d .
\]
For \(|y-1|\le\lambda H\), with \(0<\lambda<1\), the two inequalities in (1017) give \(A_i(y)\ge(1-\lambda)A_i(1)\). For \(y<1\) use the upper half of (1017) from \(y\) to 1, and for \(y\ge1\) use the lower half and \(1/(1+\lambda)\ge1-\lambda\). Thus
\[
 -\alpha_i(y)\ge(1-\lambda)(-\alpha_i(1))-C\sqrt\eta .
\]
Choose \(\lambda\) fixed with \(u(1-\lambda)/a>\rho\). Raising the terms of the old tail to this power and summing proves \(T(u,y)\le C\Delta^\rho\) on this inner interval. In particular \(T(t,y)\) and its first two time derivatives are \(O(\Delta^\rho)\) there for \(t\in[1-h_0,1+h_0]\), by the fixed margin \(1-h_0-u>0\).

**Proof, opposite sides.** Define
\[
 G(t,y)=f(t,y)-r-t[f(1,y)-r].
\]
For \(t\) in the preceding time interval, the contribution of one of the first \(r\) terms divided by \(t-1\) is
\[
 \frac{e^{t z}-1-t(e^z-1)}{t-1},\qquad z=\alpha_i(y).
\]
It lies between fixed positive multiples of \(z^2\). Indeed the numerator is \(t(t-1)\) times the second divided difference of \(b\mapsto e^{b z}\) at \(0,1,t\), with the derivative interpretation at coincidence. The tail divided by \(t-1\) costs at most \(C\Delta^\rho\) by the derivative bound. For \(x>1>y\) both in the inner interval it follows that
\[
 \begin{split}
 c[(x-1)Q(y)+(1-y)Q(x)]
 &\le G(x,y)-G(y,x)+C(x-y)\Delta^\rho\\
 &= y[f(x,1)-r]-x[f(y,1)-r]+C(x-y)\Delta^\rho\\
 &\le C(x-y)\Delta .
 \end{split}                                                     \tag{13}
\]
The last estimate holds because \(f(t,1)-r=t\sum_{i\le r}\alpha_i(1)+O(\Delta)\) with the remainder also \(O(\Delta)\) in first derivative, by Taylor expansion and (11). The possibly large linear coefficient cancels exactly. To bound either \(Q\), take the other point at the extreme opposite end of the inner interval. This proves \(Q\le C\Delta\) throughout the inner interval, uniformly in \(H\).

**Proof, from the inner interval to the whole interval.** Put \(\sigma=\lambda H/2\) and use
\[
 V(y)=\frac{f(1,y)-2 f(1-\sigma,y)+ f(1-2\sigma,y)}{\sigma^2}
     =\sum_i e^{\alpha_i(y)}
        \left(\frac{1-e^{-\sigma\alpha_i(y)}}{\sigma}\right)^2 .
\]
On the inner interval \(V\le C\Delta\) by the second derivative bound for the tail and (13). On the whole interval \(V\ge cJ\), by the bound on positive exponents and \(e^b-1\ge b\) for \(b\ge0\). By exchanging time and space in its three terms we have
\[
 |V''(y)|\le C\Delta/\sigma^2\qquad (|y-1|\le H).
\]
Indeed each new section is in the inner interval and the new time lies between \(1-h_0\) and \(1+h_0\), so its second time derivative costs \(C\Delta\). Linear interpolation from \(1-\lambda H,1+\lambda H\), also outside those nodes, now gives \(V\le C_\lambda\Delta\) on the whole interval. The error is bounded by half the supremum of \(|V''|\) times the absolute product of the two distances, by Rolle's theorem. The \(H^2\) cancels the \(\sigma^{-2}\).

Thus \(J\le C_\lambda'\Delta\) wherever the assumed interval exists. For \(\Delta\) small this excludes a first exit at \(\eta\), by continuity from 1. Taking \(H=h_0,\ h=\lambda h_0\) proves (12). \(\square\)


**PROVED (longer sections).** In (11) one also has fixed constants \(u'<1,\ c_1>0,\ C_1<\infty\), depending only on \(a\), such that
\[
 Q(y)+T(u',y)\le C_1\Delta(1+y^2),
 \qquad 1\le y\le c_1/\sqrt\Delta .                              \tag{14}
\]
The first \(r\) exponents remain above \(-1\) and those after \(r\) below \(-1\).

**Proof.** Take any admissible fixed \(u,\rho\) depending only on \(a\) in (12). Fix a small \(\sigma>0\) so \(1-3\sigma\) lies in the interior of the interval of (12) and \(1-3\sigma>u\). Use the same positive second difference with final time \(t_0=1-\sigma\) in place of 1, so all three sections after crossing satisfy (12). On \(y\ge1\) its second derivative is bounded by
\[
 C\Delta \exp(C y\sqrt\Delta).
\]
Indeed the low terms cost at most \(Q e^{y\sqrt Q}\) in each crossed second derivative, the tail costs \(C\Delta^\rho\) by the time margin, and \(\sigma\) is now fixed. The difference itself is \(O(\Delta)\) at 1 and at a second fixed nearby point to its right, by (12). Linear extrapolation gives \(C\Delta(1+y^2)e^{C y\sqrt\Delta}\) on the whole ray. For sufficiently small \(c_1\) this precludes any crossing of \(-1\) up to \(c_1/\sqrt\Delta\), since a single term there has a fixed positive cost. The positive summands
\[
 e^{t_0 z}\big[(1-e^{-\sigma z})/\sigma\big]^2
\]
dominate a constant times \(z^2\) on \(z\ge-1\) and a constant times \(e^{t_0z}\) on \(z\le-1\). This proves (14) with \(u'=t_0\). \(\square\)

**PROVED (application to a cube).** Write \(\delta=D_{1/8}(s)\), in units of \(s\), and take \(r\) as in (3). Put
\[
 c_0=p_3(1^3)-\frac1r\sum_{i\le r} E_i(1^3),\qquad
 \alpha_i(\mathbf L)=V[p_3(\mathbf L)-c_0]-E_i(\mathbf L).
 \tag{15}
\]
Then \(|c_0|\le C\sqrt\delta\), and (11) holds at the initial cube with \(a=1/8,\ \Delta=C\delta\). Indeed (2)–(3) give the first bound and the tail. For the square sum take logarithms in \(a' x_i\), \(a'=m_2/m_3\) as in §2. For the first \(r\) terms these numbers stay close to 1, hence \(\sum_{i\le r}\log^2(a'x_i)\le C\delta\) by the square identity there. Subtracting the mean only reduces this sum of squares. This gives the assertion using (15).

In particular, for any fixed finite \(K>1\), throughout \([1,K]^3\) the bounds in (11) hold with \(C_K\delta\) in place of \(\Delta\) and some \(a_K<1\). Apply (14) to each of three lengths successively, taking its \(u'\) as the next input time. These bounds hold along the whole paths of enlargement. With \(B,C\in[1,K]\) fixed one can in the last step retain
\[
 Q(y)+T(u_*,y)\le C_K\delta(1+y^2),\qquad
 1\le y\le c_K/\sqrt\delta,\qquad u_*<1,                        \tag{16}
\]
with \(c_K>0\) small. Constants here and below are uniform for sufficiently small positive \(\delta\). When \(\delta=0\), (2) already gives zero pressure at this size.

**PROVED (a consequence for the test itself).** For any fixed \(K\), (12) and (14) give the same small-defect bound \(D_w(s')=O_K(\delta)\) for \(s'\in[s,Ks]\) whenever \(w s'/s\ge a_K\) with \(w s'/s\) bounded above by a fixed constant. Indeed in the center (15) the sum at dimensionless time \(t\) has the form \(r+t b+O_K(\delta)\), where \(b=\sum_{i\le r}\alpha_i\) has \(b^2/r\le C_K\delta\). The estimate holds at \(t,2t,3t\). Equivalently the sum is \(r e^{t b/r}+O_K(\delta)\), by Taylor expansion. Substitution in the ratios gives the claim since their denominators are comparable to \(r\), and the exponential factor cancels. This is finite propagation and does not iterate with a controlled constant indefinitely.


## 6. A pressure improvement using growing time and reciprocal translations

**CITED (unrefereed).** In this section I use Wilson translation data in addition to (1). I use the ordered representative with translations as in src/build.md lines 18024–18026, 17755–17773, (1082). The translation labels are integer triples and their multiset on a separated finite group is locally constant. The loss estimate (1667), lines 26369–26390 with (1644) at lines 26075–26090, bounds the relative loss for every translation at time \(T\) on a spatial cube by \(K_0\) times
\[
 \log F(T/2)+\log F(T)-2\log F(3T/4)
\]
on that cube. Finally use the half-translation identity (the basis change at lines 16791–16800). In the two-axis notation of §5, it equates the half-shifted readings of \(f(x,2y)\) and \(f(y,2x)\). Indeed the period pairs \((x,y),(0,2y)\) and \((2x,0),(x,y)\) generate the same lattice, and the volume subtractions agree. Only the basis change is needed, with no large-prime condition. It passes by taking grids with the indicated divisibilities, as in (1082).

**PROVED (small-defect limit).** On any sequence of these data with \(s>8Q\) and \(0<D(s)\to0\),
\[
 \boxed{\qquad \frac{s^4p_3(s^3)}{\sqrt{D(s)}}\longrightarrow0 .\qquad}       \tag{17}
\]
The argument also identifies a constraint on all the leading splittings, including in the case of unbounded \(r\). It does not assume small \(D\) on a tail or even on an interval.

**Proof, stationary labels.** Use units of \(s\), \(\eta=\sqrt\delta=\sqrt{D(s)}\) and (15). At the initial cube the centered sum at any time in \([1/2,1]\) is \(r+O(\delta)\), since its first-order term vanishes. Thus the log cost in (1667) for \(T=1\) is \(O(\delta/r)\), as the subtraction is linear in time. Integrating the loss over the translation torus shows that the sum of heat weights of all nonzero labels at time 1 in the centered sum is \(O(\delta)\). This follows by integrating the absolutely convergent character sum, whose mean keeps precisely the zero labels. Every one of the first \(r\) weights is near 1, so these labels all vanish. By separation and local constancy the same is true on the paths in (16), including those reaching order \(1/\eta\). This last continuation is for each member of the sequence separately.

**Proof, cancellation of large terms.** Fix \(B,C\) each equal to 1 or 2. Suppress the sequence index, and take \(z_0>0\) fixed so small that \(4z_0<c_K\) in (16), with \(K=2\). For \(0<z\le z_0\) put
\[
 H_\eta(z,y)=f(2z/\eta,y)-2f(z/\eta,y)+r .
 \tag{18}
\]
For fixed \(z\) work sufficiently far along the sequence that \(z/\eta\ge1\). At each real \(y\ge1\) and uniformly on real compact sets of these \(y\)'s,
\[
 H_\eta(z,y)
   = \sum_{i\le r}\big(e^{z b_i(y)}-1\big)^2+o(1),\qquad
 b_i(y)=\alpha_i(y)/\eta,\qquad
 \sum_{i\le r} b_i(y)^2\le C(1+y^2).                             \tag{19}
\]
This uses (16), bounding the tail at \(z/\eta\) by the tail at \(u_*\) raised to power \(z/(\eta u_*)\). For real \(y\) the sum on the right, taken by itself, is entire in \(z\), with absolute value bounded by \(C_I |z|^2 e^{C_I |z|}\) on any fixed compact real \(y\)-interval \(I\subset[1,\infty)\).

There is a different bound from crossing. For real \(0<z\le z_0\) extend (18) to complex \(y\) with \({\rm Re}\,y>u_*\) by the crossed time sums. On compact subsets, its second derivative in \(y\) is bounded by \(C(\eta^2+z^2)\), uniformly for \(z/\eta\ge1\). Indeed the sections of lengths \(2z/\eta,z/\eta\) satisfy (16), and the time margin bounds the second derivatives of their tails. Values at 1 and 2 are uniformly bounded by the direct argument of (19), also if just \(z/\eta\ge1\). Integrating the second derivative first bounds the derivative at 1 by the value difference and a bounded remainder, and then bounds (18) on compact subsets. This step avoids any estimate involving the number of terms in the canceled first-order part.


**Proof, analytic dependence of the normalized moments.** Take a subsequence giving locally uniform holomorphic limits in \(y\) in (18) for the countable set of \(z\)'s consisting of all positive rational multiples of \(z_0\) up to \(z_0\). This uses the compact bounds and the normal family theorem. At each real \(y\ge1\), the entire sums on the right of (19) now converge locally uniformly in the whole \(z\)-plane to a function \(H(z,y)\). Indeed they form a normal family and the limit is uniquely specified on the countable set by (18). For \(m\ge2\) this gives
\[
 A_m(y)=\lim\sum_{i\le r} b_i(y)^m
       =\frac{m!}{2^m-2}\,[z^m]H(z,y).                           \tag{20}
\]
In particular no assumption on convergence of individual labeled branches was needed.

Here is a detail essential to the argument. Each \(A_m\) is real analytic on \((1,\infty)\) and continuous at 1. To see this, let \(P_N(z,y)\) interpolate the limiting (18) in \(z\) at the \(N\) nodes \(j z_0/(N+1)\), \(1\le j\le N\). On \(|z|\le2z_0\) and complex \(y\) in a compact subset of \({\rm Re}\,y>u_*\), its modulus is bounded by \(C A^N\) for fixed \(A>1\). In fact the Lagrange coefficient sum is bounded by
\[
 [3(N+1)]^{N-1}\frac{2^{N-1}}{(N-1)!},
\]
using the products of node distances. At real \(y\) in any compact \(I\subset[1,\infty)\), the error is at most \(C_I(C_I/N)^N\) for large \(N\). Use the Cauchy interpolation remainder on \(|\zeta|=N\) with the bound after (19), and the ratio of products of distances at most \((3z_0/(N-z_0))^N\). This already gives continuity up to 1.

For \(y_0>1\) choose a disk of radius \(R\) about \(y_0\) inside the half-plane with its closure. Interpolate \(P_{N+1}-P_N\) in \(y\) on \(N\) equally spaced interior real nodes of \([y_0-r_0,y_0+r_0]\subset(1,\infty)\), with \(r_0\) small. On \(|y-y_0|\le r_0\) its interpolant is at most \(C_I(C'_I/N)^N\) by the same exponential bound on the coefficient sum and the real error. The Cauchy remainder is at most
\[
 C A^{N+1}\left(\frac{2r_0}{R-r_0}\right)^N.
\]
Take \(r_0\) small enough to make this summable. All estimates hold on \(|z|\le 2z_0\). This proves locally uniform holomorphic extension of the coefficients by taking their Cauchy integrals in \(z\). In particular, continuation of (20) is justified even though the normalized moments themselves were originally defined only on the real axis.


**Proof, the reciprocal comparison.** For fixed real \(y\ge1\), \(x=z/\eta\), and \(0<2z\le z_0\) among the chosen multiples, zero momentum of the first \(r\) labels and the half-shift identity give
\[
 |f(x,2y)-f(2x,y)|\le 2T(x,2y)+2T(y,2x).
 \tag{21}
\]
Indeed in the second reading the time of the shifted trace is \(y\), and \(f(y,2x)=f(2x,y)\) without shift. The first tail tends to zero. By (16), the second is bounded by
\[
 \big[C(\eta^2+4z^2)\big]^{y/u_*}.
\]
Use (21) also with \(2x\) in place of \(x\). Take the combination in (18) and pass to the limit. We get
\[
 |H(z,2y)-H(2z,y)|\le C_y z^{2y/u_*}.
\]
This holds in particular along a sequence of \(z\)'s tending to zero. Since both functions are entire in \(z\), for each \(m\ge2\) it follows that
\[
 A_m(2y)=2^m A_m(y)
\]
when \(2y/u_*>m\). By (20) and its analyticity this holds for **all** \(y\ge1\). The order of operations matters. The degree need not be bounded at the outset because one can go to sufficiently long \(y\) for each degree, before continuing the coefficient back.

**Proof, recovering the top.** At \(y=1,2\) compare the two lists \(\{b_i(1)\}_{i\le r}\) and \(\{b_i(2)/2\}_{i\le r}\). Their square sums are bounded and all power sums of orders \(m\ge2\) have matching limits. In particular the positive measures placing mass \(b^2\) at each list entry \(b\) have asymptotically equal integrals of every continuous function on a common compact support interval, by polynomial approximation. If \(r\) is bounded, pass further to fixed \(r\) and limits of the lists. The nonzero entries match with multiplicity and the numbers of zero entries then agree too. If \(r\to\infty\), every subsequential limit of either maximum is nonnegative by the square bound. Different limits of maxima would give a positive larger one, detected by a nonnegative continuous function supported strictly above the smaller one. Its integral would stay positive on the first measure having that larger maximum and be zero on the other. These arguments apply after any further extraction. Hence
\[
 \frac{\alpha_1(1)}{\eta}-\frac{\alpha_1(2)}{2\eta}\to0,\qquad
 p_3(1,B,C)-p_3(2,B,C)=o(\eta).
\]
The last equality uses (15), for which the shift \(c_0\) cancels. The reasoning started with an arbitrary sequence and could be done on any subsequence, so the conclusion holds without the extractions. Change the three periods successively from 1 to 2 using the indicated choices of spectators. The opening argument following (5) now proves (17). \(\square\)

**PROVED (finite test improvement at bounded product).** Given the inputs of §§4 and 6, for **every** fixed \(K<\infty\) there is a \(d_K>0\) such that the occurrence at one side of
\[
       D(s)\le d_K,\qquad R_s^{12}D(s)\le K
\]
suffices for \(D(s')\to0\) on that representative. Indeed in the proof of (10) it suffices to make \(R_s^6 W(s)\) sufficiently small. With \(D>0\) this product is at most \(\sqrt K W(s)/\sqrt{D(s)}\), uniformly small as \(D\downarrow0\) by (17), and \(D=0\) is covered by (10).


## 7. Which end of the matched trajectory supplies an actual estimate?

**CITED (unrefereed).** For the special matched selection of Theorem 1120, src/build.md lines 37010–37053, with windows as at lines 36495–36504 and the dimension-three constant at lines 36538–36541, the short-side estimate is
\[
 M_s(t)/A(u)\to H(t),\qquad u=\log(1/s),\qquad
 H(t)=t^{-3d/2}\prod_{n\in\mathbb Z^3\setminus\{0\}}
       (1-e^{-2\pi t|n|})^{-2d}.
\]
Here \(d=\dim\mathfrak{su}(2)=3\), \(A(u)=c\,u^{d/2}\log u\) with \(c>0\) as in (2379), and \(u\to\infty\) in the stated windows. This uses the selection admitting the indicated short lengths. It is an additional cited input, not a statement about a generic choice below its cutoff.

**PROVED on those inputs.** On precisely those windows, \(v=1/8\),
\[
 \frac{D(s)}{A(u)}
 \longrightarrow
 \frac{H(v)^2}{H(2v)}
 \left[1-\frac{H(2v)^2}{H(v)H(3v)}\right]>0.
 \tag{22}
\]
Indeed \(-\log t\) is strictly convex, and \(-\log(1-e^{-a t})\) is convex for \(a>0\) by its power series in \(e^{-a t}\). The series for the log of the product converges at every positive time by exponential summability. Thus \(\log H\) is strictly convex, giving the sign, and substitution gives the formula. In particular \(D\) diverges on this ultraviolet sequence. This calculation is in the opposite limit to (2567). It rules out getting the required small value by moving arbitrarily far into those weak-coupling windows. It gives no failure of the large-side test.


## 8. A different finite test using the two transverse labels

**PROVED below, conditional on the cited Wilson inputs.** There is a constant \(C_{\rm t}\) such that one occurrence of
\[
 \boxed{\quad M(u;L^3)\le B,\qquad
     L/u\ \ge\ C_{\rm t} B^{4/3}[\log(2B)]^{1/3},\qquad B\ge2\quad}            \tag{23}
\]
at sufficiently large physical \(u\) implies \(D_v(s)\to0\) for every fixed \(v>0\) on the same matched representative. The lower cutoff for \(u\) ensures that all uses of the matched data and the momentum bound below are available. It is independent of \(B\).

The mechanism uses **simultaneous shifts in the two transverse circles** while exchanging time with a third circle. The transverse momentum pair is rescaled by a nonzero residue. This lets one test the same integer list modulo many primes. The one-dimensional information that a Fourier transform is constant on all nonzero residues would allow an arbitrary uniform distribution of residues. Here a polynomial congruence, followed by a rank bound over the integers, removes that ambiguity.

**CITED (unrefereed).** Use the translation representation cited in §6 and the following additional inputs from src/build.md.

* Lines 29551–29563, 29592, (1889) give
\[
 |k_j|\le C b_j\,[E+k(\delta_0 b_j)]
 \tag{24}
\]
for each occurrence, in the two-axis notation with the other two spatial lengths as spectators. Here \(k_j\in\mathbb Z\) is a momentum label, \(k(\cdot)\) the pressure correction, and \(0<\delta_0<1\) fixed. Increase the physical lower cutoff as necessary. The construction hypotheses of this bound are part of the inputs to (23).
* Lines 17141–17167, 17169–17176, (1044)–(1045) give two interpolation bounds. A linear combination of at most \(r\) nonincreasing real-rate exponentials, with complex coefficients, bounded in modulus by \(b\) at half or more of a sufficiently fine equally spaced grid on \([H,2H]\), is bounded by \(e^{C r} b\) on \([2H,4H]\). Use the grid \(H i/N,\ N\le i\le2N\), with sufficiently large \(N\) for the integer version by rescaling. Also for at most \(r\) nodes \(z_i\in[0,1]\) and any integer \(m\ge1\), there are \(a\in[1/2,3/4]\) off the nodes and a polynomial \(P\) of degree \(<r\) with
\[
 z_i^m P(z_i)=\mathbf1_{z_i>a},\qquad \|P\|_1\le 2^m e^{C r},       \tag{25}
\]
where the norm sums the absolute coefficients. Repetitions are allowed.

### 8.1. Congruences from the transverse shifts

**PROVED (setting for the argument).** In a rectangular range \(n\le b_j\le N_j\) assume
\[
 U_r(\tau;\mathbf b):=\sum_{i>r} e^{-\tau E_i(\mathbf b)}
       \le e^{-D},\qquad P_0=n/\tau .
 \tag{26}
\]
Here \(D\) denotes an error exponent, distinct from \(D(s)\). Take \(R n\le N_j\le L_0 n\) with fixed constants \(L_0\ge R\), \(R\) larger than a numerical constant specified below. Take \(\tau\) above the physical cutoff. We will use, for large \(r\),
\[
 C_1[r\log(2r)]^{1/3}\le P_0\le r^3,\qquad
 C_2(r+P_0\log(2r))\le D\le r^5 .
 \tag{27}
\]
Constants \(C_1,C_2\) can be increased. Bounds described as uniform in this argument allow sufficiently large \(r\) depending on the fixed shape constants.

For any section in (26) we have \(M(\tau;\mathbf b)\le r+1\) and
\[
 0\le k(\tau)\le\frac{\log(r+1)}{b_j-\tau}.
 \tag{28}
\]
For (28), subtract the two-spectator pressure and cross the reading at \((\tau,b_j)\). This gives \(b_j k(\tau)\le \tau k(b_j)+\log M(\tau;\mathbf b)\), and \(k\) decreases. Since \(\delta_0 b_j\ge\tau\) for large \(r\), (24)–(28) show that **all** labels on \(E\le D/\tau\) have magnitude bounded by a fixed power of \(r\). The exponent can be chosen independent of the fixed shape constants, by increasing the lower threshold on \(r\).

We use primes in \([X,C_0 X]\) for a fixed numerical \(C_0\), with sum of their logarithms at least \(c X\) for large \(X\). Here is an elementary justification. For \(\vartheta(x)=\sum_{p\le x}\log p\), the primes in \((m,2m]\) divide the central binomial coefficient. Using powers of two and \(\binom{2m}m\le4^m\) gives \(\vartheta(x)\le C x\). On the other hand \(\binom{2m}m\ge4^m/(2m+1)\) since it is the largest term. Its exponent at \(p\) is at most \(\lfloor\log(2m)/\log p\rfloor\) by subtracting the factorial valuations one prime power at a time. Powers beyond the first contribute at most \(\sqrt{2m}\log(2m)\) in the logarithm. Thus \(\vartheta(x)\ge c'x\) for large \(x\) by taking \(m=\lfloor x/2\rfloor\). Choose \(C_0\) so \(c'C_0>C\), and \(R>2C_0\).

Fix one section \(\mathbf b\), one exchanged coordinate of length \(y=b_j\), and denote the other two momentum labels as a vector by \(v_i\). Let \(0<d<1\) be fixed. Use a large fixed \(A\) depending on \(d\), \(H=A\tau\), and all primes
\[
              P_0/A\le p\le C_0 P_0/A .
\]
For \(H\le h\le2H\), \(p h\in[n,2 C_0 n]\) and \(y/p\ge H/C_0\). The right list below is on the section with length \(p h\) in place of \(y\), the other two lengths unchanged. Both lists are in (26). On each retain just levels \(E\le dD/\tau\), a subset of the first \(r\) by (26).

For \(\zeta=e^{2\pi i/p},\ a\in\mathbb F_p^*,\ b\in\mathbb F_p^2\setminus\{0\}\), put
\[
 F_a(h)=\sum_{i:\ v_i\equiv a b}
                   \zeta^{k_{ij}/a} e^{-h E_i},
\]
on the retained left list, with \(k_{ij}\) its exchanged-axis momentum. Then
\[
 F_a(h)=e^{(y/p) k(p h)-h k(y)}
             \sum_{i:\ v'_i\equiv b}
                   \zeta^{a k'_{ij}} e^{-(y/p) E'_i}
             + O\left(e^{-d A D/(2 C_0)}\right)                   \tag{29}
\]
on the retained right list. Signs common to a convention for a shift can be fixed by orienting the axes. To verify the formula, close time \(h\) with fraction \(a^{-1}/p\) along \(y\) and with vector fraction \(w/p\) in the two other circles, \(w\in\mathbb F_p^2\). After interchanging, time \(y/p\) closes with fractions \(a/p\) in the new circle of length \(p h\) and \(a w/p\) in the spectators. Indeed \(p\) original time periods give a pure period \(p h\) modulo the others, and \(a\) of them give that closing vector modulo periods. The new basis has the same covolume. Take the Fourier coefficient at \(a b\) in \(w\). This is the exact quotient identity as in src/build.md lines 16791–16800, 17769–17773, first on divisible grids and then on the matched lists. Subtracting the common two-spectator pressure gives the displayed scalar factor. Its upper bound is \(e^{C_{L_0}\log(r+1)}\) by (28). At time \(h'\ge A\tau/C_0>\tau\) the omitted first \(r\) terms cost at most \(r e^{-d D h'/\tau}\) and the remaining tail at most \(e^{-D h'/\tau}\), by taking powers in (26). These estimates prove the stated error for large \(r\).


**PROVED (one integer list for all these comparisons).** For \(A\) sufficiently large there is a list \(\mathcal I\) of retained left occurrences, independent of \(p,b\) and the exchanged coordinate, containing all occurrences with
\[
                         E\le D/(A\tau).
\]
For a fixed prime call a projective line of the transverse plane good if some nonzero \(b\) on it has the following property. The average over the fine \(h\)-grid of the number of distinct residues \(k'_{ij}\) carried by the retained right list at \(v'_i\equiv b\) is at most \(p/16\). Then on each good line
\[
 \sum_{\substack{i\in\mathcal I\\ v_i\bmod p\ \text{on the line}}}
                 Q(v_i)\equiv0\bmod p
 \quad\text{for every homogeneous polynomial }Q
 \text{ over }\mathbb F_p,\quad 1\le\deg Q\le p/2 .              \tag{30}
\]
There are at most \(C r/p^2\) lines that are not good, because summing the average support sizes over all nonzero vectors costs at most \(r\), and each exceptional line uses \(p-1\) vectors.

**Proof.** For the chosen \(b\), at least \(3p/4\) frequencies are each used at most one quarter of the time, by the average bound. Denote this set by \(T\). For any \(q,q'\in T\) at least half the times omit both. At those times
\[
 \left|\sum_{a\ne0}
       (\zeta^{-qa}-\zeta^{-q'a})F_a(h)\right|
             \le C p\, e^{-d A D/(2 C_0)} .
\]
The missing point \(a=0\) has zero coefficient in this difference, so (29) gives the bound by Fourier orthogonality. The expression inside the absolute value is a sum with at most \(r\) fixed real rates. The grid bound of §8 gives the same estimate times \(e^{C r}\) on \([2H,4H]\).

Take \(m=\lceil 32D\rceil\), \(z_i=e^{-2H E_i/m}\), and use (25) **once** for the entire retained left list. At times \(2H(1+l/m)\), \(0\le l<r\), filter the last expression by the coefficients in (25). All times are in the extended interval. The output is the same sum over \(a\) with \(F_a\) replaced by
\[
             f_a=\sum_{i\in\mathcal I:\ v_i\equiv a b}
                             \zeta^{k_{ij}/a},\qquad
             \mathcal I=\{i\text{ retained}:z_i>a_{\rm cut}\},
\]
where \(a_{\rm cut}\) is the node threshold in (25). For \(E_i\le D/H\), \(z_i\ge e^{-1/16}>3/4\), and this energy is retained for \(A\ge1/d\). The filtered modulus is bounded by \(C p e^{C r}2^m e^{-d A D/(2 C_0)}\), at most \(e^{-D}\) for sufficiently large fixed \(A\), then large \(r\) in (27).

The result is an algebraic integer in \(\mathbb Z[\zeta]\); the other conjugates have moduli at most \(2r\), since each occurrence contributes to at most one \(a\). By (27), taking \(C_2\) sufficiently large, \(e^{-D}(2r)^{p-2}<1\) for every prime in use. Thus this algebraic integer vanishes by its norm. The elementary facts used here can be seen from the polynomial \(1+X+\cdots+X^{p-1}\), irreducible by the prime divisibility criterion after translation by 1. The norm is the integer determinant of multiplication on the power basis and the quotient by \(1-\zeta\) is \(\mathbb F_p\). Compare also src/build.md lines 16950–16956.

All the unnormalized Fourier coefficients on \(T\) of the list \(f_a,\ a\ne0\), now agree exactly. Assign at \(a=0\) minus this common value. The resulting function on \(\mathbb F_p\) has Fourier support of size \(m_0\le p/4\), with all values still in \(\mathbb Z[\zeta]\). If \(S f(a)=f(a+1)\), the product of the \(m_0\) factors \(S-\zeta^q\) over the support kills the function. Reduction modulo \(1-\zeta\) gives \((S-1)^{m_0}n=0\), where for \(a\ne0\)
\[
             n(a)=\#\{i\in\mathcal I:v_i\equiv a b\}\bmod p .
\]
For any \(1\le l\le p/2\), the polynomial \(a^l\) is the \(m_0\)-th backward difference of a polynomial over \(\mathbb F_p\). Indeed the difference reduces the degree by one with nonzero leading multiplier up to degree \(l+m_0<p\), so one solves downwards through the coefficients. The same holds for \(m_0=0\) by the identity operator. Summing by parts cyclically gives \(\sum_{a\in\mathbb F_p} a^l n(a)=0\). The artificial value at zero is immaterial. Homogeneity of \(Q\) gives (30). \(\square\)


### 8.2. Removing the exceptional directions

**PROVED.** With the constants in (26)–(27) sufficiently large in the lower bounds, there is an absolute \(K_1<\infty\) such that, on every section of (26),
\[
  E_i\le D/(K_1\tau)\quad\Longrightarrow\quad
                             \mathbf k_i=0 .                     \tag{31}
\]
Constants in the lower bounds can depend on the fixed shape constants. The time multiplier \(K_1\) can be chosen before \(R,L_0\), subject to \(R>2C_0\).

**Proof, first round.** Use \(d=1/2\) and a fixed admissible \(A=A_1\) in (29)–(30). Put \(X=P_0/A_1\) and let \(j_0=\lceil C r/X^2\rceil\ge1\) be an upper bound on the number of exceptional lines at each of those primes. Take \(l=2j_0\). We may suppose \(2l\le X/2\) by (27). On the **integer** transverse pairs \(v_i=(v_{i1},v_{i2})\) of the common list \(\mathcal I\), use the monomial column
\[
 Y(v)=(v_1^l,v_1^{l-1}v_2,\ldots,v_2^l)^{\rm t},\qquad
 \mathcal G=\sum_{i\in\mathcal I}Y(v_i)Y(v_i)^{\rm t}.
\]
For each prime the good lines contribute zero to this integer matrix modulo the prime by (30). Each exceptional line contributes rank at most one, by homogeneity. Hence its determinant is divisible by \(p^{l+1-j_0}\). For this divisibility, select a basis of the rows modulo \(p\) and subtract integer lifts of combinations of those rows from all the remaining rows, each of which becomes divisible by \(p\).

If the determinant is nonzero, the prime product bound and (24) give
\[
 c(l+1-j_0)X\le\log|\det\mathcal G|
                       \le C(l+1)l\log(2r).
\]
For the upper estimate expand the determinant using the polynomial bound on the integers \(v_{ij}\) and at most \(r\) summands in each entry. These inequalities are inconsistent for \(C_1\) sufficiently large, since
\[
 \frac{l\log(2r)}{X}\le
 C\frac{r\log(2r)}{X^3}+2\frac{\log(2r)}{X}.
\]
Thus \(\mathcal G\) is singular over the reals. Being a sum of squares, it gives a nonzero homogeneous polynomial of degree \(l\) vanishing at every \(v_i\) in the selected list. A polynomial of that degree on two variables has at most \(l\) projective roots. Dehomogenize on one affine chart and include the point at infinity if the degree drops. It follows that the integer pairs occupy at most \(l\) rational directions, apart from the zero vector. This works for **each** pair of the three coordinates and on **every** section, for all occurrences with \(E_i\le D/(A_1\tau)\).

**Proof, second round.** Take \(d=1/A_1\) and a new sufficiently large fixed \(A=A_2\) in (29). On the right, fix any \(b\ne0\), and choose a transverse coordinate \(q\) with \(b_q\ne0\). Every retained pair \((k'_{ij},k'_{iq})\) is on one of at most \(l\) rational lines by the first round on this right section. On such a line the integer vectors are multiples of a primitive integer pair. Since the second coordinate is fixed and nonzero modulo \(p\), each line supplies at most one residue for the first coordinate. Consequently the right support at \(b\) has size at most \(l\) for each grid value, with no need to keep the lines fixed as \(h\) varies. Taking \(C_1\) large in (27) ensures \(l\le P_0/(16 A_2)\). All lines are now good at every prime of this second round.

Apply (30) with each coordinate square and sum over lines. The nonnegative integer \(\sum_{i\in\mathcal I} k_{iq}^2\) for either transverse coordinate is divisible by **every** prime in \([P_0/A_2,C_0P_0/A_2]\). Its size is polynomial in \(r\) by (24). The product of the primes exceeds this for large \(r\) by (27). The integer must be zero. Vary the exchanged coordinate to cover all three labels. The inclusion in the second-round list proves (31) with \(K_1=A_2\). The order of choices works because the costs depending on \(L_0\) in (29) are \(O_{L_0}(\log(2r))\) in the logarithm, absorbable for sufficiently large \(r\). \(\square\)


### 8.3. Growing the aspect ratio

**CITED (unrefereed).** Use two positive moment comparisons from src/build.md lines 16963–16993, 17235–17241. If two finite positive measures on \([0,1]\), one on at most \(r\) nodes, agree to absolute error \(\epsilon\) on moments \(0,\ldots,2r\), they agree to \(e^{C r}\epsilon\) on powers of every real order in \([2r,C' r]\), with \(C\) depending on fixed \(C'\). Also, for two lists in \([0,1]\), the second of length at most \(r\), compare their unit-weight powers at \(m,m+1,\ldots,m+2r\), \(m=\lceil D\rceil\). For \(D\ge C r\), if the absolute errors are \(<e^{-5D}\), at most \(r\) elements of the first list are \(\ge e^{-4D/m}\). This is (1034) with its factorial improvement. The first list can be infinite with summable \(m\)-th powers. Both comparisons are for absolute errors, without a spectral separation assumption within the first \(r\) entries.

**PROVED (one enlargement).** Choose \(K\) sufficiently large compared with \(K_1\), \(k_*=2K\), and \(R>\max(2C_0,8)\). Use \(L_0=2 k_*^3 R\). Under (26)–(27), one can replace one upper spatial endpoint \(B'=N_j=R n\) by \(2 k_*^3 B'\) and time \(\tau\) by \(k_*\tau\), obtaining the bound \(e^{-2D}\) for the same tail. The other two endpoints may already have been increased to \(L_0 n\). This argument uses the crossed extrapolation idea of src/build.md lines 17018–17088. The new input is (31) for all three labels, allowing the exchanged factor to be much smaller than the rank.

**Proof.** Fix the two other lengths. Write \(Z(t,y)=e^{t k(y)}M(t;y)\) with the two spectators suppressed. This subtracts the two-spectator density, so \(Z(t,y)=Z(y,t)\). Put
\[
 x=K\tau,\qquad q=\lceil n/x\rceil,\qquad
 P_h(z)=e^{-(h/x)z k(x)}Z(z,h),\qquad
 Q_h(z)=e^{-(h/x)z k(x)}Z(z/q,q h)
\]
for \(x\le h\le2x\). Both are sums of exponentials in \(z\) with nonpositive exponents since \(k\) is decreasing. Take \(r\) large so \(n/x\) is large. On \(B'/2\le y\le B'\), both sections \(y,qh\) are in the original range, and \(y/q\ge R x/4\ge x\). The shifted identity at fraction \(1/q\) compares these readings at time \(h\) on \(y\) and time \(y/q\) on \(q h\), respectively, with reciprocal fraction \(1/q\). The basis proof in §6 works for any integer \(q\ge2\). Both leading prefactors in this normalization are at most 1, using \(y\ge x\). At either time the entire weight of nonzero momenta costs at most
\[
                       r e^{-K D/K_1}+e^{-K D}
\]
by (31) and (26). Thus, choosing \(K\) large enough and writing \(Q_h^{(r)}\) for the first \(r\) terms in its \(z\)-reading,
\[
 |P_h(y)-Q_h^{(r)}(y)|\le e^{-64D}\qquad(B'/2\le y\le B').
\]
This accounts for the loss of both shifts and the truncation at time \(y/q\).

For \(B'\le z\le 2 k_*^3 B'\), the same difference is at most \(e^{-48D}\) by the first positive moment comparison, increasing \(C_2\) as needed. Use nodes \(B'/2+l B'/(8r)\), \(0\le l\le2r\), absorbing the first power into the two measures. The desired powers have orders between \(2r\) and a fixed multiple of \(r\). The omitted \(z\)-tail is at most \(e^{-K D}\) by (26) throughout. Consequently
\[
                        |P_h(z)-Q_h(z)|\le e^{-40D}.              \tag{32}
\]

For the second reading of \(Q_h\) put \(v=z/q\). For large \(r\), \(2\tau\le v\le n/2\) since \(v\) is between \(R x/2\) and \(L_0 x\). From the upper half of (1017) going from \(v\) to \(n\), with lower reference \(\tau\), we have
\[
 E_i(v)\ge\frac{v}{2n}E_i(n)-\frac{2\log(r+1)}{n}
\]
by (28). Therefore
\[
 U_r(q x;v)\le (r+1)^4\exp\big[-D\,xz/(2n\tau)\big]\le e^{-32D}
\]
for the chosen large \(K\), since \(n\le q x\le2n\).

At \(h=x\), \(P_x(z)\ge1\) by keeping the top in \(Z(z,x)\). Since \(Q_x(z)\le(r+1)e^{-(1-1/q)z k(x)}\) by (26), (32) implies
\[
 z k(x)\le2\log(2(r+1)),\quad P_x(z)\le r+2,\quad
 e^{x k(z)-z k(x)}\ge [2(r+1)]^{-2}.
\]
As functions of \(h/x\), \(P_h(z),Q_h(z)\) are power sums with respective bases
\[
 U_i=e^{x k(z)-z k(x)-x E_i(z)},\qquad
 V_i=e^{q x k(v)-z k(x)-q x E_i(v)} .
\]
Both lists are in \([0,1]\), since \(z,v\ge x\), and \(v=z/q\). The second list may be cut at \(r\) with error at most \(e^{-32D}\) throughout the \(h\)-interval. Use the second moment comparison on \(U_i^{1/m},V_i^{1/m}\) at \(h=x(1+l/m)\), \(0\le l\le2r\). These are allowed times, and (32) with the truncation gives the required errors. Thus \(U_{r+1}<e^{-4D}\). This yields
\[
 U_r(2x;z)\le [2(r+1)]^4 (r+2)e^{-4D}\le e^{-2D}.
\]
Here the subscript on the left denotes the tail (26). On the unchanged part the bound follows by taking powers directly. This proves the enlargement. \(\square\)


### 8.4. Closing (23) and applying it to the cube

**PROVED (iteration).** Choose \(r\ge r_*\) large enough for the preceding estimates and comparable to \(B\), with \(r\ge16B\), for example \(r=\lceil16B\rceil+r_*\) with fixed large \(r_*\). Set
\[
 n=L,\quad P_{\rm in}=C_3[r\log(2r)]^{1/3},\quad
 \tau=n/P_{\rm in},\quad D_{\rm in}=C_4 r .
\]
Choose \(C_3>k_*^2 C_1\) and \(C_4\) sufficiently large for the lower bounds in (27). This is possible since \(P_{\rm in}\log(2r)=o(r)\). All lower thresholds on \(r\) can be met after fixing the constants. We first verify (26) on \([n,R n]^3\) with this \(\tau,D_{\rm in}\).

On increasing one spatial length from \(n\) to any \(b\in[n,R n]\), if \(M(t;n)\le B'\) with \(t\le n/2\), (1017) as in (28) gives \(E_i(b)\ge E_i(n)/(2R)-2\log B'/n\). Thus
\[
 M(2R t;b)\le(B')^{1+4Rt/n}.
\]
Increase the three lengths successively with times \(u,2Ru,(2R)^2 u\). By (23) with sufficiently large \(C_{\rm t}\), at \(t_0=(2R)^3 u\) this bounds the count everywhere in that box by \(2B\). Indeed the cumulative exponent is at most \(1+C_R u/n\), and \(C_R(u/n)\log B\) can be made arbitrarily small. Also \(\tau/t_0\) can be made at least \(C_5 r\) for any required fixed \(C_5\) by (23), since \(r\le C B\). By ordering, at time \(t_0\) all weights after \(r\) are at most \(2B/(r+1)\). Thus
\[
 U_r(\tau;\mathbf b)\le 2B[2B/(r+1)]^{\tau/t_0-1}
                  \le e^{-D_{\rm in}},
\]
as required.

In a cycle apply §8.3 successively in each of the three axes, using the current time \(\tau,k_*\tau,k_*^2\tau\) and keeping just the common input exponent \(D\) for each use. At the end restrict the enlarged box to \([\tilde n,R\tilde n]^3\), where
\[
  \tilde n=2k_*^3 n,\qquad \tilde\tau=k_*^3\tau,\qquad
  \tilde D=2D,\qquad \tilde n/\tilde\tau=2 n/\tau .
\]
The lower bounds of (27) hold also at intermediate uses by the initial choices and because \(D\) and the full-cycle aspect both double. Stop as soon as the full-cycle aspect exceeds \(2 C_{\rm W}(r+2)^2\), with \(C_{\rm W}\) of §4. Up to this time the aspect is \(O(r^2)\) and \(D=O(r^3)\), so the upper bounds of (27) hold throughout for large \(r_*\). The time never decreases from a value above cutoff. At the end \(M(\tau;n^3)\le r+1<r+2\) in the current units, with the strict aspect required in (9). This proves (23). \(\square\)

**PROVED (improved three-sum criterion).** For sufficiently large \(s\), one occurrence of
\[
             \boxed{\quad
        R_s^8[\log(2R_s)]^2 D(s)\le d_0
                    \quad}                                      \tag{33}
\]
with small fixed \(d_0>0\) suffices for \(D(s')\to0\). In fact for **any** fixed bound on the product in (33) it suffices to have \(D(s)\) additionally sufficiently small depending on that bound. To see this, repeat the enlargement at the end of §4 with \(B=e R_s\) and \(H=K R_s^{4/3}[\log(2R_s)]^{1/3}\), \(K\) sufficiently large. The cost \(H^3 W(s)\) in the log count is at most 1 by (2) and smallness in (33), or by (17) in the bounded-product version. Apply (23). In particular, on a representative failing the requested test, along **any** sequence \(s\to\infty\) on which \(D(s)\to0\), the product in (33) must tend to infinity. This last assertion follows by ruling out every bounded subsequence.


## 9. Linear aspect by preserving zero momentum during the enlargement

**PROVED below, under the Wilson inputs of §§6 and 8.** There is a constant \(C_{\rm lin}\) such that a single test
\[
 \boxed{\qquad M(u;L^3)\le B,\quad L/u\ge C_{\rm lin} B,\quad B\ge2 \qquad}
 \tag{34}
\]
at sufficiently large \(u\) implies \(D_v(s)\to0\) on that representative for every fixed \(v>0\). The cutoff has the meaning in (23).

This second argument uses only the untruncated transverse identity behind (29), (24), and the two moment comparisons at the start of §8.3. It does not need (25), the projective line estimate or the earlier finite criteria. The change is to **preserve** the absence of moving states through a growing range of shapes. A bound at exactly reciprocal aspect initializes that absence. During the enlargement an empty interval in the spectrum can be followed despite arbitrary collisions within the low list. I give the details because a bound on the number of states alone would not keep their labels fixed.

### 9.1. Self-comparison and the initial box

**PROVED (one-section inequality).** Fix a spatial direction of length \(y\), any prime \(p\) with \(h=y/p\) in range, and write \(v_i\) for the two other momentum labels. Then
\[
 v_i\not\equiv0\bmod p
       \quad\Longrightarrow\quad
 e^{-hE_i}\le \frac{1}{p}
 \left(\sum_{v_\iota\equiv v_i} e^{-h E_\iota}
       +\sum_{v_\iota\bmod p\ \in\ \mathbb F_p^*v_i} e^{-hE_\iota}\right)
       \le\frac{2}{p}M(h;\mathbf b).                              \tag{35}
\]
Indeed, in the exact identity of (29) take \(p h=y\). Both readings have the same section and time, after identifying the exchanged coordinates, so the scalar factor is 1. With \(w=v_i\bmod p\ne0\), take \(a=l^{-1},\ b=l w\) there for \(l\in\mathbb F_p^*\). The Fourier sum at \(l\) on \(v_\iota\equiv w\) in the exchanged momentum has modulus at most the heat mass on \(v_\iota\equiv l w\). At zero it equals the mass on \(w\). Invert this Fourier series at \(k_{ij}\bmod p\). The coefficient contains the indicated occurrence with positive weight, and the nonzero \(l w\)'s are distinct. This proves (35).

**PROVED (choice of constants and starting bounds).** We will maintain on an entire spatial box the two conditions
\[
 U_r(\tau;\mathbf b)\le e^{-D},\qquad
 E_i(\mathbf b)\le D/\tau\quad\Longrightarrow\quad\mathbf k_i(\mathbf b)=0 .
 \tag{36}
\]
Choose a sufficiently large fixed power of two \(K\), put \(k_*=2K,\ A=k_*^3\). Use a fixed \(Q_0\) so large that, for \(j=0,1,2\),
\[
 x=K k_*^j n/Q_0,\qquad q=\lceil n/x\rceil
 \quad\Longrightarrow\quad q\ge 16 A,\quad x<n/100.
\]
Then choose a fixed \(R\) so large that \(R n/(2q)\ge100 n\) in all three cases and \(R>100\). These are choices of shape constants. Below, \(D\ge C_* r\) with \(C_*\) a sufficiently large constant after these choices, and \(r\) sufficiently large. The constants in the proof will specify no further dependence on \(B,L\) or on later \(D\)'s.

Take \(n=L,\ r=\lceil16B\rceil+r_*\) for fixed large \(r_*\), \(\tau=n/Q_0,\ D=C_* r\). At \(t_0=(2R)^3 u\), the starting count is \(\le2B\) on \([n,R n]^3\) by the three comparisons in §8.4, for \(C_{\rm lin}\) large. In fact \(\tau/t_0\) can be made at least any fixed multiple of \(r\) by (34), since \(r/B\) is bounded. The ordered tail estimate of §8.4 gives the first condition of (36).

For the second, (28) from the first condition and (24) give \(|k_{ij}|\le C' r\) for all three labels at \(E_i\le D/\tau\). Here \(C'\) is fixed since \(D=C_* r\) and \(b_j/\tau\le R Q_0\); the use of (28) at \(\delta_0 b_j\) is justified by taking \(Q_0\) also \(>1/\delta_0\). Use a prime \(C''r\le p\le C_0 C''r\) by the prime bound in §8.1. Take \(C''\) so large that \(p>C'r,\ 4B/p<1/2,\ (R Q_0/p) C_* r<\log 2\). For every axis \(h=y/p\ge t_0\) by increasing \(C_{\rm lin}\) last. At these energies \(e^{-hE_i}>1/2\), contradicting (35) if the transverse residue is nonzero. Thus all labels vanish by the magnitude bound and choice of axes. This establishes (36). The argument needs (24) here only at the initial box.

### 9.2. Transport to a longer section

**PROVED.** Suppose (36) on a box with lower endpoint \(n\) in all coordinates, one upper endpoint \(B'=R n\) to be increased to \(A B'\), and the others equal to \(B'\) or \(A B'\). Use current time \(\tau=k_*^j n/Q_0,\ j=0,1,2\), \(x=K\tau,\ q=\lceil n/x\rceil\). Keep the two spectators fixed in their ranges. In the notation \(Z(h;y)=e^{h k(y)}M(h;y)\) of §8.3, for \(x\le h\le8x,\ B'\le z\le A B'\) one has
\[
     \left| Z(h;z)-Z(q h;z/q) \right|\le e^{-K D/2}.             \tag{37}
\]
Moreover
\[
             U_r(2x;z)\le e^{-2D}.                               \tag{38}
\]
In (37) the second reading is on an old spatial length \(z/q\). In particular it gives a way to compare *every* new spectrum to spectra within the old box.

**Proof.** For \(B'/2\le y\le B'\) both \(y,q h\) are old spatial lengths and \(y/q\ge100n\). The shifted comparison as in §8.3 costs at most \(2(r+1)e^{-K D}\) per side in excitation units by (36), since \(h,y/q\ge x\). Use the common additional factor \(e^{-y k(\tau)}\). It makes the two series in \(y\) have nonpositive exponents, since their top rates before that factor are \(k(h)\) and \(k(q h)/q\). It also makes the leading factors in both shifted readings at most one, by decrease of \(k\), \(y\ge h\). Truncating the second \(y\)-series at \(r\) costs at most \(e^{-K D}\). Apply the first comparison of §8.3 on the same nodes as there. Extrapolation up to \(A B'\) costs \(e^{C_A r}\). Restore the second tail, still bounded by \(e^{-K D}\), and remove the common factor. By (28), \(z k(\tau)\le C_{A,R}\log(r+1)\) using the old section \(n\). Increasing \(C_*\) and the threshold on \(r\) gives (37).

The same bounds show \(1\le Z(x;z)\le \exp(C\log(r+1))\), since \(z/q\) is old and \(q x\in[n,2n]\). Thus \(x k(z)\le C\log(r+1)\). Put \(b_0=\max(k(z),q k(z/q))\), so \(x b_0\le C\log(r+1)\). Multiply (37) by \(e^{-h b_0}\) and read the two series as powers of
\[
 U_i=e^{x(k(z)-E_i(z)-b_0)},\qquad
 V_i=e^{x(q k(z/q)-q E_i(z/q)-b_0)} .
\]
They lie in \([0,1]\). The second list may be truncated at \(r\) at additional cost \(\le e^{-K D}\), since \(q h\ge x\). At \(h=x(1+l/m)\), \(0\le l\le2r,\ m=\lceil D\rceil\), use the second comparison of §8.3 on the \(m\)-th roots. This gives \(U_{r+1}<e^{-4D}\). Then
\[
 U_r(2x;z)\le e^{2 x b_0} e^{-4D} Z(x;z)\le e^{-2D}.
\]
The unchanged part of the box satisfies (38) by taking powers in (36). \(\square\)


### 9.3. A common gap along a path

**PROVED.** Under (36) in §9.2, every level on the increased box of energy \(\le D/x\) has zero momentum. Together with (38) this is exactly (36) with \((\tau,D)\) replaced by \((2x,2D)\).

**Proof, logarithmically spaced changes of shape.** Consider one of the intervals \(z_0\le z\le2z_0\) partitioning \([B',A B']\) by consecutive doublings. Set \(y_0=z_0/q\) and use \(z=z_0e^s\), now writing \(s\) for a log ratio only. For \(1\le\lambda\le2\) set
\[
 T=4 q x\lambda,\qquad g(s)=Z(T e^{-s};y_0 e^s),
                          \qquad 0\le s\le\log6 .
\]
For \(p=2,3\) and any two arguments \(s,s-\log p\) in this interval,
\[
                   |g(s)-g(s-\log p)|\le e^{-K D}.               \tag{39}
\]
Indeed the two sections required in the shifted comparison are \(y_0 e^s\) and \(p T e^{-s}\). The first is between \(100 n\) and \(6 A B'/q\le B'\), and the second is between \(4n/3\) and \(16n\), since \(T\in[4n,16n]\) and \(s\ge\log p\). The two shifted times \(T e^{-s},y_0 e^s/p\) exceed \(2x\). By (36) their losses are at most \(2(r+1)e^{-2KD}\) each in excitation units. The exponent from removing that normalization is bounded by \(C\log(r+1)\) from (28), since all lengths are fixed multiples or bounded ratios of \(n\) in this calculation. This proves (39).

For any fixed \(J>1\) there are nodes in \([0,\log2]\), forming a \(1/(Jr)\)-net, each connected to 0 by at most \(e^{C J r}\) steps of (39). Indeed addition of \(\log3\) modulo \(\log2\) uses one upward and at most two downward steps, all within \([0,\log6]\). By the pigeonhole principle among the first \(M+1\) iterates there is a positive integer \(a\le M\) and an integer \(b\) with
\[
          0<\theta=|a\log3-b\log2|\le(\log2)/M .
\]
For \(M\) sufficiently large, \(b\ge0,\ b\le C M\), and \(\theta\ge e^{-C M}\) by \(|3^a-2^b|\ge1\) and the mean value theorem for the log. Taking \(M=\lceil2Jr\rceil\) and using multiples of \(a\) up to \(\lceil(\log2)/\theta\rceil\) such multiples gives the net, in either rotation direction. Include both endpoints, which are compared directly by (39).

At those nodes and uniformly in \(\lambda\), (37) and (39) imply
\[
 \left|Z(4 x\lambda e^{-s};z_0e^s)-Z(4q x\lambda;y_0)\right|
                     \le e^{-K D/3},                              \tag{40}
\]
by taking \(C_*\) large after \(J\). Indeed \(4x\lambda e^{-s}\in[2x,8x]\) on the net and (37) transfers to \(g(s)\). No approximate period on an unlimited length range was used.

**Proof, a positive polynomial locating an empty interval.** Write \(m=\lceil D\rceil\). At a node compare the following bases, including all positions in the first list and at most \(r\) in the second:
\[
 b_i(s)=\exp\left(-\frac{4 x e^{-s}}m[E_i(z)-k(z)]\right),\qquad
 c_i=\exp\left(-\frac{4q x}m[E_i(y_0)-k(y_0)]\right)\quad(i\le r).
\]
Use zero padding. All \(c_i\le2\) for large \(r\), by (28). Truncating on \(y_0\) costs at most \(e^{-K D}\) in (40) by (36) and (28), since \(4q x\ge4x\). Test \(\lambda=1+l/m,\ 0\le l\le 2r\), and let
\[
                   P(w)=\prod_{i\le r}(w-c_i)^2 .
\]
The coefficient norm is at most \(9^r\). Combining (40) at the tested powers and using nonnegativity gives
\[
               0\le\sum_i b_i(s)^m P(b_i(s))\le e^{-K D/4}.      \tag{41}
\]
Choose \(w_0\) in the middle half of \([e^{-12},e^{-8}]\) such that throughout \(|w-w_0|\le c/r\),
\[
                   e^{-12}\le w\le e^{-8},\qquad P(w)\ge e^{-C r}.
 \tag{42}
\]
Here \(c>0,C<\infty\) are numerical constants. For the choice, discard from the middle half the intervals within \(2c/r\) of any node \(c_i\), leaving at least half its length if \(c\) is small. The integral of \(\sum_i \log^+(1/|w-c_i|)\) over that middle half is at most a constant times \(r\) by integrability of the log near zero. Choose a remaining point where the sum is at most \(C'r\). Moving by \(c/r\) reduces no distance by more than a factor two. This proves (42). Since \(m\le 2D\), a single term there would contribute at least \(e^{-24D-Cr}\), excluded by (41) for sufficiently large fixed \(K\) and then \(C_*\). Thus the same interval in (42) is empty at every node.

**Proof, between the nodes.** No \(b_i(s)\) can equal \(w_0\) anywhere on \(0\le s\le\log2\). To see this, set \(A_i(z)=E_i(z)+k(\tau)-k(z)\) as in (1). At a proposed equality the number
\[
                (4x/m)e^{-s} A_i(z_0e^s)
\]
is bounded by \(12+4x k(\tau)/m\le 13\) for large \(r\), by (28). By (1017) the positive \(A_i\) at two nearby points differ by a factor between \(\exp(\pm2|\Delta s|)\), since \(z\ge2\tau\) and the derivative of \(\log(z-\tau)\) with respect to \(\log z\) is at most 2. The zero case obeys the same multiplicative comparisons. Subtracting back \((4x/m)e^{-s}k(\tau)\), the change of the log of \(b_i\) to the nearest node is at most \(C/(Jr)\), and the same bound with a numerical constant holds for \(b_i\) itself. Choose \(J\) once large enough to make this \(<c/r\) in (42). This contradicts the exclusion at the nodes. None of the constants in the choice of \(J\) depend on \(C_*\).

**Proof, passing labels along the interval.** It follows that the positions above \(w_0\) form a separated finite leading group throughout the doubling interval. Their momentum multiset is constant by (1082). Equivalently their energy cutoff is
\[
                  k(z)+\frac{m e^s}{4x}\log(1/w_0).
 \tag{43}
\]
At the first starting point this is at most \(k(z_0)+3m/x<D/\tau\) by (28) and the choice of \(K\). Thus all labels of that group are zero. At the end of any doubling interval the cutoff is at least \(k(2z_0)+4m/x\); at the start of the next it is at most \(k(2z_0)+3m/x\), even with a new choice of \(w_0\). So each next group starts with zero labels. Throughout, (43) is strictly above \(D/x\) since \(k\ge0\). This proves the claimed preservation through all the enlargements, with no assertion of a fixed labeling through an internal level crossing. \(\square\)


### 9.4. Conclusion and consequences for one cube

**PROVED.** Starting at §9.1, apply §§9.2–9.3 on the three axes successively with \(j=0,1,2\). At the end restrict the larger box to \([A n,R A n]^3\) and replace
\[
                     (n,\tau,D)\longmapsto(A n,A\tau,8D).
\]
This preserves (36), with \(\tau=n/Q_0\) at the start of each cycle. The construction is now on the matched continuous lengths and can be iterated indefinitely. All the lower bounds on \(D/r\) are preserved, and there is no upper bound on this ratio in §§9.2–9.3. Since \(R>A\), the consecutive spatial intervals overlap and cover the whole tail. On a cube of side \(s\) in the current interval the heat tail at \(s/2\ge\tau\) is at most \(e^{-D}\), tending to zero as the cycle index increases. Thus (7) holds and (34) follows. \(\square\)

**PROVED (one-side test, linear aspect).** On these data there is a fixed \(d_1>0\) such that, at one sufficiently large physical side,
\[
      \boxed{\quad R_s^6 D(s)\le d_1\quad\Longrightarrow\quad
                           D_v(s')\to0\ \text{for every }v>0 .\quad}          \tag{44}
\]
As before, **any bounded product** suffices if \(D(s)\) is sufficiently small depending on its bound. Indeed in the enlargement at the end of §4 take \(B=eR_s,\ H=K R_s\) for \(K>C_{\rm lin}e\). The log cost \(H^3 W(s)\) is at most one by (2) if the displayed product is sufficiently small, or by (17) for bounded product and sufficiently small \(D(s)\). This meets (34).

There is also a condition directly on the pressure and count, with no reference to \(D(s)\). For a sufficiently small fixed \(c>0\), one occurrence at a sufficiently large \(s\) of
\[
                        M_s(1)^3 W(s)\le c                         \tag{45}
\]
suffices. Use the same enlargement with \(M_s(1)\ge1\) in place of \(R_s\). It costs at most \(H^3 W(s)\) since the starting time is \(s\). This proves (45). In particular (17) forces strong growth in a hypothetical example with arbitrarily small absolute defect but no successful test. Along every such sequence one must have \(R_s D(s)^{1/6}\to\infty\).


## 10. Using the spread of the low energies in the early enlargements

**PROVED below.** The exponent in (44) can be decreased to **every \(\gamma>5\)**. More precisely, there is a \(c_\gamma>0\) such that a single sufficiently large side with
\[
               \boxed{\quad R_s^\gamma D(s)\le c_\gamma\quad}     \tag{46}
\]
implies \(D_v(s')\to0\) for every fixed \(v>0\). This part uses §5, the zero-label argument of §6, and the propagation method in §§9.2–9.4. For the bounded-rank case one may simply use (10).

The reason for the saving is that the cost of positive moment comparison need not yet be paid for the whole rank. Near a cluster one can match just a few moments. The remaining positions can be treated individually. A polynomial testing the number of low energies can also test their variance, so this advantage persists into the next comparison. It is important to recenter the variance at each section, allowing a common shift of the low energies.

### 10.1. Bounds kept in one step

Use the boxes of §9.2. We now write \(\mu=D/\tau\), and let \(\mathcal L\) be the list of positions of \(E\le\mu\) on each section. Put
\[
 {\cal V}(\mathcal L)=\min_{\theta\in\mathbb R}
                 \sum_{i\in\mathcal L}(E_i-\theta)^2.
\]
In this section \(D\) is again an error exponent, not the defect. For a small fixed \(\xi>0\) and \(k_*=2K\) sufficiently large, let
\[
   \tau'=k_*\tau,\qquad \mu'=\xi\mu,\qquad D'=\xi k_*D .
\]
Write \(\mathcal L'\) for the list up to \(\mu'\). The input bounds on the current box are
\[
 \begin{gathered}
 D\ge C_6\log(2r),\qquad M(\tau)\le r+1,\quad
 |\mathcal L|\le r,\quad \mathbf k_i=0\quad(i\in\mathcal L),\\
                     {\cal V}(\mathcal L)\le \rho D\mu^2
 \tag{47}
 \end{gathered}
\]
with \(\rho>0\) small. The constants may depend on the fixed shape factors. The choices of \(\xi\) below can be made **before** taking \(K\) large. Then choose \(Q_0,R\) as in §9.1 and \(\rho\) sufficiently small and \(C_6\) sufficiently large after them.

**PROVED (one-step assertion).** Throughout the increased box the outputs are
\[
 \begin{gathered}
 |\mathcal L'|\le r,\qquad
      \mathbf k_i=0\quad(i\in\mathcal L'),\qquad
 \sum_{i\notin\mathcal L'} e^{-\tau' E_i}\le e^{-D'/4},\\
 \sup\frac{{\cal V}(\mathcal L')}{V^2}
 \le 2\sup\frac{{\cal V}(\mathcal L)}{V^2}
              + C\mu^2 n^{-6}\exp(-c D).
 \tag{48}
 \end{gathered}
\]
The first supremum is on the enlarged box, the second on the input box. Here \(V\) is the actual spatial volume at the point of each supremum. Positive constants \(c,C\) can depend on all the fixed choices except that \(c\) need not depend on \(C_6\). This assertion does not yet impose the last part of (47) at the next step.

**Proof, sparse approximation in the extrapolation.** Use \(x=K\tau,\ q=\lceil n/x\rceil,\ B'=R n\) as in §9.2. At time \(t\ge\tau\) the input mass outside \(\mathcal L\) is at most \((r+1)\exp[-(t-\tau)\mu]\). Bound (28) holds unchanged. In particular (39) holds since the times there are at least \(2x\), increasing \(C_6\) to absorb \(O_{A,R,Q_0}(\log(2r))\) in the logarithm.

We claim (37) under (47). The proof on \(B'/2\le y\le B'\) is the same shifted comparison, now with error at most \(\exp(-3KD/4)\) including the cost of omitting all positions outside \(\mathcal L\) in the second reading. Here \(K\) is large, using the just stated tail bound, and we retain the factor \(\exp[-y k(\tau)]\). For each \(h\in[x,8x]\) the relevant old list for the second reading is at \(q h\). Let \(\theta\) be its low mean. For a fixed small \(\nu>0\) put \(l=\lfloor \nu D\rfloor\), increasing the lower bound on \(D\) so \(l\ge \nu D/2\). Pick \(a_0>0\) sufficiently small. Outside the band \(|E_i-\theta|\le a_0\mu\) there are at most \(\rho D/a_0^2\le l\) low nodes, by choosing \(\rho\) last. Keep them. Inside it, replace the list by a positive measure on at most \(l\) of its nodes matching the moments of orders \(0,\ldots,l-1\). To do this whenever there are more nodes, take a linear dependence of their moment columns and move the positive weights along it until one first vanishes. The constant row ensures that the total weight is unchanged and the dependence has both signs. Iterate.

For all \(B'/2\le z\le A B'\) the absolute error from this replacement in the normalized second series is at most
\[
                2r\,\frac{(A R Q_0 a_0 D)^l}{l!}.
\]
Use Taylor's formula for \(E\mapsto e^{-(z/q)E}\) on nonnegative energies around \(\theta\), noting \(z\mu/q\le A R Q_0 D\); the common prefactor is at most 1. For any fixed \(\nu\), choose \(a_0\) so small that this is at most \(\exp(-2KD)\), by \(l!\ge(l/\exp(1))^l\). The resulting series is on at most \(2l\) nonpositive rates in \(z\), with positive weights. The first moment comparison in §8.3 costs at most \(\exp(C_A\,2l)\), using \(2l\) in place of \(r\). Choose \(\nu\) small first so this cost is at most \(\exp(KD/16)\), then \(a_0,\rho\) as indicated. Undo the approximation at \(z\), restore the omitted tail and remove the common factor, costing only \(\exp(C_{A,R}\log(2r))\) in the last step. This proves (37). As there, \(Z(x;z)\le\exp(C\log(2r))\) and \(x k(z)\le C\log(2r)\) throughout the new interval.


**Proof, the low count and its variance.** At \(z\) in the new interval let \(v=z/q\), \(b_0=\max(k(z),q k(v))\), \(M_0=\lceil KD\rceil\). Compare the nodes
\[
 b_i=\exp[-x(E_i(z)-k(z)+b_0)/M_0],\qquad
 c_i=\exp[-x(q E_i(v)-q k(v)+b_0)/M_0].
\]
They lie in \([0,1]\). By (37) their power sums at orders \(M_0,\ldots,2M_0\) differ by at most \(\exp(-KD/2)\), using \(h=x(1+l/M_0)\) and the common factor \(\exp(-h b_0)\). Also \(x b_0\le C\log(2r)\). Thus \(\mathcal L'\) on \(z\) has \(b_i\ge\exp(-2\xi)\) for \(C_6\) large enough.

Use
\[
 B_*(w)=w^{M_0}\sum_{j=0}^{J_0}
       \binom{M_0+j-1}{j}(1-w)^j,\qquad J_0=\lceil\sqrt \xi\,M_0\rceil .
\]
On \([0,1]\) this is between 0 and 1, by the infinite negative-binomial series for \(w>0\) and continuity at 0. When \(w\ge\exp(-2\xi)\), it is at least \(1-\exp(-c_\xi M_0)\). Indeed the missing tail is at most
\[
          2^{-J_0}\left(\frac{w}{2w-1}\right)^{M_0},
\]
by doubling the argument \(1-w\) in the series, and the log of the ratio is \(O(\xi)\). The absolute coefficient sum is at most \(\exp(KD/16)\) for sufficiently small \(\xi\) and large \(D\), since it is bounded by
\[
 \sum_{j\le J_0}\frac{[2(M_0+J_0)]^j}{j!}
      \le (J_0+1)\frac{[2(M_0+J_0)]^{J_0}}{J_0!}
\]
whose logarithm is \(O(\sqrt \xi\,\log(1/\xi)\,M_0)\) for fixed small \(\xi\) and large \(M_0\). Both \(B_*(w)\) and \(B_*(w)(w-b)^2\), \(0\le b\le1\), use only the compared powers, with at most a factor four increase of this coefficient bound.

Consequently for either polynomial the sum over the new list differs from the sum over the **old low** list at \(v\) by at most \(\exp(-c K D)\). Indeed the old part above cutoff costs at most the coefficient norm times the sum of \(c_i^{M_0}\) on that part, at most \((r+1)\exp[-(q x-\tau)\mu]\) before paying the norm. For the first polynomial we get
\[
 (1-\exp(-c_\xi M_0))|\mathcal L'(z)|\le r+\exp(-cKD).
\]
The list length is an integer, so it is at most \(r\) for \(C_6\) sufficiently large. The tail at \(2x=\tau'\) on \(E>\xi\mu\) is at most \(M(x;z)\exp(-\xi\mu x)\le\exp(-D'/4)\), using (37)'s count bound. On unchanged sections the new low list is a subset of the old, and the same tail estimate follows from \(M(\tau)\le r+1\).

For the second polynomial use for \(b\) the mean of the old low \(c_i\)'s. Denote by \({\cal V}\) also the minimum sum of squared deviations for a finite list of numbers. Then
\[
 {\cal V}(b_i:i\in\mathcal L'(z))
 \le (1-\exp(-c_\xi M_0))^{-1}
   \left[{\cal V}(c_i:i\in\mathcal L(v))+\exp(-cKD)\right].
\]
A map with Lipschitz constant \(L_1\) costs at most \(L_1^2\) in \({\cal V}\), by comparison to its value at the old mean. The log on the new low nodes costs at most \(\exp(2\xi)\) in Lipschitz constant. The exponential defining the old \(c_i\) has derivative in energy of magnitude at most \(q x/M_0\). Hence
\[
 {\cal V}(\mathcal L'(z))
 \le 2q^2{\cal V}(\mathcal L(v))+C\mu^2\exp(-cKD)
\]
for sufficiently small \(\xi\) and large \(D\), since \(M_0/x\le 2\mu\). The volume at \(z\) is **exactly** \(q\) times that at \(v\). On unchanged sections deleting entries cannot increase the minimum sum of squares. This proves the variance estimate in (48).


**Proof, a gap without using the whole rank.** Repeat the log-length argument of §9.3 with
\[
                            m=\lceil \xi K D\rceil .
\]
Use a \(1/(Jm)\)-net instead of a \(1/(Jr)\)-net. Its construction costs at most \(\exp(C J m)\) steps with a numerical \(C\). The constant \(J\) needed below is numerical. Thus for small enough \(\xi\) we retain (40) from (37) and (39). At each node use the bases \(b_i(s),c_i\) from §9.3 with this \(m\), retaining just the low list on \(y_0\). Truncation there costs at most \(\exp(-KD)\) by the old tail bound and (28).

Form the polynomial of §9.3 with the following smaller list of roots. Among the old low \(c_i\)'s retain the ones with energies outside \(|E_i-\theta|\le a_0\mu\) for the old low mean \(\theta\) at \(y_0\). There are at most \(l=\lfloor\nu D\rfloor\) such roots. Add \(l\) copies of the node corresponding to \(\theta\). Use each listed root twice as in §9.3. These nodes are at most 2 by (28) and the choice of \(C_6\). Take \(\nu\) small enough that \(4l\le m\). The polynomial has coefficient norm at most \(9^{2l}\), and the sum of \(c_i^m P(c_i)\) on the old low list is at most
\[
 r\exp(C\log(2r))\, 2^{2l}
                  \left(\frac{8q a_0}{\xi}\right)^{2l}.
\]
Indeed an unretained node has distance at most \(8 q x a_0\mu/m\) to the added root by differentiation of the exponential, and \(c_i^m\le \exp(4 q x k(y_0))\). Take \(a_0\) even smaller if necessary, then \(\rho\) so \(\rho D/a_0^2\le l\). The last display is at most \(\exp(-KD)\) uniformly since \(q\) has a fixed upper bound. Combining the polynomial with the tested powers in (40) therefore gives
\[
                    \sum_i b_i(s)^m P(b_i(s))\le\exp(-K D/4).
\]

The choice (42) now gives radius \(c/m\) and polynomial lower bound \(\exp(-C m)\), with numerical \(c,C\), since there are at most \(m\) roots even counting multiplicity. A single term in that interval would cost at least \(\exp[-(12+C)m]\), too much for small \(\xi\). Between nodes the proof after (42) gives the numerical log-slope bound there, since \(4x k(\tau)/m\le1\) for \(C_6\) large. This uses the same choice of a sufficiently large numerical \(J\), independent of \(\xi\). Thus the common barrier (43) applies with this \(m\). At the initial point it is at most \(k(z_0)+3m/x<\mu\) for small \(\xi\) and sufficiently large \(C_6\). At every point it is above \(\xi\mu\). The overlaps between doublings are exactly as in §9.3. The low positions of the new section thus have zero label.

This completes (48). In these choices the restrictions on \(\xi\) used numerical constants in (39)–(43), the net size, the root estimate per degree, and the two elementary bounds for \(B_*\). In particular they do not require \(\xi\) to shrink as \(K\) grows. After \(\xi,K,Q_0,R\), first take \(\nu\) small enough for both uses, then \(a_0,\rho\) small enough, and \(C_6\) large enough for the log costs. \(\square\)


### 10.2. Iteration from one cube

**PROVED.** Work in the units of §5 with \(s\) as unit, \(r\) as in (3). It suffices to consider \(r\) arbitrarily large and \(0<\delta=D(s)\le r^{-\gamma}\). In fact \(R_s\ge M_s(1/8)\ge r/2\), so (46) gives this bound by choice of \(c_\gamma\). For \(r\) below any required fixed threshold, \(R_s\le C r\) when \(\delta\) is small, since \(m_2\ge r/4,\ m_1\le r+C\delta\); then use (10) after decreasing \(c_\gamma\). Zero defect is covered by (10).

Fix \(\xi\) as above and take \(K\) so large that \(\xi k_*>1\) and
\[
        \frac{\log(2k_*^5/\xi^3)}{\log(\xi k_*)}<\gamma .             \tag{49}
\]
This is possible since the ratio tends to 5. Take the remaining fixed constants as in §10.1. Start with time \(\tau_0\) a sufficiently large **constant**, \(n_0=Q_0\tau_0\), and \(D_0=C_7\log(2r)\) with \(C_7\ge C_6\) fixed. First choose \(C_7\) large enough that the exponential error \(\exp(-cD_0)\) in (48) is at most \(r^{-\gamma-2}\). Then choose \(\tau_0\) so large that \(2 C_7/\tau_0<\gamma/2\).

The application in §5, including (16), gives the bounds throughout the fixed box \([n_0,R n_0]^3\) with a constant depending on that box. The first \(r\) positions satisfy
\[
            \max_{i\le r}E_i\le C\sqrt\delta,\qquad
            \min_\theta\sum_{i\le r}(E_i-\theta)^2\le C\delta .
\]
Indeed the common subtraction cancels in differences, and subtracting the mean minimizes the square sum. The \((r+1)\)-st energy is at least \(\log(1/\delta)-C\), by the small tail at a time below 1 and the bound on the first centered exponent. Thus the low list for \(\mu_0=D_0/\tau_0\) is precisely the first \(r\) for large \(r\). The count at \(\tau_0\) is at most \(r+1\) by the same tail bound, as the top centered exponent times the earlier time is bounded. All low labels vanish by the separated paths of §6. We have the initial (47), with the variance divided by squared volume bounded by \(C r^{-\gamma}\).

Count single-axis steps by \(j=0,1,\ldots\), restricting the box after every third step as in §9.4. Then
\[
 \begin{split}
 \tau_j&=k_*^j\tau_0,\quad D_j=(\xi k_*)^j D_0,\quad
 \mu_j=\xi^j\mu_0,\\
 n_j&=n_0 k_*^{3\lfloor j/3\rfloor}.
 \end{split}
\]
Use the current lower spatial endpoint \(n_j\). Stop at the first positive multiple of three \(j\) with \(D_j\ge4 C_* r\), with \(C_*\) the constant of §9. As long as the steps are applicable, (48) shows that the supremum of the low variance divided by \(V^2\) is at most \(C\,2^j r^{-\gamma}\). Indeed \(\mu_j^2\le C\log^2(2r)\), \(n_j\ge n_0\), and iterating the additive errors with that common upper bound gives a geometric sum after taking out \(2^j\). Restricting a box cannot increase the supremum.

At every such step, including the stopping index, \(V^2\le C k_*^{6j}\). The ratio of the unnormalized low variance to \(D_j\mu_j^2\) is therefore at most
\[
       C r^{-\gamma}\,(2 k_*^5/\xi^3)^j/(D_0\mu_0^2) .
\]
This tends uniformly to zero by (49), since \(j\le\log(4 C_* r/D_0)/\log(\xi k_*)+3\) for large \(r\). Hence the last inequality of (47) is preserved by induction. The others follow directly from (48). At the stopping index the tail after \(r\) is at most \(\exp(-D_j/4)\); every level of energy \(\le D_j/(4\tau_j)\) is in the low list and has zero label. This gives precisely (36) with exponent \(D_j/4\) and time \(n_j/Q_0\). Sections 9.2–9.4 finish the proof of (46). \(\square\)


## 11. An additive limit and a divisibility obstruction

**PROVED in §§11–14 below, conditional on the matched inputs.** Write
\[
             U(s)=F(s;s^3),\qquad W(s)=s^4p_3(s,s,s).
\]
There is no small constant in the first assertion:
\[
 \boxed{\begin{array}{l}
  \displaystyle\limsup_{s\to\infty} U(s) W(s)<\infty
       \quad\Longrightarrow\quad \sup_{s\text{ large}} U(s)<\infty .\\[2mm]
  \text{If in addition }\displaystyle\liminf_{s\to\infty}W(s)=0,
       \quad\text{then }D_v(s)\longrightarrow0\text{ for every fixed }v>0 .
 \end{array}}                                                     \tag{50}
\]
One may use \(M_s(1)W(s)\) in the hypothesis instead, because \(M_s(1)\ge1\) and \(U=e^W M_s(1)\). This is a different use of pressure from (45). Under a bound on the product with the first power of the count we will exclude arbitrarily late first upward crossings of half-integers, even if the bound is large.

The mechanism is **integer multiplicity after taking a long-section limit**. There are two limits. First subtract a diverging count, keeping all order-one changes, without dividing by that count. In two directions of this additive limit the traces with an axial shift concentrate near rational shifts as the spatial direction gets long. I use estimates on the whole circle, including between rationals. The Fourier coefficients in the long-section limit are still heat sums with integer multiplicities, sampled at a real momentum and a system of integer residues. Changing a single prime component of the residues shows that the multiplicities have to be divisible by every prime.

### 11.1. Compact shapes at a first crossing

**PROVED.** Suppose \(U W\le C\) on a tail and \(U\) is unbounded. Take \(s_n\to\infty\) first crossings from below, starting at a fixed sufficiently large side, of
\[
                       U_n=U(s_n)\in\tfrac12+\mathbb Z,\qquad U_n\to\infty .
\]
Write \(F_n(t;\mathbf b)=F(s_n t;s_n\mathbf b)\), with corresponding rescaled quantities as in §1. For the leading exponent write \(\beta_n(\mathbf b)=V p_{3,n}(\mathbf b)\). The following statements hold uniformly on each compact box of strictly positive lengths:
\[
 \begin{split}
 &U_n \beta_n(\mathbf b)=O(1),\quad
       F_n(t;\mathbf b)=U_n+O(1),\\
 &\sum_{E_{n,i}\le1} E_{n,i}(\mathbf b)
       +\sum_{E_{n,i}>1} e^{-t E_{n,i}(\mathbf b)}=O(1).
 \end{split}                                                       \tag{51}
\]
In particular these are absolute bounds after subtracting \(U_n\). Constants may depend on the compact box.

**Proof.** By (8), \(dU/d\log s\le 4C\) on the tail. For any fixed \(0<a<1\), \(U_n-4C\log(1/a)\le U(s_n a)\le U_n\) for large \(n\), using the first crossings. Monotonicity from the shortest length, decreased to 1 if necessary, now gives the bound on \(U_n\beta_n\), also for all fixed shorter comparison lengths. At the unit section,
\[
       U_n-O(1)\le M_n(1;1^3)
                 \le M_n(a;1^3)\le U_n+O_a(1).
\]
For the first inequality use \(W(s_n)\le C/U_n\). For the last, increase the last three sides of the cube at \(s_n a\) as in §3. The cost factor is at most \(\exp[(a^{-3}-1)W(s_n a)]\). Comparing the heat weights at \(a\) and 1 gives (51) at that section for every positive time, using \(a\) sufficiently small.

On a compact box, the ordered estimates in both directions of (1017), with a smaller fixed reference length, give
\[
       c_I E_{n,i}(1^3)-C_I/U_n
       \ \le E_{n,i}(\mathbf b)\le\
             C_I E_{n,i}(1^3)+C_I/U_n                              \tag{52}
\]
with \(c_I>0\). The corrections \(k\) are bounded by \(\beta_n\) there. There are \(r_n=U_n+O(1)\) positions with \(E_{n,i}(1^3)\le1\), by (51) at the unit section. Their energies have bounded sum everywhere on this box. The remaining positions have bounded heat sum at each positive time by the lower estimate in (52) and (51) at a sufficiently early time. This proves (51), using \(e^{t\beta_n}=1+O(1/U_n)\). \(\square\)

**PROVED (limits).** Extract a subsequence on which
\[
 F_n(t;\mathbf b)-U_n\longrightarrow \Phi(t;\mathbf b),\qquad
 U_n\beta_n(\mathbf b)\longrightarrow K(\mathbf b),\qquad
 r_n-U_n\longrightarrow b_* \in\tfrac12+\mathbb Z.                  \tag{53}
\]
The functional limits are locally uniform. Indeed the first two families are separately convex in each of their length arguments by time reading, for the second by opening time in the log per unit time. Local bounds give local equicontinuity by one-dimensional secants. Use compactness on nested boxes, and discreteness for the last sequence. The same argument on any compact interval of the spatial diagonal, using (51), gives
\[
               K(y,y,y)\le C/y,\qquad
               \Phi(y;y^3)\le4C\log y\quad(y\ge1).               \tag{54}
\]
Here \(U(s_n y)/U_n\to1\) and \(U(s_n y)W(s_n y)\le C\).

Index the energies by offsets \(j=i-r_n\in\mathbb Z\) for all eventually available positions, using the missing-position convention. Take further limits of \(E_{n,r_n+j}(1^3)\) in \([0,\infty]\) for every fixed \(j\). Denote the indices with limits strictly between zero and infinity by \(\mathcal I\). At every other section the same indices survive, by (52). After extraction their limits \(\lambda_j(\mathbf b)\) are continuous, locally uniform and satisfy, for \(0<y\le z\) with fixed spectators,
\[
        \frac y z\lambda_j(y)\le\lambda_j(z)
                                  \le\frac z y\lambda_j(y).       \tag{55}
\]
Indeed use (1017) first for a fixed positive reference \(v<y\), and then let \(v\) decrease to zero after taking the limit. For compactness before passage, (1017) with fixed \(v\) gives equicontinuity on a strictly smaller box away from \(v\) for bounded energies, since the corrections \(k\) are uniformly \(O(1/U_n)\) and continuous with uniformly bounded local Lipschitz constants by convexity. One can also first extract values on a countable dense set and apply the multiplicative bounds with the vanishing additive error. The number of surviving entries in any compact subinterval of \((0,\infty)\) is finite, locally uniformly in \(\mathbf b\), by (51)–(52). All such entries are seen at finite offsets because on the unit section the number between any two fixed strictly positive finite energy cutoffs is bounded.

In the following sums \(\sum_{j\le0}\) and \(\sum_{j>0}\) over \(\lambda\) mean only \(j\in\mathcal I\). With a real function \(a\) of the spatial section we have
\[
 \begin{split}
 \Phi(t;\mathbf b)&=t a(\mathbf b)+G(t;\mathbf b),\\
 G(t;\mathbf b)&= b_*+
      \sum_{j\le0}\big[e^{-t\lambda_j(\mathbf b)}-1\big]
                     +\sum_{j>0}e^{-t\lambda_j(\mathbf b)},\\
 a(\mathbf b)&=\lim_{T\to\infty}\Phi(T;\mathbf b)/T
                                               \le K(\mathbf b).
 \end{split}                                                       \tag{56}
\]
Here \(G\) is different from the log used in §3. The subtraction of 1 in the first sum is essential. There could be infinitely many energies tending to zero. The two series converge locally uniformly and the sum of \(\lambda_j\) in the first is finite.

**Proof of (56).** By (51)–(52) we can extract local uniform limits of the sums of energies over \(i\le r_n\). For detail, they are bounded on compact sets, and (1017) supplies a common modulus there after summation. The term from changing \(k\) is bounded because \(r_n k\) is locally bounded and locally uniformly Lipschitz. Equivalently, their convergence at each point follows from the formula below with \(t=1\). By nonnegativity, the limit is \(\sum_{j\le0}\lambda_j\) plus a nonnegative remainder \(b_0(\mathbf b)\). For the \(i\le r_n\) summands subtract both 1 and the linear term from the heat exponential. The remainder for small \(E\) is \(O(t^2 E^2)\), so the part at \(E\le\epsilon\) costs \(O(\epsilon)\) on compact boxes by the bounded sum. At \(i>r_n\) the heat tail at arbitrarily high energy is negligible by an earlier-time bound, and (52) bounds the energies away from zero there. Thus the limiting formula follows with \(a=K-b_0\). Local uniform convergence of the first limiting series follows also from (55), summability at one section and comparison on compact sets. Finally \(G(T;\mathbf b)/T\to0\) by dominated convergence, using \(0\le(1-e^{-T\lambda})/T\le\lambda\). This proves (56). \(\square\)


### 11.2. The shifted additive limit

**PROVED on the translation inputs.** Use (1082) and (24) on the same matched choices. Surviving occurrences in (56) have integer momentum labels, as a multiset on each energy eigenspace. These satisfy
\[
                    |k_j|\le C b_j\lambda                         \tag{57}
\]
where \(j\) here is a direction index. They are locally constant as multisets on separated groups of positive finite energies. To see this, on a compact shape set every bounded positive energy interval has uniformly bounded labels by (24), since \(k(\delta_0 b_j)\) in that estimate is \(O(1/U_n)\). At a fixed shape take a finite isolated group and separate it from the rest also at nearby shapes, by (51)–(52) and locally uniform convergence of the levels at the relevant offsets. The matched labels are constant as a multiset on such a neighborhood for large \(n\). Extract on a countable basis of these small boxes with rational cutoff intervals and on all three directions together. The assignments agree by refinement because the original multiset assignments did. This gives the assertion including at collisions. The prelimit energies tending to zero on such a box have only zero labels, by (24).

Fix two spectators for the remainder of §§11–13, suppress them, and write \(Y\) for the remaining spatial side, \(k\) for the integer label in that direction. Include all multiplicities in sums indicated by \(\lambda,k\). For \(\theta\) mod 1 define
\[
 \Phi_\theta(t;Y)=
       \Phi(t;Y)+\sum_{k\ne0}
             (e^{2\pi i k\theta}-1)e^{-t\lambda(Y)} .              \tag{58}
\]
This is the limit of the shifted trace minus \(U_n\), with no change in the affine term. Indeed (57) separates the displayed list from zero locally, (24) does so also before passage, and (51) at an earlier time handles the high tail. The function is real and even in \(\theta\) by reflection of the axis, or by the nonnegative shifted integrals before passage and complex conjugation. The ordinary reading is \(\Phi_0=\Phi\).

For \(l,q\) coprime and \(l l'\equiv1\bmod q\), the exact relation used below is
\[
                \Phi_{l/q}(t;Y)=\Phi_{l'/q}(Y/q;q t).             \tag{59}
\]
Use the matched Wilson period exchange of src/build.md lines 16791–16800 and 17769–17773. Indeed the time period with displacement \(lY/q\) and the pure period \(Y\) generate a pure period \(qt\) in the first direction and a period of length \(Y/q\) in the second with displacement \(l't\) in the first. These two generate the full period lattice by equality of areas. This calculation needs no primality. Round with divisibility at fixed integers as in (1082), then use (58). A sign reversal of the shift does not matter. Both readings subtract the very same \(U_n\).

### 11.3. Estimates uniform in the long side

**PROVED.** Keep only the variable length \(Y\) in the notation for \(a\) in (56). There are a real \(d\) and a nonnegative function \(\kappa\) with
\[
 a(Y)=dY+\kappa(Y),\qquad Y\kappa(Y)\text{ nonincreasing}.
                                                                    \tag{60}
\]
For \(t,Y\) bounded below by any fixed \(c>0\), define
\[
 B(A)=\Phi(\sqrt A;\sqrt A),\qquad
         f_Y(t,\theta)=\Phi_\theta(t;Y)-B(tY).
\]
Then, with constants allowed to depend on \(c\) and the fixed spectators,
\[
 \begin{split}
 |f_Y(t,\theta)|&\le C_c\max(Y/t,t/Y),\\
 \sum_{k\ne0} (1+t\lambda)^m e^{-t\lambda(Y)}
                &\le C_{c,m} Y/t \qquad(m\ge0\text{ fixed}),\\
 \lim_{Y\to\infty}f_Y(t,0)/Y&=\kappa(t) \qquad(t>0\text{ fixed}).
 \end{split}                                                       \tag{61}
\]
In particular the first estimate at a rational shift is much better after (59) if the exchanged pair is closer to a square. This use of \(B\) avoids any need to bound the unshifted additive limit at a large square by a constant.

**Proof, two orders.** By (55) and the absolute convergence in (56), for \(0<y\le Y\)
\[
          G(tY/y;Y)\le G(t;y)\le G(ty/Y;Y).                      \tag{62}
\]
In the differences the constants and all the \(-1\)'s cancel term by term. For \(Y\ge t\), comparison along the same area gives
\[
 \begin{split}
   G(Y;t)&\le G(\sqrt{tY};\sqrt{tY})\le G(t;Y),\\
   0\le G(t;Y)-G(Y;t)&=Y a(t)-t a(Y).                            \tag{63}
 \end{split}
\]
The equality is crossing of \(\Phi\). Thus \(a(t)/t\) is nonincreasing. Its limiting value \(d\) at infinity is finite, since \(a(t)=\lim_{R\to\infty}\Phi(t;R)/R\) is a finite convex function of \(t\) and hence has an affine lower bound. Put \(\kappa(t)=a(t)-dt\ge0\). By (56),
\[
                    G(t;Y)/Y\longrightarrow\kappa(t)
                          \qquad(Y\to\infty).
\]
For \(T\ge t\) take \(Y/y=T/t\) in the first inequality of (62), divide by \(y\) and send \(y\) to infinity. This proves (60). In (63) the difference is at most \(C_c Y/t\). Also \(G(R;R)\) is nonincreasing by (62) and \(G(R;R)/R^2\to0\), since \(G(R;R)\ge G(R^2;1)\) for \(R\ge1\) and (56) applies. Hence \(B(A)/A\to d\). This proves the last estimate of (61), and its first one at zero shift follows from (63) and (60) after including the affine terms. For \(t>Y\) use symmetry.

**Proof, charging a moving occurrence.** For \(u>0\) the label bound gives \(k\ne0\Rightarrow\lambda(Y)\ge c_0/Y\) for some \(c_0>0\). We claim
\[
              \#\{k\ne0,\ \lambda(Y)\le u\}
                          \le C Y(u+u^3)\qquad(Y\ge c).           \tag{64}
\]
Take \(uY\ge c_0\), else the count is zero. Choose a fixed \(\epsilon>0\) with \(\epsilon<c_0,\ \epsilon<1/2,\ c_0^2/\epsilon>2\) and put \(t=\epsilon/u\le Y\). Along the path \(t\le y\le Y\) each ordered
\[
                      (tY/y)\lambda_j(y)
\]
is nonincreasing, by (55). At \(y=t\) any moving value is at least \(Y c_0/t>2\), whereas each occurrence counted in (64) has final value \(\le\epsilon\). In particular
\[
 G(t;Y)-G(Y;t)\ge
        (e^{-\epsilon}-e^{-1})\,\#\{k\ne0,\ \lambda(Y)\le u\}.
                                                                    \tag{65}
\]
Here is a justification in case of collisions. For each threshold \(w\in(\epsilon,1)\) away from endpoint values, count the indices crossing it downwards. There are only finitely many relevant positions by (55) and local finiteness away from zero. At least as many indices cross as there are moving entries counted at the end. Indeed no moving entry is below \(w\) at the start. At any path point all values in a sufficiently small group at \(w\) have a common fixed multiset of labels, and every value in that group is nonincreasing in the ordered listing. More explicitly, on a small neighborhood of a point of equality, at arguments left of that point all members of the equality group have values \(\ge w\), and on the right all have values \(\le w\). The count of labels below the threshold can only change by entries in that group. To avoid any equality interval, omit the countable set of \(w\)'s at which any ordered value is constant on a nontrivial subinterval. Then each of the finitely many relevant indices meets the threshold at most once, and all entries meeting it at a given point pass together. Entries near zero never have a moving label by (57), uniformly along this fixed path. This proves the count assertion for almost every \(w\). Integrate it with \(e^{-w}dw\) and use termwise nonnegativity in the difference in (63), proving (65).

By (63) the left side is at most \(Y\kappa(t)\). For \(t\ge1\), \(\kappa(t)\le C/t\). For \(0<t<1\) use \(a(t)\le K(t)\le C(t^{-3}+1)\), the latter from (53), monotonicity of the three-period pressure and \(U(s_n b)/U_n\to1\) at every fixed \(b>0\). Indeed with the two spectators fixed, the spatial volume is proportional to \(t\) and the density at the shortest length is \(O(\min(t,B_1,B_2)^{-4})\) after multiplication by \(U_n\), where \(B_1,B_2\) are the two spectators. This proves (64). Integrating the count against the heat kernel at \(t/2\) gives \(O(Y/t+Y/t^3)\), and the remaining exponential absorbs the polynomial. This proves the second estimate of (61), and completes the first by (58). \(\square\)

**PROVED (continuity at changing large lengths).** Uniformly for \(t\) in compact positive intervals, \(w\) in compact real intervals, \(Y\to\infty\), the quantities
\[
                      Y^{-1} f_Y(t,w/Y)
\]
change by \(o(1)\) under \(o(1)\) changes of \(t,w\) and a relative \(o(1)\) change of \(Y\).

**Proof.** For the unshifted term \(\Phi(t;Y)/Y\) the convergence to \(a(t)\) is locally uniform in \(t\) by convexity and finite pointwise convergence. Use also \(B(A)/A\to d\). In the shift difference in (58) first restrict to energies \(\le R\) using a continuous cutoff equal to one up to \(R\), zero above \(2R\), and piecewise linear between. The discarded heat cost divided by \(Y\) tends uniformly to zero as \(R\to\infty\) by (61) at half time. For a relative change of \(Y\) by \(\delta\) small, the values of \(\lambda\) in this range change by \(O(R|\delta|)\) along the fixed labels. To see the comparison, for each nonzero \(k\) order the sublist of that label from its lowest value, using (57) to exclude accumulation at zero. Each finite ordered position is continuous, by the separated-group assertion of §11.2. At every point the positions with its current value split nearby among entries obeying (55) from that value. Thus the same two bounds hold locally from the point for this ordered position. They continue on the path by taking the last endpoint to which the bounds from a starting point hold and applying the local bounds there. They also prevent escape to infinity or to zero at any finite endpoint, so the position continues throughout. The number of relevant labels with multiplicities is \(O_R(Y)\) by (64), and \(|k|/Y=O(R)\) by (57). This proves the stated continuity for the truncated sum and hence the result. \(\square\)


## 12. Resolving the angular trace on long sections

### 12.1. Between rational shifts

**PROVED.** Put \(N=Y/t\ge1\) and define
\[
 b_N(\theta)=\min_{(q,l)\in\mathbb Z^2\setminus\{(0,0)\}}
                \max(|q|,N|q\theta-l|).
\]
Then \(1\le b_N(\theta)\le C\sqrt N\) by the pigeonhole principle applied to multiples of \(\theta\) through \(\lceil\sqrt N\rceil\). For any fixed \(t_0>0\), uniformly in \(t\ge t_0,\ N\ge1\), there is a bound
\[
          |f_Y(t,\theta)|\le C_{t_0}\,
                         N b_N(\theta)^{-7/4}.                   \tag{66}
\]
The power \(7/4\) is convenient. What matters for a mean-square approximation is that it exceeds 1.

**Proof.** At a reduced fraction \(l/q,\ 1\le q\le C_0N\), (59) and (61) give
\[
   |f_Y(t,l/q)|\le C_{t_0,C_0}
                   \left(N/q^2+q^2/N\right)                      \tag{67}
\]
since \(Y/q\ge t_0/C_0,\ qt\ge t_0\). The reference \(B(tY)\) is unchanged. For every fixed positive integer \(m\), (57)–(58) and (61) imply
\[
       \left|\frac{d^m}{dh^m}f_Y(t,\theta+h/N)\right|
                                          \le C_{m,t_0}N.         \tag{68}
\]
Indeed \(|k|/N\le C t\lambda\). We need nodes both close and sufficiently separated to use (68).

Write \(b=b_N(\theta)\), let \(\sigma=1/8\), \(Q=N b^{-1+\sigma}\). For \(b\) large we claim that for each \(|h|\le1\) there is a reduced \(l/q\) with
\[
           Q/2\le q\le2Q,\qquad
           |N(l/q-\theta)-h|\le C b^{-\sigma/2}.                 \tag{69}
\]
To prove it use the planar lattice \(\{(q,N(q\theta-l))\}\), of covolume \(N\). A shortest nonzero vector \(v\) in the maximum norm has norm \(b\), is primitive and extends to a basis \(v,w\) by Bézout's identity. By adding an integer multiple of \(v\) to \(w\), arrange that \(|w|\le C N/b\) in Euclidean norm, using its perpendicular component \(N/|v|\) and \(b^2\le C N\). Express the target \((Q,-hQ)\) in this basis. Its \(w\) coefficient has absolute value at most \(C Q b/N=C b^\sigma\), by determinants. Round that coefficient to a nonzero integer \(k_0\) within distance 1. We may round the \(v\) coefficient to an integer relatively prime to \(k_0\) at distance \(O((1+|k_0|)^{1/2})\). For this elementary fact, inclusion and exclusion on an interval of length \(L\) counts such integers as
\[
 L\prod_{p\mid k_0}(1-1/p)+O(2^{\omega(|k_0|)}),
\]
where \(\omega\) counts distinct prime factors. The quotient of \(2^{\omega(n)}\) by that product is \(O(n^{1/2})\), since \(2/(1-1/p)\le p^{1/2}\) for all sufficiently large primes and the other primes contribute a fixed factor. This proves the rounding claim by increasing the absolute constant.

The resulting lattice point is primitive and differs from the target by at most \(C(N/b+b^{1+\sigma/2})\le C Q b^{-\sigma/2}\). Its first coordinate is between \(Q/2\) and \(2Q\) for large \(b\), and division gives (69).

Now choose a fixed integer \(m\) with \(m\sigma/4>2\). Use (69) at \(h=j b^{-\sigma/4}\), \(1\le j\le m\). For large \(b\) the resulting nodes in \(h\) have spacings at least \(b^{-\sigma/4}/2\) and are within \(2m b^{-\sigma/4}\) of zero. At each, (67) is at most \(C N b^{-2+2\sigma}\), since \(b^2\le C N\). Real polynomial interpolation evaluated at zero has coefficient sum bounded in terms of \(m\) alone by the products of these spacings. Its error is at most \(C_m N b^{-m\sigma/4}\) by (68) and the real interpolation remainder. This proves (66) for large \(b\). For bounded \(b\) use (61). \(\square\)

**PROVED (mean-square tail).** With Lebesgue probability measure on \(\mathbb R/\mathbb Z\),
\[
 \big|\{\theta:b_N(\theta)\le R\}\big|\le C R^2/N,\qquad
 \frac1N\int_{b_N>R}|f_Y(t,\theta)|^2\,d\theta
                        \le C_{t_0} R^{-3/2}\quad (R\ge1).       \tag{70}
\]
For the first inequality it suffices to treat \(R<\sqrt N\). For each \(1\le q\le R\) the set with \(\operatorname{dist}(q\theta,\mathbb Z)\le R/N\) has measure at most \(2R/N\), and \(q=0\) cannot contribute. Sum and then use (66) on the dyadic ranges above \(R\) to get the second. In particular these estimates include positions close to rationals of very small denominator.

### 12.2. The profiles near all rationals

**PROVED.** Take any sequence \(Y\to\infty\), allowing subsequences below. For each positive rational \(a\) use \(Y_a=Y/a\). For each positive rational \(t\), by (61), (68) and a common extraction there are continuous limits locally uniformly in \(w\in\mathbb R\),
\[
           P_a(t,w)=\lim Y_a^{-1} f_{Y_a}(t,w/Y_a).
\]
They satisfy
\[
 \begin{split}
        &P_a(t,0)=\kappa(t),\\
        &|P_a(t,w)|\le C_{t_0} t^{-1}
                    (1+|w|/t)^{-7/4}\quad (t\ge t_0),\\
        &\lim Y_a^{-1}f_{Y_a}(t,l/q+w/Y_a)
                        =q^{-1}P_{aq}(qt,qw)
                     \quad ((l,q)=1,\ q\ge1).                   \tag{71}
 \end{split}
\]
The last convergence is also locally uniform in \(w\). The decay bound follows from (66), since at \(w/Y_a\) the shortest norm for fixed \(t,w\) and large \(Y_a\) is \(\max(1,|w|/t)\). Indeed to improve this fixed bound the first coordinate would have to remain bounded, forcing the integer in the second coordinate to be zero.

**Proof of the last identity.** By evenness and allowing either numerator, treat \(w>0\). Choose large integers \(b\) with \(l b\equiv-1\bmod q\) and
\[
                b=Y_a/(q w)+O_q(1),\qquad m=(l b+1)/q.
\]
Then \(m/b=l/q+1/(qb)\) is reduced, has inverse numerator \(q\bmod b\), and differs from the desired shift by \(O_{q,w}(Y_a^{-2})\). By (68) this change costs \(o(1)\) after division by \(Y_a\). The exchanged trace has time \(Y_a/b\), spatial length \(bt\) and **physical displacement \(qt\)** by (59). On the other hand, on length \(Y_a/q\) at time \(qt\), use the shift \(1/j\) with \(j=b/q+O(1)\) a positive integer. Its physical displacement before exchange tends to \(qw\), and its exchanged data are time \(Y_a/(qj)\), spatial length \(jqt\), and displacement \(qt\). Those times are bounded away from zero and infinity, their difference tends to zero, and the lengths are asymptotically equal in ratio. The final assertion of §11 gives equality of limits after division by \(Y_a\). The two area subtractions coincide. The factor \(1/q\) comes from the use of \(Y_{aq}\) in the definition of the right profile. This proves (71) at \(w>0\), and equicontinuity from (68) gives the result at zero and locally uniform convergence. \(\square\)

Use the Fourier transform and the integer character sum
\[
 A_a(t,x)=\int_{\mathbb R}P_a(t,w)e^{-2\pi i xw}\,dw,\qquad
 c_q(k)=\sum_{\substack{l\bmod q\\(l,q)=1}} e^{-2\pi i kl/q}.
\]
In particular \(c_1=1\). By (71), \(A_a\) is continuous in \(x\) and bounded uniformly in \(a,x,t\ge t_0\), where the lower bound is on \(t\) only.

**PROVED (approximation of actual label counts).** Write
\[
       m_{a,k}(t)=\sum_{\text{label }k} e^{-t\lambda(Y_a)}
                              \qquad(k\ne0).
\]
These depend on \(Y\). For each fixed \(a,t\) as above,
\[
 \lim_{R\to\infty}\limsup_{Y\to\infty}
  \frac1{Y_a}\sum_{k\ne0}
   \left|m_{a,k}(t)-
       \sum_{q\le R}\frac{c_q(k)}{q^2}
                     A_{aq}\!\left(qt,\frac{k}{qY_a}\right)
   \right|^2=0.                                                    \tag{72}
\]

**Proof.** First truncate the integrals defining \(A_{aq}\) to \(|w'|\le H\). On the circle use the intervals \(\theta=l/q+w/Y_a,\ |w|\le H/q,\ q\le R\), with reduced numerators. For fixed \(R,H\) they are disjoint for large \(Y\), counting each residue once. When \(H\ge tR\) they cover \(\{b_{Y_a/t}\le R\}\): a minimizing primitive pair with \(q>0\) there gives \(|q\theta-l|\le Rt/Y_a\). Outside them the error of using zero has squared integral divided by \(Y_a\) at most \(C_t R^{-3/2}\) by (70). Inside them use the functions \((Y_a/q)P_{aq}(qt,qw)\). The squared error divided by \(Y_a\) and integrated tends to zero by (71). The Fourier coefficients of the functions so assembled are exactly the inner sum of (72) with truncated integrals, by \(w'=qw\). The nonzero Fourier coefficients of \(f_{Y_a}\) are \(m_{a,k}\) by (58). Apply Parseval.

To remove the truncation in this discrete mean square, periodize the profiles on the same circle. For a fixed \(q,l\) extend the formula \((Y_a/q)P_{aq}(qt,qY_a(\theta-l/q))\) by summing over translates by integers. This gives the full Fourier integral with the factor \(1/q^2\) and the character at \(l/q\). On the cell with \(|\theta-l/q|\le1/2\) all terms other than the central one have sum \(O_{q,t}(Y_a^{1-7/4})\) by (71). For the central term the discarded part has squared integral divided by \(Y_a\) bounded by \(q^{-3}\int_{|w'|>H}|P_{aq}(qt,w')|^2\,dw'\). Thus for fixed \(R\) the added error goes to zero on sending \(H\) to infinity after the upper limit in \(Y\). Use the triangle inequality in the square norm, then send \(R\to\infty\), proving (72). \(\square\)


## 13. Divisibility of the limiting heat lists

**PROVED.** For the two spectators fixed in §11,
\[
                         \kappa(t)=0\qquad(t>0).                  \tag{73}
\]
This is a statement about the additive limit, where the count has been subtracted. It does not say that any original pressure is identically zero.

**Proof, keeping all congruences.** Use a random compatible system \(\omega\) of integer residues, uniform modulo each positive integer. For instance take independent uniform base-\(p\) digits for each prime \(p\) and assemble the residues for each modulus by the Chinese remainder theorem. The symbol \(c_q(\omega)\) is defined by the residue modulo \(q\). By orthogonality of the reduced characters at a common multiple of their denominators, the functions \(c_q\) are mutually orthogonal in squared mean and
\[
         \mathbb E c_q= \mathbf1_{q=1},\qquad
         \mathbb E |c_q|^2=\varphi(q)\le q,
\]
where \(\varphi(q)\) counts the units modulo \(q\), including \(\varphi(1)=1\). Define, with all scale subscripts and times positive rational,
\[
         L_a(t,x,\omega)=\sum_{q\ge1}
                    \frac{c_q(\omega)}{q^2} A_{aq}(qt,x/q).
                                                                    \tag{74}
\]
For fixed \(t\) the bounds on \(A\) give convergence in squared mean, and absolute convergence almost surely even with a majorant independent of \(x,a\), since \(\sum q^{1/2}/q^2<\infty\). All \(a,t\) here form a countable set.

For almost every \((x,\omega)\) with Lebesgue measure in \(x\), each function of rational \(t\) in (74) is a heat sum of a list of nonnegative energies **with unit weights**, including the possibility of an empty list. Here are details of this passage. On any bounded nondegenerate interval of \(x\)'s, take \(k\) uniformly over the nonzero integers for which \(x_k=k/Y_a\) lies in the interval. The joint distribution of \(x_k\) and any fixed finite collection of residues converges to normalized Lebesgue measure times the compatible uniform law. This follows by Riemann sums on each progression at a common modulus. At a fixed truncation \(q\le R\) the expressions on the right of (72) are continuous in \(x_k\) on each such progression. Hence for any finite set of times their distributions converge to those of the corresponding partial sums of (74). The mean-square error in (72) also suffices on the interval, since the number of sampled integers divided by \(Y_a\) tends to its length. Testing with bounded Lipschitz functions and then increasing \(R\), we conclude that the vectors of **actual** \(m_{a,k}(t)\)'s converge in law to (74) at every finite set of rational times.

The class of unit-weight heat lists on all positive rational times, finite at each of them, is closed for pointwise convergence to finite values. In fact for a convergent sequence of these functions take subsequential limits of the ordered energies in \([0,\infty]\), padding at infinity. For any fixed \(t\) the sums at \(t/2\) are bounded by some \(C_t\), so the \(j\)-th weight there is at most \(C_t/j\). The tail of the squares is uniformly summable. Thus the limiting values at all rational \(t\) are given by the same ordered list. In the countable product of the time coordinates the open complement of this closed class is covered by countably many basic open cylinders disjoint from it. Each has limiting probability zero by finite-dimensional convergence, for instance by approximating its indicator from below by bounded Lipschitz tests. This proves the heat-list assertion on the interval. Use countably many intervals and all scale subscripts at once.

**Proof, a single prime.** For a prime \(p\), let \(\omega^{(p)}\) agree with \(\omega\) away from \(p\) and have a fresh uniform unit as its \(p\)-component (first digit uniform nonzero, the rest uniform). Both \(p\omega\) and \(\omega^{(p)}\) have absolutely continuous laws with respect to the compatible uniform law. They are respectively uniform conditional on divisibility and nondivisibility by \(p\). Then
\[
 \boxed{\quad
      L_a(t,x,p\omega)-L_a(t,x,\omega^{(p)})
                        =\frac1p L_{ap}(p t,x/p,\omega) .
       \quad}                                                     \tag{75}
\]
Indeed \(c_q\) is multiplicative in the modulus for fixed argument by the Chinese remainder theorem, since multiplying the numerators by units just permutes them. For \(p\nmid d\), both applied arguments give \(c_d(\omega)\). For prime powers, the sum over all residues minus that over the multiples of \(p\) gives
\[
 c_{p^j}(z)=p^j\mathbf1_{p^j\mid z}
              -p^{j-1}\mathbf1_{p^{j-1}\mid z}\quad(j\ge1).
\]
Thus \(c_{p^j}(p\omega)-c_{p^j}(\omega^{(p)})=p\,c_{p^{j-1}}(\omega)\), including \(j=1\). In the difference of the absolutely convergent series only \(q=p q'\) remain, with coefficient \(p c_{q'}(\omega)/q^2\). This proves (75). No independence of the limiting heat lists themselves is used.

The left side of (75) is the difference of two unit-weight heat sums. A locally finite signed list with absolute heat summability at every positive rational time is uniquely determined by those sums. Indeed weight by \(e^{-E}\), map \(E\mapsto e^{-E}\), and use all nonnegative integer moments on \([0,1]\), which determine the finite signed measure by polynomial approximation. Consequently every multiplicity on the right **before division by \(p\)** is divisible by \(p\). Scaling a positive energy by \(p\) does not change multiplicity, and the same is true at zero.

Now fix \(a_0\). In (75) use \(a=a_0/p\) and \(x=p x_0\). Joint almost-everywhere assertions pass under this change and under the two residue laws just described. Thus for almost every \((x_0,\omega)\) the list for \(L_{a_0}(\cdot,x_0,\omega)\) has every multiplicity divisible by every prime, taking the countable intersection. Multiplicities are finite, so the list is empty. In particular, taking the mean of (74) gives \(A_{a_0}(t,x)=0\) almost everywhere, hence everywhere by continuity. Uniqueness of the Fourier transform on integrable continuous functions now gives \(P_{a_0}(t,w)=0\). For example convolve with centered Gaussians tending to a point mass and use Fourier inversion for the Gaussians and Fubini. By (71), \(\kappa(t)=0\) at every positive rational \(t\), and continuity proves (73). \(\square\)


## 14. Completing the pressure-times-count test

**PROVED.** With (73), the difference in (63) is zero for every \(0<t<Y\). Each summand in the difference is nonnegative, including for the first series of (56), since (55) gives \(t\lambda_j(Y)\le Y\lambda_j(t)\). Thus
\[
              \lambda_j(Y)/Y=\lambda_j(t)/t \qquad(j\in\mathcal I).
\]
Also \(a(Y)/Y=a(t)/t\) by (60). The argument works for every fixed pair of spectators, with the same limits (53)–(56). The long-section subsequence in §12 was only used to prove a conclusion about those already fixed limits. Applying the equalities in each axis gives, with \(V=b_1 b_2 b_3\),
\[
          \lambda_j(\mathbf b)=V\lambda_j(1^3),\qquad
                     a(\mathbf b)=V a(1^3).
\]
By (54) and (56), \(a(1^3)\le0\).

It follows from (56) that \(\Phi(y;y^3)\) is a nonincreasing function of \(y\), strictly decreasing if \(a(1^3)<0\) or there is even one surviving positive energy. But the first crossings give \(\Phi(y;y^3)\le0=\Phi(1;1^3)\) for every \(0<y<1\). This excludes strict decrease. In the remaining case \(\Phi(1;1^3)=b_*\), which cannot vanish because it is a half-integer. This contradiction bounds \(U\) and proves the first part of (50). For the second, use (45) along the sequence with \(W\to0\), since \(M_s(1)\le U(s)\). \(\square\)

**PROVED (consequence expressed only with partition sums).** In (50) the product bound and the liminf condition can both be written using the leading slope of the same trace. Namely
\[
        W(s)=\lim_{h\to\infty}\frac{\log F(hs;s^3)}h .
\]
This follows by the ground term and the monotonicity in \(h\) of the excitation sum. In particular, if (2567) fails on a tail despite \(\liminf W(s)=0\), then \(\limsup U(s)W(s)=+\infty\). I have not established the needed pressure behavior of the matched Yang–Mills trace.


## 15. A criterion using only an averaged first moment on the cubes

**PROVED.** The following three boundedness properties on a tail are equivalent on a matched representative. The first two use (50).
\[
 \begin{array}{ll}
 {\rm (i)}& U(s)\text{ is bounded},\\
 {\rm (ii)}& U(s)W(s)\text{ is bounded},\\
 {\rm (iii)}&
   \displaystyle
   \sup_{S\text{ large}}\int_S^{2S}
       \underbrace{\sum_i s E_i(s^3)e^{-s E_i(s^3)}}_{\,A(s)}
                                  \frac{ds}{s}<\infty .
 \end{array}                                                       \tag{76}
\]
The integral does not divide by the heat count. In particular (iii), together with
\[
           \liminf_{s\to\infty}\big[M_s(v)-M_s(w)\big]=0
                   \qquad\text{for any one fixed }0<v<w,         \tag{77}
\]
implies \(D_{1/8}(s')\to0\). The times in (77) can both be large multiples of \(s\).

**Proof.** For (i) to (ii) use \(W\le\log U\). Under (i), on any fixed compact set of rescaled shapes the full traces are bounded on a tail, by comparison of the density with its value at the shortest length. In particular \(M_s(1/2)\) is bounded, bounding \(A(s)\) pointwise. The implication from (ii) to (i) is (50). The main point is (iii) to (ii).

Set \(x=\log s,\ H(x)=\log U(s),\ m(x)=M_s(1),\ X_i(x)=s E_i(s^3)\), and use \(A(x),W(x)\) for the same quantities in log coordinates in this proof. By (iii) the integrals of \(A\) over all intervals of length 1 on a tail are bounded, by covering with a fixed number of the intervals in (76). The diagonal identity (8) gives
\[
 \begin{split}
 H'&=4(H-\log m-A/m),\qquad 0\le W=H-\log m,\\
 H(x)&=4\int_0^\infty e^{-4h}
               [\log m(x+h)+A(x+h)/m(x+h)]\,dh.                   \tag{78}
 \end{split}
\]
For the second equality use \(e^{-4x}H(x)\to0\), the bulk subtraction in §1. The first also gives
\[
       H(x+h)\le e^{4h}H(x),\qquad
       H(x-h)\le H(x)+4\int_{x-h}^x A(z)\,dz\quad(h\ge0)
                                                                    \tag{79}
\]
where the arguments are in range.

Take a nonincreasing Lipschitz function \(\rho\) on \([0,\infty]\) equal to 1 through 1, zero from 2 on, linear in between, and set \(r(x)=\sum_i\rho(X_i(x))\). Then
\[
 \begin{split}
    &1\le r\le e^2m,\quad |r-m|\le C A,\\
    &|r'(x)|\le C[1+H(x)]A(x) \quad\text{almost everywhere}.       \tag{80}
 \end{split}
\]
The first line is termwise, using \(1-e^{-z}\le z\) near zero. For the derivative, in units of \(s\), change the three spatial lengths in turn in a small neighborhood of the unit triple, with reference \(1/2\) in (1017). The additive corrections \(k\) there are bounded by \(C H(x-\log 2)\), since the density is bounded by the four-period density at the shortest comparison length. Their local Lipschitz bounds on a smaller neighborhood of 1 have the same bound by convexity of \(k\). Thus at \(1\le X_i\le2\) the local change of \(X_i\) per unit of log size is at most \(C(1+H(x-\log2))\), including the factor \(s\) in \(X_i\). Use (79). These are locally Lipschitz comparisons for the ordered positions. On any compact interval of the tail only finitely many positions can enter this range by compact trace bounds. Hence \(r\) is locally absolutely continuous. Only positions in that range contribute to the derivative, and their count is bounded by \(C A(x)\). This proves (80).

It follows from (79)–(80) and the integral bound that
\[
       |r(x+h)-r(x)|\le C(1+H(x))e^{4h} \qquad(h\ge0).
\]
For this estimate, bound the integral of \(e^{4z} A(x+z)\) from 0 to \(h\) by summing over unit intervals backwards from \(h\). Use (80) for \(m(x+h)\), \(m\ge1\) and (78) to obtain
\[
             H(x)\le\log\big(r(x)+C(1+H(x))\big)+C .              \tag{81}
\]
Indeed, inside the log one can bound \(m(x+h)\) by \(e^{4h}[r(x)+C(1+H(x))]+C A(x+h)\). The resulting \(4h\) and \(C A(x+h)\) errors have bounded exponentially weighted integrals. For large \(H\) exponentiating (81) gives \(r\ge c e^H\), by absorption of the linear term in \(H\). For bounded \(H\) use \(r\ge1\). Consequently
\[
                 r\asymp m\asymp e^H,\qquad W=O(1).
\]

Repeat (80) now using \(C W(x-\log2)\) for the correction bounds. This is valid because only the **three-period** density is needed to bound \(k\) there. We obtain
\[
          |r'(x)|\le C A(x),\qquad
          |r(x+h)-r(x)|\le C(1+h).
\]
In (78) this gives
\[
                        H(x)\le\log r(x)+C/r(x).                  \tag{82}
\]
In detail, \(m(x+h)\le r(x)+C(1+h)+C A(x+h)\). Use the tangent line to the log at \(r(x)\). Also \(1/m(x+h)\le C(1+h)/r(x)\) since \(r(x)\le r(x+h)+C(1+h)\) and \(r\ge1\). The weighted integrals of the errors are then bounded by \(C/r(x)\). Now \(|\log m(x)-\log r(x)|\le C A(x)/r(x)\) by comparability and (80). Thus (82) implies
\[
                         e^{H(x)}W(x)\le C(1+A(x)).
\]
To get a pointwise bound from its integral, use the nonincrease of the three-period density, so \(W(x)\le e^{4h}W(x-h)\) for \(0\le h\le1\). Also \(H(x)-H(x-h)\le4\int_{x-h}^{x} W(z)dz\le C\) by the already proved boundedness of \(W\). Integrate over this preceding interval. This gives (ii), finishing the equivalence.

Finally (i) bounds all \(M_s(a)\) for fixed positive \(a\) on a tail. Along a sequence in (77) extract the ordered \(X_i\)'s in \([0,\infty]\). All positive-time heat sums pass to the limit by the earlier-time bound, as for the closedness argument of §13. A finite strictly positive energy would make the difference in (77) strictly positive. Thus all surviving positions are at zero, in finite number since the counts are bounded. This gives \(D_{1/8}\to0\) on the sequence with bounded \(R_s\), so (10) proves convergence on the full tail. \(\square\)


## 16. A logarithmic pressure threshold including its endpoint

**PROVED.** Use any fixed reference length to measure \(s\), and let \(x=\log s\). If \(W(s)\le C_0/\log s\) on a tail, then
\[
     \boxed{\quad
          \log U(S)\le C_1+\frac43\int_{s_*}^{S} W(s)\,\frac{ds}{s}
                                      \qquad(S\ge s_*).\quad}      \tag{83}
\]
Here \(s_*\) is sufficiently large and \(C_1\) may depend on earlier data. Consequently a sufficient condition for \(D_v(S)\to0\) at **every** fixed \(v>0\) is
\[
 \boxed{\qquad
   W(s)=O(1/\log s),\qquad
   \sup_{S\ge s_*}
   \left(\int_{s_*}^{S} W(s)\frac{ds}{s}
                      -\frac34\log\log S\right)<\infty .
       \qquad}                                                     \tag{84}
\]
In particular \(W(s)\le 3/(4\log s)\) on a tail suffices. Only an upper bound is asserted. I have no optimality claim for the coefficient.

**Proof, a comparison smoothed in energy.** Use the log-coordinate notation of §15, now also writing \(U(x)\) for \(U(e^x)\). We keep the exact equation
\[
           A=e^{-W}(UW-U'/4)\le UW-U'/4,                         \tag{85}
\]
since \(UW-U'/4=e^W A\ge0\). This is an upper bound for the unnormalized first moment in every use below. For \(b\) large take \(y\in[b,2b]\), and choose
\[
 R=b^\gamma,\quad \eta=b^{-\gamma},\quad
       P=2+6\eta,\quad 1\le a\le R,\quad h=P^{-1}\log a ,
\]
with fixed sufficiently small \(\gamma>0\). In units of the side at \(y-h\), increase each spatial length in turn from 1 to \(e^h\). Use reference \(v=\eta\) in (1017). All needed physical lengths exceed the fixed cutoff, since \(b-O(\log b)\to\infty\). The factor \((e^h-\eta)/(1-\eta)\) is at most \(\exp(h/(1-\eta))\) by differentiation of its log. At each step
\[
         k(\eta)\le C e^{2h}\eta^{-3}/b.
\]
Indeed the two spectators are at most \(e^h\), and one can bound the three-period density by the value with all lengths \(\eta\). The assumption on \(W\) applies at that size. With the lower estimate in (1017), the loss is at most \(k(\eta)\) per step because \(0\le k(z)\le k(\eta)\) on the relevant intervals. Restoring the new factor of length in \(X_i\), we obtain
\[
       a X_i(y)\ge X_i(y-h)-\delta_b,\qquad
       \delta_b=C R^{5/2}\eta^{-3}/b=O(b^{-\gamma}).               \tag{86}
\]
Here \(3/(1-\eta)-1\le P\) for \(\eta\le1/2\), \(e^h\le\sqrt R\), and one chooses \(\gamma\) so \((5/2+3+1)\gamma<1\).

For \(z\ge0\) let \(J(z)=(1+z)e^{-z}\). It is decreasing and \(-J'(z)=ze^{-z}\). If \(z'\ge z-\delta_b,\ z'\ge0\), then
\[
                   J(z')\le J(z)+e^{\delta_b}\delta_b\,z e^{-z}
\]
by integrating the derivative on the possible interval of decrease of the argument. In particular there is **no error per ground weight**. Applying this to (86) gives
\[
       \sum_i J(a X_i(y))\le m(y-h)+(1+e_b)A(y-h),
                  \qquad 0\le e_b\le C b^{-\gamma}.              \tag{87}
\]
The useful property of this smoothing is the identity
\[
                    \int_1^R J(a z)\frac{da}{a^2}
                            =e^{-z}-e^{-R z}/R ,
\]
by differentiating \(e^{-a z}/a\). Integrate (87). With the measure \(d\mu=P e^{-P h}dh\) on \([0,P^{-1}\log R]\) and \(B_0=1-1/R\), this proves
\[
                   B_0 m(y)\le
       \int [m(y-h)+(1+e_b)A(y-h)]\,d\mu(h).                       \tag{88}
\]

**Proof, boundary terms.** Let \(U^*(z)=\max_{x_*\le x\le z} U(x)\) starting at a fixed sufficiently late \(x_*\). Put \(H_1=\int h\,d\mu(h)\). Integrate (88) over \(b\le y\le c\le 2b\). Set
\[
   I(z)=\int d\mu(h)\int_{z-h}^z [m(u)+(1+e_b)A(u)]\,du .
\]
Using (85), the translated integrals telescope to give
\[
 \begin{split}
     I(c)+(1+e_b)B_0 U(c)/4 \ \le\
        I(b)+(1+e_b)B_0 U(b)/4
             +(1+e_b)B_0\int_b^c UW\,du .                        \tag{89}
 \end{split}
\]
This equality of boundary corrections works even when \(c-b<h\).

Since \(U'/U\le4W\le C/b\) throughout the needed intervals, \(m(c-h')\ge e^{-C(1+h)/b}U(c)\) for \(0\le h'\le h\) by \(m=Ue^{-W}\). All coefficients of \(A\) in \(I\) are positive. Hence
\[
                         I(c)\ge (H_1-C/b)U(c),
\]
using bounded first and second moments of \(\mu\). At \(b\) use (85) on each preceding interval:
\[
    \int_{b-h}^b A\le C h U^*(b)/b+[U^*(b)-U(b)]/4 .
\]
Together with \(m\le U\) this gives
\[
      I(b)+(1+e_b)B_0 U(b)/4
                 \le [H_1+(1+e_b)B_0/4+C/b]U^*(b).
\]
Thus no assumption about the absence of sharp count decreases is needed. We have
\[
      H_1=P^{-1}\big(1-(1+\log R)/R\big)
                  =1/2+O(b^{-\gamma}\log b),\qquad
      B_0=1+O(b^{-\gamma}).
\]
Divide (89) by the resulting coefficient at \(U(c)\) and take the running maximum. With \(d_b=C b^{-\gamma}\log b\) this yields
\[
 U^*(c)\le (1+d_b)U^*(b)
                     +(4/3+d_b)\int_b^c W(u)U^*(u)\,du .
\]
By the integral comparison with the exponential, or by differentiating the right side, this implies
\[
 \log U^*(c)\le\log U^*(b)+\tfrac43\int_b^c W(u)\,du+C' d_b ,
\]
since \(\int_b^{2b}W\le C_0\log 2\). Sum on consecutive intervals doubling \(b\), allowing a final shorter interval. The \(d_b\)'s are summable. This proves (83).

Under (84) we get \(U(S)\le C\log S\), so \(U(S)W(S)\) is bounded and \(W(S)\to0\). Apply (50). In this last step a bounded product, even one with a large bound, is why the endpoint is included. \(\square\)


## 17. A strict gain from translation

**PROVED.** In (83) the coefficient \(4/3\) can in fact be replaced by an absolute \(\theta<4/3\) under the translation inputs. Consequently there exists an absolute \(c_+>3/4\) such that (84) also suffices with \(3/4\) replaced by \(c_+\). No numerically useful size of the improvement is claimed. The reason for strictness is that a stationary count has to pay for a separate population of moving states at earlier times.

**Proof, using only stationary positions in the smoothing.** Use subscript \(0\) for the sums \(m,A\) restricted to zero momentum and subscript \(1\) for the complementary sums. All three momentum labels are used. For a tail under the hypothesis on \(W\), there is an absolute \(d>0\) such that
\[
                   X_i(x)\ge d\quad\text{on every moving position}.
                                                                    \tag{90}
\]
This follows from (24) since \(s k(\delta_0 s)\le C W(\delta_0 s)\to0\) with the other two lengths \(s\).

The comparison (86) works for the ordered zero-momentum sublist. Here are details. On a fixed path of a single length change restrict to any bounded energy interval on that path. There are only finitely many positions there by compact heat bounds. At a given point the group of any one finite energy value is separated locally from the other values, and has fixed label multiset. Thus an ordered position of the zero sublist is continuous and obeys (1017) from that point in a neighborhood, since it remains among positions with the same starting value. Both multiplicative bounds on the corrected energies concatenate. By a last-endpoint argument they extend along the path. A finite position cannot escape to infinity, by the upper bound for the corrected energies, and a finite group is still separated from infinity at a path endpoint. Apply also in reverse to a finite position at the far end. This proves the asserted use of the comparison without following a preferred eigenvector. Consequently (88) holds with \(m_0,A_0\).

Keep \(b\le c\le2b\), and consider \(c\) where \(U(c)=U^*(c)\) with the running maximum in §16. Then for \(0\le h\le P^{-1}\log R\),
\[
                \int_{c-h}^{c} A(u)\,du\le C h U(c)/b,
\]
by (85). Since \(m_1\le A/d\) by (90), the lower bound on the integral of \(m\) in \(I(c)\) in §16 remains valid with \(m_0\), increasing its constant. At the starting boundary use the same upper bound as there for the full sums. In the integrated right side now use \(A_0=A-A_1\). Hence (89), before the final division, improves to
\[
 \begin{split}
    [L_b-C/b]U(c)
     &\le [L_b+C/b]U^*(b)+D_b\int_b^c UW\,du-D_b\int_b^c A_1\,du,\\
          D_b&=(1+e_b)B_0,\qquad L_b=H_1+D_b/4.                  \tag{91}
 \end{split}
\]
In particular \(D_b\to1,\ L_b\to3/4\).

**CITED (unrefereed).** In the next step use the Wilson comparison (439), src/build.md lines 7261–7298, or (1104), lines 18045–18049. The trace on the larger spatial cube with shift \((1/2,1/4,1/8)\) in period fractions is at most the ordinary trace at eight times the time on the cube of half the side. The four-volume factors are equal. This uses the matched shifts and is specific to the available positive transfers.

**Proof, the necessary moving cost.** Put \(h_0=\log 2\), fix \(a>0\) small with \(16a<1,\ d_0=h_0-15a/4>0\), and use
\[
       T_a(x)=F(as;s^3),\quad
       I_a(x)=\sum_{\mathbf k_i\ne0} e^{-a X_i(x)}.
\]
Removing the shift costs at most \(2 e^{aW} I_a\). By the comparison and time convexity at fixed spatial sides,
\[
   T_a(x)-T_a(x-h_0)
       \le 2 e^{aW(x)} I_a(x)+(15a/4)U'(x-h_0).                  \tag{92}
\]
For the last term the secant from \(a\) to \(16a\) is bounded by the derivative at time 1 in side units, which equals one fourth of the diagonal log-size derivative of the **sum**.

For any fixed \(0<z<1\), §3 gives
\[
         e^{-W(x)}U(x)\le T_z(x)
              \le U(x+\log z)\exp[(z^{-3}-1)W(x+\log z)] .
                                                                    \tag{93}
\]
Integrate (92) from \(b\) to \(c\). At the final boundary use \(T_a(x)\ge(1-O(1/b))U(c)\) for \(c-h_0\le x\le c\) by (93) and \(U'/U\le4W\). At the initial boundary use \(T_a\le(1+O(1/b))U^*(b)\). For the derivative integral use the exact difference \(U(c-h_0)-U(b-h_0)\). If \(b\) is not a record, the second of these values need not be near \(U^*(b)\). To handle this, integrate instead from a past **record** when it is needed, or retain the short boundary difference using the following choice of interval.

Take \(b\) at a record also. Then \(U(b-h_0)\ge(1-O(1/b))U(b)\), so
\[
          d_0[U(c)-U(b)]\le
              3\int_b^c I_a(x)\,dx + (C/b)[U(c)+U(b)] .           \tag{94}
\]
For \(c\) a new record and \(b\) arbitrary, (94) is valid with \(U^*(b)\) in place of \(U(b)\). Indeed if \(U(c)>U^*(b)\), apply the two-record inequality from the first time \(b'\) in \([b,c]\) at which \(U\) equals \(U^*(b)\), which exists by continuity. The integral increases on replacing \(b'\) by \(b\), and \(b'\ge b\). If \(U(c)=U^*(b)\), the inequality is automatic. This also resolves the starting-boundary issue without any past beyond the current doubling interval.

For each sufficiently large fixed \(L\), on \(X_i\le L\) the moving sum at \(a\) is at most \(C_L A_1\), by (90), with \(C_L\ge1\) absolute once \(a,L\) are chosen. Above \(L\), the entire sum at \(a\) is at most
\[
                   2 e^{-a L/2} [M_s(a/2)-M_s(1)]
\]
by factoring out the small heat weight and using \(1-e^{-(1-a/2)L}\ge1/2\). For \(z=a/2\), (93) bounds the bracket by
\[
     U(x+\log z)-U(x)
      +C_z [U(x+\log z)W(x+\log z)+U(x) W(x)]
\]
on a tail. When integrated, the difference term is at most
\[
        |\log z|\,[U^*(b)-(1-O_z(1/b))U(c)]
\]
by the two boundary integrals. Use \(U(c)\ge U^*(b)\) and \(UW\le C U^*(b)/b\) on the short extra interval at the start of the shifted integral. Consequently, for an absolute \(C_a'\) and some \(C\) allowed to depend on the bound in (83),
\[
 \int_b^c I_a\,dx
 \le C_L\int_b^c A_1\,dx+C_a'e^{-a L/2}\int_b^c UW\,dx
                      +(C/b)[U^*(b)+U(c)].                         \tag{95}
\]
Here the constant on \(UW\) uses only that eventually the exponent in (93) is small, so the linear bound on the exponential there has an absolute coefficient.

Insert (95) in (94) and then use the resulting lower bound on \(\int A_1\) in (91). The limiting coefficient at \(U(c)\) and \(U^*(b)\) is \(3/4+d_0/(3C_L)\). The limiting upper coefficient on \(\int UW\) is \(1+C_a'e^{-a L/2}/C_L\). Choose \(L\) once sufficiently large so the ratio of the latter to the former is strictly below \(4/3\). All limiting constants here are absolute. Take \(\theta\) strictly between that ratio and \(4/3\). For large \(b\) this gives
\[
                  U(c)\le(1+C/b)U^*(b)+\theta\int_b^c UW\,dx
\]
at records. Hence it holds with \(U^*(c)\) on the left for arbitrary \(c\in[b,2b]\), by using a point attaining the new maximum if there is one. The last integration of §16 proves the asserted improvement of (83), and (50) applies at \(c_+=1/\theta\). \(\square\)


## 18. How much the short-distance information can decide

**PROVED below (limitation, not a Yang–Mills counterexample).** Conditional on the existence of the thermal data on the short-distance selection of §7, one can form two systems of partition sums with the following properties.

* Each has ordinary period symmetry, integer heat multiplicities, nonnegative translation traces and the reciprocal period exchanges. They retain the leading **two** ultraviolet formulas (2380), including the normalized heat sums at all real translations.
* At short lengths in fixed compact shape ranges their sums agree **with each other** up to an error smaller than every power of the short length, including after a closing translation.
* One passes (2567) on a tail with defect tending to zero. The other fails it on a tail, with limiting defect larger than any prescribed fixed tolerance if the construction is made with that tolerance in mind.

The last two systems are artificial direct sums. In particular I do not assert that they satisfy the common Wilson construction, its identities for local fields or its coupling dependence. They illustrate why matching a large family of short-box data and preserving exact arithmetic symmetries can still leave a logical gap at long distances. The beyond-all-powers agreement is between the two systems, not a claim of that accuracy relative to the unmodified Yang–Mills input.

### 18.1. An invariant angular sum

**PROVED.** I use a two-polarization free sum with fluxes. For comparison the unrefereed reduction-check.md lines 229–235 discuss a Maxwell example on cubes. Here is a derivation for general shapes so that the comparisons with the short-distance formulas and the effect of all shifts can be verified directly.

Let \(\Lambda\) be a four-dimensional Euclidean period lattice with volume \(V_4\), and use the dual with integer, not \(2\pi\)-integer, pairings. Consider
\[
 \begin{split}
  C(\Lambda)&=\int_0^\infty
       \left[\sum_{\xi\in\Lambda^*}e^{-4\pi^2 u|\xi|^2}
                  -\frac{V_4}{(4\pi u)^2}-(1-e^{-u})\right]\frac{du}{u},\\
  P(\Lambda)&=\sqrt{V_4}\,\exp(C(\Lambda)-c_0)
        \sum_{\omega\in\bigwedge^2\Lambda^*} e^{-\pi V_4|\omega|^2}.
 \end{split}                                                       \tag{96}
\]
The exterior lattice is generated over the integers by wedges of dual basis vectors. The norm is Euclidean, so the wedge products of pairs from an orthonormal basis are orthonormal. The constant \(c_0\) will be fixed below. The integral converges at zero by Gaussian Poisson summation and at infinity by removal of the zero term. These expressions are positive and independent of basis.

Write \(\Lambda\) using time \(t\), a spatial lattice \(\Gamma\) of volume \(V\), and displacement \(w\) in the time period. Set
\[
             {\cal V}(\Gamma)=\frac{V}{\pi^2}
                                  \sum_{b\in\Gamma\setminus0}|b|^{-4}.
\]
Then
\[
 \begin{split}
 P(t,\Gamma;w)
  ={}& e^{t{\cal V}(\Gamma)}
       \prod_{k\in\Gamma^*\setminus0}
            (1-e^{-2\pi t|k|+2\pi i k\cdot w})^{-2}\\
    &{}\cdot\sum_{a,b\in\Gamma}
          \exp\!\left[-\frac{\pi t}{V}(|a|^2+|b|^2)
                       +2\pi i\,\frac{a\times b}{V}\cdot w\right].
 \end{split}                                                       \tag{97}
\]
Here and below a lattice with zero excluded means the nonzero lattice points.

To verify the formula first use dual frequencies \(((j-k\cdot w)/t,k)\). Poisson sum in \(j\). The zero winding gives \(t/\sqrt{4\pi u}\) times the spatial Gaussian sum. Poisson summation in space cancels the bulk term and integrates the remainder to \(t{\cal V}(\Gamma)\), since
\(\int_0^\infty u^{-3}e^{-|b|^2/(4u)}du=16/|b|^4\). For the nonzero windings with \(k=0\), include the subtraction \(1-e^{-u}\). Their combined integral is
\[
 \int_0^\infty
  \left[\sum_{j\in\mathbb Z}e^{-4\pi^2 u j^2/t^2}
            -\frac{t}{\sqrt{4\pi u}}-(1-e^{-u})\right]\frac{du}{u}
                    =c_0-2\log t.
\]
Use its value at 1 for \(c_0\), substitute \(u=t^2 v\), and integrate
\((e^{-t^2 v}-e^{-v})/v\), for instance by integrating the parameter derivative. For nonzero winding \(l\) and \(k\ne0\), the scalar integral is
\[
 \frac{t}{\sqrt{4\pi}}
  \int_0^\infty u^{-3/2}e^{-4\pi^2 u|k|^2-l^2t^2/(4u)}du
                      =|l|^{-1}e^{-2\pi |l|t|k|}.
\]
Indeed substitute \(z=|l|t/(2\sqrt u)\) and use
\(\int_0^\infty e^{-z^2-h^2/z^2}dz=(\sqrt\pi/2)e^{-2h}\) for \(h\ge0\), which follows by differentiating for \(h>0\), substituting \(h/z\) in the derivative, and using the Gaussian value at zero. The resulting sum is absolutely convergent. Including the phases and pairing the two winding signs gives the log of the product in (97).

For the last sum of (96), a spatial alternating form \(\omega_s\in\bigwedge^2\Gamma^*\) is extended using \(dx-w\,dt/t\) in place of the spatial differentials. Add \(dt/t\) wedged with a spatial \(k\in\Gamma^*\). This parametrizes each form once and the norm squared is
\[
              |\omega_s|^2+t^{-2}|k-\iota_w\omega_s|^2 ,
\]
where \(\iota_w\) denotes insertion in the first slot. In three dimensions \(*\omega_s=b/V\) for \(b\in\Gamma\) by the dual-basis formula for the cross product. Poisson summation over \(k\) gives a factor \(V(t/V)^{3/2}\), canceling \(\sqrt{tV}\,t^{-2}\) from the other factors. The resulting phase is as in (97), allowing reversal of one summation vector. This proves the formula.

The product expands by geometric series with two independent occupations for each \(k\). Each flux term has an integer character since \((a\times b)\cdot c/V\in\mathbb Z\) for \(c\in\Gamma\). Each occupation also has an integer character. All multiplicities are therefore unit occurrences. The magnitude of \(2\pi\) times the resulting physical dual vector is bounded by the total excitation energy, by the triangle inequality and \(2|a\times b|\le |a|^2+|b|^2\). At zero shift the leading exponent is precisely \({\cal V}(\Gamma)\). The expression is invariant under joint dilation with the shift fractions fixed, by inspection of (97). Thus it is bounded uniformly over positive compact shapes and real shift fractions. Period exchanges hold by (96). In particular this construction does not require a claim about the nonzero-mode oscillator product by itself being symmetric.

### 18.2. Two completions of the same leading short-distance formulas

**PROVED.** Let \(r_j=\exp(\exp(2^j))\) in fixed units, \(j\ge1\). For \(z>0\) let \(B_+(z)\) and \(B_-(z)\) be the sums of \(\exp[-z\sum_{j\in I}r_j]\) over finite subsets \(I\) of even and odd cardinality respectively, including the empty set in \(B_+\). Then
\[
        B_+\pm B_-=\prod_{j\ge1}(1\pm e^{-r_j z}).
\]
Absolute convergence for every \(z>0\) follows from the growth of \(r_j\). For small \(z\),
\[
 \begin{split}
       B_+(z)+B_-(z)&=O(1+\log\log(1/z)),\\
 0\le B_+(z)-B_-(z)&=O_m(z^m)\qquad\text{for every integer }m>0.
 \end{split}                                                       \tag{98}
\]
For the sum, if \(r_j\le1/z\) the number of such factors is at most \(\log_2\log\log(1/z)\) when \(z\) is sufficiently small. Bound each by 2 and the rest by a bounded product using at least geometric growth of the \(r_j\)'s. For the difference use \(1-e^{-r_j z}\le r_j z\) on the first \(m\) factors and the bound 1 on the others. At infinity \(B_+=1+O(e^{-c z}),\ B_-=O(e^{-c z})\), by taking out a common exponential on nonempty subsets.

Let \(F\) now denote the cited input of §7 including its shifts. Use fixed \(b>0\) and a positive integer \(N\). With \(z\) the four-volume, form
\[
 \begin{split}
      F^{(+)} &= e^{-bz} F+B_+(z)+N B_-(z)P,\\
      F^{(-)} &= e^{-bz} F+B_-(z)+N B_+(z)P. 
 \end{split}                                                       \tag{99}
\]
All volume-only summands have zero momentum. A volume exponential just subtracts a fixed density from every exponent of a given list. Addition of the lists and integer copies preserves the unit-weight property. Thus these are actual heat sums in every ordinary time direction, retain the indicated exchanges and have nonnegative angular traces. On rectangular sections they have nonnegative bulk-subtracted excess densities with bulk zero. Indeed for either system the log density is nonincreasing in a period by the power norm inequality for the positive list and symmetry. Its bulk value is zero by taking all sides equal to infinity, using the bulk limit of \(F\), (97) and (98). Partial openings exist by monotonicity. On every fixed positive compact shape set all the introduced sums are locally finite in heat weight with uniform tails by an earlier-time bound. These properties concern the thermal data alone.

**CITED (unrefereed).** The two ultraviolet formulas used here are src/build.md lines 37010–37053, with \(\mathcal V(y),\mathcal P(t,y)\) at lines 36849–36861. In particular at the spatial lengths \(xy_i\) on the windows there, the leading exponent times \(x\) tends to \(3\mathcal V(y)\), uniformly on those compact shape ranges.

**PROVED (comparison).** At all sufficiently short such lengths the leading exponent of (99) comes from the common first summand. Indeed after multiplication by \(x\) the volume subtraction costs \(b x^4 V(y)=o(1)\), and the other exponents after this multiplication are at most \({\cal V}(y)\) or zero by (97). The positive continuous \({\cal V}(y)\) has a positive minimum on each compact range. Thus the normalized contribution of the first summand is unchanged. For \(u=\log(1/x)\) the added masses, even with absolute values before a shift, are \(O(1+\log u)=o(A(u))\) by (98) and §7. This proves both leading formulas (2380) for (99), since the original unshifted mass divided by \(A(u)\) is bounded away from zero on such ranges. Furthermore the difference in the two systems is
\[
                 (B_+(z)-B_-(z))(1-NP),
\]
so (98) gives the asserted agreement with each other to arbitrary powers of the short length. The common leading exponent on the windows gives that agreement for the excitation-normalized versions as well.

On the long cubes at any fixed positive time ratio, \(e^{-bz}F\to0\) by the zero bulk density. Thus \(F^{(+)}\to1\) and \(F^{(-)}-NP\to0\). By homogeneity \(P\) has a fixed finite value at each time ratio on such cubes. Its three-temperature defect is a fixed strictly positive number \(d_P\) because its list contains at least two distinct energies, giving strict log convexity. The expression in (2567) is continuous on triples of strictly positive values and homogeneous of degree one. Hence its limits are respectively 0 and \(N d_P\). This proves the claims for any fixed tolerance by choice of \(N\). \(\square\)

**ARGUED (scope).** This obstruction does not alter a Wilson measure or supply another matched trajectory. For example the common input has been given a strictly negative shift in its bulk log density relative to the dominating long-distance component. The short-distance asymptotics in (2380) do not detect that change. A proof using the actual Wilson dynamics could exclude such a change.


## 19. What a bounded defect already implies

**PROVED.** Assume the matched inputs of §§1–3. On a whole tail suppose only
\[
                         D(s)\le C_0<\infty .                    \tag{100}
\]
There is no smallness requirement. Then
\[
 \boxed{\quad W(s)=O(1),\quad
       \left|\frac{dU}{d\log s}\right|=O(1),\quad
                       U(s)=O(1+\log s).\quad}                   \tag{101}
\]
In fact for a positive compact shape range \(I\subset(0,\infty)^4\) we have, uniformly,
\[
 \begin{split}
 &F(st;s\mathbf b)=U(s)+O_I(1),\\
 &\sum_i\left[s E_i(s\mathbf b)-\beta_s(\mathbf b)\right]^2
             e^{-ts E_i(s\mathbf b)}=O_I(1),\qquad
       \beta_s(\mathbf b)=s^4 V(\mathbf b)p_3(s\mathbf b).
 \end{split}                                                       \tag{102}
\]
The constants can depend on \(C_0\). Conversely the first line of (102) at the three shapes in (2567) implies (100). To see this when \(U\) is large, take both ratios with an additive bounded error from \(U\), using denominators comparable with \(U\). When \(U\) is bounded use \(F\ge1\). Thus **bounded** defect and **bounded absolute variation of the raw sums on compact shape sets** are equivalent on a tail.

**Proof, a bounded pressure.** Keep \(v=1/8\). In the notation of §2 use instead
\[
           r=r_s=\#\{i:x_i>1/(2a)\},\qquad a=m_2/m_3 .
\]
Since \(1\le a\le1+\sqrt{C_0}\), \(r\ge1\). By the same square identity
\[
 \begin{gathered}
 \max_{i\le r} E_i(1^3)=O(1),\qquad
 \sum_{i\le r}(E_i(1^3)-\bar E)^2=O(1),\qquad
 \sum_{i>r}x_i\le 4 C_0,\qquad r\asymp R_s,                       \tag{103}
 \end{gathered}
\]
where the bar is the low mean and we are in side units. Indeed take logs on \(1/2<a x_i\le1+\sqrt{C_0}\) and use \(m_2\ge c r,\ m_1\le r+4 C_0\).

Use the same \(b,\gamma\) as in §2 and subtract \(c=p_3(1^3)\) as there. The unaveraged tail in (4) is now \(O(r^\gamma)\). On the unit section the mean of the first \(r\) weights in \(F_c\) at time 1 is at least a positive constant by (103). Changing one length from 1 to \(z\in[1,b]\) turns time into \(z\) on the old section. By convexity of \(w^z\) on \([0,1]\) the old mean at \(z\) is at least the old mean at 1 raised to the power \(b\). On the new section only \(O(r^{\gamma-1})\) can be lost in that lower bound by discarding the tail. Thus for all sufficiently large \(r\) this mean stays bounded below by a positive constant through three enlargements. As in (5) this gives \(c-p_3(b^3)=O(1)\).

For \(r\) in the remaining bounded range, the excitation mass at time 1 stays bounded throughout those enlargements. For detail, at a step starting with \(M(t;1,B,C)\) bounded and \(t<1\), the crossed top gives \(k(t)\le\log M(t;1,B,C)/(1-t)\). Use (1) with reference \(t\) to obtain \(E_i(z,B,C)\ge[(1-t)/(b-t)]E_i(1,B,C)-k(t)\). Thus the mass stays bounded with time increased to \(t(b-t)/(1-t)\). We can take \(b\) closer to 1 from the outset so that three such increases from \(v\) stay below 1, by continuity. Comparing the old leading term alone at time \(z\) with the whole new sum at time 1 gives
\[
                zBC[p_3(1,B,C)-p_3(z,B,C)]
                            \le\log M(1;z,B,C)=O(1).
\]
This proves the same drop bound. The opening argument after (5) proves the first assertion of (101) in both cases.

**Proof, one common subtraction on a box.** Put
\[
 \begin{split}
   c_s&=W(s)-\bar E,\qquad
   \alpha_{s,i}(\mathbf b)=\beta_s(\mathbf b)-c_s V(\mathbf b)-sE_i(s\mathbf b),\\
   f_s(t;\mathbf b)&=e^{-c_s t V(\mathbf b)}F(st;s\mathbf b).
 \end{split}
\]
In particular \(|c_s|\le C\). We claim that for every fixed \(H>1\), uniformly on \([1,H]^3\), some \(u<1\) gives
\[
 \begin{split}
 &\sum_{i\le r}\alpha_{s,i}^2+\sum_{i>r}e^{u\alpha_{s,i}}=O_H(1),\\
 &\left|\sum_{i\le r}\alpha_{s,i}\right|=O_H(1).                  \tag{104}
 \end{split}
\]
Here \(r\) is still the starting integer and the constants need not be small.

We give the extension of §5 needed to justify this. On any fixed compact positive shape range, \(\beta_s\) is bounded by monotonicity from a smaller diagonal and (101)'s pressure bound. In particular so are the \(k\) corrections, including at any fixed shorter reference. The two comparisons in (1017) from a smaller fixed reference give
\[
    c_H E_i(1^3)-C_H\le sE_i(s\mathbf b)
                         \le C_H E_i(1^3)+C_H                      \tag{105}
\]
with \(c_H>0\), in side units on the unit section. Use this also for a slightly extended box around the lower endpoint 1. The first \(r\) exponents are bounded in absolute value there. For any fixed \(J\) only \(O_{H,J}(1)\) positions after \(r\) can have \(\alpha_{s,i}\ge-J\), by the lower bound and the original tail in (103).

Suppose on an old section \(y=1\) the first line of (104) holds with time \(a<1\), starting with \(v\). For any \(a<u_1<1\), on a small fixed interval about 1 the tail bound holds at \(u_1\) by (1017). Indeed the coefficient of the initial energy in the lower bound can be taken arbitrarily close to 1 on a sufficiently small such interval and the additive costs are bounded. Raising the old heat weights to a power \(>1\) costs only a bounded factor. Take the interval small enough to leave a positive time margin above \(u_1\) for all times within it. Apply (13) directly on this interval with a bounded right side \(C(x-y)\). Its proof only needs a bounded range for the first \(r\) exponents, a bound on the old square sum, and a bounded tail with the time margin. In particular the positive second divided difference there is bounded below by \(c_H z^2\) after the stated normalization. This gives \(Q(y)=O_H(1)\) near 1.

Now take the difference \(V(y)\) of the proof of (14), with fixed \(u_1<1-3\sigma\) and all three sections close enough to 1. Its second derivative is bounded up to \(y=H\) by crossing and the just proved local estimates. Values at two fixed nearby points are bounded as well. Thus \(V=O_H(1)\) throughout \([1,H]\). Its summands bound the first \(r\) squares up to a fixed factor by (105), and control the remaining weights at \(u'=1-\sigma\) for \(\alpha_{s,i}<-1\). The other remaining positions are bounded in number by (105) and have bounded weights. This proves the extension of the first line of (104) through one change. Repeat three times. For the second line note that the mean subtraction made the sum zero initially. Taylor expansion using the first line gives
\[
 f_s(t;\mathbf b)=r+t\sum_{i\le r}\alpha_{s,i}(\mathbf b)+O_H(1)
                   \qquad(1\le t\le H).
\]
Exchanging a changed length \(z\) with time 1 therefore multiplies the sum of exponents by \(z\) up to \(O_H(1)\). Three changes prove (104).

**Proof, removing the common subtraction.** Compare (104) at \(s\) and \(zs\), \(1\le z\le2\), on \((t z s;(z s)^3)\) for \(t=1,2\). We have
\[
          r_s e^{t z^4 c_s}=r_{zs}e^{t c_{zs}}+O(1).
\]
Both exponents are bounded. The map \((P_1,P_2)=(r e^d,r e^{2d})\mapsto(r,d)=(P_1^2/P_2,\log(P_2/P_1))\) gives
\[
            |r_{zs}-r_s|\le C,\qquad
            |r_{zs} c_{zs}-z^4 r_s c_s|\le C.                    \tag{106}
\]
Indeed along the joining segment \(P_2/P_1\) stays bounded above and away from zero, and both \(P_1^2/P_2\) and \((P_1^2/P_2)\log(P_2/P_1)\) have bounded derivatives there. Iterating with \(z=2\), \(r_{2^j s}=O(r_s+j)\). Divide the second estimate by successive powers of \(2^4\) and telescope towards infinity. Because \(c_s\) is bounded, the boundary term vanishes and
\[
                             r_s |c_s|\le C.                       \tag{107}
\]
Thus \(U(s)=r_s+O(1)\). Its log-length derivative is bounded by (104), (107) and time reading at 1, since the low linear terms are bounded in sum and the tail has a time margin. Equation (106) or integration yields the last assertion of (101). With (107) we may also remove the subtraction for all the estimates at \(1\le t,b_j\le H\), including the second moment there. For a general compact shape range start at a smaller side \(a s\) with fixed \(a\le1\) below every entry. Then \(r_{as}=r_s+O_I(1)\) by finitely many uses of (106), and the second moment costs at most an additional factor \(a^{-2}\) on changing units back. This completes (102). \(\square\)

**PROVED (consequence).** Under (100), the bound \(W(s)=O(1/\log s)\) with **any** implied constant suffices for \(D(s)\to0\). Indeed (101) gives bounded \(UW\), so (50) applies. The estimate (100) by itself has not supplied this pressure rate.


## 20. A one-sided criterion with no count or pressure hypothesis

**PROVED in §§20–23, conditional on the matched inputs.** For the actual bulk-subtracted sums define
\[
             H(T)=\limsup_{s\to\infty}
                 [F(Ts;s^3)-F(s;s^3)],\qquad T>1.
\]
Then
\[
 \boxed{\quad
       \liminf_{T\to\infty}\frac{H(T)}{T}<+\infty
                   \quad\Longleftrightarrow\quad D(s)\to0 .
          \quad}                                                 \tag{108}
\]
In the forward direction \(U\) is bounded, \(W\to0\), and all fixed positive time ratios have vanishing defect. This test asks only for an **upper** bound on an increment at long times, with arbitrarily large finite coefficient and the limit in \(s\) taken first. It allows losses in the trace. It requires no a priori bound on \(D\), \(W\), or on a number of levels. The hypotheses supplying the angular data of §§11–13 are used.

For the reverse direction, (2) gives \(W\to0\) and (3) leaves an empty interval about \(1/2\) in the list of \(x_i\). On a tail the number \(r\) there is locally constant, hence constant, by continuity of the ordered weights and the strict separation. Thus \(F(Ts;s^3)\to r\) for every fixed \(T\ge1\) by (3), which proves \(H(T)=0\).

For the other direction assume a common finite \(C\ge1\) and \(T_j\to\infty\), \(T_j>2\), with
\[
                 F(T_j s;s^3)-U(s)\le C T_j                      \tag{109}
\]
on a tail allowed to depend on \(j\). Such a choice follows from the left side of (108).

### 20.1. A propagation estimate for the raw second derivative

**PROVED.** Write
\[
 J_s(t)=\frac{\partial^2}{\partial t^2}F(st;s^3)
       =\sum_i (W(s)-X_i)^2 e^{t(W(s)-X_i)},\qquad X_i=s E_i(s^3).
\]
With \(v=1/8\), for any fixed \(H_0>1\) there are fixed \(a_0\in(0,1)\) and \(C_1<\infty\) such that
\[
 \sup_{1\le t,b_j\le H_0}
          \partial_t^2 F(st;s\mathbf b)
                \le C_1 e^{C_1 W(a_0 s)} J_s(v).                 \tag{110}
\]
Here and below \(\partial_t\) acts on the dimensionless variable. No premise of (100) or (109) is needed. All physical lengths including the reference lengths must be in range.

**Proof.** Use (104)'s two-sided proof with \(c_s=0\) and with the following choice of \(r\):
\[
    r=\#\{i:\alpha_i(1^3)\ge-1\},\qquad
                    \alpha_i(\mathbf b)=\beta_s(\mathbf b)-sE_i(s\mathbf b).
\]
Put \(W_*=W(a_0s)\), where the fixed \(a_0\) is taken below all the fixed comparison lengths in that proof, for instance using references \(1/4\) for (1017) and neighborhoods with lower endpoint at least \(1/2\). By monotonicity \(\beta_s\) and the corrections \(k\) are bounded throughout by \(C_{H_0}W_*\), including at those references. In (105) the additive errors are therefore \(O_{H_0}(W_*)\). Throughout this proof \(C'\) denotes constants depending only on the fixed shape and time choices. The first \(r\) exponents lie in \([-C'(1+W_*),C'(1+W_*)]\) on the enlarged box. At the initial section
\[
                  Q(1^3)+T(v,1^3)\le C' J_s(v)
\]
in the notation of §5, since \(\alpha_i<-1\) for \(i>r\). In addition, throughout the box the number of indices \(i>r\) with \(\alpha_i\ge-1\) is at most \(C'e^{C' W_*}J_s(v)\). Indeed each such index initially had \(\alpha_i\ge-C'(1+W_*)\) by (105).

For clarity, at each of the three steps let \(B_0\) bound the current \(Q(1)+T(a,1)\) with \(a<1\). For fixed \(a<u_1<1\) the local energy comparison gives \(\alpha_i(y)\le c'\alpha_i(1)+C' W_*\) on a fixed neighborhood, with \(c' u_1>a\). Hence \(T(u_1,y)\le e^{C' W_*}B_0\) up to a fixed factor, because every \(\alpha_i(1)\le C' W_*\). The derivative estimates on times close to 1 retain this bound with a changed \(C'\) by the time margin. The divided differences in (13) on the first \(r\) are bounded above by \(C'e^{C' W_*}\alpha_i^2\) and below by \((C')^{-1}e^{-C' W_*}\alpha_i^2\). The initial Taylor remainder and its derivative have the same upper cost in terms of \(B_0\). Thus (13) on opposite sides gives \(Q\le C'e^{C' W_*}B_0\) locally. The positive difference used for (14) has second derivative bounded by \(C'e^{C' W_*}B_0\) through \(H_0\), by crossing to these nearby sections. Its extrapolation bounds \(Q\) and the tail at \(\alpha_i<-1\) with the same type of factor at a new fixed time below 1. The other tail positions use the preceding count bound. This yields \(Q+T\le C'e^{C' W_*}(B_0+J_s(v))\). The finitely many constants, including the changes of time, are independent of \(W_*,r\). After three steps, taking the second derivative at \(1\le t\le H_0\) uses only the bounded exponent range for the first \(r\) and the strict time margin for the tail. This proves (110). \(\square\)

### 20.2. Weighted estimates before a record

**PROVED.** Write \(x=\log s,\ u(x)=U(e^x)\), and let
\[
                     L(x)=1+8C-u'(x).
\]
On a tail we have \(L\ge1\) by time convexity, (109), and \(\partial_t F(st;s^3)|_{t=1}=u'(x)/4\). For **every fixed** \(B<\infty\), on a possibly later tail we have
\[
               e^{B W(s)}+J_s(2)\le C_B L(x).                    \tag{111}
\]
In fact choose one \(T_j>\max(4,B+1)\). The nonnegative remainder
\[
 \begin{split}
 F(T_j s;s^3)-U(s)-(T_j-1)u'(x)/4
       &=\int_1^{T_j}(T_j-t) J_s(t)\,dt\\
       &\le C_j L(x)
 \end{split}
\]
controls \(J_s(2)\) by integration on \([3/2,5/2]\), using convexity of \(J_s\). Keeping the top summand of the remainder gives
\[
                   e^{T_j W}-e^W[1+(T_j-1) W]\le C_j L(x),
\]
which implies the exponential estimate since \(W\ge0\).

Fix a sufficiently large starting point \(x_0\). Suppose \(b\ge x_0\) is a record, meaning \(u(b)\ge u(x)\) on \([x_0,b]\). We claim
\[
             \int_{x_0}^b e^{x-b}
                  \left[L(x)+\sqrt{J_{e^x}(v)}\right]dx\le C_2    \tag{112}
\]
with a constant independent of the record. Indeed the integral with \(u'\) in place of the bracket is nonnegative by integration by parts and the record property. This proves the claim for \(L\).

Set \(\sigma=v/2\). Apply (110) with base \(\sigma s\), fixed spatial multipliers \(1/\sigma\), and time multiplier 1. With the factor from the second derivative included,
\[
 J_s(v/2)\le C_3 e^{C_3 W(a_0\sigma s)} J_{\sigma s}(v).
\]
The function \(J_s\) is log convex by Hölder, including the zero case by the same inequality. Interpolate at \(v\) between \(v/2\) and 2, with weight \(\theta=(v-v/2)/(2-v/2)\) on 2. Write \(j(x)=\sqrt{J_{e^x}(v)}\). By (111) and the weighted arithmetic-geometric mean inequality, for every fixed \(\eta>0\),
\[
 \begin{split}
  j(x)&\le C_4 L(x)^{\theta/2}
        e^{C_4 W(a_0\sigma s)} j(x+\log\sigma)^{1-\theta}\\
      &\le \eta j(x+\log\sigma)
              +C_\eta[L(x)+L(x+\log(a_0\sigma))].                \tag{113}
 \end{split}
\]
Use weights \(\theta/2,\theta/2,1-\theta\) and (111) with \(B\) at least \(2C_4/\theta\). Only finitely many fixed \(T_j\) have been used up to here. Take \(x_0\) after their thresholds. Integrate (113) for \(x_0-\log(a_0\sigma)\le x\le b\) with the weight in (112). Each \(L\) integral is bounded by the preceding record estimate times a fixed factor. The delayed \(j\) costs at most \(\eta/\sigma\) times the integral sought. The omitted initial fixed interval costs a bounded amount by compact heat estimates. Choosing \(\eta<\sigma/2\) proves (112).

The delay in (113) is important. A large positive increase at a shorter time can be due to many very high energies. Bounding the raw second derivative on an earlier, smaller *spatial* cube allows interpolation to that shorter time without assuming any count bound.


## 21. A possible quadratic term at the first crossings

**PROVED.** Suppose for contradiction that (109) holds but \(U\) is unbounded. Take the first upward half-integer crossings \(s_n=e^{b_n}\) from \(x_0\), \(U_n=U(s_n)\to\infty\), as in §11. We will use the same notation \(F_n,E_{n,i},\beta_n\). The following estimates hold on every compact positive shape box:
\[
 \begin{split}
 &\beta_n(\mathbf b)\longrightarrow0,\\
 &F_n(t;\mathbf b)-U_n=O(1),\qquad
                     \partial_t^2 F_n(t;\mathbf b)=O(1).
 \end{split}                                                       \tag{114}
\]
All bounds here are locally uniform.

**Proof.** Take \(0<a\le1\) below all entries of the box, and consider the earlier base lengths \(s=e^x\) for \(b_n+\log(a/2)\le x\le b_n+\log a\). By (112) one can choose one of these lengths at which \(j(x),L(x)\) and \(L(x+\log a_0)\) are bounded by a fixed constant depending on the box. Here take \(H_0\) in (110) large enough to cover the box from every such base, and use its \(a_0\), decreasing it if needed. To justify the choice for any such fixed \(a_0\), (112) bounds the ordinary integrals on both fixed translated intervals before \(b_n\); use the mean of the sum. In particular \(W(a_0s)\) is bounded by (111). Also \(U(s)=U_n+O_a(1)\) by the record and the upper derivative bound.

The proof of (110) on this base gives bounded \(Q\) and bounded tail at a time strictly below 1 throughout the box in the base units. At the base section the sum of the first \(r\) raw exponents is bounded, since the derivative at time 1 is bounded by \(L(x)\) and a fixed constant, the tail derivative is bounded and \(\sum_{i\le r}\alpha_i(e^{\alpha_i}-1)=O(Q)\) on a bounded exponent range. Taylor expansion at time 1 shows \(r=U_n+O(1)\). The time exchanges in (104) propagate the bounded sum of exponents across the box. This gives the two bounded differences in (114) including the second derivative, with only bounded changes of units. In particular the first derivative at any compact set of times is also bounded, by convexity and the sum bounds on a larger compact interval.

For every fixed \(y>0\), (109) and these derivative bounds imply \(W(y s_n)\to0\). Otherwise take a subsequence with \(W(y s_n)\ge d>0\). The top-summand remainder in the proof of (111), now taken first at any fixed \(T_j\), would give
\[
                e^{T_j d}-e^d[1+(T_j-1)d]\le C_y T_j
\]
for arbitrarily large \(T_j\). Here the remainder is increasing in the nonnegative exponent and the derivative at time 1 has a bound independent of \(j\). This is impossible. Monotonicity of the density from the shortest side proves the first line of (114). \(\square\)

**PROVED (limit representation).** Along a common subsequence,
\[
 F_n(t;\mathbf b)-U_n\ \longrightarrow\ \Phi(t;\mathbf b)
\]
locally uniformly, by separate convexity and (114). In addition to symmetry we have
\[
 \Phi(1;1^3)=0,\qquad
 \Phi(y;y^3)\le0\ (y\le1),\qquad
 \Phi(y;y^3)\le8 C\log y\ (y\ge1).                               \tag{115}
\]
These follow from the first crossings and the upper derivative bound. Put \(r_n=\#\{i:E_{n,i}(1^3)\le1\}\). Then \(r_n-U_n\) is bounded. Indeed at the unit section the exponents of the first \(r_n\) have bounded square sum by (114), and those after \(r_n\) are below \(-1/2\) for large \(n\), with bounded heat tail even at every earlier fixed positive time. The same derivative and Taylor estimates as in the proof of (114) apply at 1. Pass to \(r_n-U_n=b_*\) constant, a half-integer.

Use the offsets \(j=i-r_n\) and the surviving indices of §11. The same extraction gives (55) and (57)–(59), with this new \(\Phi\). In detail, the additive errors in (52) are now \(o(1)\) by (114) including the \(k\)'s at shorter lengths. At all spatial sections the first \(r_n\) energies are bounded on compact shape sets, and the ones after are bounded away from zero there. Thus by (114) the raw exponents of the first \(r_n\) have bounded square sum and the remaining heat tail is bounded at each positive time, locally uniformly. Any compact positive finite energy interval contains only boundedly many positions. At the unit section all such positions occur at bounded offsets, also for intervals reaching below 1, by the square bound and \(\beta_n\to0\). This proves the required compactness for the level and label arguments in §§11.1–11.2. In particular near zero there are only zero labels, and the shifted difference in (58) uses a uniformly negligible high tail. No bound on \(U_n\beta_n\) is being used.

With continuous functions \(d(\mathbf b)\) and \(Q_\infty(\mathbf b)\ge0\) we have
\[
 \begin{split}
 \Phi(t;\mathbf b)={}&b_*+t d(\mathbf b)+\tfrac12 t^2 Q_\infty(\mathbf b)\\
 &+\sum_{j\le0}\big[e^{-t\lambda_j(\mathbf b)}-1+t\lambda_j(\mathbf b)\big]
       +\sum_{j>0}e^{-t\lambda_j(\mathbf b)} .                     \tag{116}
 \end{split}
\]
As in (56) both sums use only surviving indices. To verify (116), set \(\alpha_{n,i}=\beta_n-E_{n,i}\). In the first \(r_n\) entries subtract \(1+t\alpha_{n,i}+t^2\alpha_{n,i}^2/2\) termwise. On \(|\alpha_{n,i}|\le\epsilon\) the summed remainder is \(O_I(\epsilon)\) by the square bound. Positive exponents are uniformly small, and all other non-small exponents lie at finitely many offsets locally, by the ordered comparison to the unit section. The limiting remainder therefore uses exactly the analogous cubic-order remainders at the \(-\lambda_j\). The heat tail at \(j>0\) passes to its limit by using a time margin and the energy separation. These convergences are locally uniform, also by (55) and summability of the squares at the unit section. Evaluating at \(t=1,2\) now determines the limits of \(\sum_{i\le r_n}\alpha_{n,i}\) and \(\sum_{i\le r_n}\alpha_{n,i}^2\) continuously. Set \(d\) equal to the first, and \(Q_\infty\) equal to the second less \(\sum_{j\le0}\lambda_j^2\). This difference is nonnegative by finite truncation and proves (116).

By (109), on every spatial diagonal \(y^3\),
\[
          \Phi(T_j y;y^3)-\Phi(y;y^3)\le C T_j .
\]
The two sums on the right of (116) are nonnegative. This first forces \(Q_\infty(y^3)=0\). Dividing by \(T_j y\), finite truncation of the first sum then forces \(\sum_{j\le0}\lambda_j(y^3)<\infty\), since each divided summand tends to \(\lambda_j(y^3)\). By (55) these energies are summable on every compact set of spatial sections, locally uniformly. Absorb their sum into \(a=d+\sum_{j\le0}\lambda_j\). This gives
\[
     \Phi(t;\mathbf b)=\tfrac12 t^2 Q_\infty(\mathbf b)
                             +t a(\mathbf b)+G(t;\mathbf b),     \tag{117}
\]
with \(G\) as in (56), \(G(t;\mathbf b)/t\to0\) on each fixed section. The information so far about the quadratic coefficient is only its vanishing on the spatial diagonal. A separate argument is needed off that diagonal.


## 22. Transport of the vanishing quadratic coefficient

**PROVED.** For all spatial sections \(Q_\infty=0\) in (117).

**Proof.** Fix two spectators and denote \(Q_\infty\) as a function of the third spatial side \(Y\) by \(q_2(Y)\). We show that
\[
            q_2(t)=D_0 t^2 + 2 H_0(t),\qquad D_0\ge0,              \tag{118}
\]
where \(H_0\) is nonnegative, nonincreasing and real analytic on \((0,\infty)\). First take \(Y\to\infty\) with \(t>0\) fixed. By symmetry and (117),
\[
 \frac{\Phi(t;Y)}{Y^2}\ \longrightarrow\ \tfrac12 q_2(t).
\]
In its other reading the left side is
\[
 \tfrac12 t^2 D_Y+t B_Y+H_Y(t)+o(1),\qquad
 D_Y=q_2(Y)/Y^2,\quad B_Y=a(Y)/Y^2,\quad
               H_Y(t)=Y^{-2}\sum_{j>0}e^{-t\lambda_j(Y)} .        \tag{119}
\]
Indeed the omitted first series has modulus at most \(tY\sum_{j\le0}\lambda_j(1)\) before division by \(Y^2\), by (55). The functions \(H_Y\) are nonnegative, decreasing in the weak sense and convex. Taking a second difference at \(1,2,3\) bounds \(D_Y\ge0\) from above. Evaluation at 1 bounds \(B_Y\) from above. Subtracting the value at 1 from the one at 2 bounds \(B_Y\) from below, using decrease of \(H_Y\). Consequently \(H_Y(t)\) is bounded at each \(t>0\).

Pass to limits \(D_0,B_0\) of the coefficients along a subsequence. Then \(H_Y(t)\) tends to a nonnegative nonincreasing \(H_0(t)\). This limit is real analytic because the series for \(H_Y(z)\) are holomorphic on \({\rm Re}\,z>0\) and bounded in modulus on every half-plane \({\rm Re}\,z\ge t>0\) by their values at \(t\). Apply compactness of bounded holomorphic families on compact subsets. We have
\[
                 q_2(t)=D_0 t^2+2 B_0 t+2 H_0(t).
\]
The coefficients are unique since \(H_0\) is bounded on \([1,\infty)\). Hence \(D_Y\to D_0\) and \(B_Y\to B_0\) on the full ray.

Here the half-translation matters. We claim
\[
                  \Phi(R;R)-\Phi(2R;R/2)=O(1)                    \tag{120}
\]
as \(R\to\infty\). Indeed (59) compares the half-shifted readings on \((R;R)\) and \((R/2;2R)\). At both shapes the total moving weight in the active axis is bounded. For each nonzero label the ordered values obey (55), as proved following (65) using just separation from zero, local constancy of the labels and (55) for the full ordered list. In particular \(Y\lambda(Y)\) on each such position is nondecreasing. For \(Y\ge1,\ t/Y\ge1/4\), its weight is bounded by the weight at \(Y=1,t=1/4\). Those moving weights are summable, by (57) and the local heat bounds away from zero. This bounds the cost of both shifts in (58). Unshifted symmetry gives (120).

On these two comparable shapes \(G=O(1+R^2)\). For the first series use the same estimate as in (119), for the second use (55) at \(Y=1\) with a lower bound on \(t/Y\). Now
\[
 \Phi(t;Y)=\tfrac12 D_0(tY)^2+B_0 tY(t+Y)+o(R^3)
\]
on the two shapes of (120), using \(a(Y)=B_0 Y^2+o(Y^2)\). Their products are equal and their sums are different multiples of \(R\). Thus (120) forces \(B_0=0\), proving (118).

If \(q_2(t_*)=0\) at any one positive side, then \(D_0=0\) and \(H_0\) vanishes for \(t\ge t_*\). By real analyticity \(H_0\) vanishes identically. Starting with the zeros \(Q_\infty(y^3)=0\) of §21, change one spatial length arbitrarily and then another. This covers all triples. \(\square\)

## 23. Completing the long-time criterion

**PROVED.** We can now use the additive obstruction of §§11–14. We detail why its estimates still hold without the bound by \(K\) in (56).

By §22, (56) holds with \(a\) as in (117), including \(a(\mathbf b)=\lim_{T\to\infty}\Phi(T;\mathbf b)/T\), omitting only \(a\le K\). Thus (62)–(63), (60), and the unshifted estimates of (61) follow as written. For the moving estimates there is a replacement for the small-time upper bound on \(K\). Denote the positive series in \(G\) by \(G_+\), the nonpositive series by \(G_-\). For any fixed \(c>0\) and \(Y\) large, \(G(c;Y)=O_c(Y)\) by (63) and \(G(Y;c)=o(Y)\). Also \(|G_-(c;Y)|\le cY\sum_{j\le0}\lambda_j(1)\). Hence \(G_+(c;Y)=O_c(Y)\). Among \(j\le0\) there are \(O(Y)\) positions with \(\lambda_j(Y)\ge1\), by (55). The number of moving positions with \(\lambda_j(Y)\le1\) is \(O(Y)\) by the charging argument (65) at \(u=1\), using (63) at its one fixed \(t=\epsilon\). This proves
\[
             \sum_{k\ne0}e^{-c\lambda(Y)}=O_c(Y)\quad(Y\ge1).
\]
It also bounds the number of moving positions up to any fixed energy by \(O_c(Y)\), with dependence on that energy.

For \(Y\ge t\ge c>0\), compare the ordered moving lists at \(Y\) and \(Y/t\) if \(t\ge1\), using (55) along each label. This gives an \(O(Y/t)\) bound at time \(t/2\) by the preceding estimate at \(1/2\). For \(c\le t<1\) use the bound at \(c/2\) and compactness when \(Y<1\). For \(t>Y\ge c\) the bound at \(Y/4\) is uniform, and every moving \(\lambda\ge c_0/Y\) by (57). The remaining exponential at time \(t/2\) therefore gives \(O_c(Y/t)\). A further half of the original time absorbs any fixed polynomial in \(t\lambda\). This proves all of (61) and the truncated moving count needed in its continuity proof. The estimates use neither an upper bound on \(K\) nor first-moment bounds before the limit.

Consequently the angular analysis, the integer divisibility in (75) and the first part of §14 give
\[
               a(\mathbf b)=V(\mathbf b)a(1^3),\qquad
      \lambda_j(\mathbf b)=V(\mathbf b)\lambda_j(1^3).
\]
By (115), \(a(1^3)\le0\), since \(G(y;y^3)=G(y^4;1^3)=o(y^4)\). As in §14, strict decrease on the diagonal contradicts the first crossings, and constancy gives the impossible equality \(0=b_*\). This proves \(U\) bounded.

Finally \(e^{T_j W(s)}\le U(s)+C T_j\) on the respective tails by (109). Take the limsup in \(s\), then let \(j\to\infty\), to obtain \(W\to0\). Since \(M_s(1)\le U(s)\), (45) applies. This proves (108). \(\square\)

**PROVED (failure alternative).** Under the same matched inputs, if the conclusion of (2567) fails at arbitrarily large sides for a fixed positive tolerance, then
\[
       \lim_{T\to\infty}\frac1T\limsup_{s\to\infty}
                 \big[F(Ts;s^3)-F(s;s^3)\big]=+\infty .
\]
This follows by contraposition, with the inner limsup allowed to be infinite. A bound at each fixed \(s\) as \(T\) varies would have the limits in a different order.


## 24. Signed averages on disjoint geometric intervals suffice

**PROVED.** There is a weakening of the input of (108). Fix any initial length \(s_*>0\) and any ratio \(\rho>1\), and set \(s_m=s_*\rho^m\). It is sufficient that
\[
 \boxed{\quad
 \liminf_{T\to\infty}\limsup_{m\to\infty}
       \int_{s_m}^{s_{m+1}}\frac{F(Ts;s^3)-F(s;s^3)}{T-1}\,
                                  \frac{ds}{s}<+\infty .
          \quad}                                                 \tag{121}
\]
In particular there is no absolute value and no supremum inside either integral or limit. Conversely \(D(s)\to0\) implies the integrals tend to zero for each fixed \(T>1\) by the reverse proof in §20. The sufficiency proof below uses a curvature integral on the preceding intervals and interpolation of a symmetric polynomial from its restriction to the diagonal.

Write \(h=\log\rho,\ x_m=\log s_m,\ u_m=u(x_m)\), and
\[
 \begin{split}
    A_T(x)&=\frac{F(Ts;s^3)-U(s)}{T-1},\\
    B_T(x)&=A_T(x)-u'(x)/4
            =\int_1^T\frac{T-t}{T-1}J_s(t)\,dt \ge0 .
 \end{split}                                                       \tag{122}
\]
Both \(A_T\) and \(B_T\) are nondecreasing in \(T>1\). Thus a common \(C\ge1\) bounds the integrals of \(A_T\) on \([x_m,x_{m+1}]\) on a tail for each fixed \(T>1\). In particular \(u_{m+1}-u_m\le4C\) on a tail. For a record \(u_N\) from a fixed sufficiently late index, and each \(k\ge1\) for which \(N-k\) is on the chosen tail, we have
\[
 \begin{split}
   u_N-4Ck&\le u_{N-k}\le u_N,\\
   \int_{x_{N-k}}^{x_{N-k+1}} B_T(x)\,dx&\le C k .               \tag{123}
 \end{split}
\]
For the second inequality subtract \((u_{N-k+1}-u_{N-k})/4\) using the first. We use records from the same starting index throughout, increasing only the tail for a given estimate.

Suppose the sequence \(u_m\) is unbounded. For half-integers \(H_n\to\infty\) take the first grid indices \(N=N_n\) from this start with \(u_N\ge H_n\). Thus \(0\le\eta_n=u_N-H_n\le4C\) eventually. Pass to \(\eta_n\to\eta\). Use base lengths \(s_N\) and reference values \(U_n=u_N\). To get (114) in this setup, first fix a sufficiently large \(T_*\). The estimates (111), (113) are valid with \(1+B_{T_*}(x)\) replacing \(L(x)\), for the exponents in that proof. Indeed the Taylor remainder equals \((T_*-1)B_{T_*}\); choose \(T_*\) after the exponents required by (110) and the interpolation. By (123), from a sufficiently late fixed lower endpoint through \(x_N\), the integral of \(1+B_{T_*}\) with weight \(e^{x-x_N}\) is bounded by a constant times \(\sum_{k\ge1}(1+k)e^{-(k-1)h}\). The absorption in (113) proves the same weighted bound for \(j(x)\). Thus the earlier base selection in §21 gives a uniform bound on all raw second derivatives in (114) by (110). Symmetry gives the bound in each of the four variables. This argument did not use a pointwise bound on \(u'\).

We spell out how to bound the sums themselves. Enlarge any compact shape box to \([a,b]^4\) including five distinct preceding diagonal nodes \(\rho^{-l}\), \(1\le l\le5\). On this box interpolate \(F_n-U_n\) linearly in each coordinate between \(a\) and \(b\). The result \(P_n\) is a symmetric polynomial of degree at most one in each variable. The sup error is bounded by the sum of the four separate linear interpolation errors, since each endpoint interpolation is a contraction for the sup norm. Each error is bounded by a constant times the corresponding bound on the pure second derivative. The values at the five diagonal nodes are bounded by (123) and this error. On the diagonal the polynomial has degree at most four, so interpolation bounds its coefficients. Those coefficients determine the full polynomial with bounded cost, since by symmetry monomials of a fixed total degree have identical coefficients and their number is fixed. Thus \(F_n-U_n\) is locally bounded. This also bounds its first derivatives on compact subboxes by convexity.

For \(\beta_n\to0\), it suffices to prove \(W(s_N y)\to0\) at any fixed \(0<y\le1\), by monotonicity of the density from the shortest side. If \(W(s_N y)\ge d>0\) along a subsequence, then \(W(s_N z)\ge d/16\) on \(y/2\le z\le y\). The top term of (122) at any \(T>2\) gives a lower bound on that interval of
\[
             \frac{e^{T d/16}-e^{d/16}[1+(T-1)d/16]}{T-1}.
\]
The interval is covered by a fixed number of preceding intervals with fixed \(k\)'s. Integrate and use (123), first with \(n\to\infty\) at fixed \(T\), then \(T\to\infty\), to get a contradiction. This completes (114).

In the extraction of §21 use \(r_n-H_n\) constant after passage, a half-integer \(b_0\). Now \(b_*=b_0-\eta\) in (116). Instead of (115) we have
\[
 \Phi(1;1^3)=0,\quad
 \Phi(\rho^{-l};(\rho^{-l})^3)\le-\eta,\quad
 \Phi(\rho^l;(\rho^l)^3)\le 4Cl\qquad(l\ge1).                    \tag{124}
\]
To remove the quadratic coefficient on the diagonal, pass in (122) to the limit on any fixed preceding interval. Convergence of the first derivative at time 1 follows by convexity, locally uniform convergence and differentiability of (116). Alternatively integrate \(u'\) using its endpoint values. Thus for \(y\) in each interval \([\rho^{-k},\rho^{1-k}]\), \(k\ge1\), we have the integrated bound
\[
 \int_{\rho^{-k}}^{\rho^{1-k}}
  \frac{\Phi(Ty;y^3)-\Phi(y;y^3)
             -(T-1)y\partial_1\Phi(y;y^3)}{T-1}\,\frac{dy}{y}
                                                            \le Ck. \tag{125}
\]
The derivative \(\partial_1\) is in the time argument. The integrand is nonnegative. The quadratic coefficient in (116) contributes \((T-1)y^2 Q_\infty(y^3)/2\), and each exponential contributes a nonnegative remainder as well. It follows by continuity that \(Q_\infty(y^3)=0\) for \(0<y\le1\). Each surviving first-series entry contributes a remainder tending to \(y\lambda_j(y^3)e^{-y\lambda_j(y^3)}\). On the first interval these entries have bounded energies and \(\lambda_j(y^3)\ge y^3\lambda_j(1^3)\) by (55). Using finite truncation and (125) proves summability at \(1^3\).

The proof of §22 propagates these diagonal zeros to every triple. Indeed begin at any one \(y^3\) with \(y\le1\), and change all three lengths successively, using (118) at each change. Section 23 then applies, using the upper bound along \(\rho^l\) in (124) to get \(a(1^3)\le0\). Strict decrease contradicts (124). In the constant case (124) first forces \(\eta=0\), then \(b_*=b_0\) is a half-integer and cannot be zero. This proves boundedness of \(u_m\).

With bounded grid values, (122) gives a uniform integral bound on \(B_T\) on all sufficiently late intervals, with constant independent of \(T\), though the starting index may depend on \(T\). The same preceding-interval argument with the top term gives \(W(s_m)\to0\). Thus (45) holds on a sufficiently late grid side, proving \(D(s)\to0\) and completing (121). \(\square\)


## 25. A subquadratic curvature test

**PROVED in §§25–28 below.** Define the long-time second difference on a spatial cube by
\[
 {\cal R}_s(T)=
    F((1+2T)s;s^3)-2 F((1+T)s;s^3)+F(s;s^3),\qquad T>0.
\]
Under the matched inputs of the preceding results one has
\[
 \boxed{\qquad D(s)\to0\quad\Longleftrightarrow\quad
      \liminf_{T\to\infty}\frac{1}{T^2}
                        \limsup_{s\to\infty}{\cal R}_s(T)=0 .
                 \qquad}                                         \tag{126}
\]
The reverse proof in §20 gives necessity. The test on the right is a little-oh condition along long stretches of time with no prescribed rate. In particular it makes no linear-growth assumption on the curvature. The new issue is a possible infinite sequence of positive energies accumulating at zero in the additive limit with finite sum of squares but divergent sum. To exclude it I use the length comparison for individual levels, a decomposition using limits in all three spatial axes and a second use of the translation identity, now at a denominator proportional to the long length.

### 25.1. Consequences of the hypothesis

**PROVED.** Write \(\alpha_i=W(s)-X_i\) at the cube. Then
\[
              {\cal R}_s(T)=\sum_i e^{\alpha_i}
                                      (e^{T\alpha_i}-1)^2 .       \tag{127}
\]
Under the right side of (126) the leading summand implies \(W(s)\to0\). In fact any subsequence with \(W(s)\ge d>0\) gives a lower bound \(e^d(e^{Td}-1)^2\) on the inner limsup. Also \(J_s(2)\) is bounded on a tail. To see this use one fixed \(T\ge2\) with (127) bounded there. For \(\alpha\le0\) the ratio
\[
           \frac{\alpha^2 e^{2\alpha}}{e^\alpha(e^{T\alpha}-1)^2}
\]
is bounded by continuity at zero and decay at \(-\infty\). For \(\alpha\ge0\) use the upper bound on \(W\) and continuity again.

Now \(J_s(v)\) for \(v=1/8\) is bounded on a tail, by (110) and log convexity as in (113). Explicitly
\[
              J_s(v)\le C J_{\sigma s}(v)^{1-\theta},
                           \qquad \sigma=v/2,\quad 0<\theta<1 .
\]
The coefficients are bounded since \(W\) is bounded. Start with a compact interval \([s_0,s_0/\sigma]\) of bounded \(J_s(v)\) sufficiently late and iterate on consecutive intervals. This proves (100). Indeed, for \(x_i=e^{-vX_i}\) the part of \(\sum x_i\) with \(\alpha_i<-1\) is bounded by \(J_s(v)\), and on the remainder \(x_i\) is bounded below by a positive constant. Since \(m_2\ge1\), this bounds \(m_1/m_2\). In the square identity of §2, \(a=m_2/m_3\) minimizes \(\sum x_i(1-a x_i)^2\). Use \(e^{v W}\) in its place and \(|1-e^{v\alpha_i}|\le C|\alpha_i|\) to bound this sum by \(C J_s(v)\).

If \(U\) were unbounded, take first upward half-integer crossings as in §21. By (101)–(102) and \(W\to0\), (114) holds and the extraction through (116) is valid. The upper bound in (115) now holds with a possibly changed constant, by (101). Moreover for every compact positive shape range \(I\), uniformly in \(y>0\),
\[
 \begin{split}
 &|\Phi(yt;y\mathbf b)-\Phi(y;y^3)|\le C_I,\\
 &0\le \partial_t^2\Phi(yt;y\mathbf b)\le C_I
                               \qquad((t,\mathbf b)\in I).
 \end{split}                                                       \tag{128}
\]
In the second line one differentiates the composite in \(t\). For fixed \(y\) use (102) at the physical base \(y s_n\) and pass to the limit. The constants there are independent of this base. The derivative bound passes for example by second differences with a small margin on \(I\), using (116) for differentiability. The same compact bounds include first derivatives by convexity. By (127) on the diagonal at base \(y s_n\), the limit of \({\cal R}_{y s_n}(T)\) is at least \(T^2 y^2 Q_\infty(y^3)\) by (116). Thus \(Q_\infty(y^3)=0\) for all \(y>0\).

### 25.2. Removing the quadratic term before knowing summability

**PROVED.** In (116) one has \(Q_\infty(\mathbf b)=0\) at every spatial section. Here is the modification of §22 needed when \(\sum_{j\le0}\lambda_j\) is not yet known to converge. Use \(d\) of (116) in place of \(a\), and define
\[
             g(z)=e^{-z}-1+z,\qquad
   L(t;Y)=\sum_{j\le0}g(t\lambda_j(Y)),\quad
   P(t;Y)=\sum_{j>0}e^{-t\lambda_j(Y)} .
\]
On \(z\ge0\), \(0\le g(z)\le\min(z,z^2/2)\) and \(g\) is nondecreasing. Thus \(L(T;Y)=o(T^2)\) as \(T\to\infty\) on fixed sections by square summability and dominated convergence. For fixed \(t\), (55) gives \(L(t;Y)\le L(tY;1)=o(Y^2)\) as \(Y\to\infty\). This proves the two estimates needed for (119), with \(B_Y=d(Y)/Y^2\). All arguments there through the expansion \(q_2(t)=D_0 t^2+2 B_0 t+2 H_0(t)\) apply. The moving bound giving (120) uses no summability at zero.

For the three pairs
\[
               (R;R),\quad (2R;R/2),\quad(R/2;2R)
\]
we have \(P=O(1)\) by (55). The sum of the quadratic and affine terms is \(\tfrac12 D_0(tY)^2+B_0 tY(t+Y)+o(R^3)\). The low sum \(L\) on the second pair is at least its value on the first pair, and on the third it is at most that value. Indeed \(tY\) is fixed and \(\lambda_j(Y)/Y\) is nonincreasing. The differences of the full values from the first pair are both \(O(1)\) by (120) and symmetry. Subtracting the first value from the second forces \(B_0\le0\), and subtracting the first from the third forces \(B_0\ge0\). This proves (118). Propagate the diagonal zeros as in §22.

We are left with
\[
             \Phi(t;\mathbf b)=b_*+t d(\mathbf b)
                      +\sum_{j\le0}g(t\lambda_j(\mathbf b))
                      +\sum_{j>0}e^{-t\lambda_j(\mathbf b)}.        \tag{129}
\]
In particular the affine remainder from time 1 to \(T\ge1\) at a fixed section is
\[
       \Phi(T)-\Phi(1)-(T-1)\Phi'(1)
                  = \sum_j e^{-\lambda_j}g((T-1)\lambda_j).        \tag{130}
\]
The sum is over all surviving indices and is independent of where the offset was split.


## 26. If the small positive energies were not summable

**PROVED below by contradiction.** For (129) with (55), (57)–(59) and (128),
\[
                         \sum_{j\le0}\lambda_j(1^3)<\infty .      \tag{131}
\]
The uniformity in (128) is used when changing the base of a second limit. The normalization will not require a power law.

### 26.1. The second limit

Suppose (131) fails. For \(R\ge2\) define
\[
 K_R=\sup_{y>0}\left[
      \Phi(Ry;y^3)-\Phi(y;y^3)-(R-1)y\,\partial_1\Phi(y;y^3)\right].
\]
Here \(\partial_1\) denotes the derivative in the first argument. We have \(K_R=O(R^2)\) by (128) and the decrease of the second time derivative in (129), or \(g(z)\le z^2/2\) in (130) in the new units. But \(K_R/R\to\infty\), using finite truncation in (130) at \(y=1\). Choose \(R=R_n\to\infty\) positive integers divisible eventually by every fixed positive integer, for example \(n!\), and choose \(y_n>0\) realizing at least \((1-1/n)K_R\). Write \(K=K_R\) in this limit. Set
\[
 \begin{split}
  \Psi_n(t;\mathbf b)&=\Phi(y_n t;y_n\mathbf b)-\Phi(y_n;y_n^3),\\
  \ell_{n,j}(\mathbf b)&=y_n\lambda_j(y_n\mathbf b).
 \end{split}
\]
These retain (55), (57)–(59), with the same labels at the indicated sections. For the shifted \(\Psi_n\) use the same subtraction. All compact bounds in (128) are uniform in \(n\).

For positive rational \(u,b_1,b_2,b_3\), take a common subsequence giving finite limits
\[
           h(u;\mathbf b)=\lim_{n\to\infty}\frac{\Psi_n(uR;\mathbf b)}{K}.
                                                                    \tag{132}
\]
The following bounds justify that extraction:
\[
 \begin{split}
 &h(1;1^3)=1,\qquad 0\le h(y;y^3)\le1,\\
 &c\,h(u;\mathbf b)\le h(cu;\mathbf b)\le c^2 h(u;\mathbf b)
                                                     \quad(c\ge1),\\
 &h(u/c;t)\le h(u;ct)\le h(cu;t)\quad(c\ge1).
 \end{split}                                                       \tag{133}
\]
In the last line two spatial spectators are fixed and \(t\) is the third spatial length. All inequalities on restricted parameter sets use positive rationals. The limit is symmetric in the three spatial lengths.

**Proof.** At any fixed section the size of the constant and linear terms in the time expansion of \(\Psi_n\) about 1 is \(O(1+uR)\) at \(uR\), negligible compared with \(K\) by assumption. Thus (132) uses just (130) with \(\ell_{n,j}\) in place of \(\lambda_j\). At all fixed sections
\[
                       \sum_j \ell_{n,j}^2 e^{-a\ell_{n,j}}=O_a(1)
                                                                    \tag{134}
\]
for every fixed \(a>0\), allowing dependence on the section, by (128)–(129). The part of (130) at \(\ell_{n,j}>\epsilon\) is \(O_\epsilon(R)\) for fixed \(u\), by (134) and \(g(z)\le z\). On the rest \(e^{-\ell}\) differs from 1 by at most \(\epsilon\). For \(c\ge1\),
\[
                        c g(x)\le g(cx)\le c^2 g(x),\qquad x\ge0.
\]
The lower bound follows by convexity with \(g(0)=0\), the upper by integrating the decreasing second derivative twice. Thus replacing \(uR-1\) by \(uR\) in this small-energy comparison costs a ratio tending to one. By (55), on each fixed spatial box the values of \(\ell_{n,j}\) are between two positive fixed multiples of their value on \(1^3\). It follows first that the remainders on that box for fixed \(u\) are \(O(K)\), comparing the bounded low range to (130) on \(1^3\) and using (134) on the high range. Hence we can pass to the common limits. To compare any fixed pair of sections restrict both lists to the same indices with \(\ell_{n,j}(1^3)\le\epsilon\), use the just proved bounds and then send \(\epsilon\) to zero. This proves the last two lines of (133) by (55) and the bounds on \(g\). For the first line at \(y^3\) expand around time \(y\) instead, using \(y_n y\) in the supremum for \(K_R\). The omitted terms cost \(O_y(R)\). The choice of \(y_n\) proves the equality at the unit cube. \(\square\)

### 26.2. Two limits in each axis

**PROVED.** Fix two spectators and abbreviate the function as \(h(u;t)\). Define
\[
    d_+(z)=\lim_{t\to\infty}h(z/t;t),\qquad
    d_-(z)=\lim_{t\downarrow0}h(zt;t).
\]
Both are decreasing limits towards the indicated endpoints, by the last line of (133). Then
\[
 \max\{d_+(ut),d_-(u/t)\}
            \le h(u;t)\le d_+(ut)+d_-(u/t).                       \tag{135}
\]

**Proof.** The lower bounds follow by the definitions. For the upper bound consider the reading \(\Psi_n(t;uR)\) by symmetry, using the fixed spectators. Let \(k\) be the label in the spatial direction \(uR\). For a fixed prime \(p\), average all \(p\) shifts \(l/p\) and subtract from the unshifted sum. The result is precisely \(\sum_{p\nmid k}e^{-t\ell}\) by (58) and character orthogonality. By (59), each nonidentity shifted term reads at time \(uR/p\) on the section \(pt\), with an inverse shift there. At this fixed section moving energies are bounded below by a fixed positive number by (57), and (134) controls their total heat weight at time 1. Thus their shift costs tend to zero. It follows that
\[
  \lim_{n\to\infty}K^{-1}\sum_{p\nmid k} e^{-t\ell(uR)}
     =(1-1/p)\,[h(u;t)-h(u/p;pt)].                               \tag{136}
\]
This uses an actual projection, so the left side is nonincreasing on replacing \((u,t)\) by \((cu,ct)\), \(c\ge1\). Indeed for each nonzero fixed label (55) holds along its own ordered sublist as in the proof of (120). The term \(t\ell\) cannot decrease under this change. The same argument applies to the union of the indicated labels.

Send \(p\) through the primes to infinity in (136). It follows that \(h(u;t)-d_+(ut)\) is nonincreasing under the same simultaneous enlargement. On shrinking \((u,t)\) by a common factor to zero its upper limit is at most \(d_-(u/t)\). This proves (135). \(\square\)

### 26.3. The three-axis consequence

**PROVED.** For a sign pattern \(\varepsilon\in\{-1,1\}^3\) let \(C_\varepsilon(z)\) be the limit of
\[
                  h\left(z\prod_i b_i^{-\varepsilon_i};\mathbf b\right)
\]
as each \(b_i\) tends to infinity for sign \(+1\), or to zero for sign \(-1\). The limits are monotone towards their endpoints in each coordinate by (133), so are infima and commute. They are nonnegative, and obey the growth bounds of the second line of (133). Repeated application of (135) gives
\[
 \max_\varepsilon C_\varepsilon\left(u\prod_i b_i^{\varepsilon_i}\right)
   \le h(u;\mathbf b)
   \le \sum_\varepsilon C_\varepsilon\left(u\prod_i b_i^{\varepsilon_i}\right).
                                                                    \tag{137}
\]
Indeed (135) in any remaining variable passes to each preceding limit, by applying it before taking that limit, with the compensating factor in the first argument. No uniform rate of convergence at a corner is required.

Take \(u=y,\ \mathbf b=y^3\). By (133) each \(C_\varepsilon(y^{1+\sum_i\varepsilon_i})\le1\) for every \(y\). A nonzero \(C_\varepsilon\) grows at least linearly from any positive value. Thus \(1+\sum_i\varepsilon_i=0\) for every nonzero term. There is at least one by \(h(1;1^3)=1\). The remaining terms, with one plus and two minus signs, have an identical function by symmetry. Call it \(C_\circ\). It satisfies \(C_\circ(1)>0\). In particular for two small lengths \(t,B\le1\) and remaining length 1,
\[
 \begin{split}
    D_{t,B}:=C_\circ(1/(tB))&\le h(1;t,B,1)
                             \le(1+B^2+t^2)D_{t,B},\\
                    d_+(t)&\le t^2 D_{t,B}.                       \tag{138}
 \end{split}
\]
Here \(d_+\) opens the \(t\) axis with spectators \(B,1\). For the upper bound the other two arguments of \(C_\circ\) are \(B/t\) and \(t/B\). Use at least linear growth. In the \(d_+\) limit only the term with the plus in the \(t\) axis survives, with argument \(t/B\), as the other arguments tend to zero. Note that \(D_{t,B}\to\infty\) as \(t\downarrow0\) for each fixed \(B>0\).


## 27. The required axial momentum cannot survive a transverse change

### 27.1. An upper bound on the entire moving sum

**PROVED.** Keep spectators \(B,1\) fixed. In the notation of (132) put
\[
       M_n(t,B)=\sum_{k\ne0}e^{-t\ell_{n,j}(R,B,1)} .
\]
The sum takes every occurrence with nonzero label in the \(R\) direction. The following bounds hold at fixed \(0<t\le1\), with the same finite \(C_B\) for all such rational \(t\):
\[
 \begin{split}
 h(1;t,B,1)-d_+(t)
    &\le \liminf_n M_n(t,B)/K\\
    &\le \limsup_n M_n(t,B)/K
                    \le h(1;t,B,1)+C_B .                         \tag{139}
 \end{split}
\]
The lower estimate follows by (136) and then \(p\to\infty\). We cannot just bound the moving sum by the raw trace after the additive subtraction. Here is the upper estimate.

**Proof.** Write \(Y\) for the axial length and suppress the spectators. At \(Y=R\), \(\Psi_n(t;R)=O_B(K)\) at any fixed rational time near 1, by (132) and symmetry. In particular \(|\Psi_n(1;R)|+|\partial_1\Psi_n(1;R)|\le C_B K\) by convexity and secants at \(1/2,2\). Define
\[
       S_n(t;Y)=\Psi_n(t;Y)-t\partial_1\Psi_n(t;Y),\qquad
                           J_0(z)=(1+z)e^{-z}.
\]
Here \(\ell_j(Y)\) abbreviates \(\ell_{n,j}(Y,B,1)\). In (129) the linear coefficient drops out. Consequently
\[
       S_n(1;R)-S_n(1;1)
                     =\sum_j[J_0(\ell_j(R))-J_0(\ell_j(1))].     \tag{140}
\]
This difference is absolutely convergent for each \(n\), since \(1-J_0(z)\le z^2/2\) and the low entries are square summable. Its left side is \(O_B(K)\).

Initially at \(Y=1\) we have
\[
 \sum_{\ell_j(1)\le1/R} R^2\ell_j(1)^2
             +\sum_{\ell_j(1)>1/R} J_0(\ell_j(1))\le C_B K .
\]
In fact the first sum and the number of indices in \(1/R<\ell_j(1)\le1\) are controlled by (130) on this section at time \(R\), which is \(O_B(K)\) by (132), (128). Use \(g(z)\ge c z^2\) on \(0\le z\le1\) and \(g(z)\ge c\) for \(z\ge1/2\). Above 1 use (134). In (140) the negative contribution on the initial set \(\ell_j(1)\le1/R\) is bounded in modulus by the first sum above by (55). Therefore
\[
                \sum_{\ell_j(1)>1/R} J_0(\ell_j(R))\le C_B K.     \tag{141}
\]

Every moving occurrence of \(\ell(R)\le1\) can be charged to an index in (141) with \(\ell_j(R)\le2\). Indeed along \(1\le Y\le R\) the ordered values \(R\ell_j(Y)/Y\) are nonincreasing. At the start no moving value is below 2 for large \(R\) by (57). At the end all the occurrences in question are below every threshold in \((1,2)\). Apply the threshold-crossing argument in (65) on this finite interval for each \(n\), avoiding endpoint values and constant subintervals. The crossing indices had \(\ell_j(1)>1/R\) and have \(\ell_j(R)\le2\). There are only finitely many relevant indices by (55), and moving labels stay locally separated from zero. Thus the moving count at \(\ell\le1\) is \(O_B(K)\) by (141).

At \(\ell>1\) the sum of \((1+\ell)e^{-\ell}\) at \(Y=R\) is also \(O_B(K)\), now by the time Taylor remainder from 1 to \(1/2\) on this section. Each term is \(e^{-\ell}(e^{\ell/2}-1-\ell/2)\), bounding a positive constant times \((1+\ell)e^{-\ell}\) for \(\ell\ge1\). This uses just the values and derivative already bounded. At \(0<t\le1\) the analogous nonnegative remainders for the moving occurrences sum to at most the whole remainder. Adding their constant and linear terms back costs at most \(C_B K\) uniformly in \(t\), by the count and last heat bound. Thus
\[
                         M_n(t,B)\le \Psi_n(t;R)+C_B K .
\]
This proves (139). \(\square\)

### 27.2. A denominator increasing with length

**PROVED.** For fixed \(0<B\le1\) and rational \(t>0\) sufficiently small, a fixed positive fraction in the normalization of (138)–(139) has \(|k|\) of order at least \(R/t\). More precisely there are \(\epsilon,\delta>0\) independent of \(B,t\) such that
\[
 \liminf_n \frac1{K D_{t,B}}
           \sum_{|k|\ge\epsilon R/t}e^{-t\ell_{n,j}(R,B,1)}
                                                  \ge \delta .    \tag{142}
\]
We use rational \(B\) also, as in (132).

**Proof.** Fix a sufficiently large integer \(A>1\). For all sufficiently large \(n\) take \(q=R/(At)\), an integer by the choice of \(R\). By (59) the shifted value at \(1/q\) on \((t;R)\) crosses to one at time \(At\) on spatial length \(R/A\). This is bounded above by its unshifted value, by (58) and reality. Therefore
\[
 \liminf_n K^{-1}\sum_{k\ne0}
      (1-\cos(2\pi k/q))e^{-t\ell_{n,j}(R,B,1)}
           \ge h(1;t,B,1)-h(1/A;At,B,1).
\]
Here the identity with denominator \(q\) holds on the already taken limit for every integer \(q\). No passage from a mesh with a growing denominator is required. By (137) the three arguments for the second term on the right are \(1/(A^2 t B),\ B/(A^2t),\ t/B\). Thus the right side is at least
\[
                [1-(1+B^2)/A^2-t^2]D_{t,B}.
\]
It is bounded below by a fixed positive multiple of \(D_{t,B}\). By (138)–(139), \(\limsup_n M_n(t,B)/(K D_{t,B})\le4\) for all sufficiently small \(t\) at that \(B\). On \(|k|<\epsilon R/t\) the loss factor is at most \(2\pi^2 A^2\epsilon^2\). Choose \(\epsilon\) sufficiently small, and use the bound 2 on the other loss factors. This proves (142). \(\square\)

### 27.3. The contradiction

**PROVED.** For any fixed integer \(c>1\), shrinking the transverse period from \(B\) to \(B/c\) while increasing time from \(t\) to \(ct\) gives
\[
                  M_n(t,B)\ge M_n(ct,B/c)
\]
even on every sublist specified by a set of nonzero axial labels. Indeed each ordered position at a fixed nonzero axial label satisfies (55) for this transverse length change, by the same local argument as for (120). The separation from zero follows from (57) at the fixed axial length \(R\) throughout the change, for each \(n\). Thus \(ct\ell(R,B/c,1)\ge t\ell(R,B,1)\) on that ordered sublist.

For the labels in (142), (57) also gives \(ct\ell(R,B/c,1)\ge c\epsilon/C_{\rm m}\) for the absolute momentum constant \(C_{\rm m}\) of (57). Their weight at the new shape is at most
\[
                      e^{-c\epsilon/(2C_{\rm m})}M_n(ct/2,B/c).
\]
For fixed \(c,B\) and all sufficiently small rational \(t\), the limsup of this last heat mass before the exponential factor, divided by \(K D_{t,B}\), is bounded by an absolute constant. Indeed the new product of the two lengths is \(tB/2\), and \(C_\circ(2z)\le4 C_\circ(z)\). Use (138)–(139) and then \(D_{t,B}\to\infty\). Choose \(c\) once so large that the exponential times that absolute bound is less than \(\delta/2\). Consequently
\[
 \liminf_n\frac{M_n(t,B)-M_n(ct,B/c)}{K D_{t,B}}
                                                  \ge \delta/2
\]
for all sufficiently small rational \(t\) at each fixed rational \(0<B\le1\).

But the product \(tB\) itself is unchanged for \(ct,B/c\). Apply the upper estimate of (139) at the first shape and the lower one at the second, using (138). This bounds the limsup of the same quotient by
\[
                 B^2+t^2+(ct)^2+C_B/D_{t,B}.
\]
Choose \(B\) small enough and then \(t\) sufficiently small. This is a contradiction. It proves (131). \(\square\)

## 28. Conclusion of the curvature test

**PROVED.** By (55) the convergence in (131) extends to every spatial section. In (129) absorb the now summable linear terms into \(a\) as in (117). The proof of §23 applies with (115) using the bound from (101). Thus unbounded \(U\) was impossible. Since \(W\to0\) and \(U\) is bounded, (45) applies, completing (126). \(\square\)

**PROVED (which obstruction remains under bounded defect).** Under (100) and \(W\to0\), (126) is equivalent to the following condition on the raw exponents \(\alpha_i=W-X_i\):
\[
          \lim_{\epsilon\downarrow0}\limsup_{s\to\infty}
                     \sum_{|\alpha_i|\le\epsilon}\alpha_i^2=0 .   \tag{143}
\]
For one direction (127) divided by \(T^2\) bounds a fixed positive multiple of this sum at \(\epsilon=1/T\) for \(T\ge1\). For the other direction fix \(\epsilon\). On \(\alpha_i<-\epsilon\) the contribution after division is at most \(J_s(1)/(\epsilon T)^2\), with bounded \(J_s(1)\) by (102). On \(|\alpha_i|\le\epsilon\) it is at most \(e^{(1+2T)W(s)}\sum\alpha_i^2\). For fixed \(T\), eventually there is no \(\alpha_i>\epsilon\) and the prefactor tends to 1. Take the indicated limits. This identifies the role of the quadratic term in §25. The argument excluding divergent first moments did not assume a power rate in (143).


## 29. A square-root logarithmic pressure rate under bounded defect

**PROVED.** Under (100), another sufficient condition is
\[
               \boxed{\quad \sqrt{U(s)}\,W(s)\to0 .\quad}         \tag{144}
\]
In particular \(W(s)=o(1/\sqrt{\log s})\) suffices with bounded defect. The argument also explains an obstruction to simply deleting the rate.

If \(U\) is bounded use (45) since \(W\to0\). Otherwise take first upward half-integer crossings as in §25.1. We still have (114)–(116), (128), since we assumed (100) and \(W\to0\). We do not assume (126) or (143). On the present sequence, uniformly on compact shape sets, we have the stronger estimate
\[
                         \sqrt{U_n}\,\beta_n(\mathbf b)\to0 .
\]
Indeed compare to a fixed shorter diagonal and use \(U(y s_n)=U_n+O_y(1)\) from (101). Consequently the additive errors of the level comparisons, including the reference corrections, are \(o(U_n^{-1/2})\) at fixed lengths. This proves
\[
       (y/z)^2 Q_\infty(y,B,C)\le Q_\infty(z,B,C)
                       \le (z/y)^2 Q_\infty(y,B,C)\quad(y\le z).  \tag{145}
\]
To verify this assertion, fix \(v<y\) and omit the last \(l\) entries in the first \(r_n\). On the remaining initial segment compare the Euclidean norms of the arrays \((E_{n,i}-\beta_n)\) at \(y,z\). They differ from the corresponding norms of \(A_i\) in (1017) with reference \(v\) by \(o(1)\), since \(r_n=U_n+O(1)\). The two norms of \(A_i\) compare in both directions by the factor \((z-v)/(y-v)\). Take \(n\to\infty\) and then \(l\to\infty\) using (116)'s square-sum definition of \(Q_\infty\). The squared norms retained in this order give exactly \(Q_\infty\), since the omitted offsets exhaust the first-series nonzero atoms. Finally take \(v\downarrow0\), giving (145).

We show \(Q_\infty=0\). Otherwise it is positive at the unit section by (145). Use §§26–27 with the following changes. With \(Q_\infty\) now present, (130) has the additional nonnegative term \((T-1)^2 Q_\infty/2\). Thus \(K_R/R\to\infty\) even without an assumption on (131). The upper bound \(K_R=O(R^2)\) is unchanged. In (132) the additional contribution uses \(Q_n^*(\mathbf b)=y_n^2 Q_\infty(y_n\mathbf b)\), uniformly bounded on compact shapes by (128). It obeys (145) and the same growth comparisons (133) after multiplication by \(u^2\). Thus the proof of (133), including the uniform comparison to \(K_R\), goes through with this additional term. The angular identities involve only differences at fixed time and section, so (136) still holds. The other uses of (129) require only the following checks. In (140) one adds \(-[Q_n^*(R,B,1)-Q_n^*(1,B,1)]/2\) on the right, which is \(O_B(K)\) since \(K\ge cR^2\) and (145) applies. All bounds using nonnegative Taylor remainders hold with an extra nonnegative term. The remaining proof through the contradiction in §27.3 is unchanged. This excludes positive \(Q_\infty\).

We now have (129)–(130) and (128). Apply (131) and §28 to get the contradiction at the first crossings. This proves (144), with the logarithmic consequence by (101). \(\square\)

**ARGUED (remaining point in this approach).** With only \(W\to0\), the per-position errors in (1017) are \(o(1)\) on compact shapes. Their norm over a list of length about \(U\) need not be small by that estimate. Thus (55) for surviving positive energies does not give (145) for variance carried by entries disappearing at zero. In (145) the direction bounding growth on *decreasing* the spatial side is especially important in (133).


## 30. One curvature reading per multiplicative interval

**PROVED.** Fix \(\rho>1\), a reference \(s_*>0\), and intervals \(I_m=[s_*\rho^m,s_*\rho^{m+1}]\). Besides (126), each of the following is individually equivalent to \(D(s)\to0\):
\[
 \begin{split}
 &\liminf_{T\to\infty}\limsup_{m\to\infty}
                  \inf_{s\in I_m} J_s(T)=0,\\
 &\liminf_{T\to\infty}\limsup_{m\to\infty}
                  \inf_{s\in I_m}\frac{{\cal R}_s(T)}{T^2}=0.
 \end{split}                                                       \tag{146}
\]
The choice of \(s\) within an interval can depend on \(T\) and \(m\). The second criterion uses just ordinary partition sums. The result also permits replacing either infimum by a mean with any probability measure on that interval.

**Proof.** Necessity even with suprema follows from §20 for \({\cal R}\), and for \(J\) by (3) with constant \(r\), \(W\to0\), using a time margin for fixed \(T>1\). Suppose one of the conditions holds. Take \(T_j\to\infty,\ T_j>2\), and positive \(e_j\to0\) so that for each \(j\) all sufficiently late intervals contain a reading of the indicated quantity \(\le e_j\).

The top summand alone bounds \(W(s)\) at these readings by \(\sqrt{e_j}\) for either condition, by (127) or the formula for \(J\). On the full next interval, monotonicity gives \(W\le\rho^8\sqrt{e_j}\). Thus \(W\to0\). Fix just one \(j\). There are chosen sides \(z_m\in I_m\) with \(J_{z_m}(T_*)\le C\) at one fixed \(T_*>1\). For the first condition take \(T_*=T_j\), and for the second take \(T_*=2\) by the ratio argument in §25.1.

Use again \(\sigma=v/2\) and take an integer \(l\ge1\) so large that \(\rho^{1-l}\le\sigma\). The earlier time \(\sigma z_m\) and spatial sides \(z_m\) are between \(z_{m-l}\) and a fixed multiple of it. Thus (110) and bounded \(W\) give
\[
                   J_{z_m}(\sigma)\le C'J_{z_{m-l}}(v).
\]
Log convexity between \(\sigma,T_*\) now gives \(J_{z_m}(v)\le C'' J_{z_{m-l}}(v)^{1-\theta}\) with \(\theta>0\) fixed. Iterate on the finitely many residue classes of \(m\) to get bounded \(J_{z_m}(v)\). For any \(s\in I_m\) we may again apply (110) from \(z_{m-l}\), since \(v s\ge z_{m-l}\) and the ratios are bounded. This proves bounded \(J_s(v)\) throughout the tail, and hence (100) by the proof of §25.1.

Take first crossings if \(U\) is unbounded, with (114)–(116) and (128). For every fixed \(j\) take a good side for \(T_j\) in the interval containing \(s_n\), of the form \(y_{n,j}s_n\) with \(\rho^{-1}\le y_{n,j}\le\rho\). Take further limits \(y_{n,j}\to y_j\) simultaneously. For either hypothesis
\[
                           y_j^2 Q_\infty(y_j^3)\le e_j .
\]
For the second this is the limiting second difference in §25.1. For the first, time derivatives also converge at these points. Indeed the sums minus \(U_n\) have uniformly bounded second time derivatives on compact real boxes by (114), and the third derivatives are bounded on smaller boxes by using a shorter time for negative exponents and the uniform upper bound on positive ones. Ordinary difference quotients and locally uniform convergence therefore give the limit for \(J\) at moving real points. In (116) the second derivative contains \(Q_\infty\) with the other terms nonnegative. Take a limit point of \(y_j\) to obtain at least one diagonal zero by continuity. Just one is enough for §25.2, since (118) transfers a zero along any chosen axis. Consequently the proof in §§26–28 applies. With \(U\) bounded use (45). The mean versions follow by the infimum and supremum comparisons. \(\square\)

## 31. Short-time tests with even the ratios of successive sizes unbounded

**PROVED.** Let \(s_n\to\infty\) be increasing, and put \(\delta_n=D(s_n)\). On the same matched data, there is a small absolute constant \(c>0\) such that
\[
     \delta_n\longrightarrow0,\qquad
       \delta_n (s_{n+1}/s_n)^6\le c\quad\text{eventually}
             \quad\Longrightarrow\quad D(s)\to0.                 \tag{147}
\]
Here shrinking tolerances allow an increasing factor between tested sides. The proof controls only a rank across each interval. Controlling the defect there directly by raising a square estimate would cost extra powers.

**Proof.** If some sufficiently late \(\delta_n=0\) use (10). Otherwise start at \(s_n\) in its units with \(r_n\) as in (3), and let \(H=s_{n+1}/s_n\). Use (15) and then (14) for three changes from 1 to \(H\). At the successive inputs the values of \(\Delta\) may be taken to be \(C_0\delta_n,C_1\delta_n H^2,C_2\delta_n H^4\), with absolute constants in this assertion. Indeed the center \(c_0\) remains fixed, and the three time margins in (14) can be fixed successively in advance. Each required condition \(H\sqrt\Delta\le c_1\) and each smallness condition is met by making \(c\) sufficiently small. Thus at \(H^3\), still in the original units, the first \(r_n\) centered exponents have square sum \(\le C\delta_n H^6\), and the remaining heat sum at a fixed \(u<1\) is \(\le C\delta_n H^6\).

When \(H\ge8\), take \(c\) so small that the largest centered exponent has absolute value \(\le1\), and every exponent after \(r_n\) is below \(-2-8\log 2\). Their excitation energies then exceed \(8\log 2\) in original units, so none counts in \(r_{n+1}\). When \(1\le H<8\), all first exponents have modulus \(O(\sqrt{\delta_n})\) and the upper bound on later exponents tends uniformly to \(-\infty\). Thus again \(r_{n+1}\le r_n\) for large \(n\). The positive integer ranks are bounded on a tail. Hence so are the \(R_{s_n}\) by (3) and \(m_2\ge r_n/4\), and (10) eventually holds. \(\square\)

**PROVED (fixed-ratio variant for (2567)).** For every fixed upper bound \(H_0\) on \(s_{n+1}/s_n\) and every fixed \(\epsilon>0\), there is a fixed \(\delta_*>0\) for which \(D(s_n)\le\delta_*\) eventually implies \(D(s)\le\epsilon\) throughout the tail. For any large \(s\), take the last \(s_n\le s/8\). Then \(8\le s/s_n\le 8H_0\), so the consequence following (16) gives \(D(s)\le C_{H_0}\delta_*\). Take \(\delta_*\) sufficiently small for that estimate and \(C_{H_0}\delta_*\le\epsilon\).


## 32. Opening two directions in the variance term

**PROVED in §§32–34 below.** There is an endpoint improvement of (144). Put
\[
                  P_1(s)=s^4 p_1(s).
\]
Assume bounded \(D\) on a tail, and \(\liminf W=0\). Then
\[
  \boxed{\qquad
     \sup_{s\ \mathrm{large}}\sqrt{U(s)}\,W(s)<\infty,\qquad
     \sqrt{U(s)}\,P_1(s)\longrightarrow0
              \quad\Longrightarrow\quad D(s)\longrightarrow0 .
                      \qquad}                                    \tag{148}
\]
In particular \(W=O(1/\sqrt{\log s})\) and \(P_1=o(1/\sqrt{\log s})\) suffice with bounded \(D\). The little-oh in the second condition concerns the pressure with only **one** period left finite. A central point in this improvement is to open two spatial directions in \(Q_\infty\), without assuming (145).

### 32.1. Shape order in the additive limit

**PROVED.** Use the first-crossing setup with (116), (128), (55), (57)–(59), allowing both \(Q_\infty\) and a nonsummable first moment. Write \(Q=Q_\infty\) in §§32–34. By §25.2 through its proof of (118) we have, with the two spectators \(B,C\) suppressed,
\[
       Q(Y)=Y^2 D_2(B,C)+2 H(Y;B,C),\qquad
       D_2(B,C)=\lim_{Y\to\infty} Q(Y,B,C)/Y^2,                    \tag{149}
\]
where \(H\ge0\) is nonincreasing in \(Y\). The vanishing of \(Q\) on the diagonal was used only *after* (118). In particular \(Q(Y)/Y^2\) is nonincreasing.

Write \(S(t;Y)=\Phi(t;Y)-t\partial_1\Phi(t;Y)\). At fixed area \(A=tY\) use \(r=Y/t\) and
\[
 \begin{split}
     f(A,r)&=\Phi(t;Y)-\Phi(\sqrt A;\sqrt A),\\
     m(A,r)&=\sum_{k\ne0}e^{-t\lambda(Y)}
 \end{split}
\]
for the unshifted change and the axial moving sum, respectively. The function \(f\) is nonnegative and nondecreasing in \(r\ge1\). Indeed
\[
 \begin{split}
  2\partial_{\log r} f(A,r)
    &= S(t;Y)-S(Y;t)\\
    &= \tfrac12[Y^2 Q(t)-t^2 Q(Y)]\\
    &\quad+\sum_j\big[J_0(t\lambda_j(Y))-J_0(Y\lambda_j(t))\big]
       \ \ge0 ,                                                  \tag{150}
 \end{split}
\]
where \(J_0(z)=(1+z)e^{-z}\). To justify differentiation, (116) can be differentiated once locally uniformly in time, using square summability on the low series, also uniformly on compact spatial sets by (55). Both first partials are continuous by symmetry. The constants in the difference of the two \(S\)'s cancel including the low-series subtractions. Each summand is nonnegative by (55), and the other term by (149).

The moving sum \(m(A,r)\) is nondecreasing in \(r\) for fixed \(A\), and nonincreasing in \(A\) for fixed \(r\), by the two orders of (55) on each nonzero label. By (59) and the nonnegative shift loss, for integers \(q\ge1\),
\[
          f(A,r)\le 2m(A,r)+ f(A,r/q^2).
\]
Here \(f(A,r)=f(A,1/r)\). In particular \(f(A,4)\le2m(A,4)\), and taking \(q=\lfloor\sqrt r\rfloor\) proves
\[
                  0\le f(A,r)\le 2m(A,r)+2m(A,4)
                                                       \quad (r\ge1).
                                                                    \tag{151}
\]


### 32.2. Which variance is carried by moving levels?

**PROVED.** For every fixed \(t,B,C>0\),
\[
      \lim_{Y\to\infty} Y^{-2}\sum_{k\ne0}e^{-t\lambda(Y,B,C)}
              =H(t;B,C),\qquad
          t^2 H(t;B,C)\ \text{is nonincreasing in }t.             \tag{152}
\]
The normalization in (149) includes the factor 2 so that (152) has constant one.

**Proof.** First \(m(tY,Y/t)=O_t(Y^2)\) for \(Y\ge1\) with these spectators. Here is a direct bound. For \(j>0\) use the estimate on \(H_Y\) in (119) with the modification in §25.2. Among \(j\le0\) there are at most \(O(Y^2)\) with \(\lambda_j(Y)>1\), by \(\lambda_j(Y)\le Y\lambda_j(1)\) and the finite sum of squares at 1. To count moving occurrences with \(\lambda(Y)\le1\), follow \(Y\lambda_j(b)/b\) for \(1\le b\le Y\). Initially no moving occurrence is below 2 for large \(Y\), by (57). As in the proof of (141), a threshold between 1 and 2 charges each final such occurrence to an ordered index with \(\lambda_j(1)>1/Y\) and \(\lambda_j(Y)\le2\). There are \(O(Y^2)\) such indices, by the same low square sum at 1 and the bound on the positive series at \(Y\). The finitely bounded range of \(Y\) follows by compactness. This proof uses square summability only.

It follows from (55) along nonzero labels, comparing to time \(t_0\) at the same aspect, that \(m(tY,Y/t)\le C_{t_0}(Y/t)^2\) uniformly for \(Y\ge t\ge t_0>0\). In making this comparison the starting spatial length \(t_0Y/t\) can lie in \([t_0,1]\), where we use compactness. The same bound, with a changed constant, holds for \(f\) by (151), since \(m(A,4)\) stays bounded for \(A\ge t_0^2\).

At a fixed \(t>0\), we have
\[
                  Y^{-2} f(tY,Y/t)\longrightarrow H(t;B,C).       \tag{153}
\]
Indeed \(\Phi(t;Y)/Y^2\to Q(t)/2\) by symmetry and (116). Also \(\Phi(R;R)/R^4\to D_2/2\). For the latter statement the quadratic term gives this value by (149), \(d(R)=o(R^2)\) by the proof of (118) as modified in §25.2, the low sum is bounded by \(L(R^2;1)=o(R^4)\) there and the positive series is bounded by comparison at 1.

For each \(Y\) average the projection identity of (136) over primes \(p\in[Y^{1/4},C_0Y^{1/4}]\) with the fixed \(C_0\) of §8.1. The number of primes tends to infinity by the elementary estimate there. Before division or passage to a limit the projection reads
\[
 \sum_{p\nmid k} e^{-t\lambda(Y)}
   =(1-1/p)[f(tY,Y/t)-f(tY,Y/(p^2t))]
                       +\sum_{p\nmid k'} e^{-(Y/p)\lambda(pt)} .   \tag{154}
\]
Indeed the nonzero numerators permute by inversion. The second \(f\) in brackets is \(O_t(Y^2/p^4)\), by the uniform bound just proved. The last sum is bounded by \(m(tY,1)\) by the aspect order for large \(Y\), hence is \(O_t(1)\). In the average on the left, every \(0<|k|\le Y^2\) is lost at only boundedly many primes, by taking the product of the prime divisors in this range. The remaining tail \(|k|>Y^2\) costs \(O_t(Y^2 e^{-c_t Y})\) by (57) and the moving bound at \(t/2\). Thus the average is the whole moving sum up to \(o_t(Y^2)\). Equation (153) proves the first claim. For \(c\ge1\), increasing \(t,Y\) both by \(c\) does not increase any of the moving weights along a fixed nonzero label. Divide by \(Y^2\) and take limits to get \(c^2 H(ct)\le H(t)\). \(\square\)


## 33. One finite direction must still see the variance

**PROVED.** Define
\[
       D_1(t)=\lim_{B,C\to\infty}\frac{Q(t,B,C)}{B^2 C^2}
                    =\lim_{B\to\infty}\frac{D_2(t,B)}{B^2}.       \tag{155}
\]
Both limits exist and agree since the functions divided by the indicated squares are nonincreasing in each of those variables separately, by (149). Then
\[
            0\le D_1(t)\le C t^{-6},\qquad
            D_1\equiv0\quad\Longrightarrow\quad Q\equiv0.         \tag{156}
\]
The upper bound follows from comparison at \(B=C=t\) and \(t^2 Q(t,t,t)\le C\) by (128). The implication needs more.

**Proof.** Assume \(D_1\equiv0\). By (149), (152) and the limit in (155), \(t^2 D_2(t,B)\) is nonincreasing in \(t\) at fixed \(B\). In fact divide the identity for \(Q(t,B,C)\) by \(C^2\) and let \(C\to\infty\). The term \(t^2D_2(B,C)/C^2\) vanishes by the hypothesis, and the order for \(t^2 H(t;B,C)/C^2\) passes to the limit. Thus
\[
        I(t,B)=t^2 B^2 D_2(t,B)
\]
is nonnegative, nonincreasing in each variable and uniformly bounded, since \(I(a,a)\le a^2 Q(a,a,a)\le C\) and we can take \(a=\min(t,B)\). Let \(I_0=\lim_{t,B\downarrow0}I(t,B)\), the supremum of \(I\).

Suppose \(I_0>0\). Take \(0<t\le B\le1\) and use the following estimates, with constants independent of these two variables:
\[
 \begin{split}
   Q(t,B,1)&=D_2(t,B)+O(B^2/t^2),\\
   H(t;B,1)&=\frac{I(t,B)+O(B^4+t^4)}{2 t^2 B^2}.                 \tag{157}
 \end{split}
\]
Indeed (152) gives
\[
  2H(1;t,B)\le 2 t^2 H(t;t,B)\le t^2 Q(t,t,B)\le C B^2/t^2
\]
by (149) and the diagonal bound. The first identity follows. For the second subtract \(t^2D_2(B,1)\le C t^2/B^2\) and divide by 2. In particular as \(B\downarrow0,\ t/B\to0\), \(H(t;B,1)\sim I_0/(2t^2B^2)\), unchanged to leading order when \(t,B\) are replaced by \(ct,B/c\) at any fixed \(c>0\).

We give the momentum argument to rule this out. Keep \(t,B\) fixed initially, let \(A>1\) be a fixed integer, and take \(Y\to\infty\) along \(Y=A t q\) with integers \(q\). The cost of shifting by \(1/q\) is at least the unshifted difference from the shape with time \(At\) and length \(Y/A\), by (59). Consequently
\[
 \liminf_{Y\to\infty}Y^{-2}
       \sum_{k\ne0}(1-\cos(2\pi k/q)) e^{-t\lambda(Y,B,1)}
                \ge H(t;B,1)-A^{-2}H(At;B,1)
                \ge (1-A^{-4})H(t;B,1).
\]
The limit here is along the just specified lengths. Use (153) at the same area and then (152). With a fixed sufficiently small \(\epsilon>0\), the loss factor on \(|k|<\epsilon Y/t\) is bounded by \(2\pi^2 A^2\epsilon^2\). On the rest it is at most 2. By (152) there is an absolute \(\delta>0\) such that
\[
 \liminf_{Y\to\infty} Y^{-2}\sum_{|k|\ge\epsilon Y/t}
                  e^{-t\lambda(Y,B,1)}\ \ge\ \delta H(t;B,1).       \tag{158}
\]
Here one may fix \(A\) once for all.

As in §27.3 each nonzero label's sum is nonincreasing under \(t,B\mapsto ct,B/c\), \(c>1\). On the labels in (158) the new sum is at most \(e^{-c\epsilon/(2C_{\rm m})}\) times the moving sum at \(ct/2,B/c\) by (57). Subtract the new sum from the original one, keeping the loss just on those labels, divide by \(Y^2\), and let \(Y\to\infty\). We obtain
\[
      H(t;B,1)-H(ct;B/c,1)\ \ge\
        \delta H(t;B,1)-e^{-c\epsilon/(2C_{\rm m})}H(ct/2;B/c,1).
\]
Divide by \(I_0/(2t^2B^2)\) and let \(B\downarrow0,\ t/B\to0\). Equation (157) gives \(0\ge\delta-4e^{-c\epsilon/(2C_{\rm m})}\), impossible for sufficiently large fixed \(c\). Thus \(I_0=0\) and \(D_2\equiv0\).

It now follows from (149), (152) that \((tBC)^2 Q(t,B,C)\) is nonincreasing in each variable separately. Its value at \(a,a,a\) is at most \(C a^4\), tending to zero at the origin. This proves \(Q\equiv0\) and completes (156). \(\square\)


## 34. Application to the pressure

**PROVED.** We prove (148). If \(U\) is bounded, use the liminf hypothesis and (45). If \(U\) is unbounded take first crossings again. At every fixed dilation \(a>0\), \(U(a s_n)=U_n+O_a(1)\) by (101), so \(W(a s_n)\to0\) by the product bound. This supplies (114) on compact boxes by (102) and monotonicity. In particular (115)–(116), with the upper constant in (115) from (101), and (128) apply.

For each fixed \(v>0\) and \(L\ge v\),
\[
        \limsup_n\sqrt{U_n}\,p_{3,n}(v,L,L)\le C_v/L^2,           \tag{159}
\]
in units \(s_n\). Indeed, \(p_{j,n}(\mathbf b)=s_n^4 p_j(s_n\mathbf b)\). Apply (1689) twice to the two differences from the one-period pressure, bounding the shorter comparison densities by \(p_{3,n}(v,v,v)\). This gives
\[
  p_{3,n}(v,L,L)
     \le p_{1,n}(v)+2 (v/L)^2 p_{3,n}(v,v,v).
\]
The comparison is CITED from the unrefereed src/build.md lines 26662–26693, for each fixed choice after the physical lengths exceed its cutoff. Now use the two hypotheses of (148) at \(v s_n\).

Fix \(v<y\le z\) and \(L\ge z\). Use the arrays of §29 for the change \(y\to z\) with spectators \(L,L\), deleting a fixed number of last entries in the first \(r_n\) as there. In the comparison with \(A_i\) of (1017) the norm error **divided by \(L^2\)** has limsup at most \(C_{v,y,z}/L^2\). Indeed at \(w=y,z\), the common added correction per entry is
\[
          \beta_n(w,L,L)+k_n(v)-k_n(w)
                     \le (w+v)L^2 p_{3,n}(v,L,L).
\]
Use (159) and \(r_n/U_n\to1\). Thus, taking \(n\to\infty\) and then letting the deleted number tend to infinity, we get
\[
 \frac{\sqrt{Q(y,L,L)}}{L^2}\le
       \frac{z-v}{y-v}\frac{\sqrt{Q(z,L,L)}}{L^2}
                               +C'_{v,y,z}/L^2 .
\]
Now let \(L\to\infty\). By (155), \(\sqrt{D_1(y)}\le[(z-v)/(y-v)]\sqrt{D_1(z)}\). Taking \(z\to\infty\) and using the upper bound in (156) proves \(D_1\equiv0\).

By §33, \(Q\equiv0\). Sections 26–28 give the contradiction at the first crossings. This proves (148). \(\square\)

**PROVED (localization of the conditions).** With bounded \(D\) and \(\liminf W=0\), if \(U\) were unbounded it suffices to have *one subsequence* of first upward half-integer crossings for which, at each fixed \(v>0\), \(\sqrt{U_n}\,W(vs_n)=O_v(1)\) and \(\sqrt{U_n}\,P_1(vs_n)\to0\). Indeed this is all that was used. The second bound can also be tested just at a sequence of fixed positive \(v\)'s tending to zero by monotonicity of \(p_1\).

**ARGUED (limitation).** Even under bounded defect the bound (101) by itself gives neither of the product conditions in (148). This argument rules out variance confined to shapes with extra finite periods. It has not ruled out the term that survives both openings.


## 35. The pressure bound for large defects

**PROVED.** At **every** single side, with \(0<v<1\) and \(vs>Q\),
\[
      \boxed{\qquad
               W(s)\le C_v\log(1+\sqrt{D_v(s)}).
                      \qquad}                                    \tag{160}
\]
In particular, if \(A=\lim_{s\to\infty}s^2 p_1(s)>0\), then
\(\liminf_{s\to\infty}s^{-2}\log(1+D_v(s))>0\). Existence and nonnegativity of \(A\) follow from (1689), CITED in §34. The same lower bound in terms of \(W\) applies regardless of whether this limit is positive.

**Proof.** Use §2 for sufficiently small \(\delta=D_v(s)\). In the rest of the proof work at side 1 in its units, put \(d=\log(1+\sqrt\delta)\), now bounded away from zero, and \(c=W(s)\).

There is an elementary bound
\[
                        c\le C_v\log m_1 .                        \tag{161}
\]
Indeed put \(c_j=p_j(1^j)\) in side units. By reciprocal convexity as in §2,
\[
        c_j\le v p_j(v,1^{j-1})+(1-v)c_{j-1}
             \le v(c+\log m_1/v)+(1-v)c_{j-1}
                       \qquad(j=1,2,3),
\]
using monotonicity and opening from \(p_4(v,1,1,1)\). Rearrange and start with \(c_3=c\) to bound \(c-c_0\).

Use \(a=m_2/m_3\le1+\sqrt\delta\) and take \(r=\#\{x_i>1/(2a)\}\) as in (103). Then
\[
   1\le r,\qquad
   \max_{i\le r}E_i(1^3)\le C_v d,\qquad
   \sum_{i>r}x_i\le4\delta,\qquad m_1\le r+4\delta .
\]
With \(b,\lambda,\gamma\) as in §2, the **unaveraged** tail of \(F_c\) at time 1 anywhere on \([1,b]^3\) is bounded by
\[
          m_1^\gamma(4\delta)^{\lambda^3/v}
                              \le r^\gamma e^{C_v d}.             \tag{162}
\]
This follows from the ordered comparison preceding (4), which used no smallness. If \(r\le e^{K d}\), (161) suffices for any fixed \(K\).

Otherwise use the mean over the first \(r\) weights of \(F_c\) at time 1. Initially it is at least \(e^{-C_v d}\). At a change from 1 to \(z\in[1,b]\) in a spatial side, the old mean raised to the power \(b\) is a lower bound for the old mean at time \(z\), by Jensen and the fact that these weights are at most one. After crossing, the new mean at time 1 is therefore at least this power minus \(r^{\gamma-1}e^{C_v d}\), by (162). Choose \(K\) sufficiently large depending only on \(v\). The mean then stays above \(e^{-C'_v d}\) through three changes. Explicitly, if the current exponent constant is \(C_j\), take \(C_{j+1}=b C_j+(\log 2)/\inf d\) and choose \(K\) with \((1-\gamma)K\ge C_v+\max_{j\le3} C_j\) including the tail constant. At \(b^3\) the greatest weight is \(e^{-b^3(c-p_3(b^3))}\). Thus the drop to that section is \(O_v(d)\), and opening as after (5) proves (160). \(\square\)

**PROVED (a consequence on a tail).** With \(v\) fixed, the following statements are equivalent:
\[
  s^2p_1(s)\to0,\qquad W(s)=o(s^2),\qquad
  \log U(s)=o(s^2),\qquad \log(1+D_v(s))=o(s^2).                 \tag{163}
\]
Indeed the first gives the second by (1689). For each of the three successive drops on opening a period of length \(s\), multiply by \(s^2\), compare to a fixed \(u>Q\) and open the remaining spectators in the upper bound as \(s\to\infty\). This gives upper limit at most \(u^2p_1(u)\), then take \(u\to\infty\). The second implies the third by \(d\log U/d\log s\le4W\), integrating first above a fixed large start. The third gives the fourth since \(D_v\le M_s(v)^2\le F(vs;s^3)^2\le U(vs)^{2/v^3}\) by monotonicity of \(p_4\). Finally use (160) and \(s^4p_1(s)\le W(s)\). The deductions towards the heat count here also occur in the area comparison in the unrefereed src/build.md lines 26826–26838.


## 36. Two symmetric shifted tori measure the effective rank

**PROVED in §§36–37.** Here is a test that does not charge the count at all. Write \(v=1/8,\ x=\log s\) in fixed units, and put
\[
  e(x)=\frac{D(s)}{R_s}
       =1-\frac{F(s/4;s^3)^2}{F(s/8;s^3) F(3s/8;s^3)}
             \in[0,1).
\]
On the same matched inputs including (1667), there is an absolute \(c>0\) such that
\[
             \boxed{\quad\limsup_{s\to\infty}(\log s)e(\log s)<c
                        \quad\Longrightarrow\quad D(s)\to0 .\quad} \tag{164}
\]
The relative error uses exactly the three readings in (2567). For comparison, the log-curvature test (1668) of the unrefereed src/build.md lines 26369–26390 has a restriction on its largest time fraction \(a<q^{-4}\), \(q\ge2\). Here the three fractions range from \(1/8\) to \(3/8\). There is also an integrated test with no pointwise smallness condition, (173) below.

The mechanism is to read the dilation derivative of **two different tori**, each made symmetric in all four axes by a single diagonal period. The bulk and the mean spectral exponent then cancel in a linear combination of the two derivatives.

### 36.1. Exact symmetry

**CITED (unrefereed).** Write \(Z(t;\mathbf b;\mathbf r)\) for the translated sum with the same subtraction as \(F\). I use (1082), src/build.md lines 17755–17773, on the choices in lines 18024–18026. Thus \(Z\) has the ordinary exponents with factors \(e^{2\pi i\mathbf k\cdot\mathbf r}\), real after summation. At integer \(q\ge2\) let \(\mathbf r_q=(1/q,1/q,1/q)\), and put
\[
           Z_q(s)=Z(s/q;s^3;\mathbf r_q),\qquad
           F_q(s)=F(s/q;s^3).
\]

**PROVED.** The following identity uses no continuous rotation of a torus:
\[
       \frac{d}{dx}Z_q(s)
         =\frac4q\,\left.\frac{d}{du}Z(su;s^3;\mathbf r_q)
                                                    \right|_{u=1/q}.
                                                                    \tag{165}
\]
Indeed with sides \(b_0,b_1,b_2,b_3\) consider the quotient given by the four pure periods and the extra period \((b_0,b_1,b_2,b_3)/q\). Its time in the first direction is \(b_0/q\). The other three pure periods and the extra one alone generate it, since the omitted pure period is obtained by multiplication and subtraction. Thus its reading is \(Z(b_0/q;b_1,b_2,b_3;\mathbf r_q)\). It is symmetric in **all** the \(b_j\), by the identical description with another direction for time. This is a change of generators of the kind in src/build.md lines 16791–16800 and 17769–17773, first on divisible grids, then at each fixed limiting shape. The bulk subtraction is unchanged. The needed time partial derivative is continuous, by convergence of the labeled groups on compact sets and domination of the differentiated high tail by an earlier unshifted trace. By symmetry all four partials are continuous. At \(b_j=s\) they are equal. The chain rule gives (165).

### 36.2. Controlling the two tangent readings

**PROVED.** For absolute constants \(C<\infty,\ e_*>0\), whenever \(e(x)\le e_*\) put
\[
       H=4\log Z_4(s)-3\log Z_3(s),\qquad
       L=12(\log Z_3(s)-\log Z_4(s)),\qquad
       \Theta=\frac1v\log\frac{F(2vs;s^3)}{F(vs;s^3)} .
\]
The shifted sums are then \(>F_q(s)/2\), and
\[
 \begin{split}
      |H-\log R_s|+|L-\Theta|&\le C e(x),\\
                  |H'|+|L'-4L|&\le C e(x) .
 \end{split}                                                       \tag{166}
\]
The derivatives are of the indicated formulas at \(x\). In particular even **instantaneous** growth of this estimator of the log rank costs only the relative defect, independently of \(W,\Theta,R_s\).

**Proof.** On the unit section let \(\alpha_i=W(s)-sE_i(s^3)\), \(z_i=v(\alpha_i-\Theta)\), \(R=R_s\), and \(\epsilon=e(x)\). The three readings give the exact identities
\[
    \sum_i e^{z_i}=\sum_i e^{2z_i}=R,\qquad
    \sum_i e^{3z_i}=R/(1-\epsilon),\qquad
    \sum_i e^{z_i}(e^{z_i}-1)^2=R\epsilon/(1-\epsilon).            \tag{167}
\]
All the sums omit absent entries. For \(\rho=1/(qv)\), \(q=3,4\), both strictly between 1 and 3, we have
\[
           \sum_i e^{\rho z_i}=R+O(R\epsilon),\qquad
           \sum_i z_i e^{\rho z_i}=O(R\epsilon).
\]
Indeed subtract \(e^z+(\rho-1)e^z(e^z-1)\) from the first summand and \(e^z(e^z-1)\) from the second. The absolute remainders are bounded by a constant times \(e^z(e^z-1)^2\), by vanishing to second order at zero and the exponential orders at both ends.

**CITED (unrefereed).** Use (1667) at time \(T=2vs\), on the ordered choices in src/build.md lines 26369–26390. Its controlling log difference is at most \(-\log(1-\epsilon)\). In fact the convex function
\[
            g(u)=\log\big(R^{-1}\textstyle\sum_i e^{u z_i}\big)
\]
has \(g(1)=g(2)=0,\ g(3)=-\log(1-\epsilon)\), so \(g(3/2)\ge-g(3)/2\) by slopes. The difference is \(-2g(3/2)\). Consequently for \(c_{i,q}=\cos(2\pi\mathbf k_i\cdot\mathbf r_q)\),
\[
                 \sum_i(1-c_{i,q})e^{2z_i}\le C R\epsilon .
\]
On \(|z_i|\le1\) this bounds the cost of inserting \(c_{i,q}\) in each preceding sum at \(\rho\). For \(|z_i|>1\) apply (167) directly, since \((1+|z|) e^{\rho z}\le C e^z(e^z-1)^2\) there. This proves
\[
     Z_q(s)=e^{\Theta/q}R(1+O(\epsilon)),\qquad
     \frac{d}{dx}\log Z_q(s)=\frac4q(\Theta+O(\epsilon)).          \tag{168}
\]
For the derivative, use (165) and subtract \(\Theta\) times the *actual* shifted sum from the time derivative before estimating. This leaves the weighted \(z_i/v\) sum and avoids a cost proportional to \(|\Theta|\epsilon\). The same value estimate holds unshifted. Taking \(e_*\) sufficiently small gives the claimed positivity and the combinations in (166). \(\square\)


## 37. An integral test that allows exceptional sizes

**PROVED.** Use \(x,e\) of §36. For all sufficiently late \(x_0\) and \(X\ge x_0\), write
\[
   I(X)=\int_{x_0}^X e(x)\,dx,\qquad
   b(X)=|\{x\in[x_0,X]:e(x)> e_*\}|.
\]
Both use ordinary length in the log coordinate. There are absolute constants \(K,C<\infty\) such that at \(x_0\le x\le X\) with \(e(x)\le e_*\),
\[
             \log R_{e^x}\le [C_0+C I(X)] e^{K b(X)} .             \tag{169}
\]
Here \(C_0\) can depend on the representative and starting interval. In particular, on a tail with \(e\le e_*\) one can omit the exponential.

**Proof.** To continue through exceptional sizes, set
\[
  H_0(x)=4\log F_4(s)-3\log F_3(s),\qquad
  H_c(x)=4\log\max\{ Z_4(s),F_4(s)/2\}
           -3\log\max\{ Z_3(s),F_3(s)/2\}.
\]
These are locally absolutely continuous and \(|H_c-H_0|\le C\). The bulk cancels in \(H_0\), so
\[
        H_0(x)\ge\log M_s(1/4),\qquad
        0\le\log U(s)\le C H_0(x),                               \tag{170}
\]
by monotonicity of the count and (161) at \(1/4\).

At almost every \(x\) there is the crude bound
\[
                   |H_c'(x)|\le C H_0(x-\ell),
                          \qquad \ell=\log 8.                    \tag{171}
\]
For unshifted readings, bound each partial derivative of the log sum by convexity between half and twice the period in question, using nonnegativity. The logs on those shapes are bounded by \(C\log U(s/8)\) by monotonicity of the density, since all lengths are at least \(s/8\). Multiplying each partial by its period gives the required bound. Where the shifted argument of a maximum is used, (165) gives the log derivative bound by a constant times
\[
            W(s)+
             \frac{\sum_i X_i e^{-X_i/q}}{M_s(1/q)},
                          \qquad X_i=sE_i(s^3).
\]
Indeed the denominator of that derivative is at least \(F_q(s)/2\). The mean is bounded by \(\log M_s(v)/(1/q-v)\) by convexity of \(\log M_s\), and \(W(s)\le\log U(s)\). Both costs are again at most \(C\log U(s/8)\). Now apply (170). At good sizes \(H_c=H\) on a neighborhood by the strict inequality in §36, so the much better \(|H_c'|\le C e(x)\) is available there.

Integrate these two derivative bounds, use \(|H_c-H_0|\le C\), and take the running supremum \(N(y)\) of \(H_0\) over \([x_0-\ell,y]\). For \(x_0\le y\le X\),
\[
     N(y)\le C_0+C I(X)+K\int_{x_0}^y
                              \mathbf1_{\{e(x)>e_*\}}N(x)\,dx .
\]
The right side has derivative at most itself times \(K\mathbf1_{\{e>e_*\}}\). Integration and (166) give (169), increasing \(C_0\) for the bounded errors. \(\square\)

**PROVED (consequences).** There exist absolute \(c_1,c_2>0\) such that either condition suffices for \(D(s)\to0\):
\[
 \begin{split}
 & e(x)\le e_*\ \text{eventually},\qquad
        \liminf_{X\to\infty}\frac{I(X)}{\log X}<c_1;               \tag{172}\\
 & \liminf_{X\to\infty}\frac{I(X)}{\log\log X}<c_2 .                \tag{173}
 \end{split}
\]
In particular (172) proves (164). In (173) there is **no** upper restriction on individual readings other than \(0\le e<1\).

For (172) increase \(x_0\) to omit all exceptions. Choose any fixed \(\gamma>5\) in §10, and take \(C c_1<1/(1+\gamma)\). Along the selected \(X\) there is an \(x\in[X/2,X]\) with \(e(x)\le 2 I(X)/X\). At that size
\[
          R_s^\gamma D(s)=R_s^{1+\gamma}e(x)\longrightarrow0
\]
by (169). Apply the one-cube conclusion of §10. Even §9 alone works by taking \(\gamma=6\). In (173) use \(b(X)\le I(X)/e_*\) and take \(K c_2/e_*<1\). Along the selected sequence the right side of (169) is \(o(\log X)\), so the same choice works, being a good size eventually. This proves both tests. Another consequence, obtained directly from (169), is that
\[
       (1+I(X)) e^{K b(X)}=o(\log X)
\]
along any unbounded sequence suffices. In these conditions the variable \(X\) is already the logarithm of an upper size.

**PROVED (a second use of the cancellation).** If \(e\le e_*\) on a tail, then
\[
           |\Theta(e^x)|\le C e(x)+C\int_x^\infty
                                         e^{-4(y-x)}e(y)\,dy .    \tag{174}
\]
Indeed the upper bound (169) without exceptions gives \(\log R_s=O(1+x)\). Since \(\log M_s(v)\le\log R_s\), (161) and the definition of \(\Theta\) give \(|\Theta|=O(1+x)\). Use (166) to integrate the equation for \(e^{-4x}L\) to infinity. This bounds \(L\) by the integral in (174) with a constant, then apply (166) once more. The estimate concerns the **raw**, bulk-subtracted slope and does not by itself bound the leading slope \(W\) by the right side.


## 38. The log curvature detects the upper range of possible growth rates

**PROVED.** At the other extreme from §36 use
\[
     C(s)=-\log(1-e(\log s)),\qquad A(u)=u^2p_1(u),\qquad
     A_\infty=\lim_{u\to\infty}A(u).
\]
Here \(C(s)\) is a log curvature, and \(A(u)\) denotes the inverse-square coefficient only in this section. We have
\[
       \liminf_{s\to\infty}\frac{C(s)}{s^2}\ge c A_\infty
                 \qquad\text{for some absolute }c>0.              \tag{175}
\]
Thus in the positive-coefficient case \(D(s)/R_s\) tends to one exponentially in \(s^2\). Even without that case there is the following comparison.

For any fixed \(H>1\) there is \(\eta_0(H)>0\) such that for \(0<\eta\le\eta_0(H)\) and **any** increasing sequence tending to infinity with \(s_{n+1}/s_n\le H\) eventually, all five bounds are equivalent:
\[
\begin{array}{ll}
     C(s_n)=O(s_n^{2-\eta}), & p_1(s)=O(s^{-2-\eta}),\\
     W(s)=O(s^{2-\eta}),     & \log U(s)=O(s^{2-\eta}),\\
     \log(1+D(s))=O(s^{2-\eta}).
\end{array}                                                       \tag{176}
\]
Only the first is restricted to the selected readings. In particular even keeping the relative defect bounded away from **one** along such a sequence would give a power improvement over the area bound for log counts. This assertion alone would not give (2567).

### 38.1. Upper bounds with the leading constant retained

**PROVED.** Put \(P(u)=u^4p_1(u),\ B(u)=u^4p_2(u,u),\ G(u)=\log U(u)\), and denote derivatives in \(\log u\) by dots. By (1689) and the time reading,
\[
                 \dot B\le4P,\quad
                 \dot W\le-2W+6B,\quad
                 \dot G\le4W .                                    \tag{177}
\]
Indeed for \(p_j\) one coordinate increased from \(u\) to \(u e^h\) costs a change at most \(-(1-e^{-2h})(p_j-p_{j-1})\), with the first density taken before the change and the second omitting that coordinate. Change all coordinates in turn, divide by \(h>0\) and take right upper limits. The densities are locally Lipschitz on compact positive ranges in use by separate reciprocal convexity and the bounds on slightly larger boxes. This justifies integration. The third inequality is (8) divided by \(U\).

Fix \(u_0>Q\) in the comparison range. If \(S\ge u_0,\ 0\le\eta\le1\) and \(A(u)\le a(S/u)^\eta\) on \([u_0,S]\), write \(N(u)=a S^\eta u^{2-\eta}\). For \(u\) in this interval, (177) gives
\[
\begin{split}
 P(u)&\le N(u),\\
 B(u)&\le B(u_0)+c_B N(u),                      &c_B&=4/(2-\eta),\\
 W(u)&\le W(u_0)+3B(u_0)+c_W N(u),              &c_W&=6c_B/(4-\eta),\\
 G(u)&\le C_0(1+\log(S/u_0))+c_G N(u),          &c_G&=4c_W/(2-\eta).
\end{split}                                                       \tag{178}
\]
For the middle estimate multiply the second inequality of (177) by \(u^2\) before integrating. Here \(C_0\) depends just on the starting data.

Take \(r\ge1\). For \(z\in[1,r]\) the two changes from \(u\) to \(zu\) by (1689) give
\[
 u^4p_3(u,zu,zu)\le
    P(u)+2z^{-2}[B(u)-P(u)]+z^{-4}[W(u)-2B(u)+P(u)] .
\]
In fact one change replaces a density by at most \(z^{-2}\) times its old value plus \(1-z^{-2}\) times its value with this period opened. Apply twice. The log sum at time \(u\) increases with the three spatial sides from \(u\) to \(ru\) by at most the integral of this upper bound times \(3z^2 dz\), since each partial derivative is at most the corresponding ground exponent. Hence
\[
 \begin{split}
 \log F(u;(ru)^3)\le
  G(u) &+(r^3-6r+8-3/r)P(u)\\
       &+6(r-2+1/r)B(u)+3(1-1/r)W(u).                             \tag{179}
 \end{split}
\]
The three coefficients are nonnegative, the first being \((r-1)^3(r+3)/r\). Let \(K_\eta(r)\) be the combination on the right with \(G,P,B,W\) replaced by \(c_G,1,c_B,c_W\), respectively. Then (178) bounds (179) by
\[
               K_\eta(r) N(u)+C_r(1+\log(S/u_0)),
                   \qquad K_0(r)=r^3+6r-1.                      \tag{180}
\]
Here \(C_r\) can depend also on the starting data. The continuity in \(\eta\) at zero is important.

### 38.2. The interior secant

**PROVED.** Let \(n=8,\ l=s/n,\ h=3l\le S\) and \(D_j^*=\log F(jl;(nl)^3)\). Since \(A\) is nonincreasing,
\[
           D_j^*\ge n^3 l^2 A(S)/j\qquad (j=1,3)
\]
by opening all spatial periods. Convexity at \(2\) between \(3/2\) and \(3\) gives
\[
      C(s)=D_1^*+D_3^*-2D_2^*
                       \ge D_1^*+\tfrac13 D_3^*-\tfrac43 D_{3/2}^* .
                                                                    \tag{181}
\]
The gain over bounding \(D_2^*\) directly is that (179) has a smaller error at this intermediate point. With \(r=2n/3,\ u=h/2\ge u_0\), (180) now yields
\[
  C(s)\ge l^2\left\{\tfrac{10}{9}n^3 A(S)
                       -3 K_\eta(r)\,a(2S/h)^\eta\right\}
                                -C'(1+\log(S/u_0)).                \tag{182}
\]
For \(A_\infty>0\), take \(S=h,\ \eta=0\), and \(a\) arbitrarily close to \(A_\infty\) from above by fixing \(u_0\) sufficiently late. The coefficient in the braces at \(a=A(S),\eta=0\) divided by \(A(S)>0\) is
\[
          \tfrac{10}{9}n^3-3K_0(2n/3)
                      =\tfrac29 n^3-12n+3>0 .
\]
This proves (175) on dividing by \(s^2\), taking lower limits and letting \(a\downarrow A_\infty\). For \(A_\infty=0\) just use log convexity.

**CHECKED by the Lean 4.36.0 kernel.** For the exact finite sign check just used, the stronger strict inequality after dropping the final \(+3\) and clearing the denominator is in `_out/scratch/CubeChord.lean`. The session's writable paths do not include the assigned Lean directory. I used that directory as the working directory and fed the saved file through `/dev/stdin` with `~/.elan/bin/lean -j1 -M 4000 /dev/stdin` after the free-memory and load checks. The source is
```lean
#eval Lean.versionString
theorem cubeChord : 9 * (12 * (8 : Nat)) < 2 * 8 ^ 3 := by decide
#print axioms cubeChord
```
The complete output in `_out/scratch/CubeChord.log` was
```text
"4.36.0"
'cubeChord' does not depend on any axioms
```
This checks only the indicated integer comparison.

**PROVED (finishing (176)).** Fix \(H\). Choose \(\eta_0\le1\) sufficiently small that
\[
         \tfrac{10}{9} n^3-3K_\eta(2n/3)(2H)^\eta\ge d_H>0
                           \qquad(0\le\eta\le\eta_0)
\]
by the preceding strict sign and continuity. Suppose the first bound of (176) holds but \(S^\eta A(S)\) is unbounded. Take \(S\to\infty\) at running maxima from \(u_0\) with \(S^\eta A(S)\to\infty\). Thus (178) holds with \(a=A(S)\). Choose the last tested side \(s_j\) with \(h=3s_j/n\le S\), so \(S/H\le h\le S\) eventually. Equation (182) implies
\[
        C(s_j)\ge d_H (s_j/n)^2 A(S)-C'(1+\log(S/u_0)).
\]
After dividing by \(s_j^{2-\eta}\) the right side tends to infinity, a contradiction. This gives the stated bound for \(p_1\). Now (178) with \(a=O(S^{-\eta})\) gives the bounds for \(W,G\). The latter implies that for \(\log(1+D)\) by the proof of (163). Conversely \(W\) is bounded by \(G\) and controls \(P\) from above. Finally \(C=-\log(1-D/R_s)\) satisfies \(e^{C}=m_1m_3/m_2^2\le m_1\) since \(m_3\le m_2,\ m_2\ge1\). Thus \(C\le\log M_s(v)\le v^{-3}\log U(vs)\), and (160) bounds \(W\) in terms of \(\log(1+D)\) up to absolute factors and an additive constant. These implications prove the equivalence. \(\square\)


## 39. Lifting an energy cutoff in the presence of many nearly coincident levels

**PROVED in §§39–42.** There is an absolute \(\epsilon_0>0\) such that on the matched inputs
\[
 \boxed{\quad
 \liminf_{X\to\infty}\frac{1}{X}
       \int_{x_0}^X \log(1+\sqrt{D(e^x)})\,dx<\epsilon_0
       \quad\Longrightarrow\quad D(s)\longrightarrow0 .
       \quad}                                                     \tag{183}
\]
Here \(x_0\) is any sufficiently late start. One can use just one suitably chosen sample in each fixed-width log interval, with the width and tolerance related as below. Another consequence is
\[
            \limsup D<\infty,\quad \liminf D=0
                        \quad\Longrightarrow\quad D\to0.         \tag{184}
\]
In fact we will get a finite sufficient condition. The mean in (183) need only be small along a subsequence of endpoints. The defect itself is allowed to be very large at some sides. These statements concern absolute defects. Section 37 used relative defects, with a different required rate.

The mechanism is propagation of a **count** and zero momentum below a growing dimensionless energy cutoff. In the intermediate steps an arbitrary number of levels in a narrow range is allowed. The key modification of §10 is to approximate their contribution with errors vanishing to second order at the center, including in the polynomial that counts through an integer threshold.

### 39.1. One step

**PROVED in §§39.1–39.3.** Use the shape constants of §9.1. They can be chosen with \(K\) any sufficiently large fixed power of two, \(k_*=2K,\ A=k_*^3\). Enlarge a single upper endpoint from \(B'=R n\) to \(A B'\) with spectators in their current ranges, as in §9.2, at time \(\tau=k_*^j n/Q_0,\ j=0,1,2\). Write
\[
        x=K\tau,\qquad q=\lceil n/x\rceil,\qquad
        \mu=d/\tau,\qquad \mu'=d/x .
\]
Here \(d\) is a large positive parameter, unrelated to the value of the defect. Fix a positive integer \(r\). Suppose on every **old** section
\[
 \#\{i:E_i\le\mu\}\le r,\qquad
        E_i\le\mu\ \Longrightarrow\ \mathbf k_i=0 .                \tag{185}
\]
Use the following additional bounds on all sections in the enlarged box including the old box. For a positive integer \(r_*\) put \(\theta\) equal to the mean energy of the first \(r_*\) positions on the section. Assume
\[
 \begin{split}
  |r_*-r|,\quad \max_{i\le r_*}\tau E_i,\quad
  \sum_{i\le r_*}\tau^2(E_i-\theta)^2,\quad
  \sum_{i>r_*} e^{-\tau E_i/2}
         &\le d^{1/4},\\
              \tau k(\tau)&\le d^{1/4}.                          \tag{186}
 \end{split}
\]
The last bound is for every spectator pair needed with this axis. In the first line the integer can even depend on the section. In particular \(r_*\le r\) on old sections. Then throughout the enlarged box (185) holds with \(\mu'\) instead. The lower bound on \(d\) depends only on the fixed shape constants. In the new parameters \(\tau'=2x,\ d'=2d\) we have \(d'/\tau'=\mu'\).

**Proof, the shifted and extrapolated comparisons.** On old sections the tail above \(\mu\), in excitation units at time \(t\ge\tau/2\), costs at most
\[
                     d^{1/4}\exp[-(t/\tau-1/2)d].                \tag{187}
\]
This includes every nonstationary position by (185). In particular (39) holds with \(d\) replacing \(D\). The shifted times exceed \(2x\) and removing the excitation normalization costs at most \(\exp(Cd^{1/4})\) by (186) and the decrease of \(k\). Constants here may depend on the fixed shapes.

Similarly (37) holds with \(d\) replacing \(D\). For detail, on \(B'/2\le y\le B'\), compare the two shifted readings of §9.2 and retain the factor \(e^{-y k(\tau)}\). The first reading on the old section \(y\) is at \(h\in[x,8x]\), the second on the old section \(qh\) at \(y/q\ge x\). Replacing shifts by zero and dropping positions above \(\mu\) from the latter reading costs at most \(\exp(-3Kd/4)\) by (187) for \(K,d\) sufficiently large. In \(y\) both normalized series have nonpositive rates, by crossing on the first. In the second list at \(qh\), retain separately all the positions below or at cutoff after \(r_*\). There are at most \(d^{1/4}\). Compress the first \(r_*\) to \(l=\lfloor\nu d\rfloor\) or fewer nodes on their original energies by the positive elimination in §10.1, matching through degree \(l-1\), for fixed small \(\nu>0\). For large \(d\) this matches their centered second moment. At every \(B'/2\le z\le AB'\) the absolute Taylor remainder in the normalized second series, for both lists together, is at most
\[
   \frac{2(C_{\rm sh})^l}{l!}\,
                     (d^{1/4})^{l-2}d^{1/4}\ \le\ e^{-2Kd}.       \tag{188}
\]
Indeed in energy units \(\tau E\) the exponential has derivatives of order \(l\) bounded by \((z/(q\tau))^l\le C_{\rm sh}^l\) between the nodes and their original mean. Use the width bound to power \(l-2\), the square sum on each list for the last two factors, and \(l!\ge(l/\exp(1))^l\). The common prefactor has modulus at most one.

There are at most \(2l\) nodes. Use the first comparison of §8.3 after putting the weight at \(B'/2\) into the coefficients and taking \(4l\) equal steps to \(B'\). The extrapolated order for \(B'\le z\le AB'\) is between \(4l\) and \(4l(2A-1)\). The cost \(\exp(C_A\,2l)\) is at most \(\exp(Kd/16)\) on choosing \(\nu\) small enough. Undo the compression and truncation there by (188), (187) and finally remove the common factor at cost \(\exp(Cd^{1/4})\). We obtain
\[
              |Z(h;z)-Z(qh;z/q)|\le e^{-Kd/2}.                  \tag{189}
\]


### 39.2. A polynomial with second-order contact

**PROVED (the count).** At a new \(z\) write \(v'=z/q,\ b_0=\max(k(z),qk(v')),\ M=\lceil Kd\rceil\), and use
\[
 b_i=e^{-x(E_i(z)-k(z)+b_0)/M},\qquad
 c_i=e^{-x(q E_i(v')-q k(v')+b_0)/M}.
\]
Both lists are in \([0,1]\), and \(x b_0\le C d^{1/4}\). Keep just the old list \(c_i\) with \(E_i(v')\le\mu\). At every integer order from \(M\) to \(2M\) the power sums differ by at most \(e^{-Kd/3}\), by (189) at \(h\) equal to \(x\) times the order divided by \(M\), multiplication by \(e^{-h b_0}\), and (187). On the new section, all positions up to cutoff \(\mu'\) have \(b_i\ge e^{-2/K}\), and this includes the first \(r_*\) there for \(d\) sufficiently large.

Take \(J=\lceil M/\sqrt K\rceil\) and
\[
 a_j=\binom{M+j-1}{j},\qquad
 T(w)=\sum_{j>J}a_j(1-w)^j\qquad(0<w\le1).
\]
For \(e^{-2/K}\le w\le1\),
\[
                   |T|+|T'|+|T''|\le e^{-c_K M}                  \tag{190}
\]
with \(c_K>0\). Indeed \(1-w\le2/K\). For each of the first two derivatives and order zero, double \(1-w\) to pull out \(2^{-J+2}\) in the tail. The corresponding full series at the doubled argument is bounded by \(C(M+1)^2(1-4/K)^{-M-2}\). This proves (190) for sufficiently large fixed \(K\), then large \(d\).

Let \(b\) be the mean of the new \(b_i\) over the first \(r_*\). Modify the truncated negative-binomial test to
\[
  P_b(w)=w^M\left[\sum_{j=0}^J a_j(1-w)^j+T(b)+(w-b)T'(b)\right].
                                                                    \tag{191}
\]
It is nonnegative on \([0,1]\) because the affine correction has modulus \(<1\) and the sum in brackets before correction is at least 1. It is at most 1 since \(T\) is convex on \(0<w\le1\) and the full series sums to \(w^{-M}\). At zero use continuity. Its powers lie between \(M\) and \(2M\), and its absolute coefficient sum is at most \(e^{M/16}\) by the factorial bound in §10.1 with \(\xi=1/K\) and (190), increasing \(K\) if necessary. Moreover,
\[
  0\le1-P_b(w)\le e^{-c_K M}(w-b)^2
                            \qquad(e^{-2/K}\le w\le1).           \tag{192}
\]
This is Taylor's theorem on that interval. By (186) and the Lipschitz bound \(K/M\) for the node as a function of \(\tau E\),
\[
               \sum_{i\le r_*}(b_i-b)^2\le (K/M)^2 d^{1/4}.
\]
If there are at least \(r+1\) new positions up to cutoff, sum (192) over the first \(r+1\). Use that square sum on the overlap with the first \(r_*\), and the trivial square bound 1 on at most \(1+d^{1/4}\) remaining positions. The resulting sum of the polynomial over all positions is at least \(r+1-o(1)\) as \(d\to\infty\), uniformly in \(r\). The old sum is at most \(r\) by (185), and the difference costs at most \(e^{M/16-Kd/3}=o(1)\). This contradiction proves the count. On unchanged sections the count can only decrease.

### 39.3. Zero labels

**PROVED.** Use the doubling intervals, \(y_0\), \(s\), and \(\lambda\) of §9.3. In the net construction use \(m=\lceil d\rceil\) instead of \(r\), and write \(J_1\) for the numerical fineness constant. Equations (39) with \(d\) and (189) give (40) with \(d\) on the \(1/(J_1m)\)-net, since at most \(e^{C J_1m}\) steps are needed and \(K\) can be chosen large after \(J_1\).

Use the nodes \(b_i(s),c_i\) of §9.3 for this \(m\), retaining on \(y_0\) exactly the energies up to \(\mu\). Truncation costs at most \(e^{-Kd}\) by (187), (186) at times at least \(4qx\). All old \(c_i\) are at most 2 by (186). Form a polynomial \(P(w)\) with a double root at each old \(c_i\) after \(r_*\) in this retained list, and a root of multiplicity \(2l\) at the node \(c_\theta\) for the old primary mean energy \(\theta\). Use leading coefficient 1. The degree is at most \(2(l+d^{1/4})\le m\) for \(\nu\) small. Its coefficient norm is at most \(3^m\). On the first \(r_*\) positions of the old section
\[
 \begin{split}
   \sum_{i\le r_*} c_i^m P(c_i)
    &\le e^{C d^{1/4}} 2^{2d^{1/4}}
          (C d^{1/4}/m)^{2l-2}\,(C/m)^2 d^{1/4}\\
    &\le e^{-Kd}.
 \end{split}
\]
Indeed the map from \(\tau E\) to the node has Lipschitz constant at most \(8qK/m\). Use its maximum deviation from \(c_\theta\) for all but two factors of the repeated root, then its square sum by (186). Every other retained contribution vanishes. Test (40) at \(\lambda=1+j/m,\ 0\le j\le\deg P\). The result is (41) with \(d\), since \(K\) is large.

The proof of (42) now gives radius \(c/m\) and lower bound \(e^{-Cm}\), with numerical constants because there are at most \(m\) roots. The cost of even one position in this interval exceeds \(e^{-Kd/4}\) for large \(K\). Between nodes \(4xk(\tau)/m=o(1)\), so the argument after (42) gives the same numerical choice of \(J_1\), independent of \(K\). The separated group above this barrier has constant labels. Its energy cutoff (43) starts below \(\mu\) on the first interval by (186) and \(K\) large, is everywhere above \(\mu'\), and the cutoffs overlap between successive intervals as in §9.3. This proves stationarity, hence (185) at \(\mu'\). In these choices \(K\) is first taken sufficiently large for the numerical bounds, then the fixed shapes are chosen, then \(\nu\), then a lower bound on \(d\). No bound on \(r\) is used. \(\square\)


## 40. Getting the extra estimates from finitely many sampled cubes

**PROVED.** Set
\[
   L(S)=\log(1+\sqrt{D(S)}),\qquad
   r_S=\#\{x_i>1/(2a)\}
\]
with the latter taken at \(S\) as in §19. Fix \(H>1,\ H'\ge4\). Suppose \(1/H'\le S'/S\le1/4\), at sufficiently large sides. Put \(B=1+L(S)+L(S')\). In units of \(S\), on \([1,H]^3\) we have
\[
 \max_{i\le r_S} E_i\le C B,\qquad
 \sum_{i\le r_S}(E_i-\bar E)^2+\sum_{i>r_S}e^{-E_i}
                      \le \exp(C B).                             \tag{193}
\]
The energy mean is on the first \(r_S\) at the specified section. The \(k\) corrections are at most \(C B\) for each pair of spectators in the box and argument at least \(1/4\). The constants may depend on \(H,H'\).

**Proof.** By (160) at \(S'\) and monotonicity, \(p_3\) in the present units is at most \(C B\) for lengths at least \(1/4\). For \(k\) use its decrease from \(1/4\). At \(1^3\) apply the square identity in §2. Here \(a\le e^{L(S)}\), \(x_i\ge1/(2a)\) for the first \(r_S\), and \(|\log(a x_i)|\le 2|a x_i-1|\) there. Hence the maximum energy is \(O(B)\), the centered square sum is at most \(C aD(S)\), and the tail at \(1/8\) is at most \(4D(S)\).

We detail the uniformity in the extension of (104). Use the same \(c_S=W(S)-\bar E(1^3)\), of modulus \(O(B)\), and the corresponding \(\alpha_i\) in that proof. On the slightly extended box \([3/4,H]^3\), comparison from reference \(1/4\) in (1017), changing one side at a time, gives
\[
      c_H E_i(1^3)-CB\le E_i(\mathbf b)
                         \le C_HE_i(1^3)+CB.                     \tag{194}
\]
Each additive cost is bounded by using \(k(1/4)\), and each length ratio in the comparison and its reciprocal are bounded. In particular the first \(r_S\) exponents have modulus \(O(B)\), and at most \(e^{CB}\) positions after them have exponent \(\ge-1\) by the initial tail and (194).

As in (104), start a change with the first square sum of exponents and the exponential tail at a fixed time \(a_0<1\) both bounded by \(e^{CB}\). Initially \(a_0=1/8\). Near the changed side 1, take a fixed \(a_1\in(a_0,1)\) and a sufficiently small fixed interval around 1. On it the coefficient of the old energy in the lower comparison is at least \(a_0/a_1\), so the tail at \(a_1\) costs at most \(e^{C'B}\). Leave a fixed time margin to the interval, so the first two time derivatives of the tail also cost at most \(e^{C'B}\) there. Here and in this proof each new \(C'\) can increase by fixed amounts and factors. For example the positive exponents are \(O(B)\) from above, and polynomial factors on the negative half-line are absorbed using the time margin.

Now in (13) the normalized second divided difference on the first \(r_S\) positions lies between \(e^{-C'B} z^2\) and \(e^{C'B}z^2\) for exponent \(z\), by the ordinary second derivative formula. The error in the old expansion through its linear term and its first derivative are at most \(e^{C'B}\) by the old square sum and tail. The same opposite-side cancellation proves a square sum at most \(e^{C'B}\) in the interval. Use the positive second difference in the proof of (14) with fixed small \(\sigma\) and \(t_0=1-\sigma\), the three crossed sections inside that interval. Its second derivative up to \(H\) is at most \(e^{C'B}\) by the just obtained bounds and the time margin. Its values at 1 and a second fixed nearby point obey that bound too. Interpolation gives it throughout \([1,H]\). Each first-group summand dominates \(e^{-C'B}z^2\) by \(|z|\le CB\), and each summand on \(z<-1\) controls \(e^{t_0z}\) up to a fixed factor. On the remaining positions after \(r_S\) use the count after (194). This extends the square sum and the tail at \(t_0<1\), with cost \(e^{C'B}\). After three changes center the energies by their own mean to decrease the square sum and return to excitation units for the tail. This proves (193).

**PROVED (rank changes).** At two such samples \(S_1,S_2\) with \(1\le S_2/S_1\le H\) and earlier references \(S'_1,S'_2\), write \(B_i=1+L(S_i)+L(S'_i)\). Then
\[
                         |r_{S_1}-r_{S_2}|
                                     \le e^{C(B_1+B_2)}.          \tag{195}
\]
Indeed compare on the common physical section \(S_2^3\). The positions counted only by the larger integer contribute to the tail of the smaller one, each at least \(e^{-C(B_1+B_2)}\) in its units by the maximum energy bound and the bounded change of units. Apply (193). \(\square\)


## 41. A finite window with a growing error allowance

**PROVED.** For any sufficiently large \(K\) as in §39, fix \(A=k_*^3\). There are \(\eta>0,\ C_*>0,\ r_{\min}\ge1\) depending only on the fixed choices, and for each \(B_0\ge1\) a \(\delta_0>0\), with the following property. Let \(T\) be sufficiently large and take samples
\[
  S_i\in[A^iT,A^{i+1}T]\quad(-2\le i\le h),\qquad
  D(S_0)\le\delta_0,\qquad
  L(S_i)\le B_0+\eta\max(i,0).                                    \tag{196}
\]
Here \(S_0\) denotes the initial tested sample, with \(T\) its block's lower endpoint. Write \(r=r_{S_0}\). If \(h\) is a nonnegative integer with
\[
                         8^h\ge C_*(r+r_{\min}),                 \tag{197}
\]
then \(D(s)\to0\).

**Proof.** Use \(\tau_i=2A^{i+1}T,\ n_i=Q_0\tau_i\) for \(0\le i\le h\). At each cycle keep \(r\) fixed and put \(d_i=8^i d_0\). Apply (193) with \(S=S_i,\ S'=S_{i-2}\). The ratio \(S'/S\) lies in \([A^{-3},A^{-1}]\). The largest box \([n_i,AR n_i]^3\) fits in \([S_i,H S_i]^3\) with a fixed \(H\), and the three times in §39 are bounded multiples of \(S_i\) with half-time at least \(S_i\). For all these sections and times the quantities in (186), with \(r_*=r_{S_i}\), are bounded by
\[
                    C(1+i)\exp(C(1+B_0+\eta i)).                 \tag{198}
\]
For the difference of integers sum (195) over the intervening samples with \(H\) also covering \(A^2\). The other bounds follow directly, using (193) also at argument \(\tau/S_i\) for the pressure correction. All constants in (198) are independent of the length of the window, \(r,B_0,\eta\). Take \(\eta>0\) so small that \(C\eta<(\log 8)/4\), then \(d_0\ge1\) so large depending on \(B_0\) that (198) is at most \(d_i^{1/4}\) for every \(i\), and §39 applies.

For initialization, \([n_0,R n_0]^3\) is within a fixed enlargement of the sample \(S_0\). Take \(\delta_0\) sufficiently small after \(d_0\) is fixed. At \(S_0\) the two rank conventions in (3) and (193) agree, by the separation in (3) and \(a\le1+\sqrt{D(S_0)}\). Equations (15)–(16) and §6 give, throughout the initial box, zero labels for the first \(r\) and
\[
                S_0 E_{r+1}\ \ge\ \log(1/D(S_0))-C .
\]
For the latter use the tail at a time below 1 and the bounded common shift in the centered exponents there. Thus (185) holds at \(\mu=d_0/\tau_0\). Zero defect itself is already covered by §3 and the one-side criterion (10).

Now apply §39 on the three axes at each cycle before \(h\). The new \(d\) doubles at each such step, so (198) suffices even after an enlargement. At the third step restrict to \([A n_i,R A n_i]^3\), exactly the next box. This proves (185) at \(h\). On that box every position after \(r\) lies above \(d_h/\tau_h\). By (187) the tail at \(\tau_h\) is at most
\[
                    d_h^{1/4}e^{-d_h/2}\le e^{-d_h/4}.
\]
With capacity \(r+r_{\min}\), (36) thus holds with its parameter \(D=d_h/4\). Choose \(r_{\min}\) large enough for §9 and the constant in (197) large enough for its required lower bound on \(D/(r+r_{\min})\), using \(d_0\ge1\). No initialization argument from §9.1 is needed at this point. Iterate §§9.2–9.4 on all remaining sizes and use §3. This proves the finite test. \(\square\)

**PROVED (184).** Use a fixed \(B_0\) bounding \(L\) eventually. Choose \(S_0=T\) with small enough defect, and take all other samples at the left endpoints, including the two earlier ones. The integer \(r\) is finite, so a finite \(h\) as required exists. Apply the test. \(\square\)


## 42. Low mean cost on an unbounded sequence of windows

**PROVED.** Fix the choices of §41. For \(T_0\) sufficiently large put
\[
     l_i=\min_{A^iT_0\le S\le A^{i+1}T_0} L(S)\qquad (i\ge0).
\]
There is \(\epsilon_A>0\) such that
\[
   \liminf_{N\to\infty} \frac1N \sum_{i=0}^{N-1} l_i<\epsilon_A
                   \quad\Longrightarrow\quad D(s)\to0.           \tag{199}
\]
In particular this proves (183), and for any prescribed upper bound on consecutive side ratios it suffices to have sufficiently small lower mean of the block costs computed with only the sampled sides, choosing \(A\) at least that upper bound.

**Proof.** Take attaining \(S_i\), which exist by continuity. Equally one can use any fixed choices whose costs satisfy the hypothesis. Write \(G(S)=\log U(S)\) as in §38. On \([S_i,S_{i+1}]\), monotonicity of \(p_3\), the ratio bound \(A^2\), and (160) give \(W(s)\le C_A l_i\). Since \(dG/d\log s\le4W\), for \(i<N\) we have
\[
             \log(2r_{S_i})\le C_{T_0}+C_A\sum_{j<N} l_j .       \tag{200}
\]
In detail, \(r_{S_i}\le 2a M_{S_i}(v),\ \log a\le l_i,\ v=1/8\), and \(\log M_{S_i}(v)\le v^{-3}G(v S_i)\). Bound \(G\) up to \(S_0\) on a fixed compact interval and integrate the upper derivative thereafter. The constant at the start can depend on the matched data.

Take arbitrarily large \(N\) with \(\sum_{j<N}l_j\le\epsilon_A N\). Let \(m\) be a maximum point among integer \(0\le j\le N\) of
\[
                            \sum_{i<j}(l_i-2\epsilon_A).
\]
Since the maximum is nonnegative, \(m\le N/2\). Moreover for every \(0\le j<N-m\),
\[
                      l_{m+j}\le2\epsilon_A(j+1)
\]
by nonnegativity and comparison with the partial sum through \(m+j\). Start §41 at the block \(m+2\), using the preceding two samples, and take \(h=N-m-3\). Choose \(\epsilon_A\) small enough that (196) holds with \(B_0=1\), including the small defect at \(m+2\) since \(L\le6\epsilon_A\) there. By (200), \(\log(C_*(r+r_{\min}))\le C'_{T_0}+C_A\epsilon_A N\), with constants independent of \(N\). Decrease \(\epsilon_A\) in advance so that \(C_A\epsilon_A<(\log8)/2\). For large \(N\), (197) holds. This proves (199).

For (183) each block minimum is bounded by the average on its log interval of width \(\log A\). At endpoints \(X\) realizing a small lower mean, take the complete blocks and discard a final incomplete one, using nonnegativity. Their total length divided by \(X\) tends to 1. Thus (183) holds with \(\epsilon_0=\epsilon_A\) for a fixed choice of \(A\). Conversely \(D\to0\) gives mean tending to zero and the same for the sampled block means. \(\square\)


## 43. A signed integral at just one longer time

**PROVED.** Fix any \(T>1\). With \(s=e^x\) and \(A_T,B_T\) from (122), each of
\[
 \begin{split}
   &\liminf_{X\to\infty}\frac1X\int_{x_0}^X A_T(x)\,dx<c_T,\\
   &\liminf_{X\to\infty}\frac1X\int_{x_0}^X
                                    \log(1+B_T(x))\,dx<c_T
 \end{split}                                                       \tag{201}
\]
for sufficiently small fixed \(c_T>0\) implies \(D(s)\to0\). In the first line the observable is just the signed difference of two ordinary sums divided by \(T-1\). Under \(D\to0\) both means tend to zero. There is also a version at any single time \(t_*>v=1/8\) with \(\log(1+J_s(t_*))\) in place of the second integrand and the constant depending on \(t_*\).

**Proof.** Put \(j(x)=\log(1+J_{e^x}(v))\), \(b(x)=\log(1+J_{e^x}(t_*))\). All these functions are locally bounded on the range used. Keeping the top term gives \(J_s(t_*)\ge W^2 e^{t_*W}\), hence
\[
                        W\le C_{t_*}(\sqrt b+b).
\]
For \(\sigma=v/2\) use (110) as in (113), then log convexity with \(t_*\) as the right endpoint. With \(0<\theta=(v-\sigma)/(t_*-\sigma)<1\) and a constant \(C\) we obtain
\[
 J_s(v)\le J_{\sigma s}(v)^{1-\theta}
                   [C e^{C W(a_0\sigma s)} J_s(t_*)]^\theta .
\]
Use Hölder on two terms, the other term being 1, to get
\[
 j(x)\le(1-\theta)j(x+\log\sigma)
             +C\theta[W(a_0\sigma s)+ b(x)].                    \tag{202}
\]
Specifically \(1+C e^{C W}J\le e^{C W}(1+J)^{\max(1,C)}\) for \(W,J\ge0\). Thus there is no additive constant per step. For a nonnegative function shifted a fixed distance to the past, its integral on \([x_0,X]\) is at most its unshifted integral plus a fixed initial cost. Integrating (202) and absorbing \(1-\theta\) shows, with brackets denoting the means using \(1/X\),
\[
     \langle j\rangle_X+\langle W\rangle_X
        \le C(\sqrt{\langle b\rangle_X}+\langle b\rangle_X)+O(1/X).
                                                                    \tag{203}
\]

Here is a bound to return to the absolute defect, with the small end retained. For \(\alpha_i=W-X_i\ge-1\) we have \(x_i\ge e^{-v(1+W)}\), whereas for \(\alpha_i<-1\) the sum of \(x_i\) is at most \(J_s(v)\). Thus \(m_1/m_2\le e^{v(1+W)}+J_s(v)\). In the minimizing square of §2 use \(e^{v W}\) in place of \(a\), with
\[
 |1-e^{v\alpha_i}|\le v e^{vW}|\alpha_i|.
\]
This gives
\[
             D(s)\le C e^{C W}(1+J_s(v)) J_s(v),\qquad
             L(s)\le C[W+j(x)+\sqrt{j(x)}].                      \tag{204}
\]
For the last inequality use \(\sqrt{e^j-1}\le e^{j/2}\sqrt j\). By Cauchy–Schwarz, (203) and (183), a sufficiently small lower mean of \(b\) suffices.

Choose \(t_*=(1+T)/2\). Integrate \(J_s\) over a short interval symmetric about \(t_*\) strictly inside \((1,T)\) in (122). Convexity gives \(J_s(t_*)\le C_T B_T\). So the second line of (201) suffices by \(\log(1+C_T y)\le\max(1,C_T)\log(1+y)\). For the first line integrate \(B_T=A_T-u'/4\) and use \(u(X)\ge1\), hence \(\int B_T\le\int A_T+O(1)\). For necessity use the convergence of the ordinary sums to a fixed rank from §20 and the same boundary identity. This proves (201). \(\square\)


## 44. Comparing just two unshifted sums of equal four-volume

**PROVED in §§44–46.** Fix \(0<a\le v=1/8\), put \(h=\frac14\log(1/a)\) and
\[
              c=\frac{1-a}{4},\qquad m=h-c>0 .
\]
Use \(x=\log s,\ u(x)=U(s),\ g(x)=\log u(x)\), and define
\[
 \begin{split}
  T_a(x)&=F(as;s^3),\qquad u(x-h)=F(a^{1/4}s;(a^{1/4}s)^3),\\
  e_a(x)&=\log T_a(x)-g(x-h),\qquad
  A(x)=\int_{x_0}^x [e_a(y)]_+\,dy .
 \end{split}                                                       \tag{205}
\]
The two readings in \(e_a\) have identical volume. A sufficient condition, with the matching converse, is
\[
 \boxed{\qquad \int_{x_0}^{\infty} e^{-A(x)/m}\,dx=\infty
                       \quad\Longleftrightarrow\quad D(s)\to0 .
                        \qquad}                                   \tag{206}
\]
In particular it suffices that \(A(X)-m\log X\) be bounded above along an unbounded sequence. Even \(A(X)\le m(\log X+\log\log X)+O(1)\) on a tail suffices.

For \(a=1/16\), let \(T^\star_a(x)\) be the corresponding sum with closing displacement \((s/2,s/4,s/8)\). The criterion applies also with \(-\log(T^\star_a/T_a)\) as the nonnegative integrand defining \(A\). A second sufficient condition is
\[
       \liminf_{X\to\infty}\frac1X
                \int_{x_0}^X (T_a-T^\star_a)\,dx <\epsilon_*       \tag{207}
\]
for a fixed \(\epsilon_*>0\). No bound on a second translation, a label, or a multiplicity is required. The two criteria use different normalizations. In (207) one may also use \([T_a(x)-u(x-h)]_+\), for any \(0<a<v\) with a tolerance depending on \(a\).

The mechanism for (206) uses the thermal entropy on the diagonal. An exact differential identity splits the equal-volume difference into the derivative of a nonnegative average of that entropy and a cost of curvature. The entropy itself can replace its average with an integrated error controlled by the same cost. This is where the coefficient \(m\), including the term \(-c\), enters.

### 44.1. A one-sided differential identity

**PROVED.** Write \(f_x(t)=\log F(st;s^3)\). By symmetry \(f'_x(1)=g'(x)/4\) where the prime on \(f_x\) acts on \(t\). The quantity
\[
   S(x)=g(x)-g'(x)/4
       =\log M_s(1)+
             \frac{\sum_i X_i e^{-X_i}}{M_s(1)}\ge0
\]
is the ordinary entropy of the normalized heat weights. Define
\[
 \begin{split}
    P(x)&=\int_0^h g(x-t)\,dt-c g(x)
                =\int_0^h K(t) S(x-t)\,dt,\qquad
                        K(t)=1-e^{-4(h-t)},\\
    H(x)&=f_x(a)-g(x)+c g'(x)\ge0 .
 \end{split}                                                       \tag{208}
\]
The representation of \(P\) follows by integrating
\(g(x-t)-e^{-4t}g(x)=4\int_0^t e^{-4(t-b)}S(x-b)\,db\).
The sign of \(H\) is the supporting line inequality for \(f_x\) at 1. The mass of \(K\) is \(m\). We have
\[
                      P'(x)+H(x)=e_a(x).                        \tag{209}
\]
In particular \(0\le P(x)\le P(x_0)+A(x)\) and
\[
      \int_{x_0}^X H\le P(x_0)+A(X),\qquad
      \int_{x_0}^X |P'|\le P(x_0)+2A(X).                          \tag{210}
\]
Use \((P')_+\le(e_a)_+\) for the last inequality. For the cube test itself, the function \(f_x\) on \([a,1]\) is between its tangent at 1 and that tangent plus \(H\), by convexity. Therefore
\[
            \log R_s\le S(x)+2H(x),\qquad
            0\le D(s)/R_s\le 2H(x).                              \tag{211}
\]
Indeed \(2f_x(v)-f_x(2v)\) gives the log rank, and \(f_x(v)+f_x(3v)-2f_x(2v)\) bounds \(1-\exp(2f_x(2v)-f_x(v)-f_x(3v))\) from above.

### 44.2. Recovering the entropy from its average

**PROVED.** With a constant allowed to depend on data on a fixed starting interval,
\[
           \int_{x_0}^X |S(x)-P(x)/m|\,dx
                              \le C_0+C_h A(X).                   \tag{212}
\]
To see this, denote past convolution over \([0,h]\) by a star, and put
\[
             b=K/m,\qquad p=-K'/K(0).
\]
These are probability densities. Since \(p\) is bounded below by a positive constant, choose \(0<\delta<1\) with \(p\ge\delta b\). Differentiating the convolution in (208) by the kernel and endpoints gives
\[
              S-p*S=P'/K(0),\qquad b*S=P/m.
\]
With \(V=S-P/m\), this gives exactly
\[
 V=(p-\delta b)*V+P'/K(0)
       +\frac{p*P-P+\delta(P-b*P)}{m}.                            \tag{213}
\]
On \([x_0,X]\) the first term has absolute integral at most \((1-\delta)\int_{x_0}^X |V|\) plus a fixed starting cost. Each probability average of \(P\) differs from \(P\) in this norm by at most \(h\int_{x_0-h}^X |P'|\), by integrating the derivative over the shifts. Absorb the first term and use (210). This proves (212) without differentiating the entropy.


## 45. Proof of the sufficient direction and the translation tests

**PROVED (divergent integral).** Write \(w(x)=e^{-A(x)/m}\). It is positive and nonincreasing. Equations (210), (212) give
\[
                  \int_{x_0}^{\infty} w(|V|+H)\,dx<\infty .       \tag{214}
\]
Indeed integrate by parts in the cumulative bounds \(C_0+C_h A\), using the nonnegative measure \(-dw\), or bound the resulting integral by a fixed initial constant plus \(C_h\int w\,dA\le C_h m\). Also (209) gives
\[
        \big(w e^{P/m}\big)'\le -w e^{P/m}H/m,\qquad
                  \int_{x_0}^{\infty}w e^{P/m}H\,dx<\infty .      \tag{215}
\]
By (211),
\[
 L(s)=\log(1+\sqrt{D(s)})
         \le |V|/2+H+\log(1+\sqrt{2 e^{P/m}H}).
\]
Use (214), (215) and Cauchy–Schwarz to obtain
\[
       \int_{x_0}^X w(x)L(e^x)\,dx
                    \le C+C\left(\int_{x_0}^X w(x)\,dx\right)^{1/2}.
\]
When \(\int w=\infty\), the unweighted lower mean in (183) must therefore be zero. Indeed a positive lower mean would give \(\int_{x_0}^X L(e^x)\,dx\ge c'(X-x_0)-C'\) for all \(X\). Integrating by parts against the nonincreasing \(w\) would give the same weighted lower bound \(c'\int w-C'\), impossible. This proves sufficiency in (206). For the stated subsequence consequence, on \([X/2,X]\) one has \(w(x)\ge c'/X\) for the indicated \(X\). Select disjoint such intervals. The other consequence uses divergence of the integral of \(1/(X\log X)\).

**CITED (unrefereed).** For \(a=1/16\), the Wilson inequality used in §17, src/build.md lines 7261–7298 and 18039–18049, gives \(0\le T^\star_a(x)\le u(x-h)\) and \(T^\star_a\le T_a\). Thus the relative shift cost dominates \([e_a]_+\), including the convention of infinite cost at a zero. This proves the sufficient part of the assertion about that shift in (206).

**PROVED (absolute loss).** For any \(0<a<v\), let \(B(x)=[T_a(x)-u(x-h)]_+\). It bounds \([e_a(x)]_+\) since both unshifted sums are at least one. By (208) we also have
\[
           C_h g(x)\le P(x)\le P(x_0)+\int_{x_0}^x B(y)\,dy       \tag{216}
\]
for some \(C_h>0\). For the missing lower bound on \(P\), reciprocal convexity as in §2 gives
\[
     p_4(s^4)\le [1-(1-e^{-t})^4]p_4((s e^{-t})^4)
                      \qquad(0<t\le h).
\]
In this formula the powers in the arguments denote equal periods. Indeed use that shorter diagonal density as the reference, open each of the four longer lengths successively, and bound the growth factor of the difference from the reference by \(1/(1-e^{-t})\) per step. The fully opened density is zero. Hence
\(g(x-t)-e^{-4t}g(x)\ge e^{-4t}[(1-(1-e^{-t})^4)^{-1}-1]g(x)\).
The integral of this positive coefficient gives \(C_h\).

Now use the same identity with the **sum**,
\[
 \begin{split}
  P_u(x)&=\int_0^h u(x-t)\,dt-c u(x),\\
  P_u'(x)+H_u(x)&=T_a(x)-u(x-h),\\
  H_u(x)&=T_a(x)-u(x)+c u'(x)=\int_a^1(t-a) J_s(t)\,dt\ge0 .
 \end{split}                                                       \tag{217}
\]
The sign of \(P_u\) is not given by (208). Suppose \(\int_{x_0}^X B\le\epsilon X\) for arbitrarily large \(X\). By (216), \(g(X)\le C'_0+\epsilon X/C_h\). For sufficiently small fixed \(\epsilon>0\), every such large \(X\) has \(Y\in[X/2,X]\) with \(P_u(Y)\ge0\). Otherwise \(e^{-4x}u(x)\) throughout that interval would strictly exceed its past average with probability density \(e^{-4t}/c\) on \([0,h]\). It could not attain a new minimum relative to \([X/2-h,X/2]\). Since \(u\ge1\), this would imply \(u(X)\ge e^{2X}\), a contradiction.

Integrate (217) to \(Y\). Then \(\int_{x_0}^Y H_u\le P_u(x_0)+\epsilon X\). The interval \((a,1)\) contains \(v\) in its interior. By convexity of \(J_s\), integrating on a small symmetric neighborhood gives \(J_s(v)\le C_a H_u\). As \(W^2\le J_s(v)\), (204) implies that the mean of \(L\) to \(Y\) is at most \(C'_a(\epsilon+\sqrt\epsilon)+o(1)\). Taking \(\epsilon\) sufficiently small proves (183)'s hypothesis. At \(a=1/16\) use \(B\le T_a-T_a^\star\) for (207). \(\square\)


## 46. What vanishing defect would force on the matched tori

**PROVED.** In the reverse direction of (206) a stronger conclusion is available. If \(D(s)\to0\), there exist a finite integer \(p\ge1\), \(b>0\) and \(s_1\) such that on every cube \(s\ge s_1\)
\[
 \boxed{\quad
   E_{p+1}(s^3)\ge b,\qquad
   s E_p(s^3)+W(s)\le C e^{-b s},\qquad
   \mathbf k_i(s^3)=0\ \ (1\le i\le p).
        \quad}                                                    \tag{218}
\]
The constant \(b\) may decrease in the proof. The result allows a cluster of \(p\) positions. In particular for each fixed \(t>0\)
\[
              |F(ts;s^3)-p|+D_t(s)\le C_t e^{-b_t s}             \tag{219}
\]
for some \(b_t>0\). On any fixed compact range of positive ratios for all four lengths the sum, with **any** time closing translation in the three spatial periods, is \(p+O(e^{-b' s})\) as well. This proves necessity in (206), including the shift version with \(x_0\) chosen sufficiently late. In fact the costs defining \(A\) are integrable on a tail.

The mechanism producing a **physical** lower bound is to propagate the gap above the persistent group with only a summable fractional loss at each doubling. Qualitative separation of the group is used first. A heat estimate at a shrinking fraction of the current scale recovers almost the entire exponent on moving to a longer section.

### 46.1. Initial qualitative information

**PROVED.** By (3) the number \(p\) of weights \(x_i>1/2\) is locally constant on a tail and hence constant. On any fixed compact positive spatial shape set, uniformly as \(n\to\infty\) with physical lengths \(n\mathbf b\), we have
\[
       n E_p\to0,\qquad n E_{p+1}\to\infty,\qquad
                     \mathbf k_i=0\quad(i\le p).                  \tag{220}
\]
Indeed take the smallest needed side as the initial physical cube and apply (15)–(16) and §6 on a fixed enlargement. Equivalently for an exactly zero defect the initial heat list is finite with \(p\) positions all at energy zero. Comparison in both directions in (1017) preserves the missing positions at finite shapes. The smallness proof on any fixed box can use an arbitrarily small positive upper bound for the defect, including in §6's label argument. Also \(\log U\) is bounded on a tail by (2)–(3), and rescaled \(p_3\) and thus the \(k\)'s in side units are bounded on compact positive shape sets by monotonicity.

For all sufficiently large \(n\), in the unscaled units, suppose that on some sections with lengths in \([n,16n]\) one has \(E_{p+1}\ge\mu>0\). Set \(d=n\mu\) and suppose \(1\ll d\le n\) in fixed units. On each of these sections, uniformly at \(t\ge n/2\),
\[
         \sum_{i>p} e^{-t E_i}
                           \le \exp(-t\mu+C d^{3/4}).             \tag{221}
\]
Take \(t_0=n d^{-1/4}\le n/2\) for \(d\) sufficiently large. It tends to infinity with \(n\), since \(d\le n\). By monotonicity of \(p_4\), \(\log M(t_0;\mathbf L)\le (16 n/t_0)^3\log U(t_0)\le C d^{3/4}\). Apply the gap on \(t-t_0\), noting \(t_0\mu=d^{3/4}\). The constants here may depend on this representative and \(p\).

### 46.2. Nearly lossless propagation

**PROVED.** Start with a box of side ranges \([n,8n]\) or \([n,16n]\). Enlarge an axis still at upper endpoint \(8n\) to \(16n\). Assume \(E_{p+1}\ge\mu\) on the old box with \(d=n\mu\) in the range just used. Fix the spectators. For \(h\in[n,2n]\), \(8n\le z\le16n\) we have
\[
               |Z(h;z)-Z(2h;z/2)|
                              \le \exp(-n\mu+C d^{3/4}).          \tag{222}
\]
Indeed for \(4n\le y\le8n\) compare the half shifts at times \(h\) on \(y\) and \(y/2\) on \(2h\). Both sections are old and the first \(p\) have zero labels. By (221), removing the shifts and truncating the second \(y\)-series to \(p\) costs at most the displayed error, with a possible change of \(C\). The pressure factors are bounded by (220)'s compact bounds. Normalize by \(e^{-y k(n/2)}\) to get nonpositive rates after crossing the first reading. Use the first moment comparison of §8.3 on \(2p\) equal steps from \(4n\) to \(8n\), with weights at \(4n\) absorbed, to extrapolate to \(z\). The cost is a fixed constant depending only on \(p\). Restore the second tail at \(z/2\) by (221), then the bounded common factor. This proves (222).

As \(z/2\) itself is an old length, truncate the second sum of (222) read at time \(2h\) on \(z/2\) to the first \(p\), again by (221). Use
\[
        b_i=\exp\big(n[k(z)-E_i(z)]/(2p)\big),\qquad
        c_i=\exp\big(2n[k(z/2)-E_i(z/2)]/(2p)\big),\quad i\le p
            \ \text{for the second list only}.
\]
At \(h=n(1+j/(2p))\), \(0\le j\le2p\), we are comparing powers of orders \(2p+j\). The polynomial \(\prod_{i\le p}(w-c_i)^2\) has bounded coefficient norm by the compact bounds. Its value at \(b_{p+1}\) is bounded below by a positive constant whenever this position is present. In fact \(b_{p+1}\to0\) uniformly on the new sections by the qualitative (220), while \(c_i\ge1-o(1)\) by \(k\ge0\). Multiply the compared powers by the polynomial coefficients and sum. The truncated second contribution is zero and all first-list polynomial contributions are nonnegative. Keeping \(b_{p+1}^{2p}\) times this lower bound and using \(k(z)\ge0\) yields
\[
             E_{p+1}(z)\ \ge\ \mu-C d^{3/4}/n .                  \tag{223}
\]
The inequality holds also if the position is missing, and on unchanged sections.

Take \(n=n_0\) sufficiently large and an initial \(\mu_0\le1\) so that on \([n_0,8n_0]^3\) the gap is at least \(\mu_0\) and \(n_0\mu_0\) is as large as needed, possible by (220). Apply (223) successively on the three axes, and restrict to \([2n,16n]^3\). With \(n_j=2^j n_0\) we can use
\[
       \mu_{j+1}=\mu_j\big[1-3C(n_j\mu_j)^{-1/4}\big].
\]
Indeed the cost of a later axis change is no larger than with the initial \(d\) of that cycle. All uses stay in range and \(\mu_j\ge\mu_0/2\) by induction: the sum of the proposed relative losses with \(\mu_0/2\) in place of \(\mu_j\) is \(<1/2\) for \(n_0\mu_0\) sufficiently large. Thus \(E_{p+1}\) is bounded below in physical units on the covering boxes. For any compact positive shape range, (1) transfers the bound from an appropriate smaller diagonal through three enlargements with fixed positive multiplicative lower factors and \(O(1/n)\) additive costs by compactness. The heat tail after \(p\) is consequently exponentially small on every compact range of positive shapes and times by the bound at half time.


### 46.3. The first \(p\) positions

**PROVED.** In units of \(n\) let \(\alpha_i(y)=\beta(y)-E_i(y)\) on the two-axis sections with fixed spectators, using the full subtraction of (2554). For \(y\) and the spectators in any compact positive range, half-shift crossing, stationarity and the preceding heat tail give
\[
     \sum_{i\le p} e^{j\alpha_i(2y)}
          =\sum_{i\le p} e^{2j\alpha_i(y)}+O(e^{-c' n})
                                  \qquad (j=1,\ldots,p).           \tag{224}
\]
All bases for these powers are in a fixed compact positive interval. The monic polynomials with these respective \(p\) roots have coefficients differing by \(O(e^{-c'n})\). For example, taking the logarithmic derivative of \(\prod_i(1-b_i z)\) as a formal series expresses the coefficient of degree \(l\) recursively in terms of earlier coefficients and the first \(l\) power sums. At any root of one polynomial the other has value \(O(e^{-c'n})\), so some root of the other is within \(O(e^{-c'n/p})\). Applying this both ways matches the respective **extrema** with this accuracy. There is no need to infer multiplicities from close supports.

After taking logs this gives
\[
   \beta(2y)=2\beta(y)+O(e^{-c''n}),\qquad
   E_p(2y)=2E_p(y)+O(e^{-c''n})
\]
in these units. The second formula uses the smallest bases and subtracts the first formula. Thus the rescaled \(p_3\) changes by an exponentially small amount on doubling one length. Double three times, then open as after (5) to get \(W(n)=O(e^{-c''n})\). For \(Y(n)=n E_p(n^3)\) in physical units the same doublings give \(Y(2n)=16Y(n)+O(e^{-c''n})\). Solve for \(Y(n)\) in terms of \(Y(2n)\) and repeat forwards. Since \(Y\) is bounded, the resulting geometric sum gives \(Y(n)=O(e^{-c''n})\). These arguments work with the starting shape in any fixed compact positive range, using (220) at its doubles. This proves (218). On each translated torus the first \(p\) positions have no phase, and the rest have exponentially small absolute heat sum. This proves the assertion about translated sums and (219) by substitution. Each cost in (205) is now absolutely integrable at infinity, and the shifted sum is eventually bounded below by \(p/2\). The stated converses follow. \(\square\)


## 47. An integral threshold on the pressure without a pointwise rate

**PROVED.** In the logarithmic coordinate put
\[
 W(x)=e^{4x}p_3((e^x)^3),\quad
 k_1(x)=\frac{\sum_i X_i e^{-X_i}}{M_s(1)},\quad
 Z(x)=\int_{x_0}^x W(y)\,dy,\quad B(x)=\int_{x_0}^x k_1(y)\,dy .
\]
In §§47–48 the argument of \(W\) is \(x=\log s\), and \(k_1\) denotes an average energy in side units. The two integrals are nondecreasing. We have
\[
    \boxed{\qquad
          \int_{x_0}^{\infty} e^{-4 Z(x)}\,dx=\infty
                         \quad\Longleftrightarrow\quad D(s)\to0 .
       \qquad}                                                    \tag{225}
\]
Compared with §§16–17, there is no required pointwise bound even on exceptional sets, and the coefficient here is less favorable on a regular tail. For instance it suffices to have \(Z(X)\le (\log X)/4+C\) at arbitrarily large \(X\). We will prove the stronger estimate
\[
     \int_{x_0}^\infty e^{-4Z(x)} L(e^x)^2\,dx <\infty             \tag{226}
\]
with **no** premise on \(Z\). The mechanism is to charge the growth of the heat count to the mean energy on neighboring scales. The estimate is always on the same representative.

### 47.1. A local pressure bound

**PROVED.** We have \(g'=4(W-k_1)\) by (8). There is a fixed \(b>0\) such that on \(W(y-b)\le1\), for sufficiently late \(y\),
\[
                       W(y)\le C\int_{y-1}^{y+2} k_1(u)\,du.       \tag{227}
\]
Take \(b=1+\log 2\). For \(z\in[y-1,y]\), increase all three lengths at side \(e^z\) by the factor \(\exp(1)\). The argument of (86) with reference \(1/2\) gives
\[
                  a X_i(z+1)\ge X_i(z)-C
\]
for some fixed \(a>1\). Indeed the opening correction \(k(1/2)\) in side \(e^z\) units with these spectators is bounded by a fixed constant since \(e^{y-b}\le e^z/2\), by the premise and monotonicity. Each length comparison costs a fixed ratio and a bounded additive error. With \(J(r)=(1+r)e^{-r}\) as in (87),
\[
 \begin{split}
   M_{e^{z+1}}(1)\exp(-(a-1)k_1(z+1))
      &\le \sum_i J(aX_i(z+1))\\
      &\le M_{e^z}(1)[1+C' k_1(z)] .
 \end{split}
\]
The first inequality is Jensen with the time-1 heat probabilities at \(z+1\), dropping the linear part in \(J\). For the second integrate \(-J'(r)=re^{-r}\) backwards by at most \(C\) as in (87). Taking logs bounds the increase of \(\log M_s(1)\) by \(C''(k_1(z)+k_1(z+1))\).

On the other hand this increase is exactly
\[
         W(z)-W(z+1)+4\int_z^{z+1} (W-k_1)(u)\,du
               \ \ge\ W(z)-e^{-4}W(z+1)-4\int_z^{z+1} k_1 .
\]
In the integral of \(W\) use monotonicity of the density from \(z+1\) backwards. By the opening argument of §2 with three periods and factor \(\exp(1)\),
\(W(z)-e^{-4}W(z+1)\ge (1-e^{-1})^3 W(z)\).
Also \(W(z)\ge e^{-4}W(y)\) in the chosen range. Integrate in \(z\) to obtain (227). \(\square\)

### 47.2. The weighted square bound

**PROVED.** Put \(v=1/8,\ y=x+\log v,\ w(x)=e^{-4Z(x)}\). Write \(u(x)=U(e^x)\) as before. We have exactly
\[
                 w(y) u(y)=u(x_0)e^{-4B(y)} .                    \tag{228}
\]
When \(W(y-b)>1\), just use \(L(e^x)\le C(1+g(y))\le C_0+C Z(y)\), by (163)'s estimate on \(D\) and (228). Then the contribution to (226) on this set away from a fixed initial interval is finite, by
\[
         w(x)L(e^x)^2\le C' e^{-2Z(y-b)} W(y-b)
\]
and integration. This step allows arbitrarily high exceptional values.

Otherwise \(W(y)\) is bounded. Write \(m_j=M_{e^x}(jv)\). By (93) and increase of the three spatial lengths from \(e^y\) to \(e^x\),
\[
 \begin{split}
   \log m_1&\le g(y)+C W(y),\\
   d_0:=\log m_1-\log M_{e^x}(1)
      &\le C W(y)+4\int_y^x k_1 .
 \end{split}
\]
Here \(W(x)\le v^{-4}W(y)\). We have \(D/R_s\le\log(m_1 m_3/m_2^2)\le d_0\), and \(R_s\le m_1 e^{d_0}\). If the right side bounding \(d_0\) is small, \(L(e^x)^2\le D\le C u(y) d_0\). In all cases \(L(e^x)^2\le C(1+g(y))^2\le C' u(y)\) here. Thus by (227) for some fixed \(c_0>2+|\log v|\),
\[
       L(e^x)^2\le C u(y)
               \min\{1,B(y+c_0)-B(y-1)\}.                        \tag{229}
\]
Use (228), \(w(x)\le w(y)\), and monotonicity of \(B\). The weighted right side is at most a fixed multiple of
\[
                        e^{-4 B(y-1)}-e^{-4 B(y+c_0)} .
\]
Indeed \(1-e^{-4t}\ge c'\min(1,t)\) for \(t\ge0\). This difference has finite integral on a tail since both terms are fixed translates of one bounded nonincreasing function. This proves (226).

If \(\int w=\infty\), Cauchy–Schwarz and the integration by parts argument of §45 give (183). Conversely (218) makes \(Z\) bounded. This proves (225). \(\square\)


## 48. The improved coefficient with only a small fixed ceiling

**PROVED.** There exist absolute \(\epsilon>0\) and \(\theta<4/3\) such that on any tail with \(W(x)\le\epsilon\)
\[
    \int_{x_0}^{\infty} e^{-\theta Z(x)} L(e^x)^2\,dx<\infty,\qquad
    \int_{x_0}^{\infty} e^{-\theta Z(x)}\,dx=\infty
                         \quad\Longrightarrow\quad D(s)\to0.       \tag{230}
\]
In particular \(Z(X)\le \theta^{-1}\log X+O(1)\) along any unbounded sequence of endpoints suffices under this fixed ceiling.

**Proof.** We detail the uniformity needed in §§16–17. First we claim
\[
                u(x)\le C_0 e^{\theta_0 Z(x)}
                                      \quad\text{for some }\theta_0<4/3.
                                                                    \tag{231}
\]
If \(u\) is bounded this is immediate. Otherwise start the integrated estimates there at a single fixed record \(b\), sufficiently late for all shorter-length uses of the ceiling, and end at any later record \(c\). For clarity a record here is relative to the running maximum from a fixed earlier start. Take
\[
       R=\epsilon^{-\gamma},\qquad \eta=\epsilon^\gamma,
             \qquad 0<\gamma<1/7
\]
in (86), with **constant** averaging range and \(P=2+6\eta\). That estimate now has error at most \(C R^{5/2}\eta^{-3}\epsilon=O(\epsilon^\gamma)\), from the bound on the pressure at the reference side. Thus (87)–(88) and their stationary versions hold on this whole interval with \(e_b=O(\epsilon^\gamma)\). In (90) choose \(d>0\) independent of all sufficiently small \(\epsilon\), since the \(k\) term of (24) in cube units is \(O(\epsilon)\).

At the terminal boundary the arguments before (91) use only
\[
 \begin{split}
     u(c-l)&\ge u(c)e^{-4\epsilon l},\\
     \int_{c-l}^c A(y)\,dy&\le\epsilon l\,u(c)
                       \qquad(0\le l\le P^{-1}\log R).
 \end{split}
\]
They follow from \(g'\le4W\), (85) and the record property. Hence the coefficient loss at \(u(c)\) in (91) is \(O(\epsilon)\) by the bounded first two moments of the averaging measure. All terms at \(b\) can be absorbed into a fixed constant. Writing \(A_1\) for the moving first moment as there and \(D_b,L_b\) as in (91), we obtain
\[
 (L_b-O(\epsilon))u(c)
      \le C_b+D_b\int_b^c uW-D_b\int_b^c A_1,\qquad
 D_b\to1,\quad L_b\to3/4\quad(\epsilon\downarrow0).
\]
For (94)–(95) keep the fixed \(a\) of §17. At the terminal boundary \(u(c-l)\ge(1-O_a(\epsilon))u(c)\) for each needed bounded \(l\). In (93) the exponentials have a linear upper bound in \(W\) with coefficient depending only on \(a\). Thus (94)–(95) give
\[
 \begin{split}
    (d_0-O_a(\epsilon))u(c)&\le C_b'+3\int_b^c I_a,\\
    \int_b^c I_a&\le C_L\int_b^c A_1+
       C_a' e^{-a L/2}\int_b^c uW+C_b''+O_a(\epsilon)u(c) .
 \end{split}
\]
In the second inequality the translated difference of \(u\) integrates to a fixed initial term minus a nonnegative final term. The translated \(uW\) contributes at most the full integral plus a fixed starting term. This verifies the estimates also for arbitrarily long intervals.

As in §17 choose \(L\) first to make the limiting coefficient ratio strictly below \(4/3\), then choose \(\epsilon\) sufficiently small. We obtain \(u(c)\le C+\theta_0\int_b^c uW\) at all records for some \(\theta_0<4/3\). At nonrecords use a time attaining the preceding maximum or increase \(C\) for the initial range. Integrating this scalar inequality gives (231).

Finally \(4 B(y)=4 Z(y)+g(x_0)-g(y)\) by (228), so \(B(y)\le Z(y)+C\). Take \(\theta_0<\theta<4/3\) and use (229) on the entire sufficiently late tail. For \(\delta=\theta-\theta_0>0\) we get
\[
   e^{-\theta Z(x)} L(e^x)^2
    \le C e^{-\delta B(y)}
                \min\{1,B(y+c_0)-B(y-1)\}.
\]
The same difference of translates argument as in §47 proves integrability. The conclusion follows as there. \(\square\)


## 49. One momentum residue on cubes, with no count in the test

**PROVED in §§49–50.** Fix any prime \(p\), any nonzero residue \(b\bmod p\), and any \(H_0>1\). Write \(W(s)=s^4 p_3(s^3)\) again in physical lengths. At side \(S\) put
\[
            m_b(S)=\inf\{E_i(S^3):k_{i1}\equiv b\bmod p\},
                   \qquad\inf\varnothing=+\infty.
\]
There exist \(0<\delta<1,\ C_*<\infty\), depending only on the fixed choices, such that it suffices that on an unbounded sequence \(S_j\) of increasing sides with successive ratios at most \(H_0\), eventually
\[
       \boxed{\qquad S_j m_b(S_j)> C_*[1+W(\delta S_j)] .
                      \qquad}                                    \tag{232}
\]
In particular if \(W\) is bounded, just one fixed, sufficiently high **dimensionless** lower bound on the energy in the odd first-momentum sector suffices. There is no assumption about the zero-momentum list. Conversely \(D\to0\) implies (232) by (218). For a pressure-free sufficient condition one can use any known upper envelope for \(W\) in (232). For instance (160) allows \(C_*'[1+L(\delta S_j)]\) on the right. The cutoff in (232) is part of the claim. A fixed positive bound on \(S_j m_b(S_j)\) with no size specified would not give this proof.

The mechanism uses three successive period changes and the loss at just the selected residues. Suppression of these losses is compared to a **previous curvature**, which occurs on the positive side of the telescoping equation (217). In particular a large population of essentially stationary states need not be estimated separately.

**CITED (unrefereed).** Use the power-of-the-phase inequality in src/build.md lines 17968–17994, (1097). For any finite-energy occurrence of momentum \(\mathbf k\) there is one at momentum \(l\mathbf k\) with energy at most \(l^2\) times that energy for any positive integer \(l\). Only the cubic case is needed, and for \(p=2\) the phase power step is unnecessary. Also use the permutation of directions of the Wilson cubes, which preserves the heat lists with labels permuted by the same symmetry, by the mesh symmetry and the translation representation of §6.

**PROVED (three shape changes).** Write \(a=p^{-4}<v=1/8,\ h=\log p\), and use \(x=\log s,\ u,g,T_a,P_u,H_u\) from §§44–45. Consider the four shapes in units of \(s\):
\[
  t_j=p^j a,\qquad
  \mathbf b_j=(\underbrace{1/p,\ldots,1/p}_{j},
                     \underbrace{1,\ldots,1}_{3-j}),\quad 0\le j\le3 .
\]
Their four-volumes are equal. Write \(\alpha_i^j=s^4 V(\mathbf b_j)p_3(s\mathbf b_j)-s E_i(s\mathbf b_j)\). A time shift by \(1/p\) of spatial period \(j+1\) at shape \(j\) reads by exchange as a shifted sum with time \(1/p\) and the exchanged spatial length \(pt_j\). That shifted sum is at most its unshifted sum, by the character representation, and the latter is exactly the sum at shape \(j+1\) by ordinary crossing. Thus
\[
   T_a(x)-u(x-h)\le 2\sum_{j=0}^2
             \sum_{i:\,p\nmid k_{i,j+1}(\mathbf b_j)} e^{t_j\alpha_i^j}.
                                                                    \tag{233}
\]
There is no crossing of a projection on a spectator here. Such a projection would insert a spatial twist in the second exchange and would not justify the same argument.

For each sufficiently large \(s\) take \(S=S_i\le s\le H_0 S\). Let \(\delta>0\) be sufficiently small, as specified below, and put \(B=1+W(\delta S)\). For any prescribed \(D_0>1\), by choosing \(C_*\) sufficiently large (232) implies
\[
        \alpha_i^j\le-D_0 B
                    \qquad (j\le2,\ p\nmid k_{i,j+1}(\mathbf b_j)).
                                                                    \tag{234}
\]
In fact at the sample cube any occurrence with a component nonzero modulo \(p\) can be permuted and multiplied by some \(1\le l<p\) into the tested residue. Thus its energy times \(S\) is at least \(C_*B/p^2\). On changing between the sample cube and the three shapes, all ratios to \(S\) are in \([1/p,H_0]\). Use the comparisons of (1017) on the ordered sublist of labels whose indicated coordinate is nonzero modulo \(p\), justified just as for the zero sublist in §17, by local constancy on separated finite groups. At reference \(1/(2p)\) in sample units and on all sections along the path the \(k\) costs and leading exponents in these units are at most \(C B\) by monotonicity if \(\delta<1/(2p)\). Each energy is bounded below by a fixed positive multiple of the sample energy less \(C B\) in these units. This proves (234) after increasing \(C_*\).

Fix \(\sigma=a/4,\ l_0=-\log\sigma\), and put
\[
                           B_s'=1+W(a_0\sigma s)
\]
with \(a_0\) from (110) for a fixed shape range large enough to include, in units of \(\sigma s\), each \((t_j/2;\mathbf b_j)\). Reduce \(\delta\) in advance to be at most \(a_0\sigma\). Then \(B_s'\le C B\). For each summand in (233),
\[
                e^{t_j\alpha_i^j}\le e^{-aD_0 B/2}
                             (\alpha_i^j)^2 e^{t_j\alpha_i^j/2}.
\]
Thus by (110) and the conversion of dimensionless derivatives,
\[
      T_a(x)-u(x-h)\le C e^{(C-a D_0/2)B} J_{\sigma s}(v).         \tag{235}
\]
All constants denoted \(C\) here can be fixed before \(D_0\). By (217) and convexity, \(J_{\sigma s}(v)\le C_a H_u(x-l_0)\). For \(D_0\) sufficiently large,
\[
              P_u'(x)+H_u(x)\le\tfrac12 H_u(x-l_0).              \tag{236}
\]


## 50. Preventing growth of the boundary term in the sector argument

**PROVED.** Choose \(\delta\) in §49 also smaller than \(v\sigma e^{-h}/2\). If \(P_u(X)\ge0\) along arbitrarily late endpoints, integrating (236) to them gives
\[
                           \int^\infty H_u(x)\,dx<\infty.
\]
Indeed the delay costs at most the same nonnegative integral times \(1/2\) and a fixed initial term. This suffices by (204), \(J_s(v)\le C_a H_u(x)\), \(W(s)^2\le J_s(v)\), and (183).

Otherwise \(P_u<0\) on a tail. We prove that (235) then has a small right side **relative to \(u(x-h)\)**. For \(y=x+\log(v\sigma/2)\) and sufficiently late \(x\),
\[
             J_{\sigma s}(v)\le C e^{C B} u(y).                   \tag{237}
\]
Indeed each exponent on the cube at \(\sigma s\) is bounded above by \(C B\), so its square times its heat weight at \(v\) is bounded by \(C e^{C B}\) times the weight at \(v/2\). Estimate the sum at \(v/2\) by (93) on this cube, using monotonicity of \(p_3\) at \(v\sigma s/2\).

For \(z\in[y,x-h]\), \(0\le r\le h/2\), we have
\[
                       u(z-r)\le C(1+B)u(z).
\]
Indeed \(g'\le4W\le C B\) throughout \([y-h,x]\) by the choice of \(\delta\), with \(W\) taken at the corresponding physical length. In the integral defining \(P_u(z)\) use a segment of length \(h/[2(1+B)]\) just before \(z-r\). There \(u\ge e^{-C'}u(z-r)\) by this derivative bound. The whole past integral is \(<c u(z)\). Iterating the inequality a bounded number of times gives \(u(y)\le C e^{C B}u(x-h)\). By (235), (237), taking \(D_0\) still larger if needed, for any prescribed small fixed \(\epsilon>0\) we have
\[
                               [e_a(x)]_+\le\epsilon
\]
on the tail. All choices giving this implication are independent of the representative.

From (216)'s lower bound on \(P\), (209) and \(H\ge0\) we now have \(g(x)\le C_0+\epsilon x/C_h\). But \(P_u<0\) on a tail implies \(g(x)\ge4x-C'_0\), by the same past minimum argument for \(e^{-4x}u(x)\) as in §45, now starting at a fixed point. Take \(\epsilon<4C_h\). The contradiction excludes this last case and proves (232). \(\square\)

**PROVED (conditional consequence in the failure direction).** If the cube defect does not tend to zero and \(W\) is bounded, then for **each** prime and nonzero residue there is an integer momentum triple with that first residue which appears at energy \(O(1/S)\) on an unbounded sequence of cubes. For example test the geometric sides \(S=2^j\). Failure of (232) for these sides gives the indicated energies infinitely often. The labels are in a fixed finite range by (24) and bounded \(W\), using monotonicity on the compact ratio range there. Pass to a constant triple. Nothing here claims a bound on how sparse this subsequence can be.


## 51. Phase multiplication controls every ordered energy in a sector

**PROVED.** There is a multiplicity version of (1097). At any fixed section let \(E_i^{(a)}\) list the energies in one translation character \(a\), ordered and padded, measured from the **same** ground as before. One can use a momentum component modulo an integer, a vector of residues, or full integer momentum. For every positive integer \(l\),
\[
     \boxed{\qquad E_i^{(l a)}\le l^2 E_i^{(a)}
                                \qquad(i\ge1).\qquad}             \tag{238}
\]
Consequently with \(I_a(t)=\sum_i\exp(-t E_i^{(a)})\),
\[
                         I_a(l^2t)\le I_{la}(t).                  \tag{239}
\]
The issue is that raising the phase is nonlinear. It sends the entire unit sphere of a low subspace into low Rayleigh quotients but need not preserve orthogonality. Its transformation under scalar multiplication by the circle supplies the dimension bound.

### 51.1. A sphere calculation

**PROVED.** Suppose \(f\) maps the complex unit sphere in dimension \(n\ge1\) continuously to that in dimension \(m\), and \(f(e^{i\theta}z)=e^{il\theta}f(z)\) with integer \(l\ne0\). Then \(m\ge n\).

**Proof.** Certainly \(m\ge1\). One can assume \(f\) smooth. Indeed approximate in the ambient vector space uniformly by polynomials in the real coordinates, average the approximant at \(e^{i\theta}z\) against \(e^{-il\theta}\) over the circle and normalize. The average still approximates \(f\) to the same uniform error, so is nowhere zero for sufficiently close approximation.

On the unit sphere in \(\mathbb C^d\) use the real one-form \(\omega_d=\sum_j(x_j\,dy_j-y_j\,dx_j)\). It is invariant under the circle, and takes value 1 on the tangent vector to its orbit with angular speed 1. The same properties hold for \(f^*\omega_m/l\) on the domain. Interpolate linearly between \(\omega_n\) and this pullback to get \(\alpha_t\). For any such invariant form, \(d\alpha_t\) vanishes on insertion of the orbit vector by the derivative formula for the Lie derivative and \(\alpha_t(\text{orbit vector})=1\). The derivative \(\dot\alpha_t\) vanishes on that vector too. Consequently
\[
                \int_{S^{2n-1}}\alpha_t\wedge(d\alpha_t)^{n-1}
\]
is constant. Indeed differentiate and use Stokes' theorem to move the exterior derivative off \(\dot\alpha_t\) in the second term. The derivative is \(n\) times the integral of \(\dot\alpha_t\wedge(d\alpha_t)^{n-1}\), identically zero since this top form annihilates a nowhere zero tangent vector. At the start the integral is nonzero by Stokes on the unit ball, since \((d\omega_n)^n\) for the ambient form is a positive constant times Euclidean volume. At the end it would vanish for \(m<n\) by dimension on the target. This proves the assertion. \(\square\)

### 51.2. Application to the transfer

**CITED (unrefereed).** Use the positive kernel and mesh setting of (1097) in src/build.md lines 17968–17994, and the convergence of labels and heat lists at a fixed shape in lines 17755–17773, 18024–18026.

**PROVED.** Divide the mesh transfer by its leading eigenvalue and call it \(K\). Take any complex subspace of dimension \(n\) in character \(a\) spanned by eigenvectors of eigenvalues at least \(\lambda\). On its unit sphere put
\[
         f_l=|f|(f/|f|)^l
\]
with zero at zeros. This is continuous in \(L^2\), as the scalar map is Lipschitz. Indeed split the difference into the difference of radii and the smaller radius times the difference of powered phases, using the telescoping bound \(l\) on the latter operation. It has norm one and character \(la\). Just as in (1097), positivity of the integral kernel gives, with \(A=\langle |f|,K|f|\rangle\le1\),
\[
    1-\langle f_l,K f_l\rangle
       \le 1-A+l^2(A-\langle f,Kf\rangle)
       \le l^2(1-\lambda).
\]
This follows by integrating \(1-\cos(l\theta)\le l^2(1-\cos\theta)\) for the phase difference. If \(1-l^2(1-\lambda)>0\), project \(f_l\) onto the finite-dimensional spectral subspace of character \(la\) at or above this threshold. The projection cannot vanish by the Rayleigh bound and the spectral theorem. Its normalization transforms by scalar weight \(l\) under the circle of scalar multiples of \(f\). By §51.1 that subspace has dimension at least \(n\).

For a finite \(n\)-th sector energy in the matched spectrum, take approximating mesh levels, with divisibility by any fixed modulus used. Eigenvalues are \(e^{-\Delta e}\) for mesh time step \(\Delta\) in physical units. At \(e\) tending to a finite energy,
\[
      -\Delta^{-1}\log[1-l^2(1-e^{-\Delta e})]\longrightarrow l^2\lim e .
\]
Convergence of the joint label multisets on bounded-energy groups gives at least the \(n\) indicated positions in the target sector in the limit. Explicitly one can bracket the starting energy from above by a nearby cutoff off the spectrum, use all \(n\) positions below it on the meshes, and take a target cutoff strictly above \(l^2\) times this bound, also off the target spectrum. Then take both cutoffs down. For exact labels there is no aliasing on the bounded groups in this argument by the cited convergence. This proves (238) and summation gives (239). \(\square\)


## 52. Exponential heat counts allowed in just one residue class

**PROVED in §§52–53.** Fix a prime \(p\), \(H_0>1\), and let \(u(S)\) be either
\[
              S^\alpha\quad(0<\alpha<1),
        \qquad\text{or}\qquad
              S/(\log S)^\beta\quad(\beta>1) .
\]
Use fixed physical units. Take any \(0<\theta\le1\). There are constants \(C_*>1,\ \epsilon_*>0\) depending only on these choices for which the following suffices. On an unbounded increasing sequence with consecutive ratios at most \(H_0\), for each sufficiently late sample \(S\), there is **some** nonzero residue \(b=b(S)\) of the first momentum modulo \(p\) such that
\[
  \boxed{\quad
    I_b(u(S);S^3)\le
       \exp\!\left(\epsilon_*\,\frac{S}{u(S)\log S}\right)
       M(C_*u(S);S^3)^{1-\theta}.
       \quad}                                                     \tag{240}
\]
Both sums use the excitation energies above the full ground. Then \(D(s)\to0\). Conversely (218) implies (240). The residue may vary with the sample. In particular with \(u(S)=S^\alpha\), **any polynomial bound** on just the odd first-momentum heat sum suffices, by \(\theta=1\). The allowable bound even in that case is exponential in \(S^{1-\alpha}/\log S\) with sufficiently small positive coefficient. No bound on the full count appears in that case. For \(\theta<1\) the factor with \(M\) allows a further increase when many other states contribute at the later time.

The proof combines (238) with the pressure gained by opening periods and a recursion which increases the heat time in the previous cube. In particular the three momentum measurements needed on different rectangles by direct folding can all be supplied on the sampled cubes.

**PROVED (high aspect).** For \(0<v<1\) and \(v s\) sufficiently large, on a single cube
\[
        W(s)\le \frac{(1-v^2)^{-3}-1}{v}\log M_s(v).              \tag{241}
\]
Indeed set \(c_j=p_j(s,\ldots,s)\), \(C=p_4(vs,s,s,s)\). By (1689), CITED from the unrefereed src/build.md lines 26662–26693, and by monotonicity,
\[
             c_j\le (1-v^2)c_{j-1}+v^2 C\qquad(j=1,2,3).
\]
Iterate from \(c_0=0\), use \(C=c_3+\log M_s(v)/(v s^4)\), and rearrange. In particular for \(v\le1/2\) the coefficient is at most \(C'v\) with a numerical constant.

**PROVED (comparison for the count change).** Use the geometric sides \(s_n=p^n\) in the fixed units, and for each choose a sample \(S\in[s_n/H_0,s_n]\). Write
\[
  t_n=K u(s_n),\qquad v_n=t_n/s_n,\quad
  M_n=M(t_n;s_n^3),\quad \ell_n=\log M_n .
\]
Here \(K\) is a large fixed constant to be chosen. In the three intermediate shapes of §49 take side \(s=s_n\) and time \(t_n,p t_n,p^2t_n\) respectively. The spatial ratios are unchanged. Choose a fixed integer \(d\ge1\) with \(s_{n-d}\) below half every spatial length used, including the sample side. Put \(W_-=W(s_{n-d})\).

For any character of the indicated coordinate on one of the intermediate shapes, its ordered energies \(E_i'\) in units of \(s_n\) obey
\[
                  E_i'\ge c E_i^{\rm sample}-C W_-               \tag{242}
\]
with sample energies in the **same units**. The analogous bound holds going from the full list on \(s_n^3\) to the full sample list. Use (1017) from reference \(s_{n-d}\), with the separated-group argument of §49, and the fixed ratio bounds. The \(k\) corrections are \(O(W_-)\) in these units. The leading exponent at any of these sections and on the final cube \(s_{n-1}^3\) is likewise \(O(W_-)\). Constants here can be fixed before \(K\).

At each of the three steps the loss uses only characters \(a\ne0\bmod p\) as in (233), with character \(a\) in coordinate \(j+1\) on the \(j\)-th section. Permute that coordinate to the first on the sample cube, and use \(1\le l<p\) with \(la=b\bmod p\). From (242) and (239), at the physical time \(p^j t_n\) the excitation mass of this character on the intermediate shape is at most
\[
                       e^{C v_n W_-} I_b(u(S);S^3).
\]
In fact \(c p^j t_n\ge l^2 u(S)\) for a fixed sufficiently large \(K\) since \(u\) is eventually increasing. For this \(K\) take \(C_*\) sufficiently large that
\[
                         M(C_* u(S);S^3)\le e^{C v_n W_-} M_n .
\]
This uses the reverse full-list comparison just specified, and \(u(S)\ge c_{H_0} u(s_n)\) on the sample range. Increasing \(C\) absorbs all fixed constants. The final cube has physical time \(p^3 t_n\ge t_{n-1}\), so its excitation mass is at most \(M_{n-1}\). Restoring the leading factors, applying all three shifts, and using \(M_n\le F(t_n;s_n^3)\) gives
\[
       M_n\le e^{C v_n W_-}
          \left[M_{n-1}+C\exp(C\epsilon_* R_n) M_n^{1-\theta}\right],
            \qquad R_n=\frac{s_n}{u(s_n)\log s_n}.               \tag{243}
\]
Here \(S/(u(S)\log S)\le C R_n\). No coefficient greater than one outside the pressure exponential multiplies \(M_{n-1}\).


## 53. Closing the count recursion

**PROVED.** For \(0<\theta\le1,\ x\ge y\ge0,\ x>0\), one has
\(x^\theta-y^\theta\le x^{\theta-1}(x-y)\), since \(z^\theta\ge z\) on \([0,1]\). Use this in (243) with \(x=M_n,\ y=e^{C v_n W_-}M_{n-1}\), or just monotonicity when \(x<y\). Thus
\[
        M_n^\theta\le e^{C v_n W_-}
                    [M_{n-1}^\theta+C e^{C\epsilon_* R_n}].
\]
By (241), \(v_n W_-\le C v_n v_{n-d}\ell_{n-d}\). Both choices of \(u\) give \(\sum v_n v_{n-d}<\infty\), and \(R_n\) increases eventually with \(\log n=o(R_n)\). Start at a fixed sufficiently late \(n_0\). Iterating the last inequality, bounding all products by the full product of the factors \(\ge1\), and then taking logs yields
\[
        \theta\ell_n\le C_0+C\log n+C\epsilon_* R_n+
                         C\sum_{j=n_0}^n v_j v_{j-d}\ell_{j-d}.
\]
Take \(n_0\) so large that \(C\sum_{j\ge n_0}v_jv_{j-d}\le\theta/2\). Apply the inequality at an index realizing the maximum of \(\ell\) through \(n\) from \(n_0-d\), absorbing the initial finite range into \(C_0\). This proves
\[
                 \ell_n\le C_0'+C'(\log n+\epsilon_* R_n),
                  \qquad
        \limsup_n (\log s_n) W(s_n)\le C''\epsilon_*.              \tag{244}
\]
For the last assertion apply (241) again and \(v_n R_n=K/\log s_n\). The constants multiplying \(\epsilon_*\) are independent of it. By monotonicity of \(p_3\), the bound extends to intermediate sides with at most another fixed factor. Choose \(\epsilon_*>0\) sufficiently small to apply (225). This completes sufficiency in (240).

For necessity, (218) supplies a positive physical gap in every indicated residue, and \(M_s(v)\) is bounded at fixed \(v\). At the shorter times in (240) there is also a direct bound using the proof of (221) improved by (218). For any \(t\to\infty,\ t\le S\), increase the three spatial sides from \(t\) to \(S\) as in (93). This gives
\[
             \log M(t;S^3)\le \log U(t)+[(S/t)^3-1]W(t).
\]
For \(t=u(S)/2\) the right side stays bounded by (218)–(219). Applying the sector gap for the other half-time makes \(I_b(u(S);S^3)\) exponentially small in \(u(S)\). This proves the converse. \(\square\)


## 54. A single exact momentum and a logarithmic time option

**PROVED.** The bound (240) also suffices with the heat sum on the **exact triple** \(\mathbf k=0\) alone in place of \(I_b\), changing the constants if needed. Moreover for \(\theta=1\), at the shorter time \(u(S)=C_1\log S\) with any fixed \(C_1>0\), the same sufficient tests of §§52 and 54 hold with
\(\exp(\epsilon_* S/[u(S)\log S])\) on the right. Vanishing defect implies these logarithmic-time tests for all sufficiently large \(C_1\), which may depend on the representative.

**Proof.** Write \(I_{\mathbf k}(t)\) for an exact momentum triple's heat sum at the sample cube. The translated heat trace is nonnegative at every shift by the positive lattice integrals and passage to the matched list. Therefore each Fourier coefficient obeys \(I_{\mathbf k}(t)\le I_{\mathbf0}(t)\) by the triangle inequality. For the present physical times \(t=u(S)\) and a fixed \(\delta_0\) as in (24),
\[
             M(2t;S^3)\le C S^{C'} I_{\mathbf0}(t).                \tag{245}
\]
Indeed (24) and the area bound on \(p_3\) in (1691), src/build.md lines 26695–26700, imply \(|\mathbf k|_\infty\le C(SE+S^2)\) on each occurrence. For each integer \(l\ge0\), in the shell \(l\le t E<l+1\) at most \(C(1+S^2+S(l+1)/t)^3\) integer triples are possible. Bound the sum at \(2t\) there by that number times \(e^{-l} I_{\mathbf0}(t)\) and sum. This proves (245).

For the two time choices in §52 with the exact zero triple, (245) yields, when \(\log S=o(S/[u(S)\log S])\), the desired upper bound on the log of the full sum at \(2t\) by absorption of \(M(C_*t)^{1-\theta}\), taking \(C_*\ge2\). In the polylogarithmic aspect case where the polynomial in (245) would cost too much, one needs a sharper count of the possible labels. The following argument works in both cases. Put \(v=u(S)/S\) and \(\ell(S)=\log M(2u(S);S^3)\). With \(S'\) a sampled side in \([\delta_0 S/(2H_0),\delta_0 S/2]\) (reduce \(\delta_0\) if necessary), (241) and monotonicity give
\[
       W(\delta_0 S)\le C\, [u(S')/S']\,\ell(S').
\]
By (24) the shell count above can then use \(C(1+(l+1)/v+W(\delta_0 S))^3\). Thus with \(R(S)=S/[u(S)\log S]\) the bound on \(I_{\mathbf0}\) gives
\[
     \theta\,\ell(S)\le
        \epsilon_* R(S)+C+C\log(1/v)+C\log(1+\ell(S')).             \tag{246}
\]
For either choice \(\log(1/v)=o(R(S))\). An increasing sequence tending to infinity has only finitely many earlier sample indices. Taking successive maxima, using \(\log(1+y)\le C_\eta+\eta y\) with \(C\eta<\theta/2\), gives
\(\limsup \ell(S)/R(S)\le 2\epsilon_*/\theta\).
Here one may equivalently bound all terms \(C+C\log(1/v)\) after a fixed start by an arbitrarily small constant times \(R(S)\) and absorb earlier indices in the initial maximum. Apply (241) at \(2v\) and interpolate in \(S\) by monotonicity of the density. As in (244) a sufficiently small \(\epsilon_*\) proves (225). If an upper bound on \(I_{\mathbf0}\) is wanted in the converse direction, (218) and the last estimate of §53 bound the full heat sum uniformly at \(t=u(S)\).

For the logarithmic time choice with \(\theta=1\), the proof of (243)–(244) applies unchanged. The required time comparisons hold, \(\sum v_n v_{n-d}<\infty\) and \(\log n=o(R_n)\). The proof with the exact zero triple applies by (245). In the other direction the last estimate in §53 still bounds the full count at \(t=C_1\log S\) when \(C_1\) is large enough that \(S^3 W(C_1\log S)\) is bounded in (218). This proves the claim. \(\square\)


## 55. A lower bound in every momentum from the trace anomaly

I now use more of the matched SU(2) input. The mechanism is the short-distance singularity of the trace of the stress tensor, tested in a **momentum-projected Gibbs state**, and locality of its real-time commutator. This gives information even on a single specified momentum triple. No vacuum dominance in the Gibbs state is assumed.

**PROVED in §§55–59, conditional on the additional CITED inputs below.** Let the physical side be \(S\), the physical time be \(T\), \(p=2\pi\mathbf k/S\), and \(I_{\mathbf k}(T)=I_{\mathbf k}(T;S^3)\) as in §54. Use Euclidean norm for \(p\). For every \(\eta>0\), all \(S,T\) sufficiently large in fixed units, and **every** \(\mathbf k\in\mathbb Z^3\),
\[
 \boxed{\quad
 0\le\log\frac{M(T;S^3)}{I_{\mathbf k}(T)}
 \le (1+\eta)T |p|+
 C_\eta\left[T+\log S+T\left(\frac{\log S}{T}\right)^{1+\eta}\right].
 \quad}                                                          \tag{247}
\]
In particular no such sector is absent. For \(T\gtrsim\log S\) the error outside the momentum term is \(O_\eta(T)\). There is no unknown extensive term on this side of the comparison.

**CITED (additional matched inputs, unrefereed).** References here and through §59 are to src/build.md. This portion uses the common calibration and field conclusions of the draft, beyond the scalar hypotheses (2554). They are assumed on the *same* representative. In particular I have not verified the underlying Lean package or the choices of witnesses.

* Use the choice of lines 30431–30438 and 31283, periodic rectangles as in lines 31616, 31632–31639, and the fields on the **whole** limiting list, Theorem 961, lines 31741–31747. Products between fixed list vectors at strict Euclidean times are limits of padded transfers. We use the polynomial energy block bounds (1975)–(1976), lines 30817–30838, translation covariance, and commutation of fields at fixed spatial points when the periodic maximum distance exceeds \(v_*\) times the absolute time difference. In particular the latter statement holds for matrix elements between *arbitrary* list entries. We use no cyclicity on this list.
* Use (1939), (1941), (1944), (1955)–(1956), (1966), (2002) and their stated chamber conventions. See lines 30229–30253, 30275–30296, 30322–30330, 30472–30493, 30503–30522, 30664–30675, 31274–31281. These include the actual signed root for the difference from one insertion, with the stated scale rates, and the common limit at fixed chamber widths. The unit spans the degree zero quotient and null errors have vanishing centered root at sufficiently fine fixed widths, lines 30440–30451, 30582, 30664. The unit acts as the identity. The one-dimensional assertion uses the comparator for a simple group.
* Write \(\Theta=\sum_{a=0}^3J_{aa}\), using its Hermitian real-time field for the matrix elements below. This is the Euclidean trace with the continuation of lines 30921, 31741–31747. It is a degree-four scalar. Take a fixed ordinary expanding limit \(S_{\rm r}\) of line 31283. It has (1965), lines 30647–30654, and orthogonal covariance, lines 31538–31540. Thus
\[
 \lim_{\rho\downarrow0} \rho^8\log^2(1/\rho)
 S_{\rm r}(\Theta(0)\Theta(\rho t,\rho x))
       =\frac{c_{\rm tr}}{(t^2+|x|^2)^4},\qquad
 c_{\rm tr}=\frac{3\dim_{\mathbb R}\mathfrak g}{\pi^4}>0.         \tag{248}
\]
Here removing the centering costs a constant before scaling. Apply the axial limit at \(\rho\sqrt{t^2+|x|^2}\) to get uniformity on compact separated shapes. No choice of a gapped phase is made.

**PROVED (cost of selecting the zero momentum).** For \(T,S\) above fixed sufficiently large thresholds,
\[
            L=\log(M(T;S^3)/I_{\mathbf0}(T))\le C(1+\log S).        \tag{249}
\]
As in §54 all \(I_{\mathbf k}\le I_{\mathbf0}\) by nonnegative translated traces. Up to energy \(S^4\) the number of possible integer triples is at most a fixed polynomial in \(S\) by (24), (1691). Above that energy the mass is at most \(e^{-T S^4/2}M(T/2;S^3)\le1\) for large \(S\), by (1692), lines 26702–26709, at a fixed lower threshold. Since \(I_{\mathbf0}\ge1\), this proves (249).

## 56. Projection after the marked layer

**PROVED (projected signed estimate).** Denote the spectral projection of integer momentum \(\mathbf l\) by \(\Pi_{\mathbf l}\). Give a single layer \(W\) of width \(h\) the slot of length \(T/m\), \(m=2\lfloor T/(4h)\rfloor\), as in (2002). For a centered mark \(G\) in the layer the absolute trace of its transfer closed by the free complement and \(\Pi_{\mathbf l}\) is bounded by
\[
            e^{C h^4/B^2} [G]_h\,M(T;S^3)^{1/m}
                                       I_{\mathbf l}(T)^{1-1/m}.   \tag{250}
\]
Here \(B\) is any one fixed allowed lower size as in (1938), and the brackets are the limiting centered root (line 30664). The formula applies to the separated products and differences used below, with their actual free flanks. For fixed \(h\), use the limiting even slot count or an even count with the same \(1/m=O(h/T)\), chosen from the mesh formula on a sublimit at a rounding tie.

Indeed in the proof of (2002) the \(m\)-norm of the *one* marked slot including its two free flanks is bounded by \(e^{C h^4/B^2} r_P(G) M(T)^{1/m}\), before closing. Insert the momentum projection only on the remaining free power of length \(T(1-1/m)\). Its norm of order \(m/(m-1)\) is exactly \(I_{\mathbf l}(T)^{1-1/m}\) by commutation with the free generator. This proves the estimate by trace Hölder on the lattice, with the corresponding integer character modulo the grid periods. Neither the projection nor its kernel must have positive entries.

To pass to the fixed-section list, fixed positive margins at the two outer cuts and between distinct times allow truncations. The unmarked projected traces converge by (1082) on finite groups and the full trace tail at half time. Integer labels on such groups are eventually the fixed limiting labels, so reduction modulo a growing grid introduces no extra bounded-energy entries. For the marked traces one uses (1941) for each fixed individual layer. In the closing gap reserve at least half the total circumference for a convergent trace bound, and a further positive length for truncation. This is possible for the small internal configurations used here. In each shorter free gap, truncating above energy \(R\) costs \(e^{-dR}\) in operator norm for a reserved length \(d>0\). Thus the limits are the matrix series of Theorem 961. For a single discrepancy use linearity on its finitely many terms. A limiting single-label coefficient at fixed scale can be used by (1944) and the fixed-scale bound in (1956). This proves (250), including for limits on the common filter. Equivalently one can pass the marked-slot norm bound first on finite compressions. The same proof with no projection estimates ordinary periodic readings and hence \(S_{\rm r}\).

For \(0<\rho<1\) set \(l_\rho=\log(1/\rho)\). Fix \(0<d<1\). Normalize the zero-momentum state by
\[
       \omega_0(A)=I_{\mathbf0}(T)^{-1}
                     {\rm Tr}\big(\Pi_{\mathbf0}e^{-TH}A\big).
\]
Here \(\omega_0\) refers to thermal momentum selection, not the normalized trace on ground vectors. Consider sequences \(\rho\downarrow0\) on which
\[
                 \rho^d L/T\le C_0 .                              \tag{251}
\]
Both \(T\) and \(S\) can vary arbitrarily above their fixed thresholds.

**PROVED (uniform local limit).** On these sequences, at fixed \(t>0,\ x\in\mathbb R^3\), uniformly on compact subsets of these shapes,
\[
 \rho^8 l_\rho^2\ \omega_0\big(\Theta(0)\Theta(i\rho t,\rho x)\big)
       \longrightarrow \frac{c_{\rm tr}}{(t^2+|x|^2)^4}.           \tag{252}
\]
In the displayed product use the ordered series with intermediate damping \(e^{-\rho t(E_j-E_i)}\). The argument also yields, for each fixed such shape range, a possibly shape-dependent \(h=\rho^{b+o(1)}\), \(d<b<1\), and
\[
 \begin{split}
 &\left|{\rm Tr}\!\left(\Pi_{\mathbf l}e^{-TH}
                       \Theta(0)\Theta(i\rho t,\rho x)\right)\right|\\
 &\hspace{15mm}\le
        C\,\rho^{-8} l_\rho^{-2}\, M(T;S^3)^{1/m}
                                      I_{\mathbf l}(T)^{1-1/m},
                 \qquad 1/m\le C \rho^d/T .                      \tag{253}
 \end{split}
\]
For (253) no (251) is needed.

**Proof.** Use output degree zero and two degree-four inputs in (1956). Choose \(b\in(d,1)\), then \(a_0<1<c\) sufficiently close to one and \(\epsilon'>0\) sufficiently small that
\[
       8c+8(c-a_0)-(a_0-b)/16+\epsilon'<8-\zeta
\]
for some \(\zeta>0\). At the auxiliary nodes the product differs in centered root at width \(h=h_k=\rho^{b+o(1)}\) from a scalar times the unit by \(O(\rho^{-8+\zeta})\). Use the bounded coefficient limit at each fixed shape and width, and the null identification above. This concerns the entire two-letter product as one mark.

Here is the interpolation detail for these \(b\), which need not equal \(1/10\) in Lemma 925 (lines 30677–30685). Choose a schedule width \(H'\) of exponent strictly between \(b\) and one. It encloses the configuration with the margin required in (1966). Take \(w\) just below a small fixed multiple of \(\rho\), and the individual widths \(u_i\) just below \(w/(1000s)\) for \(s=2\), using first crossings. They all have exponent \(1+o(1)\) by the schedule property used in (1956). The ratios \(h/H'\) and \(H'/w\) diverge. Apply (1966) with the difference on either one input. By (1955), (1944) the normalized first differences of the products have limiting upper root at most \(C_\delta\rho^{-9-\delta}\) for any fixed \(\delta>0\). For each fixed \(\rho\) the single-mark difference bounds apply uniformly over the translated grid points since the individual roots are unchanged by recentering. Telescoping the microscopic steps therefore bounds the root cost of moving to a nearest auxiliary node by \(O(\rho^{c+o(1)-9-\delta})\). Keep \(\delta<c-1\) and reduce \(\zeta\) if needed. All intermediate placements have separation bounded below by a fixed multiple of \(\rho\). This proves the scalar approximation with a positive power gain at the actual points.

Apply the unprojected bound to the difference on the fixed reference limit \(S_{\rm r}\). The scalar must be its ordinary two-point reading up to \(O(\rho^{-8+\zeta})\), since the unmarked normalized reading is one. The same scalar works on each destination by the common centered root. With \(\mathbf l=\mathbf0\), (250) divided by \(I_{\mathbf0}\) costs at most \(C\exp(C\rho^d L/T)\) times the root. Now (248) proves (252). For (253) apply (250) to the error and use the scalar bound from (248) on the remaining term, with \(I_{\mathbf l}\le M\). Each scale is held fixed through the original refining limits. The estimates are uniform because the root inputs hold along any failing sequence of scales and admissible shapes. \(\square\)


## 57. Locality gives a reading at a single integer triple

**PROVED.** Fix \(d,C_0\) in (251), \(0<a<A\), and \(0\le b_0<a\). Let \(g\ge0\) be smooth with compact support in \((a,A)\) and positive on an open subinterval. Under (251), for all sufficiently small \(\rho\) and **all** \(\mathbf k\) with \(|\rho p|\le b_0\),
\[
 \begin{split}
  &\frac{S^3\rho^5 l_\rho^2}{I_{\mathbf0}(T)}
      \sum_{i:\mathbf k_i=0}\ \sum_{j:\mathbf k_j=\mathbf k}
        e^{-T E_i} g(\rho(E_j-E_i))\,|\Theta_{ji}|^2
                    \ \ge\ c_g>0 .                               \tag{254}
 \end{split}
\]
Here \(\Theta_{ji}\) is the field matrix at the origin with the two free flanks removed. In particular this bound is for transitions out of the entire Gibbs selection, not a single chosen vacuum vector.

**Proof, measures.** Form the positive measure
\[
 \nu_\rho=\frac{\rho^8 l_\rho^2}{I_{\mathbf0}(T)}
     \sum_{i:\mathbf k_i=0}\sum_j e^{-T E_i}|\Theta_{ji}|^2
      \delta_{(\rho(E_j-E_i),\,\rho(p_j-p_i))}.
\]
Write its variables as \(z,q\). Its transform against \(e^{-t z+i q\cdot x}\) converges by (252). Sums at positive fixed \(t\) here and below are taken for \(\rho\) small enough. They converge absolutely by the ordered formula at \(x=0\). Uniformly for small \(\rho\),
\[
 \nu_\rho(0\le z\le R)\le C R^8 \quad (R\ge1),\qquad
 \int_{z<0}e^{u|z|}\,d\nu_\rho\le C_u\quad (u>0\text{ fixed}).      \tag{255}
\]
Indeed use (252) at \(\rho/R,\ t=1,x=0\) for the first estimate, noting \(l_{\rho/R}\ge l_\rho\) and that (251) is preserved. Use (252) at \(t=u,\ x=0\) for the second. The second assertion for each \(u\) has its own smallness threshold. The negative mass on \(z\le-\delta\) tends to zero for every \(\delta>0\), since its limsup is at most \(c_{\rm tr} u^{-8} e^{-u\delta}\) for every \(u>0\).

The limit measure for these transforms is
\[
 d\nu_\infty=c'\,{\bf1}_{\{z>|q|\}}\,(z^2-|q|^2)^2\,dz\,d^3q,
                  \qquad c'>0.                                   \tag{256}
\]
To check this directly normalize the integral at \(t=1,x=0\) to \(c_{\rm tr}\), possible by positive finite mass with the damping. By scaling the integral at \(x=0\) is \(c_{\rm tr}t^{-8}\). First replace \(i x\) by a real vector \(y\) with \(|y|<t\). Rotate \(y\) onto the first axis. The determinant-one change on \(z,q_1\) to \((t z-|y|q_1,t q_1-|y|z)/\sqrt{t^2-|y|^2}\) preserves both the cone and the quadratic form. The answer is \(c_{\rm tr}(t^2-|y|^2)^{-4}\). Continuing that one scalar component to imaginary values is justified throughout the strip \(|\operatorname{Re}y_1|<t\) by absolute local domination, giving (252).

For every fixed \(x\), transforms against \(g_1(z)e^{iq\cdot x}\) converge to those of (256) for any Schwartz \(g_1\). Here are details to avoid any assumption on spatial tightness. For each positive integer \(n\) the contribution of \(z<0\) with weight \(e^{-n z}\) tends to zero. For \(z\le-\delta\) this follows by the same limsup argument with \(u>n\). For \(-\delta<z<0\), bound the mass by the total transform with arbitrarily large fixed \(u\) at \(x=0\), and multiply by \(e^{n\delta}\). On \(z\ge0\), damp by \(e^{-z}\) and use polynomial approximation on \(e^{-z}\in[0,1]\). All required moments have just been identified and the total variations of the damped measures with the spatial character are bounded. This gives convergence for continuous compactly supported \(g_1\) on that half-line, extending \(e^z g_1(z)\) by zero at the new endpoint. Equation (255) removes the cutoff for Schwartz tests. The same reasoning works with the signs of \(x,z\) in the test reversed.

**Proof, commutator.** Choose a Schwartz \(f\) with \(g(z)=\int e^{itz} f(t)\,dt\). In scaled space let
\[
        K_\rho(x)=\int
         \big[g(z)e^{iq\cdot x}-g(-z)e^{-iq\cdot x}\big]\,d\nu_\rho .
\]
This is precisely the relative-time commutator reading smeared by \(f\), with the normalization in \(\nu_\rho\). For the reverse order the same \(i,j\) occur with the opposite signs by translation invariance of the state and Hermiticity. For each fixed section and scale one may sum the distributional identity on basis vectors. For instance (1975) and rapid decrease in \(E_j-E_i\) bound the absolute summation in \(j\) by a polynomial in \(1+E_i\) at fixed \(\rho\), and the thermal sum over \(i\) converges with that factor. Equivalently use the positive bounds in (255). Thus the locality of Theorem 961 applies in this state.

In the central lift \(|x_\alpha|\le S/(2\rho)\) one has
\[
                    |K_\rho(x)|\le C_N(1+|x|)^{-N}                 \tag{257}
\]
for every fixed \(N\), with no \(S,T\) factor. For \(|x|_\infty\ge1\), cut away the part of \(f\) supported on \(|t|\le c|x|_\infty\) by a smooth rescaled cutoff equal to one on half that interval, with \(v_* c<1\). That part gives zero by locality. The Fourier transform of the remainder is bounded by \(C_N(1+|x|)^{-N}(1+|z|)^{-10}\) by integration by parts and the Schwartz property. Use (255), with the original test for bounded \(x\). This proves (257).

Extend by zero outside the lift. For each fixed \(x\) the limit is
\[
      K_\infty(x)=c'\int_{\mathbb R^3} e^{iq\cdot x}
                   \int_{|q|}^{\infty}g(z)(z^2-|q|^2)^2\,dz\,d^3 q .
\]
The term with \(g(-z)\) vanishes in the limit. By (257) there is convergence in \(L^1(d^3x)\), along every allowed sequence. The Fourier transforms therefore converge uniformly. By inversion the limiting transform at \(\rho p\) is at least a fixed positive constant when \(|\rho p|\le b_0<a\), by the explicit continuous compactly supported density in the last display. On the finite lift the transform at exactly \(\rho p\) selects \(\mathbf k_j=\mathbf k\) from the first term, and \(\mathbf k_j=-\mathbf k\) from the second. The lift volume is \(S^3/\rho^3\). The subtracted term is nonnegative **before its minus sign**. Dropping it proves (254). \(\square\)

**PROVED (why the subtraction matters).** The spatially integrated lower bound uses only the tail of a smeared commutator. Weak convergence against spatial tests at fixed scale, on its own, would not estimate an individual integer momentum. In (257) the same integrable domination works as \(S/\rho\) tends to infinity with no upper bound on that ratio.

## 58. Reverse the transition in the thermal trace

**PROVED.** Put \(r=1/m\) in (253) for the shape \((1,0)\). Under the conditions of (254),
\[
        (1-r)\log\frac{M(T;S^3)}{I_{\mathbf k}(T)}
           \le L+\frac{A T}{\rho}+3\log(S/\rho)+C_g.              \tag{258}
\]
Indeed (254) first implies \(I_{\mathbf k}>0\). On the support of \(g\),
\[
        e^{-T E_i}\le e^{A T/\rho} e^{-T E_j},\qquad
        g(\rho(E_j-E_i))\le \|g\|_\infty e^{-\rho(E_i-E_j)} .
\]
Sum the right sides with \(|\Theta_{ji}|^2\), drop the restriction on \(i\), and use Hermiticity and (253) with incoming label \(\mathbf k\). The positive sum is at most \(C_g e^{A T/\rho}\rho^{-8}l_\rho^{-2}M^r I_{\mathbf k}^{1-r}\). Comparing with (254), the anomaly logs cancel. Taking logs gives (258).

**PROVED (a band version).** In (258) one may replace \(I_{\mathbf k}\) by
\[
        I_{\mathbf k}^{\ge a/\rho}(T)
               =\sum_{j:\mathbf k_j=\mathbf k,\,E_j\ge a/\rho}
                                                    e^{-T E_j}.
                                                                    \tag{259}
\]
In fact \(E_j\ge a/\rho\) in (254). For (253) with this extra projection one can use the identical free-complement estimate in (250), now with the spectral projection onto the indicated set. If the endpoint \(a/\rho\) hits an energy, use thresholds tending up to it from below off the finite list in a neighborhood, then take the limit. The estimate is uniform in the projection. This proves the assertion. More generally the outgoing selection may be restricted to the union of the windows \([E_i+a/\rho,E_i+A/\rho]\) over incoming zero-momentum energies. Truncate that union to bounded energies first for the projected upper bound, using finite groups and then increasing the cutoff. For finite unions the endpoint argument applies at both ends.

## 59. Choice of scales

**PROVED.** In (251) take \(d=1/(1+\eta)\), fix \(b_0=1\) and choose \(1<a<A<1+\eta\). Choose \(g\) as above. With a sufficiently large fixed \(C_2\), set
\[
              \rho^{-1}=\max\left\{C_2,\ |p|,\
                                      \big((1+\log S)/T\big)^{1/d}\right\}.
                                                                    \tag{260}
\]
This ensures (251) with a fixed \(C_0\) by (249). Choose \(C_2\) large enough for the uniform conclusions of §§56–58 and \(1-r\) bounded away from zero. In (258), \(r=O(\rho^d/T)\) so the cost of replacing \(A\) there by \(A/(1-r)\) can be made smaller than half the margin to \(1+\eta\). Also \(3\log(1/\rho)/(1-r)\) is at most the remaining margin times \(T/\rho\), on further enlarging \(C_2\). Now (249), (258) and (260) give (247), including the replacement (259) at this scale. \(\square\)

**PROVED (additional consequence).** For each \(\eta>0\) there is \(C_\eta\) such that the list at each \(\mathbf k\) contains an entry of energy in
\[
       [a\max(C_2,|p|),\ (1+\eta)|p|+C_\eta].
\]
At fixed \(S,\mathbf k\) take \(T\to\infty\) in the version (259). Eventually (260) is constant. The normalized negative log heat sums divided by \(T\) converge to their lowest energies by finite heat summability and the existence of a lowest position in each nonempty selected set. This yields the assertion. It is an upper estimate for an excited position. It gives no gap at the bottom.


## 60. From one exact momentum to the cube defect

**PROVED.** On the additional matched field inputs the following is sufficient. On samples as in §52 let \(u\to\infty\) with \(u^2\log S=o(S)\), and put \(R=S/(u\log S)\). At each sample choose just one momentum with \(u|p|\le B_1 R\), where \(B_1\) is any fixed finite number. For sufficiently small fixed \(\epsilon>0\) it suffices that
\[
                \log I_{\mathbf k}(u)+u|p|\le\epsilon R .          \tag{261}
\]
Indeed \(u=o(R)\) and \(\log^j S=o(R)\) for any fixed \(j\), so (247) gives \(\log M(u;S^3)\le (\epsilon+\eta B_1+o(1))R\). Choose first \(\epsilon\), then \(\eta\), sufficiently small. Apply (241), monotonicity of \(p_3\) between samples and (225). As usual (218)–(219) then apply. This uses only one sector per size, with no requirement that it be the same at different sizes. In particular it works for a prescribed nonzero physical momentum approached by integer triples or for any fixed integer triple at times \(S^\alpha,\ 0<\alpha<1/2\).

An omission of low energies as in (259) is allowed with the choices of §59. Next I give a version omitting both low and high energies. Its error allowance will be smaller, since it also removes a tail at the upper end.

## 61. A truncated test in one exact momentum

**PROVED in §§61–62.** Fix a bound \(H_0>1\) on the eventual ratios of consecutive samples, a fixed \(1\le\lambda<3\), \(B_1<\infty\), and any fixed lower energy cutoff \(b_1>0\). Define
\[
    H=H(S)=A_0 S^\lambda,\qquad
    \tau=\left(\frac{S^3}{H\log S}\right)^{1/4},\qquad
    R=\frac{S}{\tau\log S}=\frac{(S H)^{1/4}}{(\log S)^{3/4}} .
\]
Use \(A_0\) sufficiently large in terms of the general area bound when \(\lambda=1\). For \(\lambda>1\) any fixed \(A_0>0\) works. Let \(0<u=u(S)\le\tau,\ u=o(R)\) and \(u\ge1\) eventually. There exist \(\epsilon>0\) and \(a>1\) such that the following test suffices. On each sufficiently large sample in an unbounded increasing sequence with the given ratio bound, for **some** exact triple with \(u|p|\le B_1 R\),
\[
 \boxed{\qquad
     \sum_{\substack{\mathbf k_j=\mathbf k\\
                 \max(b_1,a|p|)\le E_j\le H}}
                          e^{-u(E_j-|p|)}
                        \le \exp(\epsilon R) .
        \qquad}                                                    \tag{262}
\]
Then \(D(s)\to0\) exponentially. Conversely if \(D(s)\to0\), the test holds for all the indicated momenta as soon as \(u\ge C\log S\) with sufficiently large \(C\). The converse constant may depend on the matched data and on \(a\).

For example take \(H=A_0 S,\ u=(\log S)^2\), and a fixed exact triple such as \((1,0,0)\). A sufficient bound on this truncated count is exponential in \(\sqrt S/(\log S)^{3/4}\) with small positive coefficient. It leaves **every state below an arbitrary fixed physical energy uncounted**, even in the chosen sector. The effective inverse temperature of the calculation on the full list will be much larger than \(u\).

**Proof, a change of time and an energy cutoff.** Fix any small \(\epsilon>0\) to be specified. Use §57 with \(d=1/2,\ b_0=1,\ 1<a<A\), with \((A-1)B_1\le\epsilon\). Fix \(C_2\) large enough that \(\rho^{-1}=\max(C_2,|p|)\) is in the uniform range there and \(a C_2\ge b_1\). We claim that for all large samples and **any** \(T\) satisfying
\[
           \tau\le T\le S/2,\qquad
                \log M(T/2;S^3)\le T H/16,                         \tag{263}
\]
one has
\[
                        \log M(T;S^3)\le 3\epsilon R.              \tag{264}
\]
In fact \(\tau\) grows by a positive power up to a logarithm, so (251) holds with fixed \(C_0\) by (249). Both \(\rho^{-1}\) and \(H\) are at most polynomial in \(S\), and \(\rho^{-1}=o(H)\).

Discard the \(E_i>H/2\) terms of (254). They cost \(o(1)\), uniformly in (263). To see this, for each \(i\) the sum of \(|\Theta_{ji}|^2\) in the allowed transfer window is bounded by \(C(1+E_i+\rho^{-1})^C\) by (1975), summing the squared block bounds over unit output intervals. The prefactors are bounded by a polynomial in \(S\) since \(I_{\mathbf0}\ge1\). Use \(e^{-TE_i/4}\) to absorb the polynomial in \(E_i\) alone, a second quarter for \(e^{-TH/8}\), and the last half for \(M(T/2)\). This tends to zero by (263).

For the remaining terms, every output has \(a/\rho\le E_j\le H/2+A/\rho\le H\). Use \(T\ge u\) and
\[
             e^{-T E_i}\le e^{u(A/\rho-|p|)}e^{-u(E_j-|p|)} .
\]
At fixed \(j\) the unweighted sum of \(|\Theta_{ji}|^2\) over these inputs is at most a fixed polynomial in \(1+H\) by Hermiticity and (1975). The summands of (262) cover the outputs. Consequently (254), with at least half its lower bound left, yields
\[
          \log I_{\mathbf0}(T)
             \le C\log S+\epsilon R+u(A/\rho-|p|)
             \le C\log S+2\epsilon R+A C_2 u .
\]
Now \(u=o(R)\), \(\log S=o(R)\). Apply (249) to prove (264). In particular \(u\) need not dominate \(\log S\) for sufficiency. Only a finite sum is required at \(u\).

## 62. Choosing the longer time without any prior smallness

**PROVED.** With \(T\) in the range in (263),
\[
       \log M(T/2;S^3)
         \le C T^2+C(S/T)^3 W(T/2).                              \tag{265}
\]
Indeed use the last estimate of §53 at \(T/2\), with \(\log U(T/2)=O(T^2)\) by (1692). Alternatively integrate the upper bound by the leading exponent on each spatial derivative of \(\log F\), starting at the cube of side \(T/2\).

Define
\[
     B(S)=\sup_{\tau/2\le t\le S/4} (\log t)W(t),\qquad
     T=\min\{S/2,\ K\tau(1+B(S))^{1/4}\}.
\]
Here \(K\ge1\) is a fixed large constant. The interval is nonempty for large \(S\). For \(T=S/2\) the area bound alone gives (263), by choosing \(A_0\) large enough when \(\lambda=1\). Otherwise \(W(T/2)\le C_\lambda B(S)/\log S\) since \(\log(\tau/2)\gtrsim_\lambda\log S\). The second term in (265) divided by \(TH\) is at most \(C_\lambda/K^4\), by the definition of \(\tau\). The first is at most \(C S/H\), small by the same size convention for \(H\). These choices give (263), without any condition on \(B(S)\).

By (241), (264) now gives a constant \(C_3\) independent of \(\epsilon\) for which
\[
              (\log S)W(S)\le C_3\epsilon(1+B(S))^{1/4}            \tag{266}
\]
at the samples. The threshold from which this holds can depend on \(\epsilon,a,C_2\). At any sufficiently large intermediate side \(s\), choose the last sample \(S\le s\). Then \((\log s)W(s)\le 2H_0^4(\log S)W(S)\) by density monotonicity. To see boundedness, take the running supremum of \((\log s)W(s)\) from a fixed large start through any endpoint. It is finite at finite endpoints, and apart from an initial compact interval the last bounds estimate it by \(C_4\epsilon\) times one plus this supremum to the power \(1/4\), i.e. \(C_4\epsilon(1+\sup)^{1/4}\). This excludes unbounded growth. Since \(\tau\to\infty\), the finite limsup \(Y\) satisfies
\[
                           Y\le C_4\epsilon(1+Y)^{1/4}.
\]
Choose \(\epsilon\) so small that \(Y<1/4\), possible since \(y/(1+y)^{1/4}\) is strictly increasing. Integrating this bound with a strict margin proves (225), hence (218)–(219).

For necessity, every summand in (262) is bounded by \(e^{-(1-1/a)u E_j}\). The full count at this time is bounded for \(u\ge C\log S\) by the last estimate in §53, (218), and monotonicity in time. Hence (262) holds eventually. \(\square\)

**PROVED (scope).** For \(u=(\log S)^2\) and \(H=A_0 S\), the condition that the log of one count with the indicated omissions, using \(\log(1+\text{count})\), is \(o(\sqrt S/(\log S)^{3/4})\) on bounded-ratio samples is equivalent to \(D\to0\) on these additional field hypotheses. For a fixed triple the lower endpoint can be chosen as just \(b_1\) eventually. This is a conclusion about the full three-temperature expression, not just the presence of an excitation in a single probe. There is still no upper bound of this strength proved here for the actual matched gauge measure.


## 63. A sharper one-cube criterion

**PROVED in §§63–68.** Return to the thermal inputs alone, including translations and (1667). For each \(b>8/5\) there is a constant \(c_b>0\) for which a **single** sufficiently large \(s\) with
\[
      \boxed{\qquad
             D(s)\,R_s^5\,\log^b(2R_s)\le c_b
             \quad\Longrightarrow\quad D(s')\to0 .
             \qquad}                                               \tag{267}
\]
Here \(R_s=F(s/8;s^3)^2/F(s/4;s^3)\). This gives exponent five with a logarithmic cost in place of every fixed exponent strictly above five in §10. The first implication in (218)–(219) can again be used after (267).

The relevant small parameter in one growth step will be the variance of the low energies divided by \(d\mu^2\), where \(\mu\) is a physical cutoff in the current units and \(d=n\mu\) its size in units of a side \(n\). If this small parameter is at most \(e^{-L}\), the fractional loss of \(\mu\) in enlarging one side by \(q\) will have leading upper bound \(2\log q/L\). Controlling this coefficient, including the loss in counting levels, matters.

There are three modifications to §10.

1. Propagate divisibility of all three momentum labels by one fixed large integer \(q\). There is no need to follow a missing energy interval through collisions. Use the shift along the growing direction first, and then that shift **with** each of the two other shifts.
2. Spend two moments per node for a narrow band, and keep track of the precise amplification \( (Cq)^{2l}\) for \(l\) nodes in extrapolation.
3. In transferring the count use a polynomial which can **exceed** one on the new list. On the old list its excess is tiny by high-order contact in the narrow band and exact contact on the outliers. This puts the new cutoff almost as high as the exponent in the extrapolated error.

### 63.1. A moment estimate with the size dependence displayed

**PROVED.** Suppose two finite positive measures on \([0,1]\), one supported on at most \(l\ge1\) nodes, differ by at most \(\epsilon\) in moments \(0,\ldots,2l\). For any \(q\ge2\) and real \(2l\le u\le 4ql\), their integrals of \(w^u\) differ by at most
\[
                             (Cq)^{2l}\epsilon                     \tag{268}
\]
with numerical \(C\). Pad the nodes to \(l\) if necessary. Interpolate \(w^u\) at the nodes twice each, with higher multiplicity at repeated nodes. In Newton form the coefficient at order \(j<2l\) has absolute value at most \(\binom{u}{j}\) by the derivative bound divided by \(j!\), and the corresponding node product has coefficient norm at most \(2^j\). The absolute error is at most \(\binom{u}{2l}\) times the product of all the squared node differences. These are the ordinary divided-difference and remainder formulas, following by applying Rolle's theorem with the prescribed zeros counted with multiplicity. The squared product vanishes on the atomic measure, so its integral on the other one is at most \(2^{2l}\epsilon\). Sum these costs using \(\binom{u}{j}\le u^j/j!\) and \((2l)!\ge(2l/\exp(1))^{2l}\) to prove (268). This proof only needs the measures to be finite, even when their masses are very large.

**PROVED (positive quadrature).** For a positive finite atomic measure on an interval, matching through degree \(2l-1\) is possible on at most \(l\) nodes of the interval with positive weights. If there are more than \(l\) support points, project \(x^l\) orthogonally off degrees below \(l\). Its monic remainder has \(l\) simple interior roots, since otherwise multiplying by the factors at the interior sign changes gives a polynomial product of constant sign with nonzero integral, against orthogonality. Interpolate at the roots for degrees below \(l\) and integrate, defining the weights. Division by the monic polynomial gives exactness through degree \(2l-1\), by orthogonality of the quotient to the monic polynomial. The weights are positive by testing squares of the Lagrange polynomials. With at most \(l\) nodes one keeps the measure. This proof is independent of the quadrature in §10.

## 64. An enlargement that preserves the momentum condition

**PROVED in §§64–66 (step estimates).** Fix a large integer \(q\), and set \(B=8q\). Work in the units of the initial cube. Begin a cycle on \([n,Bn]^3\). Enlarge one upper spatial endpoint \(Bn\) at a time to \(qBn\), then restrict to \([qn,Bqn]^3\). Suppress the two unchanged lengths in \(Z(h;y)=e^{h k(y)}M(h;y)\) of §8.3. Write \(r\ge2,\ \ell=\log(2r)\), and for each section let \(\mathcal L\) be the list with \(E_i\le\mu\). On the old box assume
\[
 \begin{split}
  |\mathcal L|&\le r,\qquad
   \mathbf k_i\in q\mathbb Z^3\quad(i\in\mathcal L),\\
  {\cal V}(\mathcal L)&=\min_\theta\sum_{\mathcal L}(E_i-\theta)^2
                       \le e^{-L}d\mu^2,\qquad d=n\mu .             \tag{269}
 \end{split}
\]
The old box includes any endpoints already enlarged in this cycle. Use
\[
        \ell/d\le c_q,\qquad L_0(q)\le L\le C_0\ell,\qquad
        0<\mu\le C_0\ell .                                         \tag{270}
\]
Throughout, \(C_0\) is a sufficiently large fixed numerical constant. Constants can depend on it and on a fixed small \(0<\sigma<1/4\) to be used below. Constants subscripted by \(q\) may depend on \(q\) as well. We can decrease \(c_q\), increase \(L_0(q)\), and take \(r\) sufficiently large. We will also use the past bound
\[
                    \log U(t)\le C_q\ell\qquad (1\le t\le n).       \tag{271}
\]
Its induction with a fixed constant is given in §67. It is enough in the step to have this bound at \(t=n\) and at the earlier time used next.

**PROVED (tail allowance).** Put \(a_d=(\ell/d)^{1/4}\). At every old section and every \(t\ge n\),
\[
             \sum_{E_i>\mu} e^{-tE_i}
                     \le \exp[-t\mu+C_q d a_d] .                  \tag{272}
\]
Indeed \(t_0=n a_d\) lies in \([1,n]\) when \(n\) starts sufficiently large, by (270). Density monotonicity gives
\(\log M(t_0)\le (qBn/t_0)^3\log U(t_0)\le C_q d a_d\).
Use the cutoff on the remaining time. The identical calculation works on the enlarged box for any cutoff \(\le\mu\), with that cutoff in the negative term on the right. Moreover \(n k(n)\le C_q\ell\) by (271) and monotonicity. These bounds also work when a spatial side is \(h\) or \(q h\), \(n\le h\le2n\).

**PROVED (comparison).** For \(Bn\le z\le qBn,\ n\le h\le2n\),
\[
  \left| Z(h;z)-Z(qh;z/q)\right|
       \le \exp[-h\mu(1-\alpha)],\qquad
  \alpha=\frac{2(1+\sigma)\log(C q)}{L}+C_q a_d,                   \tag{273}
\]
where \(C\) is a numerical constant. For clarity one can use separate larger constants \(C_q\) in successive estimates.

First take \(Bn/2\le y\le Bn\). As in §8.3 use the shift by \(1/q\) along \(y\), which crosses to time \(y/q\) on the section of length \(q h\), with reciprocal shift \(1/q\). Since \(y/q\ge4n\), the old divisibilities and (272) compare \(Z(h;y)\) and \(Z(y/q;qh)\) to error \(\exp[-h\mu+C_q d a_d]\). Truncate the latter to \(\mathcal L\) at the same cost. Multiply the two functions by \(e^{-y k(n)}\). The resulting rates in \(y\) are nonpositive, by crossing the first and using decrease of \(k\).

In the truncated list on \(qh\), let \(\theta\) minimize the sum in (269). Choose \(0<\sigma'<1\) small enough that \((1+\sigma/2)(1-\sigma')>1\). Put
\[
        w=e^{-(1-\sigma')L/2},\qquad
        l_0=\left\lceil(1+\sigma/2)h\mu/L\right\rceil .
\]
Keep the at most \(d e^{-\sigma' L}\) entries outside \(|E_i-\theta|\le w\mu\) as individual atoms. Apply §63.1 with \(l_0\) nodes to the rest, matching through degree \(2l_0-1\). On \(Bn/2\le y\le qBn\) the absolute replacement cost is bounded by
\[
       2r\,\frac{(B d w)^{2l_0}}{(2l_0)!}
                           \le \exp[-h\mu] .                      \tag{274}
\]
Indeed \(y/q\le Bn\) and the other factors in this normalized series are at most one. The log of the bound on the left is at most
\(\ell-l_0[(1-\sigma')L-2\log(C B L)]\).
This proves (274) by (270), choosing \(L_0(q)\) large and \(c_q\) small. The combined number of nodes \(l\) is at most \((1+\sigma) h\mu/L\), since \(L\le C_0\ell,\ d/\ell\) can be made arbitrarily large and \(L e^{-\sigma' L}\to0\).

Use \(2l\) equal steps from \(Bn/2\) to \(Bn\), absorbing the first value's time into the two measures, with bases the exponentials over one step. The powers at \(z\) are between \(2l\) and \(4ql\). Apply (268), undo (274), restore the truncated tail at \(z/q\), then remove the common factor which costs \(\exp(C_q\ell)\). Crossing \(Z(z/q;qh)=Z(qh;z/q)\) gives (273).

**PROVED (all three components).** Let \(\delta>0\) be a further loss with \(\delta\ge C_q a_d\) for a sufficiently large constant, and \(\alpha+\delta<1/2\). Put
\[
                       \mu'=(1-\alpha-\delta)\mu .
\]
Then all positions of energy \(\le\mu'\) on the enlarged box have labels in \(q\mathbb Z^3\). Indeed in the exact shift identity on \(z\) use the three shift vectors with numerators
\[
                    (1,0,0),\quad(1,1,0),\quad(1,0,1)
\]
over \(q\), listing the growing direction first. The same three numerators occur on the crossed section \(q h\), up to harmless sign convention, since \(q\) periods give the pure new axis and a single period closes the new time. By (272) and the old divisibility the shifted sums there differ from the ordinary one by at most \(\exp[-4d+C_q d a_d]\). By (273) all three nonnegative losses on \(z\) at \(h=n\) are at most \(2\exp[-d(1-\alpha)]\) for the indicated smallness choices. One failing label at energy \(\le\mu'\) contributes at least \((1-\cos(2\pi/q))e^{-n\mu'}\) to one of them, which exceeds that bound. This proves divisibility on new sections, and the old ones are immediate. No separation net or estimate on the number of energy crossings is needed.


## 65. Majorizing the count very close to the cutoff

**PROVED (polynomial estimate).** Fix \(z\) as in (273) and \(v=z/q\) in the old range. Set
\[
 \begin{gathered}
   b_0=\max(k(z),q k(v)),\quad
   \gamma'=(b_0-k(z))/\mu,\quad \gamma=(b_0-q k(v))/\mu,\\
   M=\lceil d\rceil,\quad \beta=d/M,\quad
   u_i=\exp[-\beta(E_i(z)/\mu+\gamma')],\qquad
   v_i=\exp[-\beta(q E_i(v)/\mu+\gamma)] .
 \end{gathered}
\]
Thus \(1/2\le\beta\le1,\ 0\le\gamma,\gamma'\le C_q\ell/d\). From (273) with \(h=n j/M\), on multiplying by \(e^{-h b_0}\),
\[
 \left|\sum_i u_i^j-\sum_{i\in\mathcal L(v)}v_i^j\right|
        \le 2 e^{-(1-\alpha)d}\qquad (M\le j\le 2M).             \tag{275}
\]
For the old truncation use (272) at time \(q h\).

For any \(1/2\le t\le1\) and fixed large \(J\) there is a real polynomial \(P\) supported on powers from \(M\) through \(M+d/3\) such that
\[
 \begin{split}
       P(w)&\ge1 &&(w_0\le w\le1),\qquad w_0=e^{-\beta t},\\
   0\le P(w)&\le1 &&(0\le w\le w_0),\\
       P(v_i)&\le1+e^{-J\ell} &&(i\in\mathcal L(v)),\\
  \log\|P\|_1&\le t d+C_J d/L+C_{q,J}d a_d .
 \end{split}                                                       \tag{276}
\]
Crucially, the coefficient of \(d/L\) can be taken independent of \(q\). As before thresholds in (270) can depend on \(q,J\).

**Proof.** Write \(x_i=qE_i(v)/\mu+\gamma\) on the old low list, \(x=q\theta/\mu+\gamma\) for its mean, and use the width \(w_*=e^{-L/4}\) in the \(x_i\)'s. There are at most \(q^2 d e^{-L/2}\le d/L^3\) outliers \(|x_i-x|>w_*\) by (269). Write
\[
       s=(t-x)_+,\qquad c=e^{-\beta\min(t,x)},\qquad
       m=2\left\lceil C_* d(s+1/L+\ell/d)/L\right\rceil ,
\]
where \(C_*\) is a large constant depending only on \(J,C_0\). Interpolate \(w^{-M}\) by the polynomial \(P_0\) using the following multiset of nodes:

* one at \(w_0\),
* \(m\) at \(c\),
* two at each outlying \(v_i>w_0\).

Coincidences add multiplicities. If \(N\) is the total multiplicity, the degree is \(\le N-1\) and \(N\le d/3\) by (270). Put \(P(w)=w^M P_0(w)\). The sign of the order-\(N\) interpolation remainder for \(w^{-M}\) is the sign of \((-1)^N(w-w_0)\) away from the nodes on the positive axis, by Rolle's theorem and the even multiplicities of the other factors. Since \(N\) is odd this gives the first line and the upper bound of the second. For \(0<w<w_0\) the Newton terms for \(P_0\) are nonnegative. Indeed each divided difference has sign \((-1)^j\) at order \(j\), and all node differences there are negative. Continuity at zero completes the sign check.

We give the coefficient and contact bounds in some detail. Use the positively oriented rectangular contour with real parts \(w_0-L^{-2}\) and 2 and imaginary parts \(\pm1\). On it \(|\zeta^{-M}|\le\exp(td+C d/L^2)\), since \(w_0\ge e^{-1}\). All node distances are at least \(L^{-2}\). For node \(c\) the distance is at least \(c_1(s+L^{-2})\) for numerical \(c_1>0\), by the mean value theorem. Each Newton coefficient is the contour integral divided by \(2\pi i\) of \(\zeta^{-M}\) divided by the product of the corresponding initial node factors. This follows by the partial fraction identity for divided differences, or by expanding the Cauchy kernel successively about the nodes, which also covers repetitions. Each node product in the Newton basis costs at most \(2^N\) in coefficient norm. Consequently
\[
  \log\|P\|_1\le t d+B_*,\quad
  B_*= C\{d/L^2+\log(2dL)+(1+d/L^3)\log L
                 +m\log(C/(s+L^{-2}))\}.                          \tag{277}
\]
Constants in \(B_*\) are numerical, chosen large enough also for the following remainder. For a nonoutlier \(v_i\ge w_0\), use the Cauchy remainder with all node factors in the denominator and one further factor \(\zeta-v_i\). On evaluation, the product of the real node differences in the numerator has modulus at most \(w_*^m\), since \(|v_i-c|\le w_*\). Indeed clipping \(x\) to \(t\) cannot increase the distance in the \(x\) coordinate to \(x_i\le t\). Hence
\[
              |1-P(v_i)|
                \le \exp\{d(s+w_*)+B_*-m L/4\}.                  \tag{278}
\]
The bound includes collisions by continuity.

For the contact estimate, the term \(C m\log(C/(s+L^{-2}))\) in \(B_*\) is at most \(mL/16\) by increasing \(L_0\). The other terms are at most \(C(d/L+\ell)\). Here for \(\log(2dL)\) one can use \(L\le C_0\ell\) and \(\log(d/\ell)\le C\sqrt{d/\ell}\le C'(d/L+\ell)\). Since \(w_*\le1/L\), the chosen \(m\) with \(C_*\) sufficiently large gives (278) at most \(e^{-J\ell}\). All outliers above \(w_0\) were interpolated, and below \(w_0\) the sign estimate suffices.

For the coefficient bound use (277) again, now with
\[
       (s+1/L)\log(C/(s+L^{-2}))\le C'
                    \qquad(0\le s\le1).
\]
Indeed \(s\log(C/s)\) is bounded and \((\log L)/L\) is bounded. The part due to \(\ell/d\) in \(m\) costs \(O_J(\ell)\), and the ceiling adds \(O(\log L)\). Thus \(B_*\le C_J d/L+C_J\ell\), sufficient for (276). This explains the choice of multiplicity depending on \(s\). A uniform high multiplicity all the way to the cutoff would cost an extra \(\log L\) in this bound. \(\square\)

## 66. Transferring the count and the variance

**PROVED.** Fix \(J=40\), increasing it if necessary by a numerical amount. In (273)–(275) use
\[
        \delta=C'_\sigma/L+C'_q a_d,\qquad
        t=1-\alpha-\delta/2 .                                     \tag{279}
\]
The constants can be taken large enough for the following estimates, with the first independent of \(q\). As usual make \(\alpha+\delta<1/2\) by the thresholds in (270). Every new \(E_i(z)\le\mu'\) has \(u_i\ge w_0\), since \(\gamma'\le\delta/2\). By (276) the log coefficient cost is at most \((1-\alpha)d-\delta d/4\), allowing slack by increasing the constants. Applying \(P\) to (275) gives
\[
       |\mathcal L'(z)|\le r(1+e^{-J\ell})+2e^{-\delta d/4}<r+1 ,
\]
where \(\mathcal L'\) uses the cutoff \(\mu'\). Integrality proves the count bound.

For the variance let \(w_c=\exp(-\beta x)\) at the **unclipped** old mean \(x\) in §65. Use the polynomial
\[
     Q(w)=\frac1\beta\sum_{j=1}^{m'}\frac{(1-w)^j-(1-w_c)^j}{j},
                  \qquad m'=\lceil C_q\log L\rceil .
\]
All old nodes in (275), their center \(w_c\), and all new nodes in \(\mathcal L'\) lie in \([e^{-q-2},1]\). On this interval the derivative of the truncated logarithm differs in relative value from that of the full logarithm by \((1-w)^{m'}\le L^{-2}\), with the same sign. Therefore
\[
 \begin{split}
     |Q(v_i)|&\le q|E_i(v)-\theta|/\mu ,\\
     |Q(u_i)|&\ge (1-L^{-2})|E_i(z)/\mu+\gamma'-x|
                                       \qquad(i\in\mathcal L') .
 \end{split}
\]
The log coefficient cost of \(Q^2\) is \(O_q(1+\log L)\), absorbable in the slack by (270) and \(\delta d\ge C'_q\ell\). Its degree is at most \(d/3\). Test \(P Q^2\) in (275). Minimizing on the new side and using the old mean comparison gives
\[
          {\cal V}(\mathcal L'(z))
             \le (1+C/L^2)q^2{\cal V}(\mathcal L(v))
                                    + C\mu^2 e^{-20\ell}.          \tag{280}
\]
Indeed the old multiplicative overestimate \(e^{-J\ell}\) is \(O(L^{-2})\), and the additive error can be made smaller than \(e^{-20\ell}\) by \(C'_q\). As before the spatial volumes are in ratio exactly \(q\). On unchanged sections the count, label condition and unnormalized variance pass by taking a subset. This completes the step with
\[
    \mu'=\mu\left[1-\frac{b_q}{L}-C_q a_d\right],
       \qquad b_q=2(1+\sigma)\log(C q)+C'_\sigma.                  \tag{281}
\]
Constants \(C,C'_\sigma\) here are independent of \(q\). All requirements on the coefficient costs can be met by first fixing these constants, then \(q\), then the constants denoted by \(C_q\), and finally the thresholds. Only an upper bound for the fractional loss is needed, so it is harmless to decrease \(\mu'\) accordingly.


## 67. Iterating up to \(d\) of order \(r\)

**PROVED (past bounds and the handoff).** Suppose first a cycle starts at \(n\) with (271) and the parameters of §64. If each of its three cutoffs is at least half the preceding one and the new counts are \(\le r\), then
\[
                         M(qn/2;(qn)^3)\le r+1 .
\]
Indeed use the final cutoff, at least \(\mu/8\) for the initial \(\mu\), and the argument of (272) based solely on the *previous* (271). Now (241) implies \(\log U(qn)\le C\ell\) for a numerical \(C\). Maintain this bound at cycle starts, and for \(n\le t\le qn\) use \(\log U(t)\le q^4\log U(n)\) by density monotonicity. Thus (271) can use a fixed constant throughout, chosen before the smallness threshold on \(\ell/d\).

There exists a constant \(K_q\) such that, if a cycle starts with the first line of (269), (271), \(0<\mu\le C_0\ell\), and \(d\ge K_q r\), then the iteration continues forever without any variance input. For this assertion take \(q>8\), arbitrarily large and prime. Here are details. In (273) use all the \(\le r\) old nodes, without compression. The cost in (268) is \(\exp(2r\log(C q))\). The old tails still obey (272), so one can take \(\alpha=1/8\) by increasing \(K_q\). Take the new cutoff to be \(\mu/2\) at each step. The three shifts in §64 prove the divisibility. Use the comparison (275) with \(t=2/3\) in the polynomial construction. Interpolate at \(w_0\) once, and twice at **all** old nodes above \(w_0\). The same signs give the majorization of the new count and old sum \(\le r\), since \(\gamma'\) is small. In the coefficient proof one can take a small fixed distance from \(w_0\) on the left, so that the bound is \(\exp(3d/4+C r)\). This is possible uniformly for \(1/2\le\beta\le1\) since \(w_0\ge e^{-1}\) and the starting exponent is \(2d/3\). The degree of the interpolating part is at most \(2r\le M\). Thus the new count is \(\le r\) by (275) and integrality. Take \(K_q\) large enough to allow the two intermediate decreases of \(d\) by factors of two. After a cycle \(d\) increases by \(q/8>1\) and (271) continues by the preceding paragraph. This proves indefinite continuation.

For the one representative to which these steps are applied, \(r\) is now fixed. Hence \(W\le C_q\ell\) on a tail, while \(n m_1(n)\to\infty\) on the cycle starts, with \(m_1\) the minimum in residue \(1\bmod q\) in §49. Returning to physical lengths changes neither product. Apply (232) at ratio bound \(q\). This proves \(D\to0\) after the handoff.

**PROVED (choice of parameters before the handoff).** Fix
\[
                        6/5<\xi<1+b/8 .
\]
First take \(\sigma>0\) sufficiently small and then \(q\) a sufficiently large fixed prime that
\[
            \frac{3 b_q}{(5-\sigma)\log q}<\xi ,                  \tag{282}
\]
possible by (281). In particular take \(q>8\). Use fixed \(C_0\) sufficiently large for (270), for example any sufficiently large constant depending on \(\xi\). Take a large fixed \(n_0\) and a small fixed \(c_*>0\), with initial cutoff \(\mu_0=c_*\ell\). The choice \(c_*\) is made before \(n_0\). Set \(n_j=n_0 q^j\), and choose \(N\) the first index with
\[
            n_N\ge K r\ell^{\,\xi-1},\qquad
            L_j=L_*+(5-\sigma)\log(n_N/n_j) \quad(0\le j<N) .      \tag{283}
\]
Here \(K\) is a fixed sufficiently large multiplier to be chosen. \(L_*\) is sufficiently large for the thresholds of §64. In each cycle at \(n_j\) use (281) three times with \(L=L_j\) and the current \(d\).

For clarity the recursion for cutoff numbers can be made independently of the proof of the variance condition. Start \(n_0\) so large that \(d_0/\ell=n_0 c_*\) suffices also after division by four for (270) and for \(C_q a_d\) to be small. Then every step retains at least half the cutoff, by the choices of \(L_*\) and \(n_0\). Thus the \(d\)'s at cycle starts grow at least geometrically with factor \(q/8\). The sum of all \(a_d\)'s is bounded by a constant independent of \(N,K,r\). Also \(\sum_{j<N} L_j^{-2}\) is bounded independently of them. Using \(\log(1-x)\ge-x-C x^2\) for \(0\le x\le1/2\), the log of the cumulative loss of cutoff through \(j\) complete cycles is at most
\[
         C+3 b_q\sum_{i<j} L_i^{-1}
              \le C'+\frac{3 b_q}{(5-\sigma)\log q}
                                    \log\left(\frac{1+N}{1+N-j}\right).
\]
The sum bound follows by integral comparison, with a bounded endpoint correction. Consequently at each cycle start, including \(j=N\), and up to constant factors inside a cycle,
\[
        \mu\ \ge\ c\,\ell\left(\frac{1+N-j}{1+N}\right)^\xi .       \tag{284}
\]
For each fixed \(K\), eventually \(1+N\le C_q\ell\) with the same constant independent of \(K\), by (283). The same observation gives \(L_j\le C_0\ell\). Thus \(n_N\mu_N\ge c' K r\), with \(c'>0\) independent of \(K\). Fix \(K\) sufficiently large for the handoff.

## 68. Initial conditions and closure of (267)

**PROVED.** Work in the units of the tested side \(s\), take \(r\) from (3) and write \(\Delta=D(s)\). For arbitrarily large \(r\), (267)'s hypothesis implies
\[
                         \Delta\le C_b r^{-5}\ell^{-b}             \tag{285}
\]
since \(R_s\ge r/2\). The cases of zero defect or \(r\) below any required fixed threshold follow from (10) by decreasing \(c_b\), as in §10.2. Start the argument of §67 on \([n_0,Bn_0]^3\), with \(n_0,B\) fixed. The results (15)–(16) and §6 give the first \(r\) stationary positions at energies \(\le C\sqrt\Delta\) in the present units, with centered variance \(\le C\Delta\). The next energy is at least \(\log(1/\Delta)-C\) by the earlier-time tail. Thus the low group is precisely these \(r\) positions, choosing \(c_*\) small. The constants for this fixed box do not affect that choice, since \(r\) can be taken sufficiently large after fixing \(n_0\). Also \(\log U(t)\le C\ell\) for \(1\le t\le n_0\) with a numerical \(C\) for all sufficiently large \(r\). Indeed (15)–(16) give a bound by \((r+1)\exp(C_{n_0}\sqrt\Delta)\) for \(U(t)\) there, including removal of the centering. This starts (271).

It remains to justify the successive variance hypotheses without assuming later small defects. At any step divide (280) by the square of the spatial volume. Since \(z=qv\), and on unchanged sections we only delete entries, the new supremum of this ratio is at most
\[
          (1+C/L_j^2)\text{ times its old supremum }
                             + C\ell^2 e^{-20\ell}.
\]
Restrictions to smaller boxes do not increase it. Through (283) the product of the multipliers is bounded, and \(N=O(\ell)\). Thus as long as the steps have applied the ratio is at most \(C r^{-5}\ell^{-b}\), by (285), even including the additive errors. At \(n_j\) the volume is at most \(C_q n_j^3\). It follows that on the required box, before any one of its steps,
\[
 \begin{split}
     \frac{{\cal V}(\mathcal L)}{d\mu^2}
        &\le C r^{-5}\ell^{-b}n_j^5/\mu^3\\
        &\le C_K \ell^{-b+8(\xi-1)} (n_j/n_N)^5
          \le e^{-L_j}.
 \end{split}                                                       \tag{286}
\]
The second line uses \(n_N<q K r\ell^{\xi-1}\) and (284) even with \(1+N-j\) replaced by 1. For the final bound the exponent of \(\ell\) is strictly negative by the choice of \(\xi\), and (283) uses \(5-\sigma\) in place of 5. This proves the required condition by induction. The other hypotheses pass by §§64–67. The handoff now proves (267). \(\square\)

**PROVED (negative direction of this estimate).** If the cube test fails to hold eventually with its specified positive tolerance, (267) rules out every sufficiently late side with that small product. In fact on a sequence of such a failing representative where \(D(s)\to0\), one must have \(R_s\to\infty\) by (10), and then \(R_s^5\log^b(2R_s)D(s)\to\infty\) for **each** \(b>8/5\), by applying (267) with a slightly smaller \(b\). This is still a rank-dependent one-side criterion.


## 69. A gain from a second momentum in the additive limit

**PROVED in §§69–70.** Return to the possible obstruction in (116), (128) and §§32–34. All statements here concern that limit. They need (55), (57)–(59), including the same interpretation in each choice of axis, and (149), (152), (155). For fixed remaining side \(C\) put
\[
 P(t;C)=\tfrac12[D_2(t,C)-t^2D_1(C)]
             =\lim_{B\to\infty} B^{-2} H(t;B,C) .
                                                                    \tag{287}
\]
This is nonnegative and \(t^2 P(t;C)\) is nonincreasing by (152). The stronger order bound is
\[
           P(T;C)\le K (t/T)^3 P(t;C)\qquad(T\ge t>0),              \tag{288}
\]
with \(K\) independent of all three lengths. The mechanism is a bound on the **density in one continuous momentum**, obtained by crossing a displacement of fixed physical length. A useful point in this argument is that a zero label in the first long direction gives no residual moving mass in a second direction kept finite.

### 69.1. Separating the zero label before the second opening

**PROVED.** Take the spatial sides \(Y,B,C\), and call the first two integer labels \(k,l\). They are read on the same occurrence. For fixed \(t,B,C>0\),
\[
      \lim_{Y\to\infty}Y^{-2}\sum_{k=0,\ l\ne0} e^{-t\lambda}=0 .
                                                                    \tag{289}
\]
Indeed, by time exchange in (116), (149) and (152),
\[
 S_Y(t)=Y^{-2}\left[\Phi(t;Y,B,C)-\sum_{k\ne0}e^{-t\lambda}\right]
                 \ \longrightarrow\ t^2 D_2(B,C)/2 .
\]
For a fixed step \(h>0\), the negative third forward difference of \(S_Y\) is
\[
        Y^{-2}\sum_{k=0} e^{-t\lambda}(1-e^{-h\lambda})^3 .
\]
All polynomial and subtraction terms vanish, and the low series is summable by the square bound in (116). The limit of this nonnegative sum is zero. On \(l\ne0\), (57) gives \(\lambda\ge 1/(C_{\rm m}B)\), with \(C_{\rm m}\) the momentum constant. This proves (289).

### 69.2. Displacement in the second long direction

**PROVED.** With \(C\) fixed define
\[
 A_{Y,B}(t,w)=(YB)^{-2}\sum_{k\ne0} e^{-t\lambda}
                                         e^{2\pi i l w/B}.
\]
The order of limits below is first \(Y\to\infty\), then \(B\to\infty\). We have \(A_{Y,B}(t,0)\to P(t;C)\) in that order. For \(w\ne0\),
\[
 \limsup_B\limsup_Y |A_{Y,B}(t,w)|
        \le \min\{P(t;C),(t/w)^2 P(|w|;C)\}.                       \tag{290}
\]
In particular the right side, as a function of \(w\), has integral at most \(4tP(t;C)\), by monotonicity on \(|w|\ge t\).

**Proof.** The first bound follows by absolute values. By conjugation use \(w>0\). Choose positive integers \(q=q(B)\) with \(q=B/w+O(1)\). Replacing \(w\) by \(w'=B/q\) costs at most
\[
          K |w-w'|\,t^{-1} A_{Y,B}(t/2,0)
\]
by (57), which is negligible in the indicated limits. For fixed \(B,q\), (289) gives the shifted trace divided by \((YB)^2\) as
\[
        \frac{t^2 D_2(B,C)}{2 B^2}+A_{Y,B}(t,w')+o_Y(1).
\]
Use (59) on the \(B\) axis with numerator 1. The crossed time is \(w'\), the crossed side \(qt\), and the label in the long side \(Y\) is again available. Applying (289) in this reading gives the same normalized trace as
\[
      \frac{(w')^2 D_2(qt,C)}{2B^2}
        +\left(\frac{qt}{B}\right)^2 A_{Y,qt}(w',t)+o_Y(1).
\]
The first terms tend to the same \(t^2D_1(C)/2\) as \(B\to\infty\). Bound the absolute value of the last \(A\) by \(A_{Y,qt}(w',0)\). The iterated limit of this majorant is \(P(w;C)\). In detail, to justify varying \(w'\) use \(|w'-w| K_w A_{Y,qt}(w/2,0)\) for the change of time for \(w'\) sufficiently close to \(w\), by differentiating the exponentials. This proves (290), with no joint convergence of shifted spectra assumed. \(\square\)


## 70. Integrating the momentum bound

**PROVED.** For \(a>0\), insert the weight \(e^{-a|l|/B}\) in \(A_{Y,B}(t,0)\). The resulting nonnegative sum satisfies
\[
 \limsup_B\limsup_Y (YB)^{-2}\!
       \sum_{k\ne0}e^{-t\lambda-a|l|/B}
                  \ \le\ (8t/a)P(t;C).                            \tag{291}
\]
In fact integrate \(A_{Y,B}(t,w)\) against \(2a/(a^2+4\pi^2w^2)\,dw\). This is the elementary Fourier pair obtained by integrating \(e^{-a|x|}\) separately on the two half-lines and using Fourier inversion. Its density is at most \(2/a\). For the two limit passages use absolute values and the integral upper limit inequality with the bound \(A_{Y,B}(t,0)\) independent of \(w\), first bounded on a \(Y\) tail at each \(B\), then with its \(Y\) limit bounded on a \(B\) tail. Equivalently use sequences realizing the upper limits and dominated reverse Fatou. Equation (290) proves the estimate.

Take \(T\ge 2t\), \(c=T/(2t)\), and compare the two sections with first side \(cY,Y\), keeping \(B,C\) unchanged. Order (55) within joint labels with \(k\ne0\) holds by the same local continuation used at the end of §11.3, since the first label alone keeps energies away from zero. At the longer side the first half of the time \(T\) therefore costs at least \(t\lambda(Y,B,C)\) in the heat exponent, and the second at least \(T |l|/(2 C_{\rm m}B)\) by (57). Thus
\[
 A_{cY,B}(T,0)
       \le c^{-2}(YB)^{-2}\sum_{k\ne0}
                e^{-t\lambda(Y,B,C)-T|l|/(2 C_{\rm m}B)} .
\]
Apply (291). The factor \(c^{-2}\) from the first opening and the factor \(O(t/T)\) from the second momentum give (288). For \(t\le T\le 2t\) enlarge the constant using (152).

**PROVED (consequence).** Uniformly for \(T\ge C>0\), with \(K'\) allowed to depend on (128),
\[
 \begin{split}
     0\le D_2(T,C)-T^2 D_1(C)&\le K'/(C T^3),\\
     0\le H(T;T,C)&\le K'/(CT),\\
     0\le Q(T,T,C)-T^4D_1(C)&\le K'/(CT).                           \tag{292}
 \end{split}
\]
Indeed \(P(C;C)\le D_2(C,C)/2\le Q(C,C,C)/(2C^2)=O(C^{-4})\). This and (288) prove the first estimate. For the second use the exact identity
\[
       H(t;B,C)-H(B;t,C)=B^2P(t;C)-t^2P(B;C)
\]
from symmetry and (149). For \(B\ge t\), \(H(B;t,C)\le H(t;t,C)\) and \(H(B;B,C)\le (t/B)^2 H(t;B,C)\) by (152). Hence
\[
          B^2 H(B;B,C)\le t^2 H(t;t,C)+B^2 t^2 P(t;C).
\]
Take successive doublings from \(C\) to \(T\), allowing a final ratio in \([1,2]\). The initial left quantity at \(C\) is bounded by (128), and the additions are \(O(t/C)\), with sum \(O(T/C)\). This proves the second estimate, and the third follows by (149).

**ARGUED (remaining issue).** The \(D_1\) term drops out of the shift estimate (290). In particular, decay of the errors in (292) does not by itself imply decay of \(T^4D_1(C)\) as \(T\) increases at fixed \(C\). No conclusion that \(D_1\) vanishes has been used here.


## 71. A power improvement for a pressure test on the actual cube sums

**PROVED in §§71–75 on the ordinary matched inputs.** Write
\[
       \Pi(s)=s^4p_1(s),\qquad B(s)=s^4p_2(s,s),
       \qquad W(s)=s^4p_3(s,s,s).
\]
For every \(0<b<1\) there is an absolute \(\eta_b>0\) for which
\[
 \boxed{\quad
      \int^\infty\Pi(s)^b\,\frac{ds}{s}<\infty,\qquad
      \int^\infty B(s)^{1+\eta_b}\,\frac{ds}{s}<\infty
                         \quad\Longrightarrow\quad D(s)\to0 .
       \quad}                                                     \tag{293}
\]
Equivalently one can use \(W\) in the second integral. In particular for some absolute \(\alpha<1\), a sufficient pair is
\[
        \Pi(s)=O((\log s)^{-2}),\qquad
           B(s)=O((\log s)^{-\alpha}) .                            \tag{294}
\]
The first condition in (294) can instead be any \(O((\log s)^{-1-\delta})\) with fixed \(\delta>0\), allowing dependence of \(\alpha<1\) on \(\delta\). One can test both integrals in (293) by ordinary dyadic sums. This follows from monotonicity of the densities, or from the comparison with adjacent samples in §75. No decay rate in (293) is assumed already known for SU(2).

**CITED (ideas and inputs, unrefereed).** The proof develops the angular method of src/build.md lines 32877–32991 and 33080–33146, in particular the use of two different roundings on the same displaced trace. See also lines 33150–33204 for a qualitative first-change argument about log growth, and 34500–34516 for a distinct one-pressure test for a local gap conclusion. Here the required conclusion is (2567) on the chosen sums. I will need a **power** estimate on positive derivatives at records. Taking a normalized limit at fixed shapes and showing a slope vanishes there would lose that power. I use long but finite rectangles, one-sided estimates only, and keep the range of lengths in every use of convexity and rounding.

### 71.1. The local estimate

**PROVED below.** Set \(g(x)=\log U(e^x)\). There exist an integer \(N\ge1\) and \(R_0>1\) such that the following holds for \(R\ge R_0,\ s=e^x\). Take \(sR^{-N}\) larger than a fixed physical threshold for the comparisons and labels. Assume
\[
 \begin{split}
    &0<w\le R^{-N},\qquad W(su)\le w,\qquad
                 \Pi(su)\le w R^{-N}\qquad(R^{-N}\le u\le R^N),\\
    &g(x+\log u)\le g(x)\qquad(R^{-N}\le u\le1).
 \end{split}
\]
Then
\[
                             g'(x)\le w/R .                         \tag{295}
\]
The exponent \(N\) can be chosen universally for the absolute transfer and momentum constants. The physical threshold may depend on the representative.

Suppose no such constants exist. We can take counterexamples with \(N\to\infty\) and \(R\to\infty\). All estimates in §§71–74 will be on this sequence. For each **fixed** \(m>0\), all lengths in \([R^{-m},R^m]\) in units of \(s\) are available, \(w=o(R^{-m})\), and \(\Pi(su)/w=o(R^{-m})\) on these ranges. The statements below for lengths in fixed power ranges are uniform for any fixed choice of the powers, with the start of validity allowed to depend on them. In particular a finite number of fixed exponents, chosen in any order **independent of the sequence index**, is allowed. Constants \(K\) can increase between estimates. A subscript denotes possible further dependence.

In these units let \(Z(l;\theta)\) denote the bulk-subtracted shifted sum on the four lengths \(l\), with the first length time unless indicated. Write
\[
  A(l;\theta)=\frac{Z(l;\theta)/U(s)-1}{w},\qquad H(l)=A(l;0),
       \qquad \gamma(b,c,d)=bcd\,s^4p_3(sb,sc,sd)/w .
\]
Here \(A,H\) are local to this proof. \(H\) is symmetric and separately convex, \(H(1,1,1,1)=0\).

**PROVED (one-sided bounds).** For ordered \(a\le b\le c\le d\) in fixed power ranges put \(J=cd/(ab)\). Then
\[
 \begin{split}
   \gamma(b,c,d)&\le K d/(bc),\\
   H(a,b,c,d)&\le K(1+|\log a|+J),\\
   A(l;\theta)&\le H(l).
 \end{split}                                                       \tag{296}
\]
In fact by (1689) twice,
\[
 s^4p_3(sb,sc,sd)
       \le b^{-4}\big[\Pi(sb)+w(b/c)^2+w(b/d)^2\big].
\]
This proves the first bound. For the second start at four equal lengths \(a\). The diagonal log excess over \(g(x)\) is \(\le4w(\log a)_+\), by the record or \(g'\le4W\). Raising the last three lengths together to \(b\), the last two together to \(c\), then the last to \(d\) costs in the log divided by \(w\) at most \(K b/a,\ K c^2/(ab),\ K cd/(ab)\), respectively. Indeed each partial of that log divided by \(w\) is bounded above by \(\gamma\) of the other lengths, from the heat sum. On the three segments the bound per moving length is respectively \(K/a,\ K u/(ab)\) at value \(u\), and \(K c/(ab)\). Since \(w\) times the resulting upper bound tends to zero, exponentiating gives (296), even when the log change is negative. The last inequality is the unitary bound, and the shifted sums are real by reflection. In particular \(Z(l;0)/U(s)\le2\) on all these ranges.


## 72. Rounding at finite lengths

**PROVED.** For \(0<t<a\), use independent displacements on any chosen spatial axes with density
\[
       (2r)^{-1} e^{-|\xi|/r},\qquad r=(a-t)/K_* ,
\]
and zero on the rest. Let \(\theta\) be the vector of displacements divided by their respective periods. Then
\[
 H(a,b,c,d)\le K(a-t)\gamma(b,c,d)
                          +\mathbb E A(t,b,c,d;\theta).            \tag{297}
\]
The constants are absolute. For side \(L\) and corresponding displacement \(\xi\) one has
\[
 |\partial_\xi A(t,b,c,d;\theta)|
   \le \frac{K}{t}\left[H(t/2,b,c,d)-H(t,b,c,d)
                                          +K t\gamma(b,c,d)\right].\tag{298}
\]
These estimates include cases where \(t\) is not shortest. A shift \(j/p\) along \(L\), \((j,p)=1\), with the other shifts arbitrary, gives
\[
      A(t,L,b',c';\theta)\le H(pt,L/p,b',c').                       \tag{299}
\]

**Proof.** In (24) the additive term in the integer bound on any axis is bounded by \(w\) times a fixed power of \(R\) by (296), including the shorter reference in that estimate. It is eventually less than \(1/2\), so it is absorbed at nonzero label. Thus the sum of absolute angular frequencies \(2\pi|k_i|/L_i\) on any occurrence is at most \(K_*\) times its excitation \(E\) in the present units. The multiplier of each displacement is \(1/(1+r^2\omega^2)\ge e^{-r|\omega|}\) by integration and differentiation of \(\log(1+u^2)\). Hence the expectation of the shifted sum at \(t\), before subtraction and divided by \(U(s)\), is at least \(e^{-(a-t)w\gamma} Z(a,b,c,d;0)/U(s)\). This proves (297) by (296). For (298) bound the derivative in the series by \(K_* E\) on each term. Use \(t E\le 2(e^{t E/2}-1)\), the earlier-time bound and \(e^{tw\gamma/2}-1\le Ktw\gamma\). The derivative is justified by that earlier time as well. For (299) use the actual period-basis inequality in the proof of (2111), src/build.md lines 32960–32968. Its bounded-operator step drops the translation on the new time \(L/p\) and leaves time \(pt\) with any remaining translations multiplied by \(p\). Dropping these gives the stated inequality. Each application is to a fixed matched choice of real lengths and a finite integer \(p\), with the same subtraction on each side.

Only in estimating an **upper** bound for \(A(t,b,c,d;\theta)\) by a nonnegative expression will we use the rounding estimate (298). If \(H(t,b,c,d)<0\), the required bound already holds. Otherwise the term \(-H(t,b,c,d)\) in (298) can be discarded. This avoids any bound on downward variation at the chosen record.

### 72.1. Two large periods

**PROVED.** For \(a\le b\le c\le d\) put \(z=c/b\ge1\). On the sequence of §71,
\[
       H(a,b,c,d)\le K\left[1+|\log a|+\log z+
                                 J z^{-1/3}(1+\log z)\right] .      \tag{300}
\]
All lengths are still in fixed power ranges.

**Proof.** For bounded \(z\) use (296). For large \(z\) put \(\epsilon=z^{-1/3}\), \(t=\epsilon a\). Apply (297) on \(c,d\). Its first term is \(\le K ad/(bc)\le K J/z^2\). Write \(v\) for the larger absolute displacement divided by \(a\). Its density is bounded by \(K v e^{-c_0 v}\) with \(c_0>0\). Put \(G=1+|\log a|+\log z\). For \(v<\epsilon\) or \(v>z^{1/3}/4\) bound the integral from above by \(K\epsilon^2(G+J/\epsilon)\), by (296) at \(t\).

On the remaining range let \(L\) be the side for the larger displacement and \(D\) the other one of \(c,d\). Round \(L/(av)\) to the nearest integer \(p\) and put \(u=L/p\). Then \(av/2\le u\le2av\) and \(|u-av|\le K a^2v^2/L\). Use (298) as explained above. The rounding error in the upper bound is at most
\[
        K v^2 z^{-1}\epsilon^{-1}(G+J/\epsilon).
\]
Here \(t\gamma(b,c,d)\le KJ/\epsilon\). Its integral is \(O(G+J\epsilon)\). After rounding, use (299). The two shortest lengths among \(pt,u,b,D\) are \(u,b\) in either order. In fact \(u\le2av\le c\le D\) and \(pt=Lt/u\ge L\epsilon/(2v)\ge b,u\) on this range. Thus the new product ratio is
\[
                D L t/(b u^2)\le4J\epsilon/v^2 .
\]
The absolute log of the new minimum is bounded by \(K G\), since \(a\le b\) and \(u\) is in the indicated range about \(av\). All new lengths are within fixed powers of \(R\), using only a fixed enlargement of the original exponents. Apply (296) and integrate, with \(\int_\epsilon^1 dv/v=\log(1/\epsilon)\). This proves (300). \(\square\)


## 73. Finite substitutes for the slope at infinity

Write \(X_d(a,b,c)=H(a,b,c,d)/d\). In the estimates of this section, “\(d\) sufficiently long” for given fixed exponents means there is a fixed \(D>0\) such that they hold on \(R^D\le d\le R^{D'}\) for **each** fixed \(D'>D\), eventually on the sequence, with the same bounding constants. Thus the argument allows further lengthening by any fixed power of \(R\). This convention is internal to the contradiction sequence of §71.

**PROVED.** Given any fixed \(m,n>0\), for \(a,b,c\in[R^{-m},R^m]\) and \(d\) sufficiently long, we have
\[
 \begin{split}
  X_d(a,b,c)&\le [X_d(a_0,b_0,c_0)]_+ + O(R^{-n}),\\
  X_d(a,b,c)&\le K/\min(a,b,c).
 \end{split}                                                       \tag{301}
\]
In the first line the arguments with subscript zero can be **any** componentwise smaller or equal lengths in the same range.

**Proof.** To increase one length use a much greater value \(L=R^h\), \(h>m\), with \(d\ge L\). For the other two lengths \(u\le v\) in the range, (300) gives
\[
      X_d(u,v,L)
          \le K\left[
              \frac{1+(m+h)\log R}{d}
             +R^{2m}L (R^m/L)^{1/3}
                                   (1+(m+h)\log R)\right].
\]
In the interpolation from the shorter to the desired length the coefficient at \(L\) is \(\le 2R^m/L\). Choose \(h\) so large in terms of \(m,n\) that their product is \(O(R^{-n})\). Bound the other contribution by the positive part at the shorter length. Do this three times for the first line. For the second use common shorter length \(\ell=\min(a,b,c)\) and (296) at \((\ell,\ell,\ell,d)\), choosing \(n>m\) in the first line. The constant in the resulting upper bound by \(K/\ell\) is absolute after going sufficiently far out on the sequence. \(\square\)

**PROVED (one short length).** There exists \(\delta>0\) such that for **any fixed** \(h>0\), \(u=R^{-h}\), and \(d\) sufficiently long,
\[
                      u X_d(u,1,1)\le K u^\delta .                 \tag{302}
\]

**Proof.** Choose a fixed \(0<\lambda<1/4\), put \(\epsilon=u^\lambda\) and \(t=\epsilon u\). Use (297) with displacements \(u A_1,u A_2\) along \(d\) and one of the unit sides, respectively. The \(A_i\) are independent, with densities bounded above by \(K e^{-c_0|x|}\) uniformly. Multiply the inequality by \(u/d\). The price term is \(O(u^2)\). For the integral there is an upper bound \(K/\epsilon\) by (301) at \(t\). Thus outside the event
\[
               u^2\le |A_i|\le u^{-\lambda}\quad (i=1,2)
\]
the total upper contribution is \(O(u^2/\epsilon)\). On the event we can use two different estimates on the same integrand. In both, if the unshifted value at \(t\) is negative the stated nonnegative upper estimate holds directly. Otherwise (298), (301) at \(t/2\) and (296) bound the change in the integrand including \(u/d\) by
\[
              K u\,|\Delta\xi|/t^2
\]
for a displacement change in one coordinate.

First round \(d/(u|A_1|)\) to the nearest integer \(p\), changing the displacement to \(\pm d/p\). The cost is at most \(K u A_1^2/(\epsilon^2 d)\). Set \(v=d/p\asymp u |A_1|\). In (299) followed by (301), the new long length is \(pt=dt/v\), with remaining lengths \(v,1,1\). Thus the rounded bound is
\[
                    K u\,(t/v)/v\le K'\epsilon/A_1^2 .
\]
For the second estimate instead round \(1/(u|A_2|)\) to \(p'\) and change the displacement to \(\pm 1/p'\), with cost at most \(K u A_2^2/\epsilon^2\). Now \(v'=1/p'\asymp u |A_2|\) is shortest in \(v',p't,1,d\) since \((v')^2\le 4u^2 u^{-2\lambda}<t\) eventually. By (299), (301) the rounded bound is \(K u/v'\le K'/|A_2|\).

For applicability of (301), the three lengths besides the long one in either reading belong to fixed power ranges determined by \(h,\lambda\). The new long length \(pt\) is at least a constant times \(d u^{2\lambda}\) and at most a fixed power times \(d\). We can therefore fix the lower power for \(d\) after choosing all the powers in (301). The conditions on lengths do not require iterating this choice.

The two rounding costs have summed integral \(O(u/\epsilon^2)\). The smaller of the two other bounds is at most
\[
            K(\epsilon/A_1^2)^{1/4}|A_2|^{-3/4}
\]
with integral \(O(\epsilon^{1/4})\) by the densities and independence. The price and discarded parts fit as well. This proves (302) with \(\delta=\lambda/4\). \(\square\)


## 74. Returning to the record

**PROVED.** With \(d\) sufficiently long,
\[
                       X_d(1,1,1)\le O(R^{-2}).                    \tag{303}
\]
Take \(a=R^{-2}\). First estimate \(X_d(a,1,1)\) by (297) at \(t=R^{-h}\) for a fixed \(h\) so large that \(t^{\delta/2}\le a^2\), using (302). Use a displacement \(x\) on \(d\) only. Its density is bounded by \(K a^{-1} e^{-c_0|x|/a}\), and the price divided by \(d\) is \(O(a)\). The unshifted bound in the integral divided by \(d\) is \(K t^{-1+\delta}\) by (302). Outside \(t^2\le |x|\le1\) its positive contribution is \(O(t^{1+\delta}/a)+O(t^{-1+\delta}e^{-c_0/a})\).

Inside that range round \(d/|x|\) to \(p\), \(v=d/p\asymp |x|\). As in §73 the rounding cost after division by \(d\) is at most \(K x^2/(d t^2)\), by (298) and (301) at \(t/2\) when the starting unshifted value is nonnegative. The rounded bound by (299), (301) is
\[
                (pt/d) K/\min(v,1)\le K' t/x^2 .
\]
Here \(v\) lies between \(t^2/2\) and 2 and \(pt\ge dt/2\), so all lower powers for \(d\) can be fixed as before, also making the rounding cost \(O(a)\). The integral of the smaller upper estimate, excluding rounding, is bounded by
\[
         \frac{K}a\int_{\mathbb R}\min(t^{-1+\delta},t/x^2)\,dx
                         \le K' t^{\delta/2}/a .
\]
These estimates give \(X_d(a,1,1)\le O(a)\). Apply the first line of (301) with error \(O(R^{-2})\) to obtain (303).

On the other hand, at the unit cube the first derivative of \(H\) in coordinate four is \(g'(x)/(4w)\) by symmetry and the normalization. Convexity in that coordinate gives
\[
          X_d(1,1,1)\ge(1-1/d)\frac{g'(x)}{4w}
                                   > (1-1/d)/(4R).
\]
Take any sufficiently large fixed power for \(d\). This contradicts (303) and proves the existence of constants in (295). \(\square\)

## 75. Proof of the integral criterion

**PROVED.** In log lengths use the functions \(v(x)=W(e^x)\), \(p(x)=\Pi(e^x)\), \(u(x)=B(e^x)\). For each of them, \(f(x-t)\ge e^{-4t}f(x)\) for \(t\ge0\) in range. Consequently integration of any positive power along the tail is equivalent to summation of that power on samples of fixed positive spacing. One direction integrates on the preceding interval, and the other bounds the following interval by the earlier value times a fixed factor.

For \(q>1\), integrability of \(v^q\) is equivalent to that of \(u^q\). One direction follows from \(u\le v\). For the other use (177),
\[
           v(x)\le e^{-2(x-x_0)}v(x_0)
                          +6\int_{x_0}^x e^{-2(x-y)}u(y)\,dy.
\]
Hölder inside the integral followed by integration in \(x\) gives the assertion.

Fix \(b\in(0,1)\) from (293) and \(N\) from (295). Choose \(\lambda,\rho>0\) small enough that
\[
       N\lambda<1,\quad \rho N(1+\lambda)<1,\qquad
                            b(1+\rho N)<1 ,
\]
and take \(\eta_b=\rho(1-N\lambda)>0\). Define
\[
 V(x)=\max\left\{e^{-\lambda(x-x_0)},
               \sup_{y\ge x_0}v(y)e^{-\lambda|x-y|}\right\},
 \qquad P(x)=\sup_{y\ge x_0}p(y)e^{-\lambda|x-y|}.
\]
Then \(V^{1+\eta_b}, P^b\) are integrable and \(V,P\to0\). To see this, the suprema of \(v,p\) on successive unit intervals are bounded by \(e^4\) times their values at the left endpoints, whose corresponding powers are summable. After taking the respective powers of the envelopes one can bound the suprema by sums of those powers times exponentially decreasing weights in the distance between intervals. Summation over intervals proves integrability and uniform decrease to zero.

Take \(R=V(x)^{-\rho}\), \(w=V(x)R^{N\lambda}\) at sufficiently large \(x\) where \(g(x)=\max_{x_0\le y\le x}g(y)\). Then \(w\le R^{-N}\) and \(x-N\log R\to\infty\) by the floor in \(V\). On the window of (295) one has \(v\le w\), \(p\le P(x)R^{N\lambda}\). If \(P(x)\le V(x)R^{-N}\), (295) gives
\[
                   g'(x)\le w/R=V(x)^{1+\eta_b}.
\]
Otherwise \(V(x)^{1+\rho N}<P(x)\), so \(g'(x)\le4V(x)\le4P(x)^b\) for large \(x\). Both bounds are integrable. The running maximum of \(g\) is locally Lipschitz, constant locally off the record set in the interior, and its derivative at differentiable interior points of contact is \(g'\) by tangency. It is therefore bounded. Thus \(U\) is bounded, and \(W\to0\). Apply (45) to conclude \(D\to0\), proving (293). Choosing \(1/2<b<1\) and \((1+\eta_b)^{-1}<\alpha<1\) proves (294). For the variant choose \(b>1/(1+\delta)\) with \(b<1\). \(\square\)

**ARGUED (limitation).** The proof controls growth when the one-period coefficient is sufficiently small on most of the relevant windows. A nonzero one-period coefficient at the same scale as the two-period one would give a term proportional to the volume of three long sides in (296). That term has not been eliminated.


## 76. Reaching every power below two

**PROVED in §§76–82.** Here is a stronger range when more is known at one period. For **any** \(1<p<2\),
\[
 \boxed{\quad
      \int^\infty\!\left[
               \Pi(s)^{p/3}+ B(s)^p\right]\frac{ds}{s}<\infty
                       \quad\Longrightarrow\quad D(s)\to0 .
       \quad}                                                     \tag{304}
\]
In particular it suffices to have \(B(s)=O((\log s)^{-1/2-\delta})\) and \(\Pi(s)=O((\log s)^{-3/2-\delta})\) for any fixed \(\delta>0\). Again \(B\) in the test can be replaced by \(W\). Equation (293) still has a use when the exponent in the first integral there is closer to one.

The new step is to interpolate **in time** across the time to be bounded, putting the displacements on the earlier reading. This replaces the linear price in (297) by a quadratic one, at the cost of including a later reading. We control that reading with a maximum over rectangular shapes, using different exponents on the three ratios of consecutive ordered periods. The displacement estimates at this maximum include a case with two relatively short spatial periods and one very long one. In that case it matters that a second exchange can be used on a whole uniform average.

**PROVED below (local version).** For \(1<k<2\) there are \(M,K,w_0>0\) such that whenever \(0<w\le w_0\), \(s=e^x\), \(s w^M\) exceeds a fixed physical threshold and
\[
 \begin{array}{ll}
  W(su)\le w,\qquad \Pi(su)\le w^3 & (w^M\le u\le w^{-M}),\\
  g(x+\log u)\le g(x) & (w^M\le u\le1),
 \end{array}
\]
one has
\[
                              g'(x)\le K w^k .                      \tag{305}
\]
The same fixed physical thresholds and conventions on limiting data as in §71 are used. All shapes in §§76–81 are in units of \(s\).

### 76.1. Weights for the three ratios

**PROVED (choices).** Throughout the proof of (305) write
\[
        a\le b\le c\le d,\qquad A=b/a,\quad B=c/b,\quad D=d/c,
            \qquad J=AB^2D=cd/(ab).
\]
These letters without arguments denote shape parameters only. Put
\[
 \begin{split}
 G(A,B,D)={}&(A^{r_0}+w^\tau A^{r_1})\\
   &{}\cdot\left(B^{q_0}D^{p_0}
                +w^\tau B^{q_1}D^{p_1}
                +w^\tau B^{q_2}D^{p_2}\right),\\
 \Xi(a,d)={}&\max(1,d^\sigma,a^{-\sigma}) .
 \end{split}                                                       \tag{306}
\]
The \(p_j\) without arguments in (306) and its applications are real exponents. Take
\[
 \begin{gathered}
   k<r_1<2,\qquad k<p_1<p_2<q_2<2,\qquad q_1>2k,\quad q_1>p_1,\\
   r_1-1<p_0<q_0<r_0<1,\qquad q_2<1+r_0,\\
                r_1+\max(q_2-p_2,q_0-p_0)<2 .
 \end{gathered}                                                     \tag{307}
\]
These are consistent. Take \(r_1,p_1,p_2\) strictly between \(k\) and 2 with \(p_1<p_2\). Choose \(q_2\) just above \(p_2\), then \(r_0\) sufficiently near one from below, and \(p_0,q_0\) just below \(r_0\) with the stated order. Choose \(q_1\) large enough. Take \(\tau>0\) so small that \(r_1,p_1>k+3\tau,\ q_1>2(k+3\tau)\). Thus
\[
                     G\ge w^{2\tau} J^{k+3\tau}.                 \tag{308}
\]
Choose \(\sigma>0\) sufficiently small depending only on (307), with \(p_0+\sigma<1\). More explicitly, we can and do take it smaller than each of
\[
  1-r_0,\quad 2-r_1,\quad p_0,\quad q_0-p_0,\quad q_1-p_1,\quad
  q_2-p_2,\quad r_0-q_0,\quad
  (1+p_0-r_1)/2,\quad (1+r_0-p_2)/2,\quad 1+r_0-q_2 .
                                                                    \tag{309}
\]
Finally \(M\) is large enough that \(M\sigma>k\).

### 76.2. Domain of the maximum

**PROVED.** Use
\[
       h(l;\theta)=Z(l;\theta)/U(s)-1,\qquad h(l)=h(l;0)
\]
and the compact domain of sorted lengths
\[
         w^M\le a\le b\le c\le d\le w^{-M},\qquad w J\le1 .         \tag{310}
\]
By symmetry the function at zero shift and the weights can be evaluated on unsorted lengths by sorting. On (310),
\[
 \begin{split}
    h(l;\theta)\le h(l)&\le K_M w(1+|\log w|+J),\\
    0\le\beta:=bcd\,s^4p_3(sb,sc,sd)&\le K w d/(bc)=:\beta_0 .
 \end{split}                                                       \tag{311}
\]
To see this, as in (296) bound the density on \(b,c,d\) by
\[
            b^{-4}\{w^3+w(b/c)^2+w(b/d)^2\}.
\]
The first term is at most the second since \(c/b\le 1/w\). In the successive integrations starting at \((a,a,a,a)\) in §71.1 the ordered triples have second shortest to shortest ratio at most \(c/a\le J\), so the same bound with the respective lengths applies. The resulting upper log change is \(O_M(w(1+|\log w|+J))=O_M(1)\), enough to exponentiate with a fixed factor. These proofs use only the hypotheses of (305). In particular even on large rectangles no absolute size bound on \(U(s)\) occurs.

Suppose (305) fails. Take counterexamples with \(w\to0\) and \(g'(x)/w^k\to+\infty\). On each domain take the maximum
\[
              L=\max\frac{[h(l)]_+}{\Xi(a,d) G(A,B,D)} .
\]
It exists by continuity. By convexity along the last side from the unit cube to \((1,1,1,2)\), the numerator there is at least \(g'(x)/4\). The weights at that fixed shape are bounded, so \(L/w^k\to\infty\). Denote a maximizing shape by \((a,b,c,d)\) and its positive value of \(h\) by \(H_*\). In all subsequent comparisons of \(h\) we divide by this **value**, \(H_*=L\Xi G\).

At these shapes
\[
    w J\to0,\qquad a/w^M\to\infty,\qquad w^M d\to0,
                     \qquad (a\beta_0)^2=o(H_*).                   \tag{312}
\]
For the first assertion, if \(wJ\) is bounded below on a subsequence, \(w^kG\) tends to infinity by (308), contrary to (311). At either length boundary up to a fixed factor, \(w^k\Xi\to\infty\), proving the next two assertions. Finally \(a\beta_0\le K w J\). For \(wJ\le1\), \((wJ)^2\le w^k J^k\). To see the needed uniform improvement with (308), we may decrease \(\tau\) also to have \(k+3\tau<2\). Then
\[
            (w J)^2\le w^{k+3\tau}J^{k+3\tau}
                                           \le w^{k+\tau}G .
\]
This proves (312). Consequently any changes in individual lengths by fixed bounded factors bounded away from zero are allowed eventually and have \(h\le K H_*\) with a constant depending on the factors. Indeed sorting changes each order statistic by at most the same factors. For the use of (24) we can also shorten any one of \(b,c,d\) by its fixed reference factor and apply the pressure bound on that triple, giving an upper bound \(K\beta_0\) on the corresponding correction. Thus for every occurrence with energy \(E\) in these units,
\[
            \Omega:=2\pi\left(|k_1|/b+|k_2|/c+|k_3|/d\right)
                                      \le K(E+\beta_0).            \tag{313}
\]
Here \(k_i\) denote integer labels. Only this additive version of the cone is needed.


## 77. The maximum cannot stay at bounded aspect

**PROVED.** Pass to a subsequence on which each of \(A,B,D\) has a limit in \([1,\infty]\). Suppose first that all are bounded. Set \(y=a\). Normalize \(h(y l)\) by \(L\max(1,y^\sigma,y^{-\sigma})\), denoting the resulting function of four lengths by \(f(l)\). For any fixed shape \(l\), or a sequence in a compact positive box, the upper bound is
\[
 f(l)\le \max(1,d_l^\sigma,a_l^{-\sigma})
                       \left[A_l^{r_0} B_l^{q_0} D_l^{p_0}+o(1)\right],
                                                                    \tag{314}
\]
using the ratios and ordered endpoints of \(l\). This follows from (312) and (306). At \(l=(1,b/y,c/y,d/y)\), \(f\ge1\) by maximality at the chosen shape and \(\Xi(y,d)\ge\max(1,y^\sigma,y^{-\sigma})\).

Fix \(0<z<1\). By separate convexity interpolate from \(z\) to a large fixed \(T\) in each length to bound \(f(1,b/y,c/y,d/y)\) from above. Use one length at a time, leaving the other lengths at their desired values or at \(z\). At each step replace the contribution at \(z\) by its positive part if necessary. Each added contribution at \(T\) has coefficient \(O(1/T)\) and upper limit \(O_z(T^{p_0+\sigma})\) before that coefficient by (314), since only one side is long. The constants can depend on the compact bound for the target shape. Taking upper limits and then \(T\to\infty\) leaves just the upper limit of \([f(z,z,z,z)]_+\). If \(y\) stays bounded above on a subsequence this is zero for sufficiently small \(z\), by the record and (312). Otherwise take \(y\to\infty\). The ratio of the scale weights for the smaller cube and the normalization tends to \(z^\sigma\) for fixed \(z\), and the factor from \(G\) tends to one. The upper limit is at most \(z^\sigma\). Letting \(z\downarrow0\) again contradicts \(f\ge1\). At least one of \(A,B,D\) tends to infinity. \(\square\)

## 78. Quadratic interpolation cost and the later reading

Use fixed \(0<\epsilon\le1/2,\ T\ge2\), and put
\[
              t=\epsilon a,\qquad \lambda=(1-\epsilon)/(T-\epsilon).
\]
In displacements use a small absolute scale \(\nu a\). We will use independent double-exponential variables of density \(e^{-|x|}/2\), multiplied by this scale, with some coordinates possibly omitted. We also use an independent pair with the following law in place of two of those variables. Draw \(s'>0\) with density \((s')^2 e^{-s'}/2\) and take a uniform vector in the square \([-s',s']^2\). Each coordinate of the vector may be multiplied by a further factor at most one in absolute value.

**PROVED.** For any of these laws and corresponding fractions \(\theta\), at the maximizing shapes
\[
  1\ \le\ \lambda \frac{h(Ta,b,c,d)}{H_*}
        +(1-\lambda)\frac{\mathbb E h(t,b,c,d;\theta)}{H_*}+o(1).
                                                                    \tag{315}
\]
The \(\nu>0\) can be fixed independently of \(\epsilon,T\). The \(o(1)\) refers to the sequence with these parameters fixed.

**Proof.** The characteristic function of the square law at \(\xi,\xi'\) is
\[
         \frac1{(1+(\xi-\xi')^2)(1+(\xi+\xi')^2)} .
\]
Indeed integrate the product of the two sinc functions against the density and use the cosine difference, extending to zero arguments by continuity. The one-dimensional multiplier is \(1/(1+\xi^2)\). In all cases the resulting multiplier \(\chi\) on an occurrence lies between \((1+(\nu a\Omega)^2)^{-3}\) and 1.

Let \(v=a(E-\beta)\). For \(\chi=1\) we have
\[
            (1-\lambda)\chi e^{-\epsilon v}+\lambda e^{-Tv}
                                                      \ge e^{-v}
\]
by convexity in time. For \(E\ge2\beta_0\) this inequality continues to hold with the indicated \(\chi\), by taking \(\nu\) sufficiently small. In fact \(z=(1-\epsilon)v\ge0\) controls \(a\Omega\le K z\) by (313). We can ensure \(\chi\ge (1+z)e^{-z}\): choose \(c>0\) small so \(3\log(1+c^2z^2)\le z-\log(1+z)\). This follows by differentiating, using \(6c^2(1+z)\le1+c^2 z^2\) for sufficiently small \(c\). Now the first contribution after division by \(e^{-v}\) is at least \((1-\lambda)(1+z)\) and the other at least \(\lambda(1-(T-1)v)\), summing to one.

For \(E<2\beta_0\), \(1-\chi\le K(a\beta_0)^2\). Thus the cost in the original sum divided by \(U(s)\) is at most \(K(a\beta_0)^2\), since \(Z(t,b,c,d;0)/U(s)\) is bounded for fixed \(\epsilon\) by (311)–(312). Subtract one, use the convex weights and (312), and divide by \(H_*\). This proves (315). \(\square\)

**PROVED.** After fixing the subsequence of §77, take \(T\) sufficiently large and fixed. Then
\[
              \limsup \lambda\, h(Ta,b,c,d)/H_*\le 1/4             \tag{316}
\]
uniformly in \(\epsilon\le1/2\) in the sense of the upper bound for each fixed \(\epsilon\).

**Proof.** For fixed \(T\), the largest length stays \(d\) eventually, and \(\Xi\) does not increase. If \(A\to\infty\) the new \(A\) is \(A/T\) and \(G\) decreases. If \(A\) is bounded but \(B\to\infty\), take \(T\) larger than the bound for \(A\). After sorting, the first ratio is \(T/A\), the second \(AB/T\), and the third unchanged. The ratio of the \(G\)'s is bounded in the limit by \(K T^{r_0-q_0}\), since \(A\) is bounded and \(q_0\) is the smallest \(q_j\). Here and below the constant may depend on the bounded aspect limits, independently of \(T\). Finally if \(A,B\) are bounded, \(D\to\infty\). In both old and new \(G\), at fixed \(T\) the first factor uses just \(r_0\) up to a ratio tending to one. In the second factor the term of index 1 is negligible relative to index 2 because \(p_1<p_2\) and \(B\) remains bounded for each \(T\). With \(T\) larger than the bound for \(AB\), the new ratios are \(B,T/(AB),ABD/T\). Hence the limiting upper ratio is \(\le K\max_{j=0,2} T^{q_j-p_j}\). All powers of \(T\) here are strictly below one by (307). Since \(\lambda\le 1/T\), (316) follows.


## 79. Estimating the earlier reading

**PROVED.** For each fixed \(\epsilon\) the unshifted upper bound in the early reading of (315) is
\[
      \limsup \frac{h(t,b,c,d)}{H_*}\le\epsilon^{-r-\sigma},
      \qquad
        r=\begin{cases}
              r_0 &\text{if }A\text{ stays bounded},\\
              r_1 &\text{otherwise}.
           \end{cases}                                             \tag{317}
\]
Indeed \(A\) is multiplied by \(1/\epsilon\) and \(B,D\) stay unchanged. If \(A\) is bounded only the \(r_0\) term contributes for every fixed \(\epsilon\).

At fixed \(\epsilon\), we may suppose \(h(t,b,c,d)\ge0\) on the tail. Otherwise (315), (316) and the unitary bound give a contradiction on a subsequence. For any unit direction in the **physical displacement** coordinates (in units of \(s\)), the absolute second directional derivative of \(h(t,b,c,d;\theta)\) is at most
\[
                                K_\epsilon H_*/a^2 .               \tag{318}
\]
To see this, (313) bounds \(a^2\Omega^2\) by \(K[(a(E-\beta))^2+(a\beta_0)^2]\). The second term gives \(o(H_*)\) in the sum by (311)–(312). For the first, \(e^z+e^{-z}-2\ge z^2\) for real \(z\) bounds the sum at time \(t\) by \(K_\epsilon\) times the centered second difference of the unshifted \(h\) at \(t\) with step \(t/2\). The negative middle term can be discarded, and the two endpoint terms are bounded above by \(K_\epsilon H_*\) by maximality. Termwise differentiation is justified by an earlier heat sum.

Consequently if a side \(L'\) satisfies \(L'/a\to\infty\) and its displacement has absolute value \(a v\) with \(v>0\) fixed, one may upper bound the reading by linearly interpolating the two readings at displacements of the same sign and absolute values \(L'/p\), with \(p\) the two neighboring integers bracketing \(L'/(av)\). Use the exact value if already integral. After division by \(H_*\) the error tends to zero. Indeed each adjustment is \(O(a^2 v^2/L')\), and use the second derivative estimate on the interpolation interval. This also works if simultaneously multiplying another displacement by the same factor, provided its absolute value is at most a fixed multiple of \(av\), using the straight segment in both variables. The interpolation coefficients are nonnegative with sum one and depend just on \(v,L',a\). Now (299) gives a rounded upper reading with the two lengths \(t,L'\) replaced, up to relative errors tending to zero, by
\[
                              av,\qquad L'\epsilon/v .             \tag{319}
\]
All such comparisons to \(G,\Xi\) hold for the actual rounded lengths. For fixed \(\epsilon,v\) the changes are by fixed factors up to vanishing relative errors and (312) applies. In using (319) for upper limits the relative errors in the weights tend to zero since the powers are fixed, even at a change of order of the lengths.

We use (317) to pass upper limits under the displacement integrals at each fixed \(\epsilon\), also for integrals conditional on one of the variables. This is the upper version of Fatou's inequality with a uniform integrable upper bound. The estimates after this passage will tend to zero as \(\epsilon\downarrow0\). In particular no uniform comparison at all real displacements on the prelimit rectangles is required. All displacement variables below use the scale \(\nu a\) of §78. Thus an absolute displacement divided by \(a\) has an exponential density up to this fixed scale, when the double-exponential law is used.

### 79.1. Bounded \(A\)

**PROVED.** If \(A\) stays bounded, use the shift on \(d\) only. We claim
\[
            \limsup_{\epsilon\downarrow0}\limsup
                    \mathbb E h(t,b,c,d;\theta)/H_*\le0.           \tag{320}
\]
Here and below the inner upper limit is along the sequence. For \(v\) the absolute displacement divided by \(a\), the region \(v<\epsilon\) costs \(O(\epsilon^{1-r_0-\sigma})\) by (317). For \(v\ge\epsilon\) use (319). In all such uses of (319) the largest length cannot increase in the limit and the smallest is at least \(\epsilon a\), so the ratio from \(\Xi\) is at most \(\epsilon^{-\sigma}\).

For \(\epsilon\le v\le1\) the ratio from \(G\) in the upper limit is at most
\[
                      K v^{-r_0} (\epsilon/v)^\zeta
\]
for some \(\zeta>\sigma\). If \(D\to\infty\), the last length after the operation is still the largest for fixed \(v,\epsilon\), \(A\) is multiplied by \(1/v\), and \(D\) by \(\epsilon/v\). Take \(\zeta=\min p_j\). Otherwise \(B\to\infty\) and \(D\) is bounded. The new two largest lengths are \(c,d\epsilon/v\) in some order. The ratio at \(B\) is bounded by \(K\epsilon/v\), and at \(D\) by \(K v/\epsilon\), so one may use \(\zeta=\min_j(q_j-p_j)\). All comparisons of sums of monomials use an upper bound for the ratios of the individual terms that remain, with the \(r_1\) term absent for bounded \(A\) at each fixed \(v,\epsilon\). For \(v>1\), an upper bound is \(K(1+v)^K\epsilon^\zeta\). Indeed one can compare first at \(v=1\), then the two changed lengths differ by at most a factor \(v\), and the same bound on multiplicative changes holds after sorting. These estimates have integral after the \(\Xi\) factor tending to zero. For the middle interval this uses
\[
         \epsilon^{\zeta-\sigma}\int_\epsilon^1 v^{-r_0-\zeta}dv
                          \longrightarrow0
\]
by (309). This proves (320).


## 80. When the shortest period is separated

### 80.1. Two ranges using a maximum of displacements

**PROVED.** Suppose \(A\to\infty\) and \(B\to\infty\), with either behavior of \(D\). Use independent double-exponential displacements on \(c,d\) and let \(v\) be their maximum in absolute value divided by \(a\). Its density is bounded by \(K v e^{-c_*v}\) for some \(c_*>0\). Round the displacement where this maximum occurs, using (319). For fixed \(v\ge\epsilon\), \(av\) stays shortest and \(b\) second. If \(D\to\infty\), shortening \(d\) costs a factor \((\epsilon/v)^{p_j}\) in the second factor of (306) term by term, and shortening \(c\) costs \((\epsilon/v)^{q_j-p_j}\). If \(D\) stays bounded, either shortening costs \(\le K(\epsilon/v)^{q_j-p_j}\), by the ordering estimate in §79.1. Thus after the scale weight the bound for \(\epsilon\le v\le1\) is
\[
                   K\epsilon^{-\sigma} v^{-r_1}
                                            (\epsilon/v)^\zeta
\]
where \(\zeta=\min_j(p_j,q_j-p_j)>\sigma\). For \(v>1\) one may again use \(K\epsilon^{\zeta-\sigma}(1+v)^K\). The part \(v<\epsilon\) costs \(O(\epsilon^{2-r_1-\sigma})\). As \(r_1+\sigma<2\), integration proves (320).

If \(A\to\infty\) and both \(B,D\) stay bounded, use independent displacements on **all three** spatial sides and round the largest. Its scaled magnitude \(v\) has density bounded by \(K v^2 e^{-c_* v}\). The second factor of (306) now uses only \(j=0\) in upper limits at fixed \(v,\epsilon\), both before and after rounding. The shortened one of \(b,c,d\) is between \(b\epsilon/v\) and \(K b\epsilon/v\). The other two spatial lengths remain between \(b\) and \(K b\). Therefore after sorting the ratios at \(A,B,D\) are bounded by \(K\epsilon/v^2,\ K v/\epsilon,\ K\), respectively. The \(G\) ratio for each first exponent \(r_i\) is bounded by
\[
                         K v^{-r_i}(\epsilon/v)^{r_i-q_0}.
\]
Here \(r_i-q_0>\sigma\). The same integration, with the new density and the use of (317) on \(v<\epsilon\), proves (320).

### 80.2. One exceptionally long spatial side

**PROVED in §§80.2–81.** The remaining case is \(A,D\to\infty\), \(B\) bounded. In particular the \(j=1\) term in (306) is negligible relative to \(j=2\) on every fixed-factor modification of these shapes, since \(p_1<p_2\). Use a double-exponential displacement on \(d\) with scaled absolute value \(v\), and independently the square law on \(b,c\) multiplied by the factors \(b/c,1\), respectively. Thus the **fractions** of the displacements along these two sides are the coordinates of the square draw times \(\nu a/c\).

On \(v\ge\sqrt\epsilon\), round the shift along \(d\). At fixed nonzero \(v\) the new largest length is \(d\epsilon/v\), and \(av\) is shortest. The upper bound for the ratio is at most the maximum over \(i=0,1,\ j=0,2\) of
\[
                     \epsilon^{-\sigma} v^{-r_i}
                                        (\epsilon/v)^{p_j}.
\]
Its integral tends to zero. Indeed on \([\sqrt\epsilon,1]\) the powers of \(\epsilon\) that can occur after integrating are \(p_j-\sigma\) and \((1+p_j-r_i)/2-\sigma\), both positive by (307)–(309), allowing an extra logarithm in case of equality of powers. Above 1 use the exponential density.

For \(v<\sqrt\epsilon\) we retain the factor \(O(\sqrt\epsilon)\) from its probability. For the square draw let \(y\) be the maximum of the two absolute fractions multiplied by \(c/a\). Its density is bounded by \(K y e^{-c_* y}\). In fact before the factor \(\nu\), at fixed radius \(s'\) in §78 the maximum has density \(2u/(s')^2\) on \([0,s']\). Integrate against the radius law. Conditional on the maximum, face and sign, the other fraction is uniform between minus and plus the maximum fraction. This follows from constant density on the square and remains true after mixing radii.

Use (317) for \(y<\epsilon\), which costs at most \(K\epsilon^{2-r_1-\sigma}\) even before using the factor \(O(\sqrt\epsilon)\). For \(y\ge\epsilon\), round \(c/(a y)\) to neighboring integers \(p\) as in §79, changing the absolute fraction of the face to \(1/p\) and the other fraction by the same multiplier. The physical displacement on the face is \(a y\) or \(a y b/c\), and the ratio of sizes in the adjustment is bounded since \(B\) is bounded. Thus (318) applies, including **after averaging over the other fraction**. Conditional on the face, sign and \(y\), the interpolation weights are independent of that uniform coordinate.


## 81. Uniform averaging after the first fold

**PROVED.** Call the two sides of the square-law experiment \(L_1,L_2\), with \(L_1\) the face side. At each rounded value \(p\), apply the first inequality of (2111) as in (299), retaining the other displacements. Thus the new time is \(pt\), the new first side \(L_1/p\), and the shift fraction along \(L_2\) is uniform on \([-1,1]\). There may still be a shift along \(d\), fixed conditionally. The integral over the uniform fraction restricts to label zero on \(L_2\), by Fourier orthogonality. Now drop the shift on \(d\) by the triangle inequality in that projected sum. With this shift removed, the uniform average is at most the average on the grid of order \(m\) on \(L_2\), by nonnegative Fourier coefficients. This procedure is applied to the sums and then with the common normalization and subtraction. In particular it needs no claim that one can drop a component of a translation pointwise while retaining the remaining components.

Take \(m\) prime comparable to \(\epsilon^{-1/2}\), using the prime estimate in §8.1. Each nonzero grid point gives the same upper bound by (299), using denominator \(m\). The zero grid point has probability \(1/m=O(\sqrt\epsilon)\), and uses no second change. Consequently we can bound the conditional average using ordinary shapes with lengths
\[
             L_1/p,\qquad L_2/m',\qquad m' p t,\qquad d,
                \qquad m'=m\ \text{or}\ 1 .                      \tag{321}
\]
Every exchange preserves the volume at that step. The comparisons precede the common subtraction of 1, which is also preserved by averaging.

At fixed \(y\ge\epsilon\), the shortest new length is comparable to \(ay\), and the second and third are comparable to \(b l_1,b l_2\), where \(l_1\le l_2\) are the sorted pair
\[
                        1/m',\quad \epsilon m'/y .
\]
This uses \(A,D\to\infty\) with bounded \(B\), so \(d\) is still longest. All comparison constants in these size statements are uniform in \(y,\epsilon\) in the upper limits at fixed \(y,\epsilon\). Indeed \(p/(c/(ay))\to1\) and \(b\le L_i\le c\le K b\). The ratio from \(\Xi\) is at most \(K\epsilon^{-\sigma}\). For \(G\) use the maximum over \(i=0,1,\ j=0,2\) of
\[
               K y^{-r_i} l_1^{\,r_i-q_j}l_2^{\,q_j-p_j} .         \tag{322}
\]
The ratios can be bounded separately for the two possible rounded \(p\)'s and then averaged.

For the nonzero points and \(\epsilon\le y\le1\), \(l_1\asymp\sqrt\epsilon,\ l_2\asymp\sqrt\epsilon/y\). The expression in (322) is bounded by
\[
                K \epsilon^{(r_i-p_j)/2}y^{-r_i-q_j+p_j}.
\]
This is integrable at zero against the density above, uniformly after taking out the displayed power of \(\epsilon\), by (307). For \(y>1\) only a polynomial in \(y\) is needed in place of its power here, with the same power of \(\epsilon\), by the two possible orderings. Taking account of \(v<\sqrt\epsilon\) and of \(\Xi\), the resulting powers of \(\epsilon\) are \((1+r_i-p_j)/2-\sigma>0\).

For the zero grid point \(l_1=\epsilon/y,\ l_2=1\) on \(y\ge\epsilon\). Now (322) costs
\[
                       K\epsilon^{r_i-q_j} y^{q_j-2r_i}.
\]
Including both probability factors and \(\Xi\), integration costs at most a constant times
\[
         (1+|\log\epsilon|)
             \left[\epsilon^{1+r_i-q_j-\sigma}
                              +\epsilon^{3-r_i-\sigma}\right],
\]
by integrating \(y^{1+q_j-2r_i}\) from \(\epsilon\) to 1 and using exponential decay above 1. Both exponents are positive by (307)–(309). These integral bounds are on the conditional upper limits. The original conditional expectations divided by \(H_*\) have the common upper bound in (317) up to a fixed factor for fixed \(\epsilon\), permitting exactly this limit order. This proves (320) in the last case. \(\square\)

**PROVED (conclusion of the local estimate).** In every case of §77 with unbounded aspect we have (316) and (320) for an allowed displacement law. Take upper limits in (315) first on the maximizing sequence, then as \(\epsilon\downarrow0\), keeping the chosen \(T\) fixed. This is a contradiction. The bounded aspect case was already excluded, proving (305).

## 82. Integrating the quadratic improvement

**PROVED.** Take \(1<p<2\) in (304), and choose \(p<k<2\) in (305). Use the comparison of \(W,B\) from §75. Thus
\[
                   f(x)=W(e^x)+\Pi(e^x)^{1/3}
\]
has \(f^p\) integrable and satisfies \(f(x-u)\ge e^{-4u} f(x)\) for \(u\ge0\) in range. Choose \(0<\zeta<1\) so small that \(k(1-\zeta)>p\). With \(\lambda_0>0\) sufficiently small define
\[
 V(x)=\max\left\{e^{-\lambda_0(x-x_0)},
             \sup_{y\ge x_0} f(y)e^{-\lambda_0 |x-y|}\right\},
 \qquad w=V(x)^{1-\zeta}.
\]
Then \(V^p\) is integrable and \(V\to0\) by the proof of §75. Choose \(M\lambda_0(1-\zeta)<\zeta\) with \(M\) from (305). This ensures \(f(y)\le V(x)w^{-M\lambda_0}\le w\) for \(|y-x|\le M\log(1/w)\) at late \(x\), with the earlier end tending to infinity by the floor. Thus at records from \(x_0\), (305) gives \(g'(x)\le K V(x)^{k(1-\zeta)}\). As in §75 this bounds the running maximum of \(g\). With \(U\) bounded and \(W\to0\), (45) proves (304). The stated log-power example follows on taking \(p<2\) sufficiently close to two. \(\square\)

**PROVED (contrapositive).** If (2567) fails eventually in the sense that arbitrarily late sizes violate its fixed tolerance, then for every \(1<p<2\) at least one of the two integrals in (304) diverges. In particular if the one-period coefficient has a power saving in length, then \(\int^\infty B(s)^p\,ds/s=\infty\) for every \(1<p<2\). This last statement uses no identification of the gap in any local phase with the finite-size cube criterion.


## 83. Separating the two pressure exponents

**PROVED in §§83–86.** In fact we can take the integrals with exponents independently as close to two and one as desired. For any \(1<p<2,\ 0<b<1\),
\[
   \boxed{\qquad
    \int^\infty\!\left[B(s)^p+\Pi(s)^b\right]\,\frac{ds}{s}
                 <\infty
                    \quad\Longrightarrow\quad D(s)\to0 .
          \qquad}                                                  \tag{323}
\]
In particular the conditions on the matched pressures can be
\[
    s^4p_1(s)=O((\log s)^{-1-\delta}),\qquad
    s^4p_2(s,s)=O((\log s)^{-1/2-\delta})\qquad(\delta>0).
                                                                    \tag{324}
\]
The condition is again equivalent with \(W\) replacing \(B\) in the integral, by §75. The conclusion of the test still requires an infrared input.

The improvement over (304) comes from retaining **two successive translations**. In the first one use a numerator selected from the size of the *other* displacement. The displaced sum can then be estimated on an ordinary rectangle where the cost in the first two short lengths is shared. This also avoids needing a prime grid for this part of the argument.

### 83.1. The local assertion

**PROVED below.** In (305), keep \(1<k<2\), and allow any fixed \(h_0\) strictly between \(k\) and 3. Replace the second pressure assumption by
\[
                             \Pi(su)\le w^{h_0}.                    \tag{325}
\]
The constants may depend on \(k,h_0\). Here \(h_0\) is an exponent, and \(h(l)\) is still a normalized excess of sums.

Keep (306) with the following new choices in place of (307)–(309):
\[
 \begin{gathered}
     \max(2,3k/h_0)<r_1<3,\quad k<p_1<p_2<q_2<2,\quad
                 2k<q_1<4,\qquad 0<p_0<q_0<r_0<1,\\
     \zeta=\min_{j=0,1,2}\{p_j,q_j-p_j\}>0 .
 \end{gathered}                                                     \tag{326}
\]
Choose \(\sigma>0\) less than each of
\[
        1-r_0,\quad \zeta,\quad r_0-q_0,\quad
                      3-r_1,\quad 2-q_1/2,\quad 1-q_2/2 .
\]
Take \(M\sigma>k\). With \(I=A^3 B^2 D=bcd/a^3\), (308) and the additional bound
\[
                   G\ge w^{2\tau} I^{\,k/h_0+3\tau}                \tag{327}
\]
both hold for sufficiently small \(\tau>0\), by the strict inequalities for \(r_1,q_1,p_1\). Take also \(k+3\tau<2,\ k/h_0+3\tau<2\).

Use the domain (310) with the last condition replaced by
\[
                         \Delta:=wJ+w^{h_0}I\le1 .                 \tag{328}
\]
For an arbitrary choice of time \(u\) equal to one of these lengths, with the other three sorted as \(l\le m\le n\), we have
\[
      u\, lmn\,s^4 p_3(sl,sm,sn)
               \le K u\,lmn\left[\frac{w^{h_0}}{l^4}
                                     +\frac w{l^2m^2}\right]
               \le K\Delta .                                     \tag{329}
\]
The first step uses (1689) twice as in (296), and \(ulmn=abcd\) gives the last. The two controls are the total volume divided respectively by the fourth power of the shortest and by the square of the product of the shortest two. For the bound on \(h\) integrate as in §71 from the cube of side \(a\). The extra one-period part costs at most \(w^{h_0} bcd/a^3\), since all lengths are at least \(a\) and this part of the upper derivative bound in each step is at most \(w^{h_0}/a^4\) times the derivative of volume. This proves
\[
             h(l;\theta)\le h(l)\le K_M\big[w(1+|\log w|)+\Delta\big]
\]
on the domain, here writing \(l\) again for the full list.

**PROVED (maximum and angular costs).** At a violating sequence repeat the maximum construction of §76.2, with the new weights and domain. Then \(L/w^k\to\infty\) as before, and
\[
          \Delta\to0,\quad a/w^M\to\infty,\quad
                      w^M d\to0,\qquad \Delta^2=o(H_*).             \tag{330}
\]
Indeed if either \(wJ\) or \(w^{h_0}I\) stays bounded below, \(w^kG\to\infty\) by (308) or (327). Further,
\[
           \Delta^2\le 2(wJ)^{k+3\tau}
                          +2(w^{h_0}I)^{k/h_0+3\tau}
                       \le 2(w^\tau+w^{(3h_0-2)\tau})w^kG .
\]
The length boundary argument is unchanged. Equation (329) holds also up to a constant on any fixed-factor modification of the lengths at the maximum, with the **original** \(\Delta\) on its right. This includes the references from (24). In particular (313) holds for any such reading at time \(u\) with \(K\Delta/u\) as the bound for the leading exponent and the correction in the cone. This observation allows a rounding on a second reading where the time is no longer shortest.

The proof of §77 uses just \(p_0+\sigma<1\), (330) and the fact that at fixed ratios the \(w^\tau\) terms vanish. It therefore again excludes bounded aspects. Equation (315) holds by its proof with \(K\Delta/a\) for \(\beta_0\) and (330). The proof of (316) uses only \(r_0-q_0<1,\ q_0-p_0<1,\ q_2-p_2<1,\ p_1<p_2\), and \(q_0\) smallest. These hold in (326). For (317) the new \(r_1\) is permitted. In (318) the proof by the centered second difference works **at any fixed-factor modified shape** with \(a\) in the bound replaced by the time \(u\) of that reading and a constant depending on the fixed factors. Indeed the neighboring times have the same upper bound up to constants and (329)–(330) control the cone and leading term. As before this is needed only if the unshifted \(h\) of that reading is nonnegative. A negative unshifted value already gives a nonpositive upper estimate.


## 84. Two folds with a variable numerator

**PROVED.** If \(A\) is bounded, §79.1 proves (320) without change, since only \(r_0\) is used and \(\sigma<1-r_0,\zeta\). If \(A\to\infty\) and \(B,D\) stay bounded, use the three-displacement argument in §80.1. It needs only \(r_i-q_0>\sigma\) and \(r_i+\sigma<3\), since the maximum density is bounded by \(K v^2 e^{-c_*v}\). These hold in (326). It remains to handle two cases, both with \(A\to\infty\):

* When \(B\to\infty\), use the single side \(b\) in the first group and \(c,d\) in the second group. Set \(m=1,n=2\).
* When \(B\) stays bounded and \(D\to\infty\), use \(b,c\) in the first group and \(d\) in the second group. Set \(m=2,n=1\).

Use independent double-exponential displacements on all three sides. Let \(z,x'\) denote the maximum absolute displacements divided by \(a\) in the first and second groups respectively. They have independent densities bounded by
\[
             K z^{m-1}e^{-c_* z},\qquad
                              K (x')^{n-1}e^{-c_* x'} .
\]
Call the sides attaining the maxima \(L_1,L_2\) respectively. In particular \(L_1\asymp b\), \(L_1/a\to\infty\) and \(L_2/L_1\to\infty\). All comparisons below at fixed \(\epsilon,x',z>0\) mean upper bounds after the limit superior on the maximizing sequence. Signs of displacements are retained when rounding. Constants may depend on finite limits of aspect ratios.

Take \(0<x'\le1\), and put
\[
        X=\max(x',\epsilon),\qquad
                  u=\min\{\sqrt X,\max(z,X)\}.
\]
We will bound the ratio of the displaced \(h\) to \(H_*\) from above by
\[
           K\epsilon^{-\sigma}(\epsilon/X)^\zeta
                   \max_{i,j}\ \left(\frac{X}{u^2}\right)^{r_i}
                                        \left(\frac{u}{X}\right)^{q_j}.
                                                                    \tag{331}
\]
Here \(i=0,1\) and all \(j=0,1,2\) can be used if \(n=2\). Use only \(j=0,2\) if \(n=1\), since the old and new middle ratios are then bounded along the sequence for each fixed choice of the parameters, and \(p_1<p_2\).

**Proof, the first group.** If \(z<X\), skip this fold. Otherwise choose a power of two \(N\ge1\) with
\[
                  \max(1,z/\sqrt X)\le N<2\max(1,z/\sqrt X).
\]
Choose odd denominators \(p\) on either side of \(N L_1/(a z)\) within distance two, or the exact denominator if odd. The fractions \(N/p\) are reduced, and \(p\to\infty\). Interpolate the displacement at \(a z\) by those at \(N L_1/p\) as in (318). Each change is \(O_{z,N}(a^2/L_1)\), hence negligible for the normalized interpolation error. The numerator was chosen so that \(z/N\) is between \(u/2\) and \(u\).

Use the first inequality of (2111) at each rounded value. It holds with this numerator and the **remaining** displacements are multiplied by \(p\), by src/build.md lines 32960–32968. The length \(L_1\) becomes \(L_1/p\asymp a u\), the time becomes \(p\epsilon a\asymp L_1\epsilon/u\), and on \(L_2\) the displacement now has absolute value \(p a x'\), taken modulo that length. At all fixed \(x',z,\epsilon\) the ratio \(p a x'/L_2\) tends to zero.

**Proof, the second group.** If \(x'\ge\epsilon\), round the shift on \(L_2\) this time with numerator 1, so as to replace the time and \(L_2\) by
\[
                      p a x',\qquad (1+o(1))L_2\epsilon/x'
\]
up to relative errors tending to zero also in the first entry. If the first fold was skipped take \(p=1\) in this formula. Indeed the new rounding denominators bracket \(L_2/(p a x')\), tending to infinity. The displacement change is \(O((pa x')^2/L_2)\), which divided by the current time \(p\epsilon a\) tends to zero. Before this second rounding the four lengths up to permutation are within fixed factors of the original lengths for fixed \(x',z,\epsilon\), so the extended (318) from §83.1 applies. After rounding use (299), dropping all remaining shifts. If \(x'<\epsilon\), just bound the current shifted sum by the unshifted one. Thus in all cases an upper bound uses ordinary lengths comparable to
\[
               a u,\qquad L_1 X/u,\qquad L_2\epsilon/X,
                              \qquad L_{\rm other}                 \tag{332}
\]
where \(L_{\rm other}\) is the only unused spatial side. In the skipped first fold, \(u=X\), so this gives exactly the required orders there too. The comparison constants in (332) can be taken independent of \(x',z,\epsilon\) after the indicated upper limit. Both successive interpolations have convex weights, so it suffices to bound each of the resulting readings. If at an intermediate step a nonpositive bound is already available it satisfies (331) directly.

**Proof, the ratios.** The scale factor increases by at most \(K\epsilon^{-\sigma}\). If \(n=2\), the first two ordered lengths in (332) are comparable to \(au,bX/u\). When \(D\to\infty\) and \(L_2=d\), the ratio at \(B\) is at most \(K u/X\) and the ratio at \(D\) at most \(K\epsilon/X\). When \(D\to\infty\) and \(L_2=c\), they are bounded by \(K(u/X)(\epsilon/X)\) and \(K X/\epsilon\). The latter bounds hold also when \(D\) stays bounded and either long side is used, by sorting the pair. In each case the ratio at \(A\) is at most \(K X/u^2\). For \(n=1\), the first two ordered lengths are again comparable to \(au,bX/u\), since \(X/u\le1\) and \(b,c\) are comparable. The third is comparable to \(c\), and the last to \(d\epsilon/X\). Thus the first of the bounds on \(B,D\) applies. Substitution in (306) proves (331). For \(x'>1\) skip the first fold and use only \(L_2\). The same estimates at \(x'=1,u=1\) give \(K\epsilon^{\zeta-\sigma}(1+x')^K\), since relative to those lengths only two lengths change by factors at most \(x'\) in either direction. This proves the claims.


## 85. The integral over the two groups

**PROVED.** For fixed \(r=r_i,\ q=q_j\) among the indices allowed in (331), integrate in \(z\) first. Then
\[
 \mathbb E_z\left[\left(\frac X{u^2}\right)^r
                              \left(\frac uX\right)^q\right]
        \ \le\ K(1+|\log X|)\big[X^{-q/2}+X^{m-r}\big],
                        \qquad 0<X\le1 .                           \tag{333}
\]
For \(z\le X\) the expression is \(X^{-r}\) and the probability \(O(X^m)\). For \(z\ge\sqrt X\) the expression is \(X^{-q/2}\). The intervening integral is at most
\[
                   K X^{r-q}\int_X^{\sqrt X} z^{m-1+q-2r}\,dz .
\]
The two endpoint powers are \(X^{m-r}\) and \(X^{(m-q)/2}\), with a possible log factor, proving (333).

For either term \(X^{-\gamma}\) in (333), \(\gamma<n-\sigma\). For \(\gamma=r-m\) this is \(r+\sigma<3\). For \(\gamma=q/2\) it follows from \(q_1<4\) for two second-group sides and \(q_2<2\) for one, with the choice of \(\sigma\). Thus
\[
   \epsilon^{-\sigma}
     \int_0^1 (x')^{n-1}(\epsilon/X)^\zeta
                         (1+|\log X|)X^{-\gamma}\,dx'\ \to\ 0 .
\]
Indeed splitting at \(\epsilon\) gives a bound by a constant times
\((1+|\log\epsilon|)^2(\epsilon^{n-\gamma-\sigma}+\epsilon^{\zeta-\sigma})\).
The integral on \(x'>1\) tends to zero by the exponential density. As in §79 use (317) as a common upper bound at each fixed \(\epsilon\) before making this estimate on upper limits. This proves (320) in the remaining cases. Consequently (315) and (316) give the same contradiction as in §81 and establish (305) with (325). \(\square\)

## 86. Proof of (323)

**PROVED.** Given \(1<p<2,\ 0<b<1\), choose \(p<k<2\), then \(k<h_0<3\) so close to \(k\) that \(h_0 b<k\). Take
\[
                  \max(p,h_0 b)<p'<k .
\]
The function \(f(x)=W(e^x)+\Pi(e^x)^{1/h_0}\) has integrable \(p'\)-th power. Indeed, the two given integrability conditions imply convergence of the corresponding coefficients to zero by §75, including \(W\) by its comparison with \(B\). Thus the larger powers are integrable. The same preceding-interval bound for \(f\) as in §82 holds. Repeat §82 with \(p'\) and this \(f\), so that the window now has \(\Pi\le w^{h_0}\). This bounds \(U\) and proves \(D\to0\). Taking \(p,b\) sufficiently close to their upper endpoints proves (324). \(\square\)

**ARGUED (where the powers enter).** In the two successive folds, the constraint from the two second-group directions is \(q_1<4\), and from all three directions it is \(r_1<3\). The one-period pressure has a coefficient of order \(A^3 B^2 D\) in the crude growth bound, whereas the pair contribution has coefficient \(A B^2 D\). The above exponents on the two pressures are consistent with these different shape costs. The argument has not established the endpoint integrals or their necessity.


## 87. Motion of one level with transverse momentum retained

**PROVED in §§87–89.** This argument uses the momentum bound even away from the small-pressure regime. Keep the three spatial periods \(b,y,c\), vary \(b\), and use physical momentum \(P=2\pi k/y\) along \(y\). Take \(b>v\), with \(v,y,c\) sufficiently large for all the inputs, including \(\delta_0 y>Q\). Use
\[
 \begin{split}
 \kappa_b(v;y,c)&=v y c[p_3(v,y,c)-p_2(y,c)],\\
 B(b)&=b y c\,p_3(b,y,c),\\
 a&=y c\,p_2(y,c)+\delta_0 y c[p_2(\delta_0 y,c)-p_1(c)],\\
 d&=\kappa_b(v;y,c)+\kappa_b(v;\delta_0 y,c),\\
 A_i(b)&=E_i(b,y,c)-B(b)+ab+d .
 \end{split}
\]
Here \(\delta_0,C_*\) are as in (1889), (1892) in the unrefereed draft. Then along local branches with the indicated label,
\[
 \boxed{\quad
       ((b-v) A_i'(b))^2+(P/C_*)^2\le A_i(b)^2 .
       \quad}                                                    \tag{334}
\]
Use one-sided derivatives on sorted lists in a fixed joint label. In particular, writing \(p=|P|/C_*>0\),
\[
 \left|\operatorname{arcosh}\frac{A_i(z)}p
          -\operatorname{arcosh}\frac{A_i(b)}p\right|
                   \le\log\frac{z-v}{b-v}\qquad(z\ge b>v).        \tag{335}
\]
The estimate is dimensionally homogeneous. The mechanism is an analytic variation of time and displacement together, followed by the use of spectral determinants. In (1017) the subtracted exponent is different. The price of retaining momentum here is a slightly larger affine majorant.

**CITED (unrefereed).** Use src/build.md lines 29551–29563 and 29595–29618 for the momentum and imaginary displacement bound, 17755–17773 for matched labels and (1083), 16652–16666 for the two-variable continuation estimate with its proof, and 16674–16713 for local analytic lists and the determinant method. For the spatial affine majorant use the decreasing \(\kappa\) in lines 16735–16748. All holomorphy assertions below refer to the limiting family. In (1083) the denominator in the **varying** coordinate is 1. All subtractions depending linearly on four-volume are carried through at the same four-volume in that estimate.

**PROVED (analytic preparation).** Set \(\kappa_y=\delta_0 y b c[p_3(\delta_0 y,b,c)-p_2(b,c)]\). We have
\[
              B(b)+\kappa_y\le ab+d .                             \tag{336}
\]
Indeed bound \(B(b)-byc\,p_2(y,c)\) by \(\kappa_b(v;y,c)\); in \(\kappa_y\) replace \(p_2(b,c)\) by \(p_1(c)\) for an upper bound and open \(b\) in the remaining density, bounding the difference by the other term in \(d\). In particular \(A_i\ge |P|/C_*\) by (1889).

Write \(Z(t,w;b)\) for \(F(t;b,y,c)\) with the physical displacement \(w\) in the \(y\) direction. Fix \(t_0>0\) above threshold. For each integer \(n\ge1\) consider
\[
              G_n(t,w;b)=e^{-nt(ab+d)-Db}Z(nt,nw;b),              \tag{337}
\]
where \(D=t_0 y c\,p_3(t_0,y,c)\) is a constant for these estimates. There is a common finite absolute bound on the following two sets, with holomorphy in the indicated complex variables.

* At real \(b>v\) use \({\rm Re}\,t-t_0>C_*|{\rm Im}\,w|\). Indeed absolute summation by (1892) bounds the modulus before the factor \(e^{-Db}\) by \(M(t_0;b,y,c)\), using (336). The latter is at most \(F(t_0;b,y,c)\le e^{Db} M(v;t_0,y,c)\) by crossing.
* At real \(t>t_0,w\in\mathbb R\) use \({\rm Re}\,b>v\). Equation (1083) bounds the modulus of the shifted sum by \(F(nt;{\rm Re}\,b,y,c)\). The bound for all real \(w\) follows from the rational fractions by normal families and real continuity, with the same bound independent of the fraction. The first estimate at zero shift now applies.

Here and below holomorphy in time and displacement on the first set follows by normal convergence on its compact subsets.


## 88. A two-variable continuation along a disk

**PROVED.** Fix complex \(t,w\) as on the first set in §87. Write \(X={\rm Re}\,t-t_0,\ T={\rm Im}\,t,\ W=C_*{\rm Im}\,w\). At this fixed pair every \(G_n\) continues in \(b\) to the sector
\[
 \phi=|\arg(b-v)|<\pi/2,\qquad
             W^2+T^2\sin^2\phi<X^2\cos^2\phi                     \tag{338}
\]
with bounds locally uniform in \(n\). In particular this sector is convex.

**Proof.** Put \(z_\pm=t-t_0\pm i C_*w\), both in the right half-plane. Choose \(0\le\alpha<\pi/2\) with
\[
       \sin\alpha=\frac{|z_+-\overline{z_-}|}{|z_++z_-|}
                 =\frac{\sqrt{T^2+W^2}}{\sqrt{X^2+T^2}} .
\]
There is a holomorphic automorphism \(h\) of the right half-plane sending \(e^{i\alpha},e^{-i\alpha}\) to \(z_+,\overline{z_-}\), respectively. In fact, for a fixed first point \(a_0\) the map \((z-a_0)/(z+\bar a_0)\) takes the half-plane to the disk with \(a_0\) at zero. The moduli at the two second points coincide by the formula for \(\sin\alpha\), so a rotation of the disk suffices. This also covers coincident points.

In (337) use \(h(\zeta),\overline{h(\bar\zeta)}\) in place of \(z_+,z_-\), recovering \(t,w\) by the two linear equations. At \(\zeta>0\) these give real time and real displacement, and for \({\rm Re}\,\zeta>0\) they lie in the first domain of §87. Thus the two separate holomorphic bounds hold with no growth in either positive real variable \(\zeta,b-v\). By the argument for (1011) on logarithms of those variables there is continuation to \(|\arg\zeta|+|\arg(b-v)|<\pi/2\), locally bounded uniformly in \(n\). More explicitly, after multiplying by Gaussians in both log variables the Fourier transforms on the real plane are bounded by \(C_\epsilon\exp[-(\pi/2-\epsilon)\max(|\xi_1|,|\xi_2|)]\), by shifting only the variable of larger frequency. Inversion, then division by the Gaussians, gives precisely this tube and agrees with both separate continuations by uniqueness. At \(\zeta=e^{i\alpha}\) the remaining condition is \(\alpha+\phi<\pi/2\), equivalent to (338). \(\square\)

## 89. The determinant and the allowed derivative

**PROVED.** With \(t,w\) fixed as in §88 put \(p_n(b)=e^{Db}G_n(t,w;b)\). On the sector (338) consider
\[
      \mathcal D(u,b)=\exp\left(-\sum_{n\ge1}p_n(b)u^n/n\right)
                                    \qquad(|u|<1).
\]
This is nonvanishing there. Its continuation in \(u\) is entire and jointly holomorphic with \(b\) throughout the sector. To see this, the Taylor coefficients in \(u\) have bounds \(C_K 2^j\) on each compact subset in \(b\). On a closed interval of the real interior the product is over the bases \(\exp(-tA_i+iw P_i)\), whose absolute sum is uniformly bounded by §87. Thus the coefficients there are bounded by \(C^j/j!\). As in the determinant argument of (1014), apply the maximum principle for the logarithm in a small upper half-disk with real diameter there. Positive harmonic measure of the diameter gives a strictly positive fraction of the factorial saving uniformly on an inner disk. Three circles propagates a positive fraction over a finite chain of intersecting disks to a neighborhood of any point of the sector. The coefficients therefore have locally uniform \(j\)-th root limit zero, proving the assertion.

At a real point \(b>v\) use a local real analytic branch of \(A_i\), on an interval of constant label. The branch is independent of \(t,w\). In a disk of holomorphy around that point,
\[
                  \mathcal D\big(e^{t A_i(z)-iwP},z\big)=0
\]
on intersection with (338). Indeed this holds by the product on the real subinterval and the intersection is convex. Nonvanishing on the unit disk forces
\[
                  {\rm Re}\big(t A_i(z)-iw P\big)\ge0 .            \tag{339}
\]
It is essential here to vary \(t,w\) only after having a fixed branch disk for the energies. The labels themselves need no complex interpolation.

Set \(z=b+i h\) with \(h>0\) small, \(\phi=\arg(z-v)\). For fixed real \(\xi,\eta\) with \(\xi^2+\eta^2<1\) and \(X>0\), use
\[
      t=t_0+X+i X\xi\cot\phi,\qquad
      w=-i X\eta\cos\phi/C_* .
\]
They meet (338). Let \(h\downarrow0\) in (339), using \(h\cot\phi=b-v\). Divide by \(X\) and let \(X\to\infty\). This yields
\[
          A_i(b)\ge \xi(b-v)A_i'(b)+\eta P/C_* .
\]
The supremum is (334). The real labels can be fixed on intervals between crossings because a finite separated group has analytic local listings, any two of which are identical or separate except at isolated crossings. The label multiset on a persistently coincident group is constant there. Taking one-sided limits proves the stated version including sorted branches. On a compact interval the finite part of a fixed ordered label list is locally obtained by sorting in such groups. Integrate first \(\operatorname{arcosh}((A_i+\epsilon)/p)\), whose absolute derivative is bounded by \(1/(b-v)\) even at a contact \(A_i=p\), then let \(\epsilon\downarrow0\). This proves (335). A finite position cannot disappear at an interior endpoint because the same estimate keeps its exponent bounded, and the separated groups persist. \(\square\)

**PROVED (additive limit).** In (116), assuming the compact-box pressure vanishing in (114), use a nonzero fixed label along \(y\). In the rescaled units, the three corrections \(-B(b),ab,d\) tend to zero uniformly on compact sets by pressure monotonicity. For fixed \(0<b\le z\) pass first in (335), then let \(v\downarrow0\). The result along each such labeled list is
\[
 \left|\operatorname{arcosh}\frac{\lambda(z,y,c)}p
         -\operatorname{arcosh}\frac{\lambda(b,y,c)}p\right|
                           \le\log(z/b),\qquad
              p=\frac{2\pi|k|}{C_* y}.                            \tag{340}
\]
The statement also holds when fixing all three labels, by the same local ordering. This improves the pair of separate requirements \(\lambda\ge p\) and (55). In particular for \(z=\gamma b,\ \gamma\ge1\), the lower bound on \(\gamma\lambda(z)\) is
\[
   \gamma\lambda(z)\ge\lambda(b)+
   \int_1^\gamma\frac{p^2}{2\lambda(ub)}\,du
   \ \ge\ \lambda(b)+\frac{p^2\log\gamma}{2\lambda(b)} .          \tag{341}
\]
Indeed (340) gives local absolute continuity and
\(\partial_u[u\lambda(ub)]\ge \lambda(ub)-\sqrt{\lambda(ub)^2-p^2}\) almost everywhere, and (55) gives \(\lambda(ub)\le u\lambda(b)\).


## 90. A simultaneous bound on all momentum-weighted heat sums

**PROVED.** For \(T>0\) write
\[
    M(T;b,y,c;\omega)=\sum_i e^{-T(E_i-\omega P_i)},\qquad
    u=C_*|\omega|<1 .
\]
Use \(z=v+\gamma(b-v)\), \(\gamma\ge1\), and
\[
 \sigma=\cosh(\log\gamma)-
        \sqrt{\sinh^2(\log\gamma)+u^2}>0,\qquad t=\sigma T.
\]
Thus \((1-\gamma\sigma)(1-\sigma/\gamma)=u^2\) and
\(0<\sigma\le1/\gamma\). With \(A_0(b)=ab+d-B(b)\) from §87,
\[
 \boxed{\quad
 M(T;z,y,c;\omega)
   \le e^{T[A_0(z)-\sigma A_0(b)]}\,M(t;b,y,c;0).
       \quad}                                                    \tag{342}
\]
The comparison also works on a sublist made with the same ordered indices within each fixed label.

**Proof.** In a nonzero label write \(x=\operatorname{arcosh}(A_i(z)/p)\). By (335),
\[
 A_i(b)\le p\cosh(x+\log\gamma),\qquad
 A_i(z)-\omega P_i\ge p(\cosh x-u).
\]
For \(l=\log\gamma\) we have
\[
       (1-\sigma\cosh l)^2-(\sigma\sinh l)^2=u^2,\qquad
       1-\sigma\cosh l\ge\sigma\sinh l .
\]
Hence \(\cosh x-\sigma\cosh(x+l)\ge u\), by the hyperbolic addition formula or squaring with the nonnegative left side. In the zero label the estimate follows from (334) integrated as a log bound, or by applying it first to \(A_i+\epsilon\). In either case \(A_i(z)-\omega P_i\ge\sigma A_i(b)\). Undo the affine corrections, exponentiate and sum to obtain (342). \(\square\)

**PROVED (finite cube).** There is a constant \(K\) depending on the common bounds such that, for \(t\) above a fixed threshold and \(S\ge2T\),
\[
  \frac{T}{S^3}\log M(T;S,S,S;\omega)
              \le\frac{t^2p_1(t)}{\gamma\sigma}
                    +K T/(S\sqrt\sigma) .                            \tag{343}
\]
In this display \(K\) is independent of \(\gamma,u\). For the zero-velocity lower bound,
\[
 \frac{T}{S^3}\log M(T;S,S,S;0)
                       \ge T^2p_1(T)-K(T/S)^2.                    \tag{344}
\]
Indeed take \(z=y=c=S\) in (342), \(v=T\sqrt\sigma\), \(b=v+(S-v)/\gamma\). Then \(S/\gamma\le b\le S/\gamma+v\), \(b\le S\), and \(v\ge t\). The individual difference estimate (1689) and its uniform consequence (1691) in src/build.md lines 26662–26699 give
\[
 \frac{A_0(S)}{S^3}
   \le \delta_0[p_2(\delta_0 S,S)-p_1(S)]+\frac{d}{S^3}
   \le K(S^{-2}+(v S)^{-1}).
\]
Also \(p_4(t,b,S,S)\le p_4(t,b,b,b)\le p_1(t)+K/b^2\). For the second bound use (179) with \(r=b/t\ge1\), \(P,B,W,G=O(t^2)\) in that notation by (1691)–(1692), and divide by \(tb^3\). Thus
\[
     \frac{T}{S^3}\log M(t;b,S,S;0)
      \le \frac{t^2p_1(t)}{\gamma\sigma}
             +K\frac{v}{S\sigma}+K\frac{Tt}{b S}.
\]
Since \(v\ge t\), \(b\ge t\), the last two errors and \(T^2 A_0(S)/S^3\) are bounded by \(K T/(S\sqrt\sigma)\). Drop \(-\sigma A_0(b)\) for (343). For (344) use \(p_4(T,S,S,S)\ge p_1(T)\) and \(p_3(S,S,S)=O(S^{-2})\). This proves the claims. \(\square\)


## 91. A restriction on the possible area law

**PROVED.** Write \(\mathfrak a=\lim_{t\to\infty}t^2p_1(t)\in[0,\infty)\), which exists by (1689). For any sequence with \(T\to\infty,\ S/T\to\infty\), put \(N=S^3/T\), \(E_*=S^3/T^2\). Then
\[
 \begin{split}
   \frac{1}{N}\log M(T;S,S,S;0)&\longrightarrow\mathfrak a,\\
   \limsup\frac{1}{N}\log M(T;S,S,S;\omega)
                          &\le\frac{\mathfrak a}{1-C_*^2\omega^2}
                         \qquad(C_*|\omega|<1).
 \end{split}                                                       \tag{345}
\]
The formula in the second line is an upper bound, with the speed constant from (1892). For fixed \(e>0,\ j\in[0,e]\),
\[
 \boxed{\quad
  \limsup\frac1N\log\#\{E_i\le e E_*,\ |P_i|\ge C_* j E_*\}
    \ \le\ \sqrt{2\mathfrak a\big(e+\sqrt{e^2-j^2}\big)} .
       \quad}                                                    \tag{346}
\]
Use \(\log 0=-\infty\). The limsup at \(j=0\) is a limit with equality. At \(j>e\) the set is eventually empty.

**Proof.** In (343) first take each fixed \(\gamma\) along the sequence, then let \(\gamma\to\infty\). The identity \(1-\gamma\sigma=u^2/(1-\sigma/\gamma)\) for \(\gamma>1\) and \(\sigma\le1/\gamma\) give \(\gamma\sigma\to1-u^2\). This gives (345) with (344) for the lower estimate. For a specified sign use the momentum weight at time \(aT\), \(a>0\), with velocity \(\pm u/C_*\), \(0\le u<1\). For the two signs together the upper bound in (346) is at most
\[
               a(e-u j)+\frac{\mathfrak a}{a(1-u^2)} .
\]
Take the infimum in \(a\), then use \(u=j/(e+\sqrt{e^2-j^2})\) or the limit \(u\uparrow1\) if \(j=e\). This proves (346). If \(j>e\), the bound \(|P_i|\le C_*(E_i+O(S))\) follows from (1889) and (1691), and \(S/E_*\to0\).

It remains to show the matching zero-threshold count. The leading position suffices if \(\mathfrak a=0\). Otherwise put \(a=\sqrt{\mathfrak a/e'}\) with \(0<e'<e\). Under weights proportional to \(\exp(-aT E_i)\), the probability of \(|E_i/E_*-e'|\ge\eta\) is exponentially small in \(N\) for every \(\eta>0\). Indeed the upper tail has log probability divided by \(N\) bounded in the limit above by
\[
              -h(e'+\eta)+\mathfrak a/(a-h)-\mathfrak a/a
\]
for \(0<h<a\), strictly negative at small \(h>0\). Use \(h(e'-\eta)+\mathfrak a/(a+h)-\mathfrak a/a\) for the other tail. These comparisons are (345) at fixed multiples of \(T\). For \(e'+\eta<e\) the count through \(e E_*\) therefore has lower log rate at least \(\mathfrak a/a+a(e'-\eta)\), by undoing the weights on the band. Send \(\eta\downarrow0\) and \(e'\uparrow e\). \(\square\)

**PROVED (comparison).** If one applies (1892) directly and uses the first line of (345), the resulting upper bound on the second line of (345) is \(\mathfrak a/(1-C_*|\omega|)\), since \(\kappa_y=O(S)=o(E_*)\). At \(\mathfrak a>0\), (345) gives a strict improvement for \(0<C_*|\omega|<1\). In particular if \(\mathfrak a>0\), every fixed threshold \(0<j\le e\) in (346) cuts out an exponentially small fraction of the count at energy \(\le e E_*\). If \(\mathfrak a=0\), this log rate does not resolve the remaining orders.

**ARGUED (limitation for the test).** This treats the area coefficient also studied in §38. Its strict positivity would make the cube inequality fail at all sufficiently large sides by (6), since then \(s^4p_1(s)\to\infty\). I have neither established strict positivity nor excluded it. Even the estimate at \(j=e\) permits a positive entropy rate when \(\mathfrak a>0\). No identification of \(1/C_*\) with the velocity of light is used.


## 92. Two reflected gaps and one shifted arc

**PROVED in §§92–98, conditional theorem.** Here is a different route to the *cube* conclusion. It uses a part of the first-gap program in the draft, including its exponential comparison of marks. It does not use its hypothesis of a small residual pressure coefficient. It replaces the spatial approximation of one likelihood at the stop in (1937) by a problem about the ordinary, unshifted density. Further below I give an input for that problem using conditional probabilities on the Wilson grids.

Fix a sufficiently large supplied physical unit \(q\) which is a multiple of four. Take \(R\to\infty\), \(2R\) a multiple of \(q\). Use the hypotheses of (1755) for one fixed \(m>0\) on these sizes with the constants of Lemma 825. Use \(D_2>8\) fixed, and take \(L\) a multiple of \(q\) with \(L\sim R^{D_2}\). Write
\[
       V=4R^2 L,\quad v=D_2+2,\quad
       g(s;L)=\log M(s;L,2R,2R),\quad
       \kappa_R(s)=4R^2s[p_3(s,2R,2R)-p_2(2R,2R)] .
\]
The heat sum with physical displacement \(z\) in the length-\(L\) direction is denoted \(S(t,z)\), with phases \(e^{izP_i}\). All tests below are on the matched trajectory.

Use a resolution \(i=i(R)\), fixed during refinement, with
\[
        h=1/d_i=R^{-a+o(1)},\qquad
        d>v+2,\qquad a>3v+2d+6 .                                  \tag{347}
\]
Here \(d\) is a real exponent, distinct from the denominators \(d_i\). Choose \(C_0>0\) fixed as a polynomial bound in (348) below. Fix an integer \(n\) so large that
\[
      2n(d-v)>C_0+2a+2d+10 .
\]
Take \(g_0>4Q+4\) a fixed integer above the threshold for (542) at \(g_0/2\). Use two opposite open time intervals, each containing a **free gap** of width \(G=n g_0\). No observation uses any links of its open interior. Take the total circumference \(t\) a multiple of \(4q\) with \(R\le t\le (K+1)R\), where \(K\) can be increased as in §447 of the draft. Put the gap centres at \(t/4,3t/4\). Take the constants even where needed for grid alignment. The measurements are the \(U_i\) readings of §212 of the draft on the remaining arcs with omissions as follows.

* Omit readings based within \(G/2+2\) of each centre. One may use whole links meeting that interval, so as to commute with reflection. Omit also readings meeting intervals of the same width about two more times, at distance \(B\) on either side of each centre. Here \(B\) is an arbitrarily large **fixed** integer, \(B>10G+100\). This separates the readings \(Y_A\) on the two bands near the first gap from all the remaining readings. Use \(Y_B\) for their reflected copies about time zero. Subscripts \(A,B\) on measurements or gaps will always refer to the two main gaps. All these rules commute with time reflection, including reversal of temporal links.
* More explicitly, near a main gap take all remaining readings at distance \(<B\) from its centre, with the omissions just stated. They can be generated in a slab of width \(2B\) and the readings of the complement can be generated outside it. In fact the extra omissions leave room on both sides of its end cuts. Each entire connected measured band uses the ordinary joint sampling rule. Disjoint forward cones can be sampled independently given the bare path. The total physical radii of the forward cones go to zero as \(i\) increases, by (509), (535) and the scope argument in src/build.md lines 16164–16170. The same construction will allow increasing the constant 2 in the omissions. The secondary omissions are for separation of randomizations.
* Write \(Y\) for the total observed list and \(p(Y)\) for its probability density against product probability Haar in the ordinary time torus at \(t\), before taking mesh limits. Let \(T\) translate the readings on the arc from the first main gap to the second by one spatial cell, leaving the other arc unchanged. Its sign is chosen so that \(p(TY)\) is the density obtained by putting \(+h\) in the first gap and \(-h\) in the second, as in §94. These are only spatial translations of entire time bands.

Here is the unproved input for this theorem. It concerns the following *ordinary log density* at these geometries. In the condition allow a scalar \(c\) and a sum \(J_0\) of functions of the readings,
\[
 \begin{gathered}
 \|\log p\|_\infty+|c|+\sum_{\varphi\ {\rm in}\ J_0}\|\varphi\|_\infty
                      \le R^{C_0},\\
 \mathbb E_p|\log p-c-J_0|\le R^{-2a-2d-10}.                       \tag{348}
 \end{gathered}
\]
Each term has time and longitudinal diameter \(o(R/\log R)\), with arbitrary transverse extent. Require the sum to be invariant under the common spatial grid translations and under time reflection through zero. Equivalently, average the terms over those symmetries. They preserve the input and do not increase the sum of the bounds. In applying this requirement one can take real functions. It suffices to have (348) along arbitrarily fine matched choices, for each sufficiently large \(R\) and the indicated \(t\)'s. In fact it need only hold at the rounded stop of §93. The constants in (347) and the bound in (348) must be independent of the widths chosen after them. Fixed prefactors depending on the widths are harmless. More generally one can use any choices satisfying the displayed inequalities with slack.

**Conclusion.** Under (1755) and (348) along any such unbounded sequence,
\[
                            \mathfrak a=0 .                       \tag{349}
\]
If the sequence has bounded successive ratios, then \(W(s)\le C e^{-cs}\) throughout the tail and \(D(s)\to0\). In particular it suffices to use dyadic \(R\). Only the upper endpoint of the spatial \(x\) interval in (1755) is as large as \(D_1 R^2\log R\). No gap at a displaced coupling is used. The hypothesis (348) is for **two short missing bands and their separating omissions**. There is no spatial localization hypothesis on a score and no hypothesis about sensitivity of an individual reading to a translation of its input.

**ARGUED (mechanism).** A change of coordinates shifts all observations on one arc. Only interactions across the two cuts can contribute to the log change. Reflection makes the costs at the cuts equal in law even conditionally on the reflecting planes. Thus a good approximation of their sum gives a good approximation at each cut. The comparison of probabilities needed to use a log on atypical configurations comes from subdividing a positive time interval. A spatial translation can be placed in *any* one of the subintervals, so a failure of a probability comparison costs a product of the corresponding bad kernels. This last step will also allow a different displacement in the far closing path.


### 93. The stop when the area coefficient is positive

**CITED (unrefereed).** Use src/build.md lines 26850–26855 for the middle bound of (1703), 27545–27572 and 27578–27622 for (1754)–(1757), 28151–28185 for (1798)–(1799), 28129–28134 for (1797), 29551–29563 for (1889) and 17755–17773 for the matching of the momentum labels. For the uniformity for marks use lines 27707–27734, 29824–29826 and 29987–30000. The last of these is (1921), originally applied in a failure alternative. Here is why its proof and the necessary stop work just with \(\mathfrak a>0\) and (1755), with no assumption on a gap in a reconstructed theory.

**PROVED.** If \(\mathfrak a>0\), (1703) gives \(\kappa_R(R)\ge cR\). Put \(L_0=D'R^2\), increasing \(D'\) in (1799) to cover the lower cutoff of (1757). With a fixed \(0<\epsilon<1/100\), there are unique stops \(u_0,u\) defined by
\[
                       g(u_0;L_0)=g(u;L)=\epsilon .
\]
Both lie between \(R\) and \(KR\) by (1798)–(1799), strict decrease and the lower bound at \(R\). At \(u_0\) the heat through \(\Lambda=4\lambda\), excluding the leading position, is \(>\epsilon/2\) by (1754) at \(T=R\), since the left bound in (1757) is only polynomial. By (1799),
\[
                        g(u;L_0)\sim \epsilon L_0/L.
\]
Thus \(\Delta=u-u_0>0\) tends to infinity, since the heat through \(\Lambda\) at \(u\) is at least \((\epsilon/2)e^{-\Lambda\Delta}\). The heat at \(u\) above \(2\Lambda\) is at most \((e^\epsilon-1)e^{-2\Lambda\Delta}\), hence a vanishing fraction. Increasing \(u\) by any nonnegative bounded amount retains a fixed positive fraction of the excited heat there. Use (1799) at \(L_0\) and \(L\) once more. This proves, for the first multiple \(t\) of \(4q\) above \(u+10B+10G+10\),
\[
        M_L(t)-1\ge c>0,\qquad M_L(u)=e^\epsilon .                \tag{350}
\]
All constants such as the lower bound here may depend on the fixed widths. The inequality \(t\le(K+1)R\) holds eventually. For positive mesh approximants we can use \(M_L(t-r)\le2\) on the fine tail for all \(r\le 10B+10G+5\).

Put \(z_*=L/\lfloor L/(2KR)\rfloor\). Then \(2KR\le z_*\le 3KR\). In (1797) take \(x=z_*\), \(b=tL/x\asymp L\). The log on the right after the two-direction subtraction is \(b\kappa_R(x)+g(b;x)\). The first term is exponentially small by (1798), the second by the gap at \(x\) and \(g(x;x)\le C_m R^2\) from (1798). Thus \(|S(t,z_*)-1|\le C e^{-cR}\). By symmetry the sums are real. It follows that
\[
       \sum_i P_i^2 e^{-tE_i}\ge c/R^2,\qquad
       \sum_i (P_i^2+P_i^4)e^{-tE_i}\le C .                        \tag{351}
\]
For the first estimate use \(1-\cos w\le w^2/2\). For the second use \(|P_i|\le C_*(E_i+\kappa_R(\delta_0 L))\) and (1798), (350). In particular for \(z=R^{-d}\), with \(a,d\) as in (347), in the limit
\[
  |S(t,h)-S(t,0)|\le C h^2,\qquad
  S(t,z-h)-S(t,z)\ge c h z/R^2 .                                  \tag{352}
\]
Indeed on \(z-h\le x\le z\), \(-\partial_x S(t,x)\ge c x/R^2-C x^3\). On the grids use displacements converging to these, passing with slack by (1082). The moment estimates are needed only in the limiting spectrum.

Write \(\mathcal M_z\) for the positive path measure with total mass \(S(t,z)\), obtained by using the normalized mesh transfers with shift \(z\) in the time closing. A function supported on a specified short time slab is read with the closing away from the slab. For any mark \(J\) of bound one with the indicated slab of width \(\le R/8\) and longitudinal extent \(o(R/\log R)\),
\[
       \left|\mathcal M_z J-S(t,z)\, j(J)\right|
                                         \le C e^{-cR}            \tag{353}
\]
on sufficiently fine meshes with slack, uniformly in the mark and displacement, with \(j(J)\) the vacuum diagonal. Indeed (1768) is bounded by \(C e^{-cR}\) by exactly the argument at lines 27726–27734: the long reading uses the first gap at \(t\), and \(L\) is large enough for the long period estimate of Lemma 275. In that expression the leading weight is at least \(1/2\) by (350). Hence one may move the centering to its diagonal with bounded loss and apply Schwarz just to the diagonals, with the translation phases of modulus one. This is (353). Integrate local randomizations before using the argument. It allows sums with total absolute bounds polynomial in \(R\). In taking mesh upper limits all widths and displacements here concern fixed \(R\).

### 94. A comparison of positive paths at shifted joins

**CITED (unrefereed).** Use the normalized symmetric positive mesh transfer of src/build.md lines 29889–29914, the convention of 30094–30098 and the frequency truncation of lines 30100–30118. The joint lists required there were specified in §93. The letters \(K_s\) in the following argument mean the positive normalized time kernels, not log corrections. A superscript on a kernel indicates one spatial displacement in the join. Choose the orientation of \(+\) so that the resulting signed change of the closing argument is \(-h\). It does not affect (352).

**PROVED.** Let \(K=K_{g_0}\) and use the actual mesh grid displacement \(r\) with \(|r|\le1\). If
\[
             K^{\rm bad}(x,y)=
               K(x,y)\,\mathbf 1_{\{K^r(x,y)<(3/4)K(x,y)\}},
\]
then
\[
                 \|K^{\rm bad}\|\le C\big((V r)^2+e^{-cV}\big).
                                                                    \tag{354}
\]
Indeed, on this event \(K^{-r}\) might be large. To bound its cost, one needs the second difference at a **larger** shift or a Taylor estimate, not the second difference at \(r\) alone. Use positivity of \(K^{k r}\) for a fixed integer \(k>4\). Pointwise on the event
\[
         K^{kr}-K-k(K^r-K)\ \ge\ (k/4-1)K .
\]
The integral of the absolute value of the left side against \(f(x)g(y)\), for arbitrary nonnegative unit \(L^2\) functions, is at most \(C_k((V r)^2+e^{-cV})\). To see it, test the signed kernel against those functions and any measurable factor of modulus at most one. In the spectral expansion, the integrated absolute contribution above energy \(A V\) for large fixed \(A\) is at most \(e^{-g_0 A V/2}M_L(g_0/2)\le e^{-cV}\), by Schwarz on each endpoint. Below that cutoff all physical frequencies have modulus \(\le C V\) on the fine tails by (1889), (1798) and joint convergence, first retaining whole clusters at a slightly larger separated energy cutoff. On the real displacement grid the complete test has modulus \(\le1\) by positivity and contraction. The truncated trigonometric polynomial therefore has first and second derivative bounds \(CV,CV^2\) on the line. In detail its modulus at imaginary height \(b\) is at most its real supremum times \(e^{CV|b|}\) by the Laurent polynomial maximum principle. Cauchy at radius \(1/(CV)\) bounds the derivative by \(O(V)\) times that supremum, so comparison with the grid bounds the supremum by 3 for sufficiently small spacing. Taylor's formula proves the assertion. Supremizing over the extra factor gives absolute variation. This proves (354) by domination for arbitrary endpoint vectors.

On the time circle replace the ordinary transfer in one main gap by its shift, or do so in both gaps with opposite shifts. Keep any measurements and exterior variables outside the open gaps, with their sampling rules in their original coordinates. For the pair of gaps this gives precisely \(p(TY)\) when \(r=h\): translate the whole intervening arc back in the path integral, using invariance of the spatial products, kernels and common forward rules under a grid cell shift. The two outward joins change in opposite directions. The integral without a measurement is unchanged for the pair. Denote the two positive measures on exterior data by \(Q_0,Q_r\), before and after shifting, without dividing by the time trace. A further closing shift away from the gaps, if any, can be kept common to both. For any event of the exterior data,
\[
 \begin{split}
       Q_0(E)&\le C Q_r(E)+C_n\big((Vr)^2+e^{-cV}\big)^n,\\
       Q_r(E)&\le C Q_0(E)+C_n\big((Vr)^2+e^{-cV}\big)^n .          \tag{355}
 \end{split}
\]
The constant multiplying the other measure can depend on \(n\). The estimate also holds with \(3/4\) replaced by any fixed number in \((0,1)\), changing constants.

To prove the first inequality, divide each gap into \(n\) consecutive free intervals of width \(g_0\), retaining the intermediate slices in the integration. For each \(j\) one can put the shift in just interval \(j\), in both gaps when using two, by commutation and the semigroup law. If at one such choice all the inserted kernels are at least \(3/4\) times their unshifted kernel, comparison costs at most \((4/3)^2\) for that choice. Sum these \(n\) bounds. Otherwise for every \(j\) at least one bad kernel must occur. Take the union over at most \(2^n\) assignments of one such kernel to each \(j\). Drop the test, retain the bad kernels and use (354) for their product. Indeed, in the trace, all remaining positive free pieces of lengths \(s_k\) have total length \(s=t-ng_0\). With Schatten exponents \(s/s_k\) they cost in product at most \(M_L(s)\le2\), since the unitary translations cost one. This proves the first bound. For the second start with the shifted joins and undo the shifts. Equivalently one can use coordinates with the original shift in any one place in each gap and compare the trial shifts by \(-r\). The extra displacement remains a fixed unitary in the trace norm bound. The same proof applies to any such single free interval of total length \(G\) in the complement of a test.


### 95. The log change to first order

**PROVED.** Let \(P\) be the normalized observed law at zero displacement. Use \(P_{r,s}\) for the measures with the two extra main gap displacements \(r,s\), divided by the *same* \(M_L(t)\), so \(P=P_{0,0}\). The final sampling noise makes the densities strictly positive. Put \(\varepsilon=Vh\). Then
\[
 \begin{split}
 \mathbb E_P\left|
      \log\frac{p(TY)}{p(Y)}
       -\frac{d(P_{h,0}+P_{0,-h}-2P)}{dP}\right|
        \le C\varepsilon^{3/2}+C R^{-2a-2d-5}.                     \tag{356}
 \end{split}
\]
The estimates here and in the next steps hold for all sufficiently large eligible \(R\) and sufficiently fine meshes, with (348) imposed where used.

For clarity, the variation estimates on the pair of displacements are
\[
 \begin{split}
 \|P_{h,-h}-P\|_{\rm var}&\le C Vh+C e^{-cV},\\
 \|P_{h,-h}-P_{h,0}-P_{0,-h}+P\|_{\rm var}
                           &\le C(Vh)^2+C e^{-cV},\\
 \|P_{\pm kh,\mp kh}-P\mp k(P_{h,-h}-P)\|_{\rm var}
                           &\le C k^2(Vh)^2+C(k+1)e^{-cV}
                                      \qquad(k=1,2,\ldots).       \tag{357}
 \end{split}
\]
Use the truncation argument of (354) on one free \(g_0\) interval in each gap. For a direct justification of the absolute tail bound with two gaps, replacing one by the tail costs at most twice the scalar tail estimate there against any bounded test. Indeed the positive remaining kernel from end to end has operator norm \(\le1\), and one integrates against the moduli of a pair of \(L^2\)-normalized eigenfunctions for each tail term. In performing both replacements the term with two tails can be bounded by the product of the two scalar tail sums by the same argument on the two remaining positive pieces. Thus one can equivalently expand by inclusion and exclusion. On the displacement grids the full bounded test costs at most one, since \(|S(t,z)|\le M_L(t)\) and the path integrals at real grid displacements are positive. The two-variable trigonometric polynomial has the stated derivative bounds through order two by doing the supremum comparison in each coordinate and applying Cauchy in both. Integrate derivatives for (357). The variation norm throughout is the integral of the absolute density.

Let \(w=p(TY)/p(Y)\). By (355) both \(P\) and \(wP\) give mass at most \(C_n(\varepsilon^2+e^{-cV})^n\) to the set where \(w\) is outside \([1/(2C),2C]\), taking \(C\ge1\) as the comparison constant. For example on \(w<1/(2C)\) the \(C Q_r\) term can be absorbed, and on \(w>2C\) use the other comparison. On these exceptional sets \(|\log w|\le2R^{C_0}\) by (348), which the choice of \(n\) pays for. On the remaining set use \(|\log w-w+1|\le C_n(w-1)^2\). There we need only integrate a truncated square. For \(k=\lceil\varepsilon^{-1/2}\rceil\) positivity at the two extrapolated displacements in (357) gives
\[
             \mathbb E_P (|w-1|-1/k)_+
                      \le C k\varepsilon^2+C e^{-cV}.
\]
In fact on the part \(w-1>1/k\) the linear approximation at \(-kh\) would have negative density, and use \(+kh\) for the other sign. Now use the first line of (357) to integrate \(|w-1|/k\), and boundedness on the retained set for the excess. This gives \(O(\varepsilon^{3/2})\) for the truncated square. The middle line of (357) finishes (356).

### 96. Separate the two gaps in the observations

**CITED (unrefereed).** The following uses the *interior* screening estimates of src/build.md lines 30061–30077 and 30183–30201, based on 27750–27790. These estimates concern layers inside measured bands. They do not assert the missing spatial estimate *through an unmeasured band* that occurs below.

**PROVED.** There is a real function \(H_A(Y_A)\), \(|H_A|\le1\), and its time reflection \(\theta H_A\) on \(Y_B\), such that
\[
 \begin{split}
 \|P_{h,0}-P-H_A P\|_{\rm var}
 +\|P_{0,-h}-P-(\theta H_A)P\|_{\rm var}
                     &\le C\varepsilon^2+O(R^{-N_0}),\\
 \left|S(t,z-h)-S(t,z)-\mathcal M_z H_A\right|
                     &\le C\varepsilon^2+O(R^{-N_0}).              \tag{358}
 \end{split}
\]
Here \(N_0\) can be any fixed power. Use the second formula for grid \(z\), in particular zero, with the closing away from the first slab. The first line concerns **the whole measured list**.

Indeed take the \(2B\)-wide slab with the first gap. Write \(u'=t-2B\), \(v_*(x)=\sqrt{K_{u'}(x,x)}\). Use the probability \(\Pi_r\) with these factors at its two ends and displacement \(r\) in the gap. Its mass before normalization is the same \(Z\in[1,2]\) for all \(r\), by translation invariance and (1913) in src/build.md lines 29889–29914. Let \(p_r^A\) be the law of its two bands. As in (1936), the joint law of the two endpoints and the bands differs in variation by \(O(R^{-N_0})\) from
\[
                        q_-(Y^-)\,q_+(Y^+)\,p_r^A ,
\]
where the kernels do not depend on \(r\). To be explicit about widths, the two separating layers can be put in the middles of the bands, at distance at least a fixed positive fraction of \(B\) from both the free gap and the outer ends. In (1927) use cell size \(s_i=d_i^{-\delta}\) and an embedded ball of radius \(\lfloor c B/s_i\rfloor\) in cell units, with \(c\) small. By the proof at lines 30067–30073 and 30201 the bound is polynomial in \(R,d_i\) times \(\exp(-c' B/s_i)\), enough for every fixed power. The marginal law on either side of the free gap is independent of \(r\). These are exactly the layer comparisons in the proof of (1936). The separation argument conditions on a complete layer, so both the unknown free gap and the other endpoint can be included as remote data. Nothing requires a ball touching an edge to be covered. The time grid and all three spatial periods are aligned at level \(i\).

Take \(H_A=\min(2,dp_h^A/dp_0^A)-1\). Positivity of \(p_{-h}^A\) and the second difference estimate at \(h,0,-h\) give
\(\|p_h^A-p_0^A-H_Ap_0^A\|_{\rm var}\le C\varepsilon^2+C e^{-cV}\),
as in (1931), lines 30120–30132. The estimate for the slab uses just (354)'s Taylor proof with endpoint norms \(\|v_*\|\le\sqrt2\). By the common kernels the same approximation holds on adjoining the two endpoints at additional cost \(O(R^{-N_0})\). For the full observed law append the exterior bridge with its own observations. Its kernel, tested with any mark of bound one including dependence on \(Y_A\), has modulus at most \(K_{u'}(y,\tau_z x)\), so after dividing by \(v_*(x)v_*(y)\) its modulus is at most one by the half-time Schwarz inequality. Multiply by \(Z\) and for the normalized statement divide by \(M_L(t)\). The extra omissions ensure no forward draws are shared across this cut. This proves the first comparison for \(A\) and the second line of (358). Time reflection through zero carries \(+h\) into \(-h\) at the other gap by kernel symmetry and translation invariance. Using reflected forward laws proves the comparison at that gap too. No lower bound on a pointwise microscopic transition density occurs in the error.


### 97. Reflection isolates the error on one slab

**PROVED.** There is a sum \(J_A\) of ordinary bounded measurement marks near \(A\), each with longitudinal diameter \(o(R/\log R)\) and time width at most \(R/8\), with total bounds \(\le 2R^{C_0}\), for which
\[
              \mathbb E_P|H_A-J_A|
                    \le C\varepsilon^{3/2}+O(R^{-2a-2d-5}).        \tag{359}
\]
First, (348) implies
\[
  \mathbb E_P\left|\log[p(TY)/p(Y)]-J_0(TY)+J_0(Y)\right|
                                           \le C R^{-2a-2d-5}.
\]
For the term with argument \(TY\) use (355) for the inverse transformation, applied to superlevel events of the error. Integrate the probability bounds up to \(R^{C_0}\) and use (347). The term with argument \(Y\) is direct.

In the sum symmetrized over spatial translations, each orbit whose support is wholly in the translated arc has zero change on summation. The same holds trivially for the other arc. Every remaining term lies near just one of the two gaps. Here it is convenient to use the supports explicitly specified by the formulas for the terms, reflecting and translating the supports as well when symmetrizing. Reflection through zero preserves the moved arc, hence commutes with \(T\). Thus
\[
              J_0(TY)-J_0(Y)=J_A+\theta J_A
\]
with the indicated bounds. The support of the *whole* sum \(J_A\) in time lies within \(o(R/\log R)+O(B)\) of the first centre. Also the strip locations for its individual terms are enlarged by at most the shift \(h\) in taking differences. Combine (356), (358) and this identity. For \(U=H_A-J_A\) the result is
\[
                        \mathbb E_P|U+\theta U|
                         \le C\varepsilon^{3/2}+O(R^{-2a-2d-5}).
\]
Under the ordinary positive torus measure, conditional on the bare spatial slices at the two reflecting planes, these two real variables are independent with the same distribution. Indeed the two paths are independent conditional bridges between the same two slices, read from time zero towards the antipode, and the measured functions are strictly inside the respective halves. The sampling kernels after reflection agree and their randomizations can be taken independent. If \(m_0\) is the conditional mean, Jensen bounds \(\mathbb E|U+m_0|\) by \(\mathbb E|U+\theta U|\), and \(\mathbb E|m_0|\) by half that bound. This proves (359). In particular a difference of two undetermined global functions of opposite signs cannot be discarded solely because the two supports are far apart. Here the reflection pairs the two errors with the **same** sign.

### 98. Detecting the curvature by a second, small displacement

**PROVED.** Apply (355) to a free length \(G\) in the complement of the entire support of \(U\), where only the underlying transfer is needed. For \(z=R^{-d}\) with grid rounding, using the supremum bound on \(U\) and (347) gives
\[
              \mathcal M_z |U|
                       \le C\varepsilon^{3/2}+O(R^{-2a-2d-5}) .
\]
Indeed the discarded term is at most \(C_n(1+R^{C_0})[(Vz)^2+e^{-cV}]^n\). The total mass of the ordinary measure is at most two. Apply (353) to \(J_A\), and (358) to \(H_A\). With a scalar \(j\) independent of the displacement on each mesh,
\[
             S(t,z-h)-S(t,z)=j\,S(t,z)
                   +O\big(\varepsilon^{3/2}+R^{-2a-2d-5}\big).     \tag{360}
\]
This holds also at \(z=0\). In that instance use the first bound in (352), passing with slack on the fine meshes and using \(S(t,0)\ge1\). It follows that
\[
               |j|\le C(h^2+\varepsilon^{3/2}+R^{-2a-2d-5}).
\]
At \(z=R^{-d}\) this contradicts the second bound in (352) since
\[
                 \varepsilon^{3/2}/(h z/R^2)
                        =R^{3v/2-a/2+d+2+o(1)}\longrightarrow0 ,
\]
and both other errors have the same required little-oh property. This proves (349).

For completeness suppose the eligible sizes have bounded successive ratios. By (1798), after decreasing the fixed gap bound, (1695) is satisfied at these sizes through \(R^5\). By (1701) and (349), \(\kappa_R(R/8)/R\to0\). Thus (1696) and the middle inequality in (1703) give \(W(2R)\le C e^{-cR}\). Here the cited bounds are src/build.md lines 26766–26818, 26831–26838 and 26850–26855. By pressure monotonicity the result extends with smaller exponent to the full tail. Now §47, or its log-length integral with \(W\) integrable, gives \(D(s)\to0\). This last passage is to the requested cube sums, independently of what conclusion one could draw about a local vacuum on just a subsequence. \(\square\)

**PROVED (what the subdivision gives separately).** Under the heat and momentum assumptions of §§93–94, the argument of (355) works for a free interval in the closing path of a test also when there are no measurements at all. In particular it transfers probabilities smaller than any prescribed power, with only a fixed multiplicative loss and a higher power of the small displacement as an additive error. With a lower threshold on the available time in (542) one has to increase the fixed physical time allowed for the free interval in terms of that power. See §104 for removing this restriction. This statement uses neither (348) nor a local stress representation.


## 99. The density before the omissions, at the required periods

**CITED (unrefereed).** For this section use the additional matched history inputs in the draft, including the schedule requirements there. They include src/build.md lines 8087–8114, 12193–12201, 15194–15203, 15252–15272. In (925) the allowed lengths are obtained by doubling from a supplied cube, which is inconvenient at (350). I first give the needed extension to integer multiples. The positive path argument used below is an extension of src/build.md lines 11993–12075, 12080–12114 and 12128–12167, in their notation. No construction on an arbitrary nonsupplied rectangle is inferred directly from a construction on the supplied cube.

**PROVED.** In (742) allow a change from \(2t_0\) to \(2k t_0\) for *any* integer \(k\ge2\). Here \(t_0\) denotes the \(t\) of line 11993, in step units, not the time circumference in (350). With \(S_s\) the average of the local rule over \(s\) sites, the new estimate for a finite real measurable rule of that theorem is
\[
 \Pr_{2kt_0}\{|S_{2kt_0}|>15\delta\}
       \le C k^C M^C\left(
        \Pr_{2t_0}\{|S_{2t_0}|>\delta\}^{c k^{-C}}
                           +e^{-c t_0 k^{-C}}\right).             \tag{361}
\]
Constants are absolute. The same \(M=Z_{2\lfloor t_0/32\rfloor}\) and \(w\le t_0/8\) suffice.

**Proof.** Denote the probability on the right by \(\varepsilon_0\). Keep all interior and junction allocations normalized by \(2t_0\). Use \(d\mu,k_s,m_x,g(x)\) of lines 12015–12025, in particular \(k_s\le1\) on the positive integer lengths at least \(2\lfloor t_0/32\rfloor\), \(\int g^2 d\mu\le M,\ \int g\,d\mu\le M\). For the junction mixed difference \(D_x\) of lines 12049–12054 and \(B(u)\) of line 12029 the reflected four-bridge bound of lines 12140–12146 gives
\[
 \int \mathbf 1_{\{|D_x|>4\delta\}} B(u)\,
           d\mu(x)d\mu(v)\prod_{j=1}^4 m_x(dp_j)
                                 \le C M\sqrt{\varepsilon_0}
\]
on the entire short-circle range of \(u\). This step has no long period in it. In (737) the product at \(2t_0-w\) can be replaced by the product at \(k t_0-w\), with upper bound \(C(\xi^{c k^{-C}}+e^{-c t_0 k^{-C}})\). In fact after reaching the disk of normalized centre 2 and radius \(1/10\) in the proof at line 12039, continue with centres \(b\) increasing by the factor \(1+1/40\), or by the smaller last step to \(k\). A disk of radius \(b/20\) with a small bound gives a small bound to a fixed positive power on the disk of radius \(b/8\), by three circles with outer radius \(b/4\) and the bound one. It contains the next disk of relative radius \(1/20\). Thus \(O(1+\log k)\) steps suffice.

On the long circle use \(2k\) consecutive arcs of length \(t_0\). At a cut \(x\) let \(y,z\) be its adjacent cut states and \(v\) the opposite cut, now at \(k t_0\). Their four-state density is as at lines 12100–12109 with the two middle lengths changed to \((k-1)t_0\) and normalizer \(Z_{2k t_0}\). For four independent length-\(w\) initial fragments given these cuts, each with either of the two laws \(\nu_{xy},\nu_{xz}\) of line 12082, the single-fragment marginal with \(x,v\) is
\[
 d\mu(x)m_x(dp_j)\, k_{kt_0-w}(\ell(p_j),v)
                 k_{kt_0}(v,x)\,d\mu(v)/Z_{2kt_0}.
\]
This uses just composition, also when the same neighboring state is chosen more than once.

Discard \(g(x)>N\), the two adjacent kernels at \(x\) below \(\lambda\), or any of the four new kernels \(k_{kt_0-w}\) below \(\lambda\). As in lines 12104–12109 the probability cost is at most \(C M^4(N^{-2}+\lambda)\). On the remainder, pay \(\lambda^{-8}\) to remove the four denominators and insert the four new kernels. Integrate \(y,z\) using their base mass. Separate the part where the average of \(B(u)\) exceeds \(\xi\) and use the short-circle bound there. On the rest use the continuation just proved. This bounds the probability of \(|D_x|>4\delta\) by
\[
 C M^4\left[N^{-2}+\lambda+
   \lambda^{-8}\left\{\sqrt{\varepsilon_0}/\xi+
        N^4(\xi^{c k^{-C}}+e^{-c t_0 k^{-C}})\right\}\right].
\]
Take \(\xi=\varepsilon_0^{1/4}+e^{-t_0}\) and \(N^{-1}=\lambda=\xi^{c k^{-C}/32}\), decreasing \(c\) to be at most one. Use the trivial estimate if \(\xi\ge1/2\).

Finally use the random allocations in (743), lines 12152–12167, on every actual arc. The second moment of the change of its law from the short circle is \(Z_{2t_0}Z_{(4k-2)t_0}/Z_{2k t_0}^2\le M^2\) by the same cancellation as in line 12092. Hence each random allocated interior exceeds \(3\delta/2\) with probability at most \(M\sqrt{3\varepsilon_0}\). At each cut the three mixed differences there bound the remainder by \(6\delta\) except on the events just estimated. The \(2k\) interiors and \(2k\) junctions are summed with factor \(1/k\) to recover \(S_{2kt_0}\). The resulting threshold is \(15\delta\), and a union bound gives (361). \(\square\)

**PROVED (full readings).** Take geometry \(D=(t,L,2R,2R)\) with the lengths of §92, all multiples of \(q\), and use the common history rules of the supplied \(q\)-cube. Let \(\rho_i\) be the density of **all** the \(U_i\) readings. For some finite \(a_*\), we can take any sufficiently large fixed \(a\ge a_*\) in (347) by choosing the first \(i\) with \(b_i\ge g_G a\log R\). In fact \(b_i=\bar\beta+g_G\log d_i\) with next increment \(o(b_i)\), by the schedule in lines 8087–8095. There is a scalar \(c_i\) and a sum of common local functions \(L_i\) with
\[
  \mathbb E_{\rho_i}|\log\rho_i-c_i-L_i|\le e^{-R^\eta},\qquad
     \|\log\rho_i\|_\infty+|c_i|+\sum_{\varphi\ {\rm in}\ L_i}
                                  \|\varphi\|_\infty\le R^{C_1}. \tag{362}
\]
Here \(\eta>0\), \(C_1\) is finite depending on \(a,D_2\) and the fixed matched data, and the physical radii in \(L_i\) are \(o(1)\). No omission widths have been chosen.

**Proof.** Apply (361) one axis at a time, directly from \(q\) to the requested multiple. The proof of (745), src/build.md lines 12169–12191, now gives that estimate with changed constants. Indeed there are at most four changes, with \(k\le R^C,\ \log M\le C R^C\) by (542) at the shorter step count, \(t_0=q d_j/2\) at a centre level \(j\). Thus the product of the exponents is \(\ge cR^{-C}\) and the factors cost at most \(e^{C R^C}\). The seed resampling and weaker symmetry argument in lines 12189–12191 uses only single local tests under lengthening and applies unchanged. The product grid aligns at every level in this use.

Now use the proof of (925), lines 15254–15272, with \(P=R\) and its geometry power larger than \(D_2+1\). Its local reference estimates, the collars of (747), the chain of (748) and its small-error comparison for consecutive levels require just the polynomial size bounds, common charts, the single local comparisons and the stated (745). Specifically the collar transfer uses four single-axis lengthenings with exponent at least \(1/16\), not a change of period of a signed sum. For the latter change of period, in (750), we have just supplied the extension of (745). The losses are \(R^C,\ e^{C R^C}\) and raising the error to a power \(\ge cR^{-C}\), as in line 15272. They are absorbed for all \(b_j\ge g_G a\log R\) by choosing \(a\) sufficiently large. At the bare level the remaining difference is the scalar vacuum normalization. Telescoping gives (925) in these geometries. The local radii and suprema follow from (920). The final noise comparison (496) bounds \(\|\log\rho_i\|_\infty\) by \(C b_{i+1}\) times the number of links, since the Haar base is a probability. The scalar in (925) is bounded by the suprema of the two random terms plus one, by its high-probability estimate. This proves the polynomial bounds and converts the probability estimate to (362). \(\square\)


### 100. Removing an exact ambiguity of the SU(2) conditionals

**PROVED on the matched history inputs.** Use the defining SU(2) Wilson law, with nontrivial central element \(-1\). At each of the six omissions choose one time plane through a row of temporal bonds, say just above its centre, so that on *each* level it cuts the bonds going from the central time to the next time. One may use a point strictly inside the first bare time step. Simultaneously multiply all temporal links crossing that plane, on every level, by \(-1\). Leave the tags unchanged. The complete law is invariant under these six independent operations. The entire measured list is unchanged.

Indeed the bare plaquettes contain an even number of such links. On each patch meeting a cut, the action on links is a gauge transformation with values \(1,-1\) on opposite sides. These values are consistent on restriction to the coarser centres in that patch. The paths in a connector acquire exactly the endpoint signs. The minimization, frame choices, branch indicators and tag probabilities are unchanged or transformed by the same endpoint rule, and the noise factors are unchanged. For these kernel properties use src/build.md lines 8108–8114, 8267–8277 and 12199–12201 (unrefereed). On patches not meeting the cut the action is trivial. The assertion is local on each factor, so a gauge function on the entire torus is not required. As \(i\) increases, the patch radii above the stop are arbitrarily small. The invariance applies to the marginal density \(\rho_i\) and to the conditional given the measurements. Average (362) over the six flips so each local term there is separately invariant under their action. This preserves its support and bounds.

Here is one representation of the missing coordinates after this identification. Keep every unmeasured \(U_i\) bond off the six planes. On each plane keep its crossing bonds modulo sign, together with the **relative** signs between all spatial nearest neighbors on that plane. Use a Borel section of the two-element quotient, for instance choosing the quaternion representative whose first nonzero component in a fixed ordered real basis is positive. The two parts of a Haar bond are then an independent quotient Haar variable and a fair sign by invariance under negation. A collection of relative signs is admissible if it is the set of pairwise products along the edges of some vertex sign assignment. On a connected plane that assignment is unique up to the common sign, by following paths. Thus the missing data \(Z\) in this representation determine the full list, together with \(Y\), up to exactly the removed actions. Inside any fixed rectangular chart about a term of (362), a connected enlargement on each intersecting plane is sufficient to read that invariant term. There is no search to a remote distinguished vertex.

Use a product probability base for \(Z\), with ordinary or quotient Haar for the continuous variables and independent fair signs for the edge variables. Under the original product law the relative signs are uniform on their admissible finite set, since the number of lifts is constant. Against the new product base the joint density is therefore, on admissible data,
\[
                              \exp(c_{\rm s})\,\rho_i ,
\]
with a scalar independent of \(Y,Z\), and zero elsewhere. Here and below we use the same symbol for an invariant function and its value on a lift. The absolute value of \(c_{\rm s}\) is at most the number of edge bits times \(\log 2\), hence polynomial in \(R\). The number of all coordinates of \(Z,Y\) is at most \(C\,t V d_i^4\). For **every** sublist, the joint marginal density on its support lies between \(e^{-R^{C_2}}\) and \(e^{R^{C_2}}\), with \(C_2\) fixed after \(a,D_2,q\) and the matched data. Indeed an admissible partial assignment of bits has at least one completion, with no constraint on the continuous variables. Apply (362) before integration, paying at worst the reciprocal product probability of a full finite bit assignment for the lower bound. By division the same type of bounds holds on the support for every conditional density of one sublist given another. Overlaps are read just once.

### 101. Local conditional probabilities in place of the log density hypothesis

**PROVED (sufficiency).** Partition physical space-time into unit cells using the integral periods. Attach the variables of \(Y,Z\) to their base cells, a relative sign to the cell of the start vertex of its oriented spatial edge. More generally use fixed cells of side in \([s,2s]\), \(s>0\) fixed, with the short links and edges assigned consistently. Use the maximum index distance on cells, periodically. Write \(r=R^{1/3}\), with rounding. Denote the lists in cell \(v\) by \(Y_v,Z_v\). Empty lists are allowed. Suppose for each \(v\) and **any deterministic set of other cells** \(\mathcal P\), the true conditional of \(Z_v\) given \(Y,Z_{\mathcal P}\) has mean TV error at most \(R^{-A_1}\) from a probability kernel using only the data of this conditioning within radius \(r\) of \(v\). Here \(A_1\) is sufficiently large and finite, or one may use faster decay than every power. The estimate is required separately for each choice of pins, with constants uniform in the choices. Then (348) follows, for some \(C_0\) fixed independently of the widths. More precisely one first chooses \(a,d\) as in §§92,99, then \(C_0\) to dominate the fixed polynomial bounds in this proof, then \(n\) and the widths, and the tolerance \(A_1\) can be chosen to pay all the polynomial costs. No modulus of continuity or constant lower bound on a kernel of many variables is required.

**Proof.** Project first to the indicated smaller conditioning data. By convexity of variation and the triangle inequality, the actual smaller conditional has mean TV error at most \(2 R^{-A_1}\) from the full one. Order the \(Z_v\) by any fixed order. At a sampled point, the log of the density of \(Z\) given \(Y\) is the sum of the successive logs with all predecessors as pins. Replace each by the log of the actual smaller conditional, taking value zero off its support. Both logs on their sampled supports have a fixed polynomial bound by §100. If \(p_0,q_0\) are the full and smaller kernels with densities, under the full kernel the event \(|\log p_0-\log q_0|>u\) or \(q_0=0\) has probability at most \(4d_{\rm TV}(p_0,q_0)/u\) for \(0<u<1\), by bounding \(|1-q_0/p_0|\) from below there. This is the same estimate as in src/build.md line 12244. Taking \(u=R^{-A_1/2}\) shows the total \(L^1\) error is \(R^{-A_1/2}\) times a fixed polynomial, allowing the number of cells. Consequently
\[
             \log p(Y)
                  =c_{\rm s}+\log\rho_i(Y,Z)-\log p(Z\mid Y)       \tag{363}
\]
has an approximation in joint mean by a scalar and a sum of bounded local functions of \(Y,Z\), radii \(\le r+O_s(1)\) and polynomial total bounds, by (362). Equation (363) uses the product base of §100.

Condition on \(Y\). For each term, the conditional of the needed \(Z\)-cells given \(Y\) can be replaced by a kernel of \(Y\) alone within \(2r+O_s(1)\), with mean TV error at most their number times \(2 R^{-A_1}\). Indeed reveal just these cells in order, using as pins only their predecessors in this revelation. Replace the conditional draws from last to first, so each error uses the true law of the preceding readings. This proves the assertion by data processing. Integrate each term of the sum separately, with the bounded extensions already specified, so the sum of suprema does not increase. For sufficiently large \(A_1\) the errors satisfy (348). The target density bound follows already from §100. The powers used in the total bounds come only from the full bounds in (362), the number of cells and coordinates and the logs on the sampled supports. Constant physical widths or cell sizes introduce at most fixed prefactors. Finally symmetrize as in §92, using the true law of the observations for the error. \(\square\)

**ARGUED (role of the quotient).** Demanding accurate conditional simulation of an absolute crossing sign from data with a whole time band missing could test the propagation of the choice of a common sign. The quotient in §100 avoids charging for this. It does not remove possible continuous holonomy or relative-sign correlations. The hypothesis of §101 remains to be proved.


### 102. A fixed reference test with a band missing

**PROVED (reduction of §101 to a fixed physical volume).** I specify the local experiment. It is sufficient to use cells of unit side, with all the chosen plane rows at integral physical times. In every row designated in §100 assign the crossing bonds of *all* levels to the cells of their base points. In particular the cells of a given stack of crossing bonds have one fixed time index. Use the actual bare links, ordinary intermediate links, and all sampling tags as unobserved data, as well as the omitted output links. Call these collectively the hidden variables. Use product bases for the raw variables. There is no requirement to factor the marginal density on the retained readings. All the full factors, including those touching a retained reading, have cell diameter at most one for high \(i\), by the shrinking patch scopes. Conditioning on the readings keeps these factors.

Use two types of local list.

* \(C_v\) keeps all hidden variables in the cells at distance at most one from \(v\), **modulo a common flip on the portion of each designated plane inside these cells**. This includes one common action on the crossing links of all the levels on that portion, as in §100. All variables outside those portions in the list are kept unchanged. Equivalently one can keep every sign relative to one sign on each portion and all quotient data. A list with no crossing links uses no quotient.
* \(Z_v\) is the second, smaller list of §101. It can be read from \(C_v\). On taking the spatial relative signs its scope extends at most one cell beyond \(v\).

A pin specifies a **reading of a list**, of either type. In particular there is no conditioning on the missing sign of a lift. For a cell \(u\) and an integer \(b\ge20\) use a box of index radius \(b\), fix all raw hidden variables on the collar of radii \(b-4,\ldots,b\), and use the measurements there and inside. Allow the two types of pins at any subset of centres of radii at most \(b-3\). Sample the raw interior by its local conditional with these data. It is the ordinary finite joint specification, including the constraints of the pins. All pins touching an interior cell come from the allowed centres. The conditional laws can be taken on sampled data: the pins fix some raw coordinates, some modulo a finite sign, and some discrete relations. One can integrate over the remaining continuous variables, sum the compatible signs and tags, and normalize. Equivalently use quotient Haar coordinates for every crossing bond, with the discrete sign relative to the Borel section, so all conditional constraints on these signs are finite.

Choose a fixed starting radius \(b_0\ge20\). On a fixed supplied reference cube of side \(Q_0\) large compared with \(b_0\), translate the experiment into an interior chart, with exactly the local pattern of missing readings and designated planes. Use the same parameters and the same local forward rules as on the target. The input scope, including the forward data needed to test the collar and pins, must have radius at most \(Q_0/32\). The reference **bare** Wilson law at the actual coupling and a local forward sampling suffice, even if \(Q_0\) differs from \(q\). For each pattern of pins take a probability kernel on \(C_u\) using only the measurements in the box, the pin data and their pattern, independent of the remaining collar. Take as cost \(h_{b_0}(u)\) the maximum, over the finitely many pin patterns, of the TV errors against the local conditional of \(C_u\) just defined, on the actual sampled data. In measuring this cost take the corresponding pins of the actual sample for each pattern. The cost lies in \([0,1]\). A sufficient additional input is
\[
        \boxed{\quad
          \mathbb E_{Q_0} h_{b_0}(u)\le\epsilon_*
                        \quad\text{in all these charts}. \quad}   \tag{364}
\]
Here \(\epsilon_*>0\) is a sufficiently small constant depending on \(Q_0,b_0\) and the uniform reference bounds. Require this on the choices of \(i,N\) in use, including the original parameter selection. One can instead require convergence to zero as the stopping resolution increases after the inner refinement limits, with kernels chosen at the sampled indices. It is a fixed **physical** volume test. The lists can grow as the grids refine. The width \(B\) may always be chosen so large that the starting box can encounter at most one omitted strip. The fixed \(b_0\) is allowed to be much larger than \(G\). None of the constants in (347) or the polynomial bound exponent in §101 depend on \(b_0,Q_0\).

### 103. Amplification with the projected lists

**CITED (unrefereed).** The unprojected local argument is src/build.md lines 16043–16121, (974)–(978), and the comparison of many positive local tests is lines 16128–16151, (979)–(980). I detail the projection issue since a raw separated shell is not literally revealed by the new lists.

**PROVED.** In an embedded chart let
\[
              L_j=\{v:8jb\le |v-u|\le8jb+4\},\qquad 1\le j\le4 .
\]
Set \(K=40\). On revealing all the \(C_v\), \(v\in L_j\), the raw hidden values on the union of their scopes are determined up to one common sign per stack meeting this union. In fact the union is the annular box with radii \(8jb-1,\ldots,8jb+5\). At a fixed time its nonempty spatial section is a whole cube or a cubical annulus in three dimensions, connected by nearest-neighbor steps. For a cubical annulus, move any point out to the outer face by increasing a coordinate of maximum absolute value in its sign, then use the connected outer faces. For the overlap assertion, in the specified time layer project the centres of the shell within one time step onto space. Their union is also a cube or cubical annulus, by the same maximum-distance description. Nearest-neighbor projected centres give overlapping spatial neighborhoods in that time layer. Each such overlap contains crossing bonds. Consequently the choices of lift agree up to a single sign throughout, independently for the different stacks. The assertion still holds if some other observed or pinned data have been given.

The conditional expectation of an invariant function supported strictly inside this shell, with the common observed data and any common pins, is therefore a function of the revealed shell lists, independent of the remote exterior. Indeed with the full raw values fixed this follows from the product specification. There is extra room on the shell for every constraint of diameter two coming from a pin. If a lift is changed, change the same stack signs in the interior as well. This preserves all factors meeting the interior, all pin readings there and the integration base, and preserves the function. The same conclusion applies to an invariant weight and its product with such a function. The initial function in the projection proof is a difference of tests of \(C_u\), so is invariant under each separate common stack change of lift in each copy.

Here are details to keep that property throughout the recursion. The initial cost is invariant under a common flip of the affected portions in its box, since the collar-conditioned law on \(C_u\) is unchanged by flipping the interior with the collar and every argument of the comparison kernel is unchanged. For the step from \(b\) to \(K b\), suppose the bound (974) holds for \(C_v\) with these two types of pins and a common nonnegative invariant cost \(h_b(v)\). Its meaning is TV error at most the expectation of \(h_b(v)\) under the local conditional. At the base this holds directly. The two-law argument of (975) also applies to this specification on sampled data: if every pair of collars with the same observed data and pin readings has distance bounded by the sum of their two expected costs, choose a common kernel by the essential-infimum argument of src/build.md lines 16057–16065. One can use the base conditional on compatible fibres in that argument, restricted to positive normalizers. For precision, take product base on the chart variables, in the quotient-coordinate and sign description of §102, fix the continuous pins, and sum compatible discrete choices. Restrict the collar law to values admitting a positive interior normalizer. The conditional laws arising from an actual surrounding density are absolutely continuous with respect to that restricted base, since the surrounding density has finite nonnegative factors. Thus null versions can be chosen consistently for the actual comparisons. Choosing the kernel from the observed and pin values only preserves the invariance of its arguments.

Take two copies with common observations and common prescribed pins and with possibly different outer collars. Project an antisymmetric test against the present symmetric nonnegative weight onto the two lists of shell readings as in (977), dividing by the conditional mean of the weight where positive. The preceding separation and invariance give the *same* interior specification on swapping the two lists of readings. The resulting bounded function is antisymmetric, also with the zero extension at inconsistent inputs. In the integral weighted by the present weight, reveal the shell lists \(C_v\) in order and replace the conditional draws by the smaller-box kernels from last to first. The term with all draws replaced vanishes by symmetry of the two replacement processes, using each one's own earlier readings as pins. A replacement difference, after integrating later replacements, has a bounded antisymmetric test of the earlier lists and the new pair of lists. Earlier shell lists are admissible pins of the first type. Conditioning on the two small collars and their exterior including the earlier readings gives independent local specifications in the two interiors. The previous weight is supported well away from both interiors. The difference \(D\) between testing the old and the replacement product is a function of the collars and earlier readings only, changes sign under the swap and obeys
\[
            |D|\le2\big(\min(1,a)+\min(1,a')\big),
       \quad a=\mathbb E[h_b(v)\mid\text{local data}], 
\]
with \(a'\) the second value. It is invariant under changing either lift together with its collar. Replace the test by \(D/[2(\min(1,a)+\min(1,a'))]\), with the zero convention, and multiply the weight by
\[
         2\left(\frac{h_b(v)}{\max(1,a)}
                        +\frac{h'_b(v)}{\max(1,a')}\right).
\]
This is the equality obtained by integrating over those two interiors, as in (978). The new test and weight still have the required invariance. They fit inside the next shell with a gap, since an enlargement by \(b+O(1)\) at the current shell fits. No new collar draw has been made.

After the four shells expand the four two-term factors and bound absolute values. At least two factors in each term come from one copy. Retain two such factors. The others can be dropped under the integral by conditioning on the corresponding small exteriors and pins, since the normalized factors have conditional mean at most one and the other supports are disjoint. The retained factors are bounded by the raw \(h_b\)'s. Summing over shell centres and using (975) thus gives a valid cost
\[
 h_{K b}(u)=3\cdot 4^4
        \sum_{v_j\in L_j,\ 1\le j\le4}
               \sum_{|J|=2}\prod_{j\in J} h_b(v_j).               \tag{365}
\]
This completes the induction. In particular the recursion never pins an absolute sign in place of a list reading. The raw collars in the local experiment occur only as conditioning for the comparisons.

Iterate (365) up to the largest radius \(b_0 K^j\le r/4\). The products now have \(2^j\) leaves, with distinct leaf centres separated by at least \(4b_0\) in cell distance, by the disjoint shell spacings at their last common parent. The sum of coefficients is \(\le\exp(C 2^j)\): at a node with child radii \(b_0 K^l\) the log number and log coefficient cost \(O(1+l)\), and \(\sum_l(1+l)2^{-l}<\infty\). By (979), using the reference \(Q_0\), each product has expectation at most \((C_{Q_0}\epsilon_*^{1/16})^{c_{Q_0}2^j}\). The base costs are functions of local samples, including the collars and tags; their entire forward scopes fit the reference charts and disjoint scopes use independent sampling. Choose \(\epsilon_*\) small enough that the expected top cost is \(\le e^{-2^j}\). Because \(r=R^{1/3}\) this beats any prescribed inverse power.

Finally condition on all measurements and any deterministic set of pinned \(Z\)-cells. Give the small raw collar and exterior as extra data temporarily. The interior still uses only the same local factors and the pins touching it, because all these pin constraints have scope within distance one of their centres. Apply the bound just proved, then average back and use convexity of TV. This gives the desired mean estimate for \(C_u\), hence \(Z_u\), with an approximation using just the measurements and the prescribed pin readings in radius \(r\). This proves the hypothesis of §101 and the conditional result of §92 from (364) together with (1755). \(\square\)

**ARGUED (what is missing).** The reference comparison through an *observed* layer, even with arbitrary finer histories, is already used in (358). The local experiment (364) also needs a comparison when output data have been removed in a strip. In particular it tests propagation **parallel** to a missing strip at a positive physical time separation of its flanks. This is not supplied by the cell experiments at src/build.md lines 16157–16180, where the final readings are present throughout the box. I have not proved (364) for SU(2). Independently I have not proved the first gaps (1755). Thus the conditional elimination of \(\mathfrak a>0\) in this approach is not an unconditional proof of the cube test.


## 104. Arbitrarily thin omissions at fixed physical width

**PROVED (additional scope of §§92–103).** Assume the short-period version of (542), **CITED** from the unrefereed draft, src/build.md lines 17285–17293. Then all the omissions may have arbitrarily small prescribed constant width \(w>0\). In particular the fixed reference test (364) can be made with that width. Use main free gaps of total width \(G=n g_0<w/2\), with \(g_0\) a positive multiple of \(2/d_j\) at a sufficiently high fixed level \(j\). Use the same \(w\) for the separating omissions. Omit readings of links meeting the intervals of half-width \(w/2\) about the specified centres, rounding outwards symmetrically. Keep the centres and the \(2B\) slab ends at integral times and \(B\) large as before.

**Proof.** On taking \(i>j\), free gap splits and their half times align. Forward radii at stopping level \(i\) tend to zero, so all margins in the specification and the unobserved part of the slab are available. The layer arguments of §96 are unchanged. The needed heat bound is \(\log M_L(g_0/2)\le C_{g_0} V\). Thus the cutoff \(AV\) in (354) and all constants in (355)–(358) may now depend on \(w,n,j\); none of the powers of \(R\) have changed. The argument (350) only needs the indicated fixed upper bounds on widths. The log bounds in §§99–101 use at most the total number of coordinates of the uncut list, again with no extra power. The fixed disjointness of start boxes in the sense of §102, the centre quotient with the plane just above an integral time, and all scope statements continue to hold for the same choices of cells and sufficiently large \(i\). This proves the claim. \(\square\)

**ARGUED (limit of the argument).** The result requires no uniform constants as \(w\downarrow0\). It does require \(w\) to be positive at fixed resolution in the reference problem and the required comparison to persist as the measuring grid becomes much finer than \(w\). A proof on a fixed number of *bare* time steps would leave this requirement open. Removing every observation in the interval also changes which variables can use the restoring margins in the finer-pin argument at src/build.md lines 16174–16180. In particular generating additional coarser observations from the exterior cannot be assumed to maintain those margins at the two inner edges.


## 105. A corner forced by the first gaps

**CITED (unrefereed antecedent).** The corner and analytic limiting profile already appear, under a failure alternative, in Theorem 836 of src/build.md lines 27920–27985, following Lemma 834 at 27886–27918. I use a slope level to center the profile here and give details for the pressure hypothesis \(\mathfrak a>0\) and the applications to (370)–(371). The corner mechanism itself is from that draft.

**PROVED in §§105–107.** This result uses neither (348) nor (364). Keep the first gaps (1755) on an arbitrary unbounded sequence, with \(2R,2R\) fixed in the two spectator directions at each test. Assume \(\mathfrak a>0\). Then there are points \(\sigma_R\), fixed numbers \(c,C>0\), and \(\delta>0\) such that
\[
 \begin{split}
 &(1+c)R\le\sigma_R\le K R,\qquad -\kappa_R'(\sigma_R)=\delta,\\
 &c\le \kappa_R(\sigma_R)\le C,\\
 &c+\delta q\le\kappa_R(\sigma_R-q)\le C(1+q)
                                &&(0\le q\le \sigma_R-R/2),\\
 &0\le\kappa_R(\sigma_R+q)\le C e^{-c q} &&(q\ge0).                \tag{366}
 \end{split}
\]
The constant \(K\) may be enlarged. The drop in slope \(\delta\) can be chosen as an absolute small constant times \(m^2\), taking \(m\) from (1755). Thus every limit of the rescaled pressures \(k_R(x)=\kappa_R(Rx)/R\) on \(x>1/2\) has a genuine corner at its last positive point, meaning the right endpoint of the positivity interval. The jump from left derivative to right derivative there is at least \(\delta\). The width of the approach to the exponentially small regime in (366) is measured in **unscaled physical lengths**.

**CITED (unrefereed).** Use convexity and crossing in src/build.md lines 16740–16748, (1691) at 26695–26700, Lemmas 796–797 at 26725–26747, the analytic argument at 26792–26818, and (1756)–(1757) with the proof at 27578–27622. The large-\(x\) result is (1798), lines 28155–28185. We spell out where uniformity on a strip is needed.

**Proof of an analytic estimate.** In this proof set \(Y=D_1 R^2\log R\) as in (1755), and \(M_Y\) as in (1757). Write \(g_R(t;Y)=\log M_Y(t)\). In addition to the estimate in (1799), for \(j=1,\sqrt2\) we have
\[
 0\le \frac{g_R(t;jY)+t\kappa_R(jY)}{jY}-\kappa_R(t)
             =\frac{g_R(jY;t)}{jY}\le e^{-mY/2}
                                  \qquad(R/4\le t\le Y).          \tag{367}
\]
Indeed the log at time \(t\) on length \(t\) is \(O(R^2)\) by (1798). For \(t\le Y/4\) use the gap \(m\) there to pass to \(jY\). For larger \(t\) use the bound at \(Y/4\) on that section, from (1694) or by increasing just one length in \(F(Y/4,Y/4)\), at cost \(O(Y\kappa_R(Y/4))\). This proves (367). Also \(M_Y(z)-1\) has modulus \(\le e^{-mY/5}\) on \({\rm Re}\,z=Y/2\) for large \(R\), by the bound at \(Y/4\) just used and (1755) at \(Y\).

On \([R/3,3Y/4]\) the slope of \(\kappa_R\) has bounded modulus, by the secant to \(R/8\) and (1691). On a disk of fixed sufficiently small radius about any real \(s\in[R/2,Y/2]\), the holomorphic branch of \(g_R(z;Y)\) real on the real axis satisfies
\[
   \left|\frac{g_R(z;Y)+z\kappa_R(Y)}{Y}-\kappa_R(s)\right|\le C_m .  \tag{368}
\]
Indeed, take a radius parameter \(r>0\) so the variation of \(\kappa_R\) on \([s-8r,s+8r]\) is \(\le\epsilon_1 m\) with \(\epsilon_1\) small and absolute. In Lemma 797 take the functions
\[
 M_{jY}(s+w)\exp\big((s+w)\kappa_R(jY)
                    -jY[\kappa_R(s)-\epsilon_1 m]\big).
\]
On the real interval the logs are nonnegative, bounded by \(2jY\epsilon_1m+O(Y e^{-mY/2})\), by (367). Their difference with the indicated irrational multiplier is \(O(Y e^{-mY/2})\). The upper log modulus on \(|w|<8r\) has the same bound by positivity. Use \(N=mY/4\) in that lemma. The claimed bound holds on \(|w|<r/8\). In particular the modulus bound after centering by the *real* value at the centre costs no factor \(R\).

For use with derivatives, the same estimate holds with \(Y\) replaced by arbitrarily large real \(L\) at fixed \(R\), in neighbourhoods of \(s\in[R/2,2KR]\), by the same proof using (1755) on the real intervals \([s-8r,s+8r]\) and times \(L,\sqrt2 L\). Here the \(L\)-section need not have any gap for the comparison. Thus by normal families, (367) with time \(jL\) and Cauchy's estimates, \(\kappa_R\) has holomorphic extensions to the small disks with the same centred bound and all its derivatives of each fixed positive order are bounded uniformly on this real interval. In particular \(\kappa_R''\le C_m\). The extensions agree on overlaps by their real values. In what follows only the temperature strip for \(M_Y\), and small disks for these derivative bounds, are required.


### 106. Locating a change on a bounded length interval

**PROVED.** Fix \(\lambda=m/8,\ r_*=32\pi/\lambda\), and \(\delta=\epsilon_2 m^2\) with \(\epsilon_2>0\) small and absolute. Suppose \(R\le s_0\le KR\) and \(-\kappa_R'\le\delta\) from \(s_0\) on, allowing one-sided derivatives. Then
\[
             \kappa_R(s_0+u)\le C_m e^{-c_m u}
                                  \quad(u\ge0).                   \tag{369}
\]
Indeed (368) works with \(r_*\) in place of \(r\) for centres from \(l=s_0+8r_*\) through \(Y/2\), since \(8 r_*\delta\le\epsilon_1 m\). This gives zero-freeness on the closed strip rectangle of Lemma 796 with these endpoints, and on the left edge
\[
              |\log M_Y(l+i y)|\le C Y(m+\kappa_R(s_0)),
                       \qquad |y|\le 2\pi/\lambda .
\]
On the right edge use the series at one and the bound following (367). Thus for \(l\le t\le Y/2\), by Lemma 796 and \((Y-t)\kappa_R(t)\le g_R(t;Y)\),
\[
       \kappa_R(t)\le C (m+\kappa_R(s_0))e^{-\lambda(t-l)}
                                      +C e^{-c mY}.
\]
Use \(t=l+A_0/m\) for a sufficiently large absolute \(A_0\). The left side is at least \(\kappa_R(s_0)-\delta(8r_*+A_0/m)\). Absorption bounds \(\kappa_R(s_0)\) by \(C m\) for large \(R\). This proves (369) through \(Y/2\), including the fixed initial interval by monotonicity. For larger arguments use (1798).

Now (1703) gives \(\kappa_R(R)\ge c_0R\). Hence \(-\kappa_R'(R)>\delta\), since otherwise (369) applies there. By (1798) and convexity we have \(-\kappa_R'(KR)<\delta\) on increasing \(K\). Take a point of equality \(\sigma_R\). This gives (369) at \(\sigma_R\), and \(\kappa_R(\sigma_R)\ge c>0\) by the second derivative bound of §105: on a fixed interval to the right the negative derivative remains at least \(\delta/2\). The uniform upper slope bound and monotonicity of the slope give the two bounds on the left of the point, and the test at \(R\) now forces \(\sigma_R-R\ge cR\). This proves (366). Strict decrease of \(-\kappa_R'\) at positive slope magnitude in this interval follows from analyticity and the unequal endpoint slopes, since a constant interval would make the derivative constant throughout. Uniqueness is unnecessary.

**PROVED (consequence for the cube).** On bounded-ratio sizes satisfying (1755), a single locally uniform subsequential limit of \(k_R\) differentiable everywhere on \((1/2,\infty)\) implies \(D(s)\to0\). More generally it suffices that a limit have no corner of jump \(\ge\delta\) where it first vanishes. Limits exist after extractions by (1691) and local convexity. Indeed under \(\mathfrak a>0\) extract also \(\sigma_R/R\to x_*>1\). Equation (366) implies that the limit is zero on \([x_*,\infty)\) and at least \(\delta(x_*-x)\) for \(1/2<x<x_*\). Thus that hypothesis implies \(\mathfrak a=0\), and §98 applies. \(\square\)

### 107. The susceptibility required at the change

**PROVED.** With (1755) and \(\mathfrak a>0\), translate instead of scaling the argument. There are subsequential limits
\[
                f(u)=\lim_R\kappa_R(\sigma_R+u)
\]
holomorphic on a fixed strip about the whole real line, locally uniformly there. They are positive, convex and decreasing on the real line, \(f'(0)=-\delta\), have a finite strictly negative limiting slope as \(u\to-\infty\), and decay exponentially as \(u\to+\infty\). Furthermore fix \(L\sim R^D\) with \(D>2\). For any compact \(u\)-interval, the derivatives of all fixed orders of
\[
                   \frac1L\log M_L(\sigma_R+u)
\]
converge to the corresponding derivatives of \(f\) on the same subsequence. In particular there are constants \(C,c>0\) and points \(v_R\in[\sigma_R,\sigma_R+C]\) at which
\[
 \boxed{\qquad
     c L\le {\rm Var}_{v_R,L}(E)\le C L,\qquad
     c L\le \mathbb E_{v_R,L} E\le C L .\qquad}                    \tag{370}
\]
Here the probability is normalized thermal weight at the stated time on \(L,2R,2R\).

**Proof.** The normal-family argument uses (366),(368) on successively larger compact intervals, first for \(\kappa_R\), then for the log of \(M_L\) divided by \(L\), using (367) with \(L\) and (1798) for the negligible shift. The cover of disks includes a strip of radius independent of \(R\) over each interval once \(R\) is large. The slope properties follow by convexity and the bounds in (366). Vanishing at a point would imply vanishing on a half-line and hence on the entire strip, which is impossible. Similarly the limiting derivative is strictly negative at every finite point. For (370), the real derivatives of the log are minus the mean and the variance at orders one and two respectively, by differentiating the heat sum with a time margin. By (369) and convexity, the negative slope of \(\kappa_R\) is below \(\delta/4\) at a sufficiently large fixed distance to the right. It starts at \(\delta\). Use the mean value theorem up to where it first equals \(\delta/2\). This gives a point with second derivative bounded below and negative first derivative of magnitude at least \(\delta/2\). Transfer to the log divided by \(L\), since their difference converges to zero with both derivatives on this range, by extraction on any contrary sequence. This proves (370) without passing to a special subsequence. \(\square\)

**ARGUED.** There is a qualitative difference between (370) and the stop in (350). The latter can be logarithmically far to the right of this transition. At (370) the probability of the leading state can be exponentially small in \(L\), so the leading-weight step of (353) would cost too much. The strip variance bound (1768) still applies before that step. In particular the next use of (370) tests an extensive variance.


## 108. Fixed-width energy windows in every long-direction residue

**PROVED in §§108–110.** Keep (1755), assume \(\mathfrak a>0\), set \(L\sim R^D,\ D>2\), and take a profile subsequence of §107. The spatial section is \(L,2R,2R\). There is a nonempty compact interval \(I\) of **positive length** strictly inside the range of \(-f'\), and constants \(B,C_*,c_1>0\) (here \(C_*\) is a window constant), with the following properties. Write
\[
          b(e)=\inf_{u\in\mathbb R}\{f(u)+u e\}\qquad(e\in I).
\]
For one prescribed residue \(a\bmod q\) of the long momentum integer, put
\[
  N_{q,a}(e)=\#\{i:\ |E_i-eL|\le B,\quad k_i\equiv a\bmod q\}.
\]
Uniformly in \(e\in I,\ 1\le q\le c_1 L/R\) and every residue including zero,
\[
 \boxed{\qquad
     \frac1L\log N_{q,a}(e)=\sigma_R e+b(e)+o(1).
                  \qquad}                                         \tag{371}
\]
The counts here concern the **same list** for all \(e,q,a\). The formula holds also with \(B\) replaced by any fixed larger width. In particular the entropy in these windows has slope of order \(R\) in energy, with a bounded strictly concave correction after subtracting the common linear function and dividing by \(L\). More precisely \(b\) has negative second derivative throughout \(I\). The estimate is uniform for the values, without differentiation of a counting function.

For the **exact zero momentum triple**, the formula holds with the wider window of half-width \(C_*\sqrt{L\log L}\). There is a further property. For any two of the windows in these statements on the same section, use at each window the thermal weights at the inverse temperature chosen below, normalized just within that window and its designated momentum event. Then the two mixtures on an entire spatial slice have total variation distance \(\le C e^{-cR}\) on every strip of long width \(\epsilon R/\log R\) and arbitrary transverse extent, for sufficiently small \(\epsilon>0\). This assertion is in refining upper limit for the mesh wave functions matching the limiting selections. It holds even if the centres of the two energy windows differ by a fixed fraction of \(L\).

**Proof, choice of interval.** There is an open bounded interval on which \(f''\) is strictly positive, because \(f\) is analytic, decreasing, convex and has two different limiting slopes. Take a closed subinterval \(J\) there of positive length and \(I\) any nondegenerate compact subinterval of the interior of \(-f'(J)\). Write
\[
             g_L(t)=\log M_L(t).
\]
By §107 there is a unique \(u_R(e)\in J\) with
\[
          t_e=\sigma_R+u_R(e),\qquad -g_L'(t_e)=L e.
\]
The \(u_R(e)\) converge uniformly to \(u(e)\in J\) with \(-f'(u(e))=e\), by uniform convergence and the strictly positive lower bound on \(f''\) there. Convexity gives \(b(e)=f(u(e))+u(e)e\), and \(b''(e)=-1/f''(u(e))\). On \(J\), \(g_L(\sigma_R+u)/L\) has a strictly positive lower bound. The real second derivative divided by \(L\) is bounded above and below by positive constants. We also have uniform bounds on all fixed derivatives of the normalized log in a fixed complex neighborhood, after shrinking that neighborhood. From now on use a fixed small expansion of the interval \(J\) for these bounds.

**Proof, displacement estimates.** Use (1793)–(1794) and (1797), **CITED** from src/build.md lines 28093–28103 and 28129–28134. For any \(u\) in the expanded interval, \(t=\sigma_R+u\), any reduced nontrivial displacement fraction \(l/p\), \(2\le p\le c_1 L/R\), one has
\[
       \left|\sum_i e^{-t E_i} \exp(2\pi i l k_i/p)-1\right|
                                     \le C e^{-cR}.                \tag{372}
\]
In fact take \(x=L/p,\ b=pt\), and \(v=\sigma_R+R/4\). Choose \(c_1\) small enough that \(x\ge 2(K+1)R\), so \(x>v\). Also \(b-v\ge c b\) since \(\sigma_R\ge R\) and \(p\ge2\). In (1794) this gives
\[
 F(x,b)\le (x/v)b\,\kappa_R(v)+g_R(v+(x/v)(b-v);v).
\]
The first term is exponentially small by (366). In the second the time is \(\ge cL\) and the gap at section \(v\) and diagonal bound in (1798) give \(e^{-c' L}\) since \(L/R^2\to\infty\). Also \(t\kappa_R(L)\) is exponentially small. This proves (372).

There exists \(\omega_0>0\) such that for every real \(|\omega|\le\omega_0\), all the nontrivial characters in (372) satisfy
\[
   \frac{\left|\sum_i e^{-(t_e+i\omega)E_i}
                         \exp(2\pi i l k_i/p)\right|}{M_L(t_e)}
                                  \le e^{-cL}.                    \tag{373}
\]
To check this, centre a small complex disk of radius \(\rho\) at \(t_e\) inside the expanded interval in real part. Divide the shifted sum by \(M_L(t_e)\). Its modulus on the real diameter is at most \(2/M_L(t_e)\le e^{-c_0 L}\), by (372). Throughout the half-disks its modulus is at most \(e^{C\rho L}\), by absolute summation and the derivative bound. At \(t_e+i\omega\), \(|\omega|\le\rho/2\), the harmonic measure of the diameter is at least a fixed positive number, independent of \(\rho\), by scaling. The two constants estimate gives (373) for sufficiently small \(\rho\). There is no large-denominator loss in this estimate.


### 109. The local energy estimate

**PROVED.** Write \(\pi_e\) for the full thermal probability at \(t_e\), \(X=E-Le\), \(s_e^2=g_L''(t_e)/L\). For sufficiently small fixed \(\omega_0>0\), the centred characteristic function \(\phi_e(\omega)=\mathbb E_{\pi_e} e^{-i\omega X}\) satisfies
\[
    \phi_e(\omega)=\exp\!\left(-L s_e^2\omega^2/2+O(L|\omega|^3)\right),
       \qquad |\phi_e(\omega)|\le e^{-cL\omega^2}
                                \quad (|\omega|\le\omega_0).       \tag{374}
\]
This is Taylor's formula on the disks at \(t_e\). By (373) and character projection, the same characteristic function with the additional indicator of a residue equals \(\phi_e(\omega)/q+O(e^{-cL})\). For any fixed integrable continuous test \(H\) with integrable Fourier transform supported in \([-\omega_0,\omega_0]\) this gives
\[
      q\sqrt L\,\mathbb E_{\pi_e}
                  [H(X)\mathbf 1_{\{k\equiv a\bmod q\}}]
          =\frac{\int_{\mathbb R} H(x)\,dx}{\sqrt{2\pi}s_e}+o(1).
                                                                    \tag{375}
\]
Indeed use Fourier inversion with frequencies \(\omega\), change variable to \(\sqrt L\,\omega\), and use (374) on bounded sets and its Gaussian majorant elsewhere. The error is uniform as \(s_e\) stays in a compact subset of \((0,\infty)\), and \(q\le L\).

For a lower test use
\[
       H(x)=\left(1-\frac{x^2}{B^2}\right)
                         \left(\frac{\sin(\alpha x)}{\alpha x}\right)^4 ,
\]
taking value one at zero. Take \(4\alpha<\omega_0\). The fourth power has a compactly supported twice continuously differentiable Fourier transform by convolution of four interval indicators. Multiplication by \(x^2\) preserves the support and gives an integrable transform. The integral is positive on taking \(B\) sufficiently large since both the zeroth and second moments of the fourth power are finite. This \(H\) minorizes the indicator of \([-B,B]\). For an upper test take a sufficiently large multiple of the squared sinc with a smaller frequency so it stays positive on this interval. This proves
\[
       \frac{c}{q\sqrt L}\ \le\
       \pi_e\{|X|\le B,\ k\equiv a\bmod q\}
                                    \ \le\ \frac{C}{q\sqrt L}.     \tag{376}
\]
Removing the weights on that event gives
\[
     \log N_{q,a}(e)=g_L(t_e)+t_e L e+O(t_e B+\log L).
\]
Use \(t_e=O(R)=o(L)\) and the uniform choice of \(u_R\) to obtain (371).

For the exact zero triple, the full thermal probability at zero momentum is at least \(L^{-C}\). Indeed every triple's thermal mass is bounded above by that at zero by the nonnegative shifted sums, as in §55. Only polynomially many triples occur up to \(E\le C_0L\), by (1889) in each direction and (1691) with these spectators. For example in a transverse direction the pressure correction at \(\delta_0 2R\) is \(O(L)\). The mass above this energy is exponentially small for a sufficiently large \(C_0\), by exponential tilting by a small constant and the bounds on \(g_L'\). Thus the assertion follows by summation. The full probability of \(|X|>C_*\sqrt{L\log L}\) is less than half this power after increasing \(C_*\): use the real Taylor bound \(g_L(t_e+h)-g_L(t_e)-h g_L'(t_e)\le C L h^2\) and both signs of \(h\) of order \(\sqrt{\log L/L}\). Removing weights now costs \(O(R\sqrt{L\log L}+\log L)=o(L)\) in the log, proving the second counting assertion. This part does not use the additional field input of §55.

### 110. What can be distinguished locally at these energies

**PROVED.** At \(t_e\), take the mesh thermal probability \(\pi^a\) with an even number of time steps approaching \(t_e\). For any measurable mark \(H\), \(|H|\le1\), on a single spatial slice within the designated strip, let \(H_{ii}\) be the diagonal in the matched energy-momentum basis. Then (1768) gives
\[
      \limsup_{\rm mesh}\ \sup_H
      \sum_i\pi_i^a
          \left|H_{ii}-\sum_j\pi_j^a H_{jj}\right|^2
                              \le C e^{-cR}.                     \tag{377}
\]
Indeed the first part of the proof of (1768), src/build.md lines 27726–27734, uses only (1755) on the section at \(t_e\), the tilted estimate of Lemma 275, and the error in the long length \(L\), which is exponentially small in \(L\) by (1798) and \(L/R^2\to\infty\). The probability of the ground position is **not** used in (377). Restricting to any of the events in (376), or to the indicated window at zero triple, changes the mean of every such test by \(\le C e^{-c'R}\) after Cauchy–Schwarz, since each event has at least inverse polynomial mass. For mesh lifts at an energy-window endpoint include the whole limiting cluster there when included in the interval, retaining only the requested labels. This makes the probability converge by (1082). There is no assumption that the same wave functions converge pointwise. The diagonal probability measures on a slice use the squared moduli of these mesh eigenfunctions.

For the comparison of different temperatures one can also use the temperature variation argument of Theorem 276, src/build.md lines 10876–10908. To specify the uniformity, at fixed \(R\) the mesh gap holds with slack at all the intermediate even temperatures, by (1755) and compactness of the limiting lists along converging lengths. Intermediate temperatures stay in \([R,(K+1)R]\), so one can use a fixed fraction of \(R\) as the free separation in (663). The omitted part of \(L\) leaves the same exponentially small error. Here are details for a direct comparison. Move \(t\) in steps \(d\) of two mesh times, keeping the spatial section unchanged. In the expectation of \(H_{ii}\) the change equals its covariance at the earlier \(t\) with \(e^{-dE_i}\), divided by the mean of that factor. Its absolute value is bounded by the square root in (377) times
\[
               \big[\exp(g_L^a(t)+g_L^a(t+2d)-2g_L^a(t+d))-1\big]^{1/2},
\]
where \(g_L^a\) is the mesh log heat. The nonnegative second differences sum over consecutive steps to at most \(C d L\), by telescoping and the bounded slope \(O(L)\) on this interval from §107 and real convexity with slack in the mesh approximation. Uniformity for (377) over these mesh times follows by taking an arbitrary converging time sequence at fixed \(R\) in the preceding proof. Hence the total cost on this bounded interval is \(\le C\sqrt L e^{-c'R}\) in upper limit, by Cauchy–Schwarz, using that the maximum second difference tends to zero. This proves the total variation assertion by taking indicator marks, with a reduction of the exponential rate. \(\square\)

**PROVED (observable obstruction).** The two mixtures may therefore have a difference of order \(L\) in mean energy yet differ by \(O(e^{-cR})\) on every allowed strip. At the variance point of (370), any sum of marks of the type of (377) with sum of bounds \(e^{o(R)}\) has covariance \(o(1)\) with energy by (377), (370) and Cauchy–Schwarz, in refining upper limit. In contrast, the covariance of energy with itself is at least \(c L\). Thus finding even a point in the transition with a fixed positive fraction of the energy variance detected by such a sum would exclude \(\mathfrak a>0\). No representation of the excitation energy by such marks has been proved here.


## 111. Propagating the lost quadratic moment at finite rank scales

**PROVED in §§111–114.** Here is a further improvement of (148). Assume \(D\) is bounded on a tail and \(\liminf W=0\). Use the notation \(P_1(s)=s^4p_1(s)\) of §32. If \(U\) is unbounded, choose first upward half-integer crossings \(s_n\to\infty\), \(U_n=U(s_n)\to\infty\). It suffices on **some subsequence**, with dyadic \(L=L_n\to\infty\), to have for every fixed sufficiently small \(v>0\), writing \(w=W(vs_n)\), \(p=P_1(vs_n)\),
\[
       L w\log^2(2L)+L^3p\longrightarrow0,\qquad
             \sqrt{U_n}\,(w/L^2+p)\longrightarrow0 .             \tag{378}
\]
Then \(D\to0\). If \(U\) is bounded the conclusion holds without (378). In particular, under the bounded defect and liminf conditions the following suffices:
\[
 \begin{split}
     W(s)&=o\left(U(s)^{-1/6}[\log(2+U(s))]^{-4/3}\right),\\
     P_1(s)&=o\left(U(s)^{-1/2}\right).
 \end{split}                                                       \tag{379}
\]
The conditions can also use \(\log s\) for \(U(s)\), by (101). The principal improvement is the smaller exponent imposed on the three-period pressure. The mechanism is to identify the variance after **simultaneously** increasing the box and the normalization. The ordinary iterated limit (155) alone cannot do this. A telescoping loss at each doubling will be controlled by the same loss at one much larger fixed transverse length.

**Proof, setup.** The bounded-\(U\) case is (45). In the other case, (379) gives (378) with \(L\) within a factor two of \(U_n^{1/6}[\log(2+U_n)]^{-2/3}\), by (101) at fixed dilations. Work under (378) in units \(s_n\) as in §34. Thus (114) and the extraction with (115)–(116), (128) apply as there. We use \(D_1,Q\) as in §§32–33. Take any fixed \(t>0\) and suppress \(n\) except where needed. For \(1\le l\le L\), put
\[
 \begin{split}
    \beta_t(l)&=t l^2 p_{3,n}(t,l,l),\qquad
    \alpha_i(t,l)=\beta_t(l)-E_{n,i}(t,l,l),\\
    \delta_l&=w+l^2p .
 \end{split}
\]
All sums run over finite positions. By the opening bound of §34, using \(v\) sufficiently small depending on \(t\),
\[
       0\le\beta_t(l)\le C_t\delta_l,\qquad
       k_n(t/2;l,l)\le C_t\delta_l,\qquad
       \sum_{1\le l\le L,\ l\ \mathrm{dyadic}} l\delta_l=o(1).
                                                                    \tag{380}
\]
Here and below constants can include the chosen fixed \(v\). The same pressure bound holds if the two \(l\)'s are separately comparable with \(l\), with constants depending on the fixed comparison factors and \(v\) taken small enough. Every use of (1689) here is at actual lengths of the matched limiting object, after refinement, so the increasing \(L_n\) causes no exchange with the mesh limit.

For \(b>0\) fixed and \(h=bl\), set
\[
 \begin{split}
 J_t(l;b)&=\frac{F_n(3h;t,l,l)-2F_n(2h;t,l,l)+F_n(h;t,l,l)}
                   {h^2 l^4}\\
         &=l^{-4}\sum_i\alpha_i(t,l)^2 g(h\alpha_i(t,l)),\\
 g(x)&=e^x\left(\frac{e^x-1}{x}\right)^2
      =\int_0^1\int_0^1 e^{(1+u+u')x}\,du\,du'.
 \end{split}                                                       \tag{381}
\]
Use continuous extension at zero. The small-scale input is
\[
          \lim_{l\to\infty}\lim_{n\to\infty}J_t(l;b)=D_1(t).       \tag{382}
\]
Indeed (116) gives the inner limit as \(Q(t,l,l)/l^4\) plus \(l^{-4}\sum_j \lambda_j^2 g(-bl\lambda_j)\). For \(j\le0\) the latter summands are dominated by \(\lambda_j(t,1,1)^2\) by (55) and individually \(O_b(l^{-6})\). For \(j>0\), use \(\lambda^2 g(-bl\lambda)\le (bl)^{-2}e^{-bl\lambda}\) and
\[
    \sum_{j>0}e^{-bl\lambda_j(t,l,l)}
        \le \sum_{j>0}e^{-b\lambda_j(t,1,l)}=O_{b,t}(l^2)
\]
by (55) and (119) as extended in §25.2. This proves (382) using (155).


## 112. Uniform control of the half-shifts in a doubling

**PROVED.** For \(h,y,c\) each between fixed positive multiples of \(l\), \(l\le L\), and \(l\) sufficiently large, the loss from translating by **any** fraction of \(y\) in
\(F_n(h;t,y,c)\) is \(O(l^2)\). All constants can depend on the comparison factors and on \(t\).

**Proof.** Apply the two bounds in (1017) to change the side \(y\) with spectators \(t,c\). They hold also for each ordered position within a specified nonzero \(y\)-momentum label. Indeed at a finite position, all members splitting from its energy satisfy the bounds from that energy locally because they occupy the same group of full ordered positions. The count in that group of the specified label is locally constant by (1082). This gives continuity and both local orders for the labeled position. For a fixed reference length below the interval the two orders on its corrected energy propagate by the endpoint argument of §11.3. There is no loss at a finite endpoint, since the energy stays bounded by (1017) and the ordinary heat count is locally bounded. This reasoning is at each fixed \(n\), with no bound required on the group sizes. The inputs are CITED from src/build.md lines 16716–16748, 17755–17773.

Compare \(1\) to \(y\ge1\) in steps \(u\to u'\le2u\), doubling up to a final possibly shorter step. Use \(a_u=\max(1/2,u/[4(1+\log(2y))])\) as the reference in each step. The correction satisfies
\[
        k_n(a_u;t,c)\le C_t c w/a_u
\]
by (1689) from a small fixed length, since \(t,c\) are bounded below. The product of the successive factors \((u'-a_u)/(u-a_u)\) up to any intermediate \(z\) is at most \(Cz\). In fact their excess log over the factors \(u'/u\) is bounded in sum by \(2\sum_u a_u/u=O(1)\). Thus for the excitation energy on the specified labeled sublist,
\[
     E(1)\le C y E(y)+C_t c w(1+\log(2y))^2 .                     \tag{383}
\]
To see the second term, unroll \(E(u)\le[(u'-a_u)/(u-a_u)](E(u')+k_n(a_u;t,c))\) and sum \(C_t c w u'/a_u\). It is \(o(1)\) uniformly here by (378). The same argument gives (383) for full ordered positions.

At \(y=1\) the nonzero labels obey \(E(1)\ge c_0>0\) for large \(n\), by (1889), src/build.md lines 29551–29563, since \(k_n(\delta_0;t,c)=O_t(cw)=o(1)\). The exponent shift \(\beta=t c p_{3,n}(t,1,c)\) is also \(O_t(cw)\). For every fixed \(b'>0\),
\[
 F_n(a;t,1,c)=U_n+O_{t,b'}(1+c^2),\qquad b'/2\le a\le 3b'/2 .      \tag{384}
\]
Indeed cross to time \(c\). At time 1 with spatial sides \(a,t,1\), (114) and convexity give the corresponding bounds and bounded first and second time derivatives. For times from 1 to \(c\), the second derivative stays bounded, since all exponents are bounded above by \(C_{t,b'}w\), with \(v\) small enough, and \(cw=o(1)\). Integration proves (384), the bounded range away from zero following from (114) directly. Take the second difference in (384) centered at \(b'\) with step \(b'/2\). Its summands are nonnegative and on nonzero labels dominate a fixed positive multiple of \(e^{-b'E(1)}\), by the separation just proved and \(2(\cosh x-1)\ge x^2\). Consequently the nonzero-label heat at \(1\) and time \(b'\) is \(O_{t,b'}(l^2)\). Take \(b'\) sufficiently small in terms of the lower bound on \(h/y\) and the first constant in (383). Then (383) and \(h t y c p_{3,n}(t,y,c)=o(1)\) from (380) give the same bound for the sum of the full weights at \(y\) and time \(h\) on these labels. At most twice that sum is lost, proving the claim.

Now use the exact half-shift exchange as in (59), **before** the subsequence limit in \(n\). It relates a rectangle with time \(a\), spatial \(2l\), to one with time \(l\), spatial \(2a\), retaining the shift. Since the loss in both readings is \(O(l^2)\) for \(a\asymp l\), the ordinary sums with the pair \((a,2l)\) and \((2a,l)\) differ by \(O(l^2)\). Apply this twice, starting with \((h/4,2l,2l)\) in the three varying axes and ending at \((h,l,l)\), and likewise for \(2h,3h\). The denominator in (381) agrees exactly at both ends. Therefore
\[
          J_t(2l;b/8)=J_t(l;b)+O_{t,b}(l^{-4})
                          \qquad(2l\le L).                        \tag{385}
\]
\(\square\)


## 113. No cumulative loss to growing energies

**PROVED.** In the situation of (378), for every fixed \(t,b>0\),
\[
                         J_t(L;b)\longrightarrow D_1(t).           \tag{386}
\]

**Proof.** The time correction from \(b/8\) to \(b\) in (385) can lose an appreciable amount at negative exponents. Define for \(x\ge0\)
\[
 d_*(x)=g(-x/8)-g(-x),\qquad
 A_t(l;b)=l^{-4}\sum_{\alpha_i(t,l)<0}
       \alpha_i(t,l)^2 d_*(bl|\alpha_i(t,l)|).
\]
These are nonnegative. By (381) we have
\[
 \begin{split}
   d_*(rx)&\ge r d_*(x)\quad(0<r\le1),\qquad
   d_*(x)\le C x g(-x/8),\\
   J_t(l;b)&=J_t(l;b/8)-A_t(l;b)+B_t(l;b),\\
    0\le B_t(l;b)&\le C_{t,b}l\delta_l J_t(l;b/8).                \tag{387}
 \end{split}
\]
Indeed the integrand for \(d_*\) is \(e^{-\theta x/8}(1-e^{-7\theta x/8})\) with \(1\le\theta\le3\). Use concavity of the last factor in \(x\) and its linear upper bound. For \(B_t\) use the positive exponents and (380).

Start at a fixed sufficiently large dyadic \(l_0\). All sums in this section over \(l\) run over dyadic \(l_0<l\le L\). Dropping \(A_t\), (385)–(387) bound all \(J_t(l;b), J_t(l;b/8)\) by
\[
       (J_t(l_0;b)+C_{t,b}l_0^{-4})
                            \exp(C_{t,b}\textstyle\sum_l l\delta_l).
\]
Consequently \(\sum_l B_t(l;b)=o(1)\) as \(n\to\infty\) for this fixed \(l_0\). Telescoping without dropping \(A_t\) now gives
\[
 \left|J_t(L;b)+\sum_l A_t(l;b)-J_t(l_0;b)\right|
                                  \le C_{t,b}l_0^{-4}+o(1).       \tag{388}
\]
In particular the iterated upper limit, first in \(n\), then in \(l_0\), of the sum of the losses is at most \(D_1(t)\).

To make this last bound vanish, compare to any fixed \(Kt\), \(K\ge1\). By (1017) with reference \(t/2\), (380), and \(\beta_{Kt}(l)\le K\beta_t(l)\), at each finite full ordered position,
\[
   E(t,l,l)/(2K)-C_t\delta_l
          \le E(Kt,l,l)\le2K(E(t,l,l)+C_t\delta_l).
\]
Hence if \(x=|\alpha_i(t,l)|>C'_t K^2\delta_l\) with \(C'_t\) sufficiently large independently of \(K\), then both exponents are negative and
\[
            x/(4K)\le|\alpha_i(Kt,l)|\le4Kx.                     \tag{389}
\]
For these terms take \(b'=b/(4K)\). The arguments of \(d_*\) at \(Kt,b'\) are between \(1/(16K^2)\) times the old arguments and the old arguments. Thus their contributions at \(t,b\) are at most \(C K^4\) times the contributions at \(Kt,b'\), by (387) and (389), with an absolute constant. For smaller \(x\) use the second bound in (387). This gives
\[
     A_t(l;b)\le C K^4 A_{Kt}(l;b')+
                     C_{K,t,b} l\delta_l J_t(l;b/8).
\]
The second term sums to \(o(1)\). Apply (388) at \(Kt,b'\), using (378) for whatever smaller fixed \(v\) is needed. The iterated upper limit of \(\sum_l A_t(l;b)\) is bounded by \(C K^4 D_1(Kt)\le C_t/K^2\) by (156). Let \(K\to\infty\). This proves that there is no cumulative loss, and (388) with (382) proves (386). \(\square\)

## 114. Closing the pressure comparison

**PROVED.** At \(l=L\) the number of positions with
\(|\alpha_i(t,L)|\le C'_t K^2\delta_L\) is \(O_{K,t}(U_n+L^2)\). Indeed apply (383) for full ordered positions, with \(c=y=L\). Their energies at \(y=1\) are \(o(1)\) by (378), and (384) at any fixed time bounds their count. Their total contribution to \(J_t(L;b)\) is
\[
         O_{K,t,b}((U_n+L^2)\delta_L^2/L^4)=o(1)
\]
by (378). On the other positions use (389) and that \(g\) is nondecreasing. Hence
\[
                 J_t(L;b)\le 16 K^2 J_{Kt}(L;b/(4K))+o(1).
\]
Take \(n\to\infty\) by (386), then \(K\to\infty\) by (156). We obtain \(D_1(t)=0\) at every fixed \(t>0\). Section 33 gives \(Q\equiv0\), and §§26–28 now contradict the first crossings. This proves the criterion of §111. \(\square\)

**ARGUED (scope).** The two restrictions in (378) have different uses. The upper bound on \(L\) permits transport of momentum and control of positive exponents during the doublings. The lower bound on \(L\) permits removal of the common energy correction on the many very low levels at the last length. No estimate so far puts the matched SU(2) trajectory in that range.


## 115. A single prescribed momentum on long sections detects the missing variance

**PROVED in §§115–119.** Here is a different way to close the possible quadratic obstruction. No rate involving \(\sqrt{U}\) is needed. Use the additive setup (114)–(116), (128), with first upward half-integer crossings, and the phase and translation inputs of §§8, 51. Fix a prime power \(d>1\), any **nonzero** pair \(b\in(\mathbb Z/d)^2\), and any \(t_*>0\). In the additive limit write \(k\) for the momentum label along \(Y\) and \(h\in\mathbb Z^2\) for the pair in the other two directions. Suppress the two spectators \(B,C\) when these are 1. For every sequence of positive integers \(K\to\infty\) eventually divisible by each fixed positive integer, e.g. \(K=n!\), a necessary condition for this obstruction is
\[
   \boxed{\quad
   0<\liminf_{K\to\infty}\ \frac1K
             \sum_{k=K,\ h\equiv b\bmod d}
                       e^{-t_*\lambda(K,1,1)}
       \ \le\ \limsup_{K\to\infty}\ \frac1K
             \sum_{k=K,\ h\equiv b\bmod d}
                       e^{-t_*\lambda(K,1,1)}<\infty .
   \quad}                                                         \tag{390}
\]
In fact the lower bound already uses a fixed finite set of exact transverse pairs \(h\equiv b\) and a bounded energy interval, both allowed to depend on the limiting system. The upper bound will follow with the restriction on \(h\) dropped. The iterated limits and a test on original heat lists are specified in §119.

The mechanism has three parts. The second moment lost to zero in a short box becomes heat in moving states on a long box. A nonzero *transverse* charge localizes the shift along the long axis exponentially close to a **finite** set of fractions, in the sense of (392) below. The density at each of those fractions is related to a positive momentum density at zero shift. On highly divisible momenta these contributions have the same sign. Finally the ordered phase-power inequality produces zeros accumulating at an interior point of an analytic momentum density if the lower bound fails.

### 115.1. Heat at a nonzero transverse label

**PROVED.** Keep \(B,C>0\) fixed. In (116) all axial and transverse labels are read on the same occurrence. Put
\[
  G_h(t,Y,\theta)=
       \sum_{\text{pair }h}e^{-t\lambda(Y,B,C)}e^{2\pi i k\theta}
           \quad(h\ne0),\qquad
  m_{k,h}(t,Y)=\sum_{\text{labels }k,h}e^{-t\lambda(Y,B,C)} .
\]
The second notation can also be used when just \(k\ne0\). For \(t\) bounded below by any positive constant, uniformly for \(Y\ge1\),
\[
        \sum_{(k,h)\ne(0,0)}m_{k,h}(t,Y)\le C_t Y^2,               \tag{391}
\]
where \(C_t\) may be taken constant on each such time range. This follows from (152) and (289) for both spectator directions, with compactness on bounded \(Y\)-intervals. Keeping half of the time in reserve gives exponential suppression in \(|h|\) by (57), with constants depending on \(B,C,t\). In particular the functions \(G_h(t,Y,\theta+w/Y)/Y^2\) for real \(\theta\) are bounded and analytic in a strip \(|\operatorname{Im}w|\le c_t\), with \(c_t>0\) independent of \(Y\).

For a reduced \(m/j\), \(j\ge2\), the trace projected onto a **nonzero** transverse residue \(h\bmod j\) crosses to the trace at \(Y/j,jt\), shift \(m^{-1}/j\), with transverse residue \(mh\bmod j\). This is the untruncated (29), with the same period argument for composite denominators, including both spectator shifts. The common bulk subtraction is unchanged. In passing to (116) the constant disappears under the nonzero projection. To justify the projection directly, (57) and its prelimit (24) keep these positions separated from energy zero on compact shapes. The earlier-time bounds in (114) then give negligible high-energy tails, as in §11.2. This is used for each fixed choice of the lengths and denominator in the **already extracted** additive system. There is no limit in which a growing denominator has to be compared with the mesh.

## 116. Exponential localization for the transverse projection

**PROVED.** For a fixed \(h\ne0\) put \(g=\gcd(|h_1|,|h_2|)\) and
\(D=Y\operatorname{dist}(\theta,g^{-1}\mathbb Z)\). Then
\[
           |G_h(t,Y,\theta)|\le C Y^2 e^{-c D},                   \tag{392}
\]
for \(Y\ge1\), with positive constants allowed to depend on fixed \(t,B,C,h\).

**Proof at large denominators.** Suppose first \(\theta=m/j\) reduced with \(\eta Y\le j\le Y\), for any fixed small \(\eta>0\). We can suppose \(Y\) large enough that \(j>2|h|\). The difference from projecting modulo \(j\) is \(O(Y^2 e^{-c j})\) by (391), (57). In the crossed reading the time is in \([1,1/\eta]\), the long length is \(jt\), and all the transverse labels have Euclidean norm at least
\[
        j\,\operatorname{dist}(\theta h,\mathbb Z^2)
                     \ge c_h j\,\operatorname{dist}(\theta,g^{-1}\mathbb Z).
\]
The last inequality follows by an integer combination of the components of \(h\) equal to \(g\). Thus (391) with half the crossed time and (57) give (392) on these nodes.

**Proof of a sampling fact.** For all large \(Y\) and all real \(\theta\) there are \(\ge cY\) distinct reduced fractions \(m/j\) as above in \(|m/j-\theta|\le A/Y\), with mutual spacings \(\ge Y^{-2}\), for fixed \(A\) large and \(\eta\) sufficiently small. To see this, take the increasing list of all reduced fractions with denominator \(\le N=\lfloor Y\rfloor\) on the line. Neighbors have determinant one in absolute value and denominators \(u,v\) with \(u+v>N\). Indeed, to the right of \(a/u\) solve \(u a'-a v=1\) with \(N-u<v\le N\). Any fraction strictly between these two is a positive integral combination of the two primitive columns, so its denominator is at least \(u+v\). This also gives the spacing assertion. Each gap has length \(1/(uv)\le2/(N\min(u,v))\). All endpoints of gaps meeting the indicated interval are within \((A+4)/Y\) of \(\theta\). Charge each gap with smaller denominator \(<\eta Y\) to an endpoint of that smaller denominator. Among such endpoints with denominators in \([M,2M)\) there are at most \(1+C(A+4)M^2/Y\), by spacing. Summing their two possible adjacent gap lengths over dyadic \(M\) from 1 gives a total at most
\[
                  C/Y+C(A+4)\eta/Y
\]
with numerical constants. Taking \(A\) large and then \(\eta\) small leaves at least \(A/Y\) of the interval in gaps with both denominators \(\ge\eta Y\). These have lengths at most \(1/(\eta Y)^2\). Discard the two end gaps if needed. This proves the sampling assertion.

**Proof between nodes.** Write \(f(w)=Y^{-2}G_h(t,Y,\theta+w/Y)\). It is bounded by \(C\) throughout the strip above. At the scaled sample points \(w\) in \([-A,A]\), it has modulus \(\le C'e^{-cD}\), since moving by \(A/Y\) changes \(D\) by at most \(A\). Choose a fixed \(r>0\) with \(8r<c_t\). Some interval of radius \(r\) and center \(a\in[-A,A]\) contains \(\ge c'Y\) sample points, spaced by at least \(1/Y\). For any \(2\le n\le c'Y/2\) select \(n\) by taking equally separated indices in their ordered list, using the integer part of the index spacing. Their mutual spacings in order are at least \(c''/n\).

Interpolate at these \(n\) points on the complex disk \(|w-a|\le r\). The sum of the absolute values of the Lagrange multipliers is at most \(C_1^n\), since the denominator for position \(i\) is at least \((c''/n)^{n-1}(i-1)!(n-i)!\) and each numerator factor is at most \(2r\). The Cauchy interpolation remainder on \(|z-a|=6r\) costs at most \(C_2(2/5)^n\), by the product formula with denominators \(z-w_i\) at the nodes and the additional Cauchy factor \(1/(z-w)\). For large \(D\) take \(n=\lfloor\gamma D\rfloor\) with \(\gamma>0\) sufficiently small, possible since \(D\le Y\). This gives a bound \(C e^{-c'D}\) throughout the disk. To reach the origin apply the three-circles inequality with radii \(r,2r,4r\), then move the center at most \(r\) toward zero and repeat. Only a bounded number of steps is needed. Here the inequality follows by bounding \(\log|f|\) on an annulus by the affine function of log radius interpolating the boundary log suprema, by the maximum principle. This retains a positive exponent independent of \(Y,\theta\). For bounded \(D\) or bounded \(Y\), (391) suffices. This proves (392). \(\square\)


### 116.1. An upper bound without fixing the transverse label

**PROVED.** For every fixed \(t,B,C>0\), uniformly in \(k\ne0,\ Y\ge1\),
\[
                    \sum_h m_{k,h}(t,Y)\le C_{t,B,C} Y .          \tag{393}
\]
Use the axial function \(f_Y=\Phi_\theta(t;Y)-\Phi(\sqrt{tY};\sqrt{tY})\) and the shortest norm \(b_N\) of §12, \(N=Y/t\). For \(Y\ge t\ge t_0\) the estimates (151)–(152) bound \(|f_Y|\) by \(C N^2\), using (58). At a reduced \(l/q,\ q\le C_0 N\), (59) improves this to
\[
               |f_Y(t,l/q)|\le C_{C_0,t_0}
                                  (N^2/q^4+q^4/N^2).
\]
Indeed in the crossed reading if the aspect is below one, bound the unshifted change by symmetry, and bound the moving sum by its value at aspect one of the same area, by §32.1. Both lengths stay bounded below. For every fixed \(m\ge1\) the derivative in (68) now costs \(C_m N^2\) by the moving bound at half time and (57).

Use exactly the nodes (69) with \(\sigma=1/8\), this time choosing \(m\sigma/4>4\). They have denominators between \(N b_N^{-1+\sigma}/2\) and \(2N b_N^{-1+\sigma}\), so the rational estimate there is \(O(N^2 b_N^{-4+4\sigma})\) using \(b_N^2\le C N\). The interpolation remainder is \(O(N^2 b_N^{-m\sigma/4})\). This proves the bound \(C N^2 b_N^{-7/2}\) everywhere. The first estimate of (70) and a dyadic summation give \(\int |f_Y|\,d\theta\le C N\). The Fourier coefficient at \(k\ne0\) is the sum in (393). Bounded \(Y\) follows by compactness.

**ARGUED (limit of the earlier integer argument).** The analogue of (72) at quadratic growth concerns \(Y^{-1}\) times the heat sum per label. Such a normalization does not preserve the closed class of unit-weight heat lists in §13. For instance \(\lfloor Y/2\rfloor\) copies of one energy, divided by \(Y\), give weight \(1/2\) in the limit. Thus the integer divisibility argument alone would have a missing premise in this case.

## 117. Analytic momentum densities and positive contributions at divisors

**PROVED.** Fix \(B,C>0\). Start with any sequence \(Y\to\infty\), and use \(Y_a=Y/a\) for every positive rational \(a\). Extract a subsequence giving the following limits, with \(h\ne0\):
\[
   P_{a,h}(t,w)=\lim Y_a^{-2}G_h(t,Y_a,w/Y_a),\qquad
   A_{a,h}(t,x)=\int_{\mathbb R}P_{a,h}(t,w)e^{-2\pi i xw}\,dw .
\]
Use a common extraction for all positive times, locally uniform in real \(w\) and positive \(t\). This is possible by (391), (57), differentiating at an earlier time for bounds, and countability of \(a,h\). By (392), \(P\) decreases in modulus at least exponentially at infinity in \(w\), so \(A\) is real analytic in \(x\). Also
\[
                           A_{a,h}(t,x)\ge0.                       \tag{394}
\]
Indeed each defining prelimit of \(P\) is the Fourier transform with positive sign of a positive finite measure on \(k/Y_a\). Multiply by \(e^{-\epsilon w^2-2\pi i xw}\) and integrate. This gives a nonnegative number by the Gaussian Fourier integral. Pass to the limit by (391) and then send \(\epsilon\downarrow0\) by (392) for \(P\).

For a reduced \(l/q\) with \(q\mid g\), at the arc centered there we have
\[
    \lim Y_a^{-2}G_h(t,Y_a,l/q+w/Y_a)
                 =q^{-2} P_{aq,h/q}(qt,qw).                       \tag{395}
\]
For \(q=1\) this is the definition. For \(q>1\), first take \(w>0\), and use \(j=Y_a/(qw)+O_q(1)\), \(l j\equiv-1\bmod q\), \(m=(lj+1)/q\), as in (71). The physical shift error is \(O_{q,w}(Y_a^{-1})\), negligible by (57), (391). Projection modulo \(j\) costs \(O(Y_a^2 e^{-c j})\) before division by \(Y_a^2\). After crossing, the residue is \(mh\equiv h/q\bmod j\), and again the aliases beyond the single pair \(h/q\) are exponentially negligible after normalization. The new time is \(Y_a/j\), length \(jt\), displacement \(qt\). Compare with the shift \(1/i\) at time \(qt\) and length \(Y_a/q\) on the pair \(h/q\), where \(i=j/q+O(1)\) is integral. Projection modulo \(i\), then exchange, give time \(Y_a/(qi)\), length \(iqt\), displacement \(qt\), and the same pair up to exponentially negligible aliases.

These readings agree to \(o(Y_a^2)\). Indeed the times stay in a fixed positive compact interval and differ by \(o(1)\), and the length ratio tends to one. For the fixed nonzero transverse pair, order within each joint label and apply (55) along it as in §70. The change in energy is at most \(o(1)\) times the original energy. The same length change costs \(o(1)|k|/(jt)\) in phase at fixed displacement. Use (57) and (391) with a time margin to sum both errors. This proves (395), the factor \(q^{-2}\) coming from the change of normalization. Reflection of just the long axis preserves the transverse labels by the Wilson reflection symmetry (or use negative \(l\) and reverse the long translation). Continuity covers zero. This proves (395) also for \(w\le0\).

Consequently, for **every** sequence of integers \(k_Y\) with \(k_Y/Y_a\to x\),
\[
   \frac{m_{k_Y,h}(t,Y_a)}{Y_a}
       =\sum_{q\mid g}\frac{c_q(k_Y)}{q^3}
                         A_{aq,h/q}(qt,x/q)+o(1).                 \tag{396}
\]
Here \(c_q\) is the character sum in §12.2. Integrate on the \(g\) cells nearest the centers \(l/q\bmod 1,\ q\mid g\). In each cell use \(w=Y_a(\theta-l/q)\). Equation (392) supplies an integrable exponential majorant independent of \(Y_a\). Use (395) and \(w'=qw\), giving the third power of \(q\) in the denominator. This proves (396). In particular for \(g\mid k_Y\) **every leading term has nonnegative sign**, since \(c_q(k_Y)=\varphi(q)\). The \(q=1\) term is \(A_{a,h}(t,x)\).

## 118. Why one transverse residue must contribute

**PROVED.** In the obstruction setup, \(D_1\not\equiv0\). Otherwise §33 gives \(Q=0\), and §§26–28 exclude (116) with (128) and the first crossings. For some \(t>0\) we therefore have \(D_1(t)>0\). The function \(t^2D_1(t)\) is nonincreasing, by first using (152) in (287) and then taking \(2P(t;C)/C^2\to D_1(t)\) by (155). We show that on the sections \(Y,1,1\) the following estimate holds for **each** nonzero pair \(b\bmod d\), for some fixed \(\tau>0\):
\[
         \liminf_{Y\to\infty}Y^{-2}
              \sum_{h\equiv b\bmod d,\ k\in\mathbb Z}
                           m_{k,h}(\tau,Y)>0 .                   \tag{397}
\]

First take spatial sides \(Y,B,C\), and in the following order open \(Y\), then \(B\), then \(C\). Consider the additive sum shifted by fractions \((0,\theta,\psi)\), divided by \((YBC)^2\). For \(\theta,\psi\in d^{-1}\mathbb Z/\mathbb Z\) let \(q\) denote the order of the pair, with order one for the trivial pair. With iterated upper and lower limits, the answer is
\[
                              \frac{D_1(qt)}{2q^2}.               \tag{398}
\]
For the trivial shift this is (116) by time exchange and (155). For the rest, at least one coordinate has order \(q\), since \(d\) is a prime power. If \(\theta\) does, cross in \(B\) to time \(B/q\), length \(qt\), with some shifts in the latter direction and in \(C\), and no shift in \(Y\), as in §115.1. For the full trace this is equality, before any projection. At fixed \(B,C\) the part after subtraction of the heat of all \(k\ne0\) contributes as in (289), since the \(k=0\) positions changed by the shifts cost \(o(Y^2)\) there. Thus the normalized sum differs from
\[
                     \frac{D_2(qt,C)}{2q^2 C^2}
\]
in upper limiting modulus by at most \(H(B/q;qt,C)/(B^2C^2)\). This vanishes as \(B\to\infty\) by (152). Now send \(C\to\infty\). If instead we cross in \(C\) the corresponding main term is \(D_2(B,qt)/(2q^2 B^2)\), and the error after opening \(B\) is bounded by \(P(C/q;qt)/C^2\) by (287), again vanishing as \(C\to\infty\). This proves (398), without assuming pointwise convergence of all the shifted traces in the first limit.

The finite Fourier transform of (398) gives a strictly positive answer at every pair. Indeed write \(d=p^n\). The values \(D_1(p^j t)/(2p^{2j})\) decrease weakly with \(j\), and the decrease from \(j=0\) to 1 is strict by \(t^2D_1(t)\) nonincreasing and \(D_1(t)>0\). Hence this function of the shifts is a nonnegative combination of the indicators of the subgroups of order dividing \(p^j\), with strictly positive coefficient on the indicator of zero alone. The normalized Fourier transform of each such indicator is nonnegative by character orthogonality. At \(b\ne0\) the projection of the additive sum itself is precisely the ordinary positive heat sum at that residue. Thus we can fix finite \(C\), then \(B\), with strictly positive lower limit in the \(Y\) normalization. This deduction with upper and lower limits follows by taking all the finitely many shift errors small at once, in the indicated order.

Finally (55) within the labels lets us return \(B,C\) to \(1,1\), decreasing the time by the factor \(\max(B,B^{-1})\max(C,C^{-1})\). The transverse pair is nonzero, so the separated-label continuation applies throughout. This proves (397). By (391) at half time and (57), one fixed finite set of pairs \(h\equiv b\bmod d\) already suffices in (397). \(\square\)


## 119. Phase multiplication and accumulation of zeros

**PROVED.** Suppose the lower bound of (390) fails. Extract along a sequence with the indicated sum divided by \(K\) tending to zero. In fact we may even suppose only that for every fixed \(h\equiv b\bmod d\),
\[
                       m_{K,h}(t_*,K)/K\longrightarrow0.          \tag{399}
\]
In (397) we may choose \(\tau\) once. Extract as in §117 with \(Y=K\), and let \(h\equiv b\bmod d\) be fixed. For every positive integer \(j\equiv1\bmod d\), the label \(K/j\) is eventually integral and divisible by \(g=\gcd(|h_1|,|h_2|)\). By (239),
\[
           m_{K/j,h}(j^2 t_*,K)
                   \le m_{K,jh}(t_*,K)=o(K).
\]
Here (239) passes at every fixed shape to the additive limit on nonzero labels by the convergence in §11.2 as extended in §21, with the common factors \(e^{t\beta_n}\to1\). The displayed comparison is then used separately at each \(K\). By log convexity and (393) at time \(\tau/2\), or by decrease when \(\tau\ge j^2t_*\), we obtain \(m_{K/j,h}(\tau,K)=o(K)\). Thus (396) with \(a=1\) shows \(A_{1,h}(\tau,1/j)=0\). These zeros accumulate at the interior point 0. Analyticity proves \(A_{1,h}(\tau,\cdot)\equiv0\), so \(P_{1,h}(\tau,0)=0\) by Fourier uniqueness. This holds for every pair in the finite set sufficient for (397), contradicting that estimate. This proves (390), with upper bound (393).

If no finite set and fixed bound on the energies suffice for the lower estimate, choose a subsequence on which the sum with \(|h|,\lambda\le n\), divided by \(K\), is below \(1/n\), and \(n\) increases to infinity. The tail above energy \(n\) costs \(O(e^{-nt_*/2})\) after division by \(K\), by (393). This gives (399), already excluded. This proves the stated finite-set refinement.

**PROVED (iterated test).** For example assume \(D\) bounded and \(W\to0\). A sufficient condition for \(D\to0\) is
\[
   \liminf_{K=n!\to\infty}\frac1K\limsup_{s\to\infty}
       \sum_{\substack{k=K\\ h\equiv b\bmod d}}
           \exp[-t_*s E_i(Ks,s,s)]=0 .                             \tag{400}
\]
If \(U\) is bounded use (45). Otherwise take first upward half-integer crossings, then extract through (116), with (128) by (102). At each fixed \(K\) the heat sum passes to the one in (390) by the same nonzero-label convergence. This contradicts (400). Conversely \(D\to0\) implies (400) by §46 at each fixed shape. The \(1/K\) and the single exact longitudinal momentum are important. An estimate quadratic in \(K\) for all moving weights would not give (400).

## 120. An estimate directly at increasing physical aspect

**PROVED in §§120–123.** The large \(K\) in (390) can be taken **simultaneously** with the first crossings, up to the following range. Assume \(D\) bounded and \(U\) unbounded, and let \(s_n\to\infty\) be first upward half-integer crossings with \(U_n=U(s_n)\to\infty\). Subsequences are allowed. Take positive integers \(K=K_n\to\infty\) eventually divisible by every fixed positive integer and suppose
\[
                K W(vs_n)=O_v(1)\qquad(v>0\text{ fixed}).           \tag{401}
\]
It suffices to assume this for arbitrarily small fixed \(v>0\), by monotonicity of the density. Then at each prescribed \(t_*,d,b\) as in §115,
\[
      \boxed{\quad
           \sum_{\substack{k=K\\h\equiv b\bmod d}}
                \exp[-t_*s_n E_i(Ks_n,s_n,s_n)]\asymp K .
           \quad}                                                \tag{402}
\]
In the lower bound one may keep just \(|h|\le H\), \(c\le s_n E_i\le H\) for some fixed \(H<\infty,\ c>0\). Thus even the count in such a finite energy range on this sector must be of order \(K\). Here and below the constants in comparisons may depend on the sequence and the fixed test parameters.

Consequently under bounded defect and \(W\to0\), to prove \(D\to0\) one can rule out (402) on just one such sequence in the unbounded-\(U\) case. Such slowly increasing \(K_n\) always exist under \(W\to0\), by using successively \(K=j!\) when the bounds \(K W(s_n/i)\le1,\ 1\le i\le j\) hold on the remaining tail. Unlike (400), the conclusion of (402) applies also if the pressures in (401) are of exact order \(1/K\).

**Proof, notation.** Work in \(s_n\) units. Write \(E\) for the rescaled excitation energies and \(\beta(y,B,C)=yBC p_{3,n}(y,B,C)\). We will use a smaller long length \(Y=rK\) with \(0<r\le1\) **fixed before passage to \(n\)**. In particular the energies, labels and sums below are actual matched limits. We can pass to subsequences in \(n\) to obtain (116), (128), since (401) implies the compact vanishing of the pressure shifts. Write \(Q,D_1\) for this additive limit. Again \(D_1(t)>0\) for some fixed \(t\). The proof must not assume that second moments identified on compact sections at this extraction remain at energy \(\ll1/Y\).

### 120.1. Bounds for fixed transverse lengths

**PROVED.** For fixed positive \(a,B,C\), locally uniformly in them, and \(1\le y\le M K\) with \(M\) fixed, we have
\[
       |F_n(a;y,B,C)-U_n|\le C_M(1+y^2),\qquad
                   0\le\beta(y,B,C)\le C y/K.                    \tag{403}
\]
Indeed read with time \(y\) on the compact section \(a,B,C\). At time 1 the value after subtraction and the first two derivatives are bounded by (102) and convexity, and the exponent upper bound is \(C/K\) by (401). Integrate the second derivative, which increases by at most a fixed factor up to \(M K\). The bound on \(\beta\) follows by monotonicity using \(v<\min(1,B,C)\).

On any fixed compact range of the two transverse lengths, take \(r_0>0\) sufficiently small. For \(1\le y\le r_0K\), (24) gives on every nonzero transverse pair \(h\)
\[
          E\ge c|h|,\qquad E-\beta(y,B,C)\ge c'|h|.               \tag{404}
\]
In fact the corrections in (24) along \(B,C\) are at most \(C y/K\) by (401) from a sufficiently short fixed reference. For the longitudinal label the bound is \(|k|/y\le C(E+1)\), using (401) and monotonicity also at \(\delta_0y\). At fixed \(a>0\), the centered second difference of (403) at \(a\) with step \(a/2\) has terms \(2 e^{a(\beta-E)}(\cosh(a(\beta-E)/2)-1)\). Thus
\[
              \sum_{h\ne0,\ k\in\mathbb Z} e^{a(\beta-E)}
                              \le C_a y^2 .                       \tag{405}
\]
In sums of this form each occurrence with the indicated labels is used once. A time margin gives exponential suppression in \(|h|\), and a strip of uniform analyticity for the longitudinal shift in physical units, exactly as in (391). We will use (405) on a **fixed** pair of transverse lengths even when later sending a different length to infinity.

## 121. Carrying the second moment to the long side

**PROVED.** For \(z>0\), \(L\ge1\) fixed put
\[
     T_n(z,L,r)=
         \frac{F_n(rK;z,L,L)-U_n}{(rK)^2 L^4}.
\]
Then
\[
     \lim_{L\to\infty}\limsup_{r\downarrow0}\limsup_n
             |T_n(z,L,r)-D_1(z)/2|=0 .                            \tag{406}
\]
Here \(r\) can tend to zero after the upper limit in \(n\). In the statement (402) the physical test length will still be \(K\).

**Proof.** Write \(\alpha_i=\beta(z,L,L)-E_i(z,L,L)\), and \(R_n\) for the count \(r_n\) of (116), distinguishing it from the length factor \(r\). For \(i\le R_n\), \(\sum\alpha_i=O_{z,L}(1)\), \(\sum\alpha_i^2=O_{z,L}(1)\), and \(\max\alpha_i\le C_{z,L}/K\). For \(i>R_n\) the exponents are bounded away from zero on the negative side and the heat sum there at time 1 is bounded. All these facts were proved at (114)–(116). Put
\[
            f(x)=\int_0^1(1-u)e^{u x}\,du .
\]
Then, for fixed \(z,L,r\),
\[
             L^4 T_n(z,L,r)
                  =\sum_{i\le R_n}\alpha_i^2 f(rK\alpha_i)+o(1).
                                                                    \tag{407}
\]
Use \(R_n-U_n=O(1)\) and the linear sum bound. Omit the last \(m\) positions in \(i\le R_n\). Their contribution to the right of (407) goes to zero for fixed \(m\): a nonzero limiting energy gives \(f\to0\), and for a zero limiting energy use \(\alpha_i^2\to0\) and bounded \(f\). For the remaining indices the iterated limit of the square sum, first in \(n\), then \(m\to\infty\), is exactly \(Q(z,L,L)\).

The loss relative to \(f(0)=1/2\) can be controlled as follows. Fix \(A>1\), compare the section to \(Az,L,L\) with the same ordered indices, and denote its exponents by \(\alpha_i'\). By (1017) from \(z/2\), with the compact-section shifts bounded by (401),
\[
                  \alpha_i'\le -|\alpha_i|/(2A)
                                      +C_{A,z,L}/K
                              \quad\text{when }\alpha_i<0 .
\]
Thus for \(\alpha_i<-C'_{A,z,L}/K\) we have \(|\alpha_i|\le4A|\alpha_i'|\). The total missing contribution on those indices after deleting \(m\) is at most \(8A^2\) times the corresponding primed square sum. On all remaining indices, positive ones included, \(|f(rK\alpha_i)-1/2|\le C_{A,z,L}r\) for \(0<r\le1\). Therefore
\[
  \limsup_{r\downarrow0}\limsup_n
   \left|T_n(z,L,r)-\frac{Q(z,L,L)}{2L^4}\right|
                     \le 8A^2\frac{Q(Az,L,L)}{L^4}.
\]
Here one first sends \(n\to\infty\) at fixed \(m,r\) and then \(m\to\infty\), using the tail of the low square sum in (116). Now send \(L\to\infty\) by (155), and then \(A\to\infty\) by (156). This proves (406). \(\square\)


## 122. Finding the transverse pair before angular analysis

**PROVED.** At all sufficiently small fixed \(r>0\) there is a time \(\tau>0\) independent of \(n,r\) for which
\[
       \liminf_n (rK)^{-2}
            \sum_{h\equiv b\bmod d,\ k\in\mathbb Z}
                        e^{-\tau E_i(rK,1,1)}>0.                  \tag{408}
\]

**Proof.** Take \(z=t\) with \(D_1(t)>0\), and spatial sides \(Y=rK,L,L\). Shift on the two sides \(L,L\) by \(\theta,\psi\) as in §118. Normalize by subtracting \(U_n\) and dividing by \(Y^2 L^4\). We again get (398), in the sense that the iterated upper limit of the absolute difference vanishes in the order \(n\), then \(r\downarrow0\), then \(L\to\infty\). The unshifted assertion is (406). For a pair of order \(q>1\) cross in the coordinate of order \(q\). The new time is \(L/q\), the section \(Y,qt,L\), and the shift acts only on the last two of these coordinates. The unshifted value in this reading gives \(q^{-2} T_n(qt,L/q,r)\) if **both** other long sides were \(L/q\). In fact one is \(L\). For that case use (406) with the two sides \(L/q,L\) and denominator \(Y^2 (L/q)^2 L^2\), then multiply by \(q^{-2}\). The proof of (406) applies verbatim with this replacement since (155) is a joint limit and all comparisons before that limit are at fixed sections.

The loss to the new shift, before normalization, has upper limiting modulus \(O_{q,t}(Y^2)\) in the following precise sense:
\[
   \limsup_{r\downarrow0}\limsup_n Y^{-2}
        \sum_{h'\ne0} e^{(L/q)[\beta(Y,qt,L)-E_i(Y,qt,L)]}
                                  \le C_{q,t},\qquad L\ge1 .
\]
Here \(h'\) refers to the pair on \(qt,L\). Indeed extend the last length from 1 to \(L\) by (1017) inside each nonzero pair, keeping all labels. Use reference \(1/2\). Its \(k_n(1/2;Y,qt)\) correction and \(\beta(Y,qt,L)\) are \(O_{q,t,L}(r)\) by (401). Thus
\[
                 E_i(Y,qt,L)\ge E_i(Y,qt,1)/(2L)
                                           -O_{q,t,L}(r)
\]
on the ordered sublist. Use (405) at time \(1/(2q)\) on \(Y,qt,1\) and then let \(r\downarrow0\) at fixed \(L\), removing the exponential of the error. This proves the bound. At most twice this sum is lost, so its normalized contribution vanishes as \(L\to\infty\). This proves the asserted angular limits.

By the same finite Fourier argument as in §118, take one sufficiently large fixed \(L\) and all sufficiently small fixed \(r\). The heat sum on \(h\equiv b\bmod d\) at \(t;Y,L,L\), divided by \(Y^2\), has positive lower limit. The common leading factor can be dropped since its logarithm is \(O_{t,L}(r)\). Finally change \(L,L\) to \(1,1\) by (1017) on those labels, with reference \(1/2\) in both changes. It gives \(E_i(Y,1,1)\le 4L^2 E_i(Y,L,L)+O_L(r)\) on the sublists. Take \(\tau=t/(4L^2)\). This proves (408). At all small enough \(r\), a finite set of transverse pairs suffices, by (404)–(405) at half time. \(\square\)

## 123. Completing the simultaneous estimate

### 123.1. The needed uniform angular estimate

**PROVED.** With spectators 1,1, use the full weights \(e^{a(\beta-E)}\) in \(G_h(a,y,\theta)\) at the \(n\)-th section. For \(0<a\le A\), \(1\le y\le r_1 K\) with \(r_1>0\) sufficiently small depending on \(A\), the following estimates hold, with constants allowed to depend on \(a\):
\[
   \begin{split}
      |G_h(a,y,\theta)|
          &\le C_a y^2\exp\{-c_a |h|-c_a y
                             \operatorname{dist}(\theta h,\mathbb Z^2)\},\\
      \sum_{\text{labels }k,h}e^{-aE_i(y,1,1)}
          &\le C_a y e^{-c_a |h|}
                            \qquad(k\in\mathbb Z,\ h\ne0).
   \end{split}                                                     \tag{409}
\]
The constants hold for all sufficiently large \(n\) at each fixed \(a\). We use the estimates also for \(a\) in compact subintervals, where constants can be uniform.

**Proof.** We detail the changes in §116. Use (404)–(405) on \(y\) and on each crossed length \(ja\), \(\eta y\le j\le y\), choosing \(r_1\) to ensure \(r_1\max(1,A)\le r_0\). The bounded range of \(y\) where \(ja<1\) may be treated by (405) on \(y\) alone by increasing constants. Directly, (404)–(405) give \(C_a y^2 e^{-c_a|h|}\). Put \(D'=y\operatorname{dist}(\theta h,\mathbb Z^2)\le y\). When \(D'\) is bounded by a sufficiently large constant times \(|h|\), the direct estimate suffices. Otherwise \(|h|<\eta y/2\), and at the scaled nodes of the proof of (392) the corresponding distances \(D'\) stay above half their original value, since the change is at most \(A_0|h|\) with \(A_0\) the fixed sampling radius there. Thus projection to \(h\bmod j\) has aliases bounded by \(C_a y^2e^{-c_a j}\) and the crossed sum is bounded by \(C_a y^2 e^{-c_a D'}\). Use the same strip interpolation with \(D'\) in place of \(D\) to retain this latter bound with a decreased positive exponent. Combine with the direct estimate by taking the geometric mean. Integration now costs a factor \(C_a/y\), since for any nonzero component \(h_i\), the fraction \(h_i\theta\bmod1\) has uniform distribution for uniform \(\theta\), and the distance to \(\mathbb Z^2\) dominates that single-coordinate distance. Drop \(e^{a\beta}\ge1\). This proves (409). \(\square\)

In particular the upper bound in (402) holds. Choose a small fixed \(r\) so (409) holds at \(y=Y=rK\) for \(A\ge t_*\). For the change \(Y\to K\), (1017) at reference \(Y/2\) gives
\[
               \tfrac r2 E_i(Y,1,1)-C_r
                   \le E_i(K,1,1)\le (2/r) E_i(Y,1,1)+C_r         \tag{410}
\]
in every specified joint label, by (401) at a fixed small reference to bound the pressure terms. Sum the second line of (409) at \(a=r t_*/2\) over \(h\ne0\). This also proves exponential tail bounds in \(|h|\) and, by using half time, in \(E_i(K,1,1)\), after division by \(K\). Moreover at \(k=K\), (24) gives \(E_i(K,1,1)\ge c>0\) for large \(n\), since \(k_n(\delta_0 K;1,1)=o(1)\) by (1689) from a fixed length and (401). This last \(k_n\) is a pressure correction, not an integer label.

### 123.2. Reading the arcs in the simultaneous limit

**PROVED.** Suppose the lower bound in (402) fails. Take the failing subsequence and the above additive extraction on its fixed shapes. Choose \(\tau\) as in (408), and \(r>0\) small enough for (408), (409) at \(A\ge\max(1,t_*,\tau)\), and for (404)–(405) at lengths \(\le 2\max(1,\tau)Y\). We may further require \(2\max(1,\tau)Y\le r_1'K\) for (409) at \(A=1\) if needed, by decreasing \(r\).

Take the profiles of §117 at time \(\tau\), length \(Y\), with the full weights. Use compact extraction also for the finitely or countably many pairs \(h/q\), times \(q\tau\), lengths \(Y/q\), \(q\mid g\). These latter profiles satisfy the same exponential localization in physical displacement, with constants depending on \(q\): in the proof of (409) the crossed lengths there are \(\le (Y/q)q\tau=Y\tau\), in the permitted range. Thus (394) holds for every required profile. For (395) at a fixed \(q\mid g\), it suffices first to take \(1<w<2\). Then \(j=Y/(qw)+O_q(1)\), \(i=j/q+O(1)\), and the two crossed lengths \(j\tau,iq\tau\) are in the permitted range. The time coordinates remain in a fixed positive compact interval for this \(q\). Aliases are negligible by (404)–(405). The comparisons within the same pair and longitudinal label between the two crossed lengths are valid with \(o(1)(1+E)\) energy error, uniformly in the positions. Indeed (1017) with reference half the shorter length compares the corrected energies with factor \(1+O_q(1/Y)\), and the pressure correction is bounded and changes by \(o(1)\) by convexity and its bound on lengths down to half that reference. For \(\beta\) one adds the linear term \(y p_{2,n}(1,1)\), with slope \(O(1/K)\). This proves agreement of the two normalized sums as in (395), using the longitudinal bound after (404). The limits at both centers are analytic in \(w\) in a strip by (404)–(405) and complex compactness. Hence agreement on that open interval suffices for all real \(w\). This avoids any need to control crossed lengths \(Y\tau/(qw)\) for \(w\) arbitrarily close to zero. The integral argument for (396) now applies to these profiles, with the full weights on its left, by (409).

For each \(h\equiv b\) and fixed \(j\equiv1\bmod d,\ j>0\), (239) at length \(K\) bounds the \(K/j,h\) heat sum there at \(j^2 t_*\) by \(o(K)\). By (410) its sum at length \(Y\) and time \(2j^2t_*/r\) is \(o(K)\). Use decrease or log convex interpolation with (409) at \(\tau/2\) to get \(o(Y)\) at time \(\tau\). Multiplication by \(e^{\tau\beta}\) costs a bounded factor. Since \(g\mid K/j\) eventually, (396) now forces zeros at every \(x=1/(rj)\) of the unshifted-arc density \(A_{1,h}(\tau,x)\). As in §119 this contradicts (408). The tail bounds and energy lower bound following (410) prove the finite-range version. This completes (402). \(\square\)

**ARGUED (what is absent).** This locus of required heat weight is much thinner than the total heat count. It is still a necessary condition on a hypothetical unbounded population under bounded defect and small pressure. The argument supplies no upper estimate \(o(K)\) on that sector of the Yang–Mills trajectory.


## 124. A sign constraint on the entire continued spectrum

**PROVED in §§124–127. Main improvement for the first-gap test.** In this section \(\kappa_R(x)=k(x)\) of §1 with spectators \(2R,2R\), and \(\mathfrak a=\lim_{t\to\infty} t^2p_1(t)\). Suppose on an unbounded sequence \(R\) there is a fixed \(m>0\) with
\[
       E_2(x,2R,2R)\ge m \qquad
                 (R/4\le x\le D_1 R^2\log R) ,                  \tag{411}
\]
where \(D_1\) is the sufficiently large constant of (1755), unrelated to (155). Then
\[
 \boxed{\qquad  \mathfrak a=0.\qquad}                            \tag{412}
\]
If the successive ratios of this sequence are bounded, **\(D\to0\)**. No hypothesis of local score reconstruction, differentiability of a scaling limit, or entropy or multiplicity bound beyond the matched inputs is needed here. In particular the contrary pressure scenario analyzed in §§105–110 cannot occur under (411).

**CITED (unrefereed).** The ingredients from src/build.md are the double heat sums at 39676–39700, the sector and determinant construction at 16651–16705, (1689)–(1692) at 26662–26717, the strip and log estimates at 26725–26747, the small-pressure implication at 26792–26818 and 26840–26856, the first-gap estimates at 27574–27622, 28155–28185, and the pressure corner mechanism at 27920–27985. Use §§105–107 for the version of the latter centered at a prescribed slope. The first-gap hypothesis (411) itself remains a dynamical assumption here.

**Idea of the proof.** The positive real pressure would have to turn down to zero over a bounded physical width, with an analytic, exponentially decreasing, nonconstant limiting profile. The angular sector bound of the double heat sums gives an **absolute** imaginary-part estimate on a continuation of the ground exponent. We need a **sign**. A maximum principle on the full analytic set of spectral exponents, tilted by the reciprocal of a logarithm, gives this sign in the limit. The tilt is chosen to suppress both very negative exponents and linear growth on a large semicircle. The resulting positive harmonic function cannot have the required exponential decrease on arbitrarily wide half-strips.

### 124.1. Local analytic sets selected by all time steps

**PROVED.** Suppose for contradiction that (411) holds with \(\mathfrak a>0\). Use \(\sigma_R\) and a limiting profile \(f\) of (366), §107. The properties used first, for any fixed \(T\ge2\) and all sufficiently large \(R\) depending on \(T\), are
\[
 \begin{gathered}
    \sigma_R\ge R,\qquad v=R/8,\qquad 0\le\kappa_R(v)\le C R,\\
    0\le\kappa_R(\sigma_R+x)\le C(1+(-x)_+)\qquad(|x|\le 2T).
 \end{gathered}                                                   \tag{413}
\]
The constant is independent of \(T,R\). Write \(s=\sigma_R+z\) and take \(|z|<2T\), including both half-disks. Let
\[
      \mathcal Z(\ell,s)
       =e^{-\ell s(2R)^2 p_2(2R,2R)} F(\ell;s,2R,2R)
       =\sum_i e^{\ell(\kappa_R(s)-E_i(s,2R,2R))}
\]
on the real lengths. It is symmetric in \(\ell,s\). We will construct a closed set of pairs \((z,\lambda)\), relatively closed over this open disk, with these properties:
\[
 \begin{split}
     \Re\lambda&\le\kappa_R(\sigma_R+\Re z),\\
     |\Im\lambda|&\le \eta_R(\kappa_R(v)-\Re\lambda),
                \qquad \eta_R\le C T/R,\\
     z\in\mathbb R&\ \Longrightarrow\ \lambda\in\mathbb R .         \tag{414}
 \end{split}
\]
All quantities with real arguments here refer to the ordinary matched representative. The set contains the graph of every analytic continuation of the real ground exponent along paths in the disk where such a continuation is available. At each of its points it contains a nonconstant holomorphic arc through that point whose \(z\)-coordinate is nonconstant. It is not required that the ground branch itself extend to the whole disk.

**Construction.** Suppress \(R\) on \(\kappa\). Normalize \(\mathcal Z\) by multiplying by \(\exp[-(\ell+s)\kappa(v)]\). On real lengths \(>v\) the result is bounded by its finite value at \((v,v)\), since the exponents in either direction are now nonpositive. This is (1010) with \(a=0,\ c=d=\kappa(v)\) and both lower thresholds \(v\). Use (1011) for this normalization. Choose
\[
     \eta_R=4T/(\sigma_R-v-2T),\qquad \theta_R=\arctan\eta_R.
\]
For every complex \(\ell=v+\rho e^{i\phi}\) with \(\rho>0,\ |\phi|<\pi/2-\theta_R\), form
\[
 \begin{split}
       p_j(z)&=e^{-j\ell\kappa(v)}\mathcal Z(j\ell,s),\\
       \mathcal D_\ell(w,z)&=
          \exp\left(-\sum_{j\ge1}p_j(z)w^j/j\right)\qquad(|w|<1).
 \end{split}
\]
Indeed \(|\arg(s-v)|<\theta_R\) here and \(|\arg(j\ell-v)|\le|\phi|\), so the \(p_j\) are bounded uniformly in \(j\) on compact subsets. The determinant is nonzero for \(|w|<1\) and has an entire extension in \(w\), holomorphic jointly with \(z\). This is exactly the coefficient argument of (1014) at src/build.md lines 16686–16699. For clarity, the Cauchy coefficient bound on compact sets is \(C\,2^j\) at order \(j\), while on a real compact interval the product formula gives \(C_1^j/j!\) by the finite sum of absolute values of the bases. The maximum principle on a half-disk with a subinterval of that real interval as part of its diameter, followed by three-circles on overlapping disks, gives decay faster than each geometric sequence throughout the disk locally uniformly. This proves the extension also for the present restriction in \(z\).

Take the simultaneous zero set in \(z,\lambda\) of
\[
                 \mathcal D_\ell
                    \big(e^{\ell(\kappa(v)-\lambda)},z\big)=0       \tag{415}
\]
for **all** such \(\ell\), and delete its isolated points, equivalently take its set of accumulation points relative to this domain. The graph assertion follows from the identity theorem, since for real \(z\) the determinant has the product over the bases \(e^{\ell(\kappa(s)-E_i-\kappa(v))}\). The graph of a branch belongs also to the set after deletion. Using all real \(\ell>v\) excludes any logarithmic alias at a real \(z\), since \(\ell\Im\lambda\) would have to belong to \(2\pi\mathbb Z\) for every such \(\ell\).

For real \(\ell>v\) and complex \(z\), absolute values in the **other** time reading give
\[
      |p_j(z)|\le
           e^{-j\ell\kappa(v)}\mathcal Z(j\ell,\Re s)
           \le C_{\ell,\Re s} e^{j\ell(\kappa(\Re s)-\kappa(v))}.
\]
The last constant is the excitation heat sum at \(\ell\) and that real section. The defining exponential is therefore nonzero for \(|w|<e^{\ell(\kappa(v)-\kappa(\Re s))}\), by convergence and uniqueness of continuation. This proves the first line of (414). For complex \(\ell\), nonvanishing in the unit disk gives
\(\Re[\ell(\kappa(v)-\lambda)]\ge0\). Let \(\rho\to\infty\) and take both limiting rays for \(\phi\). This proves the second line of (414). In particular the sector bound is available on the whole selected set with one angle, even if analytic continuation from the ground would encounter collisions.

**Proof of the arc assertion.** Here is an elementary justification to address the deletion and the infinitely many tests in (415). At a point of the remaining set, use first just one real \(\ell>v\). At the given \(z_0\) this equation is not identically zero in \(\lambda\), by nonvanishing for large positive \(\Re\lambda\). Enclose the root \(\lambda_0\) in a small circle with no other zeros in its closed interior. Over a sufficiently small disk about \(z_0\) the zeros inside that circle are the roots, with repetitions, of a monic polynomial in \(\lambda\) with holomorphic coefficients. Indeed the argument principle gives a fixed finite count and holomorphic power sums by integrating the logarithmic derivative times powers of \(\lambda\) over that circle. Use Newton's identities. Off the center of a possibly smaller disk the number of distinct roots is constant. To see it, take the maximal number \(j\) of distinct roots near the point. The determinant of the matrix of power sums of orders \(a+b\), \(0\le a,b<j\), is nonzero where that number is attained, by the square Vandermonde formula with positive integer multiplicities, and vanishes when there are fewer distinct roots. Its zeros are isolated. The distinct roots are locally holomorphic away from the center, by separating small circles and dividing the first power sum by the fixed multiplicity on each. Going around the puncture permutes finitely many roots. After the substitution \(z=z_0+\xi^N\) with \(N\) a common multiple of the cycle lengths they are single-valued holomorphic functions of \(\xi\), bounded and hence removable at zero.

A sequence of distinct simultaneous zeros approaching the point has a subsequence on one of these finitely many parametrized branches with \(\xi\to0\), \(\xi\ne0\). For **each** \(\ell\) the equation (415) on this branch is holomorphic and vanishes on that same subsequence. It therefore vanishes on the whole arc. All points of the arc are themselves accumulation points. This proves the assertion. \(\square\)


## 125. The logarithmic tilt

**PROVED.** On every open upper-half-plane region where the centered pressure profiles have holomorphic convergence from the real ground branch, by continuation in a fixed bounded disk containing the paths used, the limiting branch satisfies
\[
                            \Im f(z)\le0.                         \tag{416}
\]
In particular this holds in the upper part of the strip of §107, and on its extensions used below.

**Proof.** For \(0<\epsilon<1\) and \(\Im z\ge0\), take the branch with argument in \((-\pi,0)\) in
\[
              a(z)+i b(z)=\frac{1}{1+\epsilon\log(-z-i)} .
\]
Both \(a,b\) are strictly positive there since \(|z+i|\ge1\). On the selected set of §124 in the closed upper half-disk of radius \(T\), consider
\[
              u(z,\lambda)=\Im[(a(z)+ib(z))\lambda].
\]
For \(T,\epsilon\) fixed and then \(R\) sufficiently large, \(b-a\eta_R\) has strictly positive minimum there. Consequently
\[
       u\le a\eta_R\kappa_R(v)+(b-a\eta_R)\Re\lambda .             \tag{417}
\]
This bound controls the end at \(\Re\lambda\to-\infty\), with no need to bound the number of branches. On the real diameter use instead \(u=b\lambda\) and (413)–(414). For \(x<0\) the argument of \(-x-i\) has magnitude \(\le C/(1+|x|)\), and for \(x\ge0\) the upper bound for \(\lambda\) is constant. Thus \(u\le C\epsilon\) on the diameter, with \(C\) independent of \(T,\epsilon,R\). On the outer semicircle, \(a,b\le(1+\epsilon\log T)^{-1}\), so (413), (414), (417) give
\[
                 u\le \frac{C T}{1+\epsilon\log T}.
\]

The harmonic function
\[
      H_T(z)=\frac{2}{\pi}\Im\log\frac{T+z}{T-z}
\]
is between zero and one in the upper half-disk, with boundary values zero along the open diameter and one along the open semicircle. It is \(O(|z|/T)\) when \(|z|\le T/2\). The preceding boundary estimates imply everywhere in the open upper half-disk on the selected set
\[
          u(z,\lambda)\le C\epsilon+
                        \frac{C T}{1+\epsilon\log T} H_T(z).      \tag{418}
\]
For details, subtract the right side and add \(\delta(|z|^2-T^2)\) for \(\delta>0\). If the difference has positive supremum, (417) and then (414) keep any maximizing sequence in a bounded set of \(\lambda\)'s. Relative closedness and the diameter and arc bounds give a positive maximum at an interior point. At the two corners use \(H_T\ge0\) and the diameter bound at the limiting point. On the holomorphic arc through an interior maximum the terms other than \(\delta |z|^2\) are harmonic. The mean of \(|z|^2\) on a sufficiently small parameter circle is strictly greater than its central value since \(z=z_0+\xi^N\) on that arc. This contradicts maximality. Send \(\delta\downarrow0\) to obtain (418).

Take a fixed point reached on the ground branch as specified in the assertion. For every sufficiently large fixed \(T\), this point on the graph at finite \(R\) belongs to the selected set by (415), for all sufficiently large \(R\). Take \(R\to\infty\) in (418), **then \(T\to\infty\)** at fixed \(\epsilon\). The second term tends to zero. Thus
\[
            \Im\!\left[\frac{f(z)}{1+\epsilon\log(-z-i)}\right]
                                                        \le C\epsilon .
\]
Let \(\epsilon\downarrow0\). This proves (416). The tilt has used the one-sided bound at positive real displacements in (413). A two-sided linear upper bound on \(\lambda\) instead would not suffice on the positive half of the diameter. \(\square\)

## 126. Exponential decay and the sign are incompatible

**PROVED.** For every fixed \(H>0\), the \(f\) of §107 extends holomorphically to
\[
                   \Re z>x_H,\qquad |\Im z|<2H
\]
for a finite \(x_H\). The sign (416) applies there for \(\Im z>0\), and
\[
                 |f(x+i y)|\le C_H e^{-c x}
                         \qquad(x\ge x_H+2H,\ |y|\le H),          \tag{419}
\]
with the same positive decay exponent \(c\) as on the real axis in (366), independent of \(H\).

**Proof.** Use the proof of (368) with \(r=32(H+1)\), at real centers \(s=\sigma_R+x\) for fixed \(x\) sufficiently large depending on \(H\). Uniformly on that center's real interval of radius \(8r\), \(\kappa_R\) is bounded by \(C e^{-c(x-8r)}\) by (366), as small as needed compared with \(m\) in Lemma 797. More explicitly for arbitrarily large \(L\) at each fixed sufficiently large \(R\), use
\[
          \mathcal Z(jL,s+w),\qquad j=1,\sqrt2 .
\]
On the real diameter the logs are \(jL\kappa_R(s+w)+g_R(jL;s+w)\), with the last term at most \(e^{-m L/2}\) by (411) on this interval and the heat bound at an earlier time, for large enough \(L\) depending on \(R\). On the disk their log moduli are bounded above by the same real majorant at \(\Re w\). The real values are at least one. Lemma 797 with \(N=mL/4\) applies by taking \(x_H\) large. Its log bound on radius \(r/8\) gives bounded holomorphic functions after dividing the first log by \(L\). Let \(L\to\infty\) to obtain the extension of \(\kappa_R\) there, by normal families and the real identity. These are continuations of the real top branch and satisfy
\[
                 \Re\kappa_R(s+w)\le\kappa_R(s+\Re w)
\]
on those disks, by the same real-majorant inequality before taking that limit.

This construction is uniform over each fixed compact interval of allowed \(x\) as \(R\) increases, and the extensions agree on overlapping disks by the identity theorem. Passing along the subsequence of §107 gives \(f\) and convergence on compact subsets there. The pointwise graph requirement in §125 holds by (415) on any such fixed disk in a sufficiently large disk about zero. The real-part estimate passes as well. On a disk of radius \(2H\) centered at \(x\ge x_H+2H\) we now have \(\Re f\le A=C e^{-c(x-2H)}\), and \(0\le f(x)\le A\). The modulus on radius \(H\) is \(O(A)\): apply the disk Schwarz estimate to \((f-f(x))/(2A'-f-f(x))\) with \(A'=2A\), whose modulus is at most one and which vanishes at the center. This proves (419).

**Contradiction.** In the half-strip on the right and above the real line the harmonic function \(u=-\Im f\) is nonnegative. It must be strictly positive there. An interior zero gives constancy of \(u\) by the mean value property, hence constancy of the holomorphic \(f\), contradicting \(f'(0)=-\delta\) by continuation. At height \(H\), center disks of radius \(H/2\) sufficiently far to the right. The Poisson kernel on such a disk gives
\[
                  u(x+H/4+iH)\ge \tfrac13 u(x+iH),
\]
since at half radius the minimum ratio of the Poisson kernel to its central value is \(1/3\). Iteration contradicts (419) on choosing \(H\) so large that \(e^{cH/4}>3\). This proves (412). \(\square\)

## 127. What the sign argument buys for the cube

**PROVED.** Under (411), at the eligible \(R\)'s the small-pressure step of the unrefereed draft gives \(W(2R)\le C (mR)^2 e^{-mR/16}\) by (412), (1701), (1703) and the proof for the length range of (1755). Explicitly \(\kappa_R(R/8)/R\to0\) by (1701) with the two spectators tending to infinity. This is the input in the proof of Theorem 799 with the range of §440 as checked at src/build.md lines 27924–27931. Use the one-length drop to pass from \(\kappa_R(R)\) to \(W(2R)\) as in (1703). See also §98. With bounded successive ratios the same exponential conclusion with a possibly smaller rate holds on the full tail by pressure monotonicity. Now \(\frac{d}{d\log s}\log U(s)\le4W(s)\) bounds \(U\), and (45) proves \(D\to0\).

Conversely, the conclusion of §46 has a low cluster of some fixed size \(p\), and implies a first gap on fixed-shape cubes if \(p=1\). Neither \(p=1\) nor a uniform gap on the whole elongated range (411) is implicit in the sign proof. The point of §§124–126 is the removal of the residual coefficient / large thermal multiplicity obstruction **given** the indicated first gaps. In particular, under those gaps one need not verify the additional hypotheses (348) or (364). I did not prove those hypotheses in the earlier approach, and I did not infer a local representation of thermal energy from a vacuum charge identity.


## 128. A finite-size replacement for the sign argument

**PROVED.** With \(R,\kappa=\kappa_R,\mathcal Z\) as in §124, let \(a\ge R/2\), \(v=a/4\), \(D_0=\kappa(v)/a\), for \(R\) sufficiently large. Here \(D_0\) is a bound for a slope, unrelated to the cube defect. There is a closed spectral set as in §124 over \(|s-a|<a/4\) with the graph and arc properties there, on which
\[
 \Re\lambda\le\kappa(x),\qquad
 |\Im\lambda|\le\frac{|y|}{x-v}(\kappa(v)-\Re\lambda)
 \qquad(s=x+i y).                                                \tag{420}
\]
For **every** \(P\in[a-a/32,a+a/32]\) and \(|s-a|\le a/8,\ y>0\) on that set,
\[
 \boxed{\quad
     \Im\frac{\lambda-\kappa(P)}{P-s}\ \le\ K y,
            \qquad K=C D_0/a ,
 \quad}                                                         \tag{421}
\]
with an absolute \(C\). In particular for any analytic piece \(\lambda(s)\) of that set real on the real axis the function
\[
      V_P(s)= K y-\Im\frac{\lambda(s)-\kappa(P)}{P-s}
\]
is nonnegative harmonic in its upper region. For the leading branch at a regular real point \(x\ne P\) its inward normal derivative equals
\[
      b_P(x)=K+\frac{\kappa(P)-\kappa(x)-(P-x)\kappa'(x)}
                              {(P-x)^2}.                         \tag{422}
\]

**Proof.** In §124 first take the simultaneous zeros just for real \(\ell>v\) and delete isolated points. The real-part bound, graph inclusion, no-alias property on the real axis and arc proof are unchanged. For each fixed complex \(s\) in this disk, (415) then holds also for every \(\ell\) with
\[
        |\arg(\ell-v)|<\pi/2-|\arg(s-v)|.
\]
Indeed the determinant there is holomorphic in \(\ell\). For a compact subset of these \(\ell\)'s, use the connected open sector of \(s'\)'s with \(|\arg(s'-v)|\) strictly less than \(\pi/2-\max|\arg(\ell-v)|\). In this sector the coefficient argument at (415) is uniform on the compact set of \(\ell\)'s. In particular the factorial bound on each compact real interval of \(s'\)'s is uniform since \(\min\Re\ell>v\), and the geometric bounds from (1011) are uniform on each compact subset of \(s'\)'s. Thus the power series of the entire determinant converges locally uniformly also in \(\ell\), and the assertion follows by the identity theorem. The limiting-ray proof of (414), now taking both extremal angles for this particular \(s\), gives (420).

Fix \(\delta>0\) and replace \(\kappa(P)\) in (421) by \(\kappa(P)+\delta\). The left side multiplied by \(|P-s|^2\) is at most
\[
 y\big\{(1-\zeta)\Re\lambda+\zeta\kappa(v)-\kappa(P)-\delta\big\},
                    \qquad \zeta=|P-x|/(x-v).
\]
Here \(\zeta\le1/2\). By (420) and continuity of \(\kappa\), this bracket is negative in some neighborhood of \(P\), uniformly in \(\lambda\). On the outer semicircle the left side without multiplication is at most \(C y\kappa(v)/a^2\), by the distance to \(P\). As \(y\to0\) away from the pole its upper limit is at most zero, uniformly on compact sets of \(x\)'s separated from \(P\). Finally in compact subsets of the open upper half-disk it tends uniformly to \(-\infty\) as \(\Re\lambda\to-\infty\). These are the boundary and compactness bounds needed to apply exactly the arc maximum argument in §125, subtracting \(K y\) and adding \(\epsilon(|s-a|^2-a^2/64)\), then taking \(\epsilon\downarrow0\). This proves the estimate with \(\delta\), and \(\delta\downarrow0\) proves (421). Formula (422) follows by differentiation. \(\square\)

**PROVED (supporting lines).** Equivalently on this part of the upper spectral set, put \(\Lambda=\lambda+K s^2\), \(h(P)=\kappa(P)+K P^2\). Then
\[
               \Re\Lambda+(P-x)\frac{\Im\Lambda}{y}\le h(P)       \tag{423}
\]
simultaneously for the indicated \(P\)'s. This is (421) multiplied by \(|P-s|^2/y\) and rearranged. In particular it controls the real line determined by the complex point even when the individual real level at \(x\) would not specify a global branch.


## 129. A shrinking first-gap criterion

**PROVED in §§129–133.** There are sufficiently large fixed \(C_0,C_1\) and \(c>0\) (allowed to depend on the matched upper bounds) such that the following implication holds for each sufficiently large \(R\). Let \(0<m\le1\) and suppose
\[
 \begin{split}
       R m^7 &\ge C_1,\qquad Y=C_0 R^2(\log R)/m,\\
       E_2(x,2R,2R)&\ge m \qquad (R/4\le x\le Y).
 \end{split}                                                     \tag{424}
\]
Then
\[
             \boxed{\quad W(2R)\le C R m\,e^{-c Rm} .\quad}       \tag{425}
\]
In particular \(m=C R^{-1/7}\) with sufficiently large fixed \(C\) suffices, and the condition is on just one pair of spectators per sample. On samples with bounded successive ratios this gives \(D(s)\to0\). This strengthens the fixed-gap conclusion of §§124–127, with a choice of the long endpoint as displayed. The proof also gives a version with the actual local slope scale in place of a constant. It makes no inference that (424) holds in SU(2).

**CITED (unrefereed).** Besides §§1 and 128 use src/build.md lines 26662–26717, 26725–26758, 26780–26818 and 26850–26854. In particular (1691) gives
\[
       0\le\kappa(x)\le C R^2/x,\qquad
       |\kappa'_\pm(x)|\le C R^2/x^2
                       \quad(x\ge R/4)                           \tag{426}
\]
where the derivative bound also uses convexity and the secant from \(x/2\). Write \(g(\ell;x)=\log M(\ell;x,2R,2R)\).

### 129.1. A local separation lemma

**PROVED.** There are absolute \(\delta_0,c_2>0\), which can be decreased, with the following property. On a real interval \(I=[u-r,u+r]\subset[R/4,Y]\) suppose
\[
          0\le\kappa(x)-d\le\delta_0 m\qquad(x\in I)              \tag{427}
\]
for some real \(d\), and assume the first gaps of (424). Then the ground exponent \(\kappa\) is holomorphic on \(|s-u|<c_2 r\), meaning it has such an extension there. It satisfies
\[
             \Re\kappa(s)\le\kappa(\Re s).
\]
In that disk wherever the common zero set of §128 is used, every point has either \(\lambda=\kappa(s)\) or \(\Re\lambda\le d-m/4\).

**Proof.** For real \(L\to\infty\) use \(e^{-j L d}\mathcal Z(jL,s)\), \(j=1,\sqrt2\), on the disk of radius \(r\). On \(I\), \(g(jL;x)\le C_{R,I}e^{-m L}\) for \(L\) sufficiently large. This follows by removing the single leading term and using a fixed earlier heat sum bounded on \(I\), since \(R,m\) are fixed here. The real logs are \(jL(\kappa(x)-d)+g(jL;x)\), and bound the complex log moduli above at the real parts by positivity in the other reading. Thus Lemma 797 (src/build.md 26741–26747) applies with its radius \(r/8\) and \(N=mL/2\) by decreasing \(\delta_0\). The logs divided by \(L\) for \(j=1\), plus \(d\), form a bounded family on \(|s-u|<r/64\). Any subsequential analytic limit agrees with the real ground exponent there, giving the asserted extension and real-part bound.

In a smaller fixed concentric disk consider
\[
                 G_L(s)=e^{-L d}
                   [\mathcal Z(L,s)-e^{L\kappa(s)}].
\]
Its modulus is at most \(3e^{\delta_0 m L}\) for large \(L\) by the preceding bounds, and on the real diameter it is \(O_{R,I}(e^{-(1-\delta_0)m L})\). The half-disk maximum estimate with \(H_T\) of §125, centered at \(u\), gives
\[
             |G_L(s)|\le e^{-m L/2}\qquad(|s-u|<c_2 r)
\]
for all sufficiently large \(L\), by taking \(c_2\) small enough so the harmonic weight of the semicircle is below \(1/4\). Use both half-disks. In the determinant for any fixed real \(\ell>v\) subtract the known first base to all powers, using this estimate with \(L=j\ell\) for large \(j\). Specifically,
\[
 \mathcal D_\ell(w,s)
   =(1-w e^{\ell(\kappa(s)-\kappa(v))})
       \exp\!\left[-\sum_{j\ge1}
          e^{j\ell(d-\kappa(v))}G_{j\ell}(s)w^j/j\right]
\]
in the convergence disk of the exponential on the right, by initial equality near zero. That disk includes \(|w|<e^{\ell(\kappa(v)-d+m/2)}\). For (415) with \(\Re\lambda>d-m/4\) the linear factor must vanish. Using all real \(\ell>v\) gives equality \(\lambda=\kappa(s)\). This proves the lemma. \(\square\)


## 130. Relative decay on the small-pressure side

**PROVED.** Choose a fixed \(0<\delta\le\delta_0/4\), sufficiently small. In (424) require for now only \(m\ge1/R\) and that \(C_0\) is sufficiently large. Then for \(\tau\in[R/2,Y/4]\) with \(\kappa(\tau)\le\delta m\),
\[
 \kappa(t)\le C\,\kappa(\tau)e^{-c m(t-\tau)}
                      +\rho,\qquad
 \rho=e^{-c' mY},\qquad \tau\le t\le Y/2.                       \tag{428}
\]
All constants are independent of \(m,R,\tau\).

**Proof.** By (1694), for \(R/4\le x\le Y\), \(g(Y/2;x)\le C R^2(1+\log Y)\). Also \(g(Y/4;Y)\) satisfies the same bound by the proof of (1698). Since \(m\ge1/R\), by increasing \(C_0\) both bounds are \(\le mY/100\) for large \(R\). Transporting the excited terms with the gap at each section,
\[
 g(jY;x)\le e^{-mY/3}\quad(j=1,\sqrt2),\qquad
 |M(z;Y,2R,2R)-1|\le e^{-mY/5}\quad(\Re z=Y/2).                 \tag{429}
\]
Set \(\nu=m/8,\ r=32\pi/\nu,\ l=\tau+8r\). For every real center \(w\in[l,Y/2]\) the disk of radius \(8r\) has real parts between \(\tau\) and \(Y\). The two \(\mathcal Z(jY,z)\) there have real logs between zero and \(\sqrt2Y\kappa(\tau)+e^{-mY/3}\), the upper bound applying to their complex log moduli as well. The difference as in Lemma 797 is \(\le(1+\sqrt2)e^{-mY/3}\) in modulus on the diameter. By this lemma with \(N=mY/4\) we have nonvanishing on radius \(r/4\), hence the required strip for Lemma 796.

For the **relative** bound on the left edge use
\[
                      A=Y\kappa(\tau)+e^{-mY/3}.
\]
The real part of the log of \(\mathcal Z(Y,z)\) is \(\le A\), with central real value in \([0,A]\). Its modulus is \(\le C A\) on radius \(r/8\) by the disk Schwarz estimate in §126. Removing \(z\kappa(Y)\) costs at most \(C Y\kappa(\tau)\) at that edge. Thus (1693) applied to \(M(z;Y,2R,2R)\) gives for \(l\le t\le Y/2\)
\[
 (Y-t)\kappa(t)\le g(t;Y)
       \le C A e^{-\nu(t-l)}+2 e^{-mY/5+\nu Y/2}.
\]
Here the lower bound uses crossing and monotonicity of \(\kappa\). Since \(m(l-\tau)\) is absolute, the result follows, using monotonicity also from \(\tau\) to \(l\). \(\square\)


## 131. An upper bound for the normal derivative beyond the drop

**PROVED.** Suppose \(R m\) is sufficiently large. If \(\kappa(R/2)\ge\delta m\), choose
\[
             R/2\le a\le Y/8,\qquad \kappa(a)=\delta m.
\]
This is possible by (426), which gives \(\kappa(Y/8)\le C m/\log R\). Define
\[
       L=B/m,\qquad P=a+2L,\qquad Q'=a+4L                        \tag{430}
\]
for a sufficiently large absolute \(B\), chosen independently of \(m,R\). Use (421) with this \(a\). The poles are in the allowed interval once \(R m\) is large. Then
\[
                       b_P(a+L)\le C(K+\rho/L^2).                \tag{431}
\]

**Proof.** By §129.1, the ground exponent is holomorphic on disks of radius \(c_3 L\) centered at each \(x\in[a+L/4,a+L]\), for some absolute \(c_3>0\). Indeed use real intervals of radius \(L/8\) with \(d=0\), entirely to the right of \(a\), and decrease \(c_3\) as necessary. The branches agree on overlaps and (421) applies. Thus \(V_P\) of the ground exponent is nonnegative above the real line in those disks, harmonic in the disks and odd under complex conjugation.

Consequently
\[
                     b_P(a+L/4)\le C_* b_P(a+L)
\]
with \(C_*\) independent even of \(B\). Here is a direct justification. On a disk of radius \(r'\) centered on the real axis, with its closure inside one of those disks, differentiate the Poisson integral at a real point a distance \(h\) from the center along the diameter, \(|h|\le r'/2\). Pair boundary values at \(\theta\) and \(-\theta\). The kernel for the derivative is proportional with positive absolute factor to
\[
 \frac{(1-(h/r')^2)\sin\theta}
      {r'(1-2(h/r')\cos\theta+(h/r')^2)^2}\quad(0<\theta<\pi).
\]
Hence the derivatives there are comparable by absolute constants. A fixed number of overlapping disks suffices for the displayed inequality.

Put \(A_1=\kappa(a+L/4)\), \(A_2=\kappa(a+L/2)\). Convexity at \(a+L/4\) gives \(-\kappa'\ge4(A_1-A_2)/L\), and at \(a+L\) gives \(-\kappa'\le 2A_2/L\). With (422) these imply
\[
   c A_1-C A_2\le L^2 b_P(a+L/4),\qquad
   L^2 b_P(a+L)\le K L^2+C A_2 .
\]
By (428), \(A_2\le C e^{-cB/4} A_1+\rho\). Choosing \(B\) sufficiently large allows absorption of the term in \(A_1\), proving (431). Also, by (428) starting from \(a\), we can and do require
\[
                 \kappa(a+L/2)\le \delta m/100.                  \tag{432}
\]
These choices of \(B\) depend only on the fixed constants. \(\square\)


## 132. A lower bound by propagation on all branches

**PROVED.** Keep the situation of §131. Set
\[
                  D_* =D_0+m^2,\qquad r=\gamma m/D_*
\]
with a sufficiently small fixed \(\gamma>0\). Then
\[
                      K+\rho/L^2\ \ge\ c\,m r^2/L^4.             \tag{433}
\]
Here the constant can depend on the fixed \(B,\delta\). The comparison in this step does not require the ground branch to be holomorphic between the two disks being compared.

**Proof.** If \(K L^2\ge c_4\delta m\) for a small fixed \(c_4>0\), the assertion follows since \(r\le L\). In the remaining case consider the disk \(|s-a|\le 2r\). The oscillation of \(\kappa\) on a real interval about \(a\) of radius \(c_5 m/D_*\) is at most \(C c_5 m\) by the secant to \(v=a/4\), since \(m/D_*\le1/m\ll a\). Here and below \(Rm\) is sufficiently large in terms of fixed constants. Choose \(c_5\) so (427) holds with \(d=0\). The disk of §129.1 and the real-part bound there give, by taking \(\gamma\) sufficiently small,
\[
                 \Re\kappa(s)\ge \delta m/2\quad(|s-a|\le2r).
\]
Indeed the real part is bounded above by \(\delta_0 m\), with central value \(\delta m\), so use the disk Schwarz estimate on a sufficiently small fixed fraction of the disk. By the separation assertion, throughout this small disk **every** point of the selected set has
\[
                   \Re\lambda\ge\delta m/2
                       \quad\text{or}\quad \Re\lambda\le-m/4.    \tag{434}
\]

For \(s=x+i y\) in the upper part of the disk, let \(A(t)=\Re\lambda+(t-x)\Im\lambda/y\). By (421),
\[
                A(t)\le\kappa(t)+K|t-s|^2
\]
for every allowed pole \(t\). At \(t_1=a+L/2\) and \(t_2=Q'=a+4L\) this is \(\le\delta m/50\), by (432) and the case assumption with \(c_4\) sufficiently small. In the positive case of (434) extrapolate from \(x,t_1\) to \(P\). In the negative case interpolate between \(x,t_2\) at \(P\). In detail,
\[
              A(P)=(1-\theta)\Re\lambda+\theta A(t_j),
              \qquad \theta=(P-x)/(t_j-x).
\]
In the first case \(\theta\ge 3\), and in the second \(0<\theta\le 2/3\), by taking \(r/L\) small. Hence in both cases \(A(P)\le-c\delta m\). In particular
\[
       V_P(s,\lambda):=K y-\Im\frac{\lambda-\kappa(P)}{P-s}
                \ \ge\ c\,y m/L^2
                         \qquad (|s-a|\le 2r,\ y>0),             \tag{435}
\]
where \(\delta\) has been absorbed into \(c\).

To transport this estimate, let \(z_*=a+i r\) and use in the upper half-disk \(|s-a|<a/8\) outside the closed disk \(|s-z_*|\le r/2\) the harmonic comparison
\[
      G(s)=\log\left|\frac{s-\overline{z_*}}{s-z_*}\right|
                             -C_6 y r/a^2 .
\]
This is zero on the diameter. It is nonpositive on the outer semicircle for \(C_6\) sufficiently large, since the log equals
\(\frac12\log(1+4yr/|s-z_*|^2)\). On the inner circle \(G\) is bounded above by an absolute constant and \(y\ge r/2\), so that (435) gives \(V_P\ge c\,m r G/L^2\) there.

The same comparison holds throughout the region on **every** selected branch. Indeed \(V_P\ge0\) by (421), so no positive boundary maximum of \(c\,m r G/L^2-V_P\) is possible, including at the real pole \(P\) because \(G\to0\). On compact interior subsets \(V_P\to+\infty\) as \(\Re\lambda\to-\infty\) by the estimate in the proof of (421), now at \(\delta=0\). The same arc proof as in §128 with a strictly subharmonic perturbation proves the comparison. Evaluating it on the leading branch just above \(a+L\) and dividing by \(y\) as \(y\downarrow0\) gives
\[
       b_P(a+L)\ge \frac{c\,m r}{L^2}
            \left(\frac{2r}{L^2+r^2}-C_6 r/a^2\right)
                       \ge c'\,m r^2/L^4 .
\]
Together with (431) this proves (433). \(\square\)


## 133. Consequences of the comparison

**PROVED.** Substituting \(r=\gamma m/D_*\), \(L=B/m\) in (433), if a point \(a\) as in §131 exists, necessarily
\[
                   m^7\le C\,(D_0+m^2)^2
                            (D_0/a + m^2\rho).                   \tag{436}
\]
In particular (426) gives \(D_0\le C\), since \(a\ge R/2\). Thus \(Rm^7\le C'\) under the assumption \(\kappa(R/2)\ge\delta m\). Increasing \(C_1\) in (424) forces \(\kappa(R/2)<\delta m\). By (428),
\[
           \kappa(R)\le C m e^{-cRm},
\]
where the exponentially smaller \(\rho\) has been absorbed. Now (1703) gives (425). On samples of bounded successive ratios, \(p_3\) monotonicity gives \(W(s)\le C e^{-c' s^{6/7}}\) on the full tail, after a change of constants. Integration of \((d/d\log s)\log U(s)\le4W(s)\) and (45) gives \(D\to0\). This completes the proof of §129. \(\square\)

**PROVED (pressure-dependent refinement).** In (424) one may replace \(Rm^7\ge C_1\) by
\[
          Rm\ge C_1,\qquad
          Rm^7\ge C_1\,(\kappa(R/8)/R+m^2)^3 .                   \tag{437}
\]
Indeed \(D_0\le 2\kappa(R/8)/R\), \(\rho\) is smaller than \(1/R\), and (436) again excludes the point \(a\). This gives (425). If only \(Rm\) bounded below by a large constant is known, (425) need not by itself be summable on the samples. For instance with \(Rm\ge(\log R)^\beta\) for any fixed \(\beta>0\) on bounded-ratio samples one does get \(D\to0\) as above, since the upper envelope is integrable in \(\log s\).

**ARGUED.** The exponent seven in this method comes from propagation of a separation disk of radius \(m/D_*\) to a point at distance \(B/m\), using (421) twice, first at two auxiliary poles and then at a common pole. I have no optimality result for that power.


## 134. In fact one successful size suffices

**PROVED.** The conclusion of (424) is stronger than stated. At **one sufficiently large \(R\)** it implies
\[
       \log U(s)+M_s(1/8)-1+D(s)=O(e^{-c_R s})\qquad(s\to\infty)
                                                                    \tag{438}
\]
for some \(c_R>0\). In particular (2567) follows for every positive tolerance on a tail. There is no need for bounded ratios or even for a sequence. This step has a short direct proof using only the elementary pressure and unit-weight inputs. It also works for other fixed positive times \(v\) in place of \(1/8\).

### 134.1. A rank-one test without the translation inputs

**PROVED.** Write \(G(s)=\log U(s)\). There are absolute \(d>0,c>0,C<\infty\) such that if \(G(S)\le d\) at one \(S>Q\), then, for \(s\ge S\),
\[
                      G(s)\le C e^{-c s/S}.                      \tag{439}
\]
In particular \(E_2(s^3)\ge c'/S\) for all sufficiently large \(s\), and (438) holds with rate bounded below by a constant times \(1/S\).

**Proof.** For \(1\le b\le2\), increasing the three spatial lengths to \(bs\) at time \(s\) gives
\[
                 \log M(s;(bs)^3)\le b^3 G(s).
\]
Indeed the increase of the log of the full sum is at most the added volume times the initial ground density, and \(W(s)\le G(s)\). For \(G(s)\le d\) with \(d\) sufficiently small this bounds the excited sum there by \(C_2 G(s)\). For \(0<\epsilon<1/4\), take \(b=2\) and increase the time to \(2(1-\epsilon)s\). The sum of the excited weights to this power is bounded by the corresponding power of their sum. Using the reciprocal convexity estimate at the start of §3, with \(w=1-\epsilon\), gives
\[
              G(2s)\le C_3\epsilon^{-4}G(s)^{\,2(1-\epsilon)}
                                  \quad(G(s)\le d).              \tag{440}
\]
This uses only unit weights and the four openings.

At step \(j\ge0\) from \(s=2^j S\) take \(\epsilon_j=1/(8(j+1)^2)\). The products of \(1-\epsilon_j\) have positive lower bound \(p\). If all values to date are positive, the lower bound for \(-2^{-j}\log G(2^j S)\) obtained by (440) is at least
\[
     p\,[-\log G(S)]-\sum_{k\ge0}2^{-k-1}
                                \log(C_3\epsilon_k^{-4})
\]
on increasing \(C_3\) to at least one. The sum is finite. Choose the initial threshold smaller if necessary than the threshold for the estimate (440), so that this lower bound ensures (440) remains applicable inductively, with a fixed strictly positive lower bound in the last display. A zero propagates directly. Between dyadic points use \(G(bs)\le b^4G(s)\) by density monotonicity. This proves (439). Now \(M_s(1)-1\le e^{G(s)}-1\) gives the asserted gap by a single weight. For \(0<v<1\), \(\log M_s(v)\le v^{-3}G(vs)\) by the same three enlargements. For \(v\ge1\) use monotonicity in time. Finally \(0\le D_v\le M_s(v)^2-1\) by §2 and \(M_s(v)M_s(2v)/M_s(3v)\ge1\). This proves all assertions. \(\square\)

### 134.2. Spending the first gap at a long time

**PROVED.** At a single physical side \(s>Q\) take \(m>0\) with \(E_2(s^3)\ge m\). Set \(g=\log M_s(1)\) and
\[
              H=1+\frac{g+A}{m s}.
\]
For a sufficiently large fixed \(A\), a sufficient one-side condition for (439) with \(S=Hs\) is
\[
                            H^4 W(s)\le d/2 .                    \tag{441}
\]
In fact the excited sum at time \(Hs\) on the old section is at most \((e^g-1)e^{-(H-1)ms}\le e^{-A}\). At this time, increasing all spatial sides to \(Hs\) and including the initial bulk term costs at most \(H^4 W(s)\). Thus \(G(Hs)\le e^{-A}+d/2\le d\).

At \(s=2R\), (1692) gives \(g\le C R^2\) and (424) gives the gap there. Hence \(H\le1+C R/m\). Formula (425) pays the polynomial in (441) for every sufficiently large such \(R\). This proves (438). For (437), \(Rm\ge C_7\log R\) with \(C_7\) sufficiently large suffices for the same one-size conclusion. For the fixed-gap version in §127 the exponential estimate along the input sequence likewise only needs to reach (441) once. \(\square\)


## 135. Shortening the required aspect range

**PROVED.** There are fixed sufficiently large \(A_0,B_0\), depending on the matched bounds, such that for **one** sufficiently large \(R\), the hypotheses
\[
 \boxed{\qquad
       A_0 R^{-1/7}\sqrt{\log R}\le m\le1,\qquad
       E_2(x,2R,2R)\ge m\quad
       \left(R/4\le x\le X=B_0 R^2\sqrt{\log R}/m\right)
       \qquad}                                                   \tag{442}
\]
give (438). In particular this shortens the requested range for a fixed first gap from order \(R^2\log R\) to \(R^2\sqrt{\log R}\). The threshold for \(m\) is stronger than in (424), so the two statements offer a choice.

**Proof.** Choose a fixed large \(A\) and set \(T=A R^2(\log R)/m\). For large \(R\), \(T>4X\). At \(X/2\) the bound (1694) and the gap give
\[
                        g(T;X/2)\le e^{-mT/3}.
\]
Here one may use the first line of (1694) at \(X/2\), then increase time directly to \(T\). The initial log is bounded by \(C R^2(1+\log X)\), where \(\log X\le4\log R\) for large \(R\) for any fixed \(B_0\). It is therefore enough to choose \(A\) first. Crossing gives
\[
                        g(X/2;T)\le C R^2 T/X+e^{-mT/3}.           \tag{443}
\]
On the other hand, (1) with \(v=X/2\) and starting length \(X\) gives
\[
       E_2(z,2R,2R)\ge\frac{X}{2z}m-\kappa(X/2)
                     \ge\frac{X}{4z}m\qquad (X\le z\le T).        \tag{444}
\]
Indeed \(\kappa(X/2)\le C R^2/X\) and \(m X^2/(R^2T)=B_0^2/A\) is as large as needed. Use the gap at \(T\) to increase the time in (443) to \(T/4\). The cost \(\ge c mX\) in the log of the excited sum dominates \(C R^2T/X\) by choosing \(B_0\) large enough. Thus
\[
                    M(T/4;T,2R,2R)-1\le e^{-c mX}.               \tag{445}
\]
The key saving is the time \(X/2\) used in (443). A diagonal bound at \(T\) would still cost \(R^2\log R\).

Use the propagation in src/build.md lines 28170–28174 (unrefereed), with its two starting lengths now \(T/4,T\). For clarity, let \(u_j=2^j T/4,\ z_j=2^j T\), \(a_j=M(u_j;z_j,2R,2R)-1\). At \(z_j\le z\le2 z_j\), crossing gives \(g(u_j;z)\le4 g(u_j;z_j)\), since \((z_j-u_j)\kappa(u_j)\le g(u_j;z_j)\) and \(g(z;u_j)\le g(z_j;u_j)\le g(u_j;z_j)\). Thus for small \(a_j\) the new excited sum is \(\le8a_j\). Squaring its weights at \(z=2z_j\) gives \(a_{j+1}\le(8a_j)^2\). By (445) the smallness persists and \(8a_j\le e^{-c'2^j mX}\). A single term at each \(z\) gives
\[
                E_2(z,2R,2R)\ge c'' m X/T\qquad(z\ge T).
\]
Together with (444) and the input, this is a uniform lower bound \(m'=c_*m/\sqrt{\log R}\) on all \(z\ge R/4\), for fixed \(c_*>0\). Choose \(A_0\) large for (424) at \(m'\). Apply §134 to conclude. \(\square\)


## 136. A finite list of first positions

**PROVED.** In either (424) or (442), with constants adjusted, the first-gap tests can be taken at a finite list of at most \(C R/m\) lengths. More precisely start at \(x_0=R/4\) and take
\[
     x_{j+1}=\min\{X_{\max},\
           x_j+\gamma\min(x_j,m x_j^2/R^2)\},                     \tag{446}
\]
ending at \(X_{\max}\), where \(X_{\max}\) is the required endpoint for gap \(m/2\) in the respective theorem. Require the gap \(m\) at the nodes only and the respective lower threshold on \(m/2\). The positive \(\gamma\) is sufficiently small and fixed in terms of the upper bounds.

Indeed, on \([x_j,x_{j+1}]\), (1) with \(v=x_j/2\) gives with \(\theta=(x_j/2)/(x-x_j/2)\)
\[
 E_2(x)\ge\theta m-(1-\theta)[\kappa(v)-\kappa(x_j)]
                                -[\kappa(x_j)-\kappa(x)] .
\]
The two loss terms are \(O(\gamma m)\) by (426) and \(1-\theta\le2(x-x_j)/x_j\). Also \(\theta\ge1/(1+2\gamma)\), proving the claim on decreasing \(\gamma\). Up to \(x_j\le R^2/m\), each complete step decreases \(1/x_j\) by at least \(c\gamma m/R^2\). The remaining steps are geometric except possibly the last. This gives the stated count. All tests concern actual excitation energies in the ordinary limit. The estimate is not a certificate computing those positions. \(\square\)


## 137. Iterating the shortening

**PROVED in §§137–138.** For \(R\) sufficiently large define
\[
          L_1=\log\log R,\qquad L_2=\log L_1,\qquad
          J_R=L_1^2/L_2 .
\]
There are fixed sufficiently large \(B,C\) such that at a **single** such \(R\), the following suffices for (438):
\[
 \boxed{\qquad
      R^{-1/7} e^{C J_R}\le m\le1,\qquad
      E_2(x,2R,2R)\ge m\quad
            (R/4\le x\le X=B R^2 J_R^2/m).
       \qquad}                                                   \tag{447}
\]
This includes \(m=R^{-\alpha}\) for each fixed \(0\le\alpha<1/7\) and all sufficiently large \(R\). One can again use (446) with the adjusted endpoint and threshold. The extra factor in the length beyond \(R^2/m\) grows more slowly than every positive power of \(\log R\).

### 137.1. Keeping the gap in inverse-length units

**CITED (unrefereed antecedent).** The use of a square root in the estimate below is the technique of (1873), src/build.md lines 29341–29359, now keeping the size of the spectators. We give the resulting bound explicitly for the first excitation.

**PROVED.** Put \(D(x)=x E_2(x,2R,2R)\) in this subsection only. On \(x\ge X\), with \(D\) finite, there is a constant \(C_8\) such that
\[
             \sqrt{D(x)+R^2}\ \ge\
               \sqrt{D(X)+R^2}-C_8 R\log(x/X).                   \tag{448}
\]
For this use one may cap the square root on both sides (before subtracting the error) at \(\sqrt{mX+R^2}\) and prove only the capped version. We use the capped version to avoid any hypothesis on the size of a high first excitation.

**Proof of the capped version.** Ordered continuity and the differential inequality (1018) hold from src/build.md 16708–16748. A missing second position is missing everywhere and causes no difficulty. At differentiability points and \(2Q\le v\le x/2\),
\[
          \frac{dD}{d\log x}
                \ge -\frac{vD}{x-v}-C R^2(1+x/v)
\]
by (426) and the bound \(\kappa(v)\le C R^2/v\) from (1691). The lower slope bound for \(\kappa'\) comes from the secant to \(x/2\). Where \(D\le m X\), choose \(v=x/(2\sqrt{1+D/R^2})\), which is above \(2Q\) for large \(R\), including at \(x=X\). This gives the derivative bound \(-C_8 R\) for the square root in (448). The capped function is locally absolutely continuous, with zero derivative a.e. on the part at the cap. Integration proves the capped estimate. For the uncapped display, if needed for a fixed \(R\) with a very high position, allow \(C_8\) also to depend on a bound for \(E_2(X)/X\). Such a bound times a fixed factor plus \(O(R^2/X^2)\) applies to \(E_2(x)/x\) on \(x\ge X\) by the upper (1017) with \(v=X/2\) fixed. Thus using \(v=\max(2Q,x/(2\sqrt{1+D/R^2}))\) in the derivative bound also proves that version, since \(2QD/x\le C\sqrt D\) there. Only the uniform capped estimate will be used. \(\square\)

### 137.2. Trading diagonal count for aspect

**PROVED.** Suppose for \(x\le z\le x e^l\) the second excitation satisfies \(z E_2(z)\ge H R^2\), \(H\) a sufficiently large absolute multiple of the constants in (426). Put \(h_x=g(x;x)/R^2\). For
\[
                   b=4+2 h_x/H,\qquad b\le e^l,
\]
we have
\[
       g(bx;x)\le e^{-H R^2},\qquad
       g(x;bx)\le (C_9 b+1)R^2.                                  \tag{449}
\]
Indeed \(g(bx;x)\le\exp(R^2 h_x-(b-1)H R^2)\) by removing the ground weight before increasing the time. For the second assertion cross using \(bx\kappa(x)\le C_9 b R^2\). Thus with \(x'=b x\)
\[
                  h_{x'}\le C_{10}(1+h_x/H).                     \tag{450}
\]
Moreover, whenever \(b\le 8\) and \(H\) is sufficiently large, transport the second estimate of (449) to time \(x'/2\), now using the gap at \(x'\). The cost in the log of the excited sum is at least \((1/2-1/b)H R^2\ge H R^2/4\). In that case
\[
                  M(x'/2;x',2R,2R)-1\le e^{-c H R^2}.            \tag{451}
\]


## 138. Closing the iteration

**PROVED.** Let \(H=B J_R^2/8=m X/(8 R^2)\). By (448) with its cap, \(z E_2(z)\ge H R^2\) on \(X\le z\le X\exp(c\sqrt B J_R)\) with fixed \(c>0\). Start (449) at \(x=X\). By (1694), \(h_X\le C_{11}\log R\), since \(m\ge R^{-1/7}\) and \(B\) is fixed. Until \(h_x\le 2H\), (450) contracts \(h_x\) by at least the factor \(H/(2C_{10})\). Thus after at most \(C_{12} L_1/L_2\) steps we have \(b\le 8\), and one more step gives (451). Indeed \(\log H\ge 2 L_2\) for large \(R\) and \(\log h_X\le L_1+O(1)\) if \(h_X>0\). Each step including the last uses \(\log b\le C_{13} L_1\), so the total distance in log length is at most \(C_{14} J_R\). These constants can be taken independent of \(B\ge1\) for all sufficiently large \(R\) depending on \(B\), because \(\log X\le4\log R\) eventually and the upper bound on the number of steps uses only the displayed lower bound on \(\log H\). Choose \(B\) so this whole range is covered by (448). This also justifies the use of (449) inductively if the step at which to stop is unknown.

At the final \(x'\le X\exp(C_{14} J_R)\) use (451) and the propagation of (445), starting at time \(x'/2\) instead of \(x'/4\). In the proof there the comparison factor 4 can now be replaced by 5 and 8 by 10, since the starting aspect is two. The smallness in (451) still gives \(E_2(z)\ge c' H R^2/x'\) for every \(z\ge x'\). With (448) up to \(x'\) and (447) up to \(X\), this yields the lower bound
\[
                   c'' m\,\exp(-C_{14} J_R)
\]
on the full range \(z\ge R/4\). The factor \(H R^2/X\) is exactly \(m/8\). Choose \(C>C_{14}\) in (447) large enough for (424) with this new gap. Section 134 proves (438). \(\square\)

**PROVED (negative direction).** If the desired cube estimate fails on the tail, at every sufficiently large \(R\) and each admissible \(m\) as in (447) at least one tested position is below \(m\). In the finite-list version this statement uses (446) with the threshold and endpoint for \(m/2\). It locates an obstruction on a single family of elongated transfers without identifying its momentum or multiplicity.


## 139. A band of low states instead of a first gap

**PROVED in §§139–145.** Fix a positive integer \(r\) and \(0\le\alpha<1/7\). There are constants \(C<\infty\) sufficiently large and \(\eta>0\) sufficiently small such that at **one** sufficiently large \(R\) the following suffices for \(D(s)\to0\):
\[
 \boxed{\begin{gathered}
     R^{-\alpha}\le m\le1,\qquad Y=C R^2(\log R)/m,\\
     E_r(x,2R,2R)\le\eta m,\quad E_{r+1}(x,2R,2R)\ge m
                              \qquad (R/4\le x\le Y).
 \end{gathered}}                                                 \tag{452}
\]
This assertion permits zero energies, crossings within the first \(r\), and nonzero splittings of order \(m\) with a sufficiently small constant. No simple-ground assumption enters. The input at \(r=1\) was treated more sharply above.

**CITED (unrefereed).** Use the ordinary matched inputs of §1 and the pressure and determinant inputs of §§124, 128 and 129. For the comparisons of first \(r\) terms use src/build.md lines 16766–16804, (1021), equivalently its limit by rounding and the convergence in lines 39676–39700. We will use (9) or equivalently the bounded-count implication (45) at the end. The mechanism for (452) is continuation of the entire finite group on sectors of angles arbitrarily close to a half-plane, followed by harmonic propagation of a dilation identity from very long lengths. The sign constraint (421) is used at the end, without requiring a holomorphic selection of any single leading level on a large domain.

We give details of the analytic estimates, since a direct application of a nonvanishing assertion to the ordinary sum in the presence of several nearly equal leading terms would not be justified.

### 139.1. Nonvanishing up to any fixed inner radius

**PROVED.** For every \(0<\tau<1\) there is an \(\epsilon_\tau>0\) with the following property. Two holomorphic functions \(F_1,F_{\sqrt2}\) on the unit disk have moduli \(\le e^{\epsilon N}\), are real at least one on the real diameter, and have \(|\log F_{\sqrt2}-\sqrt2\log F_1|\le e^{-N}\) there. If \(0<\epsilon\le\epsilon_\tau\), \(\epsilon N\ge1\) and \(N\) is sufficiently large depending only on \(\tau\), then on \(|z|\le\tau\) both moduli are \(\ge e^{-C_\tau\epsilon N}\).

**Proof.** This is the argument of src/build.md lines 10659–10680 with different radii. Choose fixed intermediate radii
\(\tau<\tau_1<\tau_2<\tau_3<\tau_4<\tau_5<1\).
Write \(H=\epsilon N\). The second real derivatives of the logarithms on \([-\tau_5,\tau_5]\) have absolute value \(\le C_\tau e^{2H}\) by Cauchy and the lower bound one. Forward differences at stride \(e^{-N/2}\) give
\[
    |F_{\sqrt2}' F_1-\sqrt2 F_1' F_{\sqrt2}|
                          \le C_\tau e^{-N/2+4H}
\]
on \([-\tau_4,\tau_4]\). The bound on \(|z|\le\tau_4\) is \(C_\tau e^{2H}\). The half-disk barrier of §125 gives \(e^{-c_\tau N}\) on \(|z|\le\tau_3\) by taking \(\epsilon_\tau\) sufficiently small.

In \(|z|<\tau_4\) the two functions together have \(O_\tau(H)\) zeros with multiplicities, by Jensen at \(\tau_5\) (or a nearby radius without boundary zeros). Divide each by the disk Blaschke factors at these zeros for radius \(\tau_4\). The quotient has no zeros there, is bounded by \(e^H\) and has modulus at least one at zero. Apply Harnack to \(H\) minus its log modulus to obtain a lower bound \(e^{-C_\tau H}\) on \(|z|\le\tau_3\). On \(|z|=u\) each removed factor with zero \(\zeta\) has modulus \(\ge c_\tau |u-|\zeta||\). The integral of \(\log^+(1/(c_\tau|u-|\zeta||))\) over \([\tau_1,\tau_2]\) is bounded uniformly in \(\zeta\). Summing and averaging gives a common circle there with both original moduli at least \(e^{-C'_\tau H}\) everywhere on it. Integrating the displayed numerator divided by \(F_1F_{\sqrt2}\) around this circle gives by the argument principle
\[
                  |n_{\sqrt2}-\sqrt2 n_1|\le e^{-c_\tau N/2}
\]
on decreasing \(\epsilon_\tau\). Unless both counts vanish the left side is \(\ge c_\tau'/H\), by multiplying by \(n_{\sqrt2}+\sqrt2 n_1\) and using the nonzero integer difference of squares with multiplier two. This is impossible at large \(N\). Inside this circle the claimed modulus lower bound now follows by the minimum principle. \(\square\)


## 140. Continuing the low group as a whole

**PROVED.** Let \(I=[u-l,u+l]\subset[R/4,Y]\), \(0<\tau<1\). Suppose throughout \(I\)
\[
       0\le\kappa\le d m,\qquad E_r\le d m,\qquad E_{r+1}\ge m ,
                                                                    \tag{453}
\]
where \(d>0\) is sufficiently small depending only on \(r,\tau\). Fix \(h>Q\). On \(|s-u|<\tau l\) there is a monic polynomial of degree \(r\), with holomorphic coefficients, whose roots \(b_i\) counted with multiplicity on the real interval are
\[
                   b_i(s)=e^{h\lambda_i(s)},\qquad
                   \lambda_i(s)=\kappa(s)-E_i(s),\quad i\le r .
\]
Throughout that disk **each** root satisfies \(|b_i|\le e^{h d m}\). One can use the actual upper bound \(D\le d m\) on \(\kappa\) in place of \(d m\) in this last estimate. These continuations agree on overlapping disks centered on the same real interval of validity, by the identity theorem.

**Proof.** We keep \(R,m\) and the disk fixed during limits in an auxiliary length \(L\). Constants denoted \(C_I\) in this proof can depend on these data. On the disk of radius \(l\) the holomorphic \(\mathcal Z(t,s)\) for real \(t\) has modulus bounded by \(\mathcal Z(t,\Re s)\) by crossing. Consequently it has modulus \(\le C_I e^{t D}\) for \(t\ge h\), by the uniform fixed earlier heat bound. The elementary symmetric function of order \(r\)
\[
    A(L,s)= e_r\big((e^{L\lambda_i(s)})_i\big)
\]
defined on real \(I\), extends holomorphically throughout that disk. Indeed use Newton's identities in \(\mathcal Z(j L,s)\) for \(1\le j\le r\), giving modulus \(\le C_I e^{r L D}\). On the real interval,
\[
        A(L,s)=e^{L\sum_{i\le r}\lambda_i(s)}
                    (1+O_I(e^{-(1-d)m L})).
\]
To see this error estimate, the ratio of a term using indices above \(r\) to the leading term is bounded by the product of the ratios of their weights to \(e^{L\lambda_r}\). The sum of these latter ratios above \(r\) is \(O_I(e^{-(1-d)m L})\) by a fixed earlier heat bound. Sum over subsets and the boundedly many choices from the first \(r\).

Choose \(\tau<\tau'<1\). Use §139.1 with \(F_j=e^{r d m jL} A(jL,s)\), \(j=1,\sqrt2\), and \(N=mL/2\), rescaling the disk to unit size. On the diameter they are at least one by retaining the first \(r\) indices. The difference of the two logs is \(O_I(e^{-(1-d)mL})\). Their complex bounds fit with \(\epsilon=C_r d\) for all sufficiently large \(L\). Thus, uniformly on radius \(\tau'l\),
\[
                     |A(L,s)|\ge e^{-C_{\tau',r} d m L}.          \tag{454}
\]

For each integer \(k\ge1\) form on the real interval the quotient
\[
 B_{L,k}(s)=
 \frac{[z]\,e_r\big((e^{L\lambda_i(s)}
                         (1+z\, e^{kh(\lambda_i(s)-D)}))_i\big)}
                       {A(L,s)} .                                \tag{455}
\]
The notation \([z]\) selects the linear coefficient. The numerator is again holomorphic by Newton's identities, now involving the sums
\(e^{-j' kh D}\mathcal Z(jL+j'kh,s)\), \(0\le j'\le j\le r,\ j\ge1\).
Each has modulus \(\le C_I e^{jL D}\) **uniformly in \(k\)**. On radius \(\tau'l\), (454) therefore bounds (455) by \(C_I e^{C_{\tau',r}'d m L}\). On the real diameter in this disk it differs from \(\sum_{i\le r} e^{kh(\lambda_i(s)-D)}\) by \(O_I(e^{-(1-d)m L})\), uniformly in \(k\), by the same subset estimate and \(e^{kh(\lambda_i-D)}\le1\).

Take \(L\) increasing through sufficiently large integers. Apply the two half-disk estimates on radius \(\tau'l\) to \(B_{L+1,k}-B_{L,k}\). At radius \(\tau l\) the harmonic weight of the diameter is bounded below by a positive constant, so decreasing \(d\) in terms of \(r,\tau,\tau'\) gives the bound \(C_I e^{-c_{\tau,r}m L}\), uniformly in \(k\). Hence the limits \(B_k\) are holomorphic and **bounded uniformly in \(k\)** on the smaller disk, although this common bound can depend on \(I,R,m\).

Newton's identities applied to the first \(r\) such limits give the polynomial of the scaled roots \(e^{-hD}b_i\). The \(k\)-th power sums of those roots agree with \(B_k\) for every \(k\) by holomorphy and real agreement. For any fixed point, boundedness of all power sums forces the roots to have modulus at most one. For example the generating series starting at \(k=1\) is the sum of \(z b/(1-z b)\) for the scaled roots \(b\). Its poles cannot cancel at reciprocals of nonzero roots, because equal roots occur with positive integer multiplicities, and it is analytic on the open unit disk. Undoing the scaling proves the assertion. \(\square\)


## 141. Matching by dilation at the far end

**PROVED.** For (452), take a fixed prime \(q\) supplied by (1020) with this \(r\). Fix \(b>0\) so small that \(4q r b<1\). For \(C\) sufficiently large depending also on \(b,r,q\), uniformly on \(bY\le s\le 3bY\),
\[
          \max_{1\le i\le r}
            |\lambda_i(qs)-q\lambda_i(s)|\le e^{-c_r m bY}.        \tag{456}
\]
Here the indices are in descending exponent order and \(c_r>0\) may also depend on the fixed \(q\). The hypothesis on \(\eta\) in (452) can be imposed after \(q\) is fixed.

**Proof.** Put \(T=bY\). At any \(x\in[T,4qrT]\) the pressure \(\kappa(x)\) is \(O_b(m/\log R)\) by (426). At the same sections the log of the heat sum at time \(T/2\) is bounded by \(C_{r,q}' R^2(1+\log Y)\). Indeed apply (1694) on the diagonal \(T/2\), then increase the second length to \(x\), costing at most \(4qrT\kappa(T/2)\) in the log with two-direction subtraction. Choose \(C\) in (452) sufficiently large that this log heat bound is \(\le mT/100\) for large \(R\). The full contribution above \(r\) at times in \([T,4qrT]\) is then at most \(e^{-mT/3}\), by \(E_{r+1}\ge m\), including the factor from \(\kappa\).

In (1021) take starting lengths \(jT,s\), \(1\le j\le r\), and multiplier \(q\). The common bulk factor cancels since the areas are identical. In particular **both** remainders in (1021), at \((jT;qs)\) and \((s;qjT)\), are covered. Cross the second full sum to \((qjT;s)\) and truncate both full sums in the new comparison, again with the stated tail bound. Thus the power sums of
\[
        (e^{T\lambda_i(qs)})_{i\le r},\qquad
        (e^{qT\lambda_i(s)})_{i\le r}
\]
differ by \(O_r(e^{-mT/3})\) at all the first \(r\) orders. The entries are bounded above by \(\exp(o(mT))\). Their monic polynomials therefore have coefficient differences \(\le e^{-mT/4}\) by Newton's identities for large \(R\).

We recall the elementary root comparison including multiplicity. Around the roots of the first polynomial take the union of disks of radius between \(\Delta=e^{-mT/(10r)}\) and \(2\Delta\), with a common radius avoiding tangencies. On the boundary the product of distances is at least \(\Delta^r\), while the difference of the two polynomials there is at most \(e^{-mT/4+o(mT)}\). By the argument principle each component contains the same number of roots of both polynomials. Their diameters are at most \(4r\Delta\). The roots are real, so they match also in order with this error. All entries are \(\ge e^{-q\eta mT}\), so on choosing \(q\eta<1/(20r)\), taking real logs proves (456). \(\square\)

**CHECKED by the row 2470 author (correction during this work).** An earlier version here had used \(Y\) directly for \(T\) and bounded a tail in the wrong orientation for (1021). The choice \(T=bY\) and the three explicit pairs above keep every section of this step in \([R/4,Y]\).


## 142. Propagation in a sector almost as large as a half-plane

**PROVED.** Choose
\[
     1<p<2,\qquad 7\alpha+4(2+\alpha)(p-1)<1,\qquad
                         \theta=\pi/(2p).
\]
Such a choice exists by \(\alpha<1/7\). Fix a sufficiently small \(\delta>0\) in terms of \(r,p,q,h\) with \(h>Q\) fixed, and then choose \(\eta\) in (452) sufficiently small. Suppose \(R/2\le a=o(Y)\) and
\[
                              \kappa(a)\le\delta m.
\]
For all real \(u\) with \(0<u\le bY/2\), with a sufficiently small fixed \(b>0\),
\[
             0\le\kappa(a+u)
                      \le C_r\exp[-c_r mY (u/Y)^p].               \tag{457}
\]
All choices below are uniform, for example when \(a/Y\le C'/\log R\) with fixed \(C'\).

**Proof.** Choose \(\tau\) strictly between \(\sin\theta\) and one. Section 140 applies on every disk centered at \(a+X\) with radius \(X\), \(0<X\le(Y-a)/2\), giving its conclusions on radius \(\tau X\). Use monotonicity and (452) to meet (453). The smaller disks cover
\[
         s=a+z,\qquad |\arg z|\le\theta,\quad
                            0<|z|\le (Y-a)\cos\theta/2 ,
\]
since \(X=|z|/\cos(\arg z)\) works. For \(0<|z|\le4bY\), choose \(b\) so small that both \(s\) and \(qs\) are in this region for all large \(R\). In fact \(qs-a=(q-1)a+qz\) has no larger absolute argument, and \(a=o(Y)\).

For \(1\le k\le r\) the functions
\[
           f_k(z)=\sum_{i\le r} b_i(qs)^k-
                                      \sum_{i\le r} b_i(s)^{qk}
\]
are therefore single-valued and holomorphic, with moduli bounded by a fixed constant. The notation \(b_i\) here denotes roots from §140, not the small fixed \(b\). On \(z\in[bY,2bY]\) the functions have modulus \(\le e^{-c mY}\) by (456).

For completeness the following estimate gives the power in the propagation. Use \(w=(z/(bY))^p\), mapping to a right half-disk of radius \(4^p\). In the right half-disk of radius 4 with the segment \([1,3/2]\) removed consider the harmonic function
\[
             H(w)=\int_1^{3/2}
                \left(\log\left|\frac{w+t}{w-t}\right|
                          -\frac{2t\,\Re w}{(4-t)^2}\right)\,dt.
\]
It is zero on the imaginary diameter, nonpositive on the outer semicircle by \(\log(1+v)\le v\), and bounded above on approach to the segment by integrability of the logarithmic singularity. At real \(0<w\le1/2\) it is \(\ge c w\), since \(\log[(t+w)/(t-w)]\ge 2w/t\). The removed segment maps back into the interval of smallness. Subtract a constant upper log bound from \(\log|f_k|\) and apply the maximum principle with majorant \(-c' mY H(w)\), taking \(c'\) small. The bound at the vertex follows by the same constant upper bound and \(H(w)\to0\). Hence for \(0<u\le bY/2\),
\[
               |f_k(u)|\le C\exp[-c mY(u/Y)^p].
\]
The roots in this comparison have bounded moduli. Apply Newton's identities and the same root comparison as in §141, now with loss of a fixed factor in the exponent. For bounded \(mY(u/Y)^p\) one can use just the original bound on the roots and enlarge the constant. On the real interval this gives in particular
\[
    |e^{h\kappa(qs)}-e^{qh\kappa(s)}|
                      \le C\exp[-c mY(u/Y)^p].
\]
Since \(\kappa(qs)\le\kappa(s)\) and the real ground exponents are nonnegative, the left side is at least \((q-1)h\kappa(s)\). This proves (457). \(\square\)


## 143. A separation disk for the band

**PROVED.** Suppose \(\kappa(R/2)\ge\delta m\), and take \(a\ge R/2\) with \(\kappa(a)=\delta m\). By (426) and continuity such a point exists and satisfies \(a/Y\le C'/\log R\). Use \(D_*=D_0+m^2\) as in §132. For some fixed small \(\gamma>0\), in the disk
\[
                        |s-a|\le 2r_0,\qquad
                      r_0=\gamma m/D_* ,
\]
each point on the spectral set of §128 satisfies
\[
                     \Re\lambda\ge\delta m/2
                          \quad\text{or}\quad \Re\lambda\le-m/4.   \tag{458}
\]

**Proof.** Use a real interval about \(a\) of radius \(c_0 m/D_*\), where \(c_0>0\) can be taken as small as necessary depending on the already fixed parameters. The secant to \(v=a/4\) bounds the slope by \(C D_0\) there. Thus we can take the real upper bound \(D=(1+\epsilon)\delta m\) for \(\kappa\), with \(\epsilon>0\) as small as needed in terms of \(r,h\). Use §140 with \(\tau=1/2\) and \(d=2\delta\), decreasing \(\delta\) in §142 if needed. The roots satisfy \(|b_i|\le e^{hD}\) on the resulting disk. At the center,
\[
               \sum_{i=1}^r (e^{hD}-\Re b_i)
                 \le r(e^{hD}-e^{h(\delta-\eta)m}) .
\]
This nonnegative harmonic function on the disk is bounded by three times that value on the concentric half disk by the Poisson kernel. Take \(\epsilon,\eta/\delta\) small enough that the triple bound is smaller than \(e^{hD}-e^{h\delta m/2}\), uniformly for \(0<m\le1\), by the mean value theorem. Thus all \(|b_i|\ge e^{h\delta m/2}\) there.

On the smaller disk subtract the \(j\)-th power sum of the roots from \(\mathcal Z(jh,s)\). Its modulus is at most \(C_I e^{jhD}\) everywhere, by the root bound and the ordinary trace at the real part, whereas on the real diameter it is \(\le C_I e^{jh(D-m)}\). By the two half-disk estimates on a sufficiently small fixed fraction of that disk the difference has modulus \(\le e^{-jhm/2}\) for all sufficiently large \(j\). Choose \(\gamma\) so that the disk of radius \(2r_0\) is included. Now take a time step \(\ell=N h>v\) with positive integer \(N\). In (415) remove the factors \(1-w e^{-\ell\kappa(v)}b_i^N\) from the determinant. By the bound just proved with \(j\) through multiples of \(N\), the remaining exponential has no zeros for \(|w|<e^{\ell(\kappa(v)+m/2)}\), by the same proof as §129.1. Thus any root in (415) with \(\Re\lambda>-m/4\) has \(e^{\ell\Re\lambda}=|b_i|^N\) for some \(i\), proving (458). This argument does not require \(h>v\). \(\square\)


## 144. No transition on the elongated family

**PROVED.** Under (452), \(\kappa(R/2)<\delta m\) for all sufficiently large eligible \(R\). To prove this, keep the contrary assumption and \(a\) of §143. Put
\[
              L=Y^{p-1}(\log R)^2/m .
\]
Then \(L=o(R)\), \(mL\to\infty\), and
\[
                           R m^3/L^4\longrightarrow\infty,        \tag{459}
\]
by the inequality defining \(p\) in §142. In fact \(m^{-1}\le R^\alpha\), \(Y\le C R^{2+\alpha}\log R\), giving a lower bound in (459) by a constant times \(R^{1-7\alpha-4(2+\alpha)(p-1)}\) divided by a fixed power of \(\log R\). Also \(K=O(1/R)\) in (421) by (426), so \(K L^2=o(m)\). Formula (457) implies at \(a+L/2\) the upper bound \(e^{-c(\log R)^2}\) for \(\kappa\), since \(mY(L/Y)^p\ge(\log R)^2\) eventually. The same applies at larger real arguments by monotonicity.

Use \(P=a+2L\). At a regular point \(x_*\in[a+L,a+5L/4]\) of the leading branch,
\[
                       b_P(x_*)\le K+C e^{-c(\log R)^2}/L^2
\]
by (422), using the secant from \(a+L/2\). There is such a point by the real analytic listings of src/build.md lines 16674–16684, since distinct local branches either agree or have isolated crossings. The selected set contains the graph of this local branch, by real agreement in (415).

The proof of (435) applies with (458) and \(r_0\) in place of (434) and \(r\): the other two poles are \(a+L/2,a+4L\), with the small upper bound just obtained, and \(r_0/L\to0\). The Green comparison of §132 therefore gives
\[
                         b_P(x_*)\ge c\,m r_0^2/L^4.
\]
Indeed changing \(a+L\) to \(x_*\) only changes a fixed factor in the normal derivative of \(G\) there. Since \(D_*\le C\), \(r_0\ge c m\). The two bounds contradict (459). This proves the assertion. \(\square\)


## 145. Returning from the band to the three sums

**PROVED.** Use (457) now with \(a=R/2,\ u=R/2\). The exponent \(mY(R/Y)^p\) grows at least like a fixed positive power of \(R\), by the choice of \(p\). Thus \(\kappa(R)\le e^{-R^\xi}\) for some fixed \(\xi>0\), decreasing it to absorb constants. By (1703),
\[
                           W(2R)\le 28 R e^{-R^\xi}.             \tag{460}
\]
On \(s=2R\) take \(g=\log M_s(1)\le C R^2\). With \(H=1+(g+1)/(ms)\) the heat sum at time \(Hs\) on the old section is at most \(r+1\) by the gap after \(r\). Choose \(K_1\) fixed so large that \(K_1>C_{\rm W}(2r+2)^2\) in (9). Increase all three spatial sides to \(K_1 Hs\). The log of the full sum there is at most
\[
                     \log(r+1)+K_1^3 H^4 W(s)
                                   <\log(2r+2)
\]
for large \(R\), since \(H\) is at most polynomial in \(R\). Apply (9) to conclude \(D_v(s')\to0\) for each fixed \(v>0\), in particular \(v=1/8\). This finishes the proof of (452). \(\square\)

**PROVED (finite sampling).** The finite-list conclusion with \(O(R/m)\) nodes in (446) also applies here, with constant changes. Take the endpoint for lower gap \(m/2\) and require the theorem's lower threshold on \(m/2\). Test \(E_{r+1}\ge m\) and \(E_r\le\eta m/4\) at the nodes. In addition to the lower comparison of §136 use (1017) in the other direction, giving \(E_r(x)\le(1+2\gamma)E_r(x_j)+C\gamma m\) on that step by (426). Choose \(\gamma\) sufficiently small for \(E_r\le\eta m/2\) throughout. Missing levels are interpreted as before.


## 146. Two lower bounds, with arbitrary positions in between

**PROVED in §§146–148.** Fix \(r\ge1\). Let
\[
        0\le\alpha\le\beta,\qquad 4\alpha+3\beta<1 .
\]
At one sufficiently large \(R\), with \(C\) a sufficiently large fixed constant, it suffices for (438) to have
\[
 \boxed{\begin{gathered}
       R^{-\alpha}\le m\le1,\qquad R^{-\beta}\le\mu\le m,
              \qquad Y=C R^2(\log R)/m,\\
       E_{r+1}(x,2R,2R)\ge m,\qquad E_2(x,2R,2R)\ge\mu
                                 \qquad(R/4\le x\le Y).
       \end{gathered}}                                          \tag{461}
\]
For example a fixed lower bound after \(r\) allows the first gap to shrink like \(R^{-\beta}\) with any fixed \(\beta<1/3\). There is no prescribed upper bound for any level and the length of the elongated range is set by \(m\). In the proof the second bound will only be used at low pressure, plus the cube if needed for (438). For the conclusion \(D\to0\) the use at the cube can be replaced by (9).

**PROVED (initial bound).** For any fixed sufficiently small \(b>0\), given the \(E_{r+1}\) condition alone, for \(C\) sufficiently large we have
\[
        \kappa(s)\le e^{-c_b mY},\qquad bY\le s\le 3bY.           \tag{462}
\]
In §141 retain \(r\) positions, padding by zero bases if necessary. All estimates up to the final step of taking logarithms are unchanged since they use only \(\kappa(x)\le C'R^2/x\) and the lower bound at \(r+1\). Compare just the largest roots, which are at least one. This gives \(q\kappa(s)-\kappa(qs)\le e^{-c_b mY}\), and this difference is at least \((q-1)\kappa(s)\). The argument works for any prescribed finite list of such \(b\)'s with a common \(C\). \(\square\)

**PROVED (local groups).** Fix \(0<c_0<1<C_0\), \(0<\tau<1\), \(h>Q\). Suppose \(a\ge R/2,\ \kappa(a)\le\delta\mu\). For each
\[
             I_X=a+[c_0 X,C_0 X]\subset[a,Y],\qquad X>0,
\]
one can choose \(1\le j\le r\), possibly depending on \(X\), so that the first \(j\) exponential bases \(e^{h\lambda_i}\) have a continuation as roots of one polynomial as in §140 on the disk centered at the midpoint of \(I_X\) of radius \(\tau |I_X|/2\). All root moduli there are at most \(e^{h\delta\mu}\). Here \(\delta>0\) is sufficiently small depending on \(r,c_0,C_0,\tau\). This assertion uses only the gap after \(r\), and one may replace \(\mu\) by \(m\) throughout it.

Indeed take \(0<d<1\) small enough for §140 for all the ranks through \(r\). Put \(H=C_0/c_0\). At the midpoint one of the \(r\) disjoint energy intervals
\[
           [m\epsilon^{k+1},m\epsilon^k),\qquad 0\le k<r
\]
is empty, since only positions 2 through \(r\) can belong to them. For this \(k\) let \(j\) count the positions below its lower endpoint. Use (1017) with \(v=a\). Subtracted energies differ from the ordinary ones by between 0 and \(\delta m\) throughout \(I_X\), and move by factors at most \(H\) in either direction. Thus on \(I_X\)
\[
 E_j\le H(m\epsilon^{k+1}+\delta m),\qquad
 E_{j+1}\ge m\epsilon^k/H-\delta m .
\]
Choose \(\epsilon<d/(4H^2)\), then \(\delta\) so small that with \(m'=m\epsilon^k/(2H)\) these give \(E_j\le d m'\), \(E_{j+1}\ge m'\), and \(\kappa\le d m'\) for all possible \(k\). Section 140 proves the claim. \(\square\)

For the rest of §146 and §147 take \(\delta\le1/4\). Assume \(E_2\ge\mu\) where \(\kappa\le\delta\mu\) on the relevant real interval. Form
\[
         P_X(s)=\prod_{i=1}^{j}(1-e^{h\lambda_i(s)})
\]
using the polynomial on this disk. It is holomorphic and bounded by a fixed constant. On its real diameter,
\[
               c\,\mu^{r-1}\kappa(s)
                     \le |P_X(s)|\le C'\kappa(s).                \tag{463}
\]
The first factor in modulus is between \(h\kappa(s)\) and \(h e^h\kappa(s)\), and all subsequent factors are between \(1-e^{-h\mu/2}\) and one. The merit of (463) is that the real quantity on both sides is the same for **all choices of the local group**.


## 147. Transport using different ranks on different disks

**PROVED.** Choose \(p>1\) with
\[
                   4\alpha+3\beta+4(2+\alpha)(p-1)<1 .
\]
For sufficiently small fixed \(\delta,b>0\), if \(R/2\le a\le bY/2\) and \(\kappa(a)\le\delta\mu\), then
\[
      \kappa(a+u)\le R^{C_p}\exp[-c_p mY (u/Y)^p],
                               \qquad 0<u\le bY.                \tag{464}
\]
Here the constants can also depend on \(r,h\) and the fixed matched bounds. A lower bound \(E_2\ge\mu\) is used only for \(x\ge a\).

**Proof.** Choose \(B\ge8\) large, fixed below. In the coordinates \(s=a+X z\), use the disk of §146 with \(c_0=1/(8B)\), \(C_0=2A-c_0\), \(A>5\) sufficiently large depending on \(B\). Choose \(\tau<1\) sufficiently close to one that this disk contains the closed right half-disk
\[
          \Re w\ge0,\quad |w|\le4,\qquad w=z-1/(4B).
\]
This is possible since for \(\Re z\ge 1/(4B)\), \(|z|\le 5\),
\[
       (A-c_0)^2-|z-A|^2\ge 2A(1/(4B)-c_0)-25>0
\]
for large \(A\). Take \(b\) small enough for §146 and \(a+C_0 bY\le Y\). Then all \(0<X\le bY\) are admissible.

Suppose \(\kappa(a+x)\le e^{-N}\) on \([X,2X]\) in \(x\), with \(N\ge0\). Divide \(P_X\) by a fixed common upper bound large enough to absorb also the upper constant in (463). The resulting holomorphic function has modulus at most one and modulus \(\le e^{-N}\) on the slit \(w\in[1,3/2]\). Use \(H(w)\) from §142. On \(z\in[1/B,2/B]\) it is \(\ge c/B\), with \(c>0\) **independent of \(B\)**. As in §142, the subharmonic maximum principle with \(-N H(w)\) times a sufficiently small absolute constant and then (463) give
\[
  \kappa(a+x)\le
         \exp\{C'\log R-\omega N\},
             \quad X/B\le x\le 2X/B,\qquad
             \omega=c'/B
\]
with absolute \(0<c'<1\). The constants outside the factor \(\omega\) may depend on all the fixed parameters. Here we used \(\mu\ge R^{-\beta}\). This inequality also holds for \(N<0\) by monotonicity from \(a\).

Use (462) at \(X_0=bY\) for the interval \(x\in[X_0,2X_0]\). Iterate on \(X_n=X_0 B^{-n}\), starting at \(N_0=c_b mY\). This yields the upper bound \(\exp[-\omega^n N_0+C'\log R/(1-\omega)]\) for \(x\in[X_n,2X_n]\), hence also for \(x\ge X_n\). Take \(B\) sufficiently large that \(\omega\ge B^{-p}\), selecting the disk parameters, \(\delta,b,C\) after this choice. Given \(u\), use the first \(X_n\le u\), so \(X_n>u/B\). This proves (464). \(\square\)


## 148. Excluding the drop with two gap scales

**PROVED.** Suppose \(\kappa(R/2)\ge\delta\mu\). Use (462) also with \(b/2\) and choose \(a\in[R/2,bY/2]\) with \(\kappa(a)=\delta\mu\). Set
\[
          L=Y^{p-1}(\log R)^2/m,\qquad r_0=\gamma\mu .
\]
By the choice of \(p\), \(L=o(R)\), \(r_0/L\to0\),
\[
                R\mu^3/L^4\longrightarrow\infty,\qquad
                K L^2=o(\mu).                                   \tag{465}
\]
The first limit follows by the same substitution as in (459) with \(\mu^3\) in place of \(m^3\). The second uses \(K=O(1/R)\), \(0<\mu\le1\) and \(L\ge1\). By (464), \(\kappa(a+L/2)\le e^{-c(\log R)^2}\), including the polynomial loss.

For all sufficiently small fixed \(\gamma>0\) the same proof as in (434) gives
\[
                  \Re\lambda\ge\delta\mu/2\quad\text{or}\quad
                  \Re\lambda\le-\mu/4\quad (|s-a|\le2r_0)
\]
on the chosen spectral set. Indeed, on an interval of radius \(c\mu\) the slope bound (426) puts \(\kappa\) in \([0,2\delta\mu]\) for sufficiently small \(c\). Use §129.1 with gap \(\mu\), further decreasing \(\delta\) in advance if necessary. Thus we only need \(E_2\ge\mu\) where \(\kappa\le 2\delta\mu\). For \(P=a+2L\), apply (435) and its Green function comparison with \(\mu\) in place of the separation parameter \(m\). By (465) its small-\(K\) case applies. As in §144 this gives
\[
      c\mu^3/L^4\le b_P(x_*)\le K+C e^{-c'(\log R)^2}/L^2
\]
at a regular real point \(x_*\in[a+L,a+5L/4]\), a contradiction. Hence \(\kappa(R/2)<\delta\mu\).

Use (464) with \(a=u=R/2\). The exponent grows at least like a fixed positive power of \(R\), giving (460), possibly with another \(\xi>0\). As \(\kappa(2R)\le\delta\mu\), (441) now gives (438), with the heating factor \(H\) formed using \(\mu\), still polynomial in \(R\). This proves (461). As in §136 a sufficient discrete version requires \(O(R/\mu)\) nodes by testing both lower bounds and using the endpoint and threshold for their halves. The losses in the two comparisons at a step chosen for \(\mu\) are \(O(\gamma\mu)\) in addition to the common factor \(1/(1+2\gamma)\). \(\square\)

**PROVED (what failure requires).** Suppose the gap after \(r\) in (461) is granted on the indicated interval, and \(D(s)\not\to0\). At each sufficiently large such \(R\) there must be a point \(x\in[R/4,Y]\) with
\[
                   \kappa(x)\le2\delta\mu,\qquad E_2(x)<\mu .
\]
Indeed the restricted hypothesis on \(E_2\) suffices at every step just used. The constants \(\delta,C\) are the choices in this proof. The argument does not show that this joint event is absent from the Yang–Mills spectrum.


## 149. A harmonic-measure inequality on the real spectra

**PROVED.** The loss of a square in the radii ratio in (433) can be reduced to a single power. This uses an additional harmonic function on the **range** of the pole map. Only real spectral separation is needed for the improved comparison.

Use §128 at \(a\ge R/2\), and take a regular point \(x_*\) and a pole \(P\), both in \(a+[-a/32,a/32]\), \(x_*\ne P\). Enlarge \(K\) in (421) by an arbitrarily small positive amount for now. Put
\[
 \begin{split}
      f(s,\lambda)&=K(s-x_*)-\frac{\lambda-\kappa(P)}{P-s}
                      +\frac{\kappa(x_*)-\kappa(P)}{P-x_*},\\
      b&=K+\frac{\kappa(P)-\kappa(x_*)-(P-x_*)\kappa'(x_*)}
                                              {(P-x_*)^2}.
 \end{split}                                                     \tag{466}
\]
Thus \(f(x_*,\kappa(x_*))=0\). Let \(I\) be a compact union of real intervals inside \(a+[-a/32,a/32]\), avoiding \(x_*,P\). For \(d>0\) suppose
\[
       |f(x,\kappa(x)-E_i(x))|>d
            \qquad(x\in I,\ \text{all finite positions }i).
                                                                    \tag{467}
\]
If \(\max_{x\in I}|x-x_*|\le c_0 a\) for a sufficiently small absolute \(c_0\), then
\[
                 \boxed{\qquad
                   b\ \ge\ c\,d\int_I\frac{dx}{(x-x_*)^2}.
                       \qquad}                                   \tag{468}
\]
One may use the original \(K\) as long as (467) has fixed positive slack.

**Proof.** For \(z\) in the upper half-plane let
\[
             H_d(z)=1-\frac1\pi\int_{-d}^{d}
                              \frac{\Im z}{|z-t|^2}\,dt.
\]
This takes values in \([0,1]\), tends to one at infinity and on approach to the real complement of \([-d,d]\), and is harmonic there in the open half-plane. At zero its inward normal derivative is \(2/(\pi d)\), by using the integral over the complement. By (421) and the strict increase of \(K\), \(f\) maps the upper spectral set strictly into that half-plane.

In the upper half-disk \(|s-a|<a/8\) compare \(H_d(f)\) on every such sheet with
\[
           G(s)=\frac1\pi\int_I
                  \left(\frac{y}{|s-x|^2}-C_0 y/a^2\right)dx,
                        \qquad s=\Re s+i y .
\]
For an absolute \(C_0\) this function is nonpositive on the semicircle and it is everywhere at most one. On approach to the real intervals \(I\), \(H_d(f)\) tends to one. Indeed, for bounded \(\lambda\) every limit point is on the real spectral list by the closed zero condition and absence of aliases. For \(|\lambda|\to\infty\) we use \(|f|\to\infty\). At the remaining diameter points, including \(P\), the upper limit of \(G\) is zero.

Now \(G\le H_d(f)\) throughout by the arc maximum principle of §§125 and 128. In detail, on any compact interior set \(|\lambda|\to\infty\) forces \(H_d(f)\to1\), uniformly. Therefore a positive supremum of \(G-H_d(f)+\epsilon(|s-a|^2-a^2/64)\) would be attained at a finite interior point. On a nonvertical holomorphic arc through the point the first difference pulls back to a harmonic function. The added term has strict mean increase on every sufficiently small parameter circle because the \(s\)-coordinate is nonconstant. Let \(\epsilon\downarrow0\).

Take the leading graph above \(x_*\), divide the comparison by \(y\) and take \(y\downarrow0\). Its right side tends to \(2b/(\pi d)\) by (466). Choose \(c_0\) so that the integrand for the left derivative is at least half the first term divided by \(y\). This proves (468). The perturbation of \(K\) can be sent to zero under the stated slack. \(\square\)

**PROVED (interpretation as real coverage).** For any prescribed threshold \(d\), the portion of an interval at distance comparable to \(L\ll a\) from \(x_*\) where every spectral position misses the indicated window has length \(O(b L^2/d)\). For the open condition \(>d\) approximate from within by a finite union of closed intervals with slack. This is allowed since the real ordered bases are continuous and the very negative tail is locally uniformly outside every bounded window, by a uniform earlier heat bound. The center of the window in exponent coordinates is
\[
       \kappa(P)+(P-x)
                     \left[K(x-x_*)+
                       \frac{\kappa(x_*)-\kappa(P)}{P-x_*}\right],
\]
and its half-width is \(d|P-x|\). This interpretation also allows the closest index to change at every point.


## 150. A pressure window with real separation

**PROVED.** Use \(P=a+2L\), \(x_*\in[a+L,a+5L/4]\) regular, \(L/a\) sufficiently small. Write \(D_0=\kappa(a/4)/a\), \(0<\nu\le1\). Suppose
\[
 \begin{gathered}
       \kappa(a)=\delta\nu,\quad 0<\delta<1/4,\qquad
       \kappa(a+L/2)\le c_\delta\nu,\\
       r=\gamma_\delta\,\frac{\nu}{D_0+\nu/L},\qquad
       |\kappa(x)-E_i(x)|\ge\delta\nu/2
          \quad(a\le x\le a+r,\ i\text{ finite}).
 \end{gathered}                                                  \tag{469}
\]
Here \(\gamma_\delta,c_\delta\) are sufficiently small fixed positives. Then
\[
            \boxed{\quad
                 b_P(x_*)\ \ge\ c'_\delta\,\nu r/L^3 .
                  \quad}                                        \tag{470}
\]
Indeed \(b_P(x_*)\ge K\) by convexity. If \(K L^2\ge c_\delta\nu\) the conclusion follows since \(r\le L\). Otherwise on \([a,a+r]\) the center of the exponent window in §149 has modulus \(\le C c_\delta\nu\), by monotonicity and \(r\le L/8\). Make this smaller than \(\delta\nu/4\). Use (468) with \(d=\delta\nu/(16L)\). This proves (470).

The same result holds with the denominator \(D_0+\nu/L\) in (469) made larger, without further changes. If \(E_2\ge\nu\) in this interval it automatically satisfies the separation condition, on choosing \(\gamma_\delta\) small. In fact \(\kappa(x)\) there lies in \([3\delta\nu/4,\delta\nu]\) by the secant from \(a/4\). This also works for the band in (452) with \(\nu=m,\ \eta\le\delta/4\). In particular (470) is valid without the complex separation disk (458).

**PROVED (a pointwise version).** In place of the interval hypothesis suppose just at \(a\)
\[
                    \min_i|\kappa(a)-E_i(a)|\ge d_0,\qquad
                     0<d_0\le\kappa(a).
\]
For the conclusion \(b_P(x_*)\ge c d_0 r/L^3\), take \(r=\gamma d_0/(D_0+d_0/L)\) with absolute small \(\gamma\), and require \(\kappa(a+L/2)\le c' d_0\) with absolute small \(c'\). Indeed apply (1017) with \(v=a/4\) to \(\kappa(v)-\lambda_i\). For \(0\le u\le r\),
\[
       |\lambda_i(a+u)-\lambda_i(a)|
             \le C(u/a)(\kappa(v)+|\lambda_i(a)|)
             \le C\gamma|\lambda_i(a)|
\]
uniformly in the index, since \(r\le\gamma L\) and \(|\lambda_i(a)|\ge d_0\). Thus one has separation on the whole interval by \(d_0/2\) and the proof of (470) applies. \(\square\)


## 151. Improved powers in the sufficient criteria

**PROVED.** With sufficiently large constants and at one sufficiently large \(R\), the following statements hold.

* In (424) replace \(Rm^7\ge C_1\) by
  \[
                      Rm^5\ge C_1 .                             \tag{471}
  \]
  The conclusions (425) and (438) hold. The local version (437) can instead use
  \[
           Rm\ge C_1,\qquad
           Rm^5\ge C_1(\kappa(R/8)/R+m^2)^2                      \tag{472}
  \]
  for (425), with the same qualification as in §134.2 for (438).
* In (442), (447) one can replace the power \(-1/7\) in the lower thresholds on \(m\) by \(-1/5\).
* In (452) one can take \(0\le\alpha<1/5\). In (461) one can take
  \[
                    0\le\alpha\le\beta,\qquad
                    3\alpha+2\beta<1 .                          \tag{473}
  \]
  Thus for a fixed positive gap after \(r\) the first gap is allowed to shrink like \(R^{-\beta}\) for every fixed \(\beta<1/2\). The restriction of the first-gap test to small pressure in §148 is still valid. All the corresponding finite sampling assertions with the full interval tests still apply.

**Proof.** For the first statement, use §§130–131 without change, including (431)–(432). The constant in (432) can be made as small relative to \(\delta\) as needed by the same choice of \(B\). If the pressure reaches \(\delta m\) at \(a\), use (470) with \(L=B/m,\ \nu=m\) and \(r=\gamma_\delta m/(D_0+m^2)\). It gives
\[
            m^5\le C(D_0+m^2)(D_0/a + m^2\rho) .                \tag{474}
\]
This excludes \(a\) under (471) and also under (472), since \(a\ge R/2,\ D_0\le 2\kappa(R/8)/R\) and \(\rho\le R^{-1}\). Now finish as in §§133–134. For the shortenings use (471) with the reduced gap obtained at the end of §135 or §138. All estimates in those proofs only use the bound on \(\log(1/m)\) through a constant multiple of \(\log R\), with \(\log X\le4\log R\) eventually. These remain true with the new power.

For the remaining statements choose \(p>1\) so that
\[
                 3\alpha+2\beta+3(2+\alpha)(p-1)<1 ,
\]
with \(\beta=\alpha\) for (452). The continuation and smallness proofs §§139–142 and §§146–147 use no restriction on \(p\) beyond \(1<p<2\), the large-scale polynomial bounds and the choice of constants. Take \(L=Y^{p-1}(\log R)^2/m\) again. Then \(R\nu^2/L^3\to\infty\) for \(\nu=\mu\) in (461) or \(\nu=m\) in (452), by the displayed exponent inequality. In both proofs, if \(\kappa(a)=\delta\nu\), the bound at \(a+L/2\) is \(\le e^{-c(\log R)^2}\), and (470) applies at a regular \(x_*\) as in §144. The radius there satisfies \(r\ge c_\delta\nu\), by \(D_0\le C\). The resulting lower bound \(c\nu^2/L^3\) contradicts \(K+C e^{-c(\log R)^2}/L^2\) since \(K\le C/R\). Continue as in §§145 and 148 respectively. This proves all assertions. \(\square\)

**ARGUED (scope).** The improvement uses no assumptions on the complex spacing of excited roots or on the number of very high states. The count estimates and separation inputs used here are still separate. The proof gives no lower gap on the matched family without a spectral hypothesis.


## 152. Two first gaps at one transverse size

**PROVED in §§152–155.** Under the same matched inputs, only **two individual first gaps** are needed in the following test. One length is prescribed and the other is selected by the shape of the two-direction pressure. The pressure need not pass an additional numerical test.

Fix \(\alpha,\sigma\ge0\) with
\[
                        3\alpha+4\sigma<1.                      \tag{475}
\]
Let \(m=c_m R^{-\alpha}\), \(n=c_n R^{-\sigma}\) for fixed \(0<c_m,c_n\le1\). Choose \(e>0\) small and \(\beta\) so that
\[
         2\alpha+\sigma+e<\beta<1-\alpha-3(\sigma+e).
\]
Use the spectators \(2R,2R\), abbreviate \(E_2(x,2R,2R)=E(x)\), and set
\[
 \begin{gathered}
    Y=C R^2\log R/n,\quad L=R^{\sigma+e},\quad
    \ell=R^{-\beta},\quad \eta=R^{-10},\quad d=c_0m,\\
    b=\min\{x\ge R/2:\kappa(x)\le\ell\},\qquad
    a=\min\{x\ge R/2:\kappa(x)\le\eta\},\\
    x_1=\begin{cases}
          a+d,&a-b\ge L,\\
          b+d,&a-b<L .
         \end{cases}
 \end{gathered}                                                  \tag{476}
\]
The minima exist by (426) and continuity. Choose \(c_0>0\) sufficiently small and \(C\) sufficiently large. Then for any **one** sufficiently large \(R\),
\[
       \boxed{\qquad E(Y)\ge n,\qquad E(x_1)\ge m
                        \quad\Longrightarrow\quad (438).\qquad} \tag{477}
\]
In particular \(D(s)\le\varepsilon\) for all sufficiently large \(s\) for every \(\varepsilon>0\). Taking equal exponents allows every \(\alpha=\sigma<1/7\). With a fixed far gap it allows \(\alpha<1/3\) at the other section. The constants in the conclusion may depend on the successful sample.

**Proof, the large length.** Fix \(1<p<2\) close enough to one so that
\[
          nY(L/Y)^p \ \ge\ R^\xi                                \tag{478}
\]
for some \(\xi>0\) and all large \(R\). Indeed the exponent before logs is \(e-(2-e)(p-1)\). Decrease \(e\) if necessary before making the choices so that \(L=o(R)\). Write \(\theta=\pi/(2p)\). Fix \(0<\zeta\ll\cos\theta\), for example \(\zeta<\cos\theta/100\). Choose \(C\) after \(\zeta\).

By (1017), using \(v=\zeta Y/8\), the gap at \(Y\) gives \(E(x)\ge c_\zeta n\) for \(\zeta Y/4\le x\le Y\), because \(\kappa(v)\le C_\zeta R^2/Y=o(n)\). As in §141 the earlier log heat at time \(\zeta Y/8\) for each of these sections is \(\le C_\zeta' R^2(1+\log Y)\). This follows from (1694) on the diagonal and enlargement of the section at cost at most \(Y\kappa(\zeta Y/8)\). Thus with sufficiently large \(C\) the gap gives
\[
      0\le g(t;x)\le e^{-c_\zeta' nY}
                       \qquad (\zeta Y/4\le t,x\le Y).
\]
Crossing \(Y;\zeta Y/4\) gives \(Y\kappa(\zeta Y/4)\le(\zeta Y/4)\kappa(Y)+e^{-c_\zeta' nY}\). Hence by monotonicity
\[
        \kappa(\zeta Y/4)\le e^{-c nY},\qquad a\le\zeta Y/4.       \tag{479}
\]
No shift comparison enters here. With sufficiently small fixed \(c_0\), (1017) with \(v=x_1/2\) and (426) also give
\[
                E(x)\ge m/2\quad (|x-x_1|\le 3d).                \tag{480}
\]
In fact the factor multiplying \(E(x_1)\) in the lower bound differs from one by at most \(C d/x_1\), and the additive loss is at most \(C d R^2/x_1^2\). All ordered comparisons also hold with the convention of (1017) for a missing second position.


## 153. Covering the sector by disks with variable gap bounds

**PROVED.** In the case \(w=a-b\ge L\) of (476), set \(z_0=b+w/2\), \(S=w\). In the case \(w<L\) set \(z_0=b\), \(S=L\). In both cases
\[
        \kappa(z_0+u)\le C'\exp[-c' nY (u/Y)^p],
                              \qquad 0<u\le\zeta Y/2.            \tag{481}
\]

**Proof.** Fix \(\sin\theta<\tau_1<\tau_2<1\). For \(0<X\le Y/3\) use the intervals
\[
                   I_X=z_0+[(1-\tau_2)X,(1+\tau_2)X].
\]
We claim that uniformly over these intervals
\[
                 \sup_{I_X}\kappa=o(1)\inf_{I_X}\min(E,1).
                                                                    \tag{482}
\]
Choose a fixed \(A\) with \((1-\tau_2)A>4\).

For \(X\le AS\) in the first case, \(x-b\) on \(I_X\) is comparable to \(x_1-b=w+d\), with constants allowed to depend on \(A\). Formula (1017) with \(v=b\) gives \(E(x)\ge c_A m-\ell\), and \(\kappa(x)\le\ell=o(m)\). In the second case, on the part \(b<x\le b+d\) use (480), and from \(x_1=b+d\) up to \(b+2AL\) use
\[
                   E(x)\ge \frac{d}{x-b}m-\ell
\]
by (1017). Here \(\ell=o(md/L)\) by the lower bound on \(\beta\). This proves (482) for these intervals.

If \(X>AS\), in either case \(I_X\) lies to the right of \(a+2S\). At \(a+2S\) the same estimates with \(v=b\) give \(E(a+2S)\ge c m\) in the first case and \(\ge c md/L\) in the second. Such an \(X\) implies \(a+2S<Y\). Use (1017) again, now with \(v=a\), to get
\[
           E(x)\ge c md/Y-\eta\quad(a+2S\le x\le Y).
\]
This dominates \(\eta\), which bounds the pressure throughout this region. This proves (482).

By §140 at rank one, \(1-e^{h\kappa(s)}\), \(h>Q\) fixed, has a holomorphic extension bounded by a constant to each disk with center \(z_0+X\), radius \(\tau_1 X\). Indeed apply (453) with the interval's own gap parameter \(\inf_{I_X}\min(E,1)\) and output fraction \(\tau_1/\tau_2\). All overlaps agree by real agreement. These disks cover \(s=z_0+z\), \(|\arg z|\le\theta,\ 0<|z|\le4\zeta Y\), by \(X=|z|/\cos(\arg z)\). On \(\zeta Y\le z\le2\zeta Y\) the function has modulus \(\le e^{-c'' nY}\) by (479). The slit comparison in §142, now with \(bY\) there replaced by \(\zeta Y\) and \(mY\) by \(nY\), gives (481) by \(e^{h\kappa}-1\ge h\kappa\) on the real axis. \(\square\)

**PROVED.** If \(w\ge L\), use (481) at \(a\) with \(u=w/2\) and (478). This contradicts \(\kappa(a)=\eta\) since \(a>b\). Thus \(w<L\) and
\[
                    \kappa(b+L/2)\le C'e^{-c'' R^\xi}.          \tag{483}
\]


## 154. Real separation near the start of a small tail

**PROVED.** Suppose \(w<L\) and \(\kappa(b)=\ell\). Then
\[
   |\kappa(x)-E_i(x)|\ge\ell/2
       \quad (b\le x\le b+r,\quad r=c_1 m/(\log R)^3)            \tag{484}
\]
for every finite position \(i\), for some fixed \(c_1>0\).

**Proof.** Formula (480) ensures the gap part on a larger interval. It suffices to prove that \(\kappa\) stays above \(\ell/2\). By (426) we have \(0\le\kappa\le\ell+C d\) on \([b-d,b+d]\). Choose \(c_0\) in (476) small enough for §140 at rank one with gap \(m/2\) and fraction \(1/2\). Thus
\[
                        f=e^{h\kappa}-1
\]
is holomorphic and uniformly bounded on the disk with center \(b\), radius \(d/2\). On \([b,b+d/8]\) its actual bound is \(C_h\ell\).

Let \(N=\lceil C_2\log R\rceil\). The Taylor polynomial of degree \(N\) at \(b\) differs from \(f\) on this last interval by \(O(2^{-N})\) by the Cauchy formula, using radius \(d/4\). Choose \(C_2\) so the error is \(o(\ell)\). The polynomial, rescaled to \([-1,1]\), has sup norm \(O_h(\ell)\) and derivative bounded by \(C_h' N^3\ell\). For the latter assertion expand in the basis \(T_j(\cos t)=\cos jt\), \(0\le j\le N\). These are polynomials of degree \(j\) by the cosine recursion. Orthogonality on \([0,\pi]\) bounds each coefficient by twice the sup norm, and \(|T_j'|\le j^2\) by \(|\sin jt|\le j|\sin t|\), including endpoints by continuity. Summing proves the bound. Undoing the scaling and taking \(c_1\) small gives \(f(x)\ge f(b)-h\ell/4\) on the stated interval. For large \(R\) this implies \(\kappa(x)\ge\ell/2\). The other positions have \(\kappa-E_i\le\ell-m/2\le-\ell/2\). This proves (484). \(\square\)


## 155. Completion of the two-section test

**PROVED.** In (484) use the comparison (468) centered at \(b\), with \(P=b+2L\) and \(x_*=b+L\). The leading exponent is regular near \(x_*\) by (482) and the strictly positive gap there. With the notation of §149, the upper bound from (466), (483) and the real secant from \(b+L/2\) is
\[
                 b_P(x_*)\le K+C e^{-c''R^\xi}/L^2,
                        \qquad K\le C/R.
\]
Since \(K L^2=o(\ell)\), the center of the spectral window of §149 is \(o(\ell)\) throughout \(I=[b,b+r]\). By (484), (468) applies with half-width parameter \(\ell/(16L)\), giving
\[
               b_P(x_*)\ge \frac{c\ell m}{L^3(\log R)^3}.
\]
This is impossible by the upper bound on \(\beta\) in §152. Hence \(\kappa(b)<\ell\) and \(b=R/2\).

Now \(a<b+L\), so the far interval estimate \(E(x)\ge c md/Y-\eta\) of §153 applies at \(2R\) by the comparison from \(a+2L\). We have \(\kappa(R)\le C' e^{-c''R^\xi}\) by (483) and monotonicity. Use (1703) and §134.2. The polynomial factor in (441) is paid since \(E(2R)\ge c' m^2/Y\) and the log count is \(O(R^2)\). This proves (477). \(\square\)

**ARGUED (what is being counted).** There are two first-gap evaluations. Locating \(a,b\) in (476) uses pressure data, and exact locations have been used here. This is not a claim that two evaluations of an arbitrary oracle suffice to recover the pressure or the continuum spectra. The spectral hypothesis at \(x_1\) has not been established. Nor has the hypothesis at \(Y\).


## 156. One pressure-selected section, with a sharper threshold

**PROVED in §§156–161.** Use \(E(x)=E_2(x,2R,2R)\) and the two-direction pressure \(\kappa\) with the same spectators as above. For every fixed \(q>0\) choose \(D>4q+5\) and \(p>\max(2D,10)\). There exist fixed constants \(C_*,B,C\) sufficiently large and \(\delta,\gamma,\zeta>0\) sufficiently small such that the following test at **one** sufficiently large \(R\) implies (438). Take any \(m,n\in(0,1]\) satisfying
\[
                          R m^2 n^3\ge C_* .                     \tag{485}
\]
Use **only the indicated row**, selected in order.

* If \(\kappa(R)\le R^{-D}\), test \(E(2R)\ge R^{-q}\).
* Otherwise put
  \[
     b=\min\{x\ge R/2:\kappa(x)\le\delta m\},\qquad
     Y=C R^2(\log R)/n,\qquad L=B/n .
  \]
  Take \(T\) attaining the maximum over \(0\le t\le Y\) of
  \[
       J(t)=(m+t)(1+t/L)^p
                   \exp\!\big[\gamma n(t-\zeta Y)_+\big]\,
                               \kappa(b+t).                      \tag{486}
  \]
  Set \(a=b+T\). The test is
  \[
       \boxed{\qquad
         E(a)\ge
           \begin{cases}
                 m,& a<\zeta Y,\\
                 n,& a\ge\zeta Y .
           \end{cases}
                      \qquad}                                   \tag{487}
  \]
  In fact if \(\kappa(R)>R^{-D}\) the indicated inequality in (487) is impossible, for **every** maximizer.

Thus taking \(m=n=C' R^{-1/5}\), \(C'\) sufficiently large, and \(q>1/5\), a first gap at least \(C'R^{-1/5}\) on the one selected section suffices. For fixed \(n>0\) the short-section threshold can be as low as \(C_n R^{-1/2}\). When \(m\) is fixed the long-section threshold can be \(C_m R^{-1/3}\). The pressure needed for the selection is a real function on a bounded range of lengths, with \(b\le\max(R/2,C'_\delta R^2/m)\) by (426). The word “one” counts first gaps only.

**ARGUED (mechanism).** The power in (486) makes the pressure to the right of the maximizer decay fast enough for the gap there to propagate with a controlled loss. The exponential in (486) forces an exponentially small pressure at the far end, unless the maximizer itself is far out, where a first gap would already make that impossible. A quantitative continuation nearly to a tangent circle, followed by a harmonic comparison, forces \(T\) down to \(O(1/n)\) without logarithmic loss. The factor \(m+t\) then converts the harmonic measure bound (468) into an estimate of the maximum itself. The proof below does not presume analyticity of the leading exponent on the full interval between any two measurements.

**PROVED (first row).** By (1703), \(W(2R)\le28 R^{1-D}\). The log count there is \(O(R^2)\) by (1692). Thus \(H\) in (441) is \(O(R^{q+1})\), proving (438). In the remainder assume \(\kappa(R)>R^{-D}\) and (487). Note that \(m\ge R^{-1/2}, n\ge R^{-1/3}\) by (485) with \(C_*\ge1\), and
\[
                  \kappa(b)\ge \min(\delta m,R^{-D}).
                                                                    \tag{488}
\]
If \(b>R/2\) this follows from equality with \(\delta m\), and if \(b=R/2\) use monotonicity. All maxima and minima specified here exist by (426) and continuity.


## 157. Quantitative analytic continuation for rank one

**PROVED.** In §139.1 one may take \(\epsilon_\tau=c(1-\tau)^3\) for \(1/2\le\tau<1\), with an absolute \(c>0\). Consequently suppose on a real interval \([u-l,u+l]\) in the domain of crossing one has
\[
              E\ge M>0,\qquad
              0\le\kappa\le c'(1-\tau)^3 M .                    \tag{489}
\]
Then \(\kappa\) extends holomorphically to \(|s-u|<\tau l\), with \(\Re\kappa(s)\le\kappa(\Re s)\) there.

**Proof.** Write \(\rho=1-\tau\). In §139.1 space the intermediate radii uniformly between \(\tau\) and one. The harmonic weight of the real diameter of a half-disk is at least \(c_1(1-|z|/r)\) in that half-disk of radius \(r\). Indeed the harmonic function with boundary value one on the semicircle and zero on the diameter is \(2/\pi\) times the argument of \((r+z)/(r-z)\) in the upper half-disk. At fixed modulus it is largest on the imaginary axis, with value \(4\arctan(|z|/r)/\pi\). For the estimate used here a fixed positive multiple of \(1-|z|/r\) suffices, given directly by the derivative of this last expression. Thus the Wronskian bound on radius \(\tau_3\) in §139.1 can use \(\exp(-c_3\rho N)\) for \(\epsilon\le c_4\rho\), allowing \(N\) sufficiently large in terms of \(\rho\). The Cauchy constants preceding that estimate only involve \(\rho\) and are absorbed as \(N\to\infty\).

By Jensen at \(\tau_5\) the combined zero count at \(\tau_4\) is \(O(H/\rho)\) with \(H=\epsilon N\). The Harnack bound for the quotient after Blaschke division costs \(O(H/\rho)\) in the log. Each Blaschke factor on \(|z|=v\) is bounded below by \(|v-|\zeta'||/2\), with \(\zeta'\) its zero. The integral of the negative log of this lower bound over \([\tau_1,\tau_2]\) is bounded by an absolute constant. Summing and dividing by the length costs \(O(H/\rho^2)\) in the log. Hence one circle gives both modulus lower bounds with log at least \(-C H/\rho^2\). Taking \(\epsilon\le c\rho^3\) with sufficiently small \(c\) proves the same exponential contradiction for the integer counts as in §139.1. This gives the quantitative assertion.

For (489) take \(F_j=\mathcal Z(jt,s)\), \(j=1,\sqrt2\), with \(t\to\infty,\ N=tM/2\), on the rescaled disk. There is a fixed earlier heat bound for this compact real interval. The two real logs divided by \(j\) are \(t\kappa+O_I(e^{-tM})\), and the same real logs bound the complex log moduli from above at the real parts. The rank-one hypotheses of §139.1 are satisfied for \(\epsilon=c\rho^3\) and sufficiently small \(c'\). Consequently \(t^{-1}\log\mathcal Z(t,s)\) with the real determination is a normal family on the indicated open disk. For example the real parts are uniformly bounded there for fixed \(\rho,M,I\), and the central values are bounded, giving local bounds on the logs divided by \(t\) by the disk Schwarz inequality after mapping a half-plane to the disk. The limits on the real diameter and the identity theorem give the desired extension. Its real-part bound follows by the same real comparison. \(\square\)


## 158. What the maximizing position gives

**PROVED.** Take \(\zeta>0\) sufficiently small as fixed below, \(\gamma>0\) sufficiently small and then \(C\) sufficiently large. Then (487) implies \(a<\zeta Y\).

**Proof.** Suppose \(a\ge\zeta Y\). At time \(a/4\) on this section, the log count is \(\le C'R^2(1+\log a)\) by (1694), for instance with its right endpoint \(a\) and using enlargement from the diagonal \(a/4\) at cost at most \(a\kappa(a/4)\). Here \(a\) is at most a fixed power of \(R\). Make the bound \(\le n a/8\) by the choice of \(C\). The gap at \(a\) then gives \(g(a/2;a)\le e^{-na/8}\). Crossing gives
\[
              a\kappa(a/2)\le(a/2)\kappa(a)+e^{-na/8}
                 \quad\Longrightarrow\quad
                        \kappa(a)\le e^{-na/8}.
\]
Use \(a\) large. Take \(0<\gamma<1/8\). Then \(J(T)\le R^{C'}e^{-(1/8-\gamma)na}\), contradicting the polynomial lower bound for \(J(0)\) from (488). \(\square\)

**PROVED.** For \(a<\zeta Y\), \(E(a)\ge m\), and
\[
 \frac{\kappa(b+t)}{\kappa(a)}
 \le \frac{m+T}{m+t}
       \left(\frac{L+T}{L+t}\right)^p
                  e^{-\gamma n(t-\zeta Y)_+},\qquad 0\le t\le Y .
                                                                    \tag{490}
\]
This is the maximizing inequality, with \(\kappa(a)>0\) by (488).

Suppose for now that \(T\ge L\). If \(\delta\) is sufficiently small depending only on \(p\), then
\[
                 E(b+t)\ge c m T/t,\qquad T/2\le t\le Y          \tag{491}
\]
with \(c>0\) independent of the parameters.

**Proof.** For \(T/2\le t\le A T\), \(A\) a sufficiently large fixed constant, use (1017) with \(v=b\), losing at most \(\delta m\) relative to the bound \(m\min(t/T,T/t)\). For \(t\ge T\), (490) implies \(\kappa(b+t)\le C_p\delta m (T/t)^{p+1}\), using \(T\ge L\ge1\ge m\). Starting at \(s=A T\), compare \(s\) with \(t\in[s,2s]\) up to \(Y\) using \(v=b+\sqrt{sT}\) in (1017). One obtains
\[
       tE(b+t)\ \ge\
          (1-\sqrt{T/s})\,sE(b+s)
                      -C_p'\delta m T (T/s)^{(p-1)/2}.
\]
Indeed \(t(s-\sqrt{sT})/[s(t-\sqrt{sT})]\ge1-\sqrt{T/s}\), and the loss is bounded by \(t\kappa(v)\). Iterate at \(s=2^j A T\), with a partial last step. Choose \(A\) so the sum of the fractional losses is less than \(1/4\) and decrease \(\delta\) so the initial bound at \(A T\) is at least \(m T/2\) in scaled units and the sum of the additive losses is less than \(m T/8\). This proves (491), also when only the first range is used. \(\square\)


## 159. A domain giving linear harmonic weight

**PROVED.** Under \(L\le T<\zeta Y\), use \(s=b+z\). For some fixed \(D_0\) the leading exponent is holomorphic on
\[
            \Re z>D_0\{T^{1/3}|z|^{2/3}+|z|^2/Y\}.                \tag{492}
\]
Its real part there is bounded by \(2^{p+1}\kappa(a)\). Also for any fixed \(A_0>2\) it is holomorphic, with the same bound, on the union of disks of radius \(T/4\) centered at \([T,A_0 T]\), provided \(\delta,\zeta\) are sufficiently small in terms of \(p,A_0\). The assertions use the continuation from the positive real axis.

**Proof.** For \(16T\le X\le Y/4\) take disks centered at \(X\) of radius \(l=X-\sqrt{XT}\). On their diameters (491) gives \(E\ge c m T/(2X)\). By (490) the pressure is \(\le C_p\delta m (T/X)^{(p+1)/2}\). Apply (489) with
\[
                 \tau=(X-2\sqrt{XT})/(X-\sqrt{XT}).
\]
In fact \(\tau\ge1/2\), \(1-\tau\ge\sqrt{T/X}\), and \(p>10\) suffices for (489) upon decreasing \(\delta\). We thus have the continuation on the disks of radius \(X-2\sqrt{XT}\).

To see the coverage, for (492) choose
\[
                X=\min(|z|^{4/3}T^{-1/3},\,Y/4).
\]
Then \(X\ge16T\) since \(|z|>D_0^3T\) and \(\zeta\) is small. The inequality \(\Re z>|z|^2/(2X)+2\sqrt{XT}\) is sufficient for \(|z-X|<X-2\sqrt{XT}\). Its right side is bounded by the right side in (492) for a sufficiently large absolute \(D_0\). For the smaller real centers in \([T,A_0T]\), apply (489) on radius \(T/2\) with \(\tau=1/2\), using (491), \((A_0+1)\zeta<1\) and \(\kappa\le\delta m\). All extensions agree on any overlapping disks by real agreement. Their real-part bounds use \(\Re z\ge T/2\) and (490). \(\square\)

**PROVED (an explicit mapping).** There are fixed \(A_1,B_1,D_1>0\) and \(c_0>0\) such that for \(\zeta\) sufficiently small the map
\[
             Z(w)=A_1T+w+B_1T^{1/3}w^{2/3}-D_1w^2/Y              \tag{493}
\]
takes \(\Re w>0,\ |w|<c_0Y\) into (492). Use the power positive on the positive real axis. On the positive real interval it has derivative at least \(1/2\), takes \([T,2T]\) into \([T,A_0T]\) for a fixed \(A_0\), and takes \([c_0Y/4,c_0Y/2]\) into \([c_0Y/8,Y]\).

**Proof.** For \(c_0\) sufficiently small in terms of \(D_1\), with \(u=\Re w\),
\[
   \Re Z(w)\ge A_1T+u/2+(B_1/2)T^{1/3}|w|^{2/3}
                                      +D_1|w|^2/Y ,
\]
using \(-\Re(w^2)=|w|^2-2u^2\). By Young's inequality and \(c_0D_1\) small, \(|Z(w)|\le 2 A_1T+3|w|\) if \(A_1\ge C B_1^3\). Consequently the right side of (492) at this image is at most
\[
       C D_0 ( A_1^{2/3} T+T^{1/3}|w|^{2/3}
                            +A_1^2 T^2/Y+ |w|^2/Y ).
\]
Choose \(B_1,D_1\) sufficiently large, then \(A_1\) sufficiently large, then \(c_0\) small, then \(\zeta\) sufficiently small. This proves the strict inequality. The real assertions follow by differentiation and the same modulus bound, increasing \(A_0\) and decreasing \(c_0,\zeta\) as needed. \(\square\)


## 160. Excluding a distant maximum

**PROVED.** If \(B\) in \(L=B/n\) is sufficiently large, (487) implies \(0\le T<L\).

**Proof.** If \(T\ge L\), on the domains of §159 put
\[
                  f(z)=\frac{\kappa(b+z)}
                              {2^{p+2}\kappa(a)-\kappa(b+z)} .
\]
This is holomorphic with \(|f|\le1\) by the real-part bound. In particular the normalization works even for very small positive \(\kappa(a)\). With (493) one has
\[
                |f(Z(w))|\le e^{-c nY}\quad
                              (c_0Y/4\le w\le c_0Y/2,\ w\ \text{real}).
\]
Indeed \(Z(w)\ge c_0Y/8\), take \(\zeta<c_0/16\), and apply (490). The constant \(c\) is fixed independently of \(B\).

Apply the slit estimate of §142 on the right half-disk in \(w\), rescaling by \(c_0 Y/4\) with no power change. This gives
\[
                 |f(Z(w))|\le \exp(-c' n T)
                                \qquad(T\le w\le2T)
\]
for \(\zeta\) sufficiently small. The image is a real interval of length at least \(T/2\) in \([T,A_0T]\). The disks of §159 propagate the bound to \(T\) with at most a fixed factor lost in the exponent. For detail, use both half-disks of radius \(T/8\) centered at the midpoint of the image interval. The diameter bound and \(|f|\le1\) give \(\exp(-c''nT)\) on radius \(T/16\). Move the center toward \(T\) in steps at most \(T/32\), first retaining this bound on radius \(T/32\) at the new center and then using three circles with radii \(T/32,T/16,T/8\) to regain the radius \(T/16\). The number of steps is bounded in terms of \(A_0\) only. Thus
\[
               (2^{p+2}-1)^{-1}=f(T)\le \exp(-c'''nT).
\]
This fails for \(nT\ge B\) with \(B\) sufficiently large. \(\square\)


## 161. Excluding a close maximum at nonnegligible pressure

**PROVED.** Suppose \(T<L\) and (487) holds. If \(b=R/2\), then (490) at \(t=R/2\) yields
\[
           \kappa(R)\le C_p \delta m\, (L/R)^{p+1}
                                                    \le R^{-D}
\]
for large \(R\), since \(L\le B R^{1/3}\) and \(p>2D\). Thus it remains to treat \(b>R/2,\ \kappa(b)=\delta m\). Define
\[
                   H=(m+T)\kappa(a).
\]
Then \(H\ge 2^{-p}\delta m^2\) by \(J(T)\ge J(0)\), and, for \(B_2\) sufficiently large and fixed, (490) gives
\[
          \kappa(b+B_2L)\le C_p B_2^{-p}\,H/(B_2 L).             \tag{494}
\]
We will show
\[
                           H\le C L^3/R.                         \tag{495}
\]

**Proof.** There exists an interval \(I\subset[b,a]\) or \(I\subset[b,b+C m]\) of length at least \(c_\delta(m+T)\) on which
\[
                        |\kappa(x)-E_i(x)|\ge c_\delta'\kappa(a)
                               \quad(i\text{ finite}).           \tag{496}
\]
For \(T\ge m\) use \([b+T/2,b+T]\). Comparison from \(a\) with \(v=b\) gives \(E(x)\ge m/2-\delta m\), while \(\kappa(a)\le\kappa(x)\le\delta m\). For \(T<m\), (1017) with \(v=a/2\) gives \(E(x)\ge m/2\) for \(|x-a|\le c m\), as in (480). Also \(\kappa(a)\ge 2^{-p-1}\delta m\) from the lower bound for \(H\). By (426) take \([a,a+c_\delta m]\) so the pressure remains at least \(\kappa(a)/2\). This proves (496).

Use §149 centered at \(b\), with \(S=B_2L,\ P=b+4S\), and \(x_*\) regular in \([b+2S,b+5S/2]\). Such points exist by local finite analytic selection of the upper exponent (src/build.md lines 16708–16713 and 16733–16748). The domain conditions hold since \(S=o(R)\). From (494), monotonicity and the real secant,
\[
                    b_P(x_*)\le K+C_p' B_2^{-p} H/S^3,
                       \qquad K\le C'/R .
\]
If \(K S^3\ge c_* H\) for a sufficiently small fixed \(c_*>0\), we already have (495). Otherwise the center of the window of §149 throughout \(I\) has modulus
\[
                    \le C(c_*+C_p B_2^{-p})H/S .
\]
Since \(H\le 2L\kappa(a)\), choose \(c_*\) small and \(B_2\) large so this is less than \(c_\delta'\kappa(a)/2\). Take \(d=c_\delta'\kappa(a)/(16 S)\) in (468). We obtain
\[
                     b_P(x_*)\ge c_\delta'' H/S^3.
\]
The constant here is independent of \(B_2\). Absorb the \(B_2^{-p}\) term by increasing \(B_2\). This proves (495). \(\square\)

Consequently \(R m^2 n^3\le C' B^3/\delta\). Increasing \(C_*\) in (485) excludes this last case. This proves the test of §156. The choices can be made in the following order. Fix \(p,D\). Choose the geometric constants of §159 and then \(\zeta,\delta\) sufficiently small for those estimates, (491) and (496). Choose \(\gamma\) as in §158, \(C\) sufficiently large, then \(B\) by §160, \(B_2\) by §161 and finally \(C_*\). All bounds are for sufficiently large \(R\) with these constants fixed.

**ARGUED (scope).** This is a pressure-dependent location of a forced low excitation in the large-pressure case. A proof that the selected first gaps are too large for this to happen even at one sufficiently large \(R\) would have substantive field-theoretic content. Continuity of the pressure is used in selecting a maximum. This proof does not provide an algorithm for computing it on the matched trajectory from bare data.


## 162. A fixed interval of ordinary cubes

**PROVED in §§162–164.** Let \(u=\log s,\ G(u)=\log U(e^u)\) in these sections, and define
\[
      p_i(u)=\frac{e^{-sE_i(s^3)}}{M_s(1)},\qquad
      z(u)=1-p_1(u),\qquad
      S(u)=-\sum_i p_i(u)\log p_i(u).
\]
Take \(0<h\le1\) and \(x\) with \(e^x>Q\). There is an absolute \(c>0\) such that
\[
           \boxed{\qquad
                \frac{1}{h}\int_x^{x+h}z(u)\,du\le c h^4
                             \quad\Longrightarrow\quad (438).
                  \qquad}                                       \tag{497}
\]
There is no dependence on a previous side, no scale factor growing with \(x\), and no moment above order one in this test. In particular a sufficiently small constant on **one doubling** suffices. There is also a high-count conclusion independent of small thresholds. On any sequence of such intervals with \(h\to0\) and \(h^4\inf_{[x,x+h]}G\to\infty\),
\[
             \liminf \frac{1}{h}\int_x^{x+h} z(u)\,du\ge 1/4.     \tag{498}
\]
The same conclusion holds for \(h\) fixed and \(G(x)\to\infty\) **if** the infimum of \(G\) on the intervals tends to infinity, as detailed below. A strengthening for varying intervals is given in §164.

**CITED (unrefereed antecedent).** See src/build.md lines 15954–16010, (969)–(971). They bound the entropy by a deficit and a pressure difference from an earlier cube, and use a fixed earlier ratio over a growing interval of log sizes. I use that comparison with a variable earlier ratio. The mechanism is to select an interval of fixed **entropy integral** ending at each tested point. Its length can be extremely short. The exact integral of the resulting left side will be important.

**PROVED (local inequalities).** For \(0<v\le u-x,\ r=e^{-v}\), put \(A_v(u)=\int_{u-v}^u S(w)\,dw\). Then
\[
\begin{split}
   J_v(u)&=e^{4v}G(u-v)-G(u)
                 =4\int_{u-v}^{u}e^{4(u-w)} S(w)\,dw,\\
   \log\sum_i p_i(u)^r &\le r J_v(u),\\
   S(u)&\le H(z)+\frac{z}{1-r}
                \log\left(1+\frac{\exp(r J_v(u))-1}{z}\right),\\
   v S(u)&\le v H(z)+\frac{v}{1-r}z\,
                \log\left(1+\frac{\exp(4 e^{3v} A_v(u))-1}{z}\right)
\end{split}                                                       \tag{499}
\]
where \(z=z(u)\), \(H(z)=-z\log z-(1-z)\log(1-z)\), with the continuous endpoint conventions. In contrast to a bound by \(z\log(1/z)\) plus \(z A_v\), the third line keeps the cancellation at \(A_v=0\).

**Proof.** The identity follows by (8) since \(G'=4(G-S)\). For the next line the log power sum is \(\log F(rs;s^3)-rG(u)\). By density monotonicity the first term is at most \(r^{-3}G(u-v)\). The entropy of the list \(p_i/z\), \(i>1\), is bounded by its log power sum of order \(r\) divided by \(1-r\), by Jensen. Its power sum is at most
\[
            z^{-r}\big(\exp(rJ_v)-(1-z)^r\big)
          \le 1+[\exp(rJ_v)-1]/z
\]
since \(z^r+(1-z)^r\ge1\) and \(z^{-r}\le z^{-1}\). Splitting off \(H(z)\) proves (499). All entropies and integrations are finite on compact intervals by the earlier heat estimate and continuity from §1. \(\square\)

**PROVED (mass in any interval).** For \(0<l\le1,\ u\ge x\),
\[
     \int_u^{u+l} S(w)\,dw
                \ge \frac{(1-e^{-l})^4}{4}\,G(u).               \tag{500}
\]
Indeed in the rescaled units the four-opening argument of §2 gives
\(p_4(1,1,1,1)-p_4(e^l,e^l,e^l,e^l)\ge (1-e^{-l})^4G(u)\).
Start with the difference to the first density at all four enlarged lengths. Opening each increases the difference by at most \(1/(1-e^{-l})\), and the final difference is \(G(u)\). Use the first line of (499), or integrate \((e^{-4y}G(u+y))'=-4e^{-4y}S(u+y)\) from zero to \(l\). \(\square\)


## 163. Stopping by entropy instead of length

**PROVED.** Write \(y=x+h\). For any \(a>0\), at \(u\in[x,y]\) take
\[
       v(u)=\max\{0\le l\le u-x:\ A_l(u)\le a\}.
\]
Use \(A_0=0\). This is measurable, since the condition \(v(u)\ge l\) is tested by \(A_l(u)\) on \(u\ge x+l\). By Fubini,
\[
      \int_x^y v(u) S(u)\,du
              =\int_x^y\min\left\{a,\int_t^y S(u)\,du\right\}dt . \tag{501}
\]
In fact \(v(u)\) is the length of the set of \(t\in[x,u]\) for which \(\int_t^u S\le a\). For fixed \(t\) integrate \(S(u)\) up to this cutoff. Flat portions at the cutoff have zero mass, proving the formula also in their presence.

Let \(Z=h^{-1}\int_x^y z(u)\,du\). By (499) at this \(v\),
\[
 \frac{1}{h}\int_x^y\min\left\{a,\int_t^y S(u)\,du\right\}dt
       \le h H(Z)+\frac{h}{1-e^{-h}} Z
               \log\left(1+\frac{e^{4e^{3h}a}-1}{Z}\right).
                                                                    \tag{502}
\]
Indeed \(v/(1-e^{-v})\) is increasing, and for \(D\ge0\) the function \(z\log(1+D/z)\) is concave and increasing, by differentiation or the perspective inequality. Use Jensen for this function and \(H\). A zero value of \(v\) causes no issue since the left integrand before the exchange is then zero.

For \(t\in[x,x+h/2]\) the inner integral in (502) is at least \(c_0 h^4 G(y)\), by (500) and \(G(t)\ge e^{-4}G(y)\). Suppose \(G(y)\ge d\) with \(d\) from (439), decreased below one. Take \(a=c_0 d h^4\), decreasing \(c_0\) if necessary, so the left side of (502) is at least \(a/2\). If \(Z\le\epsilon a\), \(0<\epsilon<1\) small, the right side divided by \(a\) is at most
\[
           h\epsilon\log\frac{e}{\epsilon c_0 d h^4}
                         +C\epsilon\log(1+C'/\epsilon).
\]
Here \(H(Z)\le Z\log(e/Z)\), and \(e^{4e^{3h}a}-1\le C'a\) for the indicated bounded \(a\). This tends to zero uniformly over \(0<h\le1\). Taking \(\epsilon\) sufficiently small gives a contradiction. Thus (497) forces \(G(y)<d\). Use (439) at \(e^y\). \(\square\)

**PROVED (quantitative version).** With the same argument, for each fixed lower bound \(G(y)\ge d'>0\) we have, with \(c_{d'}>0\),
\[
       Z\ge c_{d'}\min\{1,h^4 G(y)\}.                             \tag{503}
\]
Take \(a=c_0\min(1,h^4 G(y))\). Its lower bound by \(c_0\min(1,d')h^4\) suffices in the preceding estimate.


## 164. A universal quarter at high count

**PROVED.** It suffices for (498), allowing variable \(0<h\le1\), that
\[
                               h^4 G(x+h)\to\infty .              \tag{504}
\]
For intervals with \(h\to0\), fix \(0<\epsilon<1\). On \(t\in[x,y-\epsilon h]\) use (500) and \(G(t)\ge e^{-4}G(y)\). With \(a\to\infty\) sufficiently slowly, the left side of (502) is at least \((1-\epsilon)a\). In the last term on the right use
\[
     Z\log\left(1+\frac{e^d-1}{Z}\right)
                         \le Z d+Z\log(1/Z),\qquad d=4e^{3h}a .
\]
Divide by \(a\) and pass to lower limits to obtain \(1-\epsilon\le 4\liminf Z\). Send \(\epsilon\downarrow0\). For general \(h\), divide into \(N\to\infty\) equal parts sufficiently slowly so \((h/N)^4 e^{-4} G(y)\to\infty\). Even on the part with smallest mean deficit the preceding proof applies by \(G(u)\ge e^{-4}G(y)\) throughout. This proves the stronger assertion. \(\square\)

**PROVED (finite side).** For each \(0<\epsilon<1/4\) there is a fixed \(C_\epsilon\) such that
\[
              Z\le1/4-\epsilon\quad\Longrightarrow\quad
                             G(y)\le C_\epsilon h^{-4}.
\]
Otherwise a violating sequence contradicts (504) and the result just proved.

**CHECKED by the row 2470 author.** The direction of the integration in (501) requires mass toward the **right** of the interval. I have used the last value \(G(x+h)\), or an infimum, in the high-count result. A large value at \(x\) alone did not supply this bound.


## 165. A discrete test with a time shortening of one mesh interval

**PROVED.** Take \(n\ge 2\), \(0<h\le 1\) and
\[
   Q<s_0<s_1<\cdots<s_n,\qquad \log(s_n/s_0)=h,\qquad
   B^{-1}h/n\le \log(s_{i+1}/s_i)\le B h/n,
\]
where \(B\ge1\) is fixed. Use **one** heat reading per interior spatial cube,
\[
       z_i=1-1/M(s_{i-1};s_i^3),\qquad
       \overline z=\frac1{n-1}\sum_{i=1}^{n-1}z_i.
\]
For any \(d'>0\), with \(c>0\) depending only on \(B,d'\),
\[
      G(\log s_n)\ge d'
       \quad\Longrightarrow\quad
      \overline z\ \ge\ c\,\min\{1,h^4 G(\log s_n)\}.             \tag{505}
\]
In particular \(\overline z\le c_B h^4\) for sufficiently small \(c_B\) implies (438), by (439). The mesh can be arbitrarily fine or coarse. One may also take the time at any point in \([s_{i-1},s_i)\) with \(\log(s_i/\mathrm{time})\ge b h/n\), with constants then depending also on \(b>0\).

**Proof.** In this proof \(p(\mathbf L)=s_0^4 p_4(\mathbf L)\). Set \(p_i=p(s_i^4)\), \(d_i=p_i-p_{i+1}\) for \(0\le i<n\), and with the chosen time \(t_i\),
\[
        u_i=p(t_i,s_i^3)-p_i\ge0,\qquad
        g_i=\log M(t_i;s_i^3),\qquad S_i=\text{entropy at this reading}.
\]
The key local estimates are
\[
       d_i\le C u_i,\qquad
       u_i\le C\min\{g_i,(h/n) S_i\},\qquad 1\le i<n .             \tag{506}
\]
Indeed enlarge the four lengths successively from \(s_i\) to \(s_{i+1}\). With reference \(p_i+u_i\), the deficit from this reference increases at each change by a factor at most
\[
                  1+\frac{1/s_i-1/s_{i+1}}{1/t_i-1/s_i}\le C.
\]
This follows from reciprocal convexity and the bound at \(t_i\) by the reference, since the other lengths are all at least \(s_i\). The initial deficit is \(u_i\). For the second bound use (2554), dropping the common ground density, or integrate the negative log-length derivative in the time direction alone. Its magnitude is the entropy times \(s_0^4/(t s_i^3)\). The entropy is nonincreasing in time, since its derivative in time is minus time times the energy variance. This proves (506).

Take \(a=c_0\min\{1,h^4 G(\log s_n)\}\) with \(c_0>0\) small, and let \(k_i\) be the greatest integer \(0\le k\le i\) with \(p_{i-k}-p_i\le a\). For \(k_i\ge 2\), put \(r=s_{i-k_i}/t_i\). Then \(1-r\ge c k_i h/n\). At the tested probability list \(\pi\) we have
\[
 \log\sum_l\pi_l^r
     =\frac{s_{i-k_i}s_i^3}{s_0^4}
                 [p(s_{i-k_i},s_i^3)-p(t_i,s_i^3)]\le C a.
\]
Consequently by the tail Jensen argument of (499) and (506),
\[
  (k_i+1)\min\{a,d_i\}
        \le C\left[h H(z_i)+ z_i\log(1+C' a/z_i)\right].           \tag{507}
\]
This holds for \(k_i=0,1\) also. In fact \(\min(a,d_i)\le C\min(a,z_i)\) by the \(g_i\) bound in (506) for \(z_i\le1/2\) and by \(a\le1\) otherwise. Use \(\log(1+x)\ge x/(1+x)\).

Sum (507). The left side is bounded below by
\[
          \sum_{j=1}^{n-1}\min\{a,p_j-p_n\}.
\]
For fixed \(j\), each \(i\ge j\) with \(p_j-p_i\le a\) counts \(j\) in its \(k_i+1\). This includes the increment first taking the sum from \(j\) to or beyond \(a\), if any, and truncating individual increments at \(a\) causes no problem. For \(1\le j\le \lfloor n/2\rfloor\), reciprocal convexity through four openings as in (500) gives
\[
      p_j-p_n\ge(1-s_j/s_n)^4 p_j
                      \ge c h^4 G(\log s_n).
\]
Choose \(c_0\) accordingly. The lower bound divided by \(n-1\) is at least \(a/2\). Jensen on the right of (507), followed by the small-\(\epsilon\) comparison in §163 using \(a\ge c_0\min(1,d') h^4\), gives (505). \(\square\)

**CHECKED by the row 2470 author.** The ratio in the multiplier in (506) is bounded because the time shortening and the step to the next side are comparable. Replacing \(z_i\) by the value at the *exact* cube \(t_i=s_i\) in this particular argument would remove the earlier chord. The continuous result (497) uses the exact cube.


## 166. Fixed resolution, almost equal periods, fixed accuracy

**CITED (unrefereed).** For the next application retain the additional hypotheses on the matched measurements in src/build.md lines 16155–16164, 16185–16203, 18354–18404. In particular use the ordinary forward transitions from the fixed supplied reference cube at sufficiently high fixed \(j\) and align the lengths down to \(j\), with \(d_j\) sites per physical length unit. Use (1126) there, and (1052) at lines 17261–17267 for the original bare slices. Use the ordered-limit convention at lines 18024–18026.

**PROVED.** For large \(P\) with \(P d_j=n\) integral take \(s_i=P+i/d_j\), \(0\le i\le n\). At the \(n-1\) interior indices the time period is \(t_i=s_i-1/d_j\). Use two level-\(j\) bands of half-width \(A_j\log P\) around bare slices as close as available to opposite times, with \(A_j\) a sufficiently large fixed constant. Under the original tuning in the cited convention, let
\[
      a_i=\sup_{\nu,\mu}\mathcal A(\mathcal L(B_i,B'_i),\nu\otimes\mu),
      \qquad \mathcal A(P_1,P_2)=\int\sqrt{dP_1\,dP_2}
\]
at finite refinement. The factors \(\nu,\mu\) are arbitrary probabilities on the respective band readings. For the conclusion (438) on the matched representative it suffices that, at one sufficiently large **fixed** \(P\),
\[
            \liminf\ \frac1{n-1}\sum_{i=1}^{n-1}(1-a_i^2)
                                       \le\epsilon_0              \tag{508}
\]
for sufficiently small absolute \(\epsilon_0>0\). The lower limit here is along the choices giving that representative, with the scalar heat readings converging. One can equally use the corresponding iterated lower limits if the scalar readings have the indicated iterated limits. Mean TV to products at most \(\epsilon_0/2\) suffices, in particular to the product of the true marginals.

**Proof.** Each slice is covered by \(O(P^3)\) cells, including restoration margins. Apply (1126) with radius half the band width, first with both bands and the other bare slice given and then with just both bands given, for the two respective slices. As in the cited Corollary 462, integrating the two separate recovery kernels against the true pair law of the bands gives a probability within TV \(\delta\le C P^3 e^{-c d_j^{\delta'} A_j\log P}\) of the true pair of bare slices, where the exponent on \(d_j\) signifies the fixed positive exponent of (1126). In particular we can arrange \(\delta\le P^{-4}\). The opposing slice and band are far enough for the application, and exact bisection is unnecessary.

Affinity increases weakly under a kernel, by conditional Cauchy–Schwarz. On a product comparison probability the two separate kernels give a product. Changing the recovered law to the true law costs at most \(\sqrt{2\delta}\) in affinity since squared distance of square roots is at most twice TV. Thus by (1052)
\[
            a_i\ \le\ M_{\rm bare}(t_i;s_i^3)^{-1/2}+\sqrt{2\delta}.
\]
Squaring with both affinities bounded by one gives \(1-M_{\rm bare}^{-1}\le 1-a_i^2+2\sqrt{2\delta}\). The scalar list on the left has the required limits for this fixed finite set of lengths. Apply (505) with \(h=\log 2\) and a fixed \(B\), and (439). The TV version follows from \(1-\mathcal A\le d_{\rm TV}\). \(\square\)

**ARGUED (scope).** In (508) all boxes differ from cubes by just one spacing at the fixed observation level. The count of measured bonds in each box is \(O_j(P^3\log P)\). This is a reduction in the required accuracy compared with asking for a vanishing error on these data. It uses a list of sizes and a small constant threshold. The long-distance estimate for the discarded fields does not give (508) for the observed fields.


## 167. A sharp coefficient in the momentum estimate

**PROVED in §§167–173, conditional on the indicated matched Wilson inputs.** Use a spatial section \(T,b,c\). Let \(k\) be the exact integer momentum in the \(T\) direction, \(E\) an excitation energy occurring at this \(k\), and set
\[
      \kappa(t)=tbc[p_3(t,b,c)-p_2(b,c)],\qquad P_T=2\pi k/T.
\]
For every \(\epsilon>0\) there are \(C_\epsilon<\infty,\ 0<\delta_\epsilon<1\) such that at all sufficiently large lengths,
\[
         \boxed{\quad E-\kappa(T)\ \ge\
              (1-\epsilon)|P_T|-C_\epsilon\kappa(\delta_\epsilon T).
                \quad}                                            \tag{509}
\]
The constants in (509) work at arbitrary aspect ratios of \(T,b,c\) above the threshold. The proof will give the coefficient one as a limit, with no uniform bound on the error constant as \(\epsilon\downarrow0\). This improves the unspecified fixed multiple of energy in (1889) in the unrefereed source. It does not turn the momentum *component* into a vector norm.

**CITED (unrefereed).** In addition to §1 use the matched choices of src/build.md lines 17285–17329, 17756–17774 and 18024–18026 for (1054), (1082) and the real grid identities, including the diagonal frame. Use the estimates and determinants of that file at lines 28917–29023, 29203–29269, 29363–29474, especially (1840)–(1848), Lemmas 877, 878, 883–885. I use the real statements including the auxiliary-kernel estimates, unwrapped exponents and continuity of their residue groups. I give the extension needed for the angular argument below. The comparison result (1889) is at lines 29551–29563. All subtractions in §§167–173 are by the four-volume bulk and then \(p_2(b,c)\) times physical four-volume in the log, as at line 29365. Write \(Z^a\) and \(Z^\circ\) for the resulting masses in the axial and diagonal frames, respectively. Keep \(b,c\) fixed while making analytic continuations. They will be allowed to vary in the estimates.

**ARGUED (mechanism).** A complex angle of the compact period will run over the whole horizontal direction of a cylinder. The spectra themselves can be multivalued, with no control of gaps between successive energies. Rationally twisted closing periods allow the spectral equations to pass from one coordinate frame to another. Bounds in two frames control complementary linear combinations of the real and imaginary parts of an exponent. The part proportional to the momentum gives opposite signs at large positive and negative imaginary angles. Sending the boundary with the unfavorable sign much farther away gives the coefficient in (509).


## 168. A two-parameter determinant in either frame

**PROVED (period data).** Take a positively oriented frame with integer vectors \(e,f\) of equal length \(\ell=1\) or \(\sqrt2\), making angle \(\gamma\in(\pi/4)\mathbb Z\) from the first original axis to \(e\). The coordinate plane has area multiplier \(\ell^2\). All frames of each type are related by symmetries of the Wilson action, allowing the sign convention for the diagonal tangent to be changed by reflection. For real \(t,x>0\) use
\[
         A=t e+x f,\qquad B=x f,\qquad
         C=M B+\alpha A,\quad 0<M\in\mathbb Q,\ \alpha\in\mathbb Q.
\]
Let \(P_n(t,x;M,\alpha)\) be the mass for periods \(A,nC\) in this plane with the indicated pure spectators. If \(n\alpha\equiv h/q\bmod 1\) in lowest terms and \(v h\equiv1\bmod q\), these periods can be written as
\[
     \text{time }t/q,\qquad \text{tangent length }q n M x,
                 \qquad\text{fraction } v/q+1/(q^2 n M).          \tag{510}
\]
Take \(v=0\) for \(q=1\). Indeed, subtract integral multiples of \(A\) to reduce \(n\alpha\), then subtract \((vh-1)/q\) times \(A\) from \(v\) times this new second period to make the first vector. The pure tangent period is \(q\) times the reduced second vector minus \(h A\). This change of basis is unimodular. Another description uses \(C=-M t e+(M+\alpha)A\). Thus, exchanging axes, there is a reading with time \(x/q'\) and tangent length \(q'nMt\), with \(q'\) the denominator of \(n(M+\alpha)\) and again a fixed rational fraction, independent of \(t,x\). These statements pass from the original meshes by taking all the finitely required divisibilities before the limit. Both use precisely the area \(\ell^2 n M t x\). In particular there is no change of coupling.

**PROVED (joint continuation and growth).** The \(P_n\) extend holomorphically to
\[
     {\cal W}=\{(t,x):|\arg t|+|\arg x|<\pi/2\}.
\]
For each fixed \(M,\alpha\), on compact subsets \(|P_n|\le e^{C n}\). In the special case \(M\) integral, \(M\ge1,\ \alpha=0\), for any \(h_0>Q\) they satisfy
\[
 \log^+ |P_n(t,x;M,0)|
      \le C_{h_0,b,c,\eta}+
               C n M\,\kappa(h_0)(\Re t+\Re x)                    \tag{511}
\]
if \(|\arg(t-h_0)|+|\arg(x-h_0)|\le\pi/2-\eta,\ \eta>0\). The linear coefficient \(C\) is absolute.

**Proof.** At real \(x\), take complex \(t\) in (510). The shifted trace is bounded in modulus by the straight trace at the real part of that time, by the real energy list and unitary phases. Use the exchanged formula with \(t\) real and complex \(x\). On real lengths \(u,v\ge l>0\) the two straight log masses are bounded above by
\[
                    C_{l,b,c}+C(u+v)\kappa(l) .
\]
This is (1876) and the diagonal comparison following it, src/build.md lines 29392–29403, including the extension for fixed small \(l\). Here the argument giving (1876) applies to the two-open subtraction, including the factor two in diagonal area. In the integral case the denominators in both readings are one. Normalize by \(\exp[-C n M\,\kappa(h_0)(t+x)]\) on the two half-planes beyond \(h_0\), with real other variable there. The two bounds then have a common constant independent of \(n,M\). Apply the Fourier argument for (1011), src/build.md lines 16662–16672, to these bounded separate continuations. It applies to complex-valued functions by exactly the displayed Fourier estimate there. This proves (511). For fixed rational data the denominators divide two fixed integers. For any \(h_0>0\), take \(l\) small enough to accommodate the two time divisors and the factors \(q n M,q' n M\) at real lengths above \(h_0\). Use an exponential with coefficient \(C_{l,M,\alpha} n\,\kappa(l)\). This proves the compact bounds and continuation by sending \(h_0\) to zero and using uniqueness. \(\square\)

Put
\[
 \mathcal D_{M,\alpha}(w;t,x)
      =\exp\left[-\sum_{n\ge1}\frac{w^n}{n}P_n(t,x;M,\alpha)\right] . \tag{512}
\]
The right side defines a germ at zero, with a locally uniform positive radius. The needed assertion is entireness in \(w\) for all rational \(M\) sufficiently large and all rational \(\alpha\). In particular the threshold on \(M\) will not increase with the denominator of \(\alpha\).


## 169. The twisted steps give entire determinants

**PROVED.** For each fixed pair of spectators there is \(M_0\ge1\) such that for rational \(M\ge M_0,\alpha\in\mathbb Q\), (512) is entire in \(w\), jointly holomorphic on \(\mathbb C\times{\cal W}\).

**Proof, real starting square.** It suffices first to have superexponential coefficient decay on a small closed square with real \(t,x\) near a common sufficiently large positive value. The diagonal case is Lemma 884, using the sign reversal of the tangent coordinate to go from displacement \(-s\) to \(x\) and taking \(r=t,\ s=x\). Indeed for \(\alpha=h/p\), the repeated twisted determinant is a product over the \(p\) projected determinants with their arguments rotated, by the power sums, as in src/build.md lines 29454–29456. The estimate only has to hold for each fixed \(p\). A finite product preserves uniform entireness on this square by the circle coefficient bound.

Here are details for the axial version to specify the change needed in Theorem 870. Use its kernel at step \(L=M x\), with the sloping coordinate \(y-x s/t\), where \(s,y\) are the two axial coordinates. Take \(M_0\) large enough that all strip, chart and packing clearances there hold, including \(L\) much larger than the largest \(x\) on the square. Round so \(A/p\) and the long step are lattice vectors. Translation by \(A/p\) preserves the strip coordinate. The kernel with second argument translated by \(\alpha A\) has cyclic integrals \(P_n\), by gluing with that translation, with the sign chosen to produce \(nC\). Its coefficient integral is (1848). Use the matrix estimate (1838) and (1840) of the source for these translated arguments. The only extra requirement in that proof is the bound \(C_p^n\) of (1841) for a cycle with translated identifications, uniform as its tolerance tends to zero.

For this use the small-patch version of the source estimates, including the details on the axial comparison cube in src/build.md lines 36993–36999, and the translation prescription at lines 29439–29444. Explicitly, in each cycle push the translations to its closing by pure changes of integration variables. An insertion in (1843) in an intermediate piece is then a translated test function with its translated chart and the same small reference mean. It need not commute with the translation. Read the resulting closing by (510); the normal period is at least \((\min t)/p\). At fixed \(p\) take the comparison side \(q_0>0\) in line 36999 sufficiently small for all these normal periods and the spectator lengths. Use patches of radius \(<q_0/64\). This only increases the required starting level and the fixed bound on the number of chunks per level in each piece. Retain a fixed fraction of the selected weights \(b_i^3\) in a half-period with clearance by averaging its origin. Translation of a lift by periods changes the sloping coordinate by multiples of \(nL\). Hence the selected midpoints from distinct pieces stay far apart on removing the closing shift. Their original separations modulo \(nL\) were at least \(L\) up to fixed patch margins, and the correction from the spread within one normal period is at most \(x\). The new tangent circumference \(qnL\) is a multiple of \(nL\). Cauchy–Schwarz and dropping reflected tests give precisely the straight comparison of line 28982. The weighted estimate (1844) on this straight torus uses the comparison cube of side \(q_0\) as in line 36999, so (1845) holds with some positive exponent depending on \(p\). The unmarked factor is at most \(C_p^n\) by the fixed-positive-time bounds, including the common volume scalar. The sum at lines 28984–28989 now gives the required bound independent of the tolerance by choosing the starting level sufficiently large. The \(p\)-dependent smaller patches do not increase the needed separation of the long strips.

Thus for either frame one has the real estimate (1847) for each such twisted determinant. In particular in the axial proof the degree-\(m\) coefficient is bounded by
\([e C_p(H/m+4\tau)]^m\) for any fixed small tolerance \(\tau>0\), with \(H\) allowed to depend on \(\tau,p\), exactly as at lines 29010–29021. Take the mesh limits at fixed \(m\) by (510), then \(m\to\infty\), then \(\tau\downarrow0\).

**Proof, continuation.** Every Taylor coefficient of (512) is holomorphic on \({\cal W}\), and on each compact set bounded by \(e^{C(m+1)}\) at order \(m\) by the germ bound. Propagate the superexponential decay from the square first in one variable, with the other real, then in the other, using small half-disks on both sides of inner intervals. This works by the subharmonic estimate for the log modulus with boundary bound \(-A m\) on a fixed inner part of the diameter, \(A>0\) arbitrary for sufficiently large \(m\), and \(C(m+1)\) on the remaining boundary. It gives superexponential decay on an open bidisk. Propagate by intersecting balls with closure in the connected domain \({\cal W}\), using three circles on the complex lines through each center. Finite coverings give locally uniform superexponential decay. This proves the assertion. \(\square\)

**PROVED (reducing a step from all large multiples).** At a point of this domain, let \(\Lambda\ne0\). If
\[
       \mathcal D_{lM,l\alpha}(\Lambda^{-l};t,x)=0
                                 \quad\text{for all large integers }l,
\]
then \(\mathcal D_{M,\alpha}(\Lambda^{-1};t,x)=0\), provided \(M\ge M_0\). Indeed
\[
     \prod_{\omega^l=1}\mathcal D_{M,\alpha}(\omega w;t,x)
                        =\mathcal D_{lM,l\alpha}(w^l;t,x)          \tag{513}
\]
by the germs, and then by entireness. There are only finitely many zeros on the relevant circle, since the determinant is one at zero. Of their ratios to \(\Lambda^{-1}\), only roots of unity can contribute. Taking \(l\) congruent to one modulo all their orders proves the claim.


## 170. Gluing on the angular cylinder

**PROVED.** Suppose \(k\ne0\). Put \(K=2\pi |k|\) and take the sign of the compact character to be \(-|k|\), available by reflection. Introduce a complex angle \(\phi\) and a complex unknown \(d\). In the strip
\[
       0<\Re(\phi-\gamma)<\pi/2
\]
use the frame of angle \(\gamma\) of §168. Set \(\theta=\phi-\gamma,\ u=\Re\theta,\ v=\Im\theta\) and
\[
 \begin{split}
     t&=(T/\ell)\cos\theta,\qquad x=(T/\ell)\sin\theta,\\
     U_\gamma(\phi,d)&=-iK\sin^2\theta-d\sin\theta\cos\theta .
 \end{split}                                                       \tag{514}
\]
Here \((t,x)\in{\cal W}\), since the real parts are positive and the two absolute tangents of the arguments have product \(\tanh^2 v<1\). The physical period \(A\) in the original coordinates is \(T(\cos\phi,\sin\phi)\). The covector taking value \(-iK\) on \(A\) and value \(-d\) on \(T(-\sin\phi,\cos\phi)\) takes value \(U_\gamma\) on \(B\). Impose, for all rational \(M\ge M_0,\alpha\in\mathbb Q\), the equations
\[
    \mathcal D_{M,\alpha}
       \big(\exp[-M U_\gamma(\phi,d)+iK\alpha];t,x\big)=0 .        \tag{515}
\]
Use a common threshold for the frames. Only persistent common roots will be used, meaning points approached by common roots over different angles tending to the given angle. The choice of \(\gamma\) does not affect these roots on overlaps, and their set is periodic in \(\Re\phi\) of period \(2\pi\).

**Proof, local structure.** Each equation is holomorphic, and even one equation has discrete roots in \(d\) over each angle. Indeed \(\sin\theta\cos\theta\ne0\), the exponential ranges over the punctured plane and the determinant equals one at zero. On any compact angular subdomain
\[
                      \Re U_\gamma\le L                           \tag{516}
\]
for some finite \(L\), by the zero-free germ of one fixed integer step with zero twist. Consequently \((L+1-U_\gamma)^{-1}\) is bounded by one in modulus on the common roots, tending uniformly to zero when \(|d|\to\infty\).

Near any root of the fixed equation, over a sufficiently small punctured disk of angles the distinct nearby roots come in finitely many analytic branches, possibly permuted on circuits. To recall the argument of src/build.md lines 29537–29549, enclose the root by a separating circle, form the polynomial of the roots inside by contour integrals of powers, and use the rank of the power-sum matrix to fix the number of distinct roots off the center. A maximal nonzero minor has isolated zeros, and factoring the matrix by a Vandermonde matrix gives exactly this rank. Separating the distinct roots locally and taking the divided first power sum gives holomorphic branches. After a substitution \(\phi-\phi_0=z^l\) for a common multiple of the permutation lengths, the branches are bounded at zero and extend there. In such a parametrization either all equations hold identically or a failed identity precludes any sequence of common roots on that branch converging to zero. This proves that the persistent set consists locally of the arcs on which all equations hold identically, including their centers. In particular each such arc projects onto a neighborhood.

**Proof, real comparison.** At a real angle in the overlap with rational slope in the original coordinates, write \(B'\) for the vector \(B\) of the other chart. Then
\[
          B'=\beta B+\sigma A,\qquad
                  \beta>0,\quad \beta,\sigma\in\mathbb Q .
\]
Indeed the frame vectors are integral and all components of \(A\) and the two \(B\)'s are rational multiples of one common positive length. The two determinants of pairs \((A,B),(A,B')\) are positive. Thus periods with \(M',\alpha'\) in the second chart have \(M=\beta M',\ \alpha=\alpha'+\sigma M'\) in the first. Their masses agree for all powers by the original grid identity, using common subdivisions of the shared length, also for the diagonal frame of index two. This identity at a rational shape only needs approximating the common length by lattice multiples having the finitely required divisibilities at each power. Both mass subtractions agree. Also \(U_{\gamma'}=\beta U_\gamma-iK\sigma\). Hence (515) implies all equations in the new chart with \(M'\) sufficiently large. For any of its remaining steps use all large integer multiples and (513). The reverse inclusion is identical upon exchanging charts. Rational slopes here form a dense set on every real overlap.

**Proof, propagation to complex overlaps.** Fix one equation of the second chart. On each arc of the first, call the arc bad if the second equation fails to be an identity. This is a property of the analytic germ, continuing across a local branch covering, even if the equation happens to vanish at one point of that germ. There are no such arcs over the real interval. In fact over dense real slopes all persistent roots satisfy the second equation, and on each covering parameter disk one can take points over those slopes tending to its center.

On a connected relatively compact open rectangle of the overlap meeting the real interval use (516) on its closure. For each \(N>0\) consider
\[
       \max\left(-N,\
             \sup_{\rm bad\ arcs}\log |(L+1-U_\gamma)^{-1}|\right).
\]
The supremum over the empty set is \(-\infty\). Only a bounded set of \(d\)'s matters because of the decay at infinity. This function is subharmonic. Locally it is a maximum of a finite collection of harmonic functions and the floor, away from the branch points. At a branch point it has the continuous limiting value by the local coverings and the inclusion of exactly the bad arcs, giving the subharmonic extension. One can always bound the relevant \(d\)'s strictly inside a separating circle near any angle. On the real interval the function is \(-N\), elsewhere at most zero. The upper and lower half-rectangle comparisons with a negative boundary function on an interior subinterval of that real segment give an upper bound \(-c N\) at every fixed nonreal interior point, \(c>0\). For instance use the harmonic extension of a continuous bump on that segment vanishing near its endpoints. Letting \(N\to\infty\) rules out every bad arc. Rectangles of this type cover the overlap. Apply this proof to each equation and then in reverse. Periodicity follows from (514)–(515) with \(\gamma\) also increased by \(2\pi\). \(\square\)


## 171. The prescribed level is a persistent root

**PROVED.** At \(\phi=0\) one of the persistent roots is
\[
                         d_0=T(E-\kappa(T)).                      \tag{517}
\]

**Proof.** Use the chart \(\gamma=-\pi/4\), so \(e=(1,-1), f=(1,1)\), \(t=x=T/2\), \(A=(T,0)\) and \(B=(T/2,T/2)\). Thus per unit step in the \(f\) coordinate the unwrapped exponent of the chosen occurrence is
\[
                      \lambda_0=\kappa(T)-E-iK/T .
\]
Indeed a step of length \(L\) gives ordinary time \(L\) and translation by \(+L\) on the compact axis. This is (1864) in the reflected frame, with the character convention of §170. It gives \(x\lambda_0=U_\gamma(0,d_0)\).

By Lemmas 878 and 884 and the last assertion about the labels in Lemma 885 of the source (lines 29242–29269, 29431–29435, 29454–29474), the real nearby unwrapped exponents in this frame form continuous finite groups at separating real-part cutoffs. At the displayed exponent every coincident occurrence has the same compact integer character, by its imaginary part. Thus for each fixed \(p\) all members of the nearby group converging to this exponent have residue \(-|k|\bmod p\), once sufficiently near. In using the diagonal convention \(A=(r,-s)\) of those lemmas one can reflect an original axis to obtain the present frame and, if the sign of the long translation reverses the compact orientation, take the reflected momentum. Equivalently the sign is fixed directly by the period \(L f+\alpha A\) above, with ordinary displacement \(L+\alpha T\). Changing the threshold \(M_0\) upwards for this near-axis application is harmless. The threshold is for long pieces on a compact size neighborhood and is independent of the fixed twist denominator, as in Lemma 884 and the small-patch proof at lines 29441–29452.

Take real \(\phi_j\to0,\ \phi_j\ne0\), and choose an unwrapped exponent \(\lambda_j\to\lambda_0\) in this group. Set \(U_\gamma(\phi_j,d_j)=x(\phi_j)\lambda_j\), determining \(d_j\to d_0\). For each fixed pair \(M,\alpha\) of (515) its equation holds eventually by the repeated twisted piece formula of Lemma 884, with \(p\) the denominator of \(\alpha\). No uniform neighborhood in \(p\) is needed. Use the finite local parametrizations at \((0,d_0)\) from one untwisted equation as in §170, passing to one branch and subsequence. Every individual equation holds infinitely often on it, hence identically. This proves persistence. \(\square\)


## 172. Bounds independent of the choice of sheet

**PROVED.** Fix \(0<\sigma<\pi/16\) and \(V>1\). There are absolute \(C\) and positive constants \(C_{\sigma,V},\delta_{\sigma,V}\) such that for every persistent root with \(|\Im\phi|\le V\), for sufficiently large \(T,b,c\),
\[
          \Re d+C\sigma|\Im d|
            \ \ge\ K\tanh(2\Im\phi)-L_1,\quad
                L_1=C_{\sigma,V}T\kappa(\delta_{\sigma,V}T).       \tag{518}
\]
The coefficient of \(K\) in this inequality is exact.

**Proof.** In a chart with \(\sigma\le u\le\pi/2-\sigma\) and \(|v|\le V\), the normalized pairs \((t/T,x/T)\) lie in a fixed compact subset of \({\cal W}\), by (514). Thus one can choose \(h_0=\delta_{\sigma,V}T>Q\), with \(\delta_{\sigma,V}\) small, and a common angular margin in (511). For one integral \(M\ge M_0\) use the zero-free exponential germ in (512) with (511). The term independent of \(n\) does not affect its radius of convergence. This gives
\[
               \Re U_\gamma\le C_V T\kappa(\delta_{\sigma,V}T).
\]
The factor \(M\) cancels exactly. By expanding the sine and cosine in (514), this reads
\[
  \Re d-\cot(2u)\tanh(2v)\Im d
      \ \ge\ K\tanh(2v)
       -\frac{2 C_V T\kappa(\delta_{\sigma,V}T)}
                    {\sin(2u)\cosh(2v)}.                          \tag{519}
\]
For every angle take the chart with \(u\) closest to \(\pi/4\), so that \(\pi/8\le u\le3\pi/8\). If \(|u-\pi/4|<\sigma\), its cotangent coefficient is bounded by \(C\sigma\). Otherwise take the second chart with angle coordinate \(u+\pi/4\) for \(u<\pi/4\) and \(u-\pi/4\) for \(u>\pi/4\). It is in the retained range. The two cotangents have opposite signs. By §170 the *same* \(d\) obeys the two inequalities, so a convex combination gives (518). \(\square\)


## 173. Moving the two angle boundaries independently

**PROVED (completion of (509)).** Take \(V_+>1,\ V_->V_+\) fixed, and use (518) with \(V=V_-\). Set \(A_*=2(K+L_1)\). Then every relevant \(d\) satisfies throughout the closed horizontal cylinder \(-V_-\le v\le V_+\)
\[
       |A_*+d|\ \ge\
       \frac{A_*+K\tanh(2v)-L_1}{\sqrt{1+C^2\sigma^2}}>0 .         \tag{520}
\]
Indeed bound \(\Re(A_*+d)+C\sigma|\Im d|\) above by Cauchy–Schwarz. The infimum of \(\log|A_*+d|\) on the persistent roots, capped above by a sufficiently large constant, is superharmonic. As in §170 only bounded \(d\)'s matter after capping, and the assertion follows by the local covering argument now using a minimum. Take the constant higher than the two boundary lower bounds. By periodicity and comparison on the cylinder this function is bounded below by the linear interpolation in \(v\) of the logs of the two right sides of (520) at the ends. In particular, with \(\rho=V_-/(V_-+V_+)\), (517) gives
\[
    A_*+d_0\ \ge\
       \frac{(A_*+K\tanh(2V_+)-L_1)^\rho
              (A_*-K-L_1)^{1-\rho}}{\sqrt{1+C^2\sigma^2}} .        \tag{521}
\]
Here \(d_0\) is real and \(A_*+d_0>0\) by (518). The ratio of the larger to the smaller base on the right is at most three. Thus
\[
         d_0\ge \lambda K\tanh(2V_+)
                    -(1-\lambda)A_*-\lambda L_1,\qquad
            \lambda=3^{-(1-\rho)}/\sqrt{1+C^2\sigma^2}.
\]
Take \(\sigma\) small, \(V_+\) large and \(V_-/V_+\) large to obtain \(d_0\ge(1-\epsilon)K-2L_1\). For \(k=0\) use \(E\ge0\) and monotonicity of \(\kappa\), enlarging constants if necessary. Divide by \(T\) to obtain (509). \(\square\)

**CHECKED by the row 2470 author (two signs and the effect of the cutoff).** In \(U_\gamma\) the term \(-iK\sin^2\theta\) contributes **positive** \((K/2)\sin(2u)\sinh(2v)\) to its real part. The desired lower bound therefore comes from the upper edge. The long excursion to the lower edge is taken at fixed \(\epsilon\), before requiring \(\delta_{\sigma,V}T>Q\). In particular the proof does not send that edge to infinity at fixed \(T\) with a uniform pressure bound. No numerical spectrum or finite determinant calculation is used.


## 174. From one component to a vector

**PROVED in §§174–182, under the matched inputs of §167.** Use the four-volume subtraction alone, so a level on the ordinary section has signed energy
\[
                   {\cal E}= E-L_1L_2L_3\,p_3(\mathbf L).
\]
Let \(\mathbf P=(2\pi k_j/L_j)_{j=1}^3,\ S=\min_j L_j\), and \(p(l)=p_4(l,l,l,l)\). Then for every \(\epsilon>0\) there are \(C_\epsilon<\infty,\ 0<\delta_\epsilon<1\) such that
\[
     \boxed{\qquad {\cal E}\ \ge\
        (1-\epsilon)|\mathbf P|-
                       C_\epsilon L_1L_2L_3\,p(\delta_\epsilon S).
                     \qquad}                                      \tag{522}
\]
The norm is Euclidean. This applies also with any subset of the components. In particular the loss in energy on an ordinary cube of side \(S\) is \(O_\epsilon(S)\) for large \(S\), by (1692) at src/build.md lines 26702–26717. If \(G(\log(\delta_\epsilon S))\) is bounded, the loss is \(O_\epsilon(1/S)\). The form with \(p\) will matter in low-pressure limits.

**ARGUED (strategy).** To add one more component I vary a spatial period and its displacement along the other axes together. The selected momentum in the new direction then varies as a hyperbolic sine. A tube of complex displacements supplied by the previous number of components gives a whole open strip of complex rapidities. Large *real* rapidities probe a single component almost parallel to the whole selected vector. A comparison in a strip cut along two real rays will recover the hyperbolic cosine. Here “rapidity” is a parametrization of a change of the spatial torus. This uses no identification of the finite-volume state space with an infinite-space Lorentz representation.

**PROVED (more precise induction statement).** Use, as auxiliary spatial lattices, \(\operatorname{diag}(L_1,L_2,L_3)D\mathbb Z^3\) with a fixed nonsingular rational matrix \(D\). Use Cartesian momenta, pairing with a lattice vector to give a multiple of \(2\pi\). In the general statement (522) the constants may depend on \(D\), and the signed energy is defined by the transfer with subtraction of the **actual** four-volume times the same bulk density. In particular no skew ground pressure is used to define the signed energy. The bound holds for all positive lengths. For the one-component estimate with the designated direction listed first there is a useful uniformity. Write the spatial lattice as generated by
\[
            A=T e+w,\quad \Lambda_0,\qquad
            \Lambda_0=\langle (b,\rho c),(0,c)\rangle
                                \text{ in the transverse plane},  \tag{523}
\]
where \(e\) is a coordinate unit vector and \(w\in\mathbb Q\Lambda_0\), \(\rho\in\mathbb Q\). Then
\[
       {\cal E}\ge (1-\epsilon)|P_e|
                      -C_\epsilon Tbc\,p(\delta_\epsilon\min(T,b,c))
                                                                    \tag{524}
\]
with constants independent of \(w\). Every rational lattice above has this description for any chosen pivot, by taking the positive generator of the projection onto that coordinate, then doing the same on the kernel in the two other coordinates. The lengths are the respective original lengths times fixed positive rational factors. Thus (524) suffices for the first step of the induction.

The following details construct all auxiliary lists needed in this proof and give the uniformity in (524).


## 175. Rational period lattices

**CITED (unrefereed).** Use src/build.md lines 17285–17347 on fixed positive lengths, transfer quantization in the two types of frames, and the extraction of finite groups, lines 17353–17391 for the character averaging lemma, and lines 36993–36999 for the small-patch and determinant estimates at arbitrary fixed positive lengths. The uses of rational auxiliary lattices below require only the refining limits along sufficiently divisible choices at each fixed rational specification. I do not assume an analogue of Theorem 517 on those new lattices.

**PROVED (extraction).** In a coordinate system consisting of an axial or a diagonal frame in one plane as in §168 and the two remaining ordinary axes, take a period lattice given by a fixed invertible rational matrix with its rows scaled by four variable positive lengths. One can use a common further extraction for the masses on all such specifications, including changes of basis between them at rationally related shapes. They are continuous on the positive lengths. All mass upper bounds here and below on the real tori refer to the actual lattice integral after volume subtraction.

**Proof.** Take the variable lengths in steps eventually divisible by all fixed integers, for instance rounding to multiples of a factorial increasing sufficiently slowly. For any fixed specification a finite divisibility suffices to put all the periods on the grid. Choose one coordinate as time and write the lattice as a period of positive height, possibly with a closing displacement, and three spatial periods as in the pivot operation above (now with the relevant dimension). The height is a fixed positive rational multiple of its coordinate length. For an ordinary axis, positive transfer applies to this spatial quotient. Its proof factors the one-layer density into the two spatial half-weights and the product of the one-bond kernels with the gauge projection. The argument is unchanged on quotienting by spatial translations since every site, bond and plaquette has exactly its usual neighborhood on fine grids. For a diagonal axis in the first plane, reflection in the height preserves the entire spatial period lattice. The same two-height transfer of (1054) has its positive product of one step with the adjoint step, with the intermediate odd height retained. Indeed the adjacent layers and the half-weights at a cut are identified by that reflection also on the quotient. Translations in the spatial lattice coordinates act unitarily and commute with these transfers. For quantization in a spectator axis, the remaining spatial lattice in the original coordinates is again an ordinary spatial translation quotient. No reflection in one member of a sheared *spatial* pair is needed.

Dropping a closing displacement bounds the absolute mass by the unshifted trace; the time period then remains as a pure period. Repeat on the remaining periods. This gives an upper bound by a rectangular mass in the chosen frame, with lengths fixed rational multiples of the base lengths. The area multiplier of a diagonal frame is included in the volume subtraction and no extra multiplicity is introduced, as in (1054). The bound is locally uniform by Lemma 502 and the straight diagonal bound in Lemma 503. At a fixed spatial section the spectrum is bounded below after subtraction by using a single fixed time. The same trace bound at an earlier time bounds the sum of absolute energies times heat weights at the times of interest. Thus each coordinate length separately has a locally uniform Lipschitz bound on the permitted grids, since its change alters only the corresponding height when read as time. This is the proof of Lemma 504 with the pivot performed in each of the four coordinates. Diagonal compactness gives the extraction, taking a countable set of specifications. The same argument works with the ordered matching limits, retaining the original masses where already prescribed. At shared rational shapes one can approximate all the needed lengths simultaneously with the extra divisibilities. It follows that descriptions of the identical periods agree, including under the change between the two frame types. \(\square\)

**PROVED (spectral lists).** In any of these frames for a spatial lattice and real time, closing by each rational combination of the spatial periods gives a sum of unit-weight energy powers times characters of the rational translations. Ordered exponents at a finite cutoff not attained, together with any fixed residue labels, vary continuously as a multiset on a sufficiently small neighborhood. The full multiset of profinite labels of any separated finite group is constant on a connected region where it stays separated. Here a profinite label gives, for every denominator, the compatible residues defining the character on these translations.

**Proof.** Along the extraction at each shape use spatial grids divisible enough for the countably many fixed denominators successively. Take ordered limits and limits of the residues under the finite commuting translation groups. The earlier-time estimate bounds the high tails uniformly by an exponential in the cutoff. Thus all readings are represented. The representations are unique by extraction of successive exponents using large time and finite Fourier inversion at each denominator, including common multiples for any finite set of denominators. The same compactness and uniqueness, applied to sequences of the limiting lists, give continuity of the separated finite data. On each connected region the discrete data are constant at each denominator. This determines the full multiset by the common-multiple observation. An empty limiting list causes no problem in these assertions. \(\square\)


## 176. Genuine integer characters on the auxiliary spatial sections

**PROVED.** In ordinary quantization all the profinite labels of §175 are integer labels. Equivalently, the rational translation characters come from ordinary real wave vectors dual to the period lattice.

**Proof.** Use (523), with quantization along the remaining ordinary unit axis \(f\). Take a period \(L(e+f)\) and \(L/T=y\) rational positive. On reading ordinary time \(L\) the shift is \(L e\), with rational spatial period coordinates. Write \(\chi_i(y)\) for the character of this shift at each ordered position. As functions on the additive rationals they all have a common integral period \(m\), by \(m w\in\Lambda_0\). Read instead with normal direction \(e-f\) and tangent \(e+f\). Now \(A=(T/2)(e-f)+(T/2)(e+f)+w\). The spatial periods are \(L(e+f)\) and \(\Lambda_0\). The closing fraction in the tangent direction is \(1/(2y)\); there is the extra translation \(w\) on the transverse quotient. This comparison is an exact integral identity for rational \(y\), by §175. There is no assumption about integer labels in the diagonal frame.

Suppose a particular \(\chi_*\) is not of the form \(\exp(2\pi i a y)\) with \(a\) real. Near \(y=m\) truncate the two lists at finite separating cutoffs so that their discarded tails are arbitrarily small, retaining this occurrence. Freeze each weight at \(y=m\), at an arbitrarily small additional cost on a sufficiently small interval. By the separated-group assertion of §175 this gives
\[
    \left|\,\sum_i a_i\chi_i(y)-
          \sum_j d_j \omega_j\psi_j(1/(2y))\,\right|<\eta          \tag{525}
\]
on the rationals there. Here the finite \(a_i,d_j\) are positive heat weights, \(|\omega_j|=1\) from \(w\), and the \(\psi_j\) are additive characters written multiplicatively. Take \(\eta\) less than a quarter of the weight of \(\chi_*\).

Apply Lemma 505 at src/build.md lines 17355–17366, with \(y=m xN/l\), where \(x\) is its factorial-grid variable and \(N\le l\le(1+\delta)N\) uniformly, independently. Choose \(\delta>0\) sufficiently small. Multiply (525) inside the absolute value by \(\overline{\chi_*(y)}\) and average. At fixed \(N\) in the factorial-grid limit, every nonordinary ratio on the left disappears by (1058). Each ordinary ratio has value one at \(m\) and real part at least \(1/2\) nearby, by the choice of \(\delta\) after the finite truncations. Thus the limiting lower real part is at least the weight of the chosen occurrence. Each term in the other list contributes in modulus at most \(C_\delta N^{-1/4}d_j\) in upper limit, by (1059) for \(\overline{\chi_*(m\,\cdot)}\), since \(\psi_j(l/(2m x N))\) is a unit complex number depending on \(x,N,j\) raised to \(l\). Sending \(N\) to infinity contradicts (525). Consequently all \(\chi_i\) have ordinary frequencies, necessarily in \(m^{-1}\mathbb Z\). Perform this argument with each of the three pivots. The three resulting real frequencies give the character of every rational translation by multiplication. The character is trivial on the period lattice, so these frequencies are an ordinary dual vector in cycles, to be multiplied by \(2\pi\) for \(\mathbf P\). \(\square\)

**CHECKED by the row 2470 author (order).** The argument concerns the limiting readings at rational translations. It needs no convergence of arbitrary mesh shifts on the skew sections. In (525) the possible ties have to be frozen in whole groups. Constancy of their individual labels along a selected analytic branch was not assumed.


## 177. Angular continuation with a spatial shear

**PROVED.** Formula (524) holds on the lists of §§175–176.

**Proof, periods and the exponential estimate.** Repeat §§168–170 with the variable frame denoted by \(e_\gamma,f_\gamma\) in the plane of the first direction of (523) and ordinary time. The compact and step data are now
\[
  A^\flat=t e_\gamma+x f_\gamma,\quad A=A^\flat+w,\quad
           B=x f_\gamma,\quad C=M B+\alpha A^\flat .
\]
Use \(\Lambda_0\) of (523) unchanged. In particular the twist in this formula is by the **planar** part. Its rational multiples are torsion translations of the compact quotient. All the powers \(P_n\) are among the rational specifications of §175. Use only the four-bulk subtraction.

In the reading with normal time \(t/q\) the pure spatial long vector in (510) now has a transverse addition \(-q n\alpha w\), by subtracting \(q n\alpha A\) from \(q n C\). This does not affect its projection \(qnMx\). The new shorter normal period also has a transverse shift. For exchanging axes use \(C=-M t e_\gamma+(M+\alpha) A^\flat\). Thus all denominators for the normal heights remain bounded for each fixed pair \(M,\alpha\). The separate half-plane estimates use the spatial quotient at the unchanged real lengths. Drop the normal shift, then the long shift, then the remaining spectator shift. All real upper bounds are now rectangular with projected lengths and identical volume. In particular the constants in the exponential estimate for integral \(M\) and zero twist are independent of \(w,\rho\).

Here the convenient normalization on half-planes beyond \(h_0>0\) for this last estimate is
\[
           \exp[-C nM bc\,p(\min(h_0,b,c))\,t x] .
\]
For one variable real the real part of \(tx\) is the product of the real parts. In the straight axial frame the estimate is by monotonicity of the density. For the diagonal frame take the shorter real planar length \(r\) and round the larger down to a multiple \(j r\), \(j\ge1\), using monotonicity of log mass per volume in the length being rounded. This follows directly from the power trace in that coordinate. At \(r,jr\) use the same basis change and removal of a shift as after (1876), giving ordinary planar lengths \(r,2jr\). Thus the volume factor including the diagonal area suffices in the normalization. For general fixed rational \(M,\alpha\) use a constant and shorter lower cutoff depending on them. The cross proof of §168 now gives continuation to \({\cal W}\), locally bounded by \(e^{C'n}\). With integral \(M\) and zero twist the resulting bound in (516) on each of the retained compact angle ranges of §172 is
\[
               \Re U_\gamma\le
         C_V T^2bc\,p(\delta_{\sigma,V}\min(T,b,c)).               \tag{526}
\]
Indeed \(|tx|\le C_V T^2\), and the cross constant independent of \(n\) again disappears from the convergence radius.

**Proof, entire determinants.** I detail the real starting-square estimates in this geometry. As in §169 the threshold \(M_0\) can use the fixed real neighborhood of \(t=x=T/2\) and all fixed spatial data. Neither the threshold nor any constant in the proof of entireness will occur in (526). Use the charts of src/build.md lines 28926–28966 and 36993–36999. More explicitly, on a lift with frame coordinates \(s,y\) and spectator vector \(z\), take the sloping coordinate \(y-xs/t\) and three circular coordinates \(s\bmod t\) and the two period coordinates of \(z-ws/t\) modulo \(\Lambda_0\), taken modulo one. These have bounded local Lipschitz constants on the fixed real compact range. Cut the three circles at four successive quarter origins as in lines 28954–28960. The lift is unique there by first fixing \(s\), then \(z\), and recovering \(y\) from the sloping coordinate. After scaling the three circle distances to be 1-Lipschitz in the original axes, choose seam collars small relative to their positive circumferences and choose the finer-history margins smaller still. This is the small-width argument of line 36997. In particular the four passages of the frozen-data kernel terminate, since a point near all four sets of seams would have to be near two distinct cuts on the same circle. Every active chart uses just the original local reference and arbitrary fixed small patches. The kernel comparison (1840) therefore holds with (1843), with lifted tests on the middle strip, uniformly for all endpoint data as there. Translation by \(\alpha A^\flat\) preserves the sloping coordinate. Pushing translations to the closing changes the test functions by translations, as in §169.

For clarity, the cyclic estimate with the remaining spatial shear can be made as follows. Fix the denominator \(p_0\) of \(\alpha\). Take patches small compared with \(r=t/q\), \(q\le p_0\), and all fixed compact clearances. Select marks in one half-period in normal time \(r\), retaining a fixed fraction of the sum of their costs in the exponent of (1845). Remove that shift by Cauchy–Schwarz as in (808), dropping reflected copies. The spatial long period still has the transverse addition just computed. Read next along its projected direction \(f_\gamma\), with length \(qnMx\), retaining that addition as a unitary at the closing. The selected tests remain separated in this coordinate by the midpoint argument of §169. Indeed the extra translations on \(\Lambda_0\) do not change the sloping coordinate and lifting to one normal interval costs at most \(x\) in the tangent coordinate. Use disjoint intervals of length \(r\) around the marks and a free interval of length \(2r\), possible for all cycles by increasing \(M_0\) with \(t,x\) on the fixed square. This choice can be made for all \(q\), since the largest needed interval is bounded using \(t\), and the mark supports can be made small for each fixed \(p_0\).

Use the trace norm on the free interval, Hilbert–Schmidt norms on the marked intervals and operator norms on any remaining free pieces. The unitary has norm one and can be placed in a gap. These norms include the volume subtraction per step. The trace bound at length \(2r\) gives the free operator norm price \(e^{C l}\) for a length \(l\) at the fixed parameters. The marked Hilbert–Schmidt square is bounded by the short torus integral with one test, by dropping its reflected copy. The planar lengths there are \(r,2r\), with no long shift. In the diagonal case change basis to the ordinary pair with shift as in src/build.md lines 13257–13273, and remove the shift by Cauchy–Schwarz for the one patch. In either case remove the transverse shear of \(\Lambda_0\) by reading along \(b\) and using the same Cauchy–Schwarz comparison. At each removal the patch fits strictly within a half-period on a lift. The comparison with one test is bounded by the square root of the unmarked straight mass times the square root of the straight mass with the test, dropping the reflected copy. Thus no lower bound for a sheared mass is needed. All unmarked short masses are bounded by Lemma 502 at the fixed minimum lengths. On the resulting completely straight torus, four uses of (997) at src/build.md lines 16469–16497 bound the test expectation by a constant times a positive power of its reference expectation, just as in (1880). The short test slabs and margins may depend on \(p_0\). One can choose the fixed divisibilities in steps throughout, including those for the half-period comparisons.

This gives (1845) with a fixed positive reduced exponent, since there is at most one selected mark per piece and the product of unmarked prices is bounded exponentially in the number of pieces. The remaining expansion and determinant estimate of §169 are unchanged. The estimates give convergence of the real mesh determinants on bounded \(w_{\rm det}\)-disks (using \(w_{\rm det}\) for the argument of (512)) along sufficiently divisible real data tending to points of the starting square. In fact the coefficient estimate at each sufficiently small tolerance gives a uniform geometric tail on a prescribed disk after a sufficiently large degree and sufficiently fine mesh. Each fixed coefficient converges by §175. The continuation proof gives the entire functions used in (515).

**Proof, gluing.** Now take \(K=T|P_e|\). Reverse all spatial momenta if necessary by inversion, so the phase at a displacement of \(T e\) is generated by \(-K\), including in the character on rational multiples. This \(K\) need not be an integer multiple of \(2\pi\). The operation \(B'=\beta B+\sigma A^\flat\) still has rational coefficients at rational planar slopes, changes no transverse period, and matches the arguments in (515) exactly. Hence §§170, 172 and 173 apply with (526), provided the occurrence \(d_0=T{\cal E}\) belongs to the persistent set. This is proved in §178. For \(K=0\) a direct lower bound follows by keeping the occurrence in the unshifted time trace and dropping the two spatial shears in succession in the other readings. At ordinary time \(T\) the resulting log is at most \(T^2bc\,p(\min(T,b,c))\). These facts give (524). \(\square\)


## 178. Following a planar character in the presence of the shear

**PROVED.** For (523) the point \(d_0=T{\cal E}\) is persistent in (515) at \(\phi=0\) with the data of §177.

**Proof.** Again use \(\gamma=-\pi/4\). The limiting reciprocal zeros at \(\phi=0\) for each step are the numbers
\[
      z_i(M,\alpha)=
        \exp\{-M T{\cal E}_i/2+i(M/2+\alpha)T P_{e,i}\} .         \tag{527}
\]
This is the actual spectral trace along ordinary time, with rational displacement along the first spatial coordinate. Formula (527) follows by the absolutely summable product in the determinant germ. Here \(P_{e,i}\) is signed and \(T P_{e,i}=-K\) on the chosen occurrence. Use a base step \((M_b,0)\), \(M_b\) sufficiently large and rational, separating the different planar frequencies among all occurrences at \({\cal E}\) by phase. This is possible since there are finitely many of them and one avoids a finite union of discrete arithmetic progressions. All coincidences at this base reciprocal zero therefore have identical values in (527) for every other step.

I supply a joint-continuity argument for just the two steps needed at a time. Fix any second step \((M,\alpha)\) as in (515). On the real starting square the two lists of nonzero reciprocal zeros can be paired with multiplicities so that
\[
      z_2^l=z_1^r,\qquad lM=r M_b,                               \tag{528}
\]
where \(l,r\) are fixed positive integers with \(l\alpha A^\flat\) a period modulo \(A,\Lambda_0\). Choose them by clearing the rational data, including the coefficients of \(w\) in \(\Lambda_0\). On any finite group cut out by a separating modulus on the first list, the joint list is determined uniquely and continuous locally as a multiset, and at \(\phi=0\) is paired as in (527).

To verify these assertions, at a sufficiently divisible mesh the two strip kernels commute. The ordinary long pieces commute by the semigroup identity of src/build.md lines 29248–29252, valid with the extra spectator periods because all pieces use the same cut coordinates and half-factors at shared boundaries. The twist is by a compact translation preserving the strip, commuting with every piece. The two products in (528) are identical as operators, since the total steps agree and the total twist is a period. Use the finite quadrature in lines 29248–29254 and 29454, with identical choices on all link coordinates, so these identities are exact also for the approximants. Simultaneously triangularize. At the fixed mesh the finitely many determinants in use, including for any finite selection of products, are approximated on arbitrarily large fixed disks. This follows by the continuous kernel integrations and fixed-mesh determinant majorant there. One may enlarge the selection by a diagonal choice. All products with nonnegative powers not both zero are again steps in the range, with the sums of the two multipliers and twists counted with the respective powers.

Pass to the matched limit on the real square by the determinant convergence in §177. At a separating first-list modulus the paired second-list modulus is fixed by (528), and for the product with exponents \(j,k\) the modulus is \(|z_1|^{j+kr/l}\). Thus the two lists can be paired by subsequences in each finite cutoff, using convergence of the finite groups of reciprocal zeros. The sums
\[
                  \sum z_1^j z_2^k \qquad
             (j,k\ge0,\ j+k>0)
\]
on that group are uniquely determined by the product determinants and the corresponding modulus cutoff. Together with the size this determines the finite multiset of pairs. Indeed a polynomial can be made one at any one point and zero at a finite set of other points by a product of affine functions in the appropriate coordinates. This also proves continuity by the same subsequence argument at nearby limiting parameters. At the center (527) realizes every such product, proving the assertions.

Now use the fixed base equation near \(d_0\), and take a local branch of its roots through that point as in §170. On approaching \(\phi=0\) over real angles its reciprocal zero \(z_1\) has a companion \(z_2\) tending to the required value of (527), by the separation of planar frequencies in the choice of base. The expression \(\exp(M U_\gamma-iK\alpha)\) on that branch also has \(l\)-th power \(z_1^r\), since \(l\alpha A^\flat\) is a period and the chosen momentum pairs integrally in cycles with it. The two nonzero \(l\)-th roots must coincide sufficiently near their common limit. This proves the second equation along points of the branch tending to the center, hence identically on the local covering. The base branch works for every second equation, with no uniform radius in their denominators needed for this identity test. This proves persistence and completes (524). \(\square\)


## 179. The tube supplied by the previous number of components

**PROVED.** Suppose (522) on the auxiliary rational lattices is known for any \(m\) selected components, \(m=1\) or \(2\), using constants allowed to depend on the rational matrix. Take a pivot as in (523) and choose \(m\) of the transverse directions. Regard \(T,w\) as variables, keeping \(b,c,\rho\) fixed. Denote by \(f\) the physical time axis, and for \(L>0\) consider the powers with periods
\[
   A=T e+w,\qquad n(L f+\alpha A+\xi),\qquad \Lambda_0,\qquad
          \alpha\in\mathbb Q,\quad \xi\in\mathbb Q\Lambda_0.        \tag{529}
\]
These masses \(P_n\) have continuous extensions to all real \(w\) and holomorphic extensions in \(T\) and the selected coordinates of \(w\) on
\[
              \tau=\Re T>|\Im w|,\qquad
           \Im w=0\text{ in the unselected coordinates}.          \tag{530}
\]
On compact subsets \(|P_n|\le e^{C n}\). For \(\alpha=0,\ \xi=0\), if \(|\Im w|\le(1-\eta)^2\tau,\ 0<\eta<1\), then for \(nL\ge\min(\tau,b,c)\),
\[
         \log^+|P_n|
             \le C_\eta \tau n L b c\,
                       p(\delta_\eta\min(\tau,b,c)),              \tag{531}
\]
with constants allowed to depend on \(\rho\), independent of \(w\).

**Proof.** First use \(w\in\mathbb Q\Lambda_0\). Write \(n\alpha\equiv h/q\bmod 1\), and \(v h\equiv1\bmod q\), with the convention of (510). Reading in direction \(e\), the time becomes \(T/q\). The spatial period besides \(\Lambda_0\) is \(qnL f+qn\xi\). The closing spatial displacement is
\[
                       w/q+v(nL f+n\xi)
\]
by the same change of basis. All are rational specifications for §175. In particular there is a spectral sum for the new spatial lattice **independent of \(T,w\)** when \(L,n\) are fixed. Use that sum to extend the masses. The new rational matrices relative to \(qnL,b,c\) range over a finite set for the given twists, since \(q\) is bounded and \(qn\xi\) can be reduced modulo \(\Lambda_0\). By the induction hypothesis, with \(Q_i\) the vector of the selected transverse momenta on this new spatial section,
\[
        {\cal E}_i\ge(1-\eta)|Q_i|
                  -C_\eta q n L b c\,p(\delta_\eta\min(qnL,b,c)).
\]
Thus when \(|\Im w|\le(1-\eta)^2\tau\), the individual absolute weight is at most
\[
          \exp\{-\eta(\tau/q){\cal E}_i+
             C_\eta \tau nLbc\,p(\delta_\eta\min(qnL,b,c))\}.
\]
All phases of the fixed real part of the displacement have modulus one. The remaining trace is bounded by the rectangular mass at time \(\eta\tau/q\), with lengths \(qnL,b,c\), by removing the shears successively. Density monotonicity gives the asserted bounds. For zero twists \(q=1\) and the new lattice has only the given \(\rho\), proving (531). These estimates with an earlier time give normal convergence at each fixed \(n\), so establish (530) including the continuity for real shifts. \(\square\)

**PROVED (real spectrum under the extension).** For real \(T,w\) there is an ordinary-time spectrum for (529) with integer labels in the period basis \((A,\Lambda_0)\), continuous in separated groups, with the label multiset constant in each such group on a connected neighborhood. The uniform bound (524) holds, with
\[
                T P_e+\mathbf P_{\rm tr}\cdot w=2\pi j
\]
for the first integer \(j\) in the label and \(\mathbf P_{\rm tr}\) the full transverse momentum.

**Proof.** For rational \(w\) relative to \(\Lambda_0\) the assertions have been proved. Approach any real \(w\) by such points. The unshifted trace has a uniform upper bound also at every earlier ordinary time on compact parameter ranges by dropping the spatial shears. Thus the extraction with profinite labels in §175 applies, now with all rational period-basis closings given continuously by (529)–(530). It gives a unique limiting list of exponents with these labels at every real point, continuous in finite separated groups at every fixed denominator. In a sufficiently small connected open neighborhood on which a cutoff separates, the labels of the whole retained group therefore form a constant multiset of profinite labels. It is an integer multiset since it is so at a rational \(w\). This proves the claim, including passage of (524) on separating arbitrarily small groups about a given exponent. In this argument only real continuity of the individual twisted sums in all the real coordinates is needed, even when \(m=1\). \(\square\)


## 180. A single label on a strip

**PROVED.** Fix a level on (523) at \(T_*,w_*\). Use \(S_0=\min(T_*,b,c)\) and let \(p_0\) be its vector of the \(m\) selected transverse momentum components, padded by zero in the others. Suppose \(P=|p_0|>0\). Choose \(\zeta_*\in\mathbb R\) by \(P_{e,*}=P\sinh\zeta_*\). Put
\[
 \begin{split}
             R&=T_*\cosh\zeta_*,\\
          T(\zeta)&=R/\cosh\zeta,\qquad
          w(\zeta)=w_*+(p_0/P)R(\tanh\zeta_*-\tanh\zeta).
 \end{split}                                                       \tag{532}
\]
The masses of (529) are holomorphic throughout \(|\Im\zeta|<\pi/2\). On the real line, at the fixed integer label,
\[
                          P_e(\zeta)=P\sinh\zeta .
\]
Indeed the transverse momentum is fixed by the last two labels on \(\Lambda_0\), and the identity follows by substituting (532) in the first label. For \(z=\Re\zeta,\ y=\Im\zeta\),
\[
           \frac{|\Im w|}{\Re T}=\frac{|\sin y|}{\cosh z}<1 ,
\]
so §179 applies. On every fixed compact rectangle in the strip, when \(|\zeta_*|\) is bounded, \(\Re T\) lies between fixed positive multiples of \(T_*\).

There is a system of holomorphic equations in a complex energy \(H\) on this strip such that the starting level is a persistent root, and:

* At real \(\zeta\) every common root is a real signed energy at that exact label.
* Throughout any fixed closed rectangle in this strip with \(|\zeta_*|\) bounded, every common root satisfies
\[
              \Re H\ \ge -D_*,\qquad
           D_*=C T_*bc\,p(\delta S_0),                             \tag{533}
\]
with constants depending on the rectangle, the bound on \(|\zeta_*|\), and the rational spectator matrix.

**Proof.** Form the determinants (512) with (529) at all \(L>0\) and rational twists. Their coefficients have the germ bounds of §179. On a real interval they are products over ordinary-time energies with bases \(e^{-L{\cal E}_i}\) times the phases, with a common absolute sum bound at fixed step. Thus coefficient estimates \(C^j/j!\) there give entireness by the same subharmonic propagation as in §169. If \(\chi(\alpha,\xi)\) is the character at the required label, impose
\[
      \mathcal D_{L,\alpha,\xi}
                 \big(e^{LH}/\chi(\alpha,\xi);\zeta\big)=0         \tag{534}
\]
at every one of these choices. Even one equation gives discrete roots over each angle. The untwisted equations at real \(\zeta\) force \(H\) to be an actual real energy by varying \(L\) continuously. For a given denominator the individual character substitutions alone might match different occurrences at a multiple energy. To ensure simultaneous matching, include also the following equations. Project the power trace at time \(nL\) onto the required common residue in all three coordinates, by Fourier averaging the closing by **one** rational displacement over the group of that denominator. In (529) use the respective displacement divided by \(n\) for the one-step twist. In the proof of §179 the denominator of the actual closing and the reduced spatial shifts then still run through a finite set. The same exponential bound and entireness apply. Impose the projected determinant zero at \(e^{LH}\) for all denominators and all \(L\). The actual finite group at a real energy must contain the required label by these projections, using common multiples of finitely many distinguishing denominators. On the complex strip (531) for the untwisted determinant gives (533) by the zero-free germ, using the large-\(n\) estimate at fixed \(L\).

To see persistence, take real \(\zeta_j\ne\zeta_*\) tending to \(\zeta_*\). A finite group tending to the initial energy is separated, and its exact label multiset is locally constant as proved in §179. Choose a level of the required label in that group at each nearby real point. These are common roots of all the equations, proving the assertion. This construction avoids any tracking of a real analytic enumeration through crossings. \(\square\)


## 181. The comparison on two real slits

**PROVED.** Fix \(B_0>0\) and \(0<\lambda<1\). There are finite \(B>a>B_0\), \(0<b_0<\pi/2\) such that the following holds. Let \(U\) be nonnegative superharmonic on a neighborhood of the closed rectangle \(|\Re\zeta|\le B,\ |\Im\zeta|\le b_0\), and suppose
\[
      U(z)\ge|\sinh z|\qquad(a\le |z|\le B,\ z\in\mathbb R).
\]
Then
\[
                 U(z)\ge\lambda\cosh z
                                    \qquad(|z|\le B_0,\ z\in\mathbb R).
                                                                    \tag{535}
\]

**Proof.** Choose \(a>B_0\) with \(\lambda_1=\tanh a>\lambda\). In the open strip \(|\Im\zeta|<\pi/2\) cut along the two real rays \(|z|\ge a\), use
\[
       v=\cosh\zeta,\quad f=\sqrt{\cosh^2 a-v^2},\quad
                             g=\Re(v+f)^{3/2}.
\]
Use the square root with positive real part, since \(v\) lies in the right half-plane and real \(v\ge\cosh a\) there occurs only on the cuts. The signs of \(\Im v,\Im f\) are opposite when nonzero. Thus \(\Re(v f)>0\) and \((v+f)^2=\cosh^2 a+2vf\) lies in the right half-plane. Consequently \(|\arg(v+f)|<\pi/4\), so \(g\ge \cos(3\pi/8)|v+f|^{3/2}\), uniformly bounded below by a positive constant. These statements with non-strict bounds extend to both sides of the cuts. At \(\Re\zeta=\pm B\) large, \(|v|\) and \(|f|\) are each comparable to \(e^B\), uniformly in height. The same square identity gives \(g\ge c e^{3B/2}\) there.

Take \(\eta>0\) sufficiently small for \(\lambda_1\Re v-\eta g\) to be at least \(\lambda\cosh z\) on the target real segment. Then take \(B\) large enough to make this harmonic comparison function nonpositive on the vertical edges. Finally take \(b_0\) close enough to \(\pi/2\) to make it nonpositive on the horizontal edges, using \(\Re v=\cosh(\Re\zeta)\cos(\Im\zeta)\). On either side of each slit the comparison is at most \(\lambda_1\cosh z\le|\sinh z|\). The minimum principle on the cut rectangle gives (535). \(\square\)


## 182. Completion of the vector estimate

**PROVED.** Use induction as in §179. Fix the desired small \(\epsilon>0\). The case \(P=0\) follows from (524). If \(|\zeta_*|\) is larger than a sufficiently large fixed \(B_0\), then \(|P_{e,*}|/(P\cosh\zeta_*)=|\tanh\zeta_*|\) is sufficiently close to one to apply (524) alone. Otherwise apply §181 with this \(B_0\) and \(\lambda\) close to one. On a slightly larger closed rectangle of the strip take (533). Increase \(C\) and decrease \(\delta\) there also to have at every common root over the real interval
\[
                 H+D_*\ge (1-\epsilon')P|\sinh z|
\]
by (524) and (532), with \(\epsilon'>0\) small. The constants are uniform since the real \(T\)'s range between fixed multiples of \(T_*\) and (524) is uniform in the shear. The bound on the real interval could not follow just from a cone estimate with constants depending on the denominator of the varying shear.

For a large real \(J\) form on the rectangle
\[
       U_J=\min\left\{J^2,\
          \inf_{\rm persistent}\ J\log|1+(H+D_*)/J|\right\}
\]
with infimum over the empty set \(+\infty\). This is nonnegative by (533), and superharmonic by the local covering argument of §170, using the growth of the log modulus at large \(|H|\) and the cap. On the real interval it dominates \((1-2\epsilon')P|\sinh z|\) for sufficiently large \(J\), by the uniform convergence of \(J\log(1+x/J)\) to \(x\) for bounded nonnegative \(x\), with relative error tending uniformly to zero there. Apply (535) and evaluate at the original occurrence, which is persistent. Sending \(J\to\infty\) gives
\[
              {\cal E}_*+D_*\ \ge\
                        \lambda(1-2\epsilon')P\cosh\zeta_* .
\]
The last hyperbolic expression is exactly the norm of the selected \(m+1\) components before the factor \(\lambda(1-2\epsilon')\). Choose these two factors with product at least \(1-\epsilon\). By (523), all length and volume factors in \(D_*\) convert to the claimed ones with constants depending only on the fixed rational matrix and the tolerance. This proves the induction and (522). \(\square\)

**ARGUED (limits of this conclusion).** The estimate rules out faster asymptotic motion in a large-energy range even for individual levels of tiny thermal probability. It does not bound their number. On an isotropic sequence with no additional pressure information the correction \(O_\epsilon(S)\) can be much larger than a bounded excitation energy. Even a sharp cone without a correction permits low nonzero momenta, and gives no strictly positive lower bound at momentum zero.


## 183. The error can be taken at three compact periods

**PROVED.** Everywhere in (522), (524), (526), (531) and (533) we may use
\[
                      p(l)=p_3(l,l,l).                            \tag{536}
\]
In (524) with pivot \(T\) one can even use \(p_3(\delta_\epsilon T,b,c)\) in place of \(p(\delta_\epsilon\min(T,b,c))\), with the same interpretation of the constants. In particular bounded \(W(\delta_\epsilon S)\) suffices for an \(O_\epsilon(1/S)\) error on a cube. For this claim use fixed positive lengths where the ordinary straight compact estimates hold, in particular sufficiently large lengths in the last application.

**Proof.** In §177 for integral \(M\) normalize by
\[
             \exp[-C nM bc\,p_3(h_0,b,c)\,t x].
\]
In either frame, at real planar lengths \(r,l\ge h_0\), before this normalization the log modulus is at most
\[
        C_{h_0,b,c}+C(r+l)\kappa(h_0)+\ell^2 r l bc\,p_2(b,c),
\]
by dropping the shifts and using §168. Here \(\ell\) denotes the frame-vector length. For any \(h_0>0\) in the small-length version this straight bound also follows by writing the crossed mass at \(r,l\) after the two-open subtraction, bounding \(\kappa(r)\) by \(\kappa(h_0)\) and the residual heat sum by its value at time \(h_0\), and crossing again. Monotonicity of \(\kappa(r)\) follows from the opened log trace, or from its expression as an infinite-length limit of decreasing log excitation sums as in src/build.md lines 26687–26691. For the diagonal frame use the rounding of §177 before this comparison, costing at most a fixed factor on the additive constant. Since \(r+l\le 2rl/h_0\) and \(\kappa(h_0)\le h_0bc\,p_3(h_0,b,c)\), this suffices for the two separate half-planes. The cross proof gives (526) with the stated improvement, since \(h_0=\delta_{\sigma,V}T\) is admissible there. For \(K=0\) one may also keep the occurrence at time going to infinity, dropping the shears in the unshifted mass to get \({\cal E}\ge-Tbc\,p_3(T,b,c)\). This proves the improved (524).

In §179, for (531) as used at large \(n\), the inductive energy error now already has (536). In the remaining straight mass at time \(\eta\tau/q\), open \(qnL\). Its log divided by \(qnL\) has upper limit at most
\[
                       (\eta\tau/q)bc\,p_3(\eta\tau/q,b,c).
\]
Thus the large-\(n\) version of (531), with a limsup after dividing by \(n\), follows at once. This is all that is needed in (533) and the induction. To specify the scope, the pointwise finite-\(n\) version of (531) with (536) can have an additional \(n\)-independent constant at fixed \(\tau,b,c,\eta\), from the residual straight heat sum at length \(\min(\tau,b,c)\). The local exponential growth statement is unchanged. This proves (536) with that convention. \(\square\)


## 184. Sharp upper bound for a tilted trace

**PROVED.** With the momentum along \(y\), or with both components along \(y,c\), put \(V=b y c\) and use velocity \(\omega\) in those components. Write \(M(t;b,y,c;\omega)=\sum e^{-t(E_i-\omega\cdot P_i)}\). Then
\[
 \begin{gathered}
      t\longrightarrow\infty,\quad \min(b,y,c)/t\longrightarrow\infty,\\
   \limsup\frac{t}{V}\log M(t;b,y,c;\omega)
                  \le\frac{\mathfrak a}{1-|\omega|^2}
                            \qquad (|\omega|<1).                   \tag{537}
 \end{gathered}
\]
The upper estimate is locally uniform in velocity. The zero-velocity limit is \(\mathfrak a\). This also applies with \(y\) sent to infinity first. For the two-component form, a real shift vector in the two unchanged spatial axes is used throughout §§87–89. The zero-pressure version of (340) holds with \(p\) the Euclidean norm of the transverse momenta, with coefficient one.

**Proof.** Fix \(0<\epsilon<1-|\omega|\). For a section \(l,y,c\), \(l>v>0\), abbreviate \(m=\min(v,y,c)\). From (522)–(536),
\[
  {\cal E}_i(l)+a l\ge(1-\epsilon)|P_i|,\qquad
       a=C_\epsilon y c\,p_3(\delta_\epsilon m,\delta_\epsilon m,
                                                     \delta_\epsilon m).
\]
Enlarge \(C_\epsilon\) so that \(a l\ge B(l)\) in §87. We can thus use \(d=0,\ C_*=(1-\epsilon)^{-1}\) there, and real or complex displacement on the line in direction \(\omega\). In the second bullet after (337) use rational fractions in both axes tending to the desired real displacement. The modulus bound is the same by (1083) with the denominator in the varying coordinate equal to one. This proves (334) for every fixed real unit direction in the two unchanged axes, and hence with \(P\) replaced by the norm, by taking a direction along the level's momentum. To pass to (340), one only needs vanishing of the rescaled three-compact term in this estimate at every fixed shape used, then \(\epsilon\downarrow0\). The case of the zero label is the ordinary log comparison.

In (342) write the output length as \(b\), the input as \(l\), take \(v=\xi b,\ 0<\xi<1\), and use fixed \(\gamma>1\). Thus
\[
            l=b[\xi+(1-\xi)/\gamma],\qquad
            u=|\omega|/(1-\epsilon),\qquad
            (1-\gamma\sigma)(1-\sigma/\gamma)=u^2,
                             \quad 0<\sigma\le1/\gamma .
\]
For fixed \(\epsilon,\xi,\gamma\), the error after multiplying the log by \(t/V\) is at most \(t^2 a/(yc)=o(1)\), by (1691). The untilted term is bounded above by
\[
           (l/b)\,\sigma t^2\,p_4(\sigma t,l,y,c).
\]
Its limit is \((l/b)\mathfrak a/\sigma\). Indeed \(p_4(\tau,l,y,c)\) lies between \(p_1(\tau)\) and \(p_1(\tau)+C/\min(l,y,c)^2\) when \(\tau\le\min(l,y,c)\) is sufficiently large, by the straight estimate of §90. The spatial subtraction also costs \(o(1)\) at zero velocity. Let \(\xi\downarrow0\), then \(\gamma\to\infty\), then \(\epsilon\downarrow0\). This proves (537), including the assertion for varying velocities tending to any fixed interior value, since \(\sigma\) varies continuously for fixed \(\gamma>1\). \(\square\)

**PROVED (counts).** In (346) on the indicated cubes, and on general boxes as in (537) with \(N=V/t,\ E_*=V/t^2\), one can use \(C_*=1\) and \(|P_i|\) the norm of the two selected components. Cover the unit circle by finitely many directions detecting at least \(1-\eta\) times this norm. Apply (537) and §91 in these directions and let \(\eta\downarrow0\). At \(j>e\) use (522) directly. \(\square\)


## 185. A recurrence property of the angular bounds

**PROVED.** In §§170–173 one can include \(k=0\) in the same equations and the persistence assertion (517). Indeed neither the local coverings nor the inference of the common labels from the imaginary part at the center uses a nonzero value of \(K\). There is a zero-label ground occurrence on the \(T\)-axis. The normalized ground character is the large-time limit of a nonnegative trace at all real fractions by (1082) and the original nonnegative integrals. Its integral is positive by continuity and its value at zero, proving the assertion. This works also for the joint zero label.

Consider any sequence \(T,b,c\to\infty\) with
\[
                          K/(bc)\le C_1 .
\]
For a fixed small \(\sigma\) in §172, on the angular cylinder of height
\[
                      |\Im\phi|\le\tfrac12\log T
\]
every persistent \(D=d/(bc)\) satisfies
\[
                 \Re D+C\sigma|\Im D|\ \ge -C_2                   \tag{538}
\]
with \(C_2\) fixed, allowed to depend on \(\sigma,C_1\). In particular, if on a **fixed straight segment of positive length** in the complex angle plane all these roots obey \(\Re D\ge h\) eventually, then at \(\phi=0\) every bounded sequence of real persistent roots satisfies
\[
                              \liminf D\ge h .                    \tag{539}
\]
One can replace the segment by any of its closed nondegenerate subsegments.

**Proof.** Write \(u,v\) as in (514). To use (511) in the retained angles \(\sigma\le u\le\pi/2-\sigma\), one can take \(h_0=c_\sigma T e^{-|v|}\), with \(c_\sigma>0\) small. In fact \(\Re(t\bar x)=(T/\ell)^2\cos u\sin u\), and the loss on subtracting \(h_0\) from both variables is at most \(h_0(\Re t+\Re x)\le C c_\sigma T^2\). The real parts stay positive and the imaginary parts have opposite signs. This is the required open angle condition, with margin allowed to depend on the point. Since \(h_0>2Q\) eventually, the bound for \(\Re U_\gamma\) divided by \(\sin(2u)\cosh(2v)\) is at most
\[
                   C_\sigma T e^{-|v|}\kappa(h_0)\le C'_\sigma bc
\]
by (1691). In using (511) here the radius of the power germ removes the additive constant regardless of the margin. The same choice of the charts and cancellation as in §172 give (538).

Take \(A\) sufficiently large depending on \(C_2,h,C\sigma\) so that \(|A+D|\ge1\) by (538), and \(A+h>1\). The function
\[
           u_T(\phi)=\min\{\log(A+h),\inf_D\log|A+D|\}
\]
is nonnegative superharmonic by §173. Work on the lift to the angle plane. It is at least \(\log(A+h)\) on the segment. For detail on the comparison, transform the segment by a complex affine function to \([-1,1]\) with new coordinate \(z\). On its complement
\[
                     H(z)=\log|z+\sqrt{z^2-1}|
\]
is positive harmonic, with the branch like \(z\) at infinity. Indeed the two roots of \(w+w^{-1}=2z\) are reciprocal and the one of modulus larger than one is unique there. The function extends by zero on the segment and is \(\log(2|z|)+o(1)\) at infinity. Use a disk \(|z|\le R_T\), with \(R_T\to\infty\) slowly enough to stay in the cylinder lift. Compare with
\(\log(A+h)[1-H(z)/\min_{|z|=R_T} H]\) on the slit disk. At the fixed image of zero this gives (539), since \(A+D>0\) at real \(D\). \(\square\)

**ARGUED (scope).** The growth of the angular domain in both imaginary directions matters here. The comparison only uses a bound on a fixed segment, and is indifferent to the number of sheets or their behavior at distant heights. No uniform nonvanishing radius around the ground state has been postulated.


## 186. Imaginary angular displacements on the axial reading

**PROVED.** Use the notation of §185. Hold \(T,b,c\) fixed and sufficiently large. For real \(v\), put \(\tau=T\cosh v,\ \omega=\tanh v\). In the ordinary reading with time \(\tau\), spatial length \(Y\) along the momentum tilt and spectators \(b,c\), set
\[
 \begin{split}
 Z_Y(\tau,\omega)&=\exp[\tau\kappa(Y)] M(\tau;b,Y,c;\omega),\\
 {\cal P}_{b,c}(\tau,\omega)
             &=\lim_{Y\to\infty}\frac1{Ybc}\log Z_Y(\tau,\omega).
 \end{split}                                                       \tag{540}
\]
Here \(\kappa(Y)\) uses spectators \(b,c\). For \(\tau\) large, \(|\omega|<1\), the limit exists. For all persistent angular roots at \(\phi=iv\),
\[
       \Re D\ \ge\ (K/(bc))\tanh v
                    -\frac{T}{\cosh v}{\cal P}_{b,c}(\tau,\omega).
                                                                    \tag{541}
\]
Reversing the physical tilt has no effect by reflection.

**Proof, axial determinant.** Use the ordinary two-open subtraction, and choose a sufficiently large step \(L\) depending on the lengths. For \(|\Re\phi|<\pi/2\) let \(P_n^a\) be the axial trace at (complex) time \(t=T\cos\phi\), spatial length \(nL\), and displacement \(x=T\sin\phi\) along this long axis. The inequality
\[
                         |\Im x|/\Re t=|\tanh(\Im\phi)|<1
\]
gives holomorphy by (509) or (524), with bounds \(e^{C n}\) on compact subsets. For the fixed positive lengths in the latter version, \(C\) can depend on \(T,b,c,L\) and the compact subset. For example use (524) with the long axis as pivot and reserve a fixed positive fraction of \(\Re t\) in the straight trace. Form (512) with these \(P_n^a\), calling the result \(\mathcal D^a_L\). This determinant is entire in its argument. On a small interval of real angles near zero this is the bound (1847), src/build.md lines 28919–28933, 29010–29023, with \(L\) sufficiently large for the real displacements there. Apply propagation as in §169.

On this strip all persistent roots of §§170–171 obey
\[
     \mathcal D^a_L\big(e^{-L\lambda};\phi\big)=0,\qquad
           \lambda=\frac{-iK\sin\phi-d\cos\phi}{T}.                 \tag{542}
\]
In fact at small positive real \(\phi\) with \(L/x\) rational, \(L/x\ge M_0\), use (515) with \(\gamma=0,\ M=L/x,\ \alpha=0\). Then \(U_0=x\lambda\) and the powers are identical. Such angles are dense in a real subinterval. The propagation of §170 gives (542) on the strip. For clarity, in any relatively compact rectangle in the strip containing this subinterval the supremum over failing germs can be taken with \(\log |A+d|^{-1}\) and a negative floor. A fixed sufficiently large positive \(A\) works by (518) on the rectangle, or just (516) on a finite cover using the nearest charts with positive \(\sin(2u)\). In the latter argument a root close to \(-A\) would have \(\Re U_\gamma\) arbitrarily large. The same half-rectangle or slit comparison excludes the failing germs. Such rectangles exhaust the strip.

**Proof, limit in (540).** Fix \(\tau,\omega\). For a sufficiently large \(L\), the determinant at this tilt is entire, also if \(\tau\sqrt{1-\omega^2}\) is small. Indeed for a fixed real large time \(\tau\) its coefficients continue in the displacement \(x\) throughout \(|\Im x|<\tau\), starting from a real interval about zero by the same argument. The powers at \(x=\pm i\tau\omega\) are positive, \(\ge1\) by the reflected momentum list and the ground occurrence. They grow at most exponentially. The nearest modulus \(r\) of a determinant zero is finite and at most one. Otherwise the logarithmic derivative would give exponentially decreasing powers by Cauchy's estimate. If the distinct zeros there are \(r e^{i\theta_j}\) with multiplicities \(m_j\), then for some \(\rho>r\)
\[
           Z_{nL}(\tau,\omega)=
                r^{-n}\sum_j m_j e^{-in\theta_j}+O(\rho^{-n}).
\]
This follows by factoring out those zeros and applying the same derivative estimate on a slightly larger circle. In each block of as many consecutive integers as there are distinct phases, at least one phase sum has modulus bounded below by a positive constant. The matrix of these evaluations is a fixed invertible Vandermonde applied to a vector with unchanged nonzero norm. Hence along the grid the upper rate per length is \(L^{-1}\log(1/r)\), attained to bounded additive error in the log on a set of bounded gaps.

To pass to all lengths at fixed \(\tau,\omega,b,c\), the log changes by at most a fixed constant on bounded displacements at large \(Y\). Here are details. Along any sorted label trajectory, varying \(Y\) with the integer \(k\) fixed, (1017) gives
\[
  |({E_i}-\kappa(Y)+\kappa(l))'|
               \le (E_i-\kappa(Y)+\kappa(l))/(Y-l)
\]
for fixed large \(l\) and \(Y>2l\), with one-sided derivatives. This follows on each local analytic branch as in §§87–89 at zero transverse momentum weight, now using just the affine correction of (1017). In particular it applies on every fixed label, with the same continuation of finite positions. Also \(|(2\pi k/Y)'|=|2\pi k/Y|/Y\). Apply (509) with \(\epsilon\) small depending on \(\omega\), so that \(|P_Y|\le(E_i+O(1))/(1-\epsilon)\) and \(E_i-\omega P_Y\ge c E_i-C\). Here and below the constants can depend on all fixed parameters. The tilted mean of \(E_i\) is \(O(Y)\). Indeed \(Z_Y\ge1\), and for \(E_i>A Y\) the first moment tail in the unnormalized sum is \(\le C\exp[-c' A Y]M(c';b,Y,c;0)\) for some \(c'>0\). The last log is \(O(Y)\) by the straight trace. Choose \(A\) large. These estimates and the derivative bounds give the asserted bounded change by integration, since the derivative of each exponent in the log sum is \(O((1+E_i)/Y)\). Differentiation or summation of variations on a compact length interval is justified by the same earlier-time bound and the integrated comparison on individual branches, starting at an interior point and using sufficiently short subintervals. This proves existence of (540), with value \((Lbc)^{-1}\log(1/r)\).

Finally at \(\phi=iv\), \(\Re\lambda=(K\sinh v-\Re d\cosh v)/T\). Equation (542) and the radius of the germ imply \(\Re\lambda\le bc\,{\cal P}_{b,c}(\tau,\omega)\). This gives (541). \(\square\)


## 187. Saturation and a component estimate at the pressure scale

**PROVED.** In the iterated opening of (540) there is equality in (537). Namely
\[
 \boxed{\qquad \lim_{\tau\to\infty,\ \min(b,c)/\tau\to\infty}
           \tau {\cal P}_{b,c}(\tau,\omega)
                      =\frac{\mathfrak a}{1-\omega^2}
                      \qquad(-1<\omega<1). \qquad}                \tag{543}
\]
Convergence is locally uniform in \(\omega\). On the section \(T,b,c\), as \(T\to\infty,\ \min(b,c)/T\to\infty\), for every fixed \(M_0'<\infty\),
\[
 \boxed{\qquad E_i\ge |2\pi k_i/T|-o(bc/T)
                     \quad\text{uniformly if }T E_i\le M_0'bc .
                \qquad}                                          \tag{544}
\]
Here \(k_i\) is the compact integer in the \(T\) direction. This time the leading possible \(O(bc/T)\) cost of (509) is absent, even for \(\mathfrak a>0\).

**Proof.** Define
\[
       H_T(v)=\frac{T}{\cosh v}
                           {\cal P}_{b,c}(T\cosh v,\tanh v).
\]
By (537), \(\limsup H_T(v)\le\mathfrak a\), locally uniformly. The \(\kappa(Y)\) term drops out in the \(Y\) limit. Also \(T\kappa(T)/(bc)\to\mathfrak a\), by (1691) applied to the two spectator openings and \(p_2(b,c)\). First take \(K=0\) and the ground occurrence in §185, with \(D_0=-T\kappa(T)/(bc)\). A strict deficit \(H_T\le\mathfrak a-\eta\) on any fixed nondegenerate interval along a subsequence would imply \(\Re D\ge-\mathfrak a+\eta\) on the corresponding imaginary segment by (541). This contradicts (539).

For the claim including single values, the functions \(H_T\) are locally equicontinuous in the indicated limit. Indeed
\[
               (a,q)\ \longmapsto\
                  T{\cal P}_{b,c}(aT,q/a),\qquad a>|q|,
\]
is convex as a limit of scaled log sums of exponentials of affine functions. It is nonnegative and locally uniformly bounded above by (537). Uniform local Lipschitz bounds follow by extending line segments a fixed distance in each direction inside a larger compact set and using the convex slope bounds. Substitute \(a=\cosh v,\ q=\sinh v\) and include the factor \(1/\cosh v\). This proves \(H_T\to\mathfrak a\) locally uniformly, equivalent to (543).

For (544) take any subsequence of the stated occurrences. By (509) and (1691), \(K/(bc)\) is bounded. Extract a limit \(j\) and also a limit of \(D_0=T(E_i-\kappa(T))/(bc)\). On every fixed imaginary segment \(iv,\ v_0\le v\le v_0+1,\ v_0>0\), (541) gives
\[
               \Re D\ge j\tanh v_0-\mathfrak a-o(1).
\]
Apply (539) with any slightly smaller lower bound. Let \(v_0\to\infty\) after the subsequence limit. This gives \(\lim D_0\ge j-\mathfrak a\), proving (544). \(\square\)


## 188. How much entropy must lie at nonzero momentum

**PROVED.** Suppose \(\mathfrak a>0\). Use the limits of §187, \(V=Ybc,\ N=V/T,\ E_*=V/T^2\), and physical momentum \(P_Y\). Then for \(e>0,\ 0\le j<e\),
\[
 \lim_{T\to\infty,\ \min(b,c)/T\to\infty}
      \ \limsup_{Y\to\infty}
        \frac1N\log\#\{E_i\le e E_*,\ P_{Y,i}\ge j E_*\}
       =\sqrt{2\mathfrak a\big(e+\sqrt{e^2-j^2}\big)} .             \tag{545}
\]
Replacing the inner limsup by a liminf gives the same value. This includes one sign of momentum. The proof gives no equality at the exact endpoint \(j=e\).

**Proof.** The upper bound is §184. For \(e',j'\) with \(j<j'<e'<e\), choose \(0<u<1,\ a>0\) from
\[
            j'/e'=\frac{2u}{1+u^2},\qquad
            e'=\frac{\mathfrak a(1+u^2)}{a^2(1-u^2)^2}.
\]
The first right side increases from zero to one. Set \(q=a u\). The limit of \(N^{-1}\log M(aT;b,Y,c;q/a)\) in the stated order is the differentiable function
\[
                  L(a,q)=\frac{\mathfrak a a}{a^2-q^2}
\]
on \(a>|q|\) by (543). Its derivatives are \(-e',j'\) at the chosen pair. Under the corresponding normalized weights, the complement of the \(\eta\)-rectangle in \(E_i/E_*,P_{Y,i}/E_*\) about \((e',j')\) has strictly negative upper log rate for every fixed \(\eta>0\). To see this use shifts \(\pm h\) of one variable at a time in the log sums. For example the energy upper tail costs at most \(L(a-h,q)-L(a,q)-h(e'+\eta)<0\) at small \(h>0\). The other three tails follow by the other signs and derivative. For \(\eta\) sufficiently small the rectangle lies inside the required domain. Undo the weights there to obtain the lower log rate
\[
          L(a,q)+a e'-q j'-(a+|q|)\eta .
\]
At \(\eta=0\) the first three terms give \(2L(a,q)\) by homogeneity, equal to the asserted expression with \(e',j'\). Take \(\eta\downarrow0\), then \(e'\uparrow e,\ j'\downarrow j\). \(\square\)

**PROVED (consequence for attempts to exclude the area law).** A strictly smaller upper count than (545) along even one outer sequence, for any such \(e,j\), would exclude the indicated positive value of \(\mathfrak a\). In particular subexponential count in these units at one \(0<j<e\) in this iterated sense forces \(\mathfrak a=0\). The predicted rate approaches \(\sqrt{2\mathfrak a e}\) as \(j\uparrow e\), strictly positive under the hypothesis. This observation follows by continuity of the proved interior rates, without asserting a lower bound on the count when \(j=e\).

**ARGUED (what is still missing).** None of these comparisons has shown that such a near-lightlike entropy is impossible for the matched Wilson laws. The opening in (543) and (545) takes the longitudinal length to infinity **first**. In particular the lower count has not been transferred to a single finite cube. Even excluding the area term would leave the smaller orders in the cube test.


## 189. Monotonicity in the presence of a longitudinal tilt

**PROVED.** For fixed sufficiently large \(b,c\) and \(|\omega|<1\),
\[
              t\mapsto t{\cal P}_{b,c}(t,\omega)
                    \quad\text{is nonincreasing}.                 \tag{546}
\]
Here one can use all \(t>0\) by the fixed-length extension in §186. Also \(\tau\mapsto {\cal P}_{b,c}(\tau,1-r/\tau)\) is nonincreasing for \(\tau\ge r>0\).

**Proof.** Fix \(t'\ge t,\ \gamma=t'/t\). Send \(Y\to\infty\) and use \(Y'=l+\gamma(Y-l)\) for fixed \(l>Q\). The comparison (1690) in src/build.md lines 26672–26691 holds position by position in a fixed label as in §186. On a cutoff \(E_i(Y')\le A Y'\), \(|P_{Y',i}|\le C_A Y'\) by (509). Thus
\[
     t'\omega P_{Y',i}-t\omega P_{Y,i}=O_A(1)
\]
on paired indices, since \(P_{Y,i}=P_{Y',i}Y'/Y\). The remaining tilted trace above the cutoff is exponentially small for fixed sufficiently large \(A\), by the earlier-time estimate in §186. The loss \(t'\kappa(l)\) is independent of \(Y\). Take the logarithm, divide by \(Ybc\) and pass to the limit. This proves (546).

For the other assertion the weight changes by a factor \(\exp[-(\tau'-\tau)(E_i-P_{Y,i})]\). On a fixed linear cutoff the negative part of \(E_i-P_{Y,i}\) is \(o(Y)\) as \(Y\to\infty\), by (509) with arbitrarily small fixed \(\epsilon\), followed by (1691). One can use (509) here even at fixed \(b,c\) by the same proof with \(h_0\) large and those two spectators fixed above the common threshold of (1691). Indeed only lower bounds on \(\delta_{\sigma,V}Y\) vary with \(\epsilon\) in §§167–173. The remainder is again exponentially small for a sufficiently large fixed cutoff. This proves the claim. \(\square\)

**PROVED.** For every sequence \(T,b,c\to\infty\), with **no** requirement on their ratios, put
\[
                \mathfrak k(T;b,c)
                    =T\kappa(T)/(bc)=T^2[p_3(T,b,c)-p_2(b,c)].
\]
Then for each fixed \(v\),
\[
 \mathfrak k(T;b,c)-o(1)\ \le\
     \frac{T}{\cosh v}\,{\cal P}_{b,c}(T\cosh v,\tanh v)
                           \ \le\ \mathfrak a+o(1).                \tag{547}
\]
The bounds are locally uniform in real \(v\). At all occurrences with \(TE_i/(bc)\) bounded one has
\[
           E_i-\kappa(T)\ge |P_{T,i}|
                                -(\mathfrak a+o(1))\,bc/T .        \tag{548}
\]
For the upper estimate in (547), by (546) replace \(T\) by \(\min(T,\sqrt b,\sqrt c)\), then apply (543). The lower estimate follows as in §187 by (539), taking a subsequential limit of the bounded \(\mathfrak k\). Equicontinuity now follows from this same upper estimate for the affine parameters on compact sets. The argument of (544) gives (548). \(\square\)

**PROVED (a necessary test at fixed excess over the light cone).** For each fixed \(r>0\), writing \(b,c\to\infty\) for the joint limit in both lengths,
\[
 \frac{\mathfrak a}{2r}\le
   \lim_{\tau\to\infty}\ \liminf_{b,c\to\infty}
          {\cal P}_{b,c}(\tau,1-r/\tau)
 \le
   \lim_{\tau\to\infty}\ \limsup_{b,c\to\infty}
          {\cal P}_{b,c}(\tau,1-r/\tau)\le r p_1(r).              \tag{549}
\]
Use \(r>Q\) if only the large-time densities are used. Indeed for fixed \(\tau\ge r\), compare by (546) with a later time \(t\to\infty,\ t=o(\min(b,c))\) at the same velocity. Equation (543) gives a lower bound \(\mathfrak a/(2r-r^2/\tau)\) after taking the inner lower limit. The opposite bound and existence of the outer limits follow from the second assertion of §189, since \({\cal P}_{b,c}(r,0)=\kappa(r)/(bc)\). This proves (549). \(\square\)

**ARGUED.** In (549) the Boltzmann exponent is \(-rE_i-(\tau-r)(E_i-P_{Y,i})\). The lower bound would force positive entropy even when this second penalty becomes arbitrarily large after the spatial openings. This is a different order of limits from asking whether there are any exactly lightlike excitations on a finite spatial section.


## 190. A pole estimate in a fixed integer label

**PROVED in §§190–191.** There is a stronger longitudinal comparison than just (1017). Write \(K=2\pi |k|\) for the momentum label in the varying length \(Y\), keep \(b,c\) fixed, and write \(\Delta=E-\kappa(Y)\). For every \(\epsilon>0\) there are \(C_\epsilon<\infty,\ 0<\delta_\epsilon<1\) such that
\[
  \boxed{\quad
       Y\Delta'(Y)\le (1+\epsilon)\Delta(Y)-2K/Y
                                  +C_\epsilon\kappa(\delta_\epsilon Y).
          \quad}                                                  \tag{550}
\]
This holds on local branches with that label and for the one-sided derivatives in the ordered comparisons. The lower bound \(Y\Delta'(Y)\ge-(1+\epsilon)\Delta(Y)-C_\epsilon\kappa(\delta_\epsilon Y)\) follows already from (1017). The length range for (550) can be taken to be \(Y\) sufficiently large depending on \(\epsilon\), and fixed or variable \(b,c\) above the common large-length threshold.

**PROVED (spectral comparison).** Fix \(v>Q\) and a real constant \(a>\kappa(v)\), and put \(A=\Delta+a\). Continue the spectral equations on \(\Re z>v\), retaining only one prescribed integer label \(k\) along \(z\). There is a system of persistent roots \(A\) which contains every real occurrence and its local branch with that label, such that at real \(z>v\) every root belongs to the indicated list, and on the whole half-plane
\[
             \Re A>0,\qquad
             |\Im A|\le\frac{|\Im z|}{\Re z-v}
                           [\Re A-(a-\kappa(v))].                 \tag{551}
\]
Indeed the real-step equations (415) hold throughout this half-plane, using \(\lambda=a-A\). In addition impose those equations with powers projected onto \(k\) modulo each positive integer, for every real step \(\ell>v\). Their determinants are entire, jointly holomorphic with \(z\), by (1083) and the argument of (1084)–(1086), src/build.md lines 17755–17771, 17798–17821. In this use the powers are multiplied by the exponential for the two-open subtraction and by \(e^{-j\ell\kappa(v)}\), which only rescales the determinant argument holomorphically. At real \(z\) the unprojected equations remove the aliases in energy. The finite group at that energy must then contain \(k\) by the residue equations. Conversely local branches with that label belong, including at coincidences, by the local analytic lists and constancy of the residue data in separated groups.

Here is a detail to get the pointwise angle in (551). For any step with \(\ell-v\) of argument \(\psi\), (415) for that complex step is defined on the sector \(|\arg(z-v)|<\pi/2-|\psi|\). It holds on **all** persistent arcs there. To see this, propagate from the real interval as in §170. On compact subsets the real-step determinant bounds \(\Re\lambda\le\kappa(\Re z)\) by §124. This gives the decaying holomorphic test \((1+\kappa(v)-\lambda)^{-1}\) for the bad-arc proof. On the real interval each persistent root belongs to the actual list and satisfies the new equation, hence every arc over the interval satisfies it identically. The subharmonic argument on intersecting disks or rectangles gives the identity throughout the sector. Equivalently one can use \(\log(z-v)\) as parameter and use rectangles about a real subinterval in that parameter. The limiting rays in §124 now prove (551).

Put \(w=(z-v)^2\) in the first quadrant of \(z-v\), and
\[
                  f(w)=\frac{A(z)}{z-v},\qquad
                          z=v+\sqrt w .
\]
By (551) each value lies strictly in the lower half-plane for \(\Im w>0\). Suppose that on a closed interval \(I\subset(0,\infty)\) of real \(w\), every real value \(f\) is strictly above \(d>0\). At a real \(x>\sup I\) we have on each real analytic branch
\[
                    -f'(x)\ge (d-f(x))\int_I\frac{du}{(x-u)^2}.
                                                                    \tag{552}
\]
This also holds for one-sided derivatives along the analytic pieces.

**Proof.** For \(B>0\) compose with harmonic measure of the real complement of \([-B,d]\) in the lower half-plane. This composition dominates harmonic measure of \(I\) in the upper half-plane of \(w\). Indeed on approaching \(I\) the former tends to one by the real root assertion if \(f\) stays bounded, and by its value at infinity otherwise. At all other boundary points including zero and infinity the latter tends to zero. On compact subsets escaping roots have \(|f|\to\infty\), so the arc comparison of §149 applies. More explicitly, if there were a positive excess of the latter function, restrict to an upper half-disk large enough that the outer boundary has excess smaller than half this value. Subtract a small positive multiple of the radius squared minus \(|w|^2\) from the excess. The maximum is attained internally and contradicts the strict mean inequality on an arc. At \(0<f(x)<d\) take the normal derivative as there. This gives
\[
     -f'(x)\left(\frac1{d-f(x)}+\frac1{B+f(x)}\right)
                          \ \ge\ \int_I\frac{du}{(x-u)^2}.
\]
Send \(B\to\infty\). For \(f(x)\ge d\) use \(-f'(x)\ge0\) by (551). This proves (552). \(\square\)


## 191. The coefficient two and the residual energy

**PROVED.** Take \(0<\eta<1/4\) and \(r=Y-v,\ h=\eta r\). Choose \(v=\xi Y\), with \(\xi>0\) sufficiently small in terms of \(\eta\) and the constants of (509). Take \(a=C_\eta\kappa(v)+\gamma_0,\ \gamma_0>0\), so that throughout
\[
                      \eta h\le z-v\le h
\]
the estimate (509) gives \(A(z)\ge(1-\eta)K/z\) on every real occurrence of the label. Indeed impose \(v\le\delta_\eta\eta h\), with \(\delta_\eta\) from (509), and use monotonicity. Take \(v/h\le\eta\) also. In differentiating keep \(a,v\) fixed.

For \(K>0\) use (552) with \(I=[\eta^2 h^2,h^2]\), \(x=r^2\), and \(d\) approaching \((1-\eta)K/[h(v+h)]\) from below. Since
\[
            -f'(r^2)=\frac{A(Y)-r\Delta'(Y)}{2r^3},
\]
using \(\int_I(r^2-u)^{-2}du\ge (1-\eta^2)h^2/r^4\) when the right side of (552) is positive gives
\[
   A(Y)-r\Delta'(Y)
       \ge 2(1-\eta^2)(1-\eta)\frac{h}{v+h}\,\frac K r
                     -2\eta^2 A(Y).
\]
The same estimate follows from nonnegativity on the left if \(d\le f(x)\) at the limiting value, or if \(K=0\). The coefficient of \(K/r\) is at least \(2-C\eta\). Use \(K/Y\le(\Delta(Y)+a)/(1-\eta)\) by the same cone bound, and \(v/Y\le\eta^2\). This gives
\[
          Y\Delta'(Y)\le (1+C'\eta)(\Delta(Y)+a)-2K/Y.
\]
Choose \(\eta\) small and send \(\gamma_0\downarrow0\), using \(-\Delta(Y)\le\kappa(Y)\) to increase the coefficient to \(1+\epsilon\) if needed. This proves (550). The lower estimate follows from \(-(Y-v)\Delta'\le \Delta+\kappa(v)\) with \(v/Y\) small. \(\square\)

**PROVED (fixed stretch).** Let \(\gamma\ge1\) be fixed. Pair ordered indices at \(Y,\gamma Y\) within each fixed label, and put \(p(Y)=K/Y\). For fixed sufficiently large \(b,c\), on all occurrences with \(E(Y)\le C_0Y\),
\[
 \begin{split}
          E(\gamma Y)&\le
                 \gamma[E(Y)-p(Y)]+p(Y)/\gamma+o(Y),\\
          E(\gamma Y)&\ge E(Y)/\gamma-o(Y).
 \end{split}                                                       \tag{553}
\]
Both errors are uniform on the indicated cutoff. By (1017) energies stay \(O(Y)\) throughout the stretch, independently of the label, using the same continuation as in §186. With \(p'= -p/Y\), (550) gives
\[
     Y(\Delta-p)' \le \Delta-p+\epsilon\Delta
                                   +C_\epsilon\kappa(\delta_\epsilon Y).
\]
Integrate the derivative of \((\Delta-p)/Y\), first for fixed \(\epsilon\) using (1691), then send \(\epsilon\downarrow0\). The other inequality uses (1017). This gives (553). \(\square\)

**PROVED (additive limit).** In (116) with (114), in a fixed nonzero longitudinal label, the order (55) holds also for the residual
\[
                          \lambda(Y)-K/Y.
\]
In detail this residual is nonnegative by (509). Multiply the two derivative bounds of (550) by the physical scaling length, integrate on any compact interval in the rescaled lengths, and take the additive limit. The pressure errors vanish for each fixed \(\epsilon\) by (114), also at the smaller comparison lengths. The energy on the interval is bounded in these units on any fixed surviving position in that label. Let \(\epsilon\downarrow0\). Thus \(Y(\lambda(Y)-K/Y)\) is nondecreasing, and \((\lambda(Y)-K/Y)/Y\) is nonincreasing. In particular contact with \(K/Y\) anywhere gives equality everywhere along that ordered position. This statement requires no differentiation after passage to the limit. \(\square\)


## 192. The pressure under an arbitrarily large penalty on \(E-P\)

**PROVED.** For \(r>0,\ \tau\ge r,\ 1\le\gamma\le\sqrt{\tau/r}\), at fixed sufficiently large \(b,c\),
\[
       {\cal P}_{b,c}(\tau,1-r/\tau)
         \ \le\ \gamma\,{\cal P}_{b,c}
                         (\tau/\gamma,1-\gamma^2 r/\tau).         \tag{554}
\]
Consequently in the two limits of (549),
\[
 \boxed{\quad
   \lim_{\tau\to\infty}\ \liminf_{b,c\to\infty}
                  {\cal P}_{b,c}(\tau,1-r/\tau)
     =\lim_{\tau\to\infty}\ \limsup_{b,c\to\infty}
                  {\cal P}_{b,c}(\tau,1-r/\tau)
     =\frac{\mathfrak a}{2r}.
      \quad}                                                       \tag{555}
\]
Here \(r\) may be any fixed positive number. In particular no bound involving a short-time coefficient \(r^2 p_1(r)\) on the right is needed.

**Proof.** By reflection the log pressure is unchanged by replacing \(P_Y\) by \(|P_Y|=p\) for nonnegative velocity, since this increases the sum by at most a factor of two. On a cutoff \(E(Y)\le C_0 Y\), (553) gives
\[
    \frac{\tau}{\gamma}\big(E(\gamma Y)-p(\gamma Y)\big)
                              +\gamma r\,p(\gamma Y)
        \le \tau\big(E(Y)-p(Y)\big)+r p(Y)+o(Y).
\]
The parameters are held fixed during this opening. Use the exponential tail as in §186 and divide by \(Ybc\) in the logs. This proves (554). The lower bound in (555) follows from (546) with (543) exactly as for (549), also at any fixed \(r>0\).

For the upper bound fix \(0<d<1\). For \(\tau\) sufficiently large take
\(\gamma=\sqrt{d\tau/r}\). After sending \(b,c\to\infty\) first in the upper-limit sense, the new time \(\tau/\gamma\) grows without bound with \(\tau\) while the velocity is fixed at \(1-d\). Thus (543) bounds the left upper limit in (554), as \(\tau\to\infty\), by
\[
                \frac{d}{r}\frac{\mathfrak a}{1-(1-d)^2}
                              =\frac{\mathfrak a}{r(2-d)}.
\]
The use of (543) with an inner upper limit is valid by choosing a diagonal sequence of \(b,c\) with arbitrarily large ratios to \(\tau/\gamma\). Let \(d\downarrow0\). \(\square\)

**PROVED (counts in fixed physical units).** Suppose \(\mathfrak a>0\), use \(V=Ybc\) and \(e>0\), and let
\[
       C(e,\delta)=
              \#\{E_i\le e V,\ E_i-P_{Y,i}\le\delta V\}.
\]
Then
\[
       \lim_{\delta\downarrow0}\ \limsup_{b,c\to\infty}
             \limsup_{Y\to\infty}\frac{\log C(e,\delta)}V
                         =\sqrt{2\mathfrak a e},                  \tag{556}
\]
and the same holds with lower limits. This differs from (545) because the energy density need not go to zero.

**Proof.** The weight with exponent \(-r E_i-h(E_i-P_{Y,i})\) is the one in (555) with \(\tau=r+h\). The upper bound on the rate is thus at most \(r e+\mathfrak a/(2r)\) for each \(r>0\), by first letting \(\delta\downarrow0\) at fixed \(h\), then sending \(h\to\infty\). Optimize in \(r\).

For the lower bound take \(0<e'<e\), \(r=\sqrt{\mathfrak a/(2e')}\), and \(0<\eta<\min(e',e-e')\). For all sufficiently large fixed \(h\), the tilted weights outside \(|E_i/V-e'|<\eta\) have strictly smaller log rate than the full weights. Indeed compare \(r\) with \(r\pm s\) at the same \(h\), first choosing small fixed \(s>0\) by the derivative \(-e'\) of \(\mathfrak a/(2r)\), then \(h\) large by (555). The upper and lower limits used here are uniform inequalities with arbitrary fixed slack once the parameters are sufficiently large in the indicated order. At fixed \(\delta>0\), \(E_i-P_{Y,i}>\delta V\) is likewise negligible by comparing \(h\) with \(h/2\) and taking \(h\) sufficiently large. On the energy cutoff the negative part of \(E_i-P_{Y,i}\) is \(o(V)\) as \(Y\to\infty\) first at fixed \(b,c\) by (509). Undoing the weights on the remaining set gives a lower rate at least \(r(e'-\eta)+\mathfrak a/(2r)\) by taking \(h\) arbitrarily large. Let \(\eta\downarrow0,\ e'\uparrow e\). This proves (556). \(\square\)

**PROVED (fixed spectators).** One also has
\[
  0\le {\cal P}_{b,c}(\tau,1-r/\tau)
              \le \tau [p_3(\sqrt{\tau r},b,c)-p_2(b,c)] .          \tag{557}
\]
This is (554) at the endpoint, since the zero-velocity pressure is the opened ordinary one. The proof of (554) uses only (509), (1017), (1876) and the fixed-length trace inputs for that pair, including the shift and determinant bounds used above. With the positive-length extensions of src/build.md lines 17285–17293, 29392–29403, 36993–36999 and the ordinary choices at lines 42350–42361, the result holds also at fixed small positive spectators. In these applications as \(Y\to\infty\), \(\kappa(\delta_\epsilon Y)\) stays bounded by (1876) and monotonicity for fixed spectators, which suffices in (553). Only the large-length form is needed for (555).

**ARGUED (a possible obstruction).** An exact first step toward eliminating \(\mathfrak a>0\) would be to show that the near-lightlike count in (556) has subexponential rate for just one \(e>0\). Estimate (557) allows the large penalty to suppress the pressure at a fixed pair with fast ordinary decay. It does not bound the same limit with \(b,c\) already opened. At \(\mathfrak a=0\) the upper-rate proof still gives zero as an upper bound in (556). These facts alone give no upper bound on the unscaled \(D(s)\).


## 193. Exact rotation of the angular exponents on fixed boxes

**PROVED in §§193–196.** The estimates above have a rigidity consequence even **without** a large-length limit in any of the three compact lengths \(T,b,c\). Use the two-open subtraction of §167, and put
\[
     a_i=T P_{T,i}=2\pi k_i,\qquad d_i=T(E_i-\kappa(T)),
     \qquad
     \lambda_i(\phi)=\frac{i a_i\sin\phi-d_i\cos\phi}{T}.            \tag{558}
\]
For the power trace in §186 the reciprocal determinant zeros, including multiplicities, are exactly \(e^{L\lambda_i(\phi)}\) at every \(|\Re\phi|<\pi/2\), for sufficiently large real step \(L\). This includes complex angles. One consequence is the exact tilted-pressure identity
\[
   \boxed{\quad
     bc\,{\cal P}_{b,c}(T\cosh v,\tanh v)
       =\cosh v\,\left[\kappa(T)+
                \max_i\{\tanh v\, P_{T,i}-E_i\}\right].
         \quad}                                                    \tag{559}
\]
Another is equality of the axial and diagonal momentum lists in physical length units, retaining the compact integer. In particular the diagonal trace with rational closure equals the axial one at the corresponding lengths and fraction. The proofs use the compact positive ranges of the cited ordinary matched estimates. One can take \(T,b,c\) sufficiently large throughout, or use the positive-length versions of §§169, 177, 186 and 192.

**ARGUED (the improvement).** The proof of §185 worked on a growing cylinder for growing \(T\). Formula (557) is exactly the estimate needed to bound the same spectral family on an **infinite** cylinder at fixed \(T\). In this method imaginary angular displacement leads to an arbitrarily large tilt. The square root in (557) keeps the compact time used on its right bounded away from zero. A direct estimate by time \(\tau(1-|\omega|)\) would lose this property.

**PROVED (constancy).** For fixed signed \(K=-a_i\), every persistent root \(d\) in (515) is constant on its local analytic branch. We use \(K\) of either sign. The construction did not require its sign, except in optimizing (521).

Use (542) in any **axial** chart of angle \(\gamma\) a multiple of \(\pi/2\), with \(\theta=\phi-\gamma=u+iv,\ |u|<\pi/2\), and the same \(d,K\). This is the same proof using the signed coordinate permutation of the axes. At this complex angle, take the modulus in the time trace with displacement \(x=T\sin\theta\), as in §186. Here
\[
           \tau=\Re(T\cos\theta)=T\cos u\cosh v,\qquad
                    |\Im x|/\tau=|\tanh v|.
\]
The logarithmic upper rate per unit long length is at most \(bc\,{\cal P}_{b,c}(\tau,|\tanh v|)\) by absolute summation. By the zero-free germ in (542) this bounds \(\Re\lambda\) for every persistent \(d\). With \(r=\tau(1-|\tanh v|)\) we have
\[
              \sqrt{\tau r}=T\cos u
                  \sqrt{\cosh v\,e^{-|v|}}\ \ge\ T\cos u/\sqrt2 .
\]
Thus (557) gives
\[
      \Re d+\tan u\tanh v\,\Im d
            \ge K\tanh v-T^2 bc\,[p_3(T\cos u/\sqrt2,b,c)-p_2(b,c)] .
                                                                    \tag{560}
\]
For each angle choose a nearest axial chart, so \(|u|\le\pi/4\). Then for a sufficiently large **constant** \(A\), depending only on \(T,b,c,K\), all persistent values on the **whole plane** obey
\[
                     |A+d|\ge1 .
\]
Indeed \(\Re d+|\Im d|\) is bounded below by (560).

Consider the supremum of \(|A+d|^{-1}\) just on nonconstant arcs, taking zero if none. It is subharmonic on the whole plane. For any fixed positive floor the proof is as in §170, since only bounded \(d\)'s enter and constancy on a local covering is a property of the germ. The floored functions converge uniformly as the floor decreases to zero. A bounded above subharmonic function on the plane is constant. For example if it were strictly below its supremum on a disk, comparison on an expanding annulus with the log-radial interpolation to the supremum at the outer boundary would give that stricter bound everywhere. If this constant is positive it is attained on some nonconstant arc by local finiteness in bounded \(d\)-sets. On its covering parameter disk the holomorphic \((A+d)^{-1}\) then attains a modulus maximum, a contradiction. This proves constancy.

Every such constant occurring on an arc persists at **every** angle. Inside a chart this follows from the identity theorem for each equation, and the charts agree on overlaps. Conversely at zero the constants for fixed \(K\) are precisely \(d_i\) with \(a_i=-K\). Indeed at zero in the diagonal chart of §171 the ordinary bases are
\[
                  \exp[-M d_i/2+i(M/2+\alpha)a_i].
\]
First take \(\alpha=0\) and all rational large \(M\). This fixes \(\Re d=d_i\) and \(-K-\Im d=a_i\) for some occurrence, by varying \(M\) on a dense set, since there are only finitely many possibilities at that real energy. To also fix the character, take \(M\) separating those distinct frequencies at zero twist. As \(\alpha\) varies over small rationals, continuity forces the same frequency, hence \(a_i=-K\), giving \(\Im d=0\). The reverse inclusion is §171. \(\square\)


## 194. Keeping multiplicities

**PROVED.** The reciprocal zeros in the statement of §193 agree with (558) as multisets, including multiplicities.

**Proof near zero.** The following details ensure that no multiplicity is discarded by the persistent-root argument. Use the chart with \(e=(1,-1),\ f=(1,1)\) as in §171. Write \(t=T\cos\phi,\ x=T\sin\phi,\ s=(t+x)/2\), so \(B=s(1,1)\). At any given energy choose a rational base multiplier \(M_b\) as in §178 separating all distinct axial frequencies there at zero twist. Every branch of the base equation (515) through \(d_i\) with \(K=-a_i\) then satisfies all the equations. Indeed the proof of §178 applies with \(w=0,\rho=0\) and the additional common linear subtraction, using the same pairing for any such branch. Alternatively the nearby unwrapped diagonal exponents of Lemmas 878 and 884 have the fixed residues at the chosen occurrence, and all branches over real angles through that base zero involve only those exponents near the center, by the separation at \(M_b\). For each fixed twist the power equations on each branch hold on approach along real angles, which suffices by the identity theorem. Hence by §193 every one is constant, with the multiplicity at the center preserved by the argument principle.

For the corresponding **unwrapped** diagonal exponent in the long coordinate \(f=(1,1)\) we have therefore, near zero,
\[
       \lambda_i^d(\phi)
            =\frac{i a_i(t+x)-d_i(t-x)}{T^2}.                     \tag{561}
\]
Indeed \(s\lambda_i^d=U_{-\pi/4}\) by (514), and continuity chooses the logarithm in each finite separated group. At zero this reads \(\kappa(T)-E_i+i a_i/T\).

Use the real comparison (1881), src/build.md lines 29454–29474, with the reflected convention of §171. In detail the step \(L'(1,1)-(N/p)(t,x)\), \(L'=Nt/p\), is the pure axial long step of length \(N(t-x)/p\). Thus in the counterpart of (1881) one has the multisets of
\[
               \exp[(t\lambda_i^d-i a_i)/p],\qquad
               \exp[(t-x)\lambda_j^a/p],                         \tag{562}
\]
where the \(a_i\) in the first list are used modulo \(2\pi p\) in the continued group. The identity follows by the same integer powers and finite Vandermonde comparison. For a fixed finite cutoff off the spectrum at the center, take \(p\) sufficiently large to separate all possible logarithmic aliases of the bounded imaginary parts in that group and use continuity in the group. The diagonal residues persist for this fixed \(p\). The real cutoffs can equivalently be placed on the real parts of \(t\lambda^d\) and \((t-x)\lambda^a\), which agree at the center, using (1865) and its continuity on a slightly larger finite range. Thus as multisets near zero the axial exponents are
\[
            \frac{t\lambda_i^d-i a_i}{t-x}
                  =\frac{i a_i x-d_i t}{T^2}=\lambda_i(\phi).
\]
All these assertions are local at each fixed finite cutoff. No uniform neighborhood through the high spectrum is needed.

**Proof on the strip.** For the axial step \(L\) let
\[
       D_*(w;\phi)=\prod_i(1-w e^{L\lambda_i(\phi)}).
\]
The product converges normally on compact sets. Indeed for fixed \(T,b,c\), (509) in its positive-length form implies \(|P_i|\le(1+\epsilon)E_i+C_\epsilon\) for every \(\epsilon>0\), and \(|\Im\sin\phi|/\Re\cos\phi=|\tanh v|<1\). Thus the absolute sum on each compact set is bounded by a constant times an earlier positive-time trace. The entire functions \(D_*\) and \(\mathcal D_L^a\) have the same local zero divisors over zero angle by (562) and real analyticity. In detail, on a fixed separating circle for an isolated group, the root polynomials have coefficients holomorphic in angle by contour integration. Equality on a real interval gives equality on a complex neighborhood.

To propagate, consider an excess of vanishing order on an arc of zeros in \(w\) of one determinant over the other, using their local coverings. The order here is taken generically along the arc, including its center by continuation. On a parameter disk this order is determined by which successive \(w\)-derivatives vanish identically, so is unchanged along the germ, including across isolated collisions. Over a connected relatively compact rectangle in the strip containing zero angle, all zeros of either determinant have \(|w|\ge c>0\), by the germ bounds. For any constant floor \(-N\), the maximum of that floor and the supremum of \(\log(c/|w|)\) over arcs with either excess is subharmonic by the local proof of §170. Only bounded \(w\)'s enter. While the zero-angle neighborhood of equality may depend on the cutoff, to exclude excesses throughout we can also use the following fact. Each predicted zero follows an explicit nonzero holomorphic graph over the **whole strip**, and every copy divides \(\mathcal D_L^a\) there by the identity theorem, with its multiplicity. An excess arc of the actual determinant over the prediction is therefore an arc of the holomorphic quotient \(\mathcal D_L^a/D_*\). This quotient is one at \(w=0\) and has **no** zeros over \(\phi=0\).

It remains to prove that this quotient has no zeros anywhere. Equality at a single angle would be insufficient for that conclusion from a subharmonic comparison. We next obtain a real interval, using all the residue tests.


## 195. No groups entering from infinity

**PROVED (completion of §194).** On a small real open interval \(I\) about zero, (562) with the actual residue lists holds for every \(p\), without reference to the initial energy. The positive-length compact-range extension used here includes (1881) explicitly in src/build.md line 36999. Fix any \(\phi\in I\) and **one** axial exponent \(\lambda^a\) there. Choose \(p\) tending to infinity through factorials. At each \(p\) an entry on the diagonal side of (562) matches the chosen axial entry. The diagonal exponent has real part \((1-x/t)\Re\lambda^a\), with only finitely many possibilities for the full complex exponent at that real part. Thus for a subsequence there is a single \(\lambda^d\) with
\[
           t\lambda^d-(t-x)\lambda^a=2\pi i k,\qquad k\in\mathbb Z,
                                                                    \tag{563}
\]
and with a matching occurrence of residue \(k\bmod p\) at each selected \(p\). Integrality follows exactly by equality of the exponentials, since the residue is integral. There is no choice of logarithm of a rapidly varying phase here.

Take \(K=-2\pi k\), and solve \(U_{-\pi/4}(\phi,d)=s\lambda^d\). For every rational \(\alpha\) its denominator divides all sufficiently large \(p\) in this subsequence. Lemma 884 with that \(p\), using \(\alpha\) itself written over \(p\), gives every equation (515) with this twist. If any threshold on the long step needs increasing for this real application, (513) gives all the original equations. The use of larger and larger \(p\)'s needs no consistency of the chosen occurrences of a repeated exponent, just the existence above.

For each \(k\) the nonpersistent points of the common equations are isolated by the local parametrization in §170. There are only countably many of them, since the ambient space has a countable base. Thus outside a countable subset of \(I\), **every** axial exponent comes from a persistent \(d\). By §193 and (563) it is some \(\lambda_i(\phi)\) of (558).

If the quotient of §194 has a zero over a real point of \(I\), it has a zero over every point of a smaller real interval by the argument principle. Outside the countable exception these zeros must belong to the union of the countably many explicit graphs \(w=e^{-L\lambda_i(\phi)}\), by (1865). The quotient restricted to one such graph must then vanish identically by the identity theorem, impossible at zero angle. This proves nonvanishing over \(I\). The floored log comparison of §194, applied just to the quotient zeros on rectangles meeting \(I\) as in §170, now excludes every zero on the strip. In using it, the quotient is holomorphic jointly, by division along the finitely many local graphs including multiplicities, and is one at \(w=0\). This completes the proof of the claimed zero multiset. \(\square\)

**PROVED (superexponential remainder).** For fixed \(T,b,c,\phi\) in the stated domain, at long length \(Y\) we have
\[
  Z^a(T\cos\phi,Y;T\sin\phi)
           =\sum_i e^{Y\lambda_i(\phi)}+O_H(e^{-H Y})
                        \qquad\text{for every }H>0 .             \tag{564}
\]
Here \(Z^a(t,Y;x)\) uses **displacement** \(x\), not the fraction \(x/Y\), and the two-open subtraction. Indeed the negative logarithmic derivative in \(w\) of the quotient is entire. At order \(n-1\) its coefficient is precisely the difference at \(Y=nL\). Use Cauchy's bound on a circle of radius \(e^{H L}\), uniformly over a compact interval of sufficiently large \(L\). Continuity for the coefficient estimates follows from the ordinary trace on compact positive lengths (also for the complex displacement by (509) and earlier-time tails), the uniform determinant convergence of §186 on compact step intervals, and the product convergence of §194. At common zeros the quotient and its derivative remain continuous by division using the Cauchy formula on a larger zero-avoiding circle locally. This gives (564) by \(Y=nL\) for all sufficiently large \(Y\). One can equally use compact intervals of angles with the same \(L\) threshold.

Taking \(\phi=iv\), the \(\lambda_i\) are real, bounded above, with a maximum by normal summability. Apply (540) and either the nearest zero or (564), reversing the sign of the momenta by reflection. This proves (559). \(\square\)


## 196. The diagonal frame

**PROVED (exact diagonal equivalence).** Let the diagonal compact vector be \((a,a)\) with \(a=T/\sqrt2\). Quantize along \((-1,1)\) and measure the energies per unit **physical** length. Keep the two axial spectators and use the two-open subtraction. Then the list of signed energies with the integer momenta along the compact period is exactly
\[
                      \{(d_i/T,k_i)\}_i .
\]
In particular at all positive lengths this reading agrees with the ordinary one for every closing fraction in that planar circle.

**Proof.** Use (564) at \(\phi=\pi/4\) with \(Y=2a(m+\theta)\), \(m\) an integer tending to infinity and \(\theta\) a fixed rational fraction. The time-period vector now decomposes as
\[
       (0,Y)=(Y/2)(-1,1)+(m+\theta)(a,a).
\]
Thus its normal physical duration is \(Y/\sqrt2=T(m+\theta)\) and the closing fraction is \(\theta\). The identification with the diagonal list at these sizes follows by common grid approximation with the required divisibilities, using src/build.md lines 17300–17321, 17752–17773, 17837–17844 for the translation traces. The term on the right of (564) is
\[
            \sum_i \exp[-(m+\theta)d_i+2\pi i k_i\theta].
\]
At \(\theta=0\), any lowest energy where the two lists disagree in multiplicity would contradict (564) after multiplying by its inverse exponential and taking the limit. Earlier-time summability bounds the tails in this argument. At general rational \(\theta\), the same test gives equality of the finite character sums at each energy. Continuity and Fourier inversion of each trigonometric polynomial give equality of the labelled lists. The asserted reading follows by summing them. \(\square\)

**PROVED (a consequence for every state).** For all \(T,b,c>0\) one has
\[
                  E_i-\kappa(T)\ge |P_{T,i}|-
                                      \sqrt2\,\kappa(T/\sqrt2) .   \tag{565}
\]
Apply (557) to (559) with \(v\to+\infty\), keeping a single occurrence and using reflection. The resulting error \(Tbc[p_3(T/\sqrt2,b,c)-p_2(b,c)]\) is as displayed. Its coefficient in front of momentum is exactly one. The signed constant term need not cancel by this proof.

**ARGUED (scope).** The power-determinant proof gives a superexponentially small remainder at general angles. An entire zero-free ratio may have nonconstant logarithm. The diagonal argument removed this difficulty by a second, positive power trace. Formula (565) alone does not give a gap in the zero label.

