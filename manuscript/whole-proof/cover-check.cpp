// Independent test. Form closures from ALL original links, using sparse
// 1024-bit pages. Do not consult the proposed cover relation until testing.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
#include <tuple>
using namespace std;

struct Page{
    int index;
    array<uint64_t,16> bits{};
};

int main(int argc,char** argv){
    assert(argc==7 && sizeof(int)==4);
    ifstream input(argv[1],ios::binary), claims(argv[2],ios::binary);
    ofstream out(argv[3],ios::binary);
    int n,m;
    input.read((char*)&n,4); input.read((char*)&m,4);
    vector<int> counts(n),targets(m),use(n),pairs(2*m);
    vector<uint16_t> alt(m);
    input.read((char*)counts.data(),4*n); input.read((char*)targets.data(),4*m);
    claims.read((char*)pairs.data(),8*m);
    assert(input.good() && claims.good());
    for(int x:targets) ++use[x];
    vector<vector<Page>> store(n);
    vector<Page> scratch((n+1023)/1024);
    vector<int> touched;
    for(auto& x:scratch) x.index=-1;
    auto activate=[&](int page){
        if(scratch[page].index<0){
            scratch[page]=Page{page,{}};
            touched.push_back(page);
        }
    };
    auto has=[&](int t,int u){
        int k=u>>10;
        const auto& row=store[t];
        auto it=lower_bound(row.begin(),row.end(),k,[](const Page& p,int i){return p.index<i;});
        return it!=row.end() && it->index==k && bool((it->bits[(u>>6)&15]>>(u&63))&1);
    };
    // A visible block contains a source declaration. Project to the
    // induced partial order on those blocks, carrying a path via helpers.
    ifstream flags(argv[4],ios::binary), queries(argv[5],ios::binary);
    vector<unsigned char> visible(n);
    flags.read((char*)visible.data(),n);
    assert(flags.good());
    ofstream routes(string(argv[6])+".routes",ios::binary);
    ofstream matches(string(argv[6])+".matches",ios::binary);
    int qn=0;
    queries.read((char*)&qn,4);
    vector<vector<int>> ask(n);
    for(int i=0;i<qn;i++){
        int pair[2];
        queries.read((char*)pair,8);
        if(pair[0]<n && pair[1]<n && visible[pair[0]] && visible[pair[1]])
            ask[pair[0]].push_back(pair[1]);
    }
    assert(queries.good());
    using Step=tuple<int,int,int>; // negative target, distance, first hop
    vector<vector<Step>> front(n);
    vector<Step> candidates;
    long long contacts=0;
    auto drop=[&](int u){
        if(!--use[u]) vector<Page>().swap(store[u]);
        return use[u]==0;
    };
    int left=0;
    long long all=0,covers=0;
    vector<int> primary;
    for(int v=0;v<n;v++){
        int end=left+counts[v];
        if(use[v] || !ask[v].empty()){
            activate(v>>10);
            scratch[v>>10].bits[(v>>6)&15]|=uint64_t(1)<<(v&63);
            for(int i=left;i<end;i++){
                for(const Page& p:store[targets[i]]){
                    activate(p.index);
                    auto& w=scratch[p.index].bits;
                    for(int k=0;k<16;k++) w[k]|=p.bits[k];
                }
            }
            sort(touched.begin(),touched.end());
            store[v].reserve(touched.size());
            for(int t:touched){
                store[v].push_back(scratch[t]);
                scratch[t].index=-1;
            }
            touched.clear();
        }
        primary.clear();
        for(int j=end-1;j>=left;j--){
            int u=targets[j],a=0;
            for(int i=left;i<end;i++)
                if(i!=j && has(targets[i],u)) ++a;
            assert(a<65536);
            alt[j]=a;
            all+=a;
            if(a==0) primary.push_back(u);
        }
        covers+=primary.size();
        for(int j=left;j<end;j++){
            int u=targets[j],maximum=-1,num=0;
            if(alt[j]){
                for(int t:primary) if(has(t,u)){ maximum=max(maximum,t); ++num; }
                assert(num && num<=alt[j]);
            }
            assert(pairs[2*j]==maximum && pairs[2*j+1]==num);
        }
        candidates.clear();
        for(int i=left;i<end;i++){
            int w=targets[i];
            if(visible[w]) candidates.emplace_back(-w,1,w);
            else for(auto [m,d,t]:front[w]) candidates.emplace_back(m,d+1,w);
        }
        sort(candidates.begin(),candidates.end());
        int prev=-1;
        for(auto [a,d,w]:candidates){
            int u=-a;
            if(u==prev) continue;
            prev=u;
            bool dominated=false;
            for(auto [b,e,t]:front[v]){
                if(has(-b,u)){dominated=true;break;}
            }
            if(dominated) continue;
            assert(use[u] && visible[u]);
            front[v].emplace_back(a,d,w);
            int record[]={v,u,d,w};
            routes.write((char*)record,sizeof(record));
            if(visible[v]) ++contacts;
            // Preserve a visible closure while an unreleased hidden block
            // may still need to pass it to its own users.
            if(!visible[v] && use[v]) ++use[u];
        }
        for(int u:ask[v]){
            int tops=0,high=-1,dist=-1;
            for(auto [a,d,w]:front[v]){
                if(has(-a,u)){
                    if(!tops) high=-a;
                    ++tops;
                    if(-a==u) dist=d;
                }
            }
            assert((v==u || bool(tops))==has(v,u));
            assert(dist<0 || (high==u && tops==1));
            int result[]={v,u,tops,high,dist};
            matches.write((char*)result,sizeof(result));
        }
        if(visible[v] || !use[v]) vector<Step>().swap(front[v]);
        if(!use[v]) vector<Page>().swap(store[v]);
        for(;left<end;left++){
            int u=targets[left];
            if(drop(u) && !visible[u]){
                for(auto [a,d,t]:front[u]) drop(-a);
                vector<Step>().swap(front[u]);
            }
        }
        if((v+1)%400000==0) cerr<<v+1<<" checked\n";
    }
    assert(left==m && routes.good() && matches.good());
    assert(count(use.begin(),use.end(),0)==n);
    cerr<<contacts<<" visible cover edges\n";
    out.write((char*)alt.data(),2*m);
    assert(out.good());
    cerr<<m<<" comparisons, "<<covers<<" covers, "<<all<<" other direct inputs\n";
}
