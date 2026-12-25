import datetime

from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Origem(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ORIGEM_UNSPECIFIED: _ClassVar[Origem]
    ORIGEM_OFX: _ClassVar[Origem]
    ORIGEM_CNAB240: _ClassVar[Origem]
    ORIGEM_CNAB400: _ClassVar[Origem]
    ORIGEM_CSV: _ClassVar[Origem]
    ORIGEM_API: _ClassVar[Origem]

class Situacao(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SITUACAO_UNSPECIFIED: _ClassVar[Situacao]
    SITUACAO_PENDENTE: _ClassVar[Situacao]
    SITUACAO_CONCILIADO: _ClassVar[Situacao]
    SITUACAO_IGNORADO: _ClassVar[Situacao]

class Confianca(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONFIANCA_UNSPECIFIED: _ClassVar[Confianca]
    CONFIANCA_EXATA: _ClassVar[Confianca]
    CONFIANCA_ALTA: _ClassVar[Confianca]
    CONFIANCA_MEDIA: _ClassVar[Confianca]
    CONFIANCA_BAIXA: _ClassVar[Confianca]
ORIGEM_UNSPECIFIED: Origem
ORIGEM_OFX: Origem
ORIGEM_CNAB240: Origem
ORIGEM_CNAB400: Origem
ORIGEM_CSV: Origem
ORIGEM_API: Origem
SITUACAO_UNSPECIFIED: Situacao
SITUACAO_PENDENTE: Situacao
SITUACAO_CONCILIADO: Situacao
SITUACAO_IGNORADO: Situacao
CONFIANCA_UNSPECIFIED: Confianca
CONFIANCA_EXATA: Confianca
CONFIANCA_ALTA: Confianca
CONFIANCA_MEDIA: Confianca
CONFIANCA_BAIXA: Confianca

class ExtratoLancamento(_message.Message):
    __slots__ = ("created_at", "updated_at", "user_id", "user_name", "id", "caixa_id", "caixa_nome", "data", "operacao", "valor", "descricao", "documento", "contraparte_nome", "contraparte_cpf_cnpj", "id_externo", "origem", "origem_detalhe", "situacao", "conciliacao", "tipo_transacao", "fields")
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    CAIXA_ID_FIELD_NUMBER: _ClassVar[int]
    CAIXA_NOME_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    OPERACAO_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    DOCUMENTO_FIELD_NUMBER: _ClassVar[int]
    CONTRAPARTE_NOME_FIELD_NUMBER: _ClassVar[int]
    CONTRAPARTE_CPF_CNPJ_FIELD_NUMBER: _ClassVar[int]
    ID_EXTERNO_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_DETALHE_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    CONCILIACAO_FIELD_NUMBER: _ClassVar[int]
    TIPO_TRANSACAO_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    caixa_id: str
    caixa_nome: str
    data: _timestamp_pb2.Timestamp
    operacao: str
    valor: float
    descricao: str
    documento: str
    contraparte_nome: str
    contraparte_cpf_cnpj: str
    id_externo: str
    origem: Origem
    origem_detalhe: str
    situacao: Situacao
    conciliacao: Conciliacao
    tipo_transacao: str
    fields: _metadata_pb2.BasicFields
    def __init__(self, created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., caixa_id: _Optional[str] = ..., caixa_nome: _Optional[str] = ..., data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., operacao: _Optional[str] = ..., valor: _Optional[float] = ..., descricao: _Optional[str] = ..., documento: _Optional[str] = ..., contraparte_nome: _Optional[str] = ..., contraparte_cpf_cnpj: _Optional[str] = ..., id_externo: _Optional[str] = ..., origem: _Optional[_Union[Origem, str]] = ..., origem_detalhe: _Optional[str] = ..., situacao: _Optional[_Union[Situacao, str]] = ..., conciliacao: _Optional[_Union[Conciliacao, _Mapping]] = ..., tipo_transacao: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ...) -> None: ...

class Conciliacao(_message.Message):
    __slots__ = ("movimento_caixa_id", "conta_id", "pagamento_id", "data_hora", "user_id", "user_name", "automatica", "observacao")
    MOVIMENTO_CAIXA_ID_FIELD_NUMBER: _ClassVar[int]
    CONTA_ID_FIELD_NUMBER: _ClassVar[int]
    PAGAMENTO_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_HORA_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    AUTOMATICA_FIELD_NUMBER: _ClassVar[int]
    OBSERVACAO_FIELD_NUMBER: _ClassVar[int]
    movimento_caixa_id: str
    conta_id: str
    pagamento_id: str
    data_hora: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    automatica: bool
    observacao: str
    def __init__(self, movimento_caixa_id: _Optional[str] = ..., conta_id: _Optional[str] = ..., pagamento_id: _Optional[str] = ..., data_hora: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., automatica: _Optional[bool] = ..., observacao: _Optional[str] = ...) -> None: ...

class ImportarExtratoRequest(_message.Message):
    __slots__ = ("caixa_id", "file_content", "file_name", "integration_id", "data_inicial", "data_final", "validate_only", "mapping")
    class MappingEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    CAIXA_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_CONTENT_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_INICIAL_FIELD_NUMBER: _ClassVar[int]
    DATA_FINAL_FIELD_NUMBER: _ClassVar[int]
    VALIDATE_ONLY_FIELD_NUMBER: _ClassVar[int]
    MAPPING_FIELD_NUMBER: _ClassVar[int]
    caixa_id: str
    file_content: str
    file_name: str
    integration_id: str
    data_inicial: _timestamp_pb2.Timestamp
    data_final: _timestamp_pb2.Timestamp
    validate_only: bool
    mapping: _containers.ScalarMap[str, str]
    def __init__(self, caixa_id: _Optional[str] = ..., file_content: _Optional[str] = ..., file_name: _Optional[str] = ..., integration_id: _Optional[str] = ..., data_inicial: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., data_final: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., validate_only: _Optional[bool] = ..., mapping: _Optional[_Mapping[str, str]] = ...) -> None: ...

class ImportarExtratoResponse(_message.Message):
    __slots__ = ("importados", "duplicados", "total", "origem", "erros", "conciliados")
    IMPORTADOS_FIELD_NUMBER: _ClassVar[int]
    DUPLICADOS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_FIELD_NUMBER: _ClassVar[int]
    ERROS_FIELD_NUMBER: _ClassVar[int]
    CONCILIADOS_FIELD_NUMBER: _ClassVar[int]
    importados: int
    duplicados: int
    total: int
    origem: Origem
    erros: _containers.RepeatedCompositeFieldContainer[ImportError]
    conciliados: int
    def __init__(self, importados: _Optional[int] = ..., duplicados: _Optional[int] = ..., total: _Optional[int] = ..., origem: _Optional[_Union[Origem, str]] = ..., erros: _Optional[_Iterable[_Union[ImportError, _Mapping]]] = ..., conciliados: _Optional[int] = ...) -> None: ...

class ImportError(_message.Message):
    __slots__ = ("linha", "identificacao", "motivo")
    LINHA_FIELD_NUMBER: _ClassVar[int]
    IDENTIFICACAO_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_FIELD_NUMBER: _ClassVar[int]
    linha: int
    identificacao: str
    motivo: str
    def __init__(self, linha: _Optional[int] = ..., identificacao: _Optional[str] = ..., motivo: _Optional[str] = ...) -> None: ...

class SugerirRequest(_message.Message):
    __slots__ = ("caixa_id", "data_inicial", "data_final", "lancamento_ids")
    CAIXA_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_INICIAL_FIELD_NUMBER: _ClassVar[int]
    DATA_FINAL_FIELD_NUMBER: _ClassVar[int]
    LANCAMENTO_IDS_FIELD_NUMBER: _ClassVar[int]
    caixa_id: str
    data_inicial: _timestamp_pb2.Timestamp
    data_final: _timestamp_pb2.Timestamp
    lancamento_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, caixa_id: _Optional[str] = ..., data_inicial: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., data_final: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., lancamento_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class SugerirResponse(_message.Message):
    __slots__ = ("sugestoes",)
    SUGESTOES_FIELD_NUMBER: _ClassVar[int]
    sugestoes: _containers.RepeatedCompositeFieldContainer[Sugestao]
    def __init__(self, sugestoes: _Optional[_Iterable[_Union[Sugestao, _Mapping]]] = ...) -> None: ...

class Sugestao(_message.Message):
    __slots__ = ("lancamento_id", "confianca", "motivo", "movimento_caixa_id", "conta_id", "pagamento_id", "descricao", "valor", "data", "pessoa_nome")
    LANCAMENTO_ID_FIELD_NUMBER: _ClassVar[int]
    CONFIANCA_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_FIELD_NUMBER: _ClassVar[int]
    MOVIMENTO_CAIXA_ID_FIELD_NUMBER: _ClassVar[int]
    CONTA_ID_FIELD_NUMBER: _ClassVar[int]
    PAGAMENTO_ID_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    PESSOA_NOME_FIELD_NUMBER: _ClassVar[int]
    lancamento_id: str
    confianca: Confianca
    motivo: str
    movimento_caixa_id: str
    conta_id: str
    pagamento_id: str
    descricao: str
    valor: float
    data: _timestamp_pb2.Timestamp
    pessoa_nome: str
    def __init__(self, lancamento_id: _Optional[str] = ..., confianca: _Optional[_Union[Confianca, str]] = ..., motivo: _Optional[str] = ..., movimento_caixa_id: _Optional[str] = ..., conta_id: _Optional[str] = ..., pagamento_id: _Optional[str] = ..., descricao: _Optional[str] = ..., valor: _Optional[float] = ..., data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., pessoa_nome: _Optional[str] = ...) -> None: ...

class ConciliarRequest(_message.Message):
    __slots__ = ("itens",)
    ITENS_FIELD_NUMBER: _ClassVar[int]
    itens: _containers.RepeatedCompositeFieldContainer[ConciliarItem]
    def __init__(self, itens: _Optional[_Iterable[_Union[ConciliarItem, _Mapping]]] = ...) -> None: ...

class ConciliarItem(_message.Message):
    __slots__ = ("lancamento_id", "movimento_caixa_id", "conta_id", "forma_pagamento_id", "observacao")
    LANCAMENTO_ID_FIELD_NUMBER: _ClassVar[int]
    MOVIMENTO_CAIXA_ID_FIELD_NUMBER: _ClassVar[int]
    CONTA_ID_FIELD_NUMBER: _ClassVar[int]
    FORMA_PAGAMENTO_ID_FIELD_NUMBER: _ClassVar[int]
    OBSERVACAO_FIELD_NUMBER: _ClassVar[int]
    lancamento_id: str
    movimento_caixa_id: str
    conta_id: str
    forma_pagamento_id: str
    observacao: str
    def __init__(self, lancamento_id: _Optional[str] = ..., movimento_caixa_id: _Optional[str] = ..., conta_id: _Optional[str] = ..., forma_pagamento_id: _Optional[str] = ..., observacao: _Optional[str] = ...) -> None: ...

class ConciliarResponse(_message.Message):
    __slots__ = ("conciliados", "erros")
    CONCILIADOS_FIELD_NUMBER: _ClassVar[int]
    ERROS_FIELD_NUMBER: _ClassVar[int]
    conciliados: int
    erros: _containers.RepeatedCompositeFieldContainer[ImportError]
    def __init__(self, conciliados: _Optional[int] = ..., erros: _Optional[_Iterable[_Union[ImportError, _Mapping]]] = ...) -> None: ...

class DesconciliarRequest(_message.Message):
    __slots__ = ("lancamento_ids",)
    LANCAMENTO_IDS_FIELD_NUMBER: _ClassVar[int]
    lancamento_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, lancamento_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class DesconciliarResponse(_message.Message):
    __slots__ = ("desconciliados",)
    DESCONCILIADOS_FIELD_NUMBER: _ClassVar[int]
    desconciliados: int
    def __init__(self, desconciliados: _Optional[int] = ...) -> None: ...

class IgnorarRequest(_message.Message):
    __slots__ = ("lancamento_ids", "motivo")
    LANCAMENTO_IDS_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_FIELD_NUMBER: _ClassVar[int]
    lancamento_ids: _containers.RepeatedScalarFieldContainer[str]
    motivo: str
    def __init__(self, lancamento_ids: _Optional[_Iterable[str]] = ..., motivo: _Optional[str] = ...) -> None: ...

class IgnorarResponse(_message.Message):
    __slots__ = ("ignorados",)
    IGNORADOS_FIELD_NUMBER: _ClassVar[int]
    ignorados: int
    def __init__(self, ignorados: _Optional[int] = ...) -> None: ...

class ResumoRequest(_message.Message):
    __slots__ = ("caixa_id", "data_inicial", "data_final")
    CAIXA_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_INICIAL_FIELD_NUMBER: _ClassVar[int]
    DATA_FINAL_FIELD_NUMBER: _ClassVar[int]
    caixa_id: str
    data_inicial: _timestamp_pb2.Timestamp
    data_final: _timestamp_pb2.Timestamp
    def __init__(self, caixa_id: _Optional[str] = ..., data_inicial: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., data_final: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ResumoResponse(_message.Message):
    __slots__ = ("pendentes", "conciliados", "ignorados", "total_creditos", "total_debitos", "saldo_periodo", "entradas_pendentes", "saidas_pendentes", "total", "ultimo_lancamento")
    PENDENTES_FIELD_NUMBER: _ClassVar[int]
    CONCILIADOS_FIELD_NUMBER: _ClassVar[int]
    IGNORADOS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_CREDITOS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_DEBITOS_FIELD_NUMBER: _ClassVar[int]
    SALDO_PERIODO_FIELD_NUMBER: _ClassVar[int]
    ENTRADAS_PENDENTES_FIELD_NUMBER: _ClassVar[int]
    SAIDAS_PENDENTES_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    ULTIMO_LANCAMENTO_FIELD_NUMBER: _ClassVar[int]
    pendentes: int
    conciliados: int
    ignorados: int
    total_creditos: float
    total_debitos: float
    saldo_periodo: float
    entradas_pendentes: float
    saidas_pendentes: float
    total: int
    ultimo_lancamento: _timestamp_pb2.Timestamp
    def __init__(self, pendentes: _Optional[int] = ..., conciliados: _Optional[int] = ..., ignorados: _Optional[int] = ..., total_creditos: _Optional[float] = ..., total_debitos: _Optional[float] = ..., saldo_periodo: _Optional[float] = ..., entradas_pendentes: _Optional[float] = ..., saidas_pendentes: _Optional[float] = ..., total: _Optional[int] = ..., ultimo_lancamento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CandidatosRequest(_message.Message):
    __slots__ = ("lancamento_id",)
    LANCAMENTO_ID_FIELD_NUMBER: _ClassVar[int]
    lancamento_id: str
    def __init__(self, lancamento_id: _Optional[str] = ...) -> None: ...

class CandidatosResponse(_message.Message):
    __slots__ = ("candidatos",)
    CANDIDATOS_FIELD_NUMBER: _ClassVar[int]
    candidatos: _containers.RepeatedCompositeFieldContainer[Sugestao]
    def __init__(self, candidatos: _Optional[_Iterable[_Union[Sugestao, _Mapping]]] = ...) -> None: ...

class LancarRequest(_message.Message):
    __slots__ = ("lancamento_id", "descricao", "plano_conta_id", "plano_conta_nome", "centro_custo_id", "centro_custo_nome", "pessoa_id", "pessoa_nome", "tipo_pagamento")
    LANCAMENTO_ID_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    PLANO_CONTA_ID_FIELD_NUMBER: _ClassVar[int]
    PLANO_CONTA_NOME_FIELD_NUMBER: _ClassVar[int]
    CENTRO_CUSTO_ID_FIELD_NUMBER: _ClassVar[int]
    CENTRO_CUSTO_NOME_FIELD_NUMBER: _ClassVar[int]
    PESSOA_ID_FIELD_NUMBER: _ClassVar[int]
    PESSOA_NOME_FIELD_NUMBER: _ClassVar[int]
    TIPO_PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    lancamento_id: str
    descricao: str
    plano_conta_id: str
    plano_conta_nome: str
    centro_custo_id: str
    centro_custo_nome: str
    pessoa_id: str
    pessoa_nome: str
    tipo_pagamento: str
    def __init__(self, lancamento_id: _Optional[str] = ..., descricao: _Optional[str] = ..., plano_conta_id: _Optional[str] = ..., plano_conta_nome: _Optional[str] = ..., centro_custo_id: _Optional[str] = ..., centro_custo_nome: _Optional[str] = ..., pessoa_id: _Optional[str] = ..., pessoa_nome: _Optional[str] = ..., tipo_pagamento: _Optional[str] = ...) -> None: ...

class LancarResponse(_message.Message):
    __slots__ = ("movimento_caixa_id",)
    MOVIMENTO_CAIXA_ID_FIELD_NUMBER: _ClassVar[int]
    movimento_caixa_id: str
    def __init__(self, movimento_caixa_id: _Optional[str] = ...) -> None: ...

class CreateExtratoLancamentoRequest(_message.Message):
    __slots__ = ("extratoLancamento",)
    EXTRATOLANCAMENTO_FIELD_NUMBER: _ClassVar[int]
    extratoLancamento: ExtratoLancamento
    def __init__(self, extratoLancamento: _Optional[_Union[ExtratoLancamento, _Mapping]] = ...) -> None: ...

class CreateExtratoLancamentoResponse(_message.Message):
    __slots__ = ("extratoLancamento",)
    EXTRATOLANCAMENTO_FIELD_NUMBER: _ClassVar[int]
    extratoLancamento: ExtratoLancamento
    def __init__(self, extratoLancamento: _Optional[_Union[ExtratoLancamento, _Mapping]] = ...) -> None: ...

class UpdateExtratoLancamentoRequest(_message.Message):
    __slots__ = ("id", "extratoLancamento", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    EXTRATOLANCAMENTO_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    extratoLancamento: ExtratoLancamento
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., extratoLancamento: _Optional[_Union[ExtratoLancamento, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateExtratoLancamentoResponse(_message.Message):
    __slots__ = ("extratoLancamento",)
    EXTRATOLANCAMENTO_FIELD_NUMBER: _ClassVar[int]
    extratoLancamento: ExtratoLancamento
    def __init__(self, extratoLancamento: _Optional[_Union[ExtratoLancamento, _Mapping]] = ...) -> None: ...

class DeleteExtratoLancamentoRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteExtratoLancamentoResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetExtratoLancamentoRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetExtratoLancamentoResponse(_message.Message):
    __slots__ = ("extratoLancamento",)
    EXTRATOLANCAMENTO_FIELD_NUMBER: _ClassVar[int]
    extratoLancamento: ExtratoLancamento
    def __init__(self, extratoLancamento: _Optional[_Union[ExtratoLancamento, _Mapping]] = ...) -> None: ...

class ListExtratoLancamentoRequest(_message.Message):
    __slots__ = ("ids", "page_size", "page_token", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    page_size: int
    page_token: str
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListExtratoLancamentoResponse(_message.Message):
    __slots__ = ("extratoLancamentoList", "next_page_token")
    EXTRATOLANCAMENTOLIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    extratoLancamentoList: _containers.RepeatedCompositeFieldContainer[ExtratoLancamento]
    next_page_token: str
    def __init__(self, extratoLancamentoList: _Optional[_Iterable[_Union[ExtratoLancamento, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...
