namespace t4zc_bonus {
bool enable=false;

// Lower bounds for the seventh gain on ties, at ratios i/N.
// N=1 is reserved for the incumbent endpoint d.
template<int N>
std::array<I,N> bonus(A a,R t){
  using V=std::array<I,N>;
  auto go=[&](auto &self,R u,int k,int m)->V{
    V ans{};
    if(k+abs(m)>=8||u.l>=a[k].h)return ans;
    if(k==5){
       R p=prob(u,a[k],t);
       R w=m>0?km(u,a[k],t):plusK(u,a[k],t);
       I wt=m>0?S-p.h:p.l;
       for(int i=0;i<N;i++)ans[i]=mul(wt,4*g(N==1?a[5].l:i*a[5].l/N,w.h));
       return ans;
    }
    R p=prob(u,a[k],t);
    V l=self(self,plusK(u,a[k],t),k+1,1+m),r=self(self,km(u,a[k],t),k+1,1-m);
    for(int i=0;i<N;i++){
      I wt=l[i]<r[i]?p.h:p.l;
      ans[i]=down(wt*l[i]+(S-wt)*r[i],S);
    }
    return ans;
  };
  return go(go,half(a[0]),1,1);
}
// Minimize the correction interval by interval over r=e/d.
I more7(A a,A b,R t){
  constexpr int N=8;
  I old=bonus<1>(a,t)[0];
  if(!old)return 0;
  auto low=bonus<N>(b,t);I ans=S;
  for(int i=0;i<N;i++)ans=min(ans,low[i]+old*(N-i-1)/N);
  return ans;
}
}
