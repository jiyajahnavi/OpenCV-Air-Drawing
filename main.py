import cv2 as cv
import numpy as np

cap = cv.VideoCapture(0) #selected webcam
ret, frame = cap.read()
h, w = frame.shape[:2]
canvas = np.zeros((h,w,3),dtype=np.uint8)
ix,iy = None,None
def draw(event,x,y,flags,params):
    global frame, ix,iy
    if event == cv.EVENT_MOUSEMOVE:
        if ix is not None:
            cv.line(canvas, (ix, iy), (x, y), (255, 0, 0), 10)

        ix,iy = x,y
    
#mouse event track
cv.namedWindow("window")
cv.setMouseCallback("window",draw)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    output = cv.add(frame,canvas)
    cv.imshow("window",output)

    if cv.waitKey(1) & 0xFF == ord('x'):
        break

cap.release()
cv.destroyAllWindows()


