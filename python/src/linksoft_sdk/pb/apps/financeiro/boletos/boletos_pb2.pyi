import datetime

from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.apps.report import report_pb2 as _report_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Endereco(_message.Message):
    __slots__ = ("logradouro", "numero", "complemento", "bairro", "cidade", "uf", "cep")
    LOGRADOURO_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    COMPLEMENTO_FIELD_NUMBER: _ClassVar[int]
    BAIRRO_FIELD_NUMBER: _ClassVar[int]
    CIDADE_FIELD_NUMBER: _ClassVar[int]
    UF_FIELD_NUMBER: _ClassVar[int]
    CEP_FIELD_NUMBER: _ClassVar[int]
    logradouro: str
    numero: str
    complemento: str
    bairro: str
    cidade: str
    uf: str
    cep: str
    def __init__(self, logradouro: _Optional[str] = ..., numero: _Optional[str] = ..., complemento: _Optional[str] = ..., bairro: _Optional[str] = ..., cidade: _Optional[str] = ..., uf: _Optional[str] = ..., cep: _Optional[str] = ...) -> None: ...

class Ocorrencia(_message.Message):
    __slots__ = ("data", "origem", "codigo", "descricao", "motivos", "user_name", "data_ocorrencia")
    DATA_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_FIELD_NUMBER: _ClassVar[int]
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    MOTIVOS_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    DATA_OCORRENCIA_FIELD_NUMBER: _ClassVar[int]
    data: _timestamp_pb2.Timestamp
    origem: str
    codigo: str
    descricao: str
    motivos: _containers.RepeatedScalarFieldContainer[str]
    user_name: str
    data_ocorrencia: _timestamp_pb2.Timestamp
    def __init__(self, data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., origem: _Optional[str] = ..., codigo: _Optional[str] = ..., descricao: _Optional[str] = ..., motivos: _Optional[_Iterable[str]] = ..., user_name: _Optional[str] = ..., data_ocorrencia: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class Boleto(_message.Message):
    __slots__ = ("created_at", "updated_at", "user_id", "user_name", "id", "carteira_id", "carteira_nome", "banco_codigo", "conta_id", "conta_num_documento", "pessoa_id", "pessoa_nome", "pessoa_cpf_cnpj", "pessoa_endereco", "nosso_numero", "nosso_numero_digito", "nosso_numero_impressao", "numero_documento", "vencimento", "data_emissao", "valor", "codigo_barras", "linha_digitavel", "situacao", "ocorrencia_pendente", "remessa_numero", "remessa_data", "valor_pago", "valor_juros", "valor_desconto", "valor_tarifa", "data_pagamento", "data_credito", "pagamento_id", "historico", "motivo_cancelamento", "juros_mes_percentual", "multa_percentual", "dias_protesto", "instrucoes", "especie_doc", "aceite", "dias_baixa", "agencia_codigo_beneficiario", "local_pagamento", "carteira_codigo", "origem", "numero")
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    CARTEIRA_ID_FIELD_NUMBER: _ClassVar[int]
    CARTEIRA_NOME_FIELD_NUMBER: _ClassVar[int]
    BANCO_CODIGO_FIELD_NUMBER: _ClassVar[int]
    CONTA_ID_FIELD_NUMBER: _ClassVar[int]
    CONTA_NUM_DOCUMENTO_FIELD_NUMBER: _ClassVar[int]
    PESSOA_ID_FIELD_NUMBER: _ClassVar[int]
    PESSOA_NOME_FIELD_NUMBER: _ClassVar[int]
    PESSOA_CPF_CNPJ_FIELD_NUMBER: _ClassVar[int]
    PESSOA_ENDERECO_FIELD_NUMBER: _ClassVar[int]
    NOSSO_NUMERO_FIELD_NUMBER: _ClassVar[int]
    NOSSO_NUMERO_DIGITO_FIELD_NUMBER: _ClassVar[int]
    NOSSO_NUMERO_IMPRESSAO_FIELD_NUMBER: _ClassVar[int]
    NUMERO_DOCUMENTO_FIELD_NUMBER: _ClassVar[int]
    VENCIMENTO_FIELD_NUMBER: _ClassVar[int]
    DATA_EMISSAO_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    CODIGO_BARRAS_FIELD_NUMBER: _ClassVar[int]
    LINHA_DIGITAVEL_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    OCORRENCIA_PENDENTE_FIELD_NUMBER: _ClassVar[int]
    REMESSA_NUMERO_FIELD_NUMBER: _ClassVar[int]
    REMESSA_DATA_FIELD_NUMBER: _ClassVar[int]
    VALOR_PAGO_FIELD_NUMBER: _ClassVar[int]
    VALOR_JUROS_FIELD_NUMBER: _ClassVar[int]
    VALOR_DESCONTO_FIELD_NUMBER: _ClassVar[int]
    VALOR_TARIFA_FIELD_NUMBER: _ClassVar[int]
    DATA_PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    DATA_CREDITO_FIELD_NUMBER: _ClassVar[int]
    PAGAMENTO_ID_FIELD_NUMBER: _ClassVar[int]
    HISTORICO_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_CANCELAMENTO_FIELD_NUMBER: _ClassVar[int]
    JUROS_MES_PERCENTUAL_FIELD_NUMBER: _ClassVar[int]
    MULTA_PERCENTUAL_FIELD_NUMBER: _ClassVar[int]
    DIAS_PROTESTO_FIELD_NUMBER: _ClassVar[int]
    INSTRUCOES_FIELD_NUMBER: _ClassVar[int]
    ESPECIE_DOC_FIELD_NUMBER: _ClassVar[int]
    ACEITE_FIELD_NUMBER: _ClassVar[int]
    DIAS_BAIXA_FIELD_NUMBER: _ClassVar[int]
    AGENCIA_CODIGO_BENEFICIARIO_FIELD_NUMBER: _ClassVar[int]
    LOCAL_PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    CARTEIRA_CODIGO_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    carteira_id: str
    carteira_nome: str
    banco_codigo: str
    conta_id: str
    conta_num_documento: str
    pessoa_id: str
    pessoa_nome: str
    pessoa_cpf_cnpj: str
    pessoa_endereco: Endereco
    nosso_numero: str
    nosso_numero_digito: str
    nosso_numero_impressao: str
    numero_documento: str
    vencimento: _timestamp_pb2.Timestamp
    data_emissao: _timestamp_pb2.Timestamp
    valor: float
    codigo_barras: str
    linha_digitavel: str
    situacao: str
    ocorrencia_pendente: str
    remessa_numero: int
    remessa_data: _timestamp_pb2.Timestamp
    valor_pago: float
    valor_juros: float
    valor_desconto: float
    valor_tarifa: float
    data_pagamento: _timestamp_pb2.Timestamp
    data_credito: _timestamp_pb2.Timestamp
    pagamento_id: str
    historico: _containers.RepeatedCompositeFieldContainer[Ocorrencia]
    motivo_cancelamento: str
    juros_mes_percentual: float
    multa_percentual: float
    dias_protesto: int
    instrucoes: _containers.RepeatedScalarFieldContainer[str]
    especie_doc: str
    aceite: bool
    dias_baixa: int
    agencia_codigo_beneficiario: str
    local_pagamento: str
    carteira_codigo: str
    origem: str
    numero: int
    def __init__(self, created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., carteira_id: _Optional[str] = ..., carteira_nome: _Optional[str] = ..., banco_codigo: _Optional[str] = ..., conta_id: _Optional[str] = ..., conta_num_documento: _Optional[str] = ..., pessoa_id: _Optional[str] = ..., pessoa_nome: _Optional[str] = ..., pessoa_cpf_cnpj: _Optional[str] = ..., pessoa_endereco: _Optional[_Union[Endereco, _Mapping]] = ..., nosso_numero: _Optional[str] = ..., nosso_numero_digito: _Optional[str] = ..., nosso_numero_impressao: _Optional[str] = ..., numero_documento: _Optional[str] = ..., vencimento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., data_emissao: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., valor: _Optional[float] = ..., codigo_barras: _Optional[str] = ..., linha_digitavel: _Optional[str] = ..., situacao: _Optional[str] = ..., ocorrencia_pendente: _Optional[str] = ..., remessa_numero: _Optional[int] = ..., remessa_data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., valor_pago: _Optional[float] = ..., valor_juros: _Optional[float] = ..., valor_desconto: _Optional[float] = ..., valor_tarifa: _Optional[float] = ..., data_pagamento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., data_credito: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., pagamento_id: _Optional[str] = ..., historico: _Optional[_Iterable[_Union[Ocorrencia, _Mapping]]] = ..., motivo_cancelamento: _Optional[str] = ..., juros_mes_percentual: _Optional[float] = ..., multa_percentual: _Optional[float] = ..., dias_protesto: _Optional[int] = ..., instrucoes: _Optional[_Iterable[str]] = ..., especie_doc: _Optional[str] = ..., aceite: _Optional[bool] = ..., dias_baixa: _Optional[int] = ..., agencia_codigo_beneficiario: _Optional[str] = ..., local_pagamento: _Optional[str] = ..., carteira_codigo: _Optional[str] = ..., origem: _Optional[str] = ..., numero: _Optional[int] = ...) -> None: ...

class DeleteBoletoRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteBoletoResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetBoletoRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetBoletoResponse(_message.Message):
    __slots__ = ("boleto",)
    BOLETO_FIELD_NUMBER: _ClassVar[int]
    boleto: Boleto
    def __init__(self, boleto: _Optional[_Union[Boleto, _Mapping]] = ...) -> None: ...

class ListBoletoRequest(_message.Message):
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

class ListBoletoResponse(_message.Message):
    __slots__ = ("boletoList", "next_page_token")
    BOLETOLIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    boletoList: _containers.RepeatedCompositeFieldContainer[Boleto]
    next_page_token: str
    def __init__(self, boletoList: _Optional[_Iterable[_Union[Boleto, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class GerarRequest(_message.Message):
    __slots__ = ("conta_ids", "carteira_id")
    CONTA_IDS_FIELD_NUMBER: _ClassVar[int]
    CARTEIRA_ID_FIELD_NUMBER: _ClassVar[int]
    conta_ids: _containers.RepeatedScalarFieldContainer[str]
    carteira_id: str
    def __init__(self, conta_ids: _Optional[_Iterable[str]] = ..., carteira_id: _Optional[str] = ...) -> None: ...

class GerarResponse(_message.Message):
    __slots__ = ("boletos", "erros")
    BOLETOS_FIELD_NUMBER: _ClassVar[int]
    ERROS_FIELD_NUMBER: _ClassVar[int]
    boletos: _containers.RepeatedCompositeFieldContainer[Boleto]
    erros: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, boletos: _Optional[_Iterable[_Union[Boleto, _Mapping]]] = ..., erros: _Optional[_Iterable[str]] = ...) -> None: ...

class GerarAvulsoRequest(_message.Message):
    __slots__ = ("carteira_id", "pessoa_id", "valor", "vencimento", "numero_documento", "descricao", "juros_mes_percentual", "multa_percentual")
    CARTEIRA_ID_FIELD_NUMBER: _ClassVar[int]
    PESSOA_ID_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    VENCIMENTO_FIELD_NUMBER: _ClassVar[int]
    NUMERO_DOCUMENTO_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    JUROS_MES_PERCENTUAL_FIELD_NUMBER: _ClassVar[int]
    MULTA_PERCENTUAL_FIELD_NUMBER: _ClassVar[int]
    carteira_id: str
    pessoa_id: str
    valor: float
    vencimento: _timestamp_pb2.Timestamp
    numero_documento: str
    descricao: str
    juros_mes_percentual: float
    multa_percentual: float
    def __init__(self, carteira_id: _Optional[str] = ..., pessoa_id: _Optional[str] = ..., valor: _Optional[float] = ..., vencimento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., numero_documento: _Optional[str] = ..., descricao: _Optional[str] = ..., juros_mes_percentual: _Optional[float] = ..., multa_percentual: _Optional[float] = ...) -> None: ...

class GerarAvulsoResponse(_message.Message):
    __slots__ = ("boleto", "conta_id")
    BOLETO_FIELD_NUMBER: _ClassVar[int]
    CONTA_ID_FIELD_NUMBER: _ClassVar[int]
    boleto: Boleto
    conta_id: str
    def __init__(self, boleto: _Optional[_Union[Boleto, _Mapping]] = ..., conta_id: _Optional[str] = ...) -> None: ...

class ImprimirRequest(_message.Message):
    __slots__ = ("ids",)
    IDS_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, ids: _Optional[_Iterable[str]] = ...) -> None: ...

class ImprimirResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _report_pb2.Response
    def __init__(self, response: _Optional[_Union[_report_pb2.Response, _Mapping]] = ...) -> None: ...

class GerarRemessaRequest(_message.Message):
    __slots__ = ("carteira_id", "boleto_ids")
    CARTEIRA_ID_FIELD_NUMBER: _ClassVar[int]
    BOLETO_IDS_FIELD_NUMBER: _ClassVar[int]
    carteira_id: str
    boleto_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, carteira_id: _Optional[str] = ..., boleto_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class Remessa(_message.Message):
    __slots__ = ("carteira_id", "carteira_nome", "numero", "nome_arquivo", "conteudo_base64", "quantidade", "boletos")
    CARTEIRA_ID_FIELD_NUMBER: _ClassVar[int]
    CARTEIRA_NOME_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    NOME_ARQUIVO_FIELD_NUMBER: _ClassVar[int]
    CONTEUDO_BASE64_FIELD_NUMBER: _ClassVar[int]
    QUANTIDADE_FIELD_NUMBER: _ClassVar[int]
    BOLETOS_FIELD_NUMBER: _ClassVar[int]
    carteira_id: str
    carteira_nome: str
    numero: int
    nome_arquivo: str
    conteudo_base64: str
    quantidade: int
    boletos: _containers.RepeatedCompositeFieldContainer[Boleto]
    def __init__(self, carteira_id: _Optional[str] = ..., carteira_nome: _Optional[str] = ..., numero: _Optional[int] = ..., nome_arquivo: _Optional[str] = ..., conteudo_base64: _Optional[str] = ..., quantidade: _Optional[int] = ..., boletos: _Optional[_Iterable[_Union[Boleto, _Mapping]]] = ...) -> None: ...

class GerarRemessaResponse(_message.Message):
    __slots__ = ("remessas",)
    REMESSAS_FIELD_NUMBER: _ClassVar[int]
    remessas: _containers.RepeatedCompositeFieldContainer[Remessa]
    def __init__(self, remessas: _Optional[_Iterable[_Union[Remessa, _Mapping]]] = ...) -> None: ...

class ProcessarRetornoRequest(_message.Message):
    __slots__ = ("file_name", "file_content")
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    FILE_CONTENT_FIELD_NUMBER: _ClassVar[int]
    file_name: str
    file_content: str
    def __init__(self, file_name: _Optional[str] = ..., file_content: _Optional[str] = ...) -> None: ...

class RetornoItem(_message.Message):
    __slots__ = ("boleto_id", "nosso_numero", "seu_numero", "codigo_ocorrencia", "descricao", "motivos", "valor_pago", "data_ocorrencia", "resultado", "mensagem")
    BOLETO_ID_FIELD_NUMBER: _ClassVar[int]
    NOSSO_NUMERO_FIELD_NUMBER: _ClassVar[int]
    SEU_NUMERO_FIELD_NUMBER: _ClassVar[int]
    CODIGO_OCORRENCIA_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    MOTIVOS_FIELD_NUMBER: _ClassVar[int]
    VALOR_PAGO_FIELD_NUMBER: _ClassVar[int]
    DATA_OCORRENCIA_FIELD_NUMBER: _ClassVar[int]
    RESULTADO_FIELD_NUMBER: _ClassVar[int]
    MENSAGEM_FIELD_NUMBER: _ClassVar[int]
    boleto_id: str
    nosso_numero: str
    seu_numero: str
    codigo_ocorrencia: str
    descricao: str
    motivos: _containers.RepeatedScalarFieldContainer[str]
    valor_pago: float
    data_ocorrencia: _timestamp_pb2.Timestamp
    resultado: str
    mensagem: str
    def __init__(self, boleto_id: _Optional[str] = ..., nosso_numero: _Optional[str] = ..., seu_numero: _Optional[str] = ..., codigo_ocorrencia: _Optional[str] = ..., descricao: _Optional[str] = ..., motivos: _Optional[_Iterable[str]] = ..., valor_pago: _Optional[float] = ..., data_ocorrencia: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., resultado: _Optional[str] = ..., mensagem: _Optional[str] = ...) -> None: ...

class ProcessarRetornoResponse(_message.Message):
    __slots__ = ("banco_codigo", "layout", "data_arquivo", "itens", "pagos", "nao_encontrados")
    BANCO_CODIGO_FIELD_NUMBER: _ClassVar[int]
    LAYOUT_FIELD_NUMBER: _ClassVar[int]
    DATA_ARQUIVO_FIELD_NUMBER: _ClassVar[int]
    ITENS_FIELD_NUMBER: _ClassVar[int]
    PAGOS_FIELD_NUMBER: _ClassVar[int]
    NAO_ENCONTRADOS_FIELD_NUMBER: _ClassVar[int]
    banco_codigo: str
    layout: int
    data_arquivo: _timestamp_pb2.Timestamp
    itens: _containers.RepeatedCompositeFieldContainer[RetornoItem]
    pagos: int
    nao_encontrados: int
    def __init__(self, banco_codigo: _Optional[str] = ..., layout: _Optional[int] = ..., data_arquivo: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., itens: _Optional[_Iterable[_Union[RetornoItem, _Mapping]]] = ..., pagos: _Optional[int] = ..., nao_encontrados: _Optional[int] = ...) -> None: ...

class CancelarRequest(_message.Message):
    __slots__ = ("id", "motivo")
    ID_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_FIELD_NUMBER: _ClassVar[int]
    id: str
    motivo: str
    def __init__(self, id: _Optional[str] = ..., motivo: _Optional[str] = ...) -> None: ...

class CancelarResponse(_message.Message):
    __slots__ = ("boleto",)
    BOLETO_FIELD_NUMBER: _ClassVar[int]
    boleto: Boleto
    def __init__(self, boleto: _Optional[_Union[Boleto, _Mapping]] = ...) -> None: ...

class ReportRequest(_message.Message):
    __slots__ = ("list_request", "tipo_relatorio")
    LIST_REQUEST_FIELD_NUMBER: _ClassVar[int]
    TIPO_RELATORIO_FIELD_NUMBER: _ClassVar[int]
    list_request: ListBoletoRequest
    tipo_relatorio: str
    def __init__(self, list_request: _Optional[_Union[ListBoletoRequest, _Mapping]] = ..., tipo_relatorio: _Optional[str] = ...) -> None: ...

class ReportResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _report_pb2.Response
    def __init__(self, response: _Optional[_Union[_report_pb2.Response, _Mapping]] = ...) -> None: ...
