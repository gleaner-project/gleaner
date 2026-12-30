"""CPU checks of selected analytic examples; not a Lean proof or a patient-data experiment."""
import math
import unittest

import numpy as np
from scipy.integrate import quad
from scipy.special import j0

class ImagingAudit(unittest.TestCase):
    def test_a1_gaussian_slice(self):
        # f(x)=exp(-|x|^2); Rf= sqrt(pi) exp(-t^2)
        for w in [0., .2, 1.3, 3.]:
            computed = quad(lambda t: math.sqrt(math.pi)*math.exp(-t*t)*math.cos(w*t), -12, 12, epsabs=1e-12)[0]
            self.assertAlmostEqual(computed, math.pi*math.exp(-w*w/4), places=10)

    def test_a2_full_circle_fbp(self):
        # Angular integration of the backprojection reduces to J0.
        # Apply the ramp in angular frequency with 1/(2 pi) inverse factor,
        # then integrate over full circle and multiply by 1/(4 pi).
        for r in [0., .3, 1., 2.]:
            radial = quad(lambda w: w*math.pi*math.exp(-w*w/4)*j0(r*w),
                          0, 24, epsabs=1e-11)[0]
            backproject = 2*radial  # 2 signs of frequency; 2pi angular / 2pi Fourier factor
            self.assertAlmostEqual(backproject/(4*math.pi), math.exp(-r*r), places=10)
            self.assertGreater(abs(backproject/(4*math.pi**2)-math.exp(-r*r)), .005)

    def test_a3_adjoint_not_l2(self):
        # Integral over just a shrinking arc about a perpendicular normal
        # supplies a lower bound, enough to prove divergent total L2 norm.
        for r in [1., 2., 10., 100.]:
            arc = quad(lambda q: math.exp(-(r*math.sin(q/r))**2)/r,
                       -1,1,epsabs=1e-13)[0]
            self.assertGreaterEqual(arc,2*math.exp(-1)/r)

    def test_a6_weighted_plancherel(self):
        # s=0 exact object norm integral is pi/2 for a 2D Gaussian.
        weighted = 4*math.pi*quad(lambda w: w*math.pi**2*math.exp(-w*w/2),
                                  0,20,epsabs=1e-10)[0]
        self.assertAlmostEqual(weighted,2*(2*math.pi)**2*(math.pi/2), places=9)

    def test_b5_gaussian_scaled_aliasing(self):
        k=np.arange(-150,151)
        for a in [.2, 1., 4.]:
            for h in [.35, .9, 1.7]:
                for xi in [-.32, 0., .27, 1.5]:
                    lhs=np.sum(np.exp(-a*(h*k)**2)*np.exp(-2j*np.pi*h*k*xi))
                    rhs=np.sqrt(np.pi/a)/h*np.sum(np.exp(-np.pi**2/a*(xi+k/h)**2))
                    np.testing.assert_allclose(lhs,rhs,rtol=1e-10,atol=1e-11)

    def test_c4_discrepancy_no_parameter(self):
        # K=I, y_delta=1.5, delta=1, tau=2.
        for alpha in np.logspace(-12,12,100):
            self.assertLess(abs(1.5/(1+alpha)-1.5), 2.)
        # corrected norm condition: desired residual 2 for y_delta=3 yields alpha=2.
        self.assertAlmostEqual(abs(3/(1+2)-3),2.)

    def test_c5_landweber_unit_norm_is_safe(self):
        # ||K||=1, unit step reaches solution for K=I, not the borderline.
        self.assertEqual(0+1*(3-1*0),3)
        # At gamma*||K||^2=2 it oscillates.
        x=0.
        for expected in [6.,0.,6.,0.]:
            x += 2*(3-x)
            self.assertEqual(x,expected)

    def test_c6_spectral_error_bound(self):
        s=np.geomspace(1.,1e-9,100)
        w=np.linspace(-1.,1.,100); w/=np.linalg.norm(w)
        for mu in [.25,.5,1.]:
            x=s**(2*mu)*w
            for delta in [1e-2,1e-4,1e-6]:
                alpha=delta**(2/(2*mu+1))
                noise=np.full(s.shape,delta/np.sqrt(s.size))
                y=s*x+noise
                estimate=s*y/(s*s+alpha)
                bound=alpha**mu* np.linalg.norm(w)+delta/(2*np.sqrt(alpha))
                self.assertLessEqual(np.linalg.norm(estimate-x),bound*(1+1e-12))

    def test_r1_finite_directions_nullspace(self):
        # Compactly supported separable smooth bump derivative product.
        # Integrating b' gives b(1)-b(-1)=0 in either measured direction.
        def deriv(x):
            if abs(x)>=1: return 0.
            return -2*x*math.exp(-1/(1-x*x))/(1-x*x)**2
        self.assertGreater(abs(deriv(.4)*deriv(.3)),.01)
        for t in [-.8,-.3,0.,.2,.6]:
            projected=quad(lambda x: deriv(x)*deriv(t),-1,1,epsabs=1e-12)[0]
            self.assertAlmostEqual(projected,0.,places=11)

    def test_r3_degree_vs_rank_decay(self):
        degree=np.arange(100,10001,dtype=float)
        singular=1/np.sqrt(degree+1)
        rank=(degree+1)*(degree+2)/2
        p_degree=np.polyfit(np.log(degree+1),np.log(singular),1)[0]
        p_rank=np.polyfit(np.log(rank),np.log(singular),1)[0]
        self.assertAlmostEqual(p_degree,-.5,places=10)
        self.assertLess(abs(p_rank+.25),.001)
        self.assertGreater(abs(p_rank+.5),.2)

    def test_r4_bad_gradient_step(self):
        x=1.
        for k in range(1,8):
            x-=3*x
            self.assertEqual(x,(-2)**k)

    def test_r5_noninjective_sampling(self):
        # phi=sinc(2 eps x), bandlimited envelope times sin(pi x/h)
        h=.7; eps=.12
        k=np.arange(-40,41)
        fun=lambda x:np.sinc(2*eps*x)*np.sin(np.pi*x/h)
        self.assertGreater(abs(fun(h/2)),.9)
        np.testing.assert_allclose(fun(k*h),0,atol=2e-14)

    def test_p1_poisson_gradient_hessian_nonidentifiability(self):
        A=np.array([[1.,1.,.2],[.2,.2,1.5],[.3,.3,1.]])
        b=np.array([.1,.2,.6]); y=np.array([4.,2.,0.])
        x=np.array([.8,1.1,.4])
        mu=A@x+b
        loss=lambda z: np.sum(A@z+b-y*np.log(A@z+b))
        grad=A.T@(1-y/mu)
        hess=A.T@np.diag(y/mu**2)@A
        h=1e-5; directions=np.eye(3)
        fd=np.array([(loss(x+h*v)-loss(x-h*v))/(2*h) for v in directions])
        np.testing.assert_allclose(fd,grad,atol=1e-8)
        self.assertGreaterEqual(np.linalg.eigvalsh(hess).min(),-1e-12)
        self.assertAlmostEqual(loss(x),loss(x+[.1,-.1,0.]))
        np.testing.assert_allclose(hess@[1.,-1.,0.],0.,atol=1e-12)

    def test_p2_full_mlem_likelihood(self):
        rng=np.random.default_rng(20261229)
        for _ in range(20):
            A=rng.uniform(.01,1.,(8,5)); b=rng.uniform(.01,.5,8)
            y=rng.poisson(A@rng.uniform(.1,2.,5)+b)
            x=np.ones(5)
            loss=lambda z: np.sum(A@z+b-y*np.log(A@z+b))
            for _ in range(30):
                next_x=x*(A.T@(y/(A@x+b)))/A.sum(axis=0)
                self.assertLessEqual(loss(next_x),loss(x)+1e-10)
                self.assertTrue(np.all(next_x>=0))
                x=next_x

if __name__=="__main__":
    unittest.main(verbosity=2)
