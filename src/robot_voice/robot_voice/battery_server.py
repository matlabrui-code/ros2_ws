
import rclpy
from rclpy.node import Node
from example_interfaces.srv import Trigger


class BatteryServer(Node):

    def __init__(self):
        super().__init__('battery_server')

        # 模拟机器人当前电量
        self.battery_level = 85

        # 创建 Service 服务端
        self.service = self.create_service(
            Trigger,
            'battery_check',
            self.battery_callback
        )

        self.get_logger().info('机器人电量查询服务已启动')

    # 接收到客户端请求时执行
    def battery_callback(self, request, response):

        response.success = True
        response.message = f'机器人当前电量为 {self.battery_level}%'

        self.get_logger().info(response.message)

        return response


def main(args=None):

    rclpy.init(args=args)

    node = BatteryServer()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()


# create_service()	创建服务端
# Trigger	使用 ROS 2 自带的服务接口
# battery_check	服务名称
# battery_callback()	收到请求后执行的函数
# response.success	返回是否成功
# response.message	返回具体内容
# rclpy.spin()	保持节点运行并处理请求