using System;
using System.Collections.Generic;
using System.IO;

// Propagate tile memberships from a consumer to all its prerequisites. DFS postorder
// is exact in one nonempty sweep on a DAG. Cycle edges are handled by continuing to
// a fixed point; every bit originates at a result assigned to the indicated tile.
public static class TransitiveIntervals {
    static int[] Ints(string p) { byte[] b=File.ReadAllBytes(p); int[] a=new int[b.Length/4]; Buffer.BlockCopy(b,0,a,0,b.Length); return a; }
    static int[] Postorder(int[] off,int[] dest,byte[] active) {
        int n=active.Length; bool[] seen=new bool[n]; int[] stack=new int[n],it=new int[n],order=new int[n]; int used=0;
        for(int start=0;start<n;start++) {
            if(active[start]==0||seen[start])continue;
            int depth=0;stack[0]=start;it[0]=off[start];seen[start]=true;
            while(depth>=0) {
                int u=stack[depth];
                if(it[depth]==off[u+1]){order[used++]=u; depth--;continue;}
                int v=dest[it[depth]++];if(active[v]==0||seen[v])continue;
                seen[v]=true;depth++;stack[depth]=v;it[depth]=off[v];
            }
        }
        Array.Resize(ref order,used);return order;
    }
    public static void Main(string[] args){
        string w=args[0];int[] off=Ints(Path.Combine(w,"full_off.bin")), dest=Ints(Path.Combine(w,"full_dest.bin"));
        int[] ordered=Ints(Path.Combine(w,"order.bin"));byte[] active=File.ReadAllBytes(Path.Combine(w,"union.u8"));
        byte[] members=File.ReadAllBytes(Path.Combine(w,"members.u8"));int[] post=Postorder(off,dest,active);
        using(var input=new BinaryReader(File.OpenRead(Path.Combine(w,"trans_requests.bin"))))
        using(var output=new BinaryWriter(File.Create(Path.Combine(w,"trans_counts.bin")))){
            int ng=input.ReadInt32();
            for(int g=0;g<ng;g++){
                int nb=input.ReadInt32();if(nb>65)throw new InvalidDataException("A batch can contain at most 64 tiles");
                int[] bounds=new int[nb];for(int i=0;i<nb;i++)bounds[i]=input.ReadInt32();
                ulong[] mask=new ulong[active.Length];
                for(int i=0;i<nb-1;i++){ulong bit=1UL<<i;for(int j=bounds[i];j<bounds[i+1];j++)mask[ordered[j]]|=bit;}
                int sweeps=0;bool changed;
                do{changed=false;sweeps++;foreach(int u in post){ulong bits=mask[u];for(int j=off[u];j<off[u+1];j++) bits|=mask[dest[j]];
                    if(bits!=mask[u]){mask[u]=bits;changed=true;}}}while(changed);
                var counts=new Dictionary<ulong,int>();foreach(int u in post){if(members[u]==0||mask[u]==0)continue;int k;
                    counts.TryGetValue(mask[u],out k);counts[mask[u]]=k+1;}
                int nq=input.ReadInt32();output.Write(sweeps);output.Write(counts.Count);
                for(int q=0;q<nq;q++){int a=input.ReadInt32(),b=input.ReadInt32();
                    ulong segment=(b==64?UInt64.MaxValue:(1UL<<b)-1) & ~((1UL<<a)-1);int total=0;
                    foreach(var pair in counts)if((pair.Key&segment)!=0)total+=pair.Value;
                    output.Write(total);
                }
            }
        }
    }
}
