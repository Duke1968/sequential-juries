R remaining(const Arr&a,R t,R u,int k,int m){
 if(k+abs(m)>=8)return 0;
 R h=a[k],g=gain(h,u);
 if(k==6)return g;
 if(u.l>=h.h)return remaining(a,t,u,k+1,1+m);
 R p=prob(u,h,t);
 R left=remaining(a,t,plusK(u,h,t),k+1,1+m);
 R right=remaining(a,t,km(u,h,t),k+1,1-m);
 return g+mix(p,left,right);
}
R value(Arr p,Id q){
 if(mode==0)return eval(p,q).g;
 Arr b;for(int j=0;j<7;j++)b[j]=p[q[j]];b[3]=1;
 return b[0]+remaining(b,p[3],half(b[0]),1,1);
}
