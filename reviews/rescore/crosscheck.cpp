// Runs the study's own engine on the same random improvers as "rescore selftest".
#include "meta.h"
int main(int c,char**v){Rng r(424242);for(int i=0;i<atoi(v[1]);i++){G P(IDIM);for(float&x:P)x=(float)r.u();for(int k=0;k<5;k++)printf("%d %d %.12f\n",i,k,episode(P,k,4600+i,500,2));}}
