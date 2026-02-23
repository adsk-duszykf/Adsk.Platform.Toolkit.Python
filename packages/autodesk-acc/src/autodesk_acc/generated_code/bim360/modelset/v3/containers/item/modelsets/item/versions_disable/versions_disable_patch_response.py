from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .versions_disable_patch_response_job import VersionsDisablePatchResponse_job
    from .versions_disable_patch_response_status import VersionsDisablePatchResponse_status

@dataclass
class VersionsDisablePatchResponse(Parsable):
    # If this job tracks the creation of model set inspection issues, the IDs of the created issues.
    created_issue_ids: Optional[list[str]] = None
    # A job.
    job: Optional[VersionsDisablePatchResponse_job] = None
    # The GUID that uniquely identifies the job.
    job_id: Optional[UUID] = None
    # The GUID that uniquely identifies the model set associated with the job.
    model_set_id: Optional[UUID] = None
    # The resource associated with the job.
    resource: Optional[str] = None
    # The current job status. Possible values: ``Failed``, ``Running``, ``Succeeded``, ``Archived``.
    status: Optional[VersionsDisablePatchResponse_status] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> VersionsDisablePatchResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: VersionsDisablePatchResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return VersionsDisablePatchResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .versions_disable_patch_response_job import VersionsDisablePatchResponse_job
        from .versions_disable_patch_response_status import VersionsDisablePatchResponse_status

        from .versions_disable_patch_response_job import VersionsDisablePatchResponse_job
        from .versions_disable_patch_response_status import VersionsDisablePatchResponse_status

        fields: dict[str, Callable[[Any], None]] = {
            "createdIssueIds": lambda n : setattr(self, 'created_issue_ids', n.get_collection_of_primitive_values(str)),
            "job": lambda n : setattr(self, 'job', n.get_object_value(VersionsDisablePatchResponse_job)),
            "jobId": lambda n : setattr(self, 'job_id', n.get_uuid_value()),
            "modelSetId": lambda n : setattr(self, 'model_set_id', n.get_uuid_value()),
            "resource": lambda n : setattr(self, 'resource', n.get_str_value()),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(VersionsDisablePatchResponse_status)),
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
        writer.write_collection_of_primitive_values("createdIssueIds", self.created_issue_ids)
        writer.write_object_value("job", self.job)
        writer.write_uuid_value("jobId", self.job_id)
        writer.write_uuid_value("modelSetId", self.model_set_id)
        writer.write_str_value("resource", self.resource)
        writer.write_enum_value("status", self.status)
    

