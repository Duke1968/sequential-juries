#define ASCENDING_FRONT
#include "../six_front/verify.cpp"
using Block=std::array<R,5>;
struct Local:Eval{
 I check4(Block B,int m){
    R a=B[0],z=B[1];t=B[2]; Dlt=1-z; w[2]=B[3];w[3]=B[4];
    R X=sq(right(a)),T=t*X;
    R M=cap((1+3*X)/4,X+(1-X)*sq(1-T)/(sq(2-T)-T*t));
    R V=t*sq(a);
    R L=cap((1-V/2)/4,4*sq(1-V)*(1-V)/((sq(2-V)-V*t)*(sq(2-V)-V*t*sq(z))));
    I ans=((1-M/z-(1+z)*L)/2).l;
    for(int i:{1,-1}){
       R u=bias(a,1,t,i),v=bias(a,z,t,i);
       R p=prob(a,1,t,i),q=prob(a,z,t,i);
       R du=(-2*(1-t*sq(a)))/(D(i*a,1,t)*D(i*a,z,t));
       R dp=i*a*(2-t*sq(a)-t*z)/(4*z);
       for(int j:{1,-1}){
         int margin=1+j*(1+i*m);
         if(margin==4)continue;
         R r=bias(u,z,t,j),s=bias(v,1,t,j);
         R pa=prob(u,z,t,j),pb=prob(v,1,t,j);
         R E=j*mean(u,v),A=mean(r,s),C=mean(z,1);
         R dr=(1-A*t*E+j*(1-A*t*(C-2*E))*du)/mean(D(j*u,z,t),D(j*v,1,t));
         R dpa=j*((t*C+(2-t*(sq(u)+u*v+sq(v)))*C/z)*du+t*mean(u,v)-mean(u*(2-t*sq(u)),v*(2-t*sq(v)))/z)/4;
         R dm=dp*pa+q*dpa;
         if(Dlt.l>0){dr=meet(dr,(s-r)/Dlt);dm=meet(dm,(q*pb-p*pa)/Dlt);}
         Pair U=run({r,s,dr},2,margin,p*pa,p*sq(D(j*u,z,t))/(4*z));

         R c=w[2],d=w[3];
         if(c.l>0&&c.h>=min(r.l,s.l)&&c.l<=max(r.h,s.h)){

            R v=cap(hull(r,s),c),ans0=0-slp(v,v,c);
            for(int h:{1,-1})if(1+h*margin!=3){
                R k=bias(v,c,t,h),P=prob(v,c,t,h);
                R dP=h*(2+t*(sq(c)-3*sq(v)))/(4*c);
                R dk=h*(1-t*k*(c-2*h*v))/D(h*v,c,t);
                ans0=ans0+dP*gain(k,d)-P*slp(k,k,d)*dk;
            }
            R copy=margin==2?R(0):0-slp(big(r,c),big(s,c),d);
            U.d=meet(U.d,p*pa*dr*hull(ans0,copy));
         }
         ans+=U.d.l+(dm*U.b).l;
       }
    }
    return ans;
 }
};
bool checkmix(Block B,I target,int k){
 I a=Local{}.check4(B,0);
 if(a>target)return true;
 if(k==0)return false;
 Block C=B; C[0].h=B[0].l=(B[0].l+B[0].h)/2;
 return checkmix(B,target,k-1)&&checkmix(C,target,k-1);
}
void joint(Block b,int dep=0){
 if(++nodes>30000000||dep>85){printf("[FAIL] nodes %lld d%d",nodes,dep);for(auto x:b)printf(" %.5f:%.5f",double(x.l)/S,double(x.h)/S);puts("");exit(1);}
 deep=max(deep,I(dep));
 I u=Local{}.check4(b,2);
 if(u>0)return;
 if(u>=-S/80){
    Block r=b;r[0]=R(S/8,S/4);
    if(checkmix(r,up(-9*u,2),4))return;
 }
 int w[]={5,6,2,3,3},k=0;
 for(int i=1;i<5;i++)if(w[i]*(b[i].h-b[i].l)>w[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 Block c=b;c[k].h=b[k].l=mid;
 joint(c,dep+1);joint(b,dep+1);
}

void visit(Block b,int m,int dep=0){
 if(++nodes>30000000||dep>85){printf("[FAIL] margin%d nodes %lld d%d\n",m,nodes,dep);exit(1);}
 deep=max(deep,I(dep));
 if(Local{}.check4(b,m)>0)return;
 int w[]={5,6,2,3,3},k=0;
 for(int i=1;i<5;i++)if(w[i]*(b[i].h-b[i].l)>w[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l&&mid<b[k].h);
 Block c=b;c[k].h=b[k].l=mid;
 visit(c,m,dep+1);visit(b,m,dep+1);
}
int main(){
 R u(0,S),z(13*S/16,S),d(0,7*S/8);
 for(int m:{0,2}){
    nodes=deep=0;
    visit({R(0,m?15*S/32:5*S/16),z,u,u,d},m);
    printf("[PASS] m%d nodes %lld max %lld\n",m,nodes,deep);fflush(stdout);
 }
 nodes=deep=0;
 visit({R(5*S/16,up(S,3)),z,u,u,d},0);
 printf("[PASS] m0 additional nodes %lld max %lld\n",nodes,deep);fflush(stdout);
 nodes=deep=0;
 joint({R(15*S/32,S/2),z,u,u,d});
 printf("[PASS] joint nodes %lld max %lld\n",nodes,deep);fflush(stdout);
}
