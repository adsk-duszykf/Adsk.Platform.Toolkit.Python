from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .with_query_get_response_errors import WithQueryGetResponse_errors
    from .with_query_get_response_state import WithQueryGetResponse_state
    from .with_query_get_response_stats import WithQueryGetResponse_stats
    from .with_query_get_response_type import WithQueryGetResponse_type

@dataclass
class WithQueryGetResponse(Parsable):
    # The current file versions used in this index.
    cur_version_urns: Optional[list[str]] = None
    # diff id.
    diff_id: Optional[str] = None
    # errors.
    errors: Optional[list[WithQueryGetResponse_errors]] = None
    # url for downloading the diff fields.
    fields_url: Optional[str] = None
    # url for downloading the diff manifest.
    manifest_url: Optional[str] = None
    # The previous file versions used in this index.
    prev_version_urns: Optional[list[str]] = None
    # project id.
    project_id: Optional[str] = None
    # url for downloading the diff properties.
    properties_url: Optional[str] = None
    # query id.
    query_id: Optional[str] = None
    # url for downloading the query result.
    query_results_url: Optional[str] = None
    # timestamp.
    retry_at: Optional[datetime.datetime] = None
    # unique url for this job status.
    self_url: Optional[str] = None
    # job status.Possible values: ``PROCESSING``, ``FINISHED``, ``FAILED``
    state: Optional[WithQueryGetResponse_state] = None
    # Some higher level diff index statistics.
    stats: Optional[WithQueryGetResponse_stats] = None
    # type.Possible values: ``DIFF``
    type: Optional[WithQueryGetResponse_type] = None
    # timestamp.
    updated_at: Optional[datetime.datetime] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WithQueryGetResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WithQueryGetResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WithQueryGetResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .with_query_get_response_errors import WithQueryGetResponse_errors
        from .with_query_get_response_state import WithQueryGetResponse_state
        from .with_query_get_response_stats import WithQueryGetResponse_stats
        from .with_query_get_response_type import WithQueryGetResponse_type

        from .with_query_get_response_errors import WithQueryGetResponse_errors
        from .with_query_get_response_state import WithQueryGetResponse_state
        from .with_query_get_response_stats import WithQueryGetResponse_stats
        from .with_query_get_response_type import WithQueryGetResponse_type

        fields: dict[str, Callable[[Any], None]] = {
            "curVersionUrns": lambda n : setattr(self, 'cur_version_urns', n.get_collection_of_primitive_values(str)),
            "diffId": lambda n : setattr(self, 'diff_id', n.get_str_value()),
            "errors": lambda n : setattr(self, 'errors', n.get_collection_of_object_values(WithQueryGetResponse_errors)),
            "fieldsUrl": lambda n : setattr(self, 'fields_url', n.get_str_value()),
            "manifestUrl": lambda n : setattr(self, 'manifest_url', n.get_str_value()),
            "prevVersionUrns": lambda n : setattr(self, 'prev_version_urns', n.get_collection_of_primitive_values(str)),
            "projectId": lambda n : setattr(self, 'project_id', n.get_str_value()),
            "propertiesUrl": lambda n : setattr(self, 'properties_url', n.get_str_value()),
            "queryId": lambda n : setattr(self, 'query_id', n.get_str_value()),
            "queryResultsUrl": lambda n : setattr(self, 'query_results_url', n.get_str_value()),
            "retryAt": lambda n : setattr(self, 'retry_at', n.get_datetime_value()),
            "selfUrl": lambda n : setattr(self, 'self_url', n.get_str_value()),
            "state": lambda n : setattr(self, 'state', n.get_enum_value(WithQueryGetResponse_state)),
            "stats": lambda n : setattr(self, 'stats', n.get_object_value(WithQueryGetResponse_stats)),
            "type": lambda n : setattr(self, 'type', n.get_enum_value(WithQueryGetResponse_type)),
            "updatedAt": lambda n : setattr(self, 'updated_at', n.get_datetime_value()),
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
        writer.write_collection_of_primitive_values("curVersionUrns", self.cur_version_urns)
        writer.write_str_value("diffId", self.diff_id)
        writer.write_collection_of_object_values("errors", self.errors)
        writer.write_str_value("fieldsUrl", self.fields_url)
        writer.write_str_value("manifestUrl", self.manifest_url)
        writer.write_collection_of_primitive_values("prevVersionUrns", self.prev_version_urns)
        writer.write_str_value("projectId", self.project_id)
        writer.write_str_value("propertiesUrl", self.properties_url)
        writer.write_str_value("queryId", self.query_id)
        writer.write_str_value("queryResultsUrl", self.query_results_url)
        writer.write_datetime_value("retryAt", self.retry_at)
        writer.write_str_value("selfUrl", self.self_url)
        writer.write_enum_value("state", self.state)
        writer.write_object_value("stats", self.stats)
        writer.write_enum_value("type", self.type)
        writer.write_datetime_value("updatedAt", self.updated_at)
    

