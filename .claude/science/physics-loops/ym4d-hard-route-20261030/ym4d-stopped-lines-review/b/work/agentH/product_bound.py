# agentH: lower bound for the constant a of (F) with ANY weights that are pointwise in the middle slice, from measured SU(2) numbers.
# Same slice w* (2x2 patch reversed, each reversed link turned by delta_j, D = sum delta_j) used twice:
#  as an end slice:    |d_j E f| <= a g th_j(w*)                 (column sum <= a, th = 1 at ordinary slices, g = max_j E|d_j f|)
#  as a middle slice:  |F_j(w*)| <= p(D) a / th_j(w*)            (row sum <= a, ends ordinary and turned by 1 on every link)
#  and the flux has to carry S_v L(R) cos(t) p(D), R = beta c D, p = (sinh R/R)^2, L = coth R - 1/R, across every half ball in D.
#  E[f | D] = A L(R) cos t, so |d_j E f| = A beta c sqrt(L'^2 cos^2 t + (L/R)^2 sin^2 t), response at the centre J0 = A beta c/3.
# Result:  a^2 >= k * 9 J0 R_far / (8 N g (beta c)^2),   R_far = S_v beta c/3, N patches of 4 links, (beta c)^2 = 3 <Sm^2>.
import numpy as np
R=np.linspace(1e-3,8,8001); dR=R[1]-R[0]; p=(np.sinh(R)/R)**2; L=1/np.tanh(R)-1/R; Lp=1/R**2-1/np.sinh(R)**2
t=(np.arange(400)+0.5)*np.pi/800
hemi=np.array([(np.sin(t)/np.sqrt((lp*np.cos(t))**2+(l/r*np.sin(t))**2)).sum()*np.pi/800 for r,l,lp in zip(R,L,Lp)])
num=np.cumsum(R**2*p*L)*dR; flat=np.cumsum(R**2*p/L)*dR
k0=(num/(R**3*p/L+flat)); k1=(num/(R**2*p*hemi+flat))
print("geometric constant: %.4f (R=%.2f) if the response were isotropic, %.4f (R=%.2f) with its true angular dependence"%(k0.max(),R[k0.argmax()],k1.max(),R[k1.argmax()]))
k=k1.max()
rows=[(8,3,6,1,4.7465,.8885,25.731,.6425,.2909/.8901),(8,3,9,1,8.7136,.9146,64.604,.7201,.3724/.9159),(8,3,14,1,16.0983,.9412,161.253,.7544,.3974/.9416),
      (8,3,6,4,9.9291,.8853,40.892,.2555,.2909/.8901),(8,3,9,4,19.5424,.9119,91.375,.2516,.3724/.9159),(8,3,14,4,28.8975,.9370,162.077,.1871,.3974/.9416),
      (12,4,9,1,8.5183,.8918,48.605,.7606,None),(12,4,9,9,28.9999,.8911,128.486,.2159,None)]
for n,b,be,N,J,g,Rf,c2,o in rows:
    a=np.sqrt(k*9*J*Rf/(8*N*g*be*be*c2)); print("%2d^3 b=%d beta=%2d, %d patch(es): no weight a >= %5.1f   any weight a >= %.2f   ordinary ends %s%s"%(n,b,be,N,J/g,a,"%.2f"%o if o else "-","" if N==1 else "   (single-u formula used for a partly coherent layer: rough)"))
