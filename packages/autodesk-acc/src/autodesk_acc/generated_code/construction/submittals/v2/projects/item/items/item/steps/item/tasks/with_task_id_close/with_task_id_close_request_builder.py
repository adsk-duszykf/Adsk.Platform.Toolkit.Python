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
from warnings import warn

if TYPE_CHECKING:
    from .with_task_id_close_post_request_body import WithTaskIdClosePostRequestBody
    from .with_task_id_close_post_response import WithTaskIdClosePostResponse

class WithTaskIdCloseRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/submittals/v2/projects/{projectId}/items/{itemId}/steps/{stepId}/tasks/{taskId}:close
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]], task_id: Optional[str] = None) -> None:
        """
        Instantiates a new WithTaskIdCloseRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        param task_id: The ID of the task. To get the task ID, call `GET tasks </en/docs/acc/v1/reference/http/submittals-tasks-GET/>`_.
        Returns: None
        """
        if isinstance(path_parameters, dict):
            path_parameters['taskId'] = task_id
        super().__init__(request_adapter, "{+baseurl}/construction/submittals/v2/projects/{projectId}/items/{itemId}/steps/{stepId}/tasks/{taskId}:close", path_parameters)
    
    async def post(self,body: WithTaskIdClosePostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[WithTaskIdClosePostResponse]:
        """
        The submittal item progresses to the ``Close and distribute`` state only after all review steps and required tasks are completed. Note that closing a task corresponds to adding a review in the UI.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[WithTaskIdClosePostResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .with_task_id_close_post_response import WithTaskIdClosePostResponse

        return await self.request_adapter.send_async(request_info, WithTaskIdClosePostResponse, None)
    
    def to_post_request_information(self,body: WithTaskIdClosePostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        The submittal item progresses to the ``Close and distribute`` state only after all review steps and required tasks are completed. Note that closing a task corresponds to adding a review in the UI.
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
    
    def with_url(self,raw_url: str) -> WithTaskIdCloseRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WithTaskIdCloseRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WithTaskIdCloseRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class WithTaskIdCloseRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

