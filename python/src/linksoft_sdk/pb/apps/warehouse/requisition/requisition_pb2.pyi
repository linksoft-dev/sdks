import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.apps.estoque.produto import produto_pb2 as _produto_pb2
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
    STATUS_DRAFT: _ClassVar[Status]
    STATUS_PENDING_APPROVAL: _ClassVar[Status]
    STATUS_APPROVED: _ClassVar[Status]
    STATUS_PICKING: _ClassVar[Status]
    STATUS_READY: _ClassVar[Status]
    STATUS_PARTIALLY_DELIVERED: _ClassVar[Status]
    STATUS_DELIVERED: _ClassVar[Status]
    STATUS_REJECTED: _ClassVar[Status]
    STATUS_CANCELED: _ClassVar[Status]

class Priority(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PRIORITY_NORMAL: _ClassVar[Priority]
    PRIORITY_URGENT: _ClassVar[Priority]

class Confirmation(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONFIRMATION_UNSPECIFIED: _ClassVar[Confirmation]
    CONFIRMATION_RECORD: _ClassVar[Confirmation]
    CONFIRMATION_SIGNATURE: _ClassVar[Confirmation]
    CONFIRMATION_OWN_DEVICE: _ClassVar[Confirmation]

class Condition(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONDITION_UNSPECIFIED: _ClassVar[Condition]
    CONDITION_GOOD: _ClassVar[Condition]
    CONDITION_DAMAGED: _ClassVar[Condition]
    CONDITION_INCOMPLETE: _ClassVar[Condition]
    CONDITION_EXPIRED: _ClassVar[Condition]

class Disposition(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DISPOSITION_UNSPECIFIED: _ClassVar[Disposition]
    DISPOSITION_STOCK: _ClassVar[Disposition]
    DISPOSITION_QUARANTINE: _ClassVar[Disposition]
    DISPOSITION_MAINTENANCE: _ClassVar[Disposition]
    DISPOSITION_DISCARD: _ClassVar[Disposition]

class Action(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ACTION_UNSPECIFIED: _ClassVar[Action]
    ACTION_CREATED: _ClassVar[Action]
    ACTION_UPDATED: _ClassVar[Action]
    ACTION_SUBMITTED: _ClassVar[Action]
    ACTION_APPROVED: _ClassVar[Action]
    ACTION_REJECTED: _ClassVar[Action]
    ACTION_PICKING_STARTED: _ClassVar[Action]
    ACTION_READY: _ClassVar[Action]
    ACTION_DELIVERED: _ClassVar[Action]
    ACTION_RECEIPT_CONFIRMED: _ClassVar[Action]
    ACTION_RETURNED: _ClassVar[Action]
    ACTION_DELIVERY_REVERSED: _ClassVar[Action]
    ACTION_PENDING_CLOSED: _ClassVar[Action]
    ACTION_CANCELED: _ClassVar[Action]
    ACTION_RESERVATION_EXPIRED: _ClassVar[Action]
    ACTION_REOPENED: _ClassVar[Action]

class ConsumptionGroup(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONSUMPTION_GROUP_UNSPECIFIED: _ClassVar[ConsumptionGroup]
    CONSUMPTION_GROUP_COST_CENTER: _ClassVar[ConsumptionGroup]
    CONSUMPTION_GROUP_PROJECT: _ClassVar[ConsumptionGroup]
    CONSUMPTION_GROUP_SECTOR: _ClassVar[ConsumptionGroup]
    CONSUMPTION_GROUP_TEAM: _ClassVar[ConsumptionGroup]
    CONSUMPTION_GROUP_SERVICE_ORDER: _ClassVar[ConsumptionGroup]
    CONSUMPTION_GROUP_REQUESTER: _ClassVar[ConsumptionGroup]
    CONSUMPTION_GROUP_PRODUCT: _ClassVar[ConsumptionGroup]
    CONSUMPTION_GROUP_CATEGORY: _ClassVar[ConsumptionGroup]
    CONSUMPTION_GROUP_WAREHOUSE: _ClassVar[ConsumptionGroup]
STATUS_UNSPECIFIED: Status
STATUS_DRAFT: Status
STATUS_PENDING_APPROVAL: Status
STATUS_APPROVED: Status
STATUS_PICKING: Status
STATUS_READY: Status
STATUS_PARTIALLY_DELIVERED: Status
STATUS_DELIVERED: Status
STATUS_REJECTED: Status
STATUS_CANCELED: Status
PRIORITY_NORMAL: Priority
PRIORITY_URGENT: Priority
CONFIRMATION_UNSPECIFIED: Confirmation
CONFIRMATION_RECORD: Confirmation
CONFIRMATION_SIGNATURE: Confirmation
CONFIRMATION_OWN_DEVICE: Confirmation
CONDITION_UNSPECIFIED: Condition
CONDITION_GOOD: Condition
CONDITION_DAMAGED: Condition
CONDITION_INCOMPLETE: Condition
CONDITION_EXPIRED: Condition
DISPOSITION_UNSPECIFIED: Disposition
DISPOSITION_STOCK: Disposition
DISPOSITION_QUARANTINE: Disposition
DISPOSITION_MAINTENANCE: Disposition
DISPOSITION_DISCARD: Disposition
ACTION_UNSPECIFIED: Action
ACTION_CREATED: Action
ACTION_UPDATED: Action
ACTION_SUBMITTED: Action
ACTION_APPROVED: Action
ACTION_REJECTED: Action
ACTION_PICKING_STARTED: Action
ACTION_READY: Action
ACTION_DELIVERED: Action
ACTION_RECEIPT_CONFIRMED: Action
ACTION_RETURNED: Action
ACTION_DELIVERY_REVERSED: Action
ACTION_PENDING_CLOSED: Action
ACTION_CANCELED: Action
ACTION_RESERVATION_EXPIRED: Action
ACTION_REOPENED: Action
CONSUMPTION_GROUP_UNSPECIFIED: ConsumptionGroup
CONSUMPTION_GROUP_COST_CENTER: ConsumptionGroup
CONSUMPTION_GROUP_PROJECT: ConsumptionGroup
CONSUMPTION_GROUP_SECTOR: ConsumptionGroup
CONSUMPTION_GROUP_TEAM: ConsumptionGroup
CONSUMPTION_GROUP_SERVICE_ORDER: ConsumptionGroup
CONSUMPTION_GROUP_REQUESTER: ConsumptionGroup
CONSUMPTION_GROUP_PRODUCT: ConsumptionGroup
CONSUMPTION_GROUP_CATEGORY: ConsumptionGroup
CONSUMPTION_GROUP_WAREHOUSE: ConsumptionGroup

class Item(_message.Message):
    __slots__ = ("id", "product_id", "variation_product_id", "product_name", "product_code", "unit", "category_id", "category_name", "control_type", "requires_approval", "quantity", "notes", "approved_quantity", "reserved_quantity", "delivered_quantity", "restocked_quantity", "closed_quantity", "pending_quantity", "unit_cost", "available_quantity", "shortage", "decision_reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    VARIATION_PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_NAME_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_CODE_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_ID_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_NAME_FIELD_NUMBER: _ClassVar[int]
    CONTROL_TYPE_FIELD_NUMBER: _ClassVar[int]
    REQUIRES_APPROVAL_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    APPROVED_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    RESERVED_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    DELIVERED_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    RESTOCKED_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    CLOSED_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    PENDING_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    UNIT_COST_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    SHORTAGE_FIELD_NUMBER: _ClassVar[int]
    DECISION_REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    product_id: str
    variation_product_id: str
    product_name: str
    product_code: str
    unit: str
    category_id: str
    category_name: str
    control_type: _produto_pb2.ControlType
    requires_approval: bool
    quantity: float
    notes: str
    approved_quantity: float
    reserved_quantity: float
    delivered_quantity: float
    restocked_quantity: float
    closed_quantity: float
    pending_quantity: float
    unit_cost: float
    available_quantity: float
    shortage: bool
    decision_reason: str
    def __init__(self, id: _Optional[str] = ..., product_id: _Optional[str] = ..., variation_product_id: _Optional[str] = ..., product_name: _Optional[str] = ..., product_code: _Optional[str] = ..., unit: _Optional[str] = ..., category_id: _Optional[str] = ..., category_name: _Optional[str] = ..., control_type: _Optional[_Union[_produto_pb2.ControlType, str]] = ..., requires_approval: _Optional[bool] = ..., quantity: _Optional[float] = ..., notes: _Optional[str] = ..., approved_quantity: _Optional[float] = ..., reserved_quantity: _Optional[float] = ..., delivered_quantity: _Optional[float] = ..., restocked_quantity: _Optional[float] = ..., closed_quantity: _Optional[float] = ..., pending_quantity: _Optional[float] = ..., unit_cost: _Optional[float] = ..., available_quantity: _Optional[float] = ..., shortage: _Optional[bool] = ..., decision_reason: _Optional[str] = ...) -> None: ...

class DeliveryItem(_message.Message):
    __slots__ = ("id", "item_id", "product_id", "variation_product_id", "product_name", "unit", "category_id", "category_name", "control_type", "quantity", "unit_cost", "batch_id", "batch_number", "serial_ids", "serial_numbers", "due_at", "returned_quantity", "restocked_quantity")
    ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    VARIATION_PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_NAME_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_ID_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_NAME_FIELD_NUMBER: _ClassVar[int]
    CONTROL_TYPE_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    UNIT_COST_FIELD_NUMBER: _ClassVar[int]
    BATCH_ID_FIELD_NUMBER: _ClassVar[int]
    BATCH_NUMBER_FIELD_NUMBER: _ClassVar[int]
    SERIAL_IDS_FIELD_NUMBER: _ClassVar[int]
    SERIAL_NUMBERS_FIELD_NUMBER: _ClassVar[int]
    DUE_AT_FIELD_NUMBER: _ClassVar[int]
    RETURNED_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    RESTOCKED_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    id: str
    item_id: str
    product_id: str
    variation_product_id: str
    product_name: str
    unit: str
    category_id: str
    category_name: str
    control_type: _produto_pb2.ControlType
    quantity: float
    unit_cost: float
    batch_id: str
    batch_number: str
    serial_ids: _containers.RepeatedScalarFieldContainer[str]
    serial_numbers: _containers.RepeatedScalarFieldContainer[str]
    due_at: _timestamp_pb2.Timestamp
    returned_quantity: float
    restocked_quantity: float
    def __init__(self, id: _Optional[str] = ..., item_id: _Optional[str] = ..., product_id: _Optional[str] = ..., variation_product_id: _Optional[str] = ..., product_name: _Optional[str] = ..., unit: _Optional[str] = ..., category_id: _Optional[str] = ..., category_name: _Optional[str] = ..., control_type: _Optional[_Union[_produto_pb2.ControlType, str]] = ..., quantity: _Optional[float] = ..., unit_cost: _Optional[float] = ..., batch_id: _Optional[str] = ..., batch_number: _Optional[str] = ..., serial_ids: _Optional[_Iterable[str]] = ..., serial_numbers: _Optional[_Iterable[str]] = ..., due_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., returned_quantity: _Optional[float] = ..., restocked_quantity: _Optional[float] = ...) -> None: ...

class ReturnItem(_message.Message):
    __slots__ = ("delivery_item_id", "quantity", "condition", "disposition", "serial_ids", "notes", "photo_file_ids")
    DELIVERY_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    CONDITION_FIELD_NUMBER: _ClassVar[int]
    DISPOSITION_FIELD_NUMBER: _ClassVar[int]
    SERIAL_IDS_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    PHOTO_FILE_IDS_FIELD_NUMBER: _ClassVar[int]
    delivery_item_id: str
    quantity: float
    condition: Condition
    disposition: Disposition
    serial_ids: _containers.RepeatedScalarFieldContainer[str]
    notes: str
    photo_file_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, delivery_item_id: _Optional[str] = ..., quantity: _Optional[float] = ..., condition: _Optional[_Union[Condition, str]] = ..., disposition: _Optional[_Union[Disposition, str]] = ..., serial_ids: _Optional[_Iterable[str]] = ..., notes: _Optional[str] = ..., photo_file_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class Return(_message.Message):
    __slots__ = ("id", "number", "returned_at", "received_by_id", "received_by_name", "returned_by_name", "items", "notes", "request_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    RETURNED_AT_FIELD_NUMBER: _ClassVar[int]
    RECEIVED_BY_ID_FIELD_NUMBER: _ClassVar[int]
    RECEIVED_BY_NAME_FIELD_NUMBER: _ClassVar[int]
    RETURNED_BY_NAME_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    number: int
    returned_at: _timestamp_pb2.Timestamp
    received_by_id: str
    received_by_name: str
    returned_by_name: str
    items: _containers.RepeatedCompositeFieldContainer[ReturnItem]
    notes: str
    request_id: str
    def __init__(self, id: _Optional[str] = ..., number: _Optional[int] = ..., returned_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., received_by_id: _Optional[str] = ..., received_by_name: _Optional[str] = ..., returned_by_name: _Optional[str] = ..., items: _Optional[_Iterable[_Union[ReturnItem, _Mapping]]] = ..., notes: _Optional[str] = ..., request_id: _Optional[str] = ...) -> None: ...

class Delivery(_message.Message):
    __slots__ = ("id", "number", "delivered_at", "delivered_by_id", "delivered_by_name", "receiver_id", "receiver_name", "confirmation", "confirmed", "confirmed_at", "confirmed_by_id", "confirmed_by_name", "signature_file_id", "items", "notes", "request_id", "reversed", "reversed_at", "reversed_by_id", "reversed_by_name", "reversal_reason", "returns")
    ID_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    DELIVERED_AT_FIELD_NUMBER: _ClassVar[int]
    DELIVERED_BY_ID_FIELD_NUMBER: _ClassVar[int]
    DELIVERED_BY_NAME_FIELD_NUMBER: _ClassVar[int]
    RECEIVER_ID_FIELD_NUMBER: _ClassVar[int]
    RECEIVER_NAME_FIELD_NUMBER: _ClassVar[int]
    CONFIRMATION_FIELD_NUMBER: _ClassVar[int]
    CONFIRMED_FIELD_NUMBER: _ClassVar[int]
    CONFIRMED_AT_FIELD_NUMBER: _ClassVar[int]
    CONFIRMED_BY_ID_FIELD_NUMBER: _ClassVar[int]
    CONFIRMED_BY_NAME_FIELD_NUMBER: _ClassVar[int]
    SIGNATURE_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    REVERSED_FIELD_NUMBER: _ClassVar[int]
    REVERSED_AT_FIELD_NUMBER: _ClassVar[int]
    REVERSED_BY_ID_FIELD_NUMBER: _ClassVar[int]
    REVERSED_BY_NAME_FIELD_NUMBER: _ClassVar[int]
    REVERSAL_REASON_FIELD_NUMBER: _ClassVar[int]
    RETURNS_FIELD_NUMBER: _ClassVar[int]
    id: str
    number: int
    delivered_at: _timestamp_pb2.Timestamp
    delivered_by_id: str
    delivered_by_name: str
    receiver_id: str
    receiver_name: str
    confirmation: Confirmation
    confirmed: bool
    confirmed_at: _timestamp_pb2.Timestamp
    confirmed_by_id: str
    confirmed_by_name: str
    signature_file_id: str
    items: _containers.RepeatedCompositeFieldContainer[DeliveryItem]
    notes: str
    request_id: str
    reversed: bool
    reversed_at: _timestamp_pb2.Timestamp
    reversed_by_id: str
    reversed_by_name: str
    reversal_reason: str
    returns: _containers.RepeatedCompositeFieldContainer[Return]
    def __init__(self, id: _Optional[str] = ..., number: _Optional[int] = ..., delivered_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., delivered_by_id: _Optional[str] = ..., delivered_by_name: _Optional[str] = ..., receiver_id: _Optional[str] = ..., receiver_name: _Optional[str] = ..., confirmation: _Optional[_Union[Confirmation, str]] = ..., confirmed: _Optional[bool] = ..., confirmed_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., confirmed_by_id: _Optional[str] = ..., confirmed_by_name: _Optional[str] = ..., signature_file_id: _Optional[str] = ..., items: _Optional[_Iterable[_Union[DeliveryItem, _Mapping]]] = ..., notes: _Optional[str] = ..., request_id: _Optional[str] = ..., reversed: _Optional[bool] = ..., reversed_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., reversed_by_id: _Optional[str] = ..., reversed_by_name: _Optional[str] = ..., reversal_reason: _Optional[str] = ..., returns: _Optional[_Iterable[_Union[Return, _Mapping]]] = ...) -> None: ...

class Event(_message.Message):
    __slots__ = ("at", "user_id", "user_name", "action", "note")
    AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    action: Action
    note: str
    def __init__(self, at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., action: _Optional[_Union[Action, str]] = ..., note: _Optional[str] = ...) -> None: ...

class Requisition(_message.Message):
    __slots__ = ("fields", "id", "created_at", "updated_at", "user_id", "user_name", "number", "status", "request_id", "warehouse_id", "warehouse_name", "requester_id", "requester_name", "cost_center_id", "cost_center_name", "project_id", "project_name", "sector_id", "sector_name", "team_id", "team_name", "service_order_id", "service_order_number", "needed_at", "purpose", "priority", "urgency_reason", "notes", "attachment_file_ids", "items", "deliveries", "history", "counter", "total_value", "submitted_at", "approver_id", "approver_name", "decided_at", "decision_note", "auto_approved", "responsible_user_ids", "reserved_until", "has_reservation", "last_delivery_at", "open_loan", "loan_due_at", "queue_key", "cancel_reason")
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_NAME_FIELD_NUMBER: _ClassVar[int]
    REQUESTER_ID_FIELD_NUMBER: _ClassVar[int]
    REQUESTER_NAME_FIELD_NUMBER: _ClassVar[int]
    COST_CENTER_ID_FIELD_NUMBER: _ClassVar[int]
    COST_CENTER_NAME_FIELD_NUMBER: _ClassVar[int]
    PROJECT_ID_FIELD_NUMBER: _ClassVar[int]
    PROJECT_NAME_FIELD_NUMBER: _ClassVar[int]
    SECTOR_ID_FIELD_NUMBER: _ClassVar[int]
    SECTOR_NAME_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_NAME_FIELD_NUMBER: _ClassVar[int]
    SERVICE_ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_ORDER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    NEEDED_AT_FIELD_NUMBER: _ClassVar[int]
    PURPOSE_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_FIELD_NUMBER: _ClassVar[int]
    URGENCY_REASON_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENT_FILE_IDS_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    DELIVERIES_FIELD_NUMBER: _ClassVar[int]
    HISTORY_FIELD_NUMBER: _ClassVar[int]
    COUNTER_FIELD_NUMBER: _ClassVar[int]
    TOTAL_VALUE_FIELD_NUMBER: _ClassVar[int]
    SUBMITTED_AT_FIELD_NUMBER: _ClassVar[int]
    APPROVER_ID_FIELD_NUMBER: _ClassVar[int]
    APPROVER_NAME_FIELD_NUMBER: _ClassVar[int]
    DECIDED_AT_FIELD_NUMBER: _ClassVar[int]
    DECISION_NOTE_FIELD_NUMBER: _ClassVar[int]
    AUTO_APPROVED_FIELD_NUMBER: _ClassVar[int]
    RESPONSIBLE_USER_IDS_FIELD_NUMBER: _ClassVar[int]
    RESERVED_UNTIL_FIELD_NUMBER: _ClassVar[int]
    HAS_RESERVATION_FIELD_NUMBER: _ClassVar[int]
    LAST_DELIVERY_AT_FIELD_NUMBER: _ClassVar[int]
    OPEN_LOAN_FIELD_NUMBER: _ClassVar[int]
    LOAN_DUE_AT_FIELD_NUMBER: _ClassVar[int]
    QUEUE_KEY_FIELD_NUMBER: _ClassVar[int]
    CANCEL_REASON_FIELD_NUMBER: _ClassVar[int]
    fields: _metadata_pb2.BasicFields
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    number: int
    status: Status
    request_id: str
    warehouse_id: str
    warehouse_name: str
    requester_id: str
    requester_name: str
    cost_center_id: str
    cost_center_name: str
    project_id: str
    project_name: str
    sector_id: str
    sector_name: str
    team_id: str
    team_name: str
    service_order_id: str
    service_order_number: str
    needed_at: _timestamp_pb2.Timestamp
    purpose: str
    priority: Priority
    urgency_reason: str
    notes: str
    attachment_file_ids: _containers.RepeatedScalarFieldContainer[str]
    items: _containers.RepeatedCompositeFieldContainer[Item]
    deliveries: _containers.RepeatedCompositeFieldContainer[Delivery]
    history: _containers.RepeatedCompositeFieldContainer[Event]
    counter: bool
    total_value: float
    submitted_at: _timestamp_pb2.Timestamp
    approver_id: str
    approver_name: str
    decided_at: _timestamp_pb2.Timestamp
    decision_note: str
    auto_approved: bool
    responsible_user_ids: _containers.RepeatedScalarFieldContainer[str]
    reserved_until: _timestamp_pb2.Timestamp
    has_reservation: bool
    last_delivery_at: _timestamp_pb2.Timestamp
    open_loan: bool
    loan_due_at: _timestamp_pb2.Timestamp
    queue_key: str
    cancel_reason: str
    def __init__(self, fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., number: _Optional[int] = ..., status: _Optional[_Union[Status, str]] = ..., request_id: _Optional[str] = ..., warehouse_id: _Optional[str] = ..., warehouse_name: _Optional[str] = ..., requester_id: _Optional[str] = ..., requester_name: _Optional[str] = ..., cost_center_id: _Optional[str] = ..., cost_center_name: _Optional[str] = ..., project_id: _Optional[str] = ..., project_name: _Optional[str] = ..., sector_id: _Optional[str] = ..., sector_name: _Optional[str] = ..., team_id: _Optional[str] = ..., team_name: _Optional[str] = ..., service_order_id: _Optional[str] = ..., service_order_number: _Optional[str] = ..., needed_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., purpose: _Optional[str] = ..., priority: _Optional[_Union[Priority, str]] = ..., urgency_reason: _Optional[str] = ..., notes: _Optional[str] = ..., attachment_file_ids: _Optional[_Iterable[str]] = ..., items: _Optional[_Iterable[_Union[Item, _Mapping]]] = ..., deliveries: _Optional[_Iterable[_Union[Delivery, _Mapping]]] = ..., history: _Optional[_Iterable[_Union[Event, _Mapping]]] = ..., counter: _Optional[bool] = ..., total_value: _Optional[float] = ..., submitted_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., approver_id: _Optional[str] = ..., approver_name: _Optional[str] = ..., decided_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., decision_note: _Optional[str] = ..., auto_approved: _Optional[bool] = ..., responsible_user_ids: _Optional[_Iterable[str]] = ..., reserved_until: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., has_reservation: _Optional[bool] = ..., last_delivery_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., open_loan: _Optional[bool] = ..., loan_due_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., queue_key: _Optional[str] = ..., cancel_reason: _Optional[str] = ...) -> None: ...

class CreateRequisitionRequest(_message.Message):
    __slots__ = ("requisition",)
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    requisition: Requisition
    def __init__(self, requisition: _Optional[_Union[Requisition, _Mapping]] = ...) -> None: ...

class CreateRequisitionResponse(_message.Message):
    __slots__ = ("requisition",)
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    requisition: Requisition
    def __init__(self, requisition: _Optional[_Union[Requisition, _Mapping]] = ...) -> None: ...

class UpdateRequisitionRequest(_message.Message):
    __slots__ = ("id", "requisition", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    requisition: Requisition
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., requisition: _Optional[_Union[Requisition, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateRequisitionResponse(_message.Message):
    __slots__ = ("requisition",)
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    requisition: Requisition
    def __init__(self, requisition: _Optional[_Union[Requisition, _Mapping]] = ...) -> None: ...

class DeleteRequisitionRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteRequisitionResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetRequisitionRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetRequisitionResponse(_message.Message):
    __slots__ = ("requisition",)
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    requisition: Requisition
    def __init__(self, requisition: _Optional[_Union[Requisition, _Mapping]] = ...) -> None: ...

class ListRequisitionRequest(_message.Message):
    __slots__ = ("ids", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListFulfillmentRequest(_message.Message):
    __slots__ = ("ids", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListFulfillmentResponse(_message.Message):
    __slots__ = ("requisition_list",)
    REQUISITION_LIST_FIELD_NUMBER: _ClassVar[int]
    requisition_list: _containers.RepeatedCompositeFieldContainer[Requisition]
    def __init__(self, requisition_list: _Optional[_Iterable[_Union[Requisition, _Mapping]]] = ...) -> None: ...

class ListPendingApprovalsRequest(_message.Message):
    __slots__ = ("filter",)
    FILTER_FIELD_NUMBER: _ClassVar[int]
    filter: _filter_pb2.Filter
    def __init__(self, filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListPendingApprovalsResponse(_message.Message):
    __slots__ = ("requisition_list",)
    REQUISITION_LIST_FIELD_NUMBER: _ClassVar[int]
    requisition_list: _containers.RepeatedCompositeFieldContainer[Requisition]
    def __init__(self, requisition_list: _Optional[_Iterable[_Union[Requisition, _Mapping]]] = ...) -> None: ...

class ListRequisitionResponse(_message.Message):
    __slots__ = ("requisition_list",)
    REQUISITION_LIST_FIELD_NUMBER: _ClassVar[int]
    requisition_list: _containers.RepeatedCompositeFieldContainer[Requisition]
    def __init__(self, requisition_list: _Optional[_Iterable[_Union[Requisition, _Mapping]]] = ...) -> None: ...

class SubmitRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class SubmitResponse(_message.Message):
    __slots__ = ("requisition",)
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    requisition: Requisition
    def __init__(self, requisition: _Optional[_Union[Requisition, _Mapping]] = ...) -> None: ...

class ItemDecision(_message.Message):
    __slots__ = ("item_id", "approved_quantity", "reason")
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    APPROVED_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    item_id: str
    approved_quantity: float
    reason: str
    def __init__(self, item_id: _Optional[str] = ..., approved_quantity: _Optional[float] = ..., reason: _Optional[str] = ...) -> None: ...

class ApproveRequest(_message.Message):
    __slots__ = ("id", "items", "note")
    ID_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    id: str
    items: _containers.RepeatedCompositeFieldContainer[ItemDecision]
    note: str
    def __init__(self, id: _Optional[str] = ..., items: _Optional[_Iterable[_Union[ItemDecision, _Mapping]]] = ..., note: _Optional[str] = ...) -> None: ...

class ApproveResponse(_message.Message):
    __slots__ = ("requisition",)
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    requisition: Requisition
    def __init__(self, requisition: _Optional[_Union[Requisition, _Mapping]] = ...) -> None: ...

class RejectRequest(_message.Message):
    __slots__ = ("id", "reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    reason: str
    def __init__(self, id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class RejectResponse(_message.Message):
    __slots__ = ("requisition",)
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    requisition: Requisition
    def __init__(self, requisition: _Optional[_Union[Requisition, _Mapping]] = ...) -> None: ...

class ReopenRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class ReopenResponse(_message.Message):
    __slots__ = ("requisition",)
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    requisition: Requisition
    def __init__(self, requisition: _Optional[_Union[Requisition, _Mapping]] = ...) -> None: ...

class CancelRequest(_message.Message):
    __slots__ = ("id", "reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    reason: str
    def __init__(self, id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class CancelResponse(_message.Message):
    __slots__ = ("requisition",)
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    requisition: Requisition
    def __init__(self, requisition: _Optional[_Union[Requisition, _Mapping]] = ...) -> None: ...

class StartPickingRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class StartPickingResponse(_message.Message):
    __slots__ = ("requisition",)
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    requisition: Requisition
    def __init__(self, requisition: _Optional[_Union[Requisition, _Mapping]] = ...) -> None: ...

class MarkReadyRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class MarkReadyResponse(_message.Message):
    __slots__ = ("requisition",)
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    requisition: Requisition
    def __init__(self, requisition: _Optional[_Union[Requisition, _Mapping]] = ...) -> None: ...

class DeliverItem(_message.Message):
    __slots__ = ("item_id", "quantity", "batch_id", "serial_ids", "due_at")
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    BATCH_ID_FIELD_NUMBER: _ClassVar[int]
    SERIAL_IDS_FIELD_NUMBER: _ClassVar[int]
    DUE_AT_FIELD_NUMBER: _ClassVar[int]
    item_id: str
    quantity: float
    batch_id: str
    serial_ids: _containers.RepeatedScalarFieldContainer[str]
    due_at: _timestamp_pb2.Timestamp
    def __init__(self, item_id: _Optional[str] = ..., quantity: _Optional[float] = ..., batch_id: _Optional[str] = ..., serial_ids: _Optional[_Iterable[str]] = ..., due_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class DeliverRequest(_message.Message):
    __slots__ = ("id", "request_id", "items", "receiver_id", "receiver_name", "signature_file_id", "notes")
    ID_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    RECEIVER_ID_FIELD_NUMBER: _ClassVar[int]
    RECEIVER_NAME_FIELD_NUMBER: _ClassVar[int]
    SIGNATURE_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    id: str
    request_id: str
    items: _containers.RepeatedCompositeFieldContainer[DeliverItem]
    receiver_id: str
    receiver_name: str
    signature_file_id: str
    notes: str
    def __init__(self, id: _Optional[str] = ..., request_id: _Optional[str] = ..., items: _Optional[_Iterable[_Union[DeliverItem, _Mapping]]] = ..., receiver_id: _Optional[str] = ..., receiver_name: _Optional[str] = ..., signature_file_id: _Optional[str] = ..., notes: _Optional[str] = ...) -> None: ...

class DeliverResponse(_message.Message):
    __slots__ = ("requisition", "delivery")
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_FIELD_NUMBER: _ClassVar[int]
    requisition: Requisition
    delivery: Delivery
    def __init__(self, requisition: _Optional[_Union[Requisition, _Mapping]] = ..., delivery: _Optional[_Union[Delivery, _Mapping]] = ...) -> None: ...

class CounterItem(_message.Message):
    __slots__ = ("product_id", "variation_product_id", "quantity", "batch_id", "serial_ids", "due_at", "notes")
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    VARIATION_PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    BATCH_ID_FIELD_NUMBER: _ClassVar[int]
    SERIAL_IDS_FIELD_NUMBER: _ClassVar[int]
    DUE_AT_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    variation_product_id: str
    quantity: float
    batch_id: str
    serial_ids: _containers.RepeatedScalarFieldContainer[str]
    due_at: _timestamp_pb2.Timestamp
    notes: str
    def __init__(self, product_id: _Optional[str] = ..., variation_product_id: _Optional[str] = ..., quantity: _Optional[float] = ..., batch_id: _Optional[str] = ..., serial_ids: _Optional[_Iterable[str]] = ..., due_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., notes: _Optional[str] = ...) -> None: ...

class CounterDeliveryRequest(_message.Message):
    __slots__ = ("requisition", "items", "receiver_id", "receiver_name", "signature_file_id")
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    RECEIVER_ID_FIELD_NUMBER: _ClassVar[int]
    RECEIVER_NAME_FIELD_NUMBER: _ClassVar[int]
    SIGNATURE_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    requisition: Requisition
    items: _containers.RepeatedCompositeFieldContainer[CounterItem]
    receiver_id: str
    receiver_name: str
    signature_file_id: str
    def __init__(self, requisition: _Optional[_Union[Requisition, _Mapping]] = ..., items: _Optional[_Iterable[_Union[CounterItem, _Mapping]]] = ..., receiver_id: _Optional[str] = ..., receiver_name: _Optional[str] = ..., signature_file_id: _Optional[str] = ...) -> None: ...

class CounterDeliveryResponse(_message.Message):
    __slots__ = ("requisition", "delivery")
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_FIELD_NUMBER: _ClassVar[int]
    requisition: Requisition
    delivery: Delivery
    def __init__(self, requisition: _Optional[_Union[Requisition, _Mapping]] = ..., delivery: _Optional[_Union[Delivery, _Mapping]] = ...) -> None: ...

class ConfirmReceiptRequest(_message.Message):
    __slots__ = ("id", "delivery_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    delivery_id: str
    def __init__(self, id: _Optional[str] = ..., delivery_id: _Optional[str] = ...) -> None: ...

class ConfirmReceiptResponse(_message.Message):
    __slots__ = ("requisition",)
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    requisition: Requisition
    def __init__(self, requisition: _Optional[_Union[Requisition, _Mapping]] = ...) -> None: ...

class ClosePendingRequest(_message.Message):
    __slots__ = ("id", "reason", "item_ids")
    ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    ITEM_IDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    reason: str
    item_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., reason: _Optional[str] = ..., item_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class ClosePendingResponse(_message.Message):
    __slots__ = ("requisition",)
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    requisition: Requisition
    def __init__(self, requisition: _Optional[_Union[Requisition, _Mapping]] = ...) -> None: ...

class ReverseDeliveryRequest(_message.Message):
    __slots__ = ("id", "delivery_id", "reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    delivery_id: str
    reason: str
    def __init__(self, id: _Optional[str] = ..., delivery_id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class ReverseDeliveryResponse(_message.Message):
    __slots__ = ("requisition",)
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    requisition: Requisition
    def __init__(self, requisition: _Optional[_Union[Requisition, _Mapping]] = ...) -> None: ...

class ReturnRequest(_message.Message):
    __slots__ = ("id", "delivery_id", "request_id", "items", "returned_by_name", "notes")
    ID_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_ID_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    RETURNED_BY_NAME_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    id: str
    delivery_id: str
    request_id: str
    items: _containers.RepeatedCompositeFieldContainer[ReturnItem]
    returned_by_name: str
    notes: str
    def __init__(self, id: _Optional[str] = ..., delivery_id: _Optional[str] = ..., request_id: _Optional[str] = ..., items: _Optional[_Iterable[_Union[ReturnItem, _Mapping]]] = ..., returned_by_name: _Optional[str] = ..., notes: _Optional[str] = ...) -> None: ...

class ReturnResponse(_message.Message):
    __slots__ = ("requisition",)
    REQUISITION_FIELD_NUMBER: _ClassVar[int]
    RETURN_FIELD_NUMBER: _ClassVar[int]
    requisition: Requisition
    def __init__(self, requisition: _Optional[_Union[Requisition, _Mapping]] = ..., **kwargs) -> None: ...

class ListLoansRequest(_message.Message):
    __slots__ = ("receiver_id", "product_id", "warehouse_id", "cost_center_id", "project_id", "sector_id", "team_id", "only_overdue")
    RECEIVER_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    COST_CENTER_ID_FIELD_NUMBER: _ClassVar[int]
    PROJECT_ID_FIELD_NUMBER: _ClassVar[int]
    SECTOR_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    ONLY_OVERDUE_FIELD_NUMBER: _ClassVar[int]
    receiver_id: str
    product_id: str
    warehouse_id: str
    cost_center_id: str
    project_id: str
    sector_id: str
    team_id: str
    only_overdue: bool
    def __init__(self, receiver_id: _Optional[str] = ..., product_id: _Optional[str] = ..., warehouse_id: _Optional[str] = ..., cost_center_id: _Optional[str] = ..., project_id: _Optional[str] = ..., sector_id: _Optional[str] = ..., team_id: _Optional[str] = ..., only_overdue: _Optional[bool] = ...) -> None: ...

class Loan(_message.Message):
    __slots__ = ("requisition_id", "requisition_number", "delivery_id", "delivery_number", "delivery_item_id", "product_id", "variation_product_id", "product_name", "unit", "serial_numbers", "quantity", "delivered_at", "due_at", "overdue", "receiver_id", "receiver_name", "warehouse_id", "warehouse_name", "cost_center_name", "project_name", "sector_name", "team_name")
    REQUISITION_ID_FIELD_NUMBER: _ClassVar[int]
    REQUISITION_NUMBER_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_ID_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_NUMBER_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    VARIATION_PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_NAME_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    SERIAL_NUMBERS_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    DELIVERED_AT_FIELD_NUMBER: _ClassVar[int]
    DUE_AT_FIELD_NUMBER: _ClassVar[int]
    OVERDUE_FIELD_NUMBER: _ClassVar[int]
    RECEIVER_ID_FIELD_NUMBER: _ClassVar[int]
    RECEIVER_NAME_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_NAME_FIELD_NUMBER: _ClassVar[int]
    COST_CENTER_NAME_FIELD_NUMBER: _ClassVar[int]
    PROJECT_NAME_FIELD_NUMBER: _ClassVar[int]
    SECTOR_NAME_FIELD_NUMBER: _ClassVar[int]
    TEAM_NAME_FIELD_NUMBER: _ClassVar[int]
    requisition_id: str
    requisition_number: int
    delivery_id: str
    delivery_number: int
    delivery_item_id: str
    product_id: str
    variation_product_id: str
    product_name: str
    unit: str
    serial_numbers: _containers.RepeatedScalarFieldContainer[str]
    quantity: float
    delivered_at: _timestamp_pb2.Timestamp
    due_at: _timestamp_pb2.Timestamp
    overdue: bool
    receiver_id: str
    receiver_name: str
    warehouse_id: str
    warehouse_name: str
    cost_center_name: str
    project_name: str
    sector_name: str
    team_name: str
    def __init__(self, requisition_id: _Optional[str] = ..., requisition_number: _Optional[int] = ..., delivery_id: _Optional[str] = ..., delivery_number: _Optional[int] = ..., delivery_item_id: _Optional[str] = ..., product_id: _Optional[str] = ..., variation_product_id: _Optional[str] = ..., product_name: _Optional[str] = ..., unit: _Optional[str] = ..., serial_numbers: _Optional[_Iterable[str]] = ..., quantity: _Optional[float] = ..., delivered_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., due_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., overdue: _Optional[bool] = ..., receiver_id: _Optional[str] = ..., receiver_name: _Optional[str] = ..., warehouse_id: _Optional[str] = ..., warehouse_name: _Optional[str] = ..., cost_center_name: _Optional[str] = ..., project_name: _Optional[str] = ..., sector_name: _Optional[str] = ..., team_name: _Optional[str] = ...) -> None: ...

class ListLoansResponse(_message.Message):
    __slots__ = ("loans",)
    LOANS_FIELD_NUMBER: _ClassVar[int]
    loans: _containers.RepeatedCompositeFieldContainer[Loan]
    def __init__(self, loans: _Optional[_Iterable[_Union[Loan, _Mapping]]] = ...) -> None: ...

class ConsumptionRequest(_message.Message):
    __slots__ = ("start_date", "end_date", "group_by", "warehouse_id", "cost_center_id", "project_id", "sector_id", "team_id", "product_id")
    START_DATE_FIELD_NUMBER: _ClassVar[int]
    END_DATE_FIELD_NUMBER: _ClassVar[int]
    GROUP_BY_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    COST_CENTER_ID_FIELD_NUMBER: _ClassVar[int]
    PROJECT_ID_FIELD_NUMBER: _ClassVar[int]
    SECTOR_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    start_date: _timestamp_pb2.Timestamp
    end_date: _timestamp_pb2.Timestamp
    group_by: ConsumptionGroup
    warehouse_id: str
    cost_center_id: str
    project_id: str
    sector_id: str
    team_id: str
    product_id: str
    def __init__(self, start_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., end_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., group_by: _Optional[_Union[ConsumptionGroup, str]] = ..., warehouse_id: _Optional[str] = ..., cost_center_id: _Optional[str] = ..., project_id: _Optional[str] = ..., sector_id: _Optional[str] = ..., team_id: _Optional[str] = ..., product_id: _Optional[str] = ...) -> None: ...

class ConsumptionRow(_message.Message):
    __slots__ = ("key", "name", "quantity", "value", "deliveries")
    KEY_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    DELIVERIES_FIELD_NUMBER: _ClassVar[int]
    key: str
    name: str
    quantity: float
    value: float
    deliveries: int
    def __init__(self, key: _Optional[str] = ..., name: _Optional[str] = ..., quantity: _Optional[float] = ..., value: _Optional[float] = ..., deliveries: _Optional[int] = ...) -> None: ...

class ConsumptionResponse(_message.Message):
    __slots__ = ("rows", "total_value")
    ROWS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_VALUE_FIELD_NUMBER: _ClassVar[int]
    rows: _containers.RepeatedCompositeFieldContainer[ConsumptionRow]
    total_value: float
    def __init__(self, rows: _Optional[_Iterable[_Union[ConsumptionRow, _Mapping]]] = ..., total_value: _Optional[float] = ...) -> None: ...

class OverviewRequest(_message.Message):
    __slots__ = ("warehouse_id",)
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    warehouse_id: str
    def __init__(self, warehouse_id: _Optional[str] = ...) -> None: ...

class OverviewResponse(_message.Message):
    __slots__ = ("pending_approval", "approved", "picking", "ready", "partially_delivered", "to_approve", "open_loans", "overdue_loans")
    PENDING_APPROVAL_FIELD_NUMBER: _ClassVar[int]
    APPROVED_FIELD_NUMBER: _ClassVar[int]
    PICKING_FIELD_NUMBER: _ClassVar[int]
    READY_FIELD_NUMBER: _ClassVar[int]
    PARTIALLY_DELIVERED_FIELD_NUMBER: _ClassVar[int]
    TO_APPROVE_FIELD_NUMBER: _ClassVar[int]
    OPEN_LOANS_FIELD_NUMBER: _ClassVar[int]
    OVERDUE_LOANS_FIELD_NUMBER: _ClassVar[int]
    pending_approval: int
    approved: int
    picking: int
    ready: int
    partially_delivered: int
    to_approve: int
    open_loans: int
    overdue_loans: int
    def __init__(self, pending_approval: _Optional[int] = ..., approved: _Optional[int] = ..., picking: _Optional[int] = ..., ready: _Optional[int] = ..., partially_delivered: _Optional[int] = ..., to_approve: _Optional[int] = ..., open_loans: _Optional[int] = ..., overdue_loans: _Optional[int] = ...) -> None: ...

class RebuildReservationsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RebuildReservationsResponse(_message.Message):
    __slots__ = ("corrected",)
    CORRECTED_FIELD_NUMBER: _ClassVar[int]
    corrected: int
    def __init__(self, corrected: _Optional[int] = ...) -> None: ...
