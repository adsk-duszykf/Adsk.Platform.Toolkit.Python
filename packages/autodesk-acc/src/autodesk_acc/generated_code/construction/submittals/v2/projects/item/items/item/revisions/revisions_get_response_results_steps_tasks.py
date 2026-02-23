from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .revisions_get_response_results_steps_tasks_assigned_to_type import RevisionsGetResponse_results_steps_tasks_assignedToType

@dataclass
class RevisionsGetResponse_results_steps_tasks(Parsable):
    # The Autodesk ID or member group ID of the ``user``, ``company``, or ``role`` assigned to the task.
    assigned_to: Optional[str] = None
    # Specifies whether the task is assigned to a user, company, or role.Possible values: ``1`` (user), ``2`` (company), ``3`` (role).
    assigned_to_type: Optional[RevisionsGetResponse_results_steps_tasks_assignedToType] = None
    # The date and time when the task was completed, formatted as YYYY-MM-DDTHH:mm:ss.SSSSSSZ (ISO 8601) in UTC. For example, ``2018-02-15T12:09:24.198466Z``.
    completed_at: Optional[datetime.datetime] = None
    # The Autodesk ID of the user who completed the task.
    completed_by: Optional[str] = None
    # The date and time when the task was originally created, formatted as YYYY-MM-DDTHH:mm:ss.SSSSSSZ (ISO 8601) in UTC. For example, ``2018-02-15T12:09:24.198466Z``.
    created_at: Optional[datetime.datetime] = None
    # ``true``: the task is required to complete the step.``false``: (default) the task is not required to complete the step.
    is_required: Optional[bool] = None
    # The ID of the submittal item associated with the task.
    item_id: Optional[UUID] = None
    # The date and time when the response was added, formatted as YYYY-MM-DDTHH:mm:ss.SSSSSSZ (ISO 8601) in UTC. For example, ``2018-02-15T12:09:24.198466Z``.
    responded_at: Optional[datetime.datetime] = None
    # The Autodesk ID of the user that gave the response to the task.
    responded_by: Optional[str] = None
    # The body of the response comment, containing feedback or instructions related to the task.
    response_comment: Optional[str] = None
    # The ID of the response associated with the task, linking to the specific feedback or action taken.
    response_id: Optional[str] = None
    # The revision number of the submittal item.
    revision: Optional[int] = None
    # The date and time when the task started, formatted as YYYY-MM-DDTHH:mm:ss.SSSSSSZ (ISO 8601) in UTC. For example, ``2018-02-15T12:09:24.198466Z``.
    started_at: Optional[datetime.datetime] = None
    # The ID of the step associated with this task in this revision.
    step_id: Optional[UUID] = None
    # The unique identifier of the task within this step, specific to the submittal item's revision.
    task_id: Optional[UUID] = None
    # The date and time when the task was last updated, formatted as YYYY-MM-DDTHH:mm:ss.SSSSSSZ (ISO 8601) in UTC. For example, ``2018-02-15T12:09:24.198466Z``.
    updated_at: Optional[datetime.datetime] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> RevisionsGetResponse_results_steps_tasks:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: RevisionsGetResponse_results_steps_tasks
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return RevisionsGetResponse_results_steps_tasks()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .revisions_get_response_results_steps_tasks_assigned_to_type import RevisionsGetResponse_results_steps_tasks_assignedToType

        from .revisions_get_response_results_steps_tasks_assigned_to_type import RevisionsGetResponse_results_steps_tasks_assignedToType

        fields: dict[str, Callable[[Any], None]] = {
            "assignedTo": lambda n : setattr(self, 'assigned_to', n.get_str_value()),
            "assignedToType": lambda n : setattr(self, 'assigned_to_type', n.get_enum_value(RevisionsGetResponse_results_steps_tasks_assignedToType)),
            "completedAt": lambda n : setattr(self, 'completed_at', n.get_datetime_value()),
            "completedBy": lambda n : setattr(self, 'completed_by', n.get_str_value()),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "isRequired": lambda n : setattr(self, 'is_required', n.get_bool_value()),
            "itemId": lambda n : setattr(self, 'item_id', n.get_uuid_value()),
            "respondedAt": lambda n : setattr(self, 'responded_at', n.get_datetime_value()),
            "respondedBy": lambda n : setattr(self, 'responded_by', n.get_str_value()),
            "responseComment": lambda n : setattr(self, 'response_comment', n.get_str_value()),
            "responseId": lambda n : setattr(self, 'response_id', n.get_str_value()),
            "revision": lambda n : setattr(self, 'revision', n.get_int_value()),
            "startedAt": lambda n : setattr(self, 'started_at', n.get_datetime_value()),
            "stepId": lambda n : setattr(self, 'step_id', n.get_uuid_value()),
            "taskId": lambda n : setattr(self, 'task_id', n.get_uuid_value()),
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
        writer.write_str_value("assignedTo", self.assigned_to)
        writer.write_enum_value("assignedToType", self.assigned_to_type)
        writer.write_datetime_value("completedAt", self.completed_at)
        writer.write_str_value("completedBy", self.completed_by)
        writer.write_datetime_value("createdAt", self.created_at)
        writer.write_bool_value("isRequired", self.is_required)
        writer.write_uuid_value("itemId", self.item_id)
        writer.write_datetime_value("respondedAt", self.responded_at)
        writer.write_str_value("respondedBy", self.responded_by)
        writer.write_str_value("responseComment", self.response_comment)
        writer.write_str_value("responseId", self.response_id)
        writer.write_int_value("revision", self.revision)
        writer.write_datetime_value("startedAt", self.started_at)
        writer.write_uuid_value("stepId", self.step_id)
        writer.write_uuid_value("taskId", self.task_id)
        writer.write_datetime_value("updatedAt", self.updated_at)
    

