#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts  # 【1】服务类型

class ServiceClient(Node):
    def __init__(self):
        super().__init__('add_client')
        
        # 【2】创建客户端
        self.cli = self.create_client(
            AddTwoInts,                       # 服务类型
            '/add_two_ints'                   # 服务名
        )
        
        # 【3】等待服务端上线
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('等待服务端...')
        
        self.get_logger().info('服务端已连接')
    
    def send_request(self, a, b):
        # 【4】构建请求
        req = AddTwoInts.Request()
        req.a = a
        req.b = b
        
        # 【5】异步调用
        self.get_logger().info(f'发送请求: {a} + {b}')
        future = self.cli.call_async(req)
        
        # 【6】等待响应完成（阻塞式）
        rclpy.spin_until_future_complete(self, future, timeout_sec=5.0)
        
        # 【7】获取结果
        if future.result() is not None:
            response = future.result()
            self.get_logger().info(f'收到结果: {response.sum}')
            return response.sum
        else:
            self.get_logger().error('服务调用失败')
            return None

def main(args=None):
    rclpy.init(args=args)
    node = ServiceClient()
    result = node.send_request(3, 5)          # 调用服务
    node.get_logger().info(f'最终结果: {result}')
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()