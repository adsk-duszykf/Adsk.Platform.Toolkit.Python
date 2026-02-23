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
    from .review_sheets_get_response import ReviewSheetsGetResponse
    from .review_sheets_patch_request_body import ReviewSheetsPatchRequestBody
    from .review_sheets_patch_response import ReviewSheetsPatchResponse

class ReviewSheetsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/sheets/v1/projects/{projectId}/uploads/{uploadId}/review-sheets
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new ReviewSheetsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/sheets/v1/projects/{projectId}/uploads/{uploadId}/review-sheets{?limit*,offset*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[ReviewSheetsRequestBuilderGetQueryParameters]] = None) -> Optional[ReviewSheetsGetResponse]:
        """
        It enables you to review the sheets that you uploaded before publishing them. For more details, see the `Upload Sheets </en/docs/acc/v1/tutorials/upload-sheets/>`_ tutorial.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[ReviewSheetsGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .review_sheets_get_response import ReviewSheetsGetResponse

        return await self.request_adapter.send_async(request_info, ReviewSheetsGetResponse, None)
    
    async def patch(self,body: ReviewSheetsPatchRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[ReviewSheetsPatchResponse]:
        """
        Updates review sheets.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[ReviewSheetsPatchResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_patch_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .review_sheets_patch_response import ReviewSheetsPatchResponse

        return await self.request_adapter.send_async(request_info, ReviewSheetsPatchResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[ReviewSheetsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        It enables you to review the sheets that you uploaded before publishing them. For more details, see the `Upload Sheets </en/docs/acc/v1/tutorials/upload-sheets/>`_ tutorial.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_patch_request_information(self,body: ReviewSheetsPatchRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Updates review sheets.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.PATCH, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> ReviewSheetsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: ReviewSheetsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return ReviewSheetsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class ReviewSheetsRequestBuilderGetQueryParameters():
        """
        It enables you to review the sheets that you uploaded before publishing them. For more details, see the `Upload Sheets </en/docs/acc/v1/tutorials/upload-sheets/>`_ tutorial.
        """
        # The number of results to return in the response.
        limit: Optional[int] = None

        # The starting point for the results, specified by item number. The default value is ``0``. For example, use ``offset=3`` to start the results from the third item.
        offset: Optional[int] = None

    
    @dataclass
    class ReviewSheetsRequestBuilderGetRequestConfiguration(RequestConfiguration[ReviewSheetsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class ReviewSheetsRequestBuilderPatchRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

