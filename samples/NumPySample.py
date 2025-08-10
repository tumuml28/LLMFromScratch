import time
import inspect
import numpy as np

# import timeit
# def python_forloop_list_approach(a):
#     """Stupid test function"""
#     L = [i for i in range(a)]
#     return L
#
# if __name__ == '__main__':
#     import timeit
#     a = 1000
#     print(timeit.timeit("python_forloop_list_approach(a)", setup="from __main__ import python_forloop_list_approach"))
#

def current_milli_time():
    return round(time.time() * 1000)

def current_method_name():
    # [0] is this method's frame, [1] is the parent's frame - which we want
    return inspect.stack()[1].function

def timer(fun,*args):
    start = current_milli_time()
    ret = fun(*args)
    end = current_milli_time()
    s = f"Function: {fun.__name__} returning : {ret} --- Time taken: {end-start} ms"
         # ' ' + ret + ' & time: ' +  end-start, 'ms')
    return s

def python_forloop_list_approach(x, w):
    z = 0.
    for i in range(len(x)):
        z += x[i] * w[i]
    return z

def numpy_dotproduct_approach(x, w):
    # same as np.dot(x, w)
    # and same as x @ w
    return x.dot(w)

a = [1., 2., 3.]
b = [4., 5., 6.]

print(python_forloop_list_approach(a, b))

large_a = list(range(100000))
large_b = list(range(100000))
print(timer(python_forloop_list_approach, large_a, large_b))

large_a = np.arange(1000)
large_b = np.arange(1000)
print(timer(numpy_dotproduct_approach, large_a, large_b))

