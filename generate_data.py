import random,csv,collections, pathlib,zipfile,datetime
p=pathlib.Path(__file__).resolve().parent; rng=random.Random(42)
products=[('Tools','Hammer',18,10),('Tools','Drill',95,65),('Plumbing','PVC pipe',12,7),('Plumbing','Pipe fittings',5,2.8),('Electrical','Cable',35,23),('Electrical','Switch',9,5),('Paint','Interior paint',45,29),('Paint','Brush',8,4),('Fasteners','Nails',6,3.5),('Fasteners','Screws',7,4)]
rows=[]
for i in range(1200):
 m=rng.choices(range(1,13),weights=[7,7,8,8,9,10,10,10,9,10,12,14])[0]; cat,prod,price,cost=rng.choice(products); q=rng.randint(1,8); discount=rng.choice([0,0,0,.05,.1]); rows.append([f'T{i+1:04}',f'2025-{m:02}-{rng.randint(1,28):02}',f'2025-{m:02}',rng.choice(['North','South','East']),cat,prod,q,price,cost,discount])
rows.sort(key=lambda x:x[1]); header=['Transaction ID','Date','Month','Branch','Category','Product','Quantity','Unit price','Unit cost','Discount'];
with open(p/'transactions.csv','w',newline='') as f: csv.writer(f).writerows([header]+rows)
