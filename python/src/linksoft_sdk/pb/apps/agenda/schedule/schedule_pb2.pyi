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

class BookingCharge(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BOOKING_CHARGE_NONE: _ClassVar[BookingCharge]
    BOOKING_CHARGE_ORDER: _ClassVar[BookingCharge]
    BOOKING_CHARGE_PREPAID: _ClassVar[BookingCharge]
BOOKING_CHARGE_NONE: BookingCharge
BOOKING_CHARGE_ORDER: BookingCharge
BOOKING_CHARGE_PREPAID: BookingCharge

class Schedule(_message.Message):
    __slots__ = ("id", "createdAt", "updatedAt", "userId", "userName", "fields", "name", "description", "color", "active", "availability", "config", "exceptions", "googleCalendar")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATEDAT_FIELD_NUMBER: _ClassVar[int]
    UPDATEDAT_FIELD_NUMBER: _ClassVar[int]
    USERID_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    AVAILABILITY_FIELD_NUMBER: _ClassVar[int]
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    EXCEPTIONS_FIELD_NUMBER: _ClassVar[int]
    GOOGLECALENDAR_FIELD_NUMBER: _ClassVar[int]
    id: str
    createdAt: _timestamp_pb2.Timestamp
    updatedAt: _timestamp_pb2.Timestamp
    userId: str
    userName: str
    fields: _metadata_pb2.BasicFields
    name: str
    description: str
    color: str
    active: bool
    availability: _containers.RepeatedCompositeFieldContainer[_common_pb2.AvailabilityRule]
    config: ScheduleConfig
    exceptions: _containers.RepeatedCompositeFieldContainer[_common_pb2.AvailabilityException]
    googleCalendar: GoogleCalendarIntegration
    def __init__(self, id: _Optional[str] = ..., createdAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updatedAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., userId: _Optional[str] = ..., userName: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., color: _Optional[str] = ..., active: _Optional[bool] = ..., availability: _Optional[_Iterable[_Union[_common_pb2.AvailabilityRule, _Mapping]]] = ..., config: _Optional[_Union[ScheduleConfig, _Mapping]] = ..., exceptions: _Optional[_Iterable[_Union[_common_pb2.AvailabilityException, _Mapping]]] = ..., googleCalendar: _Optional[_Union[GoogleCalendarIntegration, _Mapping]] = ...) -> None: ...

class ScheduleConfig(_message.Message):
    __slots__ = ("defaultEventDuration", "slotInterval", "allowOverlap", "blockPastBookings", "timezone", "closed_on_national_holidays", "notify_customer", "reminder_hours_before", "booking_charge", "payment_hold_minutes", "auto_confirm_booking")
    DEFAULTEVENTDURATION_FIELD_NUMBER: _ClassVar[int]
    SLOTINTERVAL_FIELD_NUMBER: _ClassVar[int]
    ALLOWOVERLAP_FIELD_NUMBER: _ClassVar[int]
    BLOCKPASTBOOKINGS_FIELD_NUMBER: _ClassVar[int]
    TIMEZONE_FIELD_NUMBER: _ClassVar[int]
    CLOSED_ON_NATIONAL_HOLIDAYS_FIELD_NUMBER: _ClassVar[int]
    NOTIFY_CUSTOMER_FIELD_NUMBER: _ClassVar[int]
    REMINDER_HOURS_BEFORE_FIELD_NUMBER: _ClassVar[int]
    BOOKING_CHARGE_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_HOLD_MINUTES_FIELD_NUMBER: _ClassVar[int]
    AUTO_CONFIRM_BOOKING_FIELD_NUMBER: _ClassVar[int]
    defaultEventDuration: int
    slotInterval: int
    allowOverlap: bool
    blockPastBookings: bool
    timezone: str
    closed_on_national_holidays: bool
    notify_customer: bool
    reminder_hours_before: int
    booking_charge: BookingCharge
    payment_hold_minutes: int
    auto_confirm_booking: bool
    def __init__(self, defaultEventDuration: _Optional[int] = ..., slotInterval: _Optional[int] = ..., allowOverlap: _Optional[bool] = ..., blockPastBookings: _Optional[bool] = ..., timezone: _Optional[str] = ..., closed_on_national_holidays: _Optional[bool] = ..., notify_customer: _Optional[bool] = ..., reminder_hours_before: _Optional[int] = ..., booking_charge: _Optional[_Union[BookingCharge, str]] = ..., payment_hold_minutes: _Optional[int] = ..., auto_confirm_booking: _Optional[bool] = ...) -> None: ...

class GoogleCalendarIntegration(_message.Message):
    __slots__ = ("enabled", "integrationId", "calendarId", "lastSync")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    INTEGRATIONID_FIELD_NUMBER: _ClassVar[int]
    CALENDARID_FIELD_NUMBER: _ClassVar[int]
    LASTSYNC_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    integrationId: str
    calendarId: str
    lastSync: _timestamp_pb2.Timestamp
    def __init__(self, enabled: _Optional[bool] = ..., integrationId: _Optional[str] = ..., calendarId: _Optional[str] = ..., lastSync: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CreateScheduleRequest(_message.Message):
    __slots__ = ("schedule",)
    SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    schedule: Schedule
    def __init__(self, schedule: _Optional[_Union[Schedule, _Mapping]] = ...) -> None: ...

class CreateScheduleResponse(_message.Message):
    __slots__ = ("schedule",)
    SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    schedule: Schedule
    def __init__(self, schedule: _Optional[_Union[Schedule, _Mapping]] = ...) -> None: ...

class UpdateScheduleRequest(_message.Message):
    __slots__ = ("id", "schedule", "updateMask")
    ID_FIELD_NUMBER: _ClassVar[int]
    SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    UPDATEMASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    schedule: Schedule
    updateMask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., schedule: _Optional[_Union[Schedule, _Mapping]] = ..., updateMask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateScheduleResponse(_message.Message):
    __slots__ = ("schedule",)
    SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    schedule: Schedule
    def __init__(self, schedule: _Optional[_Union[Schedule, _Mapping]] = ...) -> None: ...

class DeleteScheduleRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteScheduleResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetScheduleRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetScheduleResponse(_message.Message):
    __slots__ = ("schedule",)
    SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    schedule: Schedule
    def __init__(self, schedule: _Optional[_Union[Schedule, _Mapping]] = ...) -> None: ...

class ListScheduleRequest(_message.Message):
    __slots__ = ("ids", "name", "onlyActive", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ONLYACTIVE_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    name: str
    onlyActive: bool
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., name: _Optional[str] = ..., onlyActive: _Optional[bool] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListScheduleResponse(_message.Message):
    __slots__ = ("scheduleList",)
    SCHEDULELIST_FIELD_NUMBER: _ClassVar[int]
    scheduleList: _containers.RepeatedCompositeFieldContainer[Schedule]
    def __init__(self, scheduleList: _Optional[_Iterable[_Union[Schedule, _Mapping]]] = ...) -> None: ...
