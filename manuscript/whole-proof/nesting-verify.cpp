// Second computation by ascending induction, independent of the BFS and its ordinal loop.
// Keep predecessor lists only until their last consumer. Use the prior pair CSV as queries.
#include <algorithm>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
struct Record { int target,depth; };
struct Check { int destination,expected; };
constexpr int limit=1484729;

void require(bool b){
    if(!b) throw logic_error("Broken order, input format, or distance");
}

int main(int argc,char** argv){
    require(argc==4);
    ifstream graph(argv[1]), queries(argv[2]), result(argv[3]);
    string line,other;
    getline(graph,line);
    require(line=="c,p,depth");
    vector<vector<int>> incoming(limit);
    vector<int> uses(limit);
    while(getline(graph,line)){
        int c,p,d;
        require(sscanf(line.c_str(),"%d,%d,%d",&c,&p,&d)==3);
        require(c<limit && c>p && p>=0 && d>=1);
        incoming[c].push_back(p);
        ++uses[p];
    }
    getline(queries,line);
    getline(result,other);
    vector<vector<Check>> verify(limit);
    int count=0;
    while(getline(queries,line)){
        int key,c,a,b,id,x,y;
        require(sscanf(line.c_str(),"%d,%d,%d,%d,",&key,&c,&a,&b)==4);
        require(bool(getline(result,other)));
        require(sscanf(other.c_str(),"%d,%d,%d",&id,&x,&y)==3);
        require(key==++count && key==id && x==0 && y>=0 && 0<=a && a<b && b<c && c<limit);
        verify[b].push_back({a,y});
    }
    require(!getline(result,other) && count==4880686);
    vector<vector<Record>> reachable(limit);
    vector<int> best(limit);
    vector<int> pending;
    long long total=0;
    for(int i=0;i<limit;i++){
        auto add=[&](int t,int k){
            if(!best[t]) pending.push_back(t);
            if(!best[t] || best[t]>k) best[t]=k;
        };
        for(int next:incoming[i]){
            add(next,1);
            for(auto rec:reachable[next]) add(rec.target,rec.depth+1);
            if(--uses[next]==0) vector<Record>().swap(reachable[next]);
        }
        for(auto q:verify[i]) require(best[q.destination]==q.expected);
        total+=pending.size();
        if(uses[i]){
            reachable[i].reserve(pending.size());
            for(int v:pending) reachable[i].push_back({v,best[v]});
        }
        for(int v:pending) best[v]=0;
        pending.clear();
    }
    cout<<total<<" strict reachable pairs. Independent checks passed on "<<count<<" queries.\n";
}
