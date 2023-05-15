"""
f=open("response.txt")
f2=open("UserMetadata.txt", "w")
timeframe=(202208, 202302)
cont=f.readlines()
length=len(cont)
print(length)

for i in range(0, length):
            if "/user/?u" in cont[i] or "/achievements/?u" in cont[i] or "/favs/?u" in cont[i]:
                f2.write(cont[i])
f.close()
f2.close()
"""

"""
f=open("response.txt")
f2=open("StoryMetadata.txt", "w")
cont=f.readlines()
length=len(cont)
print(length)

for i in range(0, length):
    if "/?b" in cont[i] or "/?s" in cont[i] or "/log/?s" in cont[i] or "/search/?s" in cont[i] or "/preview/?s" in cont[i] or "/readers/?s" in cont[i]:
        f2.write(cont[i])
f.close()
f2.close()
"""

"""
f=open("response.txt")
f2=open("NosParam.txt", "w")
cont=f.readlines()
length=len(cont)
print(length)

for i in range(0, length):
    if "/?s" not in cont[i] and "/?b" not in cont[i] and "/?u" not in cont[i]:
        f2.write(cont[i])
f.close()
f2.close()
"""



#Timeframed in a json file
"""
import json
f=open("response.json")
f2=open("UserMetadata.json", "w")
x=json.load(f)
d={"original": []}
length=len(x)
print(x[1][0])
print(length)

for i in range(0, length):
    if "/user/?u" in x[i][0] or "&u" in x[i][0] or "/achievements/?u" in x[i][0] or "/favs/?u" in x[i][0]:
        d['original'].append(x[i][0])
json_object=json.dumps(d, indent=1)
f2.write(json_object)         
f.close()
f2.close()
"""
"""
import json
from urllib import parse
f=open("response.json")
f2=open("UserMetadata2.json", "w")
x=json.load(f)
d={"original": [],
   "timestamp": []}
length=len(x)

for i in range(0, length):
    q=dict(parse.parse_qsl(parse.urlsplit(x[i][0]).query))
    if "u" in q:
        d['original'].append(x[i][0])
        d['timestamp'].append(x[i][2])
json_object=json.dumps(d, indent=1)
f2.write(json_object)
f.close()
f2.close()
"""

"""
import json
f=open("response.json")
f2=open("StoryMetadata.json", "w")
x=json.load(f)
d={"original": []}
length=len(x)
print(x[1][0])
print(length)

for i in range(0, length):
    if "/?b" in x[i][0] or "/?s" in x[i][0] or "&s" in x[i][0] or "/log/?s" in x[i][0] or "/search/?s" in x[i][0] or "/preview/?s" in x[i][0] or "/readers/?s" in x[i][0]:
        d['original'].append(x[i][0])
json_object=json.dumps(d, indent=1)
f2.write(json_object)
f.close()
f2.close()
"""
"""
import json
from urllib import parse
f=open("response.json")
f2=open("StoryMetadata2.json", "w")
x=json.load(f)
d={"original": [],
   "timestamp": []}
length=len(x)

for i in range(0, length):
    q=dict(parse.parse_qsl(parse.urlsplit(x[i][0]).query))
    if "s" in q:
        d['original'].append(x[i][0])
        d['timestamp'].append(x[i][2])
json_object=json.dumps(d, indent=1)
f2.write(json_object)
f.close()
f2.close()
"""
"""
import json
f=open("response.json")
f2=open("NosParam.json", "w")
x=json.load(f)
d={"original": []}
length=len(x)
print(x[1][0])
print(length)

for i in range(0, length):
    if "/?s" not in x[i][0] and "&s" not in x[i][0] and "/?b" not in x[i][0] and "/?u" not in x[i][0]:
        d['original'].append(x[i][0])
json_object=json.dumps(d, indent=1)
f2.write(json_object)
f.close()
f2.close()
"""
"""
import json
from urllib import parse
f=open("response.json")
f2=open("NosParam2.json", "w")
x=json.load(f)
d={"original": [],
   "timestamp": []}
length=len(x)

for i in range(0, length):
    q=dict(parse.parse_qsl(parse.urlsplit(x[i][0]).query))
    if "s" not in q and "u" not in q:
        d['original'].append(x[i][0])
        d['timestamp'].append(x[i][2])
json_object=json.dumps(d, indent=1)
f2.write(json_object)
f.close()
f2.close()
"""



