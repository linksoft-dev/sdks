import datetime

from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from linksoft_sdk.pb.apps.report import report_pb2 as _report_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class PurchaseOrderStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PURCHASE_ORDER_STATUS_UNSPECIFIED: _ClassVar[PurchaseOrderStatus]
    PURCHASE_ORDER_STATUS_DRAFT: _ClassVar[PurchaseOrderStatus]
    PURCHASE_ORDER_STATUS_ISSUED: _ClassVar[PurchaseOrderStatus]
    PURCHASE_ORDER_STATUS_CONFIRMED: _ClassVar[PurchaseOrderStatus]
    PURCHASE_ORDER_STATUS_PARTIAL: _ClassVar[PurchaseOrderStatus]
    PURCHASE_ORDER_STATUS_RECEIVED: _ClassVar[PurchaseOrderStatus]
    PURCHASE_ORDER_STATUS_CLOSED: _ClassVar[PurchaseOrderStatus]
    PURCHASE_ORDER_STATUS_CANCELED: _ClassVar[PurchaseOrderStatus]

class ItemStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ITEM_STATUS_UNSPECIFIED: _ClassVar[ItemStatus]
    ITEM_STATUS_PENDING: _ClassVar[ItemStatus]
    ITEM_STATUS_PARTIAL: _ClassVar[ItemStatus]
    ITEM_STATUS_RECEIVED: _ClassVar[ItemStatus]
    ITEM_STATUS_CANCELED: _ClassVar[ItemStatus]

class FreightMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FREIGHT_MODE_UNSPECIFIED: _ClassVar[FreightMode]
    FREIGHT_MODE_CIF: _ClassVar[FreightMode]
    FREIGHT_MODE_FOB: _ClassVar[FreightMode]
    FREIGHT_MODE_NONE: _ClassVar[FreightMode]
PURCHASE_ORDER_STATUS_UNSPECIFIED: PurchaseOrderStatus
PURCHASE_ORDER_STATUS_DRAFT: PurchaseOrderStatus
PURCHASE_ORDER_STATUS_ISSUED: PurchaseOrderStatus
PURCHASE_ORDER_STATUS_CONFIRMED: PurchaseOrderStatus
PURCHASE_ORDER_STATUS_PARTIAL: PurchaseOrderStatus
PURCHASE_ORDER_STATUS_RECEIVED: PurchaseOrderStatus
PURCHASE_ORDER_STATUS_CLOSED: PurchaseOrderStatus
PURCHASE_ORDER_STATUS_CANCELED: PurchaseOrderStatus
ITEM_STATUS_UNSPECIFIED: ItemStatus
ITEM_STATUS_PENDING: ItemStatus
ITEM_STATUS_PARTIAL: ItemStatus
ITEM_STATUS_RECEIVED: ItemStatus
ITEM_STATUS_CANCELED: ItemStatus
FREIGHT_MODE_UNSPECIFIED: FreightMode
FREIGHT_MODE_CIF: FreightMode
FREIGHT_MODE_FOB: FreightMode
FREIGHT_MODE_NONE: FreightMode

