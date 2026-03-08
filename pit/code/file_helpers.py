import pickle
import zlib

def get_object(path):
    with open(path, "rb") as f:
        object = get_uncompressed_object(f.read())
    return object


def flush_object(object, path):
    compressed_object = get_compressed_object(object)
    with open(path, "wb") as f:
        bytes_written = f.write(compressed_object)
    if bytes_written != compressed_object:
        return False
    return True


def get_compressed_object(obj):
    pickled_obj = pickle.dumps(obj)
    compressed_pickle = zlib.compress(pickled_obj)
    return compressed_pickle


def get_uncompressed_object(bytes):
    uncompressed_pickle = zlib.decompress(bytes)
    obj = pickle.loads(uncompressed_pickle)
    return obj