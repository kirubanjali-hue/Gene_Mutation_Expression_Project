
from models import AMRReference, Analysis, BLASTHit


# 1. Save or retrieve a CARD reference
def get_or_create_reference(db, annotation):

    aro_id = annotation["aro_id"]

    reference = db.query(AMRReference).filter(
        AMRReference.aro_id == aro_id
    ).first()

    if reference:
        return reference

    reference = AMRReference(
        card_id=annotation["card_short_name"],
        aro_id=aro_id,
        gene_name=annotation["gene_name"],
        amr_gene_family=annotation["amr_gene_family"],
        drug_class=annotation["drug_class"],
        resistance_mechanism=annotation["resistance_mechanism"],
        card_short_name=annotation["card_short_name"]
    )

    db.add(reference)
    db.flush()

    return reference


# 2. Save a new sequence analysis
def create_analysis(db, sequence_name, sequence):

    analysis = Analysis(
        sequence_name=sequence_name,
        sequence_length=len(sequence),
        sequence=sequence,
        status="Completed"
    )

    db.add(analysis)
    db.flush()

    return analysis


# 3. Save a BLAST hit
def create_blast_hit(db, analysis_id, reference_id, hit):

    blast_hit = BLASTHit(
        analysis_id=analysis_id,
        reference_id=reference_id,
        subject_id=hit["subject_id"],
        percent_identity=hit["identity"],
        query_coverage=hit["query_coverage"],
        alignment_length=hit["alignment_length"],
        mismatches=hit["mismatches"],
        gap_openings=hit["gap_openings"],
        query_start=hit["query_start"],
        query_end=hit["query_end"],
        subject_start=hit["subject_start"],
        subject_end=hit["subject_end"],
        e_value=hit["e_value"],
        bit_score=hit["bit_score"]
    )

    db.add(blast_hit)

    return blast_hit


# 4. Retrieve an analysis using its ID
def get_analysis_by_id(db, analysis_id):

    analysis = db.query(Analysis).filter(
        Analysis.id == analysis_id
    ).first()

    if not analysis:
        return None

    hits = db.query(BLASTHit).filter(
        BLASTHit.analysis_id == analysis_id
    ).all()

    results = []

    for hit in hits:

        reference = db.query(AMRReference).filter(
            AMRReference.id == hit.reference_id
        ).first() if hit.reference_id else None

        results.append({
            "subject_id": hit.subject_id,
            "identity": hit.percent_identity,
            "query_coverage": hit.query_coverage,
            "alignment_length": hit.alignment_length,
            "mismatches": hit.mismatches,
            "gap_openings": hit.gap_openings,
            "query_start": hit.query_start,
            "query_end": hit.query_end,
            "subject_start": hit.subject_start,
            "subject_end": hit.subject_end,
            "e_value": hit.e_value,
            "bit_score": hit.bit_score,

            "card_annotation": {
                "aro_id": reference.aro_id,
                "gene_name": reference.gene_name,
                "amr_gene_family": reference.amr_gene_family,
                "drug_class": reference.drug_class,
                "resistance_mechanism": reference.resistance_mechanism,
                "card_short_name": reference.card_short_name
            } if reference else None
        })

    return {
        "analysis_id": analysis.id,
        "sequence_name": analysis.sequence_name,
        "sequence_length": analysis.sequence_length,
        "status": analysis.status,
        "total_hits": len(results),
        "results": results
    }


print("CRUD operations loaded successfully!")
