// Compute the cover relation of two DAGs. Vertices are project blocks.
// Input per member: targets in strictly decreasing topological order.
// Output per pair: no witness (-1) for a cover, or one covering neighbor
// through which the lower target is reached, and the number of such covers.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using Word=uint64_t;

int main(int argc,char** argv){
    assert(argc==3 && sizeof(int)==4);
    ifstream in(argv[1],ios::binary);
    ofstream out(argv[2],ios::binary);
    int n,m;
    in.read((char*)&n,4); in.read((char*)&m,4);
    assert(in.good() && n>0 && m>0);
    vector<int> deg(n),to(m),refs(n),answer(2*m);
    in.read((char*)deg.data(),4*n); in.read((char*)to.data(),4*m);
    assert(in.good());
    for(int u:to){assert(u>=0 && u<n);++refs[u];}
    // Slots are reused only after the last direct user. A missing high word
    // equals zero. Blocks with no incoming references need no slot.
    // Simulate the reuse schedule once to allocate each slot at final
    // capacity. This avoids heap fragmentation on very large DAGs.
    vector<vector<Word>> pool;
    {
        vector<int> left=refs, pending(n,-1), free, capacity;
        int j=0;
        for(int v=0;v<n;v++){
            if(left[v]){
                if(free.empty()){pending[v]=int(capacity.size());capacity.push_back(0);}
                else{pending[v]=free.back();free.pop_back();}
                capacity[pending[v]]=(v>>6)+1;
            }
            for(int z=0;z<deg[v];z++){
                int u=to[j++];
                if(!--left[u]) free.push_back(pending[u]);
            }
        }
        assert(j==m);
        pool.reserve(capacity.size());
        long long words=0;
        for(int bound:capacity){pool.emplace_back();pool.back().reserve(bound);words+=bound;}
        cerr<<words*8<<" bytes for bitsets\n";
    }
    int nextslot=0;
    vector<int> slots(n,-1),available;
    vector<int> kept;
    int pos=0; long long covers=0, intersections=0, num_or=0;
    for(int v=0;v<n;v++){
        const int end=pos+deg[v];
        if(refs[v]){
            if(available.empty()){ slots[v]=nextslot++; }
            else{ slots[v]=available.back();available.pop_back(); }
            auto& row=pool[slots[v]];
            assert(row.capacity()>=size_t((v>>6)+1));
            row.assign((v>>6)+1,0);
            row[v>>6]|=Word(1)<<(v&63);
        }
        kept.clear();
        for(int j=pos;j<end;j++){
            int u=to[j];
            assert(u<v && (j==pos || to[j-1]>u) && slots[u]>=0);
            int first=-1,num=0;
            for(int w:kept){
                if((pool[slots[w]][u>>6]>>(u&63))&1){
                    if(!num) first=w;
                    ++num;
                }
            }
            answer[2*j]=first; answer[2*j+1]=num;
            intersections+=num;
            if(refs[v]){
                auto& a=pool[slots[v]];
                assert(bool((a[u>>6]>>(u&63))&1)==bool(num));
                if(!num){
                    const auto& b=pool[slots[u]];
                    for(size_t i=0;i<b.size();i++) a[i]|=b[i];
                    num_or+=b.size();
                }
            }
            if(!num){kept.push_back(u);++covers;}
        }
        for(;pos<end;pos++){
            int u=to[pos];
            if(!--refs[u]){available.push_back(slots[u]);slots[u]=-1;}
        }
        if((v+1)%400000==0) cerr<<v+1<<" blocks, "<<covers<<" covers, "<<pool.size()<<" slots\n";
    }
    assert(pos==m && available.size()==pool.size());
    out.write((char*)answer.data(),8*m);
    assert(out.good());
    cerr<<m<<" links, "<<covers<<" covers, "<<intersections<<" alternate beginnings, "<<num_or<<" word unions\n";
}
