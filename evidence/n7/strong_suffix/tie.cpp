#define N7_ORDERED_SUFFIX_HELPERS_ONLY
#include "../suffix_ordered/verify.cpp"
const R th=rational(5,4);
R credit(R h){
 return rational(h.l<3*S/16?80:h.l<6*S/16?61:h.l<7*S/16?58:h.l<8*S/16?55:h.l<9*S/16?48:h.l<10*S/16?38:h.l<11*S/16?20:0,1000);
}
// Final observation after dissent at ability one.
Z N(Z j,Z b,R t){
 Z D=2-t*j*(1+j);
 return (1-j)*psq(b*D-1+j)/(16*b*D);
}
// Lower bound for S_r(r) at a live tie r<a. Weighted credit is used only below 1/2.
bool tie(Box p){
 R r=p[0],k=p[1],v=p[2],t=p[3];
 R a=1-(1-r)*(1-k),b=1-(1-a)*(1-v),w=plus(th*(1-k)-k);
 R G=(1-r)*credit(r);
 R price=G/2;
 if(r.l>=S/2){G=price=R(0);if(!w.h)return true;} // U>0 by spacing
 R gap=(1-r)*k,wide=(1-r)*(1-(1-k)*(1-v));
 R A=2+t*r*gap,D=2-t*r*(a+r),B=2+t*r*wide,E=2-t*r*(b+r),H=1-t*sq(r);
 // Moment difference through six and secants of the final gains.
 R U=(a+b)*H*sq(H)/(A*B*D*E);
 R p1=wide*E/(4*b),dp=r*((2-t*sq(r))/(a*b)-t)/4;
 R J=r+gap*H/A,J1=r+wide*H/B;
 R capM=big(big(gap/D,wide/E),big(J,J1));
 if((2-t*capM*(1+capM)).l<S/4)return false;
 Z X=N(Z(J,J1,2*H/(A*B)),Z(b,a,-1),t),Y=N(Z(gap/D,wide/E,2*H/(D*E)),Z(b,a,-1),t);
 U=U+(1-p1)*X.s+p1*Y.s+dp*(Y.a-X.a);
 if(w.h==0)return (U+G).l>price.h;
 if(k.h>=S)return false;
 if(a.h>7*S/8){
    if(a.l<S/2)return false;
    R F=tied_score(r,k,a,b,v,t,true,true);
    return (k*(U+G-price)+w*F).l>0;
 }
 // From the score after the unit voter acting alone, subtract N(r) on both sides.
 Z diff=N(Z(r,J,H/A),b,t);
 R loss=(a+r)*sq(H)/(4*A*D)+diff.s+D/(4*a)*(Y.a-X.a);
 R margin=U+G-price-w*loss/(1-k);
 if(margin.l>0)return true;
 R q=2-t*r*(1+r),s=(1-r)/q,D2=2-t*s*(b+s);
 R gain=(1-r)*q*plus(b-s)*sq(plus(a*D2-b+s))/(64*a*b*D2*(1-a));
 R q1=2+t*r*(1-r),s1=(1+r)/q1,D3=2-t*s1*(b+s1);
 R d=plus(b-s1);
 R extra=(1+r)*q1*d*(4*d+sq(plus(a*D3-b+s1))/(a*D3))/(64*b*(1-a));
 return (k*margin+w*(gain+extra)).l>0;
}
void traverse(Box p,int depth=0){
 auto &[r,k,v,t]=p;
 if(r.h<S/2)k.l=max(k.l,down((S/2-r.h)*S,S-r.h));
 if(k.h<S/2)r.l=max(r.l,down((S/2-k.h)*S,S-k.h));
 if(r.l>r.h||k.l>k.h)return;
 t.h=min({t.h,((1-rational(1,8)/r)*32/21).h,ratio(4,9*sq(r)).h});
 if(t.l>t.h)return;
 if(++nodes>80000000||depth>=60){
    printf("[FAIL] nodes%lld dep%d",nodes,depth);
    for(auto a:p)printf(" %lld:%lld",a.l,a.h);
    puts("");std::exit(1);
 }
 if(tie(p)){++leaves;deep=max<I>(deep,depth);return;}
 int w[]={7,7,4,2},j=0;
 for(int i=1;i<4;i++)if(w[i]*(p[i].h-p[i].l)>w[j]*(p[j].h-p[j].l))j=i;
 Box b=p;
 I mid=(p[j].l+p[j].h)/2;check(mid>p[j].l);
 p[j].h=b[j].l=mid;
 traverse(p,depth+1);traverse(b,depth+1);
}
int main(){
 I n=0,u=0,h=0;
 for(int i=4;i<32;i++){
    nodes=leaves=deep=0;
    traverse({R(i*S/32,(i+1)*S/32),R(0,S),R(0,rational(8,15).h),R(0,S)});
    n+=nodes;u+=leaves;h=max(h,deep);
 }
 printf("[PASS] active tie %lld visits %lld leaves depth %lld\n",n,u,h);
}

