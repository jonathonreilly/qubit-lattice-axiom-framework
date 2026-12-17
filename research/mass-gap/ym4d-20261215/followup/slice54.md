# SL54. A uniform linear gain for a strip at time zero, and its failure at late waits in a gapless control

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead54 with same-family criticism by heatcrit54. This improves [AW54 §4](angular54.md) on the **actual** volume-first Wilson laws there. No extra empirical input or independent standing.

## 1. The strip estimate

Use exactly [AW54 §1](angular54.md) at fixed coupling, lattice duration $L\ge1$, time transfer $R$, first spatial translation $V$, arbitrary integer wait $w\ge0$. For a local gauge-invariant future word $F$ let
$$
 \begin{split}
  f_w&=R^w[F],\quad r_F=\|F\|_{\rm raw}^2-\|[F]\|^2,\quad
        W_w=\langle f_w,(I-R^L)f_w\rangle,\\
  Q_w&=\langle f_w,R^L(I-\operatorname{Re}V^{4L})f_w\rangle,\qquad
  \Delta_w=W_w-d_L Q_w.
 \end{split}
$$
$\|\cdot\|_{\rm raw}$ is the ordinary probability $L^2$ norm. Use the same integer $d_F\ge1$ needed for strict separation along direction 1. It can be taken to be the span in that coordinate plus two, by shifting the two words into opposite halves separately. The other two spatial widths are unrestricted. For a universal $c>0$,
$$
     \Delta_w\ \ge
       \frac{c W_w}{(1+d_F/L)^2}
                    \left(\frac{W_w}{W_0+r_F}\right)^2 .             \tag{1}
$$
If the denominator vanishes the assertion is trivial. For **every** reading of the time-zero spatial slice, $\theta F=F$, so $r_F=0$. In particular at $w=0$ and $d_F\le C L$,
$$
                  W_0\ge (d_L+\epsilon_C) Q_0,\qquad
                           \epsilon_C>0 .                            \tag{2}
$$
There is no dependence on its raw norm, probability of occurrence, transverse support, coupling or number of local factors. Indeed $W_0-d_LQ_0\ge c_C W_0$, and $d_L$ has a positive uniform lower bound. Decrease $c_C$ if necessary. The statement extends by $L^2$ approximation to slice readings in the strip. For gauge invariants use conditional expectations onto increasing finite sets of slice links in the strip, which commute with gauge transformations by invariance. In general (1) still yields a common linear gain after arbitrarily long waits when $d_F/L$ is bounded and $W_w/(W_0+r_F)$ stays bounded below.

**Proof.** Write $U$ for the raw time translation. Use $D_F=F-U^L F$. Then
$$
 \|D_F\|_{\rm raw}^2
   \le 2\|F-\theta F\|_{\rm raw}^2+
       2\|\theta F-U^L F\|_{\rm raw}^2
   =8r_F+4W_0.                                                       \tag{3}
$$
This follows by expanding the norms and using the reflected pairings. For a slice reading the exact left side is $2W_0$. The reflected spectral measure of $D_F$ is $(1-x^L)^2d\nu_F$ in the notation of AW54.

Apply the **whole** marginal argument of AW54 §4 to $D_F$. Every appearance of the squared supremum bound in that proof may be replaced by the actual raw squared norm of $D_F$. Indeed the translated and reflected words have unchanged raw norm, each reflected norm is smaller or equal by Cauchy, and the crossed correlation uses those two norms. The spatial width is unchanged. There is a further squared difference from the summable Fourier bound. Thus the controlled marginal in the principal angle $q$ is
$$
       \int(1-x^L)^4\,d\nu_F(x,q)
              \ \le\ C(d_F+L)\|D_F\|_{\rm raw}^2\,dq.                \tag{4}
$$
Omitting the additional factor in this argument would forfeit the Fourier decay. On relative slack below sufficiently small $s$, AW54 (3) bounds $\big|L|q|-y_L\big|$ by $C\sqrt s$ and gives $1-x^L\ge c_0>0$. Hence by (4) this region has $f_w$ loss mass at most $C(1+d_F/L)(W_0+r_F)\sqrt s$, since $x^{2w}\le1$. Choosing $s=c(W_w/(W_0+r_F))^2/(1+d_F/L)^2$ leaves at least half the loss at slack at least $s$ and proves (1). Raw $L^2$ approximation is valid throughout since the reflected maps are contractions. Three powers of the loss in the absolute bound thus produce a **linear** inequality at zero wait, even for a sequence with $W_0\downarrow0$.

## 2. Continuum and the remaining obstruction

On the matched law with the inputs of AW54 §3 write the analogous quantities with $R^L=e^{-\ell H}$, $V^{4L}=e^{4i\ell P_1}$, $f_w=e^{-wH}[F]$ and $d_*$. Here $w$ and $\ell$ are physical. For bounded local words in the regular system take $d_F$ sufficient along all spatial axes. The same raw argument using $D_F=F-U_0(\ell)F$ and [CC50 §1](cone50.md) yields
$$
        \Delta_w\ge\frac{c W_w}{(1+d_F/\ell)^2}
                   \left(\frac{W_w}{W_0+r_F}\right)^{2/3}.            \tag{5}
