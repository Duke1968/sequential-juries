#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main previous_main
#include "../unit_below/fifth.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif
R rough(R v,R q,R t,R C,R d,int ag){
 R target=(1+q)*(1-t*sq(v))/4,cost=0;
 for(int i:{1,-1})for(int j:{1,-1})cost=cost+branch(v,q,t,C,d,ag,i,j);
 return target-cost;
}
struct Branch{R x,y,s,O,N,A;};
R combine(R a,R b){return R(min(a.l,b.l),min(a.h,b.h));}
// Shifted endpoint secants as in unit_below/sixth.cpp.
bool refine=true;
template<class F>
R step(Branch W,R b,R c,R t,R q,bool move,int kind,F continuation){
 R x=W.x,y=W.y,s=W.s;
 R h=move?1:0;
 R rmax=plus(h-s);
 R g=sq(plus(b-x))/(4*b),G=sq(plus(c-y))/(4*c);
 auto calc=[&](bool act,bool act2,int index=0,int n=1){
    R X=x,Y=y,B=b,D0=c;
    if(act){X.h=min(B.h,X.h);B.l=max(X.l,B.l);}
    if(act2){Y.h=min(D0.h,Y.h);D0.l=max(Y.l,D0.l);}
    R H=act?bias(X,B,t,1):X,HH=act2?bias(Y,D0,t,1):Y;
    R L=act?bias(X,B,t,-1):R(0),LL=act2?bias(Y,D0,t,-1):R(0);
    R Q=act?prob(X,B,t,-1):R(0),QQ=act2?prob(Y,D0,t,-1):R(0);
    R m=plus(B-X),M=plus(D0-Y);
    R Fr=D(X,B,t),J=D(0-X,B,t),Fr1=D(Y,D0,t),J1=D(0-Y,D0,t);
    R r,ds,dl,dQ,dg;
    if(act&&act2){
        r=h-s;
        R dJ=0-t*(X*h+s*(D0+X+Y));
        R dF=t*(X*h+s*(D0-X-Y));
        dQ=(r*J+M*dJ-M*J1*h/D0)/(4*B);
        ds=(h+s-HH*dF)/Fr;
        dl=(r-LL*dJ)/J;
        dg=(r*(m+M)-sq(M)*h/D0)/(4*B);
    }else if(act){
        r=R(0,rmax.h);
        if(q.h<S){R span=m/(1-q);r.h=min(r.h,span.h);r.l=min(r.h,span.l);}
        if(n>1){
          I lo=r.l,span=r.h-r.l;
          r=R(lo+span*index/n,lo+span*(index+1)/n);
        }
        ds=s+r*(1-t*sq(X))/Fr;dl=r/J;
        dQ=r*J/(4*B);dg=r*m/(4*B);
    }else if(act2){
        r=R(min<I>(0,(h-s).l),0);
        if(q.h<S){R span=M/(1-q);r.l=max(r.l,-span.h);r.h=max(r.l,-span.l);}
        ds=s+r*(1-t*sq(Y))/Fr1;dl=r/J1;
        dQ=r*J1/(4*D0);dg=r*M/(4*D0);
    }else ds=s;
    R ans=combine(W.A*g+W.N*dg,W.A*G+W.O*dg);
    if(kind>=0){
       R A=combine(W.A*(1-Q)-W.N*dQ,W.A*(1-QQ)-W.O*dQ);
       ans=ans+continuation(Branch{H,HH,ds,W.O*(1-Q),W.N*(1-QQ),A});
    }
    if(kind<=0&&act){
       R A=combine(W.A*Q+W.N*dQ,W.A*QQ+W.O*dQ);
       ans=ans+continuation(Branch{L,LL,dl,W.O*Q,W.N*QQ,A});
    }
    return ans;
 };
 R ans=R(-10000);
 if(x.l<b.h){
    if(y.l<c.h)ans=big(ans,calc(true,true));
    if(y.h>=c.l&&s.l<h.h){
       int n=refine&&move&&q.h>63*S/64?8:1;
       for(int i=0;i<n;i++)ans=big(ans,calc(true,false,i,n));
    }
 }
 if(x.h>=b.l){
    if(y.l<c.h&&s.h>h.l)ans=big(ans,calc(false,true));
    if(y.h>=c.l)ans=big(ans,calc(false,false));
 }
 return ans;
}
// Fractions of d enclosing the final ability.
R elt=0,eht=1;
R net(R v,R q,R t,R C,R d,int ag){
 R target=(1+q)*(1-t*sq(v))/4,cost=0;
 for(int i:{1,-1})for(int j:{1,-1}){
    if(ag&&i==1&&j==1)continue;
    int tie=ag?j>0:j<0;
    R a=signedval(v,i);
    R u=bias(v,q,t,i),U=bias(v,1,t,i);
    R du=2*(1-t*sq(v))/(D(a,q,t)*D(a,1,t));
    R P0=prob(v,q,t,i),P1=prob(v,1,t,i),dp=a*(2-t*(q+sq(v)))/(4*q);
    R k=bias(u,C,t,j),K1=bias(U,C,t,j);
    if(k.l>=S)continue;
    bool some_copy=k.h>=S;k.h=min(k.h,S);
    R b=signedval(u,j),b1=signedval(U,j);
    R s=signedval(du,-j)*plus(2-t*sq(C)+t*C*(b+b1)+t*u*U)/(D(b,C,t)*D(b1,C,t));
    R W=(C+b)*D(b,C,t),W1=(C+b1)*D(b1,C,t);
    R dw=signedval(du,-j)*(2+t*(sq(C)-sq(u)-sq(U)-u*U));
    R A=combine(P0*dw+dp*W1,P1*dw+dp*W);
    auto sixth=[&](Branch B){
        if(d.h<=B.x.l)return R(0);
        R z=lower(d,B.x.l);
        check(z.l>0);
        auto finalvote=[&](Branch T){
          R eH=z*eht,eL=z*elt;
          R f=plus(eH-T.x),r=plus(1-T.x/eH);
          if(T.s.l>=0){
             R h=big(T.A*f,T.A*plus(eL-T.x))-2*T.N*T.s;
             R out=plus(h)*r/4;
             if(eL.l>0)out=out-plus(0-h)*plus(1-T.x/eL)/4;
             return out;
          }
          return r*(plus(T.A)*f+2*T.N*plus(0-T.s))/4;
        };
        R cost=step(B,z,z,t,q,false,tie?-1:1,finalvote);
        return d.l<=B.x.h?plus(cost):cost;
    };
    int kind=tie?0:(ag&&i>0?1:-1);
    R val=step(Branch{k,K1,s,P0*W,P1*W1,A},1,q,t,q,true,kind,sixth);
    cost=cost+(some_copy?plus(val):val);
 }
 return target-cost;
}


