import inspect
import sys
import logging
import traceback

logging.basicConfig(level=logging.DEBUG, format='%(message)s')
log = logging.debug


def en_eq(result, want, exp):
    current_frame = inspect.currentframe()
    calling_frame = inspect.getouterframes(current_frame)[1]
    function_name = calling_frame.function

    if result != want:
        log(f'name: {function_name}\nresult({result}) != want({want})\nexp:\n{exp}')
    else:
        log(f'name: {function_name}, succ')


def en_ra(action, *arg):
    current_frame = inspect.currentframe()
    calling_frame = inspect.getouterframes(current_frame)[1]
    function_name = calling_frame.function

    try:
        action(*arg)
    except Exception:
        log(f'name: {function_name}, ok\ninfo:\n{traceback.format_exc()}')
    else:
        log(f'name: {function_name}, no raise?')


def get_test_function_list(module_name):
    test_function_list = []

    # 获取当前模块对象
    module = sys.modules[module_name]

    # 检查模块中的每个成员
    for name, obj in inspect.getmembers(module):
        # 检查对象是否是函数且以 "test" 开头
        if inspect.isfunction(obj) and name.startswith("test"):
            test_function_list.append(obj)

    return test_function_list