#Metadata Retrieval
"""
import json
from urllib import parse
from urllib import request
from bs4 import BeautifulSoup

url="http://web.archive.org/web/20221103023421/https://mspfa.com/achievements/?u=100039247091125466513"
w=request.urlopen("http://web.archive.org/web/20221103023421/https://mspfa.com/achievements/?u=100039247091125466513").read()
soup=BeautifulSoup(w, "lxml")

title=soup.find("meta", property="og:title")
image=soup.find("meta", property="og:image")
description=soup.find("meta", property="og:description")
q=dict(parse.parse_qsl(parse.urlsplit(url).query))
print(q)
print(title)
print(image)
print(description)
"""

"""
import json
from urllib import parse
from urllib import request
from bs4 import BeautifulSoup

f=open("UserMetadata.json", "w")
j=[]
url="http://web.archive.org/web/20221103023421/https://mspfa.com/achievements/?u=100039247091125466513"
w=request.urlopen("http://web.archive.org/web/20221103023421/https://mspfa.com/achievements/?u=100039247091125466513").read()
soup=BeautifulSoup(w, "lxml")
title=soup.find("meta", property="og:title")
image=soup.find("meta", property="og:image")
description=soup.find("meta", property="og:description")
q=dict(parse.parse_qsl(parse.urlsplit(url).query))

d={"u": q['u'], "title": str(title), "image": str(image), "description": str(description)}
j.append(d)

url="http://web.archive.org/web/20220711210453/https://mspfa.com/achievements/?u=100136555108645185633"
w=request.urlopen("http://web.archive.org/web/20220711210453/https://mspfa.com/achievements/?u=100136555108645185633").read()
soup=BeautifulSoup(w, "lxml")
title=soup.find("meta", property="og:title")
image=soup.find("meta", property="og:image")
description=soup.find("meta", property="og:description")
q=dict(parse.parse_qsl(parse.urlsplit(url).query))

d={"u": q['u'], "title": str(title), "image": str(image), "description": str(description)}
j.append(d)
json_object=json.dumps(j, indent=1)
f.write(json_object)
f.close()
"""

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

