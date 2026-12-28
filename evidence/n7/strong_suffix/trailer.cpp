#define N7_ORDERED_SUFFIX_HELPERS_ONLY
#include "../suffix_ordered/verify.cpp"
const R th=rational(5,4);
R credit(R h){
 return rational(h.l<3*S/16?80:h.l<6*S/16?61:h.l<7*S/16?58:h.l<8*S/16?55:h.l<9*S/16?48:h.l<10*S/16?38:h.l<11*S/16?20:0,1000);
}
R pt(I x){return R(x,x);}
R l(R x){return pt(x.l);}
// Two evaluations of the trailer gain, in units of 1-h.
R margin(R h,R u,R v,R t){
 if(h.l<S/8 && (v.h-v.l>S/4||u.h-u.l>S/4||h.h-h.l>S/16))return -1;
 R w=1-h;
 Z y(u,v,1),z(v,u,-1);
 Z X=h+w*y,W=h+w*z;
 Z D=2+t*h*w*y;
 Z R0=(sq(1+t*h)*w*sq(y)+2*y*(h*h*h*t*(t-2)+3*h+2)-4*(1+h)*(1-t*h*h))/(16*X*D);
 Z J=(1-t*h*h)*y/D;
 Z j=h+w*J;
 Z E=2+t*j*w*(1-J);
 Z loss=(1-J)*(1+t*j)/E-(1-z);
 Z m=(X+h)*D*(1+j)*E/(64*X*W);
 Z score=y*R0+psq(loss)*m;

 R out=score.s;
 if(u.h<(S*5/9)+1)out=out+plus(th-u/(1-u))*plus(0-R0.a);
 // The second evaluation uses T(u)+v[T] before the lambda increment.
 R N=sq(1+t*h)*w,F1=2*(h*h*h*t*(t-2)+3*h+2),F0=4*(1+h)*(1-t*h*h);
 R z0=2*h,z1=w*(2+t*sq(h)),z2=t*h*sq(w);
 R numerator=z0*(N*(v+u)+F1)+z1*F0+z2*F0*(v+u)+(z1*N-z2*F1)*u*v;
 R xx=1-w*(1-u),yy=1-w*(1-v);
 R Tv=(N*sq(u)+F1*u-F0)/(16*xx*D.a);
 R ratioY=ratio(l(v),1-l(w)*(1-l(v)));
 R deltaT=plus(numerator)*ratioY/(16*xx*D.a*D.b);
 R lam=1;
 if(u.l*9<5*S)lam=lesser(1,u/(1-lesser(u,rational(5,9)))+1-th);
 R improved=deltaT+big(Tv,lam*Tv)+(psq(loss)*m).s;
 out=big(out,improved);
 return h.l<S/2?out-credit(h):out;
}

bool checkT(Box p){
 auto [h,u,v,t]=p;
 return margin(h,u,v,t).l>0;
}
void traverse(Box p,int depth=0){
 auto &[r,k,v,t]=p;
 if(r.h<S/2)k.l=max(k.l,down((S/2-r.h)*S,S-r.h));
 if(k.h<S/2)r.l=max(r.l,down((S/2-k.h)*S,S-k.h));
 if(r.l>r.h||k.l>k.h)return;
 v.h=min(v.h,(k+(1-k)*rational(8,15)).h); v.l=max(v.l,k.l);k.h=min(v.h,k.h);
 if(k.l>k.h||v.l>v.h)return;
 t.h=min({t.h,((1-rational(1,16)/r)*128/105).h,ratio(1,4*sq(r)).h});
 if(t.l>t.h)return;
 if(++nodes>7000000||depth>=60){
    printf("[FAIL] nodes%lld dep%d",nodes,depth);
    for(auto a:p)printf(" %lld:%lld",a.l,a.h);
    puts("");std::exit(1);
 }
 if(checkT(p)){++leaves;deep=max<I>(deep,depth);return;}
 int w[]={4,3,2,6},j=0;
 for(int i=1;i<4;i++)if(w[i]*(p[i].h-p[i].l)>w[j]*(p[j].h-p[j].l))j=i;
 Box b=p;
 I mid=(p[j].l+p[j].h)/2;check(mid>p[j].l);
 p[j].h=b[j].l=mid;
 traverse(p,depth+1);traverse(b,depth+1);
}
int main(){
 I n=0,u=0,h=0;
 for(int i=2;i<32;i++){
    nodes=leaves=deep=0;
    traverse({R(i*S/32,(i+1)*S/32),R(0,S),R(0,S),R(0,S)});
    n+=nodes;u+=leaves;h=max(h,deep);
 }
 printf("[PASS] trailer %lld visits %lld leaves depth %lld\n",n,u,h);
}

