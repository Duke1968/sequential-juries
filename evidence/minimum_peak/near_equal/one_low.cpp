// One unrestricted low ability, all other abilities in a common band.
#define ONE_LOW
#include "band.cpp"
#undef ONE_LOW
using lli=long long;
I H,W;int low,chosen,n;bool direct;
I hull(I a,I b){return {min(a.l,b.l),max(a.u,b.u)};}
Result dfs(int r,int s,I x,I mass){
 if(r==Q)return {x,O};
 int i=r+s;
 I b=(low==i)?W:H;
 need(x.l>=0&&x.u<=S);
 if(b.u<=x.l){
   need(low==i);
   return dfs(r+1,s,x,mass);
 }
 bool mixed=x.u>=b.l;
 need(!mixed||low==i);
 I h={max(b.l,x.l),b.u},z={x.l,min(x.u,b.u)};
 need(h.l>0);
 if(r==Q-1&&s==Q-1){
    I m=z/h;m.u=min(S,m.u);
    if(low!=i&&!direct)g[i]=g[i]+mass*scale(O-m*m,2);
    I v=scale(h+z*m,2);
    return mixed?Result{hull(v,x),hull(m,O)}:Result{v,m};
 }
 I a{y(z.l,h.l,t.u,false),max(x.u,y(z.u,h.u,t.l,true))};
 I d{mixed?0:y(-z.u,h.l,t.l,false),y(-z.l,h.u,t.u,true)};
 I prob{p(z.l,h.u,t.l,false),mixed?S:p(z.u,h.l,t.u,true)};
 need(0<=prob.l&&prob.l<=prob.u&&prob.u<=S);
 auto A=dfs(r+1,s,a,direct?N:mass*prob);
 auto B=dfs(s+1,r,d,direct?N:mass*(O-prob));
 if(direct)return {mix(prob,A.v,B.v),N};
 if(i<chosen)return {N,N};
 I den=h*h,diff=A.v-B.v,xx=z*z,m=z/h;
 m.u=min(S,m.u);
 I j=scale((O+m)*A.dx,4),k=scale((O-m)*B.dx,4);
 if(i!=low){
    I ph=scale((z*(t*(den+xx)-T))/den,4);
    I dh=ph*diff+j*(O-t*z*a)+k*(O+t*z*d);
    g[i]=g[i]+mass*dh;
 }
 if(i==chosen)return {N,N};
 I px=scale((T+t*(den-(xx+xx+xx)))/h,4);
 I dx=px*diff+j*(O-t*(h-z-z)*a)-k*(O-t*(h+z+z)*d);
 if(mixed)dx=hull(dx,A.dx);
 return {mix(prob,A.v,B.v),dx};
}
int uses=0;
Z checkMargin(){
  direct=false;
  chosen=(low==Q-1)?Q-2:Q-1;
  g.fill(N);
  dfs(1,0,scale(low==0?W:H,2),O);
  Z res=S;
  for(int i=Q;i<n;++i)if(i!=low)res=min(res,g[chosen].l-g[i].u);
  if(res>0||low!=0)return res;
  direct=true;
  I before=dfs(1,0,scale(W,2),N).v;
  low=n-1;
  I after=dfs(1,0,scale(H,2),N).v;
  low=0;
  return max(res,after.l-before.u);
}
bool proof(int depth){
   Z m=checkMargin();
   if(m>0){worst=min(worst,m);cells++;uses+=direct;return true;}
   if(depth==0){
      printf("[FAIL] n=%d position=%d t=%g w=%g margin=%g\n",n,low+1,double(t.l)/S,double(W.l)/S,double(m)/S);
      return false;
   }
   I &a=(t.u-t.l>3*(W.u-W.l))?t:W;
   I save=a;
   a.u=(a.l+a.u)/2;
   if(!proof(depth-1))return false;
   a.l=a.u;a.u=save.u;
   if(!proof(depth-1))return false;
   a=save;
   return true;
}
void run(int size,int e,int upper){
  n=size;Q=(n+1)/2;
  H={S-(S>>e),S};
  for(low=0;low<n;low++){
    W={0,S-(S>>upper)};t={0,S};
    cells=0;uses=0;worst=S;
    bool ok=proof(23);
    need(ok);
    printf("[PASS] n=%d band=%d top=%d pos=%d cells=%d direct=%d gap=%lld\n",n,e,upper,low+1,cells,uses,(lli)worst);
    fflush(stdout);
  }
}
int main(){
  run(9,6,5);
  run(11,7,5);
  run(13,7,6);
  run(15,8,7);
}
