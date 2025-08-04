import copy


class Env:

    def __init__(self, data=None):
        if data is not None:
            self._data = data
        else:
            self._data = {}

    def __str__(self):
        return f"({self.__class__.__name__}, ({self._data}, None))"

    def __repr__(self):
        return self.__str__()

    def get_data(self):
        return self._data

    def get(self, key, default=None):
        return self._data.get(key, default)


def extend_env(env, key, value):
    data = copy.deepcopy(env.get_data())
    data[key] = value
    return Env(data)
