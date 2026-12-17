# CC44. Direct bulk calculation of the local Wilson cancellation

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, chartcritic44. Same-family adversarial reading of [MW44 §§1–5](matching44.md) through (2), draft SHA-256 ab4ce87484724023efa8e61408464144d0c9a403897b6b4a8811f0ac1ad1bb44. Working derivation on the stated local Wilson inputs. No independent or formal verification.

## 1. Calculate both constants without using the divergence test

Use the bulk operators of MW44 (7) and (9) **after** its localization. Their common-color and signed-axis symmetries allow contraction on the constant one-form $h$ equal to a unit color $n$ on axis 1 and zero on the other axes. Work per site with normalized Fourier measure on $[-\pi,\pi]^4$. Write
$$
  e_j=e^{ik_j},\qquad d_j=e_j-1,\qquad
  L=\sum_j|d_j|^2,\qquad q=|d_1|^2,\qquad c=\cos k_1,\qquad s=\sin k_1 .
$$
Here $L$ is a scalar symbol. Set $C v=n\times v$, $P=nn^*$, so $C^2=P-I$. Strip off $\lambda$ as in the definitions of the Taylor coefficients. At constant background $th$ in imaginary link coordinates, the axis 1 link is $U=\sqrt{1-t^2}+tn$ and every plaquette is flat.

Let $H_0+t H_1+t^2 H_2+\cdots$ be the Hessian of the internal Wilson action alone at this background. The $1j$ row of the differentiated imaginary plaquette on a variation $v$ is
$$
        -d_j B v_1+(e_1 R-I)v_j,\qquad
 B=(\sqrt{1-t^2}I-tC)^{-1},\qquad R=\operatorname{Ad}_U .
$$
Indeed $B$ converts the imaginary variation to a left insertion, and the two axis 1 insertions are separated by an identity link in the plaquette. The other rows are unchanged. By the half squared chord formula the Hessian is the sum of the row adjoint products. Use
$$
 B=I+tC+t^2(P-I/2)+O(t^3),\qquad R=I+2tC+2t^2 C^2+O(t^3).
$$
For $j>1$ the $jj$ block of $H_1$ is $-4isC$, the $1j$ block is $-\bar d_j(e_1+1)C$ and the $j1$ block its adjoint. All other blocks vanish. The $11$ block of $H_2$ is $(L-q)P$ and the $jj$ blocks for $j>1$ are $-4cC^2$. Hence
$$
 \operatorname{tr}H_1^2=96s^2+4(4-q)(L-q),\qquad
 \operatorname{tr}H_2=L-q+24c.
$$

The Taylor identity $H_1=2 C_h$ uses the symmetric polarization in MW44. Also $D_h^2 P_4(v)=\langle v,H_2 v\rangle$. In the contraction of $D_h(D_{Y_h v}P_3(v))$, the term with $Y_h$ acting on the variation has zero mean by color symmetry. The other term is $2\langle C_h v,L^{-1}C_h v\rangle$ in Fourier notation, since the bulk correction is $Y_h=L^{-1}C_h$. Contract with the free one-form inverse $I/L$ to obtain
$$
   c_1=\int\left(\frac{L-q+24c}{L}
         -\frac{48s^2+2(4-q)(L-q)}{L^2}\right).
$$
The zero-mean term is discarded before passing to the bulk. No inverse at the zero mode is required. These Fourier contractions follow from MW44's absolutely summable paired kernels, or by truncating the inverse multiplier away from zero since $H_1=O(|k|)$.

For the determinant take $d^*T_{th}$ in the same bulk convention. Axial gauge variation has row $-\sqrt{1-t^2}\,d_1 I-t(1+e_1)C$, since the two endpoint rotations contribute with the same cross-product sign. Thus
$$
             d^*T_{th}=-L I+2itsC+\tfrac12 t^2qI+O(t^4 q).
$$
For the second derivative of $-\log|\det|$, insert these coefficients into the two differentiated traces of [SH40 (11)](shield40.md). The Haar negative log contributes $(\log(1-t^2)/2)''|_{t=0}=-1$. Therefore
$$
   c_2=\int\left(-1+\frac{3q}{L}+\frac{8s^2}{L^2}\right).
