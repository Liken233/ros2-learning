#!/usr/bin/env python3
import rclpy
from rclpy.node import Node

class MyNode(Node):                          # 【1】继承 Node 类
    def __init__(self):
        super().__init__('my_node')          # 【2】节点名称
        
        self.get_logger().info('节点已启动')  # 【3】日志输出
        
        # 【4】定时器：1秒周期，调用 timer_callback
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.count = 0
    
    def timer_callback(self):
        self.count += 1
        self.get_logger().info(f'计数: {self.count}')

def main(args=None):                          # 【5】入口函数
    rclpy.init(args=args)                     # 【6】初始化 rclpy
    node = MyNode()                           # 【7】实例化节点
    rclpy.spin(node)                          # 【8】进入事件循环
    node.destroy_node()                       # 【9】销毁节点
    rclpy.shutdown()                          # 【10】关闭 rclpy

if __name__ == '__main__':
    main()