from contextlib import AbstractContextManager
from typing import Any
from uuid import uuid4

try:
    from sentry_sdk import configure_scope
except ImportError:
    configure_scope = None


class Context(dict, AbstractContextManager):
    """Integrates simple context management through builder tools"""

    class IntegratedKeys:
        REQUEST_ID = "request_id"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def __duplicates__(self) -> "Context":
        ctx = Context(**self)
        return ctx

    def with_values(self, key: str, value: Any) -> "Context":
        """Add value to new context. Source context is not modified"""
        ctx = self.__duplicates__()
        ctx[key] = value

        return ctx

    def get(self, key, default=None) -> Any:
        """Get value from current context"""
        return super().get(key, default)

    def __enter__(self) -> "Context":
        ctx = Context()

        return ctx

    def __call__(self, setup_request_id: bool = True, setup_sentry_context: bool = True, sentry_keys: dict[str, str] | None = None, **kwargs) -> "Context":
        if configure_scope and setup_sentry_context:
            with configure_scope() as scope:
                if setup_request_id:
                    req_id = uuid4().__str__()
                    scope.set_tag("request_id", req_id)

                if sentry_keys:
                    for tag, key in sentry_keys.items():
                        scope.set_tag(tag, kwargs.get(key, "unknow"))

        self.update(kwargs)

        return self



    def __exit__(self, type, value, traceback):
        # Nothing to do on context exit
        pass