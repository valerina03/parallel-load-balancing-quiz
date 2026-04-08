import multiprocessing
import time

# fungsi task
def process_task(tasks, processor_id):
    for task in tasks:
        print(f"Processor {processor_id} menjalankan task {task}")
        time.sleep(1)


def static_uneven_distribution():

    tasks = list(range(1, 21))  # total 20 task
    processors = 4

    print("TOTAL TASK :", len(tasks))
    print("JUMLAH PROCESSOR :", processors)

    # -------------------------
    # UNEVEN DISTRIBUTION
    # -------------------------

    uneven_chunks = [
        tasks[0:3],   # 3 task
        tasks[3:8],   # 5 task
        tasks[8:14],  # 6 task
        tasks[14:20]  # 6 task
    ]

    print("\nUNEVEN DISTRIBUTION:")
    for i, chunk in enumerate(uneven_chunks):
        print(f"Processor {i+1}: {chunk}")

    # -------------------------
    # IDEAL DISTRIBUTION
    # -------------------------

    chunk_size = len(tasks) // processors
    ideal_chunks = []

    for i in range(processors):
        start = i * chunk_size
        end = start + chunk_size
        ideal_chunks.append(tasks[start:end])

    print("\nIDEAL DISTRIBUTION REACHED:")
    for i, chunk in enumerate(ideal_chunks):
        print(f"Processor {i+1}: {chunk}")

    # jalankan proses paralel
    processes = []

    start_time = time.time()

    for i in range(processors):
        p = multiprocessing.Process(target=process_task, args=(ideal_chunks[i], i+1))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    end_time = time.time()

    print("\nTotal Execution Time:", round(end_time - start_time, 2), "seconds")


if __name__ == "__main__":
    static_uneven_distribution()