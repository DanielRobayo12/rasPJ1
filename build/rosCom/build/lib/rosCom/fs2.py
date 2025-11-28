import rclpy 
import serial
from std_msgs.msg import String
from rclpy.node import Node

global ardu
global publisher

def callback_time():
    global ardu
    global publisher
    
    if rclpy.ok() and ardu.is_open:
        data = ardu.readline()
        
        x = data.decode("utf-8").strip()
        try:
            if x.startswith("S2"):
                msg = String()
                msg.data = data.decode('utf-8').strip()
                print(x)
                publisher.publish(msg)
        except:
            return
              

def createArdu(node:Node):
    port = node.get_parameter("port").value
    baudRate = node.get_parameter("baudRate").value
    ardu = serial.Serial(port,baudRate,timeout=0.1)
    return ardu



def main():
    global ardu
    global publisher
    #init
    rclpy.init()
    
    #create a node
    node = rclpy.create_node("serialSensor1")
    
    #create a publisher
    publisher = node .create_publisher(String,"fs2",1)
    
    #create a timer
    timer = node.create_timer(0.02,callback_time)
    
    #define arduino
    node.declare_parameter("port","/dev/ttyUSB0")
    node.declare_parameter("baudRate",115200)
    
    #create arduino
    ardu = createArdu(node)
    
    #keep alive the node
    rclpy.spin(node)
    
    #end program
    rclpy.shutdown()
    node.destroy_node()
    
    
if __name__ == '__main__':
    main()
     