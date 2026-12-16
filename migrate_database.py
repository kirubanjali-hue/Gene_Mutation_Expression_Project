
import sqlite3

DATABASE = "amr_database.db"

# Connect to the existing database
connection = sqlite3.connect(DATABASE)
cursor = connection.cursor()

# Columns to add to existing tables
updates = {
    "amr_references": {
        "amr_gene_family": "TEXT",
        "drug_class": "TEXT",
        "card_short_name": "TEXT"
    },

    "analyses": {
        "sequence": "TEXT"
    },

    "blast_hits": {
        "subject_id": "TEXT",
        "alignment_length": "INTEGER",
        "mismatches": "INTEGER",
        "gap_openings": "INTEGER",
        "query_start": "INTEGER",
        "query_end": "INTEGER",
        "subject_start": "INTEGER",
        "subject_end": "INTEGER"
    }
}

# Add only columns that do not already exist
for table, columns in updates.items():

    cursor.execute(f"PRAGMA table_info({table})")
    existing_columns = {
        row[1] for row in cursor.fetchall()
    }

    for column, data_type in columns.items():

        if column not in existing_columns:
            cursor.execute(
                f"ALTER TABLE {table} "
                f"ADD COLUMN {column} {data_type}"
            )

            print(f"Added {column} to {table}")

        else:
            print(f"{column} already exists in {table}")

connection.commit()
connection.close()

print("\nDatabase migration completed successfully!")
