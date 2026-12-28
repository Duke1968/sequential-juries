#define Q2SIXLOW_PROBE
#include "../q2sixlow/verify.cpp"
int main(){
 int j,three,k,l;I step;
 trial::Id org{0,1,2,3,4,5};
 while(std::scanf("%d %d %d %d %lld",&j,&three,&k,&l,&step)==5){
   B b;trial::Id id;
   for(R& v:b){I n;check(std::scanf("%lld",&n)==1);v=pt(n);}
   for(int&i:id)check(std::scanf("%d",&i)==1);
   R old=trial::pointscore(b,org,true),fresh=trial::pointscore(b,id,three);
   B wide=b;R u(b[k].l,b[l].h);wide[k]=wide[l]=u;
   auto g=trial::score(wide,org,true);
   R ex=g.d[k]-g.d[l];
   b[j].h+=step;
   auto X=trial::score(b,org,true),Y=trial::score(b,id,three);
   R df=j==6?Y.t-X.t:Y.d[j]-X.d[j];
   std::printf("%lld %lld %lld %lld %lld %lld %lld %lld\n",
       old.l,old.h,fresh.l,fresh.h,ex.l,ex.h,df.l,df.h);
 }
}
