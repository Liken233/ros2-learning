#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String           # 【1】导入消息类型

class PublisherNode(Node):
    def __init__(self):
        super().__init__('pub_node')
        
        # 【2】创建发布者
        # create_publisher(消息类型, 话题名, 队列大小)
        self.pub = self.create_publisher(
            String,                           # 消息类型
            '/chatter',                       # 话题名
            10                                # QoS队列大小
        )
        
        # 【3】创建定时器，1Hz 发布频率
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.count = 0
    
    def timer_callback(self):
        # 【4】构建消息
        msg = String()
        msg.data = f'Hello {self.count}'
        
        # 【5】发布消息
        self.pub.publish(msg)
        self.get_logger().info(f'发布: {msg.data}')
        self.count += 1

def main(args=None):
    rclpy.init(args=args)
    node = PublisherNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()