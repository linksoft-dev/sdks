from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class DayOfWeek(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DAY_OF_WEEK_UNSPECIFIED: _ClassVar[DayOfWeek]
    DAY_OF_WEEK_SUNDAY: _ClassVar[DayOfWeek]
    DAY_OF_WEEK_MONDAY: _ClassVar[DayOfWeek]
    DAY_OF_WEEK_TUESDAY: _ClassVar[DayOfWeek]
    DAY_OF_WEEK_WEDNESDAY: _ClassVar[DayOfWeek]
    DAY_OF_WEEK_THURSDAY: _ClassVar[DayOfWeek]
    DAY_OF_WEEK_FRIDAY: _ClassVar[DayOfWeek]
    DAY_OF_WEEK_SATURDAY: _ClassVar[DayOfWeek]

class ResourceType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RESOURCE_TYPE_UNSPECIFIED: _ClassVar[ResourceType]
    RESOURCE_TYPE_PROFESSIONAL: _ClassVar[ResourceType]
    RESOURCE_TYPE_ROOM: _ClassVar[ResourceType]
    RESOURCE_TYPE_EQUIPMENT: _ClassVar[ResourceType]
DAY_OF_WEEK_UNSPECIFIED: DayOfWeek
DAY_OF_WEEK_SUNDAY: DayOfWeek
DAY_OF_WEEK_MONDAY: DayOfWeek
DAY_OF_WEEK_TUESDAY: DayOfWeek
DAY_OF_WEEK_WEDNESDAY: DayOfWeek
DAY_OF_WEEK_THURSDAY: DayOfWeek
DAY_OF_WEEK_FRIDAY: DayOfWeek
DAY_OF_WEEK_SATURDAY: DayOfWeek
RESOURCE_TYPE_UNSPECIFIED: ResourceType
RESOURCE_TYPE_PROFESSIONAL: ResourceType
RESOURCE_TYPE_ROOM: ResourceType
RESOURCE_TYPE_EQUIPMENT: ResourceType

class AvailabilityRule(_message.Message):
    __slots__ = ("dayOfWeek", "startTime", "endTime", "active")
    DAYOFWEEK_FIELD_NUMBER: _ClassVar[int]
    STARTTIME_FIELD_NUMBER: _ClassVar[int]
    ENDTIME_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    dayOfWeek: DayOfWeek
    startTime: str
    endTime: str
    active: bool
    def __init__(self, dayOfWeek: _Optional[_Union[DayOfWeek, str]] = ..., startTime: _Optional[str] = ..., endTime: _Optional[str] = ..., active: _Optional[bool] = ...) -> None: ...

class AvailabilityException(_message.Message):
    __slots__ = ("date", "available", "startTime", "endTime", "reason", "end_date")
    DATE_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    STARTTIME_FIELD_NUMBER: _ClassVar[int]
    ENDTIME_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    END_DATE_FIELD_NUMBER: _ClassVar[int]
    date: str
    available: bool
    startTime: str
    endTime: str
    reason: str
    end_date: str
    def __init__(self, date: _Optional[str] = ..., available: _Optional[bool] = ..., startTime: _Optional[str] = ..., endTime: _Optional[str] = ..., reason: _Optional[str] = ..., end_date: _Optional[str] = ...) -> None: ...
