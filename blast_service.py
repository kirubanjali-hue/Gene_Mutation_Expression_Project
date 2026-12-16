
from pathlib import Path
import subprocess
import tempfile

# Locate the local CARD database
PROJECT_DIR = Path(__file__).resolve().parent

DATABASE_PATH = (
    PROJECT_DIR / "reference_data" / "card_nucleotide_db"
)

# BLAST output columns
OUTFMT = (
    "6 qseqid sseqid pident length mismatch gapopen "
    "qstart qend sstart send evalue bitscore qcovs qseq sseq"
)


def run_blast(fasta_text):

    # Create a temporary FASTA file
    with tempfile.TemporaryDirectory() as temp_dir:

        query_file = Path(temp_dir) / "query.fasta"

        query_file.write_text(
            fasta_text,
            encoding="utf-8"
        )

        # BLAST command
        command = [
            "blastn",
            "-query", str(query_file),
            "-db", str(DATABASE_PATH),
            "-outfmt", OUTFMT,
            "-max_target_seqs", "10"
        ]

        # Execute BLAST
        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                check=True
            )

        except FileNotFoundError:
            raise RuntimeError(
                "BLAST executable was not found."
            )

        except subprocess.CalledProcessError as error:
            raise RuntimeError(
                f"BLAST search failed: {error.stderr}"
            )

        # Convert BLAST output into Python dictionaries
        hits = []

        for line in result.stdout.strip().splitlines():

            if not line.strip():
                continue

            values = line.split("\t")

            hit = {
                "query_id": values[0],
                "subject_id": values[1],
                "identity": float(values[2]),
                "alignment_length": int(values[3]),
                "mismatches": int(values[4]),
                "gap_openings": int(values[5]),
                "query_start": int(values[6]),
                "query_end": int(values[7]),
                "subject_start": int(values[8]),
                "subject_end": int(values[9]),
                "e_value": float(values[10]),
                "bit_score": float(values[11]),
                "query_coverage": float(values[12]),

                # Aligned DNA sequences
                "query_sequence": values[13],
                "subject_sequence": values[14]
            }

            hits.append(hit)

        return hits


print("BLAST service loaded successfully!")
