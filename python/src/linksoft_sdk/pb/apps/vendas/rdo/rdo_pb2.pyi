import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from linksoft_sdk.pb.apps.report import report_pb2 as _report_pb2
from linksoft_sdk.pb.apps.filemanager import filemanager_pb2 as _filemanager_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class RdoStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RDO_STATUS_UNSPECIFIED: _ClassVar[RdoStatus]
    RDO_STATUS_RASCUNHO: _ClassVar[RdoStatus]
    RDO_STATUS_FINALIZADO: _ClassVar[RdoStatus]
    RDO_STATUS_ASSINADO: _ClassVar[RdoStatus]

class SituacaoServico(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SITUACAO_SERVICO_UNSPECIFIED: _ClassVar[SituacaoServico]
    SITUACAO_SERVICO_EM_ANDAMENTO: _ClassVar[SituacaoServico]
    SITUACAO_SERVICO_PARCIAL: _ClassVar[SituacaoServico]
    SITUACAO_SERVICO_CONCLUIDO: _ClassVar[SituacaoServico]
    SITUACAO_SERVICO_IMPEDIDO: _ClassVar[SituacaoServico]
RDO_STATUS_UNSPECIFIED: RdoStatus
RDO_STATUS_RASCUNHO: RdoStatus
RDO_STATUS_FINALIZADO: RdoStatus
RDO_STATUS_ASSINADO: RdoStatus
SITUACAO_SERVICO_UNSPECIFIED: SituacaoServico
SITUACAO_SERVICO_EM_ANDAMENTO: SituacaoServico
SITUACAO_SERVICO_PARCIAL: SituacaoServico
SITUACAO_SERVICO_CONCLUIDO: SituacaoServico
SITUACAO_SERVICO_IMPEDIDO: SituacaoServico

class Rdo(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "fields", "pedido_id", "pedido_numero", "numero", "codigo", "status", "situacao_servico", "data_execucao", "servico_realizado", "impedimentos", "equipe", "total_minutos", "horas50_minutos", "horas100_minutos", "noturno_minutos", "horas_normais_minutos", "pessoa", "local", "files", "finalizado_em", "finalizado_por", "assinatura", "lancamento")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_ID_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_NUMERO_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_SERVICO_FIELD_NUMBER: _ClassVar[int]
    DATA_EXECUCAO_FIELD_NUMBER: _ClassVar[int]
    SERVICO_REALIZADO_FIELD_NUMBER: _ClassVar[int]
    IMPEDIMENTOS_FIELD_NUMBER: _ClassVar[int]
    EQUIPE_FIELD_NUMBER: _ClassVar[int]
    TOTAL_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    HORAS50_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    HORAS100_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    NOTURNO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    HORAS_NORMAIS_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    PESSOA_FIELD_NUMBER: _ClassVar[int]
    LOCAL_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    FINALIZADO_EM_FIELD_NUMBER: _ClassVar[int]
    FINALIZADO_POR_FIELD_NUMBER: _ClassVar[int]
    ASSINATURA_FIELD_NUMBER: _ClassVar[int]
    LANCAMENTO_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    fields: _metadata_pb2.BasicFields
    pedido_id: str
    pedido_numero: int
    numero: int
    codigo: str
    status: RdoStatus
    situacao_servico: SituacaoServico
    data_execucao: _timestamp_pb2.Timestamp
    servico_realizado: str
    impedimentos: str
    equipe: _containers.RepeatedCompositeFieldContainer[RdoEquipe]
    total_minutos: int
    horas50_minutos: int
    horas100_minutos: int
    noturno_minutos: int
    horas_normais_minutos: int
    pessoa: RdoPessoa
    local: RdoLocal
    files: _containers.RepeatedCompositeFieldContainer[_filemanager_pb2.File]
    finalizado_em: _timestamp_pb2.Timestamp
    finalizado_por: str
    assinatura: RdoAssinatura
    lancamento: RdoLancamento
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., pedido_id: _Optional[str] = ..., pedido_numero: _Optional[int] = ..., numero: _Optional[int] = ..., codigo: _Optional[str] = ..., status: _Optional[_Union[RdoStatus, str]] = ..., situacao_servico: _Optional[_Union[SituacaoServico, str]] = ..., data_execucao: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., servico_realizado: _Optional[str] = ..., impedimentos: _Optional[str] = ..., equipe: _Optional[_Iterable[_Union[RdoEquipe, _Mapping]]] = ..., total_minutos: _Optional[int] = ..., horas50_minutos: _Optional[int] = ..., horas100_minutos: _Optional[int] = ..., noturno_minutos: _Optional[int] = ..., horas_normais_minutos: _Optional[int] = ..., pessoa: _Optional[_Union[RdoPessoa, _Mapping]] = ..., local: _Optional[_Union[RdoLocal, _Mapping]] = ..., files: _Optional[_Iterable[_Union[_filemanager_pb2.File, _Mapping]]] = ..., finalizado_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., finalizado_por: _Optional[str] = ..., assinatura: _Optional[_Union[RdoAssinatura, _Mapping]] = ..., lancamento: _Optional[_Union[RdoLancamento, _Mapping]] = ...) -> None: ...

