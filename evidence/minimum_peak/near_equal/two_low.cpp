// Nine voters with two unrestricted low abilities. Use -ftrapv.
#define ONE_LOW
#include "band.cpp"
#undef ONE_LOW
using lli=long long;
I H,W,U;int low,other,chosen,n;bool direct,viable;
bool special(int i){return i==low||i==other;}
I hull(I a,I b){return {min(a.l,b.l),max(a.u,b.u)};}
Result dfs(int r,int s,I x,I mass){
 if(r==Q)return {x,O};
 int i=r+s;
 I b=(low==i)?W:(other==i?U:H);
 need(x.l>=0&&x.u<=S);
 if(b.u<=x.l){
   need(special(i));
   return dfs(r+1,s,x,mass);
 }
 bool mixed=x.u>=b.l;
 need(!mixed||special(i));
 I h={max(b.l,x.l),b.u},z={x.l,min(x.u,b.u)};
 if(i==n-1 && special(i)){
    auto final_score=[](Z c,Z a,bool hi){
       if(c>=a)return c;
       return hi?up(a*a+c*c,2*a):down(a*a+c*c,2*a);
    };
    I v{final_score(x.l,b.l,false),final_score(x.u,b.u,true)};
    I slope{down(x.l*S,b.u),mixed?S:up(x.u*S,b.l)};
    return {v,slope};
 }
 if(h.l<(S>>12)&&i>=chosen&&!direct){
    viable=false;return {N,N};
 }
 if(r==Q-1&&s==Q-1){
    I m=z/h;m.u=min(S,m.u);
    if(!special(i)&&!direct)g[i]=g[i]+mass*scale(O-m*m,2);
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
 if(!special(i)){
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
int uses=0;long long boxes=0;
I score(){
  direct=true;
  return dfs(1,0,scale(low==0?W:H,2),N).v;
}
Z checkMargin(){
  direct=false;viable=true;
  chosen=Q-1;
  while(special(chosen))--chosen;
  g.fill(N);
  dfs(1,0,scale(low==0?W:H,2),O);
  Z res=S;
  for(int i=Q;i<n;++i)if(!special(i))res=min(res,g[chosen].l-g[i].u);
  if(viable&&res>0)return res;
  if(viable&&(low!=0||(other!=1&&other!=4&&other!=6)))return res;
  I before=score();
  int a=low,b=other;
  low=n-2;other=n-1;
  I after=score();
  if(after.l<=before.u){low=n-1;other=n-2;after=score();}
  low=a;other=b;
  return after.l-before.u;
}
bool proof(int depth){
   boxes++;
   Z m=checkMargin();
   if(m>0){worst=min(worst,m);cells++;uses+=direct;return true;}
   if(depth==0||boxes>3000000){
      printf("[FAIL] wide n=%d pos=%d,%d t=%g w=%g u=%g margin=%g boxes=%lld\n",n,low+1,other+1,double(t.l)/S,double(W.l)/S,double(U.l)/S,double(m)/S,boxes);
      return false;
   }
   auto width=[](I a){return a.u-a.l;};
   I &a=(width(t)>3*max(width(W),width(U)))?t:(width(W)>=width(U)?W:U);
   I save=a;
   a.u=(a.l+a.u)/2;
   if(!proof(depth-1))return false;
   a.l=a.u;a.u=save.u;
   if(!proof(depth-1))return false;
   a=save;
   return true;
}
int main(){
  n=9; Q=5;
  H={S-(S>>7),S};
  int pairs=0;
  for(low=0;low<n;low++)for(other=low+1;other<n;other++){
    // Voters eight and nine can be sorted in descending order.
    if(other==7)continue;
    W=U={0,S-(S>>6)};t={0,S};
    boxes=cells=0;uses=0;worst=S;
    need(proof(34));
    ++pairs;
    printf("[PASS] band=7 pos=%d,%d cells=%d direct=%d gap=%lld\n",low+1,other+1,cells,uses,(lli)worst);
    fflush(stdout);
  }
  need(pairs==29);
}
