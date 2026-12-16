"""KT28D Gaussian covariance control including nearly singular low energy."""
import numpy as np
for m in (16,64,256,1000):
    K=4
    for mu in (1/m,.1/m,1e-4/m,1e-8/m):
        u=np.exp(-mu)
        t=np.arange(1,2*m+1)
        v=np.where(t<=m,-np.exp(-mu*m),1.)/m
        v/=np.sqrt(m*(-np.expm1(-mu)))
        # Independent evaluation with positive martingale innovations.
        coeff=np.empty_like(v)
        coeff[-1]=v[-1]
        for j in reversed(range(len(v)-1)):
            coeff[j]=v[j]+u*coeff[j+1]
        past=u*coeff[0]
        assert abs(past)<1e-7
        norm2=past**2+(-np.expm1(-2*mu))*np.dot(coeff,coeff)
        tail=(-np.expm1(-2*mu))*np.dot(coeff[m:],coeff[m:])
        assert np.exp(-2)/3<=tail<=norm2<=2.000001
        # The lagged kernel across ordered blocks factors through the past.
        last=np.dot(v,np.exp(-mu*(2*m-t)))
        cross=np.array([np.exp(-mu*(j*(2*m+2)-2*m))*last*np.dot(v,np.exp(-mu*t)) for j in range(1,K)])
        assert max(abs(cross))<1e-7
        d=np.tanh(mu)/(m*(-np.expm1(-mu)))
        assert d<=2/m
        if mu<1e-6/m:
            assert np.exp(-mu*(4*m+2))>.99999  # ordinary averages highly correlated
print("past cancellation, innovation lower bound and normalized residual: PASS")
print("near-vacuum ordinary-window obstruction: PASS")
print("KT28D finite diagnostics: PASS")
