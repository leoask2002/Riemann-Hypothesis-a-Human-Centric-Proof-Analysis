using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using System.Globalization;

public static class ContextJoin
{
    static int[] ReadInts(string path)
    {
        var data=File.ReadAllBytes(path);
        var values=new int[data.Length/4];
        Buffer.BlockCopy(data,0,values,0,data.Length);
        return values;
    }
    static int[][] ReadSets(string path)
    {
        var values=new List<int[]>();
        using(var f=new BinaryReader(File.OpenRead(path))) {
            while(f.BaseStream.Position<f.BaseStream.Length) {
                int n=f.ReadInt32();
                var a=new int[n];
                var bytes=f.ReadBytes(4*n);
                if(bytes.Length!=4*n) throw new EndOfStreamException();
                Buffer.BlockCopy(bytes,0,a,0,bytes.Length);
                values.Add(a);
            }
        }
        return values.ToArray();
    }
    static int FirstValid(List<int> posting,int minimum,int[][] sets)
    {
        int lo=0,hi=posting.Count;
        while(lo<hi) {
            int m=(lo+hi)/2;
            if(sets[posting[m]].Length<minimum) lo=m+1; else hi=m;
        }
        return lo;
    }
    public static void Run(string path,string mode)
    {
        if(!BitConverter.IsLittleEndian) throw new Exception("Little-endian input required");
        var sets=ReadSets(Path.Combine(path,mode+".bin"));
        var sizes=ReadInts(Path.Combine(path,mode+"-sizes.i32"));
        var df=ReadInts(Path.Combine(path,mode+"-df.i32"));
        int n=sizes.Sum();
        var w=df.Select(x=>1+Math.Log((1.0+n)/(1+x))).ToArray();
        var mass=sets.Select(a=>a.Sum(x=>w[x])).ToArray();
        var postings=new List<int>[df.Length];
        var stamp=new int[sets.Length];
        var order=Enumerable.Range(1,sets.Length-1).Where(i=>sets[i].Length>=2)
              .OrderBy(i=>sets[i].Length).ThenBy(i=>i).ToArray();
        long candidates=0,matches=0,induced=0,strict=0,two=0,weighted=0;
        using(var output=new StreamWriter(Path.Combine(path,mode+"-neighbors.tsv"))) {
            output.WriteLine("class_a\tclass_b\tsize_a\tsize_b\tintersection\tunion\tweighted_shared\tweighted_union\tinduced_theorem_pairs");
            foreach(int a in order) {
                var x=sets[a];
                int required=(7*x.Length+9)/10;
                int prefix=x.Length-required+1;
                var rare=x.OrderBy(t=>df[t]).ThenBy(t=>t).Take(prefix).ToArray();
                foreach(int token in rare) {
                    var post=postings[token];
                    if(post==null) continue;
                    for(int k=FirstValid(post,required,sets);k<post.Count;k++) {
                        int b=post[k];
                        if(stamp[b]==a) continue;
                        stamp[b]=a;
                        candidates++;
                        var y=sets[b];
                        int i=0,j=0,h=0;
                        double shared=0;
                        while(i<x.Length && j<y.Length) {
                            if(x[i]<y[j]) i++;
                            else if(y[j]<x[i]) j++;
                            else { shared+=w[x[i]]; h++;i++;j++; }
                        }
                        int union=x.Length+y.Length-h;
                        if(h<2 || 10*h<7*union) continue;
                        matches++;
                        long pairs=(long)sizes[a]*sizes[b];
                        induced+=pairs;
                        if(100*h>=85*union) strict+=pairs;
                        if(h==2) two+=pairs;
                        double weightedUnion=mass[a]+mass[b]-shared;
                        if(shared>=0.7*weightedUnion) weighted+=pairs;
                        output.WriteLine(String.Join("\t",new string[]{a.ToString(),b.ToString(),x.Length.ToString(),y.Length.ToString(),h.ToString(),union.ToString(),shared.ToString("R",CultureInfo.InvariantCulture),weightedUnion.ToString("R",CultureInfo.InvariantCulture),pairs.ToString()}));
                    }
                }
                foreach(int t in rare) {
                    if(postings[t]==null) postings[t]=new List<int>();
                    postings[t].Add(a);
                }
            }
        }
        File.WriteAllText(Path.Combine(path,mode+"-join.txt"),String.Format(CultureInfo.InvariantCulture,
            "threshold=7/10\nminshared=2\ncandidates={0}\nclass_pairs={1}\ninduced_pairs={2}\nstrict85_induced={3}\nshared_two_induced={4}\npass_weighted70_also={5}\n",candidates,matches,induced,strict,two,weighted));
    }
    public static void Weighted(string path,string mode)
    {
        // Prefix order is common to all sets. Unindexed suffix mass is strictly below t * total mass.
        const double t=0.7;
        var sets=ReadSets(Path.Combine(path,mode+".bin"));
        var sizes=ReadInts(Path.Combine(path,mode+"-sizes.i32"));
        var df=ReadInts(Path.Combine(path,mode+"-df.i32"));
        int total=sizes.Sum();
        var w=df.Select(x=>1+Math.Log((1.0+total)/(1+x))).ToArray();
        var weights=sets.Select(a=>a.Sum(x=>w[x])).ToArray();
        var posts=new List<int>[df.Length]; var stamps=new int[sets.Length];
        long candidates=0,pairs=0,multiplicity=0,ordinary=0;
        var order=Enumerable.Range(1,sets.Length-1).Where(i=>sets[i].Length>=2).OrderBy(i=>weights[i]).ThenBy(i=>i);
        using(var f=new StreamWriter(Path.Combine(path,mode+"-weighted-neighbors.tsv"))) {
            f.WriteLine("class_a\tclass_b\tsize_a\tsize_b\tintersection\tunion\tweighted_shared\tweighted_union\tinduced_theorem_pairs");
            foreach(int a in order) {
                var x=sets[a];
                var sorted=x.OrderBy(u=>df[u]).ThenBy(u=>u).ToArray();
                double remaining=weights[a];int end=0;
                while(end<sorted.Length && remaining>=(t-1e-12)*weights[a]) remaining-=w[sorted[end++]];
                for(int p=0;p<end;p++) {
                    var list=posts[sorted[p]]; if(list==null) continue;
                    int lo=0,hi=list.Count;
                    while(lo<hi) {
                        int m=(lo+hi)/2; if(weights[list[m]]<(t-1e-12)*weights[a]) lo=m+1;else hi=m;
                    }
                    for(int k=lo;k<list.Count;k++){
                        int b=list[k]; if(stamps[b]==a) continue; stamps[b]=a; candidates++;
                        int i=0,j=0,hit=0;double shared=0;var y=sets[b];
                        while(i<x.Length && j<y.Length){
                            if(x[i]<y[j]) i++;else if(y[j]<x[i])j++;else{shared+=w[x[i]];hit++;i++;j++;}
                        }
                        double u=weights[a]+weights[b]-shared;
                        if(hit<2 || shared<t*u)continue;
                        int union=x.Length+y.Length-hit;long count=(long)sizes[a]*sizes[b];
                        if(10*hit>=7*union)ordinary+=count;
                        pairs++;multiplicity+=count;
                        f.WriteLine(String.Join("\t",new string[]{a.ToString(),b.ToString(),x.Length.ToString(),y.Length.ToString(),hit.ToString(),union.ToString(),shared.ToString("R",CultureInfo.InvariantCulture),u.ToString("R",CultureInfo.InvariantCulture),count.ToString()}));
                    }
                }
                for(int p=0;p<end;p++){int token=sorted[p];if(posts[token]==null)posts[token]=new List<int>();posts[token].Add(a);}
            }
        }
        File.WriteAllText(Path.Combine(path,mode+"-weighted-join.txt"),String.Format(
            "candidates={0}\nclass_pairs={1}\ninduced_pairs={2}\nalso_ordinary={3}\nweighted_only={4}\n",candidates,pairs,multiplicity,ordinary,multiplicity-ordinary));
    }
    struct Support { public int Heads;public int ClassCount;public int Community; }
    sealed class PairHash : IEqualityComparer<long> {
        public bool Equals(long x,long y) { return x==y; }
        public int GetHashCode(long key) {
            // Avoid the default xor hash's concentration on neighboring source IDs.
            unchecked {
                ulong z=(ulong)key;
                z=(z^(z>>30))*0xbf58476d1ce4e5b9UL;
                z=(z^(z>>27))*0x94d049bb133111ebUL;
                return (int)(z^(z>>31));
            }
        }
    }
    public static void Communities(string path)
    {
        var sets=ReadSets(Path.Combine(path,"premises.bin"));
        var sizes=ReadInts(Path.Combine(path,"premises-sizes.i32"));
        var support=new Dictionary<long,Support>(new PairHash());
        for(int g=1;g<sets.Length;g++) {
            var s=sets[g];
            for(int i=0;i<s.Length;i++) for(int j=i+1;j<s.Length;j++) {
                long pair=((long)s[i]<<32)|(uint)s[j];
                Support row;
                support.TryGetValue(pair,out row);
                row.Heads+=sizes[g];row.ClassCount++;
                support[pair]=row;
            }
        }
        // A community requires at least three theorem heads and two genuinely different complete contexts.
        var kept=support.Keys.Where(pair=>support[pair].Heads>=3 && support[pair].ClassCount>=2).OrderBy(x=>x).ToArray();
        using(var f=new StreamWriter(Path.Combine(path,"communities.tsv"))) {
            f.WriteLine("community\tpremise_a\tpremise_b\ttheorem_members\tdistinct_premise_contexts");
            for(int i=0;i<kept.Length;i++) {
                long pair=kept[i];
                var row=support[pair];row.Community=i+1;support[pair]=row;
                f.WriteLine("{0}\t{1}\t{2}\t{3}\t{4}",i+1,(int)(pair>>32),(int)pair,row.Heads,row.ClassCount);
            }
        }
        int any=0,multi=0,max=0;long total=0,links=0;
        using(var f=new StreamWriter(Path.Combine(path,"community-membership.tsv"))) {
            f.WriteLine("premise_class\tcommunity");
            for(int g=1;g<sets.Length;g++) {
                var s=sets[g];int memberships=0;
                for(int i=0;i<s.Length;i++) for(int j=i+1;j<s.Length;j++) {
                    long pair=((long)s[i]<<32)|(uint)s[j];
                    int c=support[pair].Community;
                    if(c==0) continue;
                    f.WriteLine("{0}\t{1}",g,c);memberships++;
                }
                if(memberships>0) any+=sizes[g];
                if(memberships>1) multi+=sizes[g];
                max=Math.Max(memberships,max);
                total+=(long)memberships*sizes[g]; links+=memberships;
            }
        }
        File.WriteAllText(Path.Combine(path,"communities-counts.txt"),String.Format(CultureInfo.InvariantCulture,
            "all_distinct_premise_pairs={0}\ncommunities={1}\nparticipating_heads={2}\nheads_with_multiple={3}\nmax_memberships={4}\nindividual_memberships={5}\nclass_memberships={6}\n",support.Count,kept.Length,any,multi,max,total,links));
    }
}
