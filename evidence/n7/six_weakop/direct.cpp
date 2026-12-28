#include "../six_positions/bounds.cpp"
bool compare(A b){
 auto [x,y,w,e,f,t]=b;
 A a{x,y,1,w,e,f};
 I u[]={y.h,S,w.h,e.h,f.h};
 I val=up(x.h,4)+future(x.h/2,t.l,u,5);
 A c=a;
 for(int i=0;i<5;i++)for(int j=i+1;j<6;j++){
  if(c[i].l>c[j].l)std::swap(c[i].l,c[j].l);
  if(c[i].h>c[j].h)std::swap(c[i].h,c[j].h);
 }
 A best={c[2],c[3],c[4],1,c[1],c[0]};
 I low=lower(best,t,4);
 if(low>val)return true;
 val-=correction(half(x),1,0,&a[1],t,false);
 if(low>val||lower(best,t)>val)return true;
 return lower({c[1],c[3],c[4],1,c[2],c[0]},t)>val||lower({c[1],c[2],c[4],1,c[3],c[0]},t)>val;
}
bool reduce(A&b){
 if(b[0].l>2*b[1].h)return false;
 b[0].h=min(b[0].h,2*b[1].h);
 b[1].l=max(b[1].l,b[0].l/2);
#ifdef MID_TAIL
 I cap=S/4;
#else
 I cap=8*S/13;
#endif
 int k=-1;
 for(int i:{2,3,4})if(b[i].h>=cap){if(k>=0)return true;k=i;}
 if(k<0)return false;
 b[k].l=max(b[k].l,cap);return true;
}
void test(A b,int dep=0){
 if(!reduce(b))return;
 if(++nodes>60000000||dep>75){printf("[FAIL] nodes %lld dep %d",nodes,dep);for(auto x:b)printf(" %.6g:%.6g",double(x.l)/S,double(x.h)/S);puts("");exit(1);}
 deep=max(deep,I(dep));
 if(compare(b))return;
 int w[]={4,5,6,4,3,1},k=0;
 for(int i=1;i<6;i++)if(w[i]*(b[i].h-b[i].l)>w[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 A c=b;c[k].h=b[k].l=mid;
 test(c,dep+1);test(b,dep+1);
}
#ifndef MID_TAIL
void chart(R x,R y,const char* name){
 R u(0,S);
 nodes=deep=0;
 test({x,y,R(0,13*S/16),u,u,u});
 printf("[PASS] %s low %lld nodes depth %lld\n",name,nodes,deep);fflush(stdout);
 nodes=deep=0;
 test({x,y,R(13*S/16,S),u,R(7*S/8,S),u});
 printf("[PASS] %s high %lld nodes depth %lld\n",name,nodes,deep);fflush(stdout);
}
int main(){
 R p(0,5*S/8),q(5*S/8,up(2*S,3));
 chart(p,p,"both");
 chart(q,R(0,q.h),"large x");
 chart(p,q,"large y");
}
#endif
