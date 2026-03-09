class Analytics:

    def __init__(self):
        self.pageViews = {}
        self.uniqueVisitors = {}
        self.sources = {}

    def processEvent(self,url,userId,source):

        self.pageViews[url] = self.pageViews.get(url,0)+1

        if url not in self.uniqueVisitors:
            self.uniqueVisitors[url] = set()

        self.uniqueVisitors[url].add(userId)

        self.sources[source] = self.sources.get(source,0)+1

    def dashboard(self):

        top = sorted(self.pageViews.items(), key=lambda x:x[1], reverse=True)[:10]

        print("Top Pages")
        for p in top:
            print(p)


analytics = Analytics()

analytics.processEvent("/news","user1","google")
analytics.processEvent("/news","user2","facebook")

analytics.dashboard()