import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64
from example_interfaces.srv import SetBool

class NumberCounter(Node):
    def __init__(self):
        super().__init__("number_counter")
        self.counter_= 0

        self.counter_publisher_ = self.create_publisher(Int64,"number_count",10)
        self.subscriber_ = self.create_subscription(Int64,"number",self.call_back_counter,10)
        self.reset_counter_service_ = self.create_service(SetBool,"reset counter")
        self.get_logger().info("number_counter has been started")


    def call_back_counter(self,msg):
        self.counter_ += msg.data
        self.get_logger().info(f"number: {self.counter_}")

        counter_msg = Int64()
        counter_msg.data = self.counter_
        self.counter_publisher_.publish(counter_msg)
    
    def call_back_reset_counter(self,request,response):

    



def main(args=None):
    rclpy.init(args=args)
    node=NumberCounter()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__== "__main__":
    main()

