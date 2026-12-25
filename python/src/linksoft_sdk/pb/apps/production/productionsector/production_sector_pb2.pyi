from google.api import annotations_pb2 as _annotations_pb2
from google.api import resource_pb2 as _resource_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CreateRequest(_message.Message):
    __slots__ = ("production_sector",)
    PRODUCTION_SECTOR_FIELD_NUMBER: _ClassVar[int]
    production_sector: ProductionSector
    def __init__(self, production_sector: _Optional[_Union[ProductionSector, _Mapping]] = ...) -> None: ...

class CreateResponse(_message.Message):
    __slots__ = ("production_sector",)
    PRODUCTION_SECTOR_FIELD_NUMBER: _ClassVar[int]
    production_sector: ProductionSector
    def __init__(self, production_sector: _Optional[_Union[ProductionSector, _Mapping]] = ...) -> None: ...

class UpdateRequest(_message.Message):
    __slots__ = ("id", "production_sector", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCTION_SECTOR_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    production_sector: ProductionSector
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., production_sector: _Optional[_Union[ProductionSector, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateResponse(_message.Message):
    __slots__ = ("production_sector",)
    PRODUCTION_SECTOR_FIELD_NUMBER: _ClassVar[int]
    production_sector: ProductionSector
    def __init__(self, production_sector: _Optional[_Union[ProductionSector, _Mapping]] = ...) -> None: ...

class DeleteRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListRequest(_message.Message):
    __slots__ = ("ids", "only_active", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    ONLY_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    only_active: bool
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., only_active: _Optional[bool] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListResponse(_message.Message):
    __slots__ = ("production_sector_list",)
    PRODUCTION_SECTOR_LIST_FIELD_NUMBER: _ClassVar[int]
    production_sector_list: _containers.RepeatedCompositeFieldContainer[ProductionSector]
    def __init__(self, production_sector_list: _Optional[_Iterable[_Union[ProductionSector, _Mapping]]] = ...) -> None: ...

class GetRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetResponse(_message.Message):
    __slots__ = ("production_sector",)
    PRODUCTION_SECTOR_FIELD_NUMBER: _ClassVar[int]
    production_sector: ProductionSector
    def __init__(self, production_sector: _Optional[_Union[ProductionSector, _Mapping]] = ...) -> None: ...

class ProductionSector(_message.Message):
    __slots__ = ("id", "fields", "name", "description", "daily_capacity", "weekdays", "active", "category_ids", "category_names")
    ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    DAILY_CAPACITY_FIELD_NUMBER: _ClassVar[int]
    WEEKDAYS_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_IDS_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_NAMES_FIELD_NUMBER: _ClassVar[int]
    id: str
    fields: _metadata_pb2.BasicFields
    name: str
    description: str
    daily_capacity: float
    weekdays: _containers.RepeatedScalarFieldContainer[int]
    active: bool
    category_ids: _containers.RepeatedScalarFieldContainer[str]
    category_names: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., daily_capacity: _Optional[float] = ..., weekdays: _Optional[_Iterable[int]] = ..., active: _Optional[bool] = ..., category_ids: _Optional[_Iterable[str]] = ..., category_names: _Optional[_Iterable[str]] = ...) -> None: ...
