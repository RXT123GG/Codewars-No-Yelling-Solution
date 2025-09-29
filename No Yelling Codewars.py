#Codewars "No Yelling" Solution
#Strips all excess spaces from the text by stripping the leading and trailing whitespace, splitting the words into a list
# then joining the text back into a single string. Afterward, lowercases all text, and capitalizes the first character.
# https://www.codewars.com/kata/587a75dbcaf9670c32000292/solutions/python

def filter_words(st):
    strippedText = st.strip()
    words = strippedText.split()
    formattedText = " ".join(words)
    smallText = formattedText.lower()
    properText = smallText.capitalize()
    return(properText)    
