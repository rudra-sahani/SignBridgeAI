import csv


def distance(a,b):
    return(( a[0]-b[0])**2 + (a[1]-b[1])**2)**0.5

def accuracy(a,total):

    return((a/total)*100)
def save_signs(name,filename):
    with open( filename ,"w",newline="") as f:
     writer=csv.writer(f)
     writer.writerow(["ID","Name"])
     
     for id in name:
         for i,Name in id.items():
             writer.writerow([i,Name])
             
def read_signs(filename):
    with open(filename ,"r") as f:
       reader=csv.reader(f)             
       for i in reader:
           print(i)
     
print(distance((1,2),(4,6)))  
print(accuracy(49,50))  
save_signs([{"1":"one"},{"2":"two"},{"3":"three"}],"signs.csv")  
read_signs("signs.csv")   
