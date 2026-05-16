"""
Project: Simple Pattern Matching Engine

Description:
This program checks whether a given string matches a given pattern.
It supports basic wildcard pattern matching using:

1. '.'  → Matches any single character
2. '*'  → Matches repeated occurrences of the previous character

The program compares the input string and pattern
character by character and determines whether they match.

Pattern Rules:
-----------------------------------
'.' Example:
Pattern: h.llo
String : hello
Result : matched

'*' Example:
Pattern: he*o
String : heeeo
Result : matched

Author: Adarsh S V
Date: 10-05-2026
"""

s=input("enter the string")
p=input("enter the pattern")
matched=0

for i in range(len(s)):
   if len(s)==len(p):
    if "*" not in p and "." not in p:
        if s[i]==p[i]:
           matched=1
        else:
             matched=0
    if "." in p:
       for j in range(0,p.index(".")):
        if s[j]==p[j]:
         matched=1
        else:
            matched=0
       for j in range(p.index(".")+1,len(s)):
          if s[j]==p[j]:    
           matched=1
          else:
            matched=0 
    if "*" in p:
        star=p.index("*")
        

        p = p[:star] + p[star-1] + p[star+1:]
        for i in range(len(s)):
            if s[i]==p[i]:
                matched=1
            else:
                matched=0
   if len(s)!=len(p):
      star = p.index("*")

      before = p[star-1]
      start = p[:star-1]
      end = p[star+1:]

      matched =1

      
      if not s.startswith(start):
          matched = 0


      if not s.endswith(end):
          matched = 0


      middle = s[len(start): len(s)-len(end)]

      for ch in middle:
          if ch != before:
              matched =0
if matched==1:
          print("matched")
else:
          print("not matched")

       
       
        
       
    