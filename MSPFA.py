#Metadata Retrieval for Story data (repeated 4 times to store multiple JSON files worth of data)
import json
from urllib import parse
from urllib import request
from bs4 import BeautifulSoup

f=open("Stories.json")                                                                           #Opens Stories.json to be read from.
f2=open("StoryMetadata4.json", "w")                                                              #Opens StoryMetadata4.json to write to.
#f3=open("StoryMetadata2.json", "w")
x=json.load(f)                                                                                   #Loads the json data from Stories.json into a dictionary.
j=[]                                                                                             #Prepares an empty list to hold the retrieved data.
#j2=[]
length=len(x['original'])                                                                        #Stores the length of the dictionary.
print(length)                                                                                    #Prints the length.

for i in range(21000, 29347):                                                                    #Enters a for loop which will loop through the objects held in the dictionary 
                                                                                                 #through from entries 21000-29347.
    url=x['original'][i]                                                                         #Holds the url of the given entry.
    timestamp=x['timestamp'][i]                                                                  #Holds the timestamp of the given entry.
    print(url)                                                                                   #Prints the url.
    q=dict(parse.parse_qsl(parse.urlsplit(url).query))                                           #Separates the query string of the url into
                                                                                                 #it's separate parameters and values.

    
    if int(timestamp) < 20220811000000 or int(timestamp) > 20230203999999:                       #Skips entries which were captured before August 11th, 2022 or after February 3rd, 
                                                                                                 #2023 (time period safe from data loss); Appends a personalized error message to 
                                                                                                 #the list, along with the corresponding url, story id ('s') and timestamp and skips 
                                                                                                 #to the next entry.
        print("Skipping due to irrelevant timestamp...")
        d={"url": url, "error": "Does not fit in relevant time", "s": q['s'], "timestamp": timestamp}
        #if i > (length/2):
        #    j2.append(d)
        #else:
        j.append(d)                                                                              
        continue
    elif "/css/" in url or ".css" in url or "/js/" in url or ".js" in url:                       #Skips entries which were .css or .js files (covered by someone else working on the
                                                                                                 #recovery); Appends a personalized error message, along with the corresponding url, 
                                                                                                 #story id ('s'), and timestamp to the list and skips to the next entry.
        print("Skipping...")
        d={"url": url, "error": "Is a .css or .js file", "s": q['s'], "timestamp": timestamp}
        #if i > (length/2):
        #    j2.append(d)
        #else:
        j.append(d)
        continue

    try:                                                                                         #Try...except block to catch when an error occurs while opening a url; Appends the 
                                                                                                 #resulting exception message, along with the corresponding url, story id ('s'), and 
                                                                                                 #timestamp to the list and skips to the next entry.
        w=request.urlopen("http://web.archive.org/web/"+timestamp+"/"+url).read()
    except Exception as e:
        print(e)
        d={"url": url, "error": str(e), "s": q['s'], "timestamp": timestamp}
        #if i > (length/2):
        #    j2.append(d)
        #else:
        j.append(d)
        continue

    soup=BeautifulSoup(w, "lxml")                                                                #Initializes a new BeautifulSoup object.
    t=soup.find("meta", property="og:title")                                                     #Uses the BeatifulSoup object to retrieve the title meta tag.
    im=soup.find("meta", property="og:image")                                                    #Uses the BeautifulSoup object to retrieve the image meta tag.
    des=soup.find("meta", property="og:description")                                             #Uses the BeautifulSoup object to retrieve the description meta tag.
    auth=soup.findAll("meta", {"name": "author"})                                                #Uses the BeautifulSoup object to retrieve the author meta tag.
    #q=dict(parse.parse_qsl(parse.urlsplit(url).query))
    title=t['content'] if t else "NaN"                                                           #Initializes the 'title' variable with the content of the title meta tag; if it 
                                                                                                 #is empty, replace it with "NaN".
    image=im['content'] if im else "NaN"                                                         #Initializes the 'image' variable with the content of the image meta tag; if it 
                                                                                                 #is empty, replace it with "NaN".
    description=des['content'] if des else "NaN"                                                 #Initializes the 'description' variable with the content of the description meta tag;
                                                                                                 #if it is empty, replace it with "NaN".
    author=auth[0]['content'] if auth else "NaN"                                                 #Initializes the 'auth' variable with the content of the author meta tag; if it 
                                                                                                 #is empty, replace it with "NaN".

    if description == "NaN" or description == "N/A" or description == "":                        #If the 'description' variable does not hold relevant data, the "description" 
                                                                                                 #attribute is not added to the given list item; otherwise, appends the corresponding 
                                                                                                 #url, story id ('s'), title, author, image data, description and timestamp to the list.
        d={"url": url, "s": q['s'], "title": title, "author": author, "image": image, "timestamp": timestamp}
    else:
        d={"url": url, "s": q['s'], "title": title, "author": author, "image": image, "description": description, "timestamp": timestamp}
    
    #if i > (length/2):
    #    j2.append(d)
    #else:
    j.append(d)

