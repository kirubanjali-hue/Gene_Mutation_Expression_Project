
from pathlib import Path
from amr_analysis import analyze_sequence

from database import SessionLocal
from models import Analysis, AMRReference, BLASTHit


# Read the test FASTA file
fasta_text = Path(
    "reference_data/test_query.fasta"
).read_text(encoding="utf-8")


# Run complete AMR analysis
result = analyze_sequence(fasta_text)

print("\n========== ANALYSIS RESULT ==========")
print(result)


# Check saved database records
db = SessionLocal()

try:
    print("\n========== DATABASE VERIFICATION ==========")

    print("Total analyses:", db.query(Analysis).count())

    print("Total CARD references:",
          db.query(AMRReference).count())

    print("Total BLAST hits:", db.query(BLASTHit).count())

    latest = db.query(Analysis).order_by(
        Analysis.id.desc()
    ).first()

    if latest:
        print("\nLatest analysis ID:", latest.id)
        print("Sequence name:", latest.sequence_name)
        print("Sequence length:", latest.sequence_length)
        print("Status:", latest.status)

finally:
    db.close()
