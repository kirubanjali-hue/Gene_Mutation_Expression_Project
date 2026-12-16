from pathlib import Path
from fasta_handler import validate_fasta

# Read our own FASTA file
fasta_data = Path("test_query.fasta").read_text()

# Validate the sequence
result = validate_fasta(fasta_data)

print("FASTA VALIDATION RESULT")
print(result)