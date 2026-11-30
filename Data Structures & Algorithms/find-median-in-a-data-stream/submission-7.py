"""
two heap
left        right
max_heap    min_heap

check if the len are balaned (<= 1)
if not, put it to the min_heap

if max_heap[0] > min_heap[0]:
    swap


"""


class MedianFinder:
    def __init__(self):
        self.max_heap = []
        self.min_heap = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.max_heap, (-1) * num)
        if len(self.max_heap) - len(self.min_heap) > 1:
            val = heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, (-1) * val)
        if self.min_heap and self.max_heap[0] * (-1) > self.min_heap[0]:
            mx = heapq.heappop(self.max_heap)
            mn = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, (-1) * mn)
            heapq.heappush(self.min_heap, (-1) * mx)

    def findMedian(self) -> float:
        # isOdd = len(self.stream) % 2 == 1
        # if isOdd:
        #     return self.stream[len(self.stream) // 2]
        # return (self.stream[len(self.stream) // 2] + self.stream[len(self.stream) // 2 - 1]) / 2
        if len(self.max_heap) - len(self.min_heap) != 0:
            return self.max_heap[0] * (-1)
        return (self.max_heap[0]* (-1) + self.min_heap[0])/2
