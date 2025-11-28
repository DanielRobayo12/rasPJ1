import serial
import rclpy
from std_msgs.msg import String
from rclpy.node import Node

global ardu

def callback(msg: String):
    global ardu
    msg.data = msg.data[3:]
    print(f"Mensagge ros2 recibed Finger2: {msg.data}")
    ardu.write(f"F2:{msg.data}\n".encode('utf-8'))

def createArduino(msg:Node):
    port = msg.get_parameter("port").value
    baudRate = msg.get_parameter("baudRate").value
    arduino = serial.Serial(port,baudRate,timeout=1)
    return arduino

def main():
    global ardu
    #init 
    rclpy.init()
    
    #create a node
    node = rclpy.create_node("serialFinger2")
    
    #create a subscriptor
    sub = node.create_subscription(String,"/fs2",callback,1)
    
    #define parameters node
    node.declare_parameter("port","/dev/ttyUSB0")
    node.declare_parameter("baudRate",115200)
    
    #create a serial comunicacion
    ardu = createArduino(node)
    
    #keep alive the node
    rclpy.spin(node)
    
    #shutdown
    rclpy.shutdown()
    node.destroy_node()

if __name__ == "__main__":
    main()