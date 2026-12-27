import datetime

from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.api import resource_pb2 as _resource_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.apps.agenda.common import common_pb2 as _common_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Resource(_message.Message):
    __slots__ = ("id", "createdAt", "updatedAt", "userId", "userName", "fields", "name", "description", "type", "color", "active", "availability", "simultaneousCapacity", "scheduleId", "scheduleName", "personId", "personName", "bookableOnPortal", "exceptions", "books_by_shift", "google_integration_id", "google_calendar_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATEDAT_FIELD_NUMBER: _ClassVar[int]
    UPDATEDAT_FIELD_NUMBER: _ClassVar[int]
    USERID_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    AVAILABILITY_FIELD_NUMBER: _ClassVar[int]
    SIMULTANEOUSCAPACITY_FIELD_NUMBER: _ClassVar[int]
    SCHEDULEID_FIELD_NUMBER: _ClassVar[int]
    SCHEDULENAME_FIELD_NUMBER: _ClassVar[int]
    PERSONID_FIELD_NUMBER: _ClassVar[int]
    PERSONNAME_FIELD_NUMBER: _ClassVar[int]
    BOOKABLEONPORTAL_FIELD_NUMBER: _ClassVar[int]
    EXCEPTIONS_FIELD_NUMBER: _ClassVar[int]
    BOOKS_BY_SHIFT_FIELD_NUMBER: _ClassVar[int]
    GOOGLE_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    GOOGLE_CALENDAR_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    createdAt: _timestamp_pb2.Timestamp
    updatedAt: _timestamp_pb2.Timestamp
    userId: str
    userName: str
    fields: _metadata_pb2.BasicFields
    name: str
    description: str
    type: _common_pb2.ResourceType
    color: str
    active: bool
    availability: _containers.RepeatedCompositeFieldContainer[_common_pb2.AvailabilityRule]
    simultaneousCapacity: int
    scheduleId: str
    scheduleName: str
    personId: str
    personName: str
    bookableOnPortal: bool
    exceptions: _containers.RepeatedCompositeFieldContainer[_common_pb2.AvailabilityException]
    books_by_shift: bool
    google_integration_id: str
    google_calendar_id: str
    def __init__(self, id: _Optional[str] = ..., createdAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updatedAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., userId: _Optional[str] = ..., userName: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., type: _Optional[_Union[_common_pb2.ResourceType, str]] = ..., color: _Optional[str] = ..., active: _Optional[bool] = ..., availability: _Optional[_Iterable[_Union[_common_pb2.AvailabilityRule, _Mapping]]] = ..., simultaneousCapacity: _Optional[int] = ..., scheduleId: _Optional[str] = ..., scheduleName: _Optional[str] = ..., personId: _Optional[str] = ..., personName: _Optional[str] = ..., bookableOnPortal: _Optional[bool] = ..., exceptions: _Optional[_Iterable[_Union[_common_pb2.AvailabilityException, _Mapping]]] = ..., books_by_shift: _Optional[bool] = ..., google_integration_id: _Optional[str] = ..., google_calendar_id: _Optional[str] = ...) -> None: ...

class CreateResourceRequest(_message.Message):
    __slots__ = ("resource",)
    RESOURCE_FIELD_NUMBER: _ClassVar[int]
    resource: Resource
    def __init__(self, resource: _Optional[_Union[Resource, _Mapping]] = ...) -> None: ...

class CreateResourceResponse(_message.Message):
    __slots__ = ("resource",)
    RESOURCE_FIELD_NUMBER: _ClassVar[int]
    resource: Resource
    def __init__(self, resource: _Optional[_Union[Resource, _Mapping]] = ...) -> None: ...

class UpdateResourceRequest(_message.Message):
    __slots__ = ("id", "resource", "updateMask")
    ID_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_FIELD_NUMBER: _ClassVar[int]
    UPDATEMASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    resource: Resource
    updateMask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., resource: _Optional[_Union[Resource, _Mapping]] = ..., updateMask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateResourceResponse(_message.Message):
    __slots__ = ("resource",)
    RESOURCE_FIELD_NUMBER: _ClassVar[int]
    resource: Resource
    def __init__(self, resource: _Optional[_Union[Resource, _Mapping]] = ...) -> None: ...

class DeleteResourceRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteResourceResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetResourceRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetResourceResponse(_message.Message):
    __slots__ = ("resource",)
    RESOURCE_FIELD_NUMBER: _ClassVar[int]
    resource: Resource
    def __init__(self, resource: _Optional[_Union[Resource, _Mapping]] = ...) -> None: ...

class ListResourceRequest(_message.Message):
    __slots__ = ("ids", "name", "type", "onlyActive", "filter", "scheduleId", "personId", "onlyBookableOnPortal")
    IDS_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    ONLYACTIVE_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    SCHEDULEID_FIELD_NUMBER: _ClassVar[int]
    PERSONID_FIELD_NUMBER: _ClassVar[int]
    ONLYBOOKABLEONPORTAL_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    name: str
    type: _common_pb2.ResourceType
    onlyActive: bool
    filter: _filter_pb2.Filter
    scheduleId: str
    personId: str
    onlyBookableOnPortal: bool
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., name: _Optional[str] = ..., type: _Optional[_Union[_common_pb2.ResourceType, str]] = ..., onlyActive: _Optional[bool] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., scheduleId: _Optional[str] = ..., personId: _Optional[str] = ..., onlyBookableOnPortal: _Optional[bool] = ...) -> None: ...

class ListResourceResponse(_message.Message):
    __slots__ = ("resourceList",)
    RESOURCELIST_FIELD_NUMBER: _ClassVar[int]
    resourceList: _containers.RepeatedCompositeFieldContainer[Resource]
    def __init__(self, resourceList: _Optional[_Iterable[_Union[Resource, _Mapping]]] = ...) -> None: ...
