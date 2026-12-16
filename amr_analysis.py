
from fasta_handler import validate_fasta
from blast_service import run_blast
from annotation_service import get_card_annotation
from mutation_parser import compare_aligned_sequences

from database import SessionLocal
from crud import (
    get_or_create_reference,
    create_analysis,
    create_blast_hit
)


def analyze_sequence(fasta_text):

    # Step 1: Validate FASTA
    validation = validate_fasta(fasta_text)

    if not validation["valid"]:
        return {
            "success": False,
            "message": validation["message"]
        }

    db = SessionLocal()

    try:

        # Step 2: Run BLAST
        blast_hits = run_blast(fasta_text)

        # Step 3: Save sequence analysis
        analysis = create_analysis(
            db,
            validation["sequence_name"],
            validation["sequence"]
        )

        annotated_hits = []

        # Step 4: Process each BLAST hit
        for hit in blast_hits:

            # Get CARD annotation
            annotation = get_card_annotation(
                hit["subject_id"]
            )

            # Extract aligned sequences
            query_aligned = hit["query_sequence"]
            reference_aligned = hit["subject_sequence"]

            # Step 5: Detect mutations
            mutation_result = compare_aligned_sequences(
                reference_aligned,
                query_aligned
            )

            # Get or create reference in database
            reference = None

            if annotation:
                reference = get_or_create_reference(
                    db, annotation
                )

            # Step 6: Save BLAST hit
            create_blast_hit(
                db,
                analysis.id,
                reference.id if reference else None,
                hit
            )

            # Step 7: Collect complete results
            annotated_hits.append({

                # BLAST identification
                "query_id": hit["query_id"],
                "subject_id": hit["subject_id"],

                # BLAST statistics
                "identity": hit["identity"],
                "blast_identity": hit["identity"],
                "alignment_length": hit["alignment_length"],
                "mismatches": hit["mismatches"],
                "gap_openings": hit["gap_openings"],
                "query_coverage": hit["query_coverage"],
                "e_value": hit["e_value"],
                "bit_score": hit["bit_score"],

                # Sequence coordinates
                "query_start": hit["query_start"],
                "query_end": hit["query_end"],
                "subject_start": hit["subject_start"],
                "subject_end": hit["subject_end"],

                # Gene information
                "gene_name": (
                    annotation.get("gene_name")
                    if annotation else None
                ),

                "aro_id": (
                    annotation.get("aro_id")
                    if annotation else None
                ),

                # Aligned DNA sequences
                "reference_sequence": reference_aligned,
                "query_sequence": query_aligned,

                # CARD annotation
                "card_annotation": annotation,

                # Mutation results
                "mutation_analysis": mutation_result
            })

        # Step 8: Save database changes
        db.commit()

        # Step 9: Return final results
        return {
            "success": True,
            "analysis_id": analysis.id,
            "sequence_name": validation["sequence_name"],
            "sequence_length": validation["sequence_length"],
            "total_hits": len(annotated_hits),
            "results": annotated_hits,
            "database_status": "Saved successfully"
        }

    except Exception as error:

        db.rollback()

        return {
            "success": False,
            "message": str(error)
        }

    finally:
        db.close()


print("AMR analysis and database integration loaded successfully!")
