// Reuse the verified graph reader. See scope-replay.md for the build.
#define main compute_trees
#include "scope-trees.cpp"
#undef main
#include <array>
#include <map>
#include <set>
#include <utility>
using Key=uint64_t;
Key encode(int a,int b) {
    require(a<b);
    return (Key(a)<<32)+Key(b);
}

vector<Key> project(const Vec& start,const Vec& dst) {
    vector<Key> pairs;
    for(int i=1;i<int(start.size());++i) {
        for(int a=start[i-1];a<start[i];++a)
            for(int b=a+1;b<start[i];++b)
                pairs.push_back(encode(dst[a],dst[b]));
    }
    sort(pairs.begin(),pairs.end());
    return pairs;
}

void users(const string& dir,const Graph& g) {
    // Ignore the five virtual edges. The synthetic vertex heads no real pair.
    Vec start=g.start;
    start.pop_back();
    Vec back(g.n);
    Vec src;
    for(int i=0;i<g.n-1;++i) {
        for(int j=g.back[i];j<g.back[i+1];j++)
            if(g.src[j]!=g.n-1) src.push_back(g.src[j]);
        back[i+1]=src.size();
    }
    auto uses=project(start,g.dst),inputs=project(back,src);
    require(uses.size()==4880686 && inputs.size()==63019103);
    // One vertex pair can have several common users, several common inputs or both.
    long long same=0,left=0,right=0;
    ofstream f(dir+"scope-overlap.csv");
    f<<"common_inputs,common_users,combinations\n";
    map<pair<int,int>,long long> hist;
    size_t i=0,j=0;
    while(i<uses.size() || j<inputs.size()) {
        Key a=i<uses.size()?uses[i]:UINT64_MAX,b=j<inputs.size()?inputs[j]:UINT64_MAX;
        Key k=min(a,b);
        size_t x=i,y=j;
        while(i<uses.size() && uses[i]==k) ++i;
        while(j<inputs.size() && inputs[j]==k) ++j;
        ++hist[{j-y,i-x}];
        if(a==b) ++same;
        else if(a<b) ++left;
        else ++right;
    }
    for(auto& item:hist) f<<item.first.first<<","<<item.first.second<<","<<item.second<<"\n";
    require(left+same==3691532);
    cout<<"Only users "<<left<<" both "<<same<<" only inputs "<<right<<endl;
    ifstream selected(dir+"anchors.txt");
    ofstream rows(dir+"scope-selected.csv");
    rows<<"left_id,right_id,common_inputs,common_users\n";
    int a,b;
    while(selected>>a>>b) {
        Key key=encode(a,b);
        auto m=equal_range(inputs.begin(),inputs.end(),key);
        auto n=equal_range(uses.begin(),uses.end(),key);
        rows<<a<<","<<b<<","<<m.second-m.first<<","<<n.second-n.first<<"\n";
    }
    // D08, cumulative downstream reach at radii one through four.
    Vec seen(g.n,-1),queue;
    array<long long,4> totals{};
    ofstream packed(dir+"shells.bin",ios::binary);
    for(int i=0;i<g.n-1;i++) {
        queue.clear(); queue.push_back(i); seen[i]=i;
        size_t l=0;
        for(int h=0;h<4;++h) {
            size_t end=queue.size();
            for(;l<end;++l) for(int p=back[queue[l]];p<back[queue[l]+1];p++) {
                int v=src[p];
                if(seen[v]==i) continue;
                queue.push_back(v); seen[v]=i;
            }
            int count=queue.size()-end;
            totals[h]+=count;
            packed.write((char*)&count,4);
        }
    }
    for(auto h:totals) cout<<"shell "<<h<<endl;
}

void bypass(const string& dir,const Graph& g,Vec roots) {
    ifstream in(dir+"meetings.txt");
    ofstream out(dir+"scope-detours.csv");
    out<<"avoid,destination,mask,root,steps,route\n";
    Vec pred(g.n,-1),queue,seen(g.n,0);
    int cut,target,stamp=0;
    while(in>>cut>>target) {
        require(cut!=target && cut>=0 && target>=0);
        ++stamp;
        queue.clear(); queue.push_back(target); seen[target]=stamp;
        pred[target]=-1;
        int mask=0;
        for(size_t i=0;i<queue.size();++i) {
            int u=queue[i];
            for(int j=g.back[u];j<g.back[u+1];j++) {
                int v=g.src[j];
                if(v==cut || v==g.n-1 || seen[v]==stamp) continue;
                pred[v]=u;
                seen[v]=stamp;
                queue.push_back(v);
            }
        }
        for(int i=0;i<5;i++) if(seen[roots[i]]==stamp) mask|=1<<i;
        if(!mask) out<<cut<<","<<target<<",0,0,,\n";
        for(int i=0;i<5;i++) if(mask>>i&1) {
            Vec path;
            for(int j=roots[i];j>=0;j=pred[j]) path.push_back(j);
            out<<cut<<","<<target<<","<<mask<<","<<i+1<<","<<path.size()-1<<",";
            for(int u:path) out<<(u==roots[i]?"":">")<<u;
            out<<"\n";
        }
    }
    cout<<stamp<<" independent deletion tests"<<endl;
}

int main(int argc,char** argv) {
    require(argc==2);
    string dir=string(argv[1])+"/";
    ifstream f(dir+"roots.txt");
    Vec roots(5);
    for(int& v:roots) { f>>v; require(bool(f)); }
    users(dir,Graph(dir+"theorem.bin",roots));
    bypass(dir,Graph(dir+"body.bin",roots),roots);
}
