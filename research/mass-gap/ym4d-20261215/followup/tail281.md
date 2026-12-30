# HT281. A rare set of consecutive Wilson characters suffices

30 December 2026 UTC. Use [FP281 §§1–3](four281.md) with its ordinary isotropic SU(2) Wilson hypotheses and physical aspect. [Checks](tail281.py). No independence of Wilson rows, empirical premise or independent verification.

For $c_0=11/(3\pi^2)$ and any fixed $0<\alpha<20.76c_0-7$ there exists $\eta>0$ such that
$$
 \Pr\{|Q-Z_M^{-1}|>m^{-\eta}\}\le\exp[-c m^\alpha\log m].              \tag{1}
$$
In particular $\Pr\{Q\ge.9+\xi\}\ge e^{-m^{.70}}$ at all sufficiently large cutoffs for some fixed $\xi>0$ would suffice for the ordinary OR263 seed. This is a gain over requiring a fixed positive fraction. An isolated list need not suffice.

## 1. Component averaging

First strengthen FP281 (4) by charging each six-mark component another $e^{-3\gamma\beta}$ in the **squared** norm, where $\gamma=10(1-\cos(\pi/10))$. Its marks must occupy one row since each nonempty row contributes at least four. Thus all six two-step prisms have undeleted ends and odd corrected boundary sign, by the contact rule. Their multiplicity is at most four. Use [CS281 §2](character281.md) on both halves. Distinct components have disjoint boundary lists, and at most $22b$ faces in all are deleted as before.

Generate the random characters by independent fair signs on all space-time face positions of the first half. Multiply the signs on the support $S$ of a marked word to get its character value. This gives exactly the desired distribution by injectivity of the linear mark map, since every character extends. Independently retain each position with probability $1/2$. In the expansion of $(Y-R^a)/\sqrt{Z_M}$ retain a term only when $S$ is a union of whole connected components of the retained graph with FP281 adjacency. Divide by the probability of this event, $2^{-|N[S]|}$, where the closed neighborhood consists of $S$ and its external neighbors. All of $S$ must be present and all external neighbors absent. The compensation costs at most $C^{|S|}$ by bounded degree.

The average over masks recovers the full expansion. By Jensen it suffices to bound its compensated even $p$th norm moment uniformly over fixed masks. Within such a mask, products of the signs over different components are independent fair signs. For
$$
             m^{2\eta}(Y-R^a)/\sqrt{Z_M}
$$
expand the $p$th power of the Hilbert–Schmidt norm in $p/2$ inner products. Only even multiplicities of each component survive. Cauchy bounds each term by the product of its coefficient norms. Thus the scalar polynomial with these norms replaced by nonnegative majorants dominates the moment. Adding the empty word and allowing more supports can only increase this scalar moment, since all surviving monomials are nonnegative.

Put $X=Cm^{2\eta}x$, with $x$ of FP281 and $C$ sufficiently large. Since every nonempty support has at least four positions, the enlarged factor $X^{|S|/2}$ pays both compensation and scaling relative to $x^{|S|/2}$. Component amplitudes can therefore be taken as
$$
 t=X^2 e^{-1.19\beta}\quad(l=4),\qquad
 X^3e^{-3\gamma\beta/2}\quad(l=6),\qquad X^{l/2}\quad(l\ge8).
$$
Ignore inadmissible components. Put $U=3Vt^2$.

## 2. Keeping the parity gain at high moment

Fix the selected components larger than four in all $p$ replicas. On a given row the $N\le3V$ available square signs $\epsilon_i$ give the polynomials
$$
  F(t)=\prod_{i\le N}(1+t\epsilon_i),\qquad
  E(t)=(F(t)+F(-t))/2.
$$
Use $E$ except in a replica touched there by a larger component, where $F$ is an upper in the sense of the preceding positive moment expansion. Hölder bounds the row expectation by the product of their $p$-norms. For $pU=o(1)$ these satisfy
$$
 \log\|F\|_p\le CpU,\qquad \log\|E\|_p\le CpU^2 .
$$
Indeed with $z=\operatorname{arctanh}t$, $E=(1-t^2)^{N/2}\cosh(z\sum_i\epsilon_i)$. Use $\cosh y\le e^{y^2/2}$, then a standard normal $G$ to write the latter exponential raised to $p$ as the Gaussian average of $\exp(\sqrt p G y)$. Averaging signs gives an upper $(1-pNz^2)^{-1/2}$ after Gaussian integration. On taking the $p$th root and logs, the $Nt^2/2$ cancels against the prefactor, leaving $O(Nt^4+pN^2t^4)$, zero when $N=0$. For $F$ replace the hyperbolic cosine by an exponential and use the same sign bound directly.

Charge every exceptional replica-row to one of its larger components, multiplying each such component amplitude by at most $e^{CpUl}$. Each larger component with resulting amplitude $v$ sums over even multiplicities at cost
$\sum_{j\ {\rm even}}\binom pj v^j\le\cosh(pv)\le e^{p^2v^2/2}$.
There are at most $3rV C_1^l$ possible connected sets of size $l$. The resulting log moment upper is
$$
         Cp^2 r[U^2+V(X^6e^{-3\gamma\beta}+X^8)] .
$$
Before the small scaling loss the powers of decay of the three terms including $r$ are $20.76c_0-7$, $(12+3\gamma)c_0-4$ and $16c_0-4$, respectively. Also $U$ has decay power $10.38c_0-3$. Take even $p\sim m^\alpha$ and choose $\eta$ sufficiently small that $pU=o(1)$ and the log moment bound is $o(p)$. By [CS281 §3](character281.md) the event in (1) requires the scaled norm to exceed $m^\eta/4$. Markov proves (1).

## 3. Decision

The threshold can now be tested under a changed character law. An event having fixed positive probability there and relative entropy of the changed law against uniform $o(m^{.70}\log m)$ suffices by binary data processing and (1) with $\alpha=.70$. Indeed for probabilities $p',p$ the divergence is at least $p'\log(1/p)-\log2$. This permits prescribing $\lfloor m^{.70}\rfloor$ independent binary coordinates. Independent uniform draws of an event of mass $p$ miss it with probability $(1-p)^k$ in $k$ attempts. The estimate is not an efficient sampler.

Axel Péneau's [Theorem 1.6 and §5, especially Lemma 5.3](https://arxiv.org/pdf/2408.11474#page=34) use a proximal strongly irreducible law in finite dimension. The uniform alignment step has no such input here. In $Y=R\prod_i(R^{1/2}W_iR^{1/2})R$ each factor preserves the different flat character spaces. Even a first-to-second singular gap would leave the tail sum uncontrolled. Searches on main and open PRs for random matrix products, Péneau and singular gap returned no applicable comparison.

Test a low-entropy change of the list law with the three generators of the flat group retained. The collapsing bit and even massless controls of FP281 still fail the desired lower for **every** list. No list event with the required probability has been found. The fixed-increment physical bound, unselected vacuum and total interacting match remain open.
