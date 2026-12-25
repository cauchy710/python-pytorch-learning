# 按照指定规则遍历下标
for i in range(0,10,3):
    print(i)

# 定期抽取训练损失

losses=[1.2,1.0,0.9,0.8,0.7,0.6,0.5,0.4]

selected=[]

for i in range(0,len(losses),3):
    selected.append(losses[i])
print(selected)


# 可以用列表生成式来做

selected2=[losses[i] for i in range(0,len(losses),3)]
print(selected2)

# 第三种方式:切片
selected3=losses[::3]
print(selected3)