import face_recognition
import argparse
import cv2
import pickle

ap=argparse.ArgumentParser()

ap.add_argument("-e","--encodings",required=True,help="path to serialized db of faacial recordings")
ap.add_argument("-i","--image",required=True, help="path to input image")
ap.add_argument("-d","--detection_method",type=str,default="hog")
args=vars(ap.parse_args())

print("[info] Loading Encodings..")
data=pickle.loads(open(args["encodings"],"rb").read())

image=cv2.imread(args["image"])
rgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)

print("[REcognizing Faces]")

boxes=face_recognition.face_locations(rgb,model=args["detection_method"])
encodings=face_recognition.face_encodings(rgb,boxes)


names=[]
for encoding in encodings:
    matches=face_recognition.compare_faces(data["encodings"],encoding) #matches will be a list of boolean values.
    name="Unknown"
    if True in matches:
        matchedIds=[i for (i,b) in enumerate(matches) if b]
        counts={}
        for i in matchedIds:
            name = data["names"][i]
            counts[name] = counts.get(name, 0) + 1
        name=max(counts,key=counts.get)

    names.append(name)
for ((top, right, bottom, left), name) in zip(boxes, names):
		# rescale the face coordinates
    cv2.rectangle(image, (left, top), (right, bottom), (0, 255, 0), 2)
    if top>0:
        y=top-15
    else:
        y=top+15
    cv2.putText(image,name,(left,y),cv2.FONT_HERSHEY_SIMPLEX,0.75,(0,255,0),2)
cv2.imshow("Image",image)
cv2.waitKey(0)