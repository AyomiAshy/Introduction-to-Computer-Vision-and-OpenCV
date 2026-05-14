import cv2
# Load the image
img=cv2.imread("image.png")
# Show the image that has loaded
cv2.imshow("Sample Image",img)
# Wait until the user presses a key
key=cv2.waitKey(1) &0xFF
if key==ord("q"):
    cv2.destroyAllWindows()