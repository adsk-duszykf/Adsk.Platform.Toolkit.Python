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
    from .classification_systems_get_response import ClassificationSystemsGetResponse
    from .classification_systems_post_request_body import ClassificationSystemsPostRequestBody
    from .classification_systems_post_response import ClassificationSystemsPostResponse
    from .item.with_system_item_request_builder import WithSystemItemRequestBuilder

class ClassificationSystemsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/takeoff/v1/projects/{projectId}/classification-systems
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new ClassificationSystemsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/takeoff/v1/projects/{projectId}/classification-systems{?limit*,offset*}", path_parameters)
    
    def by_system_id(self,system_id: UUID) -> WithSystemItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.construction.takeoff.v1.projects.item.classificationSystems.item collection
        param system_id: The classification system ID.To find the ID, call `GET classification-systems </en/docs/acc/v1/reference/http/takeoff-projects-project_id-classification-systems-GET/>`_.
        Returns: WithSystemItemRequestBuilder
        """
        if system_id is None:
            raise TypeError("system_id cannot be null.")
        from .item.with_system_item_request_builder import WithSystemItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["systemId"] = system_id
        return WithSystemItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[ClassificationSystemsRequestBuilderGetQueryParameters]] = None) -> Optional[ClassificationSystemsGetResponse]:
        """
        Retrieves high-level details of the classification systems for a project.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[ClassificationSystemsGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .classification_systems_get_response import ClassificationSystemsGetResponse

        return await self.request_adapter.send_async(request_info, ClassificationSystemsGetResponse, None)
    
    async def post(self,body: ClassificationSystemsPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[ClassificationSystemsPostResponse]:
        """
        Creates a classification system for a project.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[ClassificationSystemsPostResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .classification_systems_post_response import ClassificationSystemsPostResponse

        return await self.request_adapter.send_async(request_info, ClassificationSystemsPostResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[ClassificationSystemsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Retrieves high-level details of the classification systems for a project.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: ClassificationSystemsPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Creates a classification system for a project.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> ClassificationSystemsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: ClassificationSystemsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return ClassificationSystemsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class ClassificationSystemsRequestBuilderGetQueryParameters():
        """
        Retrieves high-level details of the classification systems for a project.
        """
        # The maximum number of classification systems per page.Acceptable values: ``1-200``.Default value: ``200``.
        limit: Optional[int] = None

        # The classification system index from which the pagination starts. This is zero-based.
        offset: Optional[int] = None

    
    @dataclass
    class ClassificationSystemsRequestBuilderGetRequestConfiguration(RequestConfiguration[ClassificationSystemsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class ClassificationSystemsRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

