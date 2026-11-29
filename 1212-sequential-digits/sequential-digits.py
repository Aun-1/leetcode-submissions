'''
digits = "123456789"--> len is 8
window of length -> size of oindwo from sie of low to size of hi 
check we go over every possibble wno in digitas achck chek if it first the range given 
'''
class Solution:
    def sequentialDigits(self, low: int, high: int) -> list[int]:
        # sol = []
        # digits = "123456789"
        # for window_lenth in range(len(str(low)),len(str(high))+1):
        #     start=0
        #     while int(digits[start:start+window_lenth])<=high and start+window_lenth<=9:#123456789 is of len 9
        #         if int(digits[start:start+window_lenth])>=low:
        #             sol.append(int(digits[start:start+window_lenth]))
        #         start+=1
        
        # return 
        
        sol = []

        def dfs(s):
            if int(s) > high:                 # too big -> stop
                return
            if int(s) >= low:                 # in range -> save
                sol.append(int(s))
            last_digit = int(s[-1])
            if last_digit < 9:
                dfs(s + str(last_digit + 1))  # append next digit as a character

        for first_digit in range(1, 10):
            dfs(str(first_digit))

        return sorted(sol)