class RdoLancamento(_message.Message):
    __slots__ = ("id", "lancado_em", "lancado_por", "servicos_ids")
    ID_FIELD_NUMBER: _ClassVar[int]
    LANCADO_EM_FIELD_NUMBER: _ClassVar[int]
    LANCADO_POR_FIELD_NUMBER: _ClassVar[int]
    SERVICOS_IDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    lancado_em: _timestamp_pb2.Timestamp
    lancado_por: str
    servicos_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., lancado_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., lancado_por: _Optional[str] = ..., servicos_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class RdoEquipe(_message.Message):
    __slots__ = ("id", "pessoa_id", "pessoa_nome", "funcao", "entrada", "saida", "intervalo_minutos", "total_minutos", "horas50_minutos", "horas100_minutos", "noturno_minutos", "observacao", "horas_normais_minutos")
    ID_FIELD_NUMBER: _ClassVar[int]
    PESSOA_ID_FIELD_NUMBER: _ClassVar[int]
    PESSOA_NOME_FIELD_NUMBER: _ClassVar[int]
    FUNCAO_FIELD_NUMBER: _ClassVar[int]
    ENTRADA_FIELD_NUMBER: _ClassVar[int]
    SAIDA_FIELD_NUMBER: _ClassVar[int]
    INTERVALO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    HORAS50_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    HORAS100_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    NOTURNO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    OBSERVACAO_FIELD_NUMBER: _ClassVar[int]
    HORAS_NORMAIS_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    id: str
    pessoa_id: str
    pessoa_nome: str
    funcao: str
    entrada: _timestamp_pb2.Timestamp
    saida: _timestamp_pb2.Timestamp
    intervalo_minutos: int
    total_minutos: int
    horas50_minutos: int
    horas100_minutos: int
    noturno_minutos: int
    observacao: str
    horas_normais_minutos: int
    def __init__(self, id: _Optional[str] = ..., pessoa_id: _Optional[str] = ..., pessoa_nome: _Optional[str] = ..., funcao: _Optional[str] = ..., entrada: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., saida: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., intervalo_minutos: _Optional[int] = ..., total_minutos: _Optional[int] = ..., horas50_minutos: _Optional[int] = ..., horas100_minutos: _Optional[int] = ..., noturno_minutos: _Optional[int] = ..., observacao: _Optional[str] = ..., horas_normais_minutos: _Optional[int] = ...) -> None: ...