class PurchaseOrder(_message.Message):
    __slots__ = ("id", "fields", "number", "status", "issue_date", "expected_delivery_date", "confirmation_date", "close_date", "cancel_date", "vendor_id", "vendor_name", "vendor_tax_id", "vendor_state_registration", "vendor_phone", "vendor_email", "vendor_address", "vendor_address_number", "vendor_neighborhood", "vendor_city", "vendor_city_code", "vendor_state", "vendor_zip_code", "buyer_id", "buyer_name", "payment_terms", "freight_mode", "freight_amount", "insurance_amount", "other_amount", "discount_amount", "subtotal_amount", "total_amount", "notes", "cancel_reason", "close_reason", "quotation_id", "quotation_number", "items", "receipts", "created_by_id", "created_by_name", "sale_demands")
    ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    ISSUE_DATE_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_DELIVERY_DATE_FIELD_NUMBER: _ClassVar[int]
    CONFIRMATION_DATE_FIELD_NUMBER: _ClassVar[int]
    CLOSE_DATE_FIELD_NUMBER: _ClassVar[int]
    CANCEL_DATE_FIELD_NUMBER: _ClassVar[int]
    VENDOR_ID_FIELD_NUMBER: _ClassVar[int]
    VENDOR_NAME_FIELD_NUMBER: _ClassVar[int]
    VENDOR_TAX_ID_FIELD_NUMBER: _ClassVar[int]
    VENDOR_STATE_REGISTRATION_FIELD_NUMBER: _ClassVar[int]
    VENDOR_PHONE_FIELD_NUMBER: _ClassVar[int]
    VENDOR_EMAIL_FIELD_NUMBER: _ClassVar[int]
    VENDOR_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    VENDOR_ADDRESS_NUMBER_FIELD_NUMBER: _ClassVar[int]
    VENDOR_NEIGHBORHOOD_FIELD_NUMBER: _ClassVar[int]
    VENDOR_CITY_FIELD_NUMBER: _ClassVar[int]
    VENDOR_CITY_CODE_FIELD_NUMBER: _ClassVar[int]
    VENDOR_STATE_FIELD_NUMBER: _ClassVar[int]
    VENDOR_ZIP_CODE_FIELD_NUMBER: _ClassVar[int]
    BUYER_ID_FIELD_NUMBER: _ClassVar[int]
    BUYER_NAME_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_TERMS_FIELD_NUMBER: _ClassVar[int]
    FREIGHT_MODE_FIELD_NUMBER: _ClassVar[int]
    FREIGHT_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    INSURANCE_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    OTHER_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    DISCOUNT_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    SUBTOTAL_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    TOTAL_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    CANCEL_REASON_FIELD_NUMBER: _ClassVar[int]
    CLOSE_REASON_FIELD_NUMBER: _ClassVar[int]
    QUOTATION_ID_FIELD_NUMBER: _ClassVar[int]
    QUOTATION_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    RECEIPTS_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_NAME_FIELD_NUMBER: _ClassVar[int]
    SALE_DEMANDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    fields: _metadata_pb2.BasicFields
    number: int
    status: PurchaseOrderStatus
    issue_date: _timestamp_pb2.Timestamp
    expected_delivery_date: _timestamp_pb2.Timestamp
    confirmation_date: _timestamp_pb2.Timestamp
    close_date: _timestamp_pb2.Timestamp
    cancel_date: _timestamp_pb2.Timestamp
    vendor_id: str
    vendor_name: str
    vendor_tax_id: str
    vendor_state_registration: str
    vendor_phone: str
    vendor_email: str
    vendor_address: str
    vendor_address_number: str
    vendor_neighborhood: str
    vendor_city: str
    vendor_city_code: str
    vendor_state: str
    vendor_zip_code: str
    buyer_id: str
    buyer_name: str
    payment_terms: str
    freight_mode: FreightMode
    freight_amount: float
    insurance_amount: float
    other_amount: float
    discount_amount: float
    subtotal_amount: float
    total_amount: float
    notes: str
    cancel_reason: str
    close_reason: str
    quotation_id: str
    quotation_number: int
    items: _containers.RepeatedCompositeFieldContainer[PurchaseOrderItem]
    receipts: _containers.RepeatedCompositeFieldContainer[PurchaseOrderReceipt]
    created_by_id: str
    created_by_name: str
    sale_demands: _containers.RepeatedCompositeFieldContainer[SaleDemand]
    def __init__(self, id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., number: _Optional[int] = ..., status: _Optional[_Union[PurchaseOrderStatus, str]] = ..., issue_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., expected_delivery_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., confirmation_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., close_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., cancel_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., vendor_id: _Optional[str] = ..., vendor_name: _Optional[str] = ..., vendor_tax_id: _Optional[str] = ..., vendor_state_registration: _Optional[str] = ..., vendor_phone: _Optional[str] = ..., vendor_email: _Optional[str] = ..., vendor_address: _Optional[str] = ..., vendor_address_number: _Optional[str] = ..., vendor_neighborhood: _Optional[str] = ..., vendor_city: _Optional[str] = ..., vendor_city_code: _Optional[str] = ..., vendor_state: _Optional[str] = ..., vendor_zip_code: _Optional[str] = ..., buyer_id: _Optional[str] = ..., buyer_name: _Optional[str] = ..., payment_terms: _Optional[str] = ..., freight_mode: _Optional[_Union[FreightMode, str]] = ..., freight_amount: _Optional[float] = ..., insurance_amount: _Optional[float] = ..., other_amount: _Optional[float] = ..., discount_amount: _Optional[float] = ..., subtotal_amount: _Optional[float] = ..., total_amount: _Optional[float] = ..., notes: _Optional[str] = ..., cancel_reason: _Optional[str] = ..., close_reason: _Optional[str] = ..., quotation_id: _Optional[str] = ..., quotation_number: _Optional[int] = ..., items: _Optional[_Iterable[_Union[PurchaseOrderItem, _Mapping]]] = ..., receipts: _Optional[_Iterable[_Union[PurchaseOrderReceipt, _Mapping]]] = ..., created_by_id: _Optional[str] = ..., created_by_name: _Optional[str] = ..., sale_demands: _Optional[_Iterable[_Union[SaleDemand, _Mapping]]] = ...) -> None: ...

