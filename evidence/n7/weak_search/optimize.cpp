// Numerical proposal generator for the eight-order conjecture.
#define LIBSCAN
#include "../search/scan.cpp"
#include <set>
#include <sstream>
using namespace std;
const vector<string> pool={"3456210","2456310","2356410","3456120","3465210","3564210","4563210","3465120"};
using Vec=array<double,8>;
static mt19937_64 gen;
static double uni(){return (gen()>>11)*0x1p-53;}
static int randint(int n){return gen()%n;}
static double ran(double l,double h){return l+(h-l)*uni();}
static int idx(string v,int i){return v[i]-'0';}
struct Obj{
    string order;
    int mode;
    double floor;
    Eval eval;
    int which;
    double delta;
    A decode(Vec v){
        A a;
        if(mode==0||mode==2){
            a[0]=exp(v[0]);
            for(int i=1;i<7;i++) a[i]=a[i-1]+exp(v[i]);
            double c=a[6];
            for(int i=0;i<7;i++) a[i]=(a[i]/c+(i+1)*floor)/(1+7*floor);
        }else{
            for(int i=0;i<6;i++) a[i]=v[i];
            sort(a.begin(),a.begin()+6);
            for(int i=0;i<6;i++) a[i]=(a[i]+(i+1)*floor)/(1+7*floor);
            a[6]=1;
        }
        for(auto &x:a)x*=v[7];
        return a;
    }
    double value(Vec v){
        A a=decode(v);
        eval.set(a);
        double base=eval.one(order.data()), worst=1; delta=1;
        for(int j=0;j<8;j++){
            auto &p=pool[j];
            double d=base-eval.one(p.data());
            delta=min(delta,d);
            double r=1.;
            if(mode<2){
                r=1e-8;
                for(int i=0;i<7;i++){
                    double diff=eval.a[idx(order,i)]-eval.a[idx(p,i)];
                    r+=abs(diff);
                }
            }
            if(d/r<worst){worst=d/r;which=j;}
        }
        return worst;
    }
    Vec random(){
        Vec v{};
        for(int i=0;i<7;i++){
            if(mode==0||mode==2)v[i]=ran(-10.,1.);
            else v[i]=uni();
        }
        v[7]=max(uni(),1e-6);
        return v;
    }
    Vec project(Vec v){
        for(int i=0;i<7;i++){
            double l=(mode==0||mode==2)? -16.:0.;
            double h=(mode==0||mode==2)? 3.:1.;
            v[i]=min(h,max(l,v[i]));
        }
        v[7]=min(1.-1e-7,max(1e-5,v[7])); return v;
    }
};
struct Sample{
    Vec v;
    double value;
    bool operator<(const Sample &other) const{return value>other.value;}
};
ofstream report;
bool search(Obj obj,int pop,int iterations){
    vector<Sample>s(pop);
    for(auto &p:s){p.v=obj.random();p.value=obj.value(p.v);}
    for(int k=0;k<iterations;k++){
        sort(s.begin(),s.end());
        if(s[0].value>1e-10)break;
        double factor=ran(.25,1.);
        vector<Sample>t=s;
        for(int i=0;i<pop;i++){
            Vec v=s[i].v;
            Vec a=s[randint(pop/5)].v,b=s[randint(pop)].v,c=s[randint(pop)].v;
            int j0=randint(8);
            double rate=ran(.25,.99);
            for(int j=0;j<8;j++)
                if(j0==j||uni()<rate)v[j]+=factor*(a[j]-v[j]+b[j]-c[j]);
            if(i>=pop-2)v=obj.random();
            v=obj.project(v);
            double y=obj.value(v);
            if(y>=s[i].value)t[i]={v,y};
        }
        s.swap(t);
    }
    sort(s.begin(),s.end()); auto best=s[0];
    obj.value(best.v);
    A x=obj.decode(best.v);
    report<<obj.order<<" "<<obj.mode<<" "<<obj.floor<<" "<<best.value<<" "<<obj.delta<<" "<<pool[obj.which]<<" ";
    for(double y:x)report<<y<<" ";
    report<<endl;
    if(obj.delta>1.e-13){
        auto all=obj.eval.full(x);
        cout.precision(17);
        cout<<"[FAIL] possible excess "<<obj.order<<" "<<all.top<<" "<<all.best-all.second<<" ";
        for(double y:x)cout<<y<<" ";cout<<endl;
        return true;
    }
    return false;
}
int main(int argc,char**argv){
    if(argc<6)return 1;
    int seed=atoi(argv[1]),np=atoi(argv[2]),niter=atoi(argv[3]),reps=atoi(argv[4]);
    gen.seed(seed);
    report.open(argv[5]); report.precision(17);
    set<string> known(pool.begin(),pool.end());
    vector<string>targets;
    string s;
    while(cin>>s)if(known.find(s)==known.end()&&s.size()==7)targets.push_back(s);
    int count=0;
    for(int run=0;run<reps;run++){
        shuffle(targets.begin(),targets.end(),gen);
        for(auto &order:targets){
            int mode=(run+seed)%4;
            double floors[]={.0001,.001,.000002,.01,.0000001,.025};
            Obj obj{order,mode,floors[(run/2+seed)%6]};
            if(search(obj,np,niter))return 2;
            count++;
        }
    }
    cout<<"[PASS] "<<count<<" differential evolution runs across "<<targets.size()<<" rivals"<<endl;
}
