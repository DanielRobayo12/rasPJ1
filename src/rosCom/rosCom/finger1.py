import rclpy
import serial
from std_msgs.msg import String
from rclpy.node import Node

global sensors
global pub1

sensors = {
    "s1": 0.0,
    "s2": 0.0,
    "s3": 0.0,
    "s4": 0.0,
    "s5": 0.0,
}

def cast(msg:str,name:str):
    try:
        cast_msg = float(msg)
        return cast_msg
    except:
        print(f"Error in: {name}")
        return 0
    
    
def filter(name:String, new_valor:float,alpha:float) -> float:
    global sensors
    #assing the last variable
    last = sensors[name]
    #fliter
    new = alpha*new_valor+(1 - alpha)*last
    return new

def callBack1(msg: String): #-----------------------------------------------------------
    global sensors
    
    #Star the string in pose 3 and cast to float
    msg2 = msg.data[3:]
    value = cast(msg2,msg.data)
    value_filter = filter("s1",value,0.9)
    sensors["s1"] = value_filter
    
    #print filteted menssage
    print(f"Mensagge ros2 recibed Finger1: {value}")

    
def callBack2(msg: String): #-----------------------------------------------------------
    global sensors
    
    #Star the string in pose 3 and cast to float
    msg2 = msg.data[3:]
    value = cast(msg2,msg.data)
   # value_filter = filter("s2",value,0.5)
    sensors["s2"] = value #value_filter
    
    #print filteted menssage
    print(f"Mensagge ros2 recibed Finger2: {value}")
    
def callBack3(msg: String): #-----------------------------------------------------------
    global sensors
    
    #Star the string in pose 3 and cast to float
    msg2 = msg.data[3:]
    value = cast(msg2,msg.data)
    value_filter = filter("s3",value,0.5)
    sensors["s3"] = value_filter
    
    #print filteted menssage
    print(f"Mensagge ros2 recibed Finger3: {value}")
    
def callBack4(msg: String): #-----------------------------------------------------------
    global sensors
    
    #Star the string in pose 3 and cast to float
    msg2= msg.data[3:]
    value = cast(msg2,msg.data)
    value_filter = filter("s4",value,0.5)
    sensors["s4"] = value_filter
    
    #print filteted menssage
    print(f"Mensagge ros2 recibed Finger4: {value}")
    
def callBack5(msg: String): #-----------------------------------------------------------
    global sensors
    
    #Star the string in pose 3 and cast to float
    msg2 = msg.data[3:]
    value = cast(msg2,msg.data)
    value_filter = filter("s5",value,0.5)
    sensors["s5"] = value_filter
    
    #print filteted menssage
    print(f"Mensagge ros2 recibed Finger5: {value}")
    
def callTime():
    global sensors
    global pub1
    
    d1 = "F1:"+str(sensors["s1"])+"\n"
    d2 = "F2:"+str(sensors["s2"])+"\n"
    d3 = "F3:"+str(sensors["s3"])+"\n"
    d4 = "F4:"+str(sensors["s4"])+"\n"
    d5 = "F5:"+str(sensors["s5"])+"\n"
    
    com = d1+d2+d3+d4+d5
    msg = String()
    msg.data = com
    #print(f"{com}\n")
    
    pub1.publish(msg)
    
    
def main(): 
    global pub1
    
    #init
    rclpy.init()
    
    #create a node
    node = rclpy.create_node("serialFinger1")
    
    #create a subscriber                   sensor node
    sub1 = node.create_subscription(String,"/fs1",callBack1,1)
    sub2 = node.create_subscription(String,"/fs2",callBack2,1)
    sub3 = node.create_subscription(String,"/fs3",callBack3,1)
    sub4 = node.create_subscription(String,"/fs4",callBack4,1)
    sub5 = node.create_subscription(String,"/fs5",callBack5,1)
    
    #Create the publisher
    pub1 = node.create_publisher(String,"fsg",1)
    
    #create a timer for the publisher
    time1 = node.create_timer(0.002,callTime)
    
    #keep alive the node
    rclpy.spin(node)
    
    #shutdown
    rclpy.shutdown()
    node.destroy_node()


if __name__ == '__main__':
    main()
    
