import cv2
import time

import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

print("1")
PoseLandmarker = python.vision.PoseLandmarker
base_options = python.BaseOptions(model_asset_path="./pose_landmarker_lite.task")
options = vision.PoseLandmarkerOptions(
    base_options=base_options,
    output_segmentation_masks=True
)

print("2")
with vision.PoseLandmarker.create_from_options(options) as landmarker: 
    print("3")
    cam = cv2.VideoCapture(0)

    # Get the default frame width and height
    frame_width = int(cam.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(cam.get(cv2.CAP_PROP_FRAME_HEIGHT))

    timestamp = time.time()
    while True:
        ret, frame = cam.read()
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame = cv2.resize(frame_rgb, (224, 224))


        print("4")
        # Display the captured frame
        cv2.imshow('Camera', frame)

        print("a")
        print("b")
        res = landmarker.detect_for_video(frame, (time.time() - timestamp) * 1e3)
        print("c")

        time.sleep(1)
        # Press 'q' to exit the loop
        if cv2.waitKey(1) == ord('q'):
            break

    # Async: automatically drops incoming camera frames when busy so results stay current

    cam.release()
    out.release()
    cv2.destroyAllWindows()