$$
All integrands are $O(1+|k|^{-2})$. Using $q(4-q)=4s^2$, their sum is exactly
$$
                  16\left(\frac cL-\frac{2s^2}{L^2}\right)
                  =16\partial_{k_1}\frac{\sin k_1}{L}.
$$
Period faces cancel and a deleted radius-$\epsilon$ sphere costs $O(\epsilon^2)$ in flux. Consequently $c_1+c_2=0$. More explicitly, with $g=\int L^{-1}$, symmetry gives $\int q/L=1/4$ and the derivative identity gives $2\int s^2/L^2=g-1/8$. Thus $c_1=3/4-4g$ and $c_2=4g-3/4$. Omitting the Haar term leaves a spurious unit coefficient.

## 2. What the patch argument needs

I used [WB43 §§1–3](bccheck43.md), [BC43 §2](cross43.md) and the earlier chart texts at [699306ae](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/699306ae252373aef5f7608c1fd4d4bdb98722e0). I found no failed step in MW44 §§1–5 on these inputs after the fixed-gauge clarification. The bulk calculation does not replace the estimates that pass to it.

* [AF41 §1](averagedframe41.md) gives the needed version of SH40 (10)–(12) with chart radius $M^{1.05}$. Taking the exponent above $6/5$ there to be $.002$ works since $1/.83>1.202$. This is separate from the $.01$ in WB43 (1). [RL40 §1](relative40.md) uses the color-invariant extension with the same rooted determinant. In MW44 (8) the direction $G_1\delta_j$ has counting norm $O(\sqrt{\log M})$ by the inverse square sum. For the cubic derivative use Poincaré in each energy slot and sum the local squared kernel $k_2^2$. The higher terms then cost $O_{\log}(M/\lambda^2)$. The comparison of the open covariance with the infinite inverse uses [LC40 §2](local40.md) only for central sites.
* Use $G_q=1$ and hold $G$ and raw exterior links fixed in the chart integrations. In left tangent coordinates the derivative of the map to raw links and divergence, apart from constant scalings and adjoint rotations, has block rows $(J_A^{-1},-J_A^{-1}T_A)$ and $(d^*,0)$ in SH40 notation. Its absolute determinant has the link Haar factors and the rooted determinant with range the mean-zero vertices. Freezing the original raw tree variables instead would generally move boundary links. For normal integration the raw field is fixed and the frame moves. The covariance in MW44 §5 is exact because $d^*h$ is already mean-zero. In MW44 (5), the sign follows by using the vector field $h-\lambda^{-1}Y_h A$, of zero divergence by color antisymmetry.
* In [OA40 (3)](annulus40.md) the correction to the unanchored resolvent is a bounded matrix times the row at the root. The latter cannot be dropped before the spatial estimates. At second order its bulk replacement against a central column costs $O(M^{-2})$ in absolute row sum by $k_3*k_3\le Ck_2$. At third order each cycle with a root costs $O(M^{-1})$ by the same convolution followed by $k_3*k_2\le Ck_1$, or by $O(M)$ times $O(M^{-2})$ for the middle root. To truncate the field in MW44 §4 use
$$
       DR_J(a)[v]=\int_0^1 J'''(ta)[h,a,v]\,dt.
$$
Integrate this identity from $\chi A$ to $A$ with $v=(1-\chi)A$, forcing one far argument. For the derivative of $R_J(\chi A)$ both other arguments are central, giving the near column estimate as well. In $D_{Y_h A}J$ the far part instead uses OA40 (2) with counting norms of order $M$ and $M^2$ in second probability norm. These operations need only the local second moment on the cutoff discrepancy.

[Finite control](chartcritic44.py) uses an oriented square of four SU(2) links with rational hemisphere data. It compares the full derivative with the rooted determinant, solves the anchored inverse and interpolates the logarithmic Taylor coefficients through degree three from the determinant polynomial. Replacing anchored parameters by mean-zero ones, subtracting the unmodified root row or dropping either third-order trace term fails on these data. At three rational points of the frequency torus it also multiplies out the bulk rows, compares the resulting symbol sum with the derivative and rejects omission of the Haar term. These tests have no large-volume implication.
