#include "../six_positions/bounds.cpp"
// tail = false compares c >= w, otherwise d >= w >= c.
// Box order is x, y, w, p, e, t with p the challenging tail voter.
bool tail;
bool compare(A b){
 auto [x,y,w,p,e,t]=b;
 R c=tail?e:p,d=tail?p:e;
 I arr[]={y.h,S,w.h,c.h,d.h};
 I old=up(x.h,4)+future(x.h/2,t.l,arr,5);
 A a{x,y,1,w,c,d};
 A s=a;
 for(int i=0;i<5;i++)for(int j=i+1;j<6;j++){
   if(s[i].l>s[j].l)std::swap(s[i].l,s[j].l);
   if(s[i].h>s[j].h)std::swap(s[i].h,s[j].h);
 }
 A alt{s[2],s[3],s[4],1,s[1],s[0]};
 I lo=lower(alt,t,4);
 if(lo>old)return true;
 old-=correction(half(x),1,0,&a[1],t,false);
 return lo>old||lower(alt,t)>old;
}
bool red(A&b){
 if(tail){
    if(b[4].l>b[2].h)return false;
    b[4].h=min(b[4].h,b[2].h);
    b[2].l=max(b[2].l,b[4].l);
 }
 if(b[0].l>b[1].h||b[2].l>b[3].h)return false;
 b[0].h=min(b[0].h,b[1].h);b[1].l=max(b[1].l,b[0].l);
 b[2].h=min(b[2].h,b[3].h);b[3].l=max(b[3].l,b[2].l);
 return true;
}

I visits,dep;
void traverse(A b,int n=0){
 if(!red(b))return;
 if(++visits>1500000000||n>66){printf("[FAIL] depth %d n%lld",n,(long long)visits);for(auto a:b)printf(" %.6f",double(a.l)/S);puts("");exit(1);}
 dep=max<I>(dep,n);
 if(compare(b))return;
 int W[]={2,5,8,5,2,1},k=0;
 for(int i=1;i<6;i++)if(W[i]*(b[i].h-b[i].l)>W[k]*(b[k].h-b[k].l))k=i;
 I m=(b[k].l+b[k].h)/2;check(m>b[k].l);
 A r=b;r[k].l=b[k].h=m;
 traverse(b,n+1);traverse(r,n+1);
}
int main(int argc,char**argv){
 check(argc==1||(argc==2&&argv[1][0]>='0'&&argv[1][0]<='6'&&argv[1][1]==0));
 R u(0,S),y(2*S/3,S),h(S/2,S);
 for(int j:{1,0})for(int mode:{0,1,2}){
    int which=3*j+mode;
    if(argc>1 && atoi(argv[1])!=which)continue;
    tail=j;
    I knots[]={S/2,5*S/8,13*S/16,7*S/8};
    visits=dep=0;
    traverse({u,y,R(knots[mode],knots[mode+1]),h,u,u});
    printf("[PASS] chart%d calls%lld depth%lld\n",which,(long long)visits,(long long)dep);fflush(stdout);
 }
 if(argc==1||atoi(argv[1])==6){
    R high(7*S/8,S);
    tail=true;
    visits=dep=0;
    traverse({u,y,high,high,R(0,7*S/8),u});
    printf("[PASS] chart6 calls%lld depth%lld\n",(long long)visits,(long long)dep);
 }
}
