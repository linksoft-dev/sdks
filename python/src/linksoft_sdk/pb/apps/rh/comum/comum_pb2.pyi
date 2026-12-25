from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from typing import ClassVar as _ClassVar

DESCRIPTOR: _descriptor.FileDescriptor

class SituacaoSolicitacao(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SITUACAO_SOLICITACAO_UNSPECIFIED: _ClassVar[SituacaoSolicitacao]
    SITUACAO_SOLICITACAO_PENDENTE: _ClassVar[SituacaoSolicitacao]
    SITUACAO_SOLICITACAO_APROVADA: _ClassVar[SituacaoSolicitacao]
    SITUACAO_SOLICITACAO_RECUSADA: _ClassVar[SituacaoSolicitacao]
    SITUACAO_SOLICITACAO_CANCELADA: _ClassVar[SituacaoSolicitacao]

class OrigemSolicitacao(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ORIGEM_SOLICITACAO_UNSPECIFIED: _ClassVar[OrigemSolicitacao]
    ORIGEM_SOLICITACAO_RH: _ClassVar[OrigemSolicitacao]
    ORIGEM_SOLICITACAO_PORTAL: _ClassVar[OrigemSolicitacao]

class TipoFolha(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TIPO_FOLHA_UNSPECIFIED: _ClassVar[TipoFolha]
    TIPO_FOLHA_MENSAL: _ClassVar[TipoFolha]
    TIPO_FOLHA_ADIANTAMENTO: _ClassVar[TipoFolha]
    TIPO_FOLHA_DECIMO_TERCEIRO_1: _ClassVar[TipoFolha]
    TIPO_FOLHA_DECIMO_TERCEIRO_2: _ClassVar[TipoFolha]
SITUACAO_SOLICITACAO_UNSPECIFIED: SituacaoSolicitacao
SITUACAO_SOLICITACAO_PENDENTE: SituacaoSolicitacao
SITUACAO_SOLICITACAO_APROVADA: SituacaoSolicitacao
SITUACAO_SOLICITACAO_RECUSADA: SituacaoSolicitacao
SITUACAO_SOLICITACAO_CANCELADA: SituacaoSolicitacao
ORIGEM_SOLICITACAO_UNSPECIFIED: OrigemSolicitacao
ORIGEM_SOLICITACAO_RH: OrigemSolicitacao
ORIGEM_SOLICITACAO_PORTAL: OrigemSolicitacao
TIPO_FOLHA_UNSPECIFIED: TipoFolha
TIPO_FOLHA_MENSAL: TipoFolha
TIPO_FOLHA_ADIANTAMENTO: TipoFolha
TIPO_FOLHA_DECIMO_TERCEIRO_1: TipoFolha
TIPO_FOLHA_DECIMO_TERCEIRO_2: TipoFolha
