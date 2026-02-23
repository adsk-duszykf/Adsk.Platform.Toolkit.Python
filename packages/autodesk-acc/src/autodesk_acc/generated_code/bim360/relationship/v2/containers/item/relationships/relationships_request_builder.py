from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID
from warnings import warn

if TYPE_CHECKING:
    from .item.with_relationship_item_request_builder import WithRelationshipItemRequestBuilder
    from .relationships_put_request_body import RelationshipsPutRequestBody
    from .relationships_put_response import RelationshipsPutResponse

class RelationshipsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /bim360/relationship/v2/containers/{containerId}/relationships
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new RelationshipsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/bim360/relationship/v2/containers/{containerId}/relationships", path_parameters)
    
    def by_relationship_id(self,relationship_id: UUID) -> WithRelationshipItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.bim360.relationship.v2.containers.item.relationships.item collection
        param relationship_id: The GUID that uniquely identifies the relationship.
        Returns: WithRelationshipItemRequestBuilder
        """
        if relationship_id is None:
            raise TypeError("relationship_id cannot be null.")
        from .item.with_relationship_item_request_builder import WithRelationshipItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["relationshipId"] = relationship_id
        return WithRelationshipItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def put(self,body: RelationshipsPutRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[RelationshipsPutResponse]:
        """
        Note that in order to create a relationship between two entities, the entities must already exist, and you must have permission to access both entities in the proposed relationship.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[RelationshipsPutResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_put_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .relationships_put_response import RelationshipsPutResponse

        return await self.request_adapter.send_async(request_info, RelationshipsPutResponse, None)
    
    def to_put_request_information(self,body: RelationshipsPutRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Note that in order to create a relationship between two entities, the entities must already exist, and you must have permission to access both entities in the proposed relationship.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.PUT, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> RelationshipsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: RelationshipsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return RelationshipsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class RelationshipsRequestBuilderPutRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

