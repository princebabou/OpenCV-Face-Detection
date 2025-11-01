#include <Stepper.h>

const int stepsPerRevolution = 2048;  // Change this to match your stepper motor's steps per revolution

// Initialize the stepper library on pins 8 through 11
Stepper myStepper(stepsPerRevolution, 8, 9, 10, 11);
  // Note the pin order: IN1, IN3, IN2, IN4

void setup() {
  Serial.begin(9600);  // Match Python baudrate
  myStepper.setSpeed(10);  // Set the speed in RPM (adjust as needed)
  Serial.println("Stepper motor ready");
}

void loop() {
  if (Serial.available() > 0) {
    char command = Serial.read();
    
    if (command == 'L') {
      myStepper.step(100);  // Rotate 100 steps counter-clockwise
    }
    else if (command == 'R') {
      myStepper.step(-100);  // Rotate 100 steps clockwise
    }
  }
}