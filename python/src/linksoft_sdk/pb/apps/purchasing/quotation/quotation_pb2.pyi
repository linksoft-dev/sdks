import datetime

from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.api import annotations_pb2 as _annotations_pb2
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

class QuotationStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    QUOTATION_STATUS_UNSPECIFIED: _ClassVar[QuotationStatus]
    QUOTATION_STATUS_DRAFT: _ClassVar[QuotationStatus]
    QUOTATION_STATUS_REQUESTED: _ClassVar[QuotationStatus]
    QUOTATION_STATUS_IN_PROGRESS: _ClassVar[QuotationStatus]
    QUOTATION_STATUS_CLOSED: _ClassVar[QuotationStatus]
    QUOTATION_STATUS_APPROVED: _ClassVar[QuotationStatus]
    QUOTATION_STATUS_CANCELED: _ClassVar[QuotationStatus]

class ProposalStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PROPOSAL_STATUS_UNSPECIFIED: _ClassVar[ProposalStatus]
    PROPOSAL_STATUS_PENDING: _ClassVar[ProposalStatus]
    PROPOSAL_STATUS_RECEIVED: _ClassVar[ProposalStatus]
    PROPOSAL_STATUS_APPROVED: _ClassVar[ProposalStatus]
    PROPOSAL_STATUS_REJECTED: _ClassVar[ProposalStatus]
QUOTATION_STATUS_UNSPECIFIED: QuotationStatus
QUOTATION_STATUS_DRAFT: QuotationStatus
QUOTATION_STATUS_REQUESTED: QuotationStatus
QUOTATION_STATUS_IN_PROGRESS: QuotationStatus
QUOTATION_STATUS_CLOSED: QuotationStatus
QUOTATION_STATUS_APPROVED: QuotationStatus
QUOTATION_STATUS_CANCELED: QuotationStatus
PROPOSAL_STATUS_UNSPECIFIED: ProposalStatus
PROPOSAL_STATUS_PENDING: ProposalStatus
PROPOSAL_STATUS_RECEIVED: ProposalStatus
PROPOSAL_STATUS_APPROVED: ProposalStatus
PROPOSAL_STATUS_REJECTED: ProposalStatus

class Quotation(_message.Message):
    __slots__ = ("id", "fields", "number", "status", "title", "description", "request_date", "expiration_date", "close_date", "requester_id", "requester_name", "notes", "cancel_reason", "items", "proposals", "approved_proposal_id", "approved_proposal_number", "generated_order_id", "generated_order_number", "total_items", "total_proposals", "created_by_id", "created_by_name", "generated_orders")
    ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    REQUEST_DATE_FIELD_NUMBER: _ClassVar[int]
    EXPIRATION_DATE_FIELD_NUMBER: _ClassVar[int]
    CLOSE_DATE_FIELD_NUMBER: _ClassVar[int]
    REQUESTER_ID_FIELD_NUMBER: _ClassVar[int]
    REQUESTER_NAME_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    CANCEL_REASON_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    PROPOSALS_FIELD_NUMBER: _ClassVar[int]
    APPROVED_PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    APPROVED_PROPOSAL_NUMBER_FIELD_NUMBER: _ClassVar[int]
    GENERATED_ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    GENERATED_ORDER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    TOTAL_ITEMS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_PROPOSALS_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_NAME_FIELD_NUMBER: _ClassVar[int]
    GENERATED_ORDERS_FIELD_NUMBER: _ClassVar[int]
    id: str
    fields: _metadata_pb2.BasicFields
    number: int
    status: QuotationStatus
    title: str
    description: str
    request_date: _timestamp_pb2.Timestamp
    expiration_date: _timestamp_pb2.Timestamp
    close_date: _timestamp_pb2.Timestamp
    requester_id: str
    requester_name: str
    notes: str
    cancel_reason: str
    items: _containers.RepeatedCompositeFieldContainer[QuotationItem]
    proposals: _containers.RepeatedCompositeFieldContainer[Proposal]
    approved_proposal_id: str
    approved_proposal_number: int
    generated_order_id: str
    generated_order_number: int
    total_items: int
    total_proposals: int
    created_by_id: str
    created_by_name: str
    generated_orders: _containers.RepeatedCompositeFieldContainer[GeneratedPurchaseOrder]
    def __init__(self, id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., number: _Optional[int] = ..., status: _Optional[_Union[QuotationStatus, str]] = ..., title: _Optional[str] = ..., description: _Optional[str] = ..., request_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., expiration_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., close_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., requester_id: _Optional[str] = ..., requester_name: _Optional[str] = ..., notes: _Optional[str] = ..., cancel_reason: _Optional[str] = ..., items: _Optional[_Iterable[_Union[QuotationItem, _Mapping]]] = ..., proposals: _Optional[_Iterable[_Union[Proposal, _Mapping]]] = ..., approved_proposal_id: _Optional[str] = ..., approved_proposal_number: _Optional[int] = ..., generated_order_id: _Optional[str] = ..., generated_order_number: _Optional[int] = ..., total_items: _Optional[int] = ..., total_proposals: _Optional[int] = ..., created_by_id: _Optional[str] = ..., created_by_name: _Optional[str] = ..., generated_orders: _Optional[_Iterable[_Union[GeneratedPurchaseOrder, _Mapping]]] = ...) -> None: ...

