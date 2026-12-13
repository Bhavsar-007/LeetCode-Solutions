class Solution:
    def replaceDigits(self, s: str) -> str:

        arr = list(s)

        for i in range(1, len(arr), 2):

            # 1. Convert current digit into integer
            digit = int(arr[i])

            # 2. Get previous character
            previous = arr[i-1]

            # 3. Add digit to previous character
            new_char = chr(ord(previous) + digit)
            # 4. Replace current digit with new character
            arr[i] = new_char
        return "".join(arr)