// Shortest supplier-to-supplier distances in the project theorem graph.
// The official ordinal is regenerated in lexicographic (consumer,left,right) order.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <iostream>
#include <vector>
#include <fstream>
#include <string>
#include <utility>

using namespace std;
constexpr int limit=1484729;

struct Pair {
    int a, b;
    int forward=0, backward=0;
};

int main(int argc,char **argv){
    if(argc!=3) return 1;
    ifstream input(argv[1]);
    string line;
    if(!getline(input,line) || line!="c,p,depth") return 2;
    vector<vector<int>> adj(limit);
    long long m=0;
    int c,p,d;
    int last=-1;
    while(getline(input,line)){
        if(sscanf(line.c_str(),"%d,%d,%d",&c,&p,&d)!=3 || c<last || c>=limit
           || p<0 || p>=limit || d<1 || c==p) return 3;
        auto &v=adj[c];
        if(!v.empty() && v.back()>=p) return 4;
        v.push_back(p);
        last=c;
        m++;
    }
    if(m!=1438979) return 5;
    vector<Pair> pairs;
    vector<vector<int>> queries(limit);
    for(const auto &v:adj){
        for(size_t i=0;i<v.size();++i)
            for(size_t j=i+1;j<v.size();++j){
                int idx=pairs.size();
                pairs.push_back({v[i],v[j]});
                queries[v[i]].push_back(idx);
                queries[v[j]].push_back(idx);
            }
    }
    if(pairs.size()!=4880686) return 6;
    // Reuse a queue and visitation stamps. Zero distance in output means unreachable.
    vector<int> seen(limit,-1),dist(limit),todo;
    long long visited=0;
    int sources=0;
    for(int root=0;root<limit;++root){
        if(queries[root].empty()) continue;
        ++sources;
        seen[root]=root;
        dist[root]=0;
        todo.clear();
        todo.push_back(root);
        for(size_t j=0;j<todo.size();++j){
            int u=todo[j];
            for(int v:adj[u]){
                if(seen[v]==root) continue;
                seen[v]=root;
                dist[v]=dist[u]+1;
                todo.push_back(v);
            }
        }
        visited+=todo.size();
        for(int i:queries[root]){
            auto &item=pairs[i];
            if(root==item.a && seen[item.b]==root) item.forward=dist[item.b];
            if(root==item.b && seen[item.a]==root) item.backward=dist[item.a];
        }
    }
    ofstream output(argv[2]);
    output<<"ordinal,left_to_right,right_to_left\n";
    int order=0;
    for(auto &x:pairs)
        output<<++order<<','<<x.forward<<','<<x.backward<<'\n';
    output.close();
    if(!output) return 7;
    cout<<sources<<" sources, "<<visited<<" reached vertices with multiplicities\n";
}