class GeneratedPurchaseOrder(_message.Message):
    __slots__ = ("order_id", "order_number", "vendor_id", "vendor_name")
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    ORDER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    VENDOR_ID_FIELD_NUMBER: _ClassVar[int]
    VENDOR_NAME_FIELD_NUMBER: _ClassVar[int]
    order_id: str
    order_number: int
    vendor_id: str
    vendor_name: str
    def __init__(self, order_id: _Optional[str] = ..., order_number: _Optional[int] = ..., vendor_id: _Optional[str] = ..., vendor_name: _Optional[str] = ...) -> None: ...

class QuotationItem(_message.Message):
    __slots__ = ("id", "sequence", "product_id", "product_code", "product_name", "unit", "quantity", "specifications", "selected_proposal_id", "selected_vendor_id", "selected_vendor_name", "selected_unit_price")
    ID_FIELD_NUMBER: _ClassVar[int]
    SEQUENCE_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_CODE_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_NAME_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    SPECIFICATIONS_FIELD_NUMBER: _ClassVar[int]
    SELECTED_PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    SELECTED_VENDOR_ID_FIELD_NUMBER: _ClassVar[int]
    SELECTED_VENDOR_NAME_FIELD_NUMBER: _ClassVar[int]
    SELECTED_UNIT_PRICE_FIELD_NUMBER: _ClassVar[int]
    id: str
    sequence: int
    product_id: str
    product_code: str
    product_name: str
    unit: str
    quantity: float
    specifications: str
    selected_proposal_id: str
    selected_vendor_id: str
    selected_vendor_name: str
    selected_unit_price: float
    def __init__(self, id: _Optional[str] = ..., sequence: _Optional[int] = ..., product_id: _Optional[str] = ..., product_code: _Optional[str] = ..., product_name: _Optional[str] = ..., unit: _Optional[str] = ..., quantity: _Optional[float] = ..., specifications: _Optional[str] = ..., selected_proposal_id: _Optional[str] = ..., selected_vendor_id: _Optional[str] = ..., selected_vendor_name: _Optional[str] = ..., selected_unit_price: _Optional[float] = ...) -> None: ...

