
from pathlib import Path
from blast_service import run_blast

# Read our previously created test FASTA
fasta_text = Path(
    "reference_data/test_query.fasta"
).read_text(encoding="utf-8")

# Run BLAST using Python
results = run_blast(fasta_text)

print("\nBLAST SEARCH RESULTS")

for hit in results:
    print(hit)
