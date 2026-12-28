// Independent audit of the normalized opening exclusions. No original headers.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <set>
#include <vector>
using namespace std;
using Z=long long;
using W=__int128;
constexpr Z S=1LL<<40;
void ensure(bool ok,int line){if(!ok){printf("[FAIL] small_caps invariant at %d\n",line);exit(1);}}
#define need(q) ensure((q),__LINE__)
Z div0(W a,Z b,bool high){
    need(a>=0&&b>0);
    W q=(a+(high?b-1:0))/b;
    need(0<=q&&q<=128*S);
    return Z(q);
}
Z scale(Z a,Z b,bool high=false){return div0(W(a)*b,S,high);}
Z L(Z a,Z b){return scale(a,b);}
Z U(Z a,Z b){return scale(a,b,true);}
Z ceilrat(Z a,Z b){return div0(W(a)*S,b,true);}
struct LR{Z l,h;};
struct Ballot{Z p,k;};
Ballot branch(Z v,Z w,Z t,int sign,bool upper){
    need(v>=0&&w>=0&&t>=0&&t<=2*S/5&&w<=2*S);
    if(v>=w)return sign>0?Ballot{S,v}:Ballot{0,0};
    Z h=w+sign*v;
    auto den=[&](bool high){bool up=(sign==1)==high;
        Z A=scale(v,w-sign*v,up);
        return 2*S+sign*scale(t,A,up);};
    Z p=min(S,div0(W(h)*den(upper),4*w,upper));
    Z k=div0(W(h)*S,den(!upper),upper);
    return {p,k};
}
Z gain(Z v,Z w,bool upper){
    return v>=w?0:div0(W(w-v)*(w-v),4*w,upper);
}
// Lower second moment and retained gain after the strongest dissents.
Z basic(Z x,Z y,Z t){
    Z out=0;
    for(int i:{1,-1}){
        Z prior=i>0?x/2:(x+1)/2;
        Ballot a=branch(prior,y,t,i,false);
        if(!a.p)continue;
        for(int j:{1,-1}){
            Ballot b=branch(a.k,S,t,j,false);
            out+=L(L(a.p,b.p),L(b.k,b.k));
        }
    }
    return out;
}
Z extra(LR x,LR y,Z e,LR c,LR t){
    Z out=0;
    LR prior={x.l/2,(x.h+1)/2};
    for(int i:{1,-1}){
        Z p=branch(i>0?prior.l:prior.h,i>0?y.h:y.l,i>0?t.l:t.h,i,false).p;
        Z v=branch(i>0?prior.l:prior.h,y.l,i>0?t.h:t.l,i,false).k;
        Z V=branch(i>0?prior.h:prior.l,y.h,i>0?t.l:t.h,i,true).k;
        if(!p)continue;
        for(int j:{1,-1}){
            Z q=branch(j>0?v:V,S,j>0?t.l:t.h,j,false).p;
            if(!q)continue;
            Z u=branch(j>0?v:V,S,j>0?t.h:t.l,j,false).k;
            Z r=branch(j>0?V:v,S,j>0?t.l:t.h,j,true).k;
            Z omega=L(c.l-r,2*S-U(t.h,U(r,c.h+r)));
            Z next=branch(u,c.h,t.h,-1,true).k;
            out+=L(L(p,q),L(omega,gain(next,e,false)));
        }
    }
    return out;
}
using Seq=array<Z,6>;
Z tail(Z v,const Seq &w,int pos,Z t){
    if(pos==6)return 0;
    if(v>=w[pos])return tail(v,w,pos+1,t);
    Z g=gain(v,w[pos],true);
    if(pos<5)for(int j:{-1,1}){
        Z p=branch(v,w[pos],t,j,true).p;
        Z k=branch(v,w[pos],t,j,false).k;
        g+=U(p,tail(k,w,pos+1,t));
    }
    return g;
}
Z top(const Seq &w,LR c,Z t){
    Z sum=0;
    for(int i:{-1,1}){
        Ballot a=branch((w[0]+1)/2,w[1],t,i,true);
        if(!a.p)continue;
        for(int j:{-1,1}){
            Ballot b=branch(a.k,w[2],t,j,true);
            if(!b.p)continue;
            Z v=b.k;
            need(2*v<=c.l);
            Z score=U(v,v);
            for(int k:{-1,1}){
                Z r=branch(v,c.l,t,k,false).k;
                Z D=k>0?2*S+U(t,U(v,c.h-v)):2*S-L(t,L(v,c.l+v));
                Z lin=2*r>=S?r:ceilrat(S,4*(S-r));
                score+=U(U(D,D),U(lin,tail(r,w,3,t)));
            }
            sum+=U(U(a.p,b.p),score);
        }
    }
    return sum;
}
enum Rule{Triple,Third,Low,High,Sharp,Stopped,Outside,Asym,Pair,Second,Joint};
using Region=array<LR,5>; // h,r,l,C,t
using Word=array<int,6>;
vector<Word> words[10];
void ranks(){
    for(int j=0;j<10;j++){
        set<Word> seen;
        Word order={0,1,2,3,4,5}; // zero is largest, one is h
        do{
            const auto &[x,y,z,b,d,e]=order;
            if(d>e)continue;
            if(j==Triple){
                if(min({x,y,z})==0)continue;
            }else if(j==Third||j==Outside||j==Pair||j==Second){
                if(z!=0||min(x,y)<2)continue;
            }else{
                if(b!=0||z>min(x,y))continue;
                if((j==Sharp||j==Stopped||j==Asym)&&d>min(x,y))continue;
            }
            auto key=order;
            for(int &r:key)r=min(r,3);
            seen.insert(key);
        }while(next_permutation(order.begin(),order.end()));
        words[j].assign(seen.begin(),seen.end());
        need(!words[j].empty());
    }
}
Z omission(Z x,LR c,LR t,Z z0,LR d,Z e){
    if(x==0)return 0;
    Z a=branch(x/2,x,t.h,1,false).k;
    Z b=branch(a,z0,t.h,1,false).k;
    Z v=branch(5*S/16,5*S/8,t.l,1,true).k;
    Z r=branch(v,S,t.l,1,true).k;
    Z p=branch(x/2,5*S/8,t.l,1,false).p;
    Z q=branch(a,S,t.l,1,false).p;
    Z h=branch(r,c.l,t.l,-1,false).k;
    Z H=branch(b,c.h,t.h,-1,true).k;
    if(H>=S)return 0;
    Z w=L(c.l-r,2*S-U(t.h,U(r,c.h+r)));
    Z s=branch(H,S,t.h,-1,false).p;
    Z l=branch(H,S,t.l,-1,false).k;
    Z u=branch(h,S,t.h,-1,true).k;
    Z loss=gain(u,d.l,false);
    loss+=L(branch(u,d.l,t.h,-1,false).p,gain(branch(l,d.h,t.h,-1,true).k,e,false));
    return L(L(L(p,q),w),L(s,loss));
}
Z upper(const Region &R,Rule rule){
    const auto &[h,r,l,c,t]=R;
    if(rule==Joint)return top({r.h,r.h,S,h.h,r.h,r.h},c,t.l);
    const LR caps[]={{S,S},h,r,l};
    const Z M[]={5*S/8,7*S/16,15*S/32,5*S/8,3*S/4,5*S/8,15*S/32,ceilrat(7,10),17*S/32,S/2};
    Z bound=0;
    for(const auto &order:words[rule]){
        Seq a;
        for(int i=0;i<6;i++)a[i]=caps[order[i]].h;
        for(int i=0;i<2;i++)a[i]=min(a[i],M[rule]);
        if(rule==Triple)a[2]=min(a[2],M[rule]);
        if((rule==Low||rule==High)&&a[2]<5*S/8)continue;
        if(rule==Sharp&&(20*a[2]<19*S||5*a[4]<4*S))continue;
        if((rule==Stopped||rule==Asym)&&(10*a[2]<9*S||10*a[4]<7*S))continue;
        if(rule!=Stopped&&rule!=Asym){
            bound=max(bound,top(a,c,t.l));
            continue;
        }
        for(int side:{0,1}){
            auto u=a;
            if(rule==Asym){
                u[side]=min(u[side],3*S/8);
                bound=max(bound,top(u,c,t.l));
                continue;
            }
            const Z cut[]={0,S/2,19*S/32,5*S/8};
            for(int j=0;j<3;j++){
                if(min(a[0],a[1])<cut[j])continue;
                u[side]=min(a[side],cut[j+1]);
                Z z0=max(caps[order[2]].l,9*S/10);
                LR D={max(caps[order[4]].l,7*S/10),a[4]};
                Z loss=omission(cut[j],c,t,z0,D,a[5]);
                bound=max(bound,top(u,c,t.l)-loss);
            }
        }
    }
    return bound;
}
struct Audit {
    Z nodes=0,empty=0,won=0,slack=128*S;
    int deepest=0;
    void prove(Region box,Rule rule,int dep=0){
        need(++nodes<=5000000 && dep<85);
        deepest=max(deepest,dep);
        auto &[h,r,l,c,t]=box;
        if(rule==Third||rule==Pair){
            h.l=max(h.l,c.l/2); c.h=min(c.h,2*h.h);
        }
        if(rule==Outside||rule==Second){
            h.l=max(h.l,(8*c.l-4*S)/19);
            r.l=max(r.l,(8*c.l-4*S-2*h.h)/17);
            c.h=min(c.h,(4*S+2*h.h+17*r.h+7)/8);
        }
        if(rule==Joint){
            h.l=max({h.l,17*r.l/16,(9*S-3*r.h)/16});
            c.l=max(c.l,(4*S+2*h.l+17*r.l)/8);
        }
        r.l=max(r.l,l.l); h.l=max(h.l,r.l);
        r.h=min(r.h,h.h); l.h=min(l.h,r.h);
        t.h=min(t.h,ceilrat(S,L(c.l,c.l)));
        for(auto I:box)if(I.l>I.h){++empty;return;}
        Z lower=basic(r.l,h.l,t.h);
        if(rule!=Joint)lower+=extra(r,h,l.l,c,t);
        if(rule==Sharp)lower+=S/640;
        Z diff=lower-upper(box,rule);
        if(diff>0){slack=min(slack,diff);++won;return;}
        const Z w[]={6,6,4,5,4},joint[]={1,2,0,0,1};
        int chosen=-1;
        Z best=0;
        for(int i=4;i>=0;--i){
            Z width=(box[i].h-box[i].l)*(rule==Joint?joint[i]:(rule==Pair||rule==Second?1:w[i]));
            if(width>best){best=width;chosen=i;}
        }
        need(chosen>=0);
        LR &s=box[chosen];Z mid=(s.l+s.h)/2;
        need(s.l<mid&&mid<s.h);
        Region left=box;
        left[chosen].h=mid;s.l=mid;
        prove(left,rule,dep+1);prove(box,rule,dep+1);
    }
};
int main(){
    ranks();
    for(int k=0;k<=10;k++){
        Rule rule=Rule(k);
        Region box={{{0,S},{0,S},{0,S},{13*S/8,7*S/4},{0,ceilrat(64,169)}}};
        auto &[h,r,l,c,t]=box;
        if(rule==Pair||rule==Second)c={7*S/4,2*S};
        if(rule==Low||rule==High)h.l=5*S/8;
        if(rule==High)t.l=S/5;
        if(rule==Sharp){h.l=19*S/20;r.l=4*S/5;t.l=3*S/10;}
        if(rule==Stopped||rule==Asym){h.l=9*S/10;r.l=7*S/10;}
        if(rule==Stopped)t.h=ceilrat(1,5);
        if(rule==Joint){r.h=ceilrat(10,19);l.h=0;}
        Audit a;
        a.prove(box,rule);
        need(a.nodes==2*(a.won+a.empty)-1 && a.won && a.slack>0);
        printf("[PASS] case %d positive %lld empty %lld depth %d slack %lld\n",k,a.won,a.empty,a.deepest,a.slack);
        fflush(stdout);
    }
}
