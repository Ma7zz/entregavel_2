import rclpy
from rclpy.node import Node
from robcomp_interfaces.msg import PubSubAPS
from rclpy.qos import ReliabilityPolicy, QoSProfile

class Subscriber(Node):
    def __init__(self):
        super().__init__('subscriber')
        self.x = 0.0
        self.y = 0.0

        self.subscriber_sub = self.create_subscription(
            PubSubAPS,
            '/publisher',
            self.sub_callback,
            QoSProfile(depth=10, reliability=ReliabilityPolicy.RELIABLE)
        )

        self.timer = self.create_timer(0.25, self.control)

    def sub_callback(self, msg: PubSubAPS):
        self.time = msg.timestamp
        self.counter = msg.counter

    def control(self):
        time_now = self.get_clock().now().to_msg()
        seg = time_now.sec - self.time.sec
        nseg = time_now.nanosec - self.time.nanosec
        print(f"{self.time}")
        print(f"Olá, estou recebendo a mensagem: {self.counter} que demorou {seg}.{nseg} segundos para ser recebida")

def main(args=None):
    rclpy.init(args=args)
    node = Subscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()