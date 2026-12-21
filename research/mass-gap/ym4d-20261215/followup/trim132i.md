# TR132i. Removing the rare plane event from the actual response

21 December 2026 UTC. OpenAI Codex, working proof. In [RMJ131](remote131.md) let $T=\liminf_R T_R$ for the ordinary scalar experiment, $b=2n$, even $n\ge4$, $\beta\ge1$. There are absolute $c,D>0$ such that
$$
                       T\ge c n^2 e^{-2Dn}/\beta .                   \tag{1}
$$
Indeed [BL132i](band132i.md) gives $a_\beta(n)\ge \tfrac14\log(1+e^{-Dn})\ge e^{-Dn}/8$ with $D$ enlarged to at least one. RMJ131 (1) gives $\beta T\ge c\min(n^2 a_\beta(n)^2,a_\beta(n))$. Now $n^2 e^{-Dn}\le1$. This lower allows a positive exponential upper.

At fixed coupling the event of [LY132i](layer132i.md) is negligible even **relative to (1)**. More generally the following deletion works uniformly over arbitrarily large couplings. Take the $M=n b^2/4$ disjoint ordinary transverse plaquettes at even bases on one sheet of the plane $x=0$, at every time. For each plaquette measure its chord to identity. Delete samples on which at least half of these chords are below $\eta\beta^{-1/2-\delta}$, with a fixed sufficiently small absolute $\eta>0$ and any fixed $\delta>0$. Define $T^{\rm keep}$ as in RMJ131, conditioning on the retained samples in **each normalized measure separately** before taking the scalar observation. Apply the deletion on the first move only, or on both. Then
$$
               |T^{\rm keep}/T-1|\le e^{-c_\delta n^3}               \tag{2}
$$
for all sufficiently large even $n$, uniformly for $\beta\ge1$. The same holds deleting only $D_n$.

To prove this, expose every link except one marked edge on each chosen face. They may interact through other faces. Nevertheless at each marked edge conditional on **all** others the quaternion density relative to Haar is at most $C\beta^{3/2}$. Indeed the tilt length is at most $6\beta$, and its normalizer after factoring out the maximum is at least $c(1+6\beta)^{-3/2}$ by the identity ball argument. Each chosen face is an ordinary word using exactly its own marked edge. The conditional small-chord probability is at most $C\eta^3\beta^{-3\delta}$ by orthogonality of the other factors and Haar ball volume. Iterate for any subset by conditioning out one mark at a time. The bound for each remaining event is unchanged since it does not use that mark. Thus the deletion probability is at most
$$
             2^M(C\eta^3\beta^{-3\delta})^{M/2}
                \le \exp[-c_\delta n^3(1+\log\beta)]
$$
under each law uniformly in $\alpha$ and finite caps. For $\delta=1/2$ and large $n$ this event contains $D_n$, since all its chords are at most $4/(10000\beta n b^2)$. The same proof with $\delta=0$ works at fixed coupling.

Conditioning a probability on the retained event changes it by the deleted probability in total variation, also an upper for the change after projection. The scalar integrand $(p-q)^2/(p+q)$, continuously extended at the origin, has both partial derivatives bounded in modulus by three off the origin. Use a common dominating measure for all four laws and integrate the resulting Lipschitz bound. The absolute change in $T_R$ is at most a constant times the deletion probability bound. Pass to the liminf and divide by (1). This proves (2).

On the signed comparison the change in the sum of the two half differences of means is at most $C\beta$ times the same deletion probability, by boundedness. The undeleted cap limit is at least $a_\beta(n)/4$ by [TH131 (5)](thermal131.md) and RMJ131. Hence even a limsup of the relative error after taking the caps large is exponentially small in $n^3$. No derivative formula after conditioning is needed. The signed estimate and the scalar estimate both still require control on the retained samples. In particular (2) does not justify taking an essential supremum on those remaining plane data.
