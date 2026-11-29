'''
difeitifying numb er
--> first pass 
the ifrst digit less than 1 to n(exluded)

-->second pass
k>=1 to 10(exlcuded)

'''
class Solution:
    def numsSameConsecDiff(self, n: int, k: int) -> list[int]:
        sol = []

        def dfs(number, length):
            if length == n:
                sol.append(number)                             # reached n digits -> save it
                return
            last_digit = number % 10
            next_digits = {last_digit + k, last_digit - k}     # set: if k == 0, both are the same
            for next_digit in next_digits:
                if 0 <= next_digit <= 9:                       # must be a real digit
                    dfs(number * 10 + next_digit, length + 1)  # append the digit

        for first_digit in range(1, 10):                       # no leading zero, so start at 1
            dfs(first_digit, 1)

        return sol