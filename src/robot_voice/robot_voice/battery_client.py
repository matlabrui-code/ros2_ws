
import rclpy
from rclpy.node import Node
from example_interfaces.srv import Trigger


class BatteryClient(Node):

    def __init__(self):
        super().__init__('battery_client')

        # 创建 Service 客户端
        self.client = self.create_client(
            Trigger,
            'battery_check'
        )

        self.get_logger().info('电量查询客户端已启动')

    def check_battery(self):

        # 等待服务端上线
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('等待机器人电量服务...')

        # 创建请求
        request = Trigger.Request()

        # 异步发送请求
        future = self.client.call_async(request)

        # 等待服务端响应
        rclpy.spin_until_future_complete(self, future)

        # 获取响应
        response = future.result()

        if response is not None and response.success:
            self.get_logger().info(
                f'查询成功：{response.message}'
            )
        else:
            self.get_logger().error('电量查询失败')


def main(args=None):

    rclpy.init(args=args)

    node = BatteryClient()

    try:
        node.check_battery()

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
