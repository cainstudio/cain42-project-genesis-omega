// One tuning run: a frozen improver program edits the 16 numbers of the feeder solver, seeing only noisy practice scores.
// usage: tune NAME GENOMEFILE RUNSEED BUDGET "WORKER COMMAND"     improve() is called unchanged from core.h
#include "core.h"
#include <unistd.h>
#include <ctime>
struct Feeder:Problem{FILE*in,*out;long used=0;Feeder(const char*cmd){int a[2],b[2];if(pipe(a)||pipe(b))exit(3);if(!fork()){dup2(a[0],0);dup2(b[1],1);close(a[1]);close(b[0]);execl("/bin/bash","bash","-c",cmd,(char*)0);_exit(9);}close(a[0]);close(b[1]);in=fdopen(a[1],"w");out=fdopen(b[0],"r");}
 int dim()override{return 16;} G start()override{return G(16,0.5f);} double heldout(const G&)override{return 0;}
 void trials(const G&g,Rng&r,int n,vector<double>&o)override{o.clear();while(n--){fprintf(in,"%lld ",(long long)(r.next()%1000000000ull));for(float x:g)fprintf(in,"%.9g,",x);fputc('\n',in);fflush(in);double s,p,i,t;if(fscanf(out,"%lf %lf %lf %lf",&s,&p,&i,&t)!=4){fprintf(stderr,"worker stopped\n");exit(4);}o.push_back(s);used++;}}};
int main(int c,char**v){G P;{FILE*f=fopen(v[2],"r");double x;while(f&&fscanf(f,"%lf,",&x)==1)P.push_back((float)x);}if((int)P.size()!=IDIM){fprintf(stderr,"bad genome %zu\n",P.size());return 2;}
 u64 s=atoll(v[3]);int B=atoi(v[4]);Feeder q(v[5]);Rng r(mix(s,20261217));time_t t=time(0);G a=improve(P,q,B,r); // the run seed fixes the stream; it is shared by all improvers
 printf("%s\t%llu\t%d\t%ld\t%ld\t",v[1],(unsigned long long)s,B,q.used,(long)(time(0)-t));for(float x:a)printf("%.9g,",x);puts("");}
