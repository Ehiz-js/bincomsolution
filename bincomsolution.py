from bs4 import BeautifulSoup
from collections import Counter
import statistics
import psycopg2
import random

#the solutions to the questions are outlined below, some parts are commented, uncomment as you go down for appropriate testing and answer viewing

with open("bincom question.html") as f:
  soup = BeautifulSoup(f, "html.parser")
  
rows = soup.find_all("tr")

all_colors = []
for row in rows[1:]:  #skip header row
  tds = row.find_all("td")
  if len(tds) == 2: #day and colors
    colors = [c.strip().upper() for c in tds[1].get_text().split(",")]
    all_colors.extend(colors)

#test parse
#print(all_colors)

#get an object showing frequency of each color
color_counts = Counter(colors)

#test counter
#print(color_counts)

mean_frequency = statistics.mean(color_counts.values()) 
mean_color = min(color_counts, key= lambda c:abs(color_counts[c]-mean_frequency)) #get the color closest to the mean frequency (the smallest number with a difference from the mean)

#view answer
#print(mean_color)


most_worn = color_counts.most_common(1)[0]
#view answer
#print(most_worn)

variance = statistics.pvariance(color_counts.values())
#note=all calculations could be done manually in theory without using statsitics functions but for modularity and practicality sake i have chosen this method

#view answer
#print(variance)

red_probability = color_counts["RED"]/sum(color_counts.values())

#view answer
#print(red_probability)

#postgres integration? (i had to research this, ive only used postgres with javascript)

""" conn = psycopg2.connect("dbname=bincom user=postgres password=ehizojie host=localhost")
cur = conn.cursor()

cur.execute("create table if not exists colors (color text, frequency int)") #only runs on the first program iteration
for color, freq in color_counts.items():
  cur.execute("insert into colors (color, frequency) values(%s, %s)", (color, freq)) #loops over every color and inserts both key value pairs in the two columns
  #test
  #print("color inputted successfully") #should run x times for x colors

conn.commit()
conn.close() """

#recursive search algorithm
#note this is a binary search that only works with a sorted array
def recursive_search(arr, target, back=0, front=None): #right value will be updated on the first call
  if front is None:
    front = len(arr)-1 #set it to input array length
  if back>front:
    return f"Number {target} not found" #target is somewhere between
  mid=(back+front)//2 #floor division to return an integer not a float
  if arr[mid] == target:
    return f"Number {arr[mid]} found at index {mid}" #target found
  elif arr[mid]>target: #the target less than so it must be on the back side
    return recursive_search(arr, target, back,mid-1) #runs the recursion and adjusts the array to the back side    
  else: #target is greater than so it must be on the front side
    return recursive_search(arr,target,mid+1,front) #shifts the array to the front side
  
#test
array = [1,2,3,4,5,6,7,8,9,10,11] #sorted array
#print(recursive_search(array, 11))

def random_binary():
  binary = ''.join(str(random.randint(0,1)) for i in range(4)) #create 4 digit number random between 0 and 1, turning them to string to concatenate
  decimal = int(binary,2) #converts to decimal
  print(f"Generated binary number: {binary}, converted to decimal number: {decimal}")

#test
#random_binary()

#first 50 fibonacci sum
#this program excludes 0 as the first fibonacci number and uses 1,1,2 instead
def fib_sum(n):
  if n<=1:
      return n
  a, b, sum = 0,1,1
  for i in range(n-1):
    a,b = b, a+b
    sum += b
  return sum

#test
#print(fib_sum(50))
    
#special 1s rule from html
#sliding window count
sequence = "0101101011101011011101101000111"
output = ''.join('1' if sequence[i-3:i]=='111' else '0' for i in range(len(sequence)+1))
print(output)