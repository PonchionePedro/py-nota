from .nota_typed import NotaLib, NotaValue, NotaType, NotaSupportedType
from typing import Any, Iterator, Union, TYPE_CHECKING

from cffi import FFI

if TYPE_CHECKING:
    from ._nota_cffi import ffi, lib
else:
    try:
        from ._nota_cffi import ffi, lib
    except ImportError:
        from pynota._nota_cffi import ffi, lib

lib: NotaLib
ffi: FFI

def nota_python_value(value: NotaValue, type: NotaType) -> Union[NotaSupportedType, None]:

    if type == lib.NOTA_STRING: return ffi.string(value.String).decode("utf-8")
    elif type == lib.NOTA_BOOL: return bool(value.Boolean)
    elif type == lib.NOTA_INTEGER: return int(value.Integer)
    elif type == lib.NOTA_FLOAT: return float(value.Float)

    return None

class Nota:

    def __init__(self, name: str = "", /, *, logs: bool = True) -> None: 

        if (logs):
            lib.nota_logs_on()
        else:
            lib.nota_logs_off()

        self._nota: NotaLib = ffi.new("Nota_t *")
        lib.nota_initialize(self._nota, name.encode("utf-8"))

    def __del__(self) -> None:

        if hasattr(self, "_nota") and self._nota != ffi.NULL:
            lib.nota_relese(self._nota)
            self._nota = ffi.NULL

    def load(self, path: str = "") -> None:
        lib.nota_load(self._nota, path.encode("utf-8"))

    def write(self, path: str = "") -> None:
        lib.nota_write(self._nota, path.encode("utf-8"))

    def add(self, name: str, value: NotaSupportedType) -> None:
        
        byte_name: bytes = name.encode("utf-8")

        match value:

            case bool():
                lib.nota_add_boolean(self._nota, byte_name, value)

            case int():
                lib.nota_add_integer(self._nota, byte_name, value)

            case float():
                lib.nota_add_float(self._nota, byte_name, value)

            case str():
                lib.nota_add_string(self._nota, byte_name, value.encode("utf-8"))
                
            case _:
                raise TypeError(f"Unsupported type: {type(value).__name__}")

    def value(self, name: str) -> Union[NotaSupportedType, None]:

        byte_name: bytes = name.encode("utf-8")
        value: NotaValue = lib.nota_value(self._nota, byte_name)
        type: NotaType = lib.nota_type(self._nota, byte_name)

        if value != ffi.NULL:
            return nota_python_value(value, type)
        
        raise KeyError(name)

    def type(self, name: str) -> NotaType | None:

        byte_name: bytes = name.encode("utf-8")

        type: NotaType = lib.nota_type(self._nota, byte_name)

        return type

    def __len__(self) -> int:
        return int(self._nota._data_count)

    def __iter__(self) -> Iterator[str]:

        for i in range(self._nota._data_count):

            name: str = ffi.string(self._nota._data[i].name).decode("utf-8")
            value: NotaSupportedType = self.value(name = name)

            yield (name, value)

    def __setitem__(self, name: str, value: NotaSupportedType) -> None:
        self.add(name, value)

    def __getitem__(self, name: str) -> Any:
        return self.value(name)

    def __contains__(self, name: object) -> bool:

        if not isinstance(name, str):
            return False
        
        return lib.nota_value(self._nota, name.encode("utf-8")) != ffi.NULL

    def __repr__(self) -> str:

        content: str = str(dict(self)).strip("{").strip("}").replace("'", "\"")

        return f"Nota( {content} )"

    @property
    def logs(self) -> None: 
        return None

    @logs.setter
    def logs(self, value: bool) -> None: 

        if (value):
            lib.nota_logs_on()
        else:
            lib.nota_logs_off()

        return None

    @logs.getter
    def logs(self) -> None: 
        return None
