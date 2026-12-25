from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Status(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    STATUS_UNSPECIFIED: _ClassVar[Status]
    STATUS_INSTALLED: _ClassVar[Status]
STATUS_UNSPECIFIED: Status
STATUS_INSTALLED: Status

class Plans(_message.Message):
    __slots__ = ("name", "pricing")
    NAME_FIELD_NUMBER: _ClassVar[int]
    PRICING_FIELD_NUMBER: _ClassVar[int]
    name: str
    pricing: float
    def __init__(self, name: _Optional[str] = ..., pricing: _Optional[float] = ...) -> None: ...

class Marketplace(_message.Message):
    __slots__ = ("id", "fields", "status", "code", "name", "description", "category", "icon", "landingPage", "uri", "depedencies", "plans")
    ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    LANDINGPAGE_FIELD_NUMBER: _ClassVar[int]
    URI_FIELD_NUMBER: _ClassVar[int]
    DEPEDENCIES_FIELD_NUMBER: _ClassVar[int]
    PLANS_FIELD_NUMBER: _ClassVar[int]
    id: str
    fields: _metadata_pb2.BasicFields
    status: Status
    code: str
    name: str
    description: str
    category: str
    icon: str
    landingPage: str
    uri: str
    depedencies: _containers.RepeatedScalarFieldContainer[str]
    plans: _containers.RepeatedCompositeFieldContainer[Plans]
    def __init__(self, id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., status: _Optional[_Union[Status, str]] = ..., code: _Optional[str] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., category: _Optional[str] = ..., icon: _Optional[str] = ..., landingPage: _Optional[str] = ..., uri: _Optional[str] = ..., depedencies: _Optional[_Iterable[str]] = ..., plans: _Optional[_Iterable[_Union[Plans, _Mapping]]] = ...) -> None: ...

class CreateMarketplaceRequest(_message.Message):
    __slots__ = ("marketplace",)
    MARKETPLACE_FIELD_NUMBER: _ClassVar[int]
    marketplace: Marketplace
    def __init__(self, marketplace: _Optional[_Union[Marketplace, _Mapping]] = ...) -> None: ...

class CreateMarketplaceResponse(_message.Message):
    __slots__ = ("marketplace",)
    MARKETPLACE_FIELD_NUMBER: _ClassVar[int]
    marketplace: Marketplace
    def __init__(self, marketplace: _Optional[_Union[Marketplace, _Mapping]] = ...) -> None: ...

class UpdateMarketplaceRequest(_message.Message):
    __slots__ = ("id", "marketplace", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    MARKETPLACE_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    marketplace: Marketplace
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., marketplace: _Optional[_Union[Marketplace, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateMarketplaceResponse(_message.Message):
    __slots__ = ("marketplace",)
    MARKETPLACE_FIELD_NUMBER: _ClassVar[int]
    marketplace: Marketplace
    def __init__(self, marketplace: _Optional[_Union[Marketplace, _Mapping]] = ...) -> None: ...

class DeleteMarketplaceRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteMarketplaceResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListMarketplaceRequest(_message.Message):
    __slots__ = ("ids", "status", "category", "Code", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    status: Status
    category: str
    Code: str
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., status: _Optional[_Union[Status, str]] = ..., category: _Optional[str] = ..., Code: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListMarketplaceResponse(_message.Message):
    __slots__ = ("MarketplaceList",)
    MARKETPLACELIST_FIELD_NUMBER: _ClassVar[int]
    MarketplaceList: _containers.RepeatedCompositeFieldContainer[Marketplace]
    def __init__(self, MarketplaceList: _Optional[_Iterable[_Union[Marketplace, _Mapping]]] = ...) -> None: ...

class GetMarketplaceRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetMarketplaceResponse(_message.Message):
    __slots__ = ("id", "marketplace", "status", "mensagem")
    ID_FIELD_NUMBER: _ClassVar[int]
    MARKETPLACE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    MENSAGEM_FIELD_NUMBER: _ClassVar[int]
    id: str
    marketplace: Marketplace
    status: str
    mensagem: str
    def __init__(self, id: _Optional[str] = ..., marketplace: _Optional[_Union[Marketplace, _Mapping]] = ..., status: _Optional[str] = ..., mensagem: _Optional[str] = ...) -> None: ...

class InstallMarketplaceRequest(_message.Message):
    __slots__ = ("code",)
    CODE_FIELD_NUMBER: _ClassVar[int]
    code: str
    def __init__(self, code: _Optional[str] = ...) -> None: ...

class InstallMarketplaceResponse(_message.Message):
    __slots__ = ("app",)
    APP_FIELD_NUMBER: _ClassVar[int]
    app: Marketplace
    def __init__(self, app: _Optional[_Union[Marketplace, _Mapping]] = ...) -> None: ...
