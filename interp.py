from env import Env, extend_env
from expression import BinOp, Variable, Function, Closure, Call, Let, If
from utils import log


def _interp(exp, env):
    if type(exp) is int:
        return exp
    elif type(exp) is str:
        return exp
    elif type(exp) is BinOp:
        exp: BinOp
        e1 = exp.get_e1()
        e2 = exp.get_e2()
        if exp.get_op() == '+':
            return _interp(e1, env) + _interp(e2, env)
        elif exp.get_op() == '-':
            return _interp(e1, env) - _interp(e2, env)
        elif exp.get_op() == '*':
            return _interp(e1, env) * _interp(e2, env)
        elif exp.get_op() == '/':
            return _interp(e1, env) // _interp(e2, env)
        elif exp.get_op() == '==':
            return _interp(e1, env) == _interp(e2, env)
        elif exp.get_op() == '!=':
            return _interp(e1, env) != _interp(e2, env)
        elif exp.get_op() == '<':
            return _interp(e1, env) < _interp(e2, env)
        elif exp.get_op() == '<=':
            return _interp(e1, env) <= _interp(e2, env)
        elif exp.get_op() == '>':
            return _interp(e1, env) > _interp(e2, env)
        elif exp.get_op() == '>=':
            return _interp(e1, env) >= _interp(e2, env)
        else:
            raise ValueError(f'不支持的操作: ({exp.get_op()})')
    elif type(exp) is Variable:
        exp: Variable
        name = exp.get_name()
        val = env.get(name)
        if val is not None:
            return val
        else:
            raise ValueError(f'没找到变量: ({name}), env: ({env})')
    elif type(exp) is Function:
        return Closure(exp, env)
    elif type(exp) is Call:
        exp: Call
        op = _interp(exp.get_op(), env)
        arg = _interp(exp.get_arg(), env)
        if type(op) is Closure:
            op: Closure
            fun = op.get_fun()
            new_env = extend_env(op.get_env(), fun.get_param(), arg)
            return _interp(fun.get_body(), new_env)
        else:
            raise ValueError(f'调用的不是闭包, op: ({op})')
    elif type(exp) is Let:
        exp: Let
        val = _interp(exp.get_value(), env)
        new_env = extend_env(env, exp.get_name(), val)
        return _interp(exp.get_body(), new_env)
    elif type(exp) is bool:
        return exp
    elif type(exp) is If:
        exp: If
        cond = _interp(exp.get_condition(), env)
        if type(cond) is bool:
            if cond:
                return _interp(exp.get_true_branch(), env)
            else:
                return _interp(exp.get_false_branch(), env)
        else:
            raise ValueError(f'条件分支语句中 cond 不是布尔值, cond: ({cond})')
    else:
        raise ValueError(f'不支持的表达式, exp: ({exp})')


def interp(exp):
    env = Env()
    return _interp(exp, env)