"""
import json
from urllib import parse
from urllib import request
from bs4 import BeautifulSoup

f=open("NosParam2.json")
f2=open("HomepageMetadata.json", "w")
x=json.load(f)
outerj=[]
innerj=[]
length=len(x['original'])
print(length)

for i in range(0, 9):
    url=x['original'][i]
    timestamp=x['timestamp'][i]
    print(url)
    q=dict(parse.parse_qsl(parse.urlsplit(url).query))

    if "http" not in url:
        print("Skipping...")
        continue
    elif "/css/" in url or ".css" in url or "/js/" in url or ".js" in url:
        print("Skipping...")
        d={"entryUrl": url, "params": q, "timestamp": timestamp}
        outerj.append(d)
        continue
    
    try:
        w=request.urlopen("http://web.archive.org/web/"+timestamp+"/"+url).read()
    except:
        print("Skipping...")
        d={"entryUrl": url, "params": q, "timestamp": timestamp}
        outerj.append(d)
        continue

    soup=BeautifulSoup(w, "lxml")
    t=soup.findAll("a", {"class": "banner"})
    im=soup.findAll("img", alt=None)

    if len(t) != 0:
        length2=len(t)
        href=[]
        title=[]
        for k in range(0, length2-1):
            href.append(t[k]['href']) if t else "NaN"
            title.append(im[k]['title']) if im else "NaN"
            q2=(dict(parse.parse_qsl(parse.urlsplit(href[k]).query)))
            d={"entryUrl": url, "id": q2['s'], "title": title[k], "url": href[k], "timestamp": timestamp}
            innerj.append(d)
            outerj.append(innerj)
    else:
        d={"entryUrl": url, "params": q, "timestamp": timestamp}
        outerj.append(d)

json_object=json.dumps(outerj, indent=1)
f2.write(json_object)
f.close()
f2.close()
"""
"""
import json
from urllib import parse
from urllib import request
from bs4 import BeautifulSoup

f=open("NosParam2.json")
f2=open("HomepageMetadata.json", "w")
x=json.load(f)
outerj=[]
innerj=[]
length=len(x['original'])
print(length)

for i in range(0, 9):
    url=x['original'][i]
    timestamp=x['timestamp'][i]
    print(url)
    q=dict(parse.parse_qsl(parse.urlsplit(url).query))

    if "http" not in url:
        print("Skipping...")
        continue
    elif "/css/" in url or ".css" in url or "/js/" in url or ".js" in url:
        print("Skipping...")
        d={"entryUrl": url, "params": q, "timestamp": timestamp}
        outerj.append(d)
        continue

    try:
        w=request.urlopen("http://web.archive.org/web/"+timestamp+"/"+url).read()
    except:
        print("Skipping...")
        d={"entryUrl": url, "params": q, "timestamp": timestamp}
        outerj.append(d)
        continue

    soup=BeautifulSoup(w, "lxml")
    t=soup.findAll("a", {"class": "banner"})
    im=soup.findAll("img", alt=None)
    length2=len(t)
    print(length2)

    for j in range(0, length2-1):
        href=t[j]['href'] if t else "NaN"
        title=im[j]['title'] if im else "NaN"
        q2=(dict(parse.parse_qsl(parse.urlsplit(href).query)))
        d={"entryUrl": url, "id": q2['s'], "title": title, "url": href, "timestamp": timestamp}
        innerj.append(d)
    print(innerj)
    print(outerj)
    outerj.append(innerj)

json_object=json.dumps(outerj, indent=1)
f2.write(json_object)
f.close()
f2.close()
"""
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

import json
from urllib import parse
from urllib import request
from bs4 import BeautifulSoup

f=open("Stories.json")
f2=open("StoryMetadata4.json", "w")
#f3=open("StoryMetadata2.json", "w")
x=json.load(f)
j=[]
#j2=[]
length=len(x['original'])
print(length)

for i in range(21000, 29347): #21000, 29347
    url=x['original'][i]
    timestamp=x['timestamp'][i]
    print(url)
    q=dict(parse.parse_qsl(parse.urlsplit(url).query))

    
    if int(timestamp) < 20220811000000 or int(timestamp) > 20230203999999:
        print("Skipping due to irrelevant timestamp...")
        d={"url": url, "error": "Does not fit in relevant time", "s": q['s'], "timestamp": timestamp}
        #if i > (length/2):
        #    j2.append(d)
        #else:
        j.append(d)
        continue
    elif "/css/" in url or ".css" in url or "/js/" in url or ".js" in url:
        print("Skipping...")
        d={"url": url, "error": "Is a .css or .js file", "s": q['s'], "timestamp": timestamp}
        #if i > (length/2):
        #    j2.append(d)
        #else:
        j.append(d)
        continue

    try:
        w=request.urlopen("http://web.archive.org/web/"+timestamp+"/"+url).read()
    except Exception as e:
        print(e)
        d={"url": url, "error": str(e), "s": q['s'], "timestamp": timestamp}
        #if i > (length/2):
        #    j2.append(d)
        #else:
        j.append(d)
        continue

    soup=BeautifulSoup(w, "lxml")
    t=soup.find("meta", property="og:title")
    im=soup.find("meta", property="og:image")
    des=soup.find("meta", property="og:description")
    auth=soup.findAll("meta", {"name": "author"})
    #q=dict(parse.parse_qsl(parse.urlsplit(url).query))
    title=t['content'] if t else "NaN"
    image=im['content'] if im else "NaN"
    description=des['content'] if des else "NaN"
    author=auth[0]['content'] if auth else "NaN"

    if description == "NaN" or description == "N/A" or description == "":
        d={"url": url, "s": q['s'], "title": title, "author": author, "image": image, "timestamp": timestamp}
    else:
        d={"url": url, "s": q['s'], "title": title, "author": author, "image": image, "description": description, "timestamp": timestamp}
    
    #if i > (length/2):
    #    j2.append(d)
    #else:
    j.append(d)

