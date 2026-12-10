import csv

#1.
def distance(p,q):
    return((p[0]-q[0])**2 + (p[1]-q[1])**2)**0.5

#2.
def accuracy_percentage(correct,total):
    return (correct/total)*100

#3.save sign names
def save_signs(names, filename):
    with open(filename, 'w', newline='') as f:
        writer= csv.writer(f)
        writer.writerow(['id', 'name'])

        for i, name in enumerate(names, start=1):
            writer.writerow([i, name])

#4.Read signs
def read_signs(filename):
    with open(filename, 'r', newline='') as f:
        reader = csv.DictReader(f)
        return list(reader)
            

#Test block
if __name__ == '__main__':
  print(distance((1,2),(4,6)))
  print(accuracy_percentage(45,50))
  save_signs(['one', 'two', 'three'], 'signs.csv')
  print(read_signs('signs.csv'))
  read_signs('missing.csv')

#Expected Error:
# FileNotFoundError: [Errno 2] No such file or directory: 'missing.csv'
# This means Python could not find the file named missing.csv.