# docker_intro

Assignment for "Docker for Robotics" — ArIES IITR.

## Task 1 — Containerise a Python script

```bash
cd task1
docker build -t robot_info:1.0 . && docker run --rm robot_info:1.0
```

Prints hostname, OS, Python version, and current time from inside the container.

## Task 2 — Multi-container app with Compose

```bash
cd task2
docker compose up --build
```

Starts two services sharing a named volume:
- `sensor` — writes a fake sensor reading to `/reading/sensor_log.txt` every 2 seconds
- `logger` — tails that file and prints new lines as they arrive

Stop with `Ctrl+C`, clean up with `docker compose down`.

**Note:** both Dockerfiles run Python with the `-u` (unbuffered) flag:
```dockerfile
CMD ["python", "-u", "sensor.py"]
```
Without `-u`, Python buffers stdout when it's not attached to a terminal (which is always the case inside a container), so `print()` output can be delayed or invisible in `docker compose` logs even though the script is running correctly.

## Task 3 — ROS 2 in Docker

**Talker/listener across two containers, using the official ros:humble image:**

Terminal A:
```bash
docker run -it --rm --network host --ipc=host ros:humble bash
apt-get update && apt-get install -y ros-humble-demo-nodes-cpp
source /opt/ros/humble/setup.bash
export ROS_LOCALHOST_ONLY=1
ros2 run demo_nodes_cpp talker
```

Terminal B:
```bash
docker run -it --rm --network host --ipc=host ros:humble bash
apt-get update && apt-get install -y ros-humble-demo-nodes-py
source /opt/ros/humble/setup.bash
export ROS_LOCALHOST_ONLY=1
ros2 run demo_nodes_py listener
```

The listener should print `I heard: [Hello World: N]`, matching the talker's output.

**Why both flags are needed for cross-container ROS 2 communication on one machine:**
- `--network host` — shares the network namespace, needed for DDS discovery
- `--ipc=host` — shares the IPC namespace (`/dev/shm`), needed because Fast DDS (ROS 2's default middleware) uses shared-memory transport for same-host communication. Without this, each container gets its own isolated `/dev/shm` and can't see the other's nodes even with a shared network.
- `export ROS_LOCALHOST_ONLY=1` — restricts discovery to loopback, avoiding conflicts with other network interfaces. If used, loopback multicast must be enabled on the host once:
```bash
  sudo ip link set lo multicast on
```

**Dockerfile that auto-sources ROS 2 on launch:**

```bash
cd task3
docker build -t ros_humble_auto:1.0 .
```

To verify it auto-sources:
```bash
docker run -it --rm ros_humble_auto:1.0
ros2 topic list
```
If this runs without a "command not found" error, the setup is auto-sourced correctly via `/root/.bashrc`.

## Cleanup

```bash
docker system prune
```