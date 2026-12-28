import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.protobuf import struct_pb2 as _struct_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from linksoft_sdk.pb.apps.report import report_pb2 as _report_pb2
from linksoft_sdk.pb.apps.vendas.rentcar.model import rentcar_model_pb2 as _rentcar_model_pb2
from linksoft_sdk.pb.apps.vendas.pedido import pedido_otica_pb2 as _pedido_otica_pb2
from linksoft_sdk.pb.apps.vendas.pedido import pedido_farmacia_pb2 as _pedido_farmacia_pb2
from linksoft_sdk.pb.apps.vendas.pedido import pedido_mesa_pb2 as _pedido_mesa_pb2
from linksoft_sdk.pb.apps.filemanager import filemanager_pb2 as _filemanager_pb2
from linksoft_sdk.pb.apps.vendas.readjustmentplan import readjustmentplan_pb2 as _readjustmentplan_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.apps.vendas.billingplan import billingplan_pb2 as _billingplan_pb2
from linksoft_sdk.pb.apps.vendas.inactivityrule import inactivityrule_pb2 as _inactivityrule_pb2
from linksoft_sdk.pb.imports import imports_pb2 as _imports_pb2
from linksoft_sdk.pb.exports import exports_pb2 as _exports_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class RepurchaseStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REPURCHASE_STATUS_UNSPECIFIED: _ClassVar[RepurchaseStatus]
    REPURCHASE_STATUS_PENDING: _ClassVar[RepurchaseStatus]
    REPURCHASE_STATUS_SENT: _ClassVar[RepurchaseStatus]
    REPURCHASE_STATUS_TEAM_ONLY: _ClassVar[RepurchaseStatus]
    REPURCHASE_STATUS_FAILED: _ClassVar[RepurchaseStatus]
    REPURCHASE_STATUS_BOUGHT_AGAIN: _ClassVar[RepurchaseStatus]
    REPURCHASE_STATUS_DISMISSED: _ClassVar[RepurchaseStatus]