class Proposal(_message.Message):
    __slots__ = ("id", "number", "status", "vendor_id", "vendor_name", "vendor_tax_id", "vendor_phone", "vendor_email", "received_date", "validity_date", "delivery_days", "payment_terms", "freight_amount", "total_amount", "items", "notes", "approved", "last_invitation_sent_at", "invitation_count")
    ID_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    VENDOR_ID_FIELD_NUMBER: _ClassVar[int]
    VENDOR_NAME_FIELD_NUMBER: _ClassVar[int]
    VENDOR_TAX_ID_FIELD_NUMBER: _ClassVar[int]
    VENDOR_PHONE_FIELD_NUMBER: _ClassVar[int]
    VENDOR_EMAIL_FIELD_NUMBER: _ClassVar[int]
    RECEIVED_DATE_FIELD_NUMBER: _ClassVar[int]
    VALIDITY_DATE_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_DAYS_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_TERMS_FIELD_NUMBER: _ClassVar[int]
    FREIGHT_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    TOTAL_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    APPROVED_FIELD_NUMBER: _ClassVar[int]
    LAST_INVITATION_SENT_AT_FIELD_NUMBER: _ClassVar[int]
    INVITATION_COUNT_FIELD_NUMBER: _ClassVar[int]
    id: str
    number: int
    status: ProposalStatus
    vendor_id: str
    vendor_name: str
    vendor_tax_id: str
    vendor_phone: str
    vendor_email: str
    received_date: _timestamp_pb2.Timestamp
    validity_date: _timestamp_pb2.Timestamp
    delivery_days: int
    payment_terms: str
    freight_amount: float
    total_amount: float
    items: _containers.RepeatedCompositeFieldContainer[ProposalItem]
    notes: str
    approved: bool
    last_invitation_sent_at: _timestamp_pb2.Timestamp
    invitation_count: int
    def __init__(self, id: _Optional[str] = ..., number: _Optional[int] = ..., status: _Optional[_Union[ProposalStatus, str]] = ..., vendor_id: _Optional[str] = ..., vendor_name: _Optional[str] = ..., vendor_tax_id: _Optional[str] = ..., vendor_phone: _Optional[str] = ..., vendor_email: _Optional[str] = ..., received_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., validity_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., delivery_days: _Optional[int] = ..., payment_terms: _Optional[str] = ..., freight_amount: _Optional[float] = ..., total_amount: _Optional[float] = ..., items: _Optional[_Iterable[_Union[ProposalItem, _Mapping]]] = ..., notes: _Optional[str] = ..., approved: _Optional[bool] = ..., last_invitation_sent_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., invitation_count: _Optional[int] = ...) -> None: ...

class ProposalItem(_message.Message):
    __slots__ = ("id", "quotation_item_id", "product_id", "product_name", "unit", "quantity", "unit_price", "total_amount", "notes", "best_price")
    ID_FIELD_NUMBER: _ClassVar[int]
    QUOTATION_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_NAME_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    UNIT_PRICE_FIELD_NUMBER: _ClassVar[int]
    TOTAL_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    BEST_PRICE_FIELD_NUMBER: _ClassVar[int]
    id: str
    quotation_item_id: str
    product_id: str
    product_name: str
    unit: str
    quantity: float
    unit_price: float
    total_amount: float
    notes: str
    best_price: bool
    def __init__(self, id: _Optional[str] = ..., quotation_item_id: _Optional[str] = ..., product_id: _Optional[str] = ..., product_name: _Optional[str] = ..., unit: _Optional[str] = ..., quantity: _Optional[float] = ..., unit_price: _Optional[float] = ..., total_amount: _Optional[float] = ..., notes: _Optional[str] = ..., best_price: _Optional[bool] = ...) -> None: ...

class ProposalComparison(_message.Message):
    __slots__ = ("proposals", "items", "best_proposal_id", "best_proposal_name", "best_proposal_amount")
    PROPOSALS_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    BEST_PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    BEST_PROPOSAL_NAME_FIELD_NUMBER: _ClassVar[int]
    BEST_PROPOSAL_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    proposals: _containers.RepeatedCompositeFieldContainer[ComparisonProposal]
    items: _containers.RepeatedCompositeFieldContainer[ComparisonItem]
    best_proposal_id: str
    best_proposal_name: str
    best_proposal_amount: float
    def __init__(self, proposals: _Optional[_Iterable[_Union[ComparisonProposal, _Mapping]]] = ..., items: _Optional[_Iterable[_Union[ComparisonItem, _Mapping]]] = ..., best_proposal_id: _Optional[str] = ..., best_proposal_name: _Optional[str] = ..., best_proposal_amount: _Optional[float] = ...) -> None: ...

