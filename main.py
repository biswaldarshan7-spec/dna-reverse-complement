def validate_dna(dna):
    dna = dna.upper()
    dna = dna.replace(" ","")
    for letter in dna:
            if(letter not in "ATGC"):
                 return False, letter
    else:
         return True, dna

def reverse_dna(dna):
    n = len(dna)
    reversed =""
    for i in range(0,n):
        reverse = dna[(n-i-1):(n-i)]
        reversed += reverse
    return reversed

dna = input("Enter the DNA sequence:")
if(dna==""):
    print("Input can't be empty.\nPlease enter a valid DNA sequence.")
else:
    valid,result = validate_dna(dna)
    if not valid:
         print(f"The DNA sequence is not valid. Found {result}.\nOnly letters A,T,G,C are allowed.")
    else:
         print("The DNA is valid.")
         cleaned_dna = result
         reversed_dna = reverse_dna(cleaned_dna)
         print(f"Reverse DNA: {reversed_dna}")