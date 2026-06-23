#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String           # 【1】消息类型必须与发布者一致

class SubscriberNode(Node):
    def __init__(self):
        super().__init__('sub_node')
        
        # 【2】创建订阅者
        # create_subscription(消息类型, 话题名, 回调函数, 队列大小)
        self.sub = self.create_subscription(
            String,                           # 消息类型
            '/chatter',                       # 话题名（必须与发布者相同）
            self.callback,                    # 回调函数
            10                                # QoS队列大小
        )
        
        self.get_logger().info('订阅者已启动，等待消息...')
    
    def callback(self, msg):                  # 【3】回调函数
        # msg 即为接收到的消息对象
        self.get_logger().info(f'收到: {msg.data}')

def main(args=None):
    rclpy.init(args=args)
    node = SubscriberNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()