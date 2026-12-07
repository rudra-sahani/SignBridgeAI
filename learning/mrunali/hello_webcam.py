import cv2
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW) 
if not cap.isOpened():    
    raise SystemExit('Camera did not open. See the fixes in unit U1 step 15.')
while True:    
    ok, frame = cap.read() 
    if not ok:        
         print('No picture from the camera')        
         break    
    cv2.imshow('hello webcam (press q to quit)', cv2.flip(frame, 1))
    if cv2.waitKey(1) & 0xFF == ord('q'):       
        break
cap.release() 
cv2.destroyAllWindows()    