class SaleDemand(_message.Message):
    __slots__ = ("sale_order_id", "sale_order_number", "sale_order_item_id", "customer_name", "product_id", "product_name", "quantity", "sale_order_type")
    SALE_ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    SALE_ORDER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    SALE_ORDER_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_NAME_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_NAME_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    SALE_ORDER_TYPE_FIELD_NUMBER: _ClassVar[int]
    sale_order_id: str
    sale_order_number: int
    sale_order_item_id: str
    customer_name: str
    product_id: str
    product_name: str
    quantity: float
    sale_order_type: str
    def __init__(self, sale_order_id: _Optional[str] = ..., sale_order_number: _Optional[int] = ..., sale_order_item_id: _Optional[str] = ..., customer_name: _Optional[str] = ..., product_id: _Optional[str] = ..., product_name: _Optional[str] = ..., quantity: _Optional[float] = ..., sale_order_type: _Optional[str] = ...) -> None: ...

class GenerateFromSaleOrdersRequest(_message.Message):
    __slots__ = ("sale_order_ids",)
    SALE_ORDER_IDS_FIELD_NUMBER: _ClassVar[int]
    sale_order_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, sale_order_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class GenerateFromSaleOrdersResponse(_message.Message):
    __slots__ = ("purchase_order",)
    PURCHASE_ORDER_FIELD_NUMBER: _ClassVar[int]
    purchase_order: PurchaseOrder
    def __init__(self, purchase_order: _Optional[_Union[PurchaseOrder, _Mapping]] = ...) -> None: ...

class PurchaseOrderItem(_message.Message):
    __slots__ = ("id", "sequence", "status", "product_id", "product_code", "product_name", "unit", "quantity", "quantity_received", "quantity_pending", "unit_price", "discount_percent", "discount_amount", "total_amount", "notes")
    ID_FIELD_NUMBER: _ClassVar[int]
    SEQUENCE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_CODE_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_NAME_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_RECEIVED_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_PENDING_FIELD_NUMBER: _ClassVar[int]
    UNIT_PRICE_FIELD_NUMBER: _ClassVar[int]
    DISCOUNT_PERCENT_FIELD_NUMBER: _ClassVar[int]
    DISCOUNT_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    TOTAL_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    id: str
    sequence: int
    status: ItemStatus
    product_id: str
    product_code: str
    product_name: str
    unit: str
    quantity: float
    quantity_received: float
    quantity_pending: float
    unit_price: float
    discount_percent: float
    discount_amount: float
    total_amount: float
    notes: str
    def __init__(self, id: _Optional[str] = ..., sequence: _Optional[int] = ..., status: _Optional[_Union[ItemStatus, str]] = ..., product_id: _Optional[str] = ..., product_code: _Optional[str] = ..., product_name: _Optional[str] = ..., unit: _Optional[str] = ..., quantity: _Optional[float] = ..., quantity_received: _Optional[float] = ..., quantity_pending: _Optional[float] = ..., unit_price: _Optional[float] = ..., discount_percent: _Optional[float] = ..., discount_amount: _Optional[float] = ..., total_amount: _Optional[float] = ..., notes: _Optional[str] = ...) -> None: ...

