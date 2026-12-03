import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class VoicePublisher(Node):

    def __init__(self):
        super().__init__('voice_publisher')

        self.publisher = self.create_publisher(
            String,
            'voice_text',
            10
        )

        self.timer = self.create_timer(
            2.0,
            self.publish_message
        )

        self.count = 0

        self.get_logger().info('语音发布节点已启动')

    def publish_message(self):
        msg = String()

        self.count += 1
        msg.data = f'你好，主人，这是第 {self.count} 条语音消息'

        self.publisher.publish(msg)

        self.get_logger().info(f'发布消息：{msg.data}')


def main(args=None):
    rclpy.init(args=args)

    node = VoicePublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()