// Exact shortest paths between statement peers. Pruning never asserts reachability.
// Vertices are raw kernel constants. Inside a mutual block we retain the block steps.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <vector>

using std::vector;
using std::array;
using std::min;
using std::max;

template<class T> void take(std::ifstream& f, vector<T>& v) {
    f.read(reinterpret_cast<char*>(v.data()),v.size()*sizeof(T));
    assert(f.good());
}

int main(int argc, char** argv){
    assert(argc==4 && sizeof(int)==4);
    std::ifstream in(argv[1],std::ios::binary);
    std::ofstream out(argv[2],std::ios::binary),routes(argv[3]);
    vector<int> header(3);
    take(in,header);
    const int n=header[0],m=header[1],pairs=header[2];
    vector<int> b(n),ind(n+1),to(m),requests(2*pairs);
    vector<uint8_t> flag(m),th(n);
    take(in,b); take(in,th); take(in,ind); take(in,to); take(in,flag); take(in,requests);
    assert(ind.front()==0 && ind.back()==m && std::is_sorted(b.begin(),b.end()));
    const int nb=b.back()+1;
    vector<int> offset(nb+1),height(nb);
    for(int x=0;x<n;x++) ++offset[b[x]+1];
    std::partial_sum(offset.begin(),offset.end(),offset.begin());
    // Block numbers strictly decrease on all external references.
    // A descendant's height is strictly less than the parent's.
    for(int u=0;u<n;u++){
        for(int i=ind[u];i<ind[u+1];i++){
            const int v=to[i];
            assert(b[u]>=b[v]);
            if(b[u]!=b[v]) height[b[u]]=max(height[b[u]],1+height[b[v]]);
        }
    }
    // Two block DFS postorders. For any parent its interval covers every
    // reachable postorder number, including descendants visited previously.
    vector<array<int,2>> lo(nb),hi(nb);
    for(int j=0;j<2;j++){
        int time=0;
        auto visit=[&](auto&& self,int a)->void {
            if(hi[a][j]) return;
            int low=nb+1;
            int first=ind[offset[a]],end=ind[offset[a+1]];
            for(int i=first;i<end;i++){
                int d=b[to[j?first+(end-1-i):i]];
                if(a==d) continue;
                self(self,d);
                low=min(low,lo[d][j]);
            }
            hi[a][j]=++time; lo[a][j]=min(time,low);
        };
        for(int a=nb-1;a>=0;--a) visit(visit,a);
    }
    auto possible=[&](int a,int z){
        if(a==z) return true;
        if(a<z || height[a]<=height[z]) return false;
        for(int j=0;j<2;j++) if(hi[z][j]<lo[a][j] || hi[z][j]>=hi[a][j]) return false;
        return true;
    };
    vector<int> mark(n,-1),parent(n),fifo(n);
    int stamp=0;
    int64_t scans=0;
    // The first pass accepts all references. The second accepts only
    // value references from one theorem to another theorem.
    auto bfs=[&](int c,int p,int mode){
        ++stamp;
        if(!possible(b[c],b[p])) return -1;
        fifo[0]=c; mark[c]=stamp;
        int tail=1;
        for(int head=0;head<tail;head++){
            int u=fifo[head];
            scans+=ind[u+1]-ind[u];
            for(int i=ind[u];i<ind[u+1];i++){
                const int v=to[i];
                if(mode && (!(flag[i]&2) || !th[v])) continue;
                if(mark[v]==stamp || !possible(b[v],b[p])) continue;
                parent[v]=u;
                if(v==p){
                    int hops=0;
                    for(int t=p;t!=c;t=parent[t]) hops++;
                    if(hops>1){
                        routes<<c<<','<<p<<','<<mode<<','<<hops<<','<<p;
                        for(int t=p;t!=c;t=parent[t]) routes<<' '<<parent[t];
                        routes<<'\n';
                    }
                    return hops;
                }
                mark[v]=stamp;
                fifo[tail++]=v;
            }
        }
        return -1;
    };
    routes<<"c,p,proof,hops,prerequisite_to_consumer\n";
    for(int k=0;k<pairs;++k){
        int c=requests[2*k],p=requests[2*k+1];
        assert(th[c] && th[p] && b[c]>b[p]);
        int h=bfs(c,p,0);
        int t=h<0?-1:bfs(c,p,1);
        assert(t<0 || (h>0 && t>=h));
        int row[]={c,p,h,t};
        out.write(reinterpret_cast<char*>(row),sizeof(row));
        if(k%50000==0) std::cerr<<k<<" queries, "<<scans<<" pairs scanned\n";
    }
    assert(out.good() && routes.good());
    std::cerr<<pairs<<" queries, "<<scans<<" pairs scanned\n";
}
