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
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class EventStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EVENT_STATUS_UNSPECIFIED: _ClassVar[EventStatus]
    EVENT_STATUS_PENDING: _ClassVar[EventStatus]
    EVENT_STATUS_CONFIRMED: _ClassVar[EventStatus]
    EVENT_STATUS_IN_PROGRESS: _ClassVar[EventStatus]
    EVENT_STATUS_COMPLETED: _ClassVar[EventStatus]
    EVENT_STATUS_CANCELLED: _ClassVar[EventStatus]
EVENT_STATUS_UNSPECIFIED: EventStatus
EVENT_STATUS_PENDING: EventStatus
EVENT_STATUS_CONFIRMED: EventStatus
EVENT_STATUS_IN_PROGRESS: EventStatus
EVENT_STATUS_COMPLETED: EventStatus
EVENT_STATUS_CANCELLED: EventStatus

class Event(_message.Message):
    __slots__ = ("id", "createdAt", "updatedAt", "userId", "userName", "fields", "scheduleId", "scheduleName", "customerId", "customerName", "customerEmail", "customerPhone", "title", "description", "startTime", "endTime", "allDay", "status", "color", "location", "resources", "notes", "recurrenceRule", "serviceId", "serviceName", "serviceDuration", "googleEventId", "lastSyncAt", "reminders", "googleEventLink")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATEDAT_FIELD_NUMBER: _ClassVar[int]
    UPDATEDAT_FIELD_NUMBER: _ClassVar[int]
    USERID_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    SCHEDULEID_FIELD_NUMBER: _ClassVar[int]
    SCHEDULENAME_FIELD_NUMBER: _ClassVar[int]
    CUSTOMERID_FIELD_NUMBER: _ClassVar[int]
    CUSTOMERNAME_FIELD_NUMBER: _ClassVar[int]
    CUSTOMEREMAIL_FIELD_NUMBER: _ClassVar[int]
    CUSTOMERPHONE_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    STARTTIME_FIELD_NUMBER: _ClassVar[int]
    ENDTIME_FIELD_NUMBER: _ClassVar[int]
    ALLDAY_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    RESOURCES_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    RECURRENCERULE_FIELD_NUMBER: _ClassVar[int]
    SERVICEID_FIELD_NUMBER: _ClassVar[int]
    SERVICENAME_FIELD_NUMBER: _ClassVar[int]
    SERVICEDURATION_FIELD_NUMBER: _ClassVar[int]
    GOOGLEEVENTID_FIELD_NUMBER: _ClassVar[int]
    LASTSYNCAT_FIELD_NUMBER: _ClassVar[int]
    REMINDERS_FIELD_NUMBER: _ClassVar[int]
    GOOGLEEVENTLINK_FIELD_NUMBER: _ClassVar[int]
    id: str
    createdAt: _timestamp_pb2.Timestamp
    updatedAt: _timestamp_pb2.Timestamp
    userId: str
    userName: str
    fields: _metadata_pb2.BasicFields
    scheduleId: str
    scheduleName: str
    customerId: str
    customerName: str
    customerEmail: str
    customerPhone: str
    title: str
    description: str
    startTime: _timestamp_pb2.Timestamp
    endTime: _timestamp_pb2.Timestamp
    allDay: bool
    status: EventStatus
    color: str
    location: str
    resources: _containers.RepeatedCompositeFieldContainer[AllocatedResource]
    notes: str
    recurrenceRule: str
    serviceId: str
    serviceName: str
    serviceDuration: int
    googleEventId: str
    lastSyncAt: _timestamp_pb2.Timestamp
    reminders: _containers.RepeatedCompositeFieldContainer[Reminder]
    googleEventLink: str
    def __init__(self, id: _Optional[str] = ..., createdAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updatedAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., userId: _Optional[str] = ..., userName: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., scheduleId: _Optional[str] = ..., scheduleName: _Optional[str] = ..., customerId: _Optional[str] = ..., customerName: _Optional[str] = ..., customerEmail: _Optional[str] = ..., customerPhone: _Optional[str] = ..., title: _Optional[str] = ..., description: _Optional[str] = ..., startTime: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., endTime: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., allDay: _Optional[bool] = ..., status: _Optional[_Union[EventStatus, str]] = ..., color: _Optional[str] = ..., location: _Optional[str] = ..., resources: _Optional[_Iterable[_Union[AllocatedResource, _Mapping]]] = ..., notes: _Optional[str] = ..., recurrenceRule: _Optional[str] = ..., serviceId: _Optional[str] = ..., serviceName: _Optional[str] = ..., serviceDuration: _Optional[int] = ..., googleEventId: _Optional[str] = ..., lastSyncAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., reminders: _Optional[_Iterable[_Union[Reminder, _Mapping]]] = ..., googleEventLink: _Optional[str] = ...) -> None: ...

