from enum import IntEnum
from typing import Any, Union, Protocol, TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Sequence
    type NotaDataArray = Sequence["NotaData"]
    """NotaData array mimic."""
else:
    type NotaDataArray = Any
    """NotaData array mimic."""

type NotaSupportedType = Union[str, int, float, bool]
"""Supprted types of the nota module."""

class NotaType(IntEnum):
    """Mimic of the NotaType enum."""

    NOTA_STRING = 0
    NOTA_BOOL = 1
    NOTA_INTEGER = 2
    NOTA_FLOAT = 3
    NOTA_NULL = -1

class NotaValue(Protocol):
    """Mimic of the NotaValue struct."""

    String: bytes
    Boolean: bool
    Integer: int
    Float: float

class NotaData(Protocol):
    """Mimic of the NotaData struct."""

    name: bytes
    type: int
    value: NotaValue

class NotaLogs(Protocol):
    """Mimic of the NotaData struct."""
    

class NotaLib(Protocol):
    """Private calss for typing works as a interfase for the `C-Nota` lib."""

    NOTA_STRING: int 
    NOTA_BOOL: int
    NOTA_INTEGER: int
    NOTA_FLOAT: int
    NOTA_NULL: int

    _data: NotaDataArray
    _data_count: int

    def nota_initialize(self, name: bytes) -> None: ...
    def nota_relese(self) -> None: ...

    def nota_load(self, path: bytes) -> None: ...

    def nota_write(self, path: bytes) -> None: ...

    def nota_add_string(self, path: bytes, value: bytes) -> None: ...
    def nota_add_boolean(self, path: bytes, value: bool) -> None: ...
    def nota_add_integer(self, path: bytes, value: int) -> None: ...
    def nota_add_float(self, path: bytes, value: float) -> None: ...

    def nota_value(self, path: bytes) -> NotaValue: ...
    def nota_type(self, path: bytes) -> NotaType: ...

    def nota_logs_on() -> None: ...
    def nota_logs_off() -> None: ...

