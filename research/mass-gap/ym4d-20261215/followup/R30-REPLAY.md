# R30 integrated handoff and a coherence obstruction

16 December 2026 UTC. Starting branch head ce5a9736f8ee035f3466e36bfa5c7d5711426fb8, main rules pin 8b11ae2bb95e641494fe75ed83d108ee712fa3a9. OpenAI Codex lead reported as GPT-6 family, more specific lead variant and effort unspecified. Available agent models were checked. Six fresh contexts explicitly used gpt-6.3-astra at persistent reasoning, the strongest listed option. The proof, challenge and source roles were packing30, tensor30, audit30, lift30, thermo30 and flow30. No worker fallback. The lead checked the arguments and integrated the results. Same lineage throughout, no formal verification, no independent closures.

## What changed

1. [GA30](activation30.md), [TD30](tensor30.md), [MP30](packing30.md). A growing simultaneous product inequality on the actual normalized transfer. The sufficient thermal target for bounded local matched probes now allows log heat ≤L^(δ+o(1)) with δ<1 at physical period C log L. The positive-edge implication still needs the stated reconstruction and density assumptions. An invisible zero-energy sector survives the test.
2. [L30](lift30.md) and [SH30](shell30.md). The proved direction under the N17 inputs is log heat ≤C_ε n³ β^(−1/8+ε) at sufficiently long even lattice periods. This coefficient tends to zero. The total stays far above the target. [AR30](array30.md) finds an actual area lower bound on the unconditional wall cost, ending the attempt to beat its order at fixed wall distance.
3. AR30, [EX30](exterior30.md) and [SW30](shift30.md). A dense, signed, array-level comparison with the massless reference and an exterior information estimate for growing spacetime magnetic packets. For λ=√β and dyadic m→∞ up to λ^(1/2−ε), each fixed positive interval I in energy units −m log ℛ has log neutral rank at least c_I log λ log(n/m), without a passing seed. SW30 supersedes the log log loss in EX30. The two-grid construction was checked for prefix consistency, the additional seam cost, the jump in the singleton Stokes sums, and the use of the same cut channels at all lags. This is evidence about multiplicity at short distances. No uniform extension to the physical matching length is known.
4. Independent routes remain active. [TH30](thermo30.md) refines the signed continuous-shell response with orientation fugacity costs, but still needs thermal versus stationary control of the continuous record. [FL30](flow30.md) yields nonzero Wilson flow signals at polynomial weak-coupling tunings with a gapless limiting spectral law under the stated inputs. No route constructs the matched nontrivial four-dimensional continuum, establishes vacuum uniqueness there, or proves a positive physical lower edge. The general compact simple group problem is separate.

## Further consequence of EX30 and a failed operator-norm upgrade

In EX30 §4 write δ=C(m/R)^(k+2)+o(1) for the bound per bit and take Y to be the slice at time t≥7R. For any ordering of the s bits we have Σ_i I(X_i;Y|X_{<i})≤δs. After seeing the bit string X, independently randomize signs B_i with

    E[B_i | X] = X_i−p_i,        p_i=E[X_i|X_{<i}].

This is an extra private channel, with probabilities in [1/8,7/8]. The signs are jointly uniform because each has mean zero given all preceding bits and earlier private coins. Every nonempty Walsh product B_A therefore gives a centered unit vector before cut compression and these vectors are orthogonal. For i=max A,

    ‖E[B_A|Y]‖²₂ ≤ E |E[X_i|X_{<i},Y]−p_i|² ≤ I(X_i;Y|X_{<i})/2.

Use Jensen after exposing X_{<i} and earlier coins, and then Bernoulli Pinsker. Some set of at least s/2 indices thus has **all** its nonempty products bounded by δ on the left. The same set works for all later times by Markov contraction. On the actual Wilson transfer the squared norm of each cut image projected onto energies ≤1/t is at most e²δ. All claims concern individual products in the original normalization. They do not bound arbitrary normalized superpositions. This distinction matters even if every degree is tested.

