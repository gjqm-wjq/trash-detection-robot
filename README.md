# Trash Detection Robot

![The trash detection robot, built with a Raspberry Pi and LEGO SPIKE parts](robot.jpg)

A Raspberry Pi robot that looks for trash with its camera. When it sees trash, it moves an arm to push it. If not, it keeps driving forward.

Built with my ITE team of 5 in 2024.

## How it works

1. The camera takes a picture.
2. A ResNet50 model decides if the picture shows **trash** or **background**.
3. If it is trash, the robot moves its arm. If not, it drives forward and checks again.

## Files

| File | What it does |
|---|---|
| `train.ipynb` | Trains and tests the VGG19 and ResNet50 models |
| `robot.py` | Runs on the Raspberry Pi and controls the camera, wheels and arm |
| `labels.txt` | The two classes: trash and background |

## Hardware

- Raspberry Pi 5
- Raspberry Pi Camera
- Raspberry Pi Build HAT
- LEGO Education SPIKE motors (wheels on ports A and D, arm on port C)

## Built with

Python, TensorFlow/Keras, OpenCV, Picamera2 and buildhat

## How to run

1. Install the training libraries: `pip install -r requirements.txt`
2. Put your own images in one folder for each class, then change the folder path in `train.ipynb`.
3. Run `train.ipynb` to create `resnet.keras`.
4. Copy `resnet.keras` and `robot.py` to the Raspberry Pi, then run `python robot.py`. The Pi also needs `picamera2` and `buildhat`.

The images and trained models are not in this repo. The ResNet50 model is over GitHub's 100 MB file limit.

## Training results

The training set had 1,161 images. In the last training round, ResNet50 (the model the robot uses) reached 96% accuracy and VGG19 reached 100%. These numbers are from training images only.

## Limitations

- We did not include a separate accuracy test, so accuracy on new photos is not known.
- The robot only drives forward. It does not steer around objects.

## Credits

Built with my ITE team of 5.

The models use VGG19 and ResNet50 from Keras, pre-trained on ImageNet.
