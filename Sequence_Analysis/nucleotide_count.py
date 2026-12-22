
# Program: Nucleotide Counting
# Objective: Count A, T, G and C in a DNA sequence

# Step 1: Define the DNA sequence
dna_sequence = "ATGCGATCGATAGCTAGC"

# Step 2: Convert sequence to uppercase
dna_sequence = dna_sequence.upper()

# Step 3: Count individual nucleotides
a_count = dna_sequence.count("A")
t_count = dna_sequence.count("T")
g_count = dna_sequence.count("G")
c_count = dna_sequence.count("C")

# Step 4: Calculate total nucleotides
total = a_count + t_count + g_count + c_count

# Step 5: Display the results
print("DNA Sequence:", dna_sequence)
print("Adenine (A):", a_count)
print("Thymine (T):", t_count)
print("Guanine (G):", g_count)
print("Cytosine (C):", c_count)
print("Total nucleotides:", total)
