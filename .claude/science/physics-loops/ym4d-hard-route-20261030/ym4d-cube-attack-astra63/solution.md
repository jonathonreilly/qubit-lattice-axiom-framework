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

