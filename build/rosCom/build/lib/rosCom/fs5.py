import rclpy 
import serial
from std_msgs.msg import String
from rclpy.node import Node

global ardu 
global pub

def callTime(): #----------------------------------------------callTime
    global ardu
    global pub    
    if rclpy.ok() and ardu.is_open:
        data = ardu.readline()
        try: 
            
            x = data.decode('utf-8').strip()
            
            if x.startswith("S5:"):
                msg = String()
                msg.data = x
                print(x)
                pub.publish(msg)
        except: 
            return
    
def createArduino(node:Node):
    port = node.get_parameter("port").value
    baudRate = node.get_parameter("baudRate").value
    return serial.Serial(port,baudRate,timeout=1)

def main():
    global ardu
    global pub
    
    #init
    rclpy.init()
    
    #create a node
    node = rclpy.create_node("serialSensor5")
    
    #create a publisher
    pub = node.create_publisher(String,"fs5",1)
    
    #create a timer
    timer = node.create_timer(0.2,callTime)
    
    #declare parameters
    node.declare_parameter("port","/dev/ttyUSB0")
    node.declare_parameter("baudRate",115200) 
    
    #cerate a arduino
    ardu = createArduino(node)
    
    #keep the node alive
    rclpy.spin(node)
    
    #End program
    rclpy.shutdown()
    node.destroy_node()
    
    
if __name__ == '__main__':
    main()
    
    