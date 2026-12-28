// Conditional comparison when the last voter might copy.
#define N7_ORDERED_SUFFIX_HELPERS_ONLY
#include "../suffix_ordered/verify.cpp"

R edge(R v){return R(v.l,v.l);}
R upper(R v){return R(v.h,v.h);}
R D(R v,R w,R t){return 2+t*v*(w-v);}
R K(R v,R w,R t){return (v+w)/D(v,w,t);}
R P(R v,R w,R t){return (v+w)*D(v,w,t)/(4*w);}
R upd(R v,R w,R t,int s){
  if(s>0)return R(K(edge(v),edge(w),upper(t)).l,K(upper(v),upper(w),edge(t)).h);
  return R(max<I>(0,K(0-upper(v),edge(w),edge(t)).l),
           K(0-edge(v),upper(w),upper(t)).h);
}
R prob0(R v,R w,R t,int s){
 R q(P(edge(v),upper(w),edge(t)).l,min<I>(S,P(upper(v),edge(w),upper(t)).h));
 if(upper(v).h>=edge(w).l)q.h=S;
 return s>0?q:1-q;
}
R den(R r,R a,R t){return sq(2-t*sq(r))-sq(t*r*a);}
bool test(Box p){
 R a=p[0],b=p[1],r=p[2],t=p[3];
 R cost=0;
 for(int s:{1,-1}){
   R v=s>0?r:0-r;
   R x=upd(r,a,t,s),y=upd(r,b,t,s);
   R z=upd(x,1,t,-1);
   if(z.l>=b.h)continue;
   R k=2*(1-t*sq(r))/(D(v,a,t)*D(v,b,t));
   R h=plus(2-t*(1+x+y-x*y))/(D(0-x,1,t)*D(0-y,1,t));
   R L=plus(1-k*h);
   R q=prob0(r,b,t,s),Q=q*prob0(y,1,t,-1);
   R J=v*(2-t*(a*b+sq(r)))*prob0(x,1,t,-1)/(4*a*b)
       +q*k*(2+t*(1-sq(x)-x*y-sq(y)))/4;
   R A=plus(b-z);
   cost=cost+(J*sq(A)+Q*L*(A+a*L/4))/(4*b);
 }
 R u=1-t*sq(r);
 R lhs=(a+b)*u*sq(u)/(den(r,a,t)*den(r,b,t));
 return lhs.l>cost.h;
}
void go(Box p,int depth=0){
 ++nodes;
 p[0].l=max(p[0].l,p[2].l);
 p[0].h=min(p[0].h,p[1].h);
 p[2].h=min(p[0].h,p[2].h);
 p[1].l=max(p[1].l,p[0].l);
 for(auto v:p)if(v.l>v.h)return;
 if(test(p)){++leaves;deep=max<I>(deep,depth);return;}
 if(depth>=72||nodes>50000000){
   printf("[FAIL] unresolved at depth %d ",depth);for(auto v:p)printf("%.4g ",double(v.l)/S);puts("");std::exit(1);
 }
 int j=0,w[]={4,3,5,1};
 for(int i=1;i<4;i++)if((p[i].h-p[i].l)*w[i]>(p[j].h-p[j].l)*w[j])j=i;
 I m=(p[j].l+p[j].h)/2;check(p[j].l<m&&m<p[j].h);
 Box b=p;p[j].h=m;b[j].l=m;go(p,depth+1);go(b,depth+1);
}
int main(){
 go({R(S/8,S/2),R(S/3,S),R(0,S/2),R(0,S)});
 printf("[PASS] informative tie %lld leaves, depth %lld\n",leaves,deep);
}
