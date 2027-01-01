// Expand one shortest route in the induced order for every recorded
// question, including the skipped blocks between source commands.
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
struct Step{int target,length,next;};
int main(int argc,char** argv){
    assert(argc==2 && sizeof(int)==4);
    string tag=argv[1];
    ifstream fi(tag+".routes",ios::binary),fq(tag+".matches",ios::binary),flags(tag+".visible",ios::binary|ios::ate);
    int n=flags.tellg();
    flags.seekg(0);
    vector<char> vis(n);
    flags.read(vis.data(),n);
    vector<vector<Step>> g(n);
    int z[5];
    while(fi.read((char*)z,16)){
        int v=z[0],u=z[1],d=z[2],w=z[3];
        assert(v>=0 && v<n && v>w && w>=u && vis[u]);
        g[v].push_back({u,d,w});
    }
    vector<int> height(n),mark(n),pred(n),q(n);
    for(int v=0;v<n;v++) if(vis[v]){
        for(auto e:g[v]) height[v]=max(height[v],height[e.target]+1);
    }
    int tests=0,hits=0,maximum=0,maxraw=0;
    long long scans=0;
    ofstream out(tag+"-walks.csv");
    out<<"v,u,length,expanded,visible_chain,expanded_chain\n";
    while(fq.read((char*)z,20)){
        ++tests;
        int v=z[0],u=z[1];
        assert(u!=v && vis[v] && vis[u]);
        mark[v]=tests; q[0]=v;
        int end=1;
        for(int i=0;i<end && mark[u]!=tests;i++){
            int a=q[i];
            if(a<u || height[a]<=height[u]) continue;
            ++scans;
            for(auto e:g[a]){
                int w=e.target;
                if(w<u)break;
                if(mark[w]==tests)continue;
                if(w!=u && height[w]<=height[u])continue;
                pred[w]=a;mark[w]=tests;q[end++]=w;
                if(w==u)break;
            }
        }
        assert((mark[u]==tests)==(z[2]>0));
        if(mark[u]!=tests){
            out<<v<<','<<u<<",-1,-1,,\n";
            continue;
        }
        ++hits;
        vector<int> path,expanded;
        for(int w=u;w!=v;w=pred[w]) path.push_back(w);
        assert((path.size()==1)==(z[4]>0));
        path.push_back(v);
        reverse(path.begin(),path.end());
        int cur=v;
        expanded.push_back(v);
        for(size_t i=1;i<path.size();i++){
            int rem=-1;
            while(cur!=path[i]){
                bool ok=false;
                for(auto e:g[cur]) if(e.target==path[i]){
                    assert(rem<0 || e.length==rem);
                    rem=e.length-1;cur=e.next;ok=true;break;
                }
                assert(ok); expanded.push_back(cur);
            }
            assert(rem==0);
        }
        maximum=max(maximum,int(path.size())-1);
        maxraw=max(maxraw,int(expanded.size())-1);
        out<<v<<','<<u<<','<<path.size()-1<<','<<expanded.size()-1<<',';
        for(auto a:path) out<<(a==v?"":" ")<<a;
        out<<',';
        for(auto a:expanded) out<<(a==v?"":" ")<<a;
        out<<'\n';
    }
    assert(out.good());
    cerr<<tests<<" queries, "<<hits<<" paths, maxima "<<maximum<<" / "<<maxraw<<", "<<scans<<" expansions\n";
}
