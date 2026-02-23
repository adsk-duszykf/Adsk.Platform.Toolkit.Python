from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .business_units_structure.business_units_structure_request_builder import Business_units_structureRequestBuilder
    from .companies.companies_request_builder import CompaniesRequestBuilder
    from .projects.projects_request_builder import ProjectsRequestBuilder
    from .users.users_request_builder import UsersRequestBuilder

class WithAccount_ItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /hq/v1/accounts/{account_id}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithAccount_ItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/hq/v1/accounts/{account_id}", path_parameters)
    
    @property
    def business_units_structure(self) -> Business_units_structureRequestBuilder:
        """
        The business_units_structure property
        """
        from .business_units_structure.business_units_structure_request_builder import Business_units_structureRequestBuilder

        return Business_units_structureRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def companies(self) -> CompaniesRequestBuilder:
        """
        The companies property
        """
        from .companies.companies_request_builder import CompaniesRequestBuilder

        return CompaniesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def projects(self) -> ProjectsRequestBuilder:
        """
        The projects property
        """
        from .projects.projects_request_builder import ProjectsRequestBuilder

        return ProjectsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def users(self) -> UsersRequestBuilder:
        """
        The users property
        """
        from .users.users_request_builder import UsersRequestBuilder

        return UsersRequestBuilder(self.request_adapter, self.path_parameters)
    

