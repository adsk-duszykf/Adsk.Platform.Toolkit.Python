from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .diffs_batch_status_post_request_body_diffs_columns import DiffsBatchStatusPostRequestBody_diffs_columns
    from .diffs_batch_status_post_request_body_diffs_query import DiffsBatchStatusPostRequestBody_diffs_query

@dataclass
class DiffsBatchStatusPostRequestBody_diffs(Parsable):
    # `SQL AST for describing columns/projections </en/docs/acc/v1/tutorials/model-properties/query-ref/>`_
    columns: Optional[DiffsBatchStatusPostRequestBody_diffs_columns] = None
    # file version urn.
    cur_version_urn: Optional[str] = None
    # file version urn.
    prev_version_urn: Optional[str] = None
    # `SQL AST for binary expression/filter </en/docs/acc/v1/tutorials/model-properties/query-ref/>`_
    query: Optional[DiffsBatchStatusPostRequestBody_diffs_query] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> DiffsBatchStatusPostRequestBody_diffs:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: DiffsBatchStatusPostRequestBody_diffs
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return DiffsBatchStatusPostRequestBody_diffs()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .diffs_batch_status_post_request_body_diffs_columns import DiffsBatchStatusPostRequestBody_diffs_columns
        from .diffs_batch_status_post_request_body_diffs_query import DiffsBatchStatusPostRequestBody_diffs_query

        from .diffs_batch_status_post_request_body_diffs_columns import DiffsBatchStatusPostRequestBody_diffs_columns
        from .diffs_batch_status_post_request_body_diffs_query import DiffsBatchStatusPostRequestBody_diffs_query

        fields: dict[str, Callable[[Any], None]] = {
            "columns": lambda n : setattr(self, 'columns', n.get_object_value(DiffsBatchStatusPostRequestBody_diffs_columns)),
            "curVersionUrn": lambda n : setattr(self, 'cur_version_urn', n.get_str_value()),
            "prevVersionUrn": lambda n : setattr(self, 'prev_version_urn', n.get_str_value()),
            "query": lambda n : setattr(self, 'query', n.get_object_value(DiffsBatchStatusPostRequestBody_diffs_query)),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_object_value("columns", self.columns)
        writer.write_str_value("curVersionUrn", self.cur_version_urn)
        writer.write_str_value("prevVersionUrn", self.prev_version_urn)
        writer.write_object_value("query", self.query)
    

