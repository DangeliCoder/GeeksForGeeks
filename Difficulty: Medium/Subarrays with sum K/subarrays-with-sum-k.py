class Solution:
    def cntSubarrays(self, arr, k):
        # code here
        res = 0
        s = 0
        dpt = {}
        for i in range(len(arr)):
            s += arr[i]
            if s in dpt:
                dpt[s].append(i)
            else:
                dpt[s] = [i]
        for s in dpt:
            if s == k:
                res += len(dpt[s])
            if (s - k) in dpt:
                for e in dpt[s]:
                    for b in dpt[s - k]:
                        if b < e:
                            res += 1
        return res
