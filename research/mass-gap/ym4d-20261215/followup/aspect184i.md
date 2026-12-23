# LA184i. Adjacent pressure curvature in long spatial boxes

23 December 2026 UTC. OpenAI Codex. Working argument on the ordinary four-dimensional SU(2) Wilson integral. Uses the coordinates and determinant identities of [CT158i §§2–3](torus158i.md) and the pressure comparison [AX158i (4)–(5)](extend158i.md). The issue here is **polynomial** aspect. The result is for short periods. No independent verification.

## 1. Estimate

Write $Z_{s,t}$ for the raw integral with spatial side $s$, time period $t$, probability Haar and action $\beta(1-\operatorname{ReTr} U_p/2)$ per face. Put $J=\log(2\beta)$ and $\lambda=\sqrt\beta$. Let $n\to\infty$, $\epsilon>0$ fixed. For $\beta\ge n^{12+\epsilon}$, $s\ge L=\lceil n^{5/3}J\rceil$, and **every** integer $1\le k=o(n)$,
$$
 \boxed{\displaystyle
 \frac1{s^3}\log\frac{Z_{s,n-2k} Z_{s,n+2k}}{Z_{s,n}^2}
           =\left(\frac{16\pi^2}5+o(1)\right)k^2 n^{-5}.}          \tag{1}
$$
In particular this holds with space first. One can use the normalized transfer heat since terms linear in time cancel. The exponent on $\beta$ is a sufficient condition. [SQ160i §5](pressure160i.md) reaches smaller couplings for a leading heat. Its stated error in that use does not justify two adjacent differences.

Here is the more general estimate used below. Take $t\asymp n$, spatial sides in $[L,2L]$, $L\ge n$, four-volume $M$, $R=\max(1,L/t)$, $H=(1+R+\log L)^{1/4}$, $e=\sqrt{MJ}/\lambda$. Suppose for some fixed $\gamma>0$,
$$
         M+ RL\sqrt M+ H(1+H/t)L^{3/2}\sqrt M \le C\lambda^{1-\gamma}.
                                                                    \tag{2}
$$
Then, with $D$ the product of nonzero scalar Laplace eigenvalues and $c_\beta=(2\pi/\beta)^{3/2}/(2\pi^2)$,
$$
       \log Z=\log\left(c_\beta^{3(M-1)}M^{3/2}D^{-3}\right)+O(J).
                                                                    \tag{3}
$$
For sides $s_i\ge L$ the corresponding statement per spatial volume is
$$
       (\textstyle\prod s_i)^{-1}\log Z=t b_\beta+6 I(t)+O(J/L^3),    \tag{4}
$$
with $b_\beta=3\log c_\beta-3\int\omega\,d\nu$,
$I(t)=-\int\log(1-e^{-t\omega})\,d\nu$, $\omega=2\operatorname{asinh}\sqrt{\sum_i\sin^2(p_i/2)}$ and $d\nu=d^3p/(2\pi)^3$ on the spatial frequency cube. All powers of logs below are absorbed by the fixed margin in (2).

## 2. Covering small action at long aspect

Use CT's unit quaternions, face chords $F$ and ordinary transverse space $S$ of mean-zero link arrays with $d^*Y=0$ for the forward gradient $d$. Norms use counting measure. Discard $\|F\|_2>K e$ at cost at most $\exp(-K^2 M J/2)$ in the raw integral. The cap bound in CT costs $\exp(-C M J)$ from below. We permit overcounting by a polynomial in $\beta$ for the upper. Choose a translated origin and, after moving there, central sign flips on wraps making the axis holonomies $h_i$ have nonnegative real part.

Here are two changes to CT's rough estimate. For a nonwrapping link, commuting the last edge of a tree path back through the later coordinate runs uses at most $CL$ faces. For a wrapping edge in direction $i$ the additional move of the full run uses at most $Cn_i L$ faces, where $n_i$ denotes that side. Such links have fraction $1/n_i$. For any list of $A$ faces, the mean over translations of the squared sum of their chords is at most $A^2\|F\|_2^2/M$. Thus the total squared error from the tree representative with identity interior and wraps $h_i$ averages at most $C L^3 e^2$. Use the same averaging with $A=n_i n_j$ for each holonomy commutator. By summing the normalized bounds, one origin works simultaneously. Wrap signs preserve these estimates. For $q_i=\exp(b_i)$, $b_i=(\log h_i)/n_i$ one has
$$
 |b_i\times b_j|\le C e/\sqrt M,\qquad
             \|U-q\|_2\le C L^{3/2}e=:r                           \tag{5}
