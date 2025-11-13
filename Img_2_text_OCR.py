import requests
from tkinter import Tk, filedialog
import predictUsingModel as pum

def detect_on_image_text(callback):
    Tk().withdraw()

    file_path = filedialog.askopenfilename(
    title='Select an Image',
    filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.gif *.tiff *.pdf")])

    if not file_path:
        print("No file selected.")
    else:
        api_key = 'K86602239888957' 

        with open(file_path, 'rb') as f:
            response = requests.post(
                'https://api.ocr.space/parse/image',
                files={'filename': f},
                data={
                    'apikey': api_key,
                    'language': 'eng',
                }
            )
        result = response.json()
        #print(f'raw result is : {result}')

        try:
            parsed_text = result["ParsedResults"][0]["ParsedText"]
            print("Extracted Text:\n", parsed_text)
            callback(f"Extracted Text: {parsed_text}")

            isCyberbully = pum.easyPredict(parsed_text)
            if(isCyberbully == 1):
                print("************************************************************************")
                print("Image contains cyberbully text")
                callback("************************************************************************")
                callback("Image contains cyberbully text")
            else:
                print("Image don't contain any cyberbully content")
                callback("Image don't contain any cyberbully content")

        except (KeyError, IndexError):
            print("Could not extract text. Response:", result)
            callback("Could not extract text. Got Error")


def run_image_logic(callback):
    # Hardcoded for now; can pass dynamically from GUI
    detect_on_image_text(callback)