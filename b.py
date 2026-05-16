"""
Project: Roman Numeral Converter

Description:
Converts integers into Roman numerals.

Concepts:
- Dictionary
- Loops
- Integer Division

Author: Adarsh S V
Date: 16-05-2026
"""



num=int(input("Enter the number to convert it into Roman"))
roman={1:"I",2:"II",3:"III",4:"IV",5:"V",6:"VI",7:"VII",8:"VIII",9:"IX",10:"X",20:"XX",
       30:"XXX",60:"LX",70:"LXX",80:"LXXX",200:"CC",300:"CCC",600:"DC",700:"DCC",800:"DCCC",
       2000:"MM",3000:"MMM",
       40:"XL",50:"L",90:"XC",100:"C",400:"CD",500:"D",900:"CM",1000:"M"
       }
quotient=0
remainder=0
conversion=""
length = len(str(num))

for i in range(length):
    quotient=num//10**((length)-i-1)
    remainder=num%10**((length)-i-1)
    num=remainder
    conversion+=roman[quotient*(10**((length)-i-1))]

print(conversion)


                                       