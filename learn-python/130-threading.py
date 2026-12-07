# all python scripts start with a primary thread.
# this file adds 2 more for a total of 3 threads.

from pathlib import Path
import threading
import time

_write_lock = threading.Lock()
FILE_PATH = Path("_generated-threads.txt")

def append_line(line: str) -> None:

    # prevents collisions
    with _write_lock:
        content = FILE_PATH.read_text() if FILE_PATH.exists() else ""
        FILE_PATH.write_text(content + line + "\n")
        print('line is being written ...')
        time.sleep(1) # simulate a long write_text operation
        print('line is written:', line)


t1 = threading.Thread(target=append_line, args=("from thread 1",))
t2 = threading.Thread(target=append_line, args=("from thread 2",))


# guarantees the order
# join refers to joining the calling thread(main) with the target thread(t1 or t2)
t1.start()
t1.join()
t2.start()
t2.join()
