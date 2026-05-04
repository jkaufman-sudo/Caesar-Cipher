def ciphe(string, shift):
  alphabet = " abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz" #storing the alphabet twice for looping with a space at the beggining for index 0
  get_letter = 0
  ciphed = []
#Setting the list and string to empty

  for letter in string: #Setting the loop so it will repeat for every letter given
    if letter == " ":
      ciphed.append(" ") #Accounting for spaces
    else:
      try:
        get_letter = alphabet.index(letter) + shift #converting a letter to its index number and adding the shift number
        ciphed.append(alphabet[get_letter]) #converting new number back into a letter
      except IndexError:
        get_letter = alphabet.index(letter) + shift - 26 #incase shift is a little too big
        ciphed.append(alphabet[get_letter])
      except ValueError:
        print("You entered something bad, but I stripped your error because I love you. ") #accounting for special characters
  print("".join(ciphed)) #combining the individual letters into a word

def deciphe(string, shift): #exact same code but with a backwards alphabet for deciphing
  alphabet = " zyxwvutsrqponmlkjihgfedcbazyxwvutsrqponmlkjihgfedcba"
  get_letter = 0
  ciphed = []

  for letter in string:
    if letter == " ":
      ciphed.append(" ")
    else:
      try:
        get_letter = alphabet.index(letter) + shift
        ciphed.append(alphabet[get_letter])
      except IndexError:
        get_letter = alphabet.index(letter) + shift - 26
        ciphed.append(alphabet[get_letter])
      except ValueError:
        print("You entered something bad, but I stripped your error because I love you")
  print("".join(ciphed))

start = int(input("Welcome to the Cipher. Press 1 for the cipher and 2 for the decipher\n")) #asking for cipher or decipher
string = str(input("Please enter a string\n")).lower() #asking for text to ciphe/deciphe with a .lower to put everything in lowercase
shift = int(input("Please enter a number\n")) #asking for shift length
if start == 1: #call for cipher
  ciphe(string, shift)
else: #call for decipher
  deciphe(string, shift)
