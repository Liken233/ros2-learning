#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts  # 【1】导入服务类型

class ServiceServer(Node):
    def __init__(self):
        super().__init__('add_server')
        
        # 【2】创建服务端
        # create_service(服务类型, 服务名, 回调函数)
        self.srv = self.create_service(
            AddTwoInts,                       # 服务类型
            '/add_two_ints',                  # 服务名
            self.add_callback                 # 回调函数
        )
        
        self.get_logger().info('服务端已启动：/add_two_ints')
    
    def add_callback(self, request, response):  # 【3】回调函数
        # request: 客户端发送的请求数据
        # response: 需要填充的响应数据
        
        # 【4】处理请求
        response.sum = request.a + request.b
        
        self.get_logger().info(
            f'收到请求: {request.a} + {request.b} = {response.sum}')
        
        # 【5】必须返回 response
        return response

def main(args=None):
    rclpy.init(args=args)
    node = ServiceServer()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()