class RespostaCliente(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RESPOSTA_CLIENTE_UNSPECIFIED: _ClassVar[RespostaCliente]
    RESPOSTA_CLIENTE_APROVADO: _ClassVar[RespostaCliente]
    RESPOSTA_CLIENTE_AJUSTE: _ClassVar[RespostaCliente]
    RESPOSTA_CLIENTE_CONVERSA: _ClassVar[RespostaCliente]
    RESPOSTA_CLIENTE_RECUSADO: _ClassVar[RespostaCliente]
    RESPOSTA_CLIENTE_MAIS_PRAZO: _ClassVar[RespostaCliente]

class ReportType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REPORT_TYPE_UNSPECIFIED: _ClassVar[ReportType]
    REPORT_TYPE_ORDER_SUMMARY: _ClassVar[ReportType]
    REPORT_TYPE_ORDER_SMALL_SUMMARY: _ClassVar[ReportType]
    REPORT_TYPE_PAYMENT_BY_ACQUIRER_SUMMARY: _ClassVar[ReportType]
    REPORT_TYPE_PAYMENT_BY_ACQUIRER_DETAIL: _ClassVar[ReportType]
    REPORT_TYPE_GROUP_BY_PAYMENT_METHOD_SUMMARY: _ClassVar[ReportType]
    REPORT_TYPE_GROUP_BY_PAYMENT_METHOD_DETAIL: _ClassVar[ReportType]
    REPORT_TYPE_GROUP_BY_DATE: _ClassVar[ReportType]
    REPORT_TYPE_GROUP_BY_PERSON: _ClassVar[ReportType]
    REPORT_TYPE_GROUP_BY_PRODUCT: _ClassVar[ReportType]
    REPORT_TYPE_GROUP_BY_SERVICE: _ClassVar[ReportType]
    REPORT_TYPE_GROUP_BY_CATEGORY: _ClassVar[ReportType]
    REPORT_TYPE_GROUP_BY_MANUFACTURER: _ClassVar[ReportType]
    REPORT_TYPE_GROUP_BY_SELLER_COMMISSION: _ClassVar[ReportType]
    REPORT_TYPE_SALES_SUMMARY: _ClassVar[ReportType]
    REPORT_TYPE_SALES_DETAIL: _ClassVar[ReportType]
    REPORT_TYPE_SALES_BY_PRODUCT: _ClassVar[ReportType]
    REPORT_TYPE_SALES_BY_SERVICE: _ClassVar[ReportType]
    REPORT_TYPE_SALES_BY_CATEGORY: _ClassVar[ReportType]
    REPORT_TYPE_SALES_FOR_DELIVERY: _ClassVar[ReportType]
    REPORT_TYPE_COMMISSION_BY_SELLER: _ClassVar[ReportType]
    REPORT_TYPE_GROUP_BY_SELLER: _ClassVar[ReportType]
    REPORT_TYPE_GROUP_BY_TECHNICAL_SERVICE: _ClassVar[ReportType]
    REPORT_TYPE_YEAR_MONTH: _ClassVar[ReportType]
    REPORT_TYPE_PROD_SERV_MOST_SOLD: _ClassVar[ReportType]
    REPORT_TYPE_PROD_MOST_PROFITABLE: _ClassVar[ReportType]
    REPORT_TYPE_SALES_BY_SELLER_UNIT_PRICE_DIFFERENCE: _ClassVar[ReportType]
    REPORT_TYPE_DASHBOARD_SALES_SUMMARY: _ClassVar[ReportType]
    REPORT_TYPE_DASHBOARD_SALES_TOP5: _ClassVar[ReportType]
    REPORT_TYPE_DASHBOARD_SALES_BY_REGION: _ClassVar[ReportType]
    REPORT_TYPE_DASHBOARD_SALES_KPI: _ClassVar[ReportType]
    REPORT_TYPE_ABC_CURVE_BY_PERSON: _ClassVar[ReportType]

class TipoMovimentacao(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TIPO_UNSPECIFIED: _ClassVar[TipoMovimentacao]
    TIPO_ALL: _ClassVar[TipoMovimentacao]
    TIPO_PEDIDO: _ClassVar[TipoMovimentacao]
    TIPO_ORCAMENTO: _ClassVar[TipoMovimentacao]
    TIPO_OS: _ClassVar[TipoMovimentacao]
    TIPO_AUTHORIZATION: _ClassVar[TipoMovimentacao]
    TIPO_CART: _ClassVar[TipoMovimentacao]
    TIPO_CONTRACTSALES: _ClassVar[TipoMovimentacao]
    TIPO_CONTRACT: _ClassVar[TipoMovimentacao]
    TIPO_RENT_CAR: _ClassVar[TipoMovimentacao]

class RecurrenceType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RECURRENCE_TYPE_UNSPECIFIED: _ClassVar[RecurrenceType]
    DAILY: _ClassVar[RecurrenceType]
    WEEKLY: _ClassVar[RecurrenceType]
    MONTHLY: _ClassVar[RecurrenceType]
    YEARLY: _ClassVar[RecurrenceType]

class Origin(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ORIGIN_MARKETPLACE: _ClassVar[Origin]
    ORIGIN_ONLINE_STORE: _ClassVar[Origin]
    ORIGIN_EXTERNAL_SALESMAN: _ClassVar[Origin]
    ORIGIN_GENERAL: _ClassVar[Origin]
    ORIGIN_PDV_OFFLINE: _ClassVar[Origin]
    ORIGIN_PDV_MOBILE: _ClassVar[Origin]
    ORIGIN_PDV_DESKTOP: _ClassVar[Origin]
    ORIGIN_PDV: _ClassVar[Origin]

class AppType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    APP_TYPE_UNKNOWN: _ClassVar[AppType]
    APP_TYPE_DESKTOP_WINDOWS: _ClassVar[AppType]
    APP_TYPE_MOBILE_ANDROID: _ClassVar[AppType]
    APP_TYPE_MOBILE_IOS: _ClassVar[AppType]

class SyncStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SYNC_STATUS_UNSPECIFIED: _ClassVar[SyncStatus]
    SYNC_STATUS_PENDING: _ClassVar[SyncStatus]
    SYNC_STATUS_SYNCED: _ClassVar[SyncStatus]
    SYNC_STATUS_CONFLICT: _ClassVar[SyncStatus]
    SYNC_STATUS_ERROR: _ClassVar[SyncStatus]

class TipoGarantia(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TIPO_GARANTIA_UNSPECIFIED: _ClassVar[TipoGarantia]
    TIPO_GARANTIA_EMPRESA: _ClassVar[TipoGarantia]
    TIPO_GARANTIA_FORNECEDOR: _ClassVar[TipoGarantia]

class CheckoutPaymentChargeMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CHECKOUT_PAYMENT_CHARGE_MODE_UNSPECIFIED: _ClassVar[CheckoutPaymentChargeMode]
    CHECKOUT_PAYMENT_CHARGE_MODE_ONLINE: _ClassVar[CheckoutPaymentChargeMode]
    CHECKOUT_PAYMENT_CHARGE_MODE_OFFLINE: _ClassVar[CheckoutPaymentChargeMode]

class CheckoutPaymentContext(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CHECKOUT_PAYMENT_CONTEXT_UNSPECIFIED: _ClassVar[CheckoutPaymentContext]
    CHECKOUT_PAYMENT_CONTEXT_ANY: _ClassVar[CheckoutPaymentContext]
    CHECKOUT_PAYMENT_CONTEXT_PICKUP: _ClassVar[CheckoutPaymentContext]
    CHECKOUT_PAYMENT_CONTEXT_DELIVERY: _ClassVar[CheckoutPaymentContext]

class ContractType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONTRACT_TYPE_UNSPECIFIED: _ClassVar[ContractType]
    CONTRACT_TYPE_PRE_PAID: _ClassVar[ContractType]
    CONTRACT_TYPE_POST_PAID: _ClassVar[ContractType]

class ContractStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONTRACT_STATUS_UNSPECIFIED: _ClassVar[ContractStatus]
    CONTRACT_STATUS_ACTIVE: _ClassVar[ContractStatus]
    CONTRACT_STATUS_INACTIVE: _ClassVar[ContractStatus]
    CONTRACT_STATUS_CANCELED: _ClassVar[ContractStatus]
    CONTRACT_STATUS_BLOCKED: _ClassVar[ContractStatus]
    CONTRACT_STATUS_TRIAL: _ClassVar[ContractStatus]
    CONTRACT_STATUS_SUSPENDED: _ClassVar[ContractStatus]
    CONTRACT_STATUS_TRIAL_EXPIRED: _ClassVar[ContractStatus]

class ServicoCategoria(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SERVICO_CATEGORIA_UNSPECIFIED: _ClassVar[ServicoCategoria]
    SERVICO_CATEGORIA_DESLOCAMENTO: _ClassVar[ServicoCategoria]
    SERVICO_CATEGORIA_TERCEIROS: _ClassVar[ServicoCategoria]
    SERVICO_CATEGORIA_OUTROS: _ClassVar[ServicoCategoria]

class MomentoEmissao(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MOMENTO_EMISSAO_PAGAMENTO: _ClassVar[MomentoEmissao]
    MOMENTO_EMISSAO_DIAS_ANTES_VENCIMENTO: _ClassVar[MomentoEmissao]
    MOMENTO_EMISSAO_COBRANCA: _ClassVar[MomentoEmissao]
    MOMENTO_EMISSAO_DIA_DO_MES: _ClassVar[MomentoEmissao]

class DanfeFormat(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DANFE_FORMAT_UNSPECIFIED: _ClassVar[DanfeFormat]
    DANFE_FORMAT_PDF: _ClassVar[DanfeFormat]
    DANFE_FORMAT_REPORT: _ClassVar[DanfeFormat]
    DANFE_FORMAT_HTML: _ClassVar[DanfeFormat]

class DeliveryMethod(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DELIVERY_METHOD_UNSPECIFIED: _ClassVar[DeliveryMethod]
    DELIVERY_METHOD_STANDARD: _ClassVar[DeliveryMethod]
    DELIVERY_METHOD_EXPRESS: _ClassVar[DeliveryMethod]
    DELIVERY_METHOD_PICKUP: _ClassVar[DeliveryMethod]
    DELIVERY_METHOD_CORREIOS_PAC: _ClassVar[DeliveryMethod]
    DELIVERY_METHOD_CORREIOS_SEDEX: _ClassVar[DeliveryMethod]
    DELIVERY_METHOD_CORREIOS_SEDEX10: _ClassVar[DeliveryMethod]
    DELIVERY_METHOD_CUSTOM: _ClassVar[DeliveryMethod]

class BaseApuracao(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BASE_APURACAO_DOCUMENTO: _ClassVar[BaseApuracao]
    BASE_APURACAO_PAGAMENTO: _ClassVar[BaseApuracao]
REPURCHASE_STATUS_UNSPECIFIED: RepurchaseStatus
REPURCHASE_STATUS_PENDING: RepurchaseStatus
REPURCHASE_STATUS_SENT: RepurchaseStatus
REPURCHASE_STATUS_TEAM_ONLY: RepurchaseStatus
REPURCHASE_STATUS_FAILED: RepurchaseStatus
REPURCHASE_STATUS_BOUGHT_AGAIN: RepurchaseStatus
REPURCHASE_STATUS_DISMISSED: RepurchaseStatus
RESPOSTA_CLIENTE_UNSPECIFIED: RespostaCliente
RESPOSTA_CLIENTE_APROVADO: RespostaCliente
RESPOSTA_CLIENTE_AJUSTE: RespostaCliente
RESPOSTA_CLIENTE_CONVERSA: RespostaCliente
RESPOSTA_CLIENTE_RECUSADO: RespostaCliente
RESPOSTA_CLIENTE_MAIS_PRAZO: RespostaCliente
REPORT_TYPE_UNSPECIFIED: ReportType
REPORT_TYPE_ORDER_SUMMARY: ReportType
REPORT_TYPE_ORDER_SMALL_SUMMARY: ReportType
REPORT_TYPE_PAYMENT_BY_ACQUIRER_SUMMARY: ReportType
REPORT_TYPE_PAYMENT_BY_ACQUIRER_DETAIL: ReportType
REPORT_TYPE_GROUP_BY_PAYMENT_METHOD_SUMMARY: ReportType
REPORT_TYPE_GROUP_BY_PAYMENT_METHOD_DETAIL: ReportType
REPORT_TYPE_GROUP_BY_DATE: ReportType
REPORT_TYPE_GROUP_BY_PERSON: ReportType
REPORT_TYPE_GROUP_BY_PRODUCT: ReportType
REPORT_TYPE_GROUP_BY_SERVICE: ReportType
REPORT_TYPE_GROUP_BY_CATEGORY: ReportType
REPORT_TYPE_GROUP_BY_MANUFACTURER: ReportType
REPORT_TYPE_GROUP_BY_SELLER_COMMISSION: ReportType
REPORT_TYPE_SALES_SUMMARY: ReportType
REPORT_TYPE_SALES_DETAIL: ReportType
REPORT_TYPE_SALES_BY_PRODUCT: ReportType
REPORT_TYPE_SALES_BY_SERVICE: ReportType
REPORT_TYPE_SALES_BY_CATEGORY: ReportType
REPORT_TYPE_SALES_FOR_DELIVERY: ReportType
REPORT_TYPE_COMMISSION_BY_SELLER: ReportType
REPORT_TYPE_GROUP_BY_SELLER: ReportType
REPORT_TYPE_GROUP_BY_TECHNICAL_SERVICE: ReportType
REPORT_TYPE_YEAR_MONTH: ReportType
REPORT_TYPE_PROD_SERV_MOST_SOLD: ReportType
REPORT_TYPE_PROD_MOST_PROFITABLE: ReportType
REPORT_TYPE_SALES_BY_SELLER_UNIT_PRICE_DIFFERENCE: ReportType
REPORT_TYPE_DASHBOARD_SALES_SUMMARY: ReportType
REPORT_TYPE_DASHBOARD_SALES_TOP5: ReportType
REPORT_TYPE_DASHBOARD_SALES_BY_REGION: ReportType
REPORT_TYPE_DASHBOARD_SALES_KPI: ReportType
REPORT_TYPE_ABC_CURVE_BY_PERSON: ReportType
TIPO_UNSPECIFIED: TipoMovimentacao
TIPO_ALL: TipoMovimentacao
TIPO_PEDIDO: TipoMovimentacao
TIPO_ORCAMENTO: TipoMovimentacao
TIPO_OS: TipoMovimentacao
TIPO_AUTHORIZATION: TipoMovimentacao
TIPO_CART: TipoMovimentacao
TIPO_CONTRACTSALES: TipoMovimentacao
TIPO_CONTRACT: TipoMovimentacao
TIPO_RENT_CAR: TipoMovimentacao
RECURRENCE_TYPE_UNSPECIFIED: RecurrenceType
DAILY: RecurrenceType
WEEKLY: RecurrenceType
MONTHLY: RecurrenceType
YEARLY: RecurrenceType
ORIGIN_MARKETPLACE: Origin
ORIGIN_ONLINE_STORE: Origin
ORIGIN_EXTERNAL_SALESMAN: Origin
ORIGIN_GENERAL: Origin
ORIGIN_PDV_OFFLINE: Origin
ORIGIN_PDV_MOBILE: Origin
ORIGIN_PDV_DESKTOP: Origin
ORIGIN_PDV: Origin
APP_TYPE_UNKNOWN: AppType
APP_TYPE_DESKTOP_WINDOWS: AppType
APP_TYPE_MOBILE_ANDROID: AppType
APP_TYPE_MOBILE_IOS: AppType
SYNC_STATUS_UNSPECIFIED: SyncStatus
SYNC_STATUS_PENDING: SyncStatus
SYNC_STATUS_SYNCED: SyncStatus
SYNC_STATUS_CONFLICT: SyncStatus
SYNC_STATUS_ERROR: SyncStatus
TIPO_GARANTIA_UNSPECIFIED: TipoGarantia
TIPO_GARANTIA_EMPRESA: TipoGarantia
TIPO_GARANTIA_FORNECEDOR: TipoGarantia
CHECKOUT_PAYMENT_CHARGE_MODE_UNSPECIFIED: CheckoutPaymentChargeMode
CHECKOUT_PAYMENT_CHARGE_MODE_ONLINE: CheckoutPaymentChargeMode
CHECKOUT_PAYMENT_CHARGE_MODE_OFFLINE: CheckoutPaymentChargeMode
CHECKOUT_PAYMENT_CONTEXT_UNSPECIFIED: CheckoutPaymentContext
CHECKOUT_PAYMENT_CONTEXT_ANY: CheckoutPaymentContext
CHECKOUT_PAYMENT_CONTEXT_PICKUP: CheckoutPaymentContext
CHECKOUT_PAYMENT_CONTEXT_DELIVERY: CheckoutPaymentContext
CONTRACT_TYPE_UNSPECIFIED: ContractType
CONTRACT_TYPE_PRE_PAID: ContractType
CONTRACT_TYPE_POST_PAID: ContractType
CONTRACT_STATUS_UNSPECIFIED: ContractStatus
CONTRACT_STATUS_ACTIVE: ContractStatus
CONTRACT_STATUS_INACTIVE: ContractStatus
CONTRACT_STATUS_CANCELED: ContractStatus
CONTRACT_STATUS_BLOCKED: ContractStatus
CONTRACT_STATUS_TRIAL: ContractStatus
CONTRACT_STATUS_SUSPENDED: ContractStatus
CONTRACT_STATUS_TRIAL_EXPIRED: ContractStatus
SERVICO_CATEGORIA_UNSPECIFIED: ServicoCategoria
SERVICO_CATEGORIA_DESLOCAMENTO: ServicoCategoria
SERVICO_CATEGORIA_TERCEIROS: ServicoCategoria
SERVICO_CATEGORIA_OUTROS: ServicoCategoria
MOMENTO_EMISSAO_PAGAMENTO: MomentoEmissao
MOMENTO_EMISSAO_DIAS_ANTES_VENCIMENTO: MomentoEmissao
MOMENTO_EMISSAO_COBRANCA: MomentoEmissao
MOMENTO_EMISSAO_DIA_DO_MES: MomentoEmissao
DANFE_FORMAT_UNSPECIFIED: DanfeFormat
DANFE_FORMAT_PDF: DanfeFormat
DANFE_FORMAT_REPORT: DanfeFormat
DANFE_FORMAT_HTML: DanfeFormat
DELIVERY_METHOD_UNSPECIFIED: DeliveryMethod
DELIVERY_METHOD_STANDARD: DeliveryMethod
DELIVERY_METHOD_EXPRESS: DeliveryMethod
DELIVERY_METHOD_PICKUP: DeliveryMethod
DELIVERY_METHOD_CORREIOS_PAC: DeliveryMethod
DELIVERY_METHOD_CORREIOS_SEDEX: DeliveryMethod
DELIVERY_METHOD_CORREIOS_SEDEX10: DeliveryMethod
DELIVERY_METHOD_CUSTOM: DeliveryMethod
BASE_APURACAO_DOCUMENTO: BaseApuracao
BASE_APURACAO_PAGAMENTO: BaseApuracao

class DashboardVendasRequest(_message.Message):
    __slots__ = ("mes", "documento", "start_date", "end_date")
    MES_FIELD_NUMBER: _ClassVar[int]
    DOCUMENTO_FIELD_NUMBER: _ClassVar[int]
    START_DATE_FIELD_NUMBER: _ClassVar[int]
    END_DATE_FIELD_NUMBER: _ClassVar[int]
    mes: str
    documento: str
    start_date: str
    end_date: str
    def __init__(self, mes: _Optional[str] = ..., documento: _Optional[str] = ..., start_date: _Optional[str] = ..., end_date: _Optional[str] = ...) -> None: ...

class GetQuickProdutosRequest(_message.Message):
    __slots__ = ("dias", "limit")
    DIAS_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    dias: int
    limit: int
    def __init__(self, dias: _Optional[int] = ..., limit: _Optional[int] = ...) -> None: ...

class QuickProduto(_message.Message):
    __slots__ = ("produtoId", "nome", "codigo", "un", "valorUnitario", "categoriaId", "categoriaNome", "imagemUrl")
    PRODUTOID_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    UN_FIELD_NUMBER: _ClassVar[int]
    VALORUNITARIO_FIELD_NUMBER: _ClassVar[int]
    CATEGORIAID_FIELD_NUMBER: _ClassVar[int]
    CATEGORIANOME_FIELD_NUMBER: _ClassVar[int]
    IMAGEMURL_FIELD_NUMBER: _ClassVar[int]
    produtoId: str
    nome: str
    codigo: str
    un: str
    valorUnitario: float
    categoriaId: str
    categoriaNome: str
    imagemUrl: str
    def __init__(self, produtoId: _Optional[str] = ..., nome: _Optional[str] = ..., codigo: _Optional[str] = ..., un: _Optional[str] = ..., valorUnitario: _Optional[float] = ..., categoriaId: _Optional[str] = ..., categoriaNome: _Optional[str] = ..., imagemUrl: _Optional[str] = ...) -> None: ...

class GetQuickProdutosResponse(_message.Message):
    __slots__ = ("maisVendidos", "recentes")
    MAISVENDIDOS_FIELD_NUMBER: _ClassVar[int]
    RECENTES_FIELD_NUMBER: _ClassVar[int]
    maisVendidos: _containers.RepeatedCompositeFieldContainer[QuickProduto]
    recentes: _containers.RepeatedCompositeFieldContainer[QuickProduto]
    def __init__(self, maisVendidos: _Optional[_Iterable[_Union[QuickProduto, _Mapping]]] = ..., recentes: _Optional[_Iterable[_Union[QuickProduto, _Mapping]]] = ...) -> None: ...

class EnviarProducaoRequest(_message.Message):
    __slots__ = ("pedidoId", "reimprimir", "itemIds")
    PEDIDOID_FIELD_NUMBER: _ClassVar[int]
    REIMPRIMIR_FIELD_NUMBER: _ClassVar[int]
    ITEMIDS_FIELD_NUMBER: _ClassVar[int]
    pedidoId: str
    reimprimir: bool
    itemIds: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, pedidoId: _Optional[str] = ..., reimprimir: _Optional[bool] = ..., itemIds: _Optional[_Iterable[str]] = ...) -> None: ...

class ImpressoraProducao(_message.Message):
    __slots__ = ("id", "nome", "tipoConexao", "host", "porta", "modelo", "grupo")
    ID_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    TIPOCONEXAO_FIELD_NUMBER: _ClassVar[int]
    HOST_FIELD_NUMBER: _ClassVar[int]
    PORTA_FIELD_NUMBER: _ClassVar[int]
    MODELO_FIELD_NUMBER: _ClassVar[int]
    GRUPO_FIELD_NUMBER: _ClassVar[int]
    id: str
    nome: str
    tipoConexao: str
    host: str
    porta: int
    modelo: int
    grupo: str
    def __init__(self, id: _Optional[str] = ..., nome: _Optional[str] = ..., tipoConexao: _Optional[str] = ..., host: _Optional[str] = ..., porta: _Optional[int] = ..., modelo: _Optional[int] = ..., grupo: _Optional[str] = ...) -> None: ...

class ProducaoItem(_message.Message):
    __slots__ = ("itemId", "nome", "quantidade", "un", "obs")
    ITEMID_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    QUANTIDADE_FIELD_NUMBER: _ClassVar[int]
    UN_FIELD_NUMBER: _ClassVar[int]
    OBS_FIELD_NUMBER: _ClassVar[int]
    itemId: str
    nome: str
    quantidade: float
    un: str
    obs: str
    def __init__(self, itemId: _Optional[str] = ..., nome: _Optional[str] = ..., quantidade: _Optional[float] = ..., un: _Optional[str] = ..., obs: _Optional[str] = ...) -> None: ...

class ProducaoJob(_message.Message):
    __slots__ = ("impressora", "mesaCartao", "setor", "dataHora", "itens")
    IMPRESSORA_FIELD_NUMBER: _ClassVar[int]
    MESACARTAO_FIELD_NUMBER: _ClassVar[int]
    SETOR_FIELD_NUMBER: _ClassVar[int]
    DATAHORA_FIELD_NUMBER: _ClassVar[int]
    ITENS_FIELD_NUMBER: _ClassVar[int]
    impressora: ImpressoraProducao
    mesaCartao: str
    setor: str
    dataHora: str
    itens: _containers.RepeatedCompositeFieldContainer[ProducaoItem]
    def __init__(self, impressora: _Optional[_Union[ImpressoraProducao, _Mapping]] = ..., mesaCartao: _Optional[str] = ..., setor: _Optional[str] = ..., dataHora: _Optional[str] = ..., itens: _Optional[_Iterable[_Union[ProducaoItem, _Mapping]]] = ...) -> None: ...

class EnviarProducaoResponse(_message.Message):
    __slots__ = ("jobs",)
    JOBS_FIELD_NUMBER: _ClassVar[int]
    jobs: _containers.RepeatedCompositeFieldContainer[ProducaoJob]
    def __init__(self, jobs: _Optional[_Iterable[_Union[ProducaoJob, _Mapping]]] = ...) -> None: ...

class ConfirmacaoImpressaoItem(_message.Message):
    __slots__ = ("itemId", "impresso", "erro")
    ITEMID_FIELD_NUMBER: _ClassVar[int]
    IMPRESSO_FIELD_NUMBER: _ClassVar[int]
    ERRO_FIELD_NUMBER: _ClassVar[int]
    itemId: str
    impresso: bool
    erro: str
    def __init__(self, itemId: _Optional[str] = ..., impresso: _Optional[bool] = ..., erro: _Optional[str] = ...) -> None: ...

class ConfirmarImpressaoProducaoRequest(_message.Message):
    __slots__ = ("pedidoId", "itens")
    PEDIDOID_FIELD_NUMBER: _ClassVar[int]
    ITENS_FIELD_NUMBER: _ClassVar[int]
    pedidoId: str
    itens: _containers.RepeatedCompositeFieldContainer[ConfirmacaoImpressaoItem]
    def __init__(self, pedidoId: _Optional[str] = ..., itens: _Optional[_Iterable[_Union[ConfirmacaoImpressaoItem, _Mapping]]] = ...) -> None: ...

class ConfirmarImpressaoProducaoResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class MarcarItemEntregueRequest(_message.Message):
    __slots__ = ("pedidoId", "itemIds", "entregue")
    PEDIDOID_FIELD_NUMBER: _ClassVar[int]
    ITEMIDS_FIELD_NUMBER: _ClassVar[int]
    ENTREGUE_FIELD_NUMBER: _ClassVar[int]
    pedidoId: str
    itemIds: _containers.RepeatedScalarFieldContainer[str]
    entregue: bool
    def __init__(self, pedidoId: _Optional[str] = ..., itemIds: _Optional[_Iterable[str]] = ..., entregue: _Optional[bool] = ...) -> None: ...

class MarcarItemEntregueResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class WarrantyDashboardRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class WarrantyDashboardMes(_message.Message):
    __slots__ = ("anoMes", "itens", "valor")
    ANOMES_FIELD_NUMBER: _ClassVar[int]
    ITENS_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    anoMes: str
    itens: int
    valor: float
    def __init__(self, anoMes: _Optional[str] = ..., itens: _Optional[int] = ..., valor: _Optional[float] = ...) -> None: ...

class WarrantyDashboardResponse(_message.Message):
    __slots__ = ("totalItens", "totalPedidos", "valorTotal", "breakdownMensal")
    TOTALITENS_FIELD_NUMBER: _ClassVar[int]
    TOTALPEDIDOS_FIELD_NUMBER: _ClassVar[int]
    VALORTOTAL_FIELD_NUMBER: _ClassVar[int]
    BREAKDOWNMENSAL_FIELD_NUMBER: _ClassVar[int]
    totalItens: int
    totalPedidos: int
    valorTotal: float
    breakdownMensal: _containers.RepeatedCompositeFieldContainer[WarrantyDashboardMes]
    def __init__(self, totalItens: _Optional[int] = ..., totalPedidos: _Optional[int] = ..., valorTotal: _Optional[float] = ..., breakdownMensal: _Optional[_Iterable[_Union[WarrantyDashboardMes, _Mapping]]] = ...) -> None: ...

class CreatePedidoRequest(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class CreatePedidoResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class UpdatePedidoRequest(_message.Message):
    __slots__ = ("id", "pedido", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    pedido: Pedido
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., pedido: _Optional[_Union[Pedido, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdatePedidoResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class DeletePedidoRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeletePedidoResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListPedidoRequest(_message.Message):
    __slots__ = ("ids", "nome", "pedido", "merged", "seller_only", "seller_id", "generated_nfe", "generated_nfce", "nfe_id", "nfce_id", "nfse_id", "person_id", "contract_number", "types", "status", "products_id", "payment_method_id", "due_date_gte", "due_date_lte", "created_at_gte", "created_at_lte", "closeDateGte", "closeDateLte", "deliveryDateGte", "deliveryDateLte", "recurrenceDateGte", "recurrenceDateLte", "dataHoraRegistroGte", "dataHoraRegistroLte", "totalGte", "totalLte", "payment_id", "filter", "currency", "categoryId", "recurrence_type", "recurrence_increment", "contract_type", "source", "source_id")
    IDS_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    MERGED_FIELD_NUMBER: _ClassVar[int]
    SELLER_ONLY_FIELD_NUMBER: _ClassVar[int]
    SELLER_ID_FIELD_NUMBER: _ClassVar[int]
    GENERATED_NFE_FIELD_NUMBER: _ClassVar[int]
    GENERATED_NFCE_FIELD_NUMBER: _ClassVar[int]
    NFE_ID_FIELD_NUMBER: _ClassVar[int]
    NFCE_ID_FIELD_NUMBER: _ClassVar[int]
    NFSE_ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    CONTRACT_NUMBER_FIELD_NUMBER: _ClassVar[int]
    TYPES_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PRODUCTS_ID_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_METHOD_ID_FIELD_NUMBER: _ClassVar[int]
    DUE_DATE_GTE_FIELD_NUMBER: _ClassVar[int]
    DUE_DATE_LTE_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_GTE_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_LTE_FIELD_NUMBER: _ClassVar[int]
    CLOSEDATEGTE_FIELD_NUMBER: _ClassVar[int]
    CLOSEDATELTE_FIELD_NUMBER: _ClassVar[int]
    DELIVERYDATEGTE_FIELD_NUMBER: _ClassVar[int]
    DELIVERYDATELTE_FIELD_NUMBER: _ClassVar[int]
    RECURRENCEDATEGTE_FIELD_NUMBER: _ClassVar[int]
    RECURRENCEDATELTE_FIELD_NUMBER: _ClassVar[int]
    DATAHORAREGISTROGTE_FIELD_NUMBER: _ClassVar[int]
    DATAHORAREGISTROLTE_FIELD_NUMBER: _ClassVar[int]
    TOTALGTE_FIELD_NUMBER: _ClassVar[int]
    TOTALLTE_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_ID_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    CURRENCY_FIELD_NUMBER: _ClassVar[int]
    CATEGORYID_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_INCREMENT_FIELD_NUMBER: _ClassVar[int]
    CONTRACT_TYPE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    nome: str
    pedido: Pedido
    merged: _metadata_pb2.Boolean
    seller_only: _metadata_pb2.Boolean
    seller_id: str
    generated_nfe: _metadata_pb2.Boolean
    generated_nfce: _metadata_pb2.Boolean
    nfe_id: str
    nfce_id: str
    nfse_id: str
    person_id: str
    contract_number: str
    types: _containers.RepeatedScalarFieldContainer[str]
    status: _containers.RepeatedScalarFieldContainer[str]
    products_id: _containers.RepeatedScalarFieldContainer[str]
    payment_method_id: _containers.RepeatedScalarFieldContainer[str]
    due_date_gte: _timestamp_pb2.Timestamp
    due_date_lte: _timestamp_pb2.Timestamp
    created_at_gte: _timestamp_pb2.Timestamp
    created_at_lte: _timestamp_pb2.Timestamp
    closeDateGte: _timestamp_pb2.Timestamp
    closeDateLte: _timestamp_pb2.Timestamp
    deliveryDateGte: _timestamp_pb2.Timestamp
    deliveryDateLte: _timestamp_pb2.Timestamp
    recurrenceDateGte: _timestamp_pb2.Timestamp
    recurrenceDateLte: _timestamp_pb2.Timestamp
    dataHoraRegistroGte: _timestamp_pb2.Timestamp
    dataHoraRegistroLte: _timestamp_pb2.Timestamp
    totalGte: float
    totalLte: float
    payment_id: str
    filter: _filter_pb2.Filter
    currency: _containers.RepeatedScalarFieldContainer[str]
    categoryId: str
    recurrence_type: str
    recurrence_increment: int
    contract_type: str
    source: str
    source_id: str
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., nome: _Optional[str] = ..., pedido: _Optional[_Union[Pedido, _Mapping]] = ..., merged: _Optional[_Union[_metadata_pb2.Boolean, str]] = ..., seller_only: _Optional[_Union[_metadata_pb2.Boolean, str]] = ..., seller_id: _Optional[str] = ..., generated_nfe: _Optional[_Union[_metadata_pb2.Boolean, str]] = ..., generated_nfce: _Optional[_Union[_metadata_pb2.Boolean, str]] = ..., nfe_id: _Optional[str] = ..., nfce_id: _Optional[str] = ..., nfse_id: _Optional[str] = ..., person_id: _Optional[str] = ..., contract_number: _Optional[str] = ..., types: _Optional[_Iterable[str]] = ..., status: _Optional[_Iterable[str]] = ..., products_id: _Optional[_Iterable[str]] = ..., payment_method_id: _Optional[_Iterable[str]] = ..., due_date_gte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., due_date_lte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., created_at_gte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., created_at_lte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., closeDateGte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., closeDateLte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., deliveryDateGte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., deliveryDateLte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., recurrenceDateGte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., recurrenceDateLte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., dataHoraRegistroGte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., dataHoraRegistroLte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., totalGte: _Optional[float] = ..., totalLte: _Optional[float] = ..., payment_id: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., currency: _Optional[_Iterable[str]] = ..., categoryId: _Optional[str] = ..., recurrence_type: _Optional[str] = ..., recurrence_increment: _Optional[int] = ..., contract_type: _Optional[str] = ..., source: _Optional[str] = ..., source_id: _Optional[str] = ...) -> None: ...

class CancelPedidoRequest(_message.Message):
    __slots__ = ("id", "reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    reason: str
    def __init__(self, id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class CreateFromAgendaEventRequest(_message.Message):
    __slots__ = ("event_id", "payment_deadline", "origin", "hide_customer")
    EVENT_ID_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_DEADLINE_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    HIDE_CUSTOMER_FIELD_NUMBER: _ClassVar[int]
    event_id: str
    payment_deadline: _timestamp_pb2.Timestamp
    origin: OriginInfo
    hide_customer: bool
    def __init__(self, event_id: _Optional[str] = ..., payment_deadline: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., origin: _Optional[_Union[OriginInfo, _Mapping]] = ..., hide_customer: _Optional[bool] = ...) -> None: ...

class CreateFromAgendaEventResponse(_message.Message):
    __slots__ = ("pedido", "reused")
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    REUSED_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    reused: bool
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ..., reused: _Optional[bool] = ...) -> None: ...

class CancelPedidoResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class ClonePedidoRequest(_message.Message):
    __slots__ = ("id", "reason", "use_current_prices")
    ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    USE_CURRENT_PRICES_FIELD_NUMBER: _ClassVar[int]
    id: str
    reason: str
    use_current_prices: bool
    def __init__(self, id: _Optional[str] = ..., reason: _Optional[str] = ..., use_current_prices: _Optional[bool] = ...) -> None: ...

class ClonePedidoResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class ListRepurchasesRequest(_message.Message):
    __slots__ = ("to", "statuses", "customer_id", "item_id")
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    STATUSES_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    to: _timestamp_pb2.Timestamp
    statuses: _containers.RepeatedScalarFieldContainer[RepurchaseStatus]
    customer_id: str
    item_id: str
    def __init__(self, to: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., statuses: _Optional[_Iterable[_Union[RepurchaseStatus, str]]] = ..., customer_id: _Optional[str] = ..., item_id: _Optional[str] = ..., **kwargs) -> None: ...

class ListRepurchasesResponse(_message.Message):
    __slots__ = ("repurchases",)
    REPURCHASES_FIELD_NUMBER: _ClassVar[int]
    repurchases: _containers.RepeatedCompositeFieldContainer[Repurchase]
    def __init__(self, repurchases: _Optional[_Iterable[_Union[Repurchase, _Mapping]]] = ...) -> None: ...

class Repurchase(_message.Message):
    __slots__ = ("order_id", "order_number", "order_type", "line_id", "item_id", "item_name", "service", "quantity", "total", "days", "purchased_at", "remind_at", "customer_id", "customer_name", "customer_phone", "customer_email", "status", "handled_at", "channel", "detail", "postponed_days", "new_order_id", "new_order_number", "history")
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    ORDER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ORDER_TYPE_FIELD_NUMBER: _ClassVar[int]
    LINE_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_NAME_FIELD_NUMBER: _ClassVar[int]
    SERVICE_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    DAYS_FIELD_NUMBER: _ClassVar[int]
    PURCHASED_AT_FIELD_NUMBER: _ClassVar[int]
    REMIND_AT_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_ID_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_NAME_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_PHONE_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_EMAIL_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    HANDLED_AT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    POSTPONED_DAYS_FIELD_NUMBER: _ClassVar[int]
    NEW_ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    NEW_ORDER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    HISTORY_FIELD_NUMBER: _ClassVar[int]
    order_id: str
    order_number: int
    order_type: str
    line_id: str
    item_id: str
    item_name: str
    service: bool
    quantity: float
    total: float
    days: int
    purchased_at: _timestamp_pb2.Timestamp
    remind_at: _timestamp_pb2.Timestamp
    customer_id: str
    customer_name: str
    customer_phone: str
    customer_email: str
    status: RepurchaseStatus
    handled_at: _timestamp_pb2.Timestamp
    channel: str
    detail: str
    postponed_days: int
    new_order_id: str
    new_order_number: int
    history: _containers.RepeatedCompositeFieldContainer[RepurchaseEvent]
    def __init__(self, order_id: _Optional[str] = ..., order_number: _Optional[int] = ..., order_type: _Optional[str] = ..., line_id: _Optional[str] = ..., item_id: _Optional[str] = ..., item_name: _Optional[str] = ..., service: _Optional[bool] = ..., quantity: _Optional[float] = ..., total: _Optional[float] = ..., days: _Optional[int] = ..., purchased_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., remind_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., customer_id: _Optional[str] = ..., customer_name: _Optional[str] = ..., customer_phone: _Optional[str] = ..., customer_email: _Optional[str] = ..., status: _Optional[_Union[RepurchaseStatus, str]] = ..., handled_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., channel: _Optional[str] = ..., detail: _Optional[str] = ..., postponed_days: _Optional[int] = ..., new_order_id: _Optional[str] = ..., new_order_number: _Optional[int] = ..., history: _Optional[_Iterable[_Union[RepurchaseEvent, _Mapping]]] = ...) -> None: ...

class RepurchaseEvent(_message.Message):
    __slots__ = ("at", "title", "detail")
    AT_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    at: _timestamp_pb2.Timestamp
    title: str
    detail: str
    def __init__(self, at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., title: _Optional[str] = ..., detail: _Optional[str] = ...) -> None: ...

class SendRepurchaseReminderRequest(_message.Message):
    __slots__ = ("order_id", "line_ids", "channel", "destination", "integration_id", "message_template_id", "local_app")
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    LINE_IDS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    DESTINATION_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TEMPLATE_ID_FIELD_NUMBER: _ClassVar[int]
    LOCAL_APP_FIELD_NUMBER: _ClassVar[int]
    order_id: str
    line_ids: _containers.RepeatedScalarFieldContainer[str]
    channel: str
    destination: str
    integration_id: str
    message_template_id: str
    local_app: bool
    def __init__(self, order_id: _Optional[str] = ..., line_ids: _Optional[_Iterable[str]] = ..., channel: _Optional[str] = ..., destination: _Optional[str] = ..., integration_id: _Optional[str] = ..., message_template_id: _Optional[str] = ..., local_app: _Optional[bool] = ...) -> None: ...

class SendRepurchaseReminderResponse(_message.Message):
    __slots__ = ("channel", "message_id", "local_app_message", "destination")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    LOCAL_APP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    DESTINATION_FIELD_NUMBER: _ClassVar[int]
    channel: str
    message_id: str
    local_app_message: str
    destination: str
    def __init__(self, channel: _Optional[str] = ..., message_id: _Optional[str] = ..., local_app_message: _Optional[str] = ..., destination: _Optional[str] = ...) -> None: ...

class DismissRepurchaseReminderRequest(_message.Message):
    __slots__ = ("order_id", "line_ids", "reason")
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    LINE_IDS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    order_id: str
    line_ids: _containers.RepeatedScalarFieldContainer[str]
    reason: str
    def __init__(self, order_id: _Optional[str] = ..., line_ids: _Optional[_Iterable[str]] = ..., reason: _Optional[str] = ...) -> None: ...

class DismissRepurchaseReminderResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class PostponeRepurchaseReminderRequest(_message.Message):
    __slots__ = ("order_id", "line_ids", "days")
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    LINE_IDS_FIELD_NUMBER: _ClassVar[int]
    DAYS_FIELD_NUMBER: _ClassVar[int]
    order_id: str
    line_ids: _containers.RepeatedScalarFieldContainer[str]
    days: int
    def __init__(self, order_id: _Optional[str] = ..., line_ids: _Optional[_Iterable[str]] = ..., days: _Optional[int] = ...) -> None: ...

class PostponeRepurchaseReminderResponse(_message.Message):
    __slots__ = ("repurchases",)
    REPURCHASES_FIELD_NUMBER: _ClassVar[int]
    repurchases: _containers.RepeatedCompositeFieldContainer[Repurchase]
    def __init__(self, repurchases: _Optional[_Iterable[_Union[Repurchase, _Mapping]]] = ...) -> None: ...

class ReactivateRepurchaseReminderRequest(_message.Message):
    __slots__ = ("order_id", "line_ids")
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    LINE_IDS_FIELD_NUMBER: _ClassVar[int]
    order_id: str
    line_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, order_id: _Optional[str] = ..., line_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class ReactivateRepurchaseReminderResponse(_message.Message):
    __slots__ = ("repurchases",)
    REPURCHASES_FIELD_NUMBER: _ClassVar[int]
    repurchases: _containers.RepeatedCompositeFieldContainer[Repurchase]
    def __init__(self, repurchases: _Optional[_Iterable[_Union[Repurchase, _Mapping]]] = ...) -> None: ...

class SuggestRepurchaseDaysRequest(_message.Message):
    __slots__ = ("customer_id", "item_id", "service", "quantity")
    CUSTOMER_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    customer_id: str
    item_id: str
    service: bool
    quantity: float
    def __init__(self, customer_id: _Optional[str] = ..., item_id: _Optional[str] = ..., service: _Optional[bool] = ..., quantity: _Optional[float] = ...) -> None: ...

class SuggestRepurchaseDaysResponse(_message.Message):
    __slots__ = ("days", "per_quantity", "days_per_unit")
    DAYS_FIELD_NUMBER: _ClassVar[int]
    PER_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    DAYS_PER_UNIT_FIELD_NUMBER: _ClassVar[int]
    days: int
    per_quantity: bool
    days_per_unit: float
    def __init__(self, days: _Optional[int] = ..., per_quantity: _Optional[bool] = ..., days_per_unit: _Optional[float] = ...) -> None: ...

class PreviewRepurchaseReminderRequest(_message.Message):
    __slots__ = ("order_id", "line_ids")
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    LINE_IDS_FIELD_NUMBER: _ClassVar[int]
    order_id: str
    line_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, order_id: _Optional[str] = ..., line_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class PreviewRepurchaseReminderResponse(_message.Message):
    __slots__ = ("channel", "destination", "subject", "content")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    DESTINATION_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    channel: str
    destination: str
    subject: str
    content: str
    def __init__(self, channel: _Optional[str] = ..., destination: _Optional[str] = ..., subject: _Optional[str] = ..., content: _Optional[str] = ...) -> None: ...

class ConfirmOrderReceiptRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class ConfirmOrderReceiptResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class AddFilesRequest(_message.Message):
    __slots__ = ("id", "files", "skip_upload")
    ID_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    SKIP_UPLOAD_FIELD_NUMBER: _ClassVar[int]
    id: str
    files: _containers.RepeatedCompositeFieldContainer[_filemanager_pb2.File]
    skip_upload: bool
    def __init__(self, id: _Optional[str] = ..., files: _Optional[_Iterable[_Union[_filemanager_pb2.File, _Mapping]]] = ..., skip_upload: _Optional[bool] = ...) -> None: ...

class AddFilesResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class RemoveFilesRequest(_message.Message):
    __slots__ = ("id", "file_ids", "paths")
    ID_FIELD_NUMBER: _ClassVar[int]
    FILE_IDS_FIELD_NUMBER: _ClassVar[int]
    PATHS_FIELD_NUMBER: _ClassVar[int]
    id: str
    file_ids: _containers.RepeatedScalarFieldContainer[str]
    paths: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., file_ids: _Optional[_Iterable[str]] = ..., paths: _Optional[_Iterable[str]] = ...) -> None: ...

class RemoveFilesResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class SetFileApprovalRequest(_message.Message):
    __slots__ = ("id", "file_id", "status", "note")
    ID_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    id: str
    file_id: str
    status: _filemanager_pb2.FileApprovalStatus
    note: str
    def __init__(self, id: _Optional[str] = ..., file_id: _Optional[str] = ..., status: _Optional[_Union[_filemanager_pb2.FileApprovalStatus, str]] = ..., note: _Optional[str] = ...) -> None: ...

class SetFileApprovalResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class ExportOrdersRequest(_message.Message):
    __slots__ = ("format", "filter", "type", "include_metadata")
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    INCLUDE_METADATA_FIELD_NUMBER: _ClassVar[int]
    format: _exports_pb2.ExportFormat
    filter: _filter_pb2.Filter
    type: str
    include_metadata: bool
    def __init__(self, format: _Optional[_Union[_exports_pb2.ExportFormat, str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., type: _Optional[str] = ..., include_metadata: _Optional[bool] = ...) -> None: ...

class ExportOrdersResponse(_message.Message):
    __slots__ = ("export",)
    EXPORT_FIELD_NUMBER: _ClassVar[int]
    export: _exports_pb2.ExportResponse
    def __init__(self, export: _Optional[_Union[_exports_pb2.ExportResponse, _Mapping]] = ...) -> None: ...

class SendReviewEmailRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class SendReviewEmailResponse(_message.Message):
    __slots__ = ("sent_count",)
    SENT_COUNT_FIELD_NUMBER: _ClassVar[int]
    sent_count: int
    def __init__(self, sent_count: _Optional[int] = ...) -> None: ...

class GetPedidoRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetPedidoResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class GenerateFromOrcamentoRequest(_message.Message):
    __slots__ = ("id", "type", "itens_serial")
    ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    ITENS_SERIAL_FIELD_NUMBER: _ClassVar[int]
    id: str
    type: TipoMovimentacao
    itens_serial: _containers.RepeatedCompositeFieldContainer[OrcamentoItemSerial]
    def __init__(self, id: _Optional[str] = ..., type: _Optional[_Union[TipoMovimentacao, str]] = ..., itens_serial: _Optional[_Iterable[_Union[OrcamentoItemSerial, _Mapping]]] = ...) -> None: ...

class OrcamentoItemSerial(_message.Message):
    __slots__ = ("orcamento_produto_id", "serial")
    ORCAMENTO_PRODUTO_ID_FIELD_NUMBER: _ClassVar[int]
    SERIAL_FIELD_NUMBER: _ClassVar[int]
    orcamento_produto_id: str
    serial: SerialInfo
    def __init__(self, orcamento_produto_id: _Optional[str] = ..., serial: _Optional[_Union[SerialInfo, _Mapping]] = ...) -> None: ...

class GenerateFromOrcamentoResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class ListPedidoResponse(_message.Message):
    __slots__ = ("pedidoList",)
    PEDIDOLIST_FIELD_NUMBER: _ClassVar[int]
    pedidoList: _containers.RepeatedCompositeFieldContainer[Pedido]
    def __init__(self, pedidoList: _Optional[_Iterable[_Union[Pedido, _Mapping]]] = ...) -> None: ...

class AddProductRequest(_message.Message):
    __slots__ = ("parentId", "type", "productId", "product")
    PARENTID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    PRODUCTID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_FIELD_NUMBER: _ClassVar[int]
    parentId: str
    type: TipoMovimentacao
    productId: str
    product: Produto
    def __init__(self, parentId: _Optional[str] = ..., type: _Optional[_Union[TipoMovimentacao, str]] = ..., productId: _Optional[str] = ..., product: _Optional[_Union[Produto, _Mapping]] = ...) -> None: ...

class AddProductResponse(_message.Message):
    __slots__ = ("pedido", "product")
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    product: Produto
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ..., product: _Optional[_Union[Produto, _Mapping]] = ...) -> None: ...

class UpdateProductRequest(_message.Message):
    __slots__ = ("parentId", "productId", "product")
    PARENTID_FIELD_NUMBER: _ClassVar[int]
    PRODUCTID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_FIELD_NUMBER: _ClassVar[int]
    parentId: str
    productId: str
    product: Produto
    def __init__(self, parentId: _Optional[str] = ..., productId: _Optional[str] = ..., product: _Optional[_Union[Produto, _Mapping]] = ...) -> None: ...

class UpdateProductResponse(_message.Message):
    __slots__ = ("pedido", "product")
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    product: Produto
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ..., product: _Optional[_Union[Produto, _Mapping]] = ...) -> None: ...

class DeleteProductRequest(_message.Message):
    __slots__ = ("parentId", "productId")
    PARENTID_FIELD_NUMBER: _ClassVar[int]
    PRODUCTID_FIELD_NUMBER: _ClassVar[int]
    parentId: str
    productId: str
    def __init__(self, parentId: _Optional[str] = ..., productId: _Optional[str] = ...) -> None: ...

class DeleteProductResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class AddServiceRequest(_message.Message):
    __slots__ = ("parentId", "type", "serviceId", "service")
    PARENTID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    SERVICEID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_FIELD_NUMBER: _ClassVar[int]
    parentId: str
    type: TipoMovimentacao
    serviceId: str
    service: Servico
    def __init__(self, parentId: _Optional[str] = ..., type: _Optional[_Union[TipoMovimentacao, str]] = ..., serviceId: _Optional[str] = ..., service: _Optional[_Union[Servico, _Mapping]] = ...) -> None: ...

class AddServiceResponse(_message.Message):
    __slots__ = ("pedido", "service")
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    SERVICE_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    service: Servico
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ..., service: _Optional[_Union[Servico, _Mapping]] = ...) -> None: ...

class UpdateServiceRequest(_message.Message):
    __slots__ = ("parentId", "serviceId", "service")
    PARENTID_FIELD_NUMBER: _ClassVar[int]
    SERVICEID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_FIELD_NUMBER: _ClassVar[int]
    parentId: str
    serviceId: str
    service: Servico
    def __init__(self, parentId: _Optional[str] = ..., serviceId: _Optional[str] = ..., service: _Optional[_Union[Servico, _Mapping]] = ...) -> None: ...

class UpdateServiceResponse(_message.Message):
    __slots__ = ("pedido", "service")
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    SERVICE_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    service: Servico
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ..., service: _Optional[_Union[Servico, _Mapping]] = ...) -> None: ...

class DeleteServiceRequest(_message.Message):
    __slots__ = ("parentId", "serviceId", "quantity")
    PARENTID_FIELD_NUMBER: _ClassVar[int]
    SERVICEID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    parentId: str
    serviceId: str
    quantity: float
    def __init__(self, parentId: _Optional[str] = ..., serviceId: _Optional[str] = ..., quantity: _Optional[float] = ...) -> None: ...

class DeleteServiceResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class AddPaymentRequest(_message.Message):
    __slots__ = ("parentId", "payments", "skip_financial_postings", "parent_ids")
    PARENTID_FIELD_NUMBER: _ClassVar[int]
    PAYMENTS_FIELD_NUMBER: _ClassVar[int]
    SKIP_FINANCIAL_POSTINGS_FIELD_NUMBER: _ClassVar[int]
    PARENT_IDS_FIELD_NUMBER: _ClassVar[int]
    parentId: str
    payments: _containers.RepeatedCompositeFieldContainer[Pagamento]
    skip_financial_postings: bool
    parent_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, parentId: _Optional[str] = ..., payments: _Optional[_Iterable[_Union[Pagamento, _Mapping]]] = ..., skip_financial_postings: _Optional[bool] = ..., parent_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class AddPaymentResponse(_message.Message):
    __slots__ = ("pedido", "pagamento", "pedidos", "troco")
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    PEDIDOS_FIELD_NUMBER: _ClassVar[int]
    TROCO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    pagamento: Pagamento
    pedidos: _containers.RepeatedCompositeFieldContainer[Pedido]
    troco: float
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ..., pagamento: _Optional[_Union[Pagamento, _Mapping]] = ..., pedidos: _Optional[_Iterable[_Union[Pedido, _Mapping]]] = ..., troco: _Optional[float] = ...) -> None: ...

class DeletePaymentRequest(_message.Message):
    __slots__ = ("parentId", "paymentId")
    PARENTID_FIELD_NUMBER: _ClassVar[int]
    PAYMENTID_FIELD_NUMBER: _ClassVar[int]
    parentId: str
    paymentId: str
    def __init__(self, parentId: _Optional[str] = ..., paymentId: _Optional[str] = ...) -> None: ...

class DeletePaymentResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class CancelPaymentRequest(_message.Message):
    __slots__ = ("parentId", "paymentId", "paymentOnlineId", "reason", "cancelOrder")
    PARENTID_FIELD_NUMBER: _ClassVar[int]
    PAYMENTID_FIELD_NUMBER: _ClassVar[int]
    PAYMENTONLINEID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    CANCELORDER_FIELD_NUMBER: _ClassVar[int]
    parentId: str
    paymentId: str
    paymentOnlineId: str
    reason: str
    cancelOrder: bool
    def __init__(self, parentId: _Optional[str] = ..., paymentId: _Optional[str] = ..., paymentOnlineId: _Optional[str] = ..., reason: _Optional[str] = ..., cancelOrder: _Optional[bool] = ...) -> None: ...

class CancelPaymentResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class ChangePaymentMethodRequest(_message.Message):
    __slots__ = ("parent_id", "payment_id", "payment_method_id", "installments", "correct_cash", "value")
    PARENT_ID_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_ID_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_METHOD_ID_FIELD_NUMBER: _ClassVar[int]
    INSTALLMENTS_FIELD_NUMBER: _ClassVar[int]
    CORRECT_CASH_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    parent_id: str
    payment_id: str
    payment_method_id: str
    installments: int
    correct_cash: bool
    value: float
    def __init__(self, parent_id: _Optional[str] = ..., payment_id: _Optional[str] = ..., payment_method_id: _Optional[str] = ..., installments: _Optional[int] = ..., correct_cash: _Optional[bool] = ..., value: _Optional[float] = ...) -> None: ...

class ChangePaymentMethodResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class ChangePaymentDateRequest(_message.Message):
    __slots__ = ("parent_id", "payment_id", "paid_at")
    PARENT_ID_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_ID_FIELD_NUMBER: _ClassVar[int]
    PAID_AT_FIELD_NUMBER: _ClassVar[int]
    parent_id: str
    payment_id: str
    paid_at: _timestamp_pb2.Timestamp
    def __init__(self, parent_id: _Optional[str] = ..., payment_id: _Optional[str] = ..., paid_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ChangePaymentDateResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class SuggestPaymentCorrectionRequest(_message.Message):
    __slots__ = ("start", "end", "user_id", "operator_id", "from_payment_type", "targets")
    START_FIELD_NUMBER: _ClassVar[int]
    END_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_ID_FIELD_NUMBER: _ClassVar[int]
    FROM_PAYMENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    TARGETS_FIELD_NUMBER: _ClassVar[int]
    start: _timestamp_pb2.Timestamp
    end: _timestamp_pb2.Timestamp
    user_id: str
    operator_id: str
    from_payment_type: str
    targets: _containers.RepeatedCompositeFieldContainer[PaymentCorrectionTarget]
    def __init__(self, start: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., end: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., operator_id: _Optional[str] = ..., from_payment_type: _Optional[str] = ..., targets: _Optional[_Iterable[_Union[PaymentCorrectionTarget, _Mapping]]] = ...) -> None: ...

class PaymentCorrectionTarget(_message.Message):
    __slots__ = ("payment_method_id", "machine_total")
    PAYMENT_METHOD_ID_FIELD_NUMBER: _ClassVar[int]
    MACHINE_TOTAL_FIELD_NUMBER: _ClassVar[int]
    payment_method_id: str
    machine_total: float
    def __init__(self, payment_method_id: _Optional[str] = ..., machine_total: _Optional[float] = ...) -> None: ...

class SuggestPaymentCorrectionResponse(_message.Message):
    __slots__ = ("summaries", "items")
    SUMMARIES_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    summaries: _containers.RepeatedCompositeFieldContainer[PaymentCorrectionSummary]
    items: _containers.RepeatedCompositeFieldContainer[PaymentCorrectionItem]
    def __init__(self, summaries: _Optional[_Iterable[_Union[PaymentCorrectionSummary, _Mapping]]] = ..., items: _Optional[_Iterable[_Union[PaymentCorrectionItem, _Mapping]]] = ...) -> None: ...

class PaymentCorrectionSummary(_message.Message):
    __slots__ = ("payment_method_id", "payment_method_name", "machine_total", "recorded", "to_move", "suggested")
    PAYMENT_METHOD_ID_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_METHOD_NAME_FIELD_NUMBER: _ClassVar[int]
    MACHINE_TOTAL_FIELD_NUMBER: _ClassVar[int]
    RECORDED_FIELD_NUMBER: _ClassVar[int]
    TO_MOVE_FIELD_NUMBER: _ClassVar[int]
    SUGGESTED_FIELD_NUMBER: _ClassVar[int]
    payment_method_id: str
    payment_method_name: str
    machine_total: float
    recorded: float
    to_move: float
    suggested: float
    def __init__(self, payment_method_id: _Optional[str] = ..., payment_method_name: _Optional[str] = ..., machine_total: _Optional[float] = ..., recorded: _Optional[float] = ..., to_move: _Optional[float] = ..., suggested: _Optional[float] = ...) -> None: ...

class PaymentCorrectionItem(_message.Message):
    __slots__ = ("pedido_id", "pedido_numero", "paid_at", "payment_id", "value", "from_payment_method_name", "payment_method_id", "payment_method_name", "user_name", "payment_value")
    PEDIDO_ID_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_NUMERO_FIELD_NUMBER: _ClassVar[int]
    PAID_AT_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_ID_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    FROM_PAYMENT_METHOD_NAME_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_METHOD_ID_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_METHOD_NAME_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_VALUE_FIELD_NUMBER: _ClassVar[int]
    pedido_id: str
    pedido_numero: int
    paid_at: _timestamp_pb2.Timestamp
    payment_id: str
    value: float
    from_payment_method_name: str
    payment_method_id: str
    payment_method_name: str
    user_name: str
    payment_value: float
    def __init__(self, pedido_id: _Optional[str] = ..., pedido_numero: _Optional[int] = ..., paid_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., payment_id: _Optional[str] = ..., value: _Optional[float] = ..., from_payment_method_name: _Optional[str] = ..., payment_method_id: _Optional[str] = ..., payment_method_name: _Optional[str] = ..., user_name: _Optional[str] = ..., payment_value: _Optional[float] = ...) -> None: ...

class EffectuatePaymentsRequest(_message.Message):
    __slots__ = ("parent_id",)
    PARENT_ID_FIELD_NUMBER: _ClassVar[int]
    parent_id: str
    def __init__(self, parent_id: _Optional[str] = ...) -> None: ...

class EffectuatePaymentsResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class SendByEmailRequest(_message.Message):
    __slots__ = ("pedidoId", "destEmail", "email_integration_id", "whatsapp_numero", "whatsapp_nome_destinatario", "whatsapp_integration_id", "message_template_id", "event_type")
    PEDIDOID_FIELD_NUMBER: _ClassVar[int]
    DESTEMAIL_FIELD_NUMBER: _ClassVar[int]
    EMAIL_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_NUMERO_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_NOME_DESTINATARIO_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TEMPLATE_ID_FIELD_NUMBER: _ClassVar[int]
    EVENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    pedidoId: str
    destEmail: str
    email_integration_id: str
    whatsapp_numero: str
    whatsapp_nome_destinatario: str
    whatsapp_integration_id: str
    message_template_id: str
    event_type: str
    def __init__(self, pedidoId: _Optional[str] = ..., destEmail: _Optional[str] = ..., email_integration_id: _Optional[str] = ..., whatsapp_numero: _Optional[str] = ..., whatsapp_nome_destinatario: _Optional[str] = ..., whatsapp_integration_id: _Optional[str] = ..., message_template_id: _Optional[str] = ..., event_type: _Optional[str] = ...) -> None: ...

class SendByEmailResponse(_message.Message):
    __slots__ = ("result", "whatsapp_web_message", "public_download_link")
    RESULT_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_WEB_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    PUBLIC_DOWNLOAD_LINK_FIELD_NUMBER: _ClassVar[int]
    result: str
    whatsapp_web_message: str
    public_download_link: str
    def __init__(self, result: _Optional[str] = ..., whatsapp_web_message: _Optional[str] = ..., public_download_link: _Optional[str] = ...) -> None: ...

class SendReminderRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class SendReminderResponse(_message.Message):
    __slots__ = ("event", "falhas")
    EVENT_FIELD_NUMBER: _ClassVar[int]
    FALHAS_FIELD_NUMBER: _ClassVar[int]
    event: _pedido_mesa_pb2.PedidoEvent
    falhas: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, event: _Optional[_Union[_pedido_mesa_pb2.PedidoEvent, _Mapping]] = ..., falhas: _Optional[_Iterable[str]] = ...) -> None: ...

class AplicaTabelaPrecoRequest(_message.Message):
    __slots__ = ("pedidoId", "tabelaPreco")
    PEDIDOID_FIELD_NUMBER: _ClassVar[int]
    TABELAPRECO_FIELD_NUMBER: _ClassVar[int]
    pedidoId: str
    tabelaPreco: str
    def __init__(self, pedidoId: _Optional[str] = ..., tabelaPreco: _Optional[str] = ...) -> None: ...

class AplicaTabelaPrecoResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class RecalcularComissaoRequest(_message.Message):
    __slots__ = ("ids", "sobrescrever_manuais", "incluir_fechados")
    IDS_FIELD_NUMBER: _ClassVar[int]
    SOBRESCREVER_MANUAIS_FIELD_NUMBER: _ClassVar[int]
    INCLUIR_FECHADOS_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    sobrescrever_manuais: bool
    incluir_fechados: bool
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., sobrescrever_manuais: _Optional[bool] = ..., incluir_fechados: _Optional[bool] = ...) -> None: ...

class RecalcularComissaoResponse(_message.Message):
    __slots__ = ("pedidos", "recalculados", "ignorados", "notices")
    PEDIDOS_FIELD_NUMBER: _ClassVar[int]
    RECALCULADOS_FIELD_NUMBER: _ClassVar[int]
    IGNORADOS_FIELD_NUMBER: _ClassVar[int]
    NOTICES_FIELD_NUMBER: _ClassVar[int]
    pedidos: _containers.RepeatedCompositeFieldContainer[Pedido]
    recalculados: int
    ignorados: int
    notices: _containers.RepeatedCompositeFieldContainer[CommissionRecalculationNotice]
    def __init__(self, pedidos: _Optional[_Iterable[_Union[Pedido, _Mapping]]] = ..., recalculados: _Optional[int] = ..., ignorados: _Optional[int] = ..., notices: _Optional[_Iterable[_Union[CommissionRecalculationNotice, _Mapping]]] = ...) -> None: ...

class CommissionRecalculationNotice(_message.Message):
    __slots__ = ("order_id", "number", "reason")
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    order_id: str
    number: int
    reason: str
    def __init__(self, order_id: _Optional[str] = ..., number: _Optional[int] = ..., reason: _Optional[str] = ...) -> None: ...

class RenumberRequest(_message.Message):
    __slots__ = ("start_number",)
    START_NUMBER_FIELD_NUMBER: _ClassVar[int]
    start_number: int
    def __init__(self, start_number: _Optional[int] = ...) -> None: ...

class RenumberResponse(_message.Message):
    __slots__ = ("renumbered", "last_number")
    RENUMBERED_FIELD_NUMBER: _ClassVar[int]
    LAST_NUMBER_FIELD_NUMBER: _ClassVar[int]
    renumbered: int
    last_number: int
    def __init__(self, renumbered: _Optional[int] = ..., last_number: _Optional[int] = ...) -> None: ...

class RecalculateItemCostRequest(_message.Message):
    __slots__ = ("product_id", "date_from", "date_to", "apply")
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    DATE_FROM_FIELD_NUMBER: _ClassVar[int]
    DATE_TO_FIELD_NUMBER: _ClassVar[int]
    APPLY_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    date_from: str
    date_to: str
    apply: bool
    def __init__(self, product_id: _Optional[str] = ..., date_from: _Optional[str] = ..., date_to: _Optional[str] = ..., apply: _Optional[bool] = ...) -> None: ...

class RecalculateItemCostResponse(_message.Message):
    __slots__ = ("orders", "quantity", "unit_cost", "recorded_cost", "new_cost", "applied")
    ORDERS_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    UNIT_COST_FIELD_NUMBER: _ClassVar[int]
    RECORDED_COST_FIELD_NUMBER: _ClassVar[int]
    NEW_COST_FIELD_NUMBER: _ClassVar[int]
    APPLIED_FIELD_NUMBER: _ClassVar[int]
    orders: int
    quantity: float
    unit_cost: float
    recorded_cost: float
    new_cost: float
    applied: bool
    def __init__(self, orders: _Optional[int] = ..., quantity: _Optional[float] = ..., unit_cost: _Optional[float] = ..., recorded_cost: _Optional[float] = ..., new_cost: _Optional[float] = ..., applied: _Optional[bool] = ...) -> None: ...

class Billing(_message.Message):
    __slots__ = ("enabled", "billing_plan_id", "billing_plan_name", "next_billing_date", "billings_count", "last_billing_date", "send_whatsapp", "whatsapp_integration_id", "ignore_billing_plan", "auto_charge")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    BILLING_PLAN_ID_FIELD_NUMBER: _ClassVar[int]
    BILLING_PLAN_NAME_FIELD_NUMBER: _ClassVar[int]
    NEXT_BILLING_DATE_FIELD_NUMBER: _ClassVar[int]
    BILLINGS_COUNT_FIELD_NUMBER: _ClassVar[int]
    LAST_BILLING_DATE_FIELD_NUMBER: _ClassVar[int]
    SEND_WHATSAPP_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    IGNORE_BILLING_PLAN_FIELD_NUMBER: _ClassVar[int]
    AUTO_CHARGE_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    billing_plan_id: str
    billing_plan_name: str
    next_billing_date: _timestamp_pb2.Timestamp
    billings_count: int
    last_billing_date: _timestamp_pb2.Timestamp
    send_whatsapp: bool
    whatsapp_integration_id: str
    ignore_billing_plan: bool
    auto_charge: BillingAutoCharge
    def __init__(self, enabled: _Optional[bool] = ..., billing_plan_id: _Optional[str] = ..., billing_plan_name: _Optional[str] = ..., next_billing_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., billings_count: _Optional[int] = ..., last_billing_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., send_whatsapp: _Optional[bool] = ..., whatsapp_integration_id: _Optional[str] = ..., ignore_billing_plan: _Optional[bool] = ..., auto_charge: _Optional[_Union[BillingAutoCharge, _Mapping]] = ...) -> None: ...

class BillingAutoCharge(_message.Message):
    __slots__ = ("enabled", "gateway", "payment_method_id", "card_token", "card_last4", "card_brand", "attempts", "last_attempt_at", "installments")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    GATEWAY_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_METHOD_ID_FIELD_NUMBER: _ClassVar[int]
    CARD_TOKEN_FIELD_NUMBER: _ClassVar[int]
    CARD_LAST4_FIELD_NUMBER: _ClassVar[int]
    CARD_BRAND_FIELD_NUMBER: _ClassVar[int]
    ATTEMPTS_FIELD_NUMBER: _ClassVar[int]
    LAST_ATTEMPT_AT_FIELD_NUMBER: _ClassVar[int]
    INSTALLMENTS_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    gateway: str
    payment_method_id: str
    card_token: str
    card_last4: str
    card_brand: str
    attempts: int
    last_attempt_at: _timestamp_pb2.Timestamp
    installments: int
    def __init__(self, enabled: _Optional[bool] = ..., gateway: _Optional[str] = ..., payment_method_id: _Optional[str] = ..., card_token: _Optional[str] = ..., card_last4: _Optional[str] = ..., card_brand: _Optional[str] = ..., attempts: _Optional[int] = ..., last_attempt_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., installments: _Optional[int] = ...) -> None: ...

class ReportRequest(_message.Message):
    __slots__ = ("list_request", "reportType", "tipoRelatorio", "sendByEmail")
    LIST_REQUEST_FIELD_NUMBER: _ClassVar[int]
    REPORTTYPE_FIELD_NUMBER: _ClassVar[int]
    TIPORELATORIO_FIELD_NUMBER: _ClassVar[int]
    SENDBYEMAIL_FIELD_NUMBER: _ClassVar[int]
    list_request: ListPedidoRequest
    reportType: ReportType
    tipoRelatorio: str
    sendByEmail: str
    def __init__(self, list_request: _Optional[_Union[ListPedidoRequest, _Mapping]] = ..., reportType: _Optional[_Union[ReportType, str]] = ..., tipoRelatorio: _Optional[str] = ..., sendByEmail: _Optional[str] = ...) -> None: ...

class ReportResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _report_pb2.Response
    def __init__(self, response: _Optional[_Union[_report_pb2.Response, _Mapping]] = ...) -> None: ...

class DeviceInfo(_message.Message):
    __slots__ = ("device_id", "device_name", "app_type", "app_version")
    DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    DEVICE_NAME_FIELD_NUMBER: _ClassVar[int]
    APP_TYPE_FIELD_NUMBER: _ClassVar[int]
    APP_VERSION_FIELD_NUMBER: _ClassVar[int]
    device_id: str
    device_name: str
    app_type: AppType
    app_version: str
    def __init__(self, device_id: _Optional[str] = ..., device_name: _Optional[str] = ..., app_type: _Optional[_Union[AppType, str]] = ..., app_version: _Optional[str] = ...) -> None: ...

class OriginInfo(_message.Message):
    __slots__ = ("name", "id", "reference_number", "origin_type", "utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term", "gclid", "fbclid")
    NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    REFERENCE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_TYPE_FIELD_NUMBER: _ClassVar[int]
    UTM_SOURCE_FIELD_NUMBER: _ClassVar[int]
    UTM_MEDIUM_FIELD_NUMBER: _ClassVar[int]
    UTM_CAMPAIGN_FIELD_NUMBER: _ClassVar[int]
    UTM_CONTENT_FIELD_NUMBER: _ClassVar[int]
    UTM_TERM_FIELD_NUMBER: _ClassVar[int]
    GCLID_FIELD_NUMBER: _ClassVar[int]
    FBCLID_FIELD_NUMBER: _ClassVar[int]
    name: str
    id: str
    reference_number: str
    origin_type: Origin
    utm_source: str
    utm_medium: str
    utm_campaign: str
    utm_content: str
    utm_term: str
    gclid: str
    fbclid: str
    def __init__(self, name: _Optional[str] = ..., id: _Optional[str] = ..., reference_number: _Optional[str] = ..., origin_type: _Optional[_Union[Origin, str]] = ..., utm_source: _Optional[str] = ..., utm_medium: _Optional[str] = ..., utm_campaign: _Optional[str] = ..., utm_content: _Optional[str] = ..., utm_term: _Optional[str] = ..., gclid: _Optional[str] = ..., fbclid: _Optional[str] = ...) -> None: ...

class OrderTag(_message.Message):
    __slots__ = ("value", "color")
    VALUE_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    value: str
    color: str
    def __init__(self, value: _Optional[str] = ..., color: _Optional[str] = ...) -> None: ...

class OrderAcompanhamento(_message.Message):
    __slots__ = ("id", "code", "name", "color", "entered_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    ENTERED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    code: str
    name: str
    color: str
    entered_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., code: _Optional[str] = ..., name: _Optional[str] = ..., color: _Optional[str] = ..., entered_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class SetAcompanhamentoRequest(_message.Message):
    __slots__ = ("id", "acompanhamento_id", "code")
    ID_FIELD_NUMBER: _ClassVar[int]
    ACOMPANHAMENTO_ID_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    id: str
    acompanhamento_id: str
    code: str
    def __init__(self, id: _Optional[str] = ..., acompanhamento_id: _Optional[str] = ..., code: _Optional[str] = ...) -> None: ...

class SetAcompanhamentoResponse(_message.Message):
    __slots__ = ("acompanhamento", "data_hora_entrega", "situacao")
    ACOMPANHAMENTO_FIELD_NUMBER: _ClassVar[int]
    DATA_HORA_ENTREGA_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    acompanhamento: OrderAcompanhamento
    data_hora_entrega: _timestamp_pb2.Timestamp
    situacao: str
    def __init__(self, acompanhamento: _Optional[_Union[OrderAcompanhamento, _Mapping]] = ..., data_hora_entrega: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., situacao: _Optional[str] = ...) -> None: ...

class Pedido(_message.Message):
    __slots__ = ("createdAt", "updatedAt", "userId", "userName", "id", "account_id", "fields", "origem", "origemId", "tipo", "situacao", "tags", "tipoMoeda", "tipoMoedaCotacao", "tabelaPreco", "importadoEm", "pessoa", "vendedor", "numero", "dataHoraRegistro", "dataHoraFechamento", "previsaoEntrega", "previsaoEntregaDescricao", "availability_days", "dataHoraInicio", "dataHoraEntrega", "tempoDecorrido", "descontoValor", "acrescimoValor", "valorSubtotal", "valorTotalServico", "valorTotalProduto", "valorTotal", "valorTotalPago", "cashbackValor", "comissaoValor", "nfeNumero", "nfeUrlDanfe", "nfeChave", "nfeSerie", "nfeId", "nfeSituacao", "nfe_forma_emissao", "nfeDataHoraEmissao", "nfceNumero", "nfceUrlDanfe", "nfceUrlXml", "nfceSerie", "nfceChave", "nfceId", "nfceSituacao", "nfce_forma_emissao", "nfceDataHoraEmissao", "nfseUrlDanfe", "nfseChave", "nfseNumero", "nfseSituacao", "obs", "cancelamentoMotivo", "cancelamentoUsuarioId", "cancelamentoUsuarioNome", "cancelamentoDataHora", "produtos", "servicos", "pagamentos", "transactions_online", "mesclagemId", "pedidosVinculados", "descontoAplicado", "descontoAplicadosCaption", "cashbackAplicado", "cashbackAplicadosCaption", "licenciamento", "consiguinacao", "importado", "os", "otica", "farmacia", "partnership", "cuponsSorteios", "convertedBy", "rentCar", "contract", "files", "confirmation_receipt", "origin", "billing", "delivery", "checkout_payment_selection", "dfe", "consumption_control", "events", "diasGarantia", "dataFimGarantia", "warranty", "recompra_em", "recompra_ate", "recorrencias", "devolucao_id", "devolucao_numero", "webhooks", "external_reference", "acompanhamento", "cupomAplicado", "org_id", "org_nome", "divida", "late_charges_amount", "fees_amount", "net_received_amount", "late_charges_due", "metadata", "validade", "validadeDescricao", "qr_code_documento", "agenda_event_id", "lembrete_cliente", "resposta_cliente", "posto_veiculo_id", "posto_placa", "posto_km", "posto_motorista_nome", "custom_fields", "device_info", "local_id", "sync_status", "last_synced_at", "posto_sem_encerrante_nota", "liberacao_pendente", "liberacao_recusada", "liberacao_necessaria", "customer_purchase", "delivery_schedule", "partial_nfes", "partial_nfces", "nfe_devolucao", "nfce_devolucao")
    class MetadataEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    class CustomFieldsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    CREATEDAT_FIELD_NUMBER: _ClassVar[int]
    UPDATEDAT_FIELD_NUMBER: _ClassVar[int]
    USERID_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_FIELD_NUMBER: _ClassVar[int]
    ORIGEMID_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    TIPOMOEDA_FIELD_NUMBER: _ClassVar[int]
    TIPOMOEDACOTACAO_FIELD_NUMBER: _ClassVar[int]
    TABELAPRECO_FIELD_NUMBER: _ClassVar[int]
    IMPORTADOEM_FIELD_NUMBER: _ClassVar[int]
    PESSOA_FIELD_NUMBER: _ClassVar[int]
    VENDEDOR_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    DATAHORAREGISTRO_FIELD_NUMBER: _ClassVar[int]
    DATAHORAFECHAMENTO_FIELD_NUMBER: _ClassVar[int]
    PREVISAOENTREGA_FIELD_NUMBER: _ClassVar[int]
    PREVISAOENTREGADESCRICAO_FIELD_NUMBER: _ClassVar[int]
    AVAILABILITY_DAYS_FIELD_NUMBER: _ClassVar[int]
    DATAHORAINICIO_FIELD_NUMBER: _ClassVar[int]
    DATAHORAENTREGA_FIELD_NUMBER: _ClassVar[int]
    TEMPODECORRIDO_FIELD_NUMBER: _ClassVar[int]
    DESCONTOVALOR_FIELD_NUMBER: _ClassVar[int]
    ACRESCIMOVALOR_FIELD_NUMBER: _ClassVar[int]
    VALORSUBTOTAL_FIELD_NUMBER: _ClassVar[int]
    VALORTOTALSERVICO_FIELD_NUMBER: _ClassVar[int]
    VALORTOTALPRODUTO_FIELD_NUMBER: _ClassVar[int]
    VALORTOTAL_FIELD_NUMBER: _ClassVar[int]
    VALORTOTALPAGO_FIELD_NUMBER: _ClassVar[int]
    CASHBACKVALOR_FIELD_NUMBER: _ClassVar[int]
    COMISSAOVALOR_FIELD_NUMBER: _ClassVar[int]
    NFENUMERO_FIELD_NUMBER: _ClassVar[int]
    NFEURLDANFE_FIELD_NUMBER: _ClassVar[int]
    NFECHAVE_FIELD_NUMBER: _ClassVar[int]
    NFESERIE_FIELD_NUMBER: _ClassVar[int]
    NFEID_FIELD_NUMBER: _ClassVar[int]
    NFESITUACAO_FIELD_NUMBER: _ClassVar[int]
    NFE_FORMA_EMISSAO_FIELD_NUMBER: _ClassVar[int]
    NFEDATAHORAEMISSAO_FIELD_NUMBER: _ClassVar[int]
    NFCENUMERO_FIELD_NUMBER: _ClassVar[int]
    NFCEURLDANFE_FIELD_NUMBER: _ClassVar[int]
    NFCEURLXML_FIELD_NUMBER: _ClassVar[int]
    NFCESERIE_FIELD_NUMBER: _ClassVar[int]
    NFCECHAVE_FIELD_NUMBER: _ClassVar[int]
    NFCEID_FIELD_NUMBER: _ClassVar[int]
    NFCESITUACAO_FIELD_NUMBER: _ClassVar[int]
    NFCE_FORMA_EMISSAO_FIELD_NUMBER: _ClassVar[int]
    NFCEDATAHORAEMISSAO_FIELD_NUMBER: _ClassVar[int]
    NFSEURLDANFE_FIELD_NUMBER: _ClassVar[int]
    NFSECHAVE_FIELD_NUMBER: _ClassVar[int]
    NFSENUMERO_FIELD_NUMBER: _ClassVar[int]
    NFSESITUACAO_FIELD_NUMBER: _ClassVar[int]
    OBS_FIELD_NUMBER: _ClassVar[int]
    CANCELAMENTOMOTIVO_FIELD_NUMBER: _ClassVar[int]
    CANCELAMENTOUSUARIOID_FIELD_NUMBER: _ClassVar[int]
    CANCELAMENTOUSUARIONOME_FIELD_NUMBER: _ClassVar[int]
    CANCELAMENTODATAHORA_FIELD_NUMBER: _ClassVar[int]
    PRODUTOS_FIELD_NUMBER: _ClassVar[int]
    SERVICOS_FIELD_NUMBER: _ClassVar[int]
    PAGAMENTOS_FIELD_NUMBER: _ClassVar[int]
    TRANSACTIONS_ONLINE_FIELD_NUMBER: _ClassVar[int]
    MESCLAGEMID_FIELD_NUMBER: _ClassVar[int]
    PEDIDOSVINCULADOS_FIELD_NUMBER: _ClassVar[int]
    DESCONTOAPLICADO_FIELD_NUMBER: _ClassVar[int]
    DESCONTOAPLICADOSCAPTION_FIELD_NUMBER: _ClassVar[int]
    CASHBACKAPLICADO_FIELD_NUMBER: _ClassVar[int]
    CASHBACKAPLICADOSCAPTION_FIELD_NUMBER: _ClassVar[int]
    LICENCIAMENTO_FIELD_NUMBER: _ClassVar[int]
    CONSIGUINACAO_FIELD_NUMBER: _ClassVar[int]
    IMPORTADO_FIELD_NUMBER: _ClassVar[int]
    OS_FIELD_NUMBER: _ClassVar[int]
    OTICA_FIELD_NUMBER: _ClassVar[int]
    FARMACIA_FIELD_NUMBER: _ClassVar[int]
    PARTNERSHIP_FIELD_NUMBER: _ClassVar[int]
    CUPONSSORTEIOS_FIELD_NUMBER: _ClassVar[int]
    CONVERTEDBY_FIELD_NUMBER: _ClassVar[int]
    RENTCAR_FIELD_NUMBER: _ClassVar[int]
    CONTRACT_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    CONFIRMATION_RECEIPT_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    BILLING_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_FIELD_NUMBER: _ClassVar[int]
    CHECKOUT_PAYMENT_SELECTION_FIELD_NUMBER: _ClassVar[int]
    DFE_FIELD_NUMBER: _ClassVar[int]
    CONSUMPTION_CONTROL_FIELD_NUMBER: _ClassVar[int]
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    DIASGARANTIA_FIELD_NUMBER: _ClassVar[int]
    DATAFIMGARANTIA_FIELD_NUMBER: _ClassVar[int]
    WARRANTY_FIELD_NUMBER: _ClassVar[int]
    RECOMPRA_EM_FIELD_NUMBER: _ClassVar[int]
    RECOMPRA_ATE_FIELD_NUMBER: _ClassVar[int]
    RECORRENCIAS_FIELD_NUMBER: _ClassVar[int]
    DEVOLUCAO_ID_FIELD_NUMBER: _ClassVar[int]
    DEVOLUCAO_NUMERO_FIELD_NUMBER: _ClassVar[int]
    WEBHOOKS_FIELD_NUMBER: _ClassVar[int]
    EXTERNAL_REFERENCE_FIELD_NUMBER: _ClassVar[int]
    ACOMPANHAMENTO_FIELD_NUMBER: _ClassVar[int]
    CUPOMAPLICADO_FIELD_NUMBER: _ClassVar[int]
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    ORG_NOME_FIELD_NUMBER: _ClassVar[int]
    DIVIDA_FIELD_NUMBER: _ClassVar[int]
    LATE_CHARGES_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    FEES_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    NET_RECEIVED_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    LATE_CHARGES_DUE_FIELD_NUMBER: _ClassVar[int]
    METADATA_FIELD_NUMBER: _ClassVar[int]
    VALIDADE_FIELD_NUMBER: _ClassVar[int]
    VALIDADEDESCRICAO_FIELD_NUMBER: _ClassVar[int]
    QR_CODE_DOCUMENTO_FIELD_NUMBER: _ClassVar[int]
    AGENDA_EVENT_ID_FIELD_NUMBER: _ClassVar[int]
    LEMBRETE_CLIENTE_FIELD_NUMBER: _ClassVar[int]
    RESPOSTA_CLIENTE_FIELD_NUMBER: _ClassVar[int]
    POSTO_VEICULO_ID_FIELD_NUMBER: _ClassVar[int]
    POSTO_PLACA_FIELD_NUMBER: _ClassVar[int]
    POSTO_KM_FIELD_NUMBER: _ClassVar[int]
    POSTO_MOTORISTA_NOME_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_FIELDS_FIELD_NUMBER: _ClassVar[int]
    DEVICE_INFO_FIELD_NUMBER: _ClassVar[int]
    LOCAL_ID_FIELD_NUMBER: _ClassVar[int]
    SYNC_STATUS_FIELD_NUMBER: _ClassVar[int]
    LAST_SYNCED_AT_FIELD_NUMBER: _ClassVar[int]
    POSTO_SEM_ENCERRANTE_NOTA_FIELD_NUMBER: _ClassVar[int]
    LIBERACAO_PENDENTE_FIELD_NUMBER: _ClassVar[int]
    LIBERACAO_RECUSADA_FIELD_NUMBER: _ClassVar[int]
    LIBERACAO_NECESSARIA_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_PURCHASE_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    PARTIAL_NFES_FIELD_NUMBER: _ClassVar[int]
    PARTIAL_NFCES_FIELD_NUMBER: _ClassVar[int]
    NFE_DEVOLUCAO_FIELD_NUMBER: _ClassVar[int]
    NFCE_DEVOLUCAO_FIELD_NUMBER: _ClassVar[int]
    createdAt: _timestamp_pb2.Timestamp
    updatedAt: _timestamp_pb2.Timestamp
    userId: str
    userName: str
    id: str
    account_id: str
    fields: _metadata_pb2.BasicFields
    origem: str
    origemId: str
    tipo: str
    situacao: str
    tags: _containers.RepeatedCompositeFieldContainer[OrderTag]
    tipoMoeda: str
    tipoMoedaCotacao: float
    tabelaPreco: str
    importadoEm: _timestamp_pb2.Timestamp
    pessoa: Pessoa
    vendedor: Pessoa
    numero: int
    dataHoraRegistro: _timestamp_pb2.Timestamp
    dataHoraFechamento: _timestamp_pb2.Timestamp
    previsaoEntrega: _timestamp_pb2.Timestamp
    previsaoEntregaDescricao: str
    availability_days: int
    dataHoraInicio: _timestamp_pb2.Timestamp
    dataHoraEntrega: _timestamp_pb2.Timestamp
    tempoDecorrido: str
    descontoValor: float
    acrescimoValor: float
    valorSubtotal: float
    valorTotalServico: float
    valorTotalProduto: float
    valorTotal: float
    valorTotalPago: float
    cashbackValor: float
    comissaoValor: float
    nfeNumero: int
    nfeUrlDanfe: str
    nfeChave: str
    nfeSerie: int
    nfeId: str
    nfeSituacao: str
    nfe_forma_emissao: str
    nfeDataHoraEmissao: _timestamp_pb2.Timestamp
    nfceNumero: int
    nfceUrlDanfe: str
    nfceUrlXml: str
    nfceSerie: int
    nfceChave: str
    nfceId: str
    nfceSituacao: str
    nfce_forma_emissao: str
    nfceDataHoraEmissao: _timestamp_pb2.Timestamp
    nfseUrlDanfe: str
    nfseChave: str
    nfseNumero: str
    nfseSituacao: str
    obs: str
    cancelamentoMotivo: str
    cancelamentoUsuarioId: str
    cancelamentoUsuarioNome: str
    cancelamentoDataHora: _timestamp_pb2.Timestamp
    produtos: _containers.RepeatedCompositeFieldContainer[Produto]
    servicos: _containers.RepeatedCompositeFieldContainer[Servico]
    pagamentos: _containers.RepeatedCompositeFieldContainer[Pagamento]
    transactions_online: TransactionsOnline
    mesclagemId: str
    pedidosVinculados: _containers.RepeatedCompositeFieldContainer[PedidoVinculado]
    descontoAplicado: DescontoAplicadosModel
    descontoAplicadosCaption: str
    cashbackAplicado: CashbackAplicadosModel
    cashbackAplicadosCaption: str
    licenciamento: LicenciamentoModel
    consiguinacao: bool
    importado: bool
    os: OrdemServico
    otica: _pedido_otica_pb2.Otica
    farmacia: _pedido_farmacia_pb2.Farmacia
    partnership: Partnership
    cuponsSorteios: _containers.RepeatedCompositeFieldContainer[CuponsSorteio]
    convertedBy: str
    rentCar: _rentcar_model_pb2.Reservation
    contract: Contract
    files: _containers.RepeatedCompositeFieldContainer[_filemanager_pb2.File]
    confirmation_receipt: ConfirmationOrderReceipt
    origin: OriginInfo
    billing: Billing
    delivery: DeliveryInfo
    checkout_payment_selection: CheckoutPaymentSelection
    dfe: Dfe
    consumption_control: _pedido_mesa_pb2.ConsumptionControl
    events: _containers.RepeatedCompositeFieldContainer[_pedido_mesa_pb2.PedidoEvent]
    diasGarantia: float
    dataFimGarantia: _timestamp_pb2.Timestamp
    warranty: Warranty
    recompra_em: _timestamp_pb2.Timestamp
    recompra_ate: _timestamp_pb2.Timestamp
    recorrencias: _containers.RepeatedCompositeFieldContainer[Pedido]
    devolucao_id: str
    devolucao_numero: int
    webhooks: _containers.RepeatedCompositeFieldContainer[PedidoWebhook]
    external_reference: str
    acompanhamento: OrderAcompanhamento
    cupomAplicado: CupomAplicadoModel
    org_id: str
    org_nome: str
    divida: float
    late_charges_amount: float
    fees_amount: float
    net_received_amount: float
    late_charges_due: float
    metadata: _containers.ScalarMap[str, str]
    validade: _timestamp_pb2.Timestamp
    validadeDescricao: str
    qr_code_documento: QrCodeDocumento
    agenda_event_id: str
    lembrete_cliente: bool
    resposta_cliente: RespostaCliente
    posto_veiculo_id: str
    posto_placa: str
    posto_km: float
    posto_motorista_nome: str
    custom_fields: _containers.ScalarMap[str, str]
    device_info: DeviceInfo
    local_id: str
    sync_status: SyncStatus
    last_synced_at: _timestamp_pb2.Timestamp
    posto_sem_encerrante_nota: bool
    liberacao_pendente: bool
    liberacao_recusada: bool
    liberacao_necessaria: bool
    customer_purchase: CustomerPurchase
    delivery_schedule: _containers.RepeatedCompositeFieldContainer[ScheduledDelivery]
    partial_nfes: _containers.RepeatedCompositeFieldContainer[PartialNfe]
    partial_nfces: _containers.RepeatedCompositeFieldContainer[PartialNfe]
    nfe_devolucao: Nfe
    nfce_devolucao: Nfe
    def __init__(self, createdAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updatedAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., userId: _Optional[str] = ..., userName: _Optional[str] = ..., id: _Optional[str] = ..., account_id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., origem: _Optional[str] = ..., origemId: _Optional[str] = ..., tipo: _Optional[str] = ..., situacao: _Optional[str] = ..., tags: _Optional[_Iterable[_Union[OrderTag, _Mapping]]] = ..., tipoMoeda: _Optional[str] = ..., tipoMoedaCotacao: _Optional[float] = ..., tabelaPreco: _Optional[str] = ..., importadoEm: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., pessoa: _Optional[_Union[Pessoa, _Mapping]] = ..., vendedor: _Optional[_Union[Pessoa, _Mapping]] = ..., numero: _Optional[int] = ..., dataHoraRegistro: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., dataHoraFechamento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., previsaoEntrega: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., previsaoEntregaDescricao: _Optional[str] = ..., availability_days: _Optional[int] = ..., dataHoraInicio: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., dataHoraEntrega: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., tempoDecorrido: _Optional[str] = ..., descontoValor: _Optional[float] = ..., acrescimoValor: _Optional[float] = ..., valorSubtotal: _Optional[float] = ..., valorTotalServico: _Optional[float] = ..., valorTotalProduto: _Optional[float] = ..., valorTotal: _Optional[float] = ..., valorTotalPago: _Optional[float] = ..., cashbackValor: _Optional[float] = ..., comissaoValor: _Optional[float] = ..., nfeNumero: _Optional[int] = ..., nfeUrlDanfe: _Optional[str] = ..., nfeChave: _Optional[str] = ..., nfeSerie: _Optional[int] = ..., nfeId: _Optional[str] = ..., nfeSituacao: _Optional[str] = ..., nfe_forma_emissao: _Optional[str] = ..., nfeDataHoraEmissao: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., nfceNumero: _Optional[int] = ..., nfceUrlDanfe: _Optional[str] = ..., nfceUrlXml: _Optional[str] = ..., nfceSerie: _Optional[int] = ..., nfceChave: _Optional[str] = ..., nfceId: _Optional[str] = ..., nfceSituacao: _Optional[str] = ..., nfce_forma_emissao: _Optional[str] = ..., nfceDataHoraEmissao: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., nfseUrlDanfe: _Optional[str] = ..., nfseChave: _Optional[str] = ..., nfseNumero: _Optional[str] = ..., nfseSituacao: _Optional[str] = ..., obs: _Optional[str] = ..., cancelamentoMotivo: _Optional[str] = ..., cancelamentoUsuarioId: _Optional[str] = ..., cancelamentoUsuarioNome: _Optional[str] = ..., cancelamentoDataHora: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., produtos: _Optional[_Iterable[_Union[Produto, _Mapping]]] = ..., servicos: _Optional[_Iterable[_Union[Servico, _Mapping]]] = ..., pagamentos: _Optional[_Iterable[_Union[Pagamento, _Mapping]]] = ..., transactions_online: _Optional[_Union[TransactionsOnline, _Mapping]] = ..., mesclagemId: _Optional[str] = ..., pedidosVinculados: _Optional[_Iterable[_Union[PedidoVinculado, _Mapping]]] = ..., descontoAplicado: _Optional[_Union[DescontoAplicadosModel, _Mapping]] = ..., descontoAplicadosCaption: _Optional[str] = ..., cashbackAplicado: _Optional[_Union[CashbackAplicadosModel, _Mapping]] = ..., cashbackAplicadosCaption: _Optional[str] = ..., licenciamento: _Optional[_Union[LicenciamentoModel, _Mapping]] = ..., consiguinacao: _Optional[bool] = ..., importado: _Optional[bool] = ..., os: _Optional[_Union[OrdemServico, _Mapping]] = ..., otica: _Optional[_Union[_pedido_otica_pb2.Otica, _Mapping]] = ..., farmacia: _Optional[_Union[_pedido_farmacia_pb2.Farmacia, _Mapping]] = ..., partnership: _Optional[_Union[Partnership, _Mapping]] = ..., cuponsSorteios: _Optional[_Iterable[_Union[CuponsSorteio, _Mapping]]] = ..., convertedBy: _Optional[str] = ..., rentCar: _Optional[_Union[_rentcar_model_pb2.Reservation, _Mapping]] = ..., contract: _Optional[_Union[Contract, _Mapping]] = ..., files: _Optional[_Iterable[_Union[_filemanager_pb2.File, _Mapping]]] = ..., confirmation_receipt: _Optional[_Union[ConfirmationOrderReceipt, _Mapping]] = ..., origin: _Optional[_Union[OriginInfo, _Mapping]] = ..., billing: _Optional[_Union[Billing, _Mapping]] = ..., delivery: _Optional[_Union[DeliveryInfo, _Mapping]] = ..., checkout_payment_selection: _Optional[_Union[CheckoutPaymentSelection, _Mapping]] = ..., dfe: _Optional[_Union[Dfe, _Mapping]] = ..., consumption_control: _Optional[_Union[_pedido_mesa_pb2.ConsumptionControl, _Mapping]] = ..., events: _Optional[_Iterable[_Union[_pedido_mesa_pb2.PedidoEvent, _Mapping]]] = ..., diasGarantia: _Optional[float] = ..., dataFimGarantia: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., warranty: _Optional[_Union[Warranty, _Mapping]] = ..., recompra_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., recompra_ate: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., recorrencias: _Optional[_Iterable[_Union[Pedido, _Mapping]]] = ..., devolucao_id: _Optional[str] = ..., devolucao_numero: _Optional[int] = ..., webhooks: _Optional[_Iterable[_Union[PedidoWebhook, _Mapping]]] = ..., external_reference: _Optional[str] = ..., acompanhamento: _Optional[_Union[OrderAcompanhamento, _Mapping]] = ..., cupomAplicado: _Optional[_Union[CupomAplicadoModel, _Mapping]] = ..., org_id: _Optional[str] = ..., org_nome: _Optional[str] = ..., divida: _Optional[float] = ..., late_charges_amount: _Optional[float] = ..., fees_amount: _Optional[float] = ..., net_received_amount: _Optional[float] = ..., late_charges_due: _Optional[float] = ..., metadata: _Optional[_Mapping[str, str]] = ..., validade: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., validadeDescricao: _Optional[str] = ..., qr_code_documento: _Optional[_Union[QrCodeDocumento, _Mapping]] = ..., agenda_event_id: _Optional[str] = ..., lembrete_cliente: _Optional[bool] = ..., resposta_cliente: _Optional[_Union[RespostaCliente, str]] = ..., posto_veiculo_id: _Optional[str] = ..., posto_placa: _Optional[str] = ..., posto_km: _Optional[float] = ..., posto_motorista_nome: _Optional[str] = ..., custom_fields: _Optional[_Mapping[str, str]] = ..., device_info: _Optional[_Union[DeviceInfo, _Mapping]] = ..., local_id: _Optional[str] = ..., sync_status: _Optional[_Union[SyncStatus, str]] = ..., last_synced_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., posto_sem_encerrante_nota: _Optional[bool] = ..., liberacao_pendente: _Optional[bool] = ..., liberacao_recusada: _Optional[bool] = ..., liberacao_necessaria: _Optional[bool] = ..., customer_purchase: _Optional[_Union[CustomerPurchase, _Mapping]] = ..., delivery_schedule: _Optional[_Iterable[_Union[ScheduledDelivery, _Mapping]]] = ..., partial_nfes: _Optional[_Iterable[_Union[PartialNfe, _Mapping]]] = ..., partial_nfces: _Optional[_Iterable[_Union[PartialNfe, _Mapping]]] = ..., nfe_devolucao: _Optional[_Union[Nfe, _Mapping]] = ..., nfce_devolucao: _Optional[_Union[Nfe, _Mapping]] = ...) -> None: ...

class ScheduledDelivery(_message.Message):
    __slots__ = ("id", "date", "notes", "items")
    ID_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    id: str
    date: _timestamp_pb2.Timestamp
    notes: str
    items: _containers.RepeatedCompositeFieldContainer[ScheduledDeliveryItem]
    def __init__(self, id: _Optional[str] = ..., date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., notes: _Optional[str] = ..., items: _Optional[_Iterable[_Union[ScheduledDeliveryItem, _Mapping]]] = ...) -> None: ...

class ScheduledDeliveryItem(_message.Message):
    __slots__ = ("item_id", "quantity")
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    item_id: str
    quantity: float
    def __init__(self, item_id: _Optional[str] = ..., quantity: _Optional[float] = ...) -> None: ...

class PartialNfe(_message.Message):
    __slots__ = ("id", "number", "series", "key", "status", "danfe_url", "issued_at", "origin_id", "items")
    ID_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    SERIES_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    DANFE_URL_FIELD_NUMBER: _ClassVar[int]
    ISSUED_AT_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_ID_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    id: str
    number: int
    series: int
    key: str
    status: str
    danfe_url: str
    issued_at: _timestamp_pb2.Timestamp
    origin_id: str
    items: _containers.RepeatedCompositeFieldContainer[PartialNfeItem]
    def __init__(self, id: _Optional[str] = ..., number: _Optional[int] = ..., series: _Optional[int] = ..., key: _Optional[str] = ..., status: _Optional[str] = ..., danfe_url: _Optional[str] = ..., issued_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., origin_id: _Optional[str] = ..., items: _Optional[_Iterable[_Union[PartialNfeItem, _Mapping]]] = ...) -> None: ...

class PartialNfeItem(_message.Message):
    __slots__ = ("item_id", "quantity")
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    item_id: str
    quantity: float
    def __init__(self, item_id: _Optional[str] = ..., quantity: _Optional[float] = ...) -> None: ...

class SetDeliveryScheduleRequest(_message.Message):
    __slots__ = ("id", "deliveries")
    ID_FIELD_NUMBER: _ClassVar[int]
    DELIVERIES_FIELD_NUMBER: _ClassVar[int]
    id: str
    deliveries: _containers.RepeatedCompositeFieldContainer[ScheduledDelivery]
    def __init__(self, id: _Optional[str] = ..., deliveries: _Optional[_Iterable[_Union[ScheduledDelivery, _Mapping]]] = ...) -> None: ...

class SetDeliveryScheduleResponse(_message.Message):
    __slots__ = ("deliveries",)
    DELIVERIES_FIELD_NUMBER: _ClassVar[int]
    deliveries: _containers.RepeatedCompositeFieldContainer[ScheduledDelivery]
    def __init__(self, deliveries: _Optional[_Iterable[_Union[ScheduledDelivery, _Mapping]]] = ...) -> None: ...

class CustomerPurchase(_message.Message):
    __slots__ = ("commitment_number", "order_number", "contract_number")
    COMMITMENT_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ORDER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    CONTRACT_NUMBER_FIELD_NUMBER: _ClassVar[int]
    commitment_number: str
    order_number: str
    contract_number: str
    def __init__(self, commitment_number: _Optional[str] = ..., order_number: _Optional[str] = ..., contract_number: _Optional[str] = ...) -> None: ...

class QrCodeDocumento(_message.Message):
    __slots__ = ("ativo", "dias_validade")
    ATIVO_FIELD_NUMBER: _ClassVar[int]
    DIAS_VALIDADE_FIELD_NUMBER: _ClassVar[int]
    ativo: bool
    dias_validade: int
    def __init__(self, ativo: _Optional[bool] = ..., dias_validade: _Optional[int] = ...) -> None: ...

class PedidoWebhook(_message.Message):
    __slots__ = ("id", "url", "events", "secret", "last_attempt_at", "last_status", "last_error", "attempts")
    ID_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    SECRET_FIELD_NUMBER: _ClassVar[int]
    LAST_ATTEMPT_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_STATUS_FIELD_NUMBER: _ClassVar[int]
    LAST_ERROR_FIELD_NUMBER: _ClassVar[int]
    ATTEMPTS_FIELD_NUMBER: _ClassVar[int]
    id: str
    url: str
    events: _containers.RepeatedScalarFieldContainer[str]
    secret: str
    last_attempt_at: _timestamp_pb2.Timestamp
    last_status: str
    last_error: str
    attempts: int
    def __init__(self, id: _Optional[str] = ..., url: _Optional[str] = ..., events: _Optional[_Iterable[str]] = ..., secret: _Optional[str] = ..., last_attempt_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., last_status: _Optional[str] = ..., last_error: _Optional[str] = ..., attempts: _Optional[int] = ...) -> None: ...

class Warranty(_message.Message):
    __slots__ = ("active_until", "items_count", "value")
    ACTIVE_UNTIL_FIELD_NUMBER: _ClassVar[int]
    ITEMS_COUNT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    active_until: _timestamp_pb2.Timestamp
    items_count: int
    value: float
    def __init__(self, active_until: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., items_count: _Optional[int] = ..., value: _Optional[float] = ...) -> None: ...

class OnlineTransactionLink(_message.Message):
    __slots__ = ("id", "url", "description", "payment_methods", "max_installments", "preferred_due_date", "payment_link_expiration_date")
    ID_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_METHODS_FIELD_NUMBER: _ClassVar[int]
    MAX_INSTALLMENTS_FIELD_NUMBER: _ClassVar[int]
    PREFERRED_DUE_DATE_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_LINK_EXPIRATION_DATE_FIELD_NUMBER: _ClassVar[int]
    id: str
    url: str
    description: str
    payment_methods: _containers.RepeatedCompositeFieldContainer[PaymentMethod]
    max_installments: int
    preferred_due_date: _timestamp_pb2.Timestamp
    payment_link_expiration_date: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., url: _Optional[str] = ..., description: _Optional[str] = ..., payment_methods: _Optional[_Iterable[_Union[PaymentMethod, _Mapping]]] = ..., max_installments: _Optional[int] = ..., preferred_due_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., payment_link_expiration_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class TransactionsOnline(_message.Message):
    __slots__ = ("checkout_url", "max_installments", "preferred_due_date", "payment_link_expiration_date", "payment_methods", "links", "allow_partial_payment", "hide_customer")
    CHECKOUT_URL_FIELD_NUMBER: _ClassVar[int]
    MAX_INSTALLMENTS_FIELD_NUMBER: _ClassVar[int]
    PREFERRED_DUE_DATE_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_LINK_EXPIRATION_DATE_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_METHODS_FIELD_NUMBER: _ClassVar[int]
    LINKS_FIELD_NUMBER: _ClassVar[int]
    ALLOW_PARTIAL_PAYMENT_FIELD_NUMBER: _ClassVar[int]
    HIDE_CUSTOMER_FIELD_NUMBER: _ClassVar[int]
    checkout_url: str
    max_installments: int
    preferred_due_date: _timestamp_pb2.Timestamp
    payment_link_expiration_date: _timestamp_pb2.Timestamp
    payment_methods: _containers.RepeatedCompositeFieldContainer[PaymentMethod]
    links: _containers.RepeatedCompositeFieldContainer[OnlineTransactionLink]
    allow_partial_payment: bool
    hide_customer: bool
    def __init__(self, checkout_url: _Optional[str] = ..., max_installments: _Optional[int] = ..., preferred_due_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., payment_link_expiration_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., payment_methods: _Optional[_Iterable[_Union[PaymentMethod, _Mapping]]] = ..., links: _Optional[_Iterable[_Union[OnlineTransactionLink, _Mapping]]] = ..., allow_partial_payment: _Optional[bool] = ..., hide_customer: _Optional[bool] = ...) -> None: ...

class PaymentMethod(_message.Message):
    __slots__ = ("payment_method_id", "payment_method_name")
    PAYMENT_METHOD_ID_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_METHOD_NAME_FIELD_NUMBER: _ClassVar[int]
    payment_method_id: str
    payment_method_name: str
    def __init__(self, payment_method_id: _Optional[str] = ..., payment_method_name: _Optional[str] = ...) -> None: ...

class CheckoutPaymentSelection(_message.Message):
    __slots__ = ("payment_method_id", "payment_method_name", "payment_type", "charge_mode", "context", "selected_at", "note")
    PAYMENT_METHOD_ID_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_METHOD_NAME_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    CHARGE_MODE_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    SELECTED_AT_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    payment_method_id: str
    payment_method_name: str
    payment_type: str
    charge_mode: CheckoutPaymentChargeMode
    context: CheckoutPaymentContext
    selected_at: _timestamp_pb2.Timestamp
    note: str
    def __init__(self, payment_method_id: _Optional[str] = ..., payment_method_name: _Optional[str] = ..., payment_type: _Optional[str] = ..., charge_mode: _Optional[_Union[CheckoutPaymentChargeMode, str]] = ..., context: _Optional[_Union[CheckoutPaymentContext, str]] = ..., selected_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., note: _Optional[str] = ...) -> None: ...

class OrdemServico(_message.Message):
    __slots__ = ("situacao", "numeroSerie", "chassi", "km", "tipoObjetoId", "tipoObjetoNome", "marcaId", "marcaNome", "modelo", "defeitoReclamado", "acessorios", "parecerTecnico", "responsavelTecnicoId", "responsavelTecnicoNome", "observacoes_internas", "garantidor_id", "garantidor_nome", "garantidor_senha", "nf_venda_numero", "certificado_garantia_numero", "data_compra", "revendedor", "nf_entrada_numero", "nf_entrada_valor", "nf_entrada_emissor_id", "nf_entrada_emissor_nome", "os_terceiros_numero", "os_fabricante_numero", "os_terceiros_emissor_id", "os_terceiros_emissor_nome", "unidade", "setor_solicitante", "responsavel_local")
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    NUMEROSERIE_FIELD_NUMBER: _ClassVar[int]
    CHASSI_FIELD_NUMBER: _ClassVar[int]
    KM_FIELD_NUMBER: _ClassVar[int]
    TIPOOBJETOID_FIELD_NUMBER: _ClassVar[int]
    TIPOOBJETONOME_FIELD_NUMBER: _ClassVar[int]
    MARCAID_FIELD_NUMBER: _ClassVar[int]
    MARCANOME_FIELD_NUMBER: _ClassVar[int]
    MODELO_FIELD_NUMBER: _ClassVar[int]
    DEFEITORECLAMADO_FIELD_NUMBER: _ClassVar[int]
    ACESSORIOS_FIELD_NUMBER: _ClassVar[int]
    PARECERTECNICO_FIELD_NUMBER: _ClassVar[int]
    RESPONSAVELTECNICOID_FIELD_NUMBER: _ClassVar[int]
    RESPONSAVELTECNICONOME_FIELD_NUMBER: _ClassVar[int]
    OBSERVACOES_INTERNAS_FIELD_NUMBER: _ClassVar[int]
    GARANTIDOR_ID_FIELD_NUMBER: _ClassVar[int]
    GARANTIDOR_NOME_FIELD_NUMBER: _ClassVar[int]
    GARANTIDOR_SENHA_FIELD_NUMBER: _ClassVar[int]
    NF_VENDA_NUMERO_FIELD_NUMBER: _ClassVar[int]
    CERTIFICADO_GARANTIA_NUMERO_FIELD_NUMBER: _ClassVar[int]
    DATA_COMPRA_FIELD_NUMBER: _ClassVar[int]
    REVENDEDOR_FIELD_NUMBER: _ClassVar[int]
    NF_ENTRADA_NUMERO_FIELD_NUMBER: _ClassVar[int]
    NF_ENTRADA_VALOR_FIELD_NUMBER: _ClassVar[int]
    NF_ENTRADA_EMISSOR_ID_FIELD_NUMBER: _ClassVar[int]
    NF_ENTRADA_EMISSOR_NOME_FIELD_NUMBER: _ClassVar[int]
    OS_TERCEIROS_NUMERO_FIELD_NUMBER: _ClassVar[int]
    OS_FABRICANTE_NUMERO_FIELD_NUMBER: _ClassVar[int]
    OS_TERCEIROS_EMISSOR_ID_FIELD_NUMBER: _ClassVar[int]
    OS_TERCEIROS_EMISSOR_NOME_FIELD_NUMBER: _ClassVar[int]
    UNIDADE_FIELD_NUMBER: _ClassVar[int]
    SETOR_SOLICITANTE_FIELD_NUMBER: _ClassVar[int]
    RESPONSAVEL_LOCAL_FIELD_NUMBER: _ClassVar[int]
    situacao: str
    numeroSerie: str
    chassi: str
    km: str
    tipoObjetoId: str
    tipoObjetoNome: str
    marcaId: str
    marcaNome: str
    modelo: str
    defeitoReclamado: str
    acessorios: str
    parecerTecnico: str
    responsavelTecnicoId: str
    responsavelTecnicoNome: str
    observacoes_internas: str
    garantidor_id: str
    garantidor_nome: str
    garantidor_senha: str
    nf_venda_numero: str
    certificado_garantia_numero: str
    data_compra: _timestamp_pb2.Timestamp
    revendedor: str
    nf_entrada_numero: str
    nf_entrada_valor: float
    nf_entrada_emissor_id: str
    nf_entrada_emissor_nome: str
    os_terceiros_numero: str
    os_fabricante_numero: str
    os_terceiros_emissor_id: str
    os_terceiros_emissor_nome: str
    unidade: str
    setor_solicitante: str
    responsavel_local: str
    def __init__(self, situacao: _Optional[str] = ..., numeroSerie: _Optional[str] = ..., chassi: _Optional[str] = ..., km: _Optional[str] = ..., tipoObjetoId: _Optional[str] = ..., tipoObjetoNome: _Optional[str] = ..., marcaId: _Optional[str] = ..., marcaNome: _Optional[str] = ..., modelo: _Optional[str] = ..., defeitoReclamado: _Optional[str] = ..., acessorios: _Optional[str] = ..., parecerTecnico: _Optional[str] = ..., responsavelTecnicoId: _Optional[str] = ..., responsavelTecnicoNome: _Optional[str] = ..., observacoes_internas: _Optional[str] = ..., garantidor_id: _Optional[str] = ..., garantidor_nome: _Optional[str] = ..., garantidor_senha: _Optional[str] = ..., nf_venda_numero: _Optional[str] = ..., certificado_garantia_numero: _Optional[str] = ..., data_compra: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., revendedor: _Optional[str] = ..., nf_entrada_numero: _Optional[str] = ..., nf_entrada_valor: _Optional[float] = ..., nf_entrada_emissor_id: _Optional[str] = ..., nf_entrada_emissor_nome: _Optional[str] = ..., os_terceiros_numero: _Optional[str] = ..., os_fabricante_numero: _Optional[str] = ..., os_terceiros_emissor_id: _Optional[str] = ..., os_terceiros_emissor_nome: _Optional[str] = ..., unidade: _Optional[str] = ..., setor_solicitante: _Optional[str] = ..., responsavel_local: _Optional[str] = ...) -> None: ...

class Contract(_message.Message):
    __slots__ = ("number", "type", "recurrence_type", "recurrence_increment", "recurrence_due_date", "status", "block_reason", "last_access", "recurrence_created_id", "recurrence_created_number", "start_date", "courtesy", "renewal_number", "grace_period_days", "auto_renew_disabled", "status_reason", "released_at", "trial_days", "previous_due_date", "released_until", "trial_ends_at", "full_period_total", "readjustment", "readjustment_applied", "due_date", "juros_mes_percentual", "multa_percentual", "services_change", "adjustments_this_cycle_only", "juros_dia_percentual", "juros_dia_valor", "multa_valor", "total_cycles", "canceled_at")
    class LastAccess(_message.Message):
        __slots__ = ("last_date", "user_name")
        LAST_DATE_FIELD_NUMBER: _ClassVar[int]
        USER_NAME_FIELD_NUMBER: _ClassVar[int]
        last_date: _timestamp_pb2.Timestamp
        user_name: str
        def __init__(self, last_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_name: _Optional[str] = ...) -> None: ...
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_INCREMENT_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_DUE_DATE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    BLOCK_REASON_FIELD_NUMBER: _ClassVar[int]
    LAST_ACCESS_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_CREATED_ID_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_CREATED_NUMBER_FIELD_NUMBER: _ClassVar[int]
    START_DATE_FIELD_NUMBER: _ClassVar[int]
    COURTESY_FIELD_NUMBER: _ClassVar[int]
    RENEWAL_NUMBER_FIELD_NUMBER: _ClassVar[int]
    GRACE_PERIOD_DAYS_FIELD_NUMBER: _ClassVar[int]
    AUTO_RENEW_DISABLED_FIELD_NUMBER: _ClassVar[int]
    STATUS_REASON_FIELD_NUMBER: _ClassVar[int]
    RELEASED_AT_FIELD_NUMBER: _ClassVar[int]
    TRIAL_DAYS_FIELD_NUMBER: _ClassVar[int]
    PREVIOUS_DUE_DATE_FIELD_NUMBER: _ClassVar[int]
    RELEASED_UNTIL_FIELD_NUMBER: _ClassVar[int]
    TRIAL_ENDS_AT_FIELD_NUMBER: _ClassVar[int]
    FULL_PERIOD_TOTAL_FIELD_NUMBER: _ClassVar[int]
    READJUSTMENT_FIELD_NUMBER: _ClassVar[int]
    READJUSTMENT_APPLIED_FIELD_NUMBER: _ClassVar[int]
    DUE_DATE_FIELD_NUMBER: _ClassVar[int]
    JUROS_MES_PERCENTUAL_FIELD_NUMBER: _ClassVar[int]
    MULTA_PERCENTUAL_FIELD_NUMBER: _ClassVar[int]
    SERVICES_CHANGE_FIELD_NUMBER: _ClassVar[int]
    ADJUSTMENTS_THIS_CYCLE_ONLY_FIELD_NUMBER: _ClassVar[int]
    JUROS_DIA_PERCENTUAL_FIELD_NUMBER: _ClassVar[int]
    JUROS_DIA_VALOR_FIELD_NUMBER: _ClassVar[int]
    MULTA_VALOR_FIELD_NUMBER: _ClassVar[int]
    TOTAL_CYCLES_FIELD_NUMBER: _ClassVar[int]
    CANCELED_AT_FIELD_NUMBER: _ClassVar[int]
    number: str
    type: ContractType
    recurrence_type: RecurrenceType
    recurrence_increment: int
    recurrence_due_date: _timestamp_pb2.Timestamp
    status: ContractStatus
    block_reason: str
    last_access: Contract.LastAccess
    recurrence_created_id: str
    recurrence_created_number: str
    start_date: _timestamp_pb2.Timestamp
    courtesy: bool
    renewal_number: int
    grace_period_days: int
    auto_renew_disabled: bool
    status_reason: str
    released_at: _timestamp_pb2.Timestamp
    trial_days: int
    previous_due_date: _timestamp_pb2.Timestamp
    released_until: _timestamp_pb2.Timestamp
    trial_ends_at: _timestamp_pb2.Timestamp
    full_period_total: float
    readjustment: ContractReadjustment
    readjustment_applied: ContractReadjustmentApplied
    due_date: _timestamp_pb2.Timestamp
    juros_mes_percentual: float
    multa_percentual: float
    services_change: ContractServicesChange
    adjustments_this_cycle_only: bool
    juros_dia_percentual: float
    juros_dia_valor: float
    multa_valor: float
    total_cycles: int
    canceled_at: _timestamp_pb2.Timestamp
    def __init__(self, number: _Optional[str] = ..., type: _Optional[_Union[ContractType, str]] = ..., recurrence_type: _Optional[_Union[RecurrenceType, str]] = ..., recurrence_increment: _Optional[int] = ..., recurrence_due_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., status: _Optional[_Union[ContractStatus, str]] = ..., block_reason: _Optional[str] = ..., last_access: _Optional[_Union[Contract.LastAccess, _Mapping]] = ..., recurrence_created_id: _Optional[str] = ..., recurrence_created_number: _Optional[str] = ..., start_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., courtesy: _Optional[bool] = ..., renewal_number: _Optional[int] = ..., grace_period_days: _Optional[int] = ..., auto_renew_disabled: _Optional[bool] = ..., status_reason: _Optional[str] = ..., released_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., trial_days: _Optional[int] = ..., previous_due_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., released_until: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., trial_ends_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., full_period_total: _Optional[float] = ..., readjustment: _Optional[_Union[ContractReadjustment, _Mapping]] = ..., readjustment_applied: _Optional[_Union[ContractReadjustmentApplied, _Mapping]] = ..., due_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., juros_mes_percentual: _Optional[float] = ..., multa_percentual: _Optional[float] = ..., services_change: _Optional[_Union[ContractServicesChange, _Mapping]] = ..., adjustments_this_cycle_only: _Optional[bool] = ..., juros_dia_percentual: _Optional[float] = ..., juros_dia_valor: _Optional[float] = ..., multa_valor: _Optional[float] = ..., total_cycles: _Optional[int] = ..., canceled_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ContractReadjustment(_message.Message):
    __slots__ = ("plan_id", "plan_name", "type", "value", "interval_months", "notice_days", "next_date", "notice_sent_for", "reminder_sent_for", "last_date", "notice_index")
    PLAN_ID_FIELD_NUMBER: _ClassVar[int]
    PLAN_NAME_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    INTERVAL_MONTHS_FIELD_NUMBER: _ClassVar[int]
    NOTICE_DAYS_FIELD_NUMBER: _ClassVar[int]
    NEXT_DATE_FIELD_NUMBER: _ClassVar[int]
    NOTICE_SENT_FOR_FIELD_NUMBER: _ClassVar[int]
    REMINDER_SENT_FOR_FIELD_NUMBER: _ClassVar[int]
    LAST_DATE_FIELD_NUMBER: _ClassVar[int]
    NOTICE_INDEX_FIELD_NUMBER: _ClassVar[int]
    plan_id: str
    plan_name: str
    type: _readjustmentplan_pb2.TipoReajuste
    value: float
    interval_months: int
    notice_days: int
    next_date: _timestamp_pb2.Timestamp
    notice_sent_for: _timestamp_pb2.Timestamp
    reminder_sent_for: _timestamp_pb2.Timestamp
    last_date: _timestamp_pb2.Timestamp
    notice_index: float
    def __init__(self, plan_id: _Optional[str] = ..., plan_name: _Optional[str] = ..., type: _Optional[_Union[_readjustmentplan_pb2.TipoReajuste, str]] = ..., value: _Optional[float] = ..., interval_months: _Optional[int] = ..., notice_days: _Optional[int] = ..., next_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., notice_sent_for: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., reminder_sent_for: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., last_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., notice_index: _Optional[float] = ...) -> None: ...

class ContractServicesChange(_message.Message):
    __slots__ = ("servicos", "effective_at", "previous_total", "new_total", "proportional", "changed_at", "user_name", "recurrence_type", "recurrence_increment")
    SERVICOS_FIELD_NUMBER: _ClassVar[int]
    EFFECTIVE_AT_FIELD_NUMBER: _ClassVar[int]
    PREVIOUS_TOTAL_FIELD_NUMBER: _ClassVar[int]
    NEW_TOTAL_FIELD_NUMBER: _ClassVar[int]
    PROPORTIONAL_FIELD_NUMBER: _ClassVar[int]
    CHANGED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_INCREMENT_FIELD_NUMBER: _ClassVar[int]
    servicos: _containers.RepeatedCompositeFieldContainer[Servico]
    effective_at: _timestamp_pb2.Timestamp
    previous_total: float
    new_total: float
    proportional: float
    changed_at: _timestamp_pb2.Timestamp
    user_name: str
    recurrence_type: RecurrenceType
    recurrence_increment: int
    def __init__(self, servicos: _Optional[_Iterable[_Union[Servico, _Mapping]]] = ..., effective_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., previous_total: _Optional[float] = ..., new_total: _Optional[float] = ..., proportional: _Optional[float] = ..., changed_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_name: _Optional[str] = ..., recurrence_type: _Optional[_Union[RecurrenceType, str]] = ..., recurrence_increment: _Optional[int] = ...) -> None: ...

class ChangeContractServicesRequest(_message.Message):
    __slots__ = ("id", "servicos", "simulate", "recurrence_type", "recurrence_increment", "cycle_discount", "cycle_max_installments")
    ID_FIELD_NUMBER: _ClassVar[int]
    SERVICOS_FIELD_NUMBER: _ClassVar[int]
    SIMULATE_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_INCREMENT_FIELD_NUMBER: _ClassVar[int]
    CYCLE_DISCOUNT_FIELD_NUMBER: _ClassVar[int]
    CYCLE_MAX_INSTALLMENTS_FIELD_NUMBER: _ClassVar[int]
    id: str
    servicos: _containers.RepeatedCompositeFieldContainer[Servico]
    simulate: bool
    recurrence_type: RecurrenceType
    recurrence_increment: int
    cycle_discount: float
    cycle_max_installments: int
    def __init__(self, id: _Optional[str] = ..., servicos: _Optional[_Iterable[_Union[Servico, _Mapping]]] = ..., simulate: _Optional[bool] = ..., recurrence_type: _Optional[_Union[RecurrenceType, str]] = ..., recurrence_increment: _Optional[int] = ..., cycle_discount: _Optional[float] = ..., cycle_max_installments: _Optional[int] = ...) -> None: ...

class ChangeContractServicesResponse(_message.Message):
    __slots__ = ("change", "next_id")
    CHANGE_FIELD_NUMBER: _ClassVar[int]
    NEXT_ID_FIELD_NUMBER: _ClassVar[int]
    change: ContractServicesChange
    next_id: str
    def __init__(self, change: _Optional[_Union[ContractServicesChange, _Mapping]] = ..., next_id: _Optional[str] = ...) -> None: ...

class ContractReadjustmentApplied(_message.Message):
    __slots__ = ("date", "description", "previous_total", "new_total", "plan_name")
    DATE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    PREVIOUS_TOTAL_FIELD_NUMBER: _ClassVar[int]
    NEW_TOTAL_FIELD_NUMBER: _ClassVar[int]
    PLAN_NAME_FIELD_NUMBER: _ClassVar[int]
    date: _timestamp_pb2.Timestamp
    description: str
    previous_total: float
    new_total: float
    plan_name: str
    def __init__(self, date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., description: _Optional[str] = ..., previous_total: _Optional[float] = ..., new_total: _Optional[float] = ..., plan_name: _Optional[str] = ...) -> None: ...

class ChangeContractStatusRequest(_message.Message):
    __slots__ = ("id", "status", "reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    status: ContractStatus
    reason: str
    def __init__(self, id: _Optional[str] = ..., status: _Optional[_Union[ContractStatus, str]] = ..., reason: _Optional[str] = ...) -> None: ...

class ChangeContractStatusResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class ReleaseCycleRequest(_message.Message):
    __slots__ = ("id", "released", "released_until")
    ID_FIELD_NUMBER: _ClassVar[int]
    RELEASED_FIELD_NUMBER: _ClassVar[int]
    RELEASED_UNTIL_FIELD_NUMBER: _ClassVar[int]
    id: str
    released: bool
    released_until: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., released: _Optional[bool] = ..., released_until: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ReleaseCycleResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class ExtendTrialRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class ExtendTrialResponse(_message.Message):
    __slots__ = ("pedido", "trial_days")
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    TRIAL_DAYS_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    trial_days: int
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ..., trial_days: _Optional[int] = ...) -> None: ...

class AdjustDueDateRequest(_message.Message):
    __slots__ = ("id", "due_date")
    ID_FIELD_NUMBER: _ClassVar[int]
    DUE_DATE_FIELD_NUMBER: _ClassVar[int]
    id: str
    due_date: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., due_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class AdjustDueDateResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class BatchInfo(_message.Message):
    __slots__ = ("id", "batch_number", "expiration_date", "manufacturing_date", "quantity")
    ID_FIELD_NUMBER: _ClassVar[int]
    BATCH_NUMBER_FIELD_NUMBER: _ClassVar[int]
    EXPIRATION_DATE_FIELD_NUMBER: _ClassVar[int]
    MANUFACTURING_DATE_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    id: str
    batch_number: str
    expiration_date: _timestamp_pb2.Timestamp
    manufacturing_date: _timestamp_pb2.Timestamp
    quantity: int
    def __init__(self, id: _Optional[str] = ..., batch_number: _Optional[str] = ..., expiration_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., manufacturing_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., quantity: _Optional[int] = ...) -> None: ...

class SerialInfo(_message.Message):
    __slots__ = ("ids", "serial_numbers")
    IDS_FIELD_NUMBER: _ClassVar[int]
    SERIAL_NUMBERS_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    serial_numbers: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., serial_numbers: _Optional[_Iterable[str]] = ...) -> None: ...

class Produto(_message.Message):
    __slots__ = ("id", "createdAt", "updatedAt", "userId", "userName", "tipo", "nome", "descricao", "produtoId", "pedidoId", "pedidoProdutoId", "codigo", "un", "codigoAnp", "codigoAnpDescricao", "postoNumBico", "postoNumBomba", "postoNumTanque", "postoEncerranteInicial", "postoEncerranteFinal", "postoAbastecimentoIds", "postoFrentistaId", "postoFrentistaNome", "ncm", "obs", "vendedorId", "vendedorNome", "comissaoValor", "comissaoPercentual", "comprimento", "largura", "medida", "profundidade", "quantidade", "tabelaPreco", "valorUnitario", "diferencaValorVenda", "valorUnitarioOriginal", "custoUnitario", "lucroBrutoUnitario", "lucroLiquidoUnitario", "descontoValor", "descontoAplicado", "acrescimoValor", "valorSubtotal", "valorTotal", "ValorCompra", "descontoRateado", "pesoUnitario", "composto", "compostoString", "composicao", "color", "size", "referencia", "batch", "review_date", "variation_product_id", "serial", "diasGarantia", "dataFimGarantia", "comissao_manual", "comissao_por_unidade", "recompra_dias", "recompra_em", "classe_terapeutica", "tipo_receituario", "servico_nfse", "tipoGarantia", "comodato", "valor_reposicao", "stock_decrease_applied", "skip_stock_decrease", "producao", "imagemUrl", "precoPromocionalAplicado", "numero_item", "observacao", "availability", "backorder", "availability_days", "locacao")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATEDAT_FIELD_NUMBER: _ClassVar[int]
    UPDATEDAT_FIELD_NUMBER: _ClassVar[int]
    USERID_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    PRODUTOID_FIELD_NUMBER: _ClassVar[int]
    PEDIDOID_FIELD_NUMBER: _ClassVar[int]
    PEDIDOPRODUTOID_FIELD_NUMBER: _ClassVar[int]
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    UN_FIELD_NUMBER: _ClassVar[int]
    CODIGOANP_FIELD_NUMBER: _ClassVar[int]
    CODIGOANPDESCRICAO_FIELD_NUMBER: _ClassVar[int]
    POSTONUMBICO_FIELD_NUMBER: _ClassVar[int]
    POSTONUMBOMBA_FIELD_NUMBER: _ClassVar[int]
    POSTONUMTANQUE_FIELD_NUMBER: _ClassVar[int]
    POSTOENCERRANTEINICIAL_FIELD_NUMBER: _ClassVar[int]
    POSTOENCERRANTEFINAL_FIELD_NUMBER: _ClassVar[int]
    POSTOABASTECIMENTOIDS_FIELD_NUMBER: _ClassVar[int]
    POSTOFRENTISTAID_FIELD_NUMBER: _ClassVar[int]
    POSTOFRENTISTANOME_FIELD_NUMBER: _ClassVar[int]
    NCM_FIELD_NUMBER: _ClassVar[int]
    OBS_FIELD_NUMBER: _ClassVar[int]
    VENDEDORID_FIELD_NUMBER: _ClassVar[int]
    VENDEDORNOME_FIELD_NUMBER: _ClassVar[int]
    COMISSAOVALOR_FIELD_NUMBER: _ClassVar[int]
    COMISSAOPERCENTUAL_FIELD_NUMBER: _ClassVar[int]
    COMPRIMENTO_FIELD_NUMBER: _ClassVar[int]
    LARGURA_FIELD_NUMBER: _ClassVar[int]
    MEDIDA_FIELD_NUMBER: _ClassVar[int]
    PROFUNDIDADE_FIELD_NUMBER: _ClassVar[int]
    QUANTIDADE_FIELD_NUMBER: _ClassVar[int]
    TABELAPRECO_FIELD_NUMBER: _ClassVar[int]
    VALORUNITARIO_FIELD_NUMBER: _ClassVar[int]
    DIFERENCAVALORVENDA_FIELD_NUMBER: _ClassVar[int]
    VALORUNITARIOORIGINAL_FIELD_NUMBER: _ClassVar[int]
    CUSTOUNITARIO_FIELD_NUMBER: _ClassVar[int]
    LUCROBRUTOUNITARIO_FIELD_NUMBER: _ClassVar[int]
    LUCROLIQUIDOUNITARIO_FIELD_NUMBER: _ClassVar[int]
    DESCONTOVALOR_FIELD_NUMBER: _ClassVar[int]
    DESCONTOAPLICADO_FIELD_NUMBER: _ClassVar[int]
    ACRESCIMOVALOR_FIELD_NUMBER: _ClassVar[int]
    VALORSUBTOTAL_FIELD_NUMBER: _ClassVar[int]
    VALORTOTAL_FIELD_NUMBER: _ClassVar[int]
    VALORCOMPRA_FIELD_NUMBER: _ClassVar[int]
    DESCONTORATEADO_FIELD_NUMBER: _ClassVar[int]
    PESOUNITARIO_FIELD_NUMBER: _ClassVar[int]
    COMPOSTO_FIELD_NUMBER: _ClassVar[int]
    COMPOSTOSTRING_FIELD_NUMBER: _ClassVar[int]
    COMPOSICAO_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    REFERENCIA_FIELD_NUMBER: _ClassVar[int]
    BATCH_FIELD_NUMBER: _ClassVar[int]
    REVIEW_DATE_FIELD_NUMBER: _ClassVar[int]
    VARIATION_PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    SERIAL_FIELD_NUMBER: _ClassVar[int]
    DIASGARANTIA_FIELD_NUMBER: _ClassVar[int]
    DATAFIMGARANTIA_FIELD_NUMBER: _ClassVar[int]
    COMISSAO_MANUAL_FIELD_NUMBER: _ClassVar[int]
    COMISSAO_POR_UNIDADE_FIELD_NUMBER: _ClassVar[int]
    RECOMPRA_DIAS_FIELD_NUMBER: _ClassVar[int]
    RECOMPRA_EM_FIELD_NUMBER: _ClassVar[int]
    CLASSE_TERAPEUTICA_FIELD_NUMBER: _ClassVar[int]
    TIPO_RECEITUARIO_FIELD_NUMBER: _ClassVar[int]
    SERVICO_NFSE_FIELD_NUMBER: _ClassVar[int]
    TIPOGARANTIA_FIELD_NUMBER: _ClassVar[int]
    COMODATO_FIELD_NUMBER: _ClassVar[int]
    VALOR_REPOSICAO_FIELD_NUMBER: _ClassVar[int]
    STOCK_DECREASE_APPLIED_FIELD_NUMBER: _ClassVar[int]
    SKIP_STOCK_DECREASE_FIELD_NUMBER: _ClassVar[int]
    PRODUCAO_FIELD_NUMBER: _ClassVar[int]
    IMAGEMURL_FIELD_NUMBER: _ClassVar[int]
    PRECOPROMOCIONALAPLICADO_FIELD_NUMBER: _ClassVar[int]
    NUMERO_ITEM_FIELD_NUMBER: _ClassVar[int]
    OBSERVACAO_FIELD_NUMBER: _ClassVar[int]
    AVAILABILITY_FIELD_NUMBER: _ClassVar[int]
    BACKORDER_FIELD_NUMBER: _ClassVar[int]
    AVAILABILITY_DAYS_FIELD_NUMBER: _ClassVar[int]
    LOCACAO_FIELD_NUMBER: _ClassVar[int]
    id: str
    createdAt: _timestamp_pb2.Timestamp
    updatedAt: _timestamp_pb2.Timestamp
    userId: str
    userName: str
    tipo: str
    nome: str
    descricao: str
    produtoId: str
    pedidoId: str
    pedidoProdutoId: str
    codigo: str
    un: str
    codigoAnp: str
    codigoAnpDescricao: str
    postoNumBico: str
    postoNumBomba: str
    postoNumTanque: str
    postoEncerranteInicial: float
    postoEncerranteFinal: float
    postoAbastecimentoIds: _containers.RepeatedScalarFieldContainer[str]
    postoFrentistaId: str
    postoFrentistaNome: str
    ncm: str
    obs: str
    vendedorId: str
    vendedorNome: str
    comissaoValor: float
    comissaoPercentual: float
    comprimento: float
    largura: float
    medida: float
    profundidade: float
    quantidade: float
    tabelaPreco: str
    valorUnitario: float
    diferencaValorVenda: float
    valorUnitarioOriginal: float
    custoUnitario: float
    lucroBrutoUnitario: float
    lucroLiquidoUnitario: float
    descontoValor: float
    descontoAplicado: DescontoAplicadosModel
    acrescimoValor: float
    valorSubtotal: float
    valorTotal: float
    ValorCompra: float
    descontoRateado: float
    pesoUnitario: float
    composto: bool
    compostoString: str
    composicao: _containers.RepeatedCompositeFieldContainer[Produto]
    color: str
    size: str
    referencia: str
    batch: BatchInfo
    review_date: _timestamp_pb2.Timestamp
    variation_product_id: str
    serial: SerialInfo
    diasGarantia: float
    dataFimGarantia: _timestamp_pb2.Timestamp
    comissao_manual: bool
    comissao_por_unidade: float
    recompra_dias: int
    recompra_em: _timestamp_pb2.Timestamp
    classe_terapeutica: int
    tipo_receituario: int
    servico_nfse: ProdutoServicoNfse
    tipoGarantia: TipoGarantia
    comodato: bool
    valor_reposicao: float
    stock_decrease_applied: bool
    skip_stock_decrease: bool
    producao: ItemProducao
    imagemUrl: str
    precoPromocionalAplicado: bool
    numero_item: int
    observacao: str
    availability: str
    backorder: bool
    availability_days: int
    locacao: bool
    def __init__(self, id: _Optional[str] = ..., createdAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updatedAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., userId: _Optional[str] = ..., userName: _Optional[str] = ..., tipo: _Optional[str] = ..., nome: _Optional[str] = ..., descricao: _Optional[str] = ..., produtoId: _Optional[str] = ..., pedidoId: _Optional[str] = ..., pedidoProdutoId: _Optional[str] = ..., codigo: _Optional[str] = ..., un: _Optional[str] = ..., codigoAnp: _Optional[str] = ..., codigoAnpDescricao: _Optional[str] = ..., postoNumBico: _Optional[str] = ..., postoNumBomba: _Optional[str] = ..., postoNumTanque: _Optional[str] = ..., postoEncerranteInicial: _Optional[float] = ..., postoEncerranteFinal: _Optional[float] = ..., postoAbastecimentoIds: _Optional[_Iterable[str]] = ..., postoFrentistaId: _Optional[str] = ..., postoFrentistaNome: _Optional[str] = ..., ncm: _Optional[str] = ..., obs: _Optional[str] = ..., vendedorId: _Optional[str] = ..., vendedorNome: _Optional[str] = ..., comissaoValor: _Optional[float] = ..., comissaoPercentual: _Optional[float] = ..., comprimento: _Optional[float] = ..., largura: _Optional[float] = ..., medida: _Optional[float] = ..., profundidade: _Optional[float] = ..., quantidade: _Optional[float] = ..., tabelaPreco: _Optional[str] = ..., valorUnitario: _Optional[float] = ..., diferencaValorVenda: _Optional[float] = ..., valorUnitarioOriginal: _Optional[float] = ..., custoUnitario: _Optional[float] = ..., lucroBrutoUnitario: _Optional[float] = ..., lucroLiquidoUnitario: _Optional[float] = ..., descontoValor: _Optional[float] = ..., descontoAplicado: _Optional[_Union[DescontoAplicadosModel, _Mapping]] = ..., acrescimoValor: _Optional[float] = ..., valorSubtotal: _Optional[float] = ..., valorTotal: _Optional[float] = ..., ValorCompra: _Optional[float] = ..., descontoRateado: _Optional[float] = ..., pesoUnitario: _Optional[float] = ..., composto: _Optional[bool] = ..., compostoString: _Optional[str] = ..., composicao: _Optional[_Iterable[_Union[Produto, _Mapping]]] = ..., color: _Optional[str] = ..., size: _Optional[str] = ..., referencia: _Optional[str] = ..., batch: _Optional[_Union[BatchInfo, _Mapping]] = ..., review_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., variation_product_id: _Optional[str] = ..., serial: _Optional[_Union[SerialInfo, _Mapping]] = ..., diasGarantia: _Optional[float] = ..., dataFimGarantia: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., comissao_manual: _Optional[bool] = ..., comissao_por_unidade: _Optional[float] = ..., recompra_dias: _Optional[int] = ..., recompra_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., classe_terapeutica: _Optional[int] = ..., tipo_receituario: _Optional[int] = ..., servico_nfse: _Optional[_Union[ProdutoServicoNfse, _Mapping]] = ..., tipoGarantia: _Optional[_Union[TipoGarantia, str]] = ..., comodato: _Optional[bool] = ..., valor_reposicao: _Optional[float] = ..., stock_decrease_applied: _Optional[bool] = ..., skip_stock_decrease: _Optional[bool] = ..., producao: _Optional[_Union[ItemProducao, _Mapping]] = ..., imagemUrl: _Optional[str] = ..., precoPromocionalAplicado: _Optional[bool] = ..., numero_item: _Optional[int] = ..., observacao: _Optional[str] = ..., availability: _Optional[str] = ..., backorder: _Optional[bool] = ..., availability_days: _Optional[int] = ..., locacao: _Optional[bool] = ...) -> None: ...

class ItemProducao(_message.Message):
    __slots__ = ("enviado", "dataHoraEnvio", "impressoraId", "impressoraNome", "impresso", "dataHoraImpressao", "erroImpressao", "entregue", "dataHoraEntrega")
    ENVIADO_FIELD_NUMBER: _ClassVar[int]
    DATAHORAENVIO_FIELD_NUMBER: _ClassVar[int]
    IMPRESSORAID_FIELD_NUMBER: _ClassVar[int]
    IMPRESSORANOME_FIELD_NUMBER: _ClassVar[int]
    IMPRESSO_FIELD_NUMBER: _ClassVar[int]
    DATAHORAIMPRESSAO_FIELD_NUMBER: _ClassVar[int]
    ERROIMPRESSAO_FIELD_NUMBER: _ClassVar[int]
    ENTREGUE_FIELD_NUMBER: _ClassVar[int]
    DATAHORAENTREGA_FIELD_NUMBER: _ClassVar[int]
    enviado: bool
    dataHoraEnvio: _timestamp_pb2.Timestamp
    impressoraId: str
    impressoraNome: str
    impresso: bool
    dataHoraImpressao: _timestamp_pb2.Timestamp
    erroImpressao: str
    entregue: bool
    dataHoraEntrega: _timestamp_pb2.Timestamp
    def __init__(self, enviado: _Optional[bool] = ..., dataHoraEnvio: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., impressoraId: _Optional[str] = ..., impressoraNome: _Optional[str] = ..., impresso: _Optional[bool] = ..., dataHoraImpressao: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., erroImpressao: _Optional[str] = ..., entregue: _Optional[bool] = ..., dataHoraEntrega: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class Servico(_message.Message):
    __slots__ = ("id", "createdAt", "updatedAt", "userId", "userName", "pedidoId", "servicoId", "servicoNome", "codigo", "un", "obs", "tecnicoId", "tecnicoNome", "comissaoValor", "comissaoPercentual", "repasseValor", "quantidade", "valorUnitario", "custo", "lucroBruto", "lucroLiquido", "descontoValor", "descontoAplicado", "descontoRateado", "acrescimoValor", "subtotal", "total", "compostoId", "is_recurring", "composto", "composicao", "diasGarantia", "dataFimGarantia", "comissao_manual", "categoria", "hora_inicio", "hora_fim", "numero_item", "observacao", "recompra_dias", "recompra_em", "preco_promocional_aplicado", "this_cycle_only", "discount_until")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATEDAT_FIELD_NUMBER: _ClassVar[int]
    UPDATEDAT_FIELD_NUMBER: _ClassVar[int]
    USERID_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    PEDIDOID_FIELD_NUMBER: _ClassVar[int]
    SERVICOID_FIELD_NUMBER: _ClassVar[int]
    SERVICONOME_FIELD_NUMBER: _ClassVar[int]
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    UN_FIELD_NUMBER: _ClassVar[int]
    OBS_FIELD_NUMBER: _ClassVar[int]
    TECNICOID_FIELD_NUMBER: _ClassVar[int]
    TECNICONOME_FIELD_NUMBER: _ClassVar[int]
    COMISSAOVALOR_FIELD_NUMBER: _ClassVar[int]
    COMISSAOPERCENTUAL_FIELD_NUMBER: _ClassVar[int]
    REPASSEVALOR_FIELD_NUMBER: _ClassVar[int]
    QUANTIDADE_FIELD_NUMBER: _ClassVar[int]
    VALORUNITARIO_FIELD_NUMBER: _ClassVar[int]
    CUSTO_FIELD_NUMBER: _ClassVar[int]
    LUCROBRUTO_FIELD_NUMBER: _ClassVar[int]
    LUCROLIQUIDO_FIELD_NUMBER: _ClassVar[int]
    DESCONTOVALOR_FIELD_NUMBER: _ClassVar[int]
    DESCONTOAPLICADO_FIELD_NUMBER: _ClassVar[int]
    DESCONTORATEADO_FIELD_NUMBER: _ClassVar[int]
    ACRESCIMOVALOR_FIELD_NUMBER: _ClassVar[int]
    SUBTOTAL_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    COMPOSTOID_FIELD_NUMBER: _ClassVar[int]
    IS_RECURRING_FIELD_NUMBER: _ClassVar[int]
    COMPOSTO_FIELD_NUMBER: _ClassVar[int]
    COMPOSICAO_FIELD_NUMBER: _ClassVar[int]
    DIASGARANTIA_FIELD_NUMBER: _ClassVar[int]
    DATAFIMGARANTIA_FIELD_NUMBER: _ClassVar[int]
    COMISSAO_MANUAL_FIELD_NUMBER: _ClassVar[int]
    CATEGORIA_FIELD_NUMBER: _ClassVar[int]
    HORA_INICIO_FIELD_NUMBER: _ClassVar[int]
    HORA_FIM_FIELD_NUMBER: _ClassVar[int]
    NUMERO_ITEM_FIELD_NUMBER: _ClassVar[int]
    OBSERVACAO_FIELD_NUMBER: _ClassVar[int]
    RECOMPRA_DIAS_FIELD_NUMBER: _ClassVar[int]
    RECOMPRA_EM_FIELD_NUMBER: _ClassVar[int]
    PRECO_PROMOCIONAL_APLICADO_FIELD_NUMBER: _ClassVar[int]
    THIS_CYCLE_ONLY_FIELD_NUMBER: _ClassVar[int]
    DISCOUNT_UNTIL_FIELD_NUMBER: _ClassVar[int]
    id: str
    createdAt: _timestamp_pb2.Timestamp
    updatedAt: _timestamp_pb2.Timestamp
    userId: str
    userName: str
    pedidoId: str
    servicoId: str
    servicoNome: str
    codigo: str
    un: str
    obs: str
    tecnicoId: str
    tecnicoNome: str
    comissaoValor: float
    comissaoPercentual: float
    repasseValor: float
    quantidade: float
    valorUnitario: float
    custo: float
    lucroBruto: float
    lucroLiquido: float
    descontoValor: float
    descontoAplicado: DescontoAplicadosModel
    descontoRateado: float
    acrescimoValor: float
    subtotal: float
    total: float
    compostoId: str
    is_recurring: bool
    composto: bool
    composicao: _containers.RepeatedCompositeFieldContainer[ComposicaoServico]
    diasGarantia: float
    dataFimGarantia: _timestamp_pb2.Timestamp
    comissao_manual: bool
    categoria: ServicoCategoria
    hora_inicio: _timestamp_pb2.Timestamp
    hora_fim: _timestamp_pb2.Timestamp
    numero_item: int
    observacao: str
    recompra_dias: int
    recompra_em: _timestamp_pb2.Timestamp
    preco_promocional_aplicado: bool
    this_cycle_only: bool
    discount_until: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., createdAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updatedAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., userId: _Optional[str] = ..., userName: _Optional[str] = ..., pedidoId: _Optional[str] = ..., servicoId: _Optional[str] = ..., servicoNome: _Optional[str] = ..., codigo: _Optional[str] = ..., un: _Optional[str] = ..., obs: _Optional[str] = ..., tecnicoId: _Optional[str] = ..., tecnicoNome: _Optional[str] = ..., comissaoValor: _Optional[float] = ..., comissaoPercentual: _Optional[float] = ..., repasseValor: _Optional[float] = ..., quantidade: _Optional[float] = ..., valorUnitario: _Optional[float] = ..., custo: _Optional[float] = ..., lucroBruto: _Optional[float] = ..., lucroLiquido: _Optional[float] = ..., descontoValor: _Optional[float] = ..., descontoAplicado: _Optional[_Union[DescontoAplicadosModel, _Mapping]] = ..., descontoRateado: _Optional[float] = ..., acrescimoValor: _Optional[float] = ..., subtotal: _Optional[float] = ..., total: _Optional[float] = ..., compostoId: _Optional[str] = ..., is_recurring: _Optional[bool] = ..., composto: _Optional[bool] = ..., composicao: _Optional[_Iterable[_Union[ComposicaoServico, _Mapping]]] = ..., diasGarantia: _Optional[float] = ..., dataFimGarantia: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., comissao_manual: _Optional[bool] = ..., categoria: _Optional[_Union[ServicoCategoria, str]] = ..., hora_inicio: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., hora_fim: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., numero_item: _Optional[int] = ..., observacao: _Optional[str] = ..., recompra_dias: _Optional[int] = ..., recompra_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., preco_promocional_aplicado: _Optional[bool] = ..., this_cycle_only: _Optional[bool] = ..., discount_until: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ProdutoServicoNfse(_message.Message):
    __slots__ = ("codigo_servico_codigo", "codigo_servico_nome", "cnae_codigo", "codigo_nbs")
    CODIGO_SERVICO_CODIGO_FIELD_NUMBER: _ClassVar[int]
    CODIGO_SERVICO_NOME_FIELD_NUMBER: _ClassVar[int]
    CNAE_CODIGO_FIELD_NUMBER: _ClassVar[int]
    CODIGO_NBS_FIELD_NUMBER: _ClassVar[int]
    codigo_servico_codigo: str
    codigo_servico_nome: str
    cnae_codigo: str
    codigo_nbs: str
    def __init__(self, codigo_servico_codigo: _Optional[str] = ..., codigo_servico_nome: _Optional[str] = ..., cnae_codigo: _Optional[str] = ..., codigo_nbs: _Optional[str] = ...) -> None: ...

class ComposicaoServico(_message.Message):
    __slots__ = ("id", "item_id", "tipo", "nome", "quantidade", "un", "valor_unitario", "total", "codigo")
    ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    QUANTIDADE_FIELD_NUMBER: _ClassVar[int]
    UN_FIELD_NUMBER: _ClassVar[int]
    VALOR_UNITARIO_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    id: str
    item_id: str
    tipo: str
    nome: str
    quantidade: float
    un: str
    valor_unitario: float
    total: float
    codigo: str
    def __init__(self, id: _Optional[str] = ..., item_id: _Optional[str] = ..., tipo: _Optional[str] = ..., nome: _Optional[str] = ..., quantidade: _Optional[float] = ..., un: _Optional[str] = ..., valor_unitario: _Optional[float] = ..., total: _Optional[float] = ..., codigo: _Optional[str] = ...) -> None: ...

class Pagamento(_message.Message):
    __slots__ = ("id", "createdAt", "updatedAt", "userId", "userName", "situacao", "userUpdateId", "userUpdateNome", "formaPagamentoId", "formaPagamentoNome", "pagamentoOnlineId", "tipoPagamento", "usarCarteiraCashback", "avista", "valorPago", "valorLiquido", "cartaCreditoId", "cartaoComprovante", "cartaoCodigoAutorizacao", "cartaoRedeAdquirente", "cartaoRedeAdquirenteCnpj", "cartaoNomeCartaoAdministradora", "moedaTipoRecebimento", "moedaCotacao", "valorTipoMoeda", "adquirenteValorReceber", "adquirenteTaxaValor", "adquirenteTaxaPercentual", "adquirenteTaxaFixaValor", "caixaNome", "caixaId", "numeroParcelas", "parcelas", "dataHoraCancelamento", "motivoCancelamento", "transactionNumber", "transactionId", "origin", "descontoValor", "encargos_valor", "counted")
    class paymentOrigin(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        PAYMENT_ORIGIN_UNSPECIFIED: _ClassVar[Pagamento.paymentOrigin]
        PAYMENT_ORIGIN_ONLINE: _ClassVar[Pagamento.paymentOrigin]
        PAYMENT_ORIGIN_OFFLINE: _ClassVar[Pagamento.paymentOrigin]
    PAYMENT_ORIGIN_UNSPECIFIED: Pagamento.paymentOrigin
    PAYMENT_ORIGIN_ONLINE: Pagamento.paymentOrigin
    PAYMENT_ORIGIN_OFFLINE: Pagamento.paymentOrigin
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATEDAT_FIELD_NUMBER: _ClassVar[int]
    UPDATEDAT_FIELD_NUMBER: _ClassVar[int]
    USERID_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    USERUPDATEID_FIELD_NUMBER: _ClassVar[int]
    USERUPDATENOME_FIELD_NUMBER: _ClassVar[int]
    FORMAPAGAMENTOID_FIELD_NUMBER: _ClassVar[int]
    FORMAPAGAMENTONOME_FIELD_NUMBER: _ClassVar[int]
    PAGAMENTOONLINEID_FIELD_NUMBER: _ClassVar[int]
    TIPOPAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    USARCARTEIRACASHBACK_FIELD_NUMBER: _ClassVar[int]
    AVISTA_FIELD_NUMBER: _ClassVar[int]
    VALORPAGO_FIELD_NUMBER: _ClassVar[int]
    VALORLIQUIDO_FIELD_NUMBER: _ClassVar[int]
    CARTACREDITOID_FIELD_NUMBER: _ClassVar[int]
    CARTAOCOMPROVANTE_FIELD_NUMBER: _ClassVar[int]
    CARTAOCODIGOAUTORIZACAO_FIELD_NUMBER: _ClassVar[int]
    CARTAOREDEADQUIRENTE_FIELD_NUMBER: _ClassVar[int]
    CARTAOREDEADQUIRENTECNPJ_FIELD_NUMBER: _ClassVar[int]
    CARTAONOMECARTAOADMINISTRADORA_FIELD_NUMBER: _ClassVar[int]
    MOEDATIPORECEBIMENTO_FIELD_NUMBER: _ClassVar[int]
    MOEDACOTACAO_FIELD_NUMBER: _ClassVar[int]
    VALORTIPOMOEDA_FIELD_NUMBER: _ClassVar[int]
    ADQUIRENTEVALORRECEBER_FIELD_NUMBER: _ClassVar[int]
    ADQUIRENTETAXAVALOR_FIELD_NUMBER: _ClassVar[int]
    ADQUIRENTETAXAPERCENTUAL_FIELD_NUMBER: _ClassVar[int]
    ADQUIRENTETAXAFIXAVALOR_FIELD_NUMBER: _ClassVar[int]
    CAIXANOME_FIELD_NUMBER: _ClassVar[int]
    CAIXAID_FIELD_NUMBER: _ClassVar[int]
    NUMEROPARCELAS_FIELD_NUMBER: _ClassVar[int]
    PARCELAS_FIELD_NUMBER: _ClassVar[int]
    DATAHORACANCELAMENTO_FIELD_NUMBER: _ClassVar[int]
    MOTIVOCANCELAMENTO_FIELD_NUMBER: _ClassVar[int]
    TRANSACTIONNUMBER_FIELD_NUMBER: _ClassVar[int]
    TRANSACTIONID_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    DESCONTOVALOR_FIELD_NUMBER: _ClassVar[int]
    ENCARGOS_VALOR_FIELD_NUMBER: _ClassVar[int]
    COUNTED_FIELD_NUMBER: _ClassVar[int]
    id: str
    createdAt: _timestamp_pb2.Timestamp
    updatedAt: _timestamp_pb2.Timestamp
    userId: str
    userName: str
    situacao: str
    userUpdateId: str
    userUpdateNome: str
    formaPagamentoId: str
    formaPagamentoNome: str
    pagamentoOnlineId: str
    tipoPagamento: str
    usarCarteiraCashback: bool
    avista: bool
    valorPago: float
    valorLiquido: float
    cartaCreditoId: str
    cartaoComprovante: str
    cartaoCodigoAutorizacao: str
    cartaoRedeAdquirente: str
    cartaoRedeAdquirenteCnpj: str
    cartaoNomeCartaoAdministradora: str
    moedaTipoRecebimento: str
    moedaCotacao: float
    valorTipoMoeda: float
    adquirenteValorReceber: float
    adquirenteTaxaValor: float
    adquirenteTaxaPercentual: float
    adquirenteTaxaFixaValor: float
    caixaNome: str
    caixaId: str
    numeroParcelas: int
    parcelas: _containers.RepeatedCompositeFieldContainer[Parcelas]
    dataHoraCancelamento: _timestamp_pb2.Timestamp
    motivoCancelamento: str
    transactionNumber: str
    transactionId: str
    origin: Pagamento.paymentOrigin
    descontoValor: float
    encargos_valor: float
    counted: bool
    def __init__(self, id: _Optional[str] = ..., createdAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updatedAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., userId: _Optional[str] = ..., userName: _Optional[str] = ..., situacao: _Optional[str] = ..., userUpdateId: _Optional[str] = ..., userUpdateNome: _Optional[str] = ..., formaPagamentoId: _Optional[str] = ..., formaPagamentoNome: _Optional[str] = ..., pagamentoOnlineId: _Optional[str] = ..., tipoPagamento: _Optional[str] = ..., usarCarteiraCashback: _Optional[bool] = ..., avista: _Optional[bool] = ..., valorPago: _Optional[float] = ..., valorLiquido: _Optional[float] = ..., cartaCreditoId: _Optional[str] = ..., cartaoComprovante: _Optional[str] = ..., cartaoCodigoAutorizacao: _Optional[str] = ..., cartaoRedeAdquirente: _Optional[str] = ..., cartaoRedeAdquirenteCnpj: _Optional[str] = ..., cartaoNomeCartaoAdministradora: _Optional[str] = ..., moedaTipoRecebimento: _Optional[str] = ..., moedaCotacao: _Optional[float] = ..., valorTipoMoeda: _Optional[float] = ..., adquirenteValorReceber: _Optional[float] = ..., adquirenteTaxaValor: _Optional[float] = ..., adquirenteTaxaPercentual: _Optional[float] = ..., adquirenteTaxaFixaValor: _Optional[float] = ..., caixaNome: _Optional[str] = ..., caixaId: _Optional[str] = ..., numeroParcelas: _Optional[int] = ..., parcelas: _Optional[_Iterable[_Union[Parcelas, _Mapping]]] = ..., dataHoraCancelamento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., motivoCancelamento: _Optional[str] = ..., transactionNumber: _Optional[str] = ..., transactionId: _Optional[str] = ..., origin: _Optional[_Union[Pagamento.paymentOrigin, str]] = ..., descontoValor: _Optional[float] = ..., encargos_valor: _Optional[float] = ..., counted: _Optional[bool] = ...) -> None: ...

class Parcelas(_message.Message):
    __slots__ = ("id", "parcela", "valor", "valorTipoMoeda", "taxaAdm", "taxaAdmValor", "taxaValorFixo", "taxaAntecipacao", "taxaAntecipacaoValor", "adquirenteValorReceber", "vencimento", "pedidoPagamento")
    ID_FIELD_NUMBER: _ClassVar[int]
    PARCELA_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    VALORTIPOMOEDA_FIELD_NUMBER: _ClassVar[int]
    TAXAADM_FIELD_NUMBER: _ClassVar[int]
    TAXAADMVALOR_FIELD_NUMBER: _ClassVar[int]
    TAXAVALORFIXO_FIELD_NUMBER: _ClassVar[int]
    TAXAANTECIPACAO_FIELD_NUMBER: _ClassVar[int]
    TAXAANTECIPACAOVALOR_FIELD_NUMBER: _ClassVar[int]
    ADQUIRENTEVALORRECEBER_FIELD_NUMBER: _ClassVar[int]
    VENCIMENTO_FIELD_NUMBER: _ClassVar[int]
    PEDIDOPAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    id: str
    parcela: str
    valor: float
    valorTipoMoeda: float
    taxaAdm: float
    taxaAdmValor: float
    taxaValorFixo: float
    taxaAntecipacao: float
    taxaAntecipacaoValor: float
    adquirenteValorReceber: float
    vencimento: _timestamp_pb2.Timestamp
    pedidoPagamento: Pagamento
    def __init__(self, id: _Optional[str] = ..., parcela: _Optional[str] = ..., valor: _Optional[float] = ..., valorTipoMoeda: _Optional[float] = ..., taxaAdm: _Optional[float] = ..., taxaAdmValor: _Optional[float] = ..., taxaValorFixo: _Optional[float] = ..., taxaAntecipacao: _Optional[float] = ..., taxaAntecipacaoValor: _Optional[float] = ..., adquirenteValorReceber: _Optional[float] = ..., vencimento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., pedidoPagamento: _Optional[_Union[Pagamento, _Mapping]] = ...) -> None: ...

class Pessoa(_message.Message):
    __slots__ = ("id", "revenda", "cpfCnpj", "ie", "nome", "nome2", "usuarioId", "usuarioNome", "comissao", "endId", "endNome", "endCep", "endEndereco", "endNumero", "endBairro", "endCidade", "endCidadeCodigo", "endUf", "endComplemento", "telefone", "email", "dataNascimento", "genero", "desconto_maximo", "inscricao_municipal", "avulso", "rg", "sale_invoice")
    ID_FIELD_NUMBER: _ClassVar[int]
    REVENDA_FIELD_NUMBER: _ClassVar[int]
    CPFCNPJ_FIELD_NUMBER: _ClassVar[int]
    IE_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    NOME2_FIELD_NUMBER: _ClassVar[int]
    USUARIOID_FIELD_NUMBER: _ClassVar[int]
    USUARIONOME_FIELD_NUMBER: _ClassVar[int]
    COMISSAO_FIELD_NUMBER: _ClassVar[int]
    ENDID_FIELD_NUMBER: _ClassVar[int]
    ENDNOME_FIELD_NUMBER: _ClassVar[int]
    ENDCEP_FIELD_NUMBER: _ClassVar[int]
    ENDENDERECO_FIELD_NUMBER: _ClassVar[int]
    ENDNUMERO_FIELD_NUMBER: _ClassVar[int]
    ENDBAIRRO_FIELD_NUMBER: _ClassVar[int]
    ENDCIDADE_FIELD_NUMBER: _ClassVar[int]
    ENDCIDADECODIGO_FIELD_NUMBER: _ClassVar[int]
    ENDUF_FIELD_NUMBER: _ClassVar[int]
    ENDCOMPLEMENTO_FIELD_NUMBER: _ClassVar[int]
    TELEFONE_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    DATANASCIMENTO_FIELD_NUMBER: _ClassVar[int]
    GENERO_FIELD_NUMBER: _ClassVar[int]
    DESCONTO_MAXIMO_FIELD_NUMBER: _ClassVar[int]
    INSCRICAO_MUNICIPAL_FIELD_NUMBER: _ClassVar[int]
    AVULSO_FIELD_NUMBER: _ClassVar[int]
    RG_FIELD_NUMBER: _ClassVar[int]
    SALE_INVOICE_FIELD_NUMBER: _ClassVar[int]
    id: str
    revenda: bool
    cpfCnpj: str
    ie: str
    nome: str
    nome2: str
    usuarioId: str
    usuarioNome: str
    comissao: float
    endId: str
    endNome: str
    endCep: str
    endEndereco: str
    endNumero: str
    endBairro: str
    endCidade: str
    endCidadeCodigo: str
    endUf: str
    endComplemento: str
    telefone: str
    email: str
    dataNascimento: str
    genero: str
    desconto_maximo: float
    inscricao_municipal: str
    avulso: bool
    rg: str
    sale_invoice: str
    def __init__(self, id: _Optional[str] = ..., revenda: _Optional[bool] = ..., cpfCnpj: _Optional[str] = ..., ie: _Optional[str] = ..., nome: _Optional[str] = ..., nome2: _Optional[str] = ..., usuarioId: _Optional[str] = ..., usuarioNome: _Optional[str] = ..., comissao: _Optional[float] = ..., endId: _Optional[str] = ..., endNome: _Optional[str] = ..., endCep: _Optional[str] = ..., endEndereco: _Optional[str] = ..., endNumero: _Optional[str] = ..., endBairro: _Optional[str] = ..., endCidade: _Optional[str] = ..., endCidadeCodigo: _Optional[str] = ..., endUf: _Optional[str] = ..., endComplemento: _Optional[str] = ..., telefone: _Optional[str] = ..., email: _Optional[str] = ..., dataNascimento: _Optional[str] = ..., genero: _Optional[str] = ..., desconto_maximo: _Optional[float] = ..., inscricao_municipal: _Optional[str] = ..., avulso: _Optional[bool] = ..., rg: _Optional[str] = ..., sale_invoice: _Optional[str] = ...) -> None: ...

class Dfe(_message.Message):
    __slots__ = ("nfe", "nfce", "nfse", "emissao_automatica")
    NFE_FIELD_NUMBER: _ClassVar[int]
    NFCE_FIELD_NUMBER: _ClassVar[int]
    NFSE_FIELD_NUMBER: _ClassVar[int]
    EMISSAO_AUTOMATICA_FIELD_NUMBER: _ClassVar[int]
    nfe: Nfe
    nfce: Nfce
    nfse: Nfse
    emissao_automatica: EmissaoAutomatica
    def __init__(self, nfe: _Optional[_Union[Nfe, _Mapping]] = ..., nfce: _Optional[_Union[Nfce, _Mapping]] = ..., nfse: _Optional[_Union[Nfse, _Mapping]] = ..., emissao_automatica: _Optional[_Union[EmissaoAutomatica, _Mapping]] = ...) -> None: ...

class EmissaoAutomatica(_message.Message):
    __slots__ = ("momento", "dias_antes", "dia_do_mes")
    MOMENTO_FIELD_NUMBER: _ClassVar[int]
    DIAS_ANTES_FIELD_NUMBER: _ClassVar[int]
    DIA_DO_MES_FIELD_NUMBER: _ClassVar[int]
    momento: MomentoEmissao
    dias_antes: int
    dia_do_mes: int
    def __init__(self, momento: _Optional[_Union[MomentoEmissao, str]] = ..., dias_antes: _Optional[int] = ..., dia_do_mes: _Optional[int] = ...) -> None: ...

class Nfe(_message.Message):
    __slots__ = ("id", "tipo", "situacao", "chave", "url_danfe", "serie", "numero", "forma_emissao", "dataHoraEmissao", "nfe_auto_emite")
    ID_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    CHAVE_FIELD_NUMBER: _ClassVar[int]
    URL_DANFE_FIELD_NUMBER: _ClassVar[int]
    SERIE_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    FORMA_EMISSAO_FIELD_NUMBER: _ClassVar[int]
    DATAHORAEMISSAO_FIELD_NUMBER: _ClassVar[int]
    NFE_AUTO_EMITE_FIELD_NUMBER: _ClassVar[int]
    id: str
    tipo: str
    situacao: str
    chave: str
    url_danfe: str
    serie: int
    numero: int
    forma_emissao: str
    dataHoraEmissao: _timestamp_pb2.Timestamp
    nfe_auto_emite: bool
    def __init__(self, id: _Optional[str] = ..., tipo: _Optional[str] = ..., situacao: _Optional[str] = ..., chave: _Optional[str] = ..., url_danfe: _Optional[str] = ..., serie: _Optional[int] = ..., numero: _Optional[int] = ..., forma_emissao: _Optional[str] = ..., dataHoraEmissao: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., nfe_auto_emite: _Optional[bool] = ...) -> None: ...

class Nfce(_message.Message):
    __slots__ = ("nfce_numero", "nfce_url_danfe", "nfce_url_xml", "nfce_serie", "nfce_chave", "nfce_id", "nfce_situacao", "nfce_forma_emissao")
    NFCE_NUMERO_FIELD_NUMBER: _ClassVar[int]
    NFCE_URL_DANFE_FIELD_NUMBER: _ClassVar[int]
    NFCE_URL_XML_FIELD_NUMBER: _ClassVar[int]
    NFCE_SERIE_FIELD_NUMBER: _ClassVar[int]
    NFCE_CHAVE_FIELD_NUMBER: _ClassVar[int]
    NFCE_ID_FIELD_NUMBER: _ClassVar[int]
    NFCE_SITUACAO_FIELD_NUMBER: _ClassVar[int]
    NFCE_FORMA_EMISSAO_FIELD_NUMBER: _ClassVar[int]
    nfce_numero: int
    nfce_url_danfe: str
    nfce_url_xml: str
    nfce_serie: int
    nfce_chave: str
    nfce_id: str
    nfce_situacao: str
    nfce_forma_emissao: str
    def __init__(self, nfce_numero: _Optional[int] = ..., nfce_url_danfe: _Optional[str] = ..., nfce_url_xml: _Optional[str] = ..., nfce_serie: _Optional[int] = ..., nfce_chave: _Optional[str] = ..., nfce_id: _Optional[str] = ..., nfce_situacao: _Optional[str] = ..., nfce_forma_emissao: _Optional[str] = ...) -> None: ...

class Nfse(_message.Message):
    __slots__ = ("id", "situacao", "numero", "chave", "codigo_verificacao", "url_danfse", "nfse_auto_emite")
    ID_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    CHAVE_FIELD_NUMBER: _ClassVar[int]
    CODIGO_VERIFICACAO_FIELD_NUMBER: _ClassVar[int]
    URL_DANFSE_FIELD_NUMBER: _ClassVar[int]
    NFSE_AUTO_EMITE_FIELD_NUMBER: _ClassVar[int]
    id: str
    situacao: str
    numero: str
    chave: str
    codigo_verificacao: str
    url_danfse: str
    nfse_auto_emite: bool
    def __init__(self, id: _Optional[str] = ..., situacao: _Optional[str] = ..., numero: _Optional[str] = ..., chave: _Optional[str] = ..., codigo_verificacao: _Optional[str] = ..., url_danfse: _Optional[str] = ..., nfse_auto_emite: _Optional[bool] = ...) -> None: ...

class LicenciamentoModel(_message.Message):
    __slots__ = ("tipoContrato", "numeroSerie", "codigoAutorizacao", "motivoBloqueio", "ultimoAcesso")
    class UltimoAcesso(_message.Message):
        __slots__ = ("lastDate", "userName")
        LASTDATE_FIELD_NUMBER: _ClassVar[int]
        USERNAME_FIELD_NUMBER: _ClassVar[int]
        lastDate: _timestamp_pb2.Timestamp
        userName: str
        def __init__(self, lastDate: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., userName: _Optional[str] = ...) -> None: ...
    TIPOCONTRATO_FIELD_NUMBER: _ClassVar[int]
    NUMEROSERIE_FIELD_NUMBER: _ClassVar[int]
    CODIGOAUTORIZACAO_FIELD_NUMBER: _ClassVar[int]
    MOTIVOBLOQUEIO_FIELD_NUMBER: _ClassVar[int]
    ULTIMOACESSO_FIELD_NUMBER: _ClassVar[int]
    tipoContrato: str
    numeroSerie: str
    codigoAutorizacao: str
    motivoBloqueio: str
    ultimoAcesso: LicenciamentoModel.UltimoAcesso
    def __init__(self, tipoContrato: _Optional[str] = ..., numeroSerie: _Optional[str] = ..., codigoAutorizacao: _Optional[str] = ..., motivoBloqueio: _Optional[str] = ..., ultimoAcesso: _Optional[_Union[LicenciamentoModel.UltimoAcesso, _Mapping]] = ...) -> None: ...

class PedidoVinculado(_message.Message):
    __slots__ = ("id", "pedidoId", "numero", "total", "tipo", "clienteNome", "clienteCpfCnpj", "origemNumero", "data")
    ID_FIELD_NUMBER: _ClassVar[int]
    PEDIDOID_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    CLIENTENOME_FIELD_NUMBER: _ClassVar[int]
    CLIENTECPFCNPJ_FIELD_NUMBER: _ClassVar[int]
    ORIGEMNUMERO_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    id: str
    pedidoId: str
    numero: int
    total: float
    tipo: str
    clienteNome: str
    clienteCpfCnpj: str
    origemNumero: str
    data: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., pedidoId: _Optional[str] = ..., numero: _Optional[int] = ..., total: _Optional[float] = ..., tipo: _Optional[str] = ..., clienteNome: _Optional[str] = ..., clienteCpfCnpj: _Optional[str] = ..., origemNumero: _Optional[str] = ..., data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class DescontoAplicadosModel(_message.Message):
    __slots__ = ("id", "createdAt", "updatedAt", "userId", "userName", "descontoId", "descontoNome", "valor", "itens")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATEDAT_FIELD_NUMBER: _ClassVar[int]
    UPDATEDAT_FIELD_NUMBER: _ClassVar[int]
    USERID_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    DESCONTOID_FIELD_NUMBER: _ClassVar[int]
    DESCONTONOME_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    ITENS_FIELD_NUMBER: _ClassVar[int]
    id: str
    createdAt: _timestamp_pb2.Timestamp
    updatedAt: _timestamp_pb2.Timestamp
    userId: str
    userName: str
    descontoId: str
    descontoNome: str
    valor: float
    itens: _containers.RepeatedCompositeFieldContainer[DescontoItemAplicado]
    def __init__(self, id: _Optional[str] = ..., createdAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updatedAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., userId: _Optional[str] = ..., userName: _Optional[str] = ..., descontoId: _Optional[str] = ..., descontoNome: _Optional[str] = ..., valor: _Optional[float] = ..., itens: _Optional[_Iterable[_Union[DescontoItemAplicado, _Mapping]]] = ...) -> None: ...

class CupomAplicadoModel(_message.Message):
    __slots__ = ("cupomId", "codigo", "valor", "cumulativo", "aplicadoEm", "itens")
    CUPOMID_FIELD_NUMBER: _ClassVar[int]
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    CUMULATIVO_FIELD_NUMBER: _ClassVar[int]
    APLICADOEM_FIELD_NUMBER: _ClassVar[int]
    ITENS_FIELD_NUMBER: _ClassVar[int]
    cupomId: str
    codigo: str
    valor: float
    cumulativo: bool
    aplicadoEm: _timestamp_pb2.Timestamp
    itens: _containers.RepeatedCompositeFieldContainer[DescontoItemAplicado]
    def __init__(self, cupomId: _Optional[str] = ..., codigo: _Optional[str] = ..., valor: _Optional[float] = ..., cumulativo: _Optional[bool] = ..., aplicadoEm: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., itens: _Optional[_Iterable[_Union[DescontoItemAplicado, _Mapping]]] = ...) -> None: ...

class DescontoItemAplicado(_message.Message):
    __slots__ = ("itemId", "servico", "valor")
    ITEMID_FIELD_NUMBER: _ClassVar[int]
    SERVICO_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    itemId: str
    servico: bool
    valor: float
    def __init__(self, itemId: _Optional[str] = ..., servico: _Optional[bool] = ..., valor: _Optional[float] = ...) -> None: ...

class CashbackAplicadosModel(_message.Message):
    __slots__ = ("id", "createdAt", "updatedAt", "userId", "userName", "cashbackId", "cashbackNome", "valor")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATEDAT_FIELD_NUMBER: _ClassVar[int]
    UPDATEDAT_FIELD_NUMBER: _ClassVar[int]
    USERID_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    CASHBACKID_FIELD_NUMBER: _ClassVar[int]
    CASHBACKNOME_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    id: str
    createdAt: _timestamp_pb2.Timestamp
    updatedAt: _timestamp_pb2.Timestamp
    userId: str
    userName: str
    cashbackId: str
    cashbackNome: str
    valor: float
    def __init__(self, id: _Optional[str] = ..., createdAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updatedAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., userId: _Optional[str] = ..., userName: _Optional[str] = ..., cashbackId: _Optional[str] = ..., cashbackNome: _Optional[str] = ..., valor: _Optional[float] = ...) -> None: ...

class Partnership(_message.Message):
    __slots__ = ("partnership_id", "partnership_name", "titular_id", "titular_name", "dependent_id", "dependent_name", "professional_id", "professional_name", "requesting_professional_id", "requesting_professional_name")
    PARTNERSHIP_ID_FIELD_NUMBER: _ClassVar[int]
    PARTNERSHIP_NAME_FIELD_NUMBER: _ClassVar[int]
    TITULAR_ID_FIELD_NUMBER: _ClassVar[int]
    TITULAR_NAME_FIELD_NUMBER: _ClassVar[int]
    DEPENDENT_ID_FIELD_NUMBER: _ClassVar[int]
    DEPENDENT_NAME_FIELD_NUMBER: _ClassVar[int]
    PROFESSIONAL_ID_FIELD_NUMBER: _ClassVar[int]
    PROFESSIONAL_NAME_FIELD_NUMBER: _ClassVar[int]
    REQUESTING_PROFESSIONAL_ID_FIELD_NUMBER: _ClassVar[int]
    REQUESTING_PROFESSIONAL_NAME_FIELD_NUMBER: _ClassVar[int]
    partnership_id: str
    partnership_name: str
    titular_id: str
    titular_name: str
    dependent_id: str
    dependent_name: str
    professional_id: str
    professional_name: str
    requesting_professional_id: str
    requesting_professional_name: str
    def __init__(self, partnership_id: _Optional[str] = ..., partnership_name: _Optional[str] = ..., titular_id: _Optional[str] = ..., titular_name: _Optional[str] = ..., dependent_id: _Optional[str] = ..., dependent_name: _Optional[str] = ..., professional_id: _Optional[str] = ..., professional_name: _Optional[str] = ..., requesting_professional_id: _Optional[str] = ..., requesting_professional_name: _Optional[str] = ...) -> None: ...

class ConfirmationOrderReceipt(_message.Message):
    __slots__ = ("date_time", "user_id", "user_name", "url")
    DATE_TIME_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    date_time: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    url: str
    def __init__(self, date_time: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., url: _Optional[str] = ...) -> None: ...

class CuponsSorteio(_message.Message):
    __slots__ = ("id", "cupomId")
    ID_FIELD_NUMBER: _ClassVar[int]
    CUPOMID_FIELD_NUMBER: _ClassVar[int]
    id: str
    cupomId: str
    def __init__(self, id: _Optional[str] = ..., cupomId: _Optional[str] = ...) -> None: ...

class DfeDanfeRequest(_message.Message):
    __slots__ = ("id", "tipo", "format")
    ID_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    id: str
    tipo: str
    format: DanfeFormat
    def __init__(self, id: _Optional[str] = ..., tipo: _Optional[str] = ..., format: _Optional[_Union[DanfeFormat, str]] = ...) -> None: ...

class DfeDanfeResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _report_pb2.Response
    def __init__(self, response: _Optional[_Union[_report_pb2.Response, _Mapping]] = ...) -> None: ...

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
    __slots__ = ("pedido", "avisos")
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    AVISOS_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    avisos: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ..., avisos: _Optional[_Iterable[str]] = ...) -> None: ...

class ImportRequest(_message.Message):
    __slots__ = ("data", "file_name", "orders", "validate_only", "import_pedido", "update_if_exists", "import_cliente", "import_vendedor", "import_produto", "import_servico", "import_formas_pagamento", "import_conta", "mapping_id", "overwrite_existing_fields", "baixa_estoque", "lanca_caixa")
    DATA_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    ORDERS_FIELD_NUMBER: _ClassVar[int]
    VALIDATE_ONLY_FIELD_NUMBER: _ClassVar[int]
    IMPORT_PEDIDO_FIELD_NUMBER: _ClassVar[int]
    UPDATE_IF_EXISTS_FIELD_NUMBER: _ClassVar[int]
    IMPORT_CLIENTE_FIELD_NUMBER: _ClassVar[int]
    IMPORT_VENDEDOR_FIELD_NUMBER: _ClassVar[int]
    IMPORT_PRODUTO_FIELD_NUMBER: _ClassVar[int]
    IMPORT_SERVICO_FIELD_NUMBER: _ClassVar[int]
    IMPORT_FORMAS_PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    IMPORT_CONTA_FIELD_NUMBER: _ClassVar[int]
    MAPPING_ID_FIELD_NUMBER: _ClassVar[int]
    OVERWRITE_EXISTING_FIELDS_FIELD_NUMBER: _ClassVar[int]
    BAIXA_ESTOQUE_FIELD_NUMBER: _ClassVar[int]
    LANCA_CAIXA_FIELD_NUMBER: _ClassVar[int]
    data: str
    file_name: str
    orders: _containers.RepeatedCompositeFieldContainer[Pedido]
    validate_only: bool
    import_pedido: bool
    update_if_exists: bool
    import_cliente: bool
    import_vendedor: bool
    import_produto: bool
    import_servico: bool
    import_formas_pagamento: bool
    import_conta: bool
    mapping_id: str
    overwrite_existing_fields: bool
    baixa_estoque: bool
    lanca_caixa: bool
    def __init__(self, data: _Optional[str] = ..., file_name: _Optional[str] = ..., orders: _Optional[_Iterable[_Union[Pedido, _Mapping]]] = ..., validate_only: _Optional[bool] = ..., import_pedido: _Optional[bool] = ..., update_if_exists: _Optional[bool] = ..., import_cliente: _Optional[bool] = ..., import_vendedor: _Optional[bool] = ..., import_produto: _Optional[bool] = ..., import_servico: _Optional[bool] = ..., import_formas_pagamento: _Optional[bool] = ..., import_conta: _Optional[bool] = ..., mapping_id: _Optional[str] = ..., overwrite_existing_fields: _Optional[bool] = ..., baixa_estoque: _Optional[bool] = ..., lanca_caixa: _Optional[bool] = ...) -> None: ...

class ImportResponse(_message.Message):
    __slots__ = ("report",)
    REPORT_FIELD_NUMBER: _ClassVar[int]
    report: _imports_pb2.ImportResponse
    def __init__(self, report: _Optional[_Union[_imports_pb2.ImportResponse, _Mapping]] = ...) -> None: ...

class SendPaymentLinkRequest(_message.Message):
    __slots__ = ("ids", "pedidos", "email", "channel", "email_integration_id", "billing_plan_id", "billing_plan_name", "whatsapp_integration_id", "whatsapp_template_name", "whatsapp_template_language", "message_template_id", "sms_integration_id")
    IDS_FIELD_NUMBER: _ClassVar[int]
    PEDIDOS_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    EMAIL_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    BILLING_PLAN_ID_FIELD_NUMBER: _ClassVar[int]
    BILLING_PLAN_NAME_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_TEMPLATE_NAME_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_TEMPLATE_LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TEMPLATE_ID_FIELD_NUMBER: _ClassVar[int]
    SMS_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    pedidos: _containers.RepeatedCompositeFieldContainer[Pedido]
    email: str
    channel: str
    email_integration_id: str
    billing_plan_id: str
    billing_plan_name: str
    whatsapp_integration_id: str
    whatsapp_template_name: str
    whatsapp_template_language: str
    message_template_id: str
    sms_integration_id: str
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., pedidos: _Optional[_Iterable[_Union[Pedido, _Mapping]]] = ..., email: _Optional[str] = ..., channel: _Optional[str] = ..., email_integration_id: _Optional[str] = ..., billing_plan_id: _Optional[str] = ..., billing_plan_name: _Optional[str] = ..., whatsapp_integration_id: _Optional[str] = ..., whatsapp_template_name: _Optional[str] = ..., whatsapp_template_language: _Optional[str] = ..., message_template_id: _Optional[str] = ..., sms_integration_id: _Optional[str] = ...) -> None: ...

class SimulaClienteSemComprarRequest(_message.Message):
    __slots__ = ("inactivity_rule",)
    INACTIVITY_RULE_FIELD_NUMBER: _ClassVar[int]
    inactivity_rule: _inactivityrule_pb2.InactivityRule
    def __init__(self, inactivity_rule: _Optional[_Union[_inactivityrule_pb2.InactivityRule, _Mapping]] = ...) -> None: ...

class SimulaClienteSemComprarResponse(_message.Message):
    __slots__ = ("total", "clientes")
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    CLIENTES_FIELD_NUMBER: _ClassVar[int]
    total: int
    clientes: _containers.RepeatedCompositeFieldContainer[SimulaClienteSemComprarItem]
    def __init__(self, total: _Optional[int] = ..., clientes: _Optional[_Iterable[_Union[SimulaClienteSemComprarItem, _Mapping]]] = ...) -> None: ...

class SimulaClienteSemComprarItem(_message.Message):
    __slots__ = ("pessoa_id", "nome", "pedido_id", "tipo", "numero", "ultima_venda", "dias_sem_comprar")
    PESSOA_ID_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_ID_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    ULTIMA_VENDA_FIELD_NUMBER: _ClassVar[int]
    DIAS_SEM_COMPRAR_FIELD_NUMBER: _ClassVar[int]
    pessoa_id: str
    nome: str
    pedido_id: str
    tipo: str
    numero: int
    ultima_venda: _timestamp_pb2.Timestamp
    dias_sem_comprar: int
    def __init__(self, pessoa_id: _Optional[str] = ..., nome: _Optional[str] = ..., pedido_id: _Optional[str] = ..., tipo: _Optional[str] = ..., numero: _Optional[int] = ..., ultima_venda: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., dias_sem_comprar: _Optional[int] = ...) -> None: ...

class SimulaCobrancaRequest(_message.Message):
    __slots__ = ("billing_plan", "data", "proxima")
    BILLING_PLAN_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    PROXIMA_FIELD_NUMBER: _ClassVar[int]
    billing_plan: _billingplan_pb2.BillingPlan
    data: _timestamp_pb2.Timestamp
    proxima: bool
    def __init__(self, billing_plan: _Optional[_Union[_billingplan_pb2.BillingPlan, _Mapping]] = ..., data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., proxima: _Optional[bool] = ...) -> None: ...

class SimulaCobrancaResponse(_message.Message):
    __slots__ = ("itens", "valor_total", "com_outro_plano", "sem_envio", "data")
    ITENS_FIELD_NUMBER: _ClassVar[int]
    VALOR_TOTAL_FIELD_NUMBER: _ClassVar[int]
    COM_OUTRO_PLANO_FIELD_NUMBER: _ClassVar[int]
    SEM_ENVIO_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    itens: _containers.RepeatedCompositeFieldContainer[SimulaCobrancaItem]
    valor_total: float
    com_outro_plano: int
    sem_envio: str
    data: _timestamp_pb2.Timestamp
    def __init__(self, itens: _Optional[_Iterable[_Union[SimulaCobrancaItem, _Mapping]]] = ..., valor_total: _Optional[float] = ..., com_outro_plano: _Optional[int] = ..., sem_envio: _Optional[str] = ..., data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class SimulaCobrancaItem(_message.Message):
    __slots__ = ("documento_id", "tipo", "numero", "destinatario", "referencia", "valor", "envio", "destinatario_fantasia", "destinatario_documento", "emails", "telefones")
    DOCUMENTO_ID_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    DESTINATARIO_FIELD_NUMBER: _ClassVar[int]
    REFERENCIA_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    ENVIO_FIELD_NUMBER: _ClassVar[int]
    DESTINATARIO_FANTASIA_FIELD_NUMBER: _ClassVar[int]
    DESTINATARIO_DOCUMENTO_FIELD_NUMBER: _ClassVar[int]
    EMAILS_FIELD_NUMBER: _ClassVar[int]
    TELEFONES_FIELD_NUMBER: _ClassVar[int]
    documento_id: str
    tipo: str
    numero: int
    destinatario: str
    referencia: _timestamp_pb2.Timestamp
    valor: float
    envio: int
    destinatario_fantasia: str
    destinatario_documento: str
    emails: _containers.RepeatedScalarFieldContainer[str]
    telefones: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, documento_id: _Optional[str] = ..., tipo: _Optional[str] = ..., numero: _Optional[int] = ..., destinatario: _Optional[str] = ..., referencia: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., valor: _Optional[float] = ..., envio: _Optional[int] = ..., destinatario_fantasia: _Optional[str] = ..., destinatario_documento: _Optional[str] = ..., emails: _Optional[_Iterable[str]] = ..., telefones: _Optional[_Iterable[str]] = ...) -> None: ...

class SendPaymentLinkResponse(_message.Message):
    __slots__ = ("pedidos", "whatsapp_web")
    PEDIDOS_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_WEB_FIELD_NUMBER: _ClassVar[int]
    pedidos: _containers.RepeatedCompositeFieldContainer[Pedido]
    whatsapp_web: _containers.RepeatedCompositeFieldContainer[WhatsappWebEnvio]
    def __init__(self, pedidos: _Optional[_Iterable[_Union[Pedido, _Mapping]]] = ..., whatsapp_web: _Optional[_Iterable[_Union[WhatsappWebEnvio, _Mapping]]] = ...) -> None: ...

class GenerateBoletosRequest(_message.Message):
    __slots__ = ("ids", "payment_method_id")
    IDS_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_METHOD_ID_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    payment_method_id: str
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., payment_method_id: _Optional[str] = ...) -> None: ...

class GenerateBoletosResponse(_message.Message):
    __slots__ = ("boletos",)
    BOLETOS_FIELD_NUMBER: _ClassVar[int]
    boletos: _containers.RepeatedCompositeFieldContainer[GeneratedBoleto]
    def __init__(self, boletos: _Optional[_Iterable[_Union[GeneratedBoleto, _Mapping]]] = ...) -> None: ...

class GeneratedBoleto(_message.Message):
    __slots__ = ("id", "number", "url", "error")
    ID_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    id: str
    number: int
    url: str
    error: str
    def __init__(self, id: _Optional[str] = ..., number: _Optional[int] = ..., url: _Optional[str] = ..., error: _Optional[str] = ...) -> None: ...

class WhatsappWebEnvio(_message.Message):
    __slots__ = ("numero", "mensagem")
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    MENSAGEM_FIELD_NUMBER: _ClassVar[int]
    numero: str
    mensagem: str
    def __init__(self, numero: _Optional[str] = ..., mensagem: _Optional[str] = ...) -> None: ...

class MesclaPedidosRequest(_message.Message):
    __slots__ = ("tipo", "ids", "pessoaId", "vendedorId")
    TIPO_FIELD_NUMBER: _ClassVar[int]
    IDS_FIELD_NUMBER: _ClassVar[int]
    PESSOAID_FIELD_NUMBER: _ClassVar[int]
    VENDEDORID_FIELD_NUMBER: _ClassVar[int]
    tipo: str
    ids: _containers.RepeatedScalarFieldContainer[str]
    pessoaId: str
    vendedorId: str
    def __init__(self, tipo: _Optional[str] = ..., ids: _Optional[_Iterable[str]] = ..., pessoaId: _Optional[str] = ..., vendedorId: _Optional[str] = ...) -> None: ...

class MesclaPedidosResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class AddPedidoVinculadoRequest(_message.Message):
    __slots__ = ("id", "pedido_vinculado")
    ID_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_VINCULADO_FIELD_NUMBER: _ClassVar[int]
    id: str
    pedido_vinculado: PedidoVinculado
    def __init__(self, id: _Optional[str] = ..., pedido_vinculado: _Optional[_Union[PedidoVinculado, _Mapping]] = ...) -> None: ...

class AddPedidoVinculadoResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class DeletePedidoVinculadoRequest(_message.Message):
    __slots__ = ("id", "pedidoVinculadoId")
    ID_FIELD_NUMBER: _ClassVar[int]
    PEDIDOVINCULADOID_FIELD_NUMBER: _ClassVar[int]
    id: str
    pedidoVinculadoId: str
    def __init__(self, id: _Optional[str] = ..., pedidoVinculadoId: _Optional[str] = ...) -> None: ...

class DeletePedidoVinculadoResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class EnviaNFeRequest(_message.Message):
    __slots__ = ("ids", "tipo", "pessoaId", "apenas_gerar", "items", "origin_id", "carrier_person_id")
    IDS_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    PESSOAID_FIELD_NUMBER: _ClassVar[int]
    APENAS_GERAR_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_ID_FIELD_NUMBER: _ClassVar[int]
    CARRIER_PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    tipo: str
    pessoaId: str
    apenas_gerar: bool
    items: _containers.RepeatedCompositeFieldContainer[EnviaNFeItem]
    origin_id: str
    carrier_person_id: str
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., tipo: _Optional[str] = ..., pessoaId: _Optional[str] = ..., apenas_gerar: _Optional[bool] = ..., items: _Optional[_Iterable[_Union[EnviaNFeItem, _Mapping]]] = ..., origin_id: _Optional[str] = ..., carrier_person_id: _Optional[str] = ...) -> None: ...

class EnviaNFeItem(_message.Message):
    __slots__ = ("pedido_id", "item_id", "quantity")
    PEDIDO_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    pedido_id: str
    item_id: str
    quantity: float
    def __init__(self, pedido_id: _Optional[str] = ..., item_id: _Optional[str] = ..., quantity: _Optional[float] = ...) -> None: ...

class EnviaNFeResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class SincronizaNFeRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class SincronizaNFeResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class SincronizaPessoaRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class SincronizaPessoaResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class VinculoNfManualRequest(_message.Message):
    __slots__ = ("id", "nfeId", "nfeTipo")
    ID_FIELD_NUMBER: _ClassVar[int]
    NFEID_FIELD_NUMBER: _ClassVar[int]
    NFETIPO_FIELD_NUMBER: _ClassVar[int]
    id: str
    nfeId: str
    nfeTipo: str
    def __init__(self, id: _Optional[str] = ..., nfeId: _Optional[str] = ..., nfeTipo: _Optional[str] = ...) -> None: ...

class VinculoNfManualResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class PrintPedidoRequest(_message.Message):
    __slots__ = ("ids", "modelo", "mostra_composicao", "mostra_medidas", "incluir_imagens")
    IDS_FIELD_NUMBER: _ClassVar[int]
    MODELO_FIELD_NUMBER: _ClassVar[int]
    MOSTRA_COMPOSICAO_FIELD_NUMBER: _ClassVar[int]
    MOSTRA_MEDIDAS_FIELD_NUMBER: _ClassVar[int]
    INCLUIR_IMAGENS_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    modelo: str
    mostra_composicao: bool
    mostra_medidas: bool
    incluir_imagens: bool
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., modelo: _Optional[str] = ..., mostra_composicao: _Optional[bool] = ..., mostra_medidas: _Optional[bool] = ..., incluir_imagens: _Optional[bool] = ...) -> None: ...

class PrintPedidoResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _report_pb2.Response
    def __init__(self, response: _Optional[_Union[_report_pb2.Response, _Mapping]] = ...) -> None: ...

class CorrecaoMovimentacaoRequest(_message.Message):
    __slots__ = ("ids", "produto_origem_id", "produto_origem_nome", "produto_destino_id", "produto_destino_nome")
    IDS_FIELD_NUMBER: _ClassVar[int]
    PRODUTO_ORIGEM_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUTO_ORIGEM_NOME_FIELD_NUMBER: _ClassVar[int]
    PRODUTO_DESTINO_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUTO_DESTINO_NOME_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    produto_origem_id: str
    produto_origem_nome: str
    produto_destino_id: str
    produto_destino_nome: str
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., produto_origem_id: _Optional[str] = ..., produto_origem_nome: _Optional[str] = ..., produto_destino_id: _Optional[str] = ..., produto_destino_nome: _Optional[str] = ...) -> None: ...

class CorrecaoMovimentacaoResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DeliveryInfo(_message.Message):
    __slots__ = ("delivery_method", "delivery_zone_id", "delivery_zone_name", "shipping_fee", "estimated_days", "estimated_delivery_date", "tracking_code", "tracking_url", "carrier_name", "carrier_service", "delivery_instructions", "status_history", "address", "pickup_location_id", "pickup_location_name", "pickup_scheduled_date", "carrier_person_id", "freight_mode", "vehicle_plate", "vehicle_uf", "vehicle_rntc", "gross_weight", "net_weight")
    DELIVERY_METHOD_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_ZONE_ID_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_ZONE_NAME_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_FEE_FIELD_NUMBER: _ClassVar[int]
    ESTIMATED_DAYS_FIELD_NUMBER: _ClassVar[int]
    ESTIMATED_DELIVERY_DATE_FIELD_NUMBER: _ClassVar[int]
    TRACKING_CODE_FIELD_NUMBER: _ClassVar[int]
    TRACKING_URL_FIELD_NUMBER: _ClassVar[int]
    CARRIER_NAME_FIELD_NUMBER: _ClassVar[int]
    CARRIER_SERVICE_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_INSTRUCTIONS_FIELD_NUMBER: _ClassVar[int]
    STATUS_HISTORY_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    PICKUP_LOCATION_ID_FIELD_NUMBER: _ClassVar[int]
    PICKUP_LOCATION_NAME_FIELD_NUMBER: _ClassVar[int]
    PICKUP_SCHEDULED_DATE_FIELD_NUMBER: _ClassVar[int]
    CARRIER_PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    FREIGHT_MODE_FIELD_NUMBER: _ClassVar[int]
    VEHICLE_PLATE_FIELD_NUMBER: _ClassVar[int]
    VEHICLE_UF_FIELD_NUMBER: _ClassVar[int]
    VEHICLE_RNTC_FIELD_NUMBER: _ClassVar[int]
    GROSS_WEIGHT_FIELD_NUMBER: _ClassVar[int]
    NET_WEIGHT_FIELD_NUMBER: _ClassVar[int]
    delivery_method: DeliveryMethod
    delivery_zone_id: str
    delivery_zone_name: str
    shipping_fee: float
    estimated_days: int
    estimated_delivery_date: _timestamp_pb2.Timestamp
    tracking_code: str
    tracking_url: str
    carrier_name: str
    carrier_service: str
    delivery_instructions: str
    status_history: _containers.RepeatedCompositeFieldContainer[DeliveryStatusHistory]
    address: DeliveryAddress
    pickup_location_id: str
    pickup_location_name: str
    pickup_scheduled_date: _timestamp_pb2.Timestamp
    carrier_person_id: str
    freight_mode: str
    vehicle_plate: str
    vehicle_uf: str
    vehicle_rntc: str
    gross_weight: float
    net_weight: float
    def __init__(self, delivery_method: _Optional[_Union[DeliveryMethod, str]] = ..., delivery_zone_id: _Optional[str] = ..., delivery_zone_name: _Optional[str] = ..., shipping_fee: _Optional[float] = ..., estimated_days: _Optional[int] = ..., estimated_delivery_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., tracking_code: _Optional[str] = ..., tracking_url: _Optional[str] = ..., carrier_name: _Optional[str] = ..., carrier_service: _Optional[str] = ..., delivery_instructions: _Optional[str] = ..., status_history: _Optional[_Iterable[_Union[DeliveryStatusHistory, _Mapping]]] = ..., address: _Optional[_Union[DeliveryAddress, _Mapping]] = ..., pickup_location_id: _Optional[str] = ..., pickup_location_name: _Optional[str] = ..., pickup_scheduled_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., carrier_person_id: _Optional[str] = ..., freight_mode: _Optional[str] = ..., vehicle_plate: _Optional[str] = ..., vehicle_uf: _Optional[str] = ..., vehicle_rntc: _Optional[str] = ..., gross_weight: _Optional[float] = ..., net_weight: _Optional[float] = ...) -> None: ...

class DeliveryStatusHistory(_message.Message):
    __slots__ = ("status", "description", "timestamp", "location")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    status: str
    description: str
    timestamp: _timestamp_pb2.Timestamp
    location: str
    def __init__(self, status: _Optional[str] = ..., description: _Optional[str] = ..., timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., location: _Optional[str] = ...) -> None: ...

class DeliveryAddress(_message.Message):
    __slots__ = ("recipient_name", "cep", "street", "number", "complement", "neighborhood", "city", "city_code", "state", "phone", "reference")
    RECIPIENT_NAME_FIELD_NUMBER: _ClassVar[int]
    CEP_FIELD_NUMBER: _ClassVar[int]
    STREET_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    COMPLEMENT_FIELD_NUMBER: _ClassVar[int]
    NEIGHBORHOOD_FIELD_NUMBER: _ClassVar[int]
    CITY_FIELD_NUMBER: _ClassVar[int]
    CITY_CODE_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    REFERENCE_FIELD_NUMBER: _ClassVar[int]
    recipient_name: str
    cep: str
    street: str
    number: str
    complement: str
    neighborhood: str
    city: str
    city_code: str
    state: str
    phone: str
    reference: str
    def __init__(self, recipient_name: _Optional[str] = ..., cep: _Optional[str] = ..., street: _Optional[str] = ..., number: _Optional[str] = ..., complement: _Optional[str] = ..., neighborhood: _Optional[str] = ..., city: _Optional[str] = ..., city_code: _Optional[str] = ..., state: _Optional[str] = ..., phone: _Optional[str] = ..., reference: _Optional[str] = ...) -> None: ...

class ReorderItemsRequest(_message.Message):
    __slots__ = ("id", "produto_ids", "servico_ids")
    ID_FIELD_NUMBER: _ClassVar[int]
    PRODUTO_IDS_FIELD_NUMBER: _ClassVar[int]
    SERVICO_IDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    produto_ids: _containers.RepeatedScalarFieldContainer[str]
    servico_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., produto_ids: _Optional[_Iterable[str]] = ..., servico_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class ReorderItemsResponse(_message.Message):
    __slots__ = ("pedido",)
    PEDIDO_FIELD_NUMBER: _ClassVar[int]
    pedido: Pedido
    def __init__(self, pedido: _Optional[_Union[Pedido, _Mapping]] = ...) -> None: ...

class DashboardGrupoRequest(_message.Message):
    __slots__ = ("mes", "start_date", "end_date")
    MES_FIELD_NUMBER: _ClassVar[int]
    START_DATE_FIELD_NUMBER: _ClassVar[int]
    END_DATE_FIELD_NUMBER: _ClassVar[int]
    mes: str
    start_date: str
    end_date: str
    def __init__(self, mes: _Optional[str] = ..., start_date: _Optional[str] = ..., end_date: _Optional[str] = ...) -> None: ...

class ResumoVendasEmpresa(_message.Message):
    __slots__ = ("org_id", "org_nome", "faturado", "pedidos_faturados", "pendente", "pedidos_pendentes", "cancelado", "ticket_medio")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    ORG_NOME_FIELD_NUMBER: _ClassVar[int]
    FATURADO_FIELD_NUMBER: _ClassVar[int]
    PEDIDOS_FATURADOS_FIELD_NUMBER: _ClassVar[int]
    PENDENTE_FIELD_NUMBER: _ClassVar[int]
    PEDIDOS_PENDENTES_FIELD_NUMBER: _ClassVar[int]
    CANCELADO_FIELD_NUMBER: _ClassVar[int]
    TICKET_MEDIO_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    org_nome: str
    faturado: float
    pedidos_faturados: int
    pendente: float
    pedidos_pendentes: int
    cancelado: float
    ticket_medio: float
    def __init__(self, org_id: _Optional[str] = ..., org_nome: _Optional[str] = ..., faturado: _Optional[float] = ..., pedidos_faturados: _Optional[int] = ..., pendente: _Optional[float] = ..., pedidos_pendentes: _Optional[int] = ..., cancelado: _Optional[float] = ..., ticket_medio: _Optional[float] = ...) -> None: ...

class DashboardGrupoResponse(_message.Message):
    __slots__ = ("mes", "empresas", "total")
    MES_FIELD_NUMBER: _ClassVar[int]
    EMPRESAS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    mes: str
    empresas: _containers.RepeatedCompositeFieldContainer[ResumoVendasEmpresa]
    total: ResumoVendasEmpresa
    def __init__(self, mes: _Optional[str] = ..., empresas: _Optional[_Iterable[_Union[ResumoVendasEmpresa, _Mapping]]] = ..., total: _Optional[_Union[ResumoVendasEmpresa, _Mapping]] = ...) -> None: ...

class DashboardOrcamentosRequest(_message.Message):
    __slots__ = ("to", "vendedor_id")
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    VENDEDOR_ID_FIELD_NUMBER: _ClassVar[int]
    to: _timestamp_pb2.Timestamp
    vendedor_id: str
    def __init__(self, to: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., vendedor_id: _Optional[str] = ..., **kwargs) -> None: ...

class DashboardOrcamentosTotais(_message.Message):
    __slots__ = ("orcamentos", "valor", "convertidos", "valor_convertido", "abertos", "valor_aberto", "vencidos", "valor_vencido", "perdidos", "valor_perdido", "taxa_conversao", "taxa_conversao_valor", "ticket_medio", "ticket_medio_convertido", "dias_ate_converter", "vencendo", "valor_vencendo", "aguardando_retorno", "enviados", "visualizados", "respondidos", "desconto")
    ORCAMENTOS_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    CONVERTIDOS_FIELD_NUMBER: _ClassVar[int]
    VALOR_CONVERTIDO_FIELD_NUMBER: _ClassVar[int]
    ABERTOS_FIELD_NUMBER: _ClassVar[int]
    VALOR_ABERTO_FIELD_NUMBER: _ClassVar[int]
    VENCIDOS_FIELD_NUMBER: _ClassVar[int]
    VALOR_VENCIDO_FIELD_NUMBER: _ClassVar[int]
    PERDIDOS_FIELD_NUMBER: _ClassVar[int]
    VALOR_PERDIDO_FIELD_NUMBER: _ClassVar[int]
    TAXA_CONVERSAO_FIELD_NUMBER: _ClassVar[int]
    TAXA_CONVERSAO_VALOR_FIELD_NUMBER: _ClassVar[int]
    TICKET_MEDIO_FIELD_NUMBER: _ClassVar[int]
    TICKET_MEDIO_CONVERTIDO_FIELD_NUMBER: _ClassVar[int]
    DIAS_ATE_CONVERTER_FIELD_NUMBER: _ClassVar[int]
    VENCENDO_FIELD_NUMBER: _ClassVar[int]
    VALOR_VENCENDO_FIELD_NUMBER: _ClassVar[int]
    AGUARDANDO_RETORNO_FIELD_NUMBER: _ClassVar[int]
    ENVIADOS_FIELD_NUMBER: _ClassVar[int]
    VISUALIZADOS_FIELD_NUMBER: _ClassVar[int]
    RESPONDIDOS_FIELD_NUMBER: _ClassVar[int]
    DESCONTO_FIELD_NUMBER: _ClassVar[int]
    orcamentos: int
    valor: float
    convertidos: int
    valor_convertido: float
    abertos: int
    valor_aberto: float
    vencidos: int
    valor_vencido: float
    perdidos: int
    valor_perdido: float
    taxa_conversao: float
    taxa_conversao_valor: float
    ticket_medio: float
    ticket_medio_convertido: float
    dias_ate_converter: float
    vencendo: int
    valor_vencendo: float
    aguardando_retorno: int
    enviados: int
    visualizados: int
    respondidos: int
    desconto: float
    def __init__(self, orcamentos: _Optional[int] = ..., valor: _Optional[float] = ..., convertidos: _Optional[int] = ..., valor_convertido: _Optional[float] = ..., abertos: _Optional[int] = ..., valor_aberto: _Optional[float] = ..., vencidos: _Optional[int] = ..., valor_vencido: _Optional[float] = ..., perdidos: _Optional[int] = ..., valor_perdido: _Optional[float] = ..., taxa_conversao: _Optional[float] = ..., taxa_conversao_valor: _Optional[float] = ..., ticket_medio: _Optional[float] = ..., ticket_medio_convertido: _Optional[float] = ..., dias_ate_converter: _Optional[float] = ..., vencendo: _Optional[int] = ..., valor_vencendo: _Optional[float] = ..., aguardando_retorno: _Optional[int] = ..., enviados: _Optional[int] = ..., visualizados: _Optional[int] = ..., respondidos: _Optional[int] = ..., desconto: _Optional[float] = ...) -> None: ...

class DashboardOrcamentosGrupo(_message.Message):
    __slots__ = ("key", "label", "orcamentos", "valor", "convertidos", "valor_convertido", "abertos", "valor_aberto", "vencidos", "valor_vencido", "perdidos", "valor_perdido", "taxa_conversao")
    KEY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    ORCAMENTOS_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    CONVERTIDOS_FIELD_NUMBER: _ClassVar[int]
    VALOR_CONVERTIDO_FIELD_NUMBER: _ClassVar[int]
    ABERTOS_FIELD_NUMBER: _ClassVar[int]
    VALOR_ABERTO_FIELD_NUMBER: _ClassVar[int]
    VENCIDOS_FIELD_NUMBER: _ClassVar[int]
    VALOR_VENCIDO_FIELD_NUMBER: _ClassVar[int]
    PERDIDOS_FIELD_NUMBER: _ClassVar[int]
    VALOR_PERDIDO_FIELD_NUMBER: _ClassVar[int]
    TAXA_CONVERSAO_FIELD_NUMBER: _ClassVar[int]
    key: str
    label: str
    orcamentos: int
    valor: float
    convertidos: int
    valor_convertido: float
    abertos: int
    valor_aberto: float
    vencidos: int
    valor_vencido: float
    perdidos: int
    valor_perdido: float
    taxa_conversao: float
    def __init__(self, key: _Optional[str] = ..., label: _Optional[str] = ..., orcamentos: _Optional[int] = ..., valor: _Optional[float] = ..., convertidos: _Optional[int] = ..., valor_convertido: _Optional[float] = ..., abertos: _Optional[int] = ..., valor_aberto: _Optional[float] = ..., vencidos: _Optional[int] = ..., valor_vencido: _Optional[float] = ..., perdidos: _Optional[int] = ..., valor_perdido: _Optional[float] = ..., taxa_conversao: _Optional[float] = ...) -> None: ...

class DashboardOrcamentosPeriodo(_message.Message):
    __slots__ = ("periodo", "orcamentos", "valor", "convertidos", "valor_convertido")
    PERIODO_FIELD_NUMBER: _ClassVar[int]
    ORCAMENTOS_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    CONVERTIDOS_FIELD_NUMBER: _ClassVar[int]
    VALOR_CONVERTIDO_FIELD_NUMBER: _ClassVar[int]
    periodo: str
    orcamentos: int
    valor: float
    convertidos: int
    valor_convertido: float
    def __init__(self, periodo: _Optional[str] = ..., orcamentos: _Optional[int] = ..., valor: _Optional[float] = ..., convertidos: _Optional[int] = ..., valor_convertido: _Optional[float] = ...) -> None: ...

class DashboardOrcamentosResponse(_message.Message):
    __slots__ = ("totais", "vendedores", "motivos_perda", "respostas", "idades", "clientes", "periodos")
    TOTAIS_FIELD_NUMBER: _ClassVar[int]
    VENDEDORES_FIELD_NUMBER: _ClassVar[int]
    MOTIVOS_PERDA_FIELD_NUMBER: _ClassVar[int]
    RESPOSTAS_FIELD_NUMBER: _ClassVar[int]
    IDADES_FIELD_NUMBER: _ClassVar[int]
    CLIENTES_FIELD_NUMBER: _ClassVar[int]
    PERIODOS_FIELD_NUMBER: _ClassVar[int]
    totais: DashboardOrcamentosTotais
    vendedores: _containers.RepeatedCompositeFieldContainer[DashboardOrcamentosGrupo]
    motivos_perda: _containers.RepeatedCompositeFieldContainer[DashboardOrcamentosGrupo]
    respostas: _containers.RepeatedCompositeFieldContainer[DashboardOrcamentosGrupo]
    idades: _containers.RepeatedCompositeFieldContainer[DashboardOrcamentosGrupo]
    clientes: _containers.RepeatedCompositeFieldContainer[DashboardOrcamentosGrupo]
    periodos: _containers.RepeatedCompositeFieldContainer[DashboardOrcamentosPeriodo]
    def __init__(self, totais: _Optional[_Union[DashboardOrcamentosTotais, _Mapping]] = ..., vendedores: _Optional[_Iterable[_Union[DashboardOrcamentosGrupo, _Mapping]]] = ..., motivos_perda: _Optional[_Iterable[_Union[DashboardOrcamentosGrupo, _Mapping]]] = ..., respostas: _Optional[_Iterable[_Union[DashboardOrcamentosGrupo, _Mapping]]] = ..., idades: _Optional[_Iterable[_Union[DashboardOrcamentosGrupo, _Mapping]]] = ..., clientes: _Optional[_Iterable[_Union[DashboardOrcamentosGrupo, _Mapping]]] = ..., periodos: _Optional[_Iterable[_Union[DashboardOrcamentosPeriodo, _Mapping]]] = ...) -> None: ...

class FaixaResumoVendas(_message.Message):
    __slots__ = ("chave", "inicio", "fim")
    CHAVE_FIELD_NUMBER: _ClassVar[int]
    INICIO_FIELD_NUMBER: _ClassVar[int]
    FIM_FIELD_NUMBER: _ClassVar[int]
    chave: str
    inicio: _timestamp_pb2.Timestamp
    fim: _timestamp_pb2.Timestamp
    def __init__(self, chave: _Optional[str] = ..., inicio: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., fim: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ResumoVendasPorVendedorRequest(_message.Message):
    __slots__ = ("seller_ids", "faixas", "types", "base")
    SELLER_IDS_FIELD_NUMBER: _ClassVar[int]
    FAIXAS_FIELD_NUMBER: _ClassVar[int]
    TYPES_FIELD_NUMBER: _ClassVar[int]
    BASE_FIELD_NUMBER: _ClassVar[int]
    seller_ids: _containers.RepeatedScalarFieldContainer[str]
    faixas: _containers.RepeatedCompositeFieldContainer[FaixaResumoVendas]
    types: _containers.RepeatedScalarFieldContainer[str]
    base: BaseApuracao
    def __init__(self, seller_ids: _Optional[_Iterable[str]] = ..., faixas: _Optional[_Iterable[_Union[FaixaResumoVendas, _Mapping]]] = ..., types: _Optional[_Iterable[str]] = ..., base: _Optional[_Union[BaseApuracao, str]] = ...) -> None: ...

class TotalVendasVendedor(_message.Message):
    __slots__ = ("seller_id", "chave", "valor", "quantidade", "maior_valor")
    SELLER_ID_FIELD_NUMBER: _ClassVar[int]
    CHAVE_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    QUANTIDADE_FIELD_NUMBER: _ClassVar[int]
    MAIOR_VALOR_FIELD_NUMBER: _ClassVar[int]
    seller_id: str
    chave: str
    valor: float
    quantidade: int
    maior_valor: float
    def __init__(self, seller_id: _Optional[str] = ..., chave: _Optional[str] = ..., valor: _Optional[float] = ..., quantidade: _Optional[int] = ..., maior_valor: _Optional[float] = ...) -> None: ...

class ResumoVendasPorVendedorResponse(_message.Message):
    __slots__ = ("totais",)
    TOTAIS_FIELD_NUMBER: _ClassVar[int]
    totais: _containers.RepeatedCompositeFieldContainer[TotalVendasVendedor]
    def __init__(self, totais: _Optional[_Iterable[_Union[TotalVendasVendedor, _Mapping]]] = ...) -> None: ...
