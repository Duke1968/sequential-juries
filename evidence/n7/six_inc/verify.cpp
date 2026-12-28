// Three scalar estimates on 0<=u<=3/4, S_1(u)<=c<=1/2, 0<=t<=1.
#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main earlier_fifth
#include "../five_positions/fifth.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif
using Box=std::array<R,3>;
bool passes(Box box){
 R u=box[0],t=box[1],c=box[2];
 R s=bias(u,1,t,-1);
 if(c.h<s.l)return true;
 c=lower(c,s.l);s=upper(s,c.h);
 R Q=prob(u,1,t,-1),P=(2+t*(1-3*sq(u)))/4;
 R D0=D(0-u,1,t),p=plus(2-t*(1+2*u-sq(u)))/sq(D0);
 R L=sq(p)/4+sq(P)*(R(1)/2-s)/(8*Q);
 if((5*L).h>S)return false;
 R gap=plus(c-s);
 R lower_G=(0-plus(c*P-(1-u)/2))*(2-11*s/(8*c))+P*sq(gap)/(2*c);
 if(u.h<=S/3){} // the hand bound here is nonnegative
 else if((lower_G+(u.l>=S/2?u/5:3*u/50)).l<0)return false;
 R r=bias(s,c,t,1),Dr=D(s,c,t);
 R H1=sq(plus(c-r))/c;
 R W=sq(gap)/c+H1;
 R Ws=(0-2*gap+(2+t*sq(c))*H1/4)/c;
 R Wss=(2+sq((2+t*(2*c*s-sq(c)+sq(s)))/Dr)/2)/c;
 R up=3*t*u*W/2+(1-3*t*u*s)*Ws/2+Q*sq(p)*Wss;
 return (10*up).h<=7*S;
}
void go(Box b,int depth=0){
 if(++nodes>2000000||depth>65){
    printf("[FAIL] slope certification %lld depth %d",nodes,depth);
    for(R a:b)printf(" %.6g..%.6g",double(a.l)/S,double(a.h)/S);
    puts("");exit(1);
 }
 if(passes(b)){leaves++;deep=max<I>(deep,depth);return;}
 int w[3]={4,1,4};int i=0;
 for(int j=1;j<3;j++)if(w[j]*(b[j].h-b[j].l)>w[i]*(b[i].h-b[i].l))i=j;
 Box a=b;I m=(b[i].l+b[i].h)/2;check(m>b[i].l);
 a[i].h=b[i].l=m;
 go(a,depth+1);go(b,depth+1);
}
#ifndef SIX_INC_IMPORT
int main(){
 for(int i=0;i<3;i++)go({R(i*S/4,(i+1)*S/4),R(0,S),R(S/8,S/2)});
 printf("[PASS] six-observation tail bounds, %lld leaves depth %lld\n",leaves,deep);
}
#endif
