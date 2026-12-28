#define Q0FIRST_PROBE
#include "verify.cpp"
int main(){
 int j,third,threshold;I step;
 while(std::scanf("%d %d %d %lld",&j,&third,&threshold,&step)==4){
  B b;
  for(R& v:b){I n;check(std::scanf("%lld",&n)==1);v=pt(n);}
  trial::Id id;for(int&i:id)check(std::scanf("%d",&i)==1);
  if(threshold)b[2]=plusK(plusK(half(b[0]),b[1],b[6]),1,b[6]);
  R old=trial::pointscore(b,qfirst::org,true),fresh=trial::pointscore(b,id,third);
  B q=b;q[0].h=b[5].h;q[5].l=b[0].l;
  auto s=trial::score(q,qfirst::org,true);
  R exchange=s.d[0]-s.d[5];
  if(threshold)b[2].l-=step;
  b[j].h+=step;
  auto o=trial::score(b,qfirst::org,true),f=trial::score(b,id,third);
  R slope=j==6?f.t-o.t:f.d[j]-o.d[j];
  std::printf("%lld %lld %lld %lld %lld %lld %lld %lld\n",old.l,old.h,fresh.l,fresh.h,slope.l,slope.h,exchange.l,exchange.h);
 }
}
