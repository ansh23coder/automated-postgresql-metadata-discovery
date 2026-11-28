
from src.metadata_discovery.validation.mapping_validator import (
    MappingValidator
)


def test_valid_mapping():
    source = {
        "sales": {
            "customers": {
                "columns": [
                    {"column_name": "customer_id", "data_type": "integer"}
                ]
            }
        }
    }

    target = {
        "warehouse": {
            "dim_customers": {
                "columns": [
                    {"column_name": "customer_id", "data_type": "integer"}
                ]
            }
        }
    }

    mappings = [{
        "source_table": "sales.customers",
        "source_column": "customer_id",
        "target_table": "warehouse.dim_customers",
        "target_column": "customer_id"
    }]

    results = MappingValidator().validate(source, target, mappings)

    assert results[0]["status"] == "PASSED"


def test_missing_source_column():
    source = {
        "sales": {
            "customers": {"columns": []}
        }
    }

    target = {
        "warehouse": {
            "dim_customers": {
                "columns": [
                    {"column_name": "customer_id", "data_type": "integer"}
                ]
            }
        }
    }

    mappings = [{
        "source_table": "sales.customers",
        "source_column": "missing_id",
        "target_table": "warehouse.dim_customers",
        "target_column": "customer_id"
    }]

    results = MappingValidator().validate(source, target, mappings)

    assert results[0]["status"] == "FAILED"


def test_data_type_mismatch():
    source = {
        "sales": {
            "customers": {
                "columns": [
                    {"column_name": "customer_id", "data_type": "integer"}
                ]
            }
        }
    }

    target = {
        "warehouse": {
            "dim_customers": {
                "columns": [
                    {"column_name": "customer_id", "data_type": "bigint"}
                ]
            }
        }
    }

    mappings = [{
        "source_table": "sales.customers",
        "source_column": "customer_id",
        "target_table": "warehouse.dim_customers",
        "target_column": "customer_id"
    }]

    results = MappingValidator().validate(source, target, mappings)

    assert results[0]["status"] == "WARNING"
