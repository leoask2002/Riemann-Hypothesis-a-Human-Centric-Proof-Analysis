using System;
using System.IO;

// Exact range-distinct counts and weights on the theorem-body premise incidence matrix.
public static class DistinctIntervals {
    static int[] Ints(string path) {
        byte[] raw = File.ReadAllBytes(path);
        if (raw.Length % 4 != 0) throw new InvalidDataException(path);
        int[] a = new int[raw.Length / 4]; Buffer.BlockCopy(raw, 0, a, 0, raw.Length); return a;
    }
    static void Add(int[] bit, int i, int delta) { for (; i < bit.Length; i += i & -i) bit[i] += delta; }
    static int Sum(int[] bit, int i) { int s = 0; for (; i > 0; i -= i & -i) s += bit[i]; return s; }
    public static void Main(string[] args) {
        string work = args[0];
        int[] offsets = Ints(Path.Combine(work, "premise_offsets.bin"));
        int[] premises = Ints(Path.Combine(work, "premises.bin"));
        int[] weight = Ints(Path.Combine(work, "weights.bin"));
        int[] order = Ints(Path.Combine(work, "order.bin"));
        int[] ranges = Ints(Path.Combine(work, "queries.bin"));
        int[] idx = new int[ranges.Length / 2]; for (int i = 0; i < idx.Length; i++) idx[i] = i;
        Array.Sort(idx, delegate(int a, int b){ return ranges[2*a+1].CompareTo(ranges[2*b+1]); });
        int[] previous = new int[weight.Length], count = new int[order.Length+1], weighted = new int[order.Length+1];
        int[] answers = new int[ranges.Length]; int at = 0;
        foreach (int q in idx) {
            int left = ranges[2*q], right = ranges[2*q+1];
            while (at < right) {
                int node = order[at], loc = ++at;
                for (int j = offsets[node]; j < offsets[node+1]; j++) {
                    int p = premises[j], last = previous[p], w = weight[p];
                    if (last != 0) { Add(count,last,-1); Add(weighted,last,-w); }
                    Add(count,loc,1); Add(weighted,loc,w); previous[p] = loc;
                }
            }
            answers[2*q] = Sum(count,right) - Sum(count,left);
            answers[2*q+1] = Sum(weighted,right) - Sum(weighted,left);
        }
        byte[] output = new byte[answers.Length*4]; Buffer.BlockCopy(answers,0,output,0,output.Length);
        File.WriteAllBytes(Path.Combine(work, "counts.bin"),output);
    }
}
