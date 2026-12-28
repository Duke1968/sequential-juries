#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main previous_main
#include "../unit_below/sixth.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif

// Bounds on the seventh ability. L,H change only between evaluations.
R L=0,H=1;
R terminal(Branch W){
 R f=plus(H-W.x);
 if(W.s.l>=0){
    R val=W.A*f-2*W.N*W.s;
    val=big(val,W.A*plus(L-W.x)-2*W.N*W.s);
    R cost=plus(val)*f/(4*H);
    if(L.l)cost=cost-plus(0-val)*plus(L-W.x)/(4*L);
    return cost;
 }
 return plus(W.A)*sq(f)/(4*H)+W.N*plus(0-W.s)*f/(2*H);
}
// Same directed branch arithmetic as unit_below/sixth.cpp.
// The only extra restriction is simultaneous activity of voter five
// under signs (+,-) after applying the tie sorting cutoff.
template<class F>
R step2(Branch W,R b,R c,R t,R q,bool move,int kind,F continuation,bool active){
 R x=W.x,y=W.y,s=W.s;
 R h=move?1:0;
 R rmax=plus(h-s);
 R g=sq(plus(b-x))/(4*b),G=sq(plus(c-y))/(4*c);
 auto calc=[&](bool act,bool act2){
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
 if(active)return calc(true,true);
 R ans=R(-10000);
 if(x.l<b.h){
    if(y.l<c.h)ans=big(ans,calc(true,true));
    if(y.h>=c.l&&s.l<h.h)ans=big(ans,calc(true,false));
 }
 if(x.h>=b.l){
    if(y.l<c.h&&s.h>h.l)ans=big(ans,calc(false,true));
    if(y.h>=c.l)ans=big(ans,calc(false,false));
 }
 return ans;
}
R branch2(R v,R q,R t,R C,R c,int ag,int i,int j){
 if(ag&&i==1&&j==1)return 0;
 int tie=ag?j>0:j<0;
 R a=signedval(v,i);
 R u=bias(v,q,t,i),U=bias(v,1,t,i);
 R du=2*(1-t*sq(v))/(D(a,q,t)*D(a,1,t));
 R P0=prob(v,q,t,i),P1=prob(v,1,t,i),dp=a*(2-t*(q+sq(v)))/(4*q);
 R k=bias(u,C,t,j),K1=bias(U,C,t,j);
 if(k.l>=S)return 0;
 bool some_copy=k.h>=S;k.h=min(k.h,S);
 R b=signedval(u,j),b1=signedval(U,j);
 R s=signedval(du,-j)*plus(2-t*sq(C)+t*C*(b+b1)+t*u*U)/(D(b,C,t)*D(b1,C,t));
 R W=(C+b)*D(b,C,t),W1=(C+b1)*D(b1,C,t);
 R dw=signedval(du,-j)*(2+t*(sq(C)-sq(u)-sq(U)-u*U));
 R A=combine(P0*dw+dp*W1,P1*dw+dp*W);
 auto sixth=[&](Branch B){return step(B,1,q,t,q,true,tie?-1:1,terminal);};
 int kind=tie?0:(ag&&i>0?1:-1);
 R cost=step2(Branch{k,K1,s,P0*W,P1*W1,A},c,c,t,q,false,kind,sixth,i>0&&j<0);
 return some_copy?plus(cost):cost;
}
using Box=std::array<R,5>;

R margin(Box p,int ag){
 R v=p[0],q=p[1],t=p[2],C=p[3],c=p[4];
 R target=(1+q)*(1-t*sq(v))/4;
 R cost=0;
 for(int i:{1,-1})for(int j:{1,-1})cost=cost+branch2(v,q,t,C,c,ag,i,j);
 return target-cost;
}
bool prove2(Box p,int ag){
 R m=cap(p[0],rational(1,2));
 R k=bias(bias(m,p[1],p[2],1),p[3],p[2],-1);
 if(p[4].h<=k.l)return true;
 p[4].l=max(p[4].l,k.l);
 if(prove(p,ag))return true;
 L=0;H=rational(7,8);
 if(margin(p,ag).l<=0)return false;
 L=H;H=rational(15,16);
 if(margin(p,ag).l<=0)return false;
 L=H;H=1;
 return margin(p,ag).l>0;
}
void visit2(Box p,int ag,int depth=0){
 ++nodes;
 p[2].h=min(p[2].h,(1/sq(p[3])).h);
 p[0].h=min(p[0].h,up(p[1].h,1));
 p[1].l=max(p[1].l,down(p[0].l,1));
 if(p[2].h<p[2].l||p[0].h<p[0].l||p[1].h<p[1].l)return;
 if(prove2(p,ag)){++leaves;deep=max<I>(deep,depth);return;}
 if(depth>=75||nodes>60000000){
  std::printf("[FAIL] unresolved %d at depth %d after %lld visits",ag,depth,nodes);
  for(auto a:p)std::printf(" %.6g..%.6g",double(a.l)/S,double(a.h)/S);
  std::puts("");std::exit(1);
 }
 I wt[]={8,7,8,4,6};int j=0;I span=0;
 for(int i=0;i<5;i++){
  I v=wt[i]*(p[i].h-p[i].l);
  if(v>span){span=v;j=i;}
 }
 I mid=(p[j].h+p[j].l)/2;
 check(mid>p[j].l);Box r=p;
 p[j].h=mid;r[j].l=mid;
 visit2(p,ag,depth+1);visit2(r,ag,depth+1);
}
int main(){
 for(int ag:{1,0}){
  nodes=leaves=deep=0;
  visit2({R(0,ag?3*S/4:S/2),R(5*S/16,S),R(0,up(64*S,169)),R(13*S/8,7*S/4),R(7*S/16,S)},ag);
  std::printf("[PASS] sixth ag=%d boxes=%lld depth=%lld\n",ag,leaves,deep);std::fflush(stdout);
 }
}
