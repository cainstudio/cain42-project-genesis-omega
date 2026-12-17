// Shows the flaw found in the review: with this generator, seed n+1 gives seed n's numbers shifted by one draw. Then the fix.
#include <cstdio>
typedef unsigned long long u64;
static u64 hash(u64 x){x^=x>>30;x*=0xBF58476D1CE4E5B9ull;x^=x>>27;x*=0x94D049BB133111EBull;return x^x>>31;}
struct Rng{u64 s;Rng(u64 x,bool fixed):s(fixed?hash(x):x*0x9E3779B97F4A7C15ull+1){for(int i=0;i<5;i++)n();}u64 n(){u64 z=(s+=0x9E3779B97F4A7C15ull);z=(z^z>>30)*0xBF58476D1CE4E5B9ull;z=(z^z>>27)*0x94D049BB133111EBull;return z^z>>31;}};
int main(){int same[2];for(int f=0;f<2;f++){Rng a(7001,f),b(7002,f);a.n();same[f]=0;for(int i=0;i<10000;i++)same[f]+=a.n()==b.n();}
 printf("shared draws, neighbouring seeds: original %d of 10000, hashed seed %d of 10000\n",same[0],same[1]);return !(same[0]==10000&&same[1]==0);}
