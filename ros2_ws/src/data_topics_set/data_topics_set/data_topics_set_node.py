#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseArray, PoseStamped

class PoseBridgeNode(Node):
    def __init__(self):
        super().__init__('pose_bridge_node')

        self.subscription = self.create_subscription(
            PoseArray,
            '/position/info',
            self.pose_callback,
            10
        )

        self.publisher = self.create_publisher(PoseStamped, '/ground_truth/pose', 10)

        

        self.index = 1 

    def pose_callback(self, msg: PoseArray):
        if len(msg.poses) > self.index:
            pose = msg.poses[self.index]

            stamped = PoseStamped()
            stamped.header = msg.header
            stamped.header.frame_id = 'world'
            stamped.pose = pose

            self.publisher.publish(stamped)


    def destroy_node(self):
        super().destroy_node()
        self.get_logger().info('Shutting down bridge process...')

def main(args=None):
    rclpy.init(args=args)
    node = PoseBridgeNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
