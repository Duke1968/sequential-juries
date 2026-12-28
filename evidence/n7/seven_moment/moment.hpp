#pragma once
#include <cassert>

// Returns a lower bound on S*F for x<=xhi/S, z>=zlo/S and T in [lo/S,hi/S].
// The caller must know both orderings are active, z>=1/2 and 0<=x,z,T<=1.
inline long long opening_moment_lower(long long xhi,long long zlo,
                                      long long lo,long long hi,
                                      long long unit=(1LL<<24)) {
    using I=long long;
    I U=unit;
    assert(16<=U && U<=(1LL<<24) && U%2==0);
    assert(0<=lo && lo<=hi && hi<=U && 0<=xhi && xhi<=U && 0<=zlo && zlo<=U);
    I z=zlo<U/2?U/2:zlo;
    I X=xhi*xhi/U, Z=z*z/U;
    I A=16*U+16*((z*z+U-1)/U)+40*((xhi*xhi+U-1)/U);
    I B= -U+22*Z+14*X+11*(X*Z/U);
    assert(B>0);
    auto loss=[&](I T){ return ((A-B*T/U)*T+U-1)/U; };
    I L;
    if(A*U<=2*B*lo) L=loss(lo);
    else if(A*U>=2*B*hi) L=loss(hi);
    else L=(A*A+4*B-1)/(4*B);
    assert(64*U>L);
    return (U+z)*(64*U-L)/(1024*U);
}