$$
Specifically the fourth-order time difference in CC50 uses the raw norm bound on the axial holomorphic transforms of $D_F$ by the same Cauchy argument. The additional weight in that proof is bounded below on the near-equality band. As in AW54 (6), that band has dimensionless three-volume at most $C s^{3/2}$ by the Euclidean cone. The numerator controlling its mass is now (3). Take $s$ so this mass is at most $W_w/2$. The argument needs finite support widths and crossed representations. For time-zero observations use a time-zero algebra if present, or limits of buffered approximants with convergent raw and reflected Grams and the same width bounds. There is no assertion that a nontrivial sharp-time observable survives a specified Wilson scaling.

The finite one-component estimate (1) also passes along matched sequences with those Grams and bounded $d_F/L$, irrespective of transverse widths, if time and space pairings at the prescribed offsets converge. In particular a violation of uniform linear gain through small slack on a bounded strip at $w=0$ requires $r_F/W_0$ unbounded along a subsequence. On a time-zero strip this is impossible. It can occur for translated future readings. Replacing these by their cut representatives in a Markov realization can destroy the strip support. Likewise, a linear combination of many widely separated strips need not satisfy any common width bound. Totality of the union of strip spaces does not make (2) uniform on their span.

## 3. Falsifying the late extension on a fixed strip

The following massless control reaches the sharp operator constant through **bounded time-zero readings with a fixed spatial support** by allowing the wait and the reading to vary. Use the continuum free scalar in three spatial dimensions, with duration $\ell=1$ by choice of units. Let $y_*$ be the saddle in AW54. For each integer $N\ge1$, convolve $N+3$ probability measures uniform on the two-sphere of radius $1/(N+3)$ in $\mathbb R^3$. The result $g_N$ is supported in the unit ball and has Fourier transform
$$
         h_N(r)=\left(\frac{\sin(r/(N+3))}{r/(N+3)}\right)^{N+3},
               \qquad r=|p|.
$$
The one-factor transform follows by integrating over the uniform polar cosine. Use the real time-zero Gaussian variable smeared by $\partial_1^N g_N$. Its one-particle density is proportional to
$$
                   |p_1|^{2N}|h_N(r)|^2\,\frac{d^3p}{2r} .
$$
The integral is finite at both ends, since the tail in $dr$ is $O_N(r^{-5})$. One can mollify inside a slightly larger ball and pass in Gaussian $L^2$. For strictly buffered words take a vanishing forward displacement after fixing each $N$.

Wait $w_N=N/y_*$. In polar variables $c=|p_1|/r$, the surviving loss measure is proportional to
$$
   r^{2N+1}e^{-2Nr/y_*}\,dr\quad c^{2N}\,dc
                     \quad |h_N(r)|^2(1-e^{-r}).
$$
The first two factors after normalization are independent, the first gamma of shape $2N+2$ and rate $2N/y_*$, the second with cumulative distribution $c^{2N+1}$ on $[0,1]$. They concentrate at $r=y_*$ and $c=1$. The last bounded factor tends there to $1-e^{-y_*}>0$ by uniform convergence of $h_N$ on compact sets. Therefore the normalized loss concentrates at the two axial saddles. The relative slack $1-d_* D(rc)/(e^r-1)$ is bounded between zero and one and vanishes there. Hence $\Delta_{w_N}/W_{w_N}\to0$.

For each $N$ replace the real linear reading $Y_N$ by $\sin(\varepsilon_N Y_N)$ with sufficiently small $\varepsilon_N>0$. After division by $\varepsilon_N$ this converges in raw $L^2$ to $Y_N$ at fixed $N$. The relevant forms are continuous and the loss is positive, so choose the relative slack within $1/N$ of its linear value. Scaling cancels, and these bounded readings have the same fixed support. By (5) their surviving loss fraction must tend to zero. The dependence on $W_w/W_0$ cannot simply be removed even when all spatial widths are bounded. The control uses the free scalar only, with no implication that Wilson theory contains the same states.

**Next test.** For the Wilson law, control localization in direction 1 of a cut representative of a near-extremizing sequence, with error *in the loss form*. If that representative can be approximated to arbitrarily small relative error by one strip of a fixed multiple of $L$, (2) rules out the sequence by continuity in the loss seminorm. Indeed $\sqrt{Q}$ is a seminorm dominated by $\sqrt{W/d_L}$. The comparison must hold after long waits or for a total linear space, including signed superpositions. Such localization is unproved. Unrestricted spatial wave packets are an explicit danger.

[Finite checks](slice54.py) · [output](SLICE54.txt). The control quadrature below is diagnostic only. It is separate from the concentration proof.