json_object=json.dumps(j, indent=1)
#json_object2=json.dumps(j2, indent=1)
f2.write(json_object)
#f3.write(json_object2)
f.close()
f2.close()
#f3.close()

"""
import json
from urllib import parse
from urllib import request
from bs4 import BeautifulSoup

f=open("Stories.json")
f2=open("Temp.json", "w")
#f3=open("StoryMetadata2.json", "w")
x=json.load(f)
j=[]
#j2=[]
length=len(x['original'])
print(length)

for i in range(0, 1):
    url="https://mspfa.com/?s=33880&p=1"
    timestamp="20221023072952"
    print(url)
    q=dict(parse.parse_qsl(parse.urlsplit(url).query))

    
    if int(timestamp) < 20220811000000 or int(timestamp) > 20230203999999:
        print("Skipping due to irrelevant timestamp...")
        d={"url": url, "error": "Does not fit in relevant time", "s": q['s'], "timestamp": timestamp}
        #if i > (length/2):
        #    j2.append(d)
        #else:
        j.append(d)
        continue
    elif "/css/" in url or ".css" in url or "/js/" in url or ".js" in url:
        print("Skipping...")
        d={"url": url, "error": "Is a .css or .js file", "s": q['s'], "timestamp": timestamp}
        #if i > (length/2):
        #    j2.append(d)
        #else:
        j.append(d)
        continue

    try:
        w=request.urlopen("http://web.archive.org/web/"+timestamp+"/"+url).read()
    except Exception as e:
        print(e)
        if "HTTP Error 502" in str(e):
            soup=BeautifulSoup(w, "lxml")
            t=soup.find("meta", property="og:title")
            im=soup.find("meta", property="og:image")
            des=soup.find("meta", property="og:description")
            auth=soup.findAll("meta", {"name": "author"})
            title=t['content'] if t else "NaN"
            image=im['content'] if im else "NaN"
            print("test")
            description=des['content'] if des else "NaN"
            author=auth[0]['content'] if auth else "NaN"

            if description == "NaN" or description == "N/A" or description == "":
                d={"url": url, "s": q['s'], "title": title, "author": author, "image": image, "timestamp": timestamp}
            else:
                d={"url": url, "s": q['s'], "title": title, "author": author, "image": image, "description": description, "timestamp": timestamp}
            j.append(d)
            continue
        else:
            d={"url": url, "error": str(e), "s": q['s'], "timestamp": timestamp}
            #if i > (length/2):
            #    j2.append(d)
            #else:
            j.append(d)
        continue

    soup=BeautifulSoup(w, "lxml")
    t=soup.find("meta", property="og:title")
    im=soup.find("meta", property="og:image")
    des=soup.find("meta", property="og:description")
    auth=soup.findAll("meta", {"name": "author"})
    #q=dict(parse.parse_qsl(parse.urlsplit(url).query))
    title=t['content'] if t else "NaN"
    image=im['content'] if im else "NaN"
    description=des['content'] if des else "NaN"
    author=auth[0]['content'] if auth else "NaN"

    if description == "NaN" or description == "N/A" or description == "":
        d={"url": url, "s": q['s'], "title": title, "author": author, "image": image, "timestamp": timestamp}
    else:
        d={"url": url, "s": q['s'], "title": title, "author": author, "image": image, "description": description, "timestamp": timestamp}
    
    #if i > (length/2):
    #    j2.append(d)
    #else:
    j.append(d)

json_object=json.dumps(j, indent=1)
#json_object2=json.dumps(j2, indent=1)
f2.write(json_object)
#f3.write(json_object2)
f.close()
f2.close()
#f3.close()
"""
