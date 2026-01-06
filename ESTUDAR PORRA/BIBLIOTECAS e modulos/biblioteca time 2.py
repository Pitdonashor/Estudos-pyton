import time

print(time.time())

print(time.localtime())

x = time.time()

print(f"localtime: {time.ctime(x)}")
