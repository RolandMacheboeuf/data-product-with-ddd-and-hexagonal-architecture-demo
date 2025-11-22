import pytest

from retail_data_product.domain.data_governance import (
    Table,
    Schema,
    SchemaField,
    DataType,
)


class TestTable:
    """Tests for Table aggregate"""

    def test_schema_invalid_primary_key_raises_error(self):
        """Test that invalid primary key raises error"""
        with pytest.raises(
            ValueError, match="Primary key field 'not_in_table' not found"
        ):
            Table(
                table_name="test_table",
                data_quality_rules_to_check=[],
                schema=Schema(
                    fields=(
                        SchemaField(name="id", data_type=DataType.INTEGER),
                        SchemaField(name="name", data_type=DataType.STRING),
                    ),
                ),
                primary_key=("not_in_table",),
            )
