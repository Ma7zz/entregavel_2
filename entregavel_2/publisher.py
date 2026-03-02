import rclpy
from rclpy.node import Node
from robcomp_interfaces.msg import PubSubAPS
from rclpy.qos import ReliabilityPolicy, QoSProfile

class Subscriber(Node):
    def _init_(self):
        super()._init_('subscriber')
        self.x = 0.0
        self.y = 0.0

        self.subscriber_sub = self.create_subscription(
            PubSubAPS,
            '/publisher',
            self.sub_callback,
            QoSProfile(depth=10, reliability=ReliabilityPolicy.RELIABLE)
        )

        self.timer = self.create_timer(0.25, self.control)

    def sub_callback(self, menssagem: PubSubAPS):
        self.time = menssagem.timestamp
        self.counter = menssagem.counter

    def control(self):
        time_curr = self.get_clock().now().to_msg()
        segundo_diff = time_curr.sec - self.time.sec
        nanoseg_diff = time_curr.nanosec - self.time.nanosec
        print(f"{self.time}")
        print(f"Olá, estou recebendo a mensagem: {self.counter} que demorou {segundo_diff}.{nanoseg_diff} segundos para ser recebida")

def main(args=None):    
    rclpy.init(args=args)
    node = Subscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '_main_':
    main()