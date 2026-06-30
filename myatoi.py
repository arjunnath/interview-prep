class Solution:
    def myAtoi(self, s: str) -> int:
        if len(s.strip()) < 1 :
            return 0
        sign = 0
        out_lst = []
        strtmp = s.strip()
        # find sign
        if strtmp[0] == '-':
            sign = 1
            strtmp = strtmp[1:]
        elif strtmp[0] == '+' :
            strtmp = strtmp[1:]

        # Remove leading zeros
        strtmp = strtmp.lstrip('0')
        # Extract leading digits only,if any. Discard non-digit and following chars
        for c in strtmp :
            if c.isdigit() :
                out_lst.append(c)
            else :
                break
        strtmp = ''.join(out_lst)
        # Construct integer from remaining string
        place_ctr = 0
        out_int = 0
        for c in strtmp[::-1] :
            ordc = ord(c)
            if 48 <= ordc <= 57 :
                out_int = out_int + ( (ordc%48) * 10**place_ctr)
                place_ctr += 1
            else :
                break
        if sign == 1 :
            out_int = -(out_int)
        if out_int > 2**31 - 1 :
            return 2**31 - 1
        elif out_int < -2**31 :
            return -2**31
        return out_int


test_strs = [
    '42',
    '  -042',
    '1337c0d3',
    "0-1",
    "words and 987",
    "700977.410",
    "",
    " "
]

sol = Solution()

for t in test_strs :
    print(f'input: "{t}", output: {sol.myAtoi(t)}')
