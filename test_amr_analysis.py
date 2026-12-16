
from pathlib import Path
from amr_analysis import analyze_sequence

# Read the test FASTA sequence
fasta_text = Path(
    "reference_data/test_query.fasta"
).read_text(encoding="utf-8")

# Perform complete AMR analysis
result = analyze_sequence(fasta_text)

print("\n========== AMR ANALYSIS RESULTS ==========")

if result["success"]:

    print("Sequence name:", result["sequence_name"])
    print("Sequence length:", result["sequence_length"])
    print("Total BLAST hits:", result["total_hits"])

    for hit in result["results"]:

        print("\n---------- BLAST HIT ----------")
        print("Identity:", hit["identity"], "%")
        print("Query coverage:", hit["query_coverage"], "%")
        print("E-value:", hit["e_value"])
        print("Alignment length:", hit["alignment_length"])
        print("Bit score:", hit["bit_score"])

        print("\n---------- CARD ANNOTATION ----------")

        annotation = hit["card_annotation"]

        if annotation:
            for key, value in annotation.items():
                print(f"{key}: {value}")
        else:
            print("No CARD annotation found.")

        # Display mutation results
        print("\n---------- MUTATION ANALYSIS ----------")

        mutation = hit["mutation_analysis"]

        if mutation["success"]:

            print("Total variations:", mutation["total_variations"])

            if mutation["total_variations"] == 0:
                print("No variations detected in the aligned region.")

            else:
                for variation in mutation["variations"]:

                    print("\nPosition:", variation["position"])
                    print("Type:", variation["type"])
                    print("Reference:", variation["reference"])
                    print("Alternative:", variation["alternative"])

        else:
            print("Mutation analysis failed:", mutation["message"])

else:
    print("Analysis failed:", result["message"])
