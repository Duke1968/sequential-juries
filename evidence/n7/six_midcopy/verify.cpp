#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main thirdw_driver
#include "../six_thirdw/verify.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif
bool copied;
bool reduce(A&b){
 auto [x,y,z,c,d,t]=b;
 if(max(y.h,c.h)<8*S/13)return false;
 if(y.h<8*S/13)b[3].l=max(c.l,8*S/13);
 if(c.h<8*S/13)b[1].l=max(y.l,8*S/13);
 b[0].h=min(x.h,y.h); b[1].l=max(x.l,b[1].l);
 b[3].l=max(d.l,b[3].l);b[4].h=min(d.h,c.h);
 for(auto j:b)if(j.l>j.h)return false;
 R U=plusK(half(b[0]),b[1],t),f=km(half(b[0]),b[1],t),s=km(U,1,t),q=plusK(U,1,t);
 if(copied){
   b[4].h=min(b[4].h,b[0].h);b[0].l=max(x.l,d.l);
   b[3].h=min(c.h,q.h);
 }else{
   b[2].l=max(z.l,f.l);b[2].h=min(z.h,U.h);
   b[1].l=max(b[1].l,down(4*z.l,3));
 }
 b[3].l=max(b[3].l,s.l);
 if(b[3].l>b[3].h)return false;
 b[4].l=max(b[4].l,km(s,b[3],t).l);
 for(auto j:b)if(j.l>j.h)return false;
 return true;
}
bool direct(A b){
 auto [x,y,z,c,d,t]=b;
 A a{x,y,z,1,c,d};
 I un[]={y.h,z.h,S,c.h,d.h};
 I ub=up(x.h,4)+future(x.h/2,t.l,un,5);
 A s=a;
 for(int i=0;i<5;i++)for(int j=i+1;j<6;j++){
    if(s[i].l>s[j].l)std::swap(s[i].l,s[j].l);
    if(s[i].h>s[j].h)std::swap(s[i].h,s[j].h);
 }
 A best={s[2],s[3],s[4],1,s[1],s[0]};
 I lo=lower(best,t,4);
 if(lo>ub)return true;
 ub-=correction(half(x),1,0,&a[1],t,false);
 return lo>ub||lower(best,t)>ub||lower({s[1],s[3],s[4],1,s[2],s[0]},t)>ub||
 lower({s[1],s[2],s[4],1,s[3],s[0]},t)>ub||
 lower({s[2],s[3],1,s[4],s[1],s[0]},t)>ub||
 lower({s[2],s[4],1,s[3],s[1],s[0]},t)>ub||
 lower({s[3],s[4],1,s[2],s[1],s[0]},t)>ub;
}
I challenged(R x,R y,R z,R c,R d,R t){
 R v=half(x),p=prob(v,y,t),U=plusK(v,y,t),f=km(v,y,t);
 auto tail1=[&](R h,int m){
   I a=m==3?0:finalup(plusK(h,1,t),t,c,d,2);
   I b=finalup(km(h,1,t),t,c,d,m==3?-2:0);
   return hi(prob(h,1,t),a,b);
 };
 I A=tail1(U,3);
 I B=hi(prob(f,z,t),tail1(plusK(f,z,t),1),tail1(km(f,z,t),1));
 B+=up(max<I>(0,sqhi(z.h)-sqlo(f.l)),16);
 return hi(p,A,B);
}
I upperM(R p,I a,I b){I q=a>=b?p.h:p.l;return ceilq(q*a+(S-q)*b,S);}
I old4(R x,R y,R z,R c,R d,R t){
 R v=half(x),p=prob(v,y,t),U=plusK(v,y,t),f=km(v,y,t);
 auto app=[&](R h,bool agree){
   R m=plusK(h,1,t),l=km(h,1,t),r=prob(h,1,t);
   I loss=agree?near(m,c):sqlo(max<I>(0,m.l-c.h));
   I a=agree?0:old_d(m,c,d,t,2);
   I b=old_d(l,c,d,t,agree?-2:0);
   return upperM(r,4*mulup(c.h,a)-loss,4*mulup(c.h,b));
 };
 I A=app(U,true);
 auto mod=[&](R h){
   I upper=sqhi(h.h)-sqlo(f.l);
   I diff=upper>0?upper:-mul(m0(t.h,S),-upper);
   return app(h,false)+diff;
 };
 I B=upperM(prob(f,z,t),mod(plusK(f,z,t)),mod(km(f,z,t)));
 return upperM(p,A,B);
}
bool test4(R x,R y,R z,R c,R d,R t){
 if(c.l<S/2||x.l<(z.h+1)/2)return false;
 I lift=mul(mul(mul(m0(t.h,S),m0(t.h,y.h)),m0(t.h,x.h)),sqlo(z.l))/4;
 return lift>old4(x,y,z,c,d,t)+M4new(x,y,z,c,d,t);
}
bool local(A b){
 // Explicit aliases are captured by the comparison lambda under C++17.
 A a=b;
 R& x=a[0]; R& y=a[1]; R& z=a[2]; R& c=a[3]; R& d=a[4]; R& t=a[5];
 I old=challenged(x,y,z,c,d,t);
 auto cmp=[&](R h,R J,R L){
   I K=I0(x,y,t,h);
   if(K>old)return true;
   return K+tail(low(x,h),low(y,high(x,h)),high(y,h),t,J,L)>old;
 };
 if(cmp(c,high(z,d),low(z,d))||cmp(d,high(z,c),low(z,c)))return true;
 return !copied&&(test4(x,y,z,c,d,t)||cmp(z,c,d));
}
I visits,deepest;
void visit(A b,int depth=0){
 if(!reduce(b))return;
 if(++visits>300000000||depth>68){
   printf("[FAIL] budget %lld, depth %d",visits,depth);
   for(auto j:b)printf(" %.8g..%.8g",double(j.l)/S,double(j.h)/S);
   puts("");std::exit(1);
 }
 deepest=max<I>(deepest,depth);
 if(local(b)||direct(b))return;
 int w[]={6,6,3,6,2,1},k=0;
 for(int i=1;i<6;i++)if(w[i]*(b[i].h-b[i].l)>w[k]*(b[k].h-b[k].l))k=i;
 I m=(b[k].h+b[k].l)/2;check(m>b[k].l);
 A a=b;a[k].h=b[k].l=m;visit(a,depth+1);visit(b,depth+1);
}
int main(){
 R u(0,S),l(S/2,S),h(2*S/3,S);
 copied=true; visit({u,h,0,l,u,u});
 printf("[PASS] always copies, %lld visits depth %lld\n",visits,deepest);fflush(stdout);
 copied=false; visits=deepest=0;
 visit({u,u,u,u,u,u});
 printf("[PASS] copies on agreement, %lld visits depth %lld\n",visits,deepest);
}

