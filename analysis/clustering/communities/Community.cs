using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using System.Globalization;

public static class ProofCommunities {
    class Graph {
        public int N, M;
        public long[] Pairs;
        public int[] Weight, Offset, Adj, Aw, Strength;
        public long TwoM;
        public Graph(int n, long[] keys, int[] values) {
            N=n;
            Array.Sort(keys,values);
            int m=0;
            for(int i=0;i<keys.Length;i++){
                if(m>0 && keys[m-1]==keys[i]) values[m-1]+=values[i];
                else {keys[m]=keys[i]; values[m]=values[i]; m++;}
            }
            M=m; Pairs=keys; Weight=values;
            Offset=new int[N+1]; Strength=new int[N];
            for(int i=0;i<m;i++){
                int u=(int)(keys[i]>>32), v=(int)keys[i], w=values[i];
                Offset[u+1]++; if(u!=v) Offset[v+1]++;
                Strength[u]+=w;Strength[v]+=w;TwoM+=2L*w;
            }
            for(int i=0;i<N;i++) Offset[i+1]+=Offset[i];
            Adj=new int[Offset[N]]; Aw=new int[Adj.Length];
            int[] pos=(int[])Offset.Clone();
            for(int i=0;i<m;i++){
                int u=(int)(keys[i]>>32),v=(int)keys[i], w=values[i];
                int loc=pos[u]++; Adj[loc]=v; Aw[loc]=u==v?2*w:w;
                if(u!=v){loc=pos[v]++; Adj[loc]=u; Aw[loc]=w;}
            }
        }
        public Graph Contract(int[] owner,int k){
            long[] p=new long[M];int[] w=new int[M];
            for(int i=0;i<M;i++){
                int u=owner[(int)(Pairs[i]>>32)],v=owner[(int)Pairs[i]];
                p[i]=Key(u,v); w[i]=Weight[i];
            }
            return new Graph(k,p,w);
        }
    }
    static long Key(int u,int v){return ((long)Math.Min(u,v)<<32)|(uint)Math.Max(u,v);}
    static uint Hash(int a){
        uint x=(uint)a+0x9e3779b9u;
        x^=x>>16;x*=0x7feb352du;x^=x>>15;x*=0x846ca68bu;return x^(x>>16);
    }
    static int[] Sweep(Graph g,double gamma,out int k,out int passes,out int lastMoves){
        int n=g.N;
        int[] c=Enumerable.Range(0,n).ToArray(),order=(int[])c.Clone(),count=Enumerable.Repeat(1,n).ToArray();
        uint[] hash=order.Select(Hash).ToArray();
        Array.Sort(hash,order);
        int[] total=(int[])g.Strength.Clone(),seen=new int[n],sum=new int[n],touched=new int[n];
        Stack<int> empties=new Stack<int>();
        int stamp=0;
        passes=0;lastMoves=0;
        for(;passes<250;){
            passes++;int moves=0;
            foreach(int u in order){
                int old=c[u],degree=g.Strength[u],len=0; stamp++;
                if(stamp==int.MaxValue){Array.Clear(seen,0,n);stamp=1;}
                for(int i=g.Offset[u];i<g.Offset[u+1];i++){
                    int v=g.Adj[i];if(u==v)continue;
                    int b=c[v];
                    if(seen[b]!=stamp){seen[b]=stamp;sum[b]=0;touched[len++]=b;}
                    sum[b]+=g.Aw[i];
                }
                total[old]-=degree;count[old]--;
                double factor=gamma*degree/g.TwoM;
                int best=old;double oldScore=(seen[old]==stamp?sum[old]:0)-factor*total[old],bestScore=oldScore;
                for(int j=0;j<len;j++){
                    int b=touched[j];double score=sum[b]-factor*total[b];
                    if(score>bestScore+1e-12 || (Math.Abs(score-bestScore)<=1e-12 && best!=old && b<best)){
                        best=b;bestScore=score;
                    }
                }
                // Singleton relief is allowed when all current communities are worse.
                if(bestScore< -1e-12 && count[old]>0 && empties.Count>0){best=empties.Pop();bestScore=0;}
                if(best!=old && bestScore>oldScore+1e-12){moves++;c[u]=best;if(count[old]==0)empties.Push(old);}
                else best=old;
                count[best]++;total[best]+=degree;
            }
            lastMoves=moves;
            if(moves==0)break;
        }
        int[] compact=Enumerable.Repeat(-1,n).ToArray();k=0;
        for(int i=0;i<n;i++){int a=c[i];if(compact[a]<0)compact[a]=k++;c[i]=compact[a];}
        return c;
    }
    static double Quality(Graph graph,int[] c,double gamma){
        long[] degree=new long[c.Max()+1];long within=0;
        for(int i=0;i<graph.N;i++)degree[c[i]]+=graph.Strength[i];
        for(int i=0;i<graph.M;i++)if(c[(int)(graph.Pairs[i]>>32)]==c[(int)graph.Pairs[i]])within+=2L*graph.Weight[i];
        return (double)within/graph.TwoM-gamma*degree.Sum(v=>Math.Pow((double)v/graph.TwoM,2));
    }
    static int Find(int[] p,int i){
        while(p[i]!=i){p[i]=p[p[i]]; i=p[i];}
        return i;
    }
    static int[] Connected(Graph graph,int[] c){
        int n=graph.N;int[] p=Enumerable.Range(0,n).ToArray();
        for(int i=0;i<graph.M;i++){
            int u=(int)(graph.Pairs[i]>>32),v=(int)graph.Pairs[i];
            if(c[u]!=c[v])continue;
            int a=Find(p,u),b=Find(p,v); if(a!=b)p[a]=b;
        }
        int[] compact=Enumerable.Repeat(-1,n).ToArray(),outc=new int[n];int k=0;
        for(int i=0;i<n;i++){int a=Find(p,i);if(compact[a]<0)compact[a]=k++;outc[i]=compact[a];}
        // Readable directory IDs are sorted by descending size, then smallest declaration ID.
        int[] count=new int[k];foreach(int i in outc)count[i]++;
        int[] index=Enumerable.Range(0,k).OrderByDescending(i=>count[i]).ThenBy(i=>i).ToArray();
        for(int i=0;i<k;i++)compact[index[i]]=i+1;
        for(int i=0;i<n;i++)outc[i]=compact[outc[i]];
        return outc;
    }
    static void WriteInts(string path,int[] data){byte[] bytes=new byte[data.Length*4];Buffer.BlockCopy(data,0,bytes,0,bytes.Length);File.WriteAllBytes(path,bytes);}
    public static void Run(string folder,double gamma,string tag){
        int n=(int)(new FileInfo(Path.Combine(folder,"active_ids.i32")).Length/4);
        byte[] raw=File.ReadAllBytes(Path.Combine(folder,"directed_pairs.i32"));
        int[] e=new int[raw.Length/4];Buffer.BlockCopy(raw,0,e,0,raw.Length);
        int m=e.Length/2;long[] pair=new long[m];int[] w=new int[m];
        for(int i=0;i<m;i++){pair[i]=Key(e[2*i],e[2*i+1]);w[i]=1;}
        Graph original=new Graph(n,pair,w), g=original;
        int[] owner=Enumerable.Range(0,n).ToArray();
        var log=new List<string>{"level,input_vertices,post_move_groups,sweeps,last_moves,modularity"};
        double q=Quality(original,owner,gamma);
        for(int l=0;l<50;l++){
            int k,passes,last;int[] group=Sweep(g,gamma,out k,out passes,out last);
            for(int i=0;i<n;i++)owner[i]=group[owner[i]];
            double next=Quality(original,owner,gamma);
            if(next+1e-10<q)throw new InvalidOperationException("Quality decreased");
            q=next;
            string line=String.Format(CultureInfo.InvariantCulture,"{0},{1},{2},{3},{4},{5:R}",l,g.N,k,passes,last,q);
            log.Add(line);Console.WriteLine(tag+" "+line);
            if(k==g.N)break;
            g=g.Contract(group,k);
        }
        int[] connected=Connected(original,owner);
        double qc=Quality(original,connected,gamma);
        if(qc+1e-10<q)throw new InvalidOperationException("Connectivity refinement reduced modularity");
        WriteInts(Path.Combine(folder,"raw-"+tag+".i32"),owner);
        WriteInts(Path.Combine(folder,"connected-"+tag+".i32"),connected);
        File.WriteAllLines(Path.Combine(folder,"levels-"+tag+".csv"),log);
        Console.WriteLine(tag+" final raw "+(owner.Max()+1)+" connected "+connected.Max()+" q "+qc.ToString("R",CultureInfo.InvariantCulture));
    }
}
