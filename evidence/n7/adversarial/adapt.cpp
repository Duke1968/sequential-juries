#define LIBSCAN
#include "../search/scan.cpp"
#include <map>
#include <set>

string known[8]={"3456210","2456310","2356410","3456120","3465210","3564210","4563210","3465120"};
int ncandidates=7;
mt19937_64 engine;
double random_unit(){return (engine()>>11)*0x1p-53;}
double scale_log(double l,double h){return exp(log(l)+random_unit()*log(h/l));}
struct Boundaries{
    A x{};
    int mask;
    // Adjacent rank gaps either large or almost coalesced.
    void make(int chosen){
        mask=chosen;
        int cut=engine()%7;
        int split=engine()%7;
        double eps=scale_log(2e-8,.02);
        double big=scale_log(.04,.4);
        x[0]=scale_log(.03,1.);
        for(int i=1;i<7;i++){
            double gap;
            if(mask&(1<<(i-1))) gap=eps*scale_log(.25,4.);
            else gap=scale_log(.01,1.);
            if(i==cut)gap=scale_log(1.,100.);
            x[i]=x[i-1]+gap;
        }
        double c=random_unit();
        switch(engine()%5){case 0:c=scale_log(1e-4,.2);break;case 1:c=1.-scale_log(1e-6,.1);break;}
        if(engine()%3==0 && split>0){
            double size=x[split-1];
            double s=(engine()%4==0)?(.5+eps*(random_unit()-.5)):scale_log(.05,.95);
            for(int i=0;i<split;i++)x[i]=x[i]/size*x[split]*s;
        }
        for(double &y:x)y*=c/x[6];
    }
};
set<string> allRivals;
map<string,long long> tried;

map<string,double> found;
FILE *hits;
long long count_scans=0;
void test(A x,int enumeration) {
    Eval ev; ev.set(x);
    double best=-1;int win=-1;
    double val[8];
    for(int i=0;i<ncandidates;i++) {
        val[i]=ev.one(known[i].data());
        if(val[i]>best){win=i;best=val[i];}
    }
    auto assess=[&](string g){
        if(g[5]<g[6])swap(g[5],g[6]);
        if(find(begin(known),begin(known)+ncandidates,g)!=begin(known)+ncandidates) return;
        double t=ev.one(g.data());
        tried[g]++;
        count_scans++;
        if(t-best>1e-13 && (!found.count(g) || t-best>found[g])){
            found[g]=t-best;
            auto top=ev.full(x);
            fprintf(hits,"%s %.17g %07d %.17g",g.c_str(),t-best,top.top,top.best-top.second);
            for(double e:x) fprintf(hits," %.17g",e);
            fprintf(hits,"\n");fflush(hits);
        }
    };
    if(enumeration){
        for(const string &s:allRivals) assess(s);
    } else{
        auto g=known[win];
        for(int i=0;i<6;i++)for(int j=i+1;j<7;j++) {
            if(x[g[j]-48]/x[g[i]-48]>.8&&x[g[j]-48]/x[g[i]-48]<1.25){
               swap(g[i],g[j]);assess(g);swap(g[i],g[j]);
            }
        }
        // Iterated sorting within candidate neighborhoods
        for(int j=0;j<4;j++){
            auto q=g;
            int l=engine()%7;int r=engine()%7;
            if(l>r) swap(l,r);
            if(l==r)continue;
            if(x[r]-x[l]>.2*x[r])continue;
            vector<int> t;
            for(int i=0;i<7;i++)if(l<=g[i]-48&&g[i]-48<=r)t.push_back(i);
            shuffle(t.begin(),t.end(),engine);
            for(int i=0;i<(int)t.size();i++)q[t[i]]=48+l+i;
            assess(q);
        }
    }
}
int main(int argc,char**argv){
    if(argc>4)ncandidates=8;
    engine.seed(atoi(argv[1]));
    int limit=atoi(argv[2]); int en=atoi(argv[3]);
    string filename=".build/run"+string(argv[1]);
    hits=fopen((filename+".hits").c_str(),"w");
    string g="0123456";do{
        if(g[5]<g[6])continue;
        if(en==1 && (g[0]>=g[1] || g[2]<'4'||g[3]<'4'||max(g[2],g[3])!='6'))continue;
        if(en==2 && (max(g[0],g[1])>'3'||g[2]<'3'||g[3]<'3'))continue;
        if(en==3 && (g[0]>g[1]||g[0]>g[2]|| g[5]>'3' || g[6]>'2' || g[3]<'3'))continue;
        allRivals.insert(g);
    }while(next_permutation(g.begin(),g.end()));
    for(int i=0;i<limit;i++){
        Boundaries b;b.make(1+(engine()%63));test(b.x,en);
    }
    FILE *o=fopen((filename+".counts").c_str(),"w");
    for(auto &p:tried) fprintf(o,"%s %lld\n",p.first.c_str(),p.second);
    fclose(o);
    cout <<"[PASS] "<<limit<<" profiles, "<<count_scans<<" comparisons, "<<tried.size()<<" rival orders and "<<found.size()<<" numerical excesses\n";
}
