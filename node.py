import time
from config import MASTER_NODE, WORKER_NODES

class WorkerNode:
  def __init__(self, node_info):
    self.id = node_info["id"]
    self.device = node_info["device"]
    self.port = node_info["port"]
    self.status = "idle"

def connect_to_master(self):
  print(f"{self.id} connected to Master at {MASTER_NODE['host']}:{MASTER_NODE['port']}")

def execute_task(self, task):
  self.status = "busy"
  print(f{self.id} ({self.device}) processing: {task}")
  time.sleep(1)
  self.status = "idle"
  return f"{self.id} completed: {task}"

if __name__ == "__main__":
  node = WorkerNode(WORKER_NODES[0])
  node.connect_to_master()
  print(node.execute_task("Sample AI Task"))