$$
in some gauge. Indeed the commutator chord is twice the cross product of the imaginary parts in norm. The logs of $h_i$ have length at most $\pi/2$. The constant tuple has the same axis loops and face chords at most $Ce/\sqrt M$. Apply the same tree lists to it and undo its tree gauge, proving (5).

For nonzero frequencies let $u_i=\exp(ip_i)-1$. Then
$$
 M^{-1}\sum |u|^{-2}\le C,\qquad M^{-1}\sum |u|^{-4}\le C H^4 .
$$
For the first bound sum over nonzero spatial triples alone using three-dimensional shells, then handle spatial zero by $Ct^2/M$. For the second, temporal zero costs $C L^4/M$. At nonzero temporal index $j$ in least representatives the spatial average is at most $Ct/|j|$ by shells, including the zero triple since $t\le C L$. Hence for any mean-zero field
$$
       \|\phi\|_\infty\le C\|d\phi\|_2,\qquad
       \|\phi\|_4\le C H\|d\phi\|_2 .                               \tag{6}
$$
Use Fourier Cauchy for the first, Fourier Hausdorff–Young and Hölder with exponents $2,4$ for the second. These hold componentwise for $Y\in S$ using ordinary curl for $dY$.

Use CT (2), $U_i(x)=g_x e^{Y_i(x)}q'_i g_{x+i}^{-1}$ with $q'_i=e^{B_i}q_i$. In local inversion take $g=e^\phi$ of mean-zero log. Count $B$ in its constant link norm $\sqrt M |B|$. Put $D_q\phi=\operatorname{Ad}_{q_i}\phi(x+i)-\phi(x)$ on links. **Use the linear output itself as input coordinate**
$$
                      Z=-D_q\phi+B+Y.
$$
The real-part bound in CT §2, $\operatorname{Re}d^*D_q\ge c|u|^2$, gives a unique decomposition and $\|d\phi\|_2+\sqrt M|B|\le C\|Z\|_2$ by projecting off $S$ at nonzero frequencies and taking the mean. There is no comparable aspect-free bound required on $\|Y\|_2$. With $A=1+H/t$,
$$
          \|D_q\phi\|_4+\|Y\|_4\le C A\|Z\|_2
$$
by (6), $|q_i-1|\le C/t$ and $\|d\phi\|_4\le\|d\phi\|_2$. In the output log relative to $q$ the pointwise formula is
$$
       \log(e^{\phi_x}e^{Y_i(x)}e^{B_i}e^{-\phi_x-(D_q\phi)_i(x)}).
$$
On $\|Z\|_2\le C' r$ its nonlinear remainder has derivative of norm at most $C'' H A r$ in $\ell^2$. Indeed the derivative in the first argument vanishes when the last three arguments vanish. Use the sum of their lengths times the variation of the first, and the sum of all four lengths times variations of the other three, by bounded second derivatives on small balls. Each product uses two fourth norms, and $A\le C H$. This proves the bound including variations through the linear decomposition. By (2) it is $o(1)$. Contraction against the target log in (5) gives a representation with $\|Z\|_2\le C'r$ for large enough fixed $C'$. Absorb a common vertex rotation by conjugation to pin $g_0=1$. The final angles $a_i=n_i\log q'_i$ have length at most $\pi/2+o(1)$ since $Lr/\sqrt M=o(1)$.

Project the original $b_i$ onto the axis of a longest $b_i$. The per-link difference from a commuting tuple is at most $C\sqrt{e/\sqrt M}$ by taking the lesser of the longest length and the cross bound divided by that length. Adding the $B$ changes this by at most $C r/\sqrt M$. Both errors are $o(1/L)$ by (2). At the commuting tuple the CT face derivative $L_q$ on $S$ has least singular value $\ge c|u|$ on each nonzero frequency by the wedge calculation in CT §2. The symbol is Lipschitz in the four **link** logs with absolute constant. Thus the same lower holds, with smaller constant, at $q'$. The nonlinear face remainder is bounded by
$$
   C\|Y\|_4^2\le C A r H\|dY\|_2=o(1)\|dY\|_2.
$$
The linear term is orthogonal to the constant. Dropping primes on the final tuple gives the chart bounds
$$
       \|F^0\|_2+\|L_qY\|_2+\|dY\|_2\le C_K e,\qquad F^0=F(q).       \tag{7}
$$

## 3. Integrating the chart

Take the region (7), $|a_i|<\pi/2+1/10$. On the whole region the projection using the **final link logs** gives a commuting tuple $q^c$ at distance
$\delta\le C\sqrt{\|F^0\|_2/\sqrt M}=o(1/L)$ per link. Thus the singular value lower persists along the segment in link logs. The upper $\|Y\|_2\le C L e$ holds. In CT (6)–(9) we have uniformly
$$
          \log(j(a,Y)/j(a,0))=o(1),\qquad
            |\log K(a)-\log K(a^c)|\le C M\delta^2=o(1).             \tag{8}
