class Autocomplete:

    def __init__(self):
        self.queries = {}

    def addQuery(self,query):

        self.queries[query] = self.queries.get(query,0)+1

    def search(self,prefix):

        results = []

        for q in self.queries:
            if q.startswith(prefix):
                results.append((q,self.queries[q]))

        results.sort(key=lambda x:x[1],reverse=True)

        return results[:10]


ac = Autocomplete()

ac.addQuery("java tutorial")
ac.addQuery("javascript tutorial")

print(ac.search("jav"))