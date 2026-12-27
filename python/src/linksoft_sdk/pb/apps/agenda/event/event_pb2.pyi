import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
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
    EVENT_STATUS_NO_SHOW: _ClassVar[EventStatus]

class EventOrigin(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EVENT_ORIGIN_UNSPECIFIED: _ClassVar[EventOrigin]
    EVENT_ORIGIN_PORTAL: _ClassVar[EventOrigin]
    EVENT_ORIGIN_PUBLIC_PAGE: _ClassVar[EventOrigin]
    EVENT_ORIGIN_SUPPORT: _ClassVar[EventOrigin]

class EventSaleStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EVENT_SALE_STATUS_UNSPECIFIED: _ClassVar[EventSaleStatus]
    EVENT_SALE_STATUS_PENDING: _ClassVar[EventSaleStatus]
    EVENT_SALE_STATUS_PAID: _ClassVar[EventSaleStatus]
    EVENT_SALE_STATUS_CANCELLED: _ClassVar[EventSaleStatus]

class RecurrenceFrequency(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RECURRENCE_FREQUENCY_UNSPECIFIED: _ClassVar[RecurrenceFrequency]
    RECURRENCE_FREQUENCY_WEEKLY: _ClassVar[RecurrenceFrequency]
    RECURRENCE_FREQUENCY_MONTHLY: _ClassVar[RecurrenceFrequency]
EVENT_STATUS_UNSPECIFIED: EventStatus
EVENT_STATUS_PENDING: EventStatus
EVENT_STATUS_CONFIRMED: EventStatus
EVENT_STATUS_IN_PROGRESS: EventStatus
EVENT_STATUS_COMPLETED: EventStatus
EVENT_STATUS_CANCELLED: EventStatus
EVENT_STATUS_NO_SHOW: EventStatus
EVENT_ORIGIN_UNSPECIFIED: EventOrigin
EVENT_ORIGIN_PORTAL: EventOrigin
EVENT_ORIGIN_PUBLIC_PAGE: EventOrigin
EVENT_ORIGIN_SUPPORT: EventOrigin
EVENT_SALE_STATUS_UNSPECIFIED: EventSaleStatus
EVENT_SALE_STATUS_PENDING: EventSaleStatus
EVENT_SALE_STATUS_PAID: EventSaleStatus
EVENT_SALE_STATUS_CANCELLED: EventSaleStatus
RECURRENCE_FREQUENCY_UNSPECIFIED: RecurrenceFrequency
RECURRENCE_FREQUENCY_WEEKLY: RecurrenceFrequency
RECURRENCE_FREQUENCY_MONTHLY: RecurrenceFrequency

class EventSale(_message.Message):
    __slots__ = ("document_id", "document_number", "total", "paid", "payment_method", "status", "payment_deadline", "document_type", "checkout_url")
    DOCUMENT_ID_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_NUMBER_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    PAID_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_METHOD_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_DEADLINE_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    CHECKOUT_URL_FIELD_NUMBER: _ClassVar[int]
    document_id: str
    document_number: int
    total: float
    paid: float
    payment_method: str
    status: EventSaleStatus
    payment_deadline: _timestamp_pb2.Timestamp
    document_type: str
    checkout_url: str
    def __init__(self, document_id: _Optional[str] = ..., document_number: _Optional[int] = ..., total: _Optional[float] = ..., paid: _Optional[float] = ..., payment_method: _Optional[str] = ..., status: _Optional[_Union[EventSaleStatus, str]] = ..., payment_deadline: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., document_type: _Optional[str] = ..., checkout_url: _Optional[str] = ...) -> None: ...

class Recurrence(_message.Message):
    __slots__ = ("frequency", "interval", "until")
    FREQUENCY_FIELD_NUMBER: _ClassVar[int]
    INTERVAL_FIELD_NUMBER: _ClassVar[int]
    UNTIL_FIELD_NUMBER: _ClassVar[int]
    frequency: RecurrenceFrequency
    interval: int
    until: str
    def __init__(self, frequency: _Optional[_Union[RecurrenceFrequency, str]] = ..., interval: _Optional[int] = ..., until: _Optional[str] = ...) -> None: ...

class Event(_message.Message):
    __slots__ = ("id", "createdAt", "updatedAt", "userId", "userName", "fields", "scheduleId", "scheduleName", "customerId", "customerName", "customerEmail", "customerPhone", "title", "description", "startTime", "endTime", "allDay", "status", "color", "location", "resources", "notes", "recurrenceRule", "serviceId", "serviceName", "serviceDuration", "service_price", "googleEventId", "lastSyncAt", "reminders", "googleEventLink", "origin", "series_id", "sale", "origin_id")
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
    SERVICE_PRICE_FIELD_NUMBER: _ClassVar[int]
    GOOGLEEVENTID_FIELD_NUMBER: _ClassVar[int]
    LASTSYNCAT_FIELD_NUMBER: _ClassVar[int]
    REMINDERS_FIELD_NUMBER: _ClassVar[int]
    GOOGLEEVENTLINK_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    SERIES_ID_FIELD_NUMBER: _ClassVar[int]
    SALE_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_ID_FIELD_NUMBER: _ClassVar[int]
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
    service_price: float
    googleEventId: str
    lastSyncAt: _timestamp_pb2.Timestamp
    reminders: _containers.RepeatedCompositeFieldContainer[Reminder]
    googleEventLink: str
    origin: EventOrigin
    series_id: str
    sale: EventSale
    origin_id: str
    def __init__(self, id: _Optional[str] = ..., createdAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updatedAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., userId: _Optional[str] = ..., userName: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., scheduleId: _Optional[str] = ..., scheduleName: _Optional[str] = ..., customerId: _Optional[str] = ..., customerName: _Optional[str] = ..., customerEmail: _Optional[str] = ..., customerPhone: _Optional[str] = ..., title: _Optional[str] = ..., description: _Optional[str] = ..., startTime: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., endTime: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., allDay: _Optional[bool] = ..., status: _Optional[_Union[EventStatus, str]] = ..., color: _Optional[str] = ..., location: _Optional[str] = ..., resources: _Optional[_Iterable[_Union[AllocatedResource, _Mapping]]] = ..., notes: _Optional[str] = ..., recurrenceRule: _Optional[str] = ..., serviceId: _Optional[str] = ..., serviceName: _Optional[str] = ..., serviceDuration: _Optional[int] = ..., service_price: _Optional[float] = ..., googleEventId: _Optional[str] = ..., lastSyncAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., reminders: _Optional[_Iterable[_Union[Reminder, _Mapping]]] = ..., googleEventLink: _Optional[str] = ..., origin: _Optional[_Union[EventOrigin, str]] = ..., series_id: _Optional[str] = ..., sale: _Optional[_Union[EventSale, _Mapping]] = ..., origin_id: _Optional[str] = ...) -> None: ...

class AllocatedResource(_message.Message):
    __slots__ = ("resourceId", "resourceName", "resourceType", "person_id")
    RESOURCEID_FIELD_NUMBER: _ClassVar[int]
    RESOURCENAME_FIELD_NUMBER: _ClassVar[int]
    RESOURCETYPE_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    resourceId: str
    resourceName: str
    resourceType: _common_pb2.ResourceType
    person_id: str
    def __init__(self, resourceId: _Optional[str] = ..., resourceName: _Optional[str] = ..., resourceType: _Optional[_Union[_common_pb2.ResourceType, str]] = ..., person_id: _Optional[str] = ...) -> None: ...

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
    __slots__ = ("ids", "scheduleId", "scheduleIds", "customerId", "startTimeMin", "startTimeMax", "endTimeMin", "endTimeMax", "status", "title", "resourceId", "filter", "series_id")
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
    SERIES_ID_FIELD_NUMBER: _ClassVar[int]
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
    series_id: str
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., scheduleId: _Optional[str] = ..., scheduleIds: _Optional[_Iterable[str]] = ..., customerId: _Optional[str] = ..., startTimeMin: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., startTimeMax: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., endTimeMin: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., endTimeMax: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., status: _Optional[_Iterable[_Union[EventStatus, str]]] = ..., title: _Optional[str] = ..., resourceId: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., series_id: _Optional[str] = ...) -> None: ...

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

class StartEventRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class StartEventResponse(_message.Message):
    __slots__ = ("event",)
    EVENT_FIELD_NUMBER: _ClassVar[int]
    event: Event
    def __init__(self, event: _Optional[_Union[Event, _Mapping]] = ...) -> None: ...

class CompleteEventRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class CompleteEventResponse(_message.Message):
    __slots__ = ("event",)
    EVENT_FIELD_NUMBER: _ClassVar[int]
    event: Event
    def __init__(self, event: _Optional[_Union[Event, _Mapping]] = ...) -> None: ...

class NoShowEventRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class NoShowEventResponse(_message.Message):
    __slots__ = ("event",)
    EVENT_FIELD_NUMBER: _ClassVar[int]
    event: Event
    def __init__(self, event: _Optional[_Union[Event, _Mapping]] = ...) -> None: ...

class CreateSeriesRequest(_message.Message):
    __slots__ = ("event", "recurrence")
    EVENT_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_FIELD_NUMBER: _ClassVar[int]
    event: Event
    recurrence: Recurrence
    def __init__(self, event: _Optional[_Union[Event, _Mapping]] = ..., recurrence: _Optional[_Union[Recurrence, _Mapping]] = ...) -> None: ...

class SkippedOccurrence(_message.Message):
    __slots__ = ("start_time", "reason")
    START_TIME_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    start_time: _timestamp_pb2.Timestamp
    reason: str
    def __init__(self, start_time: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., reason: _Optional[str] = ...) -> None: ...

class CreateSeriesResponse(_message.Message):
    __slots__ = ("series_id", "events", "skipped", "conflicts")
    SERIES_ID_FIELD_NUMBER: _ClassVar[int]
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    SKIPPED_FIELD_NUMBER: _ClassVar[int]
    CONFLICTS_FIELD_NUMBER: _ClassVar[int]
    series_id: str
    events: _containers.RepeatedCompositeFieldContainer[Event]
    skipped: _containers.RepeatedCompositeFieldContainer[SkippedOccurrence]
    conflicts: _containers.RepeatedCompositeFieldContainer[ConflictPeriod]
    def __init__(self, series_id: _Optional[str] = ..., events: _Optional[_Iterable[_Union[Event, _Mapping]]] = ..., skipped: _Optional[_Iterable[_Union[SkippedOccurrence, _Mapping]]] = ..., conflicts: _Optional[_Iterable[_Union[ConflictPeriod, _Mapping]]] = ...) -> None: ...

class CancelSeriesRequest(_message.Message):
    __slots__ = ("series_id", "reason")
    SERIES_ID_FIELD_NUMBER: _ClassVar[int]
    FROM_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    series_id: str
    reason: str
    def __init__(self, series_id: _Optional[str] = ..., reason: _Optional[str] = ..., **kwargs) -> None: ...

class CancelSeriesResponse(_message.Message):
    __slots__ = ("cancelled",)
    CANCELLED_FIELD_NUMBER: _ClassVar[int]
    cancelled: int
    def __init__(self, cancelled: _Optional[int] = ...) -> None: ...

class DashboardRequest(_message.Message):
    __slots__ = ("to", "schedule_ids")
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    SCHEDULE_IDS_FIELD_NUMBER: _ClassVar[int]
    to: str
    schedule_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, to: _Optional[str] = ..., schedule_ids: _Optional[_Iterable[str]] = ..., **kwargs) -> None: ...

