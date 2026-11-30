class MedianFinder:

    def __init__(self):
        self.stream = []

    def addNum(self, num: int) -> None:
        self.stream.append(num)
        self.stream.sort()

    def findMedian(self) -> float:
        isOdd = len(self.stream) % 2 == 1
        if isOdd:
            return self.stream[len(self.stream) // 2]
        return (self.stream[len(self.stream) // 2] + self.stream[len(self.stream) // 2 -1]) /2
        