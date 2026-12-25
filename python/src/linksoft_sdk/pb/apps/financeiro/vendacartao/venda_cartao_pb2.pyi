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
    ORIGEM_ARQUIVO: _ClassVar[Origem]
    ORIGEM_AVISO: _ClassVar[Origem]

class Situacao(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SITUACAO_UNSPECIFIED: _ClassVar[Situacao]
    SITUACAO_PENDENTE: _ClassVar[Situacao]
    SITUACAO_CONCILIADA: _ClassVar[Situacao]
    SITUACAO_ACERTADA: _ClassVar[Situacao]
    SITUACAO_CANCELADA: _ClassVar[Situacao]
ORIGEM_UNSPECIFIED: Origem
ORIGEM_ARQUIVO: Origem
ORIGEM_AVISO: Origem
SITUACAO_UNSPECIFIED: Situacao
SITUACAO_PENDENTE: Situacao
SITUACAO_CONCILIADA: Situacao
SITUACAO_ACERTADA: Situacao
SITUACAO_CANCELADA: Situacao

class VendaCartao(_message.Message):
    __slots__ = ("created_at", "updated_at", "user_id", "user_name", "id", "fields", "origem_id", "adquirente_nome", "origem", "situacao", "estabelecimento", "data_hora", "tipo_pagamento", "bandeira", "produto", "parcelas", "valor_bruto", "valor_taxa", "valor_liquido", "recebimentos", "nsu", "codigo_autorizacao", "cartao", "terminal", "transacao_id", "pedido_id", "pedido_numero", "pagamento_id", "movimento_caixa_id", "acerto_id", "adquirente_cnpj", "vendedor_id", "vendedor_nome")
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_ID_FIELD_NUMBER: _ClassVar[int]
    ADQUIRENTE_NOME_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    ESTABELECIMENTO_FIELD_NUMBER: _ClassVar[int]
    DATA_HORA_FIELD_NUMBER: _ClassVar[int]
    TIPO_PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    BANDEIRA_FIELD_NUMBER: _ClassVar[int]
    PRODUTO_FIELD_NUMBER: _ClassVar[int]
    PARCELAS_FIELD_NUMBER: _ClassVar[int]
    VALOR_BRUTO_FIELD_NUMBER: _ClassVar[int]
    VALOR_TAXA_FIELD_NUMBER: _ClassVar[int]
    VALOR_LIQUIDO_FIELD_NUMBER: _ClassVar[int]
    RECEBIMENTOS_FIELD_NUMBER: _ClassVar[int]
    NSU_FIELD_NUMBER: _ClassVar[int]
    CODIGO_AUTORIZACAO_FIELD_NUMBER: _ClassVar[int]
    CARTAO_FIELD_NUMBER: _ClassVar[int]
    TERMINAL_FIELD_NUMBER: _ClassVar[int]
    TRANSACAO_ID_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_ID_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_NUMERO_FIELD_NUMBER: _ClassVar[int]
    PAGAMENTO_ID_FIELD_NUMBER: _ClassVar[int]
    MOVIMENTO_CAIXA_ID_FIELD_NUMBER: _ClassVar[int]
    ACERTO_ID_FIELD_NUMBER: _ClassVar[int]
    ADQUIRENTE_CNPJ_FIELD_NUMBER: _ClassVar[int]
    VENDEDOR_ID_FIELD_NUMBER: _ClassVar[int]
    VENDEDOR_NOME_FIELD_NUMBER: _ClassVar[int]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    fields: _metadata_pb2.BasicFields
    origem_id: str
    adquirente_nome: str
    origem: Origem
    situacao: Situacao
    estabelecimento: str
    data_hora: _timestamp_pb2.Timestamp
    tipo_pagamento: str
    bandeira: str
    produto: str
    parcelas: int
    valor_bruto: float
    valor_taxa: float
    valor_liquido: float
    recebimentos: _containers.RepeatedCompositeFieldContainer[Recebimento]
    nsu: str
    codigo_autorizacao: str
    cartao: str
    terminal: str
    transacao_id: str
    pedido_id: str
    pedido_numero: int
    pagamento_id: str
    movimento_caixa_id: str
    acerto_id: str
    adquirente_cnpj: str
    vendedor_id: str
    vendedor_nome: str
    def __init__(self, created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., origem_id: _Optional[str] = ..., adquirente_nome: _Optional[str] = ..., origem: _Optional[_Union[Origem, str]] = ..., situacao: _Optional[_Union[Situacao, str]] = ..., estabelecimento: _Optional[str] = ..., data_hora: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., tipo_pagamento: _Optional[str] = ..., bandeira: _Optional[str] = ..., produto: _Optional[str] = ..., parcelas: _Optional[int] = ..., valor_bruto: _Optional[float] = ..., valor_taxa: _Optional[float] = ..., valor_liquido: _Optional[float] = ..., recebimentos: _Optional[_Iterable[_Union[Recebimento, _Mapping]]] = ..., nsu: _Optional[str] = ..., codigo_autorizacao: _Optional[str] = ..., cartao: _Optional[str] = ..., terminal: _Optional[str] = ..., transacao_id: _Optional[str] = ..., pedido_id: _Optional[str] = ..., pedido_numero: _Optional[int] = ..., pagamento_id: _Optional[str] = ..., movimento_caixa_id: _Optional[str] = ..., acerto_id: _Optional[str] = ..., adquirente_cnpj: _Optional[str] = ..., vendedor_id: _Optional[str] = ..., vendedor_nome: _Optional[str] = ...) -> None: ...

class Recebimento(_message.Message):
    __slots__ = ("parcela", "valor_bruto", "valor_liquido", "data_prevista")
    PARCELA_FIELD_NUMBER: _ClassVar[int]
    VALOR_BRUTO_FIELD_NUMBER: _ClassVar[int]
    VALOR_LIQUIDO_FIELD_NUMBER: _ClassVar[int]
    DATA_PREVISTA_FIELD_NUMBER: _ClassVar[int]
    parcela: int
    valor_bruto: float
    valor_liquido: float
    data_prevista: _timestamp_pb2.Timestamp
    def __init__(self, parcela: _Optional[int] = ..., valor_bruto: _Optional[float] = ..., valor_liquido: _Optional[float] = ..., data_prevista: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class Acerto(_message.Message):
    __slots__ = ("id", "criado_em", "user_id", "user_name", "data", "usuario_caixa_id", "usuario_caixa_nome", "valor", "tipos", "venda_ids", "movimento_ids", "conta_ids", "desfeito_em", "desfeito_por", "by_cash_withdrawal")
    ID_FIELD_NUMBER: _ClassVar[int]
    CRIADO_EM_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    USUARIO_CAIXA_ID_FIELD_NUMBER: _ClassVar[int]
    USUARIO_CAIXA_NOME_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    TIPOS_FIELD_NUMBER: _ClassVar[int]
    VENDA_IDS_FIELD_NUMBER: _ClassVar[int]
    MOVIMENTO_IDS_FIELD_NUMBER: _ClassVar[int]
    CONTA_IDS_FIELD_NUMBER: _ClassVar[int]
    DESFEITO_EM_FIELD_NUMBER: _ClassVar[int]
    DESFEITO_POR_FIELD_NUMBER: _ClassVar[int]
    BY_CASH_WITHDRAWAL_FIELD_NUMBER: _ClassVar[int]
    id: str
    criado_em: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    data: _timestamp_pb2.Timestamp
    usuario_caixa_id: str
    usuario_caixa_nome: str
    valor: float
    tipos: _containers.RepeatedCompositeFieldContainer[AcertoTipo]
    venda_ids: _containers.RepeatedScalarFieldContainer[str]
    movimento_ids: _containers.RepeatedScalarFieldContainer[str]
    conta_ids: _containers.RepeatedScalarFieldContainer[str]
    desfeito_em: _timestamp_pb2.Timestamp
    desfeito_por: str
    by_cash_withdrawal: bool
    def __init__(self, id: _Optional[str] = ..., criado_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., usuario_caixa_id: _Optional[str] = ..., usuario_caixa_nome: _Optional[str] = ..., valor: _Optional[float] = ..., tipos: _Optional[_Iterable[_Union[AcertoTipo, _Mapping]]] = ..., venda_ids: _Optional[_Iterable[str]] = ..., movimento_ids: _Optional[_Iterable[str]] = ..., conta_ids: _Optional[_Iterable[str]] = ..., desfeito_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., desfeito_por: _Optional[str] = ..., by_cash_withdrawal: _Optional[bool] = ...) -> None: ...

class AcertoTipo(_message.Message):
    __slots__ = ("tipo_pagamento", "valor", "forma_pagamento_id", "forma_pagamento_nome")
    TIPO_PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    FORMA_PAGAMENTO_ID_FIELD_NUMBER: _ClassVar[int]
    FORMA_PAGAMENTO_NOME_FIELD_NUMBER: _ClassVar[int]
    tipo_pagamento: str
    valor: float
    forma_pagamento_id: str
    forma_pagamento_nome: str
    def __init__(self, tipo_pagamento: _Optional[str] = ..., valor: _Optional[float] = ..., forma_pagamento_id: _Optional[str] = ..., forma_pagamento_nome: _Optional[str] = ...) -> None: ...

class GetVendaCartaoRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetVendaCartaoResponse(_message.Message):
    __slots__ = ("venda_cartao",)
    VENDA_CARTAO_FIELD_NUMBER: _ClassVar[int]
    venda_cartao: VendaCartao
    def __init__(self, venda_cartao: _Optional[_Union[VendaCartao, _Mapping]] = ...) -> None: ...

class ListVendaCartaoRequest(_message.Message):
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

class ListVendaCartaoResponse(_message.Message):
    __slots__ = ("venda_cartao_list", "next_page_token")
    VENDA_CARTAO_LIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    venda_cartao_list: _containers.RepeatedCompositeFieldContainer[VendaCartao]
    next_page_token: str
    def __init__(self, venda_cartao_list: _Optional[_Iterable[_Union[VendaCartao, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class ImportaRequest(_message.Message):
    __slots__ = ("arquivo", "arquivo_nome", "adquirente_cnpj", "adquirente_nome")
    ARQUIVO_FIELD_NUMBER: _ClassVar[int]
    ARQUIVO_NOME_FIELD_NUMBER: _ClassVar[int]
    ADQUIRENTE_CNPJ_FIELD_NUMBER: _ClassVar[int]
    ADQUIRENTE_NOME_FIELD_NUMBER: _ClassVar[int]
    arquivo: str
    arquivo_nome: str
    adquirente_cnpj: str
    adquirente_nome: str
    def __init__(self, arquivo: _Optional[str] = ..., arquivo_nome: _Optional[str] = ..., adquirente_cnpj: _Optional[str] = ..., adquirente_nome: _Optional[str] = ...) -> None: ...

class ImportaResponse(_message.Message):
    __slots__ = ("importadas", "repetidas", "canceladas", "ignoradas", "avisos")
    IMPORTADAS_FIELD_NUMBER: _ClassVar[int]
    REPETIDAS_FIELD_NUMBER: _ClassVar[int]
    CANCELADAS_FIELD_NUMBER: _ClassVar[int]
    IGNORADAS_FIELD_NUMBER: _ClassVar[int]
    AVISOS_FIELD_NUMBER: _ClassVar[int]
    importadas: int
    repetidas: int
    canceladas: int
    ignoradas: int
    avisos: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, importadas: _Optional[int] = ..., repetidas: _Optional[int] = ..., canceladas: _Optional[int] = ..., ignoradas: _Optional[int] = ..., avisos: _Optional[_Iterable[str]] = ...) -> None: ...

class ConciliacaoRequest(_message.Message):
    __slots__ = ("data", "adquirente_cnpj", "period_start", "period_end")
    DATA_FIELD_NUMBER: _ClassVar[int]
    ADQUIRENTE_CNPJ_FIELD_NUMBER: _ClassVar[int]
    PERIOD_START_FIELD_NUMBER: _ClassVar[int]
    PERIOD_END_FIELD_NUMBER: _ClassVar[int]
    data: _timestamp_pb2.Timestamp
    adquirente_cnpj: str
    period_start: _timestamp_pb2.Timestamp
    period_end: _timestamp_pb2.Timestamp
    def __init__(self, data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., adquirente_cnpj: _Optional[str] = ..., period_start: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., period_end: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ConciliacaoResponse(_message.Message):
    __slots__ = ("por_tipo", "por_bandeira", "conciliadas", "so_adquirente", "so_caixa", "acertadas", "acertos", "por_terminal")
    POR_TIPO_FIELD_NUMBER: _ClassVar[int]
    POR_BANDEIRA_FIELD_NUMBER: _ClassVar[int]
    CONCILIADAS_FIELD_NUMBER: _ClassVar[int]
    SO_ADQUIRENTE_FIELD_NUMBER: _ClassVar[int]
    SO_CAIXA_FIELD_NUMBER: _ClassVar[int]
    ACERTADAS_FIELD_NUMBER: _ClassVar[int]
    ACERTOS_FIELD_NUMBER: _ClassVar[int]
    POR_TERMINAL_FIELD_NUMBER: _ClassVar[int]
    por_tipo: _containers.RepeatedCompositeFieldContainer[TotalTipo]
    por_bandeira: _containers.RepeatedCompositeFieldContainer[TotalBandeira]
    conciliadas: _containers.RepeatedCompositeFieldContainer[VendaCartao]
    so_adquirente: _containers.RepeatedCompositeFieldContainer[VendaCartao]
    so_caixa: _containers.RepeatedCompositeFieldContainer[RecebimentoCaixa]
    acertadas: _containers.RepeatedCompositeFieldContainer[VendaCartao]
    acertos: _containers.RepeatedCompositeFieldContainer[Acerto]
    por_terminal: _containers.RepeatedCompositeFieldContainer[TotalTerminal]
    def __init__(self, por_tipo: _Optional[_Iterable[_Union[TotalTipo, _Mapping]]] = ..., por_bandeira: _Optional[_Iterable[_Union[TotalBandeira, _Mapping]]] = ..., conciliadas: _Optional[_Iterable[_Union[VendaCartao, _Mapping]]] = ..., so_adquirente: _Optional[_Iterable[_Union[VendaCartao, _Mapping]]] = ..., so_caixa: _Optional[_Iterable[_Union[RecebimentoCaixa, _Mapping]]] = ..., acertadas: _Optional[_Iterable[_Union[VendaCartao, _Mapping]]] = ..., acertos: _Optional[_Iterable[_Union[Acerto, _Mapping]]] = ..., por_terminal: _Optional[_Iterable[_Union[TotalTerminal, _Mapping]]] = ...) -> None: ...

class TotalTerminal(_message.Message):
    __slots__ = ("terminal", "adquirente_nome", "vendedor_nome", "credito", "debito", "pix", "outros", "total", "quantidade", "primeiro_nsu")
    TERMINAL_FIELD_NUMBER: _ClassVar[int]
    ADQUIRENTE_NOME_FIELD_NUMBER: _ClassVar[int]
    VENDEDOR_NOME_FIELD_NUMBER: _ClassVar[int]
    CREDITO_FIELD_NUMBER: _ClassVar[int]
    DEBITO_FIELD_NUMBER: _ClassVar[int]
    PIX_FIELD_NUMBER: _ClassVar[int]
    OUTROS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    QUANTIDADE_FIELD_NUMBER: _ClassVar[int]
    PRIMEIRO_NSU_FIELD_NUMBER: _ClassVar[int]
    terminal: str
    adquirente_nome: str
    vendedor_nome: str
    credito: float
    debito: float
    pix: float
    outros: float
    total: float
    quantidade: int
    primeiro_nsu: str
    def __init__(self, terminal: _Optional[str] = ..., adquirente_nome: _Optional[str] = ..., vendedor_nome: _Optional[str] = ..., credito: _Optional[float] = ..., debito: _Optional[float] = ..., pix: _Optional[float] = ..., outros: _Optional[float] = ..., total: _Optional[float] = ..., quantidade: _Optional[int] = ..., primeiro_nsu: _Optional[str] = ...) -> None: ...

class TotalTipo(_message.Message):
    __slots__ = ("tipo_pagamento", "adquirente", "caixa", "diferenca", "a_acertar", "acertado", "cash_withdrawal", "cash_withdrawal_difference")
    TIPO_PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    ADQUIRENTE_FIELD_NUMBER: _ClassVar[int]
    CAIXA_FIELD_NUMBER: _ClassVar[int]
    DIFERENCA_FIELD_NUMBER: _ClassVar[int]
    A_ACERTAR_FIELD_NUMBER: _ClassVar[int]
    ACERTADO_FIELD_NUMBER: _ClassVar[int]
    CASH_WITHDRAWAL_FIELD_NUMBER: _ClassVar[int]
    CASH_WITHDRAWAL_DIFFERENCE_FIELD_NUMBER: _ClassVar[int]
    tipo_pagamento: str
    adquirente: float
    caixa: float
    diferenca: float
    a_acertar: float
    acertado: float
    cash_withdrawal: float
    cash_withdrawal_difference: float
    def __init__(self, tipo_pagamento: _Optional[str] = ..., adquirente: _Optional[float] = ..., caixa: _Optional[float] = ..., diferenca: _Optional[float] = ..., a_acertar: _Optional[float] = ..., acertado: _Optional[float] = ..., cash_withdrawal: _Optional[float] = ..., cash_withdrawal_difference: _Optional[float] = ...) -> None: ...

class TotalBandeira(_message.Message):
    __slots__ = ("tipo_pagamento", "bandeira", "valor", "quantidade")
    TIPO_PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    BANDEIRA_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    QUANTIDADE_FIELD_NUMBER: _ClassVar[int]
    tipo_pagamento: str
    bandeira: str
    valor: float
    quantidade: int
    def __init__(self, tipo_pagamento: _Optional[str] = ..., bandeira: _Optional[str] = ..., valor: _Optional[float] = ..., quantidade: _Optional[int] = ...) -> None: ...

class RecebimentoCaixa(_message.Message):
    __slots__ = ("movimento_id", "data_hora", "tipo_pagamento", "valor", "descricao", "caixa_nome", "user_name", "doc_number", "forma_pagamento_nome")
    MOVIMENTO_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_HORA_FIELD_NUMBER: _ClassVar[int]
    TIPO_PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    CAIXA_NOME_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    DOC_NUMBER_FIELD_NUMBER: _ClassVar[int]
    FORMA_PAGAMENTO_NOME_FIELD_NUMBER: _ClassVar[int]
    movimento_id: str
    data_hora: _timestamp_pb2.Timestamp
    tipo_pagamento: str
    valor: float
    descricao: str
    caixa_nome: str
    user_name: str
    doc_number: str
    forma_pagamento_nome: str
    def __init__(self, movimento_id: _Optional[str] = ..., data_hora: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., tipo_pagamento: _Optional[str] = ..., valor: _Optional[float] = ..., descricao: _Optional[str] = ..., caixa_nome: _Optional[str] = ..., user_name: _Optional[str] = ..., doc_number: _Optional[str] = ..., forma_pagamento_nome: _Optional[str] = ...) -> None: ...

class AcertaRequest(_message.Message):
    __slots__ = ("data", "usuario_caixa_id", "usuario_caixa_nome", "venda_ids", "formas", "by_cash_withdrawal")
    DATA_FIELD_NUMBER: _ClassVar[int]
    USUARIO_CAIXA_ID_FIELD_NUMBER: _ClassVar[int]
    USUARIO_CAIXA_NOME_FIELD_NUMBER: _ClassVar[int]
    VENDA_IDS_FIELD_NUMBER: _ClassVar[int]
    FORMAS_FIELD_NUMBER: _ClassVar[int]
    BY_CASH_WITHDRAWAL_FIELD_NUMBER: _ClassVar[int]
    data: _timestamp_pb2.Timestamp
    usuario_caixa_id: str
    usuario_caixa_nome: str
    venda_ids: _containers.RepeatedScalarFieldContainer[str]
    formas: _containers.RepeatedCompositeFieldContainer[AcertoTipo]
    by_cash_withdrawal: bool
    def __init__(self, data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., usuario_caixa_id: _Optional[str] = ..., usuario_caixa_nome: _Optional[str] = ..., venda_ids: _Optional[_Iterable[str]] = ..., formas: _Optional[_Iterable[_Union[AcertoTipo, _Mapping]]] = ..., by_cash_withdrawal: _Optional[bool] = ...) -> None: ...

class AcertaResponse(_message.Message):
    __slots__ = ("acerto",)
    ACERTO_FIELD_NUMBER: _ClassVar[int]
    acerto: Acerto
    def __init__(self, acerto: _Optional[_Union[Acerto, _Mapping]] = ...) -> None: ...

class DesfazAcertoRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class DesfazAcertoResponse(_message.Message):
    __slots__ = ("acerto",)
    ACERTO_FIELD_NUMBER: _ClassVar[int]
    acerto: Acerto
    def __init__(self, acerto: _Optional[_Union[Acerto, _Mapping]] = ...) -> None: ...

class WebhooksRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class Webhook(_message.Message):
    __slots__ = ("adquirente_nome", "url", "instrucao")
    ADQUIRENTE_NOME_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    INSTRUCAO_FIELD_NUMBER: _ClassVar[int]
    adquirente_nome: str
    url: str
    instrucao: str
    def __init__(self, adquirente_nome: _Optional[str] = ..., url: _Optional[str] = ..., instrucao: _Optional[str] = ...) -> None: ...

class WebhooksResponse(_message.Message):
    __slots__ = ("webhooks",)
    WEBHOOKS_FIELD_NUMBER: _ClassVar[int]
    webhooks: _containers.RepeatedCompositeFieldContainer[Webhook]
    def __init__(self, webhooks: _Optional[_Iterable[_Union[Webhook, _Mapping]]] = ...) -> None: ...
