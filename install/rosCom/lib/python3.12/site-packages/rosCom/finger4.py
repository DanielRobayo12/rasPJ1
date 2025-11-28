import rclpy
import serial
from std_msgs.msg import String
from rclpy.node import Node

global ardu

def callback(msg:String):
    global ardu
    msg.data = msg.data[3:]
    print(f"Mensagge ros2 recibed Finger4: {msg.data}")
    ardu.write(f"F4: {msg.data}\n".encode("utf-8"))
    
def createArduino(std:Node):
    port = std.get_parameter("port").value
    baudRate = std.get_parameter("baudRate").value
    ardu = serial.Serial(port,baudRate,timeout=1)
    return ardu

def main():
    global ardu 
    #init  
    rclpy.init()
    
    #create a node
    node = rclpy.create_node("serialFinger4")
    
    #create a subscriptor
    sub = node.create_subscription(String,"/fs4",callback,1)
    
    #declare parameters from serial comunication node
    node.declare_parameter("port","/dev/ttyUSB0")
    node.declare_parameter("baudRate",115200) 
    
    #create a serial comunication
    ardu = createArduino(node)
    
    #keep alive the node
    rclpy.spin(node)
    
    #shutdown
    rclpy.shutdown()
    node.destroy_node()
    
if __name__ == "__main__":
    main()