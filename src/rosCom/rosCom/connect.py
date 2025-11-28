import rclpy
import serial
from std_msgs.msg import String
from rclpy.node import Node

global ardu

def callBack(msg:String):
    global ardu
    ardu.write(msg.data.encode("utf-8"))
    ardu.flush()
    print(msg.data)

def createArduino(node:Node):
    port = node.get_parameter("port").value
    baudRate = node.get_parameter("baudRate").value
    ardu = serial.Serial(port,baudRate,timeout=0.01)
    return ardu
    
def main():
    global ardu
    #init
    rclpy.init()
    
    #create a node
    node = rclpy.create_node("SerialConnect")
    
    #create a subscriber
    sub = node.create_subscription(String,'fsg',callBack,1)
    
    #Declare arduino parameters
    node.declare_parameter("port","/dev/ttyUSB0")
    node.declare_parameter("baudRate",230400)
    
    #create arduino
    ardu = createArduino(node)  
    
    #Keep the node alive
    rclpy.spin(node)
    
    #shutdown the program
    rclpy.shutdown()
    node.destroy_node
    
if __name__ == '__main__':
    main()