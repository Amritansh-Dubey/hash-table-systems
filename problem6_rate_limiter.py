import time

class RateLimiter:

    def __init__(self, limit):
        self.limit = limit
        self.clients = {}

    def check(self, clientId):

        now = time.time()

        if clientId not in self.clients:
            self.clients[clientId] = [self.limit-1, now]
            return "Allowed"

        tokens,last = self.clients[clientId]

        if tokens > 0:
            self.clients[clientId][0] -= 1
            return f"Allowed ({tokens-1} left)"

        return "Denied"


rl = RateLimiter(5)

for i in range(7):
    print(rl.check("abc123"))