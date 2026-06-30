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

def complement_dna(dna):
     complement_sequence = ""
     base_pair = {
          "A":"T",
          "T":"A",
          "G":"C",
          "C":"G"
     }
     for base in dna:
          complement_pair = base_pair[base]
          complement_sequence += complement_pair
     return complement_sequence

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
         complement_strand = complement_dna(reversed_dna)
         print(f"Reverse complement DNA: {complement_strand}")