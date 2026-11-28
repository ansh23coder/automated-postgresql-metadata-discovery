
from src.metadata_discovery.comparison.schema_diff import SchemaDiff


def test_detect_added_column():

    old_metadata = {
        "schemas": [{
            "schema_name": "sales",
            "tables": [{
                "table": "customers",
                "columns": [{
                    "column_name": "customer_id",
                    "data_type": "integer",
                    "udt_name": "int4",
                    "is_nullable": "NO",
                    "character_maximum_length": None
                }]
            }]
        }]
    }

    new_metadata = {
        "schemas": [{
            "schema_name": "sales",
            "tables": [{
                "table": "customers",
                "columns": [
                    {
                        "column_name": "customer_id",
                        "data_type": "integer",
                        "udt_name": "int4",
                        "is_nullable": "NO",
                        "character_maximum_length": None
                    },
                    {
                        "column_name": "loyalty_tier",
                        "data_type": "character varying",
                        "udt_name": "varchar",
                        "is_nullable": "YES",
                        "character_maximum_length": 20
                    }
                ]
            }]
        }]
    }

    diff = SchemaDiff().compare(old_metadata, new_metadata)

    assert "sales.customers.loyalty_tier" in diff["added_columns"]
    assert diff["removed_columns"] == []
    assert diff["modified_columns"] == []
