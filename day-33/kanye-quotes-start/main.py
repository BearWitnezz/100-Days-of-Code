# TODO 1: Import requests at the top of the file
# TODO 2: Inside get_quote(), make a GET request to the Kanye endpoint and save it as response
# TODO 3: Raise an error if the request didn't go through
# TODO 4: Get the JSON data out of the response
# TODO 5: Pull the quote out of the data (look at the key in your browser first)
# TODO 6: Put the quote into quote_text on the canvas (you used itemconfig in the flashcard app)

from tkinter import *
import requests

def get_quote():
    response = requests.get(url="https://api.kanye.rest/")
    response.raise_for_status()
    data = response.json()
    quote = data["quote"]
    canvas.itemconfig(quote_text, text=quote)





window = Tk()
window.title("Kanye Says...")
window.config(padx=50, pady=50)

canvas = Canvas(width=300, height=414)
background_img = PhotoImage(file="./kanye-quotes-start/background.png")
canvas.create_image(150, 207, image=background_img)
quote_text = canvas.create_text(150, 207, text="Kanye Quote Goes HERE", width=250, font=("Arial", 30, "bold"), fill="white")
canvas.grid(row=0, column=0)

kanye_img = PhotoImage(file="./kanye-quotes-start/kanye.png")
kanye_button = Button(image=kanye_img, highlightthickness=0, command=get_quote)
kanye_button.grid(row=1, column=0)



window.mainloop()