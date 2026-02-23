from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .values.values_request_builder import ValuesRequestBuilder
    from .values_import.values_import_request_builder import ValuesImportRequestBuilder

class WithSegmentItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /cost/v1/containers/{containerId}/segments/{segmentId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithSegmentItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/cost/v1/containers/{containerId}/segments/{segmentId}", path_parameters)
    
    @property
    def values(self) -> ValuesRequestBuilder:
        """
        The values property
        """
        from .values.values_request_builder import ValuesRequestBuilder

        return ValuesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def values_import(self) -> ValuesImportRequestBuilder:
        """
        The valuesImport property
        """
        from .values_import.values_import_request_builder import ValuesImportRequestBuilder

        return ValuesImportRequestBuilder(self.request_adapter, self.path_parameters)
    

