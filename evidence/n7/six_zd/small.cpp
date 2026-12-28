#include "../six_positions/bounds.cpp"
bool trim(A &a){
 auto &[x,y,z,c,d,t]=a;
 x.h=min(x.h,y.h);y.l=max(x.l,y.l);
 c.l=max(c.l,d.l);d.h=min(d.h,c.h);
 z.h=min(z.h,d.h);d.l=max(d.l,z.l);
 y.h=min(y.h,2*z.h);
 if(c.h<8*S/13)y.l=max(y.l,8*S/13);
 if(y.h<8*S/13)c.l=max(c.l,8*S/13);
 for(auto i:a)if(i.l>i.h)return false;
 z.l=max(z.l,kplus(x.l/2,y.l,t.h,false));
 return z.l<=z.h;
}
bool direct(A b){
 auto [x,y,z,c,d,t]=b;
 I u[]={y.h,z.h,S,c.h,d.h};
 I top=up(x.h,4)+future(x.h/2,t.l,u,5);
 A a={x,y,z,1,c,d};
 for(int i=0;i<5;i++)for(int j=i+1;j<6;j++){
    if(a[i].l>a[j].l)std::swap(a[i].l,a[j].l);
    if(a[i].h>a[j].h)std::swap(a[i].h,a[j].h);
 }
 A ado={a[2],a[3],a[4],1,a[1],a[0]};
 I v=lower(ado,t,4);
 if(v>top)return true;
 A seq={x,y,z,1,c,d};
 top-=correction(half(x),1,0,&seq[1],t,false);
 return v>top||lower(ado,t)>top||lower({a[1],a[3],a[4],1,a[2],a[0]},t)>top||lower({x,y,d,1,c,z},t)>top;
}
int dim(A o){
 const int weights[]={3,4,5,4,4,1};
 int k=0;
 for(int i=1;i<6;i++)if(weights[i]*(o[i].h-o[i].l)>weights[k]*(o[k].h-o[k].l))k=i;
 return k;
}

I nmax=0,depth_max=0;
void recurse(A o,int j,int dep=0){
 if(!trim(o))return;
 if(++nmax>90000000||dep>72){
    printf("[FAIL] chart %d visits %lld depth %d",j,nmax,dep);
    for(R a:o)printf(" %.7g..%.7g",double(a.l)/S,double(a.h)/S);
    puts("");exit(1);
 }
 depth_max=max<I>(depth_max,dep);
 if(direct(o))return;
 int k=dim(o);
 I m=(o[k].l+o[k].h)/2;check(m>o[k].l);
 A l=o;l[k].h=o[k].l=m;
 recurse(l,j,dep+1);recurse(o,j,dep+1);
}
int main(){
 R b(0,S);
 recurse({b,b,R(0,3*S/8),b,b,b},2);
 printf("[PASS] small third visits %lld depth %lld\n",nmax,depth_max);
}
