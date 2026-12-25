import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.apps.vendas.rentcar.model import rentcar_model_pb2 as _rentcar_model_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SyncReservationsRequest(_message.Message):
    __slots__ = ("start_date", "end_date", "status", "force_update")
    START_DATE_FIELD_NUMBER: _ClassVar[int]
    END_DATE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    FORCE_UPDATE_FIELD_NUMBER: _ClassVar[int]
    start_date: _timestamp_pb2.Timestamp
    end_date: _timestamp_pb2.Timestamp
    status: str
    force_update: bool
    def __init__(self, start_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., end_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., status: _Optional[str] = ..., force_update: _Optional[bool] = ...) -> None: ...

class SyncReservationsResponse(_message.Message):
    __slots__ = ("total_synced", "reservations")
    TOTAL_SYNCED_FIELD_NUMBER: _ClassVar[int]
    RESERVATIONS_FIELD_NUMBER: _ClassVar[int]
    total_synced: int
    reservations: _containers.RepeatedCompositeFieldContainer[_rentcar_model_pb2.Reservation]
    def __init__(self, total_synced: _Optional[int] = ..., reservations: _Optional[_Iterable[_Union[_rentcar_model_pb2.Reservation, _Mapping]]] = ...) -> None: ...

class SendReservationRequest(_message.Message):
    __slots__ = ("reservation_id",)
    RESERVATION_ID_FIELD_NUMBER: _ClassVar[int]
    reservation_id: str
    def __init__(self, reservation_id: _Optional[str] = ...) -> None: ...

class SendReservationResponse(_message.Message):
    __slots__ = ("reservation", "hq_rental_id")
    RESERVATION_FIELD_NUMBER: _ClassVar[int]
    HQ_RENTAL_ID_FIELD_NUMBER: _ClassVar[int]
    reservation: _rentcar_model_pb2.Reservation
    hq_rental_id: str
    def __init__(self, reservation: _Optional[_Union[_rentcar_model_pb2.Reservation, _Mapping]] = ..., hq_rental_id: _Optional[str] = ...) -> None: ...

class UpdateHQReservationRequest(_message.Message):
    __slots__ = ("reservation_id",)
    RESERVATION_ID_FIELD_NUMBER: _ClassVar[int]
    reservation_id: str
    def __init__(self, reservation_id: _Optional[str] = ...) -> None: ...

class UpdateHQReservationResponse(_message.Message):
    __slots__ = ("reservation",)
    RESERVATION_FIELD_NUMBER: _ClassVar[int]
    reservation: _rentcar_model_pb2.Reservation
    def __init__(self, reservation: _Optional[_Union[_rentcar_model_pb2.Reservation, _Mapping]] = ...) -> None: ...

class CancelHQReservationRequest(_message.Message):
    __slots__ = ("reservation_id", "reason")
    RESERVATION_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    reservation_id: str
    reason: str
    def __init__(self, reservation_id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class CancelHQReservationResponse(_message.Message):
    __slots__ = ("reservation",)
    RESERVATION_FIELD_NUMBER: _ClassVar[int]
    reservation: _rentcar_model_pb2.Reservation
    def __init__(self, reservation: _Optional[_Union[_rentcar_model_pb2.Reservation, _Mapping]] = ...) -> None: ...

class GetAvailableVehiclesRequest(_message.Message):
    __slots__ = ("start_date", "end_date", "vehicle_type", "location")
    START_DATE_FIELD_NUMBER: _ClassVar[int]
    END_DATE_FIELD_NUMBER: _ClassVar[int]
    VEHICLE_TYPE_FIELD_NUMBER: _ClassVar[int]
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    start_date: _timestamp_pb2.Timestamp
    end_date: _timestamp_pb2.Timestamp
    vehicle_type: str
    location: str
    def __init__(self, start_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., end_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., vehicle_type: _Optional[str] = ..., location: _Optional[str] = ...) -> None: ...

class GetAvailableVehiclesResponse(_message.Message):
    __slots__ = ("vehicles",)
    VEHICLES_FIELD_NUMBER: _ClassVar[int]
    vehicles: _containers.RepeatedCompositeFieldContainer[Vehicle]
    def __init__(self, vehicles: _Optional[_Iterable[_Union[Vehicle, _Mapping]]] = ...) -> None: ...

class ConfigureIntegrationRequest(_message.Message):
    __slots__ = ("tenant_token", "user_token", "region", "environment")
    TENANT_TOKEN_FIELD_NUMBER: _ClassVar[int]
    USER_TOKEN_FIELD_NUMBER: _ClassVar[int]
    REGION_FIELD_NUMBER: _ClassVar[int]
    ENVIRONMENT_FIELD_NUMBER: _ClassVar[int]
    tenant_token: str
    user_token: str
    region: str
    environment: str
    def __init__(self, tenant_token: _Optional[str] = ..., user_token: _Optional[str] = ..., region: _Optional[str] = ..., environment: _Optional[str] = ...) -> None: ...

class ConfigureIntegrationResponse(_message.Message):
    __slots__ = ("success", "message")
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    success: bool
    message: str
    def __init__(self, success: _Optional[bool] = ..., message: _Optional[str] = ...) -> None: ...

class RegisterWebhookRequest(_message.Message):
    __slots__ = ("website_url", "webhook_url", "webhook_secret", "webhook_events")
    WEBSITE_URL_FIELD_NUMBER: _ClassVar[int]
    WEBHOOK_URL_FIELD_NUMBER: _ClassVar[int]
    WEBHOOK_SECRET_FIELD_NUMBER: _ClassVar[int]
    WEBHOOK_EVENTS_FIELD_NUMBER: _ClassVar[int]
    website_url: str
    webhook_url: str
    webhook_secret: str
    webhook_events: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, website_url: _Optional[str] = ..., webhook_url: _Optional[str] = ..., webhook_secret: _Optional[str] = ..., webhook_events: _Optional[_Iterable[str]] = ...) -> None: ...

