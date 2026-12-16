
from sqlalchemy import Column, Integer, String, Float, ForeignKey, Text
from database import Base


# Table 1: CARD reference information
class AMRReference(Base):
    __tablename__ = "amr_references"

    id = Column(Integer, primary_key=True, index=True)
    card_id = Column(String, unique=True, index=True)
    aro_id = Column(String, unique=True, index=True)
    gene_name = Column(String)
    amr_gene_family = Column(String)
    drug_class = Column(String)
    resistance_mechanism = Column(String)
    card_short_name = Column(String)
    antibiotic = Column(String)


# Table 2: FASTA analysis information
class Analysis(Base):
    __tablename__ = "analyses"

    id = Column(Integer, primary_key=True, index=True)
    sequence_name = Column(String)
    sequence_length = Column(Integer)
    sequence = Column(Text)
    status = Column(String)


# Table 3: BLAST matching results
class BLASTHit(Base):
    __tablename__ = "blast_hits"

    id = Column(Integer, primary_key=True, index=True)

    analysis_id = Column(
        Integer,
        ForeignKey("analyses.id")
    )

    reference_id = Column(
        Integer,
        ForeignKey("amr_references.id")
    )

    subject_id = Column(String)
    percent_identity = Column(Float)
    query_coverage = Column(Float)
    alignment_length = Column(Integer)
    mismatches = Column(Integer)
    gap_openings = Column(Integer)
    query_start = Column(Integer)
    query_end = Column(Integer)
    subject_start = Column(Integer)
    subject_end = Column(Integer)
    e_value = Column(Float)
    bit_score = Column(Float)


print("Updated AMR database models loaded successfully!")
