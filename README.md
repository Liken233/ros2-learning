# my_py_pkg — ROS 2 Python 学习示例包

这是一个用于学习 ROS 2 (rclpy) 的 Python 功能包，包含从最基础的节点创建到话题(Topic)、服务(Service)通信，再到 turtlesim 综合实验的一系列示例。每个示例都带有中文注释，适合作为 ROS 2 入门教程参考。

## 环境依赖

- ROS 2（推荐 Humble / Foxy，基于 `ament_python` 构建类型）
- Python 3
- 功能包运行依赖：
  - `rclpy`
  - `std_msgs`
  - `geometry_msgs`
  - `example_interfaces`（`server` / `client` 示例需要）
  - `turtlesim`（`turtle_find_mother` 示例需要）

## 目录结构

```
ros2_ws/
└── src/
    └── my_py_pkg/
        ├── my_py_pkg/
        │   ├── my_node.py            # 基础节点 + 定时器
        │   ├── hello_world.py        # Hello World 定时打印
        │   ├── publisher.py          # 话题发布者
        │   ├── subscriber.py         # 话题订阅者
        │   ├── server.py             # 服务端（加法）
        │   ├── client.py             # 服务客户端
        │   └── turtle_find_mother.py # turtlesim 综合实验：小乌龟找妈妈
        ├── test/                     # ament 风格 lint 测试
        ├── package.xml
        ├── setup.py
        └── setup.cfg
```

## 示例说明

| 入口命令 | 源文件 | 说明 |
| --- | --- | --- |
| `ros2 run my_py_pkg py_node` | [my_node.py](src/my_py_pkg/my_py_pkg/my_node.py) | 最基础的节点：继承 `Node`、创建 1Hz 定时器，每秒打印计数。 |
| `ros2 run my_py_pkg hello_world` | [hello_world.py](src/my_py_pkg/my_py_pkg/hello_world.py) | 每 5 秒打印一次 `Hello_World!`，演示定时器周期。 |
| `ros2 run my_py_pkg publisher` | [publisher.py](src/my_py_pkg/my_py_pkg/publisher.py) | 向 `/chatter` 话题以 1Hz 发布 `std_msgs/String` 消息。 |
| `ros2 run my_py_pkg subscriber` | [subscriber.py](src/my_py_pkg/my_py_pkg/subscriber.py) | 订阅 `/chatter`，收到消息即打印。需与 publisher 配合使用。 |
| `ros2 run my_py_pkg server` | [server.py](src/my_py_pkg/my_py_pkg/server.py) | 提供 `/add_two_ints` 服务，返回两整数之和（`example_interfaces/AddTwoInts`）。 |
| `ros2 run my_py_pkg client` | [client.py](src/my_py_pkg/my_py_pkg/client.py) | 异步调用 `/add_two_ints`，示例默认计算 `3 + 5`。 |
| `ros2 run my_py_pkg turtle_find_mother` | [turtle_find_mother.py](src/my_py_pkg/my_py_pkg/turtle_find_mother.py) | 综合实验：在 turtlesim 中生成“妈妈龟”，小乌龟自主追逐直至相遇，综合运用 Service + Topic。 |

## 构建与运行

### 1. 构建

在 ROS 2 工作空间根目录下执行：

```bash
cd ros2_ws
colcon build --packages-select my_py_pkg
```

### 2. 加载环境

```bash
source install/setup.bash
```

> Windows 下请使用 `call install\setup.bat`（CMD）或对应 ROS 2 提供的脚本。

### 3. 运行示例

```bash
# 例：运行话题通信
ros2 run my_py_pkg publisher    # 终端 1
ros2 run my_py_pkg subscriber   # 终端 2
```

### 4. 运行小乌龟找妈妈实验

需要两个终端：

```bash
# 终端 1：启动 turtlesim
ros2 run turtlesim turtlesim_node

# 终端 2：启动实验节点
ros2 run my_py_pkg turtle_find_mother
```

实验流程：
1. 节点通过 `/spawn` 服务在 `(2, 2)` 处生成“妈妈龟”；
2. 妈妈龟缓慢转圈移动；
3. 小乌龟根据 `Pose` 反馈计算距离与朝向角，转向并对准后全速追逐；
4. 距离小于停止阈值（`0.3m`）时判定“找到妈妈”，停止运动。

## 测试

包内附带 ament 风格的代码规范测试（版权、flake8、pep257）：

```bash
colcon test --packages-select my_py_pkg
colcon test-result --verbose
```

## 许可证

本项目采用 MIT 许可证，详见 [package.xml](src/my_py_pkg/package.xml)。
