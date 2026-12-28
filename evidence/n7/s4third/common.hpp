// Every score comparison uses a lower bound against a separate upper bound.
// The two proof libraries use different grids, hence the explicit conversion.
#define N7_FIRST_D_BELOW_HELPERS_ONLY
#include "../first_d_below/verify.cpp"
#undef N7_FIRST_D_BELOW_HELPERS_ONLY
namespace rival {
#define LOW_SUCCESSOR_PROBE
#include "../r4third/verify.cpp"
#undef LOW_SUCCESSOR_PROBE
}

bool fourth(R x,R y,R w,R c,R d,R t,bool descending){
 static_assert(rival::S==4*S);
 auto as=[](R z){return rival::R(4*z.l,4*z.h);};
 auto v=rival::low_successor::scores({as(x),as(y),as(w),as(R(0,d.h)),as(c),as(d),as(t)});
 return v.lead+v.fresh>(descending?v.cba:v.bca);
}

void guard(Box b,int depth){
 if(++nodes>30000000||depth>72){
   printf("[FAIL] visits %lld depth %d\n",nodes,depth);
   for(auto z:b)printf(" %.7g..%.7g",double(z.l)/S,double(z.h)/S);
   puts("");std::exit(1);
 }
}
void accept(int depth){++leaves;deep=max<I>(deep,depth);}

template<typename Proof> void divide(Box b,int depth,const int (&wt)[6],Proof visit){
 int j=0;
 for(int i=1;i<6;i++)if(wt[i]*(b[i].h-b[i].l)>wt[j]*(b[j].h-b[j].l))j=i;
 I mid=(b[j].h+b[j].l)/2;
 check(mid>b[j].l);
 Box r=b;b[j].h=mid;r[j].l=mid;
 visit(r,depth+1);visit(b,depth+1);
}
