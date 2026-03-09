import time

class DNSEntry:
    def __init__(self, ip, ttl):
        self.ip = ip
        self.expiry = time.time() + ttl


class DNSCache:

    def __init__(self):
        self.cache = {}
        self.hits = 0
        self.misses = 0

    def resolve(self, domain):

        if domain in self.cache:
            entry = self.cache[domain]

            if time.time() < entry.expiry:
                self.hits += 1
                return f"Cache HIT → {entry.ip}"

            else:
                del self.cache[domain]

        self.misses += 1
        ip = "192.168.1.1"
        self.cache[domain] = DNSEntry(ip,300)

        return f"Cache MISS → {ip}"

    def stats(self):
        total = self.hits + self.misses
        return f"Hit Rate: {self.hits/total*100:.2f}%"


dns = DNSCache()

print(dns.resolve("google.com"))
print(dns.resolve("google.com"))
print(dns.stats())