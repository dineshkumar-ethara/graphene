from functools import wraps
from .deprecated import deprecated

@deprecated('This function is deprecated')
def resolve_only_args(func):
    pass