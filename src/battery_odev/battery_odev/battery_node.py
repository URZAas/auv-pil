import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from std_srvs.srv import Trigger


class BatteryNode(Node):
    def __init__(self):
        super().__init__('battery_node')
        self.level = 100.0
        self.publisher = self.create_publisher(Float32, '/battery_level', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.srv = self.create_service(Trigger, '/recharge', self.recharge_callback)

    def timer_callback(self):
        self.level = max(0.0, self.level - 1.0)
        msg = Float32()
        msg.data = self.level
        self.publisher.publish(msg)

    def recharge_callback(self, request, response):
        self.level = 100.0
        response.success = True
        response.message = 'Pil şarj edildi'
        self.get_logger().info('Pil %100 seviyesine dolduruldu.')
        return response


def main(args=None):
    rclpy.init(args=args)
    node = BatteryNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
