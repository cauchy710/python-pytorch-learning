data=list(range(17))

data1=data[:6]
data2=data[-4:]
print(data1)
print(data2)

data3=data[1::2]

data4=data[::-1]
data4=data[::-1]
print(data3)
print(data4)
data5=list(range(0,17,4))

print(data5)
print('-------\n')
# - 使用普通 for 循环实现。
# - 返回由多个列表组成的列表。
# - 保持原有元素顺序。
# - 保留最后不足一个批次的数据。
# - 不修改原列表。
# - 不使用任何第三方库。
def make_batches(data,batch_size):
    length = len(data)
    L=[]
    for i in range(0,length,batch_size):
        L.append(data[i:i+batch_size])
    return L
data = [10, 20, 30, 40, 50, 60, 70]

print(make_batches(data, 3))
print(make_batches(data, 2))
print(make_batches(data, 10))
print(make_batches([], 3))
print(data)


# test3 生成一个完整的列表
def make_batches_v2(data,batch_size):
    L=[data[i:i+batch_size] for i in range(0,len(data),batch_size)]
    return L
data = [10, 20, 30, 40, 50, 60, 70]
print(make_batches(data, 3))
print(make_batches(data, 2))


#test4 迁移到模型评分数据
records = [
    {"model": "A", "score": 85},
    {"model": "B", "score": 90},
    {"model": "A", "score": 78},
    {"model": "C", "score": 92},
    {"model": "B", "score": 88},
    {"model": "A", "score": 95},
    {"model": "C", "score": 80},
]

recodes_batches=make_batches(records,3)

for i,batch in enumerate(recodes_batches):
    scores=[record["score"] for record in batch]
    print(f"Batch {i}: size={len(batch)}, scores={scores}")