class DashboardTotals(_message.Message):
    __slots__ = ("appointments", "pending", "confirmed", "in_progress", "completed", "cancelled", "no_show", "booked_minutes", "available_minutes", "idle_minutes", "occupancy_rate", "expected_amount", "sold_amount", "received_amount", "open_amount", "sales", "sales_paid")
    APPOINTMENTS_FIELD_NUMBER: _ClassVar[int]
    PENDING_FIELD_NUMBER: _ClassVar[int]
    CONFIRMED_FIELD_NUMBER: _ClassVar[int]
    IN_PROGRESS_FIELD_NUMBER: _ClassVar[int]
    COMPLETED_FIELD_NUMBER: _ClassVar[int]
    CANCELLED_FIELD_NUMBER: _ClassVar[int]
    NO_SHOW_FIELD_NUMBER: _ClassVar[int]
    BOOKED_MINUTES_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_MINUTES_FIELD_NUMBER: _ClassVar[int]
    IDLE_MINUTES_FIELD_NUMBER: _ClassVar[int]
    OCCUPANCY_RATE_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    SOLD_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    RECEIVED_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    OPEN_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    SALES_FIELD_NUMBER: _ClassVar[int]
    SALES_PAID_FIELD_NUMBER: _ClassVar[int]
    appointments: int
    pending: int
    confirmed: int
    in_progress: int
    completed: int
    cancelled: int
    no_show: int
    booked_minutes: int
    available_minutes: int
    idle_minutes: int
    occupancy_rate: float
    expected_amount: float
    sold_amount: float
    received_amount: float
    open_amount: float
    sales: int
    sales_paid: int
    def __init__(self, appointments: _Optional[int] = ..., pending: _Optional[int] = ..., confirmed: _Optional[int] = ..., in_progress: _Optional[int] = ..., completed: _Optional[int] = ..., cancelled: _Optional[int] = ..., no_show: _Optional[int] = ..., booked_minutes: _Optional[int] = ..., available_minutes: _Optional[int] = ..., idle_minutes: _Optional[int] = ..., occupancy_rate: _Optional[float] = ..., expected_amount: _Optional[float] = ..., sold_amount: _Optional[float] = ..., received_amount: _Optional[float] = ..., open_amount: _Optional[float] = ..., sales: _Optional[int] = ..., sales_paid: _Optional[int] = ...) -> None: ...

