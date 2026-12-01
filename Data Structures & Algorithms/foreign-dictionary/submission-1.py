from collections import deque

class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        '''
        1. If lexicographical order is impossible, return ""
        2. Else, return string of letters in lexicographically increasing order

        Idea:
        ["hrn","hrf","er","enn","rfnn"]
        ["hr","gp","rqp"] => hgrqp
        h -> g -> r
        '''
        indegree = {ch: 0 for w in words for ch in w}
        adj = {ch: set() for w in words for ch in w}

        for i in range(len(words)-1):
            w1, w2 = words[i], words[i+1]
            minLen = min(len(w1), len(w2))
            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""
            for j in range(minLen):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break  

        for ch in adj:
            for c in adj[ch]:
                indegree[c] += 1

        queue = deque()

        for ch, val in indegree.items():
            if val == 0:
                queue.append(ch)
        
        res = []

        while queue:
            ch = queue.popleft()
            res.append(ch)
            for s in adj[ch]:
                indegree[s] -= 1
                if indegree[s] == 0:
                    queue.append(s)

        return "".join(res) if len(res) == len(adj) else ""    
                


                