class PurchaseOrderReceipt(_message.Message):
    __slots__ = ("id", "receipt_date", "invoice_number", "invoice_key", "notes", "items", "received_by_id", "received_by_name", "created_at", "nfe_entrada_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    RECEIPT_DATE_FIELD_NUMBER: _ClassVar[int]
    INVOICE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    INVOICE_KEY_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    RECEIVED_BY_ID_FIELD_NUMBER: _ClassVar[int]
    RECEIVED_BY_NAME_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    NFE_ENTRADA_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    receipt_date: _timestamp_pb2.Timestamp
    invoice_number: str
    invoice_key: str
    notes: str
    items: _containers.RepeatedCompositeFieldContainer[ReceiptItem]
    received_by_id: str
    received_by_name: str
    created_at: _timestamp_pb2.Timestamp
    nfe_entrada_id: str
    def __init__(self, id: _Optional[str] = ..., receipt_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., invoice_number: _Optional[str] = ..., invoice_key: _Optional[str] = ..., notes: _Optional[str] = ..., items: _Optional[_Iterable[_Union[ReceiptItem, _Mapping]]] = ..., received_by_id: _Optional[str] = ..., received_by_name: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., nfe_entrada_id: _Optional[str] = ...) -> None: ...

class ReceiptItem(_message.Message):
    __slots__ = ("item_id", "product_id", "product_name", "quantity")
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_NAME_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    item_id: str
    product_id: str
    product_name: str
    quantity: float
    def __init__(self, item_id: _Optional[str] = ..., product_id: _Optional[str] = ..., product_name: _Optional[str] = ..., quantity: _Optional[float] = ...) -> None: ...

class LeDocumentoIaRequest(_message.Message):
    __slots__ = ("imagem", "mime_type", "texto", "planilha", "nome_arquivo", "ai_integration_id")
    IMAGEM_FIELD_NUMBER: _ClassVar[int]
    MIME_TYPE_FIELD_NUMBER: _ClassVar[int]
    TEXTO_FIELD_NUMBER: _ClassVar[int]
    PLANILHA_FIELD_NUMBER: _ClassVar[int]
    NOME_ARQUIVO_FIELD_NUMBER: _ClassVar[int]
    AI_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    imagem: bytes
    mime_type: str
    texto: str
    planilha: bytes
    nome_arquivo: str
    ai_integration_id: str
    def __init__(self, imagem: _Optional[bytes] = ..., mime_type: _Optional[str] = ..., texto: _Optional[str] = ..., planilha: _Optional[bytes] = ..., nome_arquivo: _Optional[str] = ..., ai_integration_id: _Optional[str] = ...) -> None: ...

class LeDocumentoIaResponse(_message.Message):
    __slots__ = ("purchase_order", "avisos")
    PURCHASE_ORDER_FIELD_NUMBER: _ClassVar[int]
    AVISOS_FIELD_NUMBER: _ClassVar[int]
    purchase_order: PurchaseOrder
    avisos: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, purchase_order: _Optional[_Union[PurchaseOrder, _Mapping]] = ..., avisos: _Optional[_Iterable[str]] = ...) -> None: ...

class CreateRequest(_message.Message):
    __slots__ = ("purchase_order",)
    PURCHASE_ORDER_FIELD_NUMBER: _ClassVar[int]
    purchase_order: PurchaseOrder
    def __init__(self, purchase_order: _Optional[_Union[PurchaseOrder, _Mapping]] = ...) -> None: ...

class CreateResponse(_message.Message):
    __slots__ = ("purchase_order",)
    PURCHASE_ORDER_FIELD_NUMBER: _ClassVar[int]
    purchase_order: PurchaseOrder
    def __init__(self, purchase_order: _Optional[_Union[PurchaseOrder, _Mapping]] = ...) -> None: ...

class GetRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetResponse(_message.Message):
    __slots__ = ("purchase_order",)
    PURCHASE_ORDER_FIELD_NUMBER: _ClassVar[int]
    purchase_order: PurchaseOrder
    def __init__(self, purchase_order: _Optional[_Union[PurchaseOrder, _Mapping]] = ...) -> None: ...

