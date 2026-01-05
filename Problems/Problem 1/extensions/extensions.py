#Get the user input and remove spaces ".strip()" and make it all lower ".lower()"
filename = input("File name: ").lower()
# If gif or png or jpg or jpeg, print "image/type"
if ".gif" in filename:
    print("image/gif")
elif ".png" in filename:
    print("image/png")
elif ".jpg" in  filename:
    print("image/jpg")
elif ".jpeg" in  filename:
    print("image/jpeg")
# If pdf or zip, print "application/type"
elif ".pdf" in  filename:
    print("application/pdf")
elif ".zip" in  filename:
    print("application/zip") 
# If txt, print "text/plain"
elif ".txt" in  filename:
    print("txt/plain")
# Otherwise, print "application/octet-stream"
else:
    print("application/octet-stream")