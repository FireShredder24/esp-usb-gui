// data logging for sugar motor test stand
int pinPT = 34;
int pinLC = 13;
int pinLED = 2;
int vref = 3300; // This is the internal ADC reference voltage of the ESP32
int envelope = 4095; // this is the range of the integer that you get from analogRead()
float divider_ratio = 2; // this is the inverse of the voltage divider ratio used to step down for the ESP32 ADC
int offset = 250; // this is a calibration value to correct the voltage reading

void setup() {
  // put your setup code here, to run once:
  pinMode(pinLED,OUTPUT);
  pinMode(pinPT,INPUT);
  Serial.begin(115200);
  delay(5000);
  Serial.printf("\n\nTime(ms),PT(raw),PT(millivolts)\n");
}

void loop() {
  // put your main code here, to run repeatedly:
  delay(50);
  digitalWrite(pinLED,HIGH);
  delay(50);
  digitalWrite(pinLED,LOW);
  int raw = analogRead(pinPT);
  float volts = vref * raw / envelope * divider_ratio + offset;
  Serial.printf("%u,%u,%.1f\n",millis(),raw,volts);
}
