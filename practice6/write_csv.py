import csv
with open("output.csv","w",newline="") as f:
    writer = csv.writer(f)
    writer.writerow(['name','age','city'])
    writer.writerow(['Lintao',23,'DC'])