class RegisterWebhookResponse(_message.Message):
    __slots__ = ("success", "message", "website_id")
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    WEBSITE_ID_FIELD_NUMBER: _ClassVar[int]
    success: bool
    message: str
    website_id: str
    def __init__(self, success: _Optional[bool] = ..., message: _Optional[str] = ..., website_id: _Optional[str] = ...) -> None: ...

class WebhookNotificationRequest(_message.Message):
    __slots__ = ("event_type", "payload", "signature")
    EVENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    SIGNATURE_FIELD_NUMBER: _ClassVar[int]
    event_type: str
    payload: str
    signature: str
    def __init__(self, event_type: _Optional[str] = ..., payload: _Optional[str] = ..., signature: _Optional[str] = ...) -> None: ...

class WebhookNotificationResponse(_message.Message):
    __slots__ = ("success", "message")
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    success: bool
    message: str
    def __init__(self, success: _Optional[bool] = ..., message: _Optional[str] = ...) -> None: ...

class Vehicle(_message.Message):
    __slots__ = ("id", "make", "model", "year", "type", "license_plate", "vin", "odometer", "fuel_level", "status", "location", "daily_rate", "currency", "features", "image_url")
    ID_FIELD_NUMBER: _ClassVar[int]
    MAKE_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    YEAR_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    LICENSE_PLATE_FIELD_NUMBER: _ClassVar[int]
    VIN_FIELD_NUMBER: _ClassVar[int]
    ODOMETER_FIELD_NUMBER: _ClassVar[int]
    FUEL_LEVEL_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    DAILY_RATE_FIELD_NUMBER: _ClassVar[int]
    CURRENCY_FIELD_NUMBER: _ClassVar[int]
    FEATURES_FIELD_NUMBER: _ClassVar[int]
    IMAGE_URL_FIELD_NUMBER: _ClassVar[int]
    id: str
    make: str
    model: str
    year: int
    type: str
    license_plate: str
    vin: str
    odometer: int
    fuel_level: str
    status: str
    location: str
    daily_rate: float
    currency: str
    features: _containers.RepeatedScalarFieldContainer[str]
    image_url: str
    def __init__(self, id: _Optional[str] = ..., make: _Optional[str] = ..., model: _Optional[str] = ..., year: _Optional[int] = ..., type: _Optional[str] = ..., license_plate: _Optional[str] = ..., vin: _Optional[str] = ..., odometer: _Optional[int] = ..., fuel_level: _Optional[str] = ..., status: _Optional[str] = ..., location: _Optional[str] = ..., daily_rate: _Optional[float] = ..., currency: _Optional[str] = ..., features: _Optional[_Iterable[str]] = ..., image_url: _Optional[str] = ...) -> None: ...
