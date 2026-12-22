#2235. Add Two Integers
#Given two integers num1 and num2, return the sum of the two integers.


class Solution:
    def sum(self, num1: int, num2: int) -> int:
        return num1 + num2
 
#2469 convert the temperature 
#You are given a non-negative floating point number rounded to two decimal places celsius, that denotes the temperature in Celsius.

#You should convert Celsius into Kelvin and Fahrenheit and return it as an array ans = [kelvin, fahrenheit].

#Return the array ans. Answers within 10-5 of the actual answer will be accepted.


class Solution:
    def convertTemperature(self, celsius: float) -> list[float]:
        kelvin = celsius + 273.15
        farhenheit = celsius * 1.80 +32.00

        return[kelvin, farhenheit]

sol = Solution()

celsius = float(input("Enter the celsius: "))

result = sol.convertTemperature(celsius)

print(result)
        