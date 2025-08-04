class BinOp:

    def __init__(self, op, e1, e2):
        self._op = op
        self._e1 = e1
        self._e2 = e2

    def __str__(self):
        return f"({self.__class__.__name__}, ({self._op}, ({self._e1}, ({self._e2}, None))))"

    def __repr__(self):
        return self.__str__()

    def get_op(self):
        return self._op

    def get_e1(self):
        return self._e1

    def get_e2(self):
        return self._e2


class Variable:

    def __init__(self, name):
        self._name = name

    def __str__(self):
        return f"({self.__class__.__name__}, ({self._name}, None))"

    def __repr__(self):
        return self.__str__()

    def get_name(self):
        return self._name


class Closure:

    def __init__(self, fun, env):
        self._fun = fun
        self._env = env

    def __str__(self):
        return f"({self.__class__.__name__}, ({self._fun}, ({self._env}, None)))"

    def __repr__(self):
        return self.__str__()

    def get_fun(self):
        return self._fun

    def get_env(self):
        return self._env


class Function:

    def __init__(self, param, body):
        self._param = param
        self._body = body

    def __str__(self):
        return f"({self.__class__.__name__}, ({self._param}, ({self._body}, None)))"

    def __repr__(self):
        return self.__str__()

    def get_param(self):
        return self._param

    def get_body(self):
        return self._body


class Call:

    def __init__(self, op, arg):
        self._op = op
        self._arg = arg

    def __str__(self):
        return f"({self.__class__.__name__}, ({self._op}, ({self._arg}, None)))"

    def __repr__(self):
        return self.__str__()

    def get_op(self):
        return self._op

    def get_arg(self):
        return self._arg


class Let:

    def __init__(self, name, value, body):
        self._name = name
        self._value = value
        self._body = body

    def __str__(self):
        return f"({self.__class__.__name__}, ({self._name}, ({self._value}, ({self._body}, None))))"

    def __repr__(self):
        return self.__str__()

    def get_name(self):
        return self._name

    def get_value(self):
        return self._value

    def get_body(self):
        return self._body


class If:

    def __init__(self, condition, true_branch, false_branch):
        self._condition = condition
        self._true_branch = true_branch
        self._false_branch = false_branch

    def __str__(self):
        return f"({self.__class__.__name__}, ({self._condition}, ({self._true_branch}, ({self._false_branch}, None))))"

    def __repr__(self):
        return self.__str__()

    def get_condition(self):
        return self._condition

    def get_true_branch(self):
        return self._true_branch

    def get_false_branch(self):
        return self._false_branch
