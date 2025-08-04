from utils import en_eq, en_ra, get_test_function_list
from env import Env
from expression import BinOp, Variable, Function, Call, Let, If
from interp import interp, _interp


def test_interp_1():
    # (2 * 3) = 6
    exp = BinOp("*", 2, 3)
    result = interp(exp)
    want = 6
    en_eq(result, want, exp)


def test_interp_2():
    # (1 + (2 * 3)) = 7
    exp = BinOp("+", 1, BinOp("*", 2, 3))
    result = interp(exp)
    want = 7
    en_eq(result, want, exp)


def test_interp_3():
    # ((1 + 2) * 3) = 9
    exp = BinOp("*", BinOp("+", 1, 2), 3)
    result = interp(exp)
    want = 9
    en_eq(result, want, exp)


def test_interp_4():
    # (2 $ 3) raise
    exp = BinOp("$", 2, 3)
    en_ra(interp, exp)


def test_interp_5():
    # a = 1
    # (a * 2) = 2
    env = Env({'a': 1})
    exp = BinOp("*", 2, Variable('a'))
    result = _interp(exp, env)
    want = 2
    en_eq(result, want, exp)


def test_interp_6():
    # (a * 2) raise
    env = Env()
    exp = BinOp("*", 2, Variable('a'))
    en_ra(_interp, (exp, env))


def test_interp_7():
    fun = Function("x", BinOp("*", Variable("x"), Variable("x")))
    exp = Call(fun, 3)
    result = interp(exp)
    want = 9
    en_eq(result, want, exp)


def test_interp_8():
    exp = Let("x", 2, Variable("x"))
    result = interp(exp)
    want = 2
    en_eq(result, want, exp)


def test_interp_9():
    exp = Let("x", BinOp("*", 2, 3), Variable("x"))
    result = interp(exp)
    want = 6
    en_eq(result, want, exp)


def test_interp_10():
    exp = Let("x", 2, BinOp("*", Variable("x"), 3))
    result = interp(exp)
    want = 6
    en_eq(result, want, exp)


def test_interp_11():
    exp = Let("x", 2, Let("y", 3, BinOp("+", Variable("x"), Variable("y"))))
    result = interp(exp)
    want = 5
    en_eq(result, want, exp)


def test_interp_12():
    exp = Let("f", Function("x", Variable("x")), Call(Variable("f"), 42))
    result = interp(exp)
    want = 42
    en_eq(result, want, exp)


def test_interp_13():
    exp = If(True, "cat", "dog")
    result = interp(exp)
    want = "cat"
    en_eq(result, want, exp)


def test_interp_14():
    exp = If(False, "cat", "dog")
    result = interp(exp)
    want = "dog"
    en_eq(result, want, exp)


def test_interp_15():
    exp = If(BinOp("<", 1, 2), "cat", "dog")
    result = interp(exp)
    want = "cat"
    en_eq(result, want, exp)


def test_interp_16():
    exp = If(BinOp(">", 1, 2), "cat", "dog")
    result = interp(exp)
    want = "dog"
    en_eq(result, want, exp)


# def test_interp_17():
#     exp = Let('fac',
#               Function('n',
#                        If(BinOp('==', Variable('n'), 0),
#                           1,
#                           BinOp('*', Variable('n'), Call(Variable('fac'), BinOp('-', Variable('n'), 1))))),
#               Call(Variable('fac'), 5))
#     result = interp(exp)
#     want = "dog"
#     en_eq(result, want, exp)


def __main():
    test_function_list = get_test_function_list(__name__)
    for func in test_function_list:
        func()


if __name__ == '__main__':
    __main()
