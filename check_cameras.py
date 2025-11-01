import cv2

# Check available cameras
available_cameras = []
for i in range(10):  # Check first 10 indices
    cap = cv2.VideoCapture(i)
    if cap.isOpened():
        available_cameras.append(i)
        cap.release()
    else:
        cap.release()

print(f"Available camera indices: {available_cameras}")

# Try to open each available camera
for cam_idx in available_cameras:
    cap = cv2.VideoCapture(cam_idx)
    if cap.isOpened():
        print(f"\nSuccessfully opened camera {cam_idx}")
        ret, frame = cap.read()
        if ret:
            print(f"  - Frame size: {frame.shape[1]}x{frame.shape[0]}")
            cv2.imshow(f'Camera {cam_idx}', frame)
            cv2.waitKey(2000)  # Show for 2 seconds
            cv2.destroyAllWindows()
        else:
            print(f"  - Could not read frame from camera {cam_idx}")
        cap.release()
    else:
        print(f"Failed to open camera {cam_idx}")
