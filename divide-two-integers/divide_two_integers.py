class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        minimum = -2_147_483_648
        maximum = 2_147_483_647
        if dividend == minimum and divisor == -1:
            return maximum

        negative = (dividend < 0) != (divisor < 0)
        # Keep values nonpositive to represent the full signed 32-bit range.
        if dividend > 0:
            dividend = -dividend
        if divisor > 0:
            divisor = -divisor

        chunk = divisor
        multiple = -1
        while chunk >= -1_073_741_824 and dividend <= (chunk << 1):
            chunk <<= 1
            multiple <<= 1

        quotient = 0
        while True:
            if dividend <= chunk:
                dividend -= chunk
                quotient += multiple
            if multiple == -1:
                break
            chunk >>= 1
            multiple >>= 1

        return quotient if negative else -quotient
