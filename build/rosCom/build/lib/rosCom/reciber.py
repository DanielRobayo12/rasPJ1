import rclpy
import serial
import rclpy.node
from std_msgs.msg import String


def main():
    #init
    rclpy.init()
    
    #create a node
    node = rclpy.create_node("serialReciber")
    
