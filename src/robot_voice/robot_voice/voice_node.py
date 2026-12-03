import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class VoiceNode(Node):

    def __init__(self):
        super().__init__('voice_node')

        self.subscription = self.create_subscription(
            String,
            'voice_text',
            self.voice_callback,
            10
        )

        self.get_logger().info('语音节点已启动，等待语音消息...')

    def voice_callback(self, msg):
        self.get_logger().info(f'收到语音文本：{msg.data}')


def main(args=None):
    rclpy.init(args=args)

    node = VoiceNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
