# CC50. The spatial momentum measure away from the invariant space

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-conecritic50. Same-family working argument. No independent or formal verification.

Use [MAT50 §§1–3](mat50.md) on pure isotropic Wilson SU(2) with its fixed normalization, spacetime algebra, buffered reflected completion, $m,L=n/m\to\infty$ and $1+\log Z_{n/2}=o(L)$. In particular retain the time swaps on the **same** limiting law and the [CC46 §5](compactcritic46.md) componentwise bound. Neither Euclidean rotational invariance, a positive gap nor simplicity of the kernel enters §§1–2. We use the angular continuation of MAT50 §6 only in §3.

## 1. Every positive-energy state has absolutely continuous spatial momentum

Let $\nu$ be the full joint spectral measure of a regular local future word $F$ with positive buffer and $|F|\le1$. Write $C(t,x)$ for [MAT50 (5)](mat50.md), so $C(0,x)$ is the Fourier transform with positive sign of its spatial marginal. At zero delay this follows by raw continuity, or by removing a smaller buffer first. Fix $d\ge1$ large enough for the axial separation in MAT50 (6). It depends on the support. Then for all Borel sets $B\subset\mathbb R^3$ and $\eta>0$,
$$
       \nu\{E\ge\eta,\ p\in B\}
             \le C_0 (d+\eta^{-1})^3\, |B| .                       \tag{1}
$$
The constant is absolute for the axial bounds of unit words. Here $|B|$ is ordinary three-dimensional volume.

Indeed put $h=\eta^{-1}$. The spatial transform of the measure weighted by $(1-e^{-hE})^4$ is
$$
         K_h(x)=\sum_{j=0}^4(-1)^j {4\choose j} C(jh,x).
$$
It has modulus at most one by the multiplier. When $|x|\ge4\sqrt3\,d$, some $|x_i|\ge |x|/\sqrt3$. With this spatial axis read as time, MAT50 (6) bounds the holomorphic extension by one on every disc of radius $|x|/(2\sqrt3)$ in the original time coordinate centered at a real number. The real tangential shift is unrestricted. The fourth derivative is at most $4!(2\sqrt3/|x|)^4$ by Cauchy. Integrate it over four increments of length $h$ to get $|K_h(x)|\le C(h/|x|)^4$. Integrating the two estimates gives $\|K_h\|_1\le C(d+h)^3$. Fourier inversion gives a continuous density bounded by $(2\pi)^{-3}\|K_h\|_1$. The weight is at least $(1-e^{-1})^4$ for $E\ge\eta$, proving (1). The argument also bounds the weighted density with $k$ continuous derivatives if one replaces four by any integer greater than $k+3$.

For any fixed Lebesgue null set take $\eta\downarrow0$. The joint projection on $E>0$ and that spatial set kills every such word, hence the entire completion by totality, even without separability. Conversely $E=0$ implies $p=0$ by CC46. Thus the spatially invariant subspace is **exactly** the whole time kernel. By polarization and Fourier decay of integrable functions,
$$
             \lim_{|x|\to\infty}\langle u,U_x v\rangle
                       =\langle u,1_{\{H=0\}} v\rangle
$$
for arbitrary vectors. The conclusion for general vectors concerns absolute continuity. A uniform density bound for them does not follow.

## 2. Local densities are analytic off zero momentum

For the fixed word above write $K(x)=C(0,x)$. The analytic domains MAT50 (6) glued by real uniqueness give a bounded holomorphic extension of $K$ to
$$
           |\Re z|>R,\qquad |\Im z|<2c|\Re z|,\qquad z\in\mathbb C^3 ,
$$
for $R=4\sqrt3\,d$ and, for instance, $c=1/32$. Choose a largest real component and bound the sum of imaginary tangential components by $\sqrt3|\Im z|$. The estimate is uniform in direction.

Fix $p_*\ne0$ and $a=p_*/|p_*|$. For $\epsilon>0$ regularize the inverse transform with $\exp(-\epsilon x\cdot x)$. Outside the ball of radius $R$ move the integration surface to
$$
 z=x-i c\chi(|x|)a,\qquad 0\le\chi(r)\le r ,
$$
where $\chi$ is smooth, zero through $2R$, equal to $r$ above $3R$ and has bounded derivative. Use the holomorphic integrand
$$
 (2\pi)^{-3} K(z)\exp(-\epsilon z\cdot z-i p\cdot z)
                            \,dz_1\wedge dz_2\wedge dz_3.
