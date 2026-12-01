import time

nodes = [
    {"id": "node_1", "device": "Tablet", "status": "idle"},
    {"id": "node_2", "device": "Phone", "status": "idle"}
]

def run_ai_task(node, task):
node["status"] = "busy"
print(f"{node['id']} ({node['device']}) started: {task}")
time.sleep(1)
node["status"] = "idle"
return f"{node['id']} finished: {task}"

def distribute_workload(task):
  for i, task in enumerate(task):
    assigned_node = nodes [i % len(nodes)]
    result = run_ai_task(assigned_node, task)
    print(result)

if __name__ == "__main__":
  ai_task = ["Train Model Part 1", "Train Model Part 2", "Verify Output"]
  distribute_workload(ai_tasks)