I floorA(R q,R t,R d){
 I a=15*S/32;
 if(q.h<=5*S/8||5*t.l>=S)a=5*S/8;
 if(10*q.l>=9*S && 10*d.l>=7*S)a=5*S/8;
 if(20*q.l>=19*S&&10*d.l>=8*S&&10*t.l>=3*S)a=3*S/4;
 return a;
}
bool feasible(Box p,int ag){
 R v=p[0],q=p[1],t=p[2],C=p[3],d=p[4];
 if(rough(v,q,t,C,d,ag).l>0)return true;
 if(d.l==0)return false;
 elt=0;eht=1;
 if(net(v,q,t,C,d,ag).l>0)return true;
 for(int j=0;j<16;j++){
   elt=rational(j,16);eht=rational(j+1,16);
   if(net(v,q,t,C,d,ag).l<=0)return false;
 }
 return true;
}
void explore(Box p,int ag,int depth=0){
 ++nodes;
 p[2].h=min(p[2].h,(1/sq(p[3])).h);
 p[0].h=min(p[0].h,p[1].h);
 if(ag)p[0].l=max(p[0].l,floorA(p[1],p[2],p[4])/2);
 p[1].l=max(p[1].l,p[0].l);
 if(p[2].h<p[2].l||p[0].h<p[0].l||p[1].h<p[1].l)return;
 if(feasible(p,ag)){++leaves;deep=max<I>(deep,depth);return;}
 if(depth>=78||nodes>30000000){
  printf("[FAIL] unresolved ag%d %d after %lld visits",ag,depth,nodes);
  for(auto a:p)printf(" %.6g..%.6g",double(a.l)/S,double(a.h)/S);
  puts("");exit(1);
 }
 I wt[]={8,7,8,4,6};int j=0;I span=0;
 for(int i=0;i<5;i++){
  I v=wt[i]*(p[i].h-p[i].l);
  if(v>span){span=v;j=i;}
 }
 I mid=(p[j].h+p[j].l)/2;
 check(mid>p[j].l);Box r=p;
 p[j].h=mid;r[j].l=mid;
 explore(p,ag,depth+1);explore(r,ag,depth+1);
}

