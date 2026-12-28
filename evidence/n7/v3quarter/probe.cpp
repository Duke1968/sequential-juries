#define V3PROMOTE_PROBE
#include "../v3promote/verify.cpp"
#include <iostream>
int main(){
 I X,Y,Z,C,D,E,T;
 while(std::cin>>X>>Y>>Z>>C>>D>>E>>T){
    R x=pt(X),y=pt(Y),z=pt(Z),c=pt(C),d=pt(D),t=pt(T);
    R q=half(x),p=prob(q,y,t);
    I step=S/8,a=E/step*step;
    for(R r:{R(0,S),R(a,min(a+step,S)),pt(E)}){
       tight::rel=r;
       I m=tight::conditional({plusK(q,y,t),z,c,d,0,t},1);
       I n=tight::conditional({km(q,y,t),z,c,d,0,t},0);
       I l=m>n?p.l:p.h;
       std::cout<<floorq(l*m+(S-l)*n,S)<<' ';
    }
    std::cout<<'\n';
 }
}
