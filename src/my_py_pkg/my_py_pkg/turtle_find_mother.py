#!/usr/bin/env python3
"""
实验：小乌龟找妈妈
综合运用 Service + Topic 通信机制
"""

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
from turtlesim.srv import Spawn
import math


class TurtleFindMother(Node):
    def __init__(self):
        super().__init__('turtle_find_mother')
        
        # ========== 状态变量 ==========
        self.turtle_pose = None      # 小乌龟位姿
        self.mother_pose = None      # 妈妈位姿
        self.mother_spawned = False  # 妈妈是否已生成
        self.found = False           # 是否找到妈妈
        
        # ========== 参数配置 ==========
        self.mother_speed = 0.3      # 妈妈移动速度
        self.chase_speed = 2.0       # 小乌龟追逐速度
        self.stop_distance = 0.3     # 停止距离阈值
        
        # ========== Service 客户端：生成妈妈 ==========
        self.spawn_cli = self.create_client(Spawn, '/spawn')
        while not self.spawn_cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('等待 /spawn 服务...')
        
        # ========== Topic 发布者 ==========
        # 控制妈妈移动
        self.mother_cmd_pub = self.create_publisher(
            Twist, '/mother/cmd_vel', 10)
        # 控制小乌龟移动
        self.turtle_cmd_pub = self.create_publisher(
            Twist, '/turtle1/cmd_vel', 10)
        
        # ========== Topic 订阅者 ==========
        # 订阅小乌龟位姿
        self.turtle_sub = self.create_subscription(
            Pose, '/turtle1/pose', self.turtle_pose_callback, 10)
        # 订阅妈妈位姿
        self.mother_sub = self.create_subscription(
            Pose, '/mother/pose', self.mother_pose_callback, 10)
        
        # ========== 定时器 ==========
        # 10Hz 控制频率
        self.timer = self.create_timer(0.1, self.control_loop)
        
        # 生成妈妈
        self.spawn_mother()
        
        self.get_logger().info('🐢 小乌龟找妈妈实验启动！')

    # ========== Service 调用：生成妈妈 ==========
    def spawn_mother(self):
        """通过 /spawn 服务生成妈妈龟"""
        req = Spawn.Request()
        req.x = 2.0           # 妈妈初始位置
        req.y = 2.0
        req.theta = 0.0
        req.name = 'mother'
        
        future = self.spawn_cli.call_async(req)
        rclpy.spin_until_future_complete(self, future, timeout_sec=2.0)
        
        if future.result() is not None:
            self.mother_spawned = True
            self.get_logger().info(
                f'✅ 妈妈已生成！位置: ({req.x}, {req.y})')
        else:
            self.get_logger().error('生成妈妈失败！小乌龟没有妈妈啦！')

    # ========== Topic 回调：获取位姿 ==========
    def turtle_pose_callback(self, msg):
        """小乌龟位姿回调"""
        self.turtle_pose = msg

    def mother_pose_callback(self, msg):
        """妈妈位姿回调"""
        self.mother_pose = msg

    # ========== 控制逻辑 ==========
    def control_loop(self):
        """主控制循环：妈妈移动 + 小乌龟追逐"""
        
        # 等待位姿数据就绪
        if self.turtle_pose is None or self.mother_pose is None:
            return
        
        # 如果已经找到妈妈，停止所有移动
        if self.found:
            self.stop_all()
            return
        
        # ========== 1. 控制妈妈缓慢移动（画小圆）==========
        mother_cmd = Twist()
        mother_cmd.linear.x = self.mother_speed
        mother_cmd.angular.z = 0.5  # 缓慢转圈
        self.mother_cmd_pub.publish(mother_cmd)
        
        # ========== 2. 计算小乌龟到妈妈的距离和角度 ==========
        dx = self.mother_pose.x - self.turtle_pose.x
        dy = self.mother_pose.y - self.turtle_pose.y
        distance = math.sqrt(dx**2 + dy**2)
        
        # 目标角度（朝向妈妈）
        target_angle = math.atan2(dy, dx)
        # 当前角度误差
        angle_error = self.normalize_angle(target_angle - self.turtle_pose.theta)
        
        # ========== 3. 判断是否到达 ==========
        if distance < self.stop_distance:
            self.found = True
            self.stop_all()
            self.get_logger().info('小乌龟找到妈妈了！')
            self.get_logger().info(
                f'最终距离: {distance:.3f}m, '
                f'小乌龟位置: ({self.turtle_pose.x:.2f}, {self.turtle_pose.y:.2f})')
            return
        
        # ========== 4. 控制小乌龟追逐 ==========
        turtle_cmd = Twist()
        
        # 角度控制：先转向妈妈
        if abs(angle_error) > 0.2:
            turtle_cmd.angular.z = 2.0 * angle_error
            turtle_cmd.linear.x = 0.5  # 转向时缓慢前进
        else:
            # 对准后全速前进
            turtle_cmd.linear.x = self.chase_speed
            turtle_cmd.angular.z = 0.3 * angle_error  # 微调角度
        
        self.turtle_cmd_pub.publish(turtle_cmd)
        
        # 打印状态（每2秒一次，避免刷屏）
        if int(self.get_clock().now().nanoseconds / 1e9) % 2 == 0:
            self.get_logger().info(
                f'距离妈妈: {distance:.2f}m, 角度差: {angle_error:.2f}rad')

    def stop_all(self):
        """停止所有海龟移动"""
        stop_cmd = Twist()  # 默认全零
        turtle_cmd = Twist()
        turtle_cmd.angular.z = 20.0
        
        self.turtle_cmd_pub.publish(turtle_cmd)
        self.mother_cmd_pub.publish(stop_cmd)
        
        #self.get_logger().info('所有海龟已停止')

    def normalize_angle(self, angle):
        """角度归一化到 [-pi, pi]"""
        while angle > math.pi:
            angle -= 2 * math.pi
        while angle < -math.pi:
            angle += 2 * math.pi
        return angle


def main(args=None):
    rclpy.init(args=args)
    node = TurtleFindMother()
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info('实验中断')
    finally:
        node.stop_all()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()