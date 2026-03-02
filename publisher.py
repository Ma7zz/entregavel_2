import rclpy
from rclpy.node import Node
from robcomp_interfaces.msg import PubSubAPS

class PublisherNode(Node):
    def __init__(self):
        super().__init__('publisher_node')
        self.publisher_pub = self.create_publisher(PubSubAPS, '/publisher', 10)
        self.timer = self.create_timer(0.25, self.control)
        self.counter = 0

    def control(self):
        self.counter += 1
        current_time = self.get_clock().now().to_msg()
        print(f"Olá, são {current_time.sec}.{current_time._nanosec} e estou publicando pela {self.counter}ª vez")
        mensagem = PubSubAPS()
        mensagem.counter = self.counter
        mensagem.timestamp = current_time
        self.publisher_pub.publish(mensagem)


def main(args=None):
    rclpy.init(args=args)
    node = PublisherNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()