int use=0;
R val(R v,R q,R t,R C,R d,int ag){
 if(use)return net(v,q,t,C,d,ag);
 return rough(v,q,t,C,d,ag);
}
bool combinepair(Box p,R v,R debt,int depth){
 R A=val(v,p[1],p[2],p[3],p[4],1);
 if((v*A).l>debt.h)return true;
 if(depth<=0||v.l==v.h)return false;
 I middle=(v.h+v.l)/2;
 return combinepair(p,R(v.l,middle),debt,depth-1)&&combinepair(p,R(middle,v.h),debt,depth-1);
}
bool any(Box p,int depth){
 R m=p[0],q=p[1],t=p[2],C=p[3],d=p[4];
 R B=val(m,q,t,C,d,0);
 if(B.l>=0)return true;
 I a=floorA(q,t,d);
 I l=max(m.l,min(a-m.h,a/2+(m*(1-3*t/4)).l)),h=min(q.h,3*S/4);
 if(10*q.l>=9*S && 10*d.l>=7*S)
    l=max(l,min(7*S/10-m.h,3*S/16+(m*(1-3*t/4)).l));
 if(l>h)return true;
 R debt=m*plus(0-B);
 if(debt.h>=S/5&&depth<25)return false;
 int k=min(16,depth/4+1);
 return combinepair(p,R(l,h),debt,k);
}
bool feasible2(Box p,int dep){
 refine=dep>=35;
 use=0;
 if(any(p,dep))return true;
 if(!p[4].l||dep<12)return false;
 use=1;
 elt=0;eht=1;
 if(any(p,dep))return true;
 if(dep<24)return false;
 int n=refine?16:8;
 for(int i=0;i<n;i++){
  elt=rational(i,n);eht=rational(i+1,n);
  if(!any(p,dep))return false;
 }
 return true;
}
void explorePair(Box p,int ag,int depth=0){
 ++nodes;
 p[2].h=min(p[2].h,(1/sq(p[3])).h);
 p[0].h=min(p[0].h,p[1].h);
 if(ag)p[0].l=max(p[0].l,floorA(p[1],p[2],p[4])/2);
 p[1].l=max(p[1].l,p[0].l);
 if(p[2].h<p[2].l||p[0].h<p[0].l||p[1].h<p[1].l)return;
 if(feasible2(p,depth)){++leaves;deep=max<I>(deep,depth);return;}
 if(depth>=78||nodes>30000000){
  printf("[FAIL] unresolved ag%d %d after %lld visits",ag,depth,nodes);
  for(auto a:p)printf(" %.6g..%.6g",double(a.l)/S,double(a.h)/S);
  puts("");exit(1);
 }
 I wt[]={8,7,8,4,6};int j=0;I span=0;
 for(int i=0;i<5;i++){
  I v=wt[i]*(p[i].h-p[i].l);
  if(v>span){span=v;j=i;}
 }
 I mid=(p[j].h+p[j].l)/2;
 check(mid>p[j].l);Box r=p;
 p[j].h=mid;r[j].l=mid;
 explorePair(p,ag,depth+1);explorePair(r,ag,depth+1);
}

int main(int argc,char **argv){
 int cuts[]={0,12,13,14,15,16};
 int only=-1;
 if(argc!=1){
   if(argc!=2||argv[1][0]<'0'||argv[1][0]>'5'||argv[1][1])return 2;
   only=argv[1][0]-'0';
 }
 for(int part=0;part<=5;part++){
   if(only!=-1&&part!=only)continue;
   int ag=(part==0);
   nodes=leaves=deep=0;
   refine=ag;
   Box start={R(0,ag?3*S/4:S/2),R(5*S/16,S),R(0,up(64*S,169)),R(13*S/8,7*S/4),R(0,S)};
   if(ag)explore(start,ag);
   else {
      start[4]=R(cuts[part-1]*S/16,cuts[part]*S/16);
      explorePair(start,ag);
   }
   std::printf("[PASS] unit fifth, part=%d boxes=%lld depth=%lld\n",part,leaves,deep);
   std::fflush(stdout);
 }
 return 0;
}
