using System;
using System.IO;
using System.Collections.Generic;
using System.Threading.Tasks;

// Exact shortest downstream distance on the deduplicated CSR emitted by score_graph.py.
// A worker reuses its visited stamps across roots. Each root has its own stamp.
public static class ReachShells
{
    private sealed class Scratch
    {
        internal readonly int[] Seen;
        internal readonly List<int> Two = new List<int>();
        internal readonly List<int> Three = new List<int>();
        internal Scratch(int n) { Seen = new int[n]; }
    }

    private static byte[] ReadNpy(string path, string dtype, int width)
    {
        using (var input = new BinaryReader(File.OpenRead(path)))
        {
            var marker = input.ReadBytes(6);
            if (marker.Length != 6 || marker[0] != 147 || System.Text.Encoding.ASCII.GetString(marker,1,5) != "NUMPY")
                throw new InvalidDataException(path);
            int version = input.ReadByte();
            input.ReadByte();
            int length = version == 1 ? input.ReadUInt16() : input.ReadInt32();
            var header = System.Text.Encoding.ASCII.GetString(input.ReadBytes(length));
            if (!header.Contains(dtype) || !header.Contains("False"))
                throw new InvalidDataException("Unexpected numpy dtype or order: "+path);
            int bytes = checked((int)(input.BaseStream.Length-input.BaseStream.Position));
            var result = input.ReadBytes(bytes);
            if (result.Length != bytes || bytes % width != 0) throw new EndOfStreamException(path);
            return result;
        }
    }

    public static void Run(string folder, int threads)
    {
        if (!BitConverter.IsLittleEndian) throw new PlatformNotSupportedException("Little-endian arrays required");
        var rawOff = ReadNpy(Path.Combine(folder,"offsets.npy"),"<i8",8);
        var offsets = new long[rawOff.Length/8];
        Buffer.BlockCopy(rawOff,0,offsets,0,rawOff.Length);
        var rawDest = ReadNpy(Path.Combine(folder,"dest.npy"),"<i4",4);
        var dest = new int[rawDest.Length/4];
        Buffer.BlockCopy(rawDest,0,dest,0,rawDest.Length);
        int n = offsets.Length-1;
        if (offsets[0]!=0 || offsets[n]!=dest.Length) throw new InvalidDataException("CSR size");
        var result = new int[checked(n*4)];
        var options = new ParallelOptions { MaxDegreeOfParallelism = Math.Max(1,threads) };
        // Chunk assignment affects scheduling only. Every root's result is in ID order.
        Parallel.For(0,(n+127)/128,options,()=>new Scratch(n),(chunk,ctx,w)=>{
            for (int root=chunk*128;root<Math.Min(n,chunk*128+128);root++)
            {
                int stamp=root+1;
                w.Seen[root]=stamp;
                w.Two.Clear(); w.Three.Clear();
                int start=checked((int)offsets[root]), end=checked((int)offsets[root+1]);
                for(int e=start;e<end;e++) w.Seen[dest[e]]=stamp;
                for(int e=start;e<end;e++) {
                    int u=dest[e];
                    for(int j=(int)offsets[u];j<(int)offsets[u+1];j++) {
                        int v=dest[j];
                        if(w.Seen[v]!=stamp) {w.Seen[v]=stamp;w.Two.Add(v);}
                    }
                }
                foreach(int u in w.Two) {
                    for(int j=(int)offsets[u];j<(int)offsets[u+1];j++) {
                        int v=dest[j];
                        if(w.Seen[v]!=stamp) {w.Seen[v]=stamp;w.Three.Add(v);}
                    }
                }
                int four=0;
                foreach(int u in w.Three) {
                    for(int j=(int)offsets[u];j<(int)offsets[u+1];j++) {
                        int v=dest[j];
                        if(w.Seen[v]!=stamp) {w.Seen[v]=stamp;four++;}
                    }
                }
                int i=4*root;
                result[i]=end-start; result[i+1]=w.Two.Count; result[i+2]=w.Three.Count; result[i+3]=four;
            }
            return w;
        },w=>{});
        using(var writer=new BinaryWriter(File.Create(Path.Combine(folder,"all-shells.i32le"))))
            foreach(var count in result) writer.Write(count);
    }
}