class RdoPessoa(_message.Message):
    __slots__ = ("id", "nome", "cpf_cnpj", "endereco", "numero", "bairro", "cidade", "uf", "cep", "telefone", "email")
    ID_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    CPF_CNPJ_FIELD_NUMBER: _ClassVar[int]
    ENDERECO_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    BAIRRO_FIELD_NUMBER: _ClassVar[int]
    CIDADE_FIELD_NUMBER: _ClassVar[int]
    UF_FIELD_NUMBER: _ClassVar[int]
    CEP_FIELD_NUMBER: _ClassVar[int]
    TELEFONE_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    id: str
    nome: str
    cpf_cnpj: str
    endereco: str
    numero: str
    bairro: str
    cidade: str
    uf: str
    cep: str
    telefone: str
    email: str
    def __init__(self, id: _Optional[str] = ..., nome: _Optional[str] = ..., cpf_cnpj: _Optional[str] = ..., endereco: _Optional[str] = ..., numero: _Optional[str] = ..., bairro: _Optional[str] = ..., cidade: _Optional[str] = ..., uf: _Optional[str] = ..., cep: _Optional[str] = ..., telefone: _Optional[str] = ..., email: _Optional[str] = ...) -> None: ...

class RdoLocal(_message.Message):
    __slots__ = ("unidade", "setor_solicitante", "responsavel_local", "servico_contratado", "solicitante")
    UNIDADE_FIELD_NUMBER: _ClassVar[int]
    SETOR_SOLICITANTE_FIELD_NUMBER: _ClassVar[int]
    RESPONSAVEL_LOCAL_FIELD_NUMBER: _ClassVar[int]
    SERVICO_CONTRATADO_FIELD_NUMBER: _ClassVar[int]
    SOLICITANTE_FIELD_NUMBER: _ClassVar[int]
    unidade: str
    setor_solicitante: str
    responsavel_local: str
    servico_contratado: str
    solicitante: str
    def __init__(self, unidade: _Optional[str] = ..., setor_solicitante: _Optional[str] = ..., responsavel_local: _Optional[str] = ..., servico_contratado: _Optional[str] = ..., solicitante: _Optional[str] = ...) -> None: ...

class RdoAssinatura(_message.Message):
    __slots__ = ("envelope_id", "codigo_verificacao", "concluido_em", "signatarios", "documento_file_id", "documento_link", "link_verificacao")
    ENVELOPE_ID_FIELD_NUMBER: _ClassVar[int]
    CODIGO_VERIFICACAO_FIELD_NUMBER: _ClassVar[int]
    CONCLUIDO_EM_FIELD_NUMBER: _ClassVar[int]
    SIGNATARIOS_FIELD_NUMBER: _ClassVar[int]
    DOCUMENTO_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    DOCUMENTO_LINK_FIELD_NUMBER: _ClassVar[int]
    LINK_VERIFICACAO_FIELD_NUMBER: _ClassVar[int]
    envelope_id: str
    codigo_verificacao: str
    concluido_em: _timestamp_pb2.Timestamp
    signatarios: _containers.RepeatedCompositeFieldContainer[RdoSignatario]
    documento_file_id: str
    documento_link: str
    link_verificacao: str
    def __init__(self, envelope_id: _Optional[str] = ..., codigo_verificacao: _Optional[str] = ..., concluido_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., signatarios: _Optional[_Iterable[_Union[RdoSignatario, _Mapping]]] = ..., documento_file_id: _Optional[str] = ..., documento_link: _Optional[str] = ..., link_verificacao: _Optional[str] = ...) -> None: ...

class RdoSignatario(_message.Message):
    __slots__ = ("nome", "cpf", "papel", "assinado_em", "tipo", "nome_digitado", "imagem_file_id")
    NOME_FIELD_NUMBER: _ClassVar[int]
    CPF_FIELD_NUMBER: _ClassVar[int]
    PAPEL_FIELD_NUMBER: _ClassVar[int]
    ASSINADO_EM_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    NOME_DIGITADO_FIELD_NUMBER: _ClassVar[int]
    IMAGEM_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    nome: str
    cpf: str
    papel: str
    assinado_em: _timestamp_pb2.Timestamp
    tipo: str
    nome_digitado: str
    imagem_file_id: str
    def __init__(self, nome: _Optional[str] = ..., cpf: _Optional[str] = ..., papel: _Optional[str] = ..., assinado_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., tipo: _Optional[str] = ..., nome_digitado: _Optional[str] = ..., imagem_file_id: _Optional[str] = ...) -> None: ...

