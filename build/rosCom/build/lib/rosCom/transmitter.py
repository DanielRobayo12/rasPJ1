import rclpy
import serial
from rclpy.node import Node
from std_msgs.msg import String

global ardu

#callback
def callBack(msg: String):
    global ardu
    print(msg.data)
    ardu.write(msg.data.encode('utf-8'))

#create serial coneccion wit parameters
def createArduino(node: Node):
    
    port = node.get_parameter('port').value
    baudRate = node.get_parameter('baudRate').value
    arduino = serial.Serial(port,baudRate,timeout=1)
    return arduino
    
def main():
    global ardu
    rclpy.init()
    
    #create a node
    node = rclpy.create_node("serialTransmitter")
    
    #create a suscribtor
    sub = node.create_subscription(String,"transmitter",callBack,10)
    
    #create parameters
    node.declare_parameter('port','/dev/ttyUSB0')
    node.declare_parameter('baudRate',115200)

    #create a serial chanel
    ardu = createArduino(node)
    
    rclpy.spin(node)
    
    #shutdown
    rclpy.shutdown()
    node.destroy_node()
    
if __name__ == '__main__':
    main()
    
    