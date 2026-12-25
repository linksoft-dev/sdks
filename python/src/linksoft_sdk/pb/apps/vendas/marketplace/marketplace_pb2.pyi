import datetime

from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from linksoft_sdk.pb.apps.report import report_pb2 as _report_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ListingStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LISTING_STATUS_UNSPECIFIED: _ClassVar[ListingStatus]
    DRAFT: _ClassVar[ListingStatus]
    PUBLISHED: _ClassVar[ListingStatus]
    PAUSED: _ClassVar[ListingStatus]
    ERROR: _ClassVar[ListingStatus]
    CLOSED: _ClassVar[ListingStatus]

class ChannelState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CHANNEL_STATE_UNSPECIFIED: _ClassVar[ChannelState]
    CHANNEL_STATE_AVAILABLE: _ClassVar[ChannelState]
    CHANNEL_STATE_PLANNED: _ClassVar[ChannelState]
LISTING_STATUS_UNSPECIFIED: ListingStatus
DRAFT: ListingStatus
PUBLISHED: ListingStatus
PAUSED: ListingStatus
ERROR: ListingStatus
CLOSED: ListingStatus
CHANNEL_STATE_UNSPECIFIED: ChannelState
CHANNEL_STATE_AVAILABLE: ChannelState
CHANNEL_STATE_PLANNED: ChannelState

class Listing(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "fields", "channel", "integration_id", "integration_name", "produto_id", "produto_nome", "sku", "external_id", "permalink", "status", "published_price", "published_quantity", "last_sync_at", "last_error", "channel_status_detail", "title", "description", "category_id", "listing_type_id", "condition", "warranty", "length_cm", "width_cm", "height_cm", "weight_kg", "attributes", "free_shipping", "variation_external_ids")
    class AttributesEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    class VariationExternalIdsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_NAME_FIELD_NUMBER: _ClassVar[int]
    PRODUTO_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUTO_NOME_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    EXTERNAL_ID_FIELD_NUMBER: _ClassVar[int]
    PERMALINK_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PUBLISHED_PRICE_FIELD_NUMBER: _ClassVar[int]
    PUBLISHED_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    LAST_SYNC_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_ERROR_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_STATUS_DETAIL_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_ID_FIELD_NUMBER: _ClassVar[int]
    LISTING_TYPE_ID_FIELD_NUMBER: _ClassVar[int]
    CONDITION_FIELD_NUMBER: _ClassVar[int]
    WARRANTY_FIELD_NUMBER: _ClassVar[int]
    LENGTH_CM_FIELD_NUMBER: _ClassVar[int]
    WIDTH_CM_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_CM_FIELD_NUMBER: _ClassVar[int]
    WEIGHT_KG_FIELD_NUMBER: _ClassVar[int]
    ATTRIBUTES_FIELD_NUMBER: _ClassVar[int]
    FREE_SHIPPING_FIELD_NUMBER: _ClassVar[int]
    VARIATION_EXTERNAL_IDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    fields: _metadata_pb2.BasicFields
    channel: str
    integration_id: str
    integration_name: str
    produto_id: str
    produto_nome: str
    sku: str
    external_id: str
    permalink: str
    status: ListingStatus
    published_price: float
    published_quantity: float
    last_sync_at: _timestamp_pb2.Timestamp
    last_error: str
    channel_status_detail: str
    title: str
    description: str
    category_id: str
    listing_type_id: str
    condition: str
    warranty: str
    length_cm: float
    width_cm: float
    height_cm: float
    weight_kg: float
    attributes: _containers.ScalarMap[str, str]
    free_shipping: bool
    variation_external_ids: _containers.ScalarMap[str, str]
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., channel: _Optional[str] = ..., integration_id: _Optional[str] = ..., integration_name: _Optional[str] = ..., produto_id: _Optional[str] = ..., produto_nome: _Optional[str] = ..., sku: _Optional[str] = ..., external_id: _Optional[str] = ..., permalink: _Optional[str] = ..., status: _Optional[_Union[ListingStatus, str]] = ..., published_price: _Optional[float] = ..., published_quantity: _Optional[float] = ..., last_sync_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., last_error: _Optional[str] = ..., channel_status_detail: _Optional[str] = ..., title: _Optional[str] = ..., description: _Optional[str] = ..., category_id: _Optional[str] = ..., listing_type_id: _Optional[str] = ..., condition: _Optional[str] = ..., warranty: _Optional[str] = ..., length_cm: _Optional[float] = ..., width_cm: _Optional[float] = ..., height_cm: _Optional[float] = ..., weight_kg: _Optional[float] = ..., attributes: _Optional[_Mapping[str, str]] = ..., free_shipping: _Optional[bool] = ..., variation_external_ids: _Optional[_Mapping[str, str]] = ...) -> None: ...

