import collections
class UnionFind: 
    def __init__(self, numOfAccounts):
        self.rank = [1] * numOfAccounts
        self.par = [i for i in range(numOfAccounts)]
    
    def find(self, n):
        if n != self.par[n]:
            self.par[n] = self.find(self.par[n])
        return self.par[n]
    
    def union(self, n1, n2):
        p1, p2 = self.find(n1), self.find(n2)

        if p1 == p2:
            return False
        elif self.rank[p1] > self.rank[p2]:
            self.par[p2] = p1
            self.rank[p1] += self.rank[p2]
        else:
            self.par[p1] = p2
            self.rank[p2] += self.rank[p1]
        return True

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        uf = UnionFind(len(accounts))
        emailToIndex = defaultdict(int)

        for i, account in enumerate(accounts):
            name, emails = account[0], account[1:]

            for email in emails:
                if email in emailToIndex:
                    index = emailToIndex[email]
                    uf.union(index,i)
                emailToIndex[email] = i
        
        accountToEmails = defaultdict(list)

        for email, index in emailToIndex.items():
            account = uf.find(index)
            accountToEmails[account].append(email)
        
        res = []
        for index, emails in accountToEmails.items():
            name = accounts[index][0]
            res.append([name] + emails)
        
        return res

        