json_object=json.dumps(j, indent=1)                                                              #Converts the list into a json object.
#json_object2=json.dumps(j2, indent=1)
f2.write(json_object)                                                                            #Writes the json object to the StoryMetadata4.json file.
#f3.write(json_object2)
f.close()                                                                                        #Closes Stories.json.
f2.close()                                                                                       #Closes StoryMetadata4.json.
#f3.close()


#Metadata Retrieval for User data
"""
import json
from urllib import parse
from urllib import request
from bs4 import BeautifulSoup

f=open("Users.json")
f2=open("UserMetadata.json", "w")
x=json.load(f)
j=[]
length=len(x['original'])
print(length)

for i in range(0, length):
    url=x['original'][i]
    timestamp=x['timestamp'][i]
    print(url)
    q=dict(parse.parse_qsl(parse.urlsplit(url).query))

    if len(q['u']) > 21 or len(q['u']) < 21:
        print("Skipping...")
        d={"u": q['u'], "timestamp": timestamp}
        j.append(d)
        continue

    try:
        w=request.urlopen("http://web.archive.org/web/"+timestamp+"/"+url).read()
    except:
        print("Skipping...")
        d={"u": q['u'], "timestamp": timestamp}
        j.append(d)
        continue

    soup=BeautifulSoup(w, "lxml")
    t=soup.find("meta", property="og:title")
    im=soup.find("meta", property="og:image")
    des=soup.find("meta", property="og:description")
    #q=dict(parse.parse_qsl(parse.urlsplit(url).query))
    title=t['content'] if t else "NaN"
    image=im['content'] if im else "NaN"
    description=des['content'] if des else "NaN"

    if description == "NaN" or description == "N/A" or description == "":
        d={"u": q['u'], "title": title, "image": image, "timestamp": timestamp}
    else:
        d={"u": q['u'], "title": title, "image": image, "description": description, "timestamp": timestamp}
    j.append(d)

json_object=json.dumps(j, indent=1)
f2.write(json_object)
f.close()
f2.close()
"""


#Metadata Retrieval for Homepage data
"""
import json
from urllib import parse
from urllib import request
from bs4 import BeautifulSoup

f=open("NosParam2.json")
f2=open("HomepageMetadata.json", "w")
x=json.load(f)
outerj=[]
length=len(x['original'])
print(length)

for i in range(0, length):
    url=x['original'][i]
    timestamp=x['timestamp'][i]
    print(url)
    q=dict(parse.parse_qsl(parse.urlsplit(url).query))

    if "http" not in url:
        print("Skipping...")
        continue
    elif "/css/" in url or ".css" in url or "/js/" in url or ".js" in url:
        print("Skipping...")
        d={"params": q, "timestamp": timestamp}
        outerj.append(d)
        continue
    elif int(timestamp) < 20220811000000 or int(timestamp) > 20230203999999:
        print("Skipping due to irrelevant timestamp...")
        d={"params": q, "timestamp": timestamp}
        outerj.append(d)
        continue
    
    try:
        w=request.urlopen("http://web.archive.org/web/"+timestamp+"/"+url).read()
    except:
        print("Skipping...")
        d={"params": q, "timestamp": timestamp}
        outerj.append(d)
        continue

    soup=BeautifulSoup(w, "lxml")
    t=soup.findAll("a", {"class": "banner"})
    im=soup.findAll("img", alt=None)
    im=soup.findAll("img", {'alt': None, "title": True})

    #print(im)
    if len(t) > 1:
        innerj=[]
        length2=len(t)
        length3=len(im)
        print(length2)
        print(length3)
        for k in range(0, length2-1):
            attr=im[k].attrs
            href=t[k]['href'] if t[k]['href'] else "N/A"
            title=im[k]['title'] if 'title' in attr else "N/A"
            src=im[k]['src'] if im[k]['src'] else "N/A"
            q2=(dict(parse.parse_qsl(parse.urlsplit(href).query)))
            if title == "N/A":
                d={"id": q2['s'], "src": src, "timestamp": timestamp}
            else:
                d={"id": q2['s'], "title": title, "src": src, "timestamp": timestamp}
            innerj.append(d)
        outerj.append(innerj)
    else:
        d={"params": q, "timestamp": timestamp}
        outerj.append(d)

json_object=json.dumps(outerj, indent=1)
f2.write(json_object)
f.close()
f2.close()
"""
"""
import json

f=open("HomepageMetadata.json")

x=json.load(f)
print(len(x))

f.close()
"""
