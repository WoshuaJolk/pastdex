// SPK type 2, four independent epochs per register. k-major, then axis, then block.
#include <immintrin.h>
#include <cmath>
extern "C" void states(int n, const double *t, const double *f, double t0, double h,
                       int blocks, int k, const double *a, double *out) {
  const auto mul=[](__m256d x,__m256d y){return _mm256_mul_pd(x,y);};
  const auto add=[](__m256d x,__m256d y){return _mm256_add_pd(x,y);};
  const auto sub=[](__m256d x,__m256d y){return _mm256_sub_pd(x,y);};
  const auto b=[](double x){return _mm256_set1_pd(x);};
  for(int j=0;j<n;j+=4){
    auto u=_mm256_loadu_pd(t+j), v=_mm256_loadu_pd(f+j);
    auto i=_mm256_min_pd(b(blocks-1),_mm256_floor_pd(mul(add(sub(u,b(t0)),v),b(1/h))));
    auto x=sub(mul(add(sub(u,add(b(t0),mul(i,b(h)))),v),b(2/h)),b(1));
    auto idx=_mm256_cvttpd_epi32(i);
    for(int d=0;d<3;++d){
      auto coeff=[&](int l){return _mm256_i32gather_pd(a+(3*l+d)*blocks,idx,8);};
      auto p=b(0),q=p,s=p,r=p;
      for(int l=k-1;l>0;--l){
        auto z=add(sub(mul(add(x,x),p),q),coeff(l));
        auto w=add(sub(mul(add(x,x),s),r),add(p,p));
        q=p;p=z;r=s;s=w;
      }
      _mm256_storeu_pd(out+d*n+j,add(sub(mul(x,p),q),coeff(0)));
      _mm256_storeu_pd(out+(d+3)*n+j,mul(add(sub(mul(x,s),r),p),b(2/h/86400)));
    }
  }
}
