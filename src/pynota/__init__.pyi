from .nota_typed import NotaSupportedType, NotaType

class Nota:
    """Nota is a JSON-like format to store data.

    You can load, add, write, and recover data from a .nota file,
    working as a simple way to introduce new people to this field.

    Example:
        >>> # Having a hello_world.nota file in the root directory:
        >>> from pynota import Nota
        >>>
        >>> nota: Nota = Nota("hello_world")
        >>> nota.load()
        >>>
        >>> if "message" in nota:
        ...     print(nota["message"])
    """


    def __init__(self, name: str = "", /, *, logs: bool = True) -> None: 
        """Initialize the Nota wrapper-object.

        Args:
            name: Name of the nota file.
            logs: If the logs are active.
        """
        ...

    def __del__(self) -> None: ...

    def load(self, path: str = "") -> None:
        """Loads a given file using as name the init.name parameter.

        Args:
            path: directory where is stored the file.
        """
        ...

    def write(self, path: str = "") -> None:
        """Write a given file using as name the init.name parameter.

        Args:
            path: directory where is stored the file.
        """
        ...

    def add(self, name: str, value: NotaSupportedType) -> None:
        """Add a Nota centence a pair (key: value)

        Args:
            name: Name or tag to find the given value.
            value: An str, bool, int, float value.

        Raises:
            TypeError: If the type isn't suported.
        """
        ...

    def value(self, name: str) -> NotaSupportedType | None:
        """Return the corresponding value for the name given.

        Args:
            name: Name or tag registered nota.

        Raises:
            KeyError: If it couldn't find the name.
        """
        ...

    def type(self, name: str) -> NotaType | None:
        """Return the corresponding type for the name given.

        Args:
            name: Name or tag registered nota.

        Raises:
            KeyError: If it couldn't find the name.
        """
        ...

    def __setitem__(self, name: str, value: NotaSupportedType) -> None: 
        """Shortcut for the add function.

        Args:
            name: Name or tag registered nota.
        """
        ...

    def __getitem__(self, name: str) -> NotaSupportedType | None: 
        """Shortcut for the value function.

        Args:
            name: Name or tag registered nota.
        """
        ...

    def __contains__(self, name: object) -> bool: 
        """Checks if the name given is registerd on nota.

        Args:
            name: Name or tag registered nota.
        """
        ...

    def __repr__(self) -> str: 
        """An extreamly costly but buty python-like repr."""
        ...

    @property
    def logs(self) -> None: 
        """Eneble / Disbale the log system depending on the value seted."""
        ...

    @logs.setter
    def logs(self, value: bool) -> None: ...

    @logs.getter
    def logs(self) -> None: ...