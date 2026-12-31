import datetime

from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from linksoft_sdk.pb.apps.person import person_pb2 as _person_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AuthorizationSchedule(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AUTHORIZATION_SCHEDULE_PARTNERSHIP: _ClassVar[AuthorizationSchedule]
    AUTHORIZATION_SCHEDULE_OPTIONAL: _ClassVar[AuthorizationSchedule]
    AUTHORIZATION_SCHEDULE_REQUIRED: _ClassVar[AuthorizationSchedule]
    AUTHORIZATION_SCHEDULE_CONTACT: _ClassVar[AuthorizationSchedule]
AUTHORIZATION_SCHEDULE_PARTNERSHIP: AuthorizationSchedule
AUTHORIZATION_SCHEDULE_OPTIONAL: AuthorizationSchedule
AUTHORIZATION_SCHEDULE_REQUIRED: AuthorizationSchedule
AUTHORIZATION_SCHEDULE_CONTACT: AuthorizationSchedule

class PartnershipProfessional(_message.Message):
    __slots__ = ("created_at", "updated_at", "user_id", "user_name", "id", "partnership_id", "person_id", "person_name", "specialty", "registration_number", "photo_url", "inactive", "inactive_reason", "inactive_at", "fields", "authorization_payment_minutes", "authorization_schedule", "service_ids", "specialties", "service_prices", "performed_service_ids", "description", "extra_photo_urls")
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    PARTNERSHIP_ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_NAME_FIELD_NUMBER: _ClassVar[int]
    SPECIALTY_FIELD_NUMBER: _ClassVar[int]
    REGISTRATION_NUMBER_FIELD_NUMBER: _ClassVar[int]
    PHOTO_URL_FIELD_NUMBER: _ClassVar[int]
    INACTIVE_FIELD_NUMBER: _ClassVar[int]
    INACTIVE_REASON_FIELD_NUMBER: _ClassVar[int]
    INACTIVE_AT_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    AUTHORIZATION_PAYMENT_MINUTES_FIELD_NUMBER: _ClassVar[int]
    AUTHORIZATION_SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    SERVICE_IDS_FIELD_NUMBER: _ClassVar[int]
    SPECIALTIES_FIELD_NUMBER: _ClassVar[int]
    SERVICE_PRICES_FIELD_NUMBER: _ClassVar[int]
    PERFORMED_SERVICE_IDS_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    EXTRA_PHOTO_URLS_FIELD_NUMBER: _ClassVar[int]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    partnership_id: str
    person_id: str
    person_name: str
    specialty: str
    registration_number: str
    photo_url: str
    inactive: bool
    inactive_reason: str
    inactive_at: _timestamp_pb2.Timestamp
    fields: _metadata_pb2.BasicFields
    authorization_payment_minutes: int
    authorization_schedule: AuthorizationSchedule
    service_ids: _containers.RepeatedScalarFieldContainer[str]
    specialties: _containers.RepeatedCompositeFieldContainer[_person_pb2.Specialty]
    service_prices: _containers.RepeatedCompositeFieldContainer[ServicePrice]
    performed_service_ids: _containers.RepeatedScalarFieldContainer[str]
    description: str
    extra_photo_urls: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., partnership_id: _Optional[str] = ..., person_id: _Optional[str] = ..., person_name: _Optional[str] = ..., specialty: _Optional[str] = ..., registration_number: _Optional[str] = ..., photo_url: _Optional[str] = ..., inactive: _Optional[bool] = ..., inactive_reason: _Optional[str] = ..., inactive_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., authorization_payment_minutes: _Optional[int] = ..., authorization_schedule: _Optional[_Union[AuthorizationSchedule, str]] = ..., service_ids: _Optional[_Iterable[str]] = ..., specialties: _Optional[_Iterable[_Union[_person_pb2.Specialty, _Mapping]]] = ..., service_prices: _Optional[_Iterable[_Union[ServicePrice, _Mapping]]] = ..., performed_service_ids: _Optional[_Iterable[str]] = ..., description: _Optional[str] = ..., extra_photo_urls: _Optional[_Iterable[str]] = ...) -> None: ...

class ServicePrice(_message.Message):
    __slots__ = ("service_id", "service_name", "amount", "commission")
    SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_NAME_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    COMMISSION_FIELD_NUMBER: _ClassVar[int]
    service_id: str
    service_name: str
    amount: float
    commission: float
    def __init__(self, service_id: _Optional[str] = ..., service_name: _Optional[str] = ..., amount: _Optional[float] = ..., commission: _Optional[float] = ...) -> None: ...

class CreateRequest(_message.Message):
    __slots__ = ("partnership_professional",)
    PARTNERSHIP_PROFESSIONAL_FIELD_NUMBER: _ClassVar[int]
    partnership_professional: PartnershipProfessional
    def __init__(self, partnership_professional: _Optional[_Union[PartnershipProfessional, _Mapping]] = ...) -> None: ...

class CreateResponse(_message.Message):
    __slots__ = ("partnership_professional",)
    PARTNERSHIP_PROFESSIONAL_FIELD_NUMBER: _ClassVar[int]
    partnership_professional: PartnershipProfessional
    def __init__(self, partnership_professional: _Optional[_Union[PartnershipProfessional, _Mapping]] = ...) -> None: ...

class UpdateRequest(_message.Message):
    __slots__ = ("id", "partnership_professional", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    PARTNERSHIP_PROFESSIONAL_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    partnership_professional: PartnershipProfessional
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., partnership_professional: _Optional[_Union[PartnershipProfessional, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateResponse(_message.Message):
    __slots__ = ("partnership_professional",)
    PARTNERSHIP_PROFESSIONAL_FIELD_NUMBER: _ClassVar[int]
    partnership_professional: PartnershipProfessional
    def __init__(self, partnership_professional: _Optional[_Union[PartnershipProfessional, _Mapping]] = ...) -> None: ...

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
    __slots__ = ("partnership_professional",)
    PARTNERSHIP_PROFESSIONAL_FIELD_NUMBER: _ClassVar[int]
    partnership_professional: PartnershipProfessional
    def __init__(self, partnership_professional: _Optional[_Union[PartnershipProfessional, _Mapping]] = ...) -> None: ...

class ListRequest(_message.Message):
    __slots__ = ("ids", "partnership_id", "person_id", "page_size", "page_token", "filter", "situation")
    IDS_FIELD_NUMBER: _ClassVar[int]
    PARTNERSHIP_ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    SITUATION_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    partnership_id: str
    person_id: str
    page_size: int
    page_token: str
    filter: _filter_pb2.Filter
    situation: str
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., partnership_id: _Optional[str] = ..., person_id: _Optional[str] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., situation: _Optional[str] = ...) -> None: ...

class ListResponse(_message.Message):
    __slots__ = ("partnership_professional_list", "next_page_token")
    PARTNERSHIP_PROFESSIONAL_LIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    partnership_professional_list: _containers.RepeatedCompositeFieldContainer[PartnershipProfessional]
    next_page_token: str
    def __init__(self, partnership_professional_list: _Optional[_Iterable[_Union[PartnershipProfessional, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...
