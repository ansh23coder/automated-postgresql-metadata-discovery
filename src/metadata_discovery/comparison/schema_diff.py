
"""
Schema comparison engine.

Compares two metadata snapshots and detects
added, removed and modified tables/columns.
"""


class SchemaDiff:

    def compare(self, old_metadata, new_metadata):

        changes = {
            "added_tables": [],
            "removed_tables": [],
            "added_columns": [],
            "removed_columns": [],
            "modified_columns": []
        }

        old_tables = self._flatten(old_metadata)
        new_tables = self._flatten(new_metadata)

        old_table_names = set(old_tables)
        new_table_names = set(new_tables)

        for table in new_table_names - old_table_names:
            changes["added_tables"].append(table)

        for table in old_table_names - new_table_names:
            changes["removed_tables"].append(table)

        common_tables = old_table_names & new_table_names

        for table in common_tables:

            old_columns = old_tables[table]
            new_columns = new_tables[table]

            old_names = set(old_columns)
            new_names = set(new_columns)

            for column in new_names - old_names:
                changes["added_columns"].append(
                    f"{table}.{column}"
                )

            for column in old_names - new_names:
                changes["removed_columns"].append(
                    f"{table}.{column}"
                )

            for column in old_names & new_names:

                old_definition = old_columns[column]
                new_definition = new_columns[column]

                if old_definition != new_definition:
                    changes["modified_columns"].append({
                        "table": table,
                        "column": column,
                        "before": old_definition,
                        "after": new_definition
                    })

        return changes

    @staticmethod
    def _flatten(metadata):

        result = {}

        for schema in metadata.get("schemas", []):

            schema_name = schema["schema_name"]

            for table in schema.get("tables", []):

                table_name = (
                    f"{schema_name}.{table['table']}"
                )

                columns = {}

                for column in table.get("columns", []):

                    column_name = column["column_name"]

                    columns[column_name] = {
                        "data_type": column["data_type"],
                        "udt_name": column["udt_name"],
                        "is_nullable": column["is_nullable"],
                        "character_maximum_length":
                            column["character_maximum_length"]
                    }

                result[table_name] = columns

        return result
