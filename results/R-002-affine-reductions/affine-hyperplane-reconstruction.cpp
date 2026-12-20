// Exhaustive hyperplane-deck check for input-affine classes of Boolean functions.
// Research checkpoint, 2026-12-19. No novelty assertion.
// Compile (GCC/Clang): c++ -O3 -std=c++17 -march=native affine-hyperplane-reconstruction.cpp -o deck-check
// Run: ./deck-check
//
// For n<=4, the exact orbit table is constructed with translations and elementary
// transvections (which generate AGL(n,2)).
// For n=5, every affine class has a representative whose x_5=0 restriction is
// one of the 32 input-affine classes in four variables: apply the affine
// change of coordinates on that restriction to BOTH slabs.
// Therefore 32*65536 candidates cover all five-variable affine classes.
// A deck is a multiset of input-affine classes of restrictions to all affine
// hyperplanes, including multiplicities. There is no output complementation.
//
// The number of distinct five-variable decks can be compared with the
// independently published total of 382 input-AGL classes:
// OEIS A000214, and the article
// "Thickness distribution of Boolean functions in 4 and 5 variables",
// Table 2: https://ami.uni-eszterhazy.hu/uploads/papers/finalpdf/AMI_52_from117to135.pdf
//
// If the deck count equals the total class count, the invariant is complete.
// This certifies completeness for n=5 based on that externally verified count.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>
#ifdef __BMI2__
#include <immintrin.h>
#endif

using U32 = std::uint32_t;
struct OrbitTable { std::vector<int> cls; std::vector<U32> reps; };

OrbitTable orbits(int n) {
    const int N = 1 << n;
    std::vector<std::vector<int>> generators;
    for (int i=0; i<n; ++i) {
        std::vector<int> p(N);
        for (int x=0; x<N; ++x) p[x]=x^(1<<i);
        generators.push_back(p);
    }
    for (int i=0; i<n; ++i) for (int j=0; j<n; ++j) if (i!=j) {
        std::vector<int> p(N);
        for (int x=0; x<N; ++x) p[x]=x^(((x>>j)&1)<<i);
        generators.push_back(p);
    }
    OrbitTable out{std::vector<int>(1<<N,-1),{}};
    for (U32 f=0;f<(1u<<N);++f) if (out.cls[f]<0) {
        int c=out.reps.size(); out.reps.push_back(f); out.cls[f]=c;
        std::vector<U32> queue{f};
        for (std::size_t i=0; i<queue.size(); ++i) {
            U32 h=queue[i];
            for (const auto& p : generators) {
                U32 r=0;
                for (int x=0; x<N; ++x) r|=((h>>p[x])&1u)<<x;
                if (out.cls[r]<0) { out.cls[r]=c; queue.push_back(r); }
            }
        }
    }
    return out;
}

bool period_free(U32 f,int n) {
    const int N=1<<n;
    for (int t=1;t<N;++t) {
        bool period=true;
        for (int x=0;x<N;++x) if (((f>>x)^(f>>(x^t)))&1u) { period=false; break; }
        if (period) return false;
    }
    return true;
}

std::vector<U32> hyperplanes(int n) {
    std::vector<U32> masks;
    const int N=1<<n;
    for (int normal=1;normal<N;++normal) for (int b=0;b<2;++b) {
        U32 mask=0;
        for (int x=0;x<N;++x)
            if ((__builtin_popcount(static_cast<unsigned>(x&normal))&1)==b) mask|=U32(1)<<x;
        masks.push_back(mask);
    }
    return masks;
}

// Extract truth-table bits on an affine hyperplane in increasing index order.
// This is an affine parametrisation: take the least significant nonzero
// coordinate of the hyperplane normal as the dependent bit. Inserting this
// bit preserves numeric order of the free-coordinate vector, since it is a
// function only of more significant free bits (and the offset).
U32 restriction(U32 f,U32 mask) {
#ifdef __BMI2__
    return _pext_u32(f,mask);
#else
    U32 out=0;
    int j=0;
    while(mask) {
        unsigned i=__builtin_ctz(mask);
        out |= ((f>>i)&1u)<<j++;
        mask &= mask-1;
    }
    return out;
#endif
}

int main() {
    std::array<OrbitTable,5> tables;
    for(int n=0;n<=4;++n) tables[n]=orbits(n);
    auto deck=[&](U32 f,int n,const std::vector<U32>& masks){
        const auto& lower=tables[n-1];
        std::string counts(lower.reps.size(),'\0');
        for(U32 m:masks) ++counts[lower.cls[restriction(f,m)]];
        return counts;
    };
    std::cout<<"n  input-affine-classes  period-free-classes  distinct-PF-decks\n";
    const int known[5]={2,3,5,10,32};
    for(int n=1;n<=4;++n) {
        assert(int(tables[n].reps.size())==known[n]);
        int pf=0;
        std::unordered_set<std::string> decks;
        auto masks=hyperplanes(n);
        for(U32 f:tables[n].reps) if(period_free(f,n)) {
            ++pf; decks.insert(deck(f,n,masks));
        }
        std::cout<<n<<" "<<tables[n].reps.size()<<" "<<pf<<" "<<decks.size()<<"\n";
        assert(std::size_t(pf)==decks.size());
    }
    std::unordered_set<std::string> all_decks,pf_decks;
    std::uint64_t candidates=0,pf_candidates=0;
    auto masks=hyperplanes(5);
    for(U32 lo:tables[4].reps) for(U32 hi=0;hi<65536;++hi) {
        U32 f=lo|(hi<<16);
        auto d=deck(f,5,masks);
        all_decks.insert(d);
        ++candidates;
        if(period_free(f,5)) {
            ++pf_candidates;
            pf_decks.insert(d);
        }
    }
    const std::size_t known_n5=382;   // OEIS A000214, input AGL only.
    const std::size_t known_pf_n5=known_n5-tables[4].reps.size();
    std::cout<<5<<" "<<known_n5<<" "<<known_pf_n5<<" "<<pf_decks.size()<<"\n";
    std::cout<<"Hyperplanes at n=5: "<<masks.size()<<"\n";
    std::cout<<"Coverage candidates: "<<candidates<<"; period-free candidates: "<<pf_candidates<<"\n";
    std::cout<<"Distinct decks (all n=5 classes): "<<all_decks.size()<<"\n";
    assert(candidates==2097152);
    assert(all_decks.size()==known_n5); // equals independently known orbit count.
    assert(pf_decks.size()==known_pf_n5);
    std::cout<<"Complete deck invariant through n=5, using the known n=5 orbit count.\n";
}
