# Regex : It is nothing but Regular expression which is basically pattern matching 
# used to search, extract or manipulate the text based on the defined rules.
# d -> digits
# D -> all others except the digits 
# s -> space
# S -> all other except space

import re
a = "My phone number is 9148656 and my pincode is 566064"
fin = re.findall(r'\D+',a)
print(fin)

# Here the findall is the function that is available in the re module and it returns 
# all the matches that are in the given string.

# and another function which is sub(substitution) it identifies the pattern in the text
# and replaces the pattern with the given thing.
sub = re.sub(r'\d',"",a)
search = re.search("name",a)
print(sub)
print(search) #It checks whether the pattern is present at the beginning of the text
# or not.