from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .with_change_order_get_response_results_additional_collaborators import WithChangeOrderGetResponse_results_additionalCollaborators
    from .with_change_order_get_response_results_comments import WithChangeOrderGetResponse_results_comments
    from .with_change_order_get_response_results_cost_items import WithChangeOrderGetResponse_results_costItems
    from .with_change_order_get_response_results_properties import WithChangeOrderGetResponse_results_properties
    from .with_change_order_get_response_results_scope import WithChangeOrderGetResponse_results_scope
    from .with_change_order_get_response_results_split_number import WithChangeOrderGetResponse_results_splitNumber
    from .with_change_order_get_response_results_variable_markup_formula_items import WithChangeOrderGetResponse_results_variableMarkupFormulaItems

@dataclass
class WithChangeOrderGetResponse_results(Parsable):
    # The additional collaborator company and contacts.
    additional_collaborators: Optional[list[WithChangeOrderGetResponse_results_additionalCollaborators]] = None
    # Not relevant
    applied_at: Optional[str] = None
    # Not relevant
    applied_by: Optional[str] = None
    # The amount approved by the owner.
    approved: Optional[float] = None
    # The BIM360/ACC ID of the architecture firm.
    architect_company_id: Optional[str] = None
    # The unique ID (UUID) of the company in this account. Detailed company information can be retrieved using this UUID by calling `GET companies/:company_id <en/docs/bim360/v1/reference/http/companies-:company_id-GET/>`_ in the response.
    architect_company_uid: Optional[str] = None
    # The BIM360/ACC ID of the primary contact at the architecture firm.
    architect_contact_id: Optional[str] = None
    # The budget status of the PCO, RCO or OCO: Possible PCO statuses: [draft, open, submitted, accepted, approved, revising, executed, rejected, void]. Possible RCO statuses: [draft, open, submitted, revising, accepted, approved, executed, rejected]. Possible OCO statuses: [draft, open, inReview, submitted, revising, approved, executed, rejected]. Empty for an RFQ or SCO. The status of the change order should not be updated directly, but set by an action working on the change order.
    budget_status: Optional[str] = None
    # The ID of the person who lastly changed the change order, a project user managed by BIM 360 Admin.
    changed_by: Optional[str] = None
    # The list of comments associated with the change order.
    comments: Optional[list[WithChangeOrderGetResponse_results_comments]] = None
    # The amount committed to the supplier.
    committed: Optional[float] = None
    # The BIM360/ACC ID of the company. For RFQ & SCO it's the supplier company. For OCO and OCO it's the owner company. For PCO, when PCO acts as RFQ it's the supplier company, when PCO asts as RCO it's the owner company, otherwise it's empty.
    company_id: Optional[str] = None
    # The unique ID (UUID) of the company in this account. Detailed company information can be retrieved using this UUID by calling `GET companies/:company_id <en/docs/bim360/v1/reference/http/companies-:company_id-GET/>`_ in the response.
    company_uid: Optional[str] = None
    # Not relevant
    contact_id: Optional[str] = None
    # Not relevant
    contacts: Optional[list[str]] = None
    # The cost items in the change order.
    cost_items: Optional[list[WithChangeOrderGetResponse_results_costItems]] = None
    # The cost status of the PCO, RFQ, or SCO: Possible PCO statuses: [draft, open, pricing, proposed, accepted, approved, executed, revising, rejected, void]. Possible RFQ statuses: [draft, open, pricing, proposed, accepted, revising, rejected]. Possible SCO statuses: [draft, open, inReview, sent, executed]. Empty for an RCO or OCO. The status of the change order should not be updated directly, but set by an action working on the change order.
    cost_status: Optional[str] = None
    # The date and time that the item was created, in ISO 8601 format.
    created_at: Optional[datetime.datetime] = None
    # The ID of the change order’s creator, a project user managed by BIM 360 Admin.
    creator_id: Optional[str] = None
    # The detail description of the Change Order.Max length: 2048
    description: Optional[str] = None
    # Rough estimate of this change order without a quotation.
    estimated: Optional[float] = None
    # The identifier assigned to an item in its original external ERP system. Use this ID to track and look up data within the integrated system. Note that this value comes from the item's ID in the external system.Max length: 255
    external_id: Optional[str] = None
    # A message generated by the external ERP system that explains the sync status of the integration. For example, common values include ``success`` or ``fail`` to indicate the result of the integration operation.Max length: 255
    external_message: Optional[str] = None
    # The name of the external ERP system integrated with Cost Management. Use this name to identify and search for data within the integrated system.Max length: 255
    external_system: Optional[str] = None
    # Unique identifier of a change order, auto generated.
    id: Optional[UUID] = None
    # The state of the item during the integration with the external ERP system (such as SignNow). An item can be a ``budget``, ``contract``, ``main contract``, ``main contract item``, ``cost item``, ``expense``, ``expense item``, ``change order``, or ``schedule of value``. For more details, see `Integrate with External System </en/docs/acc/v1/tutorials/cost/integrate-with-external-system/>`_ tutorial.Possible values:``locked``: the item is currently locked within the ERP system, preventing modifications until unlocked. To unlock and modify the item, use the relevant PATCH endpoint to set ``integrationState`` to ``null``. For example, for a budget, call `PATCH budgets <en/docs/bim360/v1/reference/http/cost-budgets-budgetId-PATCH/>`_. For a contract, call `PATCH contracts <en/docs/bim360/v1/reference/http/cost-contracts-contractId-PATCH/>`_. For more details, see the `Help documentation <https://help.autodesk.com/view/BUILD/ENU/?guid=Integrated_and_Locked>`_.``integrated``: the item has been successfully added to the ERP system.``failed``: the item encountered an error during the integration process and was not successfully added to the ERP system. For example, if a user tries to integrate ``contracts`` from an ERP system and the updates fail, the ``integrationState`` can be set to ``failed``. Retry the sync process or analyze the issue if it continues to fail.``null``: The item has not been integrated with the ERP system. This is default value.For more information regarding integrations within the Cost Management system, see `Integrations in Cost Management <https://help.autodesk.com/view/BUILD/ENU/?guid=Cost_Integrations>`_.
    integration_state: Optional[str] = None
    # The date and time that the item's integration status was last changed.
    integration_state_changed_at: Optional[str] = None
    # The user who last changed the integration status. This is the ID of a user managed by the BIM 360/ACC Admin.
    integration_state_changed_by: Optional[str] = None
    # The date and time when the item was last synchronized with the external ERP system. This value is updated by the external system and is in ISO 8601 format.
    last_sync_time: Optional[datetime.datetime] = None
    # Not relevant
    markup_formula_id: Optional[str] = None
    # The name of the Change OrderMax length: 1024
    name: Optional[str] = None
    # The note to the change order. Tiptap formatted rich text (https://tiptap.dev/introduction/).
    note: Optional[str] = None
    # System-generated sequential number.Max length: 255
    number: Optional[str] = None
    # The ID of the change order’s owner, a project user managed by BIM 360 Admin.
    owner_id: Optional[str] = None
    # The custom attributes of the change order.
    properties: Optional[list[WithChangeOrderGetResponse_results_properties]] = None
    # The quoted cost of the change order.
    proposed: Optional[float] = None
    # The proposed revised completion date of the change order.
    proposed_revised_completion_date: Optional[str] = None
    # Not relevant
    quantity: Optional[float] = None
    # The schedule change of the change order.
    schedule_change: Optional[float] = None
    # The scope of the change order. Possible values: ``out``, ``in``, ``tbd`` , ``budgetOnly``, ``contingency``.
    scope: Optional[WithChangeOrderGetResponse_results_scope] = None
    # The scope of work of the change order. Tiptap formatted rich text (https://tiptap.dev/introduction/).
    scope_of_work: Optional[str] = None
    # The ID of the source of the RFQ, ususally the PCO ID.
    source_id: Optional[str] = None
    # The type of entity from which the change order is created (e.g., RFI, Issue).
    source_type: Optional[str] = None
    # Not relevant
    split_number: Optional[WithChangeOrderGetResponse_results_splitNumber] = None
    # The amount sent to the owner for approval.
    submitted: Optional[float] = None
    # The type of the change order. It is customizable by the project admin.
    type: Optional[str] = None
    # Not relevant
    unit: Optional[str] = None
    # The date and time that the item was last updated, in ISO 8601 format.
    updated_at: Optional[datetime.datetime] = None
    # The variables when apply markup formula.
    variable_markup_formula_items: Optional[list[WithChangeOrderGetResponse_results_variableMarkupFormulaItems]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WithChangeOrderGetResponse_results:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WithChangeOrderGetResponse_results
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WithChangeOrderGetResponse_results()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .with_change_order_get_response_results_additional_collaborators import WithChangeOrderGetResponse_results_additionalCollaborators
        from .with_change_order_get_response_results_comments import WithChangeOrderGetResponse_results_comments
        from .with_change_order_get_response_results_cost_items import WithChangeOrderGetResponse_results_costItems
        from .with_change_order_get_response_results_properties import WithChangeOrderGetResponse_results_properties
        from .with_change_order_get_response_results_scope import WithChangeOrderGetResponse_results_scope
        from .with_change_order_get_response_results_split_number import WithChangeOrderGetResponse_results_splitNumber
        from .with_change_order_get_response_results_variable_markup_formula_items import WithChangeOrderGetResponse_results_variableMarkupFormulaItems

        from .with_change_order_get_response_results_additional_collaborators import WithChangeOrderGetResponse_results_additionalCollaborators
        from .with_change_order_get_response_results_comments import WithChangeOrderGetResponse_results_comments
        from .with_change_order_get_response_results_cost_items import WithChangeOrderGetResponse_results_costItems
        from .with_change_order_get_response_results_properties import WithChangeOrderGetResponse_results_properties
        from .with_change_order_get_response_results_scope import WithChangeOrderGetResponse_results_scope
        from .with_change_order_get_response_results_split_number import WithChangeOrderGetResponse_results_splitNumber
        from .with_change_order_get_response_results_variable_markup_formula_items import WithChangeOrderGetResponse_results_variableMarkupFormulaItems

        fields: dict[str, Callable[[Any], None]] = {
            "additionalCollaborators": lambda n : setattr(self, 'additional_collaborators', n.get_collection_of_object_values(WithChangeOrderGetResponse_results_additionalCollaborators)),
            "appliedAt": lambda n : setattr(self, 'applied_at', n.get_str_value()),
            "appliedBy": lambda n : setattr(self, 'applied_by', n.get_str_value()),
            "approved": lambda n : setattr(self, 'approved', n.get_float_value()),
            "architectCompanyId": lambda n : setattr(self, 'architect_company_id', n.get_str_value()),
            "architectCompanyUid": lambda n : setattr(self, 'architect_company_uid', n.get_str_value()),
            "architectContactId": lambda n : setattr(self, 'architect_contact_id', n.get_str_value()),
            "budgetStatus": lambda n : setattr(self, 'budget_status', n.get_str_value()),
            "changedBy": lambda n : setattr(self, 'changed_by', n.get_str_value()),
            "comments": lambda n : setattr(self, 'comments', n.get_collection_of_object_values(WithChangeOrderGetResponse_results_comments)),
            "committed": lambda n : setattr(self, 'committed', n.get_float_value()),
            "companyId": lambda n : setattr(self, 'company_id', n.get_str_value()),
            "companyUid": lambda n : setattr(self, 'company_uid', n.get_str_value()),
            "contactId": lambda n : setattr(self, 'contact_id', n.get_str_value()),
            "contacts": lambda n : setattr(self, 'contacts', n.get_collection_of_primitive_values(str)),
            "costItems": lambda n : setattr(self, 'cost_items', n.get_collection_of_object_values(WithChangeOrderGetResponse_results_costItems)),
            "costStatus": lambda n : setattr(self, 'cost_status', n.get_str_value()),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "creatorId": lambda n : setattr(self, 'creator_id', n.get_str_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "estimated": lambda n : setattr(self, 'estimated', n.get_float_value()),
            "externalId": lambda n : setattr(self, 'external_id', n.get_str_value()),
            "externalMessage": lambda n : setattr(self, 'external_message', n.get_str_value()),
            "externalSystem": lambda n : setattr(self, 'external_system', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_uuid_value()),
            "integrationState": lambda n : setattr(self, 'integration_state', n.get_str_value()),
            "integrationStateChangedAt": lambda n : setattr(self, 'integration_state_changed_at', n.get_str_value()),
            "integrationStateChangedBy": lambda n : setattr(self, 'integration_state_changed_by', n.get_str_value()),
            "lastSyncTime": lambda n : setattr(self, 'last_sync_time', n.get_datetime_value()),
            "markupFormulaId": lambda n : setattr(self, 'markup_formula_id', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "note": lambda n : setattr(self, 'note', n.get_str_value()),
            "number": lambda n : setattr(self, 'number', n.get_str_value()),
            "ownerId": lambda n : setattr(self, 'owner_id', n.get_str_value()),
            "properties": lambda n : setattr(self, 'properties', n.get_collection_of_object_values(WithChangeOrderGetResponse_results_properties)),
            "proposed": lambda n : setattr(self, 'proposed', n.get_float_value()),
            "proposedRevisedCompletionDate": lambda n : setattr(self, 'proposed_revised_completion_date', n.get_str_value()),
            "quantity": lambda n : setattr(self, 'quantity', n.get_float_value()),
            "scheduleChange": lambda n : setattr(self, 'schedule_change', n.get_float_value()),
            "scope": lambda n : setattr(self, 'scope', n.get_enum_value(WithChangeOrderGetResponse_results_scope)),
            "scopeOfWork": lambda n : setattr(self, 'scope_of_work', n.get_str_value()),
            "sourceId": lambda n : setattr(self, 'source_id', n.get_str_value()),
            "sourceType": lambda n : setattr(self, 'source_type', n.get_str_value()),
            "splitNumber": lambda n : setattr(self, 'split_number', n.get_object_value(WithChangeOrderGetResponse_results_splitNumber)),
            "submitted": lambda n : setattr(self, 'submitted', n.get_float_value()),
            "type": lambda n : setattr(self, 'type', n.get_str_value()),
            "unit": lambda n : setattr(self, 'unit', n.get_str_value()),
            "updatedAt": lambda n : setattr(self, 'updated_at', n.get_datetime_value()),
            "variableMarkupFormulaItems": lambda n : setattr(self, 'variable_markup_formula_items', n.get_collection_of_object_values(WithChangeOrderGetResponse_results_variableMarkupFormulaItems)),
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
        writer.write_collection_of_object_values("additionalCollaborators", self.additional_collaborators)
        writer.write_str_value("appliedAt", self.applied_at)
        writer.write_str_value("appliedBy", self.applied_by)
        writer.write_float_value("approved", self.approved)
        writer.write_str_value("architectCompanyId", self.architect_company_id)
        writer.write_str_value("architectCompanyUid", self.architect_company_uid)
        writer.write_str_value("architectContactId", self.architect_contact_id)
        writer.write_str_value("budgetStatus", self.budget_status)
        writer.write_str_value("changedBy", self.changed_by)
        writer.write_collection_of_object_values("comments", self.comments)
        writer.write_float_value("committed", self.committed)
        writer.write_str_value("companyId", self.company_id)
        writer.write_str_value("companyUid", self.company_uid)
        writer.write_str_value("contactId", self.contact_id)
        writer.write_collection_of_primitive_values("contacts", self.contacts)
        writer.write_collection_of_object_values("costItems", self.cost_items)
        writer.write_str_value("costStatus", self.cost_status)
        writer.write_datetime_value("createdAt", self.created_at)
        writer.write_str_value("creatorId", self.creator_id)
        writer.write_str_value("description", self.description)
        writer.write_float_value("estimated", self.estimated)
        writer.write_str_value("externalId", self.external_id)
        writer.write_str_value("externalMessage", self.external_message)
        writer.write_str_value("externalSystem", self.external_system)
        writer.write_uuid_value("id", self.id)
        writer.write_str_value("integrationState", self.integration_state)
        writer.write_str_value("integrationStateChangedAt", self.integration_state_changed_at)
        writer.write_str_value("integrationStateChangedBy", self.integration_state_changed_by)
        writer.write_datetime_value("lastSyncTime", self.last_sync_time)
        writer.write_str_value("markupFormulaId", self.markup_formula_id)
        writer.write_str_value("name", self.name)
        writer.write_str_value("note", self.note)
        writer.write_str_value("number", self.number)
        writer.write_str_value("ownerId", self.owner_id)
        writer.write_collection_of_object_values("properties", self.properties)
        writer.write_float_value("proposed", self.proposed)
        writer.write_str_value("proposedRevisedCompletionDate", self.proposed_revised_completion_date)
        writer.write_float_value("quantity", self.quantity)
        writer.write_float_value("scheduleChange", self.schedule_change)
        writer.write_enum_value("scope", self.scope)
        writer.write_str_value("scopeOfWork", self.scope_of_work)
        writer.write_str_value("sourceId", self.source_id)
        writer.write_str_value("sourceType", self.source_type)
        writer.write_object_value("splitNumber", self.split_number)
        writer.write_float_value("submitted", self.submitted)
        writer.write_str_value("type", self.type)
        writer.write_str_value("unit", self.unit)
        writer.write_datetime_value("updatedAt", self.updated_at)
        writer.write_collection_of_object_values("variableMarkupFormulaItems", self.variable_markup_formula_items)
    