class ComparisonProposal(_message.Message):
    __slots__ = ("proposal_id", "vendor_name", "total_amount", "delivery_days", "payment_terms", "overall_best_price")
    PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    VENDOR_NAME_FIELD_NUMBER: _ClassVar[int]
    TOTAL_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_DAYS_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_TERMS_FIELD_NUMBER: _ClassVar[int]
    OVERALL_BEST_PRICE_FIELD_NUMBER: _ClassVar[int]
    proposal_id: str
    vendor_name: str
    total_amount: float
    delivery_days: int
    payment_terms: str
    overall_best_price: bool
    def __init__(self, proposal_id: _Optional[str] = ..., vendor_name: _Optional[str] = ..., total_amount: _Optional[float] = ..., delivery_days: _Optional[int] = ..., payment_terms: _Optional[str] = ..., overall_best_price: _Optional[bool] = ...) -> None: ...

class ComparisonItem(_message.Message):
    __slots__ = ("item_id", "product_name", "unit", "quantity", "prices_by_proposal")
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_NAME_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    PRICES_BY_PROPOSAL_FIELD_NUMBER: _ClassVar[int]
    item_id: str
    product_name: str
    unit: str
    quantity: float
    prices_by_proposal: _containers.RepeatedCompositeFieldContainer[ComparisonItemPrice]
    def __init__(self, item_id: _Optional[str] = ..., product_name: _Optional[str] = ..., unit: _Optional[str] = ..., quantity: _Optional[float] = ..., prices_by_proposal: _Optional[_Iterable[_Union[ComparisonItemPrice, _Mapping]]] = ...) -> None: ...

class ComparisonItemPrice(_message.Message):
    __slots__ = ("proposal_id", "unit_price", "total_amount", "best_price")
    PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    UNIT_PRICE_FIELD_NUMBER: _ClassVar[int]
    TOTAL_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    BEST_PRICE_FIELD_NUMBER: _ClassVar[int]
    proposal_id: str
    unit_price: float
    total_amount: float
    best_price: bool
    def __init__(self, proposal_id: _Optional[str] = ..., unit_price: _Optional[float] = ..., total_amount: _Optional[float] = ..., best_price: _Optional[bool] = ...) -> None: ...

class CreateRequest(_message.Message):
    __slots__ = ("quotation",)
    QUOTATION_FIELD_NUMBER: _ClassVar[int]
    quotation: Quotation
    def __init__(self, quotation: _Optional[_Union[Quotation, _Mapping]] = ...) -> None: ...

class CreateResponse(_message.Message):
    __slots__ = ("quotation",)
    QUOTATION_FIELD_NUMBER: _ClassVar[int]
    quotation: Quotation
    def __init__(self, quotation: _Optional[_Union[Quotation, _Mapping]] = ...) -> None: ...

class GetRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetResponse(_message.Message):
    __slots__ = ("quotation",)
    QUOTATION_FIELD_NUMBER: _ClassVar[int]
    quotation: Quotation
    def __init__(self, quotation: _Optional[_Union[Quotation, _Mapping]] = ...) -> None: ...

