class Integers:    

    def encode(self, num:int)->list:
        """
        num : is an integer
        this function encode num in an array
        """
        if num < 10:
            return [num]
        return [num % 10] + self.encode((num-num % 10) // 10)
        
    
    def multiply_by(self, num:int, x:int)->list:
        """
        num : is an interger
        x : is an integer in the range [0,9]
        """
        encoded = self.encode(num)
        result = []
        carryover = 0
        for i, digit in enumerate(encoded):
            product = carryover + digit * x
            result.append(product % 10)
            carryover = product // 10
        return result

    def sum_digits_cube(self, num:int)->int:
        """
        This function computes the sum of the digits raised to the power of three in a given integer.
        """
        encoded = self.encode(num)
        sum_digits = 0
        for val in encoded:
            sum_digits += val**3
        return sum_digits
    
    def amstrong(self, n):
        amstrong_number = []
        for integer in range(n):
            if self.sum_digits_cube(integer) == integer:
                amstrong_number.append(integer)
        return amstrong_number

if __name__ == __name__:
    number = Integers()
    encode = number.encode(1753)
    print(encode)
    multiplied = number.multiply_by(13, 3)
    print(multiplied)
    sum_digits = number.sum_digits_cube(153)
    print(sum_digits)
    amstrong_numbers = number.amstrong(1000)
    print(amstrong_numbers)

    