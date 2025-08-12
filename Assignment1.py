#Converting to gray scale
import cv2
print("What is Image location(Relative to current directory)?")
imgLocation = input()
print("Do you want it Displayed? Yes[Y]/No[N]")
display = input()
print("Do you want to save? Yes[Y]/No[N]")
save = input()
if (save == "Y"):
    print("Tell us File Name? Default will be Output if not given.")
    fileName = input()
img = cv2.imread(imgLocation)
if img is not None:
    gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    if display == "Y":
        cv2.imshow("Image",gray)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    if save == "Y":
        if fileName != "":
            cv2.imwrite(f"{fileName}.png",gray)
        else:
            cv2.imwrite("Output.png",gray)
else:
    print("Found Error while opening the image, either image does not exist at the given location or is it corrupted.")