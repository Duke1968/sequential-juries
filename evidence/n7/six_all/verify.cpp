// Position of a missing voter in the six-observation comparison.
#define N7_EARLY_TWO_HELPERS_ONLY
#include "../early_two/verify.cpp"
#include <vector>
using A=std::array<int,6>;
using List=std::vector<A>;
using B=std::array<I,6>;
I plus(I v,I w,I t,bool hi){return v>=w?v:kplus(v,w,t,hi);}
struct Test {
    B a,b; // Bounds in ballot order. Scale bounds t,T.
    I t,T,mask,hcap; bool tie,late;
    I suppressed(int i,int y,int z,I l,I u,I prob,bool wasTie=false){
        if(y==4||z==4) return mul(prob,missing(u,T,a.data()+i,6-i));
        if(i==6)return 0;
        if(l<b[i])mask|=1<<i;
        // Possible cost of putting the stronger voter first on a tie.
        if(i==4&&y==2&&l<b[4]){
            I theta=mulup(T,mulup(b[5],b[5]));
            I r=min(S,down(l*S,b[5]));
            if(mul(max<I>(0,3*S-4*theta),mul(r,r))<=S){
                tie=true;
                I kk=plus(l,a[4],T,false);
                hcap=max(hcap,kminus(kk,b[5],T,true));
            }
        }
        if(i==5){
            if(z==3&&y==2&&l<b[5]&&wasTie)late=true;
            if(z==2&&y==3&&l<b[5]&&wasTie)late=true;
            return 0;
        }
        I k=plus(l,a[i],T,false),K=plus(u,b[i],t,true);
        I f=suppressed(i+1,y+1,z,k,K,mul(prob,p(l,b[i],t,false)),y==2&&z==2);
        if(l>=b[i])return f;
        I r=kminus(u,a[i],t,false),R=kminus(l,b[i],T,true);
        I P=S-p(u,a[i],T,true);
        return f+suppressed(i+1,z+1,y,r,R,mul(prob,P),y==2&&z==2);
    }
    bool loses(const A&o,const B&lo,const B&hi,I target){
        for(int j=0;j<6;++j){a[j]=lo[o[j]];b[j]=hi[o[j]];}
        b[std::find(o.begin(),o.end(),0)-o.begin()]=min(hi[1],up(b[5],2));
        if(8*a[3]>=7*b[5]&&o[4]>o[5])return true;
        if(o[2]!=5&&o[3]!=5&&6*hi[4]<=5*S)return true;
        if(a[0]>=2*b[1])return true;
        // Raise abilities and lower scale only for the unstopped part.
        I val=up(b[0],4)+future(b[0]/2,t,&b[1],5);
        if(val<target)return true;
        hcap=0;mask=1; tie=false;late=false;
        I loss=suppressed(1,1,0,a[0]/2,up(b[0],2),S);
        if(mask<63||val-loss<target||!late||(o[4]<o[5]&&!tie))return true;
        if(o[4]<o[5]&&b[0]>hcap&&o[0]==0){
            val=up(hcap,4)+future(hcap/2,t,&b[1],5);
        }
        return val-loss<target;
    }
    I lower(const A&o,const B&lo,const B&hi){
        for(int j=0;j<5;++j){a[j]=lo[o[j]];b[j]=hi[o[j]];}
        I val=a[0]/4+missing(up(a[0],2),T,&a[1],4);
        I l=a[0]/2,u=up(b[0],2),P=S;
        for(int j=1;j<4;++j){
            P=mulup(P,p(u,a[j],T,true));
            l=plus(l,a[j],T,false);
            u=plus(u,b[j],t,true);
        }
        if(b[4]>l)val-=mulup(P,up((b[4]-l)*(b[4]-l),4*b[4]));
        return val;
    }
};
const A pool[]={{2,3,4,5,1,0},{1,3,4,5,2,0},{1,2,4,5,3,0},{2,3,5,4,1,0},{2,4,5,3,1,0},{3,4,5,2,1,0}};
long long vis=0,acc=0,tries=0; constexpr I budget=150000000;
int md=0;
void ref(B l,B h,const List&oo,int dep=0){
    for(int j=2;j<=4;++j)l[j]=max(l[j],l[j-1]);
    for(int j=3;j>=1;--j)h[j]=min(h[j],h[j+1]);
    for(int j=0;j<5;j++)if(l[j]>h[j])return;
    // Axes: scale, four smaller retained abilities, fixed unit.
    Test X; X.t=l[0];X.T=h[0];l[0]=0;h[0]=S/2;
    I target=X.lower(pool[0],l,h);
    List next;
    for(auto&o:oo){
        ++tries;
        if(!X.loses(o,l,h,target))next.push_back(o);
    }
    if(next.size()&&dep>7){
        I s=target;
        for(int j=1;j<6;++j)s=max(s,X.lower(pool[j],l,h));
        if(s>target){
            next.erase(std::remove_if(next.begin(),next.end(),[&](const A& o){++tries;return X.loses(o,l,h,s);}),next.end());
        }
    }
    ++vis;
    if(next.empty()){++acc;md=max(md,dep);return;}
    l[0]=X.t;h[0]=X.T;
    if(vis>budget||dep>=78){
        printf("[FAIL] visits%lld leaves%lld attempts%lld depth%d n%zu ",vis,acc,tries,dep,next.size());
        for(int j:next[0])printf("%d",j);
        for(int j=0;j<5;++j)printf(" %.6g:%.6g",double(l[j])/S,double(h[j])/S);
        puts("");exit(1);
    }
    int w[5]={3,5,6,7,8};
    int j=0;
    for(int k=1;k<5;++k)if(w[k]*(h[k]-l[k])>w[j]*(h[j]-l[j]))j=k;
    I mid=(l[j]+h[j])/2;check(l[j]<mid);
    B a=h,b=l;a[j]=b[j]=mid;
    ref(l,a,next,dep+1);ref(b,h,next,dep+1);
}
int part(const A& o){
    constexpr A slow[]={{0,2,4,5,1,3},{0,3,4,5,1,2},{0,4,3,5,1,2},
                        {0,3,5,4,1,2},{0,4,5,3,1,2}};
    for(int i=0;i<5;++i)if(o==slow[i])return i+1;
    return 0;
}
int main(int argc,char**argv){
    if(argc>2||(argc==2&&(!argv[1][0]||argv[1][1]||argv[1][0]<'0'||argv[1][0]>'5')))return 2;
    int arg=argc>1?argv[1][0]-'0':-1;
    for(int block=0;block<6;++block){
        if(arg>=0&&arg!=block)continue;
        List oo;A o={0,1,2,3,4,5};
        do{
            if(o[3]*o[4]*o[5]==0)continue;
            if(o[4]>o[5]&&o[3]>o[5])continue;
            if(part(o)==block)oo.push_back(o);
        }while(std::next_permutation(o.begin(),o.end()));
        check(oo.size()==(block?1:235));
        vis=tries=acc=md=0;
        ref({0,0,0,0,8*S/13,S},{S,S,S,S,S,S},oo);
        printf("[PASS] block%d orders%zu visits%lld leaves%lld tests%lld depth%d\n",block,oo.size(),vis,acc,tries,md);
        fflush(stdout);
    }
}
