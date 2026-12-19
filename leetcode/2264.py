class Solution(object):
    def largestGoodInteger(self, num):
        largest = ""
        i = 0

        while i<=len(num)-3:
            group = num[i:i+3]

            if group[0] == group[1] == group[2]:
                if group>largest:
                    largest = group

            i += 1

        if largest == "":
            return "000"

        return largest