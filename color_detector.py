import cv2
import pandas as pd

# -------------------------------
# 1. CONFIGURATION
# -------------------------------

# Path to the image file
IMG_PATH = "ex.jpg"

# Path to the CSV file containing colors
CSV_PATH = "colors.csv"

# -------------------------------
# 2. LOAD IMAGE & CSV
# -------------------------------

# Read the image
img = cv2.imread(IMG_PATH)

if img is None:
    raise FileNotFoundError(f"Image not found. Check the path: {IMG_PATH}")

# Resize image for better display (optional)
img = cv2.resize(img, (800, 600))

# Read the CSV file
# CSV is expected to have columns: color_name, R, G, B (and possibly others)
try:
    csv = pd.read_csv(CSV_PATH)
except FileNotFoundError:
    raise FileNotFoundError(f"CSV file not found. Check the path: {CSV_PATH}")

# -------------------------------
# 3. GLOBAL VARIABLES
# -------------------------------

clicked = False
r = g = b = xpos = ypos = 0

# -------------------------------
# 4. HELPER FUNCTION
# -------------------------------

def get_color_name(R, G, B):
    """
    Find the closest color name by calculating the minimum
    Manhattan distance between (R,G,B) and each color in the CSV.
    """
    min_dist = float("inf")
    cname = "Unknown"

    for i in range(len(csv)):
        # Get the R, G, B values from CSV
        r_c = int(csv.loc[i, "R"])
        g_c = int(csv.loc[i, "G"])
        b_c = int(csv.loc[i, "B"])

        # Manhattan distance
        d = abs(R - r_c) + abs(G - g_c) + abs(B - b_c)

        if d < min_dist:
            min_dist = d
            cname = csv.loc[i, "color_name"]

    return cname

# -------------------------------
# 5. MOUSE CALLBACK FUNCTION
# -------------------------------

def draw_function(event, x, y, flags, param):
    """
    This function is called when the user interacts with the window.
    We only handle left mouse button click to get the pixel color.
    """
    global b, g, r, xpos, ypos, clicked

    if event == cv2.EVENT_LBUTTONDOWN:
        clicked = True
        xpos = x
        ypos = y

        # Get BGR values from the clicked pixel
        b, g, r = img[y, x]
        b = int(b)
        g = int(g)
        r = int(r)

# -------------------------------
# 6. MAIN WINDOW & EVENT LOOP
# -------------------------------

cv2.namedWindow("Image")
cv2.setMouseCallback("Image", draw_function)

while True:
    # Show the image
    display_img = img.copy()

    if clicked:
        # Draw a filled rectangle for displaying text
        cv2.rectangle(display_img, (20, 20), (780, 80), (b, g, r), -1)

        # Prepare the text to display
        color_name = get_color_name(r, g, b)
        text = f"{color_name}  R={r} G={g} B={b}"

        # Choose text color: black for light colors, white for dark
        if r + g + b >= 600:
            text_color = (0, 0, 0)   # Black text
        else:
            text_color = (255, 255, 255)  # White text

        # Put text on the rectangle
        cv2.putText(
            display_img, text, (30, 60),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, text_color, 2, cv2.LINE_AA
        )

    cv2.imshow("Image", display_img)

    # Exit on 'Esc' key (27)
    if cv2.waitKey(20) & 0xFF == 27:
        break

cv2.destroyAllWindows()
