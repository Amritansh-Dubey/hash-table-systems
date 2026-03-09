class Cache:

    def __init__(self):
        self.L1 = {}
        self.L2 = {}
        self.DB = {"video1":"data","video2":"data"}

    def getVideo(self,videoId):

        if videoId in self.L1:
            return "L1 HIT"

        if videoId in self.L2:
            self.L1[videoId] = self.L2[videoId]
            return "L2 HIT → promoted"

        if videoId in self.DB:
            self.L2[videoId] = self.DB[videoId]
            return "DB HIT"

        return "Not Found"


cache = Cache()

print(cache.getVideo("video1"))
print(cache.getVideo("video1"))