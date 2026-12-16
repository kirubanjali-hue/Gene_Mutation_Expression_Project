
from fasta_handler import validate_fasta

fasta_data = """>Unknown_Bacterial_Gene
ATGCGTACGTAGCTAGCTAG
"""

result = validate_fasta(fasta_data)

print(result)