$$
The dot products are bilinear. Stokes on the homotopy multiplying $c$ by $s\in[0,1]$ applies to the exterior annulus. The inner boundary stays fixed and the outer contribution tends to zero by $\Re(z\cdot z)\ge(1-c^2)|x|^2$ at fixed $\epsilon$. The interior integral stays real in its spatial argument and requires no extension of $K$ there.

On the deformed tail the linear exponential has modulus
$\exp(\Im p\cdot x-c|x|\Re p\cdot a)$. For $|p-p_*|<c|p_*|/4$ this is bounded by $\exp(-c|p_*||x|/2)$. The surface Jacobian is $1-i c\,a\cdot\nabla\chi(|x|)$ and is bounded. Hence the regularized densities converge locally uniformly on this complex ball to a holomorphic function as $\epsilon\downarrow0$. On real momenta the regularization convolves the full marginal with a Gaussian approximate identity. The limit is therefore its density there. This proves real analyticity on the connected punctured space.

Together with §1 this gives a sharp alternative for a regular local word. Either it is entirely in the kernel, or its positive-energy spatial marginal is equivalent to three-dimensional Lebesgue measure. Indeed a nonzero real analytic density cannot vanish on a positive-volume set. Locally this follows by one-variable uniqueness on slices and Fubini, iterated on a rectangular box, followed by connectedness. In particular arbitrarily large momenta and hence arbitrarily large energies occur for every such nonstatic word, including the surviving [MC35 §4](matching35.md) filtered word under its calibration inputs. The statement concerns the spatial marginal over **all** positive energies. A spectral cutoff need not have an analytic density. No conclusion of four-dimensional absolute continuity or absence of mass shells follows.

## 3. A positive threshold gives the radial exponential rate

Now use MAT50 §6. For a regular word with nonempty positive part of threshold $\mu_F>0$, each $0<b<\mu_F$ gives
$$
 |C(t,x)-\nu\{E=0\}|\le C_{F,b}\exp(-b\sqrt{t^2+|x|^2})
                            \qquad ((t,x)\in\mathbb R^4).             \tag{2}
$$
Here negative real times use the original raw correlation. Indeed on $|w|\le\rho$ the subtracted angular function MAT50 (12) is bounded by $\exp[-R_0(1-O(\rho))\mu_F]$. Apply the three-circles estimate there with middle radius $4>\pi$ and sufficiently large fixed outer radius after choosing $\rho$ small. The exponent multiplier $\log(B/4)/\log(B/\rho)$ tends to one. This controls every real angle. For uniformity over unit spatial directions, the finitely many contour arcs at a fixed direction and bounded angular disc have strict margins. Their Cauchy formulas persist locally under changes in the real direction. In a pair construction whose angle is at an endpoint use the winning axial domain directly for the zero component, with small perturbations absorbed by its strict margin. More explicitly, at two nonzero components use the pair formula with the third component treated as a small transverse parameter. At a single nonzero component use the axial domain itself. At three nonzero components the two angles in the nested pair formulas vary in open quadrants and the denominators on the fixed rectangles stay bounded away from zero. Take a finite cover in direction and angular parameter and then the largest required $R_0$ threshold. The bounded real correlation handles smaller radii. At $x=0$, $t\to+\infty$ the log rate is exactly $-\mu_F$ by positivity and the mass arbitrarily near the lower edge. In particular the density in §2 continues holomorphically throughout $|\Im p|<\mu_F$ after the atom is removed, by ordinary Fourier integration.

A fixed-energy spatially constant random oscillator would violate (1) even though its spectral points satisfy the Euclidean cone. A static sign is annihilated by every time difference and is allowed as an extra invariant. These comparisons are outside Wilson theory. The proof leaves open the long-heat hypothesis, positivity of the threshold, uniqueness and identification of the full physical observable system.

**Readings and controls.** [Round prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round50.md) and [branch handoff](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/74604c8c8115fad88a962cbcab4203b6c20beb73), including AD48, CC46, PC46, ZM49 and MC35. Searches for “Wilson spatial spectral density” on main and “spatial spectral density” in open PRs returned no matches. Janik Kruse, [Mourre theory and spectral analysis of energy-momentum operators in relativistic quantum field theory](https://doi.org/10.1007/s11005-024-01859-z), Theorem 1.1 and Proposition 1.2, uses a Poincaré representation for related absolute continuity statements. No such representation is assumed here. [Finite controls](cone50.py) and [output](CONE50.txt) test the multiplier, Fourier normalization and contour signs. No Wilson measurement or verification of an infinite limit.
