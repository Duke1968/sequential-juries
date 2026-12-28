#define LIBSCAN
#include "scan.cpp"
extern "C" void eval_batch(int n, double *a,int p,const char *orders,double *result){
    Eval ev;
    for(int j=0;j<n;j++){
        A b;copy(a+j*7,a+j*7+7,b.begin());
        ev.set(b);
        for(int k=0;k<p;k++) result[j*p+k]=ev.one(orders+k*7);
    }
}
extern "C" void eval_full(int n,double *a,int *orders,double *result) {
    Eval ev;
    for(int j=0;j<n;j++){
        A b;copy(a+j*7,a+j*7+7,b.begin());
        Score sc=ev.full(b);
        orders[j*2]=sc.top; orders[j*2+1]=sc.next;
        result[j*2]=sc.best;result[j*2+1]=sc.second;
    }
}
