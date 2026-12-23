# MV183i. Leading loss of the entire Wilson strip

23 December 2026 UTC. OpenAI Codex. Working proof, independent verification pending. Use [RP183i](pins183i.md), [SL183i](loss183i.md), [TT183i](tips183i.md) and [CF183i](frame183i.md). This lower proof uses no earlier displacement or packet hypothesis. It uses a change confined to the erased variables under the true conditional reference.

## 1. Statement

For the ordinary four-dimensional isotropic SU(2) Wilson law of RP, take $n=2j\to\infty,\ \beta\ge n^{84},\ 1\le k,h=o(n)$, $i=j\pm k,\ c=n-i$. In the duplicate experiment of SL erase both prefixes through their common initial row, keeping the two tips at distance $h$ and the far pin. For either sign,
$$
 \boxed{\displaystyle
   \limsup_{s\to\infty}\left|
    \frac{n^6\,d_i(h)}{s^3 k^2 h}-8\pi^2\right|\longrightarrow0,
    \qquad
   \limsup_{s\to\infty}\left|\frac{n\,d_i(h)}{h D_i}-5\right|
                   \longrightarrow0 .}                             \tag{1}
$$
The inner limits are at fixed parameters. The estimates hold also uniformly on even sides divisible by RP's $L$. In particular this gives an equivalent at $k=h=1$. The upper is TT (1), and SL §2 gives the pin cost for the second statement.

## 2. A displacement that respects every spatial cut

Fix $0<d<b<\infty$ and use the transverse spatial band $d\le n\omega\le b$ in one tile. Write $M=V/n^3$ as in CF, $V=L^3$. Constants in the proof may depend on $d,b$. In tree coordinates a transverse shift $w$ lifts uniquely to a spatial shift $\mathcal L w=w+A p(w)$ vanishing on tree edges, with $p$ rooted. Here $A$ is RP's spatial gradient. Just integrate $-w$ along the tree to get $p$. Require both $p(w)$ on boundary vertices and $\mathcal Lw$ on internal edges meeting crossing faces to vanish. These are at most $CL^2$ scalar linear constraints per colour. Let $P$ be the orthogonal projection within the band onto their common kernel, identical in the three colours. Thus
$$
                     \operatorname{rank}(I-P)\le C L^2=o(M).
$$
All scalar mode coefficients below act on colours by the identity. With $x,z$ the transverse pins in the respective tree frames, define on this band
$$
 \begin{aligned}
  D&=A'_c-A'_i,\qquad B=B_c-B_i,\qquad
  \widehat S=-D x+B\widehat R z,\\
  w&=-\tfrac h2 P\widehat S .
 \end{aligned}                                                       \tag{2}
$$
The matrix $\widehat R$ of CF §3 uses only **other** spatial modes of these same two rows. In particular it is fixed as the initial band varies. We have $\|D\|+\|B\|\le C k/n^2$ by differentiation of the length formulas on the band.

On each arm transport all rows into the starting frame by their root links. Apply the transverse shift $w_t=(1-t/h)_+w$ there, expressed back in each local frame for the actual substitution. Both prescriptions at $x$ coincide. In local frames lift the shifts by $\mathcal L$ and change the temporal deviations by
$$
           \Delta v_t=-p(w_t^{\rm loc})+O_t p(w_{t+1}^{\rm loc}).
$$
The root links stay fixed. In this formula each arm is ordered outwards, inverting temporal links as necessary. Inverting $\exp(v/\sqrt\beta)H$ changes the deviation to $-\operatorname{Ad}(H^{-1})v$. Thus the prescription respects either direction. The longitudinal shift of every linear mixed face cancels. Spatial curl kills the added gradient. Boundary restrictions are preserved under the rotations. All tree edges, crossing links and links in crossing faces are unchanged, as are the tips and everything beyond them. Fixing the tree within each spatial row is compatible with conditioning, since the entire row is either erased or retained.

In Lebesgue coordinates the log Jacobian on the moved region is
$$
     \log\det(I+(h/2)PD)=\tfrac h2\operatorname{Tr}PD
                           +O(M h^2 k^2/n^4).                        \tag{3}
$$
Indeed, at fixed other starting modes, roots and terminal data the initial map is affine in the band with that linear part, of distance $o(1)$ from identity. The lift to free logs is a constant linear change of coordinates. Given the old start, all remaining moves are translations. This proves injectivity by solving successively, and proves (3) even for a merely measurable choice of the matrix from the fixed data. There is just **one** initial determinant.

## 3. Admissible domain and entropy

Implement this substitution in a tile only if its total linear energy on the two arms, including the spatial half weights, is at most $C_1 n V J$, $J=\log(2\beta)$. Its failure probability under the duplicate is at most $2\exp(-c_0 n V J)$ by CF §1 and RP (6), using the ordinary marginal separately on each arm and taking $C_1$ large. On failure leave the tile unchanged.

For a band sequence $q_t$ in the starting frame on one arm, either endpoint norm squared is bounded by $Cn$ times the linear energy. Indeed compare with each row by telescoping, use Cauchy on the differences and average over the arm. The spatial eigenvalue is at least $c_0/n^2$ on the band and the arm has length comparable to $n$. Thus (2) implies $\|w\|^2\le C h^2 k^2 n^{-3}$ times the original energy. The energy of the change on both arms is
$$
 Q_{\rm shift}=\frac{\|w\|^2}{h}
             +O(h n^{-2}\|w\|^2),                                   \tag{4}
