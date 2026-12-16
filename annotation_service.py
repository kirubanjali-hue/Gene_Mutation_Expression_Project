
from pathlib import Path
import pandas as pd
import re

# Locate the project folder
PROJECT_DIR = Path(__file__).resolve().parent

# CARD annotation file
CARD_FILE = PROJECT_DIR / "reference_data" / "aro_index.tsv"

# Load CARD annotations
card_data = pd.read_csv(CARD_FILE, sep="\t")


def get_card_annotation(subject_id):

    # Extract ARO ID from the BLAST subject ID
    match = re.search(r"ARO:\d+", subject_id)

    if not match:
        return None

    aro_id = match.group(0)

    # Find the matching CARD record
    result = card_data[
        card_data["ARO Accession"] == aro_id
    ]

    if result.empty:
        return None

    row = result.iloc[0]

    # Return useful annotation details
    return {
        "aro_id": row["ARO Accession"],
        "gene_name": row["ARO Name"],
        "amr_gene_family": row["AMR Gene Family"],
        "drug_class": row["Drug Class"],
        "resistance_mechanism": row["Resistance Mechanism"],
        "card_short_name": row["CARD Short Name"]
    }


print("CARD annotation service loaded successfully!")
