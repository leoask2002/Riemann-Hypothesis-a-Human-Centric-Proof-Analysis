// Batch deletion experiments. Each bit propagates along exactly the paths
// avoiding that experiment's excluded vertices, including through cycles.
#include <algorithm>
#include <cstdint>
#include <vector>

extern "C" int propagate(int n, const int32_t *offset, const int32_t *dest,
                         int root, uint64_t initial, const uint64_t *exclude,
                         uint64_t *seen) {
    std::fill(seen, seen + n, 0);
    std::vector<uint64_t> sent(n);
    seen[root] = initial & ~exclude[root];
    int sweeps = 0;
    bool changed;
    do {
        changed = false;
        ++sweeps;
        for (int u = n - 1; u >= 0; --u) {
            const uint64_t fresh = seen[u] & ~sent[u];
            if (!fresh) continue;
            sent[u] = seen[u];
            for (int j = offset[u]; j < offset[u + 1]; ++j) {
                const int v = dest[j];
                if (const uint64_t delta = fresh & ~(exclude[v] | seen[v])) {
                    seen[v] |= delta;
                    changed = true;
                }
            }
        }
    } while (changed);
    return sweeps;
}
