import rclpy
import serial
from std_msgs.msg import String
from rclpy.node import Node

global arduino
global publisher1
global publisher3
global publisher4
global publisher5

def callTime1(): #----------------------------------------------callTime1
    global arduino
    global publisher1
    global publisher2
    global publisher3
    global publisher4
    global publisher5
     
    if rclpy.ok() and arduino.is_open:
        data = arduino.readline() 
        if  data.strip():
            try: 
        
                x = data.decode('utf-8').strip()
                lines = x.split("\n")
                
                
                for line in lines:
                    
                    msg = String()
                    msg.data = line

                    if line.startswith("S1:"):
                        publisher1.publish(msg)
                    elif line.startswith("S2:"):
                        publisher2.publish(msg)
                    elif line.startswith("S3:"):
                        publisher3.publish(msg)
                    elif line.startswith("S4:"):
                        publisher4.publish(msg)
                    elif line.startswith("S5:"):
                        publisher5.publish(msg)
                
                    print(msg)

            except: 
                return
        

def createArduino(msg: Node): #--------------------------CreateArduino
    port = msg.get_parameter("port").value
    baudRate = msg.get_parameter("baudRate").value
    arduino = serial.Serial(port,baudRate,timeout=0.1)
    return arduino

def main():#------------------------------------------------------//////////////////////////////    main
    global arduino 
    global publisher1
    global publisher2
    global publisher3
    global publisher4
    global publisher5
    #init
    rclpy.init()
    
    #creante a node
    node = rclpy.create_node("serialSenso1")
    
    #Create a publisher 
    publisher1 = node.create_publisher(String,"fs1",1)
    publisher2 = node.create_publisher(String,"fs2",1)
    publisher3 = node.create_publisher(String,"fs3",1)
    publisher4 = node.create_publisher(String,"fs4",1)
    publisher5 = node.create_publisher(String,"fs5",1)
    
    #create a Timer
    timer1 = node.create_timer(0.002,callTime1)
    
    #create parameters
    node.declare_parameter("port","/dev/ttyUSB0")
    node.declare_parameter("baudRate",230400)
    
    arduino = createArduino(node)
    
    
    #keep alive the node
    rclpy.spin(node)
    
    #end program
    rclpy.shutdown()
    node.destroy_node()
    
if __name__ == '__main__':
    main()