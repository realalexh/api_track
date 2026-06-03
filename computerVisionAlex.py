import cv2

#grabbing photo we will analyze

imagePath = 'ManCityRoster.png'
cascadePath = 'haarcascade_frontalface_default.xml'

#creating the haar cascade
faceCascade = cv2.CascadeClassifier(cascadePath)

#read the image
image = cv2.imread(imagePath)

#resizing image 
scale_percent = 0.8 
width = int(image.shape[1] * scale_percent)
height = int(image.shape[0] * scale_percent)
dimensions = (width, height)

# Overwrite the 'image' variable with the smaller version
image = cv2.resize(image, dimensions,  interpolation=cv2.INTER_AREA)
#changing to gray for more accurate results
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

#detecting the faces in the image
faces= faceCascade.detectMultiScale(
	gray, 
	scaleFactor = 1.1,
	minNeighbors = 5,
	minSize = (30,30)
	)
print(f'Found {len(faces)} faces!')

#draw a rectangle around the faces
for (x, y, w, h) in faces:
	cv2.rectangle(image,(x,y), (x+w, y+h), (0,200,0), 2)

#display rectangles around the faces
cv2.imshow('Faces found', image)
cv2.waitKey(0)