class AllocatedResource(_message.Message):
    __slots__ = ("resourceId", "resourceName", "resourceType")
    RESOURCEID_FIELD_NUMBER: _ClassVar[int]
    RESOURCENAME_FIELD_NUMBER: _ClassVar[int]
    RESOURCETYPE_FIELD_NUMBER: _ClassVar[int]
    resourceId: str
    resourceName: str
    resourceType: _common_pb2.ResourceType
    def __init__(self, resourceId: _Optional[str] = ..., resourceName: _Optional[str] = ..., resourceType: _Optional[_Union[_common_pb2.ResourceType, str]] = ...) -> None: ...

class Reminder(_message.Message):
    __slots__ = ("minutesBefore", "sent")
    MINUTESBEFORE_FIELD_NUMBER: _ClassVar[int]
    SENT_FIELD_NUMBER: _ClassVar[int]
    minutesBefore: int
    sent: bool
    def __init__(self, minutesBefore: _Optional[int] = ..., sent: _Optional[bool] = ...) -> None: ...

class AvailableSlot(_message.Message):
    __slots__ = ("startTime", "endTime")
    STARTTIME_FIELD_NUMBER: _ClassVar[int]
    ENDTIME_FIELD_NUMBER: _ClassVar[int]
    startTime: _timestamp_pb2.Timestamp
    endTime: _timestamp_pb2.Timestamp
    def __init__(self, startTime: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., endTime: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ConflictPeriod(_message.Message):
    __slots__ = ("eventId", "eventTitle", "startTime", "endTime")
    EVENTID_FIELD_NUMBER: _ClassVar[int]
    EVENTTITLE_FIELD_NUMBER: _ClassVar[int]
    STARTTIME_FIELD_NUMBER: _ClassVar[int]
    ENDTIME_FIELD_NUMBER: _ClassVar[int]
    eventId: str
    eventTitle: str
    startTime: _timestamp_pb2.Timestamp
    endTime: _timestamp_pb2.Timestamp
    def __init__(self, eventId: _Optional[str] = ..., eventTitle: _Optional[str] = ..., startTime: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., endTime: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CreateEventRequest(_message.Message):
    __slots__ = ("event", "ignoreConflicts")
    EVENT_FIELD_NUMBER: _ClassVar[int]
    IGNORECONFLICTS_FIELD_NUMBER: _ClassVar[int]
    event: Event
    ignoreConflicts: bool
    def __init__(self, event: _Optional[_Union[Event, _Mapping]] = ..., ignoreConflicts: _Optional[bool] = ...) -> None: ...

class CreateEventResponse(_message.Message):
    __slots__ = ("event", "conflicts")
    EVENT_FIELD_NUMBER: _ClassVar[int]
    CONFLICTS_FIELD_NUMBER: _ClassVar[int]
    event: Event
    conflicts: _containers.RepeatedCompositeFieldContainer[ConflictPeriod]
    def __init__(self, event: _Optional[_Union[Event, _Mapping]] = ..., conflicts: _Optional[_Iterable[_Union[ConflictPeriod, _Mapping]]] = ...) -> None: ...

class UpdateEventRequest(_message.Message):
    __slots__ = ("id", "event", "updateMask", "ignoreConflicts")
    ID_FIELD_NUMBER: _ClassVar[int]
    EVENT_FIELD_NUMBER: _ClassVar[int]
    UPDATEMASK_FIELD_NUMBER: _ClassVar[int]
    IGNORECONFLICTS_FIELD_NUMBER: _ClassVar[int]
    id: str
    event: Event
    updateMask: _metadata_pb2.FieldMask
    ignoreConflicts: bool
    def __init__(self, id: _Optional[str] = ..., event: _Optional[_Union[Event, _Mapping]] = ..., updateMask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ..., ignoreConflicts: _Optional[bool] = ...) -> None: ...

class UpdateEventResponse(_message.Message):
    __slots__ = ("event", "conflicts")
    EVENT_FIELD_NUMBER: _ClassVar[int]
    CONFLICTS_FIELD_NUMBER: _ClassVar[int]
    event: Event
    conflicts: _containers.RepeatedCompositeFieldContainer[ConflictPeriod]
    def __init__(self, event: _Optional[_Union[Event, _Mapping]] = ..., conflicts: _Optional[_Iterable[_Union[ConflictPeriod, _Mapping]]] = ...) -> None: ...

class DeleteEventRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteEventResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetEventRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetEventResponse(_message.Message):
    __slots__ = ("event",)
    EVENT_FIELD_NUMBER: _ClassVar[int]
    event: Event
    def __init__(self, event: _Optional[_Union[Event, _Mapping]] = ...) -> None: ...

class ListEventRequest(_message.Message):
    __slots__ = ("ids", "scheduleId", "scheduleIds", "customerId", "startTimeMin", "startTimeMax", "endTimeMin", "endTimeMax", "status", "title", "resourceId", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    SCHEDULEID_FIELD_NUMBER: _ClassVar[int]
    SCHEDULEIDS_FIELD_NUMBER: _ClassVar[int]
    CUSTOMERID_FIELD_NUMBER: _ClassVar[int]
    STARTTIMEMIN_FIELD_NUMBER: _ClassVar[int]
    STARTTIMEMAX_FIELD_NUMBER: _ClassVar[int]
    ENDTIMEMIN_FIELD_NUMBER: _ClassVar[int]
    ENDTIMEMAX_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    RESOURCEID_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    scheduleId: str
    scheduleIds: _containers.RepeatedScalarFieldContainer[str]
    customerId: str
    startTimeMin: _timestamp_pb2.Timestamp
    startTimeMax: _timestamp_pb2.Timestamp
    endTimeMin: _timestamp_pb2.Timestamp
    endTimeMax: _timestamp_pb2.Timestamp
    status: _containers.RepeatedScalarFieldContainer[EventStatus]
    title: str
    resourceId: str
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., scheduleId: _Optional[str] = ..., scheduleIds: _Optional[_Iterable[str]] = ..., customerId: _Optional[str] = ..., startTimeMin: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., startTimeMax: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., endTimeMin: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., endTimeMax: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., status: _Optional[_Iterable[_Union[EventStatus, str]]] = ..., title: _Optional[str] = ..., resourceId: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListEventResponse(_message.Message):
    __slots__ = ("eventList",)
    EVENTLIST_FIELD_NUMBER: _ClassVar[int]
    eventList: _containers.RepeatedCompositeFieldContainer[Event]
    def __init__(self, eventList: _Optional[_Iterable[_Union[Event, _Mapping]]] = ...) -> None: ...

class MoveEventRequest(_message.Message):
    __slots__ = ("id", "newStartTime", "newEndTime", "ignoreConflicts")
    ID_FIELD_NUMBER: _ClassVar[int]
    NEWSTARTTIME_FIELD_NUMBER: _ClassVar[int]
    NEWENDTIME_FIELD_NUMBER: _ClassVar[int]
    IGNORECONFLICTS_FIELD_NUMBER: _ClassVar[int]
    id: str
    newStartTime: _timestamp_pb2.Timestamp
    newEndTime: _timestamp_pb2.Timestamp
    ignoreConflicts: bool
    def __init__(self, id: _Optional[str] = ..., newStartTime: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., newEndTime: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., ignoreConflicts: _Optional[bool] = ...) -> None: ...

class MoveEventResponse(_message.Message):
    __slots__ = ("event", "conflicts")
    EVENT_FIELD_NUMBER: _ClassVar[int]
    CONFLICTS_FIELD_NUMBER: _ClassVar[int]
    event: Event
    conflicts: _containers.RepeatedCompositeFieldContainer[ConflictPeriod]
    def __init__(self, event: _Optional[_Union[Event, _Mapping]] = ..., conflicts: _Optional[_Iterable[_Union[ConflictPeriod, _Mapping]]] = ...) -> None: ...

class CancelEventRequest(_message.Message):
    __slots__ = ("id", "reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    reason: str
    def __init__(self, id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class CancelEventResponse(_message.Message):
    __slots__ = ("event",)
    EVENT_FIELD_NUMBER: _ClassVar[int]
    event: Event
    def __init__(self, event: _Optional[_Union[Event, _Mapping]] = ...) -> None: ...

class ConfirmEventRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class ConfirmEventResponse(_message.Message):
    __slots__ = ("event",)
    EVENT_FIELD_NUMBER: _ClassVar[int]
    event: Event
    def __init__(self, event: _Optional[_Union[Event, _Mapping]] = ...) -> None: ...

class CheckAvailabilityRequest(_message.Message):
    __slots__ = ("scheduleId", "startTime", "endTime", "excludeEventId", "resourceIds")
    SCHEDULEID_FIELD_NUMBER: _ClassVar[int]
    STARTTIME_FIELD_NUMBER: _ClassVar[int]
    ENDTIME_FIELD_NUMBER: _ClassVar[int]
    EXCLUDEEVENTID_FIELD_NUMBER: _ClassVar[int]
    RESOURCEIDS_FIELD_NUMBER: _ClassVar[int]
    scheduleId: str
    startTime: _timestamp_pb2.Timestamp
    endTime: _timestamp_pb2.Timestamp
    excludeEventId: str
    resourceIds: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, scheduleId: _Optional[str] = ..., startTime: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., endTime: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., excludeEventId: _Optional[str] = ..., resourceIds: _Optional[_Iterable[str]] = ...) -> None: ...

class CheckAvailabilityResponse(_message.Message):
    __slots__ = ("available", "conflicts", "message")
    AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    CONFLICTS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    available: bool
    conflicts: _containers.RepeatedCompositeFieldContainer[ConflictPeriod]
    message: str
    def __init__(self, available: _Optional[bool] = ..., conflicts: _Optional[_Iterable[_Union[ConflictPeriod, _Mapping]]] = ..., message: _Optional[str] = ...) -> None: ...

class GetAvailableSlotsRequest(_message.Message):
    __slots__ = ("scheduleId", "date", "durationMinutes", "resourceIds", "by_shift")
    SCHEDULEID_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    DURATIONMINUTES_FIELD_NUMBER: _ClassVar[int]
    RESOURCEIDS_FIELD_NUMBER: _ClassVar[int]
    BY_SHIFT_FIELD_NUMBER: _ClassVar[int]
    scheduleId: str
    date: _timestamp_pb2.Timestamp
    durationMinutes: int
    resourceIds: _containers.RepeatedScalarFieldContainer[str]
    by_shift: bool
    def __init__(self, scheduleId: _Optional[str] = ..., date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., durationMinutes: _Optional[int] = ..., resourceIds: _Optional[_Iterable[str]] = ..., by_shift: _Optional[bool] = ...) -> None: ...

class GetAvailableSlotsResponse(_message.Message):
    __slots__ = ("slots", "closed_reason")
    SLOTS_FIELD_NUMBER: _ClassVar[int]
    CLOSED_REASON_FIELD_NUMBER: _ClassVar[int]
    slots: _containers.RepeatedCompositeFieldContainer[AvailableSlot]
    closed_reason: str
    def __init__(self, slots: _Optional[_Iterable[_Union[AvailableSlot, _Mapping]]] = ..., closed_reason: _Optional[str] = ...) -> None: ...
