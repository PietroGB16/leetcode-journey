class Solution:
    def twoSum(self,array, target):
        for i in range(len(array)):
            for j in range(len(array)):
                if array[i] + array[j] == target and i != j:
                    return (i, j)
            
        return "Não há números no array que somados resultam no target."

