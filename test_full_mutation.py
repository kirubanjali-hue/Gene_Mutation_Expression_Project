
from amr_analysis import analyze_sequence

# Read the FASTA file
with open("test_query.fasta", "r") as file:
    fasta_text = file.read()

# Run complete backend analysis
result = analyze_sequence(fasta_text)

print("\n========== AMR MUTATION ANALYSIS ==========")

if result["success"]:

    print("Sequence name:", result["sequence_name"])
    print("Sequence length:", result["sequence_length"])
    print("Total BLAST hits:", result["total_hits"])

    for hit_number, hit in enumerate(result["results"], start=1):

        print(f"\n--- BLAST HIT {hit_number} ---")

        print("Reference ID:", hit["subject_id"])
        print("Identity:", hit["identity"])
        print("Query coverage:", hit["query_coverage"])

        print("\nMutation analysis:")

        mutation_result = hit["mutation_analysis"]

        if mutation_result["success"]:

            print("Total variations:",
                  mutation_result["total_variations"])

            for mutation in mutation_result["variations"]:
                print(mutation)

        else:
            print("Mutation error:", mutation_result["message"])

else:
    print("Analysis failed:", result["message"])
