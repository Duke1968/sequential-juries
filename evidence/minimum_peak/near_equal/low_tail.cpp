// Two or three low voters. Compile with -ftrapv.
#define LOW_TAIL
#define ONE_LOW
#include "band.cpp"
#undef ONE_LOW
using lli=long long;
I H,W,U,V;int low,other,last,chosen,n;bool direct,viable,triple;
bool special(int i){return i==low||i==other||i==last;}
I hull(I a,I b){return {min(a.l,b.l),max(a.u,b.u)};}
Result dfs(int r,int s,I x){
 if(r==Q){
    if(!direct)for(int j=max(chosen,r+s);j<n;j++)g[j]=N;
    return {x,O};
 }
 int i=r+s;
 // Sorted low final pair. Limit the slope even for an arbitrarily small ballot.
 I first=triple?U:W;
 if(!direct && i==n-2 && (triple?other:low)==i && first.l<(S>>12)){
    return {{x.l,max(x.u,first.u)},{-S,S}};
 }
 I b=(low==i)?W:(other==i?U:(last==i?V:H));
 need(x.l>=0&&x.u<=S);
 if(b.u<=x.l){
   need(special(i));
   return dfs(r+1,s,x);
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
    if(!special(i)&&!direct)g[i]=scale(O-m*m,2);
    I v=scale(h+z*m,2);
    return mixed?Result{hull(v,x),hull(m,O)}:Result{v,m};
 }
 I a{y(z.l,h.l,t.u,false),max(x.u,y(z.u,h.u,t.l,true))};
 I d{mixed?0:y(-z.u,h.l,t.l,false),y(-z.l,h.u,t.u,true)};
 I prob{p(z.l,h.u,t.l,false),mixed?S:p(z.u,h.l,t.u,true)};
 need(0<=prob.l&&prob.l<=prob.u&&prob.u<=S);
 auto A=dfs(r+1,s,a);
 auto left=g;
 auto B=dfs(s+1,r,d);
 if(direct)return {mix(prob,A.v,B.v),N};
 if(!viable)return {N,N};
 for(int j=max(chosen,i+1);j<n;j++)if(!special(j))g[j]=mix(prob,left[j],g[j]);
 if(i<chosen)return {N,N};
 I den=h*h,diff=A.v-B.v,xx=z*z,m=z/h;
 m.u=min(S,m.u);
 I j=scale((O+m)*A.dx,4),k=scale((O-m)*B.dx,4);
 if(!special(i)){
    I ph=scale((z*(t*(den+xx)-T))/den,4);
    I dh=ph*diff+j*(O-t*z*a)+k*(O+t*z*d);
    g[i]=dh;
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
  return dfs(1,0,scale(low==0?W:H,2)).v;
}
Z checkMargin(){
  direct=false;viable=true;
  chosen=Q-1;
  while(special(chosen))--chosen;
  g.fill(N);
  dfs(1,0,scale(low==0?W:H,2));
  Z res=S;
  for(int i=Q;i<n;++i)if(!special(i))res=min(res,g[chosen].l-g[i].u);
  if(viable&&res>0)return res;

  I before=score();
  int a=low,b=other,c=last;
  low=n-2-triple;other=low+1;last=triple?n-1:-1;
  I after=score();
  low=a;other=b;last=c;
  return after.l-before.u;
}
bool proof(int depth){
   if(triple?(other==n-2&&V.l>U.u):(low==n-2&&U.l>W.u))return true;
   boxes++;
   Z m=checkMargin();
   if(m>0){worst=min(worst,m);cells++;uses+=direct;return true;}
   if(depth==0||boxes>20000000){
      printf("[FAIL] wide n=%d pos=%d,%d,%d v=%g t=%g w=%g u=%g margin=%g boxes=%lld\n",n,low+1,other+1,last+1,double(V.l)/S,double(t.l)/S,double(W.l)/S,double(U.l)/S,double(m)/S,boxes);
      return false;
   }
   auto width=[](I a){return a.u-a.l;};
   I &a=(width(t)>3*max({width(W),width(U),width(V)}))?t:(width(V)>=max(width(W),width(U))?V:width(W)>=width(U)?W:U);
   I save=a;
   a.u=(a.l+a.u)/2;
   if(!proof(depth-1))return false;
   a.l=a.u;a.u=save.u;
   if(!proof(depth-1))return false;
   a=save;
   return true;
}
void check(int size,int exponent,int cap){
  n=size; Q=n/2+1; triple=n==9;
  H={S-(S>>exponent),S};
  int count=0;
  for(low=0;low<n;low++)for(other=low+1;other<n;other++)
  for(last=triple?other+1:-1;last<(triple?n:0);last++){
    if((triple?last:other)==n-2)continue;
    W=U={0,S-(S>>cap)};V=triple?W:N;t={0,S};
    boxes=cells=0;uses=0;worst=S;
    need(proof(54));
    ++count;
    printf("[PASS] n=%d band=%d low=%d,%d",n,exponent,low+1,other+1);
    if(triple)printf(",%d",last+1);
    printf(" cells=%d direct=%d gap=%lld\n",cells,uses,(lli)worst);
    fflush(stdout);
  }
  need(count==(triple?63:n*(n-1)/2-(n-2)));
}
int main(int argc,char **argv){
  need(argc==2);
  switch(atoi(argv[1])){
    case 9:check(9,10,7);break;
    case 11:check(11,9,7);break;
    case 13:check(13,10,7);break;
    case 15:check(15,11,8);break;
    default:need(false);
  }
}