class DashboardGroup(_message.Message):
    __slots__ = ("key", "label", "appointments", "completed", "booked_minutes", "available_minutes", "idle_minutes", "occupancy_rate", "expected_amount", "received_amount", "color")
    KEY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    APPOINTMENTS_FIELD_NUMBER: _ClassVar[int]
    COMPLETED_FIELD_NUMBER: _ClassVar[int]
    BOOKED_MINUTES_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_MINUTES_FIELD_NUMBER: _ClassVar[int]
    IDLE_MINUTES_FIELD_NUMBER: _ClassVar[int]
    OCCUPANCY_RATE_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    RECEIVED_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    key: str
    label: str
    appointments: int
    completed: int
    booked_minutes: int
    available_minutes: int
    idle_minutes: int
    occupancy_rate: float
    expected_amount: float
    received_amount: float
    color: str
    def __init__(self, key: _Optional[str] = ..., label: _Optional[str] = ..., appointments: _Optional[int] = ..., completed: _Optional[int] = ..., booked_minutes: _Optional[int] = ..., available_minutes: _Optional[int] = ..., idle_minutes: _Optional[int] = ..., occupancy_rate: _Optional[float] = ..., expected_amount: _Optional[float] = ..., received_amount: _Optional[float] = ..., color: _Optional[str] = ...) -> None: ...

