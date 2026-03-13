import functools
from os import environ

def log_params(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        if 'True'==environ.get('__LOGGABLE__'): 
            args_repr = [repr(a) for a in args]
            kwargs_repr = [f"{k}={v!r}" for k, v in kwargs.items()]
            signature = ", ".join(args_repr + kwargs_repr)
            print(f"---------------------> {func.__name__}({signature})")
        return func(*args, **kwargs)
    return wrapper
