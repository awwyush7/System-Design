from threading import Thread

def worker(nums):
    """Thread worker function"""
    for i in range(10):
        nums += 1
        print(nums)

threads_list = [Thread(target = worker, args = (i,), daemon = True) for i in range(5)]

for thread in threads_list:
    thread.start()
for thread in threads_list:
    thread.join()

print("Done with the main thread")


# If we run this code, the daemon threads (not important threads) will still be running, but the main thread will finish and 
# the process will exit i.e killing all the memory given to the threads, hence the program will throw an error since it will try to
# use memory and code that has already been destroyed. To avoid this, we can use the join() method to wait, or non deamon threads.