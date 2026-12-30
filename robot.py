import cv2,numpy,tensorflow,time
from tensorflow.keras.preprocessing import image
from picamera2 import Picamera2
from libcamera import Transform
from buildhat import MotorPair, Motor
model = tensorflow.keras.models.load_model('resnet.keras')
picam = Picamera2()
picam.configure(picam.create_preview_configuration(main={"size": (224, 224)}, transform=Transform(hflip=True, vflip=True)))
picam.start()
target_class = 0
motors = MotorPair('A', 'D')
arm_motor = Motor('C')
arm_motor.stop()
def move_forward(duration=0.1):
    motors.start(speedl=50, speedr=-50)
    time.sleep(duration)
    motors.stop()
def move_backward(duration=0.1):
    motors.start(speedl=-50, speedr=50)
    time.sleep(duration)
    motors.stop()
def move_left(duration=0.2):
    motors.start(speedl=-50, speedr=-50)
    time.sleep(duration)
    motors.stop()
def move_right(duration=0.2):
    motors.start(speedl=50, speedr=50)
    time.sleep(duration)
    motors.stop()
def operate_arm_up_down(repetitions=5):
    for _ in range(repetitions):
        print("Moving arm up...")
        arm_motor.run_to_position(90,speed=100,blocking=False)
        time.sleep(1)
        print("Arm movement up complete.")
        print("Moving arm down...")
        arm_motor.run_to_position(-60,speed=100,blocking=False)
        time.sleep(1)
        print("Arm movement down complete.")
def predict_frame_and_process(frame, model, target_class, img_size=(100, 100)):
    img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    img_resized = cv2.resize(img, img_size)
    img_array = image.img_to_array(img_resized)
    img_array = numpy.expand_dims(img_array, axis=0)
    img_array = tensorflow.keras.applications.vgg16.preprocess_input(img_array)
    predictions = model.predict(img_array)
    predicted_class = numpy.argmax(predictions)
    confidence_score = predictions[0][predicted_class]
    print(predicted_class, confidence_score)
    if predicted_class == target_class:
        print("Target detected with sufficient confidence!")
        operate_arm_up_down(repetitions=5)
        arm_motor.run_to_position(90)
        arm_motor.run_to_position(180)
        return True
    else:
        return False
try:
    while True:
        frame = picam.capture_array()
        target_detected = predict_frame_and_process(frame, model, target_class)
        if target_detected:
            print("Target detected, arm movement initiated.")
        else:
            move_forward(duration=0.2)
        cv2.imshow('Live Prediction', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
finally:
    picam.stop()
    cv2.destroyAllWindows()