# AF106. Pay the linear Fisher cost even with every shifted flag

20 December 2026 UTC. Same-family working proof on [PF106](period106.md), [PF106a](period106extra.md) and [RE105](row105.md). Independent verification open. Same isotropic pure Wilson SU(2) row and true two-sided continuation, probability Haar, $\beta\ge2$, infinite time at finite spatial side first. No empirical or framework input.

The bit in PF106a can be avoided **by changing the flag rule**. The Wilson transfer, its normalization and even the law used to fill a flagged star stay unchanged. The comparison also allows several interacting products. No upper bound on the rarity of the flags is needed.

Use one color of disjoint closed side-two cubes as in PF106 §4. Orient the six raw links of a star out of its center, write them $g v_i$ with $v_1=1$, so $g$ is the first raw link. Write $S=S_0$ for the spatial cost and $A_z$ for the cost including the twelve temporal faces, scaled by $\beta$. Put
$$
 B=(81\beta)^{-15/2}, \qquad H_z(g)=\int e^{-81[S(u)+A_z(gu)]}du.
$$
Here $u_1=1$ and the integral is over the five other links. Use the actual path to draw a private flag with probability
$$
       l(g,v,z)=\frac{e^{A_z(gv)-81 S(v)}H_z(g)}{2B}.               \tag{1}
$$

## 1. A valid split with spare room

The four neighbors of the anchor direction cost one perpendicular step each, the opposite costs two. As in PF106a the squared distances satisfy $\beta\sum |u_i-v_i|^2\le24(S(u)+S(v))$ by telescoping and Cauchy. Thus
$$
  A_z(gv)\le S(v)+2[A_z(gu)-S(u)]+48[S(u)+S(v)]
            \le49[S(v)+A_z(gu)] .
$$
The cost in the integral for $2Bl$ is therefore
$$
  V=81[S(v)+S(u)+A_z(gu)]-A_z(gv)
           \ge32[S(v)+A_z(gu)]+81 S(u).                              \tag{2}
$$
Keep just the five spatial face terms of a tree connecting the six directions and integrate leaves. Each integral of $e^{-s h}$ is at most $s^{-3/2}$ by the half-trace density $2\sqrt{h(2-h)}/\pi$ and integration to infinity. This gives $\int e^{-81 S(u)}du\le B$. Consequently $0<l\le1/2$. If $A_z(gv)\le t$, integrate $H_z(g)$ over five chord balls of radius $\beta^{-1/2}$ about $v$. They have product mass at least $c\beta^{-15/2}$. Every scaled face there costs at most twice the original plus four. Hence $l\ge c_t>0$ with no dependence on the exterior, volume or coupling.

Multiplying (1) by the true unnormalized density $e^{-A_z(gv)}dg\,dv$ yields the product of $H_z(g)dg/(2B)$ and $e^{-81 S(v)}dv$. Thus given a flag the erased shape has exactly the spatial law in PF106, even on revealing the anchor and $z$. Under a gauge change with center $w$ and neighbors $r_i$, the anchor becomes $wgr_1^{-1}$, $v_i$ becomes $r_1 v_i r_i^{-1}$, and changing $u_i$ by the same rule preserves Haar and the integrand with the transformed exterior. In particular, after discarding $z$ the row record sees uniform center gauges as in RE105. The conditional variance comparison and the proof of PF106 (10) apply with changed absolute constants. The anchor is used in drawing the flags. It is not added to the spatial record.

## 2. The cost of the posterior likelihood

Vary one section rotation of PF106, keeping its relative matrices and transverse transports fixed. In a touched cube $g,v,z$ can **all** depend on the rotation. Every variable link, including $g u_i$ in (1), is a bounded-length product in the rotation and fixed unit quaternions. Each cost $W$ in (2) is a bounded sum of scaled squared chords. Thus $|\nabla W|^2\le C\beta W$ and $|\Delta W|\le C\beta$ by differentiating those words. Equation (2) controls the subtracted cost also, giving $|\nabla V|^2\le C\beta V$ and $|\Delta V|\le C\beta$.

The denominator in (1) is constant. For a positive flag,
$$
     -\Delta\log l = E_V\Delta V-
            (E_V|\nabla V|^2-|E_V\nabla V|^2)\le C\beta ,
$$
where $E_V$ uses the normalized $e^{-V}du$. For a negative flag use
$$
   |\Delta l|+|\nabla l|^2\le
       \frac{C\beta}{B}\int (1+V)e^{-V}du\le C'\beta .
$$
Indeed use Cauchy with $l\le1/2$, absorb $1+V$ into half the exponent, and apply the five tree integrals at $81\beta/2$. Hence $-\Delta\log(1-l)\le C''\beta$ as well. The **upper** bound on the negative Laplacian is what integration by parts needs. No bound on the absolute second derivative of the positive log likelihood was assumed.

Use the separation by three within each product in PF106 §4. One flag touches at most one selected rotation in that product. No more than $k_i$ cubes touch section $i$. Condition on every other product's rotations, the full relative record and all flags. The remaining rotations of the product are independent. Their posterior log densities have the prior plus these actual log likelihoods up to additive constants. The Fisher cost in PF106 (1) is therefore at most $C\beta k_i$ for **every** such posterior. Apply PF106 (2)–(7) with this bound. In particular, through $T=O(N)$ placements for a collapsing signal, with at most $M$ products per step, $m$ sections per product and $k_i\le k$, the simultaneous gain in (7) vanishes when
$$
                   m/(\beta k\log(2MT))\longrightarrow\infty .       \tag{3}
$$
Any subrecord of the relative data and flags is allowed. This does not include giving away selected rotations by revealing the nonerased raw links. PF106 (10) treats the stated thinner products separately. The sampling cost is one new likelihood integral and a private coin per star, with the same filling and independent repetition costs as PF106 §6. No empirical sampler was used.

The [checks](anchor106.py) and [output](ANCHOR106.txt) test (1)–(2) on a finite center subgroup and a varying anchor in SU(2). The obstruction from reusing the same microscopic rotation in $(Y,XY)$ still applies. An independent hidden slow bit stored in the retained data gives zero gain even at zero energy. The remaining target is physical loss on those data themselves. No mixing margin is asserted for this split.
