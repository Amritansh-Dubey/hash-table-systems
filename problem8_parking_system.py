class ParkingLot:

    def __init__(self,size):
        self.size = size
        self.table = [None]*size

    def hash(self,plate):
        return sum(ord(c) for c in plate)%self.size

    def park(self,plate):

        index = self.hash(plate)

        while self.table[index] is not None:
            index = (index+1)%self.size

        self.table[index] = plate

        return f"Parked at {index}"

    def exit(self,plate):

        for i in range(self.size):
            if self.table[i] == plate:
                self.table[i] = None
                return f"Spot {i} freed"


lot = ParkingLot(500)

print(lot.park("ABC123"))
print(lot.exit("ABC123"))
