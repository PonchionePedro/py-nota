import os
import sys
from typing import Final
from cffi import FFI

BASE_DIR: Final[str] = os.path.dirname(os.path.abspath(__file__))
SOURCE_FILE: Final[str] = os.path.relpath(os.path.join(BASE_DIR, "nota", "src", "nota.c")).replace("\\", "/")
INCLUDE_DIR: Final[str] = os.path.relpath(os.path.join(BASE_DIR, "nota", "include")).replace("\\", "/")

CSOURCE: Final[str] = """
typedef enum {
    NOTA_STRING = 0,
    NOTA_BOOL,
    NOTA_INTEGER,
    NOTA_FLOAT,
    NOTA_NULL = -1,
} NotaType;

typedef union NotaValue {
    char String[...];
    bool Boolean;
    int Integer;
    float Float;
} NotaValue;

typedef struct NotaData {
    char name[...];
    NotaType type;
    NotaValue value;
} NotaData;

typedef struct Nota {
    char name[...];
    NotaData _data[...];
    size_t _data_count;
    ...;
} Nota_t;

void nota_initialize(Nota_t *nota, const char *name);
void nota_relese(Nota_t *nota);

void nota_load(Nota_t *nota, const char *path);
void nota_write(Nota_t *nota, const char *path);

void nota_add_string(Nota_t *nota, const char *name, const char *value);
void nota_add_boolean(Nota_t *nota, const char *name, bool value);
void nota_add_integer(Nota_t *nota, const char *name, int value);
void nota_add_float(Nota_t *nota, const char *name, float value);

NotaValue *nota_value(Nota_t *nota, const char *name);
NotaType nota_type(Nota_t *nota, const char *name);

void nota_logs_on(void);
void nota_logs_off(void);

char *nota_logs_last_warning(void);
char *nota_logs_last_info(void);

"""

if sys.platform == "win32":
    compile_args: list[str] = ["/O2"]
else:
    compile_args: list[str] = ["-std=c99", "-O2"]

ffibuilder = FFI()
ffibuilder.cdef(csource = CSOURCE)
ffibuilder.set_source(
    module_name = "pynota._nota_cffi",
    source = """
    #include "nota_log.h"
    #include "nota_types.h"
    #include "nota.h"
    """,
    sources = [SOURCE_FILE],
    include_dirs = [INCLUDE_DIR],
    extra_compile_args = compile_args,
)

if __name__ == "__main__":
    os.makedirs(name = "build/cffi", exist_ok = True)
    ffibuilder.compile(tmpdir = "build/cffi", verbose = True)
