# IN176i. An initial noise cost from the clean force itself

23 December 2026 UTC. OpenAI Codex. Working proof. Combine the one-color score displacement of [ER171i §2](erase171i.md) with the posterior comparison of [NL173i §§1–2](noise173i.md). No mesoscopic insertion, heat upper, hierarchy of lengths or weak-field law is needed.

## 1. Estimate

Ordinary four-dimensional pure isotropic Wilson SU(2), probability Haar, exponent $\beta$ times the sum of positive plaquette half traces, $\beta>0$. Even spatial side $s\ge8$, period $2B=4d$ with $d\ge2$, $N=3s^3$. Take $U,P$ on $x,y,z,w$ as in [CI62 (1)](circle62.md), the ordinary period $2B$ four quarter pins and two independent period $B$ opposite pairs in order. Write $G_B$ for log heat in Perron units and $D_B=D(U\Vert P)=2G_B-G_{2B}$. Use noise with generator the unit sphere Laplacian per link. For any nonnegative deterministic times $T_e$ on row $x$ alone, write $U_T^x,P_T^x$ for the resulting displayed laws with all other pins still exact. Then with absolute $c>0$,
$$
 \frac{D_B-D(U_T^x\Vert P_T^x)}{N}
 \ \ge\ c\left(\frac{j(0)}{\beta}\right)^2
             \frac1N\sum_{e=1}^N\frac{\beta T_e}{1+\beta T_e}.           \tag{1}
$$
Here $j(0)$ is CI's clean squared score difference per link. Setting $T_e=T>0$ and using NL (1), first inequality, gives at all these sizes and couplings
$$
 \min\left(4\int_0^T j(t)\,dt,\ \int_0^T d_{\rm FR}(t)\,dt\right)
    \ \ge\ c\left(\frac{j(0)}{\beta}\right)^2\frac{\beta T}{1+\beta T}.  \tag{2}
$$
The two integrals use different displays and weights, exactly those of CI62 and [FR62 (1)](force62.md). Also $2G_B/N$ dominates the right side with the last fraction set to one, since $G_{2B}\ge0$. Equation (2) is a lower on an integral. It does not give the force at one selected positive time.

## 2. Test on the conditional fibers

With the clean pins retained, complete both distributions with the reference bridges, two independent $d$-arcs between $x,y$ and similarly between $z,w$. Also retain the observation noises through their displays. Given the displays, take the divergence of the first conditional law from the reference conditional law. By the chain rule its mean under the first law is the numerator of (1). The lift adds no divergence at fixed clean pins.

Partition the $x$ links into six equal colors by direction and transverse parity as in ER. Fix one color $C$. Keep the displays fixed and for $e\in C$ replace $x_e$ by $\exp_{x_e}(r_e u_e)$ using the sphere exponential and the starting score $u_e$ of the first $x,y$ bridge including the spatial half weight. Use $r_e=0$ at $T_e=0$. Each factor with $|r_e|\beta\le c_0$ is a diffeomorphism at fixed remaining variables. Indeed its potential is linear in the quaternion with coefficient of norm at most $3\beta$, the map is uniformly close to the identity in first derivative in parallel frames and has degree one. No face involves two moving links. The exponential of the reference log density change plus log Jacobian has conditional mean one. Entropy duality bounds the cost from below by the first-law expectation of this log change.

Before the likelihood, the linear coefficient per link is
$$
 E[\operatorname{div}_e u_e+|u_e|^2+u_e\cdot u'_e]=j(0)/2 ,
$$
where the prime uses the duplicate bridge. This is [ST172i (1)](star172i.md) with $a=k=d$. Indeed each bridge separately has its original marginal. The cross term changes from the square of the predictor given $x,z$ to that given $x,y$. The two predictors given $x,y$ and $x,w$ are conditionally independent with the same mean given $x,z$ under $U$. Their difference gives the clean relative score. The cost in the quadratic remainder is at most $C\beta^2r_e^2$ per link. Taylor on the log Jacobian costs this by compactness after scaling by $\beta$. The two starting weights cost at most $3\beta r_e^2 E|u_e|^2$, with $E|u_e|^2\le9\beta$ by ordinary integration by parts and the nonnegative opposite-pin cross term. In particular $j(0)\le18\beta$.

At $T_e>0$ the likelihood term averaged over the original display is minus a divergence between heat kernels. Its absolute cost is at most $r_e^2 E|u_e|^2/(4T_e)$ by NL (5). The velocity uses no displayed data, so this averaging takes place before any posterior estimate. The total lower on the numerator of (1) is therefore
$$
 \sum_{\substack{e\in C\\T_e>0}}
 \left[\tfrac12 r_e j(0)- C r_e^2(\beta^2+\beta/T_e)\right].
$$
Take $r_e=c_1 j(0)/(\beta^2+\beta/T_e)$ with sufficiently small absolute $c_1$, and the best of the six colors. This proves (1). For (2), heating the remaining rows decreases the displayed divergence. For the geometric comparison heat $x,z$, interchange $y,w$ in the reference, and average the two log ratios. By symmetry the two divergences agree and equal minus log affinity plus the divergence to the normalized geometric mean. Subtracting from $D_B$ gives at most the FR integral times $N$. This is the direction required in (2).

A zero mask gives zero cost. The calculation would break if the bridges were completed using their own respective priors, or the motion were applied to the display too. The square in (1) comes from optimizing the displacement. At small residual it loses a power relative to the clean slope. In particular it cannot turn polynomial endpoint control into the required exponential upper.
