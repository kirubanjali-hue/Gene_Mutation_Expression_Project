
from database import SessionLocal
from crud import get_analysis_by_id

# Connect to SQLite database
db = SessionLocal()

try:
    # Retrieve analysis ID 1
    result = get_analysis_by_id(db, 1)

    print("\n========== RETRIEVED ANALYSIS ==========")

    if result:

        print("Analysis ID:", result["analysis_id"])
        print("Sequence name:", result["sequence_name"])
        print("Sequence length:", result["sequence_length"])
        print("Status:", result["status"])
        print("Total BLAST hits:", result["total_hits"])

        for hit in result["results"]:

            print("\n---------- BLAST HIT ----------")
            print("Identity:", hit["identity"], "%")
            print("Coverage:", hit["query_coverage"], "%")
            print("E-value:", hit["e_value"])

            print("\n---------- CARD ANNOTATION ----------")
            print(hit["card_annotation"])

    else:
        print("Analysis ID not found.")

finally:
    db.close()
