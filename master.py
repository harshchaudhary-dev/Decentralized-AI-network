from config import MASTER_NODE, WORKER_NODES
from node import WorkerNode

class MasterNode:
  def __init__(self):
  self.host = MASTER_NODE["host"]
  self.port = MASTER_NODE["port"]
  self.workers = []

def start(self):
  print(f"Master running at {self.host}:{self.port}")
  for info in WORKER_NODES:
    worker = WorkerNode(info)
    worker.connect_to_master()
    self.workers.append(worker)

def assign_tasks(self, tasks):
  for i, task in enumerate(tasks):
    worker = self.workers[i % len(self.workers)]
    result = worker.execute_task(task)
    print(result)

if __name__ == "__main__":
  master = MasterNode()
  master.start()
  tasks = ["Train Model A", "Train Model B", "Analyze Data"]
  master.assign_tasks(tasks)
