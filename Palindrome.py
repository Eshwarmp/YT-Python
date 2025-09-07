# A palindrome sentence is a sequence of characters, such as word, phrase, or series 
# of symbols that reads the same backward as forward after converting all uppercase 
# letters to lowercase and removing all non-alphanumeric characters 
# (including spaces and punctuation).
import re
a = "$Hmff[[m''h"
pal = a.lower()
fin = re.sub(r'[^A-Za-z0-9]','',pal)
if(fin==fin[::-1]):
    print("It is palindrome")
else:
    print("It is not a palindrome")    