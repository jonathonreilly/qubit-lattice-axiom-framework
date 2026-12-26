# AC204b. Abelian constraints on Wilson path records without a rank cost

26 December 2026 UTC. Use the volume-first hypotheses of [CB204](critics204b.md) on the same jointly translation-ergodic Wilson SU(2) laws. In particular the spacetime reflections, row Markov property and single-mark spectral estimate are inputs. The conclusion concerns the reflected norm at fixed positive physical delay, with arbitrary additional waits by contraction.

## 1. A comparison of two tensor bounds

Let the records take values in finite abelian alphabets $G_i$, $1\le i\le r$, and put $G=\prod G_i$. For a subgroup $C$ of $G$ write $F=1_{y+C}$. At a cut $S|S^c$ its real matrix rank is
$$
                 \frac{|\pi_S C|\,|\pi_{S^c} C|}{|C|}.
$$
Indeed nonempty rows are indicators of cosets of $C\cap G_{S^c}$, distinct cosets are disjoint, and $|C|=|\pi_S C|\,|C\cap G_{S^c}|$. This is the state count of [OpenAI, Arithmetic tensor geometry, Gaussian cut formula](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7048). A duplicated $n$-bit word has rank $2^n$ across its middle cut.

On a normalized common field there is a second bound. With $C^\perp$ the annihilator,
$$
              1_{y+C}(g)= E_{\chi\in C^\perp}
                     \prod_i \chi_i(g_i-y_i),                         \tag{1}
$$
using the uniform character law. Characters of $G/C$ separate points by the cyclic factorization and extend to the product via the quotient map. Multiplication by a character nontrivial at the tested point proves cancellation off the coset. Every term is one product of modulus one. One **common** character supplies all coordinates. For the duplicated word the evaluation is the average of $(-1)^{a\cdot(u-v)}$ over uniform $a$. Drawing independent $a$ for each word tests $u=v=0$ instead.

For any bounded table $f(g)=\sum_\chi c_\chi\chi(g)$ with $J=\sum|c_\chi|$, (1) of CB204 gives
$$
      N_t(f)\le J\epsilon
      \quad\text{if}\quad
      \log(t/b)\ge C r^\alpha\log(2r/\epsilon),\quad
      \alpha=\log_2(4/3),\qquad 0<\epsilon\le1/4 .                    \tag{2}
$$
Here each record is an invariant mark in a box of side $b$. To use the product case for complex characters, take complex endpoints in CB204 with absolute norms, use complex conjugation on reflected factors in the two reflection Cauchy inequalities and the squared norm in the displacement average. In a product split the two factors already have modulus at most one. Conjugation preserves this property and centering. The terminal bound holds for real and imaginary parts by addition. Thus the same recurrence holds with an absolute change in $C$, no cost exponential in $r$. Apply the triangle inequality only to the final centered vectors. More generally (2) holds for averages of such bounded products with total absolute weight $J$. An arbitrary table need not have small $J$. For example $f(u,v)=(-1)^{u\cdot v}$ has all $2^{2n}$ normalized binary Fourier coefficients of magnitude $2^{-n}$ by summing first over $v$.

## 2. Measurable path labels of unlimited resolution

Take $\beta\asymp\log m$ and $r$ link-disjoint future paths as in [PH203 (1)](paths203.md). On each product choose a Borel label in $G_i$. Test a bounded coset indicator of these labels, gauge averaged if necessary. Alphabets and sets can change with $m$. For fixed $v>0$ the centered reflected norm after $\lfloor vm\rfloor$ vanishes if
$$
                           r^\alpha\log(2r)=o(\log m).              \tag{3}
$$
In particular this admits $r=o((\log m/\log\log m)^{1/\alpha})$ with $1/\alpha>2.40$, even for arbitrarily large cut rank. This is a restricted table class. Arbitrary bounded functions are covered in the smaller range of CB204 (6).

Indeed replace products along paths longer than $\beta^2$ by independent Haar at cost $O(r e^{-c\beta})$ against any unit bounded exterior test, by PH203. Average over the vertex gauges. This preserves the error against invariant tests. For each character in (1), Haar integrates the long factors into scalar coefficients of modulus at most one. Vertex gauge integrals on the remaining paths factor over components connected through shared vertices. Each component gives one invariant bounded product integral supported inside a cube of side $O(1+r\beta^2)$ since its total length is at most $r\beta^2$. Use (2) with $J=1$ after this operation and then send $\epsilon$ to zero. The exterior estimate suffices for centering and reflected squares by replacing one copy at a time, since the opposite copy is separated. No cell quantization, independence of short paths or restriction on vertex valency is required. Without the logarithmic growth input for $\beta$ the replacement must be rechecked at the chosen threshold.

**Sampling and limits.** For each fixed field the independent character average of $N$ copies of (1) has squared error in mean at most $1/N$. Integrate over the original Wilson law to retain this absolute bound. Using two independent such averages gives the correct product conditional on the fields. The square of a common binary character can be identically one even when the correct squared indicator is zero. On $j$ independent systems the product expansion has total absolute weight $J^j$ and the ordinary normalized transfer is the tensor product, so its log heat is multiplied by $j$. This gives no saving for repeated reads on one trajectory or relative error on a small surviving signal.

A static sign in a mixture still violates the centered conclusion. Decay of the norms in (3) alone would also hold for a separate mode with squared overlap $m^{-1}$ and energy $m^{-1}$, whose fixed-increment ratio tends to one. Thus (3) restricts matching on the specified phases, without excluding arbitrarily slow retained states in other classes. For a total matched list the same proof as CB204 §5 with $K$ replaced by $J$ controls the vacuum for **local invariant records** under that section's uniform product bound, for fixed $r$. No totality or nonzero matching is proved. [Finite tests](codes204b.py) distinguish cut rank, common and independent characters and the large Fourier norm example. Same-family working deduction, independent verification open.
