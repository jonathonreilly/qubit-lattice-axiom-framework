# SH74. The missing covariance at widths comparable to the separation

19 December 2026 UTC. Input a600742c24. OpenAI Codex, owner-specified lane ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument on [DM74](domain74.md) and [CH74](channel74.md). Independent review open.

Use the same magnetic scaling limit and order as CH74. Put the spatial origin at the quarter point of each of the nested boxes
$$
       D_W=(-W/4,3W/4)^3\times(-W,T+W),\qquad W\ge1 .
$$
Use one fixed smooth nonnegative nonzero $12$ bump $b$ supported in $(-1/8,1/8)^3$ at both $0,T$, and $F_t=\exp(-|M_t(b)|^2/2)$. Write $P_W F_t$ for prediction given the raw exterior of $D_W$. Define
$$
 A(W,T)=\lim E[(P_W F_0-E F_0)(P_W F_T-E F_T)],\qquad
 S(W,W',T)=\lim E[((P_W-P_{W'})F_0)((P_W-P_{W'})F_T)]
$$
for $W<W'$, with limits as in DM74 (1). Already before taking limits the differences for disjoint successive width intervals are orthogonal, since the exterior sigma fields decrease. Thus
$$
 S(W,W',T)=A(W,T)-A(W',T),\qquad
 A(W,T)=B(c(T)-z_W)-B(0),                                         \tag{1}
$$
by DM74 (2). Here $B(r)=((1+v)^2-r^2)^{-3/2}$, $v=c(0)$, $c$ is the free covariance per color and $z_W$ the interior covariance per color. Only one box at a time needs a conditional limit. No assertion of a common conditional limit across nested boxes is necessary.

Let $C(T)=B(c(T))-B(0)\sim C_b T^{-8}$, the unconditional covariance in this limit. Then
$$
 \lim_{\epsilon\downarrow0,\ L\to\infty}
       \lim_{T\to\infty} \frac{S(\epsilon T,LT,T)}{C(T)}=1 .        \tag{2}
$$
In fact for **every sufficiently small fixed** $\epsilon>0$,
$$
             \lim_{T\to\infty} T^8 S(\epsilon T,2\epsilon T,T)>0 .  \tag{3}
$$
These are signed statements. Absolute summability of the other width differences is not asserted.

## Computation

Let $b_*=\int b>0$, and let $\phi_{i,n}$ denote the normalized scalar mixed spatial basis of CH74 (3) for component $i$ on the unit cube. Put $\xi=(1/4,1/4,1/4)$ and
$$
 a_{1,n}=-\partial_2\phi_{1,n}(\xi),\qquad
 a_{2,n}=\partial_1\phi_{2,n}(\xi),\qquad a_{3,n}=0 .
$$
For fixed $\tau>0$, scaling CH74 (3) gives
$$
 \lim_{T\to\infty} T^4 z_{\tau T}=b_*^2 h(\tau),\qquad
 h(\tau)=\tau^{-4}\sum_{i,n}|a_{i,n}|^2
       \frac{\sinh^2(\omega_n)}{\omega_n\sinh((2+1/\tau)\omega_n)} . \tag{4}
$$
Indeed after integration by parts a spatial source coefficient on width $W$ is $W^{-5/2}$ times the integral of $b$ against the corresponding signed derivative evaluated at $\xi+x/W$. Its scaled magnitude is at most $C_b\omega_n$. The time kernel gains $W$, with the indicated dimensionless lag. The sum is dominated at fixed $\tau$ by exponential decay. Since $a_{1,(0,1,1)}\ne0$, the bottom term gives
$$
           h(\tau)\sim c_* \tau^{-4} e^{-\pi\sqrt2/\tau}
                  \quad(\tau\downarrow0),\qquad c_*>0.
$$
All higher terms divided by that scale vanish by the frequency gap and domination. Meanwhile $T^4 c(T)\to b_*^2/\pi^2$ by the radial integral in GX71 §3. The angular mean of $(p_1^2+p_2^2)/(2|p|)$ is $|p|/3$ and $\int_0^\infty r^3 e^{-r}dr=6$. Taylor expansion in (1) now gives
$$
       \lim_{T\to\infty} A(\tau T,T)/C(T)=(1-\pi^2 h(\tau))^2 .     \tag{5}
$$
This tends to one at the small end. For sufficiently small $\epsilon$, $0<h(\epsilon)<h(2\epsilon)<1/\pi^2$, which proves (3).

At the other end use the full-space one-form $A_t=d^*\Delta^{-1}q_t$ for the plane smear. Its curl is $Pq_t$. At distance $r$ from the center of that smear for $r\ge2$ its size is $O_b(r^{-3})$ and its first derivatives $O_b(r^{-4})$, by differentiating the four-dimensional Green kernel $1/(4\pi^2 r^2)$ off the support. The normalization follows by integrating its negative outward derivative on a sphere. Multiply by a smooth cutoff one at radius through $W/10$, zero from $W/5$, of derivative $O(1/W)$ around that center. For large $W$ its curl lies in $\mathcal H_{D_W}$ by DM74 §3. The curl difference has squared norm $O_b(W^{-4})$ by the shell integral of $r^{-8}$ and the cutoff derivative term. Hence the exterior projection of each endpoint has norm at most $C_b' W^{-2}$ uniformly in $T$. By Cauchy–Schwarz,
$$
       |c(T)-z_W|\le C_b'' W^{-4},\qquad A(W,T)=O_b(W^{-8}).
$$
Thus the right side of (5) tends to zero for $\tau\to\infty$, completing (2).

In this experiment no uniform exponential estimate for the signed contribution at all comparable widths can hold in the indicated units, even though the narrow interior has the exponential (1) of CH74. The examples do not control width differences beyond the magnetic range of DM74. In particular the limits here cannot be switched to long time first at fixed coupling.
