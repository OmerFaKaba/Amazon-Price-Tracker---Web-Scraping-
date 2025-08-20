import pandas as pd
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import mysql.connector
import time
from colorama import Fore, Style
from networkx import connected_components

# https://www.amazon.co.uk//laptop/s?k=laptop

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36 OPR/120.0.0.0 (Edition Yx GX TR 2)"
}


"""
    r = requests.get(url1,headers=headers)
    print(r.status_code) # http respond code 200 -> access successful
    soup = BeautifulSoup(r.content, "lxml")
"""


def get_data(url):
    """
        Makes a request to the site link and returns it by shredding

        Parameters
        ----------
        url: string
        site url address

        Returns
        -------
        url content
        """

    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.content, "lxml")
    return soup

def read_url():
    """
        read txt file

        Returns
        -------
        txt content
        """

    with open("C:/Users/Faruk/Documents/WebScraping/product_url.txt") as f:
        urls = f.readlines()

    #print(urls)
    return urls

def connect_db():
    """
        database connection is established

        Returns
        -------
        db connect cursor
        """


    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="admin",
        database="product"
    )
    return mydb

def insert_value(mydb,data):
    """
       Adds information to database

       Parameters
       ----------
       mydb: string
       db connect cursor

       data: list
       information to be added to the database

       Returns
       -------
       None
       """

    mycursor = mydb.cursor()
    for value in data:
        sql = "INSERT INTO products (title, price, date, site) VALUES (%s,%s,%s,%s)"
        val = (value["title"],value["price"],value["time"],"amazon")
        mycursor.execute(sql,val)
    mydb.commit()

def parse(url_list):
    """
        Using the information it reads from the file, it sends a request to the site and gets the information we need.
        Parameters
        ----------
        url_list: list
        The information we read from the txt file

        Returns
        -------
        product info list
        """

    product_list = []
    for ul in url_list:
        url = ul.split("price:")[0]
        check_price = float(ul.split("price:")[1])

        #time
        now = datetime.now()
        current_time = now.strftime("%Y-%m-%d %H:%M:%S")

        soup = get_data(url)
        title = soup.find("h1", attrs={"id": "title"}).text.strip()

        if soup.find("span", {"class": "aok-offscreen"}) is not None:
            price = float(soup.find("span", {"class": "aok-offscreen"}).text.strip().replace("£", ""))
        else:
            price = None



        print("Title :",title,"\n","Price :",price,"\n","Check_price :",check_price)


        if price is not None:
            if check_price > price:
                print(Fore.RED,"There is a discount.")
                print(Style.RESET_ALL)


        info = {"title":title,
                "price":price,
                "time":current_time}

        product_list.append(info)

    return product_list

def main():
    """
      runs all processes

      Returns
      -------
      None
      """

    url_list = read_url()
    product_list = parse(url_list)
    # print(product_list)
    mydb = connect_db()
    insert_value(mydb, product_list)

if __name__ == "__main__":
    while True:
        main()
        time.sleep(30)