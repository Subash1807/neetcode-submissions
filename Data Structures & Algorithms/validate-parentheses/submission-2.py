class Solution:
    def isValid(self, s: str) -> bool:
        validBracket = {'}':'{',']':'[',')':'('}
        array = []
        for i in s:
            if i not in validBracket:
                array.append(i)
            elif not array or validBracket[i] != array.pop():
                return False
        return not array


        