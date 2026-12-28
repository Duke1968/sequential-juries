#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main before_main
#include "../late_close/verify.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif
// On a2/p <= 11/16 the scarce abilities are capped at Z,Q,H,1.
I X4[7][11][16][mx];
I solve4(int prefix,I C,I top,I t,I T,I H,I Q,I Z,I R,int n){
 I width=S/n;
 int change[mx][16];
 for(int k=0;k<n;k++)for(int m=0;m<16;m++){
    int u=0;
    if(k*width>=R){
       int v=k*width<Z?1:k*width<Q?2:k*width<H?4:8;
       u=-1;
       while(v<=8){if(m&v){u=v;break;}v*=2;}
    }
    change[k][m]=(u<0?-1:m-u);
 }
 for(int j=prefix;j>=0;j--){
    for(int h=(j==0?0:max(2,2*j-6)-j);h<=min(j,8-j);h+=2){
       for(int m=0;m<16;m++){
          if(__builtin_popcount(m)<4-j)continue;
          for(int i=0;i<(j?n:1);i++){
            I v=i*width,V=j?v+width:0;
            I &ans=X4[j][h+4][m][i];
            if(j+h==8){ans=-sq(C-V);continue;}
            if(j==prefix){
                I b=R,a=R;
                for(int bit:{1,2,4,8})if(m&bit){
                  a=b; b=bit==8?S:bit==4?H:bit==2?Q:Z;
                }
                ans=bound(C,top,v,V,t,T,h,b,prefix==5?0:a);
                continue;
            }
            ans=j?X4[j+1][h+5][m][i]:-4*S;
            for(int k=i;k<n;k++){
              int next=change[k][m];if(next<0)break;
              if(!j){
                 I W=(k+1)*width;
                 ans=max(ans,X4[1][5][next][k/2]+up(W*W,4*S));continue;
              }
              const auto &z=state[i][k];
              I A=range(X4[j+1][h+5][next],z.a,z.b);
              I B=range(X4[j+1][5-h][next],z.d,z.e);
              ans=max(ans,z.inc+mix(A,B,z.q,z.r));
            }
          }
       }
    }
 }
 return X4[0][4][15][0];
}
// ADO gain at six. The caller has already imposed r >= l.
I sixth_gain(I y,I Y,I x,I X,I r,I R,I c,I C,I t,I T,I l){
 I total=0;
 for(int i:{1,-1}){
    I a=i==1?S-pd(y/2,X,t,true):pd(up(Y,2),x,T,false);
    I u=i==1?kp(y/2,x,T,false):km(up(Y,2),x,t,false);
    I U=i==1?kp(up(Y,2),X,t,true):km(y/2,X,T,true);
    for(int j:{1,-1}){
       I b=j==1?S-pd(u,S,t,true):pd(U,S,T,false);
       I v=j==1?kp(u,S,T,false):km(U,S,t,false);
       I V=j==1?kp(U,S,t,true):km(u,S,T,true);
       I w=low(c-V,2*S-high(T,high(V,c+V)));
       I k=km(V,c,t,false),K=km(v,C,T,true);
       if(i<0||j<0){
          I kk=kp(v,c,T,false),KK=kp(V,C,t,true);
          if(KK<r){
             I ww=low(c+v,2*S+low(t,low(v,c-v)));
             I q=pd(KK,r,T,false),z=km(kk,R,T,true);
             total+=low(low(a,b),low(ww,low(q,g(z,l))));
          }
       }
       if(K>=r)continue;
       I val=0;
       if(i<0||j>0){
           I q=S-pd(k,R,t,true);
           I z=kp(K,R,t,true);
           val+=low(q,g(z,l));
       }
       if(i<0||j<0){
           I q=pd(K,r,T,false);
           I z=km(k,R,T,true);
           val+=low(q,g(z,l));
       }
       total+=low(low(a,b),low(w,val));
    }
 }
 return total;
}
void visit5(A a,A b,int dep=0){
 for(int i=1;i<3;i++)b[i]=min(b[i],b[i-1]);
 for(int i=1;i>=0;i--)a[i]=max(a[i],a[i+1]);
 b[3]=min(b[3],up(S*S,sq(a[4])));
 for(int i=0;i<5;i++)if(a[i]>b[i])return;
 I x=a[0],X=b[0],y=a[1],Y=b[1],r=a[2],R=b[2],t=a[3],T=b[3],C=a[4],D=b[4];
 int n=dep<8?32:dep<15?64:dep<21?128:256;
 I cmp=compare(y,Y,x,X,r,R,C,D,t,T);
 reinit(t,T,n);
 I score=solve3(4,C,D,t,T,X,Y,R,n);
 const I l=11*S/16;
 // If the higher a2 regime has passed separately, only the lower one remains.
 if(score>=cmp && R>l){
    I u=max(x,l),v=max(y,l),z=max(r,l);
    I more=sixth_gain(v,Y,u,X,z,R,C,D,t,T,l);
    I base=compare(v,Y,u,X,z,R,C,D,t,T);
    if(score<base+more)score=solve4(4,C,D,t,T,X,Y,R,l,n);
 }
 work+=n*n/1024;
 total++;
 if(score<cmp){++accepted;depth=max(depth,I(dep));gap=max(gap,score-cmp);return;}
 if(dep>35||total>1000000){std::printf("[FAIL] unresolved %d boxes %lld, gap %.6f h %.4f q %.4f r %.4f t %.4f C %.4f \n",dep,total,(score-cmp)*1./S,x*1./S,y*1./S,r*1./S,t*1./S,C*1./S);std::exit(1);}
 int j=0;
 for(int i=1;i<5;i++)if((b[i]-a[i])*widths[i]>(b[j]-a[j])*widths[j])j=i;
 A lo=b;
 I mid=(b[j]+a[j])/2;check(a[j]<mid&&mid<b[j]);lo[j]=mid;
 visit5(a,lo,dep+1);a[j]=mid;visit5(a,b,dep+1);
}
int main(int argc,char** argv){
 const int cuts[]={0,10,11,12,14,16};
 int only=-1;
 if(argc!=1){
    if(argc!=2||argv[1][0]<'0'||argv[1][0]>'6'||argv[1][1])return 2;
    only=argv[1][0]-'0';
 }
 for(int i=0;i<=6;i++){
    if(only!=-1&&only!=i)continue;
    total=accepted=depth=work=0;
    A a{0,0,0,0,dn(6*S,5)},b{S,S,S,up(25*S,36),5*S/4};
    if(i==0)b[0]=14*S/16;
    else a[0]=14*S/16;
    if(i==1)b[1]=12*S/16;
    if(i>=2){
       a[1]=12*S/16;
       a[2]=cuts[i-2]*S/16;b[2]=cuts[i-1]*S/16;
    }
    visit5(a,b);
    std::printf("[PASS] fifth part %d, %lld visited, %lld accepted, depth %lld\n",i,total,accepted,depth);
    std::fflush(stdout);
 }
 return 0;
}
