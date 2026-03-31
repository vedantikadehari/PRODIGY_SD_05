import requests
from bs4 import BeautifulSoup
import pandas as pd
import tkinter as tk
from tkinter import ttk

def scrape_data():
    url = "http://books.toscrape.com/"

    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.text, "html.parser")
    products = soup.find_all("article", class_="product_pod")

    data = []

    for product in products:
        name = product.h3.a["title"]
        price = product.find("p", class_="price_color").text
        rating = product.find("p", class_="star-rating")["class"][1]

        data.append([name, price, rating])

    # save to CSV
    df = pd.DataFrame(data, columns=["Name", "Price", "Rating"])
    df.to_csv("books.csv", index=False)

    # show in table
    show_data(data)

    status_label.config(text="Scraping completed! Data saved to books.csv")


def show_data(data):
    for row in table.get_children():
        table.delete(row)

    for row in data:
        table.insert("", "end", values=row)


# ---------------- GUI ----------------
window = tk.Tk()
window.title("E-Commerce Web Scraper")
window.geometry("750x450")

title = tk.Label(window, text="Book Scraper", font=("Arial", 16, "bold"))
title.pack(pady=10)

btn = tk.Button(window, text="Scrape Products", command=scrape_data)
btn.pack(pady=10)

status_label = tk.Label(window, text="")
status_label.pack()

table = ttk.Treeview(window, columns=("Name", "Price", "Rating"), show="headings")

table.heading("Name", text="Name")
table.heading("Price", text="Price")
table.heading("Rating", text="Rating")

table.pack(fill="both", expand=True)

window.mainloop()