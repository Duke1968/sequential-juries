// Exploratory two-comparison screen at nonzero scale. All voters present.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
using namespace std;
using Profile=array<double,8>;
using Word=array<double,25>;
constexpr int quota=13;
struct Value{double v,d;};
double gradient[25];
double t;
Word w;
int tail;
template<bool derivative> Value evaluate(int i,int y,double x,double mass){
    if(y==quota||i-y==quota||(i>=tail&&abs(x)>=w[24]))
        return {abs(x),copysign(1.,x)};
    double a=w[i];
    if(abs(x)>=a)return evaluate<derivative>(i+1,y+(x>0),x,mass);
    double L=2+t*x*(a-x), R=2-t*x*(a+x), p=(1+x/a)*L/4, q=(1-x/a)*R/4;
    double u=(x+a)/L,v=(x-a)/R;
    auto A=evaluate<derivative>(i+1,y+1,u,p*mass);
    auto B=evaluate<derivative>(i+1,y,v,q*mass);
    double score=p*A.v+q*B.v;
    if(!derivative)return {score,0.};
    double alpha=p*A.d/L,beta=q*B.d/R;
    gradient[i]+=mass*(x*(t*(a*a+x*x)-2)*(A.v-B.v)/(4*a*a)
                         +alpha*(1-t*x*u)-beta*(1-t*x*v));
    return {score,(2+t*(a*a-3*x*x))*(A.v-B.v)/(4*a)
                   +alpha*(1-t*(a-2*x)*u)+beta*(1+t*(a+2*x)*v)};
}
int main(){
    const Profile points[]={
        {36./256,47./256,89./256,165./256,250./256,250./256,1.,250./256},
        {.1625831677858133,.21727340220008362,.4027666547087585,.745800811977192,
          .9642956327438362,.985466580284881,1.,.9642956327438362},
        {.1393080263007197,.18469490491475737,.3460343626390711,.6427166581269629,
          .9758387503638204,.982154691909704,1.,.9758387503638204}};
    int count=0,local=0,passing=0;
    for(auto a:points)for(double parameter:{0.,.0001,.001,.01,.05,.1,.25,.5,.75,.99}){
        t=parameter;
        tail=15;
        w.fill(a[0]);
        for(int i=0;i<6;i++)w[i]=a[i];
        for(int i=6;i<=13;i++)w[i]=1;
        w[14]=a[7];
        fill_n(gradient,25,0.);
        auto val=evaluate<true>(0,0,0.,1.).v;
        if(t==.5){
            for(int j:{12,13}){
                constexpr double eps=0x1p-23;
                w[j]=1.+eps;
                double upper=evaluate<false>(0,0,0.,1.).v;
                w[j]=1.-eps;
                double lower=evaluate<false>(0,0,0.,1.).v;
                w[j]=1.;
                if(abs(gradient[j]-(upper-lower)/(2*eps))>1.e-6){
                    printf("[FAIL] derivative check position %d\n",j+1);
                    return 1;
                }
            }
        }
        ++count;
        if(gradient[13]<=gradient[12])continue;
        ++local;
        rotate(w.begin(),w.begin()+1,w.end());
        tail=14;
        if(val>evaluate<false>(0,0,0.,1.).v)++passing;
    }
    printf("[PASS] six centered differences at squared scale 1/2\n");
    printf("[PASS] %d scale and profile pairs, %d favorable derivative comparisons, %d pass both screens\n",count,local,passing);
}
