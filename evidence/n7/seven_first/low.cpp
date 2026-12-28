// Seven votes, strongest first. Use (x,z,w,c,d,e,t) in strongest units.
#define N7_DEEP_TEST
#include "../seven_deep/verify.cpp"

inline bool helps(B b){
 auto [x,z,w,c,d,e,t]=b;
 R unit(S/2,S/2);
 I caps[]={x.h,z.h,w.h,c.h,d.h,e.h};
 I ub=S/4+future(S/2,t.l,caps,6);
 B r=sorted7(b);
 A ado={r[3],r[4],r[5],1,r[2],r[1]};
 I f=lower(ado,t,4);
 if(f>ub)return true;
 R seq[]={x,z,w,c,R(d.h,d.h),R(e.h,e.h)};
 ub-=loss(unit,1,0,seq,t);
 if(f>ub||lower5(ado,t)>ub||lower(ado,t)>ub)return true;
 A alt={r[3],r[4],1,r[5],r[2],r[1]};
 if(lower5(alt,t)>ub||lower(alt,t)>ub)return true;
 return lower({r[2],r[4],r[5],1,r[3],r[1]},t)>ub||lower({r[2],r[3],r[5],1,r[4],r[1]},t)>ub;
}

bool trim(B &b,int seq){
 int k=-1,n=0;
 for(int i=0;i<6;i++)if(9*b[i].h>=8*S)n++,k=i;
 if(!n)return true;
 if(n==1)b[k].l=max(b[k].l,8*S/9);
 R &x=b[0],&z=b[1],&c=b[3],&d=b[4],&e=b[5],&t=b[6];
 auto asc=[](R&l,R&h){l.h=min(l.h,h.h);h.l=max(l.l,h.l);};
 asc(e,d);if(seq==0){asc(d,c);asc(e,d);}
 if(seq==1){asc(e,c);asc(c,d);asc(e,c);}
 if(seq==2){asc(c,e);asc(e,d);asc(c,e);e.h=min(e.h,up(7*c.h+8*d.h,15));}
 for(R a:b)if(a.l>a.h)return true;
 z.l=max(z.l,kminus(S/2,x.l,t.l,false));if(z.l>z.h)return true;
 return false;
}

#ifndef FIRST7_HELPERS
void cover(B b,int s,int dep=0){
 if(trim(b,s))return;
 if(++calls>600000000||dep>70){
    printf("[FAIL] n%lld depth %d",calls,dep);for(auto u:b)printf(" %.7f:%.7f",double(u.l)/S,double(u.h)/S);puts("");exit(1);
 }
 md=max(md,I(dep));
 if(helps(b))return;
 const int W[]={5,3,5,4,3,1,1};
 int k=0;for(int j=1;j<7;j++)if(W[j]*(b[j].h-b[j].l)>W[k]*(b[k].h-b[k].l))k=j;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 B a=b;a[k].h=b[k].l=mid;
 cover(a,s,dep+1);cover(b,s,dep+1);
}
int main(){
 R u(0,S);
 for(int j=0;j<3;j++)for(int s=0;s<3;s++){
#ifdef FIRST7_SPACING_ONLY
   if(s!=2)continue;
#endif
   calls=md=0;cover({R(S/2,S),R(j*S/4,(j+1)*S/4),u,u,u,u,u},s);
   printf("[PASS] third quarter %d tail %d nodes %lld depth %lld\n",j,s,calls,md);fflush(stdout);
 }
}
#endif