$$
For the first assertion normalize vertex columns by $|u|^{-1}$. The inverse at zero has norm $O(R)$ by the decomposition above and $\|D_q\phi\|_2\le CR\|d\phi\|_2$. The differential change has Hilbert–Schmidt norm at most $C\|Y\|_2$, since the squared row norms of the shifted inverse gradient multiplier are bounded by the first frequency sum in §2. The other columns are pointwise changes $O(|Y|)$ on orthonormal subspaces. After inversion the bound $CRLe=o(1)$ follows from the second term of (2). The linear trace vanishes by translation invariance and zero mean. The terms from the pointwise Taylor remainder in the trace cost at most $C\sqrt M R\|Y\|_\infty\|Y\|_2\le C\sqrt M RL e^2=o(1)$ by (6). The higher trace powers cost $O((RLe)^2)$. For the second assertion use the projected vertex block $u^*D_q/|u|$ and the face block $L_q$ on $S$. Each has smallest singular value $\ge c|u|$ and two bounded link-log derivatives. The second log volume derivatives cost $C/|u|^2$ per block. This follows by differentiating the Gram determinant in a domain basis making the block isometric at the differentiation point, with basis change of norm $\le C/|u|$. Sum and use the half-turn cancellation of the first derivative at the projected tuple. CT (8),(10) give $K(a^c)\le C R^4$.

Set $T=\lambda\|F^0\|_2$, $X=\lambda\|Y\|_\infty$. The absolute action error from replacing the action by $(T^2+\lambda^2\|L_qY\|_2^2)/2$ is at most $C M\sqrt J X^2/\lambda$. Indeed the remainder in the unscaled faces costs $C\sqrt M\|Y\|_\infty^2=O(e)$ on (7) by (2),(6). In the centered Gaussian on $S$ with this linear energy, even with precision reduced by a factor two, each scaled component has bounded variance by (6) and the singular value lower. The exponential of the error bound therefore integrates to $1+o(1)$ by a union bound over $O(M)$ coordinates and (2). This also holds for the normalized Gaussian of any larger precision.

Now apply CT (6) with the Gaussian integral, as in CT (11). The polynomial number of origins and signs, bounded angle volume and (8) give the upper in (3) by the change of variables formula with multiplicity. For the lower use a single origin and no wrap flips. Restrict to $|a_i|\le\beta^{-2}$ and $\|L_qY\|_2\le C e$ with fixed $C$. There $T=o(1)$ and $K(a)=1+o(1)$ by the same Hessian bound at zero. The Gaussian mass tends to one and the angle volume costs $O(J)$ in log. For injectivity, a pinned gauge connecting two such fields has gradient of norm $O(Le+\sqrt M\beta^{-2})$ by the link equation and is uniformly near identity by (6) applied after subtracting its mean, then pinning. Factor out its constant rotation as in CT §2. Its mean-zero log has gradient of the same order by Lipschitz continuity. Both representations now lie in the contraction ball based at identity, since the two constant link norms and $\|Y\|_2$ are $O(Le+\sqrt M\beta^{-2})=O(r)$ there. Uniqueness and pinning prove injectivity. This gives (3).

## 4. Taking the differences

At the eight spatial choices $L,2L$ use AX (5) in (3), then AX (4) in each spatial direction, giving (4). For the $L$ in §1, $M=O(n^6 J^3)$ and the last two terms of (2) sum to $O(n^{17/3}J^C)$, so a fixed margin exists. The error $J/L^3=o(n^{-5})$. Finally
$$
 t^5 I''(t)=t^5\int \omega^2\frac{e^{-t\omega}}{(1-e^{-t\omega})^2}d\nu
 \longrightarrow \frac1{2\pi^2}\int_0^\infty x^4
                     \frac{e^{-x}}{(1-e^{-x})^2}dx=\frac{2\pi^2}{15}.
$$
Rescale $p$ by $1/t$, use $\omega\asymp|p|$ for domination and sum the positive exponential series. Integrate $I''$ against the triangle of mass $(2k)^2$ in the second difference. This proves (1).

**Prior and limits.** [Selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round184i.md). Additional screen on long spatial directions, anisotropic tori and pressure curvature in the lane, plain main research/mass-gap and research/ym4d, open PRs and literature. [Sourav Chatterjee, abstract](https://arxiv.org/abs/1602.01222) discusses the leading free energy at weak coupling. No external error estimate used. This argument makes no fixed-coupling tail claim.
