import rclpy 
from rclpy.node import Node
from example_interfaces.msg import String

class RobotStatePublisherNode(Node):

    def __init__(self):
        super().__init__("robot_state_publisher")

        self.publishers_ = self.create_publisher(String,"state_publisher",10)
        self.timer_ = self.create_timer(0.5,self.publis_state)
        self.get_logger().info("robot state has been started")
 


    def publis_state(self):
        msg=String()
        msg.data="hello"
        self.publishers_.publish(msg)




def main(args=None):
    rclpy.init(args=args)
    node = RobotStatePublisherNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__== "__main__":
    main()

