
CREATE SCHEMA IF NOT EXISTS metadata;

-- One record for each metadata discovery run
CREATE TABLE IF NOT EXISTS metadata.discovery_runs (
    run_id BIGSERIAL PRIMARY KEY,
    source_name VARCHAR(100) NOT NULL,
    started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    completed_at TIMESTAMP,
    status VARCHAR(20) DEFAULT 'RUNNING',
    error_message TEXT
);

-- Discovered schemas
CREATE TABLE IF NOT EXISTS metadata.schemas (
    schema_id BIGSERIAL PRIMARY KEY,
    run_id BIGINT REFERENCES metadata.discovery_runs(run_id),
    schema_name VARCHAR(255) NOT NULL
);

-- Discovered tables
CREATE TABLE IF NOT EXISTS metadata.tables (
    table_id BIGSERIAL PRIMARY KEY,
    schema_id BIGINT REFERENCES metadata.schemas(schema_id),
    table_name VARCHAR(255) NOT NULL,
    table_type VARCHAR(50)
);

-- Discovered columns
CREATE TABLE IF NOT EXISTS metadata.columns (
    column_id BIGSERIAL PRIMARY KEY,
    table_id BIGINT REFERENCES metadata.tables(table_id),
    column_name VARCHAR(255) NOT NULL,
    ordinal_position INTEGER,
    data_type VARCHAR(100),
    udt_name VARCHAR(100),
    is_nullable BOOLEAN,
    max_length INTEGER,
    numeric_precision INTEGER,
    numeric_scale INTEGER,
    column_default TEXT,
    is_identity VARCHAR(10),
    is_generated VARCHAR(10)
);

-- Primary keys, foreign keys, unique and check constraints
CREATE TABLE IF NOT EXISTS metadata.constraints (
    constraint_id BIGSERIAL PRIMARY KEY,
    table_id BIGINT REFERENCES metadata.tables(table_id),
    constraint_name VARCHAR(255),
    constraint_type VARCHAR(50),
    column_name VARCHAR(255)
);

-- Index information
CREATE TABLE IF NOT EXISTS metadata.indexes (
    index_id BIGSERIAL PRIMARY KEY,
    table_id BIGINT REFERENCES metadata.tables(table_id),
    index_name VARCHAR(255),
    index_definition TEXT
);

-- Foreign-key relationships
CREATE TABLE IF NOT EXISTS metadata.relationships (
    relationship_id BIGSERIAL PRIMARY KEY,
    table_id BIGINT REFERENCES metadata.tables(table_id),
    constraint_name VARCHAR(255),
    source_column VARCHAR(255),
    target_schema VARCHAR(255),
    target_table VARCHAR(255),
    target_column VARCHAR(255)
);

CREATE INDEX IF NOT EXISTS idx_discovery_runs_source
ON metadata.discovery_runs(source_name);

CREATE INDEX IF NOT EXISTS idx_metadata_schemas_run
ON metadata.schemas(run_id);

CREATE INDEX IF NOT EXISTS idx_metadata_tables_schema
ON metadata.tables(schema_id);

CREATE INDEX IF NOT EXISTS idx_metadata_columns_table
ON metadata.columns(table_id);
