
from Bio.Align import PairwiseAligner


def compare_sequences(reference, query):
    """
    Compare reference and query DNA sequences
    and identify substitutions, insertions and deletions.
    """

    reference = reference.upper().replace(" ", "").replace("\n", "")
    query = query.upper().replace(" ", "").replace("\n", "")

    if not reference or not query:
        return {
            "success": False,
            "message": "Both sequences must contain DNA bases."
        }

    valid_bases = set("ATGCN")

    if not set(reference).issubset(valid_bases) or not set(query).issubset(valid_bases):
        return {
            "success": False,
            "message": "Invalid DNA sequence. Use A, T, G, C or N."
        }

    aligner = PairwiseAligner()
    aligner.mode = "global"
    aligner.match_score = 2
    aligner.mismatch_score = -1
    aligner.open_gap_score = -2
    aligner.extend_gap_score = -0.5

    alignment = aligner.align(reference, query)[0]

    mutations = []

    ref_blocks, query_blocks = alignment.aligned

    ref_pos = 0
    query_pos = 0

    for (ref_start, ref_end), (query_start, query_end) in zip(
        ref_blocks, query_blocks
    ):

        ref_gap = ref_start - ref_pos
        query_gap = query_start - query_pos

        if ref_gap and query_gap:
            mutations.append({
                "position": int(ref_pos + 1),
                "type": "complex_variation",
                "reference": reference[ref_pos:ref_start],
                "alternative": query[query_pos:query_start]
            })

        elif query_gap:
            mutations.append({
                "position": int(ref_pos + 1),
                "type": "insertion",
                "reference": "-",
                "alternative": query[query_pos:query_start]
            })

        elif ref_gap:
            mutations.append({
                "position": int(ref_pos + 1),
                "type": "deletion",
                "reference": reference[ref_pos:ref_start],
                "alternative": "-"
            })

        # Compare aligned nucleotide positions
        for i in range(ref_end - ref_start):

            ref_base = reference[ref_start + i]
            query_base = query[query_start + i]

            if ref_base != query_base:
                mutations.append({
                    "position": int(ref_start + i + 1),
                    "type": "substitution",
                    "reference": ref_base,
                    "alternative": query_base
                })

        ref_pos = ref_end
        query_pos = query_end

    # Check remaining sequence at the end
    ref_gap = len(reference) - ref_pos
    query_gap = len(query) - query_pos

    if query_gap:
        mutations.append({
            "position": int(ref_pos + 1),
            "type": "insertion",
            "reference": "-",
            "alternative": query[query_pos:]
        })

    if ref_gap:
        mutations.append({
            "position": int(ref_pos + 1),
            "type": "deletion",
            "reference": reference[ref_pos:],
            "alternative": "-"
        })

    return {
        "success": True,
        "total_variations": len(mutations),
        "variations": mutations
    }


def compare_aligned_sequences(reference_aligned, query_aligned):
    """
    Detect substitutions, insertions and deletions
    from two sequences already aligned by BLAST.
    """

    if len(reference_aligned) != len(query_aligned):
        return {
            "success": False,
            "message": "Aligned sequences must have equal lengths."
        }

    mutations = []
    ref_position = 0

    reference_aligned = reference_aligned.upper()
    query_aligned = query_aligned.upper()

    for ref_base, query_base in zip(
        reference_aligned,
        query_aligned
    ):

        # Update reference position
        if ref_base != "-":
            ref_position += 1

        # Ignore identical bases
        if ref_base == query_base:
            continue

        # Substitution
        if ref_base != "-" and query_base != "-":

            mutations.append({
                "position": int(ref_position),
                "type": "substitution",
                "reference": ref_base,
                "alternative": query_base
            })

        # Insertion
        elif ref_base == "-" and query_base != "-":

            mutations.append({
                "position": int(ref_position),
                "type": "insertion",
                "reference": "-",
                "alternative": query_base
            })

        # Deletion
        elif ref_base != "-" and query_base == "-":

            mutations.append({
                "position": int(ref_position),
                "type": "deletion",
                "reference": ref_base,
                "alternative": "-"
            })

    return {
        "success": True,
        "total_variations": len(mutations),
        "variations": mutations
    }