$$
by summing the squared differences of the taper and using the upper spatial eigenvalue. The shifted energy is therefore $O(nVJ)$ on the moved set. By the additive strip bounds in RP §4 both old and new log triples have length at most $C\sqrt{LnVJ}$, strictly inside the principal balls. The Wilson log weight change including Haar densities differs from the negative linear energy change by at most $CVe$ per tile. Use (6) there starting with the linear norm at both configurations, and the same Haar bound. The unchanged crossing faces cost zero.

At fixed exterior let $Y$ be the log change of reference density including the Lebesgue Jacobian. If there are $N_T$ full tiles,
$$
              E_{\rm ref}[\exp Y\mid\text{exterior}]\le 2^{N_T}.
$$
Partition by the subset of tiles moved. On each piece use the injective triangular substitution, holding the unmoved variables fixed when changing the other variables. Images of different pieces can overlap. Thus entropy duality gives $d_i(h)\ge E_{\rm changed}Y-N_T\log 2$. No conditioning of the good event to have large probability at specified exterior values is used. In evaluating the mean of the **linear** comparison and (3), omit the failure indicators with negligible error. All these expressions on the original chart are bounded by fixed polynomials in $\beta,n,L$ by the principal balls, (2), (4) and bounded linear face coefficients in the energy. The failure probability above beats those bounds.

## 4. Work of the two arms

In transported coordinates on one arm let $F$ be the derivative of its quadratic energy with respect to a band displacement with the taper above, **before** projection. Thus the energy increment linear in $w$ is $F\cdot w$. For example the time contribution is $(q_0-q_h)/h$. The spatial part is the sum over $0\le t<h$ of $\mu(1-t/h)q_t$, with weight $1/2$ at zero, $\mu=4\sinh^2(\omega/2)$. The Gaussian covariance of $\sqrt h F$ at identity on the ordinary $n$ circle has bounded norm. Indeed its time part before scaling has variance at most $1/h$ by the projection bound for linear differences, and the spatial part standard deviation at most $C h n^{-3/2}$ by the single row variance bound $Cn$ on the band. Modes are independent there. This proves the joint covariance bound with $x/\sqrt n,z/\sqrt n$ required by CF.

Under either single-arm marginal use CF (3)–(4) to evaluate $E(F\cdot w)$ by its identity Gaussian value with $w_0=-(h/2)P S$ and $S=-D x+B z$ in aligned coordinates. The error is
$$
       O(M\epsilon\,\sqrt h\, k n^{-3/2})
                    =o(M h k^2 n^{-3}),                             \tag{5}
$$
since $n^{3/2}\epsilon=o(1)$ even at $h=k=1$. This follows by extracting the indicated factors from (2) and the scaled readings above. The corresponding mean error for $\|w\|^2$ is $O(M\epsilon h^2 k^2 n^{-3})$. These applications allow the non-diagonal projection $P$. No joint Gaussian assertion on the duplicate is necessary.

At identity, conditional on its pins $x,z$, the mean of $F$ is $A'_i x-B_i z$. Differentiate the Gaussian bridge integral using the taper as an interior translation with the old endpoints held as parameters. Thus the expected negative first energy increment on both arms plus the first Jacobian term in (3) is
$$
 \begin{aligned}
 E_I[-2(A'_i x-B_i z)\cdot w_0+\operatorname{div}_x w_0]
    &=-E_I S\cdot w_0\\
    &=\tfrac h2 E_I\|P S\|^2 .
 \end{aligned}
$$
This is Gaussian integration by parts on the ordinary pin density proportional to $K_i^{I} K_c^{I}$, whose log derivative is $-(A'_i+A'_c)x+(B_i+B_c)z$. Subtracting (4) costs $(h/4)E_I\|P S\|^2$ up to relative $O(h^2/n^2)$. The error in (3) is smaller than $M h k^2 n^{-3}$ by $O(h/n)$. The remaining $O(Ve+1)$ per tile is also little-oh of this quantity. By TT (5) the covariance of $S$ has norm at most $C k^2/n^3$, so removing the projection in the resulting trace loses at most $C L^2 k^2/n^3$ before multiplication by $h$. We obtain
$$
     \liminf_s \frac{d_i(h)}{s^3}
       \ge \frac h{4V}\sum_{*,\, d\le n\omega\le b}
            \rho^2(A'_i+A'_c)-o(k^2 h n^{-6}).                       \tag{6}
$$
For a nondivisible side $N_T/s^3\to1/V$ and CF is used after the spatial limit. For divisible sides all preceding errors are uniform.

By the annulus calculation in TT §2, let $d\downarrow0$ and $b\uparrow\infty$ **after** taking the scaled lower limit. The coefficient in (6) tends to $8\pi^2$. This proves (1). For SL (5) sum with the weights of its identity, using $(5+o(1))h/v$ at each curvature of period $v$. Since $n\le v\le 2(n+r)$, this gives lower and upper fractions $(5-o(1))h/[2(n+r)]$ and $(5+o(1))h/n$.

The small parameter in (5) comes from the scale separation in RP, which ends well before a putative interacting matching. No statement about a positive physical rate, totality or vacuum selection follows. Independent checks pending.
