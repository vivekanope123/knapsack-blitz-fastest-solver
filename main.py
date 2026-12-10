import os, sys
from bisect import bisect_right

def dp_cap(it, W):
    dp = [0] * (W + 1)
    for w, v in it:
        dp[w:] = list(map(max, dp[w:], map(v.__add__, dp[:W + 1 - w])))
    return dp[W]

def dp_cap_grouped(it, W):
    g = {}
    for w, v in it:
        if w in g:
            g[w].append(v)
        else:
            g[w] = [v]
    dp = [0] * (W + 1)
    for w, vals in g.items():
        vals.sort(reverse=True)
        J = len(vals)
        if J > W // w:
            J = W // w
        pref = [0]
        s = 0
        for j in range(J):
            s += vals[j]
            pref.append(s)
        nd = dp[:]
        for j in range(1, J + 1):
            sh = j * w
            nd[sh:] = list(map(max, nd[sh:], map(pref[j].__add__, dp[:W + 1 - sh])))
        dp = nd
    return dp[W]

def dp_val(it, W, tv):
    dp = [1 << 62] * (tv + 1)
    dp[0] = 0
    for w, v in it:
        dp[v:] = list(map(min, dp[v:], map(w.__add__, dp[:tv + 1 - v])))
    return bytes(map(W.__ge__, dp)).rfind(b"\x01")

def mitm(it, W):
    h = len(it) // 2
    A, B = it[:h], it[h:]
    s = [(0, 0)]
    for w, v in A:
        s += [(x + w, y + v) for x, y in s if x + w <= W]
    t = [(0, 0)]
    for w, v in B:
        t += [(x + w, y + v) for x, y in t if x + w <= W]
    t.sort()
    bw = []
    bv = []
    m = -1
    for x, y in t:
        if y > m:
            m = y
            bw.append(x)
            bv.append(y)
    best = 0
    for x, y in s:
        i = bisect_right(bw, W - x) - 1
        if i >= 0:
            z = y + bv[i]
            if z > best:
                best = z
    return best

def pareto(it, W):
    f = [(0, 0)]
    for w, v in it:
        f += [(x + w, y + v) for x, y in f if x + w <= W]
        f.sort()
        nf = []
        m = -1
        for x, y in f:
            if y > m:
                m = y
                nf.append((x, y))
        f = nf
    return f[-1][1]

def solve_case(it, W, tw, tv):
    n = len(it)
    if n == 0 or W == 0:
        return 0
    if tw <= W:
        return tv
    cc = n * (W + 1)
    cv = n * (tv + 1)
    if n <= 30:
        cm = 1 << (n // 2 + 2)
        if cm < cc and cm < cv:
            return mitm(it, W)
    if cc <= cv:
        if n > 5 * (W + 1):
            return dp_cap_grouped(it, W)
        return dp_cap(it, W)
    if cv <= 2000000:
        return dp_val(it, W, tv)
    if cc <= 2000000:
        return dp_cap(it, W)
    return pareto(it, W)

def main():
    if len(sys.argv) >= 3:
        src, dst = sys.argv[1], sys.argv[2]
    else:
        inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
        outp = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        name = os.listdir(inp)[0]
        src = inp + "/" + name
        dst = outp + "/" + name[:-3] + ".out"
        os.makedirs(outp, exist_ok=True)
    a = list(map(int, open(src, "rb").read().split()))
    T = a[0]
    i = 1
    out = []
    for _ in range(T):
        N = a[i]
        W = a[i + 1]
        i += 2
        it = []
        tw = 0
        tv = 0
        for _ in range(N):
            w = a[i]
            v = a[i + 1]
            i += 2
            if w <= W and v:
                it.append((w, v))
                tw += w
                tv += v
        out.append(str(solve_case(it, W, tw, tv)))
    open(dst, "w").write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
