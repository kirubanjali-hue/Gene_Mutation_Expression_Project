
from Bio import SeqIO
from io import StringIO


# Function to validate FASTA sequence
def validate_fasta(fasta_text):

    try:
        # Read FASTA data
        records = list(SeqIO.parse(StringIO(fasta_text), "fasta"))

        # Check whether FASTA contains a sequence
        if len(records) == 0:
            return {
                "valid": False,
                "message": "No FASTA sequence found"
            }

        # We currently accept one sequence per submission
        if len(records) > 1:
            return {
                "valid": False,
                "message": "Please submit only one FASTA sequence"
            }

        record = records[0]

        # Extract sequence name
        sequence_name = record.id

        # Extract DNA sequence and convert to uppercase
        sequence = str(record.seq).upper()

        # Check for empty sequence
        if not sequence:
            return {
                "valid": False,
                "message": "DNA sequence is empty"
            }

        # Allow standard DNA bases and ambiguous N
        allowed_bases = set("ACGTN")

        if not set(sequence).issubset(allowed_bases):
            return {
                "valid": False,
                "message": "Invalid DNA characters found"
            }

        # Return validated information
        return {
            "valid": True,
            "sequence_name": sequence_name,
            "sequence": sequence,
            "sequence_length": len(sequence),
            "message": "FASTA sequence validated successfully"
        }

    except Exception as error:
        return {
            "valid": False,
            "message": str(error)
        }


print("FASTA handler loaded successfully!")