class UpdateRequest(_message.Message):
    __slots__ = ("id", "quotation", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    QUOTATION_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    quotation: Quotation
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., quotation: _Optional[_Union[Quotation, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateResponse(_message.Message):
    __slots__ = ("quotation",)
    QUOTATION_FIELD_NUMBER: _ClassVar[int]
    quotation: Quotation
    def __init__(self, quotation: _Optional[_Union[Quotation, _Mapping]] = ...) -> None: ...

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
    __slots__ = ("filter", "ids", "statuses", "requester_id", "request_date_gte", "request_date_lte", "expiration_date_gte", "expiration_date_lte")
    FILTER_FIELD_NUMBER: _ClassVar[int]
    IDS_FIELD_NUMBER: _ClassVar[int]
    STATUSES_FIELD_NUMBER: _ClassVar[int]
    REQUESTER_ID_FIELD_NUMBER: _ClassVar[int]
    REQUEST_DATE_GTE_FIELD_NUMBER: _ClassVar[int]
    REQUEST_DATE_LTE_FIELD_NUMBER: _ClassVar[int]
    EXPIRATION_DATE_GTE_FIELD_NUMBER: _ClassVar[int]
    EXPIRATION_DATE_LTE_FIELD_NUMBER: _ClassVar[int]
    filter: _filter_pb2.Filter
    ids: _containers.RepeatedScalarFieldContainer[str]
    statuses: _containers.RepeatedScalarFieldContainer[QuotationStatus]
    requester_id: str
    request_date_gte: _timestamp_pb2.Timestamp
    request_date_lte: _timestamp_pb2.Timestamp
    expiration_date_gte: _timestamp_pb2.Timestamp
    expiration_date_lte: _timestamp_pb2.Timestamp
    def __init__(self, filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., ids: _Optional[_Iterable[str]] = ..., statuses: _Optional[_Iterable[_Union[QuotationStatus, str]]] = ..., requester_id: _Optional[str] = ..., request_date_gte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., request_date_lte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., expiration_date_gte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., expiration_date_lte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListResponse(_message.Message):
    __slots__ = ("quotation_list", "total")
    QUOTATION_LIST_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    quotation_list: _containers.RepeatedCompositeFieldContainer[Quotation]
    total: int
    def __init__(self, quotation_list: _Optional[_Iterable[_Union[Quotation, _Mapping]]] = ..., total: _Optional[int] = ...) -> None: ...

class RequestQuotationRequest(_message.Message):
    __slots__ = ("id", "vendor_ids")
    ID_FIELD_NUMBER: _ClassVar[int]
    VENDOR_IDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    vendor_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., vendor_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class RequestQuotationResponse(_message.Message):
    __slots__ = ("quotation",)
    QUOTATION_FIELD_NUMBER: _ClassVar[int]
    quotation: Quotation
    def __init__(self, quotation: _Optional[_Union[Quotation, _Mapping]] = ...) -> None: ...

class ApproveRequest(_message.Message):
    __slots__ = ("id", "proposal_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    proposal_id: str
    def __init__(self, id: _Optional[str] = ..., proposal_id: _Optional[str] = ...) -> None: ...

class ApproveResponse(_message.Message):
    __slots__ = ("quotation",)
    QUOTATION_FIELD_NUMBER: _ClassVar[int]
    quotation: Quotation
    def __init__(self, quotation: _Optional[_Union[Quotation, _Mapping]] = ...) -> None: ...

class CancelRequest(_message.Message):
    __slots__ = ("id", "reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    reason: str
    def __init__(self, id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class CancelResponse(_message.Message):
    __slots__ = ("quotation",)
    QUOTATION_FIELD_NUMBER: _ClassVar[int]
    quotation: Quotation
    def __init__(self, quotation: _Optional[_Union[Quotation, _Mapping]] = ...) -> None: ...

class CompareRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class CompareResponse(_message.Message):
    __slots__ = ("comparison",)
    COMPARISON_FIELD_NUMBER: _ClassVar[int]
    comparison: ProposalComparison
    def __init__(self, comparison: _Optional[_Union[ProposalComparison, _Mapping]] = ...) -> None: ...

class GeneratePurchaseOrderRequest(_message.Message):
    __slots__ = ("id", "proposal_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    proposal_id: str
    def __init__(self, id: _Optional[str] = ..., proposal_id: _Optional[str] = ...) -> None: ...

class GeneratePurchaseOrderResponse(_message.Message):
    __slots__ = ("quotation", "purchase_order_id", "purchase_order_number", "purchase_orders")
    QUOTATION_FIELD_NUMBER: _ClassVar[int]
    PURCHASE_ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    PURCHASE_ORDER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    PURCHASE_ORDERS_FIELD_NUMBER: _ClassVar[int]
    quotation: Quotation
    purchase_order_id: str
    purchase_order_number: int
    purchase_orders: _containers.RepeatedCompositeFieldContainer[GeneratedPurchaseOrder]
    def __init__(self, quotation: _Optional[_Union[Quotation, _Mapping]] = ..., purchase_order_id: _Optional[str] = ..., purchase_order_number: _Optional[int] = ..., purchase_orders: _Optional[_Iterable[_Union[GeneratedPurchaseOrder, _Mapping]]] = ...) -> None: ...

class ResendInvitationRequest(_message.Message):
    __slots__ = ("id", "proposal_id", "link_only")
    ID_FIELD_NUMBER: _ClassVar[int]
    PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    LINK_ONLY_FIELD_NUMBER: _ClassVar[int]
    id: str
    proposal_id: str
    link_only: bool
    def __init__(self, id: _Optional[str] = ..., proposal_id: _Optional[str] = ..., link_only: _Optional[bool] = ...) -> None: ...

class ResendInvitationResponse(_message.Message):
    __slots__ = ("quotation", "portal_link", "email_sent", "vendor_email")
    QUOTATION_FIELD_NUMBER: _ClassVar[int]
    PORTAL_LINK_FIELD_NUMBER: _ClassVar[int]
    EMAIL_SENT_FIELD_NUMBER: _ClassVar[int]
    VENDOR_EMAIL_FIELD_NUMBER: _ClassVar[int]
    quotation: Quotation
    portal_link: str
    email_sent: bool
    vendor_email: str
    def __init__(self, quotation: _Optional[_Union[Quotation, _Mapping]] = ..., portal_link: _Optional[str] = ..., email_sent: _Optional[bool] = ..., vendor_email: _Optional[str] = ...) -> None: ...

class ItemWinner(_message.Message):
    __slots__ = ("quotation_item_id", "proposal_id")
    QUOTATION_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    quotation_item_id: str
    proposal_id: str
    def __init__(self, quotation_item_id: _Optional[str] = ..., proposal_id: _Optional[str] = ...) -> None: ...

class SelectWinnersRequest(_message.Message):
    __slots__ = ("id", "winners")
    ID_FIELD_NUMBER: _ClassVar[int]
    WINNERS_FIELD_NUMBER: _ClassVar[int]
    id: str
    winners: _containers.RepeatedCompositeFieldContainer[ItemWinner]
    def __init__(self, id: _Optional[str] = ..., winners: _Optional[_Iterable[_Union[ItemWinner, _Mapping]]] = ...) -> None: ...

class SelectWinnersResponse(_message.Message):
    __slots__ = ("quotation",)
    QUOTATION_FIELD_NUMBER: _ClassVar[int]
    quotation: Quotation
    def __init__(self, quotation: _Optional[_Union[Quotation, _Mapping]] = ...) -> None: ...

class AddItemRequest(_message.Message):
    __slots__ = ("quotation_id", "item")
    QUOTATION_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_FIELD_NUMBER: _ClassVar[int]
    quotation_id: str
    item: QuotationItem
    def __init__(self, quotation_id: _Optional[str] = ..., item: _Optional[_Union[QuotationItem, _Mapping]] = ...) -> None: ...

class AddItemResponse(_message.Message):
    __slots__ = ("quotation",)
    QUOTATION_FIELD_NUMBER: _ClassVar[int]
    quotation: Quotation
    def __init__(self, quotation: _Optional[_Union[Quotation, _Mapping]] = ...) -> None: ...

class UpdateItemRequest(_message.Message):
    __slots__ = ("quotation_id", "item_id", "item")
    QUOTATION_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_FIELD_NUMBER: _ClassVar[int]
    quotation_id: str
    item_id: str
    item: QuotationItem
    def __init__(self, quotation_id: _Optional[str] = ..., item_id: _Optional[str] = ..., item: _Optional[_Union[QuotationItem, _Mapping]] = ...) -> None: ...

class UpdateItemResponse(_message.Message):
    __slots__ = ("quotation",)
    QUOTATION_FIELD_NUMBER: _ClassVar[int]
    quotation: Quotation
    def __init__(self, quotation: _Optional[_Union[Quotation, _Mapping]] = ...) -> None: ...

class DeleteItemRequest(_message.Message):
    __slots__ = ("quotation_id", "item_id")
    QUOTATION_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    quotation_id: str
    item_id: str
    def __init__(self, quotation_id: _Optional[str] = ..., item_id: _Optional[str] = ...) -> None: ...

class DeleteItemResponse(_message.Message):
    __slots__ = ("quotation",)
    QUOTATION_FIELD_NUMBER: _ClassVar[int]
    quotation: Quotation
    def __init__(self, quotation: _Optional[_Union[Quotation, _Mapping]] = ...) -> None: ...

class AddProposalRequest(_message.Message):
    __slots__ = ("quotation_id", "vendor_id")
    QUOTATION_ID_FIELD_NUMBER: _ClassVar[int]
    VENDOR_ID_FIELD_NUMBER: _ClassVar[int]
    quotation_id: str
    vendor_id: str
    def __init__(self, quotation_id: _Optional[str] = ..., vendor_id: _Optional[str] = ...) -> None: ...

class AddProposalResponse(_message.Message):
    __slots__ = ("quotation", "proposal")
    QUOTATION_FIELD_NUMBER: _ClassVar[int]
    PROPOSAL_FIELD_NUMBER: _ClassVar[int]
    quotation: Quotation
    proposal: Proposal
    def __init__(self, quotation: _Optional[_Union[Quotation, _Mapping]] = ..., proposal: _Optional[_Union[Proposal, _Mapping]] = ...) -> None: ...

class UpdateProposalRequest(_message.Message):
    __slots__ = ("quotation_id", "proposal_id", "proposal")
    QUOTATION_ID_FIELD_NUMBER: _ClassVar[int]
    PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    PROPOSAL_FIELD_NUMBER: _ClassVar[int]
    quotation_id: str
    proposal_id: str
    proposal: Proposal
    def __init__(self, quotation_id: _Optional[str] = ..., proposal_id: _Optional[str] = ..., proposal: _Optional[_Union[Proposal, _Mapping]] = ...) -> None: ...

class UpdateProposalResponse(_message.Message):
    __slots__ = ("quotation",)
    QUOTATION_FIELD_NUMBER: _ClassVar[int]
    quotation: Quotation
    def __init__(self, quotation: _Optional[_Union[Quotation, _Mapping]] = ...) -> None: ...

class DeleteProposalRequest(_message.Message):
    __slots__ = ("quotation_id", "proposal_id")
    QUOTATION_ID_FIELD_NUMBER: _ClassVar[int]
    PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    quotation_id: str
    proposal_id: str
    def __init__(self, quotation_id: _Optional[str] = ..., proposal_id: _Optional[str] = ...) -> None: ...

class DeleteProposalResponse(_message.Message):
    __slots__ = ("quotation",)
    QUOTATION_FIELD_NUMBER: _ClassVar[int]
    quotation: Quotation
    def __init__(self, quotation: _Optional[_Union[Quotation, _Mapping]] = ...) -> None: ...

class CloseRequest(_message.Message):
    __slots__ = ("id", "reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    reason: str
    def __init__(self, id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class CloseResponse(_message.Message):
    __slots__ = ("quotation",)
    QUOTATION_FIELD_NUMBER: _ClassVar[int]
    quotation: Quotation
    def __init__(self, quotation: _Optional[_Union[Quotation, _Mapping]] = ...) -> None: ...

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
