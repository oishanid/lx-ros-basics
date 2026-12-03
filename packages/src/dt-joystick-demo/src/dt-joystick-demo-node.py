#!/usr/bin/env python3

import os

import rospy
from duckietown_msgs.msg import WheelsCmdStamped
from sensor_msgs.msg import Joy


class DTJoystickDemoNode:
    def __init__(self):
        rospy.init_node("dt_joystick_demo_node")
        # Get & store vehicle name
        veh_name = os.environ["VEHICLE_NAME"]

        # Subscribe to joy data
        self.sub_joy = rospy.Subscriber(
            f"/{veh_name}/joy",
            Joy,
            self.process_joy,
            queue_size=1,
        )

        # Set up a way to publish wheel command data
        self.pub_wheel_cmds = rospy.Publisher(
            f"/{veh_name}/wheels_driver_node/wheels_cmd",
            WheelsCmdStamped,
            queue_size=1,
        )

    # Main function: process the incoming joystick data and
    # publish the wheel commands
    def process_joy(self, msg):
        cmd_to_publish = WheelsCmdStamped()
        cmd_to_publish.header = msg.header
        cmd_to_publish.vel_right = 0.0
        cmd_to_publish.vel_left = 0.0

        ### TODO! You need to fill in this part to set the left and right wheel commands based on the
        ### the incoming joystick data contained in `msg`
        cmd_to_publish.vel_right =  msg.axes[3]
        cmd_to_publish.vel_left = -(msg.axes[3])

        # Finally we publish the data
        self.pub_wheel_cmds.publish(cmd_to_publish)


if __name__ == "__main__":
    # Init node (by calling the class [constructor?] #oop)
    node = DTJoystickDemoNode()
    # Keep it spinning
    rospy.spin()