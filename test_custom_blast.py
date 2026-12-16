from pathlib import Path
from fasta_handler import validate_fasta
from blast_service import run_blast

# Read your own FASTA file
fasta_data = Path("test_query.fasta").read_text(encoding="utf-8")

# Validate FASTA
validation = validate_fasta(fasta_data)

if validation["valid"]:
    print("FASTA validation successful!")

    # Run BLAST against local CARD reference database
    results = run_blast(fasta_data)

    print("\nBLAST SEARCH RESULTS")
    print("Total hits:", len(results))

    for hit in results:
        print("\nSubject:", hit["subject_id"])
        print("Identity:", hit["identity"], "%")
        print("Query coverage:", hit["query_coverage"], "%")
        print("E-value:", hit["e_value"])

else:
    print("FASTA validation failed:", validation["message"])