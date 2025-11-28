    #include <Arduino.h>
    #include <ESP32Servo.h>
    #include <Adafruit_PWMServoDriver.h>

    Adafruit_PWMServoDriver pca = Adafruit_PWMServoDriver();

    int conversionD0(int);
    int conversionD1(int);
    int conversionD2(int);
    int conversionD3(int);
    int conversionD4(int);
    
    //Define GPIO pin sensors
    #define PIN_D1 36
    #define PIN_D2 39
    #define PIN_D3 34
    #define PIN_D4 35
    #define PIN_D5 25

    // sensors
    int sen1 = 0;
    int sen2 = 0;
    int sen3 = 0;
    int sen4 = 0;
    int sen5 = 0;

    
    void setup(){ //----------------------------------------------------
     Serial.begin(230400);
     Serial1.setTimeout(1);
     
     //Define pinOut PCA 
     Wire.begin(32,33);   //SDA = 32 | SCL = 33
     //started PCA
     pca.begin();
     //Sett frequenci PCA 50 ms
     pca.setPWMFreq(50);

     //Define pinIn sensors
     pinMode(PIN_D1,INPUT);
     pinMode(PIN_D2,INPUT);
     pinMode(PIN_D3,INPUT);
     pinMode(PIN_D4,INPUT);
     pinMode(PIN_D5,INPUT);

    pca.setPWM(0,0,150); 
    pca.setPWM(1,0,150);  //778 = 25°
    pca.setPWM(2,0,200);
    pca.setPWM(3,0,200); 
    pca.setPWM(4,0,200); 
    
    }
// 30-120
  void loop(){//---------------------------------------------------------
    
    
      //Read ROS2 data
      sen1 = analogRead(PIN_D1); //2400-1000
      sen2 = analogRead(PIN_D2); //1900-500
      sen3 = analogRead(PIN_D3);
      sen4 = analogRead(PIN_D4);
      sen5 = analogRead(PIN_D5);
      
      /*pca.setPWM(0,0,150);
      pca.setPWM(1,0,150);
      pca.setPWM(2,0,100);
      pca.setPWM(3,0,150);
      pca.setPWM(4,0,100);

      Serial.println("---------------------------");
      Serial.print("S1: ");
      Serial.println(sen1);
      Serial.print("S2: ");
      Serial.println(sen2);
      Serial.print("S3: ");
      Serial.println(sen3);
      Serial.print("S4: ");
      Serial.println(sen4);
      Serial.print("S5: ");
      Serial.println(sen5);*/

      
      String conS1 = "S1:" + String(sen1) + "\n";
      String conS2 = "S2:" + String(sen2) + "\n";
      String conS3 = "S3:" + String(sen3) + "\n";
      String conS4 = "S4:" + String(sen4) + "\n";
      String conS5 = "S5:" + String(sen5) + "\n";

      String concat = conS1 + conS2 + conS3 + conS4 + conS5;

      Serial.println(concat);
      Serial.flush();

      pca.setPWM(2,0,1000);
      pca.setPWM(3,0,1000); 
      pca.setPWM(4,0,1000); 
      
      if(Serial.available()){
        String input = Serial.readStringUntil('\n');
       // Serial.print(input);
        //Serial.print("\n");
      
      
      

      if(input.startsWith("F1")){
        
        int val1 = input.substring(3).toInt();
        pca.setPWM(0,0,conversionD0(val1));
        //Serial.print("Estado F1: Funcionando: ");
        //Serial.println(val1);
        

      }
      if(input.startsWith("F2")){
        int val2 = input.substring(3).toInt();
        pca.setPWM(1,0,conversionD1(val2));
        //Serial.print("Estado F2: Funcionando: ");
        //Serial.println(val2);
        
        
      }
      if(input.startsWith("F3")){
        int val3 = input.substring(3).toInt();
        //pca.setPWM(2,0,conversionD2(val3));
        //Serial.print("Estado F3: Funcionando: ");
        //Serial.println(val3);
       
        
      }
      if(input.startsWith("F4")){
        int val4 = input.substring(3).toInt();
        //pca.setPWM(3,0,2000);
        // pca.setPWM(3,0,)
        //Serial.print("Estado F4: Funcionando: ");
        //Serial.println(val4);
        
      }
      if(input.startsWith("F5")){
        //Serial.println("Estado F5: Funcionando: ");
        int val5 = input.substring(3).toInt();
        //pca.setPWM(4,0,200);
        // pca.setPWM(4,0,0);
      }

      
    }
   
   
  }
  //102 = 0°
  //307 = 90°
  //512 = 180°

  //200 = finguer up
  //400 = finguer down
  int conversionD0(int va1){//-----------------------------------------------
    return constrain(map(va1,800,1600,150,450),550,150); //2400-1000
  }
  int conversionD1(int va1){//-----------------------------------------------
    return constrain(map(va1,100,800,150,450),150,450); //2400-1000
  }
  int conversionD2(int va1){//-----------------------------------------------
    return constrain(map(va1,0,100,400,200),200,400); //1900-500
  }
  int conversionD3(int va1){//-----------------------------------------------
    return constrain(map(va1,150,1200,200,400),200,400); //1900-500
  }
  int conversionD4(int va1){//-----------------------------------------------
    return constrain(map(va1,10,1000,200,400),200,400); //1900-500
  }
 


