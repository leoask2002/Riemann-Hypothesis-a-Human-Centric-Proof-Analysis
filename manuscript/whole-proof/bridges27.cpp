// The first-named projection of a proof-body graph. Reuse Review 26's
// two dominator implementations without changing their traversal routines.
#define main scope_main
#include "scope-trees.cpp"
#undef main
#include <array>
#include <tuple>
#include <cstdio>

struct Edge {
    int to, depth, next;
    bool operator<(const Edge& r) const {
        return tie(to,depth,next)<tie(r.to,r.depth,r.next);
    }
};
using Front = vector<vector<Edge>>;

void replace_edges(Graph& g,const Front& f,const Vec& named,const Vec& roots) {
    int n=g.n;
    Vec().swap(g.dst);
    g.start[0]=0;
    for(int u=0;u<n-1;u++) {
        if(named[u]) for(auto a:f[u]) g.dst.push_back(a.to);
        g.start[u+1]=g.dst.size();
    }
    g.dst.insert(g.dst.end(),roots.begin(),roots.end());
    g.start[n]=g.dst.size();
    g.back.assign(n+1,0);
    for(int v:g.dst) ++g.back[v+1];
    partial_sum(g.back.begin(),g.back.end(),g.back.begin());
    Vec pos=g.back;
    g.src.resize(g.dst.size());
    for(int u=0;u<n;u++) for(int j=g.start[u];j<g.start[u+1];j++) g.src[pos[g.dst[j]]++]=u;
}

// Compute minimum raw lengths and a deterministic witness by induction.
// Reverse reach first removes vertices which cannot lie on such a path.
Front contract(const Graph& g,const Vec& named,const string& folder) {
    int n=g.n-1;
    Vec live=named,q;
    for(int i=0;i<n;i++) if(live[i]) q.push_back(i);
    require(q.size()==651774);
    for(size_t i=0;i<q.size();i++)
        for(int j=g.back[q[i]];j<g.back[q[i]+1];j++) {
            int u=g.src[j];
            if(u<n && !live[u]) {live[u]=1;q.push_back(u);}
        }
    require(q.size()==790571);
    Front f(n);
    int loops=0,maxdeg=0;
    long long arcs=0,pairs=0;
    ofstream tab(folder+"fronts.csv");
    tab<<"c,p,depth,via,named\n";
    for(int i=0;i<n;i++) if(live[i]) {
        auto& w=f[i];
        for(int j=g.start[i];j<g.start[i+1];j++) {
            int v=g.dst[j];
            if(!live[v]) continue;
            if(v==i) {require(!named[i]);++loops;continue;}
            require(v<i);
            if(named[v]) w.push_back({v,1,v});
            else for(auto a:f[v]) w.push_back({a.to,a.depth+1,v});
        }
        sort(w.begin(),w.end());
        w.erase(unique(w.begin(),w.end(),[](Edge a,Edge b){return a.to==b.to;}),w.end());
        for(auto a:w)
            tab<<i<<","<<a.to<<","<<a.depth<<","<<a.next<<","<<named[i]<<"\n";
        if(named[i]) {
            maxdeg=max(maxdeg,int(w.size()));
            arcs+=w.size();
            pairs+=1LL*w.size()*(int(w.size())-1)/2;
        }
    }
    tab.close(); require(bool(tab));
    cout<<"live,loops,arcs,pairs,width "<<q.size()<<" "<<loops<<" "<<arcs<<" "<<pairs<<" "<<maxdeg<<endl;
    require(loops==7 && arcs==3068393 && pairs==58028980 && maxdeg==351);
    // Independent forward searches over raw references, stopping on reaching
    // a named theorem. Check the exact sets, distances and shortest witnesses.
    Vec seen(n,-1),dist(n),first(n);
    for(int i=0;i<n;i++) if(live[i]) {
        q.clear();q.push_back(i);seen[i]=i;dist[i]=0;
        size_t found=0;
        for(size_t k=0;k<q.size();k++) {
            int u=q[k];
            for(int j=g.start[u];j<g.start[u+1];j++) {
                int v=g.dst[j];
                if(!live[v] || seen[v]==i) continue;
                seen[v]=i;dist[v]=dist[u]+1;first[v]=u==i?v:first[u];
                if(named[v]) ++found;
                else q.push_back(v);
            }
        }
        require(found==f[i].size());
        for(auto a:f[i]) require(seen[a.to]==i && dist[a.to]==a.depth && first[a.to]==a.next);
    }
    cout<<"First hits checked"<<endl;
    return f;
}

