
from mutation_parser import compare_sequences

# Test 1: Insertion
reference = "ATGCGTAA"
query =     "ATGACGTAA"

print("\n--- INSERTION TEST ---")
result = compare_sequences(reference, query)
print(result)

# Test 2: Deletion
reference = "ATGACGTAA"
query =     "ATGCGTAA"

print("\n--- DELETION TEST ---")
result = compare_sequences(reference, query)
print(result)