class CreateRdoRequest(_message.Message):
    __slots__ = ("rdo",)
    RDO_FIELD_NUMBER: _ClassVar[int]
    rdo: Rdo
    def __init__(self, rdo: _Optional[_Union[Rdo, _Mapping]] = ...) -> None: ...

class CreateRdoResponse(_message.Message):
    __slots__ = ("rdo",)
    RDO_FIELD_NUMBER: _ClassVar[int]
    rdo: Rdo
    def __init__(self, rdo: _Optional[_Union[Rdo, _Mapping]] = ...) -> None: ...

class UpdateRdoRequest(_message.Message):
    __slots__ = ("id", "rdo", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    RDO_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    rdo: Rdo
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., rdo: _Optional[_Union[Rdo, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateRdoResponse(_message.Message):
    __slots__ = ("rdo",)
    RDO_FIELD_NUMBER: _ClassVar[int]
    rdo: Rdo
    def __init__(self, rdo: _Optional[_Union[Rdo, _Mapping]] = ...) -> None: ...

class DeleteRdoRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteRdoResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetRdoRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetRdoResponse(_message.Message):
    __slots__ = ("rdo",)
    RDO_FIELD_NUMBER: _ClassVar[int]
    rdo: Rdo
    def __init__(self, rdo: _Optional[_Union[Rdo, _Mapping]] = ...) -> None: ...

class ListRdoRequest(_message.Message):
    __slots__ = ("ids", "pedido_id", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_ID_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    pedido_id: str
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., pedido_id: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListRdoResponse(_message.Message):
    __slots__ = ("rdo_list",)
    RDO_LIST_FIELD_NUMBER: _ClassVar[int]
    rdo_list: _containers.RepeatedCompositeFieldContainer[Rdo]
    def __init__(self, rdo_list: _Optional[_Iterable[_Union[Rdo, _Mapping]]] = ...) -> None: ...

class FinalizarRdoRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class FinalizarRdoResponse(_message.Message):
    __slots__ = ("rdo",)
    RDO_FIELD_NUMBER: _ClassVar[int]
    rdo: Rdo
    def __init__(self, rdo: _Optional[_Union[Rdo, _Mapping]] = ...) -> None: ...

class ReabrirRdoRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class ReabrirRdoResponse(_message.Message):
    __slots__ = ("rdo",)
    RDO_FIELD_NUMBER: _ClassVar[int]
    rdo: Rdo
    def __init__(self, rdo: _Optional[_Union[Rdo, _Mapping]] = ...) -> None: ...

class PrintRdoRequest(_message.Message):
    __slots__ = ("ids", "modelo")
    IDS_FIELD_NUMBER: _ClassVar[int]
    MODELO_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    modelo: str
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., modelo: _Optional[str] = ...) -> None: ...

class PrintRdoResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _report_pb2.Response
    def __init__(self, response: _Optional[_Union[_report_pb2.Response, _Mapping]] = ...) -> None: ...

class ReportRdoRequest(_message.Message):
    __slots__ = ("list_rdo_request", "tipo_relatorio")
    LIST_RDO_REQUEST_FIELD_NUMBER: _ClassVar[int]
    TIPO_RELATORIO_FIELD_NUMBER: _ClassVar[int]
    list_rdo_request: ListRdoRequest
    tipo_relatorio: str
    def __init__(self, list_rdo_request: _Optional[_Union[ListRdoRequest, _Mapping]] = ..., tipo_relatorio: _Optional[str] = ...) -> None: ...

class ReportRdoResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _report_pb2.Response
    def __init__(self, response: _Optional[_Union[_report_pb2.Response, _Mapping]] = ...) -> None: ...

class AddFilesRequest(_message.Message):
    __slots__ = ("id", "files")
    ID_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    id: str
    files: _containers.RepeatedCompositeFieldContainer[_filemanager_pb2.File]
    def __init__(self, id: _Optional[str] = ..., files: _Optional[_Iterable[_Union[_filemanager_pb2.File, _Mapping]]] = ...) -> None: ...

class AddFilesResponse(_message.Message):
    __slots__ = ("record",)
    RECORD_FIELD_NUMBER: _ClassVar[int]
    record: Rdo
    def __init__(self, record: _Optional[_Union[Rdo, _Mapping]] = ...) -> None: ...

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
    __slots__ = ("record",)
    RECORD_FIELD_NUMBER: _ClassVar[int]
    record: Rdo
    def __init__(self, record: _Optional[_Union[Rdo, _Mapping]] = ...) -> None: ...

class SugerirHorasRequest(_message.Message):
    __slots__ = ("equipe",)
    EQUIPE_FIELD_NUMBER: _ClassVar[int]
    equipe: _containers.RepeatedCompositeFieldContainer[RdoEquipe]
    def __init__(self, equipe: _Optional[_Iterable[_Union[RdoEquipe, _Mapping]]] = ...) -> None: ...

class SugerirHorasResponse(_message.Message):
    __slots__ = ("equipe",)
    EQUIPE_FIELD_NUMBER: _ClassVar[int]
    equipe: _containers.RepeatedCompositeFieldContainer[RdoEquipe]
    def __init__(self, equipe: _Optional[_Iterable[_Union[RdoEquipe, _Mapping]]] = ...) -> None: ...

class LancarHorasRequest(_message.Message):
    __slots__ = ("pedido_id", "simular")
    PEDIDO_ID_FIELD_NUMBER: _ClassVar[int]
    SIMULAR_FIELD_NUMBER: _ClassVar[int]
    pedido_id: str
    simular: bool
    def __init__(self, pedido_id: _Optional[str] = ..., simular: _Optional[bool] = ...) -> None: ...

class LancamentoItem(_message.Message):
    __slots__ = ("tipos", "descricao", "servico_id", "servico_nome", "minutos", "horas", "valor_unitario", "total")
    TIPOS_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    SERVICO_ID_FIELD_NUMBER: _ClassVar[int]
    SERVICO_NOME_FIELD_NUMBER: _ClassVar[int]
    MINUTOS_FIELD_NUMBER: _ClassVar[int]
    HORAS_FIELD_NUMBER: _ClassVar[int]
    VALOR_UNITARIO_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    tipos: _containers.RepeatedScalarFieldContainer[str]
    descricao: str
    servico_id: str
    servico_nome: str
    minutos: int
    horas: float
    valor_unitario: float
    total: float
    def __init__(self, tipos: _Optional[_Iterable[str]] = ..., descricao: _Optional[str] = ..., servico_id: _Optional[str] = ..., servico_nome: _Optional[str] = ..., minutos: _Optional[int] = ..., horas: _Optional[float] = ..., valor_unitario: _Optional[float] = ..., total: _Optional[float] = ...) -> None: ...

class LancarHorasResponse(_message.Message):
    __slots__ = ("codigos", "rascunhos", "itens", "total", "lancamento_id")
    CODIGOS_FIELD_NUMBER: _ClassVar[int]
    RASCUNHOS_FIELD_NUMBER: _ClassVar[int]
    ITENS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    LANCAMENTO_ID_FIELD_NUMBER: _ClassVar[int]
    codigos: _containers.RepeatedScalarFieldContainer[str]
    rascunhos: _containers.RepeatedScalarFieldContainer[str]
    itens: _containers.RepeatedCompositeFieldContainer[LancamentoItem]
    total: float
    lancamento_id: str
    def __init__(self, codigos: _Optional[_Iterable[str]] = ..., rascunhos: _Optional[_Iterable[str]] = ..., itens: _Optional[_Iterable[_Union[LancamentoItem, _Mapping]]] = ..., total: _Optional[float] = ..., lancamento_id: _Optional[str] = ...) -> None: ...

class DesfazerLancamentoRequest(_message.Message):
    __slots__ = ("lancamento_id",)
    LANCAMENTO_ID_FIELD_NUMBER: _ClassVar[int]
    lancamento_id: str
    def __init__(self, lancamento_id: _Optional[str] = ...) -> None: ...

class DesfazerLancamentoResponse(_message.Message):
    __slots__ = ("codigos", "itens_removidos")
    CODIGOS_FIELD_NUMBER: _ClassVar[int]
    ITENS_REMOVIDOS_FIELD_NUMBER: _ClassVar[int]
    codigos: _containers.RepeatedScalarFieldContainer[str]
    itens_removidos: int
    def __init__(self, codigos: _Optional[_Iterable[str]] = ..., itens_removidos: _Optional[int] = ...) -> None: ...

class DashboardRdoRequest(_message.Message):
    __slots__ = ("to", "pessoa_id", "unidade", "situacao_servico")
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    PESSOA_ID_FIELD_NUMBER: _ClassVar[int]
    UNIDADE_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_SERVICO_FIELD_NUMBER: _ClassVar[int]
    to: _timestamp_pb2.Timestamp
    pessoa_id: str
    unidade: str
    situacao_servico: SituacaoServico
    def __init__(self, to: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., pessoa_id: _Optional[str] = ..., unidade: _Optional[str] = ..., situacao_servico: _Optional[_Union[SituacaoServico, str]] = ..., **kwargs) -> None: ...

class DashboardRdoTotais(_message.Message):
    __slots__ = ("relatorios", "ordens", "colaboradores", "total_minutos", "horas_normais_minutos", "horas50_minutos", "horas100_minutos", "noturno_minutos", "percentual_extras", "com_impedimento", "rascunhos", "a_lancar_minutos", "lancadas_minutos")
    RELATORIOS_FIELD_NUMBER: _ClassVar[int]
    ORDENS_FIELD_NUMBER: _ClassVar[int]
    COLABORADORES_FIELD_NUMBER: _ClassVar[int]
    TOTAL_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    HORAS_NORMAIS_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    HORAS50_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    HORAS100_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    NOTURNO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    PERCENTUAL_EXTRAS_FIELD_NUMBER: _ClassVar[int]
    COM_IMPEDIMENTO_FIELD_NUMBER: _ClassVar[int]
    RASCUNHOS_FIELD_NUMBER: _ClassVar[int]
    A_LANCAR_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    LANCADAS_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    relatorios: int
    ordens: int
    colaboradores: int
    total_minutos: int
    horas_normais_minutos: int
    horas50_minutos: int
    horas100_minutos: int
    noturno_minutos: int
    percentual_extras: float
    com_impedimento: int
    rascunhos: int
    a_lancar_minutos: int
    lancadas_minutos: int
    def __init__(self, relatorios: _Optional[int] = ..., ordens: _Optional[int] = ..., colaboradores: _Optional[int] = ..., total_minutos: _Optional[int] = ..., horas_normais_minutos: _Optional[int] = ..., horas50_minutos: _Optional[int] = ..., horas100_minutos: _Optional[int] = ..., noturno_minutos: _Optional[int] = ..., percentual_extras: _Optional[float] = ..., com_impedimento: _Optional[int] = ..., rascunhos: _Optional[int] = ..., a_lancar_minutos: _Optional[int] = ..., lancadas_minutos: _Optional[int] = ...) -> None: ...

class DashboardRdoGrupo(_message.Message):
    __slots__ = ("key", "label", "relatorios", "total_minutos", "horas_normais_minutos", "horas50_minutos", "horas100_minutos", "noturno_minutos")
    KEY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    RELATORIOS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    HORAS_NORMAIS_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    HORAS50_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    HORAS100_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    NOTURNO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    key: str
    label: str
    relatorios: int
    total_minutos: int
    horas_normais_minutos: int
    horas50_minutos: int
    horas100_minutos: int
    noturno_minutos: int
    def __init__(self, key: _Optional[str] = ..., label: _Optional[str] = ..., relatorios: _Optional[int] = ..., total_minutos: _Optional[int] = ..., horas_normais_minutos: _Optional[int] = ..., horas50_minutos: _Optional[int] = ..., horas100_minutos: _Optional[int] = ..., noturno_minutos: _Optional[int] = ...) -> None: ...

class DashboardRdoResponse(_message.Message):
    __slots__ = ("totais", "meses", "clientes", "unidades", "colaboradores", "situacoes")
    TOTAIS_FIELD_NUMBER: _ClassVar[int]
    MESES_FIELD_NUMBER: _ClassVar[int]
    CLIENTES_FIELD_NUMBER: _ClassVar[int]
    UNIDADES_FIELD_NUMBER: _ClassVar[int]
    COLABORADORES_FIELD_NUMBER: _ClassVar[int]
    SITUACOES_FIELD_NUMBER: _ClassVar[int]
    totais: DashboardRdoTotais
    meses: _containers.RepeatedCompositeFieldContainer[DashboardRdoGrupo]
    clientes: _containers.RepeatedCompositeFieldContainer[DashboardRdoGrupo]
    unidades: _containers.RepeatedCompositeFieldContainer[DashboardRdoGrupo]
    colaboradores: _containers.RepeatedCompositeFieldContainer[DashboardRdoGrupo]
    situacoes: _containers.RepeatedCompositeFieldContainer[DashboardRdoGrupo]
    def __init__(self, totais: _Optional[_Union[DashboardRdoTotais, _Mapping]] = ..., meses: _Optional[_Iterable[_Union[DashboardRdoGrupo, _Mapping]]] = ..., clientes: _Optional[_Iterable[_Union[DashboardRdoGrupo, _Mapping]]] = ..., unidades: _Optional[_Iterable[_Union[DashboardRdoGrupo, _Mapping]]] = ..., colaboradores: _Optional[_Iterable[_Union[DashboardRdoGrupo, _Mapping]]] = ..., situacoes: _Optional[_Iterable[_Union[DashboardRdoGrupo, _Mapping]]] = ...) -> None: ...

class LeDocumentoIaRequest(_message.Message):
    __slots__ = ("pedido_id", "imagem", "audio", "mime_type", "texto", "data_execucao", "ai_integration_id")
    PEDIDO_ID_FIELD_NUMBER: _ClassVar[int]
    IMAGEM_FIELD_NUMBER: _ClassVar[int]
    AUDIO_FIELD_NUMBER: _ClassVar[int]
    MIME_TYPE_FIELD_NUMBER: _ClassVar[int]
    TEXTO_FIELD_NUMBER: _ClassVar[int]
    DATA_EXECUCAO_FIELD_NUMBER: _ClassVar[int]
    AI_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    pedido_id: str
    imagem: bytes
    audio: bytes
    mime_type: str
    texto: str
    data_execucao: _timestamp_pb2.Timestamp
    ai_integration_id: str
    def __init__(self, pedido_id: _Optional[str] = ..., imagem: _Optional[bytes] = ..., audio: _Optional[bytes] = ..., mime_type: _Optional[str] = ..., texto: _Optional[str] = ..., data_execucao: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., ai_integration_id: _Optional[str] = ...) -> None: ...

class LeDocumentoIaResponse(_message.Message):
    __slots__ = ("rdo", "avisos", "transcricao")
    RDO_FIELD_NUMBER: _ClassVar[int]
    AVISOS_FIELD_NUMBER: _ClassVar[int]
    TRANSCRICAO_FIELD_NUMBER: _ClassVar[int]
    rdo: Rdo
    avisos: _containers.RepeatedScalarFieldContainer[str]
    transcricao: str
    def __init__(self, rdo: _Optional[_Union[Rdo, _Mapping]] = ..., avisos: _Optional[_Iterable[str]] = ..., transcricao: _Optional[str] = ...) -> None: ...
