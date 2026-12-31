class Solution:
    def printNumbers(self, n: int) -> list[int]:
        # code here
        l=[]
        for i in range (1,n+1):
            if i==7:
                break
            else:
                if(i%3==0 or i%6==0):
                    continue
                else:
                    l.append(i)
                    
        return l
                    
        
                