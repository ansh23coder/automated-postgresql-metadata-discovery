
class MappingValidator:
    """Validates source-to-target metadata mappings."""

    def validate(self, source_metadata, target_metadata, mappings):
        results = []

        for mapping in mappings:
            source_table = mapping.get("source_table")
            target_table = mapping.get("target_table")
            source_column = mapping.get("source_column")
            target_column = mapping.get("target_column")

            source_columns = self._get_columns(
                source_metadata, source_table
            )
            target_columns = self._get_columns(
                target_metadata, target_table
            )

            if source_columns is None:
                results.append({
                    "status": "FAILED",
                    "message": f"Source table not found: {source_table}"
                })
                continue

            if target_columns is None:
                results.append({
                    "status": "FAILED",
                    "message": f"Target table not found: {target_table}"
                })
                continue

            source_info = source_columns.get(source_column)
            target_info = target_columns.get(target_column)

            if source_info is None:
                results.append({
                    "status": "FAILED",
                    "message": f"Source column not found: {source_column}"
                })
                continue

            if target_info is None:
                results.append({
                    "status": "FAILED",
                    "message": f"Target column not found: {target_column}"
                })
                continue

            source_type = source_info.get("data_type")
            target_type = target_info.get("data_type")

            if source_type != target_type:
                results.append({
                    "status": "WARNING",
                    "message": (
                        f"Data type mismatch: {source_type} "
                        f"-> {target_type}"
                    )
                })
            else:
                results.append({
                    "status": "PASSED",
                    "message": (
                        f"{source_table}.{source_column} -> "
                        f"{target_table}.{target_column}"
                    )
                })

        return results

    @staticmethod
    def _get_columns(metadata, table_name):
        """Find a table's columns using schema.table as its identifier."""

        if "." not in table_name:
            return None

        schema_name, name = table_name.split(".", 1)
        schema = metadata.get(schema_name)

        if schema is None:
            return None

        table = schema.get(name)

        if table is None:
            return None

        columns = table.get("columns", [])

        return {
            column["column_name"]: column
            for column in columns
        }
