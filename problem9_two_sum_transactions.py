def twoSum(transactions,target):

    seen = {}

    for t in transactions:

        comp = target - t["amount"]

        if comp in seen:
            return (seen[comp], t["id"])

        seen[t["amount"]] = t["id"]

    return None


transactions = [
{"id":1,"amount":500},
{"id":2,"amount":300},
{"id":3,"amount":200}
]

print(twoSum(transactions,500))