class UpdateRequest(_message.Message):
    __slots__ = ("id", "purchase_order", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    PURCHASE_ORDER_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    purchase_order: PurchaseOrder
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., purchase_order: _Optional[_Union[PurchaseOrder, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateResponse(_message.Message):
    __slots__ = ("purchase_order",)
    PURCHASE_ORDER_FIELD_NUMBER: _ClassVar[int]
    purchase_order: PurchaseOrder
    def __init__(self, purchase_order: _Optional[_Union[PurchaseOrder, _Mapping]] = ...) -> None: ...

class DeleteRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteResponse(_message.Message):
    __slots__ = ("success",)
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    success: bool
    def __init__(self, success: _Optional[bool] = ...) -> None: ...

class ListRequest(_message.Message):
    __slots__ = ("filter", "ids", "statuses", "vendor_id", "buyer_id", "quotation_id", "issue_date_gte", "issue_date_lte", "expected_delivery_date_gte", "expected_delivery_date_lte", "sale_order_ids")
    FILTER_FIELD_NUMBER: _ClassVar[int]
    IDS_FIELD_NUMBER: _ClassVar[int]
    STATUSES_FIELD_NUMBER: _ClassVar[int]
    VENDOR_ID_FIELD_NUMBER: _ClassVar[int]
    BUYER_ID_FIELD_NUMBER: _ClassVar[int]
    QUOTATION_ID_FIELD_NUMBER: _ClassVar[int]
    ISSUE_DATE_GTE_FIELD_NUMBER: _ClassVar[int]
    ISSUE_DATE_LTE_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_DELIVERY_DATE_GTE_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_DELIVERY_DATE_LTE_FIELD_NUMBER: _ClassVar[int]
    SALE_ORDER_IDS_FIELD_NUMBER: _ClassVar[int]
    filter: _filter_pb2.Filter
    ids: _containers.RepeatedScalarFieldContainer[str]
    statuses: _containers.RepeatedScalarFieldContainer[PurchaseOrderStatus]
    vendor_id: str
    buyer_id: str
    quotation_id: str
    issue_date_gte: _timestamp_pb2.Timestamp
    issue_date_lte: _timestamp_pb2.Timestamp
    expected_delivery_date_gte: _timestamp_pb2.Timestamp
    expected_delivery_date_lte: _timestamp_pb2.Timestamp
    sale_order_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., ids: _Optional[_Iterable[str]] = ..., statuses: _Optional[_Iterable[_Union[PurchaseOrderStatus, str]]] = ..., vendor_id: _Optional[str] = ..., buyer_id: _Optional[str] = ..., quotation_id: _Optional[str] = ..., issue_date_gte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., issue_date_lte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., expected_delivery_date_gte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., expected_delivery_date_lte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., sale_order_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class ListResponse(_message.Message):
    __slots__ = ("purchase_order_list", "total")
    PURCHASE_ORDER_LIST_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    purchase_order_list: _containers.RepeatedCompositeFieldContainer[PurchaseOrder]
    total: int
    def __init__(self, purchase_order_list: _Optional[_Iterable[_Union[PurchaseOrder, _Mapping]]] = ..., total: _Optional[int] = ...) -> None: ...

class IssueRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class IssueResponse(_message.Message):
    __slots__ = ("purchase_order",)
    PURCHASE_ORDER_FIELD_NUMBER: _ClassVar[int]
    purchase_order: PurchaseOrder
    def __init__(self, purchase_order: _Optional[_Union[PurchaseOrder, _Mapping]] = ...) -> None: ...

class ConfirmRequest(_message.Message):
    __slots__ = ("id", "confirmation_date")
    ID_FIELD_NUMBER: _ClassVar[int]
    CONFIRMATION_DATE_FIELD_NUMBER: _ClassVar[int]
    id: str
    confirmation_date: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., confirmation_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ConfirmResponse(_message.Message):
    __slots__ = ("purchase_order",)
    PURCHASE_ORDER_FIELD_NUMBER: _ClassVar[int]
    purchase_order: PurchaseOrder
    def __init__(self, purchase_order: _Optional[_Union[PurchaseOrder, _Mapping]] = ...) -> None: ...

class CancelRequest(_message.Message):
    __slots__ = ("id", "reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    reason: str
    def __init__(self, id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class CancelResponse(_message.Message):
    __slots__ = ("purchase_order",)
    PURCHASE_ORDER_FIELD_NUMBER: _ClassVar[int]
    purchase_order: PurchaseOrder
    def __init__(self, purchase_order: _Optional[_Union[PurchaseOrder, _Mapping]] = ...) -> None: ...

class CloseRequest(_message.Message):
    __slots__ = ("id", "reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    reason: str
    def __init__(self, id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class CloseResponse(_message.Message):
    __slots__ = ("purchase_order",)
    PURCHASE_ORDER_FIELD_NUMBER: _ClassVar[int]
    purchase_order: PurchaseOrder
    def __init__(self, purchase_order: _Optional[_Union[PurchaseOrder, _Mapping]] = ...) -> None: ...

class AddItemRequest(_message.Message):
    __slots__ = ("purchase_order_id", "item")
    PURCHASE_ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_FIELD_NUMBER: _ClassVar[int]
    purchase_order_id: str
    item: PurchaseOrderItem
    def __init__(self, purchase_order_id: _Optional[str] = ..., item: _Optional[_Union[PurchaseOrderItem, _Mapping]] = ...) -> None: ...

class AddItemResponse(_message.Message):
    __slots__ = ("purchase_order",)
    PURCHASE_ORDER_FIELD_NUMBER: _ClassVar[int]
    purchase_order: PurchaseOrder
    def __init__(self, purchase_order: _Optional[_Union[PurchaseOrder, _Mapping]] = ...) -> None: ...

class UpdateItemRequest(_message.Message):
    __slots__ = ("purchase_order_id", "item_id", "item")
    PURCHASE_ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_FIELD_NUMBER: _ClassVar[int]
    purchase_order_id: str
    item_id: str
    item: PurchaseOrderItem
    def __init__(self, purchase_order_id: _Optional[str] = ..., item_id: _Optional[str] = ..., item: _Optional[_Union[PurchaseOrderItem, _Mapping]] = ...) -> None: ...

class UpdateItemResponse(_message.Message):
    __slots__ = ("purchase_order",)
    PURCHASE_ORDER_FIELD_NUMBER: _ClassVar[int]
    purchase_order: PurchaseOrder
    def __init__(self, purchase_order: _Optional[_Union[PurchaseOrder, _Mapping]] = ...) -> None: ...

class DeleteItemRequest(_message.Message):
    __slots__ = ("purchase_order_id", "item_id")
    PURCHASE_ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    purchase_order_id: str
    item_id: str
    def __init__(self, purchase_order_id: _Optional[str] = ..., item_id: _Optional[str] = ...) -> None: ...

class DeleteItemResponse(_message.Message):
    __slots__ = ("purchase_order",)
    PURCHASE_ORDER_FIELD_NUMBER: _ClassVar[int]
    purchase_order: PurchaseOrder
    def __init__(self, purchase_order: _Optional[_Union[PurchaseOrder, _Mapping]] = ...) -> None: ...

class RegisterReceiptRequest(_message.Message):
    __slots__ = ("purchase_order_id", "receipt", "generate_nfe_entrada")
    PURCHASE_ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    RECEIPT_FIELD_NUMBER: _ClassVar[int]
    GENERATE_NFE_ENTRADA_FIELD_NUMBER: _ClassVar[int]
    purchase_order_id: str
    receipt: PurchaseOrderReceipt
    generate_nfe_entrada: bool
    def __init__(self, purchase_order_id: _Optional[str] = ..., receipt: _Optional[_Union[PurchaseOrderReceipt, _Mapping]] = ..., generate_nfe_entrada: _Optional[bool] = ...) -> None: ...

class RegisterReceiptResponse(_message.Message):
    __slots__ = ("purchase_order",)
    PURCHASE_ORDER_FIELD_NUMBER: _ClassVar[int]
    purchase_order: PurchaseOrder
    def __init__(self, purchase_order: _Optional[_Union[PurchaseOrder, _Mapping]] = ...) -> None: ...

class ReportRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class ReportResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _report_pb2.Response
    def __init__(self, response: _Optional[_Union[_report_pb2.Response, _Mapping]] = ...) -> None: ...

class AnalyticReportRequest(_message.Message):
    __slots__ = ("tipo_relatorio", "list_request")
    TIPO_RELATORIO_FIELD_NUMBER: _ClassVar[int]
    LIST_REQUEST_FIELD_NUMBER: _ClassVar[int]
    tipo_relatorio: str
    list_request: ListRequest
    def __init__(self, tipo_relatorio: _Optional[str] = ..., list_request: _Optional[_Union[ListRequest, _Mapping]] = ...) -> None: ...

class AnalyticReportResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _report_pb2.Response
    def __init__(self, response: _Optional[_Union[_report_pb2.Response, _Mapping]] = ...) -> None: ...
