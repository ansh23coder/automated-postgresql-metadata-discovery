
"""
PostgreSQL Metadata Discovery Engine.

Extracts schemas, tables, columns, constraints,
indexes and foreign-key relationships.
"""


class PostgreSQLMetadataExtractor:

    def __init__(self, connection):
        self.connection = connection

    def _execute_query(self, query, params=None):
        """Execute SQL and return results as dictionaries."""

        with self.connection.cursor() as cursor:
            cursor.execute(query, params or ())
            columns = [col.name for col in cursor.description]
            rows = cursor.fetchall()

            return [
                dict(zip(columns, row))
                for row in rows
            ]

    def get_schemas(self):
        """Discover user-defined database schemas."""

        query = """
            SELECT schema_name
            FROM information_schema.schemata
            WHERE schema_name NOT IN (
                'information_schema',
                'pg_catalog'
            )
            ORDER BY schema_name;
        """

        return self._execute_query(query)

    def get_tables(self, schema_name):
        """Discover tables and views inside a schema."""

        query = """
            SELECT
                table_schema,
                table_name,
                table_type
            FROM information_schema.tables
            WHERE table_schema = %s
            ORDER BY table_name;
        """

        return self._execute_query(query, (schema_name,))

    def get_columns(self, schema_name, table_name):
        """Discover column-level metadata."""

        query = """
            SELECT
                column_name,
                ordinal_position,
                data_type,
                udt_name,
                character_maximum_length,
                numeric_precision,
                numeric_scale,
                is_nullable,
                column_default,
                is_identity,
                is_generated
            FROM information_schema.columns
            WHERE table_schema = %s
              AND table_name = %s
            ORDER BY ordinal_position;
        """

        return self._execute_query(
            query, (schema_name, table_name)
        )

    def get_constraints(self, schema_name, table_name):
        """Discover primary, foreign, unique and check constraints."""

        query = """
            SELECT
                tc.constraint_name,
                tc.constraint_type,
                kcu.column_name
            FROM information_schema.table_constraints tc
            LEFT JOIN information_schema.key_column_usage kcu
              ON tc.constraint_catalog = kcu.constraint_catalog
             AND tc.constraint_schema = kcu.constraint_schema
             AND tc.constraint_name = kcu.constraint_name
             AND tc.table_schema = kcu.table_schema
             AND tc.table_name = kcu.table_name
            WHERE tc.table_schema = %s
              AND tc.table_name = %s
            ORDER BY tc.constraint_name, kcu.ordinal_position;
        """

        return self._execute_query(
            query, (schema_name, table_name)
        )

    def get_indexes(self, schema_name, table_name):
        """Discover indexes associated with a table."""

        query = """
            SELECT
                indexname,
                indexdef
            FROM pg_indexes
            WHERE schemaname = %s
              AND tablename = %s
            ORDER BY indexname;
        """

        return self._execute_query(
            query, (schema_name, table_name)
        )

    def get_relationships(self, schema_name, table_name):
        """Discover foreign-key relationships."""

        query = """
            SELECT
                tc.constraint_name,
                kcu.column_name AS source_column,
                ccu.table_schema AS target_schema,
                ccu.table_name AS target_table,
                ccu.column_name AS target_column
            FROM information_schema.table_constraints tc
            JOIN information_schema.key_column_usage kcu
              ON tc.constraint_catalog = kcu.constraint_catalog
             AND tc.constraint_schema = kcu.constraint_schema
             AND tc.constraint_name = kcu.constraint_name
             AND tc.table_schema = kcu.table_schema
             AND tc.table_name = kcu.table_name
            JOIN information_schema.constraint_column_usage ccu
              ON tc.constraint_catalog = ccu.constraint_catalog
             AND tc.constraint_schema = ccu.constraint_schema
             AND tc.constraint_name = ccu.constraint_name
            WHERE tc.constraint_type = 'FOREIGN KEY'
              AND tc.table_schema = %s
              AND tc.table_name = %s;
        """

        return self._execute_query(
            query, (schema_name, table_name)
        )

    def discover_table(self, schema_name, table_name):
        """Collect all metadata for a single table."""

        return {
            "schema": schema_name,
            "table": table_name,
            "columns": self.get_columns(schema_name, table_name),
            "constraints": self.get_constraints(schema_name, table_name),
            "indexes": self.get_indexes(schema_name, table_name),
            "relationships": self.get_relationships(
                schema_name, table_name
            )
        }

    def discover_database(self):
        """Discover metadata across all user-defined schemas."""

        database_metadata = {
            "schemas": []
        }

        for schema in self.get_schemas():
            schema_name = schema["schema_name"]

            schema_metadata = {
                "schema_name": schema_name,
                "tables": []
            }

            for table in self.get_tables(schema_name):
                table_name = table["table_name"]

                table_metadata = self.discover_table(
                    schema_name, table_name
                )

                table_metadata["table_type"] = table["table_type"]

                schema_metadata["tables"].append(
                    table_metadata
                )

            database_metadata["schemas"].append(
                schema_metadata
            )

        return database_metadata
