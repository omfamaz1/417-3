void setup() {
  Serial.begin(9600);
  while (!Serial) {
    ; // Serial port açılana kadar bekle
  }
  delay(1000);
  Serial.println("Arduino hazir!");
}

void loop() {
  int ADC_value = analogRead(A0);  
  float V_out = (ADC_value / 1024.0) * 5.0;
  
  float R_fixed = 10000;  // Ohm
  float V_in = 5.0;        // Volt
  
  float R_thermistor = R_fixed * (V_in - V_out) / V_out;
  
  Serial.print("ADC: ");
  Serial.print(ADC_value);
  Serial.print(" | Voltage: ");
  Serial.print(V_out);
  Serial.print(" V | Resistance: ");
  Serial.print(R_thermistor);
  Serial.println(" ohm");
  
  delay(500);
}