class DashboardResponse(_message.Message):
    __slots__ = ("totals", "by_resource", "by_day", "by_origin", "by_payment_method", "by_service")
    TOTALS_FIELD_NUMBER: _ClassVar[int]
    BY_RESOURCE_FIELD_NUMBER: _ClassVar[int]
    BY_DAY_FIELD_NUMBER: _ClassVar[int]
    BY_ORIGIN_FIELD_NUMBER: _ClassVar[int]
    BY_PAYMENT_METHOD_FIELD_NUMBER: _ClassVar[int]
    BY_SERVICE_FIELD_NUMBER: _ClassVar[int]
    totals: DashboardTotals
    by_resource: _containers.RepeatedCompositeFieldContainer[DashboardGroup]
    by_day: _containers.RepeatedCompositeFieldContainer[DashboardGroup]
    by_origin: _containers.RepeatedCompositeFieldContainer[DashboardGroup]
    by_payment_method: _containers.RepeatedCompositeFieldContainer[DashboardGroup]
    by_service: _containers.RepeatedCompositeFieldContainer[DashboardGroup]
    def __init__(self, totals: _Optional[_Union[DashboardTotals, _Mapping]] = ..., by_resource: _Optional[_Iterable[_Union[DashboardGroup, _Mapping]]] = ..., by_day: _Optional[_Iterable[_Union[DashboardGroup, _Mapping]]] = ..., by_origin: _Optional[_Iterable[_Union[DashboardGroup, _Mapping]]] = ..., by_payment_method: _Optional[_Iterable[_Union[DashboardGroup, _Mapping]]] = ..., by_service: _Optional[_Iterable[_Union[DashboardGroup, _Mapping]]] = ...) -> None: ...
