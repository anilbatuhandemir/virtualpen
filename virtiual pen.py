import cv2
import numpy as np


color_ranges = {
    "Kirmizi": [
        [[0, 150, 80], [10, 255, 255]],  
        [[170, 150, 80], [180, 255, 255]] 
    ],
    "Yesil": [
        [[35, 80, 50], [85, 255, 255]]   
    ],
    "Mavi": [
        [[105, 120, 70], [130, 255, 255]]  
    ]
}


draw_colors = {
    "Kirmizi": (0, 0, 255),  
    "Yesil": (0, 255, 0),    
    "Mavi": (255, 0, 0)      
}



cap = cv2.VideoCapture(0)
CANVAS_WIDTH, CANVAS_HEIGHT = 640, 480
cap.set(3, CANVAS_WIDTH) 
cap.set(4, CANVAS_HEIGHT) 

kernel = np.ones((5, 5), np.uint8)
drawing_canvas = np.zeros((CANVAS_HEIGHT, CANVAS_WIDTH, 3), dtype=np.uint8) 

prev_center = None 
current_color = draw_colors["Kirmizi"] 
active_color_name = "Kirmizi" 

print("Sanal Çizim Tahtası Başlatıldı. Kontroller: 'c', 's', 'q'.")


def find_color_position(hsv, color_name, draw_on_frame):
    
    full_mask = None
    for lower, upper in color_ranges[color_name]:
        mask = cv2.inRange(hsv, np.array(lower), np.array(upper))
        if full_mask is None:
            full_mask = mask
        else:
            full_mask = cv2.bitwise_or(full_mask, mask)
    
   
    full_mask = cv2.erode(full_mask, kernel, iterations=1)
    full_mask = cv2.dilate(full_mask, kernel, iterations=2)
    
    contours, _ = cv2.findContours(full_mask.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    center = None
    max_area = 0
    
    if len(contours) > 0:
        c = max(contours, key=cv2.contourArea)
        max_area = cv2.contourArea(c)
        
      
        if max_area > 500: 
            
            M = cv2.moments(c)
            if M["m00"] != 0:
                center = (int(M["m10"] / M["m00"]), int(M["m01"] / M["m00"]))

            
            cv2.circle(draw_on_frame, center, 10, draw_colors[color_name], 2)
            
    return center, max_area




while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    
    current_max_area = 0
    current_center = None
    
    
    for name, ranges in color_ranges.items():
        center, area = find_color_position(hsv, name, frame)
        
        if area > current_max_area:
            current_max_area = area
            current_color = draw_colors[name]
            active_color_name = name
            current_center = center
        
   

    if current_max_area > 500 and current_center is not None:
        
        if prev_center is None:
            prev_center = current_center
        else:
           
            cv2.line(drawing_canvas, prev_center, current_center, current_color, 7)
            prev_center = current_center

    else:
       
        prev_center = None
    


    gray_canvas = cv2.cvtColor(drawing_canvas, cv2.COLOR_BGR2GRAY)
    _, mask = cv2.threshold(gray_canvas, 1, 255, cv2.THRESH_BINARY_INV)
    
    frame_fg = cv2.bitwise_and(frame, frame, mask=mask)
    mask_inv = cv2.bitwise_not(mask)
    canvas_fg = cv2.bitwise_and(drawing_canvas, drawing_canvas, mask=mask_inv)
    
    final_image = cv2.add(frame_fg, canvas_fg)
    
    
    cv2.putText(final_image, f"Aktif: {active_color_name}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, current_color, 2)

    cv2.imshow("Sanal Cizim Tahtasi", final_image)
    
   
    key = cv2.waitKey(1) & 0xFF
    
    if key == ord('q'):
        break
    
    elif key == ord('c'):
        drawing_canvas = np.zeros((CANVAS_HEIGHT, CANVAS_WIDTH, 3), dtype=np.uint8)
        print("Tuval temizlendi.")
        
    elif key == ord('s'):
        cv2.imwrite("sanal_cizim_kaydi.png", drawing_canvas)
        print("Çizim 'sanal_cizim_kaydi.png' olarak kaydedildi.")



cap.release()
cv2.destroyAllWindows()