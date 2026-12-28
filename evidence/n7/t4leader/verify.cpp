// Pair ++-+ (the leader) with ++-- (the tie).
#define N7_FIRST_D_BELOW_HELPERS_ONLY
#include "../first_d_below/verify.cpp"
using Cell=std::array<R,5>;

bool check_case(Cell &box, bool active){
 auto &[d,t,C,a,b]=box;
 if(!active&&C.h<8*S/13)d.l=max(d.l,25*S/208);
 if(!active&&d.h<25*S/208)C.l=max(C.l,8*S/13);
 if(d.l>d.h||C.l>C.h)return true;
 R k=bias(d,1,t,-1),J=bias(d,1,t,1);
 if(J.l>=C.h)return true;
 C.l=max(C.l,J.l);
 J.h=min(C.h,J.h);
 R pl=prob(d,1,t,-1),pj=1-pl;
 R loss=pj*prob(J,C,t,-1)/4;
 if(!active){
   R s=cap(rational(5,8),d+rational(63,250));
   R r=bias(s,1,t,-1);
   if(r.l>=k.h)return true;
   R delta=plus(k-r),u=C-k;
   return (pl*u*(6*u-5*delta)-20*C*delta*loss).l>0;
 }
 a.l=max(a.l,k.l);b.l=max(b.l,a.l);
 a.h=min(a.h,b.h);k.h=min(k.h,a.h);
 if(a.l>a.h||b.l>b.h||k.l>k.h)return true;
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
void visit(Cell box,bool active,int depth=0){
 if(++nodes>5000000||depth>60){
  printf("[FAIL] branch %d visits %lld depth %d",int(active),nodes,depth);
  for(auto r:box)printf(" %.8g..%.8g",double(r.l)/S,double(r.h)/S);
  puts("");std::exit(1);
 }
 if(check_case(box,active)){++leaves;deep=max<I>(deep,depth);return;}
 int j=0;int wt[]={7,2,5,5,5};
 for(int i=1;i<5;i++)if((box[i].h-box[i].l)*wt[i]>(box[j].h-box[j].l)*wt[j])j=i;
 Cell r=box;I mid=(box[j].l+box[j].h)/2;
 check(mid>box[j].l);
 box[j].h=r[j].l=mid;
 visit(r,active,depth+1);visit(box,active,depth+1);
}
int main(){
 for(bool active:{false,true}){
  nodes=leaves=deep=0;
  R unit(0,S),d(active?0:S/16,S/2),C(S/2,S),a=active?R(S/4,S/2):R(0);
  visit({d,unit,C,a,a},active);
  printf("[PASS] leader %s visits %lld leaves %lld depth %lld\n",active?"active":"copy",nodes,leaves,deep);
 }
}
