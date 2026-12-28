#define Q2SIXLOW_PROBE
#include "../q2sixlow/verify.cpp"
namespace one{
void panel(int j,int part){
 trial::cnt=trial::highest=0;trial::mode=1;
 R h(S/2,S),l(0,S/16);
 trial::visit({h,h,R(j*S/8,(j+1)*S/8),part?R(S/16,S/2):l,h,h,R(0,S)});
 printf("[PASS] w%d mode%d visits %lld depth %lld\n",j,part,trial::cnt,trial::highest);
 fflush(stdout);
}
}
int main(int argc,char**argv){
 if(argc==1)for(int p=8;p<14;p++)one::panel(p/2,p%2);
 for(int i=1;i<argc;i++){int p=atoi(argv[i]);check(p>=8&&p<14);one::panel(p/2,p%2);}
}
