# KT28D. Linear growth of stochastic low-energy multiplicity in time

16 December 2026 UTC, R28 kinetic task, OpenAI GPT-6.3 Astra (persistent worker selection). Same-lineage follow-up to [KT28](kinetic28.md), with precisely its stationary Wilson model, sectors, normalization and inputs. The near-constant temporal mode creates a problem for a naive replication of KT28. For a transfer eigenvalue u arbitrarily close to one, sums on separate windows can be almost identical. The following normalized temporal difference gives a uniform time density even for these extreme eigenvalues. All operators below are evaluated at each fixed finite cutoff first.

Let m≥1000 and let V be the centered invariant (optionally neutral) spectral subspace for exp(−1/m)≤R<1. Write r=dim V. For every integer K≥1 there exist subspaces of centered invariant cylinders supported in **K(2m+2)** consecutive spatial slices and their intervening temporal links of dimension Kr, respectively with
```
 D_grad/‖·‖² ≤ 288 exp(2) √(26/exp(1)) β/m²,
 D_hb/‖·‖² ≤ 96 exp(2) · 11664 /m².                            (D1)
```
These are upper bounds for *all* vectors in the respective subspaces. The same statement holds with V replaced by any spectral subspace in the band with multiplicities. A finite-cutoff estimate of the stochastic low-mode dimension per unit time would therefore control the transfer rank without an inverse distance-to-vacuum factor.

**Proof.** Within a block of slots 0,…,2m+1 let A and A' denote the two m-averages on slots 1,…,m and m+1,…,2m. For g in V set
```
 f=[m(I−R)]^(−1/2)g,        Wg=A'f−A(R^m f).
```
The inverse exists on the centered positive band by compactness and simplicity of the top. We assume no uniform bound on this inverse. By the Markov property the conditional mean of Wg given the entire temporal-gauge past through slot 0 is zero: each summand in the second average predicts its partner exactly from this past. Hence Wg on distinct disjoint blocks is mutually orthogonal, with arbitrary different inputs. This identity in temporal gauge suffices for the restored law because each tested function is gauge invariant.

The norm has a uniform lower bound. For an eigenfunction component with eigenvalue u let ξ_j=f(X_j)−u f(X_{j−1}) be its martingale differences. They are orthogonal with common squared norm (1−u²)‖f‖². The contribution of innovations at slots m+1,…,2m to Wg has squared norm
```
 (1−u²)‖f‖² m^(−2) ∑_{k=1}^m (1+u+…+u^(k−1))²
      ≥ exp(−2) ‖g‖²/3.
```
Indeed each sum is at least k exp(−1), ∑ k²≥m³/3 and ‖f‖²=‖g‖²/[m(1−u)]. The earlier term is measurable through slot m. Cross terms from orthogonal eigencomponents vanish at every lag, so the same bound holds throughout V. There is no blowup of W itself as u→1. Each matched difference f(X_{j+m})−u^m f(X_j) has squared norm (1−u^(2m))‖f‖²≤2‖g‖², which also bounds the average by convexity and spectral orthogonality.

For any input v in V the d of KT28 (1)–(5) can be replaced by
```
 d(v)=⟨v,(I−R²)(I+R²)^(-1)v⟩.
```
This follows directly from the two-neighbor prediction in (1), before taking the band supremum. In particular d(f),d(R^m f)≤2‖g‖²/m since (1+u)/(1+u²)≤2. Replace each A on its own slots by B_m for gradients or G_m for heat baths, and use the same difference sign. For either replacement the squared error relative to Wg is at most 72‖g‖²/m² by (4),(5) and the two-term square bound. Likewise its form cost is bounded by
```
 8 C ‖g‖²/m²,       C=3√(26/exp(1)) β or 11664.
```
Arrange K disjoint blocks of 2m+2 slots each with their own g. Sum the resulting cylinders. Each error is centered and supported in its own block, but centering alone would not give orthogonality. In fact **each error has zero conditional expectation against all links outside its own block**. For B_m this follows from the conditional centering of the individual errors in KT28 (2). For G_m, telescope the actual spatial projection sweep. Each subtracted term is in the kernel of a conditional expectation over a subset of its own block and is orthogonal to every outside test. Thus errors in distinct blocks are orthogonal. No independence of the Wilson blocks is needed. The squared norm of the total error is therefore at most 72 m^(−2) ∑‖g‖². Form energies add because the cylinders have disjoint raw-link supports, also for heat baths since every term outside a given support is fixed by that single-link projection. The norm of the resulting sum is at least
```
 [exp(−1)/√3 − √72/m] (∑‖g‖²)^(1/2) ≥ exp(−1)/(2√3) (∑‖g‖²)^(1/2).
```
This proves injectivity on the direct sum and (D1), including temporal and boundary links.

In particular under the explicitly conditional IP21.1 regime of KT28.5 one may use m comparable to the packet length divided by max(1,C_h), rounded down, so that exp(−C_h/packet length)≥exp(−1/m). This yields growth linear in K times the stated packet rank, with corresponding energy constants. Even without that input the comparison (D1) holds at physical m of order 1/a. The dipole difference removes the near-perfect correlation of ordinary windows, but no stochastic dimension upper bound follows. The Gaussian control of KT28 with u=exp(−a²), m of order 1/a still satisfies the comparison while the physical edge vanishes. No inference of vacuum uniqueness, continuum matching or a mass gap is made. The same source and search scope as KT28 applies. [Finite checks](kinetic28-density.py).