class CreateRequest(_message.Message):
    __slots__ = ("listing",)
    LISTING_FIELD_NUMBER: _ClassVar[int]
    listing: Listing
    def __init__(self, listing: _Optional[_Union[Listing, _Mapping]] = ...) -> None: ...

class CreateResponse(_message.Message):
    __slots__ = ("listing",)
    LISTING_FIELD_NUMBER: _ClassVar[int]
    listing: Listing
    def __init__(self, listing: _Optional[_Union[Listing, _Mapping]] = ...) -> None: ...

class UpdateRequest(_message.Message):
    __slots__ = ("id", "listing", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    LISTING_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    listing: Listing
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., listing: _Optional[_Union[Listing, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateResponse(_message.Message):
    __slots__ = ("listing",)
    LISTING_FIELD_NUMBER: _ClassVar[int]
    listing: Listing
    def __init__(self, listing: _Optional[_Union[Listing, _Mapping]] = ...) -> None: ...

class DeleteRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetResponse(_message.Message):
    __slots__ = ("listing",)
    LISTING_FIELD_NUMBER: _ClassVar[int]
    listing: Listing
    def __init__(self, listing: _Optional[_Union[Listing, _Mapping]] = ...) -> None: ...

class ListRequest(_message.Message):
    __slots__ = ("ids", "produto_ids", "channel", "status", "page_size", "page_token", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    PRODUTO_IDS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    produto_ids: _containers.RepeatedScalarFieldContainer[str]
    channel: str
    status: ListingStatus
    page_size: int
    page_token: str
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., produto_ids: _Optional[_Iterable[str]] = ..., channel: _Optional[str] = ..., status: _Optional[_Union[ListingStatus, str]] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListResponse(_message.Message):
    __slots__ = ("listingList", "next_page_token")
    LISTINGLIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    listingList: _containers.RepeatedCompositeFieldContainer[Listing]
    next_page_token: str
    def __init__(self, listingList: _Optional[_Iterable[_Union[Listing, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class PublishRequest(_message.Message):
    __slots__ = ("ids",)
    IDS_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, ids: _Optional[_Iterable[str]] = ...) -> None: ...

class PublishResponse(_message.Message):
    __slots__ = ("published", "failed", "errors")
    PUBLISHED_FIELD_NUMBER: _ClassVar[int]
    FAILED_FIELD_NUMBER: _ClassVar[int]
    ERRORS_FIELD_NUMBER: _ClassVar[int]
    published: int
    failed: int
    errors: _containers.RepeatedCompositeFieldContainer[ListingError]
    def __init__(self, published: _Optional[int] = ..., failed: _Optional[int] = ..., errors: _Optional[_Iterable[_Union[ListingError, _Mapping]]] = ...) -> None: ...

class ListingError(_message.Message):
    __slots__ = ("listing_id", "produto_nome", "message")
    LISTING_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUTO_NOME_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    listing_id: str
    produto_nome: str
    message: str
    def __init__(self, listing_id: _Optional[str] = ..., produto_nome: _Optional[str] = ..., message: _Optional[str] = ...) -> None: ...

class SyncStockRequest(_message.Message):
    __slots__ = ("ids",)
    IDS_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, ids: _Optional[_Iterable[str]] = ...) -> None: ...

class SyncStockResponse(_message.Message):
    __slots__ = ("synced", "failed", "errors")
    SYNCED_FIELD_NUMBER: _ClassVar[int]
    FAILED_FIELD_NUMBER: _ClassVar[int]
    ERRORS_FIELD_NUMBER: _ClassVar[int]
    synced: int
    failed: int
    errors: _containers.RepeatedCompositeFieldContainer[ListingError]
    def __init__(self, synced: _Optional[int] = ..., failed: _Optional[int] = ..., errors: _Optional[_Iterable[_Union[ListingError, _Mapping]]] = ...) -> None: ...

class PullOrdersRequest(_message.Message):
    __slots__ = ("channel", "days_back")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    DAYS_BACK_FIELD_NUMBER: _ClassVar[int]
    channel: str
    days_back: int
    def __init__(self, channel: _Optional[str] = ..., days_back: _Optional[int] = ...) -> None: ...

class PullOrdersResponse(_message.Message):
    __slots__ = ("imported", "skipped", "failed", "errors")
    IMPORTED_FIELD_NUMBER: _ClassVar[int]
    SKIPPED_FIELD_NUMBER: _ClassVar[int]
    FAILED_FIELD_NUMBER: _ClassVar[int]
    ERRORS_FIELD_NUMBER: _ClassVar[int]
    imported: int
    skipped: int
    failed: int
    errors: _containers.RepeatedCompositeFieldContainer[PullOrderError]
    def __init__(self, imported: _Optional[int] = ..., skipped: _Optional[int] = ..., failed: _Optional[int] = ..., errors: _Optional[_Iterable[_Union[PullOrderError, _Mapping]]] = ...) -> None: ...

class PullOrderError(_message.Message):
    __slots__ = ("channel", "external_order_id", "message")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    EXTERNAL_ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    channel: str
    external_order_id: str
    message: str
    def __init__(self, channel: _Optional[str] = ..., external_order_id: _Optional[str] = ..., message: _Optional[str] = ...) -> None: ...

class SuggestCategoryRequest(_message.Message):
    __slots__ = ("channel", "query", "integration_id")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    QUERY_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    channel: str
    query: str
    integration_id: str
    def __init__(self, channel: _Optional[str] = ..., query: _Optional[str] = ..., integration_id: _Optional[str] = ...) -> None: ...

class SuggestCategoryResponse(_message.Message):
    __slots__ = ("category_id", "category_name", "options")
    CATEGORY_ID_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_NAME_FIELD_NUMBER: _ClassVar[int]
    OPTIONS_FIELD_NUMBER: _ClassVar[int]
    category_id: str
    category_name: str
    options: _containers.RepeatedCompositeFieldContainer[CategoryOption]
    def __init__(self, category_id: _Optional[str] = ..., category_name: _Optional[str] = ..., options: _Optional[_Iterable[_Union[CategoryOption, _Mapping]]] = ...) -> None: ...

class CategoryOption(_message.Message):
    __slots__ = ("id", "name", "path")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    path: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., path: _Optional[str] = ...) -> None: ...

class CreateTestUserRequest(_message.Message):
    __slots__ = ("channel", "integration_id")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    channel: str
    integration_id: str
    def __init__(self, channel: _Optional[str] = ..., integration_id: _Optional[str] = ...) -> None: ...

class CreateTestUserResponse(_message.Message):
    __slots__ = ("id", "nickname", "password", "email")
    ID_FIELD_NUMBER: _ClassVar[int]
    NICKNAME_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    id: str
    nickname: str
    password: str
    email: str
    def __init__(self, id: _Optional[str] = ..., nickname: _Optional[str] = ..., password: _Optional[str] = ..., email: _Optional[str] = ...) -> None: ...

class ListCategoryAttributesRequest(_message.Message):
    __slots__ = ("channel", "category_id", "integration_id")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_ID_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    channel: str
    category_id: str
    integration_id: str
    def __init__(self, channel: _Optional[str] = ..., category_id: _Optional[str] = ..., integration_id: _Optional[str] = ...) -> None: ...

class ListCategoryAttributesResponse(_message.Message):
    __slots__ = ("attributes",)
    ATTRIBUTES_FIELD_NUMBER: _ClassVar[int]
    attributes: _containers.RepeatedCompositeFieldContainer[CategoryAttribute]
    def __init__(self, attributes: _Optional[_Iterable[_Union[CategoryAttribute, _Mapping]]] = ...) -> None: ...

class CategoryAttribute(_message.Message):
    __slots__ = ("id", "name", "required", "hint", "values", "value_type", "allowed_units", "default_unit")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_FIELD_NUMBER: _ClassVar[int]
    HINT_FIELD_NUMBER: _ClassVar[int]
    VALUES_FIELD_NUMBER: _ClassVar[int]
    VALUE_TYPE_FIELD_NUMBER: _ClassVar[int]
    ALLOWED_UNITS_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_UNIT_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    required: bool
    hint: str
    values: _containers.RepeatedScalarFieldContainer[str]
    value_type: str
    allowed_units: _containers.RepeatedScalarFieldContainer[str]
    default_unit: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., required: _Optional[bool] = ..., hint: _Optional[str] = ..., values: _Optional[_Iterable[str]] = ..., value_type: _Optional[str] = ..., allowed_units: _Optional[_Iterable[str]] = ..., default_unit: _Optional[str] = ...) -> None: ...

class BrowseCategoriesRequest(_message.Message):
    __slots__ = ("channel", "integration_id", "parent_id")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    PARENT_ID_FIELD_NUMBER: _ClassVar[int]
    channel: str
    integration_id: str
    parent_id: str
    def __init__(self, channel: _Optional[str] = ..., integration_id: _Optional[str] = ..., parent_id: _Optional[str] = ...) -> None: ...

class BrowseCategoriesResponse(_message.Message):
    __slots__ = ("path", "children")
    PATH_FIELD_NUMBER: _ClassVar[int]
    CHILDREN_FIELD_NUMBER: _ClassVar[int]
    path: _containers.RepeatedCompositeFieldContainer[CategoryNode]
    children: _containers.RepeatedCompositeFieldContainer[CategoryNode]
    def __init__(self, path: _Optional[_Iterable[_Union[CategoryNode, _Mapping]]] = ..., children: _Optional[_Iterable[_Union[CategoryNode, _Mapping]]] = ...) -> None: ...

class CategoryNode(_message.Message):
    __slots__ = ("id", "name", "leaf", "listing_allowed")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    LEAF_FIELD_NUMBER: _ClassVar[int]
    LISTING_ALLOWED_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    leaf: bool
    listing_allowed: bool
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., leaf: _Optional[bool] = ..., listing_allowed: _Optional[bool] = ...) -> None: ...

class ReportRequest(_message.Message):
    __slots__ = ("report_type", "list_request")
    REPORT_TYPE_FIELD_NUMBER: _ClassVar[int]
    LIST_REQUEST_FIELD_NUMBER: _ClassVar[int]
    report_type: str
    list_request: ListRequest
    def __init__(self, report_type: _Optional[str] = ..., list_request: _Optional[_Union[ListRequest, _Mapping]] = ...) -> None: ...

class ReportResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _report_pb2.Response
    def __init__(self, response: _Optional[_Union[_report_pb2.Response, _Mapping]] = ...) -> None: ...

class ListChannelsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListChannelsResponse(_message.Message):
    __slots__ = ("channels",)
    CHANNELS_FIELD_NUMBER: _ClassVar[int]
    channels: _containers.RepeatedCompositeFieldContainer[ChannelInfo]
    def __init__(self, channels: _Optional[_Iterable[_Union[ChannelInfo, _Mapping]]] = ...) -> None: ...

class ChannelConnection(_message.Message):
    __slots__ = ("id", "name")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class ChannelInfo(_message.Message):
    __slots__ = ("service", "name", "state", "note", "capabilities", "connections", "presentation")
    SERVICE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    CONNECTIONS_FIELD_NUMBER: _ClassVar[int]
    PRESENTATION_FIELD_NUMBER: _ClassVar[int]
    service: str
    name: str
    state: ChannelState
    note: str
    capabilities: ChannelCapabilities
    connections: _containers.RepeatedCompositeFieldContainer[ChannelConnection]
    presentation: ChannelPresentation
    def __init__(self, service: _Optional[str] = ..., name: _Optional[str] = ..., state: _Optional[_Union[ChannelState, str]] = ..., note: _Optional[str] = ..., capabilities: _Optional[_Union[ChannelCapabilities, _Mapping]] = ..., connections: _Optional[_Iterable[_Union[ChannelConnection, _Mapping]]] = ..., presentation: _Optional[_Union[ChannelPresentation, _Mapping]] = ...) -> None: ...

class ListingType(_message.Message):
    __slots__ = ("id", "name")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class ChannelPresentation(_message.Message):
    __slots__ = ("category_label", "category_hint", "external_id_hint", "package_hint", "listing_type_hint", "listing_types")
    CATEGORY_LABEL_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_HINT_FIELD_NUMBER: _ClassVar[int]
    EXTERNAL_ID_HINT_FIELD_NUMBER: _ClassVar[int]
    PACKAGE_HINT_FIELD_NUMBER: _ClassVar[int]
    LISTING_TYPE_HINT_FIELD_NUMBER: _ClassVar[int]
    LISTING_TYPES_FIELD_NUMBER: _ClassVar[int]
    category_label: str
    category_hint: str
    external_id_hint: str
    package_hint: str
    listing_type_hint: str
    listing_types: _containers.RepeatedCompositeFieldContainer[ListingType]
    def __init__(self, category_label: _Optional[str] = ..., category_hint: _Optional[str] = ..., external_id_hint: _Optional[str] = ..., package_hint: _Optional[str] = ..., listing_type_hint: _Optional[str] = ..., listing_types: _Optional[_Iterable[_Union[ListingType, _Mapping]]] = ...) -> None: ...

class ChannelCapabilities(_message.Message):
    __slots__ = ("create_listing", "update_listing", "price_stock", "close_listing", "variations", "suggest_category", "browse_categories", "category_attributes", "import_orders", "webhook", "test_user", "read_listing")
    CREATE_LISTING_FIELD_NUMBER: _ClassVar[int]
    UPDATE_LISTING_FIELD_NUMBER: _ClassVar[int]
    PRICE_STOCK_FIELD_NUMBER: _ClassVar[int]
    CLOSE_LISTING_FIELD_NUMBER: _ClassVar[int]
    VARIATIONS_FIELD_NUMBER: _ClassVar[int]
    SUGGEST_CATEGORY_FIELD_NUMBER: _ClassVar[int]
    BROWSE_CATEGORIES_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_ATTRIBUTES_FIELD_NUMBER: _ClassVar[int]
    IMPORT_ORDERS_FIELD_NUMBER: _ClassVar[int]
    WEBHOOK_FIELD_NUMBER: _ClassVar[int]
    TEST_USER_FIELD_NUMBER: _ClassVar[int]
    READ_LISTING_FIELD_NUMBER: _ClassVar[int]
    create_listing: bool
    update_listing: bool
    price_stock: bool
    close_listing: bool
    variations: bool
    suggest_category: bool
    browse_categories: bool
    category_attributes: bool
    import_orders: bool
    webhook: bool
    test_user: bool
    read_listing: bool
    def __init__(self, create_listing: _Optional[bool] = ..., update_listing: _Optional[bool] = ..., price_stock: _Optional[bool] = ..., close_listing: _Optional[bool] = ..., variations: _Optional[bool] = ..., suggest_category: _Optional[bool] = ..., browse_categories: _Optional[bool] = ..., category_attributes: _Optional[bool] = ..., import_orders: _Optional[bool] = ..., webhook: _Optional[bool] = ..., test_user: _Optional[bool] = ..., read_listing: _Optional[bool] = ...) -> None: ...
