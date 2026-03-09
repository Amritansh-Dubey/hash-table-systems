class UsernameChecker:

    def __init__(self):
        self.usernames = {}
        self.attempt_frequency = {}

    def checkAvailability(self, username):

        self.attempt_frequency[username] = self.attempt_frequency.get(username, 0) + 1

        if username in self.usernames:
            return False
        return True

    def registerUser(self, username, userId):

        if self.checkAvailability(username):
            self.usernames[username] = userId
            return "Registered"

        return "Username already taken"

    def suggestAlternatives(self, username):

        suggestions = []

        for i in range(1,4):
            alt = username + str(i)
            if alt not in self.usernames:
                suggestions.append(alt)

        alt = username.replace("_",".")
        if alt not in self.usernames:
            suggestions.append(alt)

        return suggestions

    def getMostAttempted(self):
        return max(self.attempt_frequency, key=self.attempt_frequency.get)


system = UsernameChecker()

system.registerUser("john_doe",101)

print(system.checkAvailability("john_doe"))
print(system.suggestAlternatives("john_doe"))