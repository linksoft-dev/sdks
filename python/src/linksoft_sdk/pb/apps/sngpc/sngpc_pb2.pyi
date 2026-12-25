import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.apps.vendas.pedido import pedido_farmacia_pb2 as _pedido_farmacia_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SngpcTipoOperacao(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SNGPC_TIPO_OPERACAO_UNSPECIFIED: _ClassVar[SngpcTipoOperacao]
    SNGPC_TIPO_OPERACAO_ENTRADA_NOTA: _ClassVar[SngpcTipoOperacao]
    SNGPC_TIPO_OPERACAO_SAIDA_VENDA: _ClassVar[SngpcTipoOperacao]
    SNGPC_TIPO_OPERACAO_SAIDA_TRANSFERENCIA: _ClassVar[SngpcTipoOperacao]
    SNGPC_TIPO_OPERACAO_SAIDA_PERDA: _ClassVar[SngpcTipoOperacao]
SNGPC_TIPO_OPERACAO_UNSPECIFIED: SngpcTipoOperacao
SNGPC_TIPO_OPERACAO_ENTRADA_NOTA: SngpcTipoOperacao
SNGPC_TIPO_OPERACAO_SAIDA_VENDA: SngpcTipoOperacao
SNGPC_TIPO_OPERACAO_SAIDA_TRANSFERENCIA: SngpcTipoOperacao
SNGPC_TIPO_OPERACAO_SAIDA_PERDA: SngpcTipoOperacao

class SngpcMovimento(_message.Message):
    __slots__ = ("fields", "created_at", "updated_at", "user_id", "user_name", "id", "tipo", "data", "produto_id", "produto_nome", "registro_ms", "classe_terapeutica", "lote", "batch_id", "quantidade", "unidade", "pedido_id", "pedido_numero", "nfe_id", "nota_numero", "nota_tipo_operacao", "nota_data", "nota_cnpj_origem", "nota_cnpj_destino", "receita", "motivo_perda", "envio_id", "pendencia", "automatico", "observacao", "enviado", "pendente")
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    PRODUTO_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUTO_NOME_FIELD_NUMBER: _ClassVar[int]
    REGISTRO_MS_FIELD_NUMBER: _ClassVar[int]
    CLASSE_TERAPEUTICA_FIELD_NUMBER: _ClassVar[int]
    LOTE_FIELD_NUMBER: _ClassVar[int]
    BATCH_ID_FIELD_NUMBER: _ClassVar[int]
    QUANTIDADE_FIELD_NUMBER: _ClassVar[int]
    UNIDADE_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_ID_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_NUMERO_FIELD_NUMBER: _ClassVar[int]
    NFE_ID_FIELD_NUMBER: _ClassVar[int]
    NOTA_NUMERO_FIELD_NUMBER: _ClassVar[int]
    NOTA_TIPO_OPERACAO_FIELD_NUMBER: _ClassVar[int]
    NOTA_DATA_FIELD_NUMBER: _ClassVar[int]
    NOTA_CNPJ_ORIGEM_FIELD_NUMBER: _ClassVar[int]
    NOTA_CNPJ_DESTINO_FIELD_NUMBER: _ClassVar[int]
    RECEITA_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_PERDA_FIELD_NUMBER: _ClassVar[int]
    ENVIO_ID_FIELD_NUMBER: _ClassVar[int]
    PENDENCIA_FIELD_NUMBER: _ClassVar[int]
    AUTOMATICO_FIELD_NUMBER: _ClassVar[int]
    OBSERVACAO_FIELD_NUMBER: _ClassVar[int]
    ENVIADO_FIELD_NUMBER: _ClassVar[int]
    PENDENTE_FIELD_NUMBER: _ClassVar[int]
    fields: _metadata_pb2.BasicFields
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    tipo: SngpcTipoOperacao
    data: _timestamp_pb2.Timestamp
    produto_id: str
    produto_nome: str
    registro_ms: str
    classe_terapeutica: int
    lote: str
    batch_id: str
    quantidade: int
    unidade: int
    pedido_id: str
    pedido_numero: str
    nfe_id: str
    nota_numero: str
    nota_tipo_operacao: int
    nota_data: _timestamp_pb2.Timestamp
    nota_cnpj_origem: str
    nota_cnpj_destino: str
    receita: _pedido_farmacia_pb2.FarmaciaReceita
    motivo_perda: int
    envio_id: str
    pendencia: str
    automatico: bool
    observacao: str
    enviado: bool
    pendente: bool
    def __init__(self, fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., tipo: _Optional[_Union[SngpcTipoOperacao, str]] = ..., data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., produto_id: _Optional[str] = ..., produto_nome: _Optional[str] = ..., registro_ms: _Optional[str] = ..., classe_terapeutica: _Optional[int] = ..., lote: _Optional[str] = ..., batch_id: _Optional[str] = ..., quantidade: _Optional[int] = ..., unidade: _Optional[int] = ..., pedido_id: _Optional[str] = ..., pedido_numero: _Optional[str] = ..., nfe_id: _Optional[str] = ..., nota_numero: _Optional[str] = ..., nota_tipo_operacao: _Optional[int] = ..., nota_data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., nota_cnpj_origem: _Optional[str] = ..., nota_cnpj_destino: _Optional[str] = ..., receita: _Optional[_Union[_pedido_farmacia_pb2.FarmaciaReceita, _Mapping]] = ..., motivo_perda: _Optional[int] = ..., envio_id: _Optional[str] = ..., pendencia: _Optional[str] = ..., automatico: _Optional[bool] = ..., observacao: _Optional[str] = ..., enviado: _Optional[bool] = ..., pendente: _Optional[bool] = ...) -> None: ...

class CreateSngpcMovimentoRequest(_message.Message):
    __slots__ = ("sngpcMovimento",)
    SNGPCMOVIMENTO_FIELD_NUMBER: _ClassVar[int]
    sngpcMovimento: SngpcMovimento
    def __init__(self, sngpcMovimento: _Optional[_Union[SngpcMovimento, _Mapping]] = ...) -> None: ...

class CreateSngpcMovimentoResponse(_message.Message):
    __slots__ = ("sngpcMovimento",)
    SNGPCMOVIMENTO_FIELD_NUMBER: _ClassVar[int]
    sngpcMovimento: SngpcMovimento
    def __init__(self, sngpcMovimento: _Optional[_Union[SngpcMovimento, _Mapping]] = ...) -> None: ...

class UpdateSngpcMovimentoRequest(_message.Message):
    __slots__ = ("id", "sngpcMovimento", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    SNGPCMOVIMENTO_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    sngpcMovimento: SngpcMovimento
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., sngpcMovimento: _Optional[_Union[SngpcMovimento, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateSngpcMovimentoResponse(_message.Message):
    __slots__ = ("sngpcMovimento",)
    SNGPCMOVIMENTO_FIELD_NUMBER: _ClassVar[int]
    sngpcMovimento: SngpcMovimento
    def __init__(self, sngpcMovimento: _Optional[_Union[SngpcMovimento, _Mapping]] = ...) -> None: ...

class DeleteSngpcMovimentoRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteSngpcMovimentoResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetSngpcMovimentoRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetSngpcMovimentoResponse(_message.Message):
    __slots__ = ("sngpcMovimento",)
    SNGPCMOVIMENTO_FIELD_NUMBER: _ClassVar[int]
    sngpcMovimento: SngpcMovimento
    def __init__(self, sngpcMovimento: _Optional[_Union[SngpcMovimento, _Mapping]] = ...) -> None: ...

class ListSngpcMovimentoRequest(_message.Message):
    __slots__ = ("ids", "tipos", "data_gte", "data_lte", "produto_id", "lote", "envio_id", "sem_envio", "com_pendencia", "filter", "page_size", "page_token")
    IDS_FIELD_NUMBER: _ClassVar[int]
    TIPOS_FIELD_NUMBER: _ClassVar[int]
    DATA_GTE_FIELD_NUMBER: _ClassVar[int]
    DATA_LTE_FIELD_NUMBER: _ClassVar[int]
    PRODUTO_ID_FIELD_NUMBER: _ClassVar[int]
    LOTE_FIELD_NUMBER: _ClassVar[int]
    ENVIO_ID_FIELD_NUMBER: _ClassVar[int]
    SEM_ENVIO_FIELD_NUMBER: _ClassVar[int]
    COM_PENDENCIA_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    tipos: _containers.RepeatedScalarFieldContainer[SngpcTipoOperacao]
    data_gte: _timestamp_pb2.Timestamp
    data_lte: _timestamp_pb2.Timestamp
    produto_id: str
    lote: str
    envio_id: str
    sem_envio: bool
    com_pendencia: bool
    filter: _filter_pb2.Filter
    page_size: int
    page_token: str
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., tipos: _Optional[_Iterable[_Union[SngpcTipoOperacao, str]]] = ..., data_gte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., data_lte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., produto_id: _Optional[str] = ..., lote: _Optional[str] = ..., envio_id: _Optional[str] = ..., sem_envio: _Optional[bool] = ..., com_pendencia: _Optional[bool] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ...) -> None: ...

class ListSngpcMovimentoResponse(_message.Message):
    __slots__ = ("sngpcMovimentoList", "next_page_token")
    SNGPCMOVIMENTOLIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    sngpcMovimentoList: _containers.RepeatedCompositeFieldContainer[SngpcMovimento]
    next_page_token: str
    def __init__(self, sngpcMovimentoList: _Optional[_Iterable[_Union[SngpcMovimento, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...
