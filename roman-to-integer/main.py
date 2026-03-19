class Solution:
    nums_roman = {
        "I":1, "II":2, "III":3, "IV":4, "V":5, "VI":6, "VII":7, "VIII":8, "IX":9,
        "X":10, "L":50, "C":100, "D":500, "M":1000,
    }        

    def romanToInt(self, s: str) -> int:
        s = s.strip().upper()
        if not self.base_case(s):
            list_of_s = list(s)
            return self.trasnform_letter_to_number(list_of_s)
        else:
            return self.nums_roman[s]
    
    def base_case(self, s):
        for algarism in self.nums_roman.keys():
            if algarism == s:
                return self.nums_roman[algarism]
        return False

    def trasnform_letter_to_number(self, list_s):
        transformed_list_of_s = []
        for element in list_s:
            transformed_list_of_s.append(self.base_case(element))
        return self.somator(transformed_list_of_s)

    def somator(self, list_):
        r = 0
        size = len(list_)
        for item in range(size):
            num = list_[item]
            next_index = item + 1
            if next_index < size:
                if num >= list_[next_index]:
                    r += num
                else:
                    r -= num
            else:
                r += num
        return r