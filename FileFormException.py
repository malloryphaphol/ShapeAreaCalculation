class ProgLang1FileFormException(RuntimeError):
    """Custom exception similar to the Java RuntimeException subclass."""
    def __init__(self, msg: str):
        super().__init__(msg)
