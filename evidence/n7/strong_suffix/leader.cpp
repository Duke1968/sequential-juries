#define N7_FIRST_D_BELOW_HELPERS_ONLY
#include "../first_d_below/verify.cpp"
using Cell=std::array<R,5>;

bool check_case(Cell &box){
 auto &[d,t,C,a,b]=box;
 if(d.l>d.h||C.l>C.h)return true;
 R k=bias(d,1,t,-1),J=bias(d,1,t,1);
 if(J.l>=C.h)return true;
 C.l=max(C.l,J.l);
 J.h=min(C.h,J.h);
 R pl=prob(d,1,t,-1),pj=1-pl;
 R loss=pj*prob(J,C,t,-1)/4;
 a.l=max(a.l,k.l);b.l=max(b.l,a.l);
 C.l=max(C.l,b.l);b.h=min(C.h,b.h);
 a.h=min({a.h,b.h,J.h});k.h=min(k.h,a.h);
 if(C.l>C.h||a.l>a.h||b.l>b.h||k.l>k.h)return true;
 R A=bias(k,a,t,-1),B=bias(k,b,t,-1);
 R ps=k*(2-t*(sq(k)+a*b))/(4*a*b);
 R ss=2*(1-t*sq(k))/(D(0-k,a,t)*D(0-k,b,t));
 R gain=(1-sq(k)/(a*b))/4;
 R q=prob(B,C,t,-1),j=bias(B,C,t,-1);
 R slope=(C-A)/(2*C)+(2+t*sq(C))*b/(16*C);
 R price=q*plus(1-sq(j/b))/4;
 R U=gain+ps*sq(C-B)/(4*C)-prob(k,a,t,-1)*(ss*slope+price);
 return (pl*U-loss).l>0;
}
void visit(Cell box,int depth=0){
 if(++nodes>5000000||depth>60){
  printf("[FAIL] visits %lld depth %d",nodes,depth);
  for(auto r:box)printf(" %lld:%lld",r.l,r.h);
  puts("");std::exit(1);
 }
 if(check_case(box)){++leaves;deep=max<I>(deep,depth);return;}
 int j=0;int wt[]={7,2,5,5,5};
 for(int i=1;i<5;i++)if((box[i].h-box[i].l)*wt[i]>(box[j].h-box[j].l)*wt[j])j=i;
 Cell r=box;I mid=(box[j].l+box[j].h)/2;
 check(mid>box[j].l);
 box[j].h=r[j].l=mid;
 visit(r,depth+1);visit(box,depth+1);
}
int main(){
 visit({R(0,S/2),R(0,S),R(S/2,S),R(S/4,3*S/4),R(S/2,S)});
 printf("[PASS] leader %lld visits %lld leaves depth %lld\n",nodes,leaves,deep);
}
