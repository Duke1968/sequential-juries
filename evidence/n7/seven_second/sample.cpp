#define main seven_second_main
#include "verify.cpp"
#undef main
int main(){
   int q;
   while(scanf("%d",&q)==1){
      late=q;
      C a;
      for (auto &u:a){
         if(scanf("%lld%lld",&u.l,&u.h)!=2) return 1;
      }
      auto [x,z,t,H,J]=a;
      printf("%lld %lld %lld\n",through4(x,z,t,H),fifth(x,z,t,H,J),old4(x,z,t,H,J));
   }
}
