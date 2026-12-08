# -----------------------------------------
# STEP 1: IMPORT REQUIRED LIBRARIES
# -----------------------------------------

from ultralytics import YOLO
from huggingface_hub import hf_hub_download
import easyocr
import cv2


# -----------------------------------------
# STEP 2: DOWNLOAD YOLO MODEL
# -----------------------------------------

model_path = hf_hub_download(
    repo_id="Koushim/yolov8-license-plate-detection",
    filename="best.pt"
)

# model_path contains the actual location
# where Hugging Face saved the model.


# -----------------------------------------
# STEP 3: LOAD YOLO MODEL
# -----------------------------------------

model = YOLO(model_path)

# YOLO will use this trained model
# to detect vehicle number plates.


# -----------------------------------------
# STEP 4: INITIALIZE EASYOCR
# -----------------------------------------

reader = easyocr.Reader(['en'], gpu=False)

# ['en'] means English language.
# gpu=False means use CPU instead of GPU.


# -----------------------------------------
# STEP 5: READ INPUT IMAGE
# -----------------------------------------

image = cv2.imread("test.jpg")

# Read the car image from project folder.

if image is None:
    print("Error: Image not found!")
    exit()


# -----------------------------------------
# STEP 6: DETECT NUMBER PLATE
# -----------------------------------------

results = model.predict(image)

# YOLO predicts the locations of
# number plates in the image.


# -----------------------------------------
# STEP 7: PROCESS DETECTED PLATES
# -----------------------------------------

for result in results:

    # Get all detected bounding boxes
    for box in result.boxes:

        # Extract coordinates of bounding box
        x1, y1, x2, y2 = map(int, box.xyxy[0])

        # Crop the detected number plate
        plate = image[y1:y2, x1:x2]

        # Check whether crop is empty
        if plate.size == 0:
            continue


        # ---------------------------------
        # STEP 8: PREPROCESS NUMBER PLATE
        # ---------------------------------

        # Convert color image into grayscale
        gray = cv2.cvtColor(
            plate,
            cv2.COLOR_BGR2GRAY
        )


        # ---------------------------------
        # STEP 9: READ NUMBER USING OCR
        # ---------------------------------

        text_results = reader.readtext(gray)

        # EasyOCR detects letters and digits.

        plate_text = ""

        for detection in text_results:

            # Extract recognized text
            detected_text = detection[1]

            # Add text to final result
            plate_text += detected_text + " "


        # Remove unnecessary spaces
        plate_text = plate_text.strip()


        # ---------------------------------
        # STEP 10: DRAW BOUNDING BOX
        # ---------------------------------

        cv2.rectangle(
            image,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )


        # ---------------------------------
        # STEP 11: DISPLAY RECOGNIZED TEXT
        # ---------------------------------

        if plate_text:
            display_text = plate_text
        else:
            display_text = "Text Not Found"

        cv2.putText(
            image,
            display_text,
            (x1, max(y1 - 10, 20)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )


        # Print recognized number in terminal
        print("Number Plate:", plate_text)


        # Display cropped number plate
        cv2.imshow("Detected Number Plate", plate)


# -----------------------------------------
# STEP 12: DISPLAY FINAL IMAGE
# -----------------------------------------

cv2.imshow("ANPR - Number Plate Recognition", image)

# Wait until user presses a key
cv2.waitKey(0)

# Close all OpenCV windows
cv2.destroyAllWindows()