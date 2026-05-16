// data logging for sugar motor test stand
const int pinPT = 34;
const int pinLC = 32;
const int pinLED = 2;

void setup() {
  // put your setup code here, to run once:
  pinMode(pinLED,OUTPUT);
  pinMode(pinLC,INPUT);
  pinMode(pinPT,INPUT);
  Serial.begin(115200);
  // this allows time for serial connection before printing the CSV header
  delay(5000);
  // CSV log file header
  Serial.printf("\n\nTime(ms),PT(raw),PT(volts),LC(raw),LC(volts)\n");
}

void loop() {
  // put your main code here, to run repeatedly:

  // Blink the LED to indicate sampling rate
  delay(50);
  digitalWrite(pinLED,HIGH);
  delay(50);
  digitalWrite(pinLED,LOW);

  int rawPT = analogRead(pinPT);
  int rawLC = analogRead(pinLC);
  int t = millis();

  // this calibration equation was found using linear regression of 
  // a set of 20 data points using the actual voltage divider
  // This is much more precise than using the datasheet values for Vref,
  // attenuation ratio, and assuming resistor values are the same 
  float voltsPT = 0.001677214 * rawPT + 0.2895049596;
  
  // temporarily using same equation but divided by 2 since no voltage divider
  float voltsLC = (0.001677214 * rawLC + 0.2895049596)/2;
  
  Serial.printf("%u,%u,%.3f,%u,%.3f\n",t,rawPT,voltsPT,rawLC,voltsLC);
}
