import rclpy
import serial
from std_msgs.msg import String
from rclpy.node import Node

global ardu
global data
global pub1
global pub2

def callTime1(): #----------------------------------------------callTime
    global ardu
    global data
    global pub1
    global pub2    
    if rclpy.ok() and ardu.is_open:
        data = ardu.readline()
        try: 
            
            x = data.decode('utf-8').strip()
            
            if x.startswith("S3:"):
                msg = String()
                msg.data = x
                print(x)
                pub1.publish(msg)
        except: 
            return
def callTime2(): #----------------------------------------------callTime
    global ardu
    global data
    global pub1
    global pub2    
    if rclpy.ok() and ardu.is_open:
        data = ardu.readline()
        try: 
            
            x = data.decode('utf-8').strip()
            
            if x.startswith("S4:"):
                msg = String()
                msg.data = x
                print(x)
                pub1.publish(msg)
        except: 
            return


def createArduino(node:Node):
    port = node.get_parameter("port").value
    baudRate = node.get_parameter("baudRate").value
    ardu = serial.Serial(port,baudRate,timeout=1)
    return ardu


def main():
    global ardu 
    global data
    global pub1
    global pub2
    
    #init
    rclpy.init()
    
    #create a node
    node = rclpy.create_node("serialSensor")
    
    #create a publisher
    pub1 = node.create_publisher(String,"fs3",1)
    pub2 = node.create_publisher(String,"fs4",1)
    
    #create a timer
    timer1 = node.create_timer(0.2,callTime1)
    timer2 = node.create_timer(0.2,callTime1)
    
    #declare node parameters
    node.declare_parameter("port","/dev/ttyUSB0")
    node.declare_parameter("baudRate",1152000)
    
    #create a arduino
    ardu = createArduino(node)
    data = ardu.readline()
    

    
    #keep alive the node
    rclpy.spin(node)
     
    #End program
    rclpy.shutdown()
    node.destroy_node()
    
if __name__ == '__main__':
    main()