import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class WaitlistStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    WAITLIST_STATUS_UNSPECIFIED: _ClassVar[WaitlistStatus]
    WAITLIST_STATUS_WAITING: _ClassVar[WaitlistStatus]
    WAITLIST_STATUS_NOTIFIED: _ClassVar[WaitlistStatus]
    WAITLIST_STATUS_BOOKED: _ClassVar[WaitlistStatus]
WAITLIST_STATUS_UNSPECIFIED: WaitlistStatus
WAITLIST_STATUS_WAITING: WaitlistStatus
WAITLIST_STATUS_NOTIFIED: WaitlistStatus
WAITLIST_STATUS_BOOKED: WaitlistStatus

class Waitlist(_message.Message):
    __slots__ = ("fields", "id", "created_at", "updated_at", "user_id", "user_name", "customer_id", "customer_name", "customer_phone", "resource_id", "resource_name", "service_id", "service_name", "date_from", "date_to", "notes", "status", "notified_at", "booked_event_id")
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_ID_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_NAME_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_PHONE_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_NAME_FIELD_NUMBER: _ClassVar[int]
    SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_NAME_FIELD_NUMBER: _ClassVar[int]
    DATE_FROM_FIELD_NUMBER: _ClassVar[int]
    DATE_TO_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    NOTIFIED_AT_FIELD_NUMBER: _ClassVar[int]
    BOOKED_EVENT_ID_FIELD_NUMBER: _ClassVar[int]
    fields: _metadata_pb2.BasicFields
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    customer_id: str
    customer_name: str
    customer_phone: str
    resource_id: str
    resource_name: str
    service_id: str
    service_name: str
    date_from: str
    date_to: str
    notes: str
    status: WaitlistStatus
    notified_at: _timestamp_pb2.Timestamp
    booked_event_id: str
    def __init__(self, fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., customer_id: _Optional[str] = ..., customer_name: _Optional[str] = ..., customer_phone: _Optional[str] = ..., resource_id: _Optional[str] = ..., resource_name: _Optional[str] = ..., service_id: _Optional[str] = ..., service_name: _Optional[str] = ..., date_from: _Optional[str] = ..., date_to: _Optional[str] = ..., notes: _Optional[str] = ..., status: _Optional[_Union[WaitlistStatus, str]] = ..., notified_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., booked_event_id: _Optional[str] = ...) -> None: ...

class CreateWaitlistRequest(_message.Message):
    __slots__ = ("waitlist",)
    WAITLIST_FIELD_NUMBER: _ClassVar[int]
    waitlist: Waitlist
    def __init__(self, waitlist: _Optional[_Union[Waitlist, _Mapping]] = ...) -> None: ...

class CreateWaitlistResponse(_message.Message):
    __slots__ = ("waitlist",)
    WAITLIST_FIELD_NUMBER: _ClassVar[int]
    waitlist: Waitlist
    def __init__(self, waitlist: _Optional[_Union[Waitlist, _Mapping]] = ...) -> None: ...

class UpdateWaitlistRequest(_message.Message):
    __slots__ = ("id", "waitlist", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    WAITLIST_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    waitlist: Waitlist
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., waitlist: _Optional[_Union[Waitlist, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateWaitlistResponse(_message.Message):
    __slots__ = ("waitlist",)
    WAITLIST_FIELD_NUMBER: _ClassVar[int]
    waitlist: Waitlist
    def __init__(self, waitlist: _Optional[_Union[Waitlist, _Mapping]] = ...) -> None: ...

class DeleteWaitlistRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteWaitlistResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetWaitlistRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetWaitlistResponse(_message.Message):
    __slots__ = ("waitlist",)
    WAITLIST_FIELD_NUMBER: _ClassVar[int]
    waitlist: Waitlist
    def __init__(self, waitlist: _Optional[_Union[Waitlist, _Mapping]] = ...) -> None: ...

class ListWaitlistRequest(_message.Message):
    __slots__ = ("ids", "filter", "customer_id", "status")
    IDS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    filter: _filter_pb2.Filter
    customer_id: str
    status: _containers.RepeatedScalarFieldContainer[WaitlistStatus]
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., customer_id: _Optional[str] = ..., status: _Optional[_Iterable[_Union[WaitlistStatus, str]]] = ...) -> None: ...

class ListWaitlistResponse(_message.Message):
    __slots__ = ("waitlist_list",)
    WAITLIST_LIST_FIELD_NUMBER: _ClassVar[int]
    waitlist_list: _containers.RepeatedCompositeFieldContainer[Waitlist]
    def __init__(self, waitlist_list: _Optional[_Iterable[_Union[Waitlist, _Mapping]]] = ...) -> None: ...
