#ANAGRAM  CODE
Two words are anagrams if they contain the same characters but in a different order. For example, "listen" and "silent" are anagrams.
word1 = input()
word2 = input()

if sorted(word1) == sorted(word2):
    print("Anagrams")
else:
    print("Not Anagrams")


    


#EVEN OR ODD

EVEN : A number is even if it is divisible by 2 without leaving a remainder. For example, 4, 10, and 0 are even numbers.
LOGIC:n%2==0
num=int(input("enter a number:"))
if num%2==0:
    print("even")
else:   
     print("odd")

#positive or negative
num=int(input("enter a number:"))
if num>0:
    print("positive")
else:    
    print("negative")

    


#GREATER OR LESSER
a=int(input("enter a number:"))
b=int(input("enter a number:"))
if a>b:
    print("a is greater than b")
elif a<b:
    print("b is greater than a")
else:    
    print("a and b are equal")


#palindrome:A string or number that remains the same after reversing. For example, "madam" and "12321" are palindromes.
#string input:
word = input("Enter a word: ")
if word == word[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
#number input:
    number = input("Enter a number: ")
if number == number[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

#fibonacci series: A sequence of numbers where each number is the sum of the two preceding ones, typically starting with 0 and 1. For example, the Fibonacci series begins as 0, 1, 1, 2, 3, 5, 8, and so on.
n = int(input("Enter the number of terms: "))
a=0
b=1
for i in range(n):
    print(a)
    c=a+b
    a=b
    b=c