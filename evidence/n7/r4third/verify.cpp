#define THIRD_DIRECT_PROBE
#include "../q4thirddirect/verify.cpp"

namespace low_successor {
I visits,depth,accepted;
// Coordinates: x,y,w,a,c,b,t with a<=b<=c<=1/2.
bool trim(B& box){
 auto& [x,y,w,a,c,b,t]=box;
 a.h=min(a.h,b.h);
 b.l=max(b.l,a.l);
 b.h=min(b.h,c.h);
 c.l=max(c.l,b.l);
 const I cut=2*S/3;
 if(y.h<=cut)w.l=max(w.l,cut);
 if(w.h<=cut)y.l=max(y.l,cut);
 for(auto z:box)if(z.h<z.l)return false;
 return true;
}

struct Comparison{I lead,cba,bca,fresh;};
Comparison scores(B box){
 auto [x,y,w,a,c,b,t]=box;
 R q=half(x),s(min(y.l,w.l),min(y.h,w.h)),h(max(y.l,w.l),max(y.h,w.h));
 I base=third_direct::lead(q,y,w,s,h,t);
 if(y.l>=w.h)base=max(base,third_direct::insert(q,y,w,t));
 auto hi=[](R z){return R(z.h,z.h);};
 auto lo=[](R z){return R(z.l,z.l);};
 R C=hi(c),D(0,min(c.h,b.h)),A(0,min(a.h,D.h));
 I first=third_direct::tail(q,y,1,w,C,hi(D),hi(A),t,true);
 I second=third_direct::tail(q,y,1,w,b,c,hi(A),t,true);
 I fresh=0;
 if(base<=max(first,second))
    fresh=third_direct::tail(q,s,h,1,lo(c),lo(b),lo(a),t,false);
 return {base,first,second,fresh};
}
void visit(B box,int dep=0){
 if(!trim(box))return;
 if(++visits>80000000||dep>70){
   printf("[FAIL] low successor visits%lld depth%d\n",visits,dep);
   std::exit(1);
 }
 depth=max<I>(depth,dep);
 auto v=scores(box);
 if(v.lead+v.fresh>max(v.cba,v.bca)){++accepted;return;}
 const int weights[]={3,5,6,4,3,2,1};
 int k=0;
 for(int i=1;i<7;i++)
   if(weights[i]*(box[i].h-box[i].l)>weights[k]*(box[k].h-box[k].l))k=i;
 I m=(box[k].l+box[k].h)/2;
 check(m>box[k].l);
 B left=box;
 left[k].h=box[k].l=m;
 visit(left,dep+1);visit(box,dep+1);
}
}
#ifndef LOW_SUCCESSOR_PROBE
int main(int argc,char** argv){
 using namespace low_successor;
 R low(0,S/2),high(S/2,S),t(0,S);
 const R W[]={R(S/2,3*S/4),R(3*S/4,13*S/16)};
 if(argc>2)return 2;
 int first=0,last=1;
 if(argc==2){
   if((argv[1][0]!='0'&&argv[1][0]!='1')||argv[1][1])return 2;
   first=last=argv[1][0]-'0';
 }
 for(int i=first;i<=last;i++){
   visits=depth=accepted=0;
   visit({low,high,W[i],low,low,low,t});
   printf("[PASS] low successor %d visits %lld leaves %lld depth %lld\n",i,visits,accepted,depth);
   fflush(stdout);
 }
}
#endif
