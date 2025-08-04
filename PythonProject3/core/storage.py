import os
import diskcache

cache = diskcache.Cache("./cache")

def store_file(key: str, content: bytes):
    cache.set(key, content)

def load_file(key: str) -> bytes:
    return cache.get(key, default=None)