Here is an exact adversarial control. On s odd uniform independent bits put Z_i=2X_i−1, O=sign Σ Z_i. Use the strictly positive reversible transition

    T=(1−s^−2) E[·|O] + s^−2 E[·]                  (s≥3).

It is positive semidefinite, has a unique vacuum and a centered eigenvalue 1−s^−2. At time t=s the eigenvalue power tends to one. With Y the full later state, each conditional information is at most I(X_i;O|X_{<i}). These costs are nondecreasing in i by independence, exchangeability and the chain rule (enlarging the conditioning set of other bits can only increase the information with O). The last cost is log(2) times the probability that the other s−1 signs tie, equal to

    log(2) · binom(s−1,(s−1)/2) 2^(1−s) = O(s^−1/2).

Yet the unit vector Σ B_i/√s has overlap with the slow majority at the cut equal to √s times half the tie probability, tending to 1/√(2π). Thus even vanishing information for **each** conditional bit and uniform individual Walsh bounds leave a coherent direction with order-one response. This finite-state control has no Yang–Mills identification. It rejects the proposed information-only inference. To proceed, look for a Wilson-specific bound on cross terms of the propagated conditional innovations or exhibit a physical slow collective mode. Repeating the diagonal argument at larger degree will not decide this.

### Reproducible additional control

Run with Python 3.10 or later. This check is separate from the manifest replay.

```python
from itertools import product
from math import comb, sqrt
from fractions import Fraction as F
for n in [3, 5, 9, 13]:
    majority = [1 if sum(x)>0 else -1 for x in product((-1,1), repeat=n)]
    # Walsh sums in place
    w = majority.copy()
    step = 1
    while step < len(w):
        for i in range(0,len(w),2*step):
            for j in range(i,i+step):
                a,b = w[j],w[j+step]
                w[j],w[j+step] = a+b,a-b
        step *= 2
    assert w[0]==0 and sum(z*z for z in w)==4**n
    tie = F(comb(n-1,(n-1)//2),2**(n-1))
    co = [F(abs(z),2**(n+i.bit_count())) for i,z in enumerate(w)]
    assert max(co)==co[1]==tie/2
    assert n*co[1]**2>=F(1,8)
    # Time n of the reversible chain with refresh probability 1/n².
    survival = (1-F(1,n*n))**n
    assert survival>=1-F(1,n)
    print(n, co[1], n*co[1]**2)
```

Output in this run, with s, the maximum absolute single-product overlap, and the squared coherent overlap.

```text
3 1/4 3/16
5 3/16 45/256
9 35/256 11025/65536
13 231/2048 693693/4194304
```

## Reproduction, sources and next work

From the research directory at db6f6a951370dd99b223961e77726f2b378944ae run `python3 -E replay.py --compare`. All 277 finite diagnostics passed and all 252 saved outputs matched. This does not verify any proof. Prior verified checkpoints on this branch are 14bba6b8, 05685d4d, 3495467a, 0e921c29, 4d85c840, 2af29f14 and 8cf34d5a. The research tree and current part contain the derivations, scripts, logs and conditions. No other branches were written.

Reuse [OpenAI](reading-openai.md) with the exact Euclidean, arithmetic, adelic, simultaneous and Dedekind application reads in GA30 and TD30. Separately use [Alpöge](reading-alpoge.md) with the November original and the distinct December project-zeros sources in GA30, L30 §7 and EX30 §5. These record which official records and which unofficial mirror modules were actually examined, including M24888, M77734 and M40988. No official archive identity or independent Lean replay is asserted. No arithmetic transfer was assumed. The constructions explicitly price repeated products, independent samples and information lost in conditioning.

Before extending the rank bound further, prioritize genuine upper estimates. In addition to the coherence problem above, estimate how much of a physical low-energy sector the cut images actually detect. Keep the full log-heat alternative and the continuous thermal defect effort alive. New estimates must discriminate the massless and hidden-sector controls. Check the signed row identity, exterior residual and displaced-tree comparison independently before relying on them for any closure.
