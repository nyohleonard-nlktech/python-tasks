
#Finding the character with the highest frequency

def Highest_Freq_char(text):

    Freq = {}
    for char in text:

        if char in Freq:
            Freq[char] +=1
        else :
            Freq[char] = 1
    highest_Freq = 0
    highest_Freq_char = None
    print(Freq.items())
    for char , count in Freq.items():

        if count > highest_Freq:
            highest_Freq = count
            highest_Freq_char = char
            
    return highest_Freq_char, highest_Freq

text = (input("Enter your text: "))
output = Highest_Freq_char(text)
print("The character with the highest frequency in ", text ,"is ",output)