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
            
            if x.startswith("S4:"):
                msg = String()
                msg.data = x
                print(x)
                pub.publish(msg)
        except: 
            return
        
        
        
def createArcuino(node:Node):
    port = node.get_parameter("port").value
    baudRate = node.get_parameter("baudRate").value
    ardu = serial.Serial(port,baudRate,timeout=1)
    return ardu

def main():
    global ardu
    global pub
    
    #init
    rclpy.init()
    
    #create a node
    node = rclpy.create_node("serialSensor4")
    
    #create a publisher
    pub = node.create_publisher(String,"fs4",1)
    
    #create a timer
    timer = node.create_timer(0.2,callTime)
    
    #declare parameters from node
    node.declare_parameter("port","/dev/ttyUSB0")
    node.declare_parameter("baudRate",115200) 
    
    #create a arduino
    ardu = createArcuino(node)
    
    #keep alive the node
    rclpy.spin(node)
    
    #End the program
    rclpy.shutdown()
    node.destroy_node()
    

if __name__ == '__main__':
    main()