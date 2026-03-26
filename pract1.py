import easyocr

print("EasyOCR Loaded..")
reader = easyocr.Reader(['en'])
result = reader.readtext('hw3.jpeg')

print("Extracting Test Results...")
print("--------------------------")

for (bbox,text,prob) in result:
    print(f"Text: {text} , Probability : {prob}")