
from annotation_service import get_card_annotation

# Our previous BLAST test subject ID
subject_id = "gb|GQ343019.1|+|132-1023|ARO:3002999|CblA-1"

# Retrieve CARD annotation
result = get_card_annotation(subject_id)

print("\nCARD ANNOTATION RESULTS")

if result:
    for key, value in result.items():
        print(f"{key}: {value}")
else:
    print("No CARD annotation found.")