Front prefix(const Vec& named,const string& base,const string& delta) {
    Front f(named.size());
    int count=0;
    for(auto file:{base,delta}) {
        ifstream in(file); string s;
        getline(in,s);require(s=="c,p,depth");
        while(getline(in,s)) {
            int c,p,d;
            require(sscanf(s.c_str(),"%d,%d,%d",&c,&p,&d)==3);
            require(0<=p && p<c && c<int(named.size()) && named[p] && named[c] && d>=1);
            f[c].push_back({p,d,p}); ++count;
        }
    }
    require(count==1441771);
    for(auto& w:f) sort(w.begin(),w.end());
    return f;
}

// Use two independent traversals. The BFS is bounded below by the smallest
// requested target. The induction collects every strictly reachable theorem.
void distances(const Graph& g,const string& folder) {
    int n=g.n-1;
    Vec start(n+1),last(n);
    for(int c=0;c<n;c++) {
        int m=g.start[c+1]-g.start[c];
        start[c+1]=start[c]+m*(m-1)/2;
        for(int j=g.start[c];j<g.start[c+1];j++) {
            int p=g.dst[j];require(p<c);last[p]=c;
        }
    }
    vector<unsigned char> result(start[n],255);
    require(start[n]==58028980);
    Vec q,seen(n,-1),d(n);
    for(int i=0;i<n;i++) {
        int lo=i;
        for(int j=g.back[i];j<g.back[i+1];j++) {
            int c=g.src[j];
            if(c<n) lo=min(lo,g.dst[g.start[c]]);
        }
        if(lo==i) continue;
        q.clear();q.push_back(i);seen[i]=i;d[i]=0;
        for(size_t k=0;k<q.size();k++) {
            int u=q[k];
            for(int j=g.start[u+1]-1;j>=g.start[u] && g.dst[j]>=lo;j--) {
                int v=g.dst[j];
                if(seen[v]==i) continue;
                seen[v]=i;d[v]=d[u]+1;q.push_back(v);
            }
        }
        for(int j=g.back[i];j<g.back[i+1];j++) {
            int c=g.src[j];
            if(c==n) continue;
            int a=g.start[c];
            int b=lower_bound(g.dst.begin()+a,g.dst.begin()+g.start[c+1],i)-(g.dst.begin()+a);
            int k=start[c]+b*(b-1)/2;
            for(int p=0;p<b;p++) {
                int v=g.dst[a+p],t=seen[v]==i?d[v]:0;
                require(t<255 && result[k]==255);
                result[k++]=t;
            }
        }
    }
    vector<vector<pair<int,int>>> reachable(n);
    Vec pending;
    fill(d.begin(),d.end(),0);
    long long count=0,strict=0;
    for(int u=0;u<n;u++) {
        auto improve=[&](int v,int h){
            if(!d[v]) pending.push_back(v);
            if(!d[v] || d[v]>h) d[v]=h;
        };
        for(int j=g.start[u];j<g.start[u+1];j++) {
            int v=g.dst[j];improve(v,1);
            for(auto a:reachable[v]) improve(a.first,a.second+1);
            if(last[v]==u) vector<pair<int,int>>().swap(reachable[v]);
        }
        for(int j=g.back[u];j<g.back[u+1];j++) {
            int c=g.src[j];
            if(c==n) continue;
            int p=g.start[c];
            while(g.dst[p]!=u) ++p;
            int b=p-g.start[c],offset=start[c]+b*(b-1)/2;
            for(int a=g.start[c];a<p;a++) {
                require(d[g.dst[a]]==result[offset++]);++count;
            }
        }
        if(last[u]) {
            reachable[u].reserve(pending.size());
            for(int v:pending) reachable[u].push_back({v,d[v]});
        }
        strict+=pending.size();
        for(int v:pending) d[v]=0;
        pending.clear();
    }
    cout<<"Verified "<<count<<" queries, strict reach "<<strict<<endl;
    require(count==start[n]);
    ofstream o(folder+"distances.u8",ios::binary);
    o.write((const char*)result.data(),result.size());o.close();require(bool(o));
}

int main(int argc,char**argv) {
    require(argc==5);
    string body=argv[1],base=argv[2],delta=argv[3],folder=string(argv[4])+"/";
    Vec roots{1484704,1484707,1484709,1484723,1484728};
    Graph g(body,roots);
    Vec named(g.n-1);
    ifstream in(folder+"named.csv"); string line; getline(in,line);require(line=="id");
    int id;
    while(in>>id) {require(id>=0 && id<g.n-1 && !named[id]);named[id]=1;}
    Front f=contract(g,named,folder);
    replace_edges(g,f,named,roots);
    for(int i=0;i<=5;i++) run(g,i?roots[i-1]:g.n-1,folder+"all"+to_string(i)+".bin");
    distances(g,folder);
    Front p=prefix(named,base,delta);
    replace_edges(g,p,named,roots);
    run(g,g.n-1,folder+"prefix0.bin");
}
