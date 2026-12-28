#define ASCENDING_FRONT
#include "../six_front/verify.cpp"
using Block=std::array<R,5>;
// z is the fourth ability w. Compare (z,1) against (1,z) after
// two votes with posterior magnitude a and favorite's vote margin m.
struct Local:Eval{
 I check4(Block B,int m){
    R a=B[0],z=B[1];t=B[2]; Dlt=1-z; R c=w[2]=B[3],d=w[3]=B[4];
    I ans=0;
    for(int i:{1,-1}){
       R u=bias(a,1,t,i),v=bias(a,z,t,i);
       R p=prob(a,1,t,i),q=prob(a,z,t,i);
       R du=(-2*(1-t*sq(a)))/(D(i*a,1,t)*D(i*a,z,t));
       R dp=i*a*(2-t*sq(a)-t*z)/(4*z);
       for(int j:{1,-1}){
         int margin=1+j*(1+i*m);
         R r=bias(u,z,t,j),s=bias(v,1,t,j);
         R pa=prob(u,z,t,j),pb=prob(v,1,t,j);
         R E=j*mean(u,v),A=mean(r,s),C=mean(z,1);
         R dr=(1-A*t*E+j*(1-A*t*(C-2*E))*du)/mean(D(j*u,z,t),D(j*v,1,t));
         R dpa=j*((t*C+(2-t*(sq(u)+u*v+sq(v)))*C/z)*du+mean(u,v)*(t*z-2+t*(sq(u)-u*v+sq(v)))/z)/4;
         R dm=meet(dp*pa+q*dpa,dp*pb+p*dpa);
         if(Dlt.l>0){dr=meet(dr,(s-r)/Dlt);dm=meet(dm,(q*pb-p*pa)/Dlt);}
         R mass=p*pa;
         // Remove the same constant c/2 on every path before differencing.
         if(margin==4){
             ans+=(mass*dr+dm*(s-c/2)).l;
             continue;
         }
         ans+=(mass*dr*mean(r,s)/c + dm*sq(s)/(2*c)).l;
         // Accumulate the gain of d only when c has not decided.
         for(int h:{1,-1})if(1+h*margin!=3){
            R k=bias(r,c,t,h),l=bias(s,c,t,h);
            R P=prob(r,c,t,h),Q=prob(s,c,t,h);
            R dP=h*(2+t*(sq(c)-sq(r)-r*s-sq(s)))/(4*c);
            R dk=h*(1-t*mean(k,l)*(c-h*(r+s)))/mean(D(h*r,c,t),D(h*s,c,t));
            R dmass=dm*Q+mass*dr*dP;
            R gainsec=dmass*gain(l,d)-mass*P*dr*dk*slp(k,l,d);
            ans+=gainsec.l;
         }
       }
    }
    return ans;
 }
};
void walk(Block b,int m,int dep=0){
 if(++nodes>300000000||dep>70){printf("[FAIL] margin%d depth%d n%lld\n",m,dep,nodes);exit(1);}
 deep=max<I>(deep,dep);
 if(Local{}.check4(b,m)>0)return;
 int W[]={3,5,4,2,1},k=0;
 for(int i=1;i<5;i++)if(W[i]*(b[i].h-b[i].l)>W[k]*(b[k].h-b[k].l))k=i;
 I midpoint=(b[k].l+b[k].h)/2;check(midpoint>b[k].l);
 Block c=b;c[k].h=b[k].l=midpoint;
 walk(c,m,dep+1);walk(b,m,dep+1);
}
int main(){
 R u(0,S),h(7*S/8,S);
 for(int m:{0,2}){
   nodes=deep=0;
   walk({R(m?S/3:0,m?3*S/4:S/2),h,u,h,u},m);
   printf("[PASS] m%d visits%lld depth%lld\n",m,nodes,deep);fflush(stdout);
 }
}
