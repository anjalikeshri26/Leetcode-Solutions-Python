class Solution(object):
    def addDigits(self, num):
        """
        :type num: int
        :rtype: int
        """
        s=0
        while(num>9):
            while(num>0):
                s=s+num%10
                num=num/10
            num=s
            s=0
        return num
        