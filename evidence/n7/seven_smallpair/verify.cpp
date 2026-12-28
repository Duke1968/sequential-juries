#define N7_DEEP_TEST
#include "../seven_deep/verify.cpp"
using Chart=std::array<R,5>;
I V=S/4;
I value(R v,R* a,R t){
 I h[]={a[0].h,a[1].h,S,a[3].h,a[4].h};
 return up(v.h,2)+future(v.h,t.l,h,5);
}
bool easy(Chart h){
 R z=h[0],b=h[1],c=h[2],d=h[3],t=h[4];
 B s=sorted7({z,b,c,d,0,0,t});
 A y={s[3],s[4],s[5],1,s[2],0};
 R seq[]={z,b,1,c,d};
 I target=lower5(y,t);
 if(target<=0)return false;
 R v{0,V};
 I f=value(v,seq,t);
 if(f<target)return true;
 I g=loss(v,2,0,seq,t);
 if(f-g<target&&f-down(g+loss(v,1,1,seq,t),2)<target)return true;
 auto rank=[&](I h,I s=0){
   B x=sorted7({z,b,c,d,R(h,h),R(s,s),t});
   I j=min(x[2].l,S/2);
   A q={x[3],x[4],x[5],1,R(j,j),0};
   return max(target,lower(q,t,5));
 };
 I e=value(R(V,V),seq,t);
 if(2*e-loss({V,V},2,0,seq,t)-loss({V,V},1,1,seq,t)>=2*rank(2*V))return false;
 for(int K=4;K<=32;K*=2){
   bool pass=true;
   I r=0,Q[32];
   for(int i=0;i<K;i++){
     R w{V*i/K,V*(i+1)/K};
     I e=value(w,seq,t);
     I a=e-loss(w,2,0,seq,t);
     r=max(r,e-loss(w,1,1,seq,t));
     Q[i]=r;
     if(a<target&&a+r<2*target)continue;
     I lo=rank(4*w.l/3);
     if(a<lo&&a+r<2*lo)continue;
     if(a>=rank(2*w.l)){pass=false;break;}
     for(int j=2*K;j<4*K;j+=2){
        I Y=up(2*mulup(t.h,mulup(w.h,w.h))*j,S);
        int n=min<I>(i,up((i+1)*(4*K-j+Y),j)-1);
        int e0=a>Q[n]?j+2:j;
        I score=e0*a+(4*K-e0)*Q[n];
        if(score<4*K*lo)continue;
        I x=max<I>(0,(j*w.l-(4*K-j)*V*(n+1)/K)/(2*K)),y=4*K*w.l/(j+2);
        I h=rank(max(4*w.l/3,max(x,y)),min(x,y));
        if(score>=4*K*h){pass=false;break;}
     }
     if(!pass)break;
   }
   if(pass)return true;
 }
 return false;
}
I counter28=0,depth=0;
void visit(Chart a,int dep=0){
 I h=5*S/6;
 a[2].l=max(a[2].l,a[3].l);a[3].h=min(a[2].h,a[3].h);
 if(a[2].l>a[2].h||a[3].l>a[3].h)return;
 if(max({a[0].h,a[1].h,a[2].h})<h)return;
 if(a[1].h<h&&a[0].h<h)a[2].l=max(a[2].l,h);
 if(a[1].h<h&&a[2].h<h)a[0].l=max(a[0].l,h);
 if(a[0].h<h&&a[2].h<h)a[1].l=max(a[1].l,h);
 if(++counter28>15000000||dep>61){
  printf("[FAIL] visits%lld depth%d",counter28,dep);for(auto x:a)printf(" %.5f-%.5f",1.*x.l/S,1.*x.h/S);puts("");exit(1);
 }
 depth=max(depth,I(dep));
 if(easy(a))return;
 int w[]={5,6,2,1,1},k=0;
 for(int j=1;j<5;j++)if(w[j]*(a[j].h-a[j].l)>w[k]*(a[k].h-a[k].l))k=j;
 Chart b=a;
 I m=(a[k].l+a[k].h)/2;check(m>a[k].l);
 a[k].h=b[k].l=m;
 visit(a,dep+1);visit(b,dep+1);
}
int main(int argc,char**argv){
 R u(0,S);
 for(int k=0;k<8;k++)if(argc==1||k==atoi(argv[1])){
  depth=counter28=0;
  if(k<3)visit({R(k*S/4,(k+1)*S/4),R(3*S/4,S),u,u,u});
  else if(k<7)visit({R(3*S/4,S),R(3*S/4,S),R((k-3)*S/4,(k-2)*S/4),u,u});
  else visit({R(3*S/8,S),R(9*S/16,3*S/4),u,u,u});
  printf("[PASS] direct %d visits%lld depth%lld\n",k,counter28,depth);fflush(stdout);
 }
 return 0;
}
