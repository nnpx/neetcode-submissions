class MedianFinder:

    def __init__(self):
        self.nums = []

    def addNum(self, num: int) -> None:
        self.nums.append(num)

    def findMedian(self) -> float:
        self.nums.sort()
        if len(self.nums) % 2 != 0:
            m = len(self.nums) // 2
            return self.nums[m]
        else:
            m1 = len(self.nums) // 2
            m2 = m1 - 1
            return (self.nums[m1]  + self.nums[m2]) / 2
        
        