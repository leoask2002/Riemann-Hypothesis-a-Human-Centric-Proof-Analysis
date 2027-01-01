// Two independent immediate-dominator computations. Input format in scope-inputs.py.
// No assumptions of acyclicity, numerical ordering of vertices or absence of self-loops.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Vec=vector<int>;
static_assert(sizeof(int)==4);
void require(bool x) { if(!x) throw runtime_error("Graph or certificate mismatch"); }

struct Graph {
    int n;
    Vec start,dst,back,src;
    Graph(string file,const Vec& roots) {
        ifstream data(file,ios::binary);
        int m;
        data.read((char*)&n,4).read((char*)&m,4);
        require(data && n==1484733 && (m==109360356 || m==1438979));
        start.resize(n+1); dst.resize(m);
        data.read((char*)start.data(),4*(n+1)).read((char*)dst.data(),4*m);
        require(data && start[0]==0 && start[n]==m && is_sorted(start.begin(),start.end()));
        // Super-root with edges to all five statements. For single roots it is unreachable.
        for(int v:roots) dst.push_back(v);
        start.push_back(dst.size());
        ++n;
        back.assign(n+1,0);
        for(int v:dst) { require(0<=v && v<n-1); ++back[v+1]; }
        partial_sum(back.begin(),back.end(),back.begin());
        Vec pos=back;
        src.resize(dst.size());
        for(int u=0;u<n;u++) for(int j=start[u];j<start[u+1];j++) src[pos[dst[j]]++]=u;
    }
};

// Lengauer-Tarjan. The parent, link and label arrays use actual vertex IDs.
// Semi holds a preorder number, bucket heads and next use vertex IDs.
Vec semidominators(const Graph& g,int root) {
    int n=g.n;
    Vec dfs(n,-1),vertex{root},parent(n,-1),stack{root},pos=g.start;
    dfs[root]=0;
    while(!stack.empty()) {
        int x=stack.back();
        if(pos[x]==g.start[x+1]) {stack.pop_back(); continue;}
        int y=g.dst[pos[x]++];
        if(dfs[y]!=-1) continue;
        dfs[y]=vertex.size(); vertex.push_back(y); parent[y]=x; stack.push_back(y);
    }
    Vec semi=dfs,link(n,-1),label(n),idom(n,-1),head(n,-1),next(n,-1);
    iota(label.begin(),label.end(),0);
    auto eval=[&](int x) {
        if(link[x]<0) return x;
        for(int u=x;link[u]>=0 && link[link[u]]>=0;u=link[u]) stack.push_back(u);
        while(!stack.empty()) {
            int u=stack.back(); stack.pop_back();
            int v=link[u];
            if(semi[label[v]]<semi[label[u]]) label[u]=label[v];
            link[u]=link[v];
        }
        return label[x];
    };
    for(int i=int(vertex.size())-1;i>0;--i) {
        int w=vertex[i],p=parent[w];
        for(int j=g.back[w];j<g.back[w+1];++j) {
            int u=g.src[j];
            if(dfs[u]>=0) semi[w]=min(semi[w],semi[eval(u)]);
        }
        int h=vertex[semi[w]];
        next[w]=head[h]; head[h]=w;
        link[w]=p;
        for(int v=head[p];v!=-1;v=next[v]) {
            int u=eval(v);
            idom[v]=semi[u]<semi[v]?u:p;
        }
        head[p]=-1;
    }
    idom[root]=root;
    for(size_t i=1;i<vertex.size();++i) {
        int w=vertex[i];
        require(idom[w]>=0);
        if(idom[w]!=vertex[semi[w]]) idom[w]=idom[idom[w]];
    }
    return idom;
}

// Cooper-Harvey-Kennedy. Separate DFS, visiting successors in the opposite order.
Vec iterative(const Graph& g,int root) {
    int n=g.n;
    Vec pos(g.start.begin()+1,g.start.end()),stack{root},ord(n,-1),finish;
    ord[root]=0;
    while(!stack.empty()) {
        int x=stack.back();
        if(pos[x]==g.start[x]) {
            ord[x]=finish.size(); finish.push_back(x); stack.pop_back();
        } else {
            int y=g.dst[--pos[x]];
            if(ord[y]<0) { ord[y]=0; stack.push_back(y); }
        }
    }
    Vec idom(n,-1);
    idom[root]=root;
    bool changed=true;
    int passes=0;
    while(changed) {
        ++passes;
        changed=false;
        for(int k=int(finish.size())-2;k>=0;k--) {
            int x=finish[k],p=-1;
            for(int j=g.back[x];j<g.back[x+1];j++) {
                int v=g.src[j];
                if(idom[v]<0 || v==x) continue;
                if(p<0) {p=v; continue;}
                while(v!=p) {
                    if(ord[v]<ord[p]) v=idom[v]; else p=idom[p];
                }
                if(p==root) break;
            }
            require(p>=0 && ord[p]>k);
            if(idom[x]!=p) { changed=true; idom[x]=p; }
        }
    }
    cout<<" passes "<<passes;
    return idom;
}

void run(const Graph& g,int root,const string& out) {
    Vec tree=semidominators(g,root);
    require(tree==iterative(g,root));
    int n=g.n;
    Vec first(n,-1),next(n,-1),tin(n,-1),size(n,0),depth(n,-1),order,stack{root};
    for(int i=n-1;i>=0;--i) if(tree[i]>=0 && i!=root) {
        next[i]=first[tree[i]]; first[tree[i]]=i;
    }
    depth[root]=0;
    while(!stack.empty()) {
        int x=stack.back(); stack.pop_back();
        require(tin[x]==-1);
        tin[x]=order.size(); order.push_back(x);
        size[x]=1;
        for(int i=first[x];i!=-1;i=next[i]) {
            stack.push_back(i);
            depth[i]=depth[x]+1;
        }
    }
    for(auto i=order.rbegin();i!=order.rend();++i) if(*i!=root) size[tree[*i]]+=size[*i];
    require(size[root]==int(order.size()));
    for(int x=0;x<n;++x) {
        require((tree[x]>=0)==(tin[x]>=0));
        if(tin[x]<0) continue;
        for(int i=g.start[x];i<g.start[x+1];++i) {
            int y=g.dst[i],p=tree[y];
            require(p>=0 && tin[p]<=tin[x] && tin[x]<tin[p]+size[p]);
        }
    }
    cout<<" vertices "<<size[root]<<" max_depth "<<*max_element(depth.begin(),depth.end())<<endl;
    ofstream f(out,ios::binary);
    for(auto p:{&tree,&tin,&size,&depth}) f.write((char*)p->data(),4*n);
    f.close(); require(bool(f));
}
int main(int argc,char** argv) {
    require(argc==2);
    string dir=string(argv[1])+"/";
    ifstream f(dir+"roots.txt");
    Vec roots(5);
    for(int& v:roots) { f>>v; require(bool(f)); }
    for(string label:{"theorem","body"}) {
        Graph g(dir+label+".bin",roots);
        for(int i=0;i<=5;i++) {
            cout<<label<<" "<<i<<flush;
            run(g,i?roots[i-1]:g.n-1,dir+label+to_string(i)+".bin");
        }
    }
    return 0;
}
