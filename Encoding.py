from typing import List

class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for string in strs:
            for char in string:
                output += str(ord(char))
                output += ","
            output += "|"

        return output

    def decode(self, s: str) -> List[str]:
        words = s.split("|")
        output = []
        for word in range(len(words) - 1):

            chars = words[word].split(",")

            decodeList = []
            for char in chars:
                if char == "":
                    continue
                decodeList.append(chr(int(char)))
            output.append("".join(decodeList))

        return output

def run_tests():
    sol = Solution()

    test_cases = [
        ["hi", "ok"],
        ["hello"],
        [],
        ["", ""],
        ["hi", "", "ok"],
        ["a b", "x,y", "hello!"],
        ["ABC", "123"],
    ]

    for i, case in enumerate(test_cases, 1):
        print(f"\nTest {i}")
        print("Original:", case)

        encoded = sol.encode(case)
        print("Encoded :", encoded)

        decoded = sol.decode(encoded)
        print("Decoded :", decoded)

        print("Match?  :", decoded == case)


if __name__ == "__main__":
    run_tests()