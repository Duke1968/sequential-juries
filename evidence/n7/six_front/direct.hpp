namespace caps {
#include "../six_positions/bounds.cpp"
bool direct(A a,R t){
 I tail[5];
 for(int i=0;i<5;i++)tail[i]=a[i+1].h;
 I val=S/4+future(S/2,t.l,tail,5);
 A c=a;
 for(int i=0;i<5;i++)for(int j=i+1;j<6;j++){
  if(c[i].l>c[j].l)std::swap(c[i].l,c[j].l);
  if(c[i].h>c[j].h)std::swap(c[i].h,c[j].h);
 }
 A best={c[2],c[3],c[4],1,c[1],c[0]};
 I low=lower(best,t,4);
 if(low>val)return true;
 val-=correction(half(a[0]),1,0,&a[1],t,false);
 if(low>val||lower(best,t)>val)return true;
 return lower({c[2],c[3],1,c[4],c[1],c[0]},t)>val||lower({c[1],c[3],c[4],1,c[2],c[0]},t)>val||lower({c[1],c[2],c[4],1,c[3],c[0]},t)>val;
}
}
bool direct(Box b){
 auto [x,t,z,w,c,d]=b;
 auto lift=[](R a)->caps::R{return {4*a.l,4*a.h};};
 return caps::direct({1,lift(x),lift(z),lift(w),lift(c),lift(d)},lift(t));
}
bool reduced(Box &b){
 int m=0,k=0,n=0;
 for(int i:{0,2,3,4,5}){
  if(9*b[i].h>=8*S)++m,k=i;
  if(7*b[i].h>=2*S)++n;
 }
 if(m==0||n<2)return true;
 if(m==1)b[k].l=max(b[k].l,8*S/9);
 return false;
}

