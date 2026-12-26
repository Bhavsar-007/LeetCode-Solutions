class Solution(object):
    def toggleLightBulbs(self, bulbs):
        list1 = []
        for num in bulbs:
            if num in list1:
                list1.remove(num)
            else:
                list1.append(num)
